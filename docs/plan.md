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
| M1 | Stills | The hall plate once (stage, short sagging red curtain, bedsheet surtitle screen, foreground heads from behind); then the four flats and the props, every sign and label blank; takes with contact sheets | Pick takes | FLUX.2 [dev] |
| M2 | Section composites | One still per section: plate + flat + cast, the plate locked so the frame never moves | Approve the four composites | FLUX.2 [dev] |
| M3 | Motion | An img2vid pass per composite, sized to its shots (`timing/map.json`); loops for the stagehands, messengers and company; the blackouts; the fallback (stills with Remotion sway, bob, slide) for any chorus that fails | Pick clips | LTX-2.3 |
| M4 | Assembly in Remotion | Cuts on the map, blackouts, push-ins, the surtitles keystoned into the bedsheet, all words in code (easel sign, placards, board, scroll, price tags), the camcorder look, the pre-show announcement, the program insert and errata slip | Approve the cut | No |
| M5 | Checks | Copy-check every quote against its primary page; the frame check (no real person, no logo); the audit prompt ready for the human to run in other labs' apps | Resolve every flag; the third-model audit | No |
| M6 | Release day | Recheck the news (a disclosure, the contractor rule, Bitcoin Core's proposals); update the last surtitles and the program insert | Release | No |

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
- **On-screen text:** the surtitles only, besides the set's own words; lyrics in an SRT (decisions 11).
- **Licences** confirmed. **M1 on the GPU now:** "This is the highest priority project."

<details><summary>The questions as asked</summary>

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
