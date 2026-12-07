"""A contact sheet of a range render: frames at given song times, each labelled with its time and shot (the edit's
frame is 900 + 30 t, Remotion's --frames start is the render's frame 0).
Usage: .venv/bin/python -I scripts/render_sheet.py <render.mp4> <first frame> <out.jpg> <cols> <t> [t ...]
"""
import json
import sys
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
MAP = json.load(open(ROOT / "timing/map.json"))


def shot_at(t):
    for sid, s in MAP["shots"].items():
        if s["start"] is not None and s["start"] <= t < s["end"]:
            return sid
    return ""


def main():
    src, first, out, cols = sys.argv[1], int(sys.argv[2]), sys.argv[3], int(sys.argv[4])
    times = [float(v) for v in sys.argv[5:]]
    cap = cv2.VideoCapture(src)
    tiles = []
    for t in times:
        cap.set(cv2.CAP_PROP_POS_FRAMES, round(900 + 30 * t) - first)
        ok, f = cap.read()
        if not ok:
            raise SystemExit(f"no frame at {t} s")
        f = cv2.resize(f, (640, 360), interpolation=cv2.INTER_AREA)
        cv2.rectangle(f, (0, 0), (170, 24), (0, 0, 0), -1)
        cv2.putText(f, f"{shot_at(t)} {t:.2f} s", (6, 17), 0, 0.55, (0, 255, 255), 1, cv2.LINE_AA)
        tiles.append(f)
    while len(tiles) % cols:
        tiles.append(np.zeros_like(tiles[0]))
    rows = [np.hstack(tiles[i:i + cols]) for i in range(0, len(tiles), cols)]
    cv2.imwrite(out, np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 88])
    print(out)


if __name__ == "__main__":
    main()
