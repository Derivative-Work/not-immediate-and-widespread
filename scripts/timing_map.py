"""M0 timing: build timing/map.json on the take's timeline (song time): the tracked beats, sections, every sung word
and every shot's span, in seconds and 30 fps frames.

Adapted from Press Create's scripts/timing_map.py (same author, MIT; itself from Sugar Push, All Systems Operational
and Ever Present). Changes:
- Lyrics: lyrics/as_sung.txt. "# " lines are notes; "e| " lines are the ensemble chorus, the rest the soloist. Every
  line is aligned on the lead stem, which carries both (the ensemble also sounds on the backing stem).
- Line windows are anchored on the lead transcript (difflib over words), with config/timing.json overrides where it
  can't anchor; each line is force-aligned alone (WhisperX wav2vec2) on the lead stem. Word starts in silence move to
  the stem's first onset and ends before a pause to where the voice drops (refine).
- Beats: no fixed grid. The take has no project tempo, so beats come from librosa's beat tracker on the rhythm stems
  (timing/m0_audio_checks.json); each word and shot gets its nearest tracked beat. Meter and downbeats are unsettled.
- Shots: config/shots.json anchors (ST01-ST18 and inserts): a line's first word, the end of a line, or a time, to the
  next anchor.
Usage: NLTK_DATA=$PWD/.venv/nltk_data .venv/bin/python -I scripts/timing_map.py
"""
import difflib
import hashlib
import json
import re
from pathlib import Path

import numpy as np
import soundfile as sf
import whisperx

ROOT = Path(__file__).resolve().parents[1]
CFG = json.load(open(ROOT / "config/timing.json"))
STEMS = {k: str(ROOT / v) for k, v in CFG["stems"].items()}
LYRICS = ROOT / "lyrics/as_sung.txt"
OUT = ROOT / "timing/map.json"
FPS = CFG["fps"]
BEATS = np.array(json.load(open(ROOT / CFG["beats"]["from"]))["beat_track_rhythm_stems"]["beats_s"])


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def norm(word):
    return re.sub(r"[^a-z']", "", word.lower().replace("’", "'"))


def beat(t):
    """Nearest tracked beat to time t: its index (from 0), time and the offset of t from it."""
    k = int(np.argmin(np.abs(BEATS - t)))
    return {"beat": k, "beat_s": round(float(BEATS[k]), 3), "off_beat_ms": round((t - BEATS[k]) * 1000, 1)}


def frame(t):
    return int(round(t * FPS))


def sung_text(line):
    """What the aligner sees: dashes and ellipses become spaces, quotes and the cut-off dash go."""
    s = line.replace("—", " ").replace("...", " ").replace("“", "").replace("”", "").replace('"', "")
    return " ".join(s.split())


def parse_lyrics():
    sections = []
    for raw in LYRICS.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        m = re.match(r"\[(.+?)\]$", line)
        if m:
            sections.append({"name": m.group(1), "lines": []})
            continue
        part = "soloist"
        if line.startswith("e| "):
            part, line = "ensemble", line[3:]
        sections[-1]["lines"].append({"text": line, "sung": sung_text(line), "part": part, "stem": "lead"})
    return sections


def line_windows(keys, lines, transcript_words, duration):
    overrides = {k: v for k, v in CFG["line_window_overrides"].items() if not k.startswith("_")}
    lyric_tokens = [(i, norm(w)) for i, l in enumerate(lines) for w in l["sung"].split() if keys[i] not in overrides]
    trans = [w for w in transcript_words if w["start"] >= 0]
    sm = difflib.SequenceMatcher(a=[t for _, t in lyric_tokens], b=[norm(w["w"]) for w in trans], autojunk=False)
    first, last = {}, {}
    for a, b, n in sm.get_matching_blocks():
        for k in range(n):
            li, w = lyric_tokens[a + k][0], trans[b + k]
            first.setdefault(li, w["start"])
            last[li] = w["end"]
    for i, key in enumerate(keys):
        if key in overrides:
            first[i], last[i] = overrides[key]
    missing = [keys[i] + " " + lines[i]["text"] for i in range(len(lines)) if i not in first]
    if missing:
        raise SystemExit(f"no transcript anchor for lines {missing}")
    windows = []
    for i, key in enumerate(keys):
        if key in overrides:
            windows.append(tuple(overrides[key]))
            continue
        start = last[i - 1] + 0.02 if i > 0 else max(0.0, first[i] - 2.0)
        end = first[i + 1] - 0.02 if i + 1 < len(lines) else min(duration, last[i] + 1.0)
        windows.append((start, end))
    return windows


def aligned_words(model, meta, audio, segments):
    out = whisperx.align(segments, model, meta, audio, "cuda", return_char_alignments=False)["segments"]
    flat = [w for seg in out for w in seg["words"]]
    want = [w for s in segments for w in s["text"].split()]
    if [w["word"] for w in flat] != want:
        raise SystemExit(f"aligned words differ from the lyrics: {[w['word'] for w in flat]} vs {want}")
    for i, w in enumerate(flat):  # a word with no alignable characters: give it the gap after the previous word
        if "start" not in w:
            prev = flat[i - 1]
            w["start"], w["end"], w["score"], w["filled"] = prev["end"], prev["end"] + 0.2, 0.0, True
    return flat


def level_db(path, frame_s):
    x, sr = sf.read(path, always_2d=True)
    x = x.mean(axis=1)
    hop = int(sr * frame_s)
    n = len(x) // hop
    return 20 * np.log10(np.sqrt((x[: n * hop].reshape(n, hop) ** 2).mean(axis=1)) + 1e-12)


def refine(lines, stem, frame_s=0.02, below_median_db=10.0, gap_s=0.25):
    """As in Sugar Push: move word starts in silence to the stem's first onset, and ends before a pause to where the
    voice drops, on that stem's own level."""
    db = level_db(STEMS[stem], frame_s)
    thr = np.median(db[db > -50]) - below_median_db
    loud = db >= thr
    words = [w for line in lines if line["stem"] == stem for w in line["words"]]
    f = lambda t: int(round(t / frame_s))  # noqa: E731
    for i, w in enumerate(words):
        a, b = f(w["start"]), f(w["end"])
        if not loud[a:a + 3].all():
            onset = next((k for k in range(a, b) if loud[k:k + 3].all()), None)
            if onset is not None:
                w["start_aligner"], w["start"] = w["start"], round(onset * frame_s, 3)
        nxt = words[i + 1]["start"] if i + 1 < len(words) else len(db) * frame_s
        if nxt - w["end"] >= gap_s or (w["end"] - w["start"] > 1.5 and nxt - w["end"] < 0.05):
            k = f(w["start"] + 0.1)
            while k < f(nxt) and loud[k:k + 5].any():
                k += 1
            w["end_aligner"], w["end"] = w["end"], round(min(k * frame_s, nxt), 3)
    return round(float(thr), 1)


def main():
    master = ROOT / CFG["master"]
    duration = sf.info(str(master)).duration
    sections = parse_lyrics()
    sung_sections = [s for s in sections if s["lines"]]
    lines = [l for s in sections for l in s["lines"]]
    keys = [f"{s['name']}|{j}" for s in sections for j in range(len(s["lines"]))]
    for k, l in zip(keys, lines):
        l["key"] = k
    twords = [w for seg in json.load(open(ROOT / CFG["transcript"]))["segments"] for w in seg["words"]]
    windows = line_windows(keys, lines, twords, duration)

    model, meta = whisperx.load_align_model(language_code="en", device="cuda")
    audio = whisperx.load_audio(STEMS["lead"])
    flat = aligned_words(model, meta, audio, [{"start": w[0], "end": w[1], "text": l["sung"]}
                                              for w, l in zip(windows, lines)])
    pos = 0
    for l, win in zip(lines, windows):
        n = len(l["sung"].split())
        l["words"] = [{"w": w["word"], "start": round(w["start"], 3), "end": round(w["end"], 3),
                       "score": round(w.get("score", 0.0), 3), **({"filled": True} if w.get("filled") else {})}
                      for w in flat[pos:pos + n]]
        l["window"] = [round(win[0], 3), round(win[1], 3)]
        pos += n
    thresholds = {"lead": refine(lines, "lead")}
    for l in lines:
        l["start"], l["end"] = l["words"][0]["start"], l["words"][-1]["end"]
        l["start_frame"], l["end_frame"] = frame(l["start"]), frame(l["end"])
        l["beat"] = beat(l["start"])
        for w in l["words"]:
            w["frame"] = frame(w["start"])
    by_key = {l["key"]: l for l in lines}

    # Sections: the intro is the overture before the first word; each sung section runs from its first word to the
    # next section's first word; the outro to the end of the file.
    first_word = lines[0]["start"]
    secs = [{"name": "Intro", "start": 0.0, "end": first_word, "start_frame": 0, "lines": [],
             "_doc": "overture only"}]
    for s in sung_sections:
        st = s["lines"][0]["start"]
        secs.append({"name": s["name"], "start": st, "start_frame": frame(st), "beat": beat(st),
                     "lines": [l["key"] for l in s["lines"]],
                     "last_word_end": s["lines"][-1]["end"]})
    for a, b in zip(secs[1:], secs[2:]):
        a["end"] = b["start"]
    secs[-1]["end"] = round(duration, 3)
    for s in secs:
        s["end_frame"] = frame(s["end"])

    # Shots
    shots = json.load(open(ROOT / "config/shots.json"))["shots"]

    def at(a):
        if "from_s" in a:
            return a["from_s"]
        if "line" in a:
            return by_key[a["line"]]["start"]
        if "after_end_of" in a:
            return by_key[a["after_end_of"]]["end"]
        return None

    spans = {}
    for s in shots:
        a = s["anchor"]
        rec = {"section": s["section"], "action": s["action"]}
        if a.get("pre_roll"):
            rec.update({"start": None, "end": 0.0, "_doc": a["_doc"]})
        else:
            t0 = at(a)
            t1 = (a["to_s"] if "to_s" in a else by_key[a["to_line"]]["start"] if "to_line" in a
                  else by_key[a["to_end_of"]]["end"])
            rec.update({"start": t0, "end": t1, "dur": round(t1 - t0, 3), "start_frame": frame(t0),
                        "end_frame": frame(t1), "start_beat": beat(t0)})
            if "_doc" in a:
                rec["_doc"] = a["_doc"]
        spans[s["id"]] = rec

    out = {
        "_doc": "Song time = the take's timeline (audio/song/sitting-on-it-suno.wav). Seconds and frames at 30 fps. "
                "Made by scripts/timing_map.py from lyrics/as_sung.txt (a draft until the human's listen) and "
                "config/timing.json and config/shots.json. Shot spans are anchors; the cuts are chosen at M4.",
        "master": {"path": CFG["master"], "sha256": sha256(master), "duration": round(duration, 3)},
        "fps": FPS,
        "beats": {"n": int(len(BEATS)), "median_bpm": round(float(60 / np.median(np.diff(BEATS))), 1),
                  "times_s": [round(float(b), 3) for b in BEATS], "_doc": CFG["beats"]["_doc"]},
        "level_thresholds_db": thresholds,
        "sections": secs,
        "shots": spans,
        "lines": [{k: l[k] for k in ("key", "text", "part", "stem", "start", "end", "start_frame", "end_frame",
                                     "beat", "window", "words")} for l in lines],
    }
    OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False))
    print(f"{len(lines)} lines, {sum(len(l['words']) for l in lines)} words -> {OUT.relative_to(ROOT)}")
    for s in secs:
        print(f"  {s['name']:13s} {s['start']:7.2f}-{s['end']:7.2f}  ({s['end'] - s['start']:5.1f} s)"
              + (f"  last word ends {s['last_word_end']:7.2f}" if "last_word_end" in s else ""))
    for sid, r in spans.items():
        if r["start"] is None:
            print(f"  {sid} pre-roll, ends at 0.00")
        else:
            print(f"  {sid} {r['start']:7.2f}-{r['end']:7.2f} ({r['dur']:5.2f} s)  {r['action'][:70]}")
    low = [(l["key"], w["w"], w["score"]) for l in lines for w in l["words"] if w["score"] < 0.3]
    print(f"  low-confidence words (score < 0.3): {len(low)}", low[:40])


if __name__ == "__main__":
    main()
