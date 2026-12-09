# Production log

Append-only. One entry per generation, render or analysis step, with the command and output paths. Planning-chat
message numbers follow `docs/planning_chat/planning_chat.md` (snapshot index + 1).

## 1. 2026-12-07 — Project setup and captures

- **Brief** read with the docs tools (doc `15d3e705-e2dc-4bd3-a164-d4dcb9b5ef04`,
  https://claude.ai/artifact/3hLGYUoZRXAYQy6wjFPpps): its one tab ("Tab 1", body `e9006582-29d5`) at rev 22. Raw read
  kept as `docs/brief_reads/main_tab_rev22.json`; mirrored with
  `python3 -I scripts/mirror_brief.py docs/brief_reads/main_tab_rev22.json docs/brief.md "one tab"` (Press Create's
  converter with this doc's link).
- **Planning chat:** `node scripts/fetch_share.mjs https://claude.ai/share/619d6772-0ad6-4479-a0fc-03e7dbd979b8 docs/planning_chat/planning_chat`
  → `planning_chat.json` (snapshot "Factoring in P rumors", taken 2026-12-07T06:05:56Z, 43 messages, indices 0–42
  with none missing, 2026-11-25T20:03Z to 2026-12-07T05:53Z); `python3 -I scripts/chat_snapshot_to_md.py … > planning_chat.md`
  (1,535 lines). The snapshot's only email-like strings are two from quoted sources (a mailing list and a forum
  user's handle); none is the human's. The files on 13 messages aren't served with a shared snapshot
  (`viewer_can_access_files` false): Claude's edits to the chat project's notes file (`claude/factoring-in-p-notes.md`)
  and the human's "Gemini's sources" (message 19).
- **Lyric brief:** the chat's second doc, "Sitting On It: Lyric Brief for v2" (https://claude.ai/artifact/HthDMTLjWPZz7as77uBDxN,
  doc `88c9eed6-…`, rev 14, message 24), read with the docs tools and transcribed to `docs/lyric_brief_v2.md`: what
  Gemini was given for v2 after Claude's own draft was stopped (message 22). The snapshot doesn't carry doc contents.
- **Suno take:** `node scripts/fetch_suno.mjs https://suno.com/s/QQx8ufzr75Gtdz4i docs/suno` (resolves to
  `suno.com/song/6205c5b5-…?sh=QQx8ufzr75Gtdz4i`, 30 JSON responses);
  `python3 -I scripts/suno_clip.py docs/suno 6205c5b5-8fb7-45b4-b168-ca325f09292b` → `docs/suno/clip.json`,
  `docs/suno/lyrics.txt` (copied to `lyrics/as_pasted.txt`). Settings and prompt in `log/prompts/m0_suno.md`. The page
  counted 2 plays at capture; loading it may have added one. The record's media URL (an `m4a-opus` stream) wasn't
  fetched: the take comes from the human's own download (entry 2), as on Press Create (its decisions 4).
- **Lyrics as pasted** = the brief's v5 with two small differences: "GPUs" where v5 has "G-P-Us" (Verse 1, line 3),
  and a comma after "fifty K" (Verse 3, line 1) (`difflib`, no other difference).
- **Environment:** `PUPPETEER_SKIP_DOWNLOAD=1 npm ci` from Press Create's `package.json` and lock (renamed; puppeteer
  24.43.1, remotion 4.0.534; Chrome 148.0.7778.97 in `~/.cache/puppeteer`); `uv sync --locked` from Press Create's
  `pyproject.toml` and `uv.lock` (renamed; torch 2.8.0+cu128, WhisperX 3.8.6, librosa 1.0.0). NLTK data copied from
  Press Create's `.venv` (`go-w`). Capture scripts (`fetch_share.mjs`, `fetch_suno.mjs`, `fetch_page.mjs`,
  `chat_snapshot_to_md.py`, `suno_clip.py`, `mirror_brief.py`), `manifest.sh`, `wait_idle.sh` (now watching every other
  project, not only Sugar Push), `comfy_client.py` and `contact_sheet.py` from Press Create at b84cec4.
- **Machine at start:** GPU idle (RTX 5090, 291 MiB in use); load 0.5; a `tar | zstd` of `~/Projects/sugar-push` running
  (CPU only); 34 GB RAM available; 91 GB free on `~` (91% used).

## 2. 2026-12-07 — Audio import

Unzipped into an empty scratch folder, probed, then copied with `cp -p`; every copy's sha256 matches its source.
Git-ignored; in the manifest.

| File | Source | Format | Length | Notes |
| --- | --- | --- | --- | --- |
| `audio/song/sitting-on-it-suno.wav` | `~/Downloads/sitting-on-it.wav` (file time 2026-12-07 01:01 local) | WAV 48 kHz stereo s16 | 220.760 s | Suno's export: comment "made with suno; created=2026-12-07T06:01:11Z; id=6205c5b5-…"; −16.9 LUFS integrated, LRA 9.2 LU, true peak −2.5 dBFS; sha256 `7476d9ff…` |
| `audio/stems/suno/` (11) | `~/Downloads/sitting-on-it-stems.zip` (01:03; sha256 `58d284ca…`) | WAV 48 kHz stereo s16 | 220.760 s each | Suno Studio's export: comment "made with suno studio; created=2026-12-07T06:02:44Z"; its names kept: 0 Lead Vocals, 1 Backing Vocals, 2 Drums, 3 Bass, 4 Guitar, 5 Keyboard, 6 Percussion, 7 Strings, 8 Synth, 9 Brass, 10 Woodwinds |

## 3. 2026-12-07 — Audio checks (CPU)

`OMP_NUM_THREADS=4 nice .venv/bin/python -I scripts/m0_audio_checks.py` → `timing/m0_audio_checks.json` (17 s, 0.9 GB
peak RSS).

- **The stems are separations, not the song's parts.** Their sample-level sum misses the song by −6.5 dB of residual
  (−7.3 dB at the best single gain, 0.82), −11.0 to −3.6 dB per 5 s window (median −7.5). Timings come from the
  stems; levels from the song.
- **What sounds where** (10 ms RMS above −50 dBFS): strings 201 s and lead vocal 202 s of the 221 s, brass 173 s,
  bass and keyboard about 112 s each, synth 71 s, guitar 49 s, backing vocals 42 s, woodwinds 24 s, drums 11 s,
  percussion 7 s. Loudness (EBU R128, integrated): lead −19.7, backing −15.8, strings −25.7, brass −27.1, drums −29.7
  LUFS; the rest −32 to −39. A pit orchestra of strings and brass, as the style prompt asked; the "rock drums" it
  excluded are a few seconds of hits.
- **No silences:** nothing below −60 dBFS for 0.3 s or more. Sound from 0.16 s to the end of the file.
- **Tempo:** librosa's beat tracker on the strings, percussion, drums and bass stems: 136.0 bpm overall, 129–144 bpm
  per 8 beats with no trend (beat 0.44 s). The windowed tempogram flips between half and double time and isn't
  reliable on this song. Meter and downbeats aren't settled.

## 4. 2026-12-07 — Transcripts (GPU, WhisperX)

GPU idle and the machine quiet but for Sugar Push's archive job (CPU). `scripts/m0_transcribe.sh` runs
`scripts/transcribe_vocals.py` (Press Create's, WhisperX 3.8.6, large-v3, word timestamps) on the lead and backing
stems and the song → `timing/whisper_{lead,backing,song}.json` with logs (16, 7 and 9 s). Peak 7.2 GB VRAM and 8.2 GB
RAM in use system-wide (2 s samples, `log/render_logs/m0_transcribe_mem.log`).

- The lead stem carries every line, the ensemble's included; the backing stem carries the ensemble's lines (39–42 s,
  46–50 s, 98–124 s, 187–193 s, 206–209 s).
- Heard against v5 (to check by ear, AI changes 2): "merged the tune to" for "merged the two into"; "It's impede now"
  (lead) and "it's empty now" (backing) for "It's in P now"; the final chorus's first line heard three ways. The
  rest matches v5 word for word but for Whisper's spelling of numbers and initials.
- **The ending:** "No name." 208.9–210.0 s; "So kindly migrate." 211.0–212.6 s over the orchestra's decay; the
  orchestra plays on from about 212.8 s; then the take starts the line again, "So kindly, my girl" in the pass, from
  219.95 s to the end of the file at 220.76 s, cut off mid-word.

## 5. 2026-12-07 — Lyrics as sung (draft), the shot list and the timing map (GPU, WhisperX align)

- **Lyrics as sung (draft):** `lyrics/as_sung.txt`, from the lyrics as pasted, with section names for the map, `e| `
  on the ensemble's lines, the cut-off repeat at the end, and `# CHECK` notes where the human's ear decides.
- **Shot list:** `config/shots.json`, the brief's 18 shots verbatim, each with an anchor on the lyric (or, for ST01,
  before the song).
- **Timing map:** `NLTK_DATA=… .venv/bin/python -I scripts/timing_map.py` (from Press Create's; config
  `config/timing.json`) → `timing/map.json`: the 494 tracked beats (median 136.1 bpm), 9 sections, 48 lines and 474
  words force-aligned on the lead stem, and each shot's span, in seconds and 30 fps frames. 5 words score under 0.3
  (the "P" of "in P", the final chorus's "what", three unstressed words).

| Section | Start (s) | Last word ends (s) | Next section (s) | Gap after the last word (s) |
| --- | --- | --- | --- | --- |
| Intro (overture) | 0.00 | — | 7.04 | — |
| Verse 1 | 7.04 | 38.24 | 39.05 | 0.81 |
| Act 1 chorus | 39.05 | 67.28 | 68.44 | 1.16 |
| Verse 2 | 68.44 | 97.61 | 97.73 | 0.12 |
| Act 2 chorus | 97.73 | 123.84 | 126.66 | 2.82 |
| Verse 3 | 126.66 | 151.22 | 152.73 | 1.51 |
| Bridge | 152.73 | 187.35 | 187.35 | 0 |
| Final chorus | 187.35 | 210.16 | 211.00 | 0.84 |
| Outro (spoken line, coda, cut-off repeat) | 211.00 | 212.42; the repeat 220.00–220.62 | end of file 220.76 | — |

| Shot | Span (s) | Length (s) | Anchor |
| --- | --- | --- | --- |
| ST01 | before 0.00 | open | House lights, closed curtain, the pre-show announcement (about 30 s in the brief) |
| ST02 | 0.00–7.04 | 7.0 | The overture: the curtain opens |
| ST03 | 7.04–18.76 | 11.7 | Verse 1, lines 1–3 (blog comment, GPU records) |
| ST04 | 18.76–39.05 | 20.3 | Verse 1, lines 4–8 (papers, "Galactic", "dramatically slower") |
| ST05 | 39.05–67.28 | 28.2 | Act 1 chorus |
| ST06 | 67.28–68.44 | 1.2 | Blackout: the chorus's last word to Verse 2 |
| ST07 | 68.44–75.52 | 7.1 | Verse 2, lines 1–2 (NSA, eight firms) |
| ST08 | 75.52–83.18 | 7.7 | Verse 2, lines 3–4 (RSA proposed, Chrome) |
| ST09 | 83.18–90.04 | 6.9 | Verse 2, lines 5–6 (FT, NYT) |
| ST10 | 90.04–97.73 | 7.7 | Verse 2, lines 7–8 (UK NCSC; the orchestra drops out 94.0–96.5) |
| ST11 | 97.73–123.84 | 26.1 | Act 2 chorus |
| ST12 | 123.84–126.66 | 2.8 | Blackout |
| ST13 | 126.66–134.09 | 7.4 | Verse 3, lines 1–2 (Bitcoin, realized losses) |
| ST14 | 134.09–151.22 | 17.1 | Verse 3, lines 3–6 (P=BQP, the estimates) |
| (none) | 151.22–152.73 | 1.5 | Verse 3 to the Bridge: the brief has no blackout here, though the flat changes (plan, open question 5) |
| ST15 | 152.73–177.67 | 24.9 | Bridge, lines 1–6 (the Dec 5 statement) |
| ST16 | 177.67–187.35 | 9.7 | Bridge, lines 7–8 (EO 14412, TLS 1.3, the contractor rule) |
| ST17 | 187.35–212.42 | 25.1 | Final chorus and the spoken line |
| ST18 | 212.42–220.00 | 7.6 | The coda, to the cut-off repeat |

- **Pace by section** (inline, from the map): tracked tempo 136 bpm in every section (129 in Verse 3); the soloist's
  median rate 4.9 syllables/s in Verse 1, 4.8 in Verse 2, 4.2 in Verse 3 and 4.2 in the Bridge. The take doesn't speed
  up (AI changes 3).

## 6. 2026-12-07 — Repository, licences, plan

- Layout after Press Create and the brief (decisions 1); `CLAUDE.md`; `.gitignore`; `config/seeds.json` (main 541,
  decisions 4); `LICENSE` (MIT), `LICENSE-media.md` and `LICENSES/CC-BY-NC-SA-4.0.txt` (decisions 2).
- Plan: `docs/plan.md` (milestones M0–M6 from the brief, open questions for the human).
- `scripts/manifest.sh` → `MANIFEST.sha256`.

## 7. 2026-12-07 — Listening clips and two of the brief's open items (CPU, web search)

- **Listening clips** for the lyric checks, cut with `ffmpeg -ss A -to B -i <file> -c:a pcm_s24le audio/check/<name>.wav`
  from the song and the lead and backing stems: `v1_merged_two_into_{song,lead}` (35.5–38.6 s),
  `act1_in_p_now_{song,lead,backing}` (38.8–42.6 s), `final_first_line_{song,lead,backing}` (186.5–194.5 s) and
  `ending_song` (207.5 s to the end).
- **"Usually played by Claude"** (the announcement; brief, open items): the briefs, READMEs and logs of the 14 earlier
  projects in `~/Projects` all credit the lyrics to Claude (drafted by Claude; Sandbox Rhapsody's merged by the human
  from Claude's drafts, Ghost in the Machine's drafted in its planning chat). Earlier channel songs named in those
  briefs (Did Not Sign Up, Three Hours Blues, Twelve Months, Default On) have no project here to check.
- **The society's name** (brief, open items): a web search for "Much Hedging" with "operatic society" and with
  "village" found neither; the nearest real names are Much Hadham (Hertfordshire) and Hedgerley (Buckinghamshire).
  Proposed in `docs/plan.md` for the human.

## 8. 2026-12-07 — M0 gate: shot list, lyrics and timing map updated (CPU, GPU align)

- `config/shots.json`: ST14a inserted (decisions 8); ST18 ends at the trim, 219.90 s (decisions 7).
  `scripts/timing_map.py` takes a time as a shot's end (`to_s`).
- `lyrics/as_sung.txt`: the checks settled by ear (human interventions 5); no word changed.
- `NLTK_DATA=… .venv/bin/python -I scripts/timing_map.py` → `timing/map.json`: words as before; ST14a 151.22–152.73 s
  (1.51 s), ST18 212.42–219.90 s (7.48 s).
- `CLAUDE.md`, `docs/plan.md` and `LICENSE-media.md` updated for the title and the answers.

## 9. 2026-12-07 — M1 stills, batch 1: 42 takes (GPU, FLUX.2 [dev])

- **Setup:** `config/stills.json` (20 items: the hall plate, the four flats, eight props and seven cast references,
  decisions 12; every surface prompted blank); `config/seeds.json` `m1_stills` [541, 542, 543, 544];
  `scripts/stills.py` (Effective Immediately's FLUX.2 graph, this project's paths); `scripts/comfy_batch.sh`
  (Effective Immediately's, unchanged); `scripts/comfy_client.py` client id `sitting-on-it`;
  `scripts/contact_sheet.py` reads `assets/gen/stills/` and `config/picks.json`.
- **Command:** `scripts/comfy_batch.sh m1_stills '.venv/bin/python -I scripts/stills.py'` →
  `assets/gen/stills/<item>/<item>_s<seed>.png`; prompts verbatim in `log/prompts/stills/<item>.txt`, one row per take
  in `log/prompts/stills.md`; console `log/render_logs/m1_stills.out`, server `m1_stills_comfy.log`, memory
  `m1_stills_mem.log`.
- **Run:** 01:37–02:07 local, 42 takes: the plates 113–137 s each at 2560×1440, the rest about 36 s.
- **Memory:** lowest available 1.9 GB (01:44), under 4 GB for 816 of the 895 samples (ComfyUI holds the RAM, as in
  the sibling projects), peak swap 9.3 GB, peak VRAM 31.3 GB; never near the 1 GB stop. 35.8 GB available after the
  server stopped.
- **Contact sheets:** `.venv/bin/python -I scripts/contact_sheet.py review/m1/<sheet>.jpg <thumb height> <items>` →
  `review/m1/plate_closed.jpg`, `flats.jpg`, `props.jpg`, `cast.jpg`.
- **Review (agent):**
  - **The plate:** all four takes have the bedsheet, the easel with a blank board, footlights, folding chairs and the
    audience from behind, and no lettering or logos. None has the short curtain (each reaches the floor) or a clear
    sag; the stage is about a third of the frame width, so the push-ins would crop deep; s541's and s542's windows
    show daylight (prompted covered); s543 and s544 hang the bedsheet over the arch; s542 has a small object dangling
    from the ceiling. Retaken as version 2 (production log 10).
  - **The flats:** all eight takes are usable and blank. Provisional picks: the Mill s541 (s542's tower carries a
    small dark mark like a sign), the Ministry s541, the Exchange s542 (its rope reads as a chart line), the Laboratory
    s542.
  - **The props:** all blank; s541 picked for each. The price tags came out about 1:2, not tiny against enormous: the
    gag's scale is set in the composite or at M4.
  - **The cast:** no lettering or logos; the faces are invented and none looks like the story's named people at a
    glance (the M5 frame check compares them properly). Picks: the Herald s542, the Rumour Chorus s541 (six people,
    not seven), the Officials s541, the Messengers s541, the stagehands s541, the Stage Manager s541 (the clipboard's
    sheet shows lines in the back view, tiny at stage distance; covered or redrawn at M4 if it reads as text). Both
    Spokespeople takes have the young-man face the Officials and Messengers have, so the stage would read as one face:
    retaken as two older women (version 2).
- **Picks:** `config/picks.json`, the agent's, provisional until the M1 gate.

## 10. 2026-12-07 — M1 retakes: the plate (version 2) and the Spokespeople (GPU, FLUX.2 [dev])

- **Prompts** (`config/stills.json`, `"v": 2`, stems `<item>_v2`; version 1's prompts stay in
  `log/prompts/stills/<item>.txt`): the plate zoomed in so the stage and the bedsheet fill the middle of the frame, the
  curtain's hem clear of the floor along its whole width and its top sagging, the bedsheet pinned to the wall without
  covering the arch, the ceiling lights off and the windows curtained; the Spokespeople as two older women with
  identical grey bobs and spectacles.
- **Command:** `scripts/comfy_batch.sh m1_stills_r2 '.venv/bin/python -I scripts/stills.py plate_closed
  cast_spokespeople'`, 02:09–02:18 local → `plate_closed_v2_s541`…`s544`, `cast_spokespeople_v2_s541`, `s542`; logs
  `log/render_logs/m1_stills_r2{.out,_comfy.log,_mem.log}`.
- **Memory:** lowest available 1.1 GB (02:10:59, while the models loaded), 0.1 GB above the wrapper's stop; peak swap
  10.3 GB, peak VRAM 31.3 GB; 35.4 GB available after.
- **Review (agent):** v2 s541 has the stage at about 40% of the frame width (a third before), the curtain's hem lit
  from beneath along its width (it reads short), a swagged pelmet sagging in two dips, the bedsheet clear above the
  arch, the windows curtained, the easel's board blank, two lamps on stands and the audience from behind; one man at
  the far left shows his spectacles in part profile, small and dark. s542 and s543 drape the bedsheet over the arch,
  s544 hangs it across the top of the stage opening, and s542 again has something dangling from the ceiling.
  Provisional picks: the plate v2 s541; the Spokespeople v2 s541 (s542 is more caricatured).
- **Plate mask** for M2: `config/plate.json` (decisions 13): the stage polygon, and the easel, the two lamps and the
  three heads in front of the stage kept from the plate (drawn by hand: the curtain's shadows are as dark as the
  heads, so a threshold can't separate them).
- **Found:** the M0 transcription's memory sampler (production log 4) was still running and had been appending to
  `log/render_logs/m0_transcribe_mem.log` since 01:35; stopped, and the file cut back to its committed length.

## 11. 2026-12-07 — Surtitle sources archived and checked (web; a subagent)

- **What:** the pages behind every surtitle (the brief's Surtitles section and the audit prompt's sources, the lyric
  brief's quote bank), saved about 07:10–07:31 UTC with `node scripts/fetch_page.mjs <url> docs/sources/<slug>` (the
  visible text and the HTML), PDFs with `curl` and `pdftotext`, Federal Register API searches as JSON. Report:
  `docs/surtitle_sources.md`: per item the verbatim text, speaker, date, URL, saved file, primary or secondary, and
  tier. All 141 quoted strings were found in their saved files with `grep -F`.
- **Who:** a subagent (another Claude instance the agent started, briefed with the brief's rules and the conflict of
  interest); nothing committed or run on the GPU by it. The agent re-checked the main discrepancies in the saved files
  (nine firms on both live Dec 2 pages, Meta included, against eight in the Guardian's Dec 3 report; Curran's "this
  rumor has persisted for about ten days"; the Nov 23 "factoring is in P now…" comment; The Record's "The NCSC has not
  revised its timetable"; the agencies' "immediate and widespread" against the labs' "aren’t an immediate threat to
  the public") and the pre-release title's hash (SHA-256 matches Hoskinson's posted value; SHA3-256 doesn't).
- **Coverage:** 26 items verbatim from primary pages; 7 only from secondary reports (the Nov 21 post, the FT and NYT
  reports, the NCSC line, Bitcoin under $50,000, Bünz's estimate, the embedded-engineers report); the Nov 25 all-caps
  "can break RSA" post not found; Axios, the FT, the NYT, the NSA advisory PDF, the protected Nov 21 account, the
  Mersenne forum and the Wayback Machine wouldn't open.
- **Discrepancies** with the brief and the lyric are listed in the report and put to the human (`docs/plan.md`, M1
  gate); nothing in the brief, the lyric or the shot list was changed.
- **Kept:** the pages' text, the JSON and the EO 14412 and M-26-15 PDFs in git; the HTML dumps and the four lattice
  papers in the manifest (`.gitignore`; `scripts/manifest.sh` now covers `docs/sources`).

## 12. 2026-12-07 — M2 composites, batch a: the open stage and the Mill (GPU, FLUX.2 [dev]; CPU lock)

- **Config:** `config/stills.json` style `comp`; `plate_open` (reference: the picked plate) and `comp_mill`
  (references: the plate, the Mill flat, the Herald, the Rumour Chorus and the stagehands, the provisional picks, named
  "image 1" to "image 5" in the prompt in that order).
- **A false start:** the first launch refused (`log/render_logs/m2_comps_a.out`): the wrapper's check for a running
  ComfyUI matched the agent's own shell line, which contained the pattern. Nothing was running; relaunched alone.
- **Command:** `scripts/comfy_batch.sh m2_comps_a1 '.venv/bin/python -I scripts/stills.py plate_open comp_mill'`,
  02:21–02:37 local → `plate_open_s541`, `s542` (141–161 s each) and `comp_mill_s541`, `s542` (359–367 s each with
  five references). Memory: lowest available 1.8 GB, peak swap 9.5 GB, peak VRAM 31.3 GB.
- **Lock:** `.venv/bin/python -I scripts/lock_plate.py <item>` → `assets/gen/comps/<item>/<stem>_locked.png` and
  `review/m2/<item>.jpg` (the take, the locked still, the difference outside the stage):

| Take | Inliers | Median error | Corners moved | Hall difference |
| --- | --- | --- | --- | --- |
| plate_open_s541 | 321/351 | 0.47 px | 0.6 px | 7.6/255 |
| plate_open_s542 | 130/163 | 0.73 px | 5.5 px | 7.9/255 |
| comp_mill_s541 | 314/343 | 0.43 px | 0.4 px | 6.5/255 |
| comp_mill_s542 | 63/131 | 0.79 px | 50.9 px | 20.5/255 |

- **Review (agent):** `plate_open_s541` (the curtains drawn to the sides, a bare black stage) picked. `comp_mill_s541`:
  the Herald centre stage singing, arm out, the Rumour Chorus around the windmill flat in front of the house curtain,
  the hall unchanged; but no stagehand at the crank, and the planet hung over the hall, outside the stage, so the lock
  dropped it (decisions 14). `s542` has the stagehand at the crank and the box, but it reframed the hall: after the lock
  its performers stand nearly as tall as the arch, and the mask cuts the chorus at the left. Picked `s541`.
- **Before the next batch:** the other four composites' prompts keep everything inside the proscenium opening, the
  performers about half its height, nothing hanging in the hall.

## 13. 2026-12-07 — Surtitles drafted from the checked sources (CPU)

- `config/surtitles.json`: 39 cards across ST03–ST17, each tied to the lyric lines it spans (`timing/map.json`), with
  its quotes (45, each naming its saved page), the production's own words outside quotation marks, the credit and the
  tier. Eight cards wait on the human (gate questions 3.1–3.4, 3.6–3.8); the contractor-rule card is rechecked on
  release day (M6); the Chrome "as new information emerges" card is optional (brief).
- `.venv/bin/python -I scripts/surtitles_check.py`: every quote found verbatim in its page, every quotation in a card's
  own words found in its pages, every line key in the map, every tier the brief's. First run: two quotes pointed at
  the wrong page (the released title is in the repository's README, not the paper's text layer; the Guardian's "RSA,
  is untouched" is in its news report, not the explainer); fixed. Second run: 39 cards, 45 quotes, 0 problems.
- Tiers follow the report, never rounded up: Roberts' denial and Aaronson's relayed $1bn share one card at REPORTED
  (UNCONFIRMED); the NCSC line is an official's words as reported by The Record and the FT.

## 14. 2026-12-07 — M2 composites, batch b: the Ministry, the Exchange, the Laboratory, the company (GPU; CPU lock)

- **Command:** `scripts/comfy_batch.sh m2_comps_b '.venv/bin/python -I scripts/stills.py comp_ministry comp_exchange
  comp_lab comp_company'`, 02:39–03:28 local, eight takes of 359–429 s (five or six references each). Memory: lowest
  available 1.9 GB, peak swap 9.7 GB, peak VRAM 30.6 GB; 35.9 GB available after.
- **Lock:** `.venv/bin/python -I scripts/lock_plate.py <item>` for each → `assets/gen/comps/`, `review/m2/<item>.jpg`.
  Seed 541 kept the plate's framing every time (corners moved 0.3–3.8 px, hall difference 5.3–5.8/255); seed 542
  reframed every time (corners moved 9.8–34.7 px, hall difference 7.7–19.3/255).
- **Review (agent):**
  - **The Ministry:** neither take works. s541 dresses the Herald in an Official's grey suit, and s542 leaves him out;
    in both the Officials hide the padlocked door that ST08 pushes in on. Retaken as version 2 (production log 16).
  - **The Exchange s541** (picked): the blank chalkboard with its rope line clear for the chalkboard correction, a
    stagehand at the board, the Herald small at the right. s542's Herald stands nearly as tall as the arch in front of
    the board.
  - **The Laboratory s541** (picked): both doors open, the two Spokespeople reading in the doorways, the Herald centre,
    two stagehands kneeling over the long scroll. s542 has the doors shut and larger figures.
  - **The company s541** (picked): the whole company with arms out in front of the Laboratory flat. s542's crowd is
    cut by the mask at both sides.
- **Also redone:** the Mill as version 2, for the stagehand at the crank that s541 lacks (production log 16).

## 15. 2026-12-07 — M4 first pass: the edit in Remotion (CPU)

- `config/look.json` (the frame, the bedsheet's and the easel board's corners in plate pixels, measured by eye at 3x;
  the projection, surtitle type, camcorder look, pre-roll and trim), `config/edit.json` (what each shot shows until
  M3's clips: the locked stills, two pushes that keep the bedsheet in frame, the three blackouts),
  `scripts/stage_public.py` (hard-links the picks and the song into `remotion/public/gen/`), and `remotion/src/`:
  `Edit.tsx`, `components/Stage.tsx` (shots, pushes, blackouts, ST02's stepped curtain as a placeholder),
  `components/Surtitles.tsx` (cards timed on their lines, corner-pinned into the bedsheet; the slide brightens the
  sheet and the type is where the light isn't), `components/EaselSign.tsx` (the society's name and the title on the
  plate's board, so it stays up in every shot), `look/Camcorder.tsx` (soft, flat, per-frame grain, vignette; no
  timestamp), `look/pin.ts` (Effective Immediately's corner pin), the song with the trim's fade (219.1 to 219.90 s,
  from the coda's last chord at 219.0 s). Font: Old Standard TT (OFL), copied from Press Create.
- **Test frames:** `npx remotion still Edit scratch/m4test/e<t>.png --frame=<900 + 30 t>` for song times 9, 24, 43
  and 160 s → `review/m4/first_pass_frames.jpg`. The cards read on the sheet; the ST04 push keeps it in frame. A
  first attempt through a `Freeze` composition rendered the pre-roll for every time; removed. Then the credit line
  was enlarged and short cards set larger.

## 16. 2026-12-07 — M2 retakes: the Ministry and the Mill, version 2 (GPU; CPU lock)

- **Prompts** (`config/stills.json`, `"v": 2`): the Herald "in exactly his costume from image 3"; the Ministry's door
  in the centre, "clearly visible and unobstructed", the Officials two to its left and three to its right, one
  stagehand at the padlock and another at the trunk; the Mill's stagehand at the right-hand edge of the flat with both
  hands on the crank. The planet and the box left out (decisions 14).
- **Command:** `scripts/comfy_batch.sh m2_comps_c '.venv/bin/python -I scripts/stills.py comp_ministry comp_mill
  --seeds 541,543,544'`, 03:32–04:10 local, six takes of 359–385 s (seed 541 again, since it alone has kept the
  plate's framing). Memory: lowest available 2.0 GB, peak swap 9.7 GB, peak VRAM 30.4 GB.
- **Lock:** seed 541's takes moved 0.7–0.8 px; 543's and 544's 11.7–17.8 px.
- **Review (agent):**
  - **The Ministry v2 s541** (picked): the Herald in his green coat, the padlocked door visible between the columns,
    two stagehands kneeling at the padlock, the open trunk at the right; three Officials (the brief has 4–6; gate).
    s543 hides the door behind five Officials and has no Herald; s544 shows the door clearly but no Herald.
  - **The Mill:** s543 and s544 put the stagehand at the crank but outside the arch, so the lock cuts him in half;
    s541 has no one at the crank. The first version's s541 stays picked; the turning sails are planned in code, as a
    cut-out of the sails (gate).
- **Gate numbering:** the plan's gate gained a question on the composites, so the source questions are now 4.1–4.10
  (production log 13 called them 3.n); `config/surtitles.json`'s `gate` fields renumbered to match.

## 17. 2026-12-07 — M3 tests: LTX-2.3 clips pinned at both ends (GPU)

- `scripts/clips.py` and `config/clips.json` (Sugar Push's LTX graph without its IC-LoRA: the distilled checkpoint,
  1280×704, 8 steps, 30 fps; the picked composite cropped to the stage and some hall as the first frame, and as the
  last frame for a loop); `config/seeds.json` `m3_clips` [541, 542]. Tests only, on the Laboratory composite; outputs
  `assets/gen/clips/test_*`, prompts in `log/prompts/clips/`, takes in `log/prompts/clips.md`.
- **Test 1:** `scripts/comfy_batch.sh m3_test '.venv/bin/python -I scripts/clips.py test_lab_loop'` (04:10, 54 s; 161
  frames, last frame at full strength). Faces and hands hold and the camera stays put, but nothing moves: the stage
  differs from the first frame by 1.4/255 at most, the same as the hall (`review/m3/test_loop_full_strength.jpg`).
- **Test 2:** `scripts/comfy_batch.sh m3_test2 '.venv/bin/python -I scripts/clips.py test_lab_free test_lab_loop06'`
  (04:12, 63 and 38 s), a livelier prompt. With no last frame (`test_lab_free`) the stage changes by up to 26/255, but
  the scene drifts (the Herald wanders to the left, a stagehand walks off, the centre door shuts) and so does the
  camera (the hall by up to 8.9/255), which the plate lock can't hide. With the last frame at 0.6
  (`test_lab_loop06`) the Herald throws his arms wide and points, then returns to his pose; the stage changes by up to
  7.2/255, the hall by 1.3 (`review/m3/tests_free_vs_loop06.jpg`). Adopted for M3 (decisions 15).
- **Memory:** test 2 fell to 0.6 GB available at 04:12:50 while LTX loaded (two samples under 1 GB, one short of the
  wrapper's stop); peak swap 11.4 GB. `scripts/comfy_batch.sh` replaced by Press Create's, which starts ComfyUI with
  `--disable-pinned-memory` (Sugar Push's flag; Press Create's LTX runs kept 20–26 GB available). Every batch after
  this one uses it.
- **Review sheet** of the provisional picks: `review/m2/picks.jpg`.

## 18. 2026-12-07 — M3: the first clip batch, three A/B tests, and the hall held (GPU; CPU lock)

- **Set-up:** `config/clips.json` (30 clips for the five composites, with modes `loop`, `arrive` and `free`;
  `scripts/clips.py`), and `scripts/lock_clips.py`, which holds each frame to its composite (SIFT on the hall, a
  RANSAC similarity), records the hall's light per frame, and flags 'spill' (a performer crossing the stage edge) and
  'cover' (something passing in front of the lens). A sheet per take: `review/m3/<take>.jpg`.
- **Batch a:** `scripts/comfy_batch.sh m3_clips_a '.venv/bin/python -I scripts/clips.py lab_arrive'
  '.venv/bin/python -I scripts/clips.py --skip-tests'`, 06:01–06:22, stopped by the agent after 13 of 30 clips
  (lab_arrive, mill_a–h, min_arrive, min_a–e; 44–72 s each; lowest available RAM 23.2 GB with
  `--disable-pinned-memory`). Ten of the 13 invent people: villagers who run across and off into the hall (mill_a,
  b, f, g), a blurred figure passing in front of the lens around frame 96 (mill_c, d, e, min_a, min_e: the model's
  way back to the last frame), the Officials' entrance starting out of the plate's framing and walking through the
  hall (min_arrive), three Messengers instead of two, one leaving through the hall (min_c). The lock itself works:
  loops move at most 1.6 px, and a free clip's drift is mostly light, not position. Usable: lab_arrive (both doors
  swing open in unison and the lights come up), min_b.
- **A/B 1** (`m3_ab`, 8 clips on mill_e's and min_a's prompts): 161 frames with a longer negative prompt and a
  "no one enters or leaves" sentence (v1); a guide back to the composite at frame 80 (v2); a tight 1600×640 crop of
  the stage (v3; v4 at 241 frames). Passers-by in every one; the mid guide and the tight crop were worse (spill
  23–69%). The negative prompt can't help: the distilled checkpoint samples at CFG 1, where it isn't used.
- **A/B 2** (`m3_ab2`, 6 clips, the audience sentence dropped): free (c1), loop at 0.3 (c2) and at 0.6 (v5).
  Passers-by in all, and a camera crane in one.
- **A/B 3** (`m3_ab3`, 5 clips): the hall held. The composite is encoded as a still video, and a noise mask
  (`LTXVSetVideoLatentNoiseMasks`, from ComfyUI-LTXVideo) lets the sampler change only the stage, dilated 24 px;
  the first frame stays in place on top. Spill 0–0.3%, cover 2–6%: no passers-by and no wipes in any of the five.
  The motion is calmer, most in the 241-frame loops; free with the hall held lets the set itself drift (h3).
- **Adopted** for the remake (decisions 17). Batch a's clips are marked `retired` in `config/clips.json` (kept, with
  their prompts) and remade with new IDs (`<id>2`) in batch b (production log 19). Every take is in
  `log/prompts/clips.md`, every prompt in `log/prompts/clips/`.

## 19. 2026-12-07 — M3: the production clips, the hall held (GPU; CPU lock)

- **Batch b:** `scripts/comfy_batch.sh m3_clips_b '.venv/bin/python -I scripts/clips.py --skip-tests'`, 06:45–07:20,
  32 clips (`<id>2` in `config/clips.json`; 43–80 s each; lowest available RAM 20.0 GB, peak VRAM 31.3 GB), then
  `.venv/bin/python -I scripts/lock_clips.py`. Every take: shift ≤ 0.5 px, spill ≤ 0.8%, cover ≤ 25% (the
  entrance, where the stage starts empty). No passers-by, no wipes, nobody through the hall.
- **What works** (`review/m3/<take>.jpg`):
  - **The Mill:** the Herald's patter on the spot (a2, b2, i2, j2); pointing up and down (c2); the chorus whispering,
    bouncing, huddling and swaying (e2–h2). **LTX turns the sails** where asked (e2: a full turn and back; g2), so
    the code sails (decisions 16) may not be needed.
  - **The Ministry:** the Officials and the Herald file in from the right wing and land on the composite
    (min_arrive2, ST07); the padlock business (b2); the Messengers cross with blank placards (c2, ST09; three of
    them, not the brief's two); a Messenger hands the Herald his card (d2, ST10); the Officials deadpan in unison
    (e2–g2).
  - **The Exchange:** a Messenger with a blank scroll (c2) and one with a blank placard (d2), ST14.
  - **The Laboratory:** the doors in unison (lab_arrive, batch a), the Spokespeople in unison (a2–c2), the scroll
    unrolled (d2, e2).
  - **The company:** arms wide and swaying, faster (a2–c2); at the halt the company freezes, the Stage Manager
    walks in from the left with his clipboard, and everyone bows (co_sm2, 289 frames, free).
- **What doesn't:** in the Exchange's empty floor LTX still adds a man: two extra men in ex_a2, one walking across in
  ex_b2. Batch c, `scripts/comfy_batch.sh m3_clips_c '.venv/bin/python -I scripts/clips.py ex_a2 ex_b2 --seeds
  542,543'` (07:22–07:27): all four retakes have a face peeking from the right wing; **ex_b2 s543** is the least
  (the stagehand works the board, a face peeks from the curtain) and is picked for ST13. Small figures cross the
  right wing in min_a2, e2 and f2.
- **Picks** (provisional, for the M3 gate): seed 541 throughout, but ex_b2 s543; in `config/edit.json`.

## 20. 2026-12-07 — The M3 draft cut: the clips in the edit; the traveller hides the company's arrival; prop cut-outs (CPU)

- **The edit takes the clips** (`config/edit.json`, `remotion/src/components/Clips.tsx`, `Stage.tsx`,
  `Curtain.tsx`; `scripts/stage_public.py` links each locked take into `remotion/public/gen/clips/` and writes
  `clips_meta.json`):
  - Each shot's takes play back to back, retimed to fill the shot (about ±20%), with 6-frame crossfades. An
    anchored take starts at a fixed song time: the Stage Manager's walk-on (co_sm2) at the halt, 210.16 s, through
    ST17 and ST18.
  - The plate's hall (`plate_hall.png`, the stage cut out with a feathered edge) lies over the clips at each clip's
    recorded hall light (0.97–1.00), so the frame outside the stage is the plate's.
  - **The traveller** (two halves cut from the closed plate) opens in four tugs on the beat in ST02 and jams halfway
    in ST18. **Blackouts** show a stagehand's torch crossing the next scene. **The work light** comes on at the halt
    (after "Final chorus|3").
- **Draft r1:** `cd remotion && npx remotion render Edit ../renders/m3_draft/not-immediate_m3_draft_r1_540p.mp4
  --scale=0.5 --concurrency=10` (28.6 min; `log/render_logs/m3_draft_r1.out`), 960×540, 250.9 s with the song.
  Sheet `review/m3/draft_r1.jpg`.
- **Check:** frame-to-frame change on the stage, all 7,527 frames. The largest jumps are the six blackout snaps and
  the two push-ins (each eased in over 1.2 s, cut back to wide on the next section). No clip join shows. One that
  shouldn't be there, at **187.355 s:** the Laboratory (three on stage) cuts straight to the company composite
  (about twenty, another flat); the bridge's last word ends as the final chorus's first begins, so there is no gap
  for a blackout.
- **Fix** (decisions 18): ST16's traveller is hauled shut in four tugs over the bridge's last 2.0 s; ST17's opens in
  four over 2.2 s on the full company (`curtain` 'close'; 'open' with `curtain_from` and `curtain_s`). Full-size
  stills showed feet and the scroll under the hem and an arm past the traveller's right edge, so the traveller now
  reaches x 1778 and down over the floor to y 1160 (feathered), bunches to 6% (was 16%), and plays under the hall,
  which keeps the audience's heads in front (`config/look.json` curtain).
- **Draft r2:** the same command to `…_r2_540p.mp4` (28.5 min; `log/render_logs/m3_draft_r2.out`). Against r1, frames
  differ only in ST02, 186.0–189.1 s and ST18 (the curtain), and slightly during the two fast push-ins (encoder
  noise, mean < 2.5). Sheet `review/m3/draft_r2.jpg`.
- **Prop cut-outs** for M4 (`scripts/cutouts.py`, `config/cutouts.json`; decisions 14):
  `.venv/bin/python -I scripts/cutouts.py` → `assets/gen/cutouts/<name>.png`, sheet `review/m4/cutouts.jpg`.
  - GrabCut is seeded by each pixel's colour distance from the backdrop behind it (inpainted in 2D; shadows
    discounted). Every sizeable part is kept, so the placards keep their sticks.
  - First pass: the rects assumed 1536-wide stills, but six of the eight are 1024×1024.
  - The notes and the iron padlock cut best from the rectangle alone. The grey cardboard padlock and the small
    padlock's chrome shackle are trimmed by the distance map.
  - All fifteen are clean but for a few table crumbs at the small padlock's base.

## 21. 2026-12-07 — ST09: the Messengers retaken, one per clip; FT and NYT painted on their boards (GPU; CPU)

- **Asked** (human interventions 7): retake ST09 for two Messengers, then test setting the words on the placards,
  with Ever Present's and Effective Immediately's alignment methods.
- **Batch d** (`scripts/comfy_batch.sh m3_clips_d '.venv/bin/python -I scripts/clips.py min_c2 min_c3 --seeds
  m3_retakes'`; seeds 542–545, `config/seeds.json`): min_c2 again, and min_c3, which asks for "Exactly two young
  messengers ... one behind the other", each holding one blank placard flat and facing out, "the only people who
  enter" (`log/prompts/clips.md`, `log/prompts/clips/min_c3.txt`). 64–76 s a take; memory: lowest available
  21.5 GB, peak swap 11.4 GB, peak VRAM 31.1 GB (`log/render_logs/m3_clips_d*.{out,log}`). Locked with
  `scripts/lock_clips.py`, sheets `review/m3/min_c2_s54[2-5].jpg`, `min_c3_s54[2-5].jpg`.
- **No take has two.** With s541 (production log 19), all nine takes of two crossing together have three to five
  Messengers (AI changes 5).
- **Batch e** (`… m3_clips_e '.venv/bin/python -I scripts/clips.py min_c4 min_c5 --seeds m3_retakes'`): one
  Messenger per clip, chained on the Ministry composite like every loop (decisions 19). min_c4 (97 frames) runs in
  from the left wing and off right, min_c5 (129 frames) from the right and off left (`log/prompts/clips/min_c4.txt`,
  `min_c5.txt`). 21–42 s a take; lowest available 28.5 GB, peak swap 9.8 GB, peak VRAM 31.3 GB
  (`log/render_logs/m3_clips_e*`). Sheets `review/m3/min_c4_s54[2-5].jpg`, `min_c5_s54[2-5].jpg`; spill 0.02–2.4%.
- **Picks:** min_c4_s545 (the only FT take that crosses with the board high and is off by the last frame) and
  min_c5_s545 (s543 is as good: both enter right and are off left by frame 102). ST09 in `config/edit.json` is now
  `["min_c4_s545", "min_c5_s545"]`; they fill the shot at 1.07× speed, so FT crosses about 83.6–85.4 s under the FT
  card (Verse 2|4, 83.18–86.04 s) and NYT about 86.9–89.4 s under the NYT card (Verse 2|5, 85.80–90.04 s).
- **The words** (`scripts/placards.py`, `config/placards.json`; `scripts/quads.py` is Ever Present's quad fitting,
  copied unchanged): `.venv/bin/python -I scripts/placards.py` (CPU, 25 s for both) →
  `assets/gen/clips/min_c{4,5}/<take>_placards.{mp4,json}`, sheets `review/m4/placards_<take>.jpg`, 2× zooms
  `renders/m4_tests/placards_<take>_zoom.mp4`. `scripts/stage_public.py` stages the painted take in its place.
  - **Tracking.** Ever Present's whole-object registration, on edge-magnitude images:
    - **Reference:** one clean reference frame, its quad refined onto the board's edges.
    - **Every frame:** registered to the reference by ECC, warm-started from the neighbour's fit carried along the
      board's travel and turn. The fit is rigid, half size then full size, then refined by a homography where that
      stays plausible.
  - **What the first versions got wrong**, from the zoomed diagnostics:
    1. **Track jumps:** the link jumped between boards; the search area now grows at most 1.6×.
    2. **Late start, early end:** the tan FT board in the dim wing fails any white threshold.
    3. **Sheared fits:** a free homography sheared on the featureless board far from the reference; the fit is now
       rigid first.
    4. **Lost swings:** the board swings 35° and recedes upstage at the ends, so tracks started 16 frames late.
  - **Fixes for the ends:**
    - **Chaining:** past where the reference holds, each frame is registered to its fitted neighbour instead.
    - **Snap:** where the board looks smaller than the fit, the quad is refined onto the board's own colour region.
      This applies only where the board shrinks: a sleeve of the board's colour can only enlarge it, and mid-track
      the snap moves the fit by 1–5%.
    - **Pillar guard:** no refinement may move a side onto a continuous edge the composite has too (a pillar or the
      proscenium). There the board's full extent carries on behind, and so does the word.
  - **Painting:**
    - The word is set in the company's type (Old Standard TT Bold) inside a 14% margin.
    - It is blurred to the board's own edge softness, plus motion blur along its travel.
    - It is multiplied in at 12% ink, only on pixels of the board's own colour, so it is dim in the wing and goes
      behind hands, sleeves, curtains and pillars.
    - It fades in and out over 4 frames at the track ends.
  - **Result:**
    - **FT:** visible 59 frames (14–72), 38 registered to the reference, 21 chained, 22 snapped. Corners within a
      median 5.0 px (p95 7.7) of the clean detections; jerk p95 1.9 px.
    - **NYT:** visible 78 frames, 72 registered, 4 chained, 11 snapped. Corners within a median 4.4 px (p95 9.1) of
      the clean detections; jerk p95 1.9 px.
    - **What the detections are worth:** they are themselves a few pixels off, and merge with sleeves, so the
      zoomed frame-by-frame diagnostics are the real check. These show the fit on the board from the wing to the
      exit, and the word cut by both pillars.
  - **Reproducibility:** ECC's sums varied in the last bits between processes (threads and SIMD alignment), which
    tipped marginal end fits either way. With one thread and OpenCV's optimisations off, runs agree.
  - The first-method test on the three-Messenger take (min_c2_s541) is retired from `config/placards.json`. Its
    outputs are in `archive/m4_tests/first_method/`; earlier stray locks of `_placards` outputs are in
    `archive/m4_tests/` (`scripts/lock_clips.py` now skips them).
- **ST09 in the edit:** `cd remotion && npx remotion render Edit ../renders/m4_tests/st09_placards.mp4
  --frames=3395-3600 --concurrency=10` (3.9 min, 1920×1080, with the song); sheet `review/m4/st09_placards.jpg`.
  Sent to the human with both zooms.

## 22. 2026-12-07 — ST08: the padlock swapped for the big one; ST09–ST11 remade after it; P-384 painted (GPU; CPU)

- **Asked** (human interventions 8, 9): the lock-changing scene didn't read as a change. The human chose a swap
  clip to a new after state, ST09–ST11 remade from that state, and P-384 painted on the new padlock (decisions 20).
- **The after state** (`scripts/inpaint.py`, new; `config/inpaint.json`, new; seeds `m4_inpaint` 541–544 in
  `config/seeds.json`):
  - **Run:** `scripts/comfy_batch.sh m4_inpaint_a '.venv/bin/python -I scripts/inpaint.py comp_ministry_after'`.
    57–67 s a take. Memory: lowest available 31.7 GB, peak swap 6.7 GB, peak VRAM 31.1 GB
    (`log/render_logs/m4_inpaint_a_*`).
  - **Inputs:** FLUX.2 [dev] repaints a polygon of a 384 px region of the Ministry composite, at 1024², with the M1
    padlock cut-out as its reference and DifferentialDiffusion for a soft seam. The prompt (verbatim in
    `log/prompts/stills/comp_ministry_after.txt`) asks for a blank face and no words.
  - **Outputs:** `assets/gen/comps/comp_ministry_after/comp_ministry_after_s54[1-4]_locked.png`, sheet
    `review/m4/comp_ministry_after.jpg`. The model's raw outputs are kept in `_inputs/`; the blend and a one-spot
    touch-up on s541 are rebuilt from them without the GPU.
  - **Pick:** s541, in `config/picks.json`; staged by `scripts/stage_public.py`.
- **The clips** (`scripts/clips.py`, new key `end`; `config/clips.json`):
  - **Run:** `scripts/comfy_batch.sh m4_padlock_clips '.venv/bin/python -I scripts/clips.py min_swap min_c4p
    min_c5p min_d2p min_e2p min_f2p min_g2p --seeds m3_retakes'`. Seeds 542–545, 28 takes, 21–84 s a take.
    Memory: lowest available 21.1 GB, peak swap 8.6 GB, peak VRAM 31.2 GB; 34.4 GB available after the stop
    (`log/render_logs/m4_padlock_clips_*`). Prompts verbatim in `log/prompts/clips/min_{swap,c4p,c5p,d2p,e2p,f2p,g2p}.txt`.
  - **min_swap** (ST08): 241 frames, the hall held. First frame the composite, last frame guided to the after state at
    0.6. On the pick the door region ends a mean 13.7 from the after state (39.7 from the start).
  - **The six loops** for ST09–ST11 start on the after state, with their earlier settings.
  - **Locked:** `.venv/bin/python -I scripts/lock_clips.py min_swap min_c4p min_c5p min_d2p min_e2p min_f2p min_g2p`.
    Shift ≤ 0.6 px, spill ≤ 2.1%, cover ≤ 9% on every take; sheets `review/m3/<take>.jpg`.
  - **Picks and rejects:** decisions 20, AI changes 6. `config/edit.json`: ST08 min_swap_s544; ST09
    min_c4p_s545 + min_c5p_s545; ST10 min_d2p_s542; ST11 min_e2p_s545 + min_f2p_s545 + min_g2p_s543. ST09–ST11
    sit on `comp_ministry_after`.
- **The words** (`scripts/placards.py`, `config/placards.json`):
  - **Run:** `.venv/bin/python -I scripts/placards.py` (CPU, 4.7 min for the seven takes). Sheets
    `review/m4/placards_<take>.jpg`, zooms `renders/m4_tests/placards_<take>_zoom.mp4`.
  - **FT** (c4p s545): the board turns edge-on between frames 40 and 48, so it is two tracks, seeded either side.
    They show the word on 15–40 and 49–86.
  - **NYT** (c5p s545): from 24 in the right wing to 117 behind the left proscenium. c5p s543, also clean, lost the
    word at both ends and was not picked (`retired`).
  - **P-384, the new `static` mode:**
    - **Where:** the padlock face's quad in the after state (`static.padlock`), followed by translation-only ECC on
      edge maps against the after composite.
    - **When:** present where the padlock is there, by structure, since LTX lets the face's lightness drift. Short
      gaps are bridged and runs grow back while 30% of the face shows, never before it is hung.
    - **Paint:** inked per pixel by the face's colour, carried from the nearest frame where the face was seen
      whole.
    - **Results:** the swap shows the word from 172 (hung at about 174) to the end. ST09 and ST11 show it on every
      frame. ST10 shows it on 211 of 241, where the Messenger walks across in front and back. Sway up to 8 px.
  - **Fixes on the way:**
    - **Reference:** registration was first to frame 0, which on the swap is the before state. It is now to the
      after composite.
    - **Lightness:** presence by colour failed on the drifting lightness, so it now goes by structure.
    - **Reach:** a 4 px limit cut off the padlock's swing just after it is hung; it is now 8 px.
    - **Occluders:** bridging long gaps would have inked the Messenger's trousers, so the face colour is carried
      instead.
- **In the edit:**
  - **Render:** `.venv/bin/python -I scripts/stage_public.py`, then `cd remotion && npx remotion render Edit
    ../renders/m4_tests/st08_st11_padlock.mp4 --frames=3150-4625 --concurrency=10` (26.5 min, 1920×1080, with the
    song: the end of ST07 to the ST12 blackout).
  - **Sheet:** `.venv/bin/python -I scripts/render_sheet.py renders/m4_tests/st08_st11_padlock.mp4 3150
    review/m4/st08_st11_padlock.jpg 4 75.8 77.6 79.4 80.3 81.3 82.9 84.6 88.0 92.5 95.5 104 118`
    (`scripts/render_sheet.py`, new: frames at song times, labelled with time and shot).
  - **What it shows:** in ST08, pushed in, the stagehand unhooks the small padlock (77–80 s) and hangs the big
    one, which reads P-384 from about 81 s. The surtitle overhead is the Chrome Root Program's "P-384 and larger
    RSA keys …" card. P-384 is legible at 1080p and stays through ST11.
  - **Copy for sending:** `renders/m4_tests/st08_st11_padlock_share.mp4` (28 MB, under the 30 MiB upload limit),
    a two-pass x264 encode at 4.4 Mbit/s of the render (`ffmpeg -i st08_st11_padlock.mp4 -c:v libx264 -preset
    slow -b:v 4400k -pass 1|2 … -c:a aac -b:a 160k`). Sent to the human with the sheet.

## 23. 2026-12-07 — ST08's RSA-3072 lock: three LTX retakes fail; the lock is a prop set in code (GPU; CPU)

- **The retakes** (decisions 22; `config/clips.json` min_swap2–4; prompts verbatim in
  `log/prompts/clips/min_swap{2,3,4}.txt`). 257 frames each, from the Ministry composite, last frame guided to
  `comp_ministry_after` at 0.6, the hall held:
  - **min_swap2**, both ST08 actions by one stagehand: `scripts/comfy_batch.sh m4_swap2 '.venv/bin/python -I
    scripts/clips.py min_swap2 --seeds m3_retakes'`. Seeds 542–545, 70–85 s a take. Memory: lowest available
    22.5 GB, peak swap 7.5 GB, peak VRAM 31.3 GB (`log/render_logs/m4_swap2_*`).
  - **min_swap3**, the same with the stagehand's blacks and "only one large padlock": `scripts/comfy_batch.sh
    m4_swap3 '.venv/bin/python -I scripts/clips.py min_swap3 --seeds m4_retakes2'`. Seeds 546–549, 70–81 s a take.
    Memory: 22.4 GB, 6.8 GB, 31.3 GB (`log/render_logs/m4_swap3_*`).
  - **min_swap4**, no tag: `scripts/comfy_batch.sh m4_swap4 '.venv/bin/python -I scripts/clips.py min_swap4
    --seeds m4_retakes3'`. Seeds 550–557, 70–95 s a take. Memory: 26.7 GB, 12.7 GB, 31.3 GB
    (`log/render_logs/m4_swap4_*`).
  - **Locked:** `.venv/bin/python -I scripts/lock_clips.py min_swap2` (and min_swap3, min_swap4, each after its
    batch); sheets
    `review/m3/min_swap{2,3,4}_s*.jpg`.
  - **Result:** none usable (AI changes 7). The human chose a code prop (human interventions 12, decisions 23).
    The takes stay in `assets/gen/clips/min_swap{2,3,4}/`; no shot uses them.
- **The prop** (`scripts/props.py` and `config/props.json`, both new; CPU, 6 s for the seven takes):
  - **Run:** `.venv/bin/python -I scripts/props.py`.
  - **What it is:** the M1 cut-out `padlock_iron`, mirrored and 96 plate px wide. It stands at plate (1444, 1052),
    on the trunk's contents at its left end. Graded to the stage light, softened 0.6 px, with a contact shadow.
  - **The tag:** "RSA-" over "3072" in Old Standard TT Bold, set at 4× and reduced. The tag is found in the
    cut-out by colour, and the words are warped onto its quad.
  - **In front of it:** a pixel of the take that differs from the take's median over all its frames by more than
    30 (after a 3×3 blur) is a mover. Only movers connected to the trunk's front band, plate [1370, 1058, 1610,
    1112], hide it. The first test let any mover hide it, and an Official's hand behind the trunk (g2p s543,
    40 frames) cut into the shackle; the band fixed that. On the swap (`all_front`) every mover counts.
  - **Outputs:** per take, `assets/gen/clips/<id>/<take>_rsa3072.webm` (VP9, yuva420p, CRF 16; box plate [1390,
    914, 1498, 1068], frame for frame the take) and `.json`. Sheets `review/m4/props_<take>.jpg`, the box before
    over after, eight frames, 2×.
  - **Results:**

    | Take | Shown from | Frames over 10% hidden | Most hidden |
    | --- | --- | --- | --- |
    | min_swap_s544 | 64 (fade 6) | 82 | 70% |
    | min_c4p_s545 | 0 | 10 | 59% |
    | min_c5p_s545 | 0 | 14 | 68% |
    | min_d2p_s542 | 0 | 53 | 72% |
    | min_e2p_s545 | 0 | 0 | 0 |
    | min_f2p_s545 | 0 | 0 | 0 |
    | min_g2p_s543 | 0 | 0 | 0 |

    - **Swap:** the stagehand reaching into the trunk (135–150) and walking off in front of it (180–195).
    - **c4p, c5p:** the Messengers' legs cross in front of it.
    - **d2p:** the Messenger crosses in front of it and back.
- **In the edit:** `scripts/stage_public.py` stages each overlay as `props/<take>_rsa3072.webm` and lists it, with
  its box, under the take's `overlays` in `clips_meta.json`. `remotion/src/components/Clips.tsx` plays it, with
  `transparent`, over its take at the take's rate, inside the take's crossfade and the push. `npx tsc --noEmit -p .`
  passes.
  - **When:** on min_swap_s544 frame 64, about 77.5 s, during "yet R-S-A's proposed" and under the Chrome card
    quoting "RSA with a modulus of at least 3072 bits".
  - **Render:** `.venv/bin/python -I scripts/stage_public.py`, then `cd remotion && npx remotion render Edit
    ../renders/m4_tests/st08_st11_padlock_r2.mp4 --frames=3150-4625 --concurrency=10` (about 27 min, 84 MB). It
    was bundled before the surtitles and the programme swapped roles (production log 24), so it still has the
    evidence cards on the bedsheet.
  - **Sheet:** `.venv/bin/python -I scripts/render_sheet.py renders/m4_tests/st08_st11_padlock_r2.mp4 3150
    review/m4/st08_st11_padlock_r2.jpg 4 76.6 77.5 77.8 78.6 80.3 82.9 84.6 86.5 88.0 92.5 95.5 118`.
  - **Zoom:** `review/m4/st08_rsa3072_zoom.jpg`, the trunk under the push from 77.3 to 81.8 s.
  - **What it shows:** the stagehand's hand is in the trunk at 77.3–77.55 s. The padlock fades in as his arm comes
    back across it (77.6–77.8 s, partly behind the arm) and stands on the trunk through the swap. Its tag reads
    RSA-3072 beside the P-384 padlock from 81 s. The Messengers' legs pass in front of it in ST09 and ST10.
  - **Copy for sending:** `renders/m4_tests/st08_st11_padlock_r2_share.mp4` (28 MB; the same two-pass x264 encode
    at 4.4 Mbit/s as production log 22).

## 24. 2026-12-07 — The surtitles carry the lyric; the programme carries the notes (CPU)

- **The lyric's text:** `config/captions.json` (new), written from `timing/map.json` by a one-off script in the
  session. Suno's spellings are turned back into the names they stand for; curly quotes are set; the line after the
  trim is left out (decisions 24). It is the text the planned SRT will use.
- **The first trial,** before the human's swap (human interventions 13): three playbills carrying the lyric (cue
  cards, a programme with a couplet a page, a Book of Words with a manicule).
  - Stills: `npx remotion still Edit <out> --frame=3075|3162 --props='{"playbill":"cue|programme|book"}'`.
  - Sheet `review/m4/playbill_lyric_trial.jpg`; code kept in `archive/m4_tests/playbill_lyric_trial.tsx.txt`.
- **The swap** (`remotion/src/lyric.ts`, `components/Playbill.tsx`, both new; `Surtitles.tsx`, `Edit.tsx`,
  `Fonts.tsx`; look.json `surtitle.mode` and `playbill`):
  - **The bedsheet:** the lyric, one slide per sung line.
  - **The programme:** held up in the front row at the bottom left, one evidence card a page. It uses the
    bedsheet's card layout (`Slide`, now exported) and its windows.
  - **Ornaments:** Noto Sans Symbols 2 (OFL) added to `remotion/public/fonts`, with its licence and source.
  - **Checks:** `npx tsc --noEmit -p .` passes.
  - **Stills:** frames 3075, 3161, 3300, 3990 and 1950; sheets `review/m4/surtitles_programme_flip.jpg` and
    `review/m4/programme_notes_zoom.jpg`.
- **Test render:** `cd remotion && npx remotion render Edit ../renders/m4_tests/flip_064_080.mp4 --frames=2820-3300
  --concurrency=10`. That is 64–80 s: the end of the Act 1 chorus, the ST06 blackout, Verse 2 to the ST08 push. It
  took about 7 min and came to 29 MB.
  - **Sheet:** `.venv/bin/python -I scripts/render_sheet.py renders/m4_tests/flip_064_080.mp4 2820
    review/m4/flip_064_080.jpg 4 64.5 66.6 67.6 68.2 68.35 69.6 71.95 72.6 75.3 75.4 77.0 79.3`.
  - **What it shows:** a slide per line with the lamp dip between them, and nothing on the sheet in the
    blackout. In the blackout the programme dims to 0.3 and turns to the first Verse 2 note (68.14–68.48 s).
    Each page turns over its left edge in 10 frames. Under the ST08 push the programme stays put and clears the
    kneeling stagehand.
  - **Copy:** `renders/m4_tests/flip_064_080_share.mp4` (17 MB, two-pass x264 at 8 Mbit/s). The render itself
    is under the 30 MiB upload limit and was sent as it is.

## 25. 2026-12-07 — The props on cue; the Exchange re-timed; the lyric SRT (CPU)

- **`scripts/props.py` generalised** (decisions 25, 26). The RSA-3072 padlock's script now:
  - **Places each prop in song time:** `placements()` is `Clips.tsx`'s `place()` in Python. A prop names its shots
    and its song-time window; the takes it is drawn on follow from the edit.
  - **Moves cut-outs:** lowered in tugs, dropped with a bounce, raised, slid from a wing. A hung prop swings about
    its line's anchor, on one fishing line or two.
  - **Draws chalk or painted lettering** (per-word times, strokes, foreshortening).
  - **Hides props behind the valance:** `front_static`, a polygon measured on comp_mill and comp_exchange, the
    same in every composite.
  - **Skips takes where the prop never shows,** and records each overlay's placement.
  - **Stages by placement:** `scripts/stage_public.py` stages the props by placement too, and stops if an
    overlay was rendered for a placement the edit has since changed.
- **The props** (`config/props.json`):
  - **ST04:** the planet, lowered from the flies onto "Galactic" (25.45–26.75 s), swinging, hauled up 38.25–39.15 s.
  - **ST04–ST05:** the NOT INCLUDED box, slid on from the stage-right wing (28.3–29.0 s) to the blackout.
  - **ST05:** the Telephone's slip, sheet, poster and dropped banner ("might?", "would", "CAN", "WILL!").
  - **ST13–ST14:** the chalkboard's "50 ~~GRAND~~ K"; the $12m+ and $860bn tags, lowered on their lines.
  - **ST15–ST16:** the checklist scroll's "EO 14412 · TLS 1.3 · PQC", on the floor, foreshortened.
  - **The command:** `.venv/bin/python -I scripts/props.py planet box chalk_exchange tag_12m tag_860bn note_might
    note_would note_can banner_will scroll_lab` (CPU, about a minute).
  - **Outputs:** `assets/gen/clips/<id>/<take>_<prop>.webm` and `.json`; sheets `review/m4/props_<prop>_<take>.jpg`.
- **The placards** (`scripts/placards.py ex_d2_s541`): DENIED on the second Messenger's placard, both crossings.
  - **The fix:** the automatic reference frame was 118, a duplicated frame in the turn-around (a still-looking
    frame wins), and it registered 20 frames. A placard may now name its reference (`ref`); with frame 60 it
    registers 80 of 82 visible frames (corner error median 4.4 px).
  - **The second crossing** is seeded at frame 175, since frame 180 has no detection.
  - **Outputs:** `ex_d2_s541_placards.mp4`; sheet `review/m4/placards_ex_d2_s541.jpg`.
  - **P=BQP** was not painted: the "sheet" is a rolled scroll joined to the Messenger's white sleeve in every frame.
- **The Exchange re-timed** (config/edit.json): ex_c2 anchored at 133.0 s (1.25×), ex_d2 at 137.9 s (0.8×), ex_e2
  filling to 151.22 s (0.92×), ex_b2 filling ST13 (1.23×).
- **First test render:** `cd remotion && npx remotion render Edit ../renders/m4_tests/exchange_126_152.mp4
  --frames=4680-5460 --concurrency=10` (about 15 min, 45 MB).
  - **Sheet:** `review/m4/exchange_126_152.jpg`.
  - **What it shows:** the chalk reads in the wide shot. DENIED crosses on its line. The scroll messenger crosses
    on the P=BQP line. The tags come down on their words.
  - **A fault:** the tiny tag hung over the chalked K. The chalk was made smaller (44 px, ending at x 1362) and the
    tag moved right, above the Herald's head; both re-rendered.
- **The SRT:** `.venv/bin/python -I scripts/srt.py` → `subtitles/sitting-on-it.en.srt`. That is 47 cues, the same
  windows and line breaks as the bedsheet (checked against `lyric.ts`'s `split2` in node), offset by the 30 s
  pre-roll. Rerun it when the human's pre-roll replaces the placeholder.
- **Second test renders**, after the fixes and the Telephone and scroll props:
  - **Command:** `cd remotion && npx remotion render Edit ../renders/m4_tests/props_<a>_<b>.mp4 --frames=<900+30a>-<900+30b>
    --concurrency=10` for 24–68 s, 142–152 s and 176–188 s, one after another (about 45 min in all).
  - **The empty overlay:** note_would's mill_e2 overlay was never visible (the take ends with the sheet still in
    the flies). `props.py` now writes no overlay for such a take, and staging skips it.
  - **The banner's tag box:** the banner's word box was found as the cloth and its right pole together, which cut
    off the "!". It is now given as a fraction of the cut-out (`quad`).
- **24–68 s** (`props_024_068.mp4`, 87 MB; sheet `review/m4/props_024_068.jpg`):
  - **The planet:** tilts on its way down on "Galactic", hangs left of the Herald, and is gone before the chorus.
  - **The box:** in place by 28.5 s.
  - **The Telephone:** "might?" from 39.8 s, "would" and "CAN" along the line, and "WILL!" dropping at 51.75 s and
    hanging in front of the chorus to the blackout.
- **142–152 s** (`props_142_152.mp4`, 17 MB; sheet `review/m4/props_142_152.jpg`): the board reads "50 ~~GRAND~~ K";
  the tiny tag hangs right of the K, the large one beside the Herald.
- **176–188 s** (`props_176_188.mp4`, 21 MB; sheet `review/m4/props_176_188.jpg`): the scroll's lettering reads on
  the Lab floor from ST15 into ST16, and the traveller closes over it.
- **Copy for sending:** `renders/m4_tests/props_024_068_share.mp4` (25 MB, two-pass x264 at 4.4 Mbit/s).

## 26. 2026-12-07 — The end cards (CPU)

- **New:** `remotion/src/components/EndCards.tsx` and `config/endcards.json` (decisions 27). `remotion/src/config.ts`
  extends the composition by the cards (`ENDCARDS_FROM_F`, `ENDCARDS_F`); `Edit.tsx` plays them after the trim's
  tail, under the camcorder.
  - **Length:** the edit is now 8772 frames (292.4 s): a 0.5 s lead-in, then the programme 10 s, the understudy
    slip 9 s and the errata slip 22 s, ending in a 1 s fade.
- **Checks:** `npx tsc --noEmit -p .` passes.
- **Stills:** `cd remotion && npx remotion still Edit <out> --frame=7692|7962|8412`; sheet
  `review/m4/endcards.jpg`.
  - **First stills:** the table's grain read as horizontal streaks. It is now bent by a slower noise and has plank
    seams. The errata slip left a quarter of the page empty, so its type went from 22.5 to 25 px.

## 27. 2026-12-07 — The M4 draft cut, r1 (CPU)

- **Staging:** `.venv/bin/python -I scripts/stage_public.py`.
- **Render:** `cd remotion && npx remotion render Edit ../renders/m4_draft/not-immediate_m4_draft_r1_540p.mp4
  --scale=0.5 --concurrency=10` (41.8 min; `log/render_logs/m4_draft_r1.out`). It is 960×540 and 292.4 s: the
  30 s pre-roll placeholder, the song to the agent's trim, 1 s of black, and the 41.5 s end cards. 127 MB.
- **Sheet:** `.venv/bin/python -I scripts/render_sheet.py renders/m4_draft/not-immediate_m4_draft_r1_540p.mp4 0
  review/m4/m4_draft_r1.jpg 5 -15 4 12 27 33 41 52 60 78 90 104 120 129 140 146 165 182 195 214 232`.
- **What it shows:**
  - every shot's clips, with their props and words: the easel sign, the placards, the padlocks, the planet, the box,
    the Telephone's notes, the board, the tags and the scroll;
  - the surtitles carrying the lyric, the programme carrying the notes, and the end cards.
- **The page turn at 90.0 s** (frame 3600, a full-resolution still) catches the old page upright on its spine
  over the new one. That is the 10-frame turn, not a clipping fault.
- **Copies for sending,** split at the ST12 blackout: `…_r1_540p_part1.mp4` (0–155.25 s, 27 MB) and `…_part2.mp4`
  (155.25–292.4 s, 24 MB). Two-pass x264 at 1.3 Mbit/s, AAC 128 kbit/s:
  `ffmpeg -ss <a> -to <b> -i <cut> -c:v libx264 -b:v 1300k -pass 1|2 …`.

## 28. 2026-12-07 — The human's mix: ingest, alignment, the announcement's cards (GPU for WhisperX; CPU)

- **Ingest** (human interventions 14): `cp -p` from `~/Downloads` into `audio/mix/`, `audio/stems/human/` and
  `audio/song/` (out of git; `scripts/manifest.sh`). `ffprobe`:

  | File | Format | Length |
  |---|---|---|
  | `audio/mix/sitting-on-it-audio.wav` | 48 kHz stereo float | 429.77 s |
  | `audio/stems/human/AI SLOP.aif` | 48 kHz 16-bit | 427.36 s |
  | `audio/stems/human/Voiceover.aif` | 48 kHz 16-bit | 238.94 s |
  | `audio/stems/human/SFX.aif` | 48 kHz 16-bit | 245.77 s |
  | `audio/song/sitting-on-it-deslopped.wav` | 48 kHz 24-bit | 220.76 s |
  | `audio/song/sitting-on-it-instrumental.wav`, `…-instrumental-deslopped.wav` | 48 kHz 16- and 24-bit | 184.80 s |

- **Alignment** (normalised cross-correlation at 4 kHz, then at 48 kHz; inline numpy and scipy):
  - **The stems sum to the mix,** 1 ms late, as the human's session bounced them.
  - **The song** is at 25.751 s in the mix (25.75098 s at 48 kHz). Its drift is 0.0 between song 20 s and 180 s,
    so the timing map holds unchanged.
  - **The music stem is the processed take,** not the take as generated: least-squares residuals are −68.7 dB for
    the processed take and −41.4 dB for the original, the stem at gain 0.686. It follows the take to song 210.75 s
    and is silent from 212 s.
  - **The instrumental** starts at 242.0 s in the mix and is its processed version (−68.7 dB against −40.5 dB).
  - **The voiceover** runs 0–25.55 s and 236.38–237.80 s. **The crowd** runs 0–6.5 s; **the applause** runs
    237.7–245.4 s (song 211.95–219.65 s).
- **The voiceover's words:** `NLTK_DATA=$PWD/.venv/nltk_data .venv/bin/python scripts/transcribe_vocals.py
  "audio/stems/human/Voiceover.aif" timing/whisper_voiceover.json large-v3` (RTX 5090, otherwise idle).
  - The brief's announcement, word for word, without "Please silence your phones".
  - "So kindly migrate." at 236.38–237.80 s, which is song 210.63–212.05 s.
- **The instrumental's beats:** librosa's tracker gives 136.0 bpm, the take's tempo. Its first swell (instrumental
  3.4 s, mix 245.4 s) falls where the hall's fade ends. The first end card starts within a frame of a beat
  (instrumental 5.13 s). A 10.1 s programme card puts the cut to the errata on the beat at 15.26 s.
- **Pages archived** (records only, no audio):
  - `node scripts/fetch_suno.mjs https://suno.com/s/75GAYIILPjtsJlkb docs/suno_instrumental` resolves to
    `suno.com/song/aadd2344-ff88-4f95-9c8a-d1790035db31?sh=75GAYIILPjtsJlkb` (30 JSON responses).
  - `python3 -I scripts/suno_clip.py docs/suno_instrumental aadd2344-ff88-4f95-9c8a-d1790035db31` writes
    `clip.json` and an empty `lyrics.txt`: v6, task "cover", instrumental, 184.8 s, ownership "subscribed".
  - `node scripts/fetch_page.mjs <url> docs/sfx/crowd-theatre` and `… docs/sfx/cheering-crowd` save the two Pixabay
    pages (text kept; HTML in the manifest). Both read "Free for use under the Pixabay Content License".
- **Code and config** (decisions 28):
  - `config/look.json`: `audio`, `scene_fade`, and the programme from song 0 s.
  - `config/announcement.json` and `remotion/src/components/Announcement.tsx`: the two cards. The paper (`Sheet`,
    `Head`, `Ink`) is now exported from `EndCards.tsx`, and the end cards lose their understudy shot.
  - `remotion/src/config.ts`: `PRE_F` comes from the mix (773), with `MIX_PAD_S` and `mixToVideoS`.
  - `remotion/src/Edit.tsx`: the mix from frame 0, faded with the last card.
  - `Stage.tsx`: ST01's house lights dim from the first frame.
  - `lyric.ts` `lineSpan` and `config/captions.json` `times`: "so kindly migrate" on the human's delivery.
  - `config/endcards.json`: the credits, and the programme card at 10.1 s. The credits page's type is 26 px (was 29),
    to fit the added line.
  - `scripts/props.py`: `PRE_F` from the mix. The stored overlays need no re-render: `placed` is in song time.
- **Staging:** `.venv/bin/python -I scripts/stage_public.py` writes `remotion/public/gen/mix.wav`: the mix delayed
  752 samples (15.67 ms) with `adelay`, stored as float. Checked: the staged file is the mix sample for sample, after
  752 zeros.
- **SRT:** `.venv/bin/python -I scripts/srt.py` writes `subtitles/sitting-on-it.en.srt`: 8 spoken and 47 sung cues,
  00:00:00,447 to 00:03:59,020.
- **Checks:** `npx tsc --noEmit -p .` passes. Stills (`npx remotion still Edit <out> --frame=N`) at frames 300 (the
  slip), 630 (the transcript), 7103 (the halt), 7253 (the applause) and 7565, 8018 and 8360 (the end cards).
  - **The first credits still:** the added line pushed the second foot line off the page, so the type went down.
  - **The first transcript still:** the card had 170 px of empty paper, so it went from 860 to 800 px tall.
- **The edit is now 8378 frames (279.27 s).**

## 29. 2026-12-07 — The programme's explanations; the pre-show at full size (CPU)

- **The explanations** (decisions 29):
  - `config/surtitles.json` gives cards V1a, V2d, V3c and B7 a `gloss`, and `config/look.json` sets the type size
    (`surtitle.gloss_px`, 31).
  - `Surtitles.tsx` `Slide` sets them under a rule above the credit.
  - `scripts/surtitles_check.py` rejects quotation marks in a `gloss`. It passes: 39 cards, 45 quotes, 0 problems.
  - `npx tsc --noEmit -p .` passes.
  - Stills at frames 1029, 3190, 4841 and 6269 show each page while its line is sung. The crops, at full size, are
    in `review/m4/glosses.jpg`. All four fit; V2d, the fullest, has its quotes just under the heading.
- **The pre-show, at full size:** `cd remotion && npx remotion render Edit ../renders/m4_tests/preshow_000_033.mp4
  --frames=0-990 --concurrency=10` (about 12 min; `log/render_logs/m4_preshow.out`), rendered before the
  explanations. It is 33.0 s and 39 MB.
  - **Sheet:** `.venv/bin/python -I scripts/render_sheet.py renders/m4_tests/preshow_000_033.mp4 0
    review/m4/preshow_000_033.jpg 4 -25.5 -23 -21 -15 -9.5 -5 -1 6`. `render_sheet.py` now places song time on the
    mix's clock (frame 773 + 30 t; it was the old pre-roll's 900).
  - **Copy for sending:** `renders/m4_tests/preshow_000_033_share.mp4` (26 MB), two-pass x264 at 6 Mbit/s, AAC
    192 kbit/s.
- **The r2 draft:** started once, then stopped before it had rendered anything, so that it would include the
  explanations. It was restarted after them (production log 30).

## 30. 2026-12-07 — The Act 2 chorus's quotes in full (CPU)

- **Config:** `config/surtitles.json` cards A2a and A2b lose `redact` (decisions 30). `scripts/surtitles_check.py`:
  39 cards, 45 quotes, 0 problems.
- **Stills:** frames 3750 and 4186 (Act 2 chorus lines 0 and 3). The crops are in `review/m4/unredacted.jpg`; both
  quotes fit the page in full.
- **The r2 draft:** stopped a second time at frame 690 of 8378, so that it would include this change. It was
  restarted after it (production log 31).

## 31. 2026-12-07 — The README and the sources list (CPU)

- **On the human's request** (human interventions 18), in the format of the series' READMEs and Effective
  Immediately's `docs/sources.md`.
- **`docs/sources/index.json`** (new): each saved page's stem and the address it was saved from, read from the page's
  own canonical link (50 pages) or from `docs/surtitle_sources.md` (13: PDFs, API searches and the pages behind bot
  checks, with a note saying so). 63 entries; every file in `docs/sources/` has one.
- **`scripts/sources.py`** (new) → **`docs/sources.md`**: `.venv/bin/python -I scripts/sources.py` printed "38 notes
  shown, 1 not shown, 45 quotes, 10 errata lines".
  - **The programme's notes** in the order the programme turns to them (Surtitles.tsx `windows()`, mirrored), each
    with its video time, tier, the line it sits under, the printed credit, every quote linked to its page and saved
    copy, the production's own words, the explanations, the other pages behind it and what was checked (from
    `docs/surtitle_sources.md`). A2c (optional) is listed as not shown.
  - **The pre-show** cards, **the words on props and placards** (from `config/props.json` and `config/placards.json`),
    and **the errata slip** line by line.
  - **What it found to settle:**
    - three backstory items on the errata slip have no saved page (the subexponential factoring proof, the ETH
      preprint, Google's factoring paper), so they're marked **To source**;
    - the slip's "one of the eight companies" doesn't match the Dec 2 statement, which now lists nine (V2b);
    - the credits page says "Every claim on screen is sourced in the description", while the sources are now in the
      programme's notes and `docs/sources.md`.
    All three are for the human, at the M4 gate or at the copy-check (M5).
- **`README.md`** (new): the premise, the conflict of interest, where it stands, how it was made, how it's staged,
  sources, where things are, reproducing it, licences and credits.
- **CLAUDE.md:** the programme notes bullet says to re-run `scripts/sources.py` after any change to what it lists.

## 32. 2026-12-07 — The M4 draft cut, r2 (CPU)

- **(Production log 30 pointed here as 31; the README and sources list took that number.)**
- **Render:** `cd remotion && npx remotion render Edit ../renders/m4_draft/not-immediate_m4_draft_r2_540p.mp4
  --scale=0.5 --concurrency=10`, restarted after production log 30 and finished 22:49 (`log/render_logs/m4_draft_r2.out`).
  960×540, 279.3 s, 123 MB. It has the human's mix, the announcement's two cards, the programme's explanations
  (production log 29) and the officials' quotes in full (production log 30). The intro (ST02) is still the old take,
  in which the Herald sings over the instrumental (the retakes are in progress).
- **Sheet:** `.venv/bin/python -I scripts/render_sheet.py renders/m4_draft/not-immediate_m4_draft_r2_540p.mp4 0
  review/m4/m4_draft_r2.jpg 5 -24 -18 -6 4 12 27 33 41 52 60 78 90 104 120 129 140 146 165 182 195 214 225 240`.
  The two pre-show cards, every shot with its props and words, the programme's pages, and both end cards are in
  place. At 90.0 s the programme is mid-turn and the surtitle mid-fade; those are transitions, not faults.
- **Copies for sending,** split at the ST12 blackout: `…_r2_540p_part1.mp4` (0–151.2 s, 27 MB) and `…_part2.mp4`
  (151.2–279.3 s, 23 MB). Two-pass x264 at 1.3 Mbit/s, AAC 128 kbit/s
  (`ffmpeg -ss <a> -to <b> -i <cut> -c:v libx264 -b:v 1300k -pass 1|2 …`).

## 33. 2026-12-07 — ST02's overture without singing: eight takes, one picked (GPU; CPU)

- **Why:** decisions 31 (human interventions 19). The Herald sang over the instrumental intro.
- **Code:** `scripts/clips.py` gained an optional A2V `audio` setting (`LoadAudio` → `LTXVAudioVAEEncode` →
  `SetLatentNoiseMask` with a `SolidMask` of 0, in place of `LTXVEmptyLatentAudio`); a clip's audio is the song (`config/clips.json`
  `audio_source`, `audio/song/sitting-on-it-deslopped.wav`) from `audio.from_s`, cut by ffmpeg to the clip's length
  into `assets/gen/clips/_inputs/`. New clips mill_ov and mill_ov_av (the same prompt; the second with
  `audio: {from_s: 0}`), new seed list `m4_overture` (541–544).
- **Batch:** `scripts/comfy_batch.sh m4_overture '.venv/bin/python -I scripts/clips.py mill_ov mill_ov_av --seeds
  m4_overture'`, queued to start when the r2 draft finished, 22:49–22:57. Eight takes, 52–66 s each. Memory: lowest
  available 23.0 GB, peak swap 6.3 GB, peak VRAM 31.2 GB; 34.7 GB available after the stop
  (`log/render_logs/m4_overture_*`). Prompts verbatim: `log/prompts/clips/mill_ov.txt`, `mill_ov_av.txt`; rows in
  `log/prompts/clips.md`.
- **Check:** face crops of the Herald at ten frames of every take (`review/m4/overture_mouths.jpg`), the first 48
  frames every 4, and the chorus at five frames of s543 and s544. A2V made the singing worse (ai_changes 8).
- **Locked:** `.venv/bin/python -I scripts/lock_clips.py mill_ov` (the four prompt-only takes): shift at most 0.4 px,
  spill at most 0.1%, cover at most 3% (`review/m3/mill_ov_s54*.jpg`).
- **Edit:** ST02 plays mill_ov_s544 (`config/edit.json`); `.venv/bin/python -I scripts/stage_public.py` staged it.
- **Test render, full size:** `cd remotion && npx remotion render Edit ../renders/m4_tests/st02_overture_s544.mp4
  --frames=743-1015 --concurrency=10` (the end of the pre-show to the start of ST03; 16 MB;
  `log/render_logs/m4_st02_overture.out`). Sheet: `review/m4/st02_overture_s544.jpg` (`render_sheet.py … 743 … -0.5
  0.5 1.2 2 3 4 5 6 6.6 7.2`); the Herald's face from the render, `review/m4/st02_overture_s544_faces.jpg`. His mouth
  is behind the closed curtain while it is open (to 0.67 s), then closed through 6 s, opening with his arms from 6.4 s,
  the breath before the first line.

## 34. 2026-12-07 — Three sources found; the slip's count and the credits' foot (web; CPU)

- **Search** (human interventions 20): the planning chat's saved research named the leads (Google's "Cogentic"
  papers, the ETH refutations, a Claude-generated Lean factoring proof), and web searches found the pages. The
  saved formal-math page (production log 11) already listed `eth/`. Google's folder was found through the GitHub API
  (`gh api repos/google-research/google-research/contents/` and its commits of Nov 24–26), after a first guess at the
  path returned "File not found" (that capture was discarded, not kept).
- **Saved** with `node scripts/fetch_page.mjs <url> docs/sources/<stem>`, Dec 8 04:24–04:25 UTC, and added to
  `docs/sources/index.json`:
  - `anthropic_formal_math_eth` (https://github.com/anthropics/formal-math/tree/main/eth);
  - `rudich_rousseau_subexp_factoring` (https://github.com/IsaacRudich/SubexponentialDeterministicFactoring);
  - `google_research_2026-11-25_cogentic_papers` and `google_research_2026-11-25_integer_factorization`
    (https://github.com/google-research/google-research/tree/master/cogentic_research_papers and its
    `integer_factorization/`).
  Dates from the GitHub API: the eth commit 16a5ce41 (2026-10-27T03:07Z), the factoring repository's creation
  (2026-10-28T02:29Z), Google's commit 4a7bc8ab (2026-11-25T10:11Z).
- **The two Dec 2 statement pages compared** (`difflib` on the saved text): the same statement and the same nine
  signatories.
- **Config:** `config/endcards.json`, the errata slip's Microsoft line ("nine companies") and the credits page's last
  line (decisions 32).
- **Sources list:** `scripts/sources.py` cites the new pages and both statement pages; `.venv/bin/python -I
  scripts/sources.py` printed "38 notes shown, 1 not shown, 45 quotes, 10 errata lines". No item is marked "To source"
  now. README: the open items no longer list sources to find.
- **Stills:** `npx remotion still Edit ../renders/m4_tests/endcards_credits_r3.png --frame=7600` and `…errata_r3.png
  --frame=7950`, side by side in `review/m4/endcards_r3.jpg`. Both cards fit, with room to spare.

## 35. 2026-12-07 — The audit prompt (CPU)

- **Why:** human interventions 21; M5 asks for the audit prompt ready for the human to run in other labs' apps.
- **`scripts/audit_prompt.py`** (new) → **`docs/audit_prompt.md`**: `.venv/bin/python -I scripts/audit_prompt.py`
  printed "47 lines, 38 notes, 40449 characters". It is the whole paste:
  - the brief's audit prompt brought up to date: the stakes (nine signatories, Google's Nov 25 factoring paper,
    Cognition, Suno and the picture models added); the project as built (surtitles carry the lyric, the programme the
    notes); the story corrected after the research (the rumour's start, the Guardian's timing, the NCSC line's
    sources and unrevised timetable, nine companies, the 2^85 attack's two cost models); what to check, now with the
    tiers, the four explanations and the two refusals; the song can't change, so fixes go to notes, cards, props or
    the errata; the brief's meter check dropped for the same reason;
  - the material, from the configs: what the video shows (A), the pre-show as spoken and its two cards (B), every
    surtitled line with its notes under it, each quote with its page (C), the props' words (D), the end cards (E);
  - Claude's own choices to check first (F), among them the lyric changes Claude recommended, the notes on
    Anthropic's papers and statements, the errata's Anthropic lines with their pages, and six known open points.
- **Docs:** `docs/plan.md` (M5 row) and `README.md` point to it.

## 36. 2026-12-08 — The M5 audits: recorded, triaged, fixed (CPU)

- **Why:** human interventions 22; the changes are decisions 33.
- **Recorded:** `cp -p ~/Downloads/sitting-on-it-{chatgpt,copilot,gemini}-audit.md` → `log/audits/2026-12-07_m5_*.md`
  (`cmp`: identical). Triage: `log/audits/2026-12-07_m5_triage.md`.
- **Checked against the saved pages:**
  - Aaronson's comment #23: `<strike>` in the HTML, the "[Added later: …]" text, and comment #88 (Nov 30) describing
    the correction.
  - Google's folder: two factoring papers, Nov 25; Gemini 4 named for the first.
  - Anthropic's Nov 30 post: drafts to "outside cryptographers and the US government".
  - The NSA sentence's scope.
  - Guillemet's premise.
  - The Dec 2 statement's "A joint statement from" the nine.
- **One search** (extended) for coverage that merged the lattice papers with the RSA rumour. It found debunks of a
  Bitcoin-keys scare (Yahoo Tech, The Factum, CoinDesk), not such a report. Nothing saved.
- **The DENIED placard** (Gemini 8):
  - **Symptom:** the r2 draft shows the placard blank from 0:17.25 to 0:18.0 of part 2 (song 142.7–143.4 s). Track 1
    ends at clip frame 109, as the board turns edge-on.
  - **Fix:** `config/placards.json` gains a third DENIED seed at frame 118 (432, 316). Run:
    `.venv/bin/python -I scripts/placards.py ex_d2_s541` (`log/render_logs/placards_ex_d2_s541_r2.log`).
  - **The new track:**
    - It paints frames 114–134: 21 visible, 20 registered.
    - It found only 3 detections and none clean, so it has no corner-error figure, but it looks right in the zoom.
    - Tracks 1 and 3 are unchanged (28–109, 160–199).
  - **Archived:** the first outputs are in `archive/m4_tests/denied_r1/`.
  - **Still small:** the word is about 25 px wide at clip size, about 14 px tall at 1080p. To check in the full-size
    render.
- **Configs:** `config/surtitles.json` (11 notes), `config/captions.json` (Verse 1|6), `config/endcards.json`.
  `remotion/src/components/EndCards.tsx` sets the errata slip's items at 23 px (25 before), ornament 14 px on a 30 px
  line, so the eleventh item fits.
- **Regenerated:**
  - `.venv/bin/python -I scripts/sources.py`: "38 notes shown, 1 not shown, 46 quotes, 11 errata lines". The
    `ERRATA` list gains the new erratum and its pages, and the notes for V1a, A1c, V1g, V2c, V2d, V2g, V3b and V3e
    are updated.
  - `scripts/surtitles_check.py`: "39 cards, 46 quotes; 0 problems".
  - `scripts/srt.py`: "8 spoken and 47 sung cues".
  - `scripts/audit_prompt.py`: 42,175 characters.
  - `scripts/manifest.sh`.
- **Stills:**
  - **Commands:** `cd remotion && npx remotion bundle --out-dir=<scratch>`, then
    `npx remotion still <bundle> Edit ../renders/m4_tests/m5_fixes/<id>.png --frame=<f>`. Logs in
    `log/render_logs/m5_fixes_*.out`.
  - **Frames, each about 1.2 s into the note's window:**
    - V1a 1020, V1a2 1131, V1c 1372, V1g 1828, A1c 2124;
    - V2c 3075, V2d 3181, V2g 3510;
    - V3b 4713, V3e 5055, B4 5915;
    - credits 7600, errata 7950.
  - **Sheets:** `review/m4/m5_fixes_notes.jpg` and `review/m4/m5_fixes_endcards.jpg`. Every page fits. V1a, with the
    whole comment, and V2d are the densest.
  - **The errata slip** overflowed at 25 px, which was refit as above; the slip now has two lines to spare.

## 37. 2026-12-08 — The human's calls on the audits (decisions 34); stills for the legibility pass (CPU)

- **Configs:** `config/captions.json` (Verse 1|6, Verse 2|7, Act 2 chorus|0) and `config/endcards.json` (credits
  "the creator"; the errata's NSA line and "The creator worked …"). `scripts/sources.py` notes the NSA decision;
  `scripts/audit_prompt.py`'s section F is brought up to date.
- **Regenerated:**
  - `scripts/sources.py`: 46 quotes, 11 errata lines.
  - `scripts/surtitles_check.py`: 0 problems.
  - `scripts/srt.py`: 47 sung cues; the three lines read as on the bedsheet.
  - `scripts/audit_prompt.py`: 42,419 characters.
- **Stills:**
  - **Bundle:** `cd remotion && npx remotion bundle --out-dir=<scratch>` (`log/render_logs/legibility_bundle.out`).
  - **Stills:** `npx remotion still <bundle> Edit ../renders/m4_tests/legibility/before/<id>.png --frame=<f>`:
    understudy 300, transcript 600, box 1763, telephone 2423, padlock 3203, placard_ft 3338, quote_dram 1731,
    quote_valid 3648, denied 4958, tags 5213, scroll 6263, credits 7600, errata 7950.
  - **Sheet:** the two quote lines and both end cards in `review/m4/decisions34_quotes_endcards.jpg`. Both lines fit
    the bedsheet. The errata slip fits, with the NSA line now on two lines.

## 38. 2026-12-08 — Legibility: the programme's notes fitted, larger prop words, DEN / IED (CPU)

- **Context:** human interventions 23 and 24; decisions 35. Production log 37 has the "before" stills. CPU only: at
  the start, `free -h` showed 33 GiB available and the GPU held 291 MiB (idle).
- **The programme:**
  - **Code:** `remotion/src/Fonts.tsx` exports `fontsReady()`. `Surtitles.tsx`'s `Slide` takes `fit` (sizes in
    `--m`) and `auto` (natural height). `Playbill.tsx` adds `FitSlide`: it bisects 14 times for each note's `--m`
    on a hidden copy, then releases the frame only once the fitted note is on the page, and warns if a note
    overflows at `fit_min`. `npx tsc --noEmit -p ..` (from `remotion/`) passes.
  - **Config:** `config/look.json` `playbill`: size [880, 405], at [-12, 672], tilt [5, 4, 1.5], head_px 17, light
    0.92, sepia 0.05, fit_min 0.5, fit_max 1.5.
  - **Stills:**
    - **Commands:** `cd remotion && npx remotion bundle --out-dir=<scratch>`
      (`log/render_logs/legibility_bundle_after.out`), then
      `npx remotion still <bundle> Edit ../renders/m4_tests/legibility/after/<id>.png --frame=<f>`
      (`log/render_logs/legibility_stills_after.out`).
    - **The notes, at production log 36's frames:** V1a 1020, V1a2 1131, V1c 1372, V1g 1828, A1c 2124, V2c 3075,
      V2d 3181, V2g 3510, V3b 4713, V3e 5055, B4 5915.
    - **Determinism:** V1a and V2d, rendered again after the last code change, match in the programme to 2 levels
      of 255.
  - **Sheets:** `review/m4/legibility_programme_1.jpg` and `_2.jpg`, before (production log 36's stills) against
    after, 100% crops of the corner. Every note fits.
- **The props:**
  - **Archived first:** `archive/m4_tests/legibility_r1/` holds the box and padlock videos, the eight placard takes
    and their sheets as they were.
  - **Config:** `config/props.json`: box width 240 (200) and shadow 228 (190); rsa3072 width 116 (96) and shadow 85
    (70).
  - **Run:** `.venv/bin/python -I scripts/props.py box rsa3072` (18 s; `log/render_logs/props_legibility.log`).
    The box is never hidden. The padlock is hidden by people passing in front at most 52–74% in four takes
    (min_swap, min_c4p, min_c5p, min_d2p), which is correct occlusion. Sheets: `review/m4/props_box_*.jpg` and
    `review/m4/props_rsa3072_*.jpg`.
- **The placards:**
  - **Margin:** `config/placards.json` `margin` 0.06 (0.14). Run: `.venv/bin/python -I scripts/placards.py`, all
    eight takes (5.0 min; `log/render_logs/placards_legibility.log`). The tracks are unchanged; only the paint is
    larger.
  - **DENIED's middle track:** given `"shutter": 0.15` (`scripts/placards.py` reads a placard's own `shutter`).
    The take before is in `archive/m4_tests/legibility_r1/denied_shutter/`. Run:
    `.venv/bin/python -I scripts/placards.py ex_d2_s541` (23 s; `log/render_logs/placards_ex_d2_s541_r3.log`).
  - **DEN / IED:** the human's call. `scripts/placards.py`'s `word_alpha` sets a placard's `lines` centred, 0.1 em
    apart, and checks they spell the word. DENIED gets `"lines": ["DEN", "IED"]` and is painted at 188 px against
    101 px on one line (on a 480 px board). The take before is in
    `archive/m4_tests/legibility_r1/denied_one_line/`. Run: the same command
    (`log/render_logs/placards_ex_d2_s541_r4.log`).
  - **Sheets:** `review/m4/placards_*.jpg`.
- **Staged and checked in the edit:**
  - `.venv/bin/python -I scripts/stage_public.py` (`log/render_logs/stage_public_legibility*.out`), then a new
    bundle (`legibility_bundle_after2.out` to `_after4.out`).
  - **Stills:** telephone 2423, padlock 3203, padlock_after 3533, placard_ft 3338, placard_nyt 3480, and DENIED at
    4958, 5003, 5071 and 5141.
  - **DEN / IED** reads at 1080p in all three tracks, and at phone size. ST14 plays the take at rate 0.8 from song
    137.9 s, so clip frame c is composition frame 773 + 30·(137.9 + c/24).
  - **Sheets:** `review/m4/legibility_props.jpg` (before and after, located by the frames' difference) and
    `review/m4/legibility_phone.jpg` (whole frames at 640×360).
- **1440p test:** `npx remotion still <bundle> Edit ../renders/m4_tests/legibility/V1a_1440p.png --frame=1020
  --scale=1.3333333333` gives 2560×1440. Sheet: `review/m4/legibility_1080_vs_1440.jpg` (the 1080p still upscaled,
  against the 1440p one). The type is a little crisper; the larger gain would be YouTube's bitrate (decisions 35).
- **Regenerated:** `scripts/sources.py` and `scripts/audit_prompt.py` (the placard row reads "DENIED, on two lines
  (DEN / IED)"; 42,445 characters); `scripts/manifest.sh`.

## 39. 2026-12-08 — The Shorts built; test stills (CPU)

- **Context:** human interventions 25; decisions 36.
- **Code:**
  - `remotion/src/Shorts.tsx`: `Short`, `SHORT_IDS` and `shortSpec`.
  - `remotion/src/Root.tsx`: registers `Short-<id>` at 1080×1920, 30 fps.
  - `remotion/src/Edit.tsx`: `programme` prop (default true; the Shorts pass false).
  - `scripts/srt.py`: `cues()` and `write()` pulled out of `main()`. `subtitles/sitting-on-it.en.srt` is byte for
    byte unchanged (`cmp`).
  - `scripts/shorts_srt.py`: new.
  - `npx tsc --noEmit -p ..` passes.
- **Config:** `config/shorts.json`.
- **Captions:** `.venv/bin/python -I scripts/shorts_srt.py` writes `subtitles/sitting-on-it_short_<id>.en.srt`:
  - widespread: 8 cues, edit frames 3474–4500, 34.20 s;
  - telephone: 6 cues, edit frames 1944–2803, 28.63 s;
  - migrate: 5 cues, edit frames 6394–7370, 32.53 s.
- **Stills:**
  - **Commands:** `cd remotion && npx remotion bundle --out-dir=<scratch>` (`log/render_logs/shorts_bundle.out`),
    then `npx remotion still <bundle> Short-<id> ../renders/m4_tests/shorts/<id>_<f>.png --frame=<f>`
    (`log/render_logs/shorts_stills.out`).
  - **Frames:** widespread 90 and 420, telephone 120 and 600, migrate 300, 830 and 960.
  - **Checks:**
    - The header, picture and programme panel sit in the safe zone, and the panel's notes are larger than in the
      edit.
    - The hall's corner is empty where the programme was.
    - At migrate 960 (song 219.37 s, mid-fade) the picture's mean brightness is 52 against 78 at 830, and the
      panel's 127 against 185, so both fade.
    - The edit's own frame 7354 has the same picture (`edit_7354.png`).
  - **Sheet:** `review/m4/shorts_stills.jpg`.

## 40. 2026-12-08 — The first release render stopped; the Shorts framed closer (CPU)

- **First attempt:** `scripts/render_final.sh rc1` (new; decisions 36). It checks the machine, samples memory to
  `log/render_logs/final_<tag>_mem.csv`, renders the edit at 1440p, then each Short, then fades the Shorts' audio.
  It skips outputs that exist.
  - **Failed at its first frame:** "TypeError: The "height" prop passed to `stitchFramesToVideo()` must be an
    integer, but is 1439.999999964." (`log/render_logs/final_rc1.out`). Nothing was written.
  - **Fix:** the scale is now `1.3333333333333333`; in Node, 1080 and 1920 times it are exactly 1440 and 2560.
- **The Shorts framed closer** (decisions 37; human interventions 26):
  - **Code:** `Stage` takes `view`, and `Edit` passes it on; `Shorts.tsx` gives `config/shorts.json` `view`,
    [1288, 585, 1.32]. `npx tsc --noEmit -p ..` passes.
  - **Stills:** a new bundle (`log/render_logs/shorts_bundle_view.out`), then the same seven Short frames to
    `renders/m4_tests/shorts/view/`, first at 1.38 (the push's framing, which cut the feet), then at 1.32.
  - **Regression:** the edit's frame 3181 matches its last render to 2 levels of 255.
  - **Sheet:** `review/m4/shorts_stills_view.jpg`.

## 41. 2026-12-08 — The release renders, rc1: the 1440p final and the three Shorts, checked (CPU)

- **Command:** `scripts/render_final.sh rc1`, in the background, restarted 00:43:43 after the first attempt's
  failure (production log 40; the log's 00:39:43 start is that attempt). Log: `log/render_logs/final_rc1.out`.
  Memory, every 2 s: `log/render_logs/final_rc1_mem.csv`.
- **Machine:**
  - **Before:** 4.6 GiB of RAM used, 33 GiB available, 6.3 GiB of swap already in use, the GPU idle (291 MiB),
    105 GB free on disk.
  - **Peak:** 27,031 MiB used (04:28:36); swap 9,022 MiB.
  - **After:** 3.9 GiB used, swap 7.3 GiB, no render processes left. 103 GB free.
- **Times:** the main video took 16,584 s (4 h 36 min; Remotion's first estimate was 3 h 31 min). The Shorts took
  834 s (widespread), 746 s (telephone) and 672 s (migrate). The job finished at 05:57:40.
- **Warning in the log, harmless:** Remotion reports a version mismatch (zod 3.25.76 installed, 4.5.4 expected). The
  checks below pass.
- **Outputs** (`renders/final/`, out of git; the Shorts' unfaded renders in `renders/final/raw/`):

  | File | Picture | Frames | Length | Size |
  | --- | --- | --- | --- | --- |
  | `not-immediate-and-widespread_1440p_rc1.mp4` | 2560×1440, 30 fps, H.264 CRF 16, 45.4 Mbit/s | 8378 | 279.27 s | 1,597.7 MB |
  | `…_short_widespread_rc1.mp4` | 1080×1920, 30 fps, 9.2 Mbit/s | 1026 | 34.20 s | 40.7 MB |
  | `…_short_telephone_rc1.mp4` | 1080×1920, 30 fps, 9.1 Mbit/s | 859 | 28.63 s | 33.6 MB |
  | `…_short_migrate_rc1.mp4` | 1080×1920, 30 fps, 8.9 Mbit/s | 976 | 32.53 s | 37.5 MB |

  All with AAC 48 kHz at about 320 kbit/s. Every frame count is as expected.
- **Sound against the mix:** `scripts/av_check.py` (new). It counts the frames with ffprobe, then cross-correlates
  1 s windows of the render's sound with the staged mix (`remotion/public/gen/mix.wav`, the composition's audio from
  frame 0), within ±40 ms.
  - **Validated first** on the r2 draft (`renders/m4_draft/not-immediate_m4_draft_r2_540p.mp4 0 8378`, nine
    points): 0.000 ms lag throughout.
  - **The final:** `… not-immediate-and-widespread_1440p_rc1.mp4 0 8378 5 30 60 100 150 200 240 260 275`. Lag
    0.000 ms at all nine points; level −0.01 to −0.04 dB; correlation 0.9997 or better.
  - **The Shorts** (first frame and frame count: widespread 3474 1026, telephone 1944 859, migrate 6394 976; times
    from 0.5 s to the start of the fade-out): lag 0.000 ms at every point; level −0.02 to −0.07 dB.
- **The Shorts' fades,** measured with ffmpeg `volumedetect` on 0.15 s windows, the faded file against the raw one:
  - **First 0.15 s:** widespread, within its first second, −0.71 dB against −0.02 (av_check at 0.05 s); telephone
    −20.5 dB against −16.1; migrate −17.8 against −12.8.
  - **Last 0.6 s:** widespread −30.3 dB against −22.2 near the end; telephone −25.9 against −18.9; migrate −22.5
    against −11.9 (the instrumental is already in under the hall's fade, so the fade matters most here).
- **Sheets:** `.venv/bin/python -I scripts/render_sheet.py <render> <first frame> <out> <cols> <song s…>`:
  - **`review/m6/final_rc1.jpg`,** first frame 0, 5 columns, the r2 sheet's times (−24 … 240). All the shots, the
    pre-show cards, both end cards and the legibility changes (production log 38) are there. At 90.0 s the
    programme is mid-turn, as in r2.
  - **`review/m6/short_widespread_rc1.jpg`,** first frame 3474, 8 columns, 90.5 … 123.8. Frames 1010–1025 (tiled in
    scratch) show the cut to black on the music, the panel dimming with it.
  - **`review/m6/short_telephone_rc1.jpg`,** first frame 1944, 8 columns, 39.5 … 67.4. Every page is RUMOUR; it
    ends in the ST06 blackout.
  - **`review/m6/short_migrate_rc1.jpg`,** first frame 6394, 8 columns, 187.5 … 219.3. It opens on note B7 (the
    contractor rule, "Not yet published"; about 8 s), so the release-day news check (M6) touches this Short too
    (`METADATA.md`).
- **Copies for sending** (`renders/final/preview/`, out of git):
  - **Encoding:** two-pass x264 at 5 Mbit/s, AAC 192 kbit/s, faststart.
  - **Sizes:** widespread 22.2 MB, telephone 18.7 MB, migrate 21.1 MB.
  - **Sent to the human** with each Short's sheet.
- **`METADATA.md`:**
  - **Intervention count:** 27 (human interventions 27 was logged after decisions 38's commit).
  - **New checklist line:** the migrate Short opens on B7.

## 42. 2026-12-08 — Note V2f and the errata slip after the human's NYT check: regenerated, stills (CPU)

- **Changes:** decisions 39. They are in `config/surtitles.json` (V2f), `config/endcards.json` (the fourth erratum),
  `remotion/src/components/EndCards.tsx` (the slip's gaps) and `scripts/sources.py`.
- **Checks and regeneration:**
  - `.venv/bin/python -I scripts/surtitles_check.py`: 39 cards, 45 quotes, 0 problems. V2f now has no quote; its
    window, song 85.80–90.04 s, is unchanged.
  - `.venv/bin/python -I scripts/sources.py`: `docs/sources.md`, 38 notes shown, 45 quotes, 11 errata lines.
  - `.venv/bin/python -I scripts/audit_prompt.py`: `docs/audit_prompt.md`, 42,496 characters.
  - `npx tsc --noEmit -p ..` passes.
- **Stills** (`cd remotion && npx remotion bundle --out-dir=<scratch>`, then `npx remotion still <bundle> Edit
  ../renders/m6_tests/edit_<f>.png --frame=<f>`; logs `log/render_logs/v2f_errata_*.out`):
  - **`edit_3413.png`** (song 88.0 s): V2f, five lines and its credit. It fits its page at a legible size.
  - **`edit_7900.png`:** the errata slip before the spacing change. Its last line, "The notes say so.", sits on the
    sheet's border.
  - **`edit_7900_r2.png` and `edit_7730_r2.png`:** after the change, the slip's text clears the border with room to
    spare.
  - **`short_telephone_f10.png`:** a Short-telephone frame, rendered by mistake while checking; kept.
- **The Shorts:** frames 0, 4, 8 and 14 of the widespread Short (rc1) show V2g in the panel, not V2f, so no Short
  needs re-rendering.

## 43. 2026-12-08 — rc2: the main video and the "migrate" Short patched from rc1; the news rechecked (CPU)

- **Changes in it:** decisions 40–44, human interventions 29–31:
  - **Main video:** the refusal marked on the planning-chat card; the repository on the programme's cover; V2f with
    Reuters; B7 as of Dec 8; the errata slip back to three lines; the series card after it; the slip at 22.04 s.
  - **"Migrate" Short:** B7.
- **`scripts/render_patch.py`** (decisions 41, 44):
  - **Fixes:** ffprobe's CSV ends its lines with a comma, which broke `keyframes()` and `pts()`. An output outside
    the repository crashed the summary.
  - **New option:** `--frames=N`, for a longer composition. The last stretch runs to the new end, the sound is
    the composition's own (`npx remotion render <comp> <wav> --codec=wav`, then AAC 320 kbit/s), and the checks
    hold the base's frames and timestamps plus 1/30 s steps after them.
- **Stopped runs:**
  - **07:14–07:21:** decisions 41's two ranges. Its V2f piece predates Reuters
    (`archive/renders/patch/rc2_03265_03514_v2f-before-reuters.mp4`). Its end stretch had bundled the slip before
    decisions 42, so it was stopped (`log/render_logs/patch_rc2_07310_08377_stopped.out`, memory
    `patch_rc2_stopped_mem.csv`, peak 10.7 GB).
  - **07:28–08:17 (run 1):**
    - **Pieces kept:** 3265–3514 (V2f, 07:52) and 6060–6809 (B7, 08:17).
    - **Piece archived:** 250–980 (07:44; the highlight only, made before the cover's link), as
      `archive/renders/patch/rc2_00250_00980_highlight-only.mp4`.
    - **Stopped** as it reached the end stretch, which had bundled the slip before decisions 44.
    - **The watcher's mistake:** its `pkill -f` matched its own command line, so it ended itself and the chain's
      shell (exit 144) but not the patch script. That script and its render were stopped by PID 10 s into the
      stretch, with no frame rendered.
    - **Logs:** `rc2_chain_run1.out`, `patch_rc2_07310_08377_stopped2.out`, `patch_rc2_00250_00980_superseded.out`;
      `patch_rc2_run1.out` is empty, because Python's output was still buffered when it stopped. Memory:
      `patch_rc2_run1_mem.csv`, peak 15.9 GB.
- **Stills** (`npx remotion still Edit ../renders/m6_tests/rc2c_<f>.png --frame=<f> --scale=1.3333333333333333`, log
  `log/render_logs/rc2c_stills.out`):
  - **850:** the cover with its two-line foot.
  - **8375:** the slip, three errata.
  - **8400 and 8460:** the series card.
- **Run 2, 08:18–10:18.** The chain is `log/render_logs/rc2_chain2.sh`; its output is `log/render_logs/rc2_chain.out`:
  - **Main video:** `.venv/bin/python -I scripts/render_patch.py
    renders/final/not-immediate-and-widespread_1440p_rc1.mp4 renders/final/not-immediate-and-widespread_1440p_rc2.mp4
    rc2 Edit 1.3333333333333333 --frames=8529 470-990 3300-3480 6215-6600 7400-8528`.
    - **Stretches** at rc1's keyframes: 250–1230 (981 frames, done 08:41); 3265–3514 and 6060–6809 (reused from
      run 1); 7310–8528 (1,219 frames, done 09:36).
    - **The sound:** 09:36–10:10, `renders/final/patch/rc2_audio.wav`. Remotion steps through all 8,529 frames to
      collect it, so it took 34 min, not the few minutes planned.
    - **Splice:** 3,200 frames re-rendered, 5,329 copied. Every piece's parameter sets match rc1's. Every frame's
      framemd5 matches its source, and the decode has no errors.
  - **"Migrate" Short:** `render_patch.py renders/final/raw/short_migrate_rc1.mp4
    renders/final/raw/short_migrate_rc2.mp4 rc2-short-migrate Short-migrate 1 0-206`. It patched 0–249 (250
    frames, 10:12–10:15) with the base's sound, and every frame matched. Then the fades (`config/shorts.json`:
    0.15 s in, 0.6 s out from 31.933 s) went to `renders/final/not-immediate-and-widespread_short_migrate_rc2.mp4`.
- **Results:**
  - **`renders/final/not-immediate-and-widespread_1440p_rc2.mp4`:** H.264 2560×1440, 30 fps, 8,529 frames,
    284.300 s (4:44.3), 1,615.2 MB. Video 45.1 Mbit/s; AAC 48 kHz, 326 kbit/s.
    - **`scripts/av_check.py … 0 8529`** at 5–282 s: every lag 0.000 ms.
      - Up to 279 s, levels −0.00 to −0.05 dB and correlation 0.9995 or better.
      - At 282 s, −0.99 dB and 0.9917. That 1 s window runs into the end's 2 s fade, which starts at 282.3 s.
    - **The fade,** as 0.25 s RMS of rc2 against the mix: within 1 dB up to 282.0 s, then −1.3, −4.4, −9.4 and
      −20.3 dB at 282.5–284.0 s. The last 50 ms peak at 0.007.
  - **`renders/final/not-immediate-and-widespread_short_migrate_rc2.mp4`:** 1080×1920, 976 frames, 32.533 s,
    37.6 MB. Lags 0.000 ms; levels −0.02 to −0.09 dB.
- **Determinism:** PSNR of rc2 against rc1 on the frames each stretch re-rendered without a change:
  - **250–469:** mean 47.28 dB, lowest 46.92.
  - **3265–3336:** 45.50, lowest 44.33.
  - **6060–6213:** 45.50, lowest 45.16.
  - **7310–7413:** 44 frames identical (the black after the hall's fade, from frame 7370); the other 60 average
    47.38, lowest 45.27.
  - So the frames match rc1 up to the encoding (decisions 41). The chain's own line for 7310–7413 printed a mean of
    27.34, because its awk read "inf" as 0; the figures above come from the same ffmpeg output, read in Python.
- **Memory:** `log/render_logs/patch_rc2_mem.csv`, peak 27.6 GB used at 10:00:52 (the sound render), with 38 GB
  installed. The GPU was idle, and nothing else was running. Afterwards no render process was left.
- **Federal Register:** today's public inspection list, saved at 9:44 ET, regular filings updated Dec 8 at 8:45 ET
  (`curl https://www.federalregister.gov/api/v1/public-inspection-documents/current.json?per_page=1000` →
  `docs/sources/federalregister_2026-12-08_public_inspection_0945et.json`).
  - **Result:** 111 filings; none is a FAR rule or mentions FIPS, cryptography or post-quantum.
  - **The Defense Department's three** (2026-24974, -24975, -24977): information collections, with no match for
    those terms in their PDFs.
  - **So** B7's "Not yet published (Federal Register, checked Dec 8)" holds. The file is added to B7's pages in
    `scripts/sources.py`, and `docs/sources.md` is regenerated.
- **Sheets:**
  - **`review/m6/final_rc2.jpg`:** rc1's times, plus −12, 87.5, 188, 253, 255, 257 and 258.
  - **`review/m6/short_migrate_rc2.jpg`:** 187.5 … 219.3.
  - **What they show:** the marked refusal (−6 s), the cover's link (4 s), V2f with Reuters (87.5 s), B7 (182,
    188 s), and the series card from the cut to its fade.

## 44. 2026-12-08 — The video's link in the README and the Shorts' footer (web)

- **The upload:** human interventions 34, https://www.youtube.com/watch?v=cGos3A8bTH8.
- **Check:** YouTube's oEmbed for the link (`curl -s -o /dev/null -w '%{http_code}'
  'https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v=<id>&format=json'`):
  - **This video:** 403. Ration Your RAM's video gives 200 and a made-up ID gives 400, so the video exists but
    doesn't show its details to an outside request yet, as when it is private.
- **The link,** as https://youtu.be/cGos3A8bTH8 (Ration Your RAM's form), is now in:
  - **The README:** a "Watch it on YouTube" line; the status line ("Finished and uploaded December 8, 2026"); "Where
    it stands", which now lists what's left for the human.
  - **`METADATA.md`:** the Shorts' shared footer, and the checklist's "After upload" item.
  - **`docs/plan.md`:** the M6 row and the release section.
- **The repository's website:**
  - **The attempt:** `gh repo edit Derivative-Work/not-immediate-and-widespread --homepage
    https://www.youtube.com/watch?v=cGos3A8bTH8` was refused: "HTTP 403: Resource not accessible by personal access
    token".
  - **So:** the website field stays with the human, and the README, `METADATA.md` and the plan say so.
- **Also:**
  - **The README:** "will run the audits" now reads "ran the audits"; M5 is done.
  - **The interventions:** the README's count is now 34.
  - **The main description's "All 33 interventions are logged"** stays as it went up. The checklist notes that the
    upload made 34.
- **Not changed:** the brief. The repository is still private (`gh repo view … --json visibility`).

## 45. 2026-12-08 — Thumbnails D–H rendered (CPU)

- **Why:** human interventions 35, decisions 48.
- **Config:** `config/thumbnails.json` gains D (frame 593, crop [956, 480, 1.42]), E (2003, view [1420, 850, 1.9]),
  F (6623) and G (3398), both in the Shorts' view [1288, 585, 1.32], and H (233, crop [962, 494, 1.5]). None shows
  the programme.
- **Frames first:** the candidates were pulled from rc2 to choose them (`ffmpeg -i
  renders/final/not-immediate-and-widespread_1440p_rc2.mp4 -vf "select=eq(n\,<f>),scale=1280:720"`, frames 233, 593,
  1583, 2003, 3398, 6623 and 6800; scratch, not kept).
- **Render:** one bundle, then the stills (log: `log/render_logs/thumbnails_2.out`):
  - `npx remotion bundle remotion/src/thumbs/index.ts --out-dir <scratch>/bundle`
  - `npx remotion still <scratch>/bundle Thumb-<id> <scratch>/thumb_<id>.png --frame=0` for D–H. About 40 s in all.
  - D reframed (its first crop, [935, 400, 1.75], cut the chat card at both sides), re-bundled and rendered again.
  - The log's "Version mismatch" warning (zod) is in the first thumbnails' log too (`thumbnails.out`); the stills
    rendered.
- **Outputs:** `renders/thumbnails/thumb_{D,E,F,G,H}.png`, 1280×720 PNG, 1.44–1.63 MB each (under YouTube's 2 MB).
  The first D is `archive/thumbnails/thumb_D_tight-crop.png`.
- **Sheet:** `review/m6/thumbnails_2.jpg`. Tiles 640×360, three to a row, each labelled with its frame (an inline
  OpenCV script, as the first sheet).
- **Machine:** another project's CPU jobs were running (load 15–20). 30 GB of RAM was free and the GPU idle; a still is
  one page render, so it was run alongside.

## 46. 2026-12-08 — Thumbnail E2 (CPU)

- **Why:** human interventions 36, decisions 49.
- **Choosing the frame:** frames from rc2 (1440p) with ffmpeg's `select`, `crop` and `tile`:
  - every 30th from 1650 to 2580;
  - then every 10th from 2130 to 2360, cropped to the soloist and the box.
  - Picked frame 2220. A grid over its framing (frame 2220, crop 1067×600 at 927,560) gave the box's place:
    thumbnail x 775–1060, y 435–660.
- **Code:** `remotion/src/thumbs/ThumbRoot.tsx`: a `Printed` card (optional `ink`), `cards` and `grade`. The default
  card is unchanged.
- **Config:** `config/thumbnails.json`, E2: frame 2220, view [1460, 860, 2.4], grade 1.08 / 1.08 / 1.2, two cards.
- **Renders:** each was `npx remotion bundle …`, then `npx remotion still <bundle> Thumb-E2 … --frame=0`; log in
  `log/render_logs/thumbnails_2.out`.
  - **v1:** the red label hid the box. `archive/thumbnails/thumb_E2_v1_label-hides-box.png`.
  - **v2:** the label on the box's face, 44 px. `archive/thumbnails/thumb_E2_v2_smaller-cards.png`.
  - **v3:** both cards larger, 84 and 52 px. This is `renders/thumbnails/thumb_E2.png`, 1280×720, 1.50 MB.
- **Phone check:** v2 and v3, and E against v3, scaled to 360 and 168 px wide (`scale=…:flags=area`).
  - **Sheet:** `review/m6/thumbnail_E2.jpg` (OpenCV, inline): E and E2 at 640, 360 and 168 px.
- **Machine:** as in production log 45. Each still is one page render.

## 47. 2026-12-08 — Release v1.0 staged (CPU)

- **Why:** human interventions 37, decisions 50.
- **Script:** `scripts/release.sh`, after Effective Immediately's and Ration Your RAM's. It hard-links the videos into
  `release/` (git-ignored), copies the captions and thumbnails, and writes three tars, sorted and without the local
  user. It fails if any file is 2 GiB or more, if the mix's tar holds the SFX stem, if a file in a tar isn't in the
  manifest, or if the manifest's lines for the audio, the generated takes, the final renders and the thumbnails no
  longer match.
- **Command:** `scripts/release.sh` (5.5 s; load 0.2, 34 GB of RAM available, 81 GB free on disk).
- **Staged** (3.4 GB in all):
  - `not-immediate-and-widespread_1440p.mp4` (1.62 GB) and the three Shorts (33.6–40.7 MB), with their four SRTs;
  - the nine thumbnails, `not-immediate-and-widespread_thumbnail_{A,B,C,D,E,E2,F,G,H}.png` (1.44–1.63 MB);
  - `inputs-suno.tar` (661 MB, 15 files), `inputs-mix.tar` (294 MB, 3 files), `takes.tar` (851 MB, 642 files);
  - `SHA256SUMS` (sha256 `ae6384f5…`).
- **Checks:** all passed. The manifest needed no update (921 files; its 676 lines for these files match).
- **Notes:** `docs/release_notes.md`, in the siblings' form. README, `LICENSE-media.md`, `METADATA.md` and the plan
  point to the release.

## 48. 2026-12-08 — Release v1.0 created as a draft (web)

- **Why:** human interventions 37, decisions 50.
- **Command:** `scripts/release.sh --create`, which re-stages `release/` and runs `gh release create v1.0 --draft
  --target main --title "(Not) Immediate and Widespread v1.0" --notes-file docs/release_notes.md` with every file.
  Log: `log/render_logs/release_v1.0.log`.
- **Result:** a draft release, "(Not) Immediate and Widespread v1.0", tag v1.0 on main (created when it's published),
  with all 21 files uploaded at their staged sizes. The re-staged tars came out byte for byte the same: `SHA256SUMS`
  is again `ae6384f5…`, and the copy downloaded from the draft matches it.
- **The human's:** publishing it, once the repository is public. Until then its address is a draft's
  (`…/releases/tag/untagged-…`); the README's link to `releases/tag/v1.0` works once it's published.
