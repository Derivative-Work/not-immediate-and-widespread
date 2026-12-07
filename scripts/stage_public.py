"""Stage the edit's inputs into remotion/public/gen/ (git-ignored): the picked plate, the picked locked composites
(config/picks.json; assets/gen/comps/<item>/<pick>_locked.png) and the song. Hard links where possible, so nothing is
copied twice. Items not picked yet are listed and skipped.
Usage: .venv/bin/python -I scripts/stage_public.py
"""
import json
import os
import shutil
from pathlib import Path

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
for item in ("plate_open", "comp_mill", "comp_ministry", "comp_exchange", "comp_lab", "comp_company"):
    if item not in PICKS:
        print(f"{item}: not picked yet")
        continue
    put(ROOT / "assets/gen/comps" / item / f"{PICKS[item]}_locked.png", f"{item}.png")
put(ROOT / "audio/song/sitting-on-it-suno.wav", "song.wav")
