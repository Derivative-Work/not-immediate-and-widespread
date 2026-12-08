# (Not) Immediate and Widespread

Working name: Sitting On It (the brief, this repository). A Gilbert & Sullivan-style patter song about the "Factoring in
P" rumours, the undisclosed cryptography findings and the vague official statements around them, staged as the Much
Hedging Amateur Operatic Society's one-night run (an invented village company), filmed from the back of a parish hall on
one locked camcorder. The production is visibly cheap, and that's the joke: institutions that won't show their work,
staged by a company that can't afford to hide theirs. As in a real house, the projected surtitles carry the words
being sung, and the printed programme, held up in the front row, carries every source, date and evidence tier as
its notes, so the lyric never has to (decisions 24; the brief has them on the surtitles). The words are Gemini's, revised by the human: Claude stepped aside as lyricist, citing a
conflict of interest, and a later Claude draft was stopped by an automated safety system with no reason given. The
pre-show announcement and the understudy slip say so. The human approves at each milestone gate (M1–M6), picks takes,
and supplies what the agent can't reach (Suno, other labs' apps for the audits, and the Stage Manager's two bookends,
which the human voices: decisions 6).

**Start here:** the brief is the Claude Doc (private to the creator) https://claude.ai/artifact/3hLGYUoZRXAYQy6wjFPpps (doc
`15d3e705-e2dc-4bd3-a164-d4dcb9b5ef04`, one tab, body `e9006582-29d5`): concept and look, lyrics (v5), sets, cast
and props, the pre-show announcement and understudy slip, surtitles, shot list ST01–ST18, production plan, cautions,
program insert, open items and the audit prompt. Read it with the docs tools, not a web fetch; `docs/brief.md` is a
plain-text mirror (`scripts/mirror_brief.py`). The planning chat is captured in `docs/planning_chat/`, the lyric brief
Gemini's v2 was written from in `docs/lyric_brief_v2.md`, the Suno take in `docs/suno/`, the milestone status in
`docs/plan.md`. Then read the latest entries of `log/production_log.md` and `log/human_interventions.md`.

- **Conflict of interest:** Anthropic is a party to this story (its researchers are among the discoverers, it
  co-signed the Dec 5 statement and published the lattice papers), and Claude researched and audited the song and
  wrote the brief. Any audit finding Claude rejects goes to the human. Don't suggest the stopped draft was Anthropic
  shielding itself; state each refusal with the reason it gave, or that it gave none, and stop there. Don't name or
  guess the artist Suno matched. Show no workarounds for either filter.
- **Guardrails (brief, cautions):** no guessing on stage (no prop, sign, surtitle or note says any algorithm, curve or
  key size is broken); no real people on stage (individuals appear only in the programme's notes, named and sourced; check every
  generated face against the story's cast); no logos or trade dress (company and newspaper names as plain text only);
  nothing from *The Mikado* and nothing copied from a known production (generic Victorian and Edwardian dress); no
  composer, opera or song names in any prompt; no trading signals. Every word on screen is made in code: prompt every
  sign, placard, board and scroll blank. Avoid the series' devices: Effective Immediately's rising board hands, All
  Systems Operational's broadcast frame, Did Not Sign Up's camera clocks (no timestamp overlay), Sandbox Rhapsody's
  operatic look.
- **Programme notes** (the brief's surtitle cards, `config/surtitles.json`): verbatim only inside quotation marks,
  copied from the primary page, never from the lyric or a news summary. Tier tags RUMOUR · REPORTED (UNCONFIRMED) · REPORTED · OFFICIAL STATEMENT · PUBLISHED · VERIFIED (the brief's five,
  and REPORTED since the first notes: production log 13), never rounded up. `docs/sources.md`
  lists every claim on screen with its pages (`scripts/sources.py`, from the configs and `docs/sources/index.json`):
  re-run it after any change to the notes, props, pre-show or end cards.
- **Audio:** Suno's take as generated (`audio/song/sitting-on-it-suno.wav`, 220.76 s, "The Rumor Mill") and its 11
  Suno Studio stems (`audio/stems/suno/`), all on one timeline. The stems are separations: timings from the stems,
  levels from the song. No fixed grid: beats are tracked (about 136 bpm; the take doesn't accelerate, AI changes 3).
  Sections, lines, words and each shot's span are in `timing/map.json` (`scripts/timing_map.py`). The edit's
  sound is the human's mix (`audio/mix/sitting-on-it-audio.wav`: the announcement, the song from 25.751 s, the
  applause, the instrumental cover; stems in `audio/stems/human/`; `config/look.json` `audio`; decisions 28).
- **Licence:** like the rest of the series, MIT code (`LICENSE`) and CC BY-NC-SA 4.0 video and assets
  (`LICENSE-media.md`), confirmed by the human; the take is on a paid plan ("subscribed").
- **Logs:** `log/production_log.md` gets one entry per generation, render or analysis step, with the command and output
  paths. Every human action goes in `log/human_interventions.md`. Anything the generator changed goes in
  `log/ai_changes.md`; deviations from the brief and open choices go in `log/decisions.md`. Every prompt and seed
  verbatim in `log/prompts/`; auditor outputs verbatim in `log/audits/`. Nothing is deleted: rejects go to `archive/`.
  One git commit per logged step. A contact sheet for every render goes to `review/<shot>.jpg`.
- **Seeds:** every random process reads its seed from `config/seeds.json`; main seed 541 (decisions 4).
- **Shot IDs** (ST01–ST18, ST14a) never change: inserts take a letter suffix, removals retire their ID.
- **On screen:** the surtitles are the lyric, one slide per sung line (`config/captions.json`; an SRT for the upload
  too); the programme's notes are the evidence; no other captions but the pre-show's two printed cards (decisions
  24, replacing 11; 28). Every blackout snaps with the music; the hall fades by song 219.90 s as the applause dies,
  and the end cards fade out with the mix (decisions 7–10, 28).
- **Large files** (audio, generated assets, renders, the edit) stay out of git; run `scripts/manifest.sh` after adding
  any. Log the command that regenerates them. Check `df -h ~` before big renders (91 GB free at setup).
- **Sibling projects** in `~/Projects` are reference only: read them for method, never modify them.
  `../effective-immediately` and `../buy-it-on-margin` have the pipeline this brief reuses (ComfyUI stills and LTX-2.3
  clips: `scripts/comfy_client.py`, `stills.py`, `clips.py`, `contact_sheet.py`) and the memory plan below;
  `../press-create` the latest setup and logging conventions; `../sandbox-rhapsody` the operatic look to stay clear of.
- **Tools:** Python steps run on this repo's `.venv` (`uv sync`; torch 2.8 cu128, WhisperX 3.8.6; WhisperX needs
  `NLTK_DATA=$PWD/.venv/nltk_data`). Captures use Puppeteer (`npm ci`; Chrome from `~/.cache/puppeteer`). ComfyUI in
  `~/ComfyUI` (LTX-2.3 22B, FLUX.2 [dev]) and WhisperX need the RTX 5090.

## Shared machine: memory plan

One RTX 5090 and 38 GB of RAM serve every project. Check the others are idle (`nvidia-smi`, `ps`, `uptime`) before
anything heavy, and never run two heavy jobs at once. ComfyUI will fill RAM: earlier projects saw 32–33 GB held at
idle, peaks of 37.4 GB, and batches stopped for low memory (Effective Immediately's CLAUDE.md, after Buy It on Margin
production log 20 and All Systems Operational production log 10).

1. **Before a batch:** check `free -h`, `nvidia-smi` and `df -h ~`. Nothing else on the GPU, no Blender, no training run.
2. **Start ComfyUI fresh** for the batch and record its PID.
3. **One process, one job at a time.** Never point a second script at the same ComfyUI queue.
4. **One model at a time.** Free the models (`POST /free`) between stages, and always between FLUX.2 and LTX-2.3.
5. **Sample RAM, swap and VRAM every 2 s** to `log/render_logs/`, and log the peak.
6. **Make batches resumable** (skip existing takes), so a stopped batch restarts with the same command.
7. **Afterwards:** free the models and stop the server by its PID. Confirm RAM is back to its idle level.
