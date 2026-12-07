"""M4: props on cue, set in code over the clips (config/props.json; decisions 14, 23). A prop is an M1 cut-out at
plate scale, graded to the stage light, with any words on it set in the company's type, and a soft contact shadow.
It is rendered at plate resolution (the clips are 1280x704 and scaled up by the edit, so words painted into them
would blur), as a transparent video per take, frame for frame the take, which Clips.tsx plays over the take at the
take's own speed, so it pushes in and crossfades with it.
What stands in front of it: a pixel of the take that differs from the take's own median over all its frames (the
trunk and the flat stay put; people pass) by more than 'diff', cleaned and grown a little, is someone moving. Only
those connected to the 'front' band (plate pixels: the trunk's front panel and the floor before it) are in front
of the prop and hide it; an Official raising a hand behind the trunk never reaches the band. A take with
'all_front' counts every one (the swap, where only the stagehand moves, and he is at the trunk). The prop may appear on a frame ('from', fading over 'fade' frames), e.g. as a stagehand's arm comes
up out of the trunk.
Outputs assets/gen/clips/<id>/<take>_<prop>.webm (VP9 with alpha), <take>_<prop>.json (the box in plate pixels),
and review/m4/props_<take>.jpg (before over after, eight frames, zoomed). CPU only.
Usage: .venv/bin/python -I scripts/props.py [prop ...]
"""
import json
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
FPS = 30


def tag_quad(rgba):
    """The cut-out's paper tag: its largest pale, warm, opaque region, as a quad (tl, tr, br, bl)."""
    lab = cv2.cvtColor(rgba[..., :3], cv2.COLOR_BGR2LAB)
    m = ((lab[..., 0] > 185) & (lab[..., 2] > 134) & (rgba[..., 3] > 200)).astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    c = max(cs, key=cv2.contourArea)
    return order(cv2.boxPoints(cv2.minAreaRect(c)).astype(np.float32))


def words_alpha(lines, w, h, margin, top, font):
    """The lines, centred and as large as fit, in a w x h box below its 'top' fraction; 0-1, at 4x then reduced."""
    k = 4
    W, H = w * k, h * k
    x0, x1 = W * margin, W * (1 - margin)
    y0, y1 = H * max(top, margin), H * (1 - margin)
    size = int(H)
    while size > 4:
        f = ImageFont.truetype(str(font), size)
        boxes = [f.getbbox(t) for t in lines]
        lh = max(b[3] - b[1] for b in boxes)
        gap = lh * 0.25
        if max(b[2] - b[0] for b in boxes) <= x1 - x0 and lh * len(lines) + gap * (len(lines) - 1) <= y1 - y0:
            break
        size -= 2
    img = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(img)
    total = lh * len(lines) + gap * (len(lines) - 1)
    y = y0 + (y1 - y0 - total) / 2
    for t, b in zip(lines, boxes):
        d.text(((W - (b[2] - b[0])) / 2 - b[0], y - b[1]), t, font=f, fill=255)
        y += lh + gap
    return cv2.resize(np.asarray(img, np.float32) / 255, (w, h), interpolation=cv2.INTER_AREA)


def build(p):
    """The prop's layer at plate scale: BGRA float (0-1) in its box, and the box [x0, y0, x1, y1] in plate pixels."""
    cut = cv2.imread(str(ROOT / "assets/gen/cutouts" / f"{p['cutout']}.png"), cv2.IMREAD_UNCHANGED).astype(np.float32)
    if p.get("flip"):
        cut = cut[:, ::-1].copy()
    g = p["grade"]
    cut[..., :3] = np.clip(cut[..., :3] * np.float32(g["gain_bgr"]) * g["brightness"], 0, 255)
    if "tag" in p:
        t = p["tag"]
        q = tag_quad(cut.astype(np.uint8))
        tw = int(round((np.linalg.norm(q[1] - q[0]) + np.linalg.norm(q[2] - q[3])) / 2))
        th = int(round((np.linalg.norm(q[3] - q[0]) + np.linalg.norm(q[2] - q[1])) / 2))
        a = words_alpha(t["lines"], tw, th, t["margin"], t.get("top", 0), ROOT / CFG["font"])
        M = cv2.getPerspectiveTransform(np.float32([[0, 0], [tw, 0], [tw, th], [0, th]]), q)
        a = cv2.warpPerspective(a, M, cut.shape[1::-1], flags=cv2.INTER_LINEAR)[..., None]
        cut[..., :3] = cut[..., :3] * (1 - a) + np.float32(t["ink"]) * a
    s = p["width"] / cut.shape[1]
    pw, ph = p["width"], int(round(cut.shape[0] * s))
    prop = cv2.resize(cut, (pw, ph), interpolation=cv2.INTER_AREA)
    prop = cv2.GaussianBlur(prop, (0, 0), 0.6)      # the camcorder's softness at plate scale
    bx, by = p["base"]
    sw, sh, so = p["shadow"]
    x0 = int(np.floor(min(bx - pw / 2, bx - sw / 2))) - 6
    x1 = int(np.ceil(max(bx + pw / 2, bx + sw / 2))) + 6
    y0, y1 = by - ph - 6, by + sh + 6
    x1 += (x1 - x0) % 2
    y1 += (y1 - y0) % 2
    layer = np.zeros((y1 - y0, x1 - x0, 4), np.float32)
    sh_a = np.zeros(layer.shape[:2], np.float32)
    cv2.ellipse(sh_a, (int(bx - x0), int(by - y0 - 2)), (sw // 2, sh // 2), 0, 0, 360, 1.0, -1)
    layer[..., 3] = cv2.GaussianBlur(sh_a, (0, 0), sh / 3) * so            # black, at the shadow's opacity
    px, py = int(round(bx - pw / 2)) - x0, by - ph - y0
    pa = prop[..., 3:] / 255
    region = layer[py:py + ph, px:px + pw]
    region[..., :3] = region[..., :3] * (1 - pa) + prop[..., :3] / 255 * pa
    region[..., 3:] = region[..., 3:] * (1 - pa) + pa
    return layer, (x0, y0, x1, y1)


def occluders(frames, box, occ, all_front=False):
    """Per frame, 0-1 at plate scale in the box: what stands in front (differs from the take's own median and is
    connected to the front band, or anything that differs, with 'all_front')."""
    (cx0, cy0, cx1, cy1), (cw, ch) = CLIPS["crop"], CLIPS["size"]
    s = cw / (cx1 - cx0)
    x0, y0, x1, y1 = box
    fx0, fy0, fx1, fy1 = occ["front"]
    m = 4                                             # clip pixels of margin, for the blur and the warp
    ax0, ay0 = int((min(x0, fx0) - cx0) * s) - m, int((min(y0, fy0) - cy0) * s) - m
    ax1, ay1 = int((max(x1, fx1) - cx0) * s) + m + 1, int((max(y1, fy1) - cy0) * s) + m + 1
    band = np.zeros((ay1 - ay0, ax1 - ax0), bool)
    band[int((fy0 - cy0) * s) - ay0:int((fy1 - cy0) * s) - ay0, int((fx0 - cx0) * s) - ax0:int((fx1 - cx0) * s) - ax0] = True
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
        if not all_front:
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


def main():
    names = sys.argv[1:] or list(CFG["props"])
    (ROOT / "review/m4").mkdir(parents=True, exist_ok=True)
    for name in names:
        p = CFG["props"][name]
        layer, box = build(p)
        x0, y0, x1, y1 = box
        for take, tp in p["takes"].items():
            cid = take.rsplit("_s", 1)[0]
            src = ROOT / "assets/gen/clips" / cid / f"{take}_locked.mp4"
            frames = read(src)
            n = len(frames)
            occ, abox, A = occluders(frames, box, p["occlude"], tp.get("all_front", False))
            start, fade = tp.get("from", 0), max(tp.get("fade", 1), 1)
            vis = np.clip((np.arange(n) - start + 1) / fade, 0, 1) if start else np.ones(n)
            dest = src.with_name(f"{take}_{name}.webm")
            w, h = x1 - x0, y1 - y0
            ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{w}x{h}",
                                   "-r", str(FPS), "-i", "-", "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "0",
                                   "-crf", "16", "-auto-alt-ref", "0", "-row-mt", "1", str(dest)], stdin=subprocess.PIPE)
            outs, hidden = [], []
            for t in range(n):
                a = layer[..., 3] * (1 - occ[t]) * vis[t]
                hidden.append(float((layer[..., 3] * occ[t]).sum() / max(layer[..., 3].sum(), 1e-6)) if vis[t] else 0.0)
                fr = np.dstack([layer[..., :3] * 255, a * 255]).round().clip(0, 255).astype(np.uint8)
                ff.stdin.write(fr.tobytes())
                outs.append(fr)
            ff.stdin.close()
            if ff.wait():
                raise SystemExit(f"ffmpeg failed on {dest}")
            json.dump({"take": take, "prop": name, "box": [x0, y0, x1, y1], "frames": n, "from": start},
                      open(dest.with_suffix(".json"), "w"))
            stats = {"frames": n, "shown_from": start, "hidden_max": round(max(hidden), 3),
                     "hidden_frames_over_10pct": int(sum(v > 0.1 for v in hidden))}
            print(take, name, json.dumps(stats), flush=True)
            # review: the box from the take, scaled to plate pixels, before over after, eight frames, zoomed 2x
            tiles = []
            for t in np.linspace(max(start, 0), n - 1, 8).round().astype(int):
                ax0, ay0, ax1, ay1 = abox
                base = cv2.warpAffine(frames[t][ay0:ay1, ax0:ax1], A, (w, h), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP)
                o = outs[t].astype(np.float32)
                al = o[..., 3:] / 255
                after = (base * (1 - al) + o[..., :3] * al).astype(np.uint8)
                pair = np.vstack([base, after])
                pair = cv2.resize(pair, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
                cv2.putText(pair, str(t), (4, 14), 0, 0.45, (0, 255, 255), 1, cv2.LINE_AA)
                tiles.append(pair)
            cv2.imwrite(str(ROOT / f"review/m4/props_{take}.jpg"), np.hstack(tiles), [cv2.IMWRITE_JPEG_QUALITY, 90])
            print(f"{take}: {dest.relative_to(ROOT)}; review/m4/props_{take}.jpg", flush=True)


if __name__ == "__main__":
    main()
