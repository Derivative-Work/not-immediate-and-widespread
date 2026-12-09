# Human interventions

Append-only. Every human action: when, what, and why. Planning-chat message numbers follow
`docs/planning_chat/planning_chat.md`.

## 1. 2026-11-25 to 2026-12-07 UTC (logged retroactively) — Planning chat, lyrics and brief

- **What:** The human asked Claude to investigate the rumours of a "Factoring in P" result and their fit for a song for
  the channel (message 1), then to pull the news as it developed (3, 5: "by my read, the news is entirely overblowing
  the actual story"; 7: the reporting "reading as extremely vague to me, which seem like it could itself be content").
  They asked for genres (9), a style prompt "that would evoke CCR (a la 'I Heard It Through The Grapevine')" (11), spy
  and detective genres (13) and songs that "intentionally fail to musically resolve" (15).
- **Lyrics:** "I had Gemini write the lyrics for this one. I went with the Gilbert and Sullivan for this (none of the
  *published* songs have used it yet). Audit it" (17, Gemini's v1). They passed on Gemini's sources (19; an attachment
  the snapshot doesn't carry). They asked Claude for its own version (21); Claude's draft was stopped partway by an
  automated safety system, and Claude declined to retry and offered a writing brief instead (22), which the human
  accepted (23; the doc "Lyric Brief for v2", `docs/lyric_brief_v2.md`). They brought revisions back for audit (25, 27,
  29 with the Chrome sources, 31), ending at v5, which Claude's audit cleared (32).
- **Visual style and brief:** "a fake, visibly low-budget theatrical production", quick to make, "to catch the news
  cycle" (33); option 2, the amateur operatic society on one locked camera, as a doc (35; the brief, 36). They listed
  the AI refusals met so far and asked whether they could become content (37): Claude's recommendation that someone
  else write the lyrics, the stopped draft, and Suno's refusal of "fifty grand" ("claiming to match an artist name"),
  for which they rewrote Verse 3's first two lines ("fifty K", "joined the fray"). They chose the pre-show
  announcement with the understudy slip and the chalkboard correction (39), and asked for the lyrics and an audit
  prompt for other models in the brief (41).
- **Evidence:** `docs/planning_chat/` (43 messages, snapshot taken 2026-12-07T06:05:56Z); the brief at rev 22
  (`docs/brief.md`); the lyric brief at rev 14 (`docs/lyric_brief_v2.md`).

## 2. 2026-12-07T05:55:32Z (Suno's created_at; logged retroactively) — Suno take

- **What:** The human generated the song in Suno and chose this take.
- **Take:** clip `6205c5b5-8fb7-45b4-b168-ca325f09292b`, shared as https://suno.com/s/QQx8ufzr75Gtdz4i, titled "The
  Rumor Mill" under the series' Suno profile. Model v6 (`chirp-hawk`), 220.76 s, task `gen`, the second take of its
  batch (`batch_index` 1), sliders `style_weight` 0.8 and `aug_creativity` 1, an exclude list, not public; ownership
  "subscribed" (a paid plan). Other takes aren't visible from the share page.
- **Style prompt, exclude list and lyrics:** `log/prompts/m0_suno.md`; the lyrics are v5 but for "GPUs" and a comma.
- **Before it:** Suno refused lyrics containing "fifty grand" (message 37); the reason it gave and the change are the
  brief's (pre-show announcement, Verse 3 surtitles, errata slip).
- **Why:** The agent has no access to Suno.

## 3. 2026-12-07 01:01–01:03 local (file times and Suno's export stamps 06:01:11Z and 06:02:44Z; logged retroactively) — Song and stems downloaded

- **What:** The human exported the take as WAV (`~/Downloads/sitting-on-it.wav`) and its 11 stems from Suno Studio
  (`~/Downloads/sitting-on-it-stems.zip`). No mix of their own: the song is Suno's take as generated.
- **Imported by the agent:** production log 2.

## 4. 2026-12-07 — Production started

- **What:** "Let's get started with the brief at https://claude.ai/artifact/3hLGYUoZRXAYQy6wjFPpps#109b7137-6f9d. The
  planning chat, which you'll also need to archive, is at
  https://claude.ai/share/619d6772-0ad6-4479-a0fc-03e7dbd979b8. The song and stems are in ~/Downloads/sitting-on-it*,
  which come from the Suno take at https://suno.com/s/QQx8ufzr75Gtdz4i (which you'll also need to archive). The
  previous songs, which you may look but not touch, are in the parent directory for reference."
- **Why:** Start of production (M0).

## 5. 2026-12-07 — M0 gate answered

- **What:** The human's answers to the M0 gate questions (`docs/plan.md`), verbatim:
  1. "The lyric spots sound right."
  2. "Let's go with \"(Not) Immediate and Widespread\""
  3. "I'll voice both Stage Manager bookends"
  4. "Try your trim for now; I'll replace it with mine later once I have the bookends for you"
  5. "Yes add the blackout."
  6. "Yes snap the blackouts with the music."
  7. "Society name is fine."
  8. "They've *all* been Claude to date."
  9. "Correct, only put the surtitles as on-screen text."
  10. "GPU should be free right now. This is the highest priority project."
  11. "Yes, licenses are good."
- **Effect:** decisions 5–11; the lyrics as sung are final; M1 starts on the GPU.
- **Still to come from the human:** the two Stage Manager recordings (the pre-show announcement and "so kindly
  migrate") and their own trim of the ending.

## 6. 2026-12-07 — M1 and M2 gate answered

- **What:** After the provisional picks, the composites, the edit's first frames, the cast sheet and the three M3 test
  clips (sent on request: "Send me the test clips here too"), the human answered the M1 and M2 gate (`docs/plan.md`),
  verbatim: "The recommendations all look good to me, keep going. I'll recheck the flagged facts later with the audit
  and repaint if surtitles do turn out to be insufficient"
- **Effect:** decisions 16: the picks stand, the Mill's sails turn in code, 16:9, and the surtitle cards as drafted
  with the proposed fixes; M3 production starts. The flagged facts go to the human's audit (M5).

## 7. 2026-12-07 — The Messengers' placards; ST09 retaken

- **What:** The human asked, verbatim: "Is there anything supposed to go on the messengers' signs". The agent
  answered from the brief: FT and NYT in ST09 as plain text (no mastheads, no brand colours), and the P=BQP scroll
  and the DENIED placard in ST14. Then, verbatim: "Retake for two messengers, then test the compositing (see Ever
  Present and Effective Immediately for reliable alignment methods)."
- **Effect:** answers M3 gate question 2 (`docs/plan.md`). Batches d and e, one Messenger per clip, and the placard
  words painted in code (production log 21, decisions 19).

## 8. 2026-12-07 — The lock-changing scene doesn't read

- **What:** While the placard test was finishing, verbatim: "once you're done with that, look into the lock changing
  scene -- it's not reading as the lock being changed"
- **Effect:** the next step, after production log 21.

## 9. 2026-12-07 — How the padlock swap is fixed

- **What:** The agent diagnosed ST08 (its take is a loop that hangs the same small padlock back, and the padlock is
  about 25 plate px, under a bent stagehand) and sent a mock-up of the M1 cardboard padlock at about 3× on the chain.
  The human then chose, from the agent's options (each the recommended one):
  1. The swap: "LTX swap clip (Recommended)", new ST08 clips pinned on the composite at the start and guided at the
     end to the state with the big padlock.
  2. Continuity: "Regenerate from it (Recommended)", new loops for ST09–ST11 from the big-padlock state, new picks,
     the FT/NYT placards repainted.
  3. The label: "Paint P-384 on it (Recommended)", set in code on the big padlock's face.
- **Effect:** decisions 20, production log 22.

## 10. 2026-12-07 — The M3 gate answered

- **What:** The human answered M3 gate questions 1 and 3–6 (`docs/plan.md`), verbatim: "The rest of the clips are
  fine. I'm good with the sails as-is: it reads (correctly IMO) as a cheap production where the person responsible
  for turning it forgot halfway through. Exchange and company are fine as-is, as are the cuts."
- **Effect:** decisions 21. M3 is closed.

## 11. 2026-12-07 — ST08's RSA-3072 beat: retake ST08 only

- **What:** The agent reported that its ST08 swap prompt (min_swap) had dropped the brief's second prop gag: a
  stagehand digs an old padlock labelled RSA-3072 out of the trunk and dusts it off. The human chose, from the
  agent's options, "Retake ST08 only (Recommended)": new swap takes in which the stagehand at the trunk also lifts
  out the old iron padlock with a big blank tag, blows the dust off, shows it and puts it back, then hangs the big
  padlock. The after state is unchanged, so ST09–ST11 stay, and RSA-3072 is set in code on the tag if it is big
  enough to read; otherwise the surtitle carries it.
- **Effect:** decisions 22, production log 23.

## 12. 2026-12-07 — ST08's RSA-3072 lock: a code prop on the trunk

- **What:** The agent reported that LTX couldn't fit both ST08 actions into one take: 16 takes on three prompts.
  Asked for both, it skipped the unhook, and the big padlock appeared on the chain by itself. The one take that did
  the dust-off turned the stagehand into a fourth Official. The human chose, from the agent's options, "Code prop on
  the trunk (Recommended)": keep the approved swap (min_swap_s544), and set the M1 old-iron-padlock cut-out on the
  trunk in code, with an oversized tag lettered RSA-3072. It appears as the stagehand's arm comes up out of the
  trunk and stays through ST11, behind anyone who passes in front. There is no dust-off motion.
- **Effect:** decisions 23, production log 23.

## 13. 2026-12-07 — The lyric on screen; the surtitles and the programme swap roles

- **What:** The human asked: "Let's also try some options for burned in subtitles. I'm thinking a playbill of sorts
  that is turned periodically". While the agent was trying three playbill variants for the lyric, the human added:
  "Hm let's flip the surtitles and playbill to match how they would actually be used in a theater context".
- **Effect:** the surtitles project the lyric, one line at a time, and the programme, held up in the front row,
  carries the evidence cards as its notes. This replaces decisions 11 (the human's M0 answer 9: the surtitles as the
  only on-screen text). Decisions 24, production log 24.

## 14. 2026-12-07 — The Stage Manager, the mix and the instrumental; the announcement's cards

- **What the human delivered** (in `~/Downloads`, copied into `audio/`, out of git; production log 28):
  - **The full mix**, `sitting-on-it-audio.wav` → `audio/mix/` (48 kHz stereo float, 429.77 s). It is the edit's
    sound from here on: it replaces the agent's 30 s silent pre-roll and the agent's trim (decisions 6, 7).
  - **Its three stems**, `sitting-on-it-audio/` → `audio/stems/human/`: `AI SLOP.aif` (the music), `Voiceover.aif`
    (the human as the Stage Manager) and `SFX.aif`. The mix is their sum.
  - **The take as the human processed it**, `sitting-on-it-deslopped.wav`, and **a new Suno take**,
    `sitting-on-it-instrumental.wav` and `sitting-on-it-instrumental-deslopped.wav` → `audio/song/`. The mix's music
    is the processed versions.
- **The new Suno take:** https://suno.com/s/75GAYIILPjtsJlkb, "The Rumor Mill", v6, an instrumental cover of the song
  (184.8 s), made by the human on 2026-12-07 and owned as "subscribed", like the first take. Its page is archived in
  `docs/suno_instrumental/`, records only (no audio fetched).
- **The sound effects,** two from Pixabay, free for use under the Pixabay Content License:
  - "Audience crowd party voices theatre CAA 190209" by TRP (Freesound), uploaded by freesound_community
    (https://pixabay.com/sound-effects/people-audience-crowd-party-voices-theatre-caa-190209-50395/), under the start
    of the announcement;
  - "Cheering Crowd" by Universfield (https://pixabay.com/sound-effects/people-cheering-crowd-242638/), the applause.
  Their pages are archived in `docs/sfx/`.
- **What the mix does,** as measured (production log 28):
  - the house's chatter and the Stage Manager's announcement, 0–25.55 s, read from the brief without "Please silence
    your phones";
  - the song from 25.751 s, cut at the halt (song 211 s), where the human speaks the Stage Manager's "So kindly
    migrate" in place of Suno's;
  - the applause, then the instrumental from 242.0 s to its end.
- **What the human asked** (verbatim): "Just fade out at the end of the end cards. Let's put the actual "at this
  performance" card (over the rest of the scene, not on a table) at my voiceover, and when I start talking about the
  safeguards, show the actual quote from the transcript (either render from it or use my attached screenshot,
  formatted as a card)." The screenshot shows the planning chat's messages 21 and 22 (the request for a Claude
  draft, and Claude's reply).
- **Effect:** decisions 28, production log 28.

## 15. 2026-12-07 — Explain the least-known terms in the programme

- **What:** The human asked: "Look into the lyrics as displayed as surtitles: list the acronyms viewers are least
  likely to know -- particularly ones that were invented for the lyrics to make them feel more opaque". The agent
  reported:
  - every acronym on the surtitles is in the archived sources;
  - three are shorthand the lyric made to fit the meter, two of them after the agent's own audit: "half-one
    twenty-seven", "thirty-one" and "EO";
  - the least-known real terms are BQP, P, P-256 CAs and PQC, NCSC and TLS 1.3, and the programme's notes explained
    none of them.
  The agent offered to add explanations for the top four. The human answered: "Yes add the explanations".
- **Effect:** decisions 29, production log 29.

## 16. 2026-12-07 — No black bars on the officials' quotes

- **What:** The human asked: "hm also remove the added censorship from the NSA, etc. quotes".
- **Effect:** the Act 2 chorus's two programme pages print their quotes in full. That reverses the brief's "the
  officials' sentences with everything blacked out except the hedges". Decisions 30, production log 30.

## 17. 2026-12-07 — The GitHub repository

- **What:** The human created https://github.com/Derivative-Work/not-immediate-and-widespread (private), gave the
  agent access, and asked: "push what you currently have up there".
- **Effect:**
  - the remote is `origin` (HTTPS, through the `gh` login), and `main` tracks `origin/main`;
  - the first push was the committed history through 182635a. Large files stay out of git as before, listed in
    `MANIFEST.sha256`.
  - The overture retakes in progress (`scripts/clips.py`'s A2V option, `config/clips.json`, `config/seeds.json`)
    were not yet committed; they go up with their logged step.

## 18. 2026-12-07 — The README and the sources list

- **What:** The human asked: "Also make the README and SOURCES documents in the same vein as the sibling projects so
  I can start reviewing".
- **Effect:** `README.md` and `docs/sources.md` (generated by `scripts/sources.py`), production log 31.

## 19. 2026-12-07 — No singing where the track has none

- **What:** The human asked: "in some of the generated scenes the cast is visibly singing while there is none in the
  track. It's particularly noticeable in the beginning. See about methods to make it so it isn't. I don't mind if you
  have to regenerate if necessary. (I'm still not concerned about exact mouth matching while there's sung audio.)"
- **Effect:** decisions 31, production log 33: ST02 retaken by prompt; A2V tried and not used.

## 20. 2026-12-07 — The three source questions answered

- **What:** Asked about the three open items in `docs/sources.md`, the human answered: "1. do the search 2. make it
  nine, and use the primary sources for it (yours and OpenAI's joint call, which IIRC carry the same text)
  3. recommendation works".
- **Effect:** decisions 32, production log 34. The errata slip's three backstory items are sourced; the slip says
  "nine companies", sourced to both labs' pages of the Dec 2 statement (the same text, checked); the credits page's
  last line is the agent's suggested wording.

## 21. 2026-12-07 — The audit prompt

- **What:** The human asked: "make me the audit prompt".
- **Effect:** `docs/audit_prompt.md` (production log 35), for the human to run in other labs' apps (M5).

## 22. 2026-12-07 — The M5 audits

- **What:** The human ran `docs/audit_prompt.md` in other labs' apps and saved the answers: "the ones I could get are
  in ~/Downloads/sitting-on-it-*-audit.md". Three came back: ChatGPT (OpenAI), Copilot (Microsoft) and Gemini
  (Google). By their own first lines, ChatGPT and Copilot had web access; Gemini had none but was given the r2
  draft's two parts (it cites `video_1.mp4` and `video_2.mp4`).
- **Effect:** copied unchanged to `log/audits/2026-12-07_m5_{chatgpt,copilot,gemini}.md` (`cmp` identical); triaged
  in `log/audits/2026-12-07_m5_triage.md`; fixes in decisions 33 and production log 36.

## 23. 2026-12-08 — The audits' open calls, and legibility

- **What:** The human answered the triage's three calls (decisions 33):
  - "1. Keep it as unconfirmed reporting"
  - "2. Write it in the lyrics as "Dramatically" (no abbreviation) so that the quote actually reflects the quote"
  - "3. Yes, name the audits, and put "the creator" (as in the sibling projects)"
  
  And: "Let's also see about ways to make the text more legible everywhere".
- **Effect:**
  - Decisions 34.
  - The errata's NSA line attributed to the FT and marked unconfirmed.
  - The surtitles set the quoted words as their sources have them.
  - "the creator" in the credits and the errata.
  - Legibility: production log 37 (in progress).

## 24. 2026-12-08 — DENIED on two lines

- **What:** Mid-way through the legibility pass, on seeing the DENIED placard at full size: "Make "DENIED" bigger by
  splitting it up into two lines "DEN / IED" so that it fills the square".
- **Effect:** decisions 35; `config/placards.json` gives the placard `lines` DEN / IED, and `scripts/placards.py`
  sets a word over several lines. The word is 1.86 times the one-line size (production log 38).

## 25. 2026-12-08 — 1440p, the programme's corner, three Shorts; the renders

- **What:** On the legibility pass and the suggested Shorts: "Yes, render the final at 1440p. The program occlusion is
  fine. Shorts 1, 2, and 3 work for me. Go ahead and do the renders and I'll pick up my part of the fact check and
  remaining gates in the morning (I'm expecting the remaining changes to be small, if any.)"
- **Effect:** decisions 36. M4 gate 6 (the programme covering the stage's corner) is closed. The final render is at
  1440p. The Shorts are "Immediate and widespread" (ST10–ST11), the Telephone (ST05) and "…so kindly migrate"
  (ST17–ST18), with the programme as a panel under the picture. The renders are release candidates until the human's
  fact check and the remaining gates.

## 26. 2026-12-08 — The Shorts framed closer

- **What:** While the release renders were being set up: "for the shorts it's probably best to just use the slightly
  zoomed in view so that the surtitles are more legible -- there's a bunch of dead space on the sides anyway".
- **Effect:** decisions 37: the Shorts' picture is framed as the edit's push-ins are, at 1.32 (the push's 1.38 cuts
  the performers' feet).

## 27. 2026-12-08 — The upload metadata

- **What:** While the release renders were finishing: "write the METADATA, referring to how it has been done for the
  other songs".
- **Effect:** decisions 38: `METADATA.md`, after Effective Immediately's, Distillation (Allegedly)'s and Ration Your
  RAM's, with three choices left to the human.

## 28. 2026-12-08 — The fact check: the pages Claude couldn't open

- **What:** The agent listed the source pages it couldn't open (bot checks, a blank page, a protected account, a 403;
  `docs/surtitle_sources.md`, "Pages that failed to open"). The human checked them:
  - "1 and 3: I'm not able to get to FT either, but these seem to be backed by a few secondhand sources" (the FT's
    Dec 3 report, note V2e; its June report on Anthropic engineers at the NSA, the errata slip).
  - "2: NYT reporting does not appear to have this line anymore. It also does not list errata itself or log any
    changes to the article. However, *several* secondhand sources carry this line, citing the NYT, implying that it
    was there at one point in the past." (note V2f)
  - "4: don't we have the primary source on this" (the nine firms, note V2b).
- **Asked** whether the NYT's article still reports that the NSA asked the labs to pause: "The pause claim is gone
  too". The human chose the wording that rests the note on the secondary reports, and the lyric line joining the
  errata slip's list.
- **Effect:** decisions 39. V2e and the slip's FT line are unchanged. V2f is rewritten, and the slip names a fourth
  line that outruns the sources.

## 29. 2026-12-08 — The fact check finished; patch the final, don't re-render it; the three metadata choices

- **What:** "The other sources check out as listed." Then: "Is there a reason that it seems the *entire* video has to
  be re-rendered, and not just portions of it at a time? I'd like to upload this sooner rather than later..."
- **Asked** the three choices `METADATA.md` had left open. The human chose:
  - **End cards:** "Say "linked in the description"" (both cards).
  - **The Shorts' header:** "Keep "Satire"".
  - **The music credit:** "music-deslop (M6f 10k)".
- **Effect:** decisions 40 (the choices) and 41 (rc2 by patching).

## 30. 2026-12-08 — The release gates answered; the news rechecked; Reuters on the pause; the NYT's Dec 7 report

- **What:** the human answered the agent's ten-item list of what still gated the release (M4 gate, M5, M6):
  1. **The cut** (M4): "Cut is otherwise good".
  2. **The Telephone's words** (might? → would → CAN → WILL!; an audit finding Claude rejected): "Telephone words
     are fine as-is".
  3. **The three smaller deviations** (the board's correction from the start, the lowered price tags, the blank P=BQP
     scroll): "These are fine".
  4. **The announcement's cards and the end:** "Highlight the actual refusal on the opening cards".
  5. **The frame check** (no real person's face, no logos): "These are fine".
  6. **The audit findings Claude didn't act on** (`log/audits/2026-12-07_m5_triage.md`, "Not taken up"), with
     ChatGPT's point on note B7: "Check for an updated contractor rule as of today". The agent reads this as the
     rest of the list standing, and B7 rewritten on release day.
  7. **The release-day news check:** "Yes, do the checks".
  8. **Making the repository public:** "Will do immediately before upload".
  9. **The thumbnail options:** "Yes, render them".
  10. **The links after upload:** "Will do at upload".
- **Asked** (the news check found Reuters' Dec 6 report, which the notes had missed: Google, OpenAI and Anthropic
  "have already paused AI-powered cryptography research at the request of the NSA", and "The New York Times reported
  on Thursday that the pauses at OpenAI and Anthropic were implemented at the behest of the NSA."): how should V2f
  and the errata slip change? The human chose "Add Reuters; drop the 4th erratum (Recommended)".
- **Asked** (the news check found The Block's Dec 8 report that the NYT reported on Dec 7, citing people familiar, a
  weakness in elliptic-curve cryptography; the brief's rule is that nothing on stage says an algorithm or curve is
  broken): where should it go? The human chose "Description only (Recommended)".
- **Effect:** decisions 42.

## 31. 2026-12-08 — The repository on the programme's cover; a series end card; the NYT's Dec 7 article

- **What:** "two more in addition to the open news and Federal Register checks: on the title card at the beginning,
  put the link to this repository; add one more end card (the "Derivative Work" and socials link, like in Ration
  Your RAM)".
- **Asked** where the link should go, taking the easel sign as the title card: on the easel all night, or a printed
  card held up first. The human chose "Printed title card first (Recommended)", then clarified: "no, not the easel
  sign: the cover of the program (roughly 27s in)".
- **The NYT's Dec 7 article** (https://www.nytimes.com/2026/12/07/us/politics/nsa-encryption-ai.html; bot-blocked
  for the agent): the human pasted its text "as of now" (Dec 8). Not saved in `docs/sources/` (the human's copy of a
  paywalled page, and nothing on screen rests on it). What the description's Dec 7 line rests on:
  - "Leading artificial intelligence models recently identified a weakness on a common encryption standard used
    widely on the internet, according to people with knowledge of the matter".
  - "The encryption standard, known as elliptic curve cryptography".
  - "It could not be determined how severe the newly discovered weakness in elliptic curve cryptography is".
  - "Asked for comment, Anthropic and OpenAI representatives did not address the discovery at issue and instead
    referred to a joint statement".
  - It restates the Dec 3 report's other half, that the NSA asked the labs "to ensure that any further work on the
    topic be tightly restricted to a small, dedicated team that coordinates closely with the spy agency", but not the
    pause. It also relays Reuters' Dec 6 report.
- **Effect:** decisions 44. The description's Dec 7 line stands as written (decisions 42).

## 32. 2026-12-08 — The documentation checked before the repository goes public

- **What:** "make sure the repo is self-consistent documentation-wise to prepare it for publishing".
- **Effect:** decisions 45.

## 33. 2026-12-08 — The cited pages' saved copies stay public, with a takedown address

- **Asked** (decisions 45–46): whether the 74 saved copies of the cited pages in `docs/sources/`, news reports
  included, should go public with the repository, or be removed from its history first.
- **What:** "Keep the articles to make it possible to properly perform a fact check. As observed, they have a history
  of changing without notice or correction history. I will handle takedown requests if and when they arrive -- put a
  note that publishers may email derivative-work@albertarmea.com or open an issue on GitHub."
- **Effect:** decisions 47.

## 34. 2026-12-08 — The main video uploaded

- **What:** the human uploaded the main video to YouTube: "video URL https://www.youtube.com/watch?v=cGos3A8bTH8".
- **Effect:** production log 44.

## 35. 2026-12-08 — More titles and thumbnails, clickbait-adjacent

- **What:** "Find me some more clickbait-adjacent title and thumbnail combinations".
- **Effect:** decisions 48, production log 45.

## 36. 2026-12-08 — Thumbnail E, more clickable on phones

- **What:** "Make me a version of E that's more clickable, especially on mobile".
- **Effect:** decisions 49, production log 46.

## 37. 2026-12-08 — The release

- **What:** "prepare the release in the same vein as the other songs".
- **Effect:** decisions 50, production log 47–48.
