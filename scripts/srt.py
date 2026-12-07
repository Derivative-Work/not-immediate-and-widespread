"""The lyric as an SRT for the upload (decisions 11, 24): the same text, cues and line breaks as the surtitles on the
bedsheet (remotion/src/lyric.ts: config/captions.json's lines, timed on timing/map.json, up 'lyric_lead_s' before
each line and held 'lyric_hold_s' after it, cut for the next; split in two at the break nearest the middle), on the
video's own clock: song time plus the pre-roll (config/look.json 'preroll_s'). Rerun it when the pre-roll changes
(the human's Stage Manager recording replaces the placeholder: decisions 6).
Usage: .venv/bin/python -I scripts/srt.py [out]   (default subtitles/sitting-on-it.en.srt)
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CAPTIONS = json.load(open(ROOT / "config/captions.json"))
LOOK = json.load(open(ROOT / "config/look.json"))
LINES = {l["key"]: l for l in json.load(open(ROOT / "timing/map.json"))["lines"]}


def split2(s):
    """lyric.ts split2: punctuation first, then a space, the break nearest the middle within 30-72% of the line."""
    if len(s) < 34:
        return [s]
    mid, best = len(s) / 2, -1
    for pat in (r"[,;:!—]\s?", r"\s"):
        for m in re.finditer(pat, s):
            at = m.end()
            if len(s) * 0.3 < at < len(s) * 0.72 and (best < 0 or abs(at - mid) < abs(best - mid)):
                best = at
        if best > 0:
            break
    return [s[:best].strip(), s[best:].strip()] if best > 0 else [s]


def stamp(t):
    ms = int(round(t * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def main():
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "subtitles/sitting-on-it.en.srt"
    S, pre = LOOK["surtitle"], LOOK["preroll_s"]
    keys = list(CAPTIONS["lines"])
    cues = []
    for i, k in enumerate(keys):
        nxt = LINES[keys[i + 1]]["start"] - S["lyric_lead_s"] if i + 1 < len(keys) else float("inf")
        start = LINES[k]["start"] - S["lyric_lead_s"]
        end = min(nxt, LINES[k]["end"] + S["lyric_hold_s"])
        cues.append((start + pre, end + pre, split2(CAPTIONS["lines"][k].replace(" ", " "))))
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        for n, (a, b, text) in enumerate(cues, 1):
            f.write(f"{n}\n{stamp(a)} --> {stamp(b)}\n" + "\n".join(text) + "\n\n")
    print(f"{out.relative_to(ROOT)}: {len(cues)} cues, {stamp(cues[0][0])} to {stamp(cues[-1][1])} (pre-roll {pre} s)")


if __name__ == "__main__":
    main()
