# Upload metadata

YouTube metadata for the main video and the three vertical Shorts, ready to paste at upload. Written by the agent
after Effective Immediately's, Distillation (Allegedly)'s and Ration Your RAM's; the human uploads.

**Before uploading:**
- **The fact check is done** (human interventions 28–30). The M4 gate and the M5 checks are passed (human
  interventions 30, decisions 42).
- **Release candidates:** the main video and the "migrate" Short are rc2; the "widespread" and "telephone" Shorts
  are rc1. rc2 is rc1 with the changed stretches re-rendered and spliced in, losslessly, at rc1's keyframes:
  - **Main video:** the planning-chat card's highlight, the repository on the programme's cover, notes V2f and B7,
    the credits page and the errata slip, and a new last card, the series' (5 s longer: 4:44.3).
  - **"migrate" Short:** its first 250 frames (B7).
  - Decisions 39–44, production log 43. A later change to a note or a card can be patched the same way
    (`scripts/render_patch.py`). A change to the cut means a full render (`scripts/render_final.sh`; 4 h 36 min for
    the main video).
- **The news was rechecked on 2026-12-08** (M6, the brief's three items; decisions 42). The notes and the
  descriptions are as of **December 8, 2026**:
  - **The federal contractor rule:** not yet published (note B7, "checked Dec 8"), nor on the public inspection list
    posted Dec 8 at 8:45 ET (production log 43).
  - **A disclosure:** no lab or agency has named the findings. The NYT's Dec 7 report (elliptic-curve
    cryptography, citing people familiar) is in WHAT HAPPENED only, the human's call. The human's copy of Dec 8 still
    said so (human interventions 31); if uploading later, check again:
    https://www.nytimes.com/2026/12/07/us/politics/nsa-encryption-ai.html
  - **Bitcoin's January proposals:** drafts are due by the end of January 2027; nothing on screen depends on them.
  - **If uploading after Dec 8,** recheck the rule (due about Dec 19). If it's published, note B7 and the last line
    of WHAT HAPPENED change. Then B7's stretch of the main video is patched again (frames 6215–6600), and the
    "migrate" Short too: it opens on B7 for its first 8 s (`review/m6/short_migrate_rc2.jpg`).
- **Make the repository public.** Every description links to
  https://github.com/Derivative-Work/not-immediate-and-widespread, which is private until then.
- **Publish the release.** v1.0 is a draft on GitHub (`scripts/release.sh --create`, `docs/release_notes.md`;
  production log 47–48): the upload files, captions, the nine thumbnails, the audio and the generated takes. If a
  Short is patched (the B7 recheck), re-run `scripts/release.sh` and replace that Short and `SHA256SUMS` in the
  draft (`gh release upload v1.0 <file> --clobber`).
- **Intervention count.** Update the number in the main description (`grep -c '^## ' log/human_interventions.md`;
  33 when the video went up on 2026-12-08; the upload itself is 34).
- **Settled on 2026-12-08** (human interventions 29, decisions 40):
  - **End cards:** both now say the sources are "linked in the description" (the credits page and the errata
    slip). The description links the full list, [`docs/sources.md`](docs/sources.md); all 54 pages are too many
    for YouTube's 5,000 characters.
  - **The Shorts' header:** it keeps "Satire · its sources are in the programme below". YouTube's altered-content
    label and each description's first line say "AI-generated"; the series' other Shorts print it on screen.
  - **The description's credits:** they name the post-filter, music-deslop (M6f 10k), as Effective Immediately's
    and Distillation (Allegedly)'s do. The on-screen credits page says "Suno v6, the song and its instrumental".
    The README names the post-filter too.
- **After upload:** put the video's link in the README and in the Shorts' footer below (`<main video link>`), and
  set it as the repository's website on GitHub, as Ration Your RAM's is. Done in the README and the footer:
  https://youtu.be/cGos3A8bTH8 (uploaded by the human, 2026-12-08; human interventions 34, production log 44). The
  website is the human's: the agent's token may not change the repository's settings.

---

## Main video (16:9, 2560×1440, 30 fps)

**File:** `renders/final/not-immediate-and-widespread_1440p_rc2.mp4` (4:44.3, 1.6 GB; production log 43).
Captions: `subtitles/sitting-on-it.en.srt`. Thumbnail: one of nine, `renders/thumbnails/thumb_{A..H}.png` or `thumb_E2.png` (options below).

### Title

Recommended (30 characters, the video's own title):

```
(Not) Immediate and Widespread
```

With a hook (each true to the record):

| # | Title | Characters | Why it's true |
| --- | --- | --- | --- |
| 1 (recommended) | `(Not) Immediate and Widespread: the AI Cryptography Rumours, as a Patter Song` | 76 | The song's subject; "rumours" is the programme's own tier for the chain (A1a–A1e). |
| 2 | `AI Labs Found Weaknesses in Internet Cryptography. Which? They Won't Say. (A Patter Song)` | 89 | Joint statement, Dec 5: "researchers at Anthropic and OpenAI separately found weaknesses in some of the cryptography that protects the internet", and they "are not publishing our methods or exact discovery timelines". |
| 3 | `"A Significant Threat," but Not "Immediate and Widespread": an AI-Made Patter Song` | 82 | Both phrases are verbatim, both Dec 2: the NSA's release ("presents a significant threat") and the ONCD, NSA and CISA joint statement ("do not present an immediate and widespread threat"). |
| 4 | `The Much Hedging Amateur Operatic Society Presents: (Not) Immediate and Widespread` | 82 | The easel sign. |

Clickbait-adjacent (human interventions 35, decisions 48), each paired with its thumbnail below and true to the
record. Titles and thumbnails can be changed after upload, so these can follow the first one.

| # | Title | Characters | Pairs with | Why it's true |
| --- | --- | --- | --- | --- |
| 5 (suggested of these) | `AI Labs Found Weaknesses in Some Internet Cryptography. Methods Not Included.` | 77 | E2 or E | Joint statement, Dec 5: researchers at Anthropic and OpenAI "separately found weaknesses in some of the cryptography that protects the internet"; they "are not publishing our methods or exact discovery timelines". "Some" is the statement's. |
| 6 | `Claude Said "I Can't Do This One." So Gemini Wrote the Words.` | 61 | D | The planning chat, verbatim (the pre-show's card): Claude's reply after its draft was stopped. Gemini's v2 was written from the brief Claude offered there instead. |
| 7 | `Tonight's Librettist: Gemini. Claude Sat This One Out.` | 54 | H | The understudy slip: Claude stepped aside, citing a conflict of interest. Echoes the working name, Sitting On It. |
| 8 | `No "Immediate and Widespread Threat." But "Immediately Accelerate."` | 66 | F | Both Dec 2: the ONCD, NSA and CISA joint statement ("do not present an immediate and widespread threat") and the NSA's advice to national security system owners ("to immediately accelerate the transition to post-quantum cryptography (PQC)"). |
| 9 | `The NYT Reported the NSA Asked AI Labs to Pause. Then That Part Was Gone.` | 73 | G | Note V2f: the NYT's Dec 3 report that the NSA asked OpenAI and Anthropic to pause their cryptography research is no longer in its article, which records no correction. It says the NYT reported it, not that it happened: the request itself is REPORTED (UNCONFIRMED). If the NYT restores or corrects the article, retire this one. |

None says why the draft was stopped: the system gave no reason, and the titles stop there. None names a person.

Avoid any title that says or asks whether RSA, or any algorithm, is broken (the brief's "no guessing"): no lab or
agency has named the findings, and the FT reported (two people familiar) that they did not compromise RSA-2048.

### Description

```
AI-generated satire. Not investment advice.

In late November 2026, rumours spread that one or both of two AI labs were "sitting on Factoring in P", which would break RSA. On Dec 2 the NSA said AI companies had disclosed "recent discoveries that impact the security of some cryptographic systems currently in use." The same day, a joint ONCD, NSA and CISA statement said they "do not present an immediate and widespread threat." No lab or agency has named the findings.

So the Much Hedging Amateur Operatic Society, a village company that doesn't exist, stages it as a Gilbert & Sullivan-style patter song in a parish hall, on one camcorder: institutions that won't show their work, staged by a company that can't afford to hide theirs. The surtitles carry the words sung; the programme in the front row carries every source, date and evidence tier.

WHO HAS A STAKE
Anthropic is a party to this story: its researchers are among the discoverers, it co-signed the Dec 5 statement, and it published the lattice papers. Its staff and Claude also feature in the backstory, and the FT reported, unconfirmed, that about six Anthropic engineers are embedded at the NSA. Claude, Anthropic's model, researched the story, wrote the programme's notes and audited the song; Claude Code made the video. Claude stepped aside as lyricist, citing a conflict of interest. A later request for a Claude draft was stopped by an automated safety system, and no reason was given. So the words are Gemini's (Google), revised by the creator. Google is in the story too: Chrome's P-256 change, its own factoring papers, and Gemini reportedly helped guess the lattice paper's title. OpenAI is the other discovering lab. ChatGPT, Copilot and Gemini also audited the song; Microsoft and Google are among the nine companies in the Dec 2 call for faster migration. The creator worked at Microsoft from 2014 to 2017.

The creator voiced the Stage Manager, mixed the sound, picked the takes and ran the outside audits. All 33 interventions are logged, with every prompt:
https://github.com/Derivative-Work/not-immediate-and-widespread

CHAPTERS
0:00 The pre-show: a change to tonight's cast
0:32 Verse the First: Factoring in P
1:04 Act I Chorus: the Telephone Echo
1:34 Verse the Second: December second
2:03 Act II Chorus: the Exact Echo
2:32 Verse the Third: under fifty K
2:58 The Bridge: December fifth
3:33 Final Chorus: so kindly migrate
4:07 The programme: credits and errata

WHAT HAPPENED (as of Dec 8, 2026, with the programme's tiers)
• Nov 21–29, RUMOUR: the "Factoring in P" posts lost their hedges as they were reposted.
• Nov 30, PUBLISHED: Anthropic's lattice papers, "not practical for the parameter sets of ML-KEM and ML-DSA."
• Dec 2, OFFICIAL STATEMENT: the NSA, "to immediately accelerate the transition to post-quantum cryptography (PQC)".
• Dec 3: Chrome will distrust P-256 certificate-authority keys from March 15, 2027, naming no algorithm as broken (OFFICIAL STATEMENT). The FT: the findings did not compromise RSA-2048 (REPORTED).
• Dec 5, OFFICIAL STATEMENT: Anthropic and OpenAI, "The weaknesses are in the underlying mathematics and have always existed." They are "not publishing our methods or exact discovery timelines".
• Dec 6, REPORTED (UNCONFIRMED): Reuters (two people familiar): Google, OpenAI and Anthropic "have already paused AI-powered cryptography research at the request of the NSA". The NYT's Dec 3 report of the request is no longer in its article.
• Dec 7, after the recording, REPORTED (UNCONFIRMED): the NYT (people familiar) reports a weakness in elliptic-curve cryptography, severity undetermined. No lab or agency has named it.
• Pending: the federal contractor rule EO 14412 orders, due about Dec 19; unpublished on Dec 8.

SOURCES
Anthropic and OpenAI, Dec 5: https://www.anthropic.com/news/joint-statement-cryptography
NSA, Dec 2: https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/
ONCD, NSA and CISA, Dec 2: https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities
Chrome, Dec 3: https://groups.google.com/a/ccadb.org/g/public/c/E4M_IG6VT_o
Every note, its tier and all 54 sources: https://github.com/Derivative-Work/not-immediate-and-widespread/blob/main/docs/sources.md

CREDITS
Words: Gemini (Google), revised by the creator
Research, notes and audits: Claude (Anthropic); further audits: ChatGPT (OpenAI), Copilot (Microsoft), Gemini (Google)
Music: Suno v6, post-filtered with music-deslop (M6f 10k) · Stage Manager and mix: the creator
Pictures: FLUX.2 [dev] (Black Forest Labs) and LTX-2.3 (Lightricks)
Edit: Claude Code with Opus 5.5 (Remotion)
Sound effects (Pixabay): TRP (Freesound) and Universfield

Video and assets: CC BY-NC-SA 4.0 · Code: MIT
Satire. The company is fictional; no company, agency or venue endorses this video.

#AIgenerated #musicvideo #satire
```

The description is under YouTube's 5,000 characters (4,981 characters, checked by length). If an edit
pushes it over, shorten WHAT HAPPENED first; every line of it is a programme note, in `docs/sources.md`.

### Tags

Paste as one comma-separated line:

```
Not Immediate and Widespread, Factoring in P, post-quantum cryptography, PQC, RSA, cryptography, encryption, NSA, AI labs, Anthropic, OpenAI, patter song, Gilbert and Sullivan, comic opera, amateur operatic society, surtitles, AI music video, AI generated, AI satire, Suno, Gemini, Claude, Claude Code, FLUX.2, LTX-2.3, Remotion, Derivative Work
```

### Settings

| Setting | Value |
|---|---|
| Category | Music |
| Audience | Not made for kids |
| Altered or synthetic content | **Yes.** The singing voices are AI-generated (Suno), and the hall, cast and stage are generated (FLUX.2 [dev], LTX-2.3). The Stage Manager's voice is the creator's. The pre-show names Gemini and Claude as librettists in its first 15 s, and the credits page names every model; nothing on screen says "AI-generated" (the human's call, decisions 40). |
| Language / caption language | English / English |
| Captions | Upload `subtitles/sitting-on-it.en.srt` as English subtitles (55 cues: the announcement and the lyric as sung). The surtitles burned in on the bedsheet carry the same lyric. |
| License | Standard YouTube License. YouTube's only Creative Commons option is CC BY, which would drop the NC-SA terms; the description states the licence instead. |
| Thumbnail | Pick one of the nine below (PNG, 1280×720, each under YouTube's 2 MB). |
| Chapters | From the description (first at 0:00, each 10 s or longer; the shortest is Verse the Third, 26 s). |
| End screen | Over the series card, the last 5 s (from 4:39.3), YouTube's shortest. The card sits above the middle of the frame; put Subscribe and one video on the table below it, and check in Studio's preview that neither covers the card's links. The errata slip before it stays clear. The last 2 s fade to black. |
| Comments | Open. |
| Visibility | Unlisted for a check pass, then public. |

### Thumbnail options

Rendered 2026-12-08 (human interventions 30, decisions 43): `renders/thumbnails/thumb_A.png`, `thumb_B.png` and
`thumb_C.png`, side by side in `review/m6/thumbnails.jpg`. Each is a frame of the edit, frozen and framed, with one
printed card in the company's type, all made in code (`config/thumbnails.json`, `remotion/src/thumbs/`). None has a
logo, a real person, or a word saying anything is broken. Re-render one with
`npx remotion still remotion/src/thumbs/index.ts Thumb-<id> renders/thumbnails/thumb_<id>.png --frame=0`.
D–H, the clickbait-adjacent five, were added the same day (human interventions 35, decisions 48), side by side in
`review/m6/thumbnails_2.jpg`; each pairs with a title above (5–9). E2 is E remade for phones (human interventions
36, decisions 49), with two cards and a slight grade; `review/m6/thumbnail_E2.jpg` compares the two at full size and
at 360 and 168 px wide.

| Option | Picture | Text | Notes |
| --- | --- | --- | --- |
| **A (suggested)** | The Act II chorus (frame 3880), framed as the Shorts are: the officials in a row under the bedsheet reading They "do not present an immediate and widespread threat"! | (NOT) IMMEDIATE / AND WIDESPREAD | The title and the quote in one frame; pairs with title 1 or 3. |
| B | The Act I chorus (frame 2368), closer, below the bedsheet's words (which say "It can break RSA!"): the slip reading "might?" small, the banner reading "WILL!" | HOW A RUMOUR / LOSES ITS HEDGES | The Telephone joke; every page under it is tagged RUMOUR. |
| C | The final chorus (frame 6960): the programme in the front row, close, its note "do not present an immediate and widespread threat" / No finding named. / OFFICIAL STATEMENT, and the company, arms up | NO NAME. | The final chorus's last words; pairs with title 2. |
| D | The planning chat (frame 593, −6 s), the whole card: USER's request, then CLAUDE's reply, highlighted: "I can't do this one. My draft got stopped partway, so I won't take another run at the lyrics." | NO REASON / GIVEN. | Title 6. The pre-show's own words ("No reason was given."). The card sits over the end of Claude's offer, not the highlight. |
| E | The Act I chorus (frame 2003), closer: the soloist, the "might?" slip and the empty box labelled NOT INCLUDED, the bedsheet's words out of frame | METHODS / NOT INCLUDED. | Title 5. The box is the brief's quantum computer; the card is the joint statement's "not publishing our methods". |
| **E2 (suggested of these, for phones)** | The same chorus a moment later (frame 2220), closer: the soloist, arms out, mid-note; the company's arms up; the empty box, its flaps open. The hanging slips are under the top card. Brightened a little (brightness and contrast 1.08, saturation 1.2). | THE METHODS: (across the top, the largest type), and on the box's face NOT / INCLUDED in the production's red | Title 5, or title 2, which doesn't repeat the cards. Three words, readable at 168 px wide; nothing in the bottom-right corner, where YouTube shows the video's length. The red label covers the box's own, which says the same. |
| F | The final chorus (frame 6623), the Shorts' framing: the company, arms out, under the bedsheet reading "The NSA says act right now, on some math that we still must use!" | NOT IMMEDIATE. / BUT HURRY. | Title 8. The two Dec 2 statements in four words. "Not immediate" shortens the joint statement's "not … immediate and widespread", as the video's title does; the card has no quotation marks. |
| G | Verse the Second (frame 3398), the Shorts' framing: the bedsheet reading "The NYT heard NSA said pause the work and sit and wait!", the NYT placard, the officials | REPORTED, / THEN GONE. | Title 9, and only while note V2f holds. |
| H | The understudy slip (frame 233, −18 s): AT THIS PERFORMANCE, whole and legible | CLAUDE SAT / THIS ONE OUT. | Title 7. |

---

## Vertical Shorts (9:16, 1080×1920, 30 fps)

Three Shorts, each a stretch of the edit cut on its shot boundaries (`config/shorts.json`, `remotion/src/Shorts.tsx`;
decisions 36, 37). Upload them after the main video, so their footer can link to it; "widespread" first, as it carries
the title's line.

**What they have in common:**
- The programme cover's lines (the society, the title) above the picture, with the stretch's section and "Satire ·
  its sources are in the programme below". The picture is framed closer than in the main video (the bedsheet to the
  stage floor, so the surtitles are 1.32 times as large; human interventions 26), 950 px wide. Under it, the
  programme, as wide, turns its pages on the same cues, so every quote keeps its source, date and tier on screen. All
  inside the platforms' safe zone (y 140–1400, clear of the right-hand buttons). The music starts on the first
  frame, with fades of 0.15 s and 0.6 s.
- None of them carries a line the errata slip corrects (decisions 36).
- Each has its own SRT, timed from its first frame (`scripts/shorts_srt.py`). No Short thumbnails; the app picks a
  frame.
- Settings as the main video: Music; not made for kids; altered or synthetic content: yes; English captions from the
  Short's SRT; Standard YouTube License. No chapters or end screen. Related video: the main video.

**Shared tags** (paste for every Short):

```
Not Immediate and Widespread, Factoring in P, post-quantum cryptography, NSA, cryptography, AI labs, patter song, comic opera, AI music, AI generated, AI satire, Suno, Gemini, Claude, shorts
```

**Shared footer** (end of every description):

```
Full video, with who has a stake and every source: https://youtu.be/cGos3A8bTH8
Production log, with every prompt and every human intervention: https://github.com/Derivative-Work/not-immediate-and-widespread
Words: Gemini (Google), revised by the creator · Music: Suno · Research, notes and video: Claude and Claude Code (Anthropic, a party to this story)
Video and assets CC BY-NC-SA 4.0. Satire; the company is fictional and not affiliated with any company or agency named. Not investment advice.

#AIgenerated #satire #Shorts
```

### 1. "widespread" (Verse the Second's close and the Act II Chorus)

Frames 3474–4500 of the edit (1:55.8–2:30.0), **34.2 s**. File
`renders/final/not-immediate-and-widespread_short_widespread_rc1.mp4`, captions
`subtitles/sitting-on-it_short_widespread.en.srt` (8 cues). The orchestra stops dead and the Herald delivers the UK
line flat ("That discovery is new, and that discovery is valid!"), then the officials sing the non-answers,
deadpan, while the programme turns from the NCSC's CTO (REPORTED) to the NSA's release and the joint statement
(OFFICIAL STATEMENT). Into the blackout.

**Title** (pick one):
```
They "do not present an immediate and widespread threat" #Shorts
```
- `"That discovery is new, and that discovery is valid." Which discovery? #Shorts`
- `Oh, what a lovely, logical, opaque new bit of news #Shorts`

**Description** (then the footer):
```
AI-generated satire. On Dec 2, 2026, the NSA said "Frontier SI companies have engaged with the U.S. government to responsibly disclose recent discoveries that impact the security of some cryptographic systems currently in use." The same day, a joint ONCD, NSA and CISA statement said "recent SI advances do not present an immediate and widespread threat to that cryptography." It named no algorithm, key size or protocol. The next day the UK NCSC's CTO told journalists "that discovery is new, and that discovery is valid" (as reported by The Record and the FT). The close of Verse 2 and the Act II chorus of (Not) Immediate and Widespread, a patter song.
```

### 2. "telephone" (Act I Chorus: the Telephone Echo)

Frames 1944–2803 of the edit (1:04.8–1:33.4), **28.6 s**. File
`renders/final/not-immediate-and-widespread_short_telephone_rc1.mp4`, captions
`subtitles/sitting-on-it_short_telephone.en.srt` (6 cues). The rumour passed down the line, the hedge falling off at
each step on a slip, a sheet, a poster and a banner: might? → would → CAN → WILL! Every programme page in it is tagged
RUMOUR. Into the blackout.

**Title** (pick one):
```
"A game of Telephone": how the AI factoring rumour lost its hedges #Shorts
```
- `How "might?" became "WILL!" #Shorts`
- `"A whisper turns to certain doom before a real disclosure!" #Shorts`

**Description** (then the footer):
```
AI-generated satire; every note in it is tagged RUMOUR. From Nov 21, 2026, posts on X and comments on Scott Aaronson's blog passed on rumours that an AI lab had "Factoring in P", a fast way to factor large numbers that would break RSA, and the hedges fell off as they were reposted. On Nov 24 Aaronson wrote that "it's possible that the exact nature of those bombshells has gotten distorted via a game of Telephone" (he has since struck the comment through). The FT later reported, citing two people familiar with the disclosures, that the labs' findings did not compromise RSA-2048. The Act I chorus of (Not) Immediate and Widespread, a patter song.
```

### 3. "migrate" (Final Chorus and Envoi)

Frames 6394–7370 of the edit (3:33.1–4:05.7), **32.5 s**. File
`renders/final/not-immediate-and-widespread_short_migrate_rc2.mp4`, captions
`subtitles/sitting-on-it_short_migrate.en.srt` (5 cues). The full company, accelerating; the halt; the Stage Manager
(the creator's voice) in the work light: "…so kindly migrate"; the curtain jams halfway; the hall fades as the
applause dies.

**Title** (pick one):
```
…so kindly migrate. #Shorts
```
- `The NSA says migrate now. Which math? No name. #Shorts`
- `"Immediately accelerate the transition," but not "immediate and widespread" #Shorts`

**Description** (then the footer):
```
AI-generated satire. On Dec 2, 2026, the NSA told national security system owners, operators and vendors "to immediately accelerate the transition to post-quantum cryptography (PQC)." The same day, a joint ONCD, NSA and CISA statement said the advances "do not present an immediate and widespread threat," and named no algorithm, key size or protocol. The UK's 2031 target and the US deadlines (EO 14412: 2030 and 2031) are unchanged. The final chorus of (Not) Immediate and Widespread, a patter song.
```
