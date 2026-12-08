"""M3: LTX-2.3 clips from the locked composites (config/clips.json). The graph is Sugar Push's ltx_graph (its
scripts/m4_look.py; same author, MIT) without the IC-LoRA: the distilled checkpoint, single stage at 1280x704,
KSampler 8 steps, CFG 1, and an empty audio latent (the model is audio-video; the sound is dropped). Modes (decisions
15): 'loop' puts the composite in place as the first frame (LTXVImgToVideoInplace) and guides the last frame back to
it (LTXVAddGuide, frame_idx -1, 'last_strength', default 0.6); with 'hold', every frame outside the stage is held to
the composite (the composite encoded as a still video, and a noise mask, LTXVSetVideoLatentNoiseMasks from
ComfyUI-LTXVideo, that lets the sampler change only the stage, dilated by 'hold_dilate' plate px), so no one can walk
through the hall or past the lens; 'arrive' has no first frame and lands on the
composite at full strength; 'free' has the first frame only; 'chain' starts on the last frame of an earlier take
('after', a take's stem), so the join is exact, and with 'pull' is guided back toward the composite at the end at
'last_strength' (default 0.3), so a chain of them doesn't wander off.
'end' (another composite's name, in config/picks.json) guides a loop's last frame to that composite instead of back
to its own: a change of state that the shots after it start from (ST08's padlock swap, decisions 20).
'audio' ({'from_s': song seconds}): A2V, the song (config/clips.json 'audio_source') from there for the clip's length,
encoded by the audio VAE and frozen, in place of the empty audio latent, so the picture follows the real sound. Tried
for ST02's instrumental overture and not used: with the overture's sound the Herald sang more, not less, than with
the prompt alone (decisions 31).
Inputs: the picked composite (config/picks.json) cropped to the clip crop and scaled to the model's size →
assets/gen/clips/_inputs/<pick>.png. Outputs assets/gen/clips/<id>/<id>_s<seed>.mp4; prompts verbatim in
log/prompts/clips/<id>.txt and one row per take in log/prompts/clips.md. Existing takes are skipped (resumable).
Usage: .venv/bin/python -I scripts/clips.py [id ...] [--seeds 541,542 | --seeds <list in config/seeds.json>] [--skip-tests]   (inside scripts/comfy_batch.sh)
"""
import argparse
import datetime
import json
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import comfy_client as cc  # noqa: E402
from lock_plate import stage_mask  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
CFG = json.load(open(ROOT / "config/clips.json"))
PICKS = json.load(open(ROOT / "config/picks.json"))["stills"]
SEEDSETS = json.load(open(ROOT / "config/seeds.json"))
SEEDS = SEEDSETS["m3_clips"]
OUT, PROMPTS, LOG = ROOT / "assets/gen/clips", ROOT / "log/prompts/clips", ROOT / "log/prompts/clips.md"


class G:
    """An API-format graph: add(class, **inputs) returns the node id; o(id, i) a link."""

    def __init__(self):
        self.g, self.n = {}, 0

    def add(self, cls, **inputs):
        self.n += 1
        self.g[str(self.n)] = {"class_type": cls, "inputs": inputs}
        return str(self.n)

    @staticmethod
    def o(k, i=0):
        return [k, i]


def graph(prompt, seed, n, first=None, last=None, prefix="soi/clip", last_strength=1.0, size=None, negative=None,
          mids=(), hold=None, audio=None):
    assert (n - 1) % 8 == 0, f"LTX needs 8k+1 frames, not {n}"
    M, (W, H), fps = CFG["model"], size or CFG["size"], CFG["fps"]
    g = G()
    ck = g.add("CheckpointLoaderSimple", ckpt_name=M["ckpt"])
    te = g.add("LTXAVTextEncoderLoader", text_encoder=M["text_encoder"], ckpt_name=M["ckpt"], device="default")
    pos = g.add("CLIPTextEncode", text=prompt, clip=G.o(te))
    neg = g.add("CLIPTextEncode", text=negative or CFG["negatives"][CFG["negative_default"]], clip=G.o(te))
    cond = g.add("LTXVConditioning", positive=G.o(pos), negative=G.o(neg), frame_rate=float(fps))
    p, ng = G.o(cond, 0), G.o(cond, 1)
    vae = G.o(ck, 2)
    if hold:
        base, mask = hold
        still = g.add("RepeatImageBatch", image=G.o(g.add("LoadImage", image=base)), amount=n)
        lat = G.o(g.add("VAEEncode", pixels=G.o(still), vae=vae))
        m = g.add("ImageToMask", image=G.o(g.add("LoadImage", image=mask)), channel="red")
        lat = G.o(g.add("LTXVSetVideoLatentNoiseMasks", samples=lat, masks=G.o(m)))
    else:
        lat = G.o(g.add("EmptyLTXVLatentVideo", width=W, height=H, length=n, batch_size=1))
    if first:
        img = G.o(g.add("LoadImage", image=first))
        lat = G.o(g.add("LTXVImgToVideoInplace", vae=vae, image=img, latent=lat, strength=1.0, bypass=False))
    for idx, st in mids:
        mi = G.o(g.add("LoadImage", image=first or last))
        ag = g.add("LTXVAddGuide", positive=p, negative=ng, vae=vae, latent=lat, image=mi, frame_idx=idx, strength=st)
        p, ng, lat = G.o(ag, 0), G.o(ag, 1), G.o(ag, 2)
    if last:
        li = G.o(g.add("LoadImage", image=last))
        ag = g.add("LTXVAddGuide", positive=p, negative=ng, vae=vae, latent=lat, image=li, frame_idx=-1,
                   strength=last_strength)
        p, ng, lat = G.o(ag, 0), G.o(ag, 1), G.o(ag, 2)
    avae = g.add("LTXVAudioVAELoader", ckpt_name=M["ckpt"])
    if audio:
        # A2V (after ComfyUI-LTXVideo's LTX-2.5 A2V workflow): the clip's own stretch of the song, encoded and frozen
        # (noise mask 0), so the picture is generated to the real sound (decisions 31: tried, not used)
        enc = g.add("LTXVAudioVAEEncode", audio=G.o(g.add("LoadAudio", audio=audio)), audio_vae=G.o(avae))
        zero = g.add("SolidMask", value=0.0, width=1024, height=1024)
        alat = g.add("SetLatentNoiseMask", samples=G.o(enc), mask=G.o(zero))
    else:
        alat = g.add("LTXVEmptyLatentAudio", frames_number=n, frame_rate=int(fps), batch_size=1, audio_vae=G.o(avae))
    av = g.add("LTXVConcatAVLatent", video_latent=lat, audio_latent=G.o(alat))
    ks = g.add("KSampler", model=G.o(ck), seed=seed, steps=M["steps"], cfg=M["cfg"], sampler_name=M["sampler"],
               scheduler=M["scheduler"], positive=p, negative=ng, latent_image=G.o(av), denoise=1.0)
    sep = g.add("LTXVSeparateAVLatent", av_latent=G.o(ks))
    crop = g.add("LTXVCropGuides", positive=p, negative=ng, latent=G.o(sep, 0))
    dec = g.add("VAEDecodeTiled", samples=G.o(crop, 2), vae=vae, tile_size=768, overlap=64, temporal_size=4096,
                temporal_overlap=64)
    vid = g.add("CreateVideo", images=G.o(dec), fps=float(fps))
    save = g.add("SaveVideo", video=G.o(vid), filename_prefix=prefix, format="auto", codec="auto")
    return g.g, save


def geometry(c):
    """A clip's crop (plate pixels) and size (the model's), and its input's name."""
    crop, size = c.get("crop", CFG["crop"]), c.get("size", CFG["size"])
    tag = "" if (crop, size) == (CFG["crop"], CFG["size"]) else "_" + "_".join(map(str, crop + size))
    return crop, size, f"{PICKS[c['comp']]}{tag}.png"


def hold_mask(c):
    """White where the sampler may change the picture: the stage, dilated; black (held) elsewhere."""
    (x0, y0, x1, y1), size, name = geometry(c)
    d = c.get("hold_dilate", CFG.get("hold_dilate", 24))
    dest = OUT / "_inputs" / f"hold_{d}_{x0}_{y0}_{x1}_{y1}_{size[0]}_{size[1]}.png"
    if not dest.exists():
        st = cv2.dilate(stage_mask((1440, 2560)), np.ones((2 * d + 1, 2 * d + 1), np.uint8))[y0:y1, x0:x1]
        cv2.imwrite(str(dest), cv2.resize(st, tuple(size), interpolation=cv2.INTER_AREA))
    return dest


def input_for(c):
    """The picked composite, locked, cropped to the clip crop and scaled to the model's size."""
    (x0, y0, x1, y1), size, name = geometry(c)
    dest = OUT / "_inputs" / name
    if not dest.exists():
        im = cv2.imread(str(ROOT / "assets/gen/comps" / c["comp"] / f"{PICKS[c['comp']]}_locked.png"))
        dest.parent.mkdir(parents=True, exist_ok=True)
        cv2.imwrite(str(dest), cv2.resize(im[y0:y1, x0:x1], tuple(size), interpolation=cv2.INTER_AREA))
    return dest


def audio_for(c):
    """The song (CFG 'audio_source') from the clip's 'audio' 'from_s' (song seconds), as long as the clip."""
    a = c["audio"]
    dur = c["frames"] / CFG["fps"]
    dest = OUT / "_inputs" / f"audio_{a['from_s']:.3f}_{dur:.3f}.wav"
    if not dest.exists():
        dest.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{max(a['from_s'], 0):.3f}", "-t", f"{dur:.3f}", "-i",
                        str(ROOT / CFG["audio_source"]), "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(dest)],
                       check=True)
    return dest


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ids", nargs="*")
    ap.add_argument("--seeds")
    ap.add_argument("--skip-tests", action="store_true")
    a = ap.parse_args()
    PROMPTS.mkdir(parents=True, exist_ok=True)
    M = CFG["model"]
    if not LOG.exists():
        LOG.write_text("# Clips: prompts and takes\n\nAppend-only: every clip, kept or rejected. LTX-2.3: "
                       f"`{M['ckpt']}`, text encoder `{M['text_encoder']}`; {M['steps']} steps, CFG {M['cfg']}, "
                       f"{M['sampler']}, {M['scheduler']}; {CFG['size'][0]}x{CFG['size'][1]} at {CFG['fps']} fps; "
                       "ComfyUI v0.42.1. Prompts verbatim in `log/prompts/clips/<id>.txt` (the camera sentence, then "
                       "the clip's); the negative prompts in `config/clips.json`.\n\n"
                       "| Clip | Seed | Frames | Composite: pinned frames | Output | Seconds | When |\n"
                       "| --- | --- | --- | --- | --- | --- | --- |\n")
    for cid in a.ids or [k for k, v in CFG["clips"].items()
                         if not v.get("retired") and not (a.skip_tests and v.get("test"))]:
        c = CFG["clips"][cid]
        mode = c.get("mode", "loop")
        prompt = (CFG["camera"] + c["prompt"] + (" " + CFG["still_sentence"] if c.get("still") else "")
                  + (" " + CFG["stay_sentence"] if c.get("stay") else ""))
        negative = CFG["negatives"][c.get("negative", CFG["negative_default"])]
        (PROMPTS / f"{cid}.txt").write_text(prompt + "\n")
        src = input_for(c)
        name = cc.upload_image(src)
        # 'end': guide the last frame to another composite (a change of state: ST08's padlock swap), not back
        end_src = input_for({**c, "comp": c["end"]}) if c.get("end") else None
        end_name = cc.upload_image(end_src) if end_src else name
        if mode == "chain":
            prev = c["after"]
            last_png = OUT / "_inputs" / f"{prev}_last.png"
            if not last_png.exists():
                cap = cv2.VideoCapture(str(OUT / prev.rsplit("_s", 1)[0] / f"{prev}.mp4"))
                cap.set(cv2.CAP_PROP_POS_FRAMES, cap.get(cv2.CAP_PROP_FRAME_COUNT) - 1)
                ok, im = cap.read()
                if not ok:
                    raise SystemExit(f"{cid}: no last frame in {prev}")
                cv2.imwrite(str(last_png), im)
            chain_name = cc.upload_image(last_png)
        for seed in (SEEDSETS[a.seeds] if a.seeds in SEEDSETS else [int(s) for s in a.seeds.split(",")]) if a.seeds else SEEDS[:c.get("takes", 1)]:
            dest = OUT / cid / f"{cid}_s{seed}.mp4"
            if dest.exists():
                continue
            first = None if mode == "arrive" else chain_name if mode == "chain" else name
            last = end_name if mode in ("loop", "arrive") or (mode == "chain" and c.get("pull")) else None
            ls = c.get("last_strength", {"loop": 0.6, "chain": 0.3}.get(mode, 1.0))
            hold = (name, cc.upload_image(hold_mask(c))) if c.get("hold", CFG.get("hold_default", False)) else None
            aud = cc.upload_image(audio_for(c)) if c.get("audio") else None
            g, save = graph(prompt, seed, c["frames"], first, last, f"soi/{cid}_s{seed}", ls, c.get("size"), negative,
                            c.get("mid_guides", ()), hold, aud)
            outputs, secs = cc.run(g)
            vid = next(v for k, vs in outputs[save].items() if k in ("images", "videos", "gifs") for v in vs)
            cc.download(vid, dest)
            when = datetime.datetime.now().astimezone().isoformat(timespec="seconds")
            fl = f"`{src.name}`: " + {"loop": f"first and last (at {ls})" if not end_src
                                       else f"first; last `{end_src.name}` (at {ls})", "arrive": f"last (at {ls})",
                                       "free": "first", "chain": f"first from {c.get('after')}'s last frame"
                                       + (f"; last (at {ls})" if last else "")}[mode]
            fl += "".join(f", frame {i} (at {st})" for i, st in c.get("mid_guides", ()))
            fl += f"; negative {c.get('negative', CFG['negative_default'])}" + ("; hall held" if hold else "")
            if aud:
                fl += f"; audio: the song from {c['audio']['from_s']} s, frozen (A2V)"
            with open(LOG, "a") as f:
                f.write(f"| {cid} | {seed} | {c['frames']} | {fl} | `{dest.relative_to(ROOT)}` | {secs:.1f} | {when} |\n")
            print(f"{cid} seed {seed}: {dest.relative_to(ROOT)} ({secs:.1f} s)", flush=True)


if __name__ == "__main__":
    main()
