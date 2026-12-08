"""Stage the edit's inputs into remotion/public/gen/ (git-ignored): the picked plate, the picked locked composites
(config/picks.json; assets/gen/comps/<item>/<pick>_locked.png), the human's mix (mix.wav, delayed under a frame
so the song starts on a frame), the plate's hall as an overlay
(plate_hall.png: the plate with the stage mask cut out, feathered as scripts/lock_plate.py does, so the clips play
underneath it), and the locked M3 clips config/edit.json names (clips/<take>.mp4) with their frame counts and hall
light (clips_meta.json, from scripts/lock_clips.py). A take with placards (config/placards.json "takes"; scripts/placards.py) is
staged painted, <take>_placards.mp4, frame for frame the locked take. A take with props on cue (config/props.json;
scripts/props.py; the takes it is drawn on, by its shots and times) has each prop's transparent video staged (props/<take>_<prop>.webm) and listed, with its box in plate
pixels, under the take's "overlays" in clips_meta.json. Hard links where possible, so nothing is copied twice. Items not
picked or locked yet are listed and skipped.
Usage: .venv/bin/python -I scripts/stage_public.py
"""
import json
import math
import os
import shutil
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from lock_plate import CFG as PLATE, stage_mask  # noqa: E402
from props import placements, prop_takes  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
PICKS = json.load(open(ROOT / "config/picks.json"))["stills"]
OUT = ROOT / "remotion/public/gen"
OUT.mkdir(parents=True, exist_ok=True)


def put(src, name):
    dest = OUT / name
    if dest.exists() or dest.is_symlink():
        dest.unlink()
    try:
        os.link(src, dest)
    except OSError:
        shutil.copy2(src, dest)
    print(f"{name} <- {src.relative_to(ROOT)}")


put(ROOT / "assets/gen/stills/plate_closed" / f"{PICKS['plate_closed']}.png", "plate_closed.png")
for item in ("plate_open", "comp_mill", "comp_ministry", "comp_ministry_after", "comp_exchange", "comp_lab",
             "comp_company"):
    if item not in PICKS:
        print(f"{item}: not picked yet")
        continue
    put(ROOT / "assets/gen/comps" / item / f"{PICKS[item]}_locked.png", f"{item}.png")
# The sound is the human's mix (config/look.json 'audio'): song time 0 is on the frame nearest audio.song_at_s
# (remotion/src/config.ts PRE_F), so the staged mix is delayed by the difference, in samples, to land on it exactly.
AUDIO = json.load(open(ROOT / "config/look.json"))["audio"]
MIX = ROOT / AUDIO["mix"]
rate = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=sample_rate",
                           "-of", "csv=p=0", str(MIX)], capture_output=True, text=True, check=True).stdout)
pre_f = math.floor(AUDIO["song_at_s"] * 30 + 0.5)                     # JavaScript's Math.round, as config.ts sec()
pad = round((pre_f / 30 - AUDIO["song_at_s"]) * rate)
if pad < 0:
    raise SystemExit("the mix would have to start early: pad < 0")
dest = OUT / "mix.wav"
stamp = OUT / "mix.json"
want = {"mix": AUDIO["mix"], "size": MIX.stat().st_size, "mtime": MIX.stat().st_mtime, "pad_samples": pad}
if not (dest.exists() and stamp.exists() and json.load(open(stamp)) == want):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(MIX), "-af", f"adelay=delays={pad}S:all=1",
                    "-c:a", "pcm_f32le", str(dest)], check=True)
    json.dump(want, open(stamp, "w"))
print(f"mix.wav <- {AUDIO['mix']}, delayed {pad} samples ({pad / rate * 1000:.2f} ms) so song time 0 is frame {pre_f}")

plate = cv2.imread(str(ROOT / "assets/gen/stills/plate_closed" / f"{PICKS['plate_closed']}.png"))
f = PLATE["feather"] * 2 + 1
alpha = 255 - cv2.GaussianBlur(stage_mask(plate.shape), (f, f), 0)
cv2.imwrite(str(OUT / "plate_hall.png"), np.dstack([plate, alpha]))
print("plate_hall.png <- the plate, the stage mask cut out")

EDIT = json.load(open(ROOT / "config/edit.json"))
PAINTED = set(json.load(open(ROOT / "config/placards.json"))["takes"])
PROPS = json.load(open(ROOT / "config/props.json"))["props"]
WHERE = placements()
PROP_TAKES = {name: set(prop_takes(prop, WHERE)) for name, prop in PROPS.items()}
(OUT / "clips").mkdir(exist_ok=True)
(OUT / "props").mkdir(exist_ok=True)
meta = {}
for shot in EDIT["shots"].values():
    for item in shot.get("clips", []):
        take = item if isinstance(item, str) else item["take"]
        cid = take.rsplit("_s", 1)[0]
        src = ROOT / "assets/gen/clips" / cid / f"{take}_locked.mp4"
        if not src.exists():
            print(f"{take}: not locked yet")
            continue
        painted = src.with_name(f"{take}_placards.mp4")
        if take in PAINTED and not painted.exists():
            print(f"{take}: placards not painted yet (scripts/placards.py); staged blank")
        put(painted if take in PAINTED and painted.exists() else src, f"clips/{take}.mp4")
        m = json.load(open(src.with_suffix(".json")))
        meta[take] = {"frames": m["frames"], "crop": m.get("crop", json.load(open(ROOT / "config/clips.json"))["crop"]),
                      "gain": [round(sum(g) / 3, 3) for g in m["hall_gain_rgb"]]}
        for name, prop in PROPS.items():
            if take not in PROP_TAKES[name]:
                continue
            ov = src.with_name(f"{take}_{name}.webm")
            if ov.with_suffix(".json").exists() and json.load(open(ov.with_suffix(".json"))).get("shown") == 0:
                continue                                  # the prop is never seen in this take
            if not ov.exists():
                print(f"{take}: prop {name} not rendered yet (scripts/props.py); skipped")
                continue
            placed = json.load(open(ov.with_suffix(".json"))).get("placed")
            if placed and (abs(placed[0] - WHERE[take][0]) > 1e-3 or abs(placed[1] - WHERE[take][1]) > 1e-4):
                raise SystemExit(f"{take}: prop {name} was rendered for the take at {placed}, but the edit now places it at "
                                 f"{WHERE[take][:2]}: rerun scripts/props.py {name}")
            put(ov, f"props/{take}_{name}.webm")
            meta[take].setdefault("overlays", []).append(
                {"src": f"props/{take}_{name}.webm", "box": json.load(open(ov.with_suffix(".json")))["box"]})
(OUT / "clips_meta.json").write_text(json.dumps(meta) + "\n")
print(f"clips_meta.json: {len(meta)} takes")
