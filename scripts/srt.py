"""The SRT for the upload (decisions 11, 24, 28): the Stage Manager's announcement, then the lyric, on the video's own
clock. The lyric has the same text, cues and line breaks as the surtitles on the bedsheet (remotion/src/lyric.ts:
config/captions.json's lines, timed on timing/map.json or captions.json 'times', up 'lyric_lead_s' before each line
and held 'lyric_hold_s' after it, cut for the next; split in two at the break nearest the middle), at song time plus
the pre-roll (song time 0 is frame PRE_F: the frame nearest config/look.json audio.song_at_s, as config.ts has it).
The announcement is config/announcement.json 'spoken', the brief's words as the human read them, on the mix's clock
plus the staged mix's delay (scripts/stage_public.py), led and held the same way. The SRT carries what is said; the
announcement's printed cards are on screen, not in it. Rerun it when the mix, the captions or the map change.
Usage: .venv/bin/python -I scripts/srt.py [out]   (default subtitles/sitting-on-it.en.srt)
"""
import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CAPTIONS = json.load(open(ROOT / "config/captions.json"))
LOOK = json.load(open(ROOT / "config/look.json"))
ANNOUNCEMENT = json.load(open(ROOT / "config/announcement.json"))
FPS = 30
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


def span(key):
    """lyric.ts lineSpan: the map's, or captions.json 'times'."""
    t = CAPTIONS.get("times", {}).get(key)
    return (t[0], t[1]) if t else (LINES[key]["start"], LINES[key]["end"])


def windows(items, lead, hold, shift):
    """[(start, end, text)] from [(start, end, text)]: up 'lead' before, held 'hold' after, cut for the next."""
    out = []
    for i, (a, b, text) in enumerate(items):
        nxt = items[i + 1][0] - lead if i + 1 < len(items) else float("inf")
        out.append((a - lead + shift, min(nxt, b + hold) + shift, split2(text.replace("\u00a0", " "))))
    return out


PRE_S = math.floor(LOOK["audio"]["song_at_s"] * FPS + 0.5) / FPS       # config.ts PRE_F / FPS


def cues():
    """[(start, end, [line, line?])] on the video's clock: the spoken cues, then the sung ones (also
    scripts/shorts_srt.py's source)."""
    S = LOOK["surtitle"]
    pad_s = PRE_S - LOOK["audio"]["song_at_s"]                          # the staged mix's delay
    spoken = [(c["from"], c["to"], c["text"]) for c in ANNOUNCEMENT["spoken"]]
    sung = [(*span(k), CAPTIONS["lines"][k]) for k in CAPTIONS["lines"]]
    out = windows(spoken, S["lyric_lead_s"], S["lyric_hold_s"], pad_s) + windows(sung, S["lyric_lead_s"], S["lyric_hold_s"], PRE_S)
    for (a0, b0, _), (a1, _, _) in zip(out, out[1:]):
        assert b0 <= a1 + 1e-9 and a0 < b0, (a0, b0, a1)
    return out


def write(path, items):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        for n, (a, b, text) in enumerate(items, 1):
            f.write(f"{n}\n{stamp(a)} --> {stamp(b)}\n" + "\n".join(text) + "\n\n")


def main():
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "subtitles/sitting-on-it.en.srt"
    c = cues()
    write(out, c)
    n_spoken = len(ANNOUNCEMENT["spoken"])
    print(f"{out.relative_to(ROOT)}: {n_spoken} spoken and {len(c) - n_spoken} sung cues, {stamp(c[0][0])} to "
          f"{stamp(c[-1][1])} (song time 0 at {PRE_S:.4f} s)")


if __name__ == "__main__":
    main()
