"""M4: cut the props out of their M1 stills (config/cutouts.json; decisions 14). GrabCut inside each object's
rectangle, seeded by each pixel's colour distance from the backdrop behind it (shadows discounted); every sizeable
connected part kept, holes filled, edges feathered; the result cropped to the object.
Outputs assets/gen/cutouts/<name>.png (RGBA) and review/m4/cutouts.jpg (each cut-out over a checkerboard).
Usage: .venv/bin/python -I scripts/cutouts.py [name ...]   (CPU)
"""
import json
import sys
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
CFG = json.load(open(ROOT / "config/cutouts.json"))
PICKS = json.load(open(ROOT / "config/picks.json"))["stills"]
OUT = ROOT / "assets/gen/cutouts"


def backdrop_dist(im, thresh, shadow):
    """Each pixel's colour distance (Lab) from the backdrop behind it. The backdrop (the studio sweep, or the table
    where it runs edge to edge) is first one colour per row, sampled at the still's outer 24 px columns; then, with
    what is clearly not backdrop masked out, it is inpainted across the frame at 256 px, which follows the sweep's
    uneven light. Pixels only darker than the backdrop (shadows) count 'shadow' times as far."""
    lab = cv2.cvtColor(cv2.GaussianBlur(im, (5, 5), 0), cv2.COLOR_BGR2LAB).astype(np.float32)
    h, w = lab.shape[:2]
    edge = np.concatenate([lab[:, :24], lab[:, -24:]], axis=1)
    row = cv2.GaussianBlur(np.median(edge, axis=1)[:, None, :], (1, 31), 0)
    obj = (np.linalg.norm(lab - row, axis=2) > thresh).astype(np.uint8) * 255
    small = cv2.resize(lab, (256, 256), interpolation=cv2.INTER_AREA).clip(0, 255).astype(np.uint8)
    hole = cv2.dilate(cv2.resize(obj, (256, 256), interpolation=cv2.INTER_NEAREST), np.ones((7, 7), np.uint8))
    bg = cv2.inpaint(small, hole, 9, cv2.INPAINT_TELEA)
    bg = cv2.GaussianBlur(cv2.resize(bg, (w, h), interpolation=cv2.INTER_CUBIC).astype(np.float32), (31, 31), 0)
    d = lab - bg
    d[..., 0] = np.where(d[..., 0] < 0, d[..., 0] * shadow, d[..., 0])
    return np.linalg.norm(d, axis=2)


def backdrop_seed(im, rect, thresh, shadow):
    """GrabCut's starting mask: outside the rectangle is background; inside, a pixel is probably the object if its
    distance from the backdrop is over thresh, surely if over three times that."""
    x0, y0, x1, y1 = rect
    dist = backdrop_dist(im, thresh, shadow)[y0:y1, x0:x1]
    mask = np.full(im.shape[:2], cv2.GC_BGD, np.uint8)
    inside = np.where(dist > thresh, cv2.GC_PR_FGD, cv2.GC_PR_BGD).astype(np.uint8)
    inside[dist > 3 * thresh] = cv2.GC_FGD
    mask[y0:y1, x0:x1] = inside
    return mask


def cut(im, rect, feather, thresh, shadow, init="backdrop", trim=None):
    bg, fg = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
    if init == "rect":   # GrabCut from the rectangle alone: better where the object is the backdrop's own grey
        x0, y0, x1, y1 = rect
        mask = np.zeros(im.shape[:2], np.uint8)
        cv2.grabCut(im, mask, (x0, y0, x1 - x0, y1 - y0), bg, fg, 8, cv2.GC_INIT_WITH_RECT)
    else:
        mask = backdrop_seed(im, rect, thresh, shadow)
        cv2.grabCut(im, mask, None, bg, fg, 8, cv2.GC_INIT_WITH_MASK)
    m = np.where((mask == cv2.GC_FGD) | (mask == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)
    if trim:   # grey on grey: GrabCut's colour model takes in backdrop the distance map tells apart
        m[backdrop_dist(im, thresh, shadow) <= trim] = 0
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))   # a stick behind its board, a tag on its string
    n, lab, stats, _ = cv2.connectedComponentsWithStats(m)
    if n > 1:   # every sizeable part: slivers of a neighbour inside the rectangle are dropped
        big = stats[1:, cv2.CC_STAT_AREA].max()
        m = np.isin(lab, [i for i in range(1, n) if stats[i, cv2.CC_STAT_AREA] >= 0.03 * big]).astype(np.uint8) * 255
    # fill holes (keep openings that touch the outside, like the padlock shackle, as they are)
    inv = cv2.bitwise_not(m)
    n, lab, stats, _ = cv2.connectedComponentsWithStats(inv)
    for i in range(1, n):
        x, y, w, h, a = stats[i]
        if a < 0.002 * m.size:
            m[lab == i] = 255
    k = feather * 2 + 1
    a = cv2.GaussianBlur(m, (k, k), 0)
    ys, xs = np.nonzero(m)
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    return np.dstack([im, a])[y0:y1, x0:x1]


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    names = sys.argv[1:] or list(CFG["objects"])
    tiles = []
    for name in names:
        o = CFG["objects"][name]
        im = cv2.imread(str(ROOT / "assets/gen/stills" / o["still"] / f"{PICKS[o['still']]}.png"))
        rgba = cut(im, o["rect"], CFG["feather"], o.get("thresh", CFG["thresh"]), o.get("shadow", CFG["shadow"]), o.get("init", "backdrop"), o.get("trim"))
        cv2.imwrite(str(OUT / f"{name}.png"), rgba)
        print(f"{name}: {rgba.shape[1]}x{rgba.shape[0]} from {PICKS[o['still']]}", flush=True)
        h, w = rgba.shape[:2]
        s = 300 / max(h, w)
        t = cv2.resize(rgba, (max(1, int(w * s)), max(1, int(h * s))), interpolation=cv2.INTER_AREA)
        board = np.indices((320, 320)).sum(0) // 16 % 2 * 60 + 120
        tile = np.dstack([board] * 3).astype(np.float32)
        th, tw = t.shape[:2]
        oy, ox = (320 - th) // 2, (320 - tw) // 2
        al = t[..., 3:4].astype(np.float32) / 255
        tile[oy:oy + th, ox:ox + tw] = tile[oy:oy + th, ox:ox + tw] * (1 - al) + t[..., :3] * al
        tile = tile.astype(np.uint8)
        cv2.putText(tile, name, (6, 18), 0, 0.5, (0, 255, 255), 1, cv2.LINE_AA)
        tiles.append(tile)
    while len(tiles) % 5:
        tiles.append(np.zeros_like(tiles[0]))
    (ROOT / "review/m4").mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(ROOT / "review/m4/cutouts.jpg"),
                np.vstack([np.hstack(tiles[i:i + 5]) for i in range(0, len(tiles), 5)]), [cv2.IMWRITE_JPEG_QUALITY, 85])


if __name__ == "__main__":
    main()
