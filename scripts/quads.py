"""Quad fitting for blank white boards in generated clips: copied unchanged from Ever Present's
scripts/screen_comp.py (lines 23-272: order, _white, _edge_quad, detect, rect_score, rectangular, _clean_quad,
refine_quad and their helpers; same author, MIT), where it finds a blank phone screen's corners from the straight
sides of its outline, so a corner hidden under a thumb is rebuilt from its two visible edges, and straightens the
fit onto the real edges (refine_quad). Used by scripts/placards.py. The sibling project is not modified.
"""
import cv2
import numpy as np


def order(pts):
    pts = np.array(pts, np.float32).reshape(4, 2)
    c = pts.mean(0)
    pts = pts[np.argsort(np.arctan2(pts[:, 1] - c[1], pts[:, 0] - c[0]))]
    return np.roll(pts, -int(np.argmin(pts.sum(1))), axis=0)          # TL, TR, BR, BL


def _white(bgr, v=205, s=45):
    hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)
    return ((hsv[..., 2] > v) & (hsv[..., 1] < s)).astype(np.uint8) * 255


def _side_line(dense, a, b):
    d = b - a
    L = float(np.linalg.norm(d))
    if L < 4:
        return None
    n = np.array([-d[1], d[0]]) / L
    t = ((dense - a) @ d) / (L * L)
    sel = dense[(np.abs((dense - a) @ n) < 2.5) & (t > 0.1) & (t < 0.9)]
    if len(sel) < 5:
        return a, d / L, L
    vx, vy, x0, y0 = cv2.fitLine(sel, cv2.DIST_HUBER, 0, 0.01, 0.01).ravel()
    return np.array([x0, y0]), np.array([vx, vy]), L


def _meet(l1, l2):
    (p1, d1, _), (p2, d2, _) = l1, l2
    A = np.array([d1, -d2]).T
    if abs(np.linalg.det(A)) < 1e-3:
        return None
    s = np.linalg.solve(A, p2 - p1)
    return p1 + s[0] * d1


def _edge_quad(hull):
    """The screen's quad from the straight sides of its outline. A hand over a corner cuts the outline into a
    pentagon (or more): four of its sides still lie on the true screen edges, one is the cut. Every choice of four
    sides (in order) is extended to full lines and intersected; the quad kept is the most rectangular one that covers
    the white region (area 0.97-1.4x of the hull) - so a hidden corner is rebuilt from its two visible edges."""
    hp = hull.reshape(-1, 2).astype(np.float32)
    seg = []
    for i in range(len(hp)):
        a, b = hp[i], hp[(i + 1) % len(hp)]
        k = max(2, int(np.linalg.norm(b - a) / 2))
        seg.append(a + (b - a) * np.linspace(0, 1, k, endpoint=False)[:, None])
    dense = np.concatenate(seg)
    harea = cv2.contourArea(hull)
    per = cv2.arcLength(hull, True)
    best, bscore = None, None
    from itertools import combinations
    for eps in (0.01, 0.015, 0.02, 0.03, 0.045):
        ap = cv2.approxPolyDP(hull, eps * per, True).reshape(-1, 2).astype(np.float32)
        k = len(ap)
        if k < 4 or k > 8:
            continue
        sides = [_side_line(dense, ap[i], ap[(i + 1) % k]) for i in range(k)]
        for combo in combinations(range(k), 4):
            ls = [sides[i] for i in combo]
            if any(l is None for l in ls):
                continue
            pts = [_meet(ls[i - 1], ls[i]) for i in range(4)]
            if any(p is None for p in pts):
                continue
            q = order(pts)
            if not cv2.isContourConvex(q.reshape(-1, 1, 2)):
                continue
            ar = cv2.contourArea(q) / max(harea, 1)
            if not 0.97 <= ar <= 1.4:
                continue
            dev, ratio = rect_score(q)
            score = dev + 60 * (ratio - 1) + 40 * (ar - 1)
            if bscore is None or score < bscore:
                best, bscore = q, score
    if best is None:
        return order(cv2.boxPoints(cv2.minAreaRect(hull)))
    return best


def detect(bgr, min_frac=0.002):
    m = cv2.morphologyEx(_white(bgr), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    h, w = m.shape
    best = max((c for c in cs if cv2.contourArea(c) >= min_frac * w * h), key=cv2.contourArea, default=None)
    if best is None:
        return None
    hull = cv2.convexHull(best)
    if cv2.contourArea(best) / max(cv2.contourArea(hull), 1) < 0.6:
        return None
    return _edge_quad(hull)


def _ring(shape, q, out=28, inn=6):
    a = np.zeros(shape[:2], np.uint8)
    cv2.fillConvexPoly(a, q.astype(np.int32), 255)
    big = cv2.dilate(a, np.ones((2 * out + 1, 2 * out + 1), np.uint8))
    small = cv2.erode(a, np.ones((2 * inn + 1, 2 * inn + 1), np.uint8))
    return cv2.subtract(big, small)


def _flow_H(g0, g1, q):
    pts = cv2.goodFeaturesToTrack(g0, 200, 0.01, 5, mask=_ring(g0.shape, q))
    if pts is None or len(pts) < 8:
        return None
    nxt, st, _ = cv2.calcOpticalFlowPyrLK(g0, g1, pts, None, winSize=(21, 21), maxLevel=3)
    ok = st.ravel() == 1
    if ok.sum() < 8:
        return None
    H, inl = cv2.findHomography(pts[ok], nxt[ok], cv2.RANSAC, 3.0)
    return H if H is not None and inl.sum() >= 8 else None


def _apply(H, q):
    return cv2.perspectiveTransform(q.reshape(-1, 1, 2).astype(np.float32), H).reshape(4, 2)


def rect_score(q):
    """How far a quad is from a projected rectangle: the largest interior-angle deviation from 90 degrees, and the
    largest opposite-side length ratio. A hand over one corner cuts the white region into a pentagon whose 4-point
    fit is skewed (one diagonal side): angles 60/120 and sides far apart."""
    ang = []
    for i in range(4):
        a, b, c = q[i - 1], q[i], q[(i + 1) % 4]
        u, v = a - b, c - b
        ang.append(np.degrees(np.arccos(np.clip(u @ v / (np.linalg.norm(u) * np.linalg.norm(v) + 1e-9), -1, 1))))
    L = [np.linalg.norm(q[(i + 1) % 4] - q[i]) for i in range(4)]
    ratio = max(max(L[0], L[2]) / max(min(L[0], L[2]), 1), max(L[1], L[3]) / max(min(L[1], L[3]), 1))
    return max(abs(x - 90) for x in ang), ratio


def rectangular(q, max_dev=22.0, max_ratio=1.3):
    dev, ratio = rect_score(q)
    return dev <= max_dev and ratio <= max_ratio


def _complete_unused(q):
    """A detection whose fourth corner is cut by a hand: rebuild each corner in turn from the other three
    (parallelogram completion; close enough to a projected rectangle at these sizes) and keep the most rectangular
    result. S24c's thumb covers the same corner in every frame, so no frame shows the whole screen."""
    if q is None or rectangular(q):
        return q
    best, score = None, None
    for i in range(4):
        c = q.copy()
        c[i] = q[(i - 1) % 4] + q[(i + 1) % 4] - q[(i + 2) % 4]
        c = order(c)
        dev, ratio = rect_score(c)
        if score is None or dev + 60 * (ratio - 1) < score:
            best, score = c, dev + 60 * (ratio - 1)
    return best if rectangular(best, 22.0, 1.15) else None


def _clean_quad(bgr, min_frac=0.002, rect=True):
    """The screen's exact corners when the whole screen is in view: the outline reduces to exactly four sides, is
    rectangular and solid (scripts/screen_check.py uses the same test). None otherwise. rect=False drops the
    rectangularity test for a screen seen at a steep angle (S16's terminal: never covered, but no frame of it passes
    as rectangular, so v3 anchored nothing and the flow drifted; production log 23)."""
    m = cv2.morphologyEx(_white(bgr), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    h, w = m.shape
    best = max((c for c in cs if cv2.contourArea(c) >= min_frac * w * h), key=cv2.contourArea, default=None)
    if best is None:
        return None
    hull = cv2.convexHull(best)
    if cv2.contourArea(best) / max(cv2.contourArea(hull), 1) < 0.9:
        return None
    ap = cv2.approxPolyDP(hull, 0.015 * cv2.arcLength(hull, True), True)
    if len(ap) != 4:
        return None
    q = _edge_quad(hull)
    if not rect:
        return q if cv2.isContourConvex(q.reshape(-1, 1, 2).astype(np.float32)) else None
    return q if rectangular(q, 22.0, 1.15) else None


def _support_line(P, a, nrm):
    """The screen edge among boundary points P near one side: the line that the most points lie on (within 1.5 px)
    while almost none lie outside it (by more than 3 px). Lines through the notch's lower edge or a finger fail, as
    the true edge lies outside them. Every pair of 80 evenly spaced points is tried (deterministic); the winner is
    refitted by least squares on its inliers."""
    S = P[np.linspace(0, len(P) - 1, min(80, len(P))).astype(int)]
    best, bs = None, None
    for i in range(len(S)):
        for j in range(i + 1, len(S)):
            d = S[j] - S[i]
            L = float(np.linalg.norm(d))
            if L < 8:
                continue
            n = np.array([-d[1], d[0]], np.float32) / L
            if n @ nrm < 0:
                n = -n
            if n @ nrm < 0.94:                                 # within 20 deg of the side's direction
                continue
            r = (P - S[i]) @ n
            sc_ = int((np.abs(r) < 1.5).sum()) - 5 * int((r > 3.0).sum())
            if bs is None or sc_ > bs:
                best, bs = (S[i], n), sc_
    if best is None:
        return None
    p0, n = best
    inl = P[np.abs((P - p0) @ n) < 1.5]
    if len(inl) < 5:
        return None
    vx, vy, x0, y0 = cv2.fitLine(inl, cv2.DIST_L2, 0, 0.01, 0.01).ravel()
    return np.array([x0, y0]), np.array([vx, vy]), len(inl)


def refine_quad(bgr, q):
    """Straighten a quad onto the screen's real edges (human, M5: screens "still askew the entire time they are
    visible"). The outline fit of _edge_quad works on the convex hull, whose sides can run along the notch, a rounded
    corner or a thumb, and the registration then carries that skew through the whole shot. Here the white region's
    boundary pixels near each side of q (away from the rounded corners, within 25 px) get a supporting-line fit
    (_support_line); the corners are the lines' intersections. Returns q unchanged if a side has too few points or
    a corner would move more than 12% of the screen's half-diagonal."""
    m = cv2.morphologyEx(_white(bgr), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    poly = np.zeros(m.shape, np.uint8)
    c = q.mean(0)
    cv2.fillConvexPoly(poly, (c + (q - c) * 1.08).astype(np.int32), 255)
    m = cv2.bitwise_and(m, poly)
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    if not cs:
        return q
    pts = max(cs, key=cv2.contourArea).reshape(-1, 2).astype(np.float32)
    size = float(np.linalg.norm(q - c, axis=1).mean())
    lines = []
    for i in range(4):
        a, b = q[i], q[(i + 1) % 4]
        d = b - a
        L = float(np.linalg.norm(d))
        u = d / L
        nrm = np.array([u[1], -u[0]], np.float32)
        if (c - a) @ nrm > 0:
            nrm = -nrm                                          # outward
        t = (pts - a) @ u / L
        r = (pts - a) @ nrm
        P = pts[(t > 0.1) & (t < 0.9) & (np.abs(r) < 25)]
        if len(P) < 0.08 * L:                                   # the notch can take the middle half of the top
            return q
        ln = _support_line(P, a, nrm)
        if ln is None:
            return q
        lines.append((ln[0], ln[1], L))
    new = [_meet(lines[i - 1], lines[i]) for i in range(4)]
    if any(p is None for p in new):
        return q
    new = order(np.array(new, np.float32))
    if np.linalg.norm(new - q, axis=1).max() > 0.12 * size:
        return q
    return new

