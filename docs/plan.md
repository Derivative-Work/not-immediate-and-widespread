# Production plan

Milestones from the brief (rev 22), with a human gate at the end of each, and M0 for setup and the shot timings
(decisions 3). The video is one locked camera at the back of a parish hall: a hall plate, four flats, four section
composites, img2vid motion and one Remotion layer (surtitles, camcorder look, push-ins, blackouts, program insert).
Shot IDs (ST01–ST18) never change: inserts take a letter suffix, removals retire their ID. The machine is shared:
GPU and heavy CPU work waits until it is idle (`CLAUDE.md`, memory plan). The news cycle sets the pace (planning chat
message 33).

| # | Milestone | Agent does | Human gate | Needs the GPU |
| --- | --- | --- | --- | --- |
| M0 | Setup and timing (done 2026-12-07: production log 1–7; gate answered, human interventions 5) | Brief and lyric-brief mirrors, planning chat and Suno captures, the take and its 11 stems, audio checks, transcripts, lyrics as sung (draft), the timing map with every shot's span, logs, licences | The open questions below; the lyrics by ear | WhisperX (done; 30 s) |
| M1 | Stills (done 2026-12-07: production log 9–10; picks approved, decisions 16) | The hall plate once (stage, short sagging red curtain, bedsheet surtitle screen, foreground heads from behind); then the four flats and the props, every sign and label blank; takes with contact sheets | Pick takes | FLUX.2 [dev] |
| M2 | Section composites (done 2026-12-07: production log 12, 14, 16; approved, decisions 16) | One still per section: plate + flat + cast, the plate locked so the frame never moves | Approve the four composites | FLUX.2 [dev] |
| M3 | Motion (done 2026-12-07: production log 17–22; gate answered, human interventions 10, decisions 21) | An img2vid pass per composite, sized to its shots (`timing/map.json`); loops for the stagehands, messengers and company; the blackouts; the fallback (stills with Remotion sway, bob, slide) for any chorus that fails | Pick clips | LTX-2.3 |
| M4 | Assembly in Remotion (draft cut r1 2026-12-07: production log 27; the human's mix and the announcement's cards: production log 28; gate answered 2026-12-08: human interventions 30, decisions 42) | Cuts on the map, blackouts, push-ins, the surtitles keystoned into the bedsheet, all words in code (easel sign, placards, board, scroll, price tags), the camcorder look, the pre-show announcement, the program insert and errata slip | Approve the cut | No |
| M5 | Checks (the audit prompt ready 2026-12-07: `docs/audit_prompt.md`, production log 35; three audits in and triaged: `log/audits/2026-12-07_m5_triage.md`, decisions 33; the human's check of the pages Claude couldn't open, 2026-12-08: human interventions 28, decisions 39; the frame check and the findings not taken up, 2026-12-08: human interventions 30; passed, decisions 42) | Copy-check every quote against its primary page (the notes, and the lyric's three quoted lines now on the surtitles: decisions 24); the frame check (no real person, no logo); the audit prompt ready for the human to run in other labs' apps | Resolve every flag; the third-model audit | No |
| M6 | Release day (news rechecked 2026-12-08: decisions 42, production log 43; the release renders: rc1, production log 41; rc2, production log 43; the main video uploaded by the human 2026-12-08, human interventions 34; the rest is the human's: below) | Recheck the news (a disclosure, the contractor rule, Bitcoin Core's proposals); update the last surtitles and the program insert | Release | No |

## The take against the brief (M0)

- **220.76 s**, Suno v6, "The Rumor Mill"; the 11 Suno Studio stems are separations of it (production log 2–3).
- **Every v5 line is sung, in order**; three spots need an ear (question 1). The take holds about 136 bpm and doesn't
  accelerate (AI changes 3).
- **The overture is 7.0 s**, too short for the brief's 30 s announcement (question 3).
- **Blackouts are short:** the music's gaps between sections are 1.2 s (ST06), 2.8 s (ST12) and 1.5 s between Verse 3
  and the Bridge, where the brief has no blackout (questions 5, 6).
- **The ending** is a halt, the spoken line, a 7 s coda, then a cut-off repeat of the line (AI changes 1; question 4).
- **ST10's stop is in the music:** the orchestra drops out under the UK line (94.0–96.5 s).

Shot spans are in `timing/map.json` and production log 5.

## M0 gate (answered 2026-12-07, human interventions 5)

- **Title:** "(Not) Immediate and Widespread" (decisions 5); the repository keeps the working name.
- **Lyrics as sung** are final (`lyrics/as_sung.txt`).
- **The Stage Manager:** the human records both bookends, the pre-show announcement and "so kindly migrate"; a timed
  placeholder and Suno's line stand in until then (decisions 6).
- **The ending:** the agent's trim fades out by 219.90 s for now; the human's trim replaces it (decisions 7).
- **Blackouts:** ST14a added; all three snap with the music (decisions 8, 9).
- **The Much Hedging Amateur Operatic Society**; "usually played by Claude" stands (decisions 10).
- **On-screen text:** ~~the surtitles only, besides the set's own words; lyrics in an SRT (decisions 11).~~
  Replaced: the surtitles carry the lyric and the programme the notes (human interventions 13, decisions 24).
- **Licences** confirmed. **M1 on the GPU now:** "This is the highest priority project."

<details><summary>The M0 questions as asked</summary>

1. **The lyrics by ear** (`lyrics/as_sung.txt`, clips in `audio/check/`): "merged the two into" (37–38 s,
   `v1_merged_two_into_*`); "It's in P now!" (40.9–42.3 s, `act1_in_p_now_*`); the final chorus's first line
   (187–194 s, `final_first_line_*`: the ensemble starts it about 187 s and the lead about 190.4 s).
2. **The title:** "Sitting On It" (the brief's working title), "The Rumor Mill" (Suno's record), "Immediate and
   Widespread" or another.
3. **ST01 and the voices:** the overture is 7 s, so the announcement (about 30 s) plays before the music, over a dark
   hall with house noise, and the curtain opens on the overture (ST02). Who voices the Stage Manager (the brief's open
   item)? In the take, "so kindly migrate" is spoken by the Herald's voice; if the human doesn't re-voice it, the
   agent suggests the Herald steps into the work light for it rather than the Stage Manager.
4. **The ending:** the curtain jams on the coda and the picture fades before the cut-off repeat at 219.95 s (the
   agent's suggestion), or the human trims the audio.
5. **A third blackout, ST14a** (151.2–152.7 s), for the change from the Exchange to the Laboratory, which the shot list
   skips. Or the Laboratory's doors stand in front of the Exchange without a change.
6. **Snap blackouts:** all three are 1.2–2.8 s with the orchestra playing through. The agent suggests snapping to
   black on the last word and back up on the next section's first word, with the torchlit flat swap a glimpse.
7. **The society's name:** "The Much Hedging Amateur Operatic Society" (the hedges that fall off in Act 1). A web
   search found no society or village by that name; the nearest real names are Much Hadham (Hertfordshire) and
   Hedgerley (Buckinghamshire). Or another name, which the agent checks the same way.
8. **"Usually played by Claude":** every one of the 14 earlier projects in `~/Projects` had lyrics drafted by Claude
   (their briefs, READMEs and logs; Sandbox Rhapsody's merged by the human from Claude's drafts). Songs from before
   them (Did Not Sign Up, Three Hours Blues and others) aren't here to count.
9. **Lyric captions:** the surtitles carry the evidence, not the lyric. The agent suggests an SRT of the lyrics for the
   upload and no burned-in lyric captions (Ever Present's rule), so the surtitles are the only words on the bedsheet.
10. **Go-ahead for M1** on the GPU (FLUX.2 [dev] stills, the memory plan in `CLAUDE.md`), once the machine is free.
11. **Licences:** MIT code and CC BY-NC-SA 4.0 media, as in the series (decisions 2).

</details>

## M1 and M2 gate (answered 2026-12-07: decisions 16, human interventions 6)

Sheets: `review/m1/` (the picks framed in red) and `review/m2/` (each composite before and after the lock). The agent
went ahead on provisional picks because this is the highest-priority project; a changed pick is remade with the
composites that use it.

1. **The picks** (`config/picks.json`): the plate v2 s541; the Mill s541, the Ministry s541, the Exchange s542, the
   Laboratory s542; every prop s541; the Herald s542, the Rumour Chorus s541, the Officials s541, the Spokespeople v2
   s541 (two older women; the first takes repeated the Officials' young-man face), the Messengers s541, the
   stagehands s541, the Stage Manager s541. You voice the Stage Manager: keep this figure, or describe the look.
2. **The composites** (`review/m2/`, locked to the plate, decisions 13): the Mill s541, the Ministry v2 s541, the
   Exchange s541, the Laboratory s541, the company s541, and the open stage s541. Two gaps: the Mill has no stagehand
   at the crank (the retakes that had one stood him outside the arch, where the lock cuts him in half), so the agent
   proposes turning the sails in code, faster through Act 1; and the Ministry shows three Officials where the brief
   has 4–6.
3. **The frame:** 16:9 as generated, or a 4:3 camcorder crop at M4 (the stage and bedsheet fit either).
4. **The surtitle sources** (`docs/surtitle_sources.md`, production log 11) contradict the brief or the lyric in
   places. The lyric is final as sung, so the agent proposes fixing the cards, the errata slip and the audit prompt,
   not the song. Each needs your decision, and whether to update the brief (rev 22) to match:
   1. **Eight firms are now nine.** Both live Dec 2 statement pages list nine signatories, Meta included (Anthropic's
      page modified Dec 3, 23:14 UTC); the Dec 3 reports list eight. Proposed card: "eight at first (Dec 3 reports);
      the statement now lists nine, adding Meta". The slip's "one of the eight companies" and the audit prompt's
      stake list need the same fix (Meta also makes models an auditor might be).
   2. **The blog comment didn't start the rumour.** Curran wrote on Nov 25 that it "has persisted for about ten days";
      a commenter on the same blog wrote "factoring is in P now…" on Nov 23. Proposed card: "the Nov 24 blog comment
      that went viral", with Curran's line. Verse 1's "It started … with a quiet comment on a blog" then reads as the
      Herald's version, corrected on the bedsheet.
   3. **No source says the UK's 2031 target is "under review".** The Record: "The NCSC has not revised its
      timetable". Proposed: drop "(under review)" from the final-chorus card and the audit prompt.
   4. **"Immediate and widespread" is the agencies' wording** (ONCD/NSA/CISA, Dec 2), not the labs'; the labs' Dec 5
      words are "aren’t an immediate threat to the public". The cards credit the agencies.
   5. **The NSA's "a significant threat"** covers the discoveries "alongside the existing concerns about quantum
      computing": the card carries the whole sentence.
   6. **"The press still merged the two" has no source.** The Guardian's "break" wording about ML-KEM is timestamped
      after Anthropic's Nov 30 post, and the Guardian kept RSA separate. Options: no card for that line, or the
      Guardian's wording labelled with its time.
   7. **The paper's title** gained "Galactic" and also lost "of small rank over power-of-two cyclotomic rings", a phrase
      that states a limit of the result. This concerns Anthropic, so it's stated plainly: proposed card shows both
      titles.
   8. **The Nov 25 "can break RSA" post wasn't found.** Replace that card with a sourced Nov 25 post (Polymarket's,
      to be archived) or drop it.
   9. **Smaller:** Shkreli's words are "OPENAI DISCLOSES P=BQP TO INTELLIGENCE COMMUNITY, SOURCES" (the "astronomical
      constants" line is Aaronson's paraphrase); Aaronson relays the $1bn ("Apparently"); Roberts' denial is his own
      post, not OpenAI's; the two cost estimates price the same rumoured attack with different cost models, so each
      card gives its assumptions; Chrome did state a reason (urgency), and named no finding; the Bitcoin low was about
      $42K; the TLS 1.3 date comes from EO 14306 via M-26-15; EO 14412's dates cover high-value and high-impact
      systems, not national security systems.
   10. **The slip's embedded-engineers line:** the report (FT via Tom's Hardware, June 2026, unconfirmed) is about
       supporting the NSA's use of Anthropic's Mythos model for offensive cyber operations, not cryptography. Keep it
       with that context and date, or drop it (the brief's open item).

## M3 gate (answered 2026-12-07: human interventions 10, decisions 21)

The draft cut (`renders/m3_draft/…_r2_540p.mp4`, half resolution) has every shot's clips in place, the plate's hall over them,
the curtain, the torchlit blackouts, the work light and the surtitles; the props and every in-world word other than
the easel sign are still to come (M4). Clips: `review/m3/<take>.jpg`; the recipe: decisions 17, production log 18–19.

1. ~~**The clips:** keep the picks (`config/edit.json`), or name shots to retake.~~ **Answered:** keep them.
2. ~~**Three Messengers** cross in ST09 where the brief has two (the third can't be removed without a retake).~~
   **Answered** (human interventions 7): retake for two, then test the words. LTX gave three to five in all nine
   takes of two crossing together, so ST09 is one Messenger per clip, FT then NYT, the words set in code
   (decisions 19, production log 21; `renders/m4_tests/st09_placards.mp4`).
3. ~~**The sails:** LTX turns them in two of the Act 1 chorus clips and not in the others, as if the crank were
   turned in fits. Keep that, or add the code sails throughout (decisions 16)?~~ **Answered:** keep them as they
   are ("the person responsible for turning it forgot halfway through").
4. ~~**The Exchange:** every take adds a face peeking from the right wing (four seeds tried). Keep, or try the code
   fallback (the composite still with Remotion sway) for ST13?~~ **Answered:** keep.
5. ~~**The company's entrance** (decisions 18): the traveller closes on the Laboratory at the end of the bridge and
   opens on the full company at the final chorus. Keep, or try an LTX entrance from the wings?~~ **Answered:** keep.
6. ~~**The push-ins** (ST04, ST08) ease in over 1.2 s and cut back to wide on the next section's first word. Keep the
   cut, or ease out too?~~ **Answered:** keep the cut.

**Done since the draft** (human interventions 8–9): the lock change in ST08 didn't read. ST08 is now a swap clip
from the small padlock to the big cardboard one, which stays: ST09–ST11 are remade from the new state, with P-384
painted on the big padlock (decisions 20, production log 22; `renders/m4_tests/st08_st11_padlock.mp4`).

**ST08's RSA-3072 lock** (human interventions 11–12): LTX couldn't fit the trunk beat into the swap (16 takes on
three prompts). The old iron padlock, tagged RSA-3072, is a prop set in code on the trunk. It appears as the
stagehand's arm comes up out of the trunk (about 77.5 s) and stays through ST11, behind anyone who crosses in
front (decisions 23, production log 23; `renders/m4_tests/st08_st11_padlock_r2.mp4`).

**The surtitles and the programme swap roles** (human interventions 13, decisions 24). The bedsheet projects the
lyric a line at a time. The evidence cards are the notes in the Society's printed programme, held up in the front row
and turned as each card comes up.

**The props on cue** (decisions 25–26, production log 25), set in code over the takes and timed to the lyric through
the edit (`scripts/props.py`):
- **ST04:** the planet, lowered on "Galactic" and hauled up before the chorus.
- **ST04–ST05:** the NOT INCLUDED box, shoved on from the wing.
- **ST05:** the Telephone's four notes reading "might?", "would", "CAN" and the dropped banner "WILL!". The words are
  the agent's, open to the human.
- **ST13–ST14:** the board's "50 ~~GRAND~~ K" (no take has the rub), DENIED on the second Messenger's placard (ST14
  re-timed so it crosses on its line), and the two price tags, lowered beside the Herald.
- **ST15–ST16:** the checklist scroll's "EO 14412 · TLS 1.3 · PQC".
- **Blank:** the P=BQP scroll stays blank (rolled, blurred, half a second).
- **The SRT:** `subtitles/sitting-on-it.en.srt` (`scripts/srt.py`), the same cues and line breaks as the bedsheet,
  on the video's clock.

**The end cards** (decisions 27–28, production log 26): after the hall's fade, under the instrumental, the
programme's credits page (the two slips peeking out) and then the errata slip, on a table, shot from above; 32.6 s,
faded out with the mix. The words are the brief's. The placeholders ([creator], [third model], the auditors'
makers) print in red until the human fills them. (All filled since decisions 34. The series' card follows the
slip since decisions 44: 37.6 s in all.)

**The human's mix** (human interventions 14, decisions 28, production log 28): the Stage Manager's announcement, the
song (cut at the halt for the human's "So kindly migrate"), the applause and the instrumental cover. It replaces the
pre-roll placeholder and the agent's trim. Over the announcement, two printed cards are held up over the hall: the
understudy slip from "A change to tonight's cast", then, from the automated safety check, the planning chat's
request and Claude's reply, word for word. The SRT carries the announcement too.

## M4 gate (answered 2026-12-08: human interventions 30, decisions 42)

The draft cut (`renders/m4_draft/not-immediate_m4_draft_r1_540p.mp4`, half resolution; production log 27) has every prop and word in place, the surtitles
carrying the lyric, the programme carrying the notes, and the end cards. The human's mix and the announcement's
cards come in r2 (production log 28–29).

1. ~~**The cut:** approve it, or name what to change.~~ **Answered:** "Cut is otherwise good".
2. ~~**The Telephone's words** (ST05, decisions 26): "might?", "would", "CAN", then the dropped banner "WILL!", as the
   hedge falls off. Keep them, blank the notes, or give other words.~~ **Answered:** "Telephone words are fine
   as-is".
3. **The credits** (end cards, decisions 27): decided 2026-12-08 (decisions 34): "the creator", and the three
   audits named.
4. **The errata's NSA line:** decided 2026-12-08 (decisions 34): kept as unconfirmed reporting, attributed to the FT
   via Tom's Hardware.
5. ~~**Smaller deviations, already made** (decisions 25): the board's correction is there from the start (no take has
   the rub), the price tags are lowered rather than held, and the P=BQP scroll is blank. Keep them, or ask for a
   retake.~~ **Answered:** "These are fine".
6. ~~**Still open from decisions 24:** in the ST04 and ST08 push-ins the programme covers the stage's bottom-left
   corner. Since decisions 35 the page is larger, so it covers a little more (`review/m4/legibility_phone.jpg`).~~
   **Answered** with the cut: it stays.
7. ~~**The announcement's cards and the end** (decisions 28): the two cards' look and timing, the transcript card's
   9.8 s, the SRT carrying the announcement, and the new credit lines ("The Stage Manager and the sound mix", the
   Pixabay line).~~ **Answered:** "Highlight the actual refusal on the opening cards" (done, decisions 42); the rest
   stands. Later (human interventions 31, decisions 44): the repository's address on the programme's cover, and the
   series' card at the end.

**From the M5 audits** (`log/audits/2026-12-07_m5_triage.md`, decisions 33): ChatGPT and Copilot flag the Telephone's
words (2) as reading like an assertion; Claude suggests no change (every page shown with them is tagged RUMOUR). The
credits (3) now name the three audits. On the NSA line (4) the audits split: Gemini and Copilot say drop it, ChatGPT
says keep it as attributed, unconfirmed reporting; the triage gives a wording the saved page supports. The human
kept it (decisions 34), and had the surtitle set Anthropic's word in full: “Dramatically …”.

**Legibility** (human interventions 23, decisions 35): the programme's notes are set as large as each page allows,
on a larger, flatter, brighter page; the placards' words, the box and the padlock are larger. Proposed for the
final render: 1440p (`--scale`), for sharper type and YouTube's higher bitrate. (Adopted: the release renders are
1440p, production log 41.)

## Release (M6; the main video uploaded 2026-12-08)

- **The news** was rechecked on 2026-12-08 (decisions 42, production log 43): no disclosure; the contractor rule not
  yet published, nor on that morning's public inspection list; nothing on screen depends on Bitcoin's proposals.
- **The release renders:**
  - **Main video:** rc2, 4:44.3 at 2560×1440. It is rc1 with the changed stretches re-rendered and spliced in
    (decisions 41–44, production log 43).
  - **Shorts:** "migrate" is rc2; "widespread" and "telephone" are rc1.
  - **Checks:** all of them frame by frame against their sources, and for sync against the mix.
  - **Sheets:** `review/m6/`.
- **The thumbnails:** three options (decisions 43, `review/m6/thumbnails.jpg`), and five clickbait-adjacent ones,
  each with a title (decisions 48, `review/m6/thumbnails_2.jpg`).
- **The human's steps,** from `METADATA.md`'s checklist:
  1. Make the repository public.
  2. Upload the main video, then the Shorts, with the titles, descriptions and settings there. The main video is up:
     https://youtu.be/cGos3A8bTH8 (human interventions 34).
  3. Pick a thumbnail.
  4. Put the end screen over the series' card.
  5. Add the links, in the README and the Shorts' footer (done for the main video: production log 44), and set the
     video as the repository's website.
  6. Publish the v1.0 release, a draft on GitHub (human interventions 37, decisions 50, production log 47–48;
     `scripts/release.sh`, `docs/release_notes.md`), once the repository is public.

  If the upload is after Dec 8, recheck the contractor rule first.
