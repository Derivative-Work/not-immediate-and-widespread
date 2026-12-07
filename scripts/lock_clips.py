"""M3: hold every frame of a clip to its composite (decisions 13 and 15). LTX keeps the camera nearly still, but not
quite (free clips drift by several pixels), and the edit lays each clip under the plate's own hall: any drift would
slide the stage against the arch. Each frame is aligned to the clip's input (the picked composite, cropped and
scaled as config/clips.json says) by SIFT matches on the hall around the stage (outside the dilated stage mask, above
the audience's heads) and a RANSAC similarity (shift, scale, a hair of rotation); a frame with too few matches keeps
the previous frame's alignment. The hall's light is measured too: LTX brightens and dims the whole picture a little
(an entrance after a blackout starts dark), so <take>_locked.json gives, per frame, the hall's brightness relative to
the composite's (per channel, BGR→RGB, smoothed over 7 frames), for the edit to light the plate's hall the same way.
Outputs assets/gen/clips/<id>/<take>_locked.mp4 (x264 CRF 12), the .json, and a check sheet review/m3/<take>.jpg:
six frames of the stage, and the frame-by-frame shift and hall difference. 'spill' flags a performer who leaves the
stage (the plate's hall would cut them in half): the largest share of a ring of hall just outside the stage mask that
differs from the composite by more than 40/255 once the hall light is evened out (frames lit under half are skipped). 'cover' flags something that passes in front of the camera (LTX sometimes
wipes back to its last frame that way): the largest share of the stage that differs from the composite by more than
50/255 in one frame. Existing outputs are skipped.
Usage: .venv/bin/python -I scripts/lock_clips.py [<id> ...] [--force]   (CPU; no GPU)
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from clips import geometry  # noqa: E402
from lock_plate import stage_mask  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
CFG = json.load(open(ROOT / "config/clips.json"))
PICKS = json.load(open(ROOT / "config/picks.json"))["stills"]
PLATE = json.load(open(ROOT / "config/plate.json"))
OUT = ROOT / "assets/gen/clips"
PLATE_HW = (1440, 2560)


def masks(crop, size):
    """The stage, the hall (for alignment) and the ring just outside the stage (for spill), in the clip's pixels."""
    x0, y0, x1, y1 = crop
    W, H = size
    stage = cv2.resize(stage_mask(PLATE_HW)[y0:y1, x0:x1], (W, H), interpolation=cv2.INTER_NEAREST)
    hall = cv2.bitwise_not(cv2.dilate(stage, np.ones((25, 25), np.uint8)))
    hall[max(0, int((PLATE_HW[0] * 0.64 - y0) * H / (y1 - y0))):] = 0
    ring = cv2.dilate(stage, np.ones((41, 41), np.uint8)) & ~cv2.dilate(stage, np.ones((9, 9), np.uint8))
    return stage, hall, ring


def spill(frames, ref, ring, gain):
    """The largest share of the ring that changed, per frame, after evening out the light."""
    r = ref[ring > 0].astype(np.float32)
    worst = 0.0
    for f, g in zip(frames, gain):
        if min(g) < 0.5:  # too dark to tell (an entrance after a blackout)
            continue
        px = f[ring > 0].astype(np.float32) / np.float32(g[::-1])
        worst = max(worst, float((np.abs(px - r).mean(1) > 40).mean()))
    return worst


def read(path):
    cap = cv2.VideoCapture(str(path))
    frames = []
    while True:
        ok, f = cap.read()
        if not ok:
            return frames
        frames.append(f)


def lock(take, ref, hall):
    sift = cv2.SIFT_create(3000)
    kr, dr = sift.detectAndCompute(cv2.cvtColor(ref, cv2.COLOR_BGR2GRAY), hall)
    bf = cv2.BFMatcher()
    frames, out, stats = read(take), [], []
    h, w = ref.shape[:2]
    M = np.float32([[1, 0, 0], [0, 1, 0]])
    for f in frames:
        kf, df = sift.detectAndCompute(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), hall)
        n = 0
        if df is not None and len(kf) >= 8:
            good = [m for m, n2 in bf.knnMatch(df, dr, k=2) if m.distance < 0.75 * n2.distance]
            if len(good) >= 12:
                src = np.float32([kf[m.queryIdx].pt for m in good])
                dst = np.float32([kr[m.trainIdx].pt for m in good])
                A, inl = cv2.estimateAffinePartial2D(src, dst, method=cv2.RANSAC, ransacReprojThreshold=2.0)
                if A is not None and inl.sum() >= 12:
                    M, n = A.astype(np.float32), int(inl.sum())
        out.append(cv2.warpAffine(f, M, (w, h), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE))
        corners = np.float32([[0, 0], [w, 0], [0, h], [w, h]])
        moved = np.abs(cv2.transform(corners[None], M)[0] - corners).max()
        stats.append((n, float(moved), float(cv2.absdiff(f, ref).mean(2)[hall > 0].mean()),
                      float(cv2.absdiff(out[-1], ref).mean(2)[hall > 0].mean())))
    return out, stats


def hall_gain(frames, ref, hall):
    """Each frame's hall brightness over the composite's, per channel (RGB), smoothed."""
    r = ref[hall > 0].reshape(-1, 3).astype(np.float64).mean(0)
    g = np.array([f[hall > 0].reshape(-1, 3).astype(np.float64).mean(0) / r for f in frames])
    k = np.ones(7) / 7
    g = np.stack([np.convolve(np.pad(g[:, c], 3, mode="edge"), k, mode="valid") for c in range(3)], 1)
    return g[:, ::-1].round(4).tolist()


def cover(frames, ref, stage, gain):
    """The largest share of the stage that changed in one frame."""
    r = ref[stage > 0].astype(np.float32)
    worst = 0.0
    for f, g in zip(frames, gain):
        if min(g) < 0.5:
            continue
        px = f[stage > 0].astype(np.float32) / np.float32(g[::-1])
        worst = max(worst, float((np.abs(px - r).mean(1) > 50).mean()))
    return worst


def write(frames, dest, fps):
    h, w = frames[0].shape[:2]
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}",
                          "-r", str(fps), "-i", "-", "-c:v", "libx264", "-crf", "12", "-preset", "slow",
                          "-pix_fmt", "yuv420p", str(dest)], stdin=subprocess.PIPE)
    for f in frames:
        p.stdin.write(f.tobytes())
    p.stdin.close()
    if p.wait():
        raise RuntimeError(f"ffmpeg failed on {dest}")


def sheet(frames, stats, stage, dest, title):
    ys, xs = np.nonzero(stage)
    y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
    idx = np.linspace(0, len(frames) - 1, 6).round().astype(int)
    tiles = []
    for i in idx:
        t = cv2.resize(frames[i][y0:y1, x0:x1], (480, int(480 * (y1 - y0) / (x1 - x0))), interpolation=cv2.INTER_AREA)
        cv2.putText(t, f"{i}", (6, 22), 0, 0.6, (0, 255, 255), 2, cv2.LINE_AA)
        tiles.append(t)
    grid = np.vstack([np.hstack(tiles[:3]), np.hstack(tiles[3:])])
    plot = np.full((120, grid.shape[1], 3), 24, np.uint8)
    n = len(stats)
    for col, k, scale in (((0, 200, 255), 1, 6), ((80, 80, 255), 2, 6), ((80, 255, 80), 3, 6)):
        pts = np.int32([[int(i * (grid.shape[1] - 1) / max(n - 1, 1)), 110 - min(100, int(s[k] * scale))]
                        for i, s in enumerate(stats)])
        cv2.polylines(plot, [pts], False, col, 1, cv2.LINE_AA)
    cv2.putText(plot, f"{title}   shift px (orange), hall diff before (red) / after (green), x6", (8, 18), 0, 0.5,
                (220, 220, 220), 1, cv2.LINE_AA)
    cv2.imwrite(str(dest), np.vstack([grid, plot]), [cv2.IMWRITE_JPEG_QUALITY, 85])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ids", nargs="*")
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args()
    (ROOT / "review/m3").mkdir(parents=True, exist_ok=True)
    for cid in a.ids or [k for k, v in CFG["clips"].items() if not v.get("test") and not v.get("retired")]:
        c = CFG["clips"][cid]
        crop, size, name = geometry(c)
        stage, hall, ring = masks(crop, size)
        ref = cv2.imread(str(OUT / "_inputs" / name))
        for take in sorted((OUT / cid).glob(f"{cid}_s*.mp4")):
            if take.stem.endswith(("_locked", "_placards")):   # outputs, not takes (scripts/placards.py)
                continue
            dest = take.with_name(f"{take.stem}_locked.mp4")
            if dest.exists() and not a.force:
                continue
            frames, stats = lock(take, ref, hall)
            write(frames, dest, CFG["fps"])
            gain = hall_gain(frames, ref, hall)
            sp = spill(frames, ref, ring, gain)
            cv_ = cover(frames, ref, stage, gain)
            dest.with_suffix(".json").write_text(json.dumps({"take": take.name, "frames": len(frames), "fps": CFG["fps"],
                                                             "crop": crop, "spill": round(sp, 4), "cover": round(cv_, 4), "hall_gain_rgb": gain}) + "\n")
            s = np.array(stats)
            first_last = (cv2.absdiff(frames[0], ref).mean(2)[stage > 0].mean(),
                          cv2.absdiff(frames[-1], ref).mean(2)[stage > 0].mean())
            motion = max(cv2.absdiff(f, ref).mean(2)[stage > 0].mean() for f in frames)
            print(f"{take.stem}: {len(frames)} frames; inliers median {np.median(s[:, 0]):.0f} (min {s[:, 0].min():.0f}); "
                  f"shift max {s[:, 1].max():.1f} px; hall diff max {s[:, 2].max():.1f} → {s[:, 3].max():.1f}; stage "
                  f"vs composite: first {first_last[0]:.1f}, last {first_last[1]:.1f}, most {motion:.1f}; hall light "
                  f"{min(min(x) for x in gain):.2f}–{max(max(x) for x in gain):.2f}; spill {sp:.1%}"
                  f"{' (FLAG)' if sp > 0.01 else ''}; cover {cv_:.0%}{' (FLAG)' if cv_ > 0.3 else ''} "
                  f"→ {dest.relative_to(ROOT)}", flush=True)
            sheet(frames, stats, stage, ROOT / "review/m3" / f"{take.stem}.jpg", take.stem)


if __name__ == "__main__":
    main()
