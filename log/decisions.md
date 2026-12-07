# Decisions

Append-only. Deviations from the brief and choices it leaves open, each with why and who decided.

## 1. 2026-12-07 — Folder layout, pins and scripts (agent)

- The series' layout as in Press Create (`audio/ timing/ assets/gen/ assets/real/ remotion/ renders/ review/ edit/
  log/ archive/ docs/ lyrics/ config/ scripts/`), without Press Create's `blender/` and `player/`: the brief's pipeline
  is generated stills, img2vid clips and one Remotion layer (Effective Immediately and Buy It on Margin), with no 3D
  set and no live call.
- Press Create's environment pins (`package.json` and lock, `pyproject.toml` and `uv.lock`, the same as Sugar Push's)
  and its capture, manifest and ComfyUI helper scripts, names changed. Same author and MIT, so they are copied, not
  linked; the sibling stays untouched.
- The planning chat's second doc, the lyric brief for v2, is archived with the chat (`docs/lyric_brief_v2.md`): it is
  what Gemini's v2 was written from, and the snapshot doesn't carry doc contents.

## 2. 2026-12-07 — Licences: the series default (agent; for the human to confirm)

- MIT for code (`LICENSE`) and CC BY-NC-SA 4.0 for the video and assets (`LICENSE-media.md`), as in the rest of the
  series. Suno's record gives the take's ownership reason as "subscribed".

## 3. 2026-12-07 — Shot timings at M0 (agent)

- The brief's plan has no audio milestone, and its open items ask for "Shot timings, once the audio take exists". The
  take exists, so M0 builds the timing map (production log 3–5): M1–M3 then know how long each composite and loop
  must hold, and M4 cuts on it. The cuts themselves are chosen at M4.
- The take has no project tempo and no clear downbeats, so beats are tracked (136 bpm), not computed from a grid.

## 4. 2026-12-07 — Main seed 541 (agent)

- The brief names no seed. `config/seeds.json` main is 541, for Verse 1's "five-four-one pages". Every random process
  reads its seed from there by name.
