# Licence for the video and its assets

Copyright 2026 Albert Armea.

"(Not) Immediate and Widespread" (the video; working name Sitting On It) and its assets are licensed under
the [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International licence](https://creativecommons.org/licenses/by-nc-sa/4.0/)
(CC BY-NC-SA 4.0). The full legal code is in [LICENSES/CC-BY-NC-SA-4.0.txt](LICENSES/CC-BY-NC-SA-4.0.txt).

The code is under the MIT licence instead: see [LICENSE](LICENSE).

This follows the rest of the series (decisions 2), confirmed by the human. Suno's record of the take gives its
ownership reason as "subscribed" (a paid plan), so the free tier's terms, under which Suno owns the song, don't apply.

## What this covers

- The video in all its cuts, with its surtitles, end cards and thumbnails.
- The music: the Suno v6 take "The Rumor Mill" (6205c5b5) and its Suno Studio stems, and the instrumental cover
  take (aadd2344, also "subscribed"), as generated and as the human processed them (`audio/`).
- The human's recordings and mix: the Stage Manager's voice and the full mix with its stems (`audio/mix/`,
  `audio/stems/human/`), apart from the two sound effects below.
- The generated stills and clips, the sets, props and performers as generated, and the frames rendered from them.
- The on-screen text and graphics: surtitles, signs, placards, the easel sign, the program insert and errata slip, and
  every other word the code renders.
- The production record, written by the agent: the logs and prompts under `log/`, the timing maps, the lyrics files,
  the production's own documents under `docs/` (with the mirrors of the brief and the lyric brief) and the planning
  chat in `docs/planning_chat/`.

## What this doesn't cover

- **Code** (`scripts/`, `remotion/`, `config/` and the build files): MIT, see [LICENSE](LICENSE). Where a source file
  holds both code and on-screen text or design, the code is MIT and the frames it renders are CC BY-NC-SA.
- **The lyrics' authorship:** words by Gemini (Google), revised by the human (brief). They are part of the song as
  above; the credit is the brief's.
- **The generative models** (FLUX.2 [dev], LTX-2.3 and any others logged) are used under their own licences and aren't
  offered here.
- **The Suno page records** in `docs/suno/` and `docs/suno_instrumental/` are Suno's metadata for the takes, kept as
  a record.
- **The two sound effects** in the mix are from Pixabay, under the [Pixabay Content License](https://pixabay.com/service/license-summary/),
  not CC BY-NC-SA: "Audience crowd party voices theatre CAA 190209" by TRP (Freesound, via freesound_community)
  and "Cheering Crowd" by Universfield. They are part of the mix, and not offered on their own: the release leaves
  out the mix's sound-effects stem (`SFX.aif`) for that reason. Their pages are in `docs/sfx/`.
- **The cited pages:** the statements, reports, papers and posts cited in the programme's notes and the description
  belong to their authors and publishers. The copies saved in `docs/sources/` are kept so the fact check can be
  done properly, against each page as it stood. Published pages have changed without notice or a correction: the
  NYT's Dec 3 report of the NSA's request is no longer in its article, which records no correction (note V2f,
  decisions 39). The copies aren't offered under this licence, and `docs/sources/index.json` gives each one's
  address. A publisher who wants a copy taken down can email derivative-work@albertarmea.com or
  [open an issue](https://github.com/Derivative-Work/not-immediate-and-widespread/issues).

## Attribution

Credit "(Not) Immediate and Widespread" by Albert Armea, made with Claude Code (Opus 5.5), Gemini and Suno v6,
licensed CC BY-NC-SA 4.0, with a link to the repository once it is public.
