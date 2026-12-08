"""Patches a release render instead of re-rendering it whole (decisions 41): re-renders only the frames that changed
and splices them into the earlier render without re-encoding the rest.

1. Each changed range is widened to the base render's keyframes: from the last keyframe at or before its first frame
   to the first keyframe after its last (or the end).
2. Each widened range is rendered with Remotion's --frames, picture only, with the base's settings (--scale, CRF 16),
   into renders/final/patch/ (skipped if it exists, so a stopped run restarts with the same command).
3. The new pieces must carry the same H.264 parameter sets (SPS/PPS) as the base, or the splice is refused.
4. The base is split at the same keyframes (ffmpeg's segment muxer, stream copy), the new pieces take the place of
   the old ones (concat demuxer, stream copy), and the base's sound is muxed back unchanged.
5. Checks:
   - every frame of the output against its source (ffmpeg framemd5: the base's frames outside the ranges, the new
     pieces' inside them);
   - the frame count;
   - the video's timestamps against the base's (the same list: the picture stays where it was against the sound);
   - a full decode with no errors.
   Then run scripts/av_check.py on the output.
6. A longer composition (--frames=N, its frame count, more than the base's: decisions 44): the stretch that reaches
   the base's end runs on to the composition's end, and the sound can't be the base's (it is shorter, and its fade
   is at the old end), so the composition's own sound is rendered (Remotion, --codec=wav) and encoded as the release
   renders' is (AAC, 320 kbit/s). The checks then hold for the base's frames and timestamps, and the extra frames
   must follow at 1/30 s.

Usage: .venv/bin/python -I scripts/render_patch.py <base.mp4> <out.mp4> <tag> <composition> <scale> [--frames=N]
       <a-b> [<a-b> ...]   (a-b: first and last changed frame, inclusive, on the composition's timeline)
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATCH = ROOT / "renders/final/patch"
FPS = 30
CONC = 10


def run(cmd, **kw):
    return subprocess.run(cmd, check=True, capture_output=True, text=True, **kw).stdout


def keyframes(path):
    out = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-skip_frame", "nokey", "-show_entries",
               "frame=pts_time", "-of", "csv=p=0", str(path)])
    return sorted(round(float(x.split(",")[0]) * FPS) for x in out.split() if x.split(",")[0])


def nframes(path):
    return int(run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries",
                    "stream=nb_read_packets", "-of", "csv=p=0", str(path)]).strip())


def param_sets(path):
    """The SPS and PPS NAL units, as the first keyframe carries them in Annex B form."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-i", str(path), "-map", "0:v:0", "-c", "copy",
                          "-bsf:v", "h264_mp4toannexb", "-frames:v", "1", "-f", "h264", "-"],
                         check=True, capture_output=True).stdout
    nals = [n for n in raw.replace(b"\x00\x00\x00\x01", b"\x00\x00\x01").split(b"\x00\x00\x01") if n]
    return [n.rstrip(b"\x00") for n in nals if n[0] & 0x1F in (7, 8)]


def pts(path):
    """The video packets' presentation times, sorted, in ms: the same list as the base's keeps the picture where it
    was against the sound, which is copied unchanged."""
    out = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "packet=pts_time", "-of",
               "csv=p=0", str(path)])
    return sorted(round(float(x.split(",")[0]) * 1000, 1) for x in out.split() if x.split(",")[0])


def framemd5(path):
    out = run(["ffmpeg", "-v", "error", "-nostdin", "-i", str(path), "-map", "0:v:0", "-f", "framemd5", "-"])
    return [line.split(",")[-1].strip() for line in out.splitlines() if line and not line.startswith("#")]


def main():
    args = sys.argv[1:]
    longer = [a for a in args if a.startswith("--frames=")]
    args = [a for a in args if not a.startswith("--frames=")]
    base, out, tag, comp, scale = Path(args[0]), Path(args[1]), args[2], args[3], args[4]
    wanted = [tuple(int(v) for v in r.split("-")) for r in args[5:]]
    total = nframes(base)
    new_total = int(longer[0].split("=")[1]) if longer else total
    assert new_total >= total, "a shorter composition can't be patched"
    keys = keyframes(base)
    spans = []
    for a, b in sorted(wanted):
        lo = max(k for k in keys if k <= a)
        hi = min([k for k in keys if k > b] + [total])
        if hi == total:
            hi = new_total                                 # the last stretch runs on to the composition's end
        if spans and lo <= spans[-1][1]:
            spans[-1] = (spans[-1][0], max(hi, spans[-1][1]))
        else:
            spans.append((lo, hi))
    assert new_total == total or spans[-1][1] == new_total, "a longer composition needs a stretch to its end"
    print(f"{base.name}: {total} frames, {len(keys)} keyframes; the composition {new_total}; patching "
          + ", ".join(f"{a}-{b - 1} ({b - a} frames)" for a, b in spans))

    PATCH.mkdir(parents=True, exist_ok=True)
    pieces = {}
    for a, b in spans:
        p = PATCH / f"{tag}_{a:05d}_{b - 1:05d}.mp4"
        if not p.exists():
            log = ROOT / f"log/render_logs/patch_{tag}_{a:05d}_{b - 1:05d}.out"
            with open(log, "w") as fh:
                subprocess.run(["npx", "remotion", "render", comp, str(p.with_suffix(".part.mp4")),
                                f"--frames={a}-{b - 1}", f"--scale={scale}", "--crf=16", "--muted",
                                f"--concurrency={CONC}"], cwd=ROOT / "remotion", check=True, stdout=fh,
                               stderr=subprocess.STDOUT)
            p.with_suffix(".part.mp4").rename(p)
        n = nframes(p)
        assert n == b - a, f"{p.name}: {n} frames, expected {b - a}"
        assert param_sets(p) == param_sets(base), f"{p.name}: its SPS/PPS differ from the base's; not spliced"
        pieces[(a, b)] = p
        print(f"  {p.relative_to(ROOT)}: {n} frames, parameter sets match the base")

    with tempfile.TemporaryDirectory(dir=PATCH) as tmp:
        tmp = Path(tmp)
        cuts = sorted({x for s in spans for x in s} - {0, total, new_total})
        run(["ffmpeg", "-v", "error", "-nostdin", "-i", str(base), "-map", "0:v:0", "-c", "copy", "-f", "segment",
             "-segment_frames", ",".join(map(str, cuts)), "-reset_timestamps", "1", str(tmp / "base_%03d.mp4")])
        bounds = [0] + cuts + [total]
        parts = []
        for i, (a, b) in enumerate(zip(bounds, bounds[1:])):
            if b == total and (a, new_total) in pieces:
                b = new_total
            src = pieces.get((a, b), tmp / f"base_{i:03d}.mp4")
            n = nframes(src)
            assert n == b - a, f"piece {a}-{b - 1}: {n} frames, expected {b - a} (the split missed a keyframe)"
            parts.append(src)
        (tmp / "list.txt").write_text("".join(f"file '{p}'\n" for p in parts))
        run(["ffmpeg", "-v", "error", "-nostdin", "-f", "concat", "-safe", "0", "-i", str(tmp / "list.txt"),
             "-c", "copy", str(tmp / "video.mp4")])
        part = out.with_suffix(".part.mp4")
        if new_total == total:
            run(["ffmpeg", "-v", "error", "-nostdin", "-i", str(tmp / "video.mp4"), "-i", str(base), "-map", "0:v:0",
                 "-map", "1:a:0", "-c", "copy", "-movflags", "+faststart", str(part)])
        else:
            wav = PATCH / f"{tag}_audio.wav"
            if not wav.exists():
                with open(ROOT / f"log/render_logs/patch_{tag}_audio.out", "w") as fh:
                    subprocess.run(["npx", "remotion", "render", comp, str(wav.with_suffix(".part.wav")), "--codec=wav",
                                    f"--concurrency={CONC}"], cwd=ROOT / "remotion", check=True, stdout=fh,
                                   stderr=subprocess.STDOUT)
                wav.with_suffix(".part.wav").rename(wav)
            run(["ffmpeg", "-v", "error", "-nostdin", "-i", str(tmp / "video.mp4"), "-i", str(wav), "-map", "0:v:0",
                 "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-b:a", "320k", "-movflags", "+faststart", str(part)])
            print(f"  the composition's own sound: {wav.relative_to(ROOT)}, encoded AAC 320 kbit/s")

    n = nframes(part)
    assert n == new_total, f"{part.name}: {n} frames, expected {new_total}"
    errors = subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-i", str(part), "-f", "null", "-"],
                            capture_output=True, text=True).stderr.strip()
    assert not errors, f"decode errors: {errors[:500]}"
    ts_got, ts_want = pts(part), pts(base)
    assert ts_got[:total] == ts_want, (f"the timestamps differ from the base's (first at frame "
                                       f"{next(i for i, (x, y) in enumerate(zip(ts_got, ts_want)) if x != y)})")
    steps = [round(y - x, 1) for x, y in zip(ts_got[total - 1:], ts_got[total:])]
    assert all(abs(s - 1000 / FPS) < 0.2 for s in steps), f"the extra frames aren't 1/{FPS} s apart: {steps[:5]}"
    got, want = framemd5(part), framemd5(base)
    for (a, b), p in sorted(pieces.items(), reverse=True):   # the last first: it may be longer than what it replaces
        want[a:min(b, total)] = framemd5(p)
    bad = [i for i, (x, y) in enumerate(zip(got, want)) if x != y]
    assert len(got) == len(want) == new_total and not bad, f"{len(bad)} frames differ from their source, first {bad[:5]}"
    part.rename(out)
    changed = sum(b - a for a, b in spans)
    print(json.dumps({"out": str(out), "frames": new_total, "re-rendered": changed,
                      "copied from base": new_total - changed, "sound": "the base's" if new_total == total
                      else "the composition's, rendered", "framemd5": "every frame matches its source",
                      "decode errors": 0}))


if __name__ == "__main__":
    main()
