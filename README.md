# (Not) Immediate and Widespread

**AI-generated satire.** Finished and uploaded December 8, 2026. A patter song about the "Factoring in P" rumours of
November 2026, the cryptography findings two AI labs disclosed to governments without saying what they were, and the
vague official statements around them. It is staged as the Much Hedging Amateur Operatic Society's one-night run (an
invented village company) and filmed from the back of a parish hall on one locked camcorder. The production is
visibly cheap, and that's the joke: institutions that won't show their work, staged by a company that can't afford to
hide theirs. As in a real house, the surtitles on the bedsheet carry the words being sung, and the printed programme,
held up in the front row, carries every source, date and evidence tier. Working name: Sitting On It.

**Conflict of interest:** Anthropic is a party to this story. Its researchers are among the discoverers, it co-signed
the labs' Dec 5 statement and it published the lattice papers the song mentions. Claude, Anthropic's model, researched
the sources, wrote the brief and made the video through Claude Code. It stepped aside as lyricist, citing that
conflict, so the words are Gemini's (Google), revised by the human. A later request for a Claude draft was stopped by
an automated safety system, and no reason was given. The pre-show announcement and the end cards say so. Models from
other labs audited it, and every audit finding Claude didn't take up goes to the human.

**Watch it on YouTube:** https://youtu.be/cGos3A8bTH8 · [the release](https://github.com/Derivative-Work/not-immediate-and-widespread/releases/tag/v1.0)
(the files: the video, the three Shorts, captions, the thumbnail options, the audio and the production archive)

This repository is the production record. Claude Code produces the video. A human approves each milestone, made the
Suno generations, voiced the Stage Manager, made the sound mix, picks the takes and ran the audits in the other
labs' apps. Every human action is logged in the human's words in
[`log/human_interventions.md`](log/human_interventions.md) (37 so far).

**The production log and decisions are written by the agent and are a record of the work, not a statement of fact
about any company or person:** where they discuss a fact, the programme's notes and their sources are the reference.

## Where it stands (December 8, 2026)

- **Done:**
  - **M0–M4:** setup and timing, the stills and the hall, the section composites, the motion, and the cut. The
    human approved the cut on Dec 8 (human interventions 30).
  - **The checks (M5):** three audits, from ChatGPT, Copilot and Gemini, verbatim in [`log/audits/`](log/audits/)
    with Claude's triage. Also the human's check of every quote's page, and the frame check for real people and
    logos (human interventions 28–30, decisions 33, 39, 42).
  - **Release day (M6):** the news rechecked on Dec 8 (decisions 42, production log 43), and the release renders.
    The main video is rc2, 4:44.3 at 2560×1440; the three vertical Shorts are also done. Every render is checked frame
    by frame and for sync against the mix (production log 41, 43).
- **Uploaded:** the main video, by the human on Dec 8 (human interventions 34): https://youtu.be/cGos3A8bTH8. Its
  link is now here and in the Shorts' footer (production log 44).
- **The release:** v1.0, built by [`scripts/release.sh`](scripts/release.sh), is a draft on GitHub (production log
  47, 48).
- **Open, the human's:** the rest of the upload, from [`METADATA.md`](METADATA.md): the video's thumbnail and end
  screen, the three Shorts, the video as this repository's website, making this repository public and publishing
  the release. If the Shorts go up after Dec 8, recheck the federal contractor rule first: the "migrate" Short opens
  on its note (the checklist says how), and a patched Short replaces its file in the release.

## How it was made

| Stage | What | Tools |
| --- | --- | --- |
| Research | The rumour chain, the statements and the papers, each page saved on Dec 7 (the release-day check's on Dec 8) and every quote checked against its saved copy ([`docs/surtitle_sources.md`](docs/surtitle_sources.md), [`docs/sources/`](docs/sources/)) | Claude; headless Chrome |
| Words | Written by Gemini from a lyric brief ([`docs/lyric_brief_v2.md`](docs/lyric_brief_v2.md)), revised by the human; one line changed after Suno refused it ([`lyrics/`](lyrics/)) | Gemini; a human |
| Song | One Suno take, "The Rumor Mill" ([`docs/suno/`](docs/suno/)), as the human post-filtered it (music-deslop, M6f 10k), with its 11 stems for timing | Suno v6; music-deslop |
| Sound | The human's mix: the Stage Manager's pre-show announcement (the human's voice), the song, the applause and an instrumental cover under the end cards ([`docs/suno_instrumental/`](docs/suno_instrumental/), [`docs/sfx/`](docs/sfx/)) | Suno v6; Pixabay sound effects; a human |
| Timing | Lyrics aligned to the vocal stem, beats tracked (about 136 bpm), the shots placed on the map ([`timing/map.json`](timing/map.json)); the mix aligned to the take by cross-correlation | WhisperX, librosa |
| Stills | The hall (one plate, locked), the four sets, the cast and props, every sign blank | FLUX.2 [dev] in ComfyUI, on an NVIDIA GeForce RTX 5090 |
| Clips | Moving shots from the section composites, each frame held to the hall so the camera never moves | LTX-2.3 image-to-video in ComfyUI |
| Graphics and edit | Every word on screen: the surtitles keystoned into the bedsheet, the programme's pages, the words on props and placards, the pre-show cards, the end cards, the subtitles; the cut | Remotion 4 |
| Checks | Every quote found in its saved page (`scripts/surtitles_check.py`); contact sheets of every render ([`review/`](review/)); the release renders' sync against the mix (`scripts/av_check.py`); audits by other labs' models (M5) | scripts; a human; other labs' chat apps |
| Human | Milestone approvals, the Suno takes, the Stage Manager's voice, the mix, the takes, the audits, every note | a human |

## How it's staged

- **The surtitles are the lyric,** one slide per sung line, on a bedsheet over the stage
  ([`config/captions.json`](config/captions.json)).
- **The programme is the evidence.** A spectator in the front row holds it up and turns a page as each claim is sung:
  the quote, who said it and when, and its tier (RUMOUR · REPORTED (UNCONFIRMED) · REPORTED · OFFICIAL STATEMENT ·
  PUBLISHED · VERIFIED, never rounded up). Quotes are verbatim from the primary page; four pages also explain a term
  ([`config/surtitles.json`](config/surtitles.json)). The programme's cover gives this repository's address.
- **No guessing on stage:** no prop, sign or note says any algorithm, curve or key size is broken. The generated
  boards are blank; their words are set in code ([`config/props.json`](config/props.json),
  [`config/placards.json`](config/placards.json)).
- **No real people on stage,** no logos, and nothing from any existing production: people are named only in the
  programme's notes, and newspapers only as plain text.
- **The pre-show:** the Stage Manager's announcement over the PA, with the understudy slip and the planning-chat
  exchange it refers to held up as cards. Claude's refusal is marked on the card, as if with a highlighter
  ([`config/announcement.json`](config/announcement.json)).
- **The end cards:** the Society's programme, its credits page and an errata slip of disclosures, under the
  instrumental, then the series' card: Derivative Work and its links
  ([`config/endcards.json`](config/endcards.json)).

## Sources

[`docs/sources.md`](docs/sources.md) lists every factual claim on screen with the pages to check it against: each of
the programme's 38 notes and its quotes, the pre-show cards, the words on props, and the errata slip line by line. It
is generated by [`scripts/sources.py`](scripts/sources.py) from the configs that render the video. The research notes behind it, with the discrepancies found between the brief, the lyric and
the pages, are in [`docs/surtitle_sources.md`](docs/surtitle_sources.md).

## Where things are

- [`log/production_log.md`](log/production_log.md): every generation, analysis and render, with the command, inputs
  and outputs.
- [`log/human_interventions.md`](log/human_interventions.md): every human action, in the human's words.
- [`log/decisions.md`](log/decisions.md): every deviation from the brief, and why.
  [`log/ai_changes.md`](log/ai_changes.md): what the generators changed.
- [`log/prompts/`](log/prompts/): every still and clip prompt with its seed, and the Suno prompt.
- [`docs/brief.md`](docs/brief.md): a plain-text mirror of the brief (concept, lyrics, sets, cast, shot list ST01–ST18,
  cautions, programme insert, audit prompt). The video deviates from it where `log/decisions.md` says so.
- [`docs/plan.md`](docs/plan.md): the milestones, and each gate's questions and answers.
- [`METADATA.md`](METADATA.md): the upload's titles, descriptions, tags and settings, for the main video and the
  Shorts.
- [`docs/audit_prompt.md`](docs/audit_prompt.md): the prompt for the other labs' audits, built from the configs by
  [`scripts/audit_prompt.py`](scripts/audit_prompt.py).
- [`docs/planning_chat/`](docs/planning_chat/): the planning chat. [`docs/suno/`](docs/suno/) and
  [`docs/suno_instrumental/`](docs/suno_instrumental/): the Suno takes' page records.
- [`lyrics/`](lyrics/): the lyrics as pasted and as sung. [`subtitles/`](subtitles/): the SRT.
- [`config/`](config/): the notes, captions, props, picks, look and every edit setting. [`timing/`](timing/): the
  timing map.
- [`remotion/src/`](remotion/src/): the graphics and the edit. [`scripts/`](scripts/): one script per step, each
  documented at the top.
- [`review/`](review/): a contact sheet for every render.

## Reproducing it

Large files (audio, stills, clips, renders, the edit) are not in git; [`MANIFEST.sha256`](MANIFEST.sha256) lists
them with checksums. The production archive is the
[v1.0 release](https://github.com/Derivative-Work/not-immediate-and-widespread/releases/tag/v1.0), built by
[`scripts/release.sh`](scripts/release.sh), with notes in [`docs/release_notes.md`](docs/release_notes.md). It holds:

- the upload files (the main video and the three Shorts), with their captions and the nine thumbnail options;
- `inputs-suno.tar`: Suno's audio, which can't be regenerated: the take and its instrumental cover, as downloaded and
  as post-filtered, and the take's eleven stems;
- `inputs-mix.tar`: the human's mix and two of its stems, the music and the Stage Manager's voice. The third stem,
  the sound effects, isn't offered: it carries the two Pixabay effects, which are part of the mix only;
- `takes.tar`: every generated still, clip, cutout and composite, used or not;
- `SHA256SUMS`.

The steps, in order, with their exact commands, are in the production log.

- Every random process reads its seed from [`config/seeds.json`](config/seeds.json) (main seed 541, for the
  "five-four-one pages" the lyric sings). Stills and clips with the same seed, weights and ComfyUI version should match
  on the same GPU (production uses an NVIDIA GeForce RTX 5090, 32 GB); expect small differences elsewhere.
- The song can't be regenerated: Suno doesn't give the same song twice, and the mix was made by hand.
- Python steps run on this repository's environment (`uv sync`); captures and the edit need Node (`npm ci`).
- **The release renders:** `scripts/stage_public.py`, then `scripts/render_final.sh <tag>` (the main video at 1440p
  and the three Shorts). A change to a few stretches is spliced into the last release with
  `scripts/render_patch.py`, which re-renders only those stretches. For a quick look:
  `cd remotion && npx remotion render Edit <out.mp4>`.

## Licences

- **Video and assets:** [CC BY-NC-SA 4.0](LICENSE-media.md). That file lists exactly what it covers and what it
  doesn't (the models, the Suno page records, the two Pixabay sound effects, the statements and reports cited).
- **The saved copies of the cited pages** ([`docs/sources/`](docs/sources/)) are their publishers', under neither
  licence. They are kept so the fact check can be done against each page as it stood, since published pages have
  changed without notice or a correction (decisions 39). A publisher who wants a copy taken down can email
  derivative-work@albertarmea.com or [open an issue](https://github.com/Derivative-Work/not-immediate-and-widespread/issues).
- **Code:** [MIT](LICENSE). Rendering it needs [Remotion](https://www.remotion.dev), which has its own licence: free
  for individuals, small companies and non-profits.

## Credits

- **Words:** Gemini (Google), from a lyric brief, revised by the human. Claude stepped aside as lyricist (above).
- **Music:** Suno v6, one take ("The Rumor Mill", 6205c5b5), and an instrumental cover of it (aadd2344) under the end
  cards, both made by the human and post-filtered with music-deslop (M6f 10k).
- **The Stage Manager and the sound mix:** the human.
- **Sound effects** (Pixabay Content License): "Audience crowd party voices theatre CAA 190209" by TRP (Freesound),
  and "Cheering Crowd" by Universfield.
- **Research, brief and video:** Claude Code with Claude Opus 5.5 (Anthropic), with stills from FLUX.2 [dev] (Black
  Forest Labs) and motion from LTX-2.3 (Lightricks), each used under its own licence.
- **Pipeline:** the ComfyUI and LTX-2.3 steps reuse the series' scripts (Effective Immediately, Buy It on Margin,
  Sugar Push; same author, MIT).
- **Series:** [Derivative Work](https://www.youtube.com/@DerivativeWork) ·
  [github.com/Derivative-Work](https://github.com/Derivative-Work).
- **Fonts:** [Old Standard TT](https://fonts.google.com/specimen/Old+Standard+TT) and
  [Noto Sans Symbols 2](https://fonts.google.com/noto/specimen/Noto+Sans+Symbols+2) (SIL Open Font License 1.1), in
  `remotion/public/fonts/`.
