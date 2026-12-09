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

## 5. 2026-12-07 — Title: "(Not) Immediate and Widespread" (human, M0 gate)

- The video's title. "Sitting On It" stays the working name of the brief and this repository; Suno's record keeps
  "The Rumor Mill". The easel sign (ST01) and the program carry the new title.

## 6. 2026-12-07 — The human voices the Stage Manager (human, M0 gate)

- Both bookends: the pre-show announcement before the overture (ST01) and the spoken "so kindly migrate" (ST17), with
  the Stage Manager on stage for it as the brief has it. Until the recordings arrive, the cut uses a timed placeholder
  for the announcement and Suno's spoken line for the outro. Each recording is logged as a human intervention.

## 7. 2026-12-07 — The ending: the agent's trim for now (human, M0 gate)

- The song fades out over the coda and is silent by 219.90 s, before the take restarts the spoken line at 219.95 s
  (AI changes 1); the picture fades with it (ST18). The fade's start is set at M4 on the coda's last chord. The human
  replaces this with their own trim once their bookends are in.

## 8. 2026-12-07 — ST14a: a blackout from the Exchange to the Laboratory (human, M0 gate)

- Inserted after ST14 (151.22–152.73 s), so every flat change is a blackout: ST06, ST12 and ST14a.

## 9. 2026-12-07 — Snap blackouts on the music (human, M0 gate)

- Each blackout snaps to black as the last word of a section ends and back up as the next section's first word
  starts (1.2, 2.8 and 1.5 s), the orchestra playing through. The stagehands' torchlit flat swap is a glimpse.

## 10. 2026-12-07 — The Much Hedging Amateur Operatic Society; "usually played by Claude" (human, M0 gate)

- The company's name, checked by web search (production log 7). The announcement keeps "usually": every song in the
  series to date had words by Claude (the human).

## 11. 2026-12-07 — On-screen text: the surtitles, no lyric captions (human, M0 gate)

- The only captions are the surtitles; the lyrics go in an SRT for the upload. The in-world words the brief stages
  (the easel sign, placards, the chalkboard, price tags, labels, the scroll, the program insert) are part of the set
  and are made in code.
- The licences stand as in decisions 2 (human).

## 12. 2026-12-07 — M1 adds cast references; the frame is 16:9 with a 4:3 crop kept open (agent)

- The brief's M1 is the hall plate, the four flats and the props. M1 also makes one costume reference per cast group
  (the Herald, the Rumour Chorus, the Officials, the Spokespeople, the Messengers, the stagehands, the Stage Manager),
  so the four M2 composites dress the same people the same way across blackouts. Faces are invented and small in the
  wide frame; the frame check (M5) still compares them with the story's cast.
- The plate is 2560×1440 (16:9), so the digital push-ins (brief) have about twice the 1080p picture to crop from. The
  stage and the bedsheet are prompted into the centre, so a 4:3 crop (a period camcorder's frame) stays possible at M4.
- The Stage Manager's look isn't specified; the human voices the part (decisions 6), so the figure is picked at the
  M1 gate to suit.

## 13. 2026-12-07 — The plate is locked in code; M2 starts on provisional picks (agent)

- The brief's M2 is "plate + flat + cast, the plate locked so the frame never moves". FLUX.2 redraws the whole frame
  even with the plate as a reference, so the hall would drift between composites. Each composite is aligned to the
  picked plate (SIFT matches on the walls and the arch, a RANSAC homography; `scripts/lock_plate.py`) and only the
  stage, the proscenium opening and the apron (`config/plate.json`), is taken from it. The walls, the bedsheet, the
  easel, the two lamps and the three heads in front of the stage are the plate's own pixels in every composite, so the
  surtitles (M4) keystone onto the same bedsheet in every shot. M3's clips get the same mask, frame by frame.
- M2 starts before the M1 gate on the agent's provisional picks, since the human called this "the highest priority
  project" (human interventions 5). A pick the human changes at the gate is remade with the composites that use it.

## 14. 2026-12-07 — Props on cue are cut-outs over the composites (agent)

- As the brief's production column has it ("Planet and box props over ST03", "Banner prop, 4 sizes", "Padlock and
  trunk props", "price tags", "Scroll prop"), the props that appear, grow or swap on a cue (the planet on its line,
  the NOT INCLUDED box, the padlock swap and the RSA-3072 lock, the Telephone note's four sizes, the price tags, the
  scroll, the placards) are cut out of their M1 stills and placed over the locked composites at M4, where their words
  are set in code and their timing follows the map. The composites carry the flats and the cast only; anything FLUX
  hangs outside the stage is removed by the lock anyway.

## 15. 2026-12-07 — M3: loops that start and end on the composite (agent)

- One locked camera can't cut, so a section's motion is a chain of LTX-2.3 clips that each start on the section's
  locked composite and are guided back to it at the end (the last frame at strength 0.6; production log 17). Clips of
  one composite then join without a jump, in any order, and the hall stays still enough for the plate lock. Variety
  comes from several prompts and seeds per composite; the brief's specific business (the Telephone note, the padlock
  swap, the messengers, the doors in unison, the scroll, the work light) gets its own clips or cut-outs (decisions 14).
- Free image-to-video (no last frame) moves more, but the scene and the camera drift away from the composite: kept for
  one-way business at the end of a shot, if any.

## 16. 2026-12-07 — The M1 and M2 gate (human; the open options chosen by the agent)

- **Picks:** as provisional (`config/picks.json`), including the Stage Manager s541 (a young man in blacks, headset
  and clipboard), whom the human voices.
- **The Mill:** the sails turn in code (a cut-out of the sails over the locked composite, faster through Act 1); no
  stagehand at the crank.
- **The Ministry:** three Officials, where the brief has 4–6. The retakes that showed five hid the padlocked door or
  lost the Herald, and the door and the Herald carry the section.
- **The frame:** 16:9 as generated (the plate's 2560×1440 leaves room for the push-ins).
- **The surtitles:** the cards as drafted, which already carry the proposed fixes (4.1–4.9): eight firms in the Dec 3
  reports, nine on the statement now (V2b); Curran's "about ten days" after the viral comment (V1a2); no "under
  review" for the UK (F2); the agencies credited for "immediate and widespread" (V2a, A2b, F3); the NSA's whole
  sentence (V2a); the Guardian's wording with its times, after Anthropic's post (V1g, for "the press still merged the
  two"); both titles of the lead paper (V1d); for the Nov 25 post that wasn't found, Musk's sourced Nov 29 reply on the
  same rumour (A1e). Options the agent chose where the gate gave two:
  - **4.6:** the Guardian's wording labelled with its times, not an empty card: the line stays answered on the sheet.
  - **4.8:** the replacement in the draft (a sourced post on the same rumour), with no new source to archive.
  - **4.10, the slip's embedded-engineers line:** kept, with its context and date (the FT via Tom's Hardware, June
    2026, unconfirmed: about NSA use of Anthropic's Mythos model for offensive cyber operations, not cryptography).
    Anthropic is a party to this story (CLAUDE.md), so the agent doesn't drop a report about it; the human's audit
    can.
  - **The slip and the audit prompt** take the same fixes when they are written (M4, M5): "one of the nine companies
    (eight in the Dec 3 reports)"; Meta in the audit prompt's stake list; no "under review".
- **The brief** stays at rev 22; this entry and `docs/surtitle_sources.md` record where the video departs from it. The
  human rechecks the flagged facts with the audit (M5) and may repaint the surtitles.

## 17. 2026-12-07 — M3: the hall held, looser loops (agent; revises decisions 15)

- Every clip holds everything outside the stage to the composite, frame by frame (a noise mask; production log 18).
  LTX otherwise invents passers-by, exits through the hall and wipes in front of the lens, which the plate's hall
  would cut in half; no prompt stopped it.
- With the hall held the motion is calmer, so loops are 241 frames (8 s) and are guided back to the composite at
  0.45, not 0.6 (decisions 15). Short fillers are 161 or 97 frames. Business with an entrance (the Officials, the
  Messengers, the Stage Manager) enters from the wings inside the arch.
- The Stage Manager's walk-on is one free clip with the hall held, from the halt through the final chord (ST17–ST18).
- The Mill's sails: two ST04 clips and two ST05 clips ask LTX to turn them. If they turn convincingly the code
  version (decisions 16) isn't needed; if not, it is.

## 18. 2026-12-07 — The company is revealed by the traveller, not cut to (agent; for the M3 gate)

- The company composite (ST17) has its own flat and about twenty people on stage; the Laboratory (ST16) has three.
  The bridge's last word ends where the final chorus's first begins (187.355 s), so there is no room for a blackout,
  and a straight cut on a locked camera makes the company appear in one frame (draft r1, production log 20).
- So the stagehands haul the traveller shut on the bridge's last bars (ST16, four tugs on the beat over its last
  2.0 s) and it opens in four tugs on the final chorus's first beats (ST17, over 2.2 s) on the full company. The
  change is behind it, in the hall's own terms, and the music never stops. The brief's ST17 reuses the Laboratory's
  composite; M2's company composite came with its own flat, which this hides.
- The traveller now reaches down over the floor and plays under the hall, so the audience's heads stay in front and
  no feet or scroll show under its hem.
- **Alternatives for the gate:** an LTX entrance (the company filing on from the wings, chained from the
  Laboratory), or a fourth blackout, which would cut into the final chorus.

## 19. 2026-12-07 — ST09: one Messenger per clip; the placards' words painted in code (agent, after the human's retake request)

- **One at a time.** The brief's ST09 has two Messengers crossing with plain-text placards. LTX won't put exactly two
  on stage (AI changes 5), so they cross one after the other, each a clip chained on the Ministry composite: FT on
  Verse 2|4, under the FT card, then NYT on Verse 2|5, under the NYT card. Each placard is up while its source is.
- **The words are painted on LTX's own boards** (`scripts/placards.py`), not cut-outs (which decisions 14 planned for
  the placards): the Messenger's arm, the stick, the swing and the light are LTX's, and only the word is added,
  tracked onto the board.
- **Plain text, no trade dress:** "FT" and "NYT" in the company's own type (Old Standard TT Bold, the easel sign's
  and the surtitles'), black on the board as it comes, no masthead lettering, no brand colours (CLAUDE.md, the
  brief's cautions).
- **For the human:** min_c5_s543 is an equal alternative for NYT.

## 20. 2026-12-07 — ST08: the padlock is swapped, and stays swapped (agent, with the human's three choices)

- **The fault** (human interventions 8): the take in the edit (min_b2_s541) was a loop that hung the same small
  padlock back. The padlock was about 25 plate px, under a bent stagehand, so no change of lock could read.
- **The after state** (human interventions 9, choice 2): `comp_ministry_after`, the Ministry composite with the
  M1 cardboard padlock (`cutout:padlock_big` as the reference) on the chain at about three times the old one's size,
  and the stagehand who was bent over the old one painted out.
  - **How:** FLUX.2 [dev] inpainting of one region (`scripts/inpaint.py`, `config/inpaint.json`). Every pixel
    outside the feathered polygon is the composite's own, so the after state is locked to the plate as the
    composite is.
  - **Why not code:** a code composite of the cut-out was tried first. The stagehand's back hid it.
  - **Pick s541:** the padlock hangs flat in front of the middle Official. FLUX put his hands on the shackle, as if
    holding it (AI changes 6). s542 hangs it low on a slack chain, with two small plates painted on the door above it;
    s543 and s544 paint a second door around it.
  - **One touch-up:** a shoe-sized mark the polygon left on the floor, filled from around it (`touchup`).
- **The swap clip** (choice 1): `min_swap` starts on the composite and is guided at its last frame to the after
  state (`scripts/clips.py`, new key `end`; last_strength 0.6), so the change holds.
  - **Pick s544:** the stagehand unhooks the small padlock, fetches the big one, hangs it by frame 175 and walks
    off right. Nobody else enters.
  - **Rejects:** s542 hangs the small one back, then shows two big ones. s543 adds a second man in green. s545 adds
    stagehands from the left wing.
- **ST09–ST11 regenerated from the after state** (choice 2): min_c4p, min_c5p, min_d2p, min_e2p, min_f2p and
  min_g2p, each with its earlier clip's action and settings. The scene sentence now names "a large grey cardboard
  padlock wrapped in duct tape hanging from the chain in the middle of the door" and one stagehand at the left.
  - **Picks:** c4p s545 (FT), c5p s545 (NYT), d2p s542, e2p s545, f2p s545, g2p s543.
  - The earlier ST09 placard takes (min_c4_s545, min_c5_s545) are retired in `config/placards.json`. Their outputs
    stay where they are.
- **P-384** (choice 3) is set in code on the big padlock's face, in the company's type (`scripts/placards.py`, the
  new `static` mode). The small padlock stays unlabelled.
  - **No claim about what is broken:** the label names the new padlock only (the brief's cautions).
  - **When it shows:** on the swap it fades in as the padlock is hung (frames 172–176). It is not on the face while
    the stagehand carries it (frames about 109–171); tracking a carried, turning face would need the full placard
    tracker.
  - **Occlusion:** a Messenger walking across in front cuts the word per pixel, and it goes when more than 70% of
    the face is covered.
- **For the human:**
  1. The Official holding the big padlock's shackle (FLUX's choice) could be inpainted out.
  2. P-384 could also go on the padlock while it is carried.

## 21. 2026-12-07 — The M3 gate: everything as cut (human interventions 10)

- **The clips:** the picks in `config/edit.json` stand, with ST08–ST11 as remade (decisions 20).
- **The Mill's sails:** they stay as LTX turned them, in two of the Act 1 chorus clips and not the others. The
  code-made sails (decisions 16, made a fallback in decisions 17) aren't built. The human reads it as part of the
  joke: a cheap production whose sail-turner "forgot halfway through".
- **The Exchange:** the face peeking from the right wing stays in ST13; no code fallback.
- **The company's entrance:** the traveller closes on the Laboratory and opens on the full company (decisions 18).
- **The push-ins** (ST04, ST08) keep their cut back to wide on the next section's first word.

## 22. 2026-12-07 — ST08 retaken with the RSA-3072 dust-off (agent, after the human's choice)

- **The gap:** min_swap's prompt (decisions 20) dropped the brief's second ST08 gag, the old padlock labelled
  RSA-3072 dug out of the trunk and dusted off (human interventions 11). The old ST08 clip (min_b2) had it.
- **The retake:** `min_swap2` asks the swap stagehand to do both. He drops the small padlock in the trunk, digs out
  an old rusty iron padlock with a large blank white card tag, blows the dust off and holds it up tag out, puts it
  back, then hangs the big padlock and walks off. The ending is guided to the same after state, so ST09–ST11 stand.
  - **Length:** 257 frames, not 241, for the two actions. The edit fills ST08 (7.66 s) by playing it at about 1.12×.
  - **Why one stagehand:** the trunk is at the right, and the kneeling stagehand is at the far left. A second
    stagehand crossing to the trunk mid-swap would put two people at the trunk at once.
- **The tag** is prompted blank. RSA-3072 is set in code (`scripts/placards.py`, tracked like the placards) if the
  tag is big and steady enough to read. If not, it stays blank, and the surtitle overhead, "P-384, or RSA with a
  modulus of at least 3072 bits", carries the number.
- **Outcome:** no take is usable after 16 on three prompts (min_swap2–4; AI changes 7). Superseded by decisions 23.

## 23. 2026-12-07 — The RSA-3072 lock is a prop set in code on the trunk (agent, with the human's choice)

- **As decisions 14 planned it** (human interventions 12): props on cue are M1 cut-outs over the clips, with their
  words in code. ST08 keeps the approved swap, min_swap_s544.
- **The prop:** the old iron padlock cut-out (`padlock_iron`), mirrored so its tag hangs toward the trunk.
  - **Size and place:** 96 plate px wide, standing on the trunk's contents at its left end. Comically large, like
    the production's P-384 padlock, so that the tag reads at 1080p.
  - **The tag:** "RSA-" over "3072" in the company's type (Old Standard TT Bold), dark ink on the paper tag.
  - **Grade:** a warm stage-light grade, a little softness and a soft contact shadow.
  - **Render:** at plate resolution, so the words stay sharp under the push. The clips are 1280×704, and words
    painted into them would blur.
- **When:** it appears at min_swap_s544 frame 64 (about 77.5 s), fading in over 6 frames as the stagehand's arm comes
  up out of the trunk. That is under the Chrome card quoting "RSA with a modulus of at least 3072 bits". It stays
  through ST11 and is still there under the next card, "P-384 and larger RSA keys do not protect against quantum
  computers", the brief's "let viewers draw the inference". Neither prop says anything is broken.
- **What goes in front:** anything in the take that moves and connects to the trunk's front panel or the floor before
  it. The ST09 and ST10 Messengers and the departing stagehand pass in front of the trunk, so they hide it. An
  Official raising a hand behind the trunk doesn't. In the swap every mover counts, since only the stagehand moves.
- **How it plays:** per take, a transparent VP9 video at plate scale, frame for frame the take
  (`scripts/props.py`, `config/props.json`). `Clips.tsx` plays it over the take at the take's rate, inside its
  crossfade and the push. The same machinery serves the brief's other props on cue (planet, box, Telephone note,
  price tags, scroll).
- **What's lost:** there is no dust-off motion. The stagehand reaching into the trunk is all that suggests it is dug
  out.

## 24. 2026-12-07 — The surtitles carry the lyric; the programme carries the notes (human; agent's layout)

- **The change** (human interventions 13): as in a real house, the surtitles over the stage show the words being
  sung, and the printed programme shows the notes. The evidence cards (sources, dates, tiers) move from the bedsheet
  to the programme. This replaces decisions 11 and departs from the brief's Surtitles section, which has the cards on
  the bedsheet. The brief's rules for the cards hold in print: verbatim only inside quotation marks, tiers never
  rounded up, and real people named only there.
- **The surtitles** (`remotion/src/lyric.ts`, `Surtitles.tsx`; look.json `surtitle.mode` "lyric"):
  - One slide per sung line, split in two at the break nearest its middle. Old Standard TT at up to 84 slide px
    (about 36 px in the frame), smaller when a half-line is long.
  - Up 0.12 s before the line and held 1.2 s after it, or until the next line is due. The carousel's lamp still dips
    at each change. Nothing is projected in gaps between sections or in a blackout.
  - The mode 'evidence' brings the cards back to the bedsheet, as M4 first had it.
- **The text** (`config/captions.json`, also the source for the planned SRT):
  - The timing map's lines, as sung. Suno's spellings are turned back into the names they stand for: N-S-A is
    NSA, P-two-fifty-six C-A's is P-256 CAs, R-S-A twenty-forty-eight is RSA-2048, E-O fourteen-four-twelve is EO
    14412, T-L-S one-three is TLS 1.3.
  - Other numbers stay in words, as the brief's lyric has them ("fifty K", "half-one twenty-seven",
    "thirty-one").
  - Curly quotes and apostrophes; the line after the trim ("So kindly mi—", 220.00 s) is left out.
- **The lyric's quotation marks are now on screen.** Three quoted lyric lines read as quotes:
  - Verse 1: "Dramatic'lly slower than the methods that already exist!"
  - Verse 2 and the Act 2 chorus: "That discovery is new, and that discovery is valid!"
  - Bridge: "Not publishing our methods or exact discovery timelines".

  The M5 copy-check now covers them as well as the notes (docs/plan.md). The lyric is the human's and Gemini's, so
  any mark that doesn't match its source goes to the human.
- **The programme** (`remotion/src/components/Playbill.tsx`; look.json `playbill`):
  - **What it is:** the Society's printed playbill, held up by someone in the front row at the bottom left,
    760×350 frame px, tilted, with a hand's slow drift. Cream stock, a double rule, the company's type, and
    hedera ornaments (Noto Sans Symbols 2, OFL, added to `remotion/public/fonts`).
  - **The pages:** the cover first. Then one page per card, laid out as the card was on the bedsheet (Surtitles'
    `Slide`, scaled to about 0.44, a little larger than the bedsheet showed it). Each page is headed "Notes", the
    section and the note's number.
  - **The turn:** each card's page turns over its left edge in 10 frames, finishing 0.3 s before the card's window,
    on the windows the bedsheet used.
  - **Print effects:** the Act 2 redactions print as black bars.
  - **Lighting and the push:** it is in front of the camera. It doesn't push in with the stage, it sits under the
    camcorder's softness and grain, and a blackout darkens it to 0.3.
  - **The end cards:** the brief's program insert becomes this same programme at the end.
- **The trial before the swap:** three playbills carrying the lyric. Cue cards on a flip pad in front of the lens, a
  line a card; the programme with a couplet a page; and the Book of Words, a section a page with a manicule. Stills
  are in `review/m4/playbill_lyric_trial.jpg` and the code in `archive/m4_tests/playbill_lyric_trial.tsx.txt`. They
  were superseded before any was rendered as a clip.
- **Open:** in the push-ins (ST04, ST08) the page covers the bottom-left corner of the stage. A programme held up
  in front of a camera would do that. Its size, place and tilt are in look.json.
- **Updated:** CLAUDE.md (the concept line, the guardrails, the notes' rules, on-screen text).

## 25. 2026-12-07 — The remaining props set in code, on cue; the Exchange re-timed (agent)

- **What:** the brief's props that no clip carries are now set in code over the takes, as the RSA-3072 padlock was
  (decisions 23). `scripts/props.py` now places each prop in song time: it works out each take's place in the edit
  as `Clips.tsx` does, so a prop is cued to the lyric, not to a take's frames.
- **The planet** (ST04, Verse 1): a cardboard planet on a visible fishing line. It is lowered from behind the valance
  in three tugs on "the lead word now 'Galactic'" (25.45–26.75 s), swings a little, and is hauled up before the Act 1
  chorus (38.25–39.15 s). It hangs above the heads, upstage-left of the Herald, in front of the windmill flat.
- **The quantum computer** (ST04–ST05): the empty cardboard box labelled NOT INCLUDED. It is shoved on from the
  stage-right wing on "a quantum lattice tactic" (28.3–29.0 s) and stays downstage right until the blackout, clear of
  the programme at the bottom left. Its label is the brief's two words only.
- **The chalkboard** (ST13–ST14): it reads 50 ~~GRAND~~ K from the start, GRAND struck through and K chalked after it.
  - **Deviation:** the brief has a stagehand rub out GRAND and chalk K. None of the three ex_b2 takes has a rub:
    the stagehand holds the rope chart's peak throughout. A word wiping itself with nobody at the board would read
    as magic, so the correction is already on the board.
  - **Kept for the programme:** the GRAND-to-K production note is unchanged.
- **The price tags** (ST14): one tiny ($12m+), one enormous ($860bn).
  - **Deviation:** they are lowered from the flies on their lines ("twelve million a key", 143.45 s; "Up to
    eight-sixty billion", 145.15 s) rather than held up: no take has anyone holding them.
  - **Placing:** the tiny one hangs just above the Herald's left hand, which holds a rag, and the enormous one on
    his other side. He weighs the two, which is ex_e2's action.
- **The scrolls:**
  - **P=BQP** (ex_c2, ST14) stays blank: the scroll is rolled, blurred and joined to the messenger's white
    sleeve, and it is in view for about half a second. The surtitle sings the claim and the programme's note
    carries it. **Deviation** from the brief's "a scroll (P=BQP)".
  - **The checklist scroll** (ST15–ST16) lies unrolled on the floor in every Lab take, so its lettering is there
    from the Lab's start. Its painted depth holds three items: EO 14412 · TLS 1.3 · PQC. The programme's notes
    carry M-26-15 and the proposed contractor rule.
- **DENIED** (ex_d2, ST14) is painted on the second messenger's placard, both ways across (placards.py, with its
  reference frame set by hand: production log 25).
- **The Exchange re-timed** (config/edit.json). ST14's three takes had filled the shot at 1.10×, which put DENIED at
  142.4–144.1 s, after its line. Now:
  - **ex_c2:** anchored at 133.0 s at 1.25×, so it starts in ST13 and its scroll crosses on "proved P equals B-Q-P".
  - **ex_d2:** anchored at 137.9 s at 0.8×, so DENIED crosses on "they denied it publicly" (139.6–141.9 s) and comes
    back on "eight-sixty billion".
  - **ex_e2:** fills the rest at 0.92×.
  - **ex_b2:** fills ST13 at 1.23×. Nothing happens in it but the held rope chart.
- **Guardrails:** every word is set in code, in the company's type. No word says anything is broken. The planet and
  the box carry no words but the label; the tags carry only the two published estimates, as the brief has them.

## 26. 2026-12-07 — The Telephone: the hedge falls off the note (agent; open to the human)

- **The brief** (ST05, Act 1 chorus): "a note passed down the Rumour Chorus grows each time it changes hands, from a
  slip to a sheet to a poster to a banner". None of the four ST05 takes passes anything: the chorus stands in a line,
  whispering behind their hands.
- **What is set in code** (`config/props.json`, `note_might`, `note_would`, `note_can`, `banner_will`): the four M1
  cut-outs, lowered from the flies over the chorus line, one chorus member further along each time, each on its word.
  - the slip, on "They **might** be close!" (39.2 s), reads "might?";
  - the sheet, on "It **would** crack RSA!" (46.25 s), "would";
  - the poster, on "It **can** break RSA!" (48.0 s), "CAN";
  - the banner, on "The keys will **fall**!", is let go rather than lowered: it falls on its two lines in front of
    the chorus (51.55–51.85 s), over the three hedged notes, and hangs there to the blackout. It reads "WILL!".
- **Why these words:** the chorus's next line is "The hedge falls off at ev'ry step". The note grows as the hedge
  word does, from "might?" to "WILL!", which is the Telephone's joke. The words name no algorithm, curve or key size,
  so no prop says anything is broken. The lyric carries "RSA", on the bedsheet, as it is sung.
- **Open to the human:** the words are the agent's. The alternatives are blank notes (one config line each:
  drop the `tag`), or other words.
- **Where:** the notes hang in the 80–90 px of curtain between the valance and the chorus's heads (plate y about
  640–730). They hang above the chorus, so nothing passes in front of them. The banner covers three chorus members
  from the head down for the chorus's last 15 s: the rumour mill behind its own banner.

## 27. 2026-12-07 — The end cards: the programme and its two slips on a table (agent)

- **What** (`remotion/src/components/EndCards.tsx`, `config/endcards.json`): after the trim's tail, 41.5 s of end
  cards, shot from above on a table by the same camcorder, a slow zoom over each, and a fade to black at the end.
  The table is oak planks made in code under one lamp.
  - **The programme's credits page** (10 s), with the understudy slip (yellow) and the errata slip (pink) tucked
    under its edge.
  - **The understudy slip** (9 s), "At this performance".
  - **The errata slip** (22 s), the disclosures and the production errata.
- **The words are the brief's** (Program insert; Pre-show announcement and understudy slip), with three agent
  additions or fills:
  - **"Music: Suno v6"** (the take's own metadata, `docs/suno/clip.json`). **"Pictures: LTX-2.3 (Lightricks) and
    FLUX.2 [dev] (Black Forest Labs)"**, the models the pipeline used.
  - **"The Stage Manager: [creator]"**, added to the credits because the human voices both bookends (decisions 6).
    The human may cut it.
  - **"The auditors' makers are parties too: [each auditor's maker]"**, the brief's instruction "Name each one" made
    a placeholder.
- **Placeholders print in red** until they are filled: [creator] (the human's name, or the credit the human
  wants), [third model] and the auditors' makers (after M5's audits). No name is filled in by the agent.
- **Still open, unchanged from the brief:** "Reported, to verify: about six Anthropic engineers are embedded at the
  NSA" stays as the brief has it, until the copy-check settles it or the human drops it. Anthropic is a party to
  this story, so this one is the human's call (CLAUDE.md, conflict of interest). "Every claim on screen is sourced in
  the description" stays too. The programme's notes now carry the sources on screen as well, and the description
  is still to write (M6).

## 28. 2026-12-07 — The human's mix, the announcement's two cards, the end under the instrumental (agent, on the human's request)

The human's mix and request: human interventions 14. Measurements and commands: production log 28.

- **The mix is the edit's sound.** Its clock is the edit's (`config/look.json` `audio`):
  - **Song time 0** is at 25.751 s in the mix. The composition puts it on the nearest frame (773, 25.767 s), and
    staging delays the mix by 752 samples (15.7 ms), so picture and sound line up exactly.
  - **The 30 s pre-roll placeholder and the agent's trim are gone** (decisions 6, 7).
  - **The hall fades** at the same song time as before (219.1–219.9 s), now as the human's applause dies away.
    `trim` is renamed `scene_fade`.
  - **The end cards** follow after the 1 s black, under the instrumental.
  - **"Just fade out at the end of the end cards":** the picture and the mix fade together over the errata's last
    2 s (it was 1 s). The video is 279.3 s.
  - **On the beat:** the first card falls on a beat of the instrumental. The programme card goes from 10 to 10.1 s,
    so the cut to the errata lands on one too.
- **The understudy slip moves from the table to the pre-show** (`remotion/src/components/Announcement.tsx`,
  `config/announcement.json`). The brief's slip, word for word, is held up over the hall from "A change to tonight's
  cast" (mix 3.55 s). The end cards lose their understudy shot. The slip still peeks out of the programme on the
  table.
- **The transcript card,** from "A later attempt to bring Claude back was stopped by an automated safety check"
  (mix 15.95 s) until the music starts:
  - **The text** is the planning chat's messages 21 (the request) and 22 (Claude's reply), word for word from the
    archived chat (`docs/planning_chat/planning_chat.md`). It matches the human's screenshot.
  - **It is set in code, not the screenshot.** Every word on screen is made in code, and the screenshot carries the
    chat app's own look (no trade dress).
  - **Set as a play's script** (USER., CLAUDE.), in the company's type, on programme paper. Above it, "From the
    planning chat". Below, "The production's planning chat on claude.ai, 7 December 2026, 04:16 and 04:17 UTC.
    Verbatim."
  - **What changed in setting:** the archive's typewriter apostrophes are set curly, as the surtitles' are. The
    screenshot's "Thought for 1m 2s" line is the app's and is left out.
  - **No comment is added.** The card states the refusal with the reason it gave (CLAUDE.md, conflict of interest).
  - **Reading time:** the reply is 9.8 s on screen; the request is set smaller, as context. A viewer may need to
    pause; the card can't stay longer without covering the curtain's opening.
- **Both cards:**
  - The hall dims a little behind them, and each rises into view and drifts as if a hand held it, under the
    camcorder's look like everything else.
  - The programme in the front row now comes up with the music (song 0 s; it was −3 s), after the cards.
- **"So kindly migrate" is the human's now:** the surtitle follows the human's delivery (song 210.63–212.05 s;
  `config/captions.json` `times`), not Suno's (211.0–212.42 s).
- **The SRT carries the announcement:** its eight sentences come first, as cues timed on the voiceover's words,
  then the lyric. It is still an SRT of what is said: the cards' printed text isn't in it. This adds to decisions
  24's lyric-only SRT, for viewers who can't hear the Stage Manager. **Open to the human:** keep it, or drop it to
  the lyric alone.
- **The credits** (agent's words, open to the human):
  - the Stage Manager line becomes "The Stage Manager and the sound mix: [creator]";
  - "Music: Suno v6, the song and its instrumental";
  - a new line: "Sound effects from Pixabay: a theatre crowd by TRP (Freesound) and a cheering crowd by
    Universfield". The Pixabay licence doesn't require credit; it is given anyway.
  - `LICENSE-media.md` notes that the two sound effects are under the Pixabay Content License, not CC BY-NC-SA.

## 29. 2026-12-07 — The programme explains four terms (agent, on the human's request)

- **What** (`config/surtitles.json` `gloss`; `remotion/src/components/Surtitles.tsx` `Slide`): four of the
  programme's pages explain the term being sung, under a short rule above the credit, in the credit's size of type.
  The explanation goes on the page that is up as the term is sung.

  | Page | Line | Explanation |
  |---|---|---|
  | V1a | "Factoring in P" (Verse 1) | **P (polynomial time):** the problems an ordinary computer can solve efficiently. RSA's security rests on factoring being hard. |
  | V2d | "Chrome drops P-256 CAs" (Verse 2) | **P-256:** a widely used elliptic curve. **CAs (certificate authorities):** the bodies browsers trust to vouch for websites' keys. |
  | V3c | "OpenAI proved P equals BQP" (Verse 3) | **BQP (bounded-error quantum polynomial time):** the problems a quantum computer can solve efficiently. P = BQP would mean an ordinary computer could efficiently solve them all too. |
  | B7 | "federal contractors—PQC!" (Bridge) | **PQC (post-quantum cryptography):** encryption designed to resist attacks by quantum computers. |

- **The rules they keep:**
  - They are the production's own words, so they carry no quotation marks; `scripts/surtitles_check.py` now fails
    any explanation that has one.
  - They define terms and claim nothing: none says any algorithm, curve or key size is broken.
  - Each page's tier still belongs to its quote, and the explanation doesn't change it.
- **Not explained:**
  - The lyric's own shorthand: "half-one twenty-seven", "thirty-one" and "EO 14412". The pages up when they are
    sung already spell out the first half of 2027, 1 January 2031 and Executive Order 14412.
  - NCSC, TLS 1.3, RSA-2048, FT and NYT. The programme names the FT and NYT in full; the other three are open to
    the human.
- **Open to the human:** the wording, and whether to explain more terms.

## 30. 2026-12-07 — The officials' quotes in full (the human's call; a deviation from the brief)

- **What:** cards A2a (the NSA's Dec 2 press release) and A2b (the ONCD, NSA and CISA joint statement), the Act 2
  chorus's programme pages, lose their `redact` lists, so they print in full, with no black bars.
  - A2a had kept only "recent", "some" and "currently".
  - A2b had kept only "current assessment, … recent … do not present an immediate and widespread threat".
- **The brief** (Sets and props, ST11) asked for the officials' sentences "with everything blacked out except the
  hedges". This decision reverses that, on the human's request (human interventions 16).
- **The words themselves are unchanged,** checked against their pages by `scripts/surtitles_check.py`. The redaction
  code stays in `Surtitles.tsx`, unused.

## 31. 2026-12-07 — No singing in the overture: ST02 retaken by prompt (agent, on the human's request)

- **The request** (the human): "in some of the generated scenes the cast is visibly singing while there is none in the
  track. It's particularly noticeable in the beginning … I don't mind if you have to regenerate … (I'm still not
  concerned about exact mouth matching while there's sung audio.)"
- **Where the track has no voice** (the Suno take's lead and backing stems under −40 dB for 1 s or more): song 0–6.9
  (ST02, the overture), 124.4–126.4 (ST12, a blackout), 147.5–148.7 (ST14) and from the halt to the fade (ST17's tail,
  ST18). Checked against the takes that play there:
  - **ST02 (mill_a2_s541):** the Herald sings open-mouthed through the whole overture. Its prompt asked him to "sing
    out", and its first frame (the composite) has his mouth wide open. **This is what the human saw.**
  - **ST14:** the Herald is laughing at the board, not singing.
  - **ST17–ST18 (co_sm2_s541):** a few mouths are open in the first 20 frames, frozen from the last sung note. The
    company bows over the applause; the Stage Manager's lips move briefly as he arrives (about song 216.7–217.1).
    Small at this distance; **left as it is**, for the human to call.
- **Two methods tried on ST02,** the same new prompt (the overture before anyone sings: the company in a closed-lipped
  tableau, swaying; the Herald waits with a closed-lipped smile, then takes a breath and throws his arms wide at the
  very end), 209 frames, loop mode on comp_mill, the hall held, four seeds each (`m4_overture`, 541–544):
  - **mill_ov, the prompt alone:** in all four the Herald closes his mouth after the first frames and keeps it shut
    through the middle. The chorus's mouths are closed or grinning.
  - **mill_ov_av, the same with A2V:** `scripts/clips.py` gained an `audio` option. It feeds the clip its own span of
    the song (the take as the human processed it), encoded by LTX-2.3's audio VAE and frozen with a noise mask of 0,
    in place of the empty audio latent (after ComfyUI-LTXVideo's A2V workflow). The aim was that the overture's sound,
    having no voice, would keep the mouths shut. **It did the opposite:** in all four seeds the Herald sings for more
    of the clip than in mill_ov (s544 throughout). Retired, kept in `config/clips.json` and on disk.
  - The face crops of all eight are in `review/m4/overture_mouths.jpg`.
- **Picked: mill_ov_s544,** whose mouth closes earliest. In the edit:
  - The first frame must be the composite (loop mode), so his mouth is open for the first 20 frames (to song 0.67 s).
    That is behind the closed curtain, whose first tug is at 0.8 s.
  - It then stays closed until about 6.4 s, and opens with the arms as the take returns to the composite for ST03.
    That is the breath before the first sung word (7.04 s), and the prompt asked for it.
- **Changes:** `config/edit.json` ST02 plays mill_ov_s544 in place of mill_a2_s541 (kept, with a `_was` note). The
  r2 draft still has the old take.

## 32. 2026-12-07 — The errata slip's count, the credits page's foot, and three sources found (the human's calls)

- **Errata slip:** "Microsoft is one of the eight companies in the Dec 2 call for faster migration" becomes "one of
  the nine companies". The brief and the Dec 3 coverage say eight; the statement on both labs' pages lists nine,
  with Meta (surtitle sources, discrepancy 1; card V2b). The two pages carry the same text, signatories included
  (checked; they differ only in punctuation after the list and a link marker). The sources list cites both.
- **Credits page:** "Every claim on screen is sourced in the description, with its evidence tier." becomes "Every
  claim is sourced in the programme’s notes, with its evidence tier; the full list is in the description." The claims
  have been in the programme's notes since decisions 24; the description is to carry `docs/sources.md`.
- **Sources found for the slip's backstory line** (the brief's words, unchanged):
  - **The subexponential factoring proof:** Isaac Rudich and Louis-Martin Rousseau (Polytechnique Montréal), a Lean
    proof that one deterministic machine finds the smallest prime factor of N in time N^o(1). "The ideas and the Lean
    code were generated by AI (Claude, Anthropic)"; "The algorithm is galactic". Repository created Oct 28, 2026.
  - **The ETH preprint:** "A 2^o(n) Time Algorithm for 3-SAT", by Claude (Anthropic), which refutes the Exponential
    Time Hypothesis; dated Oct 26, in Anthropic's formal-math repository (`eth/`) from Oct 27. (The brief's "ETH" is
    the hypothesis, not a university.) The factoring proof builds on it.
  - **Google's own factoring paper:** "Unconditional Integer Factorization in Time L_N[1/3, O(1)]", posted by Google
    Research on Nov 25, 2026, generated by its Cogentic harness on Gemini 4. A Lean formalization is announced, not
    released.
  - All three are unrefereed. **Two of the three concern Anthropic's model,** so the human should check them against
    their pages.

## 33. 2026-12-08 — The M5 audits: what changed, and what goes to the human (agent)

- **Context:** human interventions 22. Three audits (ChatGPT, Copilot, Gemini), triaged finding by finding in
  `log/audits/2026-12-07_m5_triage.md`. Claude's maker is a party: every finding Claude didn't take up is listed
  there for the human, with the reason, and the triage's stake check lists the changes that favour Anthropic.
- **The programme's notes** (`config/surtitles.json`):
  - **V1a:** Aaronson's comment #23 is struck through on its page, and his later addition asks people to stop citing
    it (ChatGPT 6). V1a now says so and quotes the whole comment, including "virtually certain … bombshells for
    cryptography".
  - **A1c:** it quoted the struck words. It now quotes his addition ("Please stop citing me …"; "a rumor is a rumor
    is a rumor …").
  - **V1a2:** takes the P explanation from V1a, reworded: "Fast factoring would break RSA."
  - **V1c:** who had the drafts and when. **V1g:** no report merging the two was found. **V2c:** Chrome names no
    algorithm as broken. **V2d:** Chrome's reason, and no finding; the P-256 and CA explanations reworded.
  - **V2g:** OFFICIAL STATEMENT → REPORTED (a CTO's words to journalists, known only through the press).
  - **V3b:** what realized losses are. **V3e:** nothing official ties the rumoured attack to the labs' findings.
    **B4:** the statement doesn't say which cryptography is affected.
- **The surtitles:** "Dramatic’lly slower than the methods that already exist!" (Verse 1|6) loses its quotation
  marks, on the bedsheet and in the SRT, because "Dramatic’lly" isn't Anthropic's word (all three audits). The rest
  of the lyric keeps its marks. This deviates from decisions 24 ("quotation marks are the lyric's own"). The human
  may restore them.
- **The end cards** (`config/endcards.json`): this deviates from the brief's program insert.
  - **The credits** name the further audits.
  - **The errata slip:**
    - Claude's line now reads "Its research used only public sources, listed in the description".
    - "Google’s own factoring papers" (there are two).
    - The auditors' makers are named.
    - A new production erratum names the lyric's three known errors (eight firms, Chrome's reason, "merged the two").
  - **The NSA line is unchanged:** it is the human's call (M4 gate 4).
  - **The slip's items** are set at 23 px instead of 25 px so the new line fits.
- **The DENIED placard:** a third seed paints it through the messenger's turn (Gemini 8). The track had lost the board
  for clip frames 110–134.
- **Not changed, for the human** (the triage gives the reasons):
  - the Telephone's words (ChatGPT 1, Copilot 4);
  - the NSA's scope (ChatGPT 5);
  - B7 (to the release-day recheck);
  - V3d;
  - Meta's timing;
  - Suno's refusal;
  - Gemini 4;
  - the FT's own URLs;
  - the tiers' taxonomy;
  - A1a.

## 34. 2026-12-08 — Quotes on the surtitles as their sources have them; the NSA line; the creator (the human's calls)

- **Context:** human interventions 23, answering decisions 33's open calls.
- **The surtitles** (`config/captions.json`, and the SRT):
  - **Verse 1|6** reads “Dramatically slower than the methods that already exist”!: the word in full, as Anthropic
    wrote it, while the take sings "Dramatic’lly".
  - **The rule applied to the NCSC line:** the agent applied the human's rule ("so that the quote actually reflects
    the quote") to the lyric's other line that put its own "!" inside quotation marks. Verse 2|7 and Act 2 chorus|0
    now read “That discovery is new, and that discovery is valid”! The CTO's words end without one (The Record, and
    the FT via Decrypt).
  - **What stays:** the lyric already sets They “do not present …”! that way. Only a quote's first letter is
    capitalized, as at the start of a line.
  - Decisions 33's dropped marks are reversed.
  - `lyrics/as_sung.txt` stays the record of what is sung.
- **The errata's NSA line** (M4 gate 4) is kept as unconfirmed reporting, attributed: "Reported by the FT (June 2026,
  via Tom’s Hardware), unconfirmed: about six Anthropic engineers are embedded at the NSA, helping it use Claude
  Mythos." Tom's Hardware: "'half a dozen' staff from Anthropic embedded inside the agency", helping with "using and
  customizing Mythos".
- **The creator:** "the creator" fills `[creator]` in the credits, and "The creator worked at Microsoft …" leads the
  errata line, as the sibling projects credit the human. No placeholder is left. The list stays in
  `config/endcards.json` as a guard, so a new bracket would still print in red.
- **The audits** are named in the credits, as decisions 33 had them.
- **Scripts:** `scripts/audit_prompt.py`'s section F describes the current state for any later audit.

## 35. 2026-12-08 — Legibility: the programme's notes fitted to the page; larger prop words (agent)

- **Context:** human interventions 23: "Let's also see about ways to make the text more legible everywhere".
- **The test:** stills of every kind of on-screen text, judged at full size and at phone size (a third: 640×360).
  Production log 37 has the "before" stills, production log 38 the "after".
  - **Read at phone size already, unchanged:** the surtitles, the pre-show's two cards, the easel sign, "WILL!", the
    chalkboard, "$860bn", the scroll's "EO 14412 · TLS 1.3 · PQC", the credits and the errata slip.
  - **Didn't read:** the programme's notes (long notes were set at about 13 px), and the small prop words: NOT
    INCLUDED, RSA-3072, P-384, FT, NYT, DENIED.
- **The programme** (`config/look.json` `playbill`; `remotion/src/components/Playbill.tsx`, `Surtitles.tsx`,
  `Fonts.tsx`):
  - **Each note is set as large as its page allows.** Before, every note was a bedsheet slide shrunk by the same
    factor, so a long note's type was as small as a short note's layout needed. Now each note gets the largest scale
    `--m` between `fit_min` 0.5 and `fit_max` 1.5 at which it fits the page. The quote and the production's words
    scale fully; the credit, the tier and the explanations at half the rate (0.5 + 0.5·m), so they stay smaller.
  - **How:** by bisection on a hidden copy, once the faces have loaded, once per note. The frame waits for it, so
    every frame and every render set a note the same way.
  - **The result** (measured on the stills): the long notes went from about 13 px to about 24 px (V1a, V1c, A1c),
    and the short ones grew by about 40% (V1a2, V2g, V3b). The credits and tiers grew by 25–45%.
  - **The page:** 880×405 px (760×350 before), at (-12, 672); tilted less (5°, 4°, 1.5°; was 9°, 7°, 2.5°); in a
    little more light (0.92, sepia 0.05; was 0.82 and 0.08). The heading is 17 px (15).
  - **The cost:** it covers a little more of the hall's bottom-left, and of the stage's bottom-left corner in the
    ST04 and ST08 push-ins (M4 gate 6, still the human's call).
- **The props:**
  - **The placards' words** (`config/placards.json` `margin`): 0.06 of each side (0.14), so the word fills more of
    the board: about 22% larger (0.88/0.72). FT, NYT, DENIED and the padlock's P-384.
  - **The box** (NOT INCLUDED): 240 px wide in plate pixels (200), its shadow with it (228).
  - **The padlock** (RSA-3072): 116 px (96), its shadow 85 (70).
  - **DENIED on two lines** (human interventions 24): DEN / IED, centred, 0.1 em apart, so the long word fills the
    near-square board. The word was limited by its width; on two lines it is 1.86 times the one-line size, and it
    reads at 1080p and at phone size. `scripts/placards.py` sets any placard's `lines` this way; the stats, labels
    and sources still call the word DENIED.
  - **DENIED's middle track** (clip frames 114–134, added in decisions 33) gets its own `shutter`, 0.15 against
    the usual 0.5. LTX draws that stretch without motion blur (the board's edges are crisp), but the board moves
    fast, so the speed-based blur smeared the word 4–6 px sideways on a sharp board.
  - **Kept small by design:** the "$12m+" tag beside "$860bn" (the brief's tiny-against-enormous joke) and the
    Telephone's "might?" slip, the hedge's smallest word.
  - **Checked, not changed:** in ST10 (min_d2p_s542) a stagehand walks downstage of the trunk and his leg crosses
    the RSA-3072 tag for a few frames. That is correct occlusion: he is in front of it.
- **Proposed, for the human (M6):** render the final at 1440p (`npx remotion render … --scale=1.3333`). The type set
  in code (surtitles, programme, easel, cards) and the plate's hall (2560×1440) gain detail; the stage's clips
  (1280×704) don't. The larger gain is YouTube's: a 1440p upload is served at a much higher bitrate than a 1080p
  one, at every size, and compression is what blurs small type. It takes about 1.8 times as long to render.

## 36. 2026-12-08 — The final at 1440p; three vertical Shorts (the human's calls)

- **Context:** human interventions 25.
- **The final render is 1440p:** `--scale=1.3333333333` on the 1920×1080 composition gives 2560×1440, at
  `--crf=16 --audio-bitrate=320k` as Effective Immediately's final. Decisions 35 gives the reasons.
- **M4 gate 6 is closed:** the programme covering the stage's bottom-left corner in the ST04 and ST08 push-ins
  stays.
- **The Shorts** (`config/shorts.json`, `remotion/src/Shorts.tsx`, compositions `Short-<id>`, 1080×1920; captions
  `scripts/shorts_srt.py`), each a stretch of the edit cut on shot boundaries:
  - **widespread:** ST10–ST11 and 0.4 s of the ST12 blackout, 34.2 s. The NCSC line delivered flat after the
    orchestra stops, then the officials' non-answers.
  - **telephone:** ST05 and 0.4 s of the ST06 blackout, 28.6 s. The rumour ladder; every programme page in it is
    tagged RUMOUR.
  - **migrate:** ST17–ST18, to the end of the hall's fade, 32.5 s.
  - **None of them carries a line the errata slip corrects.**
- **The Shorts' layout:** as in Effective Immediately's (after Distillation (Allegedly)'s), with one change for this
  video's evidence.
  - **Header:** the programme cover's lines as the title, the stretch's section, and "Satire · its sources are in
    the programme below".
  - **Picture:** the edit's whole picture, uncropped, 950 px wide.
  - **The change:** the programme is not in the picture's corner, where it would be too small at this size. It is
    a panel under the picture, as wide as the picture, with the same pages turned on the same cues. It fades with
    the hall and dims in blackouts, but sits outside the camcorder's softness and grain.
  - **Safe zone:** everything is in y 140–1400, clear of the right-hand buttons.
  - **Sound:** the music starts on the first frame, with 0.15 s and 0.6 s fades added when encoding.
- **Release candidates:** the renders are rc1 until the human's fact check (M5) and the remaining gates. Changes
  there would be re-rendered.

## 37. 2026-12-08 — The Shorts framed closer; the 1440p scale written in full (the human's call; a fix)

- **Context:** human interventions 26.
- **The Shorts' picture is framed closer** (`config/shorts.json` `view`, `remotion/src/components/Stage.tsx` `view`,
  passed through `Edit`). The Stage starts from a base framing instead of the whole plate, so the hall's windows at
  the sides are left out and the bedsheet, with its surtitles, is 1.32 times as large as in the edit. The grain and
  the vignette stay at their size. Without a `view` the edit is unchanged (frame 3181, a push-in, matches its last
  render to 2 levels of 255).
  - **Why 1.32 and not the push-ins' 1.38:** ST04's and ST08's push, [1288, 566, 1.38] in plate pixels, cuts the
    performers' feet at the bottom edge. [1288, 585, 1.32] runs from just above the bedsheet to the stage floor.
  - **The layout is unchanged:** a 16:9 picture 950 px wide, the header above, the programme panel below.
- **The 1440p scale, to full precision:** `--scale=1.3333333333` gave a height of 1439.999999964, which the encoder
  refuses (production log 40). `--scale=1.3333333333333333` (4/3 to double precision) gives exactly 2560×1440.
  `scripts/render_final.sh` has it.

## 38. 2026-12-08 — The upload metadata (the human's request; three choices open)

- **Context:** human interventions 27.
- **`METADATA.md`**, laid out as the siblings' are (Effective Immediately, Distillation (Allegedly), Ration Your RAM):
  - **Before uploading:** a checklist.
  - **The main video:** titles, the description, tags, settings and thumbnail options.
  - **The Shorts:** what they share, then each one's title and description.
- **The main description** is 4,787 characters, under YouTube's 5,000:
  - **What it carries:** the story in three sentences and the staging.
  - **WHO HAS A STAKE:** every disclosure on the errata slip, with the refusals stated as the slip states them.
  - **The rest:** who did what, the chapters, a tiered WHAT HAPPENED, the four primary statements and the link to
    `docs/sources.md`, then the credits.
  - **Quotations:** every one inside quotation marks, in all four descriptions and the titles, was checked by script
    against `docs/sources.md`, the lyric and the configs. All are found.
  - **Titles:** none says or asks whether any algorithm is broken (the brief's "no guessing").
- **Chapters** are the programme's section names, at the video's times: song seconds plus 25.767 s. The end cards
  start at frame 7415 (4:07).
- **Left to the human** (in `METADATA.md`'s checklist):
  - **"Listed in the description":** the credits page and the errata slip say so, but the 53 pages don't fit in
    5,000 characters. The description links the full list. The alternatives are a pinned comment, or "linked in" on
    the cards (a re-render).
  - **"AI-generated" on screen:** the series' Shorts print it; these say "Satire" (decisions 36), and the main video
    doesn't print it. For an rc2, the agent suggests "AI-generated satire · its sources are in the programme below" as
    the Shorts' header.
  - **The music credit:** the siblings named the post-filter and its setting. Here it says "processed by the
    creator" until the human names them.
- **No thumbnail yet:** three options are described, to be made in code on request.

## 39. 2026-12-08 — The NYT's pause report, no longer in the NYT (the human's fact check)

- **Context:** human interventions 28.
- **Note V2f** (ST09, 1:51; `config/surtitles.json`):
  - **No quotation marks now.** The quoted words, "tightly restricted to a small, dedicated team that coordinates
    closely with the spy agency.", are no longer on the NYT's page. Notes quote only the primary page (the brief),
    so the card can't quote them as the NYT's.
  - **New wording:** "Reported, citing the NYT: the NSA asked OpenAI and Anthropic to pause their cryptography
    research and keep any further work to a small team working closely with the agency. The NYT’s article no
    longer says so, and records no correction."
  - **New credit:** "Bitcoin Magazine (Dec 3) and Crypto Briefing (Dec 5), citing The New York Times, Dec 3,
    2026 · not addressed by the NSA, OpenAI or Anthropic". Bitcoin Magazine reports both parts; Crypto Briefing
    only the small team. Both pages are saved.
  - **Tier:** REPORTED (UNCONFIRMED), unchanged.
  - **A second fix, found by the agent while rewriting:** the old card said the research "is now" tightly
    restricted. Bitcoin Magazine says the NSA "wanted any further work on the topic" restricted, a request, not a
    state.
- **The errata slip** (`config/endcards.json`): the lyric's "The N-Y-T heard N-S-A said pause the work" now outruns
  its source, as the human chose. The last production erratum names four lines instead of three. Its text: "Recorded
  before the checks, four lines outrun the sources: the Dec 2 statement is from nine firms, not eight; Chrome did
  give a reason; no report was found that “merged the two”; and the NYT’s article no longer says the NSA asked for
  a pause. The notes say so."
- **The slip's spacing** (`remotion/src/components/EndCards.tsx`): the longer line pushed "The notes say so." onto
  the sheet's border. The gaps are now 12 px between sections (was 16) and 7 px between items (was 9), and the top
  inset 44 px (was 48). The type size is unchanged.
- **Unchanged:**
  - **Note V2e and the slip's FT line:** the human couldn't reach the FT either, and several secondary sources
    carry both reports.
  - **Note V2b:** its primary page, the joint statement on both labs' pages, is saved and lists nine firms. "First
    reported as eight" rests on the saved Guardian (Dec 3) and Decrypt pages, so the blocked Axios page added
    nothing. The agent listed it among the critical pages in error.
- **Renders:** V2f and the slip are in the main video only, so the 1440p final needs an rc2. No Short shows either:
  the widespread Short's programme is already on V2g at its first frame (frames 0–14 of rc1 checked), and migrate
  ends before the end cards.
- **Also updated:**
  - `scripts/sources.py`: V2f's pages and note; the errata's "four known errors".
  - Regenerated: `docs/sources.md` and `docs/audit_prompt.md`.
  - `docs/surtitle_sources.md`, `docs/plan.md`, and `METADATA.md` (WHAT HAPPENED; the main description is now 4,839
    characters).

## 40. 2026-12-08 — "Linked in the description"; the Shorts keep "Satire"; the music credit (the human's calls)

- **Context:** human interventions 29.
- **End cards** (`config/endcards.json`):
  - **The credits page's foot** now ends "the full list is linked in the description" (was "is in the
    description").
  - **The errata slip's second disclosure** now ends "Its research used only public sources, linked in the
    description" (was "listed in").
  - **Why:** the description links all 53 pages (`docs/sources.md`) but can't list them within YouTube's 5,000
    characters.
- **The Shorts' header** stays "Satire · its sources are in the programme below" (decisions 36). The series'
  other Shorts print "AI-generated satire". YouTube's altered-content label and each description's first line say it
  instead.
- **`METADATA.md`:** the credits name the post-filter, "Suno v6, post-filtered with music-deslop (M6f 10k)", as
  Effective Immediately's and Distillation (Allegedly)'s do. The checklist records the three choices. The main
  description is 4,856 characters.
- **Regenerated:** `docs/sources.md` and `docs/audit_prompt.md`, from the cards.

## 41. 2026-12-08 — rc2 by patching rc1, not a full render (the human's request)

- **Context:** human interventions 29. Decisions 39 and 40 changed only two stretches of the main video:
  - **Note V2f's page:** song 85.80–90.04 s, with its page turns.
  - **The end cards' text:** the credits page and the errata slip.
  A full render takes 4 h 36 min (production log 41).
- **The method** (`scripts/render_patch.py`):
  - **Ranges:** each changed range is widened to rc1's keyframes. rc1 has 38, one every 250 frames at most, and one
    at every cut.
  - **Rendering:** only those ranges are rendered, with rc1's settings (`--scale=1.3333333333333333 --crf=16`),
    picture only.
  - **Splicing:** rc1 is split at the same keyframes and the new pieces replace the old ones, both by stream
    copy, so the rest of rc1 is not re-encoded. rc1's sound is copied unchanged.
  - **Refused** if the new pieces' H.264 parameter sets differ from rc1's, since then the splice wouldn't decode
    cleanly.
- **Checks:**
  - every frame of the output against its source by MD5 (rc1's frames outside the ranges, the new pieces' inside
    them);
  - the frame count;
  - the timestamps against rc1's (the same list, so the picture stays where it was against the sound);
  - a full decode with no errors;
  - then `scripts/av_check.py`.
- **The ranges for rc2:**
  - **Frames 3265–3514** (rc1's keyframes 3265 and 3515), around V2f.
  - **Frames 7310 to the end** (8377), from the hall's fade, before the credits page at 7415, through the errata
    slip.
  1,318 frames of 8,378, about a sixth of the full render's time.
- **The Shorts stay rc1:** none of them shows V2f or the end cards (decisions 39).
- **Determinism:** frames rendered again outside the changed areas should match rc1, up to the encoding (the
  render is frame-seeded: production log 38). Production log 43 compares the new pieces with rc1 where nothing
  changed.
- **Superseded in part by decisions 42:** the gate answers changed two more stretches (the planning-chat card and
  note B7) and the "migrate" Short, and V2f and the errata slip changed again. So rc2 patches four stretches of the
  main video and the Short's first 250 frames. The run with the two ranges above was stopped before it finished
  (production log 43).

## 42. 2026-12-08 — The release gates: the refusal highlighted, B7 rewritten, Reuters in V2f, three errata again

- **Context:** human interventions 30.
- **Closed:** the M4 gate (the cut, the Telephone's words, the three deviations, the announcement's cards and the
  end, with the change below) and M5 (the frame check; the "Not taken up" findings stand, except B7's, acted on
  below).
- **The planning-chat card** (`config/announcement.json` `transcript.highlight`, `Announcement.tsx`): the refusal
  itself, "I can't do this one. My draft got stopped partway, so I won't take another run at the lyrics.", is marked
  as with a yellow highlighter pen on the printed card. It's Claude's first paragraph: the refusal and the reason it
  gave. The rest of the reply, the offer of a writing brief, stays plain. The words are unchanged, and the card
  refuses to render if the highlight isn't found in the transcript.
- **Note B7** (the contractor rule; ChatGPT's M5 finding 8): §6(c) orders a rule requiring covered contractors to
  comply with NIST's FIPS standards, "including all applicable FIPS incorporating PQC compliant algorithms", by Dec
  31, 2030. It isn't a blanket migration date. The card now says so, in the production's words: "EO 14412 orders a
  proposed rule within 180 days, by about Dec 19, 2026, requiring covered contractors to comply with NIST’s FIPS
  standards, including those for post-quantum algorithms, by Dec 31, 2030. Not yet published (Federal Register,
  checked Dec 8)." The Federal Register searches were rerun on Dec 8: four searches, saved in `docs/sources/`. No
  such rule was among the Dec 8 documents or on the public inspection list (filings updated Dec 7).
- **Note V2f:** Reuters (Dec 6, as CNBC carries it, saved) reports the NYT's account and, from two people familiar,
  a pause at Google too. The card now quotes Reuters' line: "The NYT’s Dec 3 report that the NSA asked OpenAI and
  Anthropic to pause their cryptography research is no longer in its article, which records no correction. Reuters,
  Dec 6, citing two people familiar: Google, OpenAI and Anthropic “have already paused AI-powered cryptography
  research at the request of the NSA”". Credit: "The New York Times, Dec 3, 2026, via Bitcoin Magazine and Reuters ·
  Reuters, Dec 6, 2026, via CNBC · not addressed by the NSA, OpenAI, Anthropic or Google". Tier unchanged:
  REPORTED (UNCONFIRMED). The NSA, Anthropic and Google didn't respond to Reuters. OpenAI pointed to the Dec 5
  statement, which doesn't mention a pause.
- **The errata slip:** back to three lines that outrun the sources, rc1's wording. "The N-Y-T heard N-S-A said
  pause the work" no longer outruns them: the NYT did report it (Reuters says so), and Reuters reports the pause.
  The slip's spacing goes back to rc1's (inset 48 px, gaps 16 and 9). Decisions 39 had tightened it only to fit
  the fourth line.
- **The news check** (M6, the brief's three items, Dec 8):
  - **A disclosure:** no lab or agency has named the findings. The NYT reported on Dec 7, citing people familiar, a
    "serious mathematical attack" on elliptic-curve cryptography (via The Block, Dec 8, saved). Its severity isn't
    determined, and one source says it affects only a weaker version of the standard. On stage, the brief's rule
    holds: no note says any algorithm or curve is broken, and none is contradicted, since every note says the
    statements name no algorithm. The human's call: one dated line in the description, tagged REPORTED
    (UNCONFIRMED).
  - **The contractor rule:** not published (above).
  - **Bitcoin's proposals:** nine Bitcoin developers' Dec 3 statement targets draft post-quantum signature
    proposals by the end of January 2027. No proposal has been posted. Nothing on screen depends on it.
- **The patch** (decisions 41): the main video's frames 250–980 (the planning-chat card), 3265–3514 (V2f), 6060–6809
  (B7) and 7310–8377 (the end cards), and the "migrate" Short's raw render, frames 0–249 (B7), then its sound fades
  as before. The widespread Short opens on V2g, with V2f's page turned past edge-on (hidden). The telephone Short
  shows none of these. Both stay rc1.
- **`METADATA.md`:** the WHAT HAPPENED list is as of Dec 8, with a Dec 6 Reuters line and the Dec 7 NYT line. The
  checklist, file names and intervention count are updated.

## 43. 2026-12-08 — The thumbnails (the human's request)

- **Context:** human interventions 30 ("Yes, render them"), after `METADATA.md`'s three options.
- **How:** `remotion/src/thumbs/`, its own entry point, so the release renders' bundle (`remotion/src/index.ts`) never
  includes it; the patch run (production log 43) was rendering while they were made. Each thumbnail is a frame of the
  edit, frozen (`<Freeze>`), framed with the Stage's base view as the Shorts' are (decisions 36) or cropped, with one
  printed card over it (the end cards' `Sheet`, the programme's paper and type). Settings in `config/thumbnails.json`.
  The compositions are the edit's length, since Remotion clamps a frame to its composition's duration, `Freeze`'s too;
  the first pass, a frame long, rendered frame 0 three times (`log/render_logs/thumbnails.out`).
- **A:** the Act II chorus, frame 3880, the Shorts' framing; "(NOT) IMMEDIATE / AND WIDESPREAD".
- **B:** the Act I chorus, frame 2368, framed closer and below the bedsheet's words, which then read "It would crack
  RSA! It can break RSA! The keys will fall!" (no thumbnail word may say anything is broken); the "might?" slip, the
  "WILL!" banner; "HOW A RUMOUR / LOSES ITS HEDGES".
- **C:** the final chorus, frame 6960, cropped to the programme's F3 page (OFFICIAL STATEMENT) and the company; "NO
  NAME.".
- **Checked:** no logo; the faces are the generated cast, which the human's frame check covered (human interventions
  30); no word says anything is broken. A is suggested; the human picks at upload.

## 44. 2026-12-08 — The repository on the programme's cover; the series card; a longer rc2

- **Context:** human interventions 31.
- **The programme's cover** (`config/look.json` `playbill.cover_foot`, `Playbill.tsx`): two lines at its foot,
  "Notes, sources and the production log:" and "github.com/Derivative-Work/not-immediate-and-widespread". The cover
  is up from the song's start (0:25.8, frame 773) until the first note's page has turned (frame 985), about 7 s. The
  title block moves up to make room. The easel sign was the other title, but it is in nearly every frame (a full
  render) and too small for a 55-character address. A printed card held up first was the agent's suggestion, which the
  human's clarification replaced.
- **The series card** (`config/endcards.json` `series`, `EndCards.tsx`): after the errata slip, as Ration Your RAM's
  last card: "DERIVATIVE WORK", then "youtube.com/@DerivativeWork" and "github.com/Derivative-Work". It is a printed
  card on the same table, above the middle, for 5 s. That is YouTube's shortest end screen, so its elements can sit on
  the table below the card and leave the errata slip clear. The end cards' 2 s fade, with the mix, moves to it.
- **The errata slip** holds 22.04 s (was 22), so the cut to the series card falls on the instrumental's beat at
  37.29 s (librosa, 136 bpm, as production log 28 found for the cut to the slip).
- **Length:** the video is 8,529 frames, 4:44.3, 151 frames longer. The mix runs to 429.8 s, so the instrumental
  plays on under the new card.
- **rc2:**
  - `scripts/render_patch.py --frames=8529`: the last stretch runs on to the new end. The sound is the composition's
    own, rendered by Remotion and encoded AAC 320 kbit/s as the release renders', since rc1's is shorter and fades
    at the old end.
  - The stretches: 250–1230 (the planning-chat card's highlight and the cover; it replaces the 250–980 piece, now in
    `archive/renders/patch/`), V2f's and B7's (already rendered), and 7310 to the end.
  - The Shorts don't change: none shows the cover or the end cards. The "migrate" Short is patched for B7 only
    (decisions 42).
- **`METADATA.md`:** the length, the end screen (over the series card, the last 5 s) and the release candidates.

## 45. 2026-12-08 — The documentation made consistent for publishing

- **Context:** human interventions 32.
- **Checked:**
  - **The logs:** every numbered entry, in sequence: decisions 1–45, production log 1–43, human interventions 1–32,
    AI changes 1–8. Every reference to an entry, in the docs, configs and code, names one that exists.
  - **Paths:** every path the docs, configs and code cite exists in git or in `MANIFEST.sha256`. The rest name sibling
    projects' scripts, or files `scripts/stage_public.py` makes.
  - **Generated files:** they match their sources. `scripts/surtitles_check.py`: 39 cards, 46 quotes, 0 problems.
    `srt.py`, `shorts_srt.py`, `sources.py` and `audit_prompt.py` leave their outputs unchanged.
  - **Privacy:**
    - **Secrets:** no secret, key or session token in any tracked file. The two token-shaped strings in the Suno
      captures are hCaptcha challenges.
    - **Personal details:** the creator's private address appears nowhere, and the commits use a GitHub address. The
      creator's name appears where the series has it: the copyright lines, the briefs' bylines and the planning
      chat's share. The machine's paths are in the render logs, as in the published siblings.
- **Fixed:**
  - **`README.md`:**
    - **The status,** now December 8: M0–M5 done; release day, with rc2 and the Shorts; the upload open.
    - **The stages:** the release-day page saves; the music's post-filter, as the human chose for the credit
      (human interventions 29); the sync checks; the cover's address; the highlighted refusal; the series' card.
    - **The release renders:** `scripts/render_final.sh` and `render_patch.py`, in place of a draft command.
    - **Credits:** the series' line.
  - **`docs/plan.md`:**
    - **The M4 gate,** marked answered, with each answer in the human's words. Its question 6, the programme over
      the push-ins' corner, is answered with the cut.
    - **M5** marked passed.
    - **A release section:** what's done, and the human's steps.
    - **History lines:** notes that the placeholders are filled and the series' card follows the slip.
  - **The REPORTED tier:** `CLAUDE.md`'s and `docs/surtitle_sources.md`'s tier keys gain it. It has been used since
    the first notes (production log 13), and `surtitles_check.py`, the README and `docs/sources.md` already list it.
    `CLAUDE.md` also marks the brief's Claude Doc as private (`docs/brief.md` is its mirror).
  - **`METADATA.md`:**
    - **The music credit:** the "credits" that name the post-filter are the description's. The credits page on screen
      says "Suno v6, the song and its instrumental".
    - **Chapters:** the shortest is Verse the Third, 26 s, not the pre-show.
    - **After upload:** set the video as the repository's website.
  - **`LICENSE-media.md`:** it said the cited statements and reports were "cited, not reproduced", and it put all of
    `docs/` under CC BY-NC-SA. The cited pages' saved copies in `docs/sources/` are now excluded: they belong to
    their publishers and are kept so every quote can be checked against the page as it stood.
  - **`docs/sources.md`:** its page copies are dated Dec 7, or Dec 8 for the release-day check
    (`scripts/sources.py`).
  - **`remotion/src/Edit.tsx`'s header:** the series' card is named in it.
- **For the human, before the repository is public:** the history also holds two kinds of material that aren't the
  production's:
  - **The cited pages' saved copies:** 75 files in `docs/sources/`, including full-text news articles. The series'
    published siblings commit none.
  - **The raw network responses in the Suno captures** (`docs/suno*/resp_*.json`, `page.html`): Suno's feature
    flags, with about 20 Suno staff email addresses as their owners, and its bot-detection and billing responses.
- Taking either out of the public repository means removing it from the history before it is published. That is
  the human's call.

## 46. 2026-12-08 — Correction to decisions 45: the Suno captures' raw responses were never committed

- **Wrong in decisions 45:** its second item for the human, and the hCaptcha line, describe files that aren't in the
  repository. `.gitignore` keeps `docs/suno*/resp_*.json` and `page.html` out of git. The Suno files tracked are
  `clip.json`, `lyrics.txt` and `page.txt` for each take. No tracked file, and no file in any past commit, holds a
  Suno staff address (`git grep` over every revision).
- **Left for the human:** the cited pages' saved copies, 74 files plus `index.json` in `docs/sources/`, all in the
  history. By kind:
  - 23 news reports;
  - 13 X posts;
  - 12 lab and company pages;
  - 15 government pages and Federal Register searches;
  - 11 others (Aaronson's blog, a forum, a paper, Wikipedia).

## 47. 2026-12-08 — The saved copies stay; publishers can ask for a takedown

- **Context:** human interventions 33.
- **Kept:** the saved copies of the cited pages in `docs/sources/` stay in the repository and its history, so the fact
  check can be done against each page as it stood. The NYT's Dec 3 report of the NSA's request is no longer in its
  article, which records no correction (decisions 39).
- **The note,** in the human's address, in four places:
  - `LICENSE-media.md` (the cited pages are their publishers' and aren't under its licence);
  - the README's Licences;
  - `docs/sources.md`'s header (`scripts/sources.py`), the list the description links;
  - a new `docs/sources/README.md`, which GitHub shows under the folder's listing.

  Each gives the reason for keeping the copies, and says a publisher who wants a copy taken down can email
  derivative-work@albertarmea.com or open an issue on GitHub. The human handles the requests.
- **Unchanged:** the copies themselves, and `scripts/surtitles_check.py`'s result (39 cards, 46 quotes, 0 problems).

## 48. 2026-12-08 — Five clickbait-adjacent titles, each with a thumbnail

- **Context:** human interventions 35. The video is up (human interventions 34); a title and thumbnail can be changed
  after upload.
- **Five pairs** (`METADATA.md`: titles 5–9, thumbnails D–H). Each hook is something the video already shows:
  - **E, title 5:** the empty box labelled NOT INCLUDED; "METHODS / NOT INCLUDED." The joint statement of Dec 5 says
    the labs "are not publishing our methods". The title keeps the statement's "some" ("weaknesses in some of the
    cryptography").
  - **D, title 6:** the planning chat's highlighted reply, "I can't do this one. My draft got stopped partway…";
    "NO REASON / GIVEN.", the pre-show's words.
  - **H, title 7:** the understudy slip; "CLAUDE SAT / THIS ONE OUT."
  - **F, title 8:** the final chorus under "The NSA says act right now"; "NOT IMMEDIATE. / BUT HURRY." The title sets
    the two Dec 2 phrases side by side, verbatim.
  - **G, title 9:** the NYT placard and its bedsheet line; "REPORTED, / THEN GONE." (note V2f).
- **Rules kept:**
  - **Words:** no word says or asks whether anything is broken. Quotation marks hold only verbatim words. "Not
    immediate" on F's card shortens "not … immediate and widespread", as the video's title does, without quotation
    marks.
  - **The stopped draft:** D, H and title 6 say Claude's reply and that no reason was given, and stop there.
  - **People and logos:** no person is named. The faces are the generated cast, covered by the human's frame check
    (human interventions 30). The NYT is plain text on the placard, as in the video.
  - **Made in code:** every word.
  - **G and title 9** say the NYT reported the request, not that it happened (REPORTED (UNCONFIRMED)). They hold
    only while V2f does.
- **Left out:**
  - **The Bitcoin blackboard ("50 GRAND K"):** a price in a thumbnail reads as a trading hook. It would also make the
    music generator's refusal, and the lyric's change around it, the hook.
  - **The "$860 billion … to break one key" estimate:** a RUMOUR, and it says "break".
  - **The Act I bedsheet's "It's in P now!":** the rumour, as said.
  - **The quantum-stocks line:** it names a person and a market move.
  - **The NYT's Dec 7 report:** it names a kind of cryptography, and is in the description's WHAT HAPPENED only (the
    human's call).
- **Suggested:** E with title 5. It is the most clickable of the five that needs no caveat: it names no one, nothing
  in it can age, and the words are the statement's.
- **Reframed once:** D's first crop cut the chat card at both sides; it now shows the whole card. The first render is
  in `archive/thumbnails/`.

## 49. 2026-12-08 — E2: thumbnail E remade for phones

- **Context:** human interventions 36. On a phone, the home feed shows a thumbnail about 360 px wide, and search and
  suggestions about 168. At those sizes E's card ("METHODS / NOT INCLUDED.", 42 px type) and the box's own label
  can't be read.
- **What changed from E:**
  - **The moment:** the same chorus at frame 2220, a beat with more in it: the soloist arms out, mid-note, the company's
    arms up. It comes before the WILL! banner. The "might?" and "would" slips hang there, under the top card.
  - **Closer:** view [1460, 860, 2.4], so the soloist and the box fill the frame.
  - **Three words, twice as large:** THE METHODS: across the top (84 px), and NOT / INCLUDED (52 px) on the box's
    face, the box's own words, larger. They're printed in the production's red, the end cards' placeholder red, on
    the company's paper.
  - **The open flaps stay in view,** so the box still reads as an empty box. The first try covered it whole
    (`archive/thumbnails/`).
  - **The bottom-right corner** is left clear, since YouTube shows the video's length there.
  - **A slight grade** (brightness and contrast 1.08, saturation 1.2). The hall's light is dim at thumbnail size; the
    grade changes no content.
- **Checked:** at 360 and 168 px wide (`review/m6/thumbnail_E2.jpg`), THE METHODS: reads at both, NOT INCLUDED at
  360. The rules are as in decisions 48: the words are the statement's ("not publishing our methods") and the
  prop's, no person is named, and no word says anything is broken.
- **The component:** `remotion/src/thumbs/ThumbRoot.tsx` now takes more cards ('cards', with an optional 'ink') and a
  'grade'. A–H render as before, since none sets either.
- **Suggested now:** E2, with title 5, or with title 2, so the title doesn't repeat the cards. This supersedes the
  suggestion in decisions 48.

## 50. 2026-12-08 — The v1.0 release: what it holds, what it leaves out, and a draft

- **Context:** human interventions 37. The series' other songs each have a v1.0 GitHub release of their repository,
  built by `scripts/release.sh` with `docs/release_notes.md` (Effective Immediately's and Ration Your RAM's are the
  latest; All Systems Operational's and Share the Shares' before them): the upload files, their captions and
  thumbnails, and the audio and generated takes that git doesn't hold, in tars under GitHub's 2 GiB limit per file,
  with SHA256SUMS.
- **The same here:**
  - **The upload files:** the main video (rc2, the file uploaded) and the three Shorts ("migrate" rc2, the others
    rc1), renamed without their rc tags, with their SRTs, named after the video rather than the working name.
  - **All nine thumbnails,** as Ration Your RAM's release carries its four options: none is set on YouTube yet.
  - **`inputs-suno.tar`:** the take and its instrumental cover, as downloaded and as post-filtered, and the take's
    eleven stems. The post-filtered audio stays, as in Effective Immediately's release: it is the human's processing.
  - **`inputs-mix.tar`:** the human's mix and two of its three stems.
  - **`takes.tar`:** all of `assets/gen/`.
- **Left out:**
  - **The sound-effects stem** (`audio/stems/human/SFX.aif`). It carries the two Pixabay effects, and
    `LICENSE-media.md` says they're part of the mix and not offered on their own; a stem of them would offer them
    nearly so. The licence now says the release leaves it out. The mix itself, with the effects in it, is in.
  - **The cited pages' raw dumps and the four lattice papers.** They are the publishers' and Anthropic's, and git
    already holds each page's visible text, which is what the fact check uses (decisions 47); `.gitignore` keeps them
    out of git too.
  - **The listening clips** (`audio/check/`, cut from the song by logged ffmpeg commands), the replaced release
    candidates, the drafts and tests, and the rejected renders. Siblings leave these out as well.
- **A draft, not published:** the repository is still private, the Shorts aren't up, and the B7 recheck could still
  patch the "migrate" Short. The draft holds every file; the human publishes it once the repository is public.
  `METADATA.md`'s checklist and the plan say so, and how to swap a patched Short in.
