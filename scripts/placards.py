"""M4: set words on the blank placards the Messengers carry in a locked M3 clip (brief: ST09's FT and NYT; ST14's
DENIED), following Ever Present's screen compositing (scripts/screen_comp.py there: whole-object registration, then
"alpha" letters on a white board) and Effective Immediately's display tracking (scripts/track_display.py there).

Per placard (config/placards.json: the take, the word, and a seed point on the board in one frame):
1. Detect. In every frame, whitish pixels that differ from the composite (frame 0 of a pinned loop) form boards; each
   board's quad comes from the straight sides of its outline (scripts/quads.py, copied from Ever Present), so a
   hand over a corner doesn't skew it. Non-rectangular fits are dropped. Detections seed the track, pick the
   reference frame and re-anchor registration; they needn't find the board in every frame (a tan board in the dim
   wing isn't white, and a white sleeve merges with a white board).
2. Link. From the seed, frame to frame forward and back: the detection nearest the predicted centre, of a similar
   size, not one another placard has claimed.
3. Register (register). One clean reference frame (rectangular, still, near the median size), its quad straightened
   onto the board's edges (refine_quad). Every frame is registered to it by ECC on edge-magnitude images (the
   board's outline is a ridge whether the pale flat or the dark curtain is behind it), masked to the board and a
   thin rim, warm-started from the neighbour's fit carried along the board's travel and turning: rigid, half size
   then full size, retried from turned starts on a fast swing, then a homography refinement where it stays a
   plausible view of the board. Beyond the first and last frame the reference holds, each frame is registered to
   its fitted neighbour instead (chain_ends: the same light, blur and angle), until the board is gone into the wing.
   Where the board looks smaller than the fit (turning on its stick, or upstage in the wing), the quad is refined
   onto the board's own region (snap). No refinement may move a side onto an edge the composite has too: a pillar
   or the proscenium cutting the board, where its full extent goes on behind and so does the word. Gaps of up to
   8 frames are interpolated; the corners are smoothed (zero-lag Gaussian, sigma 1.5).
4. Paint. The word (config font, black paint; over several lines if the placard gives 'lines') fills the board inside
   a margin, area-filtered then warped bicubic onto the quad; blurred to the board's own edge softness, measured on the
   reference frame, plus motion blur along the board's travel (half the frame time, or the placard's own 'shutter');
   laid only on pixels of the board's own colour in that frame and closer to it than to the composite (a hand, a sleeve,
   a curtain or the proscenium stays on top) and multiplied in, so the paint takes the board's light, tint and grain,
   dim in the wing. It comes and goes over 4 frames where a track starts or ends. Where two boards overlap, the nearer
   one (detected whole, or larger) covers the other.
Stats per placard: frames visible, detected, registered to the reference, chained, snapped; the corners' distance
from the clean detections (rectangular, near the reference's area), median and p95; the corners' jerk, p95.
Outputs assets/gen/clips/<clip>/<take>_placards.mp4 and .json (corners per frame, stats), review/m4/placards_<take>.jpg
(zoomed before and after) and renders/m4_tests/placards_<take>_zoom.mp4 (the stage at 2x, before above after).
Usage: .venv/bin/python -I scripts/placards.py [take ...]   (CPU)
"""
import json
import os
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np

cv2.setNumThreads(1)      # ECC sums vary in the last bits by thread and by memory alignment (SIMD), and marginal
cv2.setUseOptimized(False)   # fits at the track ends tipped either way between runs: one thread, no SIMD
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import gaussian_filter1d

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lock_clips import read, write  # noqa: E402
from quads import _edge_quad, order, rect_score, rectangular, refine_quad  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
CFG = json.load(open(ROOT / "config/placards.json"))
CLIPS = json.load(open(ROOT / "config/clips.json"))
PICKS = json.load(open(ROOT / "config/picks.json"))["stills"]
FPS = 30


def white(bgr, v, s):
    hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)
    return ((hsv[..., 2] > v) & (hsv[..., 1] < s)).astype(np.uint8) * 255


def changed(frame, base, thresh):
    return (np.abs(frame.astype(np.int16) - base.astype(np.int16)).max(2) > thresh).astype(np.uint8) * 255


def paint_mask(frame, base, q, board, ref=None):
    """Where the paint goes inside the quad: pixels close to this frame's own board colour (the median Lab of the
    quad's middle) and closer to it than to the composite there (a pillar or curtain in front of the board matches
    the composite; a tan board in front of the pale flat is still the board). Soft, 0-1. With no composite (a prop
    that stays on the set, in front of a door of nearly its own grey) only the colour counts, and its colour may be
    given ('ref', from a frame where its face was seen whole: a leg may cover most of it here)."""
    h, w = frame.shape[:2]
    c = q.mean(0)
    mid = np.zeros((h, w), np.uint8)
    cv2.fillConvexPoly(mid, (c + (q - c) * 0.6).astype(np.int32), 255)
    lab = cv2.cvtColor(frame, cv2.COLOR_BGR2LAB).astype(np.float32)
    if ref is None:
        ref = np.median(lab[mid > 0], axis=0)
    if np.hypot(*(ref[1:] - board[1:])) > 15 or not board[0] - 170 < ref[0] < board[0] + 40:   # dim in the wing
        return np.zeros(frame.shape[:2], np.float32)      # the board's middle is hidden: nothing to paint on
    d = np.linalg.norm(lab - ref, axis=2)
    m = np.clip((34 - d) / 14, 0, 1)
    if base is not None:
        dc = np.linalg.norm(lab - cv2.cvtColor(base, cv2.COLOR_BGR2LAB).astype(np.float32), axis=2)
        m = m * np.clip((dc - d) / 8 + 0.5, 0, 1)
    return cv2.GaussianBlur(m.astype(np.float32), (3, 3), 0)


def candidates(frame, base, det):
    """Boards in one frame: white, changed from the composite, solid, with a rectangular edge fit. They seed the
    track, pick the reference frame and re-anchor registration; they needn't find the board in every frame."""
    m = cv2.bitwise_and(white(frame, det["v"], det["s"]), changed(frame, base, det["diff"]))
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    out = []
    for c in cs:
        a = cv2.contourArea(c)
        if a < det["min_area"]:
            continue
        hull = cv2.convexHull(c)
        if a / max(cv2.contourArea(hull), 1) < 0.8:
            continue
        q = _edge_quad(hull)
        if q is None or not rectangular(q, 30.0, 1.6):
            continue
        out.append({"q": q, "c": q.mean(0), "area": float(cv2.contourArea(q))})
    return out


def size(q):
    return float(np.linalg.norm(q - q.mean(0), axis=1).mean())


def link(cands, seed, n, claimed):
    """The seeded board's detection in each frame (None where it has none). A detection where another placard was
    found (claimed: frame -> centres) is not taken; the search widens a little while the board is missed (merged with a sleeve, blurred), at most 1.6x,
    so a lost track can't jump to another board."""
    f0, x, y = seed
    hits = [d for d in cands[f0] if cv2.pointPolygonTest(d["q"].reshape(-1, 1, 2), (float(x), float(y)), True) > -3]
    if not hits:
        raise SystemExit(f"no board at {x},{y} in frame {f0}")
    det = [None] * n
    det[f0] = max(hits, key=lambda d: d["area"])
    area0 = det[f0]["area"]
    for rng in (range(f0 + 1, n), range(f0 - 1, -1, -1)):
        step = 1 if rng.step == 1 else -1
        c, v, miss = det[f0]["c"], np.zeros(2), 0
        for t in rng:
            pred = c + v
            gate = max(18.0, 0.6 * np.sqrt(area0)) * min(1 + 0.15 * miss, 1.6)
            taken = claimed.get(t, [])
            best = min((d for d in cands[t] if 0.55 < d["area"] / area0 < 1.8
                        and all(np.linalg.norm(d["c"] - c2) > 8 for c2 in taken)),
                       key=lambda d: np.linalg.norm(d["c"] - pred), default=None)
            if best is not None and np.linalg.norm(best["c"] - pred) < gate:
                det[t] = best
                v = 0.5 * v + 0.5 * (best["c"] - c)
                c, miss = best["c"], 0
            else:
                c, miss = pred, miss + 1
                if miss > 12:
                    break
    return det


def reference(frames, det, given=None):
    """The clean frame: rectangular, the board still, its size near the median; or the one the config gives ('ref':
    a fast crossing's duplicated frames look still, and a turn-around's can win)."""
    idx = [t for t, d in enumerate(det) if d is not None]
    med = np.median([det[t]["area"] for t in idx])

    def score(t):
        dev, ratio = rect_score(det[t]["q"])
        nb = [det[u]["c"] for u in (t - 1, t + 1) if 0 <= u < len(det) and det[u] is not None]
        speed = np.mean([np.linalg.norm(det[t]["c"] - c) for c in nb]) if nb else 9.0
        return dev + 60 * (ratio - 1) + 4 * speed + 40 * abs(det[t]["area"] / med - 1)
    r = given if given is not None else min(idx, key=score)
    q = det[r]["q"]
    # refine_quad reads Ever Present's white (V > 205): lift the board's own level to that first
    poly = np.zeros(frames[r].shape[:2], np.uint8)
    cv2.fillConvexPoly(poly, q.astype(np.int32), 255)
    level = np.percentile(cv2.cvtColor(frames[r], cv2.COLOR_BGR2HSV)[..., 2][poly > 0], 90)
    lifted = np.clip(frames[r].astype(np.float32) * (232.0 / max(level, 1)), 0, 255).astype(np.uint8)
    return r, refine_quad(lifted, q)


def edge_sigma(frame, q):
    """The board's edge softness on the reference frame: 10-90% rise across the middle of each side, as a Gaussian
    sigma (rise / 2.56), the median of the four sides."""
    g = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY).astype(np.float32)
    c = q.mean(0)
    out = []
    for i in range(4):
        a, b = q[i], q[(i + 1) % 4]
        u = (b - a) / np.linalg.norm(b - a)
        nrm = np.array([u[1], -u[0]])
        if (c - a) @ nrm > 0:
            nrm = -nrm
        rises = []
        for s in np.linspace(0.3, 0.7, 9):
            p = a + (b - a) * s
            ts = np.linspace(-6, 6, 49)
            pts = (p[None] + ts[:, None] * nrm[None]).astype(np.float32)
            prof = cv2.remap(g, pts[:, 0].reshape(1, -1), pts[:, 1].reshape(1, -1), cv2.INTER_LINEAR).ravel()
            lo, hi = prof[-6:].mean(), prof[:6].mean()           # outside, inside
            if hi - lo < 20:
                continue
            f = (prof - lo) / (hi - lo)
            inside10 = ts[np.argmax(f < 0.9)] if (f < 0.9).any() else 0
            outside90 = ts[np.argmax(f < 0.1)] if (f < 0.1).any() else 0
            rises.append(abs(outside90 - inside10))
        if rises:
            out.append(np.median(rises))
    return float(np.median(out)) / 2.56 if out else 0.8


def edges(frame):
    g = cv2.GaussianBlur(cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY), (0, 0), 1.0).astype(np.float32)
    return cv2.GaussianBlur(cv2.magnitude(cv2.Sobel(g, cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(g, cv2.CV_32F, 0, 1, ksize=3)),
                            (0, 0), 1.2)


def register(frames, det, r, q0):
    """Corner tracks (n, 4, 2), NaN where the board isn't found, and per-frame flags (detected, registered).

    Ever Present's whole-object registration (track_register there), for a board that moves against its
    background: every frame is registered to the reference by ECC, warm-started from the neighbouring frame's fit
    carried along the board's travel, on edge-magnitude images (the board's outline is a ridge whether the pale
    flat or the dark curtain is behind it; ECC is indifferent to the board dimming in the wings), masked to the
    board and a thin rim. A board carried across the stage keeps its depth, so the fit is rigid (rotation and
    travel; Euclidean ECC, half size then full size; the warm start carries the board's turning too, and a
    fast swing is retried from starts turned 10 and 20 degrees either way): a full homography sheared on the featureless board when the
    frame was far from the reference. A homography refined from the rigid fit is kept, for the board turning
    on its stick as it comes out of or goes into the wings, where it stays a plausible view of the board (no larger,
    rectangular within 25 degrees and 1.3:1) and no side it moved lands on an edge the composite has too (a pillar
    cutting the board: there the rigid fit's full extent is right and the word goes behind the pillar). A fit is kept if it correlates (cc >= 0.5)
    and moves less than a quarter of the board from its warm start; where it fails and a detection exists, the
    detection re-anchors the track; after 4 failures in a row the board is lost (in the wing)."""
    n = len(frames)
    h, w = frames[0].shape[:2]
    c0 = q0.mean(0)
    big = c0 + (q0 - c0) * 1.5
    x0, y0 = int(max(big[:, 0].min(), 0)) // 2 * 2, int(max(big[:, 1].min(), 0)) // 2 * 2
    x1, y1 = int(min(big[:, 0].max() + 1, w)), int(min(big[:, 1].max() + 1, h))
    E = [edges(f) for f in frames]
    E2 = [cv2.GaussianBlur(cv2.pyrDown(e), (0, 0), 1.0) for e in E]
    tmpl = E[r][y0:y1, x0:x1].copy()
    tmpl2 = cv2.GaussianBlur(cv2.pyrDown(tmpl), (0, 0), 1.0)
    Tq = (q0 - np.float32([x0, y0])).astype(np.float32)
    rim = c0 + (q0 - c0) * 1.08 - np.float32([x0, y0])
    sz = size(q0)
    A0 = cv2.contourArea(q0.astype(np.float32))
    crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 100, 1e-5)
    why = {}

    def to3(W):
        return np.vstack([W, [0, 0, 1]]).astype(np.float32)

    def proj(H, pts):
        return cv2.perspectiveTransform(pts.reshape(-1, 1, 2).astype(np.float32), H).reshape(-1, 2)

    def mask_for(H, scale=1.0, shape=(h, w)):
        m = np.zeros(shape, np.uint8)
        cv2.fillConvexPoly(m, (proj(H, rim) * scale).astype(np.int32), 255)
        return m

    def ecc(t, W0):
        """Rigid ECC from W0 (2x3, template -> frame): half size, then full size; then a homography refinement.
        Returns (H 3x3, cc) or (None, cc)."""
        W = W0.copy()
        try:
            W2 = W.copy()
            W2[:, 2] *= 0.5
            _, W2 = cv2.findTransformECC(tmpl2, E2[t], W2, cv2.MOTION_EUCLIDEAN, crit,
                                         mask_for(to3(W), 0.5, E2[t].shape), 3)
            W = W2.copy()
            W[:, 2] *= 2
        except cv2.error:
            pass
        try:
            cc, W = cv2.findTransformECC(tmpl, E[t], W, cv2.MOTION_EUCLIDEAN, crit, mask_for(to3(W)), 5)
        except cv2.error:
            return None, 0.0
        H = to3(W)
        try:
            cch, Hh = cv2.findTransformECC(tmpl, E[t], H.copy(), cv2.MOTION_HOMOGRAPHY, crit, mask_for(H), 5)
            qh, qr = proj(Hh, Tq), proj(H, Tq)
            if (cch >= cc - 0.02 and rectangular(qh, 25.0, 1.3)
                    and 0.45 < cv2.contourArea(qh) / A0 < 1.1 and np.linalg.norm(qh - qr, axis=1).max() < 0.35 * sz
                    and not on_static_edge(t, qh, qr)):
                H, cc = Hh, cch
        except cv2.error:
            pass
        return H, cc

    def side(img, a, b):
        pts = np.float32([a + (b - a) * s for s in np.linspace(0.15, 0.85, 15)])
        return cv2.remap(img, pts[:, 0].reshape(1, -1), pts[:, 1].reshape(1, -1), cv2.INTER_LINEAR).ravel()

    def on_static_edge(t, qh, qr):
        """A side the homography moved onto an edge that is in the composite too, along the whole side (its 25th
        percentile: a pillar's or the proscenium's edge is continuous, the flat's stone joints are not): the board
        cut by an occluder, not the board turning. There the board's rigid extent is right (the word goes behind)."""
        for i in range(4):
            a, b = qh[i], qh[(i + 1) % 4]
            moved = max(np.linalg.norm(a - qr[i]), np.linalg.norm(b - qr[(i + 1) % 4]))
            if moved > 0.05 * sz and np.percentile(side(E[0], a, b), 25) > 0.5 * max(np.median(side(E[t], a, b)), 1e-3):
                return True
        return False

    def accept(H, cc, H0, reach, t):
        if H is None or cc < 0.5:
            why[t] = f"cc {cc:.2f}"
            return None
        q = proj(H, Tq)
        mv = np.linalg.norm(q - proj(H0, Tq), axis=1).max() / sz
        if mv > (reach if cc < 0.6 else max(reach, 0.4)):
            why[t] = f"cc {cc:.2f} move {mv:.2f}"
            return None
        return q

    def angle(W):
        return float(np.degrees(np.arctan2(W[1, 0], W[0, 0])))

    def turn(W, deg):
        """W turned by deg about the board's centre in the frame."""
        c = proj(to3(W), Tq).mean(0)
        R = cv2.getRotationMatrix2D((float(c[0]), float(c[1])), -deg, 1.0)
        return (to3(R) @ to3(W))[:2].astype(np.float32)

    def rigid(H):
        """The rigid part of a fit, to warm-start the next frame."""
        q = proj(H, Tq)
        M, _ = cv2.estimateAffinePartial2D(Tq, q)
        sc = np.hypot(M[0, 0], M[1, 0])
        M[:, :2] /= sc
        return M.astype(np.float32)

    Q = np.full((n, 4, 2), np.nan, np.float32)
    flags = np.zeros((n, 2), bool)
    Wr = np.float32([[1, 0, x0], [0, 1, y0]])
    Q[r], flags[r, 1] = q0, True
    for rng in (range(r + 1, n), range(r - 1, -1, -1)):
        prevW, vel, spin, since, fails = Wr, np.zeros(2, np.float32), 0.0, 0, 0
        for t in rng:
            since += 1
            W0 = turn(prevW, spin * since)               # carried along the board's travel and its turning
            W0[:, 2] += vel * since
            H, cc = ecc(t, W0)
            q = accept(H, cc, to3(W0), 0.25, t)
            for deg in (10, -10, 20, -20):               # a fast swing: try again from turned starts
                if q is not None:
                    break
                Wt = turn(W0, deg)
                H, cc = ecc(t, Wt)
                q = accept(H, cc, to3(Wt), 0.25, t)
            if q is None and det[t] is not None:        # re-anchor on the detection
                Hd = cv2.getPerspectiveTransform(Tq, order(det[t]["q"]).astype(np.float32))
                Wd = rigid(Hd)
                H, cc = ecc(t, Wd)
                q = accept(H, cc, to3(Wd), 0.1, t)
                if q is None:
                    H, q = Hd, order(det[t]["q"])
            flags[t, 0] = det[t] is not None
            if q is None:
                fails += 1
                if fails > 4:
                    break
                continue
            vel = 0.5 * vel + 0.5 * (q.mean(0) - proj(to3(prevW), Tq).mean(0)) / since
            Wn = rigid(H)
            spin = 0.5 * spin + 0.5 * ((angle(Wn) - angle(prevW) + 180) % 360 - 180) / since
            Q[t], flags[t, 1], prevW, since, fails = q, True, Wn, 0, 0
    flags[r, 0] = det[r] is not None
    chained = chain_ends(frames, E, Q, sz, A0, on_static_edge, why)
    flags = np.column_stack([flags, chained, snap(frames, Q, x0, y0, x1, y1, Tq, sz, A0, on_static_edge, chained)])
    if os.environ.get("PLACARDS_DEBUG"):
        print("  rejected:", {t: why[t] for t in sorted(why)})
    return Q, flags


def board_mask(frame, base, q):
    """The board as a hard region, soft-edged: pixels of this frame's own board colour (the median Lab of the
    quad's middle half: in the dim wing the board is darker but keeps its hue), changed from the composite, closed
    over the stick's shadow and opened of specks; blurred as the template is, so its edge sits where the board's
    does."""
    h, w = frame.shape[:2]
    lab = cv2.cvtColor(frame, cv2.COLOR_BGR2LAB).astype(np.float32)
    mm = np.zeros((h, w), np.uint8)
    c = q.mean(0)
    cv2.fillConvexPoly(mm, (c + (q - c) * 0.5).astype(np.int32), 255)
    own = np.median(lab[mm > 0], axis=0)
    dc = np.hypot(lab[..., 1] - own[1], lab[..., 2] - own[2])
    ch = np.abs(frame.astype(np.int16) - base.astype(np.int16)).max(2)
    m = ((dc < 8) & (np.abs(lab[..., 0] - own[0]) < 35) & (ch > 15)).astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    return cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 1.5)


def snap(frames, Q, x0, y0, x1, y1, Tq, sz, A0, on_static_edge, chained):
    """Registration to the reference is rigid, and a homography from it is kept only close to it; but at the ends of
    a crossing the board turns on its stick and goes upstage into the wing, where it looks narrower and smaller
    (half its mid-stage area in the wing), and a chained fit keeps the neighbour's shape. Each quad is refined onto
    the board's own region (board_mask): ECC with a full homography between the board as a filled rectangle and
    that region. It is kept only where the board looks smaller than the fit (area down by over 6%: mid-track, where
    the edge registration is the more precise, the refinement changes it by 1-5%; a sleeve the board's colour can
    only make it look larger) and the result matches the region better (F1 up by 0.02), stays a plausible view of
    the board, moves no corner more than half the board and moves no side onto an edge the composite has too (a
    pillar cutting the board, where the board's full extent goes on behind it). Q is refined in place; returns the frames
    snapped."""
    n = len(Q)
    h, w = frames[0].shape[:2]
    done = np.zeros(n, bool)
    ok = np.nonzero(~np.isnan(Q[:, 0, 0]))[0]
    if len(ok) < 3:
        return done
    tmpl = np.zeros((y1 - y0, x1 - x0), np.uint8)
    cv2.fillConvexPoly(tmpl, Tq.astype(np.int32), 255)
    tmpl = cv2.GaussianBlur(tmpl.astype(np.float32) / 255, (0, 0), 1.5)
    c = Tq.mean(0)
    rim = c + (Tq - c) * 1.3
    crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 100, 1e-5)

    def proj(H, pts):
        return cv2.perspectiveTransform(pts.reshape(-1, 1, 2).astype(np.float32), H).reshape(-1, 2)

    def poly(q):
        m = np.zeros((h, w), np.uint8)
        cv2.fillConvexPoly(m, q.astype(np.int32), 255)
        return m > 0

    def f1(L, q, region):
        inside = L[poly(q)].sum()
        p, rc = inside / max(poly(q).sum(), 1), inside / max(L[region].sum(), 1e-3)
        return 2 * p * rc / max(p + rc, 1e-6)

    for t in ok:
        q = Q[t].copy()
        L = board_mask(frames[t], frames[0], q)
        H = cv2.getPerspectiveTransform(Tq, q.astype(np.float32)).astype(np.float32)
        region = poly(proj(H, rim))
        try:
            _, Hn = cv2.findTransformECC(tmpl, L, H.copy(), cv2.MOTION_HOMOGRAPHY, crit, region.astype(np.uint8) * 255, 1)
        except cv2.error:
            continue
        qn = proj(Hn, Tq)
        if (cv2.contourArea(qn) / cv2.contourArea(q) < 0.94 and rectangular(qn, 25.0, 1.3)
                and 0.3 < cv2.contourArea(qn) / A0 < 1.1 and np.linalg.norm(qn - q, axis=1).max() < 0.5 * sz
                and not on_static_edge(t, qn, q) and f1(L, qn, region) > f1(L, q, region) + 0.02):
            Q[t], done[t] = qn, True
    return done


def chain_ends(frames, E, Q, sz, A0, on_static_edge, why):
    """Beyond the first and last frame registered to the reference, the board usually still shows: in the dim
    wing, swung further and blurred, too unlike the reference for ECC to hold. There each frame is registered to
    its already-fitted neighbour instead (the same light, blur and angle), rigid and then refined as in register,
    carried along the board's travel and turning. A link is kept if it correlates (cc >= 0.6), moves under 0.3 of
    the board from its warm start and stays a plausible view of the board with something of it in view (a third of
    the quad changed from the composite); the chain stops at the first link that fails. Q is extended in place;
    returns the chained frames."""
    n = len(Q)
    h, w = frames[0].shape[:2]
    crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 100, 1e-5)
    chained = np.zeros(n, bool)
    ok = np.nonzero(~np.isnan(Q[:, 0, 0]))[0]
    if len(ok) < 3:
        return chained

    def proj(H, pts):
        return cv2.perspectiveTransform(pts.reshape(-1, 1, 2).astype(np.float32), H).reshape(-1, 2)

    def to3(W):
        return np.vstack([W, [0, 0, 1]]).astype(np.float32)

    def changed_share(t, q):
        poly = np.zeros((h, w), np.uint8)
        cv2.fillConvexPoly(poly, q.astype(np.int32), 255)
        ch = changed(frames[t], frames[0], 20)
        return (cv2.bitwise_and(poly, ch) > 0).sum() / max((poly > 0).sum(), 1)

    def angle_of(q):
        d = q[1] - q[0]
        return float(np.degrees(np.arctan2(d[1], d[0])))

    for start, step in ((ok[0], -1), (ok[-1], 1)):
        u = start
        prev = start - step
        vel = Q[u].mean(0) - Q[prev].mean(0) if 0 <= prev < n and not np.isnan(Q[prev, 0, 0]) else np.zeros(2)
        spin = ((angle_of(Q[u]) - angle_of(Q[prev]) + 180) % 360 - 180) if 0 <= prev < n and not np.isnan(Q[prev, 0, 0]) else 0.0
        t = u + step
        while 0 <= t < n:
            c = Q[u].mean(0)
            big = c + (Q[u] - c) * 1.5
            x0, y0 = int(max(big[:, 0].min(), 0)), int(max(big[:, 1].min(), 0))
            x1, y1 = int(min(big[:, 0].max() + 1, w)), int(min(big[:, 1].max() + 1, h))
            if x1 - x0 < 16 or y1 - y0 < 16:
                break
            tmpl = E[u][y0:y1, x0:x1].copy()
            Tu = (Q[u] - np.float32([x0, y0])).astype(np.float32)
            rim = c + (Q[u] - c) * 1.08 - np.float32([x0, y0])
            best = None
            for deg in (0, 8, -8, 16, -16):
                cu = c + vel
                R = cv2.getRotationMatrix2D((float(cu[0]), float(cu[1])), -(spin + deg), 1.0)
                W0 = (to3(R) @ np.float32([[1, 0, x0 + vel[0]], [0, 1, y0 + vel[1]], [0, 0, 1]]))[:2].astype(np.float32)
                m = np.zeros((h, w), np.uint8)
                cv2.fillConvexPoly(m, proj(to3(W0), rim).astype(np.int32), 255)
                try:
                    cc, W = cv2.findTransformECC(tmpl, E[t], W0.copy(), cv2.MOTION_EUCLIDEAN, crit, m, 5)
                except cv2.error:
                    continue
                H = to3(W)
                q = proj(H, Tu)
                try:
                    m = np.zeros((h, w), np.uint8)
                    cv2.fillConvexPoly(m, proj(H, rim).astype(np.int32), 255)
                    cch, Hh = cv2.findTransformECC(tmpl, E[t], H.copy(), cv2.MOTION_HOMOGRAPHY, crit, m, 5)
                    qh = proj(Hh, Tu)
                    if (cch >= cc - 0.02 and rectangular(qh, 25.0, 1.3) and 0.3 < cv2.contourArea(qh) / A0 < 1.1
                            and np.linalg.norm(qh - q, axis=1).max() < 0.2 * sz and not on_static_edge(t, qh, q)):
                        q, cc = qh, cch
                except cv2.error:
                    pass
                mv = np.linalg.norm(q - proj(to3(W0), Tu), axis=1).max() / sz
                if (cc >= 0.6 and mv < 0.3 and rectangular(q, 25.0, 1.3) and 0.3 < cv2.contourArea(q) / A0 < 1.1
                        and changed_share(t, q) >= 0.33):
                    best = q
                    break
                why[t] = f"chain cc {cc:.2f} move {mv:.2f}"
            if best is None:
                break
            vel = 0.5 * vel + 0.5 * (best.mean(0) - Q[u].mean(0))
            spin = 0.5 * spin + 0.5 * ((angle_of(best) - angle_of(Q[u]) + 180) % 360 - 180)
            Q[t], chained[t] = best, True
            u, t = t, t + step
    return chained


def fill_smooth(Q, sigma=1.5, max_gap=8):
    """Gaps of up to max_gap frames interpolated, longer ones and the frames beyond the first and last fit not
    visible; the corners smoothed (zero-lag Gaussian) over each visible run."""
    n = len(Q)
    ok = ~np.isnan(Q[:, 0, 0])
    idx = np.arange(n)
    out = np.full_like(Q, np.nan)
    if ok.sum() < 2:
        return out
    good = idx[ok]
    for k in range(4):
        for d in range(2):
            out[:, k, d] = np.interp(idx, good, Q[ok, k, d])
    gap = np.zeros(n, bool)
    for a, b in zip(good, good[1:]):
        if b - a - 1 > max_gap:
            gap[a + 1:b] = True
    gap[:good[0]] = gap[good[-1] + 1:] = True
    runs, start = [], None
    for t in range(n + 1):
        if t < n and not gap[t]:
            start = t if start is None else start
        elif start is not None:
            runs.append((start, t))
            start = None
    for a, b in runs:
        out[a:b] = gaussian_filter1d(out[a:b], sigma, axis=0, mode="nearest")
    out[gap] = np.nan
    return out


def word_alpha(word, aspect, font, margin, px=480, lines=None, lead=0.1):
    """The word in black paint on a board of this aspect (width / height): its alpha, 0-1, at px wide. 'lines' sets it
    over several centred lines, 'lead' em apart, so a long word fills a square board (DEN / IED; decisions 35)."""
    assert not lines or "".join(lines) == word, (word, lines)
    text = "\n".join(lines) if lines else word
    W, H = px, int(round(px / aspect))
    img = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(img)
    bbox = lambda size: d.multiline_textbbox((0, 0), text, font=ImageFont.truetype(str(font), size),  # noqa: E731
                                             spacing=round(lead * size), align="center")
    lo, hi = 8, 2000
    while hi - lo > 1:                                   # the largest size that fits inside the margin
        mid = (lo + hi) // 2
        b = bbox(mid)
        ok = b[2] - b[0] <= W * (1 - 2 * margin) and b[3] - b[1] <= H * (1 - 2 * margin)
        lo, hi = (mid, hi) if ok else (lo, mid)
    b = bbox(lo)
    d.multiline_text(((W - (b[2] - b[0])) / 2 - b[0], (H - (b[3] - b[1])) / 2 - b[1]), text,
                     font=ImageFont.truetype(str(font), lo), spacing=round(lead * lo), align="center", fill=255)
    return np.asarray(img, np.float32) / 255


def warp_alpha(alpha, quad, shape):
    ew = max(np.linalg.norm(quad[1] - quad[0]), np.linalg.norm(quad[2] - quad[3]))
    eh = max(np.linalg.norm(quad[3] - quad[0]), np.linalg.norm(quad[2] - quad[1]))
    k = max(ew / alpha.shape[1], eh / alpha.shape[0])
    a = cv2.resize(alpha, (max(2, int(round(alpha.shape[1] * k))), max(2, int(round(alpha.shape[0] * k)))),
                   interpolation=cv2.INTER_AREA) if k < 1 else alpha
    h, w = a.shape
    H = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), quad.astype(np.float32))
    return np.clip(cv2.warpPerspective(a, H, (shape[1], shape[0]), flags=cv2.INTER_CUBIC), 0, 1)


def motion_blur(a, v, shutter):
    L = shutter * float(np.linalg.norm(v))
    if L < 1.5:
        return a
    k = int(np.ceil(L)) | 1
    ker = np.zeros((k, k), np.float32)
    u = v / np.linalg.norm(v)
    for s in np.linspace(-L / 2, L / 2, 4 * k):
        x, y = k // 2 + u[0] * s, k // 2 + u[1] * s
        ker[int(round(y)) % k, int(round(x)) % k] += 1
    return cv2.filter2D(a, -1, ker / ker.sum())


def static_track(frames, q0, ref, reach=8.0, sigma=2.0, gap=16, shortest=4, part=0.3):
    """A prop that stays put (a padlock on a door): the quad of its face in the composite it hangs in ('ref', config
    'static'), followed through LTX's slight drift by ECC on edge maps of each frame against that composite,
    translation only, around the quad and a rim. Where the correlation is high (cc >= 0.8) the prop is there and the
    shift is kept (if under 'reach' px: a cardboard padlock just hung swings 4-6 px); elsewhere the last kept shift
    holds. Present: registered and its face not dark (someone's back in front). LTX lets the face's lightness drift
    (L 124-176 on one hung padlock), so presence goes by structure, not by colour. Gaps up to 'gap' frames between
    present runs are bridged (once hung it stays) and runs under 'shortest' frames dropped (a prop being hung).
    The face's colour in each frame is the median of its middle where present, else the nearest present frame's
    (the drift is slow). In the longer gaps (someone walking across in front), presence grows in from both runs
    while at least 'part' of the face's middle is that colour; paint_mask, given the colour, then inks only the
    face's own pixels. Never before the first run (the door, of nearly the face's grey, is there before it is
    hung). Returns the quads (n, 4, 2), presence (n,) 0-1 with 4-frame fades, the face's Lab colour per frame
    (n, 3), and the registered count."""
    n = len(frames)
    h, w = frames[0].shape[:2]
    Er = edges(ref)
    c = q0.mean(0)
    rim = np.zeros((h, w), np.uint8)
    cv2.fillConvexPoly(rim, (c + (q0 - c) * 1.3).astype(np.int32), 255)
    mid = np.zeros((h, w), np.uint8)
    cv2.fillConvexPoly(mid, (c + (q0 - c) * 0.8).astype(np.int32), 255)
    labs = [cv2.cvtColor(f, cv2.COLOR_BGR2LAB).astype(np.float32)[mid > 0] for f in frames]
    crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 60, 1e-5)
    shift, ok = np.zeros((n, 2), np.float32), np.zeros(n, bool)
    for t in range(n):
        W = np.float32([[1, 0, 0], [0, 1, 0]])
        try:
            cc, W = cv2.findTransformECC(Er, edges(frames[t]), W, cv2.MOTION_TRANSLATION, crit, rim, 5)
        except cv2.error:
            cc = -1.0
        if cc >= 0.8 and np.hypot(*W[:, 2]) < reach and np.median(labs[t][:, 0]) >= 90:
            shift[t], ok[t] = W[:, 2], True
        elif t:
            shift[t] = shift[t - 1]
    first = int(np.argmax(ok)) if ok.any() else n
    shift[:first] = shift[first] if first < n else 0
    shift = gaussian_filter1d(shift, sigma, axis=0, mode="nearest")

    def runs_of(x):                       # [start, end) of each run of True
        return np.flatnonzero(np.diff(np.r_[0, x.astype(int), 0])).reshape(-1, 2)

    pres = ok.copy()
    for (_, e0), (s1, _) in zip(runs_of(pres)[:-1], runs_of(pres)[1:]):
        if s1 - e0 <= gap:
            pres[e0:s1] = True
    for s0, e0 in runs_of(pres):
        if e0 - s0 < shortest:
            pres[s0:e0] = False
    face = np.zeros((n, 3), np.float32)
    seen = np.flatnonzero(pres & ok)
    if len(seen):
        for t in range(n):
            face[t] = np.median(labs[t if pres[t] and ok[t] else seen[np.argmin(np.abs(seen - t))]], axis=0)
        shows = [(np.linalg.norm(labs[t] - face[t], axis=1) < 18).mean() >= part for t in range(n)]
        for (_, e0), (s1, _) in zip(runs_of(pres)[:-1], runs_of(pres)[1:]):
            t = e0
            while t < s1 and shows[t]:
                pres[t], t = True, t + 1
            t = s1 - 1
            while t >= e0 and shows[t]:
                pres[t], t = True, t - 1
    fade = np.zeros(n, np.float32)
    for t in np.flatnonzero(pres):
        edge = min([abs(u - t) for u in range(t - 3, t + 4) if 0 <= u < n and not pres[u]] + [4])
        fade[t] = min(1.0, edge / 4)
    return q0[None] + shift[:, None, :], fade, face, int(ok.sum())


def zoom_crop(frames, tracks):
    pts = np.concatenate([t["Q"][~np.isnan(t["Q"][:, 0, 0])].reshape(-1, 2) for t in tracks])
    x0, y0 = np.maximum(pts.min(0) - 40, 0).astype(int)
    x1, y1 = np.minimum(pts.max(0) + 40, [frames[0].shape[1], frames[0].shape[0]]).astype(int)
    return x0, y0, x1, y1


def main():
    takes = sys.argv[1:] or list(CFG["takes"])
    font = ROOT / CFG["font"]
    for take in takes:
        cid = take.rsplit("_s", 1)[0]
        src = ROOT / "assets/gen/clips" / cid / f"{take}_locked.mp4"
        frames = read(src)
        n = len(frames)
        base = frames[0]
        cands = [candidates(f, base, CFG["detect"]) for f in frames]
        tracks, claimed = [], {}
        for p in CFG["takes"][take]:
            if "static" in p:       # a prop that stays put: its quad from the composite, its own word
                sp = CFG["static"][p["static"]]
                (cx0, cy0, cx1, cy1), (cw, ch) = CLIPS["crop"], CLIPS["size"]
                q0 = ((np.float32(sp["quad"]) - [cx0, cy0]) * [cw / (cx1 - cx0), ch / (cy1 - cy0)]).astype(np.float32)
                after = cv2.resize(cv2.imread(str(ROOT / "assets/gen/comps" / sp["after"] /
                                                  f"{PICKS[sp['after']]}_locked.png"))[cy0:cy1, cx0:cx1],
                                   (cw, ch), interpolation=cv2.INTER_AREA)
                Qs, pres, face, nreg = static_track(frames, q0, after)
                mid = np.zeros(base.shape[:2], np.uint8)
                cv2.fillConvexPoly(mid, (q0.mean(0) + (q0 - q0.mean(0)) * 0.6).astype(np.int32), 255)
                board = np.median(cv2.cvtColor(after, cv2.COLOR_BGR2LAB).astype(np.float32)[mid > 0], axis=0)
                aspect = (np.linalg.norm(q0[1] - q0[0]) + np.linalg.norm(q0[2] - q0[3])) / \
                         (np.linalg.norm(q0[3] - q0[0]) + np.linalg.norm(q0[2] - q0[1]))
                drift = np.linalg.norm(Qs[:, 0] - q0[0], axis=1)
                stats = {"word": p["word"], "static": p["static"], "board_px": round(size(q0) * 2, 1),
                         "present": int((pres > 0.5).sum()), "frames": n, "registered": nreg,
                         "drift_px_max": round(float(drift.max()), 2)}
                print(take, json.dumps(stats), flush=True)
                tracks.append({"p": p, "Q": Qs, "det": np.zeros(n, bool), "sigma": edge_sigma(base, q0),
                               "stats": stats, "fade": pres, "board": board, "base": None, "face": face,
                               "static": True, "alpha": word_alpha(p["word"], aspect, font, sp.get("margin", CFG["margin"]))})
                continue
            det = link(cands, p["seed"], n, claimed)
            r, q0 = reference(frames, det, p.get("ref"))
            Q, flags = register(frames, det, r, q0)
            Qs = fill_smooth(Q)
            sig = edge_sigma(frames[r], q0)
            vis = ~np.isnan(Qs[:, 0, 0])
            a0 = cv2.contourArea(q0)
            clean = [t for t in range(n) if det[t] is not None and vis[t] and rectangular(det[t]["q"], 15.0, 1.15)
                     and abs(det[t]["area"] / a0 - 1) < 0.15]
            errs = [float(np.linalg.norm(Qs[t] - order(det[t]["q"]), axis=1).max()) for t in clean]
            jerk = np.linalg.norm(np.diff(Qs[vis], n=2, axis=0), axis=2) if vis.sum() > 2 else np.zeros(1)
            stats = {"word": p["word"], "ref": r, "board_px": round(size(q0) * 2, 1), "edge_sigma_px": round(sig, 2),
                     "visible": int(vis.sum()), "detected": int(flags[:, 0].sum()), "chained": int(flags[:, 2].sum()), "snapped": int(flags[:, 3].sum()), "registered": int(flags[:, 1].sum()),
                     "clean_detections": len(clean), "corner_err_px_median": round(float(np.median(errs)), 2) if errs else None,
                     "corner_err_px_p95": round(float(np.percentile(errs, 95)), 2) if errs else None,
                     "corner_jerk_px_p95": round(float(np.percentile(jerk, 95)), 3)}
            print(take, json.dumps(stats), flush=True)
            aspect = (np.linalg.norm(q0[1] - q0[0]) + np.linalg.norm(q0[2] - q0[3])) / \
                     (np.linalg.norm(q0[3] - q0[0]) + np.linalg.norm(q0[2] - q0[1]))
            fade = np.zeros(n, np.float32)       # the word comes and goes over 3 frames where a track starts or ends
            vis = ~np.isnan(Qs[:, 0, 0])
            for t in range(n):
                if vis[t]:
                    run = [u for u in range(t - 3, t + 4) if 0 <= u < n]
                    edge = min([abs(u - t) for u in run if not vis[u]] + [4])
                    fade[t] = min(1.0, edge / 4)
            mid = np.zeros(base.shape[:2], np.uint8)
            cv2.fillConvexPoly(mid, (q0.mean(0) + (q0 - q0.mean(0)) * 0.6).astype(np.int32), 255)
            board = np.median(cv2.cvtColor(frames[r], cv2.COLOR_BGR2LAB).astype(np.float32)[mid > 0], axis=0)
            tracks.append({"p": p, "Q": Qs, "det": flags[:, 0], "sigma": sig, "stats": stats, "fade": fade, "board": board,
                           "base": base, "static": False,
                           "alpha": word_alpha(p["word"], aspect, font, CFG["margin"], lines=p.get("lines"))})
        out = []
        for t, f in enumerate(frames):
            img = f.astype(np.float32)
            live = [k for k in tracks if not np.isnan(k["Q"][t, 0, 0])]
            # nearer first: what is carried before what stays on the set; detected whole, then larger
            live.sort(key=lambda k: (not k["static"], k["det"][t], cv2.contourArea(k["Q"][t])), reverse=True)
            cover = np.zeros(f.shape[:2], np.float32)
            for k in live:
                q = k["Q"][t]
                a = warp_alpha(k["alpha"], q, f.shape)
                if k["sigma"] > 0.3:
                    a = cv2.GaussianBlur(a, (0, 0), k["sigma"])
                nb = [k["Q"][u].mean(0) for u in (t - 1, t + 1) if 0 <= u < n and not np.isnan(k["Q"][u, 0, 0])]
                if len(nb) == 2 and not k["static"]:
                    a = motion_blur(a, (nb[1] - nb[0]) / 2, k["p"].get("shutter", CFG["shutter"]))
                poly = np.zeros(f.shape[:2], np.uint8)
                cv2.fillConvexPoly(poly, np.round(q * 16).astype(np.int32), 255, cv2.LINE_AA, 4)
                a = a * paint_mask(f, k["base"], q, k["board"], k["face"][t] if k["static"] else None) * \
                    (1 - cover) * k["fade"][t]
                img *= (1 - a * (1 - CFG["ink"]))[..., None]
                cover = np.maximum(cover, poly.astype(np.float32) / 255)
            out.append(img.clip(0, 255).astype(np.uint8))
        dest = src.with_name(f"{take}_placards.mp4")
        write(out, dest, FPS)
        json.dump({"take": take, "source": str(src.relative_to(ROOT)), "fps": FPS,
                   "placards": [{**k["stats"], "seed": k["p"].get("seed"),
                                 "corners": [None if np.isnan(q[0, 0]) else np.round(q, 2).tolist() for q in k["Q"]]}
                                for k in tracks]},
                  open(dest.with_suffix(".json"), "w"))
        # review: zoomed crops around each board, before over after, at 8 frames where it shows
        rows = []
        for k in tracks:
            vis = np.nonzero(~np.isnan(k["Q"][:, 0, 0]))[0]
            if not len(vis):
                continue
            tiles = []
            for t in vis[np.linspace(0, len(vis) - 1, 8).round().astype(int)]:
                c = k["Q"][t].mean(0)
                s = int(max(size(k["Q"][t]) * 2.2, 40))
                x0, y0 = int(max(c[0] - s, 0)), int(max(c[1] - s, 0))
                pair = [cv2.resize(im[y0:y0 + 2 * s, x0:x0 + 2 * s], (180, 180), interpolation=cv2.INTER_CUBIC)
                        for im in (frames[t], out[t])]
                tile = np.vstack(pair)
                cv2.putText(tile, f"{k['p']['word']} {t}", (4, 14), 0, 0.42, (0, 255, 255), 1, cv2.LINE_AA)
                tiles.append(tile)
            rows.append(np.hstack(tiles))
        (ROOT / "review/m4").mkdir(parents=True, exist_ok=True)
        cv2.imwrite(str(ROOT / f"review/m4/placards_{take}.jpg"), np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 88])
        x0, y0, x1, y1 = zoom_crop(frames, tracks)
        zdir = ROOT / "renders/m4_tests"
        zdir.mkdir(parents=True, exist_ok=True)
        zw, zh = (x1 - x0) * 2 // 2 * 2, (y1 - y0) * 2 // 2 * 2
        write([cv2.resize(np.vstack([a[y0:y1, x0:x1], b[y0:y1, x0:x1]]), (zw, zh * 2), interpolation=cv2.INTER_CUBIC)
               for a, b in zip(frames, out)], zdir / f"placards_{take}_zoom.mp4", FPS)
        print(f"{take}: {dest.relative_to(ROOT)}; review/m4/placards_{take}.jpg; renders/m4_tests/placards_{take}_zoom.mp4")


if __name__ == "__main__":
    main()
