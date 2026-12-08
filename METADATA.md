# Upload metadata

YouTube metadata for the main video and the three vertical Shorts, ready to paste at upload. Written by the agent
after Effective Immediately's, Distillation (Allegedly)'s and Ration Your RAM's; the human uploads.

**Before uploading:**
- **The fact check and the remaining gates** (M5, M4) are the human's. The files below are release candidate 1
  (`rc1`); any change to a note, a card or the cut means a re-render (`scripts/render_final.sh rc2`, about 5 h 15 min
  for all four), and the file names below take the new tag.
  - **Already changed since rc1** (decisions 39): note V2f (the NYT's report) and the errata slip's fourth line. Both
    are in the main video only, so it needs an rc2. The Shorts are unaffected: the widespread Short's programme is
    already on the next note at its first frame.
- **Re-check the news** on release day (M6, the brief's three items): any disclosure of the findings; the federal
  contractor rule, due about Dec 19 (note B7: "Not yet published", checked Dec 7); Bitcoin Core's January proposals.
  The notes and the descriptions are as of **December 7, 2026**. If the rule is published, note B7 and the last line
  of WHAT HAPPENED change, and both the main video and the "migrate" Short are re-rendered: that Short opens on B7
  (its first 8 s; `review/m6/short_migrate_rc1.jpg`).
- **Make the repository public.** Every description links to
  https://github.com/Derivative-Work/not-immediate-and-widespread, which is private until then.
- **Intervention count.** Update the number in the main description (`grep -c '^## ' log/human_interventions.md`;
  27 on 2026-12-08). The fact check and the gates will add more.
- **"Listed in the description."** Two lines on the end cards promise it: the credits page ("the full list is in the
  description") and the errata slip (Claude's research "used only public sources, listed in the description"). The
  full list is 53 pages, too long for YouTube's 5,000 characters, so the description gives the four primary
  statements and links [`docs/sources.md`](docs/sources.md), which lists every one. If that isn't close enough, pin a comment with the
  rest, or change both cards to "linked in the description" (an end-card change: a re-render). The human's call.
- **No "AI-generated" on screen.** The series' Shorts print "AI-generated satire" above the picture; these print
  "Satire · its sources are in the programme below" (decisions 36). The main video names Gemini and Claude in its
  first 15 s and every model on its credits page, but never says "AI-generated". YouTube's altered-content label
  and each description's first line cover it. If there is an rc2, the agent suggests "AI-generated satire · its
  sources are in the programme below" for the Shorts' header. The human's call.
- **The music credit.** The siblings named the post-filter (music-deslop, M6f 10k). The mix uses the human's processed
  takes (`sitting-on-it-deslopped.wav`, human interventions 14), so the credits below say "processed by the
  creator". Name the tool and setting there if they should be credited.
- **After upload:** put the video's link in the README and in the Shorts' footer below (`<main video link>`).

---

## Main video (16:9, 2560×1440, 30 fps)

**File:** `renders/final/not-immediate-and-widespread_1440p_rc1.mp4` (4:39.3, 1.6 GB; production log 41).
Captions: `subtitles/sitting-on-it.en.srt`. Thumbnail: not made yet (options below).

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

Avoid any title that says or asks whether RSA, or any algorithm, is broken (the brief's "no guessing"): no lab or
agency has named the findings, and the FT reported (two people familiar) that they did not compromise RSA-2048.

### Description

```
AI-generated satire. Not investment advice.

In late November 2026, rumours spread that one or both of two AI labs were "sitting on Factoring in P", which would break RSA. On Dec 2 the NSA said "Frontier SI companies have engaged with the U.S. government to responsibly disclose recent discoveries that impact the security of some cryptographic systems currently in use." The same day, a joint ONCD, NSA and CISA statement said they "do not present an immediate and widespread threat." No lab or agency has named the findings.

So the Much Hedging Amateur Operatic Society, a village company that doesn't exist, stages it as a Gilbert & Sullivan-style patter song in a parish hall, on one camcorder: institutions that won't show their work, staged by a company that can't afford to hide theirs. The surtitles carry the words sung; the programme in the front row carries every source, date and evidence tier.

WHO HAS A STAKE
Anthropic is a party to this story: its researchers are among the discoverers, it co-signed the Dec 5 statement, and it published the lattice papers. Its staff and Claude also feature in the backstory, and the FT reported, unconfirmed, that about six Anthropic engineers are embedded at the NSA. Claude, Anthropic's model, researched the story, wrote the programme's notes and audited the song; Claude Code made the video. Claude stepped aside as lyricist, citing a conflict of interest. A later request for a Claude draft was stopped by an automated safety system, and no reason was given. So the words are Gemini's (Google), revised by the creator. Google is in the story too: Chrome's P-256 change, its own factoring papers, and Gemini reportedly helped guess the lattice paper's title. OpenAI is the other discovering lab. ChatGPT, Copilot and Gemini also audited the song; Microsoft and Google are among the nine companies in the Dec 2 call for faster migration. The creator worked at Microsoft from 2014 to 2017.

The creator voiced the Stage Manager, mixed the sound, picked the takes and ran the outside audits. All 27 interventions are logged, with every prompt and step:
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

WHAT HAPPENED (as of Dec 7, 2026, with the programme's tiers)
• Nov 21–29, RUMOUR: the "Factoring in P" posts lost their hedges as they were reposted.
• Nov 30, PUBLISHED: Anthropic's lattice papers, "not practical for the parameter sets of ML-KEM and ML-DSA."
• Dec 2, OFFICIAL STATEMENT: the NSA, "to immediately accelerate the transition to post-quantum cryptography (PQC)". Nine companies called for faster migration.
• Dec 3: Chrome will distrust P-256 certificate-authority keys from March 15, 2027, naming no algorithm as broken (OFFICIAL STATEMENT). The FT: the findings did not compromise RSA-2048 (REPORTED). Reports citing the NYT: the NSA asked both labs to pause their cryptography research; the NYT's article no longer says so (REPORTED, UNCONFIRMED).
• Dec 5, OFFICIAL STATEMENT: Anthropic and OpenAI, "The weaknesses are in the underlying mathematics and have always existed." They are "not publishing our methods or exact discovery timelines".
• Pending: the federal contractor rule EO 14412 orders, due about Dec 19.

SOURCES
Anthropic and OpenAI, Dec 5: https://www.anthropic.com/news/joint-statement-cryptography
NSA, Dec 2: https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/
ONCD, NSA and CISA, Dec 2: https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities
Chrome, Dec 3: https://groups.google.com/a/ccadb.org/g/public/c/E4M_IG6VT_o
Every note, its tier and all 53 sources: https://github.com/Derivative-Work/not-immediate-and-widespread/blob/main/docs/sources.md

CREDITS
Words: Gemini (Google), revised by the creator
Research, notes and audits: Claude (Anthropic); further audits: ChatGPT (OpenAI), Copilot (Microsoft), Gemini (Google)
Music: Suno v6, processed by the creator · Stage Manager and mix: the creator
Pictures: FLUX.2 [dev] (Black Forest Labs) and LTX-2.3 (Lightricks) in ComfyUI
Edit: Claude Code with Opus 5.5 (Remotion)
Sound effects (Pixabay): TRP (Freesound) and Universfield
Type: Old Standard TT and Noto Sans Symbols 2 (SIL OFL)

Video and assets: CC BY-NC-SA 4.0 · Code: MIT
Satire. The company is fictional; no company, agency or venue endorses this video.

#AIgenerated #musicvideo #satire
```

The description is under YouTube's 5,000 characters (4,839 characters, checked by length). If an edit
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
| Altered or synthetic content | **Yes.** The singing voices are AI-generated (Suno), and the hall, cast and stage are generated (FLUX.2 [dev], LTX-2.3). The Stage Manager's voice is the creator's. The pre-show names Gemini and Claude as librettists in its first 15 s, and the credits page names every model; nothing on screen says "AI-generated" (above). |
| Language / caption language | English / English |
| Captions | Upload `subtitles/sitting-on-it.en.srt` as English subtitles (55 cues: the announcement and the lyric as sung). The surtitles burned in on the bedsheet carry the same lyric. |
| License | Standard YouTube License. YouTube's only Creative Commons option is CC BY, which would drop the NC-SA terms; the description states the licence instead. |
| Thumbnail | Not made yet; options below. |
| Chapters | From the description (first at 0:00, each 10 s or longer; the shortest is the pre-show, 32 s). |
| End screen | Over the errata slip's last 15 s, from 4:24 to the end. The slip fills the middle of the frame (about 20–74% of its width): put Subscribe in the strip of table on the left and one video on the blank page at the right, and check in Studio's preview that neither covers the slip's text. The last 2 s fade to black. |
| Comments | Open. |
| Visibility | Unlisted for a check pass, then public. |

### Thumbnail options

None rendered yet. Each would be made in code like the rest (a `Thumbnail` composition, 1280×720, from frames of the
edit), with no logo, no real person and no word saying anything is broken. The agent can render them on request; no
GPU needed.

| Option | Picture | Text | Notes |
| --- | --- | --- | --- |
| **A (suggested)** | The Act II chorus: the officials in a row, the bedsheet reading They "do not present an immediate and widespread threat"! | (NOT) IMMEDIATE / AND WIDESPREAD | The title and the quote in one frame; pairs with title 1 or 3. |
| B | The Act I chorus: the slip reading "might?" small at the left, the banner reading "WILL!" at the right | HOW A RUMOUR LOSES ITS HEDGES | The Telephone joke; every page under it is tagged RUMOUR. |
| C | The programme in the front row, close, its OFFICIAL STATEMENT tag | NO NAME. | The final chorus's last words; pairs with title 2. |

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
Full video, with who has a stake and every source: <main video link>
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
`renders/final/not-immediate-and-widespread_short_migrate_rc1.mp4`, captions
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
