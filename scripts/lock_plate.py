"""M2: lock the plate (brief: "the plate locked so the frame never moves"). A generated composite is aligned to the
picked hall plate (SIFT matches on the hall outside the stage, a RANSAC homography), then the plate's own pixels are
kept everywhere outside the stage mask: the walls, the bedsheet, the easel and the chairs never move between
composites, and the audience's heads are put back over the stage from the plate.

The masks are in config/plate.json, in the plate's pixels: "stage" (a polygon: the proscenium opening and the apron,
where the performers are), "keep" (polygons inside it that stay the plate's: the easel, the lamp stands, the heads in
front of the stage) and "feather" (px). Outputs assets/gen/comps/<item>/<stem>_locked.png and a check sheet
review/m2/<item>.jpg per take: the take, the locked still, and where they differ outside the stage (it should be
dark).
Usage: .venv/bin/python -I scripts/lock_plate.py <item> [<take stem> ...]   (CPU; no GPU)
"""
import json
import sys
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
CFG = json.load(open(ROOT / "config/plate.json"))
STILLS = ROOT / "assets/gen/stills"


def stage_mask(shape):
    stage = np.zeros(shape[:2], np.uint8)
    cv2.fillPoly(stage, [np.array(CFG["stage"], np.int32)], 255)
    for poly in CFG.get("keep", []):
        cv2.fillPoly(stage, [np.array(poly, np.int32)], 0)
    return stage


def align(take, plate, hall):
    sift = cv2.SIFT_create(6000)
    g1, g2 = (cv2.cvtColor(i, cv2.COLOR_BGR2GRAY) for i in (take, plate))
    k1, d1 = sift.detectAndCompute(g1, hall)
    k2, d2 = sift.detectAndCompute(g2, hall)
    good = [m for m, n in cv2.BFMatcher().knnMatch(d1, d2, k=2) if m.distance < 0.75 * n.distance]
    src = np.float32([k1[m.queryIdx].pt for m in good])
    dst = np.float32([k2[m.trainIdx].pt for m in good])
    H, inl = cv2.findHomography(src, dst, cv2.RANSAC, 3.0)
    inl = inl.ravel().astype(bool)
    err = np.linalg.norm(cv2.perspectiveTransform(src[inl][None], H)[0] - dst[inl], axis=1)
    return H, int(inl.sum()), len(good), float(np.median(err))


def main():
    item, stems = sys.argv[1], sys.argv[2:]
    plate = cv2.imread(str(STILLS / "plate_closed" / f"{CFG['plate']}.png"))
    h, w = plate.shape[:2]
    stage = stage_mask(plate.shape)
    hall = cv2.bitwise_not(cv2.dilate(stage, np.ones((41, 41), np.uint8)))
    hall[int(h * 0.64):] = 0  # the audience (FLUX may re-seat them) is left out of the alignment
    f = CFG["feather"] * 2 + 1
    m = (cv2.GaussianBlur(stage, (f, f), 0).astype(np.float32) / 255)[..., None]
    out_dir = ROOT / "assets/gen/comps" / item
    out_dir.mkdir(parents=True, exist_ok=True)
    (ROOT / "review/m2").mkdir(parents=True, exist_ok=True)
    takes = [STILLS / item / f"{s}.png" for s in stems] or sorted((STILLS / item).glob("*.png"))
    rows = []
    for p in takes:
        take = cv2.imread(str(p))
        if take.shape[:2] != (h, w):
            take = cv2.resize(take, (w, h), interpolation=cv2.INTER_LANCZOS4)
        H, n_in, n_good, err = align(take, plate, hall)
        warped = cv2.warpPerspective(take, H, (w, h), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
        locked = (plate * (1 - m) + warped * m).round().clip(0, 255).astype(np.uint8)
        dest = out_dir / f"{p.stem}_locked.png"
        cv2.imwrite(str(dest), locked)
        diff = cv2.absdiff(warped, plate).mean(axis=2)
        hall_diff = float(diff[hall > 0].mean())
        shift = float(np.abs(cv2.perspectiveTransform(np.float32([[[0, 0], [w, 0], [0, h], [w, h]]]), H)[0]
                             - np.float32([[0, 0], [w, 0], [0, h], [w, h]])).max())
        print(f"{p.stem}: {n_in}/{n_good} inliers, median error {err:.2f} px, corners moved up to {shift:.1f} px, "
              f"hall differs by {hall_diff:.1f}/255 on average → {dest.relative_to(ROOT)}", flush=True)
        heat = cv2.applyColorMap(np.clip(diff * 3, 0, 255).astype(np.uint8), cv2.COLORMAP_INFERNO)
        heat[stage > 0] //= 4
        tw = 960
        th = int(h * tw / w)
        row = np.hstack([cv2.resize(i, (tw, th), interpolation=cv2.INTER_AREA) for i in (take, locked, heat)])
        cv2.putText(row, p.stem, (10, 34), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 255, 255), 2, cv2.LINE_AA)
        rows.append(row)
    cv2.imwrite(str(ROOT / "review/m2" / f"{item}.jpg"), np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 86])


if __name__ == "__main__":
    main()
