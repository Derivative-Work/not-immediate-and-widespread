"""M3: LTX-2.3 clips from the locked composites (config/clips.json). The graph is Sugar Push's ltx_graph (its
scripts/m4_look.py; same author, MIT) without the IC-LoRA: the distilled checkpoint, single stage at 1280x704,
KSampler 8 steps, CFG 1; the first frame in place (LTXVImgToVideoInplace) and, for a loop, the same frame as the last
(LTXVAddGuide, frame_idx -1); an empty audio latent (the model is audio-video; the sound is dropped).
Inputs: the picked composite (config/picks.json) cropped to the clip's crop and scaled to the model's size →
assets/gen/clips/_inputs/<comp>.png. Outputs assets/gen/clips/<id>/<id>_s<seed>.mp4; prompts verbatim in
log/prompts/clips/<id>.txt and one row per take in log/prompts/clips.md. Existing takes are skipped (resumable).
Usage: .venv/bin/python -I scripts/clips.py [id ...] [--seeds 541,542]   (inside scripts/comfy_batch.sh)
"""
import argparse
import datetime
import json
import sys
from pathlib import Path

import cv2

sys.path.insert(0, str(Path(__file__).parent))
import comfy_client as cc  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
CFG = json.load(open(ROOT / "config/clips.json"))
PICKS = json.load(open(ROOT / "config/picks.json"))["stills"]
SEEDS = json.load(open(ROOT / "config/seeds.json"))["m3_clips"]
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


def graph(prompt, seed, n, first, last=None, prefix="soi/clip", last_strength=1.0):
    assert (n - 1) % 8 == 0, f"LTX needs 8k+1 frames, not {n}"
    M, (W, H), fps = CFG["model"], CFG["size"], CFG["fps"]
    g = G()
    ck = g.add("CheckpointLoaderSimple", ckpt_name=M["ckpt"])
    te = g.add("LTXAVTextEncoderLoader", text_encoder=M["text_encoder"], ckpt_name=M["ckpt"], device="default")
    pos = g.add("CLIPTextEncode", text=prompt, clip=G.o(te))
    neg = g.add("CLIPTextEncode", text=CFG["negative"], clip=G.o(te))
    cond = g.add("LTXVConditioning", positive=G.o(pos), negative=G.o(neg), frame_rate=float(fps))
    p, ng = G.o(cond, 0), G.o(cond, 1)
    vae = G.o(ck, 2)
    lat = G.o(g.add("EmptyLTXVLatentVideo", width=W, height=H, length=n, batch_size=1))
    img = G.o(g.add("LoadImage", image=first))
    lat = G.o(g.add("LTXVImgToVideoInplace", vae=vae, image=img, latent=lat, strength=1.0, bypass=False))
    if last:
        li = G.o(g.add("LoadImage", image=last))
        ag = g.add("LTXVAddGuide", positive=p, negative=ng, vae=vae, latent=lat, image=li, frame_idx=-1,
                   strength=last_strength)
        p, ng, lat = G.o(ag, 0), G.o(ag, 1), G.o(ag, 2)
    avae = g.add("LTXVAudioVAELoader", ckpt_name=M["ckpt"])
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


def input_for(comp):
    """The picked composite, locked, cropped to the clip crop and scaled to the model's size."""
    dest = OUT / "_inputs" / f"{PICKS[comp]}.png"
    if not dest.exists():
        im = cv2.imread(str(ROOT / "assets/gen/comps" / comp / f"{PICKS[comp]}_locked.png"))
        x0, y0, x1, y1 = CFG["crop"]
        dest.parent.mkdir(parents=True, exist_ok=True)
        cv2.imwrite(str(dest), cv2.resize(im[y0:y1, x0:x1], tuple(CFG["size"]), interpolation=cv2.INTER_AREA))
    return dest


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ids", nargs="*")
    ap.add_argument("--seeds")
    a = ap.parse_args()
    PROMPTS.mkdir(parents=True, exist_ok=True)
    M = CFG["model"]
    if not LOG.exists():
        LOG.write_text("# Clips: prompts and takes\n\nAppend-only: every clip, kept or rejected. LTX-2.3: "
                       f"`{M['ckpt']}`, text encoder `{M['text_encoder']}`; {M['steps']} steps, CFG {M['cfg']}, "
                       f"{M['sampler']}, {M['scheduler']}; {CFG['size'][0]}x{CFG['size'][1]} at {CFG['fps']} fps; "
                       "ComfyUI v0.42.1. Prompts verbatim in `log/prompts/clips/<id>.txt` (the camera sentence, then "
                       "the clip's); the negative prompt in `config/clips.json`.\n\n"
                       "| Clip | Seed | Frames | First / last | Output | Seconds | When |\n"
                       "| --- | --- | --- | --- | --- | --- | --- |\n")
    for cid in a.ids or list(CFG["clips"]):
        c = CFG["clips"][cid]
        prompt = CFG["camera"] + c["prompt"]
        (PROMPTS / f"{cid}.txt").write_text(prompt + "\n")
        src = input_for(c["comp"])
        name = cc.upload_image(src)
        for seed in [int(s) for s in a.seeds.split(",")] if a.seeds else SEEDS[:c.get("takes", 1)]:
            dest = OUT / cid / f"{cid}_s{seed}.mp4"
            if dest.exists():
                continue
            g, save = graph(prompt, seed, c["frames"], name, name if c.get("loop") else None, f"soi/{cid}_s{seed}",
                            c.get("last_strength", 1.0))
            outputs, secs = cc.run(g)
            vid = next(v for k, vs in outputs[save].items() if k in ("images", "videos", "gifs") for v in vs)
            cc.download(vid, dest)
            when = datetime.datetime.now().astimezone().isoformat(timespec="seconds")
            fl = f"`{src.name}`" + (f" both (last at {c.get('last_strength', 1.0)})" if c.get("loop") else " first")
            with open(LOG, "a") as f:
                f.write(f"| {cid} | {seed} | {c['frames']} | {fl} | `{dest.relative_to(ROOT)}` | {secs:.1f} | {when} |\n")
            print(f"{cid} seed {seed}: {dest.relative_to(ROOT)} ({secs:.1f} s)", flush=True)


if __name__ == "__main__":
    main()
