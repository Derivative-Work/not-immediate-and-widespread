<!-- Plain-text mirror of the Claude Doc https://claude.ai/artifact/HthDMTLjWPZz7as77uBDxN (doc 88c9eed6-4aa7-4f60-a563-7977b147ac4b, one tab, body c75d67d1-231c, rev 14), read with the docs tools on 2026-12-07 and transcribed by hand (the read's raw XML isn't kept). Made in the planning chat (message 24) as the writing brief for Gemini's v2 after Claude's own draft was stopped (message 22). The doc is the source of truth. -->

# Sitting On It: Lyric Brief for v2

2026-12-06 · Albert Armea

## Ground rules

Gemini or the creator writes v2. This brief fixes the facts, the meter and the quotes, so every line can be checked against a source.

- **Writer:** Gemini or the creator. Claude only researches and audits, because Anthropic is a party to the story.
- **Target:** the institutional language. That means the unnamed companies, "some" cryptography and the weight carried by "immediate and widespread". It doesn't mean the decision to withhold details: coordinated disclosure is defensible, and the NYT reports (unconfirmed) that the NSA asked for the quiet.
- **No guessing:** no line names an algorithm, curve or key size as broken. "256-bit curves" is Filippo Valsorda's reading of the NSA advisory, and others dispute it. It belongs on a labeled card, if anywhere.
- **Quotation marks only around verbatim words.** Paraphrase sits outside quotes.
- **Who can be sung:** statements by institutions can be. Identifiable individuals (Aaronson, Prince, Roberts, Joyce, Shkreli, Valsorda) go on cards, unless the creator approves an exception as he did for Did Not Sign Up's hook.
- **No trading signals:** the satire aims at institutions and incentives. No line should read as advice about Bitcoin or quantum stocks.

## Form and meter

The model is the patter song: a fast, even 16-syllable line ending in a three-syllable rhyme, with a chorus that sings the soloist's last lines back.

- **The line:** iambic octameter, 16 syllables, ending on a triple rhyme. The pattern is "I am the very model of a modern Major-General" (1879, public domain): `da-DUM da-DUM da-DUM da-DUM da-DUM da-DUM da-DUM-da-da`, with the last three syllables as the rhyme (GEN-er-al / MIN-er-al).
- **Rhyme scheme:** AABB couplets sharing the triple rhyme. A 14-syllable line with a stressed ending is fine to close a stanza.
- **The chorus echo carries the game of Telephone.**
  - **Act 1 (the rumor):** after each stanza, the chorus repeats the soloist's last couplet, changing one word toward a bigger claim each time. Follow the documented chain: might be close (Nov 21), is in P now (Nov 23), labs sitting on it (Nov 24), would crack RSA (Nov 25), can break RSA (Nov 25). Sing it as paraphrase; the real posts go on cards.
  - **Act 2 (the officials):** the echo repeats the officials' words exactly. The joke is that nothing changes.
- **Pace:** each verse runs faster than the last, the bridge is the fastest patter, and the outro stops dead.
- **Ending:** Gemini's bright final chord suits the genre. Ending on an unresolved chord (the dominant) is still an option from the earlier genre discussion.

**Rhyme bank** (multisyllable rhymes from the story's own vocabulary):
- analysis / paralysis / cryptanalysis
- disclosure / composure / exposure
- galactic / tactic / prophylactic
- confidential / consequential / existential / essential
- immediate / intermediate
- advisory / supervisory
- post-quantum / want 'em / haunt 'em / daunt 'em
- undisclosed / supposed / proposed / opposed
- Telephone / monotone / microphone
- algorithm / rhythm, and lattices / practices (near rhymes, the kind of cheat the genre allows)

**Style prompt:** describe the sound (Victorian comic operetta patter song, small pit orchestra, crisp diction, accelerating tempo) without naming Gilbert, Sullivan or any opera. The 1879 tunes are public domain, so a take that lands on a famous patter tune isn't a rights problem, but an original melody keeps the song its own. Check it against Sandbox Rhapsody's operatic sound.

## Structure and facts by section

Keep Gemini's order: intro, three verses with a chorus after each of the first two, a bridge, the final chorus, and a spoken outro. These are the facts each part should carry.

**Intro:** the overture as Gemini wrote it.

**Verse 1: the rumor and the paper (Nov 21–30)**
- **Nov 24:** a quantum-computing researcher's blog comment reports many rumors that labs are sitting on Factoring in P, and says he doesn't know how much to credit them. The hedge is the point, because it falls off downstream.
- **Nov 25–29:** the retellings drop the hedge ("would crack RSA", then "can break RSA"), and Musk amplifies an RSA-2048 claim.
- **The backdrop:** RSA-260, RSA-896 and RSA-270 were factored from September to November on GPUs, using the 1990s number field sieve, with AI writing the plumbing. These were records, not demos.
- **Anthropic's part:** it shared drafts on Nov 16 and published on Nov 30, two weeks while the rumor ran. Four papers, 541 pages, and the lead title gained the word "Galactic" between draft and release.
- **What the paper was:** a quantum attack on structured lattices, the math under the new post-quantum standards. Not factoring, and not RSA.
- **The press merged the two.** The Guardian's pre-release framing was that Anthropic could break ML-KEM (verify it directly).

**Chorus:** in the officials' register. Build it on "immediate and widespread", and impute no motive.

**Verse 2: the officials (Dec 2–3)**
- **Dec 2:** the NSA tells national security systems to speed up now and calls the discoveries "a significant threat". The same day, the joint ONCD, NSA and CISA statement says they're not an immediate and widespread threat. Both are true at once, and that's the joke.
- **Eight firms back the guidance:** Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle.
- **The stopgap irony:**
  - The NSA advisory keeps RSA-3072 and P-384 as interim options.
  - Chrome asks CAs replacing P-256 keys to use P-384 or RSA-3072, and Google Trust Services makes its RSA root the default.
  - The rumor said RSA was dead, and the patch includes RSA. Stop there: don't conclude what is broken.
- **Google's specific act:** Chrome stops trusting CA keys that use ECDSA P-256 from Mar 15, 2027. Google gave no reason linking it to the labs.
- **Dec 3, the FT (two sources):** the discoveries came from OpenAI and Anthropic, not the lattice papers, and didn't compromise RSA-2048.
- **Dec 3, the NYT (anonymous sources, unconfirmed):** the NSA asked both labs to pause cryptography research and keep further work to a small team coordinating with the agency. This is the most literal "Sitting On It" beat.
- **Dec 3, the UK:** the NCSC's chief technology officer calls the discovery new and valid and separate from the lattice work, and names no algorithm. The UK keeps its Jan 1, 2031 date, under review.

**Verse 3: the market and the next rumor (Dec 3–5)**
- **Bitcoin:** it fell below $50,000 on Dec 4 (low about $47,468), the first time in two years. Glassnode counts about $9bn in realized losses across Dec 3–4: realized losses, not liquidations. The causes were mixed, including an AI-stock slide, a stronger dollar and ETF outflows.
- **Dec 4, the next rumor:** Shkreli relays a claim (via Godel Terminal) that OpenAI proved P=BQP and told US intelligence. OpenAI's Dan Roberts denies it the same day. Per Aaronson, the claim knocked about $1bn off quantum-computing valuations.
- **The estimates:** for a rumored elliptic-curve attack, they range from upward of $12m per key (Bünz) to about $860bn (Guillemet), a factor of 70,000. That's material for a patter line about vagueness.

**Bridge: the labs speak (Dec 5)**
- **The confession:** Anthropic and OpenAI confirm they are the companies the NSA meant. Their researchers found the weaknesses while testing unreleased models; the statement doesn't say the models found them.
- **The rest of the statement:**
  - The weaknesses are in the math and always existed.
  - They're not an immediate threat to the public.
  - NIST's post-quantum standards are unaffected.
  - The weaknesses are unrelated to the lattice papers.
  - Methods and discovery timelines are withheld.
  - Both labs migrate their own systems in the first half of 2027, and have added safeguards so their models don't help build attacks.
- **Prince:** his "big deal" post was Dec 2, and the "post-AI" line was late November. If used, put them on cards with the right dates.
- **The checklist:** EO 14412 (June 22, 2026) and TLS 1.3 (OMB M-26-15) are real, and the December statements didn't change their dates. The FAR contractor rule is due around Dec 19, so "rewriting vendor contracts" is timely.
- **A counterweight:** former NSA cyber director Rob Joyce says there's no break of RSA (on a card).

**Final chorus:** state the US–UK contrast precisely. The NSA said to act immediately; the UK kept Jan 1, 2031, under review; and the US federal deadlines (EO 14412) are still 2030 and 2031.

**Outro:** Gemini's deadpan stop works. Whether the last word should be something other than "panic" is the creator's call, since the series' line is migrate, don't panic.

## Quote bank

Two verified phrases already scan as full 16-syllable patter lines: the labs' "not publishing" line and the UK's "new and valid" line. The table gives one verbatim phrase per source. For any other wording, copy it from the primary page and recheck it before locking.

| Source | Verbatim | Syllables | Fits the line? | Use |
| --- | --- | --- | --- | --- |
| [Anthropic and OpenAI joint statement](https://www.anthropic.com/news/joint-statement-cryptography), Dec 5 | "not publishing our methods or exact discovery timelines" | 16 | Yes, as a full line | Lyric (institution) |
| UK NCSC CTO Ollie Whitehouse, Dec 3 (via The Record; verify) | "that discovery is new, and that discovery is valid" | 16 | Yes, as a full line with a feminine ending | Creator's call: an official speaking for his agency |
| ONCD, NSA and CISA joint statement, Dec 2 | "do not present an immediate and widespread threat" | 13 | Yes, with three syllables added | Lyric (institution) |
| [NSA press release](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/), Dec 2 | "a significant threat" | 6 | As a fragment | Lyric (institution) |
| Anthropic on the lattice papers, Nov 30 (via [Fortune](https://fortune.com/2026/12/01/elon-musk-rsa-encryption-rumor-anthropic-claude-post-quantum-lattice-cryptography/)) | "dramatically slower than the methods that already exist" | 17 | Nearly: "dramatic'lly" brings it to 16 | Lyric (institution) |
| Anthropic's lead paper title | "Galactic" (its first word) | 3 | Yes | Lyric |
| Matthew Prince (Cloudflare) on X, Dec 2 | "Yes, we were briefed on something. Yes, it's a big deal." | 12 | Needs four more syllables | Card (individual) |
| Dan Roberts (OpenAI) on X, Dec 4 ([Incrypted](https://incrypted.com/en/openai-denied-rumors-of-breakthrough-in-cracking-bitcoin-cryptography/)) | "Can confirm we do not have this result." | 10 | Over half a line | Card (individual) |
| Rob Joyce (former NSA cyber director), LinkedIn, Dec 3 | "There is no break of RSA" | 8 | Half a line | Card (individual) |
| Scott Aaronson, blog comment, Nov 24 | "many, many rumors" | 5 | A fragment | Card (individual) |
| [Filippo Valsorda](https://words.filippo.io/nsa-advisory/), Dec 2 | "likely broken or significantly weaker than we thought" | — | Never in the lyric: it's an inference | Card, labeled as his reading |

## Corrections to v1

Most of v1's dates and figures hold up. What needs fixing is paraphrase in quotation marks, one guessed conclusion, a few wrong words and some lines that don't scan. Beyond these fixes, v1 also lacks the additions in the structure section: Anthropic's two-week hold and "Galactic", Chrome's P-256 move, the FT and NYT reports, Joyce, and the spread of cost estimates.

| v1 line or phrase | Problem | Fix |
| --- | --- | --- |
| "labs could factor prime" | Primes can't be factored | Use the rumor's own phrase, Factoring in P |
| "The G-P-U demos" | They were record factorizations | Call them records |
| "Which turned into R-S-A twenty-forty-eight is out of time" | Too long for v1's 14-syllable line, and the letters bunch up the stresses | Rebuild it on the 16-syllable template |
| Chorus: "ruse" | Asserts deliberate deception, four times | A word that doesn't impute motive ("news" keeps the rhyme) |
| Chorus: quotation marks around "An undisclosed discovery in some math still in use" | Nobody said it | Drop the marks, or use the NSA release's own phrase |
| "cipher" | Wrong term: ciphers like AES aren't at issue | "scheme" or "algorithm" |
| "We cannot name" | They chose not to | "won't" |
| "anything but gay" | Will be heard in the modern sense | Cut |
| "Try thirty-seventy-two-bit R-S-A,' the guidance said" | Paraphrase in quotation marks; the interim option dates from CNSA 1.0 (2015) | State it outside quotes, as continued guidance |
| "top cryptographers all shake their heads in dread" / "two-fifty-six is smoke" | Invented quote; sings an inference as consensus | Cut the conclusion; keep the RSA stopgap irony |
| "The British N-C-S-C said, 'It's valid and it's new'" | Close, but not verbatim | Use the 16-syllable verbatim line, or drop the marks |
| "Nine billion bucks in losses in a frantic two-day rout" | Accurate: Glassnode realized losses, Dec 3–4 | Keep; the card says "realized losses" |
| "I confirm we have no such result" | Not Roberts' wording | His words, "Can confirm we do not have this result", on a card |
| "what had blown the keys away" | Asserts a break | Reword |
| "Our unreleased new models found a weakness" | The statement says researchers found them while testing unreleased models | Match the statement |
| "locking down the models and the code" | The statement mentions restricted access and model security, not code | Match the statement |
| Prince's lines in the Dec 5 bridge | Wrong day (Dec 2; "post-AI" was late November); "It's urgent!" is invented | A card, correctly dated |
| "Executive Order fourteen-four-twelve, T-L-S one-point-three" | The number strings bunch up the stresses | Trim, or move the numbers to a card |
| "migrate—blindly" | Wrenched stress; CNSA 2.0 names its algorithms, so the guidance isn't blind | Rework the rhyme |
| "The UK's keeping twenty-thirty-one, while Uncle Sam's in a rush" | 17 syllables; overstates the contrast | The NSA versus the UK; US federal dates are also 2030 and 2031 |
| "There's no immediate threat at all" | No official said "at all"; the NSA said "a significant threat" | Use the real pair |
| "We'll never name the algorithm, never show the proof" | "Never" overclaims | Not now: methods and timelines withheld |

## Checks before locking

v2 is ready when every box below is ticked. The full source list and disclosure items are in the project notes (`claude/factoring-in-p-notes.md`).

- [ ] Every verbatim quote is copied from its primary page, not from this brief or a news summary.
- [ ] Every line is recounted against the 16-syllable template.
- [ ] No line names an algorithm, curve or key size as broken.
- [ ] No quotation marks sit around paraphrase.
- [ ] Individuals appear only on cards, unless the creator approves an exception.
- [ ] Unconfirmed reports are labeled on their cards: the NYT pause request and the Guardian's framing.
- [ ] The news is rechecked just before release: the discovery may be disclosed, and the FAR contractor rule (due around Dec 19) and Bitcoin Core's post-quantum proposals (end of January) may have landed.
- [ ] A third model (ChatGPT or Copilot) audits v2, checks Claude's audit for pro-Anthropic tilt, and checks Gemini's draft for missing Google items.
- [ ] The disclosure card includes the new item to verify: Anthropic engineers reportedly embedded at the NSA.
- [ ] The style prompt names no composer, opera or song.
