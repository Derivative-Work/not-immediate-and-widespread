"""Captions for each vertical Short (config/shorts.json; decisions 36): the upload SRT's cues (scripts/srt.py cues(),
the announcement and the lyric as the bedsheet has them) that fall inside the Short, cut to it and timed from its
first frame; a fragment under 0.7 s at either edge is left out (after Effective Immediately's scripts/shorts_srt.py).
A Short's first frame is PRE_F + round(30 * song seconds) of its 'from', as remotion/src/Shorts.tsx has it.
Writes subtitles/sitting-on-it_short_<id>.en.srt. Rerun it when the captions, the map or config/shorts.json change.
Usage: .venv/bin/python -I scripts/shorts_srt.py
"""
import importlib.util
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("srt", ROOT / "scripts/srt.py")
srt = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(srt)
SHORTS = json.load(open(ROOT / "config/shorts.json"))["shorts"]
SHOTS = json.load(open(ROOT / "timing/map.json"))["shots"]
FPS = srt.FPS
PRE_F = math.floor(srt.LOOK["audio"]["song_at_s"] * FPS + 0.5)
EDGE_S = 0.7


def frame(s):
    """config.ts sec(): Math.round, which rounds halves up."""
    return math.floor(s * FPS + 0.5)


def at(v):
    """'ST10.start' or 'ST11.end' on the timing map, or song seconds."""
    if isinstance(v, (int, float)):
        return float(v)
    sid, end = v.split(".")
    return SHOTS[sid][end]


def main():
    cues = srt.cues()
    for sid, c in SHORTS.items():
        a_f = PRE_F + frame(at(c["from"]))
        b_f = PRE_F + frame(at(c["to"]) + c.get("tail_s", 0))
        a, b = a_f / FPS, b_f / FPS
        inside = [(max(a, s) - a, min(b, e) - a, text) for s, e, text in cues if min(b, e) - max(a, s) >= EDGE_S]
        out = ROOT / f"subtitles/sitting-on-it_short_{sid}.en.srt"
        srt.write(out, inside)
        print(f"{out.relative_to(ROOT)}: {len(inside)} cues, frames {a_f}-{b_f} of the edit, {(b_f - a_f) / FPS:.2f} s")


if __name__ == "__main__":
    main()
