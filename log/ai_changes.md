# AI changes

Append-only. Anything the generator changed: words sung differently, sections added or dropped, structure, tempo.

## 1. 2026-12-07 — Take, title, length and ending

- Suno's record titles the take "The Rumor Mill", a phrase from the Act 1 chorus; the brief's working title is
  "Sitting On It" (open item). The record doesn't say whether the human typed the title or Suno filled it in.
- The take runs 220.76 s. The overture before the first word is 7.0 s.
- **The ending isn't one chord.** After "no name" the orchestra halts (209–210 s) and stabs once; "so kindly migrate"
  is spoken over the decay (211.0–212.4 s); then the orchestra plays a coda of about 7 s (212.8–219.9 s) and the
  voice starts the line again ("So kindly mi…", 219.95 s) and the file ends mid-word at 220.76 s. The lyric asks for a
  halt, the spoken line and a "bright, sharp final orchestral chord".
- **Verse 2's stop is there:** the orchestra drops out under the UK line, "That discovery is new, and that discovery
  is valid!" (about 94.0–96.5 s), as the brief's ST10 stages it.

## 2. 2026-12-07 — Lyrics as sung against v5 (draft until the human's listen)

From the WhisperX passes (production log 4); `lyrics/as_sung.txt` marks what needs an ear.

- Every line of v5 is sung, in order, with no section dropped, added or repeated, but for the cut-off repeat of the
  spoken line at the end (entry 1).
- To check: "merged the two into" (heard "merged the tune to"); "It's in P now!" (heard "It's impede now" and "it's
  empty now"); the final chorus's first line, where the ensemble enters about 187 s and the lead about 190.4 s, heard
  three ways.

## 3. 2026-12-07 — No acceleration

- The style prompt asks for "140 BPM accelerating into a breathless finish", the lyric tags for each verse to be faster
  ("Tempo slightly faster", "Faster still", "fastest patter tempo", "accelerating to a breathless finish"), and the
  lyric brief for the same.
- The take holds about 136 bpm throughout (tracked; 129–144 per 8 beats, no trend), and the soloist's patter slows a
  little: a median 4.9 syllables/s in Verse 1, 4.8 in Verse 2, 4.2 in Verse 3 and 4.2 in the Bridge (production log 5).
  So the brief's ST17 "accelerating" has no tempo in the music to follow.

## 4. 2026-12-07 — What LTX-2.3 added to the M3 clips (production log 18–19)

- **People nobody asked for:** without the hall held, passers-by in the hall, exits through it and wipes across the
  lens (batch a, retired). With it held: a man walking across the Exchange's empty floor (ex_a2, ex_b2 at seed 541)
  and, in every retake, a face peeking from the Exchange's right wing (ex_b2 s543 is picked; production log 19);
  small figures crossing the Ministry's right wing (min_a2, e2, f2).
- **Three Messengers** cross in ST09 (min_c2), where the brief and the prompt have two.
- **The sails turn** in mill_e2 (a full turn and back) and mill_g2, as prompted; in the other Mill clips they stay
  still.
- **The Stage Manager's walk-on** (co_sm2, free) ends with the company bowing, as prompted; the ending isn't pinned to
  the composite, so the last frame differs from it (stage diff 20).

## 5. 2026-12-07 — LTX-2.3 adds Messengers (production log 21)

- Asked for two Messengers crossing together ("Exactly two ... they are the only people who enter", min_c3), or for
  the original min_c2 prompt again, LTX put three to five on stage in all nine takes (min_c2 s541–545, min_c3
  s542–545). Asked for one per clip (min_c4, min_c5), the picks have one each.
- The placards LTX draws are blank, as prompted; every word on them is set in code (decisions 11, 19).

## 6. 2026-12-07 — What FLUX.2 and LTX-2.3 added around the padlock swap (production log 22)

- **FLUX.2 (the after state):**
  - In s541 (the pick) it put the middle Official's hands on the big padlock's shackle, as if he held it; the
    prompt has nobody touching it.
  - It painted a second, smaller door around the padlock in s543 and s544.
- **LTX-2.3, the swap (min_swap):**
  - s542 hangs the small padlock back, then has a big one on the chain while the stagehand carries another off.
  - s543 brings on a second man in a green coat; s545 brings stagehands on from the left wing.
  - In s544 (the pick) the big padlock is at the door by frame 109, before the stagehand goes back to the trunk.
    It is hung at 153–175.
- **LTX-2.3, the loops after the swap (ST09–ST11):**
  - People added: a second Messenger (c5p s542, d2p s544), a woman at the right wing (e2p s542, f2p s544), a man
    in grey (d2p s543, e2p s543) and a fourth Official (f2p s542, f2p s543).
  - Messengers left on stage at the last frame: c4p s543 and s544, c5p s544.
  - The picks have none of these.
- **The padlock itself:** LTX lets the face's lightness drift (L 124–176 on one hung padlock) and lets it sway up to
  8 px. The painted word follows both (decisions 20).

## 7. 2026-12-07 — LTX-2.3 on the RSA-3072 dust-off (production log 23)

- **min_swap2**, asked for both ST08 actions by one stagehand (seeds 542–545); no take is usable:
  - **s542:** leaves the small padlock on the chain until about frame 190. The big one then appears hung with
    nobody hanging it.
  - **s543:** brings on extra people, among them a man in a black uniform, two faces blurred at 142, and a figure
    with a white board.
  - **s544:** does the beat. The stagehand holds an old brown iron padlock up high (frames 55–100) and puts it
    back in the trunk. But LTX dresses him as a fourth Official (grey jacket, bowler hat), and no tag shows.
  - **s545:** never takes out an iron padlock, and ends with two big padlocks, one hung and one held up.
- **min_swap3**, the same action spelled out with "dressed all in black" and "only one large padlock" (seeds
  546–549); no take is usable:
  - The stagehand stays in black in all four.
  - The "large blank white card tag" becomes a big white padlock: s547 and s548 hold one up and hang it, and s543
    of min_swap2 had a white board.
  - s546 and s549 show no separate old padlock.
- **For comparison:** min_b2_s541 (the old ST08 loop), where the trunk beat was the second stagehand's only
  action, did it. The stagehand lifts something out at 53, holds it up at 80–107 and puts it back by 160.
- **min_swap4**, the same action with no tag and the stagehand's blacks named (seeds 550–557); no take is usable:
  - In all eight the small padlock stays on the chain to about frame 208. The big one appears at the end with
    nobody hanging it, pulled there by the guided last frame.
  - Several (s550, s552, s553, s554, s555) hold up something dark around 136–172. s555's stagehand has red sleeves.
    s554 brings on a figure in grey trousers who carries the big padlock.
  - s551 and s556 do the swap cleanly but skip the old padlock.
- **In all:** 16 takes on three prompts. Asked for both ST08 actions in one 8.5 s clip, LTX drops the swap's
  mechanics (decisions 23).

## 8. 2026-12-07 — LTX-2.3 on the overture without singing (production log 33)

- **Asked** for a tableau with closed lips and the Herald's closed-lipped smile, from a first frame in which he sings
  open-mouthed (comp_mill). All eight takes start open-mouthed and close it within 20–45 frames.
- **mill_ov (the prompt alone):** s541 has him look down at his feet through the middle, his face mostly hidden. s542
  turns his head aside. s543 keeps his mouth open to about frame 44. s544 shuts it by frame 20.
- **mill_ov_av (with the overture's own sound, A2V):** with the frozen audio latent he sings for more of the clip in
  every seed: s544 throughout, s541 at 144 and 192, s542 and s543 in the first 50 frames and again at the end.
  The prompt's "No one sings, speaks or opens their mouth" was outweighed by the music.
- In every take the Herald's raised arm, lowered, uncovers chorus members standing behind him in the composite.
  No one new enters.
