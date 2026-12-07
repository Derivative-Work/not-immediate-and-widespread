"""M4: a change of state on a locked composite, painted by FLUX.2 [dev] into one region (config/inpaint.json;
decisions 20). The region (a rectangle of the plate with room around the polygon to repaint) is cut from the picked,
locked composite, scaled up to the model's size and VAE-encoded; the polygon, feathered, is the latent's noise mask,
so FLUX repaints only inside it, with the rest of the region as context (DifferentialDiffusion, for a soft seam), and
is conditioned on reference images (ReferenceLatent, as in scripts/stills.py). The result is scaled back down and
blended into the composite inside the feathered polygon: every pixel outside it is the composite's own, so the new
state is locked to the plate as the composite is. The model's raw output is kept (assets/gen/comps/<item>/_inputs/), and
the blend and any 'touchup' (small polygons per seed, filled from around them) are rebuilt from it on every run.
Outputs assets/gen/comps/<item>/<item>_s<seed>_locked.png and a sheet review/m4/<item>.jpg (the region before and
each take); prompts verbatim in log/prompts/stills/<item>.txt and one row per take in log/prompts/stills.md. Existing
takes are skipped (resumable).
Usage: .venv/bin/python -I scripts/inpaint.py [item ...] [--seeds 541,542]   (inside scripts/comfy_batch.sh)
"""
import argparse
import datetime
import json
import sys
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import comfy_client as cc  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
CFG = json.load(open(ROOT / "config/inpaint.json"))
MODEL = json.load(open(ROOT / "config/stills.json"))["model"]
PICKS = json.load(open(ROOT / "config/picks.json"))["stills"]
SEEDSETS = json.load(open(ROOT / "config/seeds.json"))
OUT, PROMPTS, LOG = ROOT / "assets/gen/comps", ROOT / "log/prompts/stills", ROOT / "log/prompts/stills.md"


def graph(prompt, seed, size, image, mask, refs, prefix):
    m = MODEL
    w, h = size
    g = {
        "12": {"class_type": "UNETLoader", "inputs": {"unet_name": m["unet"], "weight_dtype": "default"}},
        "dd": {"class_type": "DifferentialDiffusion", "inputs": {"model": ["12", 0]}},
        "38": {"class_type": "CLIPLoader", "inputs": {"clip_name": m["clip"], "type": "flux2", "device": "default"}},
        "10": {"class_type": "VAELoader", "inputs": {"vae_name": m["vae"]}},
        "6": {"class_type": "CLIPTextEncode", "inputs": {"text": prompt, "clip": ["38", 0]}},
        "26": {"class_type": "FluxGuidance", "inputs": {"conditioning": ["6", 0], "guidance": m["guidance"]}},
        "22": {"class_type": "BasicGuider", "inputs": {"model": ["dd", 0], "conditioning": ["26", 0]}},
        "25": {"class_type": "RandomNoise", "inputs": {"noise_seed": seed}},
        "16": {"class_type": "KSamplerSelect", "inputs": {"sampler_name": m["sampler"]}},
        "48": {"class_type": "Flux2Scheduler", "inputs": {"steps": m["steps"], "width": w, "height": h}},
        "img": {"class_type": "LoadImage", "inputs": {"image": image}},
        "enc": {"class_type": "VAEEncode", "inputs": {"pixels": ["img", 0], "vae": ["10", 0]}},
        "mimg": {"class_type": "LoadImage", "inputs": {"image": mask}},
        "mask": {"class_type": "ImageToMask", "inputs": {"image": ["mimg", 0], "channel": "red"}},
        "nm": {"class_type": "SetLatentNoiseMask", "inputs": {"samples": ["enc", 0], "mask": ["mask", 0]}},
        "13": {"class_type": "SamplerCustomAdvanced",
               "inputs": {"noise": ["25", 0], "guider": ["22", 0], "sampler": ["16", 0], "sigmas": ["48", 0],
                          "latent_image": ["nm", 0]}},
        "8": {"class_type": "VAEDecode", "inputs": {"samples": ["13", 0], "vae": ["10", 0]}},
        "9": {"class_type": "SaveImage", "inputs": {"images": ["8", 0], "filename_prefix": prefix}},
    }
    cond = ["26", 0]
    for i, name in enumerate(refs):
        g[f"ref{i}_load"] = {"class_type": "LoadImage", "inputs": {"image": name}}
        g[f"ref{i}_scale"] = {"class_type": "ImageScaleToTotalPixels",
                              "inputs": {"image": [f"ref{i}_load", 0], "upscale_method": "area", "megapixels": 1.0,
                                         "resolution_steps": 1}}
        g[f"ref{i}_enc"] = {"class_type": "VAEEncode", "inputs": {"pixels": [f"ref{i}_scale", 0], "vae": ["10", 0]}}
        g[f"ref{i}"] = {"class_type": "ReferenceLatent", "inputs": {"conditioning": cond, "latent": [f"ref{i}_enc", 0]}}
        cond = [f"ref{i}", 0]
    g["22"]["inputs"]["conditioning"] = cond
    return g


def plate_mask(spec, shape):
    """The polygon, feathered (0-1), in plate pixels."""
    m = np.zeros(shape, np.uint8)
    cv2.fillPoly(m, [np.int32(spec["polygon"])], 255)
    f = spec["feather"]
    return cv2.GaussianBlur(m, (2 * f + 1, 2 * f + 1), 0).astype(np.float32) / 255


def ref_image(r, dest):
    """A reference: a cut-out (assets/gen/cutouts/<name>.png) on a plain grey ground, or a picked still."""
    if r.startswith("cutout:"):
        p = cv2.imread(str(ROOT / "assets/gen/cutouts" / f"{r[7:]}.png"), cv2.IMREAD_UNCHANGED)
        s = 800 / max(p.shape[:2])
        p = cv2.resize(p, None, fx=s, fy=s, interpolation=cv2.INTER_AREA).astype(np.float32)
        canvas = np.full((1024, 1024, 3), 128, np.float32)
        h, w = p.shape[:2]
        y, x = (1024 - h) // 2, (1024 - w) // 2
        a = p[..., 3:] / 255
        canvas[y:y + h, x:x + w] = canvas[y:y + h, x:x + w] * (1 - a) + p[..., :3] * a
        cv2.imwrite(str(dest), canvas.astype(np.uint8))
    else:
        cv2.imwrite(str(dest), cv2.imread(str(ROOT / "assets/gen/stills" / r / f"{PICKS[r]}.png")))
    return dest


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("items", nargs="*")
    ap.add_argument("--seeds")
    a = ap.parse_args()
    seeds = [int(s) for s in a.seeds.split(",")] if a.seeds else SEEDSETS["m4_inpaint"]
    for item in a.items or list(CFG["items"]):
        spec = CFG["items"][item]
        base = cv2.imread(str(ROOT / "assets/gen/comps" / spec["from"] / f"{PICKS[spec['from']]}_locked.png"))
        x0, y0, x1, y1 = spec["region"]
        W, H = spec["size"]
        tmp = OUT / item / "_inputs"
        tmp.mkdir(parents=True, exist_ok=True)
        crop = cv2.resize(base[y0:y1, x0:x1], (W, H), interpolation=cv2.INTER_CUBIC)
        cv2.imwrite(str(tmp / "region.png"), crop)
        pm = plate_mask(spec, base.shape[:2])
        cv2.imwrite(str(tmp / "mask.png"), cv2.resize((pm[y0:y1, x0:x1] * 255).astype(np.uint8), (W, H),
                                                      interpolation=cv2.INTER_LINEAR))
        refs = [cc.upload_image(ref_image(r, tmp / f"ref{i}.png")) for i, r in enumerate(spec.get("refs", []))]
        image, mask = cc.upload_image(tmp / "region.png"), cc.upload_image(tmp / "mask.png")
        PROMPTS.mkdir(parents=True, exist_ok=True)
        (PROMPTS / f"{item}.txt").write_text(spec["prompt"] + "\n")
        for seed in seeds:
            dest = OUT / item / f"{item}_s{seed}_locked.png"
            raw = tmp / f"{item}_s{seed}_raw.png"
            if not raw.exists():      # the model's output; the blend below is rebuilt from it on every run (no GPU)
                g = graph(spec["prompt"], seed, (W, H), image, mask, refs, f"soi/{item}_s{seed}")
                outputs, secs = cc.run(g)
                cc.download(outputs["9"]["images"][0], raw)
                when = datetime.datetime.now().astimezone().isoformat(timespec="seconds")
                with open(LOG, "a") as f:
                    f.write(f"| {item} (inpaint of {spec['from']}, region {spec['region']}) | {seed} | {W}x{H} | "
                            f"`{dest.relative_to(ROOT)}` | {secs:.1f} | {when} |\n")
                print(f"{item} seed {seed}: {dest.relative_to(ROOT)} ({secs:.1f} s)", flush=True)
            gen = cv2.resize(cv2.imread(str(raw)), (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA).astype(np.float32)
            out = base.astype(np.float32)
            k = pm[y0:y1, x0:x1, None]
            out[y0:y1, x0:x1] = out[y0:y1, x0:x1] * (1 - k) + gen * k
            out = out.round().clip(0, 255).astype(np.uint8)
            # touch-ups: small leftovers at the polygon's edge (a shoe of the stagehand painted out), filled from
            # their surroundings (Telea), per seed
            for poly in spec.get("touchup", {}).get(str(seed), []):
                tm = np.zeros(out.shape[:2], np.uint8)
                cv2.fillPoly(tm, [np.int32(poly)], 255)
                out = cv2.inpaint(out, tm, 5, cv2.INPAINT_TELEA)
            cv2.imwrite(str(dest), out)
        takes = sorted((OUT / item).glob(f"{item}_s*_locked.png"))
        tiles = [base[y0:y1, x0:x1]] + [cv2.imread(str(t))[y0:y1, x0:x1] for t in takes]
        names = ["before"] + [t.stem.replace("_locked", "") for t in takes]
        tiles = [cv2.resize(t, (360, int(360 * (y1 - y0) / (x1 - x0))), interpolation=cv2.INTER_AREA) for t in tiles]
        for t, n in zip(tiles, names):
            cv2.putText(t, n, (6, 18), 0, 0.5, (0, 255, 255), 1, cv2.LINE_AA)
        (ROOT / "review/m4").mkdir(parents=True, exist_ok=True)
        cv2.imwrite(str(ROOT / "review/m4" / f"{item}.jpg"), np.hstack(tiles), [cv2.IMWRITE_JPEG_QUALITY, 90])


if __name__ == "__main__":
    main()
