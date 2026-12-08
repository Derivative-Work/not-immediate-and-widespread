"""Checks a release render against the edit (decisions 36, after Effective Immediately's final check): its size, frame
rate, frame count and duration (ffprobe), and its sound against the staged mix (remotion/public/gen/mix.wav, the
composition's own audio from its frame 0). At each check time a 1 s window of the render's sound is cross-correlated
with the mix within +-40 ms: the lag (ms, to a fraction of a sample; positive: the render's sound is late) and the
level difference (dB). A Short's <first frame> is its first frame on the edit's timeline (scripts/shorts_srt.py prints
it); pick its times clear of its fades.
Usage: .venv/bin/python -I scripts/av_check.py <render.mp4> <first frame> <expected frames> <t> [t ...]
       (t: seconds into the render)
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.signal import correlate

ROOT = Path(__file__).resolve().parents[1]
SR = 48000
FPS = 30
REACH_S = 0.04


def pcm(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-i", str(path), "-vn", "-ac", "1", "-ar", str(SR),
                          "-f", "f32le", "-"], check=True, capture_output=True).stdout
    return np.frombuffer(raw, np.float32)


def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-show_entries",
                          "stream=codec_type,codec_name,width,height,r_frame_rate,nb_read_frames,bit_rate,sample_rate:"
                          "format=duration,size,bit_rate", "-of", "json", str(path)],
                         check=True, capture_output=True, text=True).stdout
    return json.loads(out)


def main():
    src, first, want = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    times = [float(v) for v in sys.argv[4:]]
    p = probe(src)
    v = next(s for s in p["streams"] if s["codec_type"] == "video")
    a = next(s for s in p["streams"] if s["codec_type"] == "audio")
    n = int(v["nb_read_frames"])
    print(f"{src}: {v['codec_name']} {v['width']}x{v['height']} {v['r_frame_rate']} fps, {n} frames "
          f"({'as expected' if n == want else f'EXPECTED {want}'}), {float(p['format']['duration']):.3f} s, "
          f"{int(p['format']['size']) / 1e6:.1f} MB, video {int(v.get('bit_rate', 0)) / 1e6:.1f} Mbit/s; "
          f"{a['codec_name']} {a['sample_rate']} Hz {int(a.get('bit_rate', 0)) / 1e3:.0f} kbit/s")
    R, M = pcm(src), pcm(ROOT / "remotion/public/gen/mix.wav")
    off = first / FPS
    L, W = int(REACH_S * SR), SR
    worst = 0.0
    for t in times:
        r = R[int(t * SR):int(t * SR) + W]
        c0 = int((off + t) * SR) - L
        m = M[c0:c0 + W + 2 * L]
        if len(r) < W or len(m) < W + 2 * L or np.sqrt(np.mean(r ** 2)) < 1e-4:
            print(f"  {t:8.2f} s: too quiet or out of range")
            continue
        c = correlate(m, r, mode="valid")                 # c[i]: the mix from c0 + i against the render's window
        i = int(np.argmax(c))
        frac = 0.0
        if 0 < i < len(c) - 1:
            y0, y1, y2 = c[i - 1], c[i], c[i + 1]
            frac = 0.5 * (y0 - y2) / (y0 - 2 * y1 + y2)
        lag_ms = (i + frac - L) / SR * 1000              # the render's t matches the mix's t + lag
        mm = M[c0 + i:c0 + i + W]
        db = 20 * np.log10(np.sqrt(np.mean(r ** 2)) / max(np.sqrt(np.mean(mm ** 2)), 1e-9))
        corr = float(np.dot(r, mm) / (np.linalg.norm(r) * np.linalg.norm(mm) + 1e-12))
        worst = max(worst, abs(lag_ms))
        print(f"  {t:8.2f} s: lag {-lag_ms:+.3f} ms, level {db:+.2f} dB, correlation {corr:.4f}")
    print(f"  largest lag {worst:.3f} ms")


if __name__ == "__main__":
    main()
