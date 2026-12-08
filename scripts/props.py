"""M4: props on cue, set in code over the clips (config/props.json; decisions 14, 23, 25). Rendered at plate resolution
(the clips are 1280x704 and scaled up by the edit, so words painted into them would blur), as a transparent video per
take, frame for frame the take, which Clips.tsx plays over the take at the take's own speed, so it pushes in and
crossfades with it.
Two kinds:
- 'cutout': an M1 cut-out at plate scale, graded to the stage light, with any words on its tag or label set in the
  company's type, and a soft contact shadow. It may move to song time ('motion'): lowered from the flies on a fishing
  line in jerks and hauled back up, or dropped and bounced on it, swinging from the line's anchor; or slid on from a
  wing.
- 'chalk': words (or 'stroke' lines) chalked on a board, each with its own times: written ('from', over 'draw_s',
  top to bottom, as if chalked) and rubbed out ('until', over 'wipe_s', left to right, leaving a smudge). With a dark
  colour, little 'grain' and a 'squash' (the height kept, as a fraction), it is also lettering painted on a flat
  that lies on the floor, foreshortened.
When: song time, through the edit. Each take's place in the edit (when it starts, at what rate) is worked out as
Clips.tsx place() does it (placements(), below), so a take frame has a song time. A prop names the shots it is in
('shots'); 'show' [from, to] (song s) bounds it. The first prop (rsa3072) gives its takes and the frame it appears
on directly ('takes', 'from', 'fade').
What stands in front of it: a pixel of the take that differs from the take's own median over all its frames (the set
stays put; people pass) by more than 'diff', cleaned and grown a little, is someone moving. 'occlude' says which of
them are in front: those connected to the 'front' band (plate pixels; the floor before the prop), so that someone
behind it never hides it; or 'all' of them (a board at the back, or the swap where only the stagehand moves); or
none (null: a prop hung above everyone's heads). 'front_static' polygons (plate pixels) are always in front: the
valance, behind which a line runs up into the flies; a name refers to the config's 'shapes'.
Outputs assets/gen/clips/<id>/<take>_<prop>.webm (VP9 with alpha), <take>_<prop>.json (the box in plate pixels),
and review/m4/props_<prop>_<take>.jpg (before over after, eight frames, zoomed). CPU only.
Usage: .venv/bin/python -I scripts/props.py [prop ...]
"""
import json
import math
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).parent))
from lock_clips import read  # noqa: E402
from quads import order  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
CFG = json.load(open(ROOT / "config/props.json"))
CLIPS = json.load(open(ROOT / "config/clips.json"))
EDIT = json.load(open(ROOT / "config/edit.json"))
MAP = json.load(open(ROOT / "timing/map.json"))
LOOK = json.load(open(ROOT / "config/look.json"))
FPS = 30
XF = 6                                    # Clips.tsx's crossfade, frames
PRE_F = math.floor(LOOK["audio"]["song_at_s"] * FPS + 0.5)   # config.ts PRE_F: song time 0 on the nearest frame
SEEDS = json.load(open(ROOT / "config/seeds.json"))


def jround(x):
    """JavaScript's Math.round."""
    return math.floor(x + 0.5)


def take_frames(take):
    cid = take.rsplit("_s", 1)[0]
    return json.load(open(ROOT / "assets/gen/clips" / cid / f"{take}_locked.json"))["frames"]


def place(items, start, end):
    """Clips.tsx place(), in Python: [(take, from_frame, rate, n)] in composition frames."""
    its = [{"take": i} if isinstance(i, str) else i for i in items]
    out = []

    def fit(run, t0, t1):
        if not run or t1 <= t0:
            return
        sf = PRE_F + jround(t0 * FPS)
        sn = jround(t1 * FPS) - jround(t0 * FPS)
        total = sum(take_frames(r["take"]) for r in run) - XF * (len(run) - 1)
        rate = total / sn
        c = 0
        for r in run:
            n = take_frames(r["take"])
            out.append((r["take"], sf + jround(c / rate), rate, n))
            c += n - XF

    cursor, run = start, []
    for it in its:
        if "at" not in it:
            run.append(it)
            continue
        fit(run, cursor, it["at"] + XF / FPS)
        run = []
        rate = it.get("rate", 1)
        n = take_frames(it["take"])
        out.append((it["take"], PRE_F + jround(it["at"] * FPS), rate, n))
        cursor = it["at"] + (n - XF) / rate / FPS
    fit(run, cursor, end)
    return out


def placements():
    """Every take in the edit: {take: (song time of its frame 0, rate, shots)}."""
    out = {}
    for sid, shot in EDIT["shots"].items():
        if not shot.get("clips"):
            continue
        s = MAP["shots"][sid]
        for take, frm, rate, n in place(shot["clips"], s["start"], s["end"]):
            t0 = (frm - PRE_F) / FPS
            if take in out and abs(out[take][0] - t0) > 1e-6:
                raise SystemExit(f"{take} is placed twice at different times")
            out.setdefault(take, [t0, rate, []])[2].append(sid)
    return out


def prop_takes(p, where=None):
    """The takes a prop is drawn on: its 'takes', or every take in its 'shots' whose time overlaps its 'show'."""
    if "takes" in p:
        return list(p["takes"])
    where = where or placements()
    lo, hi = p.get("show", [-1e9, 1e9])
    out = []
    for take, (t0, rate, shots) in where.items():
        t1 = t0 + take_frames(take) / rate / FPS
        if set(shots) & set(p["shots"]) and t1 > lo and t0 < hi:
            out.append(take)
    return out


def tag_quad(rgba, lmin=185, bmin=134):
    """The cut-out's paper tag or label: its largest pale, opaque region (warm, unless bmin is 0), as a quad."""
    lab = cv2.cvtColor(rgba[..., :3], cv2.COLOR_BGR2LAB)
    m = ((lab[..., 0] > lmin) & (lab[..., 2] > bmin) & (rgba[..., 3] > 200)).astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    c = max(cs, key=cv2.contourArea)
    return order(cv2.boxPoints(cv2.minAreaRect(c)).astype(np.float32))


def words_alpha(lines, w, h, margin, top, font, sizes=None):
    """The lines, centred and as large as fit, in a w x h box below its 'top' fraction; 0-1, at 4x then reduced.
    'sizes' weights each line's size (e.g. [0.5, 1]: a small line over a large one)."""
    k = 4
    W, H = w * k, h * k
    sizes = sizes or [1] * len(lines)
    x0, x1 = W * margin, W * (1 - margin)
    y0, y1 = H * max(top, margin), H * (1 - margin)
    size = int(H)
    while size > 4:
        fs = [ImageFont.truetype(str(font), max(4, int(size * s))) for s in sizes]
        boxes = [f.getbbox(t) for f, t in zip(fs, lines)]
        lhs = [b[3] - b[1] for b in boxes]
        gap = max(lhs) * 0.25
        if max(b[2] - b[0] for b in boxes) <= x1 - x0 and sum(lhs) + gap * (len(lines) - 1) <= y1 - y0:
            break
        size -= 2
    img = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(img)
    y = y0 + (y1 - y0 - sum(lhs) - gap * (len(lines) - 1)) / 2
    for f, t, b, lh in zip(fs, lines, boxes, lhs):
        d.text(((W - (b[2] - b[0])) / 2 - b[0], y - b[1]), t, font=f, fill=255)
        y += lh + gap
    return cv2.resize(np.asarray(img, np.float32) / 255, (w, h), interpolation=cv2.INTER_AREA)


def build_cutout(p):
    """The prop at rest at plate scale: BGRA float (0-1) and its top-left in plate pixels; the hang points (its
    'hang' fraction of the cut-out, or a list of them for a prop on two lines; plate pixels) for a hung prop."""
    cut = cv2.imread(str(ROOT / "assets/gen/cutouts" / f"{p['cutout']}.png"), cv2.IMREAD_UNCHANGED).astype(np.float32)
    if p.get("flip"):
        cut = cut[:, ::-1].copy()
    g = p["grade"]
    cut[..., :3] = np.clip(cut[..., :3] * np.float32(g["gain_bgr"]) * g["brightness"], 0, 255)
    if "tag" in p:
        t = p["tag"]
        if "quad" in t:                                   # given, as fractions of the cut-out (TL, TR, BR, BL)
            q = (np.float32(t["quad"]) * [cut.shape[1], cut.shape[0]]).astype(np.float32)
        else:
            q = tag_quad(cut.astype(np.uint8), t.get("lmin", 185), t.get("bmin", 134))
        tw = int(round((np.linalg.norm(q[1] - q[0]) + np.linalg.norm(q[2] - q[3])) / 2))
        th = int(round((np.linalg.norm(q[3] - q[0]) + np.linalg.norm(q[2] - q[1])) / 2))
        a = words_alpha(t["lines"], tw, th, t["margin"], t.get("top", 0), ROOT / CFG["font"], t.get("sizes"))
        M = cv2.getPerspectiveTransform(np.float32([[0, 0], [tw, 0], [tw, th], [0, th]]), q)
        a = cv2.warpPerspective(a, M, cut.shape[1::-1], flags=cv2.INTER_LINEAR)[..., None]
        cut[..., :3] = cut[..., :3] * (1 - a) + np.float32(t["ink"]) * a
    s = p["width"] / cut.shape[1]
    pw, ph = p["width"], int(round(cut.shape[0] * s))
    prop = cv2.resize(cut, (pw, ph), interpolation=cv2.INTER_AREA)
    prop = cv2.GaussianBlur(prop, (0, 0), 0.6)      # the camcorder's softness at plate scale
    bx, by = p["base"]
    pad = 8
    sw, sh, so = p.get("shadow", [0, 0, 0])
    x0 = int(np.floor(min(bx - pw / 2, bx - sw / 2))) - pad
    x1 = int(np.ceil(max(bx + pw / 2, bx + sw / 2))) + pad
    y0, y1 = by - ph - pad, by + sh + pad
    layer = np.zeros((y1 - y0, x1 - x0, 4), np.float32)
    if so:
        sh_a = np.zeros(layer.shape[:2], np.float32)
        cv2.ellipse(sh_a, (int(bx - x0), int(by - y0 - 2)), (sw // 2, sh // 2), 0, 0, 360, 1.0, -1)
        layer[..., 3] = cv2.GaussianBlur(sh_a, (0, 0), sh / 3) * so            # black, at the shadow's opacity
    px, py = int(round(bx - pw / 2)) - x0, by - ph - y0
    pa = prop[..., 3:] / 255
    region = layer[py:py + ph, px:px + pw]
    region[..., :3] = region[..., :3] * (1 - pa) + prop[..., :3] / 255 * pa
    region[..., 3:] = region[..., 3:] * (1 - pa) + pa
    hang = None
    if "hang" in p:
        pts = p["hang"] if isinstance(p["hang"][0], list) else [p["hang"]]
        hang = [(x0 + px + fx * pw, y0 + py + fy * ph) for fx, fy in pts]
    return layer, (x0, y0), hang


def ease(k, kind="inout"):
    k = min(max(k, 0.0), 1.0)
    if kind == "out":
        return 1 - (1 - k) ** 3
    return k * k * (3 - 2 * k)


def jerks(k, steps):
    """Hand over hand: 'steps' tugs, each eased, with a pause between."""
    k = min(max(k, 0.0), 1.0)
    if steps <= 1:
        return ease(k)
    i = min(int(k * steps), steps - 1)
    f = k * steps - i
    return (i + ease(min(f / 0.7, 1.0))) / steps


class Mover:
    """A cut-out's pose at a song time: where its hang point is and its swing angle, from 'motion'."""

    def __init__(self, p, hang):
        self.p, self.m, self.hang = p, p.get("motion", {}), hang

    def pose(self, t):
        """(dx, dy, angle in degrees about the hang point, visible 0-1)."""
        m = self.m
        dx = dy = ang = 0.0
        vis = 1.0
        lo, hi = self.p.get("show", [-1e9, 1e9])
        if t < lo or t > hi:
            return 0.0, 0.0, 0.0, 0.0
        if "lower" in m:
            lw = m["lower"]
            k = (t - lw["at"]) / lw["dur"]
            dy += (1 - jerks(k, lw.get("steps", 1))) * lw["from_dy"]
        if "raise" in m:
            r = m["raise"]
            k = (t - r["at"]) / r["dur"]
            dy += jerks(k, r.get("steps", 1)) * r["to_dy"]
        if "drop" in m:                                    # let go: it falls, and bounces on its line
            d = m["drop"]
            k = min(max((t - d["at"]) / d["dur"], 0.0), 1.0)
            f = (k / 0.7) ** 2 if k < 0.7 else 1 + d.get("bounce", 0.05) * math.sin(math.pi * (k - 0.7) / 0.3)
            dy += (1 - f) * d["from_dy"]
        if "slide" in m:
            sl = m["slide"]
            k = (t - sl["at"]) / sl["dur"]
            dx += (1 - ease(k, "out")) * sl["from_dx"]
            if k < 0:
                vis = 0.0
        if "swing" in m:
            sw = m["swing"]
            t0 = m["lower"]["at"] if "lower" in m else m["drop"]["at"] + m["drop"]["dur"] if "drop" in m else lo
            u = max(t - t0, 0.0)
            amp = sw["amp_deg"] * (math.exp(-u / sw["decay_s"]) * (1 - sw.get("floor", 0.3)) + sw.get("floor", 0.3))
            ang = amp * math.sin(2 * math.pi * u / sw["period_s"])
        return dx, dy, ang, vis


def chalk_layer(p):
    """A chalk prop's words: per word, its alpha at plate scale in the prop's rect (0-1), chalky."""
    x0, y0, x1, y1 = p["rect"]
    w, h = x1 - x0, y1 - y0
    sq, gr = p.get("squash", 1.0), p.get("grain", 0.45)     # foreshortening (lettering on a floor); chalk's grain
    rng = np.random.default_rng(SEEDS["main"])
    grain = cv2.GaussianBlur(rng.random((h, w)).astype(np.float32), (0, 0), 0.7)
    grain = np.clip((grain - grain.min()) / (np.ptp(grain) + 1e-6) * 1.4 - 0.1, 0, 1)
    words = []
    for wd in p["words"]:
        k = 4
        img = Image.new("L", (w * k, int(round(h / sq)) * k), 0)   # drawn upright, then squashed to the rect
        if "stroke" in wd:                                  # a chalk line: a strike-through, an underline
            pts = [((x - x0) * k, (y - y0) / sq * k) for x, y in wd["stroke"]]
            ImageDraw.Draw(img).line(pts, fill=255, width=int(wd["width"] * k), joint="curve")
        else:
            f = ImageFont.truetype(str(ROOT / CFG["font"]), int(wd["size"] * k))
            ImageDraw.Draw(img).text(((wd["x"] - x0) * k, (wd["y"] - y0) / sq * k), wd["text"], font=f, fill=255,
                                     anchor="ls")
        a = cv2.resize(np.asarray(img, np.float32) / 255, (w, h), interpolation=cv2.INTER_AREA)
        a = cv2.GaussianBlur(a, (0, 0), 0.5) * ((1 - gr) + gr * grain)
        ys, xs = np.nonzero(a > 0.05)
        words.append({**wd, "a": a, "bx": (xs.min(), xs.max()), "by": (ys.min(), ys.max())})
    return words


def chalk_frame(p, words, t):
    """The board's chalk at song time t: alpha 0-1 in the rect."""
    x0, y0, x1, y1 = p["rect"]
    w, h = x1 - x0, y1 - y0
    out = np.zeros((h, w), np.float32)
    X = np.arange(w)[None, :]
    Y = np.arange(h)[:, None]
    for wd in words:
        a = wd["a"]
        if "from" in wd and t < wd["from"]:
            continue
        if "from" in wd and wd.get("draw_s") and t < wd["from"] + wd["draw_s"]:
            k = (t - wd["from"]) / wd["draw_s"]
            ylim = wd["by"][0] + k * (wd["by"][1] - wd["by"][0] + 1)
            a = a * (Y < ylim)
        if "until" in wd and t >= wd["until"]:
            k = (t - wd["until"]) / max(wd.get("wipe_s", 0.01), 0.01)
            xlim = wd["bx"][0] + min(k, 1) * (wd["bx"][1] - wd["bx"][0] + 1)
            smudge = cv2.GaussianBlur(a, (0, 0), 3.0) * p.get("smudge", 0.2)
            a = np.where(X < xlim, smudge, a)
        out = np.maximum(out, a)
    return out


def occluders(frames, box, occ, mode):
    """Per frame, 0-1 at plate scale in the box: what stands in front (differs from the take's own median and is
    connected to the front band; or anything that differs, with mode 'all')."""
    (cx0, cy0, cx1, cy1), (cw, ch) = CLIPS["crop"], CLIPS["size"]
    s = cw / (cx1 - cx0)
    x0, y0, x1, y1 = box
    fx0, fy0, fx1, fy1 = occ.get("front", box)
    m = 4                                             # clip pixels of margin, for the blur and the warp
    ax0, ay0 = max(int((min(x0, fx0) - cx0) * s) - m, 0), max(int((min(y0, fy0) - cy0) * s) - m, 0)
    ax1, ay1 = min(int((max(x1, fx1) - cx0) * s) + m + 1, cw), min(int((max(y1, fy1) - cy0) * s) + m + 1, ch)
    band = np.zeros((ay1 - ay0, ax1 - ax0), bool)
    band[max(int((fy0 - cy0) * s) - ay0, 0):int((fy1 - cy0) * s) - ay0,
         max(int((fx0 - cx0) * s) - ax0, 0):int((fx1 - cx0) * s) - ax0] = True
    crops = np.stack([cv2.GaussianBlur(f[ay0:ay1, ax0:ax1], (3, 3), 0) for f in frames]).astype(np.float32)
    med = np.median(crops, axis=0)
    # plate pixel (X, Y) of the box -> crop pixel ((X - cx0) s - ax0, (Y - cy0) s - ay0)
    A = np.float32([[s, 0, (x0 - cx0) * s - ax0], [0, s, (y0 - cy0) * s - ay0]])
    ker_o = np.ones((2 * occ["open"] + 1,) * 2, np.uint8)
    ker_g = np.ones((2 * occ["grow"] + 1,) * 2, np.uint8)
    out = []
    for c in crops:
        d = (np.abs(c - med).max(2) > occ["diff"]).astype(np.uint8)
        d = cv2.dilate(cv2.morphologyEx(d, cv2.MORPH_OPEN, ker_o), ker_g)
        if mode != "all":
            k, lab = cv2.connectedComponents(d, connectivity=8)
            keep = np.zeros(k, bool)
            ids, cnt = np.unique(lab[band & (d > 0)], return_counts=True)
            keep[ids[cnt >= occ["front_min_px"]]] = True
            keep[0] = False
            d = keep[lab].astype(np.uint8)
        d = d.astype(np.float32)
        d = cv2.warpAffine(d, A, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP)
        out.append(cv2.GaussianBlur(d, (0, 0), 1.0).clip(0, 1))
    return out, (ax0, ay0, ax1, ay1), A


def static_front(p, box):
    """The 'front_static' polygons (always in front) as 0-1 in the box, feathered."""
    x0, y0, x1, y1 = box
    m = np.zeros((y1 - y0, x1 - x0), np.float32)
    for poly in p.get("front_static", []):
        poly = CFG["shapes"][poly] if isinstance(poly, str) else poly
        cv2.fillPoly(m, [np.int32(np.round(np.float32(poly) - [x0, y0]))], 1.0)
    return cv2.GaussianBlur(m, (0, 0), 1.2) if m.any() else m


class Renderer:
    """A prop's frames for one take: BGRA float (0-1) in a box that holds it on every frame of the take."""

    def __init__(self, p, take, where):
        self.p = p
        n = take_frames(take)
        if "takes" in p:                                   # take frames given directly (rsa3072)
            tp = p["takes"][take]
            start, fade = tp.get("from", 0), max(tp.get("fade", 1), 1)
            self.times = None
            self.vis = np.clip((np.arange(n) - start + 1) / fade, 0, 1) if start else np.ones(n)
        else:
            t0, rate, _ = where[take]
            self.times = t0 + np.arange(n) / rate / FPS
        self.kind = p.get("kind", "cutout")
        if self.kind == "chalk":
            self.words = chalk_layer(p)
            self.box = tuple(p["rect"])
            return
        self.layer, (lx, ly), self.hang = build_cutout(p)
        self.lx, self.ly = lx, ly
        self.mover = Mover(p, self.hang)
        lh, lw = self.layer.shape[:2]
        # the box: the union of the layer's corners and its line over every pose of this take
        pts = []
        for i in range(n):
            dx, dy, ang, vis = self.pose(i)
            if vis <= 0:
                continue
            corners = np.float32([[lx, ly], [lx + lw, ly], [lx + lw, ly + lh], [lx, ly + lh]])
            pts += list(self.transform(corners, dx, dy, ang))
            if "line" in p and self.hang:
                pts += [(hx + dx, p["line"]["top_y"]) for hx, _ in self.hang]
        if not pts:
            self.box = None
            return
        pts = np.float32(pts)
        x0, y0 = np.floor(pts.min(0)).astype(int) - 4
        x1, y1 = np.ceil(pts.max(0)).astype(int) + 4
        x1 += (x1 - x0) % 2
        y1 += (y1 - y0) % 2
        self.box = (int(x0), int(y0), int(x1), int(y1))

    def pose(self, i):
        if self.times is None:
            return 0.0, 0.0, 0.0, float(self.vis[i])
        return self.mover.pose(self.times[i])

    def transform(self, pts, dx, dy, ang):
        """Move by (dx, dy), then swing by ang about the line's anchor in the flies (a pendulum)."""
        pts = np.float32(pts).reshape(-1, 2) + [dx, dy]
        if ang and self.hang and "line" in self.p:
            c, s = math.cos(math.radians(ang)), math.sin(math.radians(ang))
            ax, ay = np.mean([hx for hx, _ in self.hang]) + dx, self.p["line"]["top_y"]
            q = pts - [ax, ay]
            pts = np.stack([q[:, 0] * c - q[:, 1] * s, q[:, 0] * s + q[:, 1] * c], 1) + [ax, ay]
        return pts

    def frame(self, i):
        x0, y0, x1, y1 = self.box
        w, h = x1 - x0, y1 - y0
        if self.kind == "chalk":
            t = self.times[i]
            lo, hi = self.p.get("show", [-1e9, 1e9])
            a = chalk_frame(self.p, self.words, t) if lo <= t <= hi else np.zeros((h, w), np.float32)
            col = np.float32(self.p["color_bgr"]) / 255
            return np.dstack([np.broadcast_to(col, (h, w, 3)), a])
        dx, dy, ang, vis = self.pose(i)
        out = np.zeros((h, w, 4), np.float32)
        if vis <= 0:
            return out
        src = np.float32([[self.lx, self.ly], [self.lx + 1, self.ly], [self.lx, self.ly + 1]])
        dst = self.transform(src, dx, dy, ang) - [x0, y0]
        M = cv2.getAffineTransform(np.float32(src - [self.lx, self.ly]), np.float32(dst))
        out = cv2.warpAffine(self.layer, M, (w, h), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
        if "line" in self.p and self.hang:
            L = self.p["line"]
            line = np.zeros((h, w), np.float32)            # one anti-aliased pixel, its weight the line's width
            for hp in self.hang:
                hx, hy = self.transform([hp], dx, dy, ang)[0] - [x0, y0]
                ax = hp[0] - x0 + dx                       # the anchor above stays over the rest position
                cv2.line(line, (int(round(ax * 4)), int(round((L["top_y"] - y0) * 4))), (int(round(hx * 4)), int(round(hy * 4))),
                         1.0, 1, cv2.LINE_AA, shift=2)
            la = (np.clip(line * L["width"], 0, 1) * L["opacity"])[..., None]
            col = np.float32(L["color_bgr"]) / 255
            pa = out[..., 3:]                              # the prop over its line (straight alpha)
            oa = pa + la * (1 - pa)
            out[..., :3] = np.where(oa > 0, (out[..., :3] * pa + col * la * (1 - pa)) / np.maximum(oa, 1e-6), 0)
            out[..., 3:] = oa
        out[..., 3] *= vis
        return out


def main():
    names = sys.argv[1:] or list(CFG["props"])
    where = placements()
    (ROOT / "review/m4").mkdir(parents=True, exist_ok=True)
    for name in names:
        p = CFG["props"][name]
        for take in prop_takes(p, where):
            cid = take.rsplit("_s", 1)[0]
            src = ROOT / "assets/gen/clips" / cid / f"{take}_locked.mp4"
            R = Renderer(p, take, where)
            if R.box is None:
                print(f"{take} {name}: not shown in this take", flush=True)
                continue
            frames = read(src)
            n = len(frames)
            x0, y0, x1, y1 = R.box
            w, h = x1 - x0, y1 - y0
            occ_cfg = p.get("occlude")
            mode = occ_cfg.get("mode", "band") if occ_cfg else None
            if occ_cfg and "takes" in p and p["takes"][take].get("all_front"):
                mode = "all"
            if mode:
                occ, abox, A = occluders(frames, R.box, occ_cfg, mode)
            else:
                occ = [np.zeros((h, w), np.float32)] * n
                occ_cfg2 = {"open": 0, "grow": 0, "diff": 255, "front_min_px": 1}
                _, abox, A = occluders(frames[:1], R.box, occ_cfg2, "all")
            front = static_front(p, R.box)
            dest = src.with_name(f"{take}_{name}.webm")
            ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{w}x{h}",
                                   "-r", str(FPS), "-i", "-", "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "0",
                                   "-crf", "16", "-auto-alt-ref", "0", "-row-mt", "1", str(dest)], stdin=subprocess.PIPE)
            outs, hidden, shown = [], [], 0
            for i in range(n):
                lay = R.frame(i)
                a0 = lay[..., 3] * (1 - front)
                a = a0 * (1 - occ[i])
                if a0.sum() > 0:
                    shown += 1
                    hidden.append(float((a0 * occ[i]).sum() / a0.sum()))
                fr = np.dstack([lay[..., :3] * 255, a * 255]).round().clip(0, 255).astype(np.uint8)
                ff.stdin.write(fr.tobytes())
                outs.append(fr)
            ff.stdin.close()
            if ff.wait():
                raise SystemExit(f"ffmpeg failed on {dest}")
            placed = [round(where[take][0], 4), round(where[take][1], 6)] if R.times is not None else None
            json.dump({"take": take, "prop": name, "box": [x0, y0, x1, y1], "frames": n, "placed": placed, "shown": shown},
                      open(dest.with_suffix(".json"), "w"))
            if not shown:                                 # never seen in this take (still in the flies): no overlay
                dest.unlink()
                print(f"{take} {name}: never shown; no overlay", flush=True)
                continue
            stats = {"frames": n, "shown": shown, "hidden_max": round(max(hidden), 3) if hidden else 0,
                     "hidden_frames_over_10pct": int(sum(v > 0.1 for v in hidden))}
            if R.times is not None:
                stats["song_s"] = [round(float(R.times[0]), 2), round(float(R.times[-1]), 2)]
            print(take, name, json.dumps(stats), flush=True)
            # review: the box from the take, scaled to plate pixels, before over after, eight frames, zoomed
            vis_frames = [i for i in range(n) if outs[i][..., 3].any()] or [0]
            tiles = []
            z = min(2.0, 400 / max(w, h))
            for i in np.linspace(vis_frames[0], vis_frames[-1], 8).round().astype(int):
                ax0, ay0, ax1, ay1 = abox
                base = cv2.warpAffine(frames[i][ay0:ay1, ax0:ax1], A, (w, h), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP)
                o = outs[i].astype(np.float32)
                al = o[..., 3:] / 255
                after = (base * (1 - al) + o[..., :3] * al).astype(np.uint8)
                pair = cv2.resize(np.vstack([base, after]), None, fx=z, fy=z, interpolation=cv2.INTER_CUBIC)
                label = f"{i}" + (f" {R.times[i]:.2f}s" if R.times is not None else "")
                cv2.putText(pair, label, (4, 14), 0, 0.45, (0, 255, 255), 1, cv2.LINE_AA)
                tiles.append(pair)
            cv2.imwrite(str(ROOT / f"review/m4/props_{name}_{take}.jpg"), np.hstack(tiles), [cv2.IMWRITE_JPEG_QUALITY, 90])
            print(f"{take}: {dest.relative_to(ROOT)}; review/m4/props_{name}_{take}.jpg", flush=True)


if __name__ == "__main__":
    main()
