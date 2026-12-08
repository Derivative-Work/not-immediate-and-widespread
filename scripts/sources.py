"""docs/sources.md: every factual claim on screen, with the pages to check it against (the human's review; after
Effective Immediately's scripts/sources.py, same author, MIT).

The programme's notes come from config/surtitles.json in the order the programme turns its pages (remotion
Surtitles.tsx windows(), mirrored below), each quote linked to the page it was copied from (docs/sources/index.json)
and to its saved copy in docs/sources/. The pre-show cards, the props' words and the end cards come from their configs,
so the list matches what renders. What the configs don't hold, the pages behind a note's own words and the checks made
on them, is in EXTRA and the lists below, taken from docs/surtitle_sources.md (production log 11). Re-run after any of
those change.
Usage: .venv/bin/python -I scripts/sources.py
"""
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
cfg = lambda p: json.loads((ROOT / p).read_text())  # noqa: E731
CARDS = cfg("config/surtitles.json")["cards"]
INDEX = cfg("docs/sources/index.json")
LINES = {ln["key"]: ln for ln in cfg("timing/map.json")["lines"]}
LOOK = cfg("config/look.json")
ANN = cfg("config/announcement.json")
END = cfg("config/endcards.json")
PRE_S = math.floor(LOOK["audio"]["song_at_s"] * 30 + 0.5) / 30  # the video time of song 0 (config.ts PRE_F)

# Per card: the pages behind its own words ('say', the credit) beyond its quotes, and what was checked.
EXTRA = {
    "V1a": ([], "The comment replies to a reader and went viral; it didn't start the rumour (V1a2, the Act 1 chorus). "
            "Aaronson has since struck it through on the page and added a note (A1c); quoted in full since the M5 "
            "audits (decisions 33)."),
    "A1c": ([], "Aaronson's addition to comment #23. The page gives it no date; comment #88 (Nov 30, 5:33 pm) quotes "
            "an article that describes it, so it was there by then."),
    "V1b": (["saweis_2026-09-19_rsa896", "wikipedia_rsa_numbers", "mersenneforum_2026-11-12_rsa270"],
            "p × q = N checked for all three, RSA-896 from Weis's page, RSA-260 and RSA-270 from Wikipedia's factors. "
            "RSA-270's who and when rest on Wikipedia; the forum post it cites is behind a bot check."),
    "V1c": (["anthropic_lattice_papers", "cirg_statement_1", "x_anthropicai_2026-11-30_lattice_papers"],
            "541 pages = 283 + 114 + 95 + 49 (`pdfinfo` on the four PDFs). Nov 16 is CIRG's date and covers its "
            "members (\"several of us\"); Anthropic's post says drafts went to outside cryptographers and the US "
            "government, with no date."),
    "V1d": (["anthropic_formal_math_lattices"],
            "The guessed title's SHA-256 equals the hash Hoskinson posted (checked by the production). The released title adds "
            "\"Galactic\" and also drops \"of small rank over power-of-two cyclotomic rings\"."),
    "V1g": (["guardian_2026-11-28_could_ai_break_encryption"],
            "Both quoted pieces are timestamped after Anthropic's post (6:01 PM ET). The Guardian's pre-release piece "
            "(Nov 28) doesn't mention ML-KEM. No report merging the lattice papers with the RSA rumour was found, "
            "and the card says so (the M5 audits, decisions 33)."),
    "A1a": (["x_xenoimpulse_2026-11-21", "kingy_2026-11-22_factoring_rumor"],
            "The original is on a protected account and can't be viewed; the words are as Alex Thorn quoted them. "
            "Secondary only."),
    "A1e": (["fortune_musk_rsa_rumor"], "Musk's post has no full stop; Fortune adds one inside its quotation marks."),
    "V2a": ([], "The NSA's sentence pairs the discoveries with existing quantum concerns; the card carries all of it."),
    "V2b": (["openai_2026-12-02_joint_statement_pqc", "guardian_2026-12-03_joint_statement",
             "axios_2026-12-03_eight_firms"],
            "Dec 3 coverage lists eight firms, without Meta; both labs' pages now list nine. Anthropic's page shows "
            "dateModified 2026-12-03T23:14Z; when Meta was added isn't known beyond that."),
    "V2c": (["google_blog_chrome_p256"], "The notice recommends replacements; it names no algorithm as broken."),
    "V2d": (["google_blog_chrome_p256"], "The distrust date (P-256 CA keys, March 15, 2027) is in the CCADB notice and "
            "Google's post. Chrome gives a reason (the quote) but no specific finding."),
    "V2e": (["decrypt_ft_rsa2048", "bitcoinmagazine_nyt_pause"],
            "The FT's page is behind a bot check, so the card has no quotation marks: its words are as Decrypt and "
            "Bitcoin Magazine report them."),
    "V2f": (["bitcoinmagazine_nyt_pause", "cryptobriefing_cost_estimates", "cnbc_reuters_2026-12-06_nsa_ai_cryptography"],
            "Secondary only. The NYT's article (https://www.nytimes.com/2026/12/03/us/cybersecurity-encryption-ai-nsa.html) "
            "loaded blank here; on Dec 8 the human found it no longer reports the pause request or the restricted-team "
            "line, and shows no correction or change log (human interventions 28). Bitcoin Magazine reports both parts; "
            "Crypto Briefing only the small team. Until then the card quoted the line, from Bitcoin Magazine, and said "
            "the research \"is now\" restricted where the report says the NSA wanted it so (decisions 39). Reuters (Dec 6, "
            "on CNBC; found in the release-day news check, human interventions 30) reports the NYT's account (\"The "
            "New York Times reported on Thursday that the pauses at OpenAI and Anthropic were implemented at the behest "
            "of the NSA.\") and, from two people familiar, a pause at Google too; the card quotes its line (decisions "
            "42). The NSA, Anthropic and Google didn't respond to Reuters; OpenAI pointed to the Dec 5 statement, which "
            "doesn't mention a pause. Nothing archived here from any of them addresses it."),
    "V2g": (["decrypt_ft_rsa2048"], "The Record and the FT (via Decrypt) give different lead-ins; the card quotes only "
            "the words both share. REPORTED: the CTO's words to journalists, known only through the press, not an "
            "NCSC statement (OFFICIAL STATEMENT until the M5 audits, decisions 33)."),
    "V3a": ([], "The production note: human interventions 1 (Suno's refusal, as the "
            "planning chat records it) and the brief."),
    "V3b": (["cryptobriefing_glassnode_9b"], "Glassnode's own channel; Crypto Briefing reports the same figure. "
            "Realized losses are on-chain sales below cost, not money leaving the market; no page in the programme "
            "sources the lyric's \"outflows\"."),
    "V3c": (["incrypted_roberts_denial"], "Godel Terminal was co-founded by Shkreli (Incrypted; the Community Note on "
            "his post), so its \"sources\" are his own."),
    "V3d": (["incrypted_roberts_denial"], "Roberts's post is his own, not a company statement. Aaronson relays the "
            "billion (\"Apparently\") and cites no data."),
    "V3e": (["cryptobriefing_2026-12-04_bunz_12m"], "Bünz's own post isn't archived; secondary only. The attack itself "
            "is a rumour; the figure is a cost estimate for it. Guillemet's premise (V3f) shows the rumour's link "
            "to the labs: \"if the NSA's mystery result is a 2^(n/3) attack on ECC\". No lab or agency has named "
            "the findings."),
    "V3f": ([], "The attack itself is a rumour; the figures are Guillemet's estimates of its cost under two models."),
    "B1": (["joint_statement_openai_2026-12-05"], "The same statement is on OpenAI's site."),
    "B6": (["eo14412_fr_2026-06-25", "omb_m-26-15"],
           "The 2030 and 2031 dates cover high-value assets and high-impact systems, not National Security Systems. "
           "The TLS 1.3 date traces to EO 14306, through M-26-15."),
    "B7": (["eo14412_fr_2026-06-25", "federalregister_2026-12-08_public_inspection", "federalregister_2026-12-08_public_inspection_0945et",
            "federalregister_2026-12-08_search_far_since_nov1", "federalregister_2026-12-08_search_post-quantum",
            "federalregister_2026-12-08_search_cryptography_since_dec1"],
           "180 days from June 22, 2026 is Dec 19. §6(c): \"to require covered contractors to comply by December 31, "
           "2030, with NIST’s FIPS, including all applicable FIPS incorporating PQC compliant algorithms\"; the card "
           "says so rather than a migration date (ChatGPT's M5 finding 8). The rule wasn't in the Federal Register or "
           "its public inspection list on Dec 7 or on Dec 8 (release day, M6; the Dec 7 searches are kept in "
           "docs/sources/)."),
    "F2": (["eo14412_fr_2026-06-25", "therecord_2026-12-03_uk_ncsc"],
           "The Record: \"The NCSC has not revised its timetable\". No document found that changes EO 14412's dates."),
    "F3": ([], "The statement names no algorithm, key size or protocol."),
}

SECTIONS = [("Verse 1", "Verse 1"), ("Act 1 chorus", "Act 1 chorus: the rumour chain"), ("Verse 2", "Verse 2"),
            ("Act 2 chorus", "Act 2 chorus"), ("Verse 3", "Verse 3"), ("Bridge", "Bridge"),
            ("Final chorus", "Final chorus")]


def windows(cards):
    """remotion/src/components/Surtitles.tsx windows(): cards on the same lines share them in turn."""
    raw = [(c, LINES[c["from"]]["start"], LINES[c["to"]]["end"]) for c in cards]
    groups = {}
    for w in raw:
        groups.setdefault((w[1], w[2]), []).append(w)
    split = []
    for g in groups.values():
        for i, (c, s, e) in enumerate(g):
            d = (e - s) / len(g)
            split.append((c, s + i * d))
    return sorted(split, key=lambda w: w[1])


def link(stem):
    e = INDEX[stem]
    host = e["url"].split("/")[2].removeprefix("www.")
    saved = (f"`docs/sources/{stem}/`" if (ROOT / "docs/sources" / stem).is_dir()
             else f"`docs/sources/{stem}.txt`" if (ROOT / f"docs/sources/{stem}.txt").exists() else "not saved")
    return f"<{e['url']}> ({host}; saved: {saved}{'; ' + e['note'] if e.get('note') else ''})"


def at(song_s):
    t = song_s - LOOK["playbill"]["lead_s"] + PRE_S
    return f"{int(t // 60)}:{int(t % 60):02d}"


def card_block(n, c, start):
    sung = " / ".join(dict.fromkeys(LINES[k]["text"] for k in (c["from"], c["to"])))
    head = f"{n}. **{c['id']}** · {c['shot']} · {at(start)} · **{c['tier']}**" if n else \
        f"- **{c['id']}** · {c['shot']} · **{c['tier']}** · *not shown (optional; the edit leaves it out)*"
    out = [head, f"   - Sung: “{sung}”", f"   - Credit printed: {c['credit']}"]
    for q in c.get("quotes", []):
        out.append(f"   - “{q['q']}”  \n     {link(q['file'][:-4])}")
    extra, note = EXTRA.get(c["id"], ([], ""))
    if c.get("say"):
        out.append(f"   - The production's words, not a quote: {c['say']}")
    quoted = {q["file"][:-4] for q in c.get("quotes", [])}
    for stem in extra:
        if stem not in quoted:
            out.append(f"   - Also: {link(stem)}")
    for g in c.get("gloss", []):
        out.append(f"   - Explained (the production's words): **{g['term']}:** {g['means']}")
    if note:
        out.append(f"   - Note: {note}")
    return out


def main():
    md = ["# Sources to fact-check against", "",
          "Generated by `scripts/sources.py` from the configs that render the video, so it matches what is on screen. "
          "Every factual claim, with the pages to check it against. Open each page; don't rely on search snippets "
          "(brief, cautions). The research behind them, with what couldn't be verified and where the brief or the "
          "lyric disagrees with the pages, is in [`surtitle_sources.md`](surtitle_sources.md).", "",
          "**Compiled by Claude (Anthropic). Anthropic is a party to this story:** its researchers are among the "
          "discoverers, it co-signed the Dec 5 statement and it published the lattice papers. Check its claims, and "
          "the notes that quote it, against the pages rather than against this list.", "",
          "- **Quotes** (inside quotation marks) are verbatim from the linked page. Each was copied from the page's "
          "saved copy in `docs/sources/` (saved Dec 7, 2026, production log 11; the release-day check's on Dec 8, decisions 42), and `scripts/surtitles_check.py` "
          "finds every one there.",
          "- **The saved copies** are their publishers', kept so the fact check can be done against each page as it "
          "stood: published pages have changed without notice or a correction (note V2f). A publisher who wants one "
          "taken down can email derivative-work@albertarmea.com or open an issue: https://github.com/Derivative-Work/not-immediate-and-widespread/issues",
          "- **Tiers**, never rounded up: RUMOUR · REPORTED (UNCONFIRMED) · REPORTED · OFFICIAL STATEMENT · PUBLISHED · "
          "VERIFIED. VERIFIED means the production checked it itself (the factors, the hash).",
          f"- **Times** are the video's (m:ss), when the programme in the front row turns to the note; the song starts "
          f"at {int(PRE_S // 60)}:{int(PRE_S % 60):02d}.",
          "", "## The programme's notes", "",
          "The surtitles on the bedsheet are the lyric, as sung. The notes are printed in the programme held up in the "
          "front row, one page per note."]
    shown = [c for c in CARDS if not c.get("optional")]
    order = {c["id"]: (i + 1, s) for i, (c, s) in enumerate(windows(shown))}
    for key, title in SECTIONS:
        md += ["", f"### {title}", ""]
        in_sec = [c for c in CARDS if c["from"].split("|")[0] == key]
        for c in sorted((c for c in in_sec if c["id"] in order), key=lambda c: order[c["id"]][0]):
            md += card_block(order[c["id"]][0], c, order[c["id"]][1])
        for c in (c for c in in_sec if c["id"] not in order):
            md += card_block(0, c, 0)

    md += ["", "## The pre-show", "",
           f"- **The easel sign:** {' / '.join(LOOK['easel']['lines'])}. The company is invented; no claim.",
           "- **The announcement** (the Stage Manager, the human's recording): what is spoken is in the subtitles "
           "(`config/announcement.json` 'spoken', from a transcript of the recording). It makes the same statements as "
           "the understudy slip below.",
           f"- **The understudy slip** ({ANN['cards'][0]['from']}–{ANN['cards'][0]['to']} s of the mix): "
           f"“{ANN['understudy']['text']}”  \n  The production's own record: the planning chat "
           "(<https://claude.ai/share/619d6772-0ad6-4479-a0fc-03e7dbd979b8>, saved in "
           "[`docs/planning_chat/`](planning_chat/)) and human interventions 1. The stop gave no reason, and the slip "
           "says only that.",
           f"- **The planning chat card** ({ANN['cards'][1]['from']}–{ANN['cards'][1]['to']} s): the user's request "
           "and Claude's reply, verbatim from the same chat (messages 21 and 22), set in the company's type.",
           "", "## Words on props and placards", "",
           "Every word on stage is set in code (the generated boards are blank). Each sits under the note it belongs "
           "to; none says an algorithm, curve or key size is broken.", "",
           "| Where | What it says | Note it sits under | What it stands for |", "| --- | --- | --- | --- |"]
    PROPS = cfg("config/props.json")["props"]
    words = lambda p: (" ".join(PROPS[p].get("tag", {}).get("lines", [])) or " ".join(  # noqa: E731
        w["text"] for w in PROPS[p].get("words", []) if "text" in w)).replace("- ", "-")
    rows = [
        ("ST04–ST05, a cardboard box", words("box"), "V1c–V1g", "The quantum computer the lattice results assume: not included."),
        ("ST05, slip, sheet, poster, banner",
         " → ".join(words(p) for p in ("note_might", "note_would", "note_can", "banner_will")),
         "A1a–A1e", "The rumour chain's words as sung, the hedge falling off at each step. All RUMOUR."),
        ("ST08–ST11, the old padlock's tag", words("rsa3072"), "V2c", "Chrome's interim option: RSA with a modulus of at least 3072 bits."),
        ("ST08–ST11, the big padlock", "P-384", "V2c, V2d", "Chrome's other interim option."),
        ("ST09, the messengers' placards", "FT · NYT", "V2e, V2f", "Who reported (plain text, no mastheads)."),
        ("ST13–ST14, the chalkboard", "50 GRAND, struck through, K", "V3a", "The lyric's change after Suno refused \"fifty grand\"."),
        ("ST14, the placard", "DENIED, on two lines (DEN / IED)", "V3d", "Roberts's denial."),
        ("ST14, two price tags", f"{words('tag_12m')} · {words('tag_860bn')}", "V3e, V3f", "The two cost estimates for a rumoured attack."),
        ("ST15–ST16, the scroll", words("scroll_lab"), "B6, B7", "The US deadlines (EO 14412, M-26-15)."),
    ]
    md += [f"| {a} | {b} | {c} | {d} |" for a, b, c, d in rows]

    P, E = END["programme"], END["errata"]
    md += ["", "## The end cards", "",
           "**The credits page** (statements about the video, not claims): " + " ".join(P["lines"]) + " "
           + " ".join(P["foot"]), "",
           "**The errata slip**, line by line:", ""]
    ERRATA = [  # (pages, note) per line, in the slip's order
        (["joint_statement_anthropic_2026-12-05", "anthropic_formal_math_lattices"], ""),
        ([], "The production's statement about Claude: every page it used is in this list. (Until the M5 audits it "
         "read \"It knows nothing about the undisclosed findings beyond public reporting\", which nothing can check; "
         "decisions 33.)"),
        (["saweis_2026-09-19_rsa896", "rudich_rousseau_subexp_factoring", "anthropic_formal_math_eth"],
         "RSA-896: Stephen A. Weis (Anthropic), with Claude. The subexponential factoring proof: Isaac Rudich and "
         "Louis-Martin Rousseau (Polytechnique Montréal), a Lean proof that one deterministic machine factors in time "
         "N^o(1), whose README says \"The ideas and the Lean code were generated by AI (Claude, Anthropic)\" and \"The "
         "algorithm is galactic\" (repository created Oct 28, 2026). The ETH preprint: \"A 2^o(n) Time Algorithm for "
         "3-SAT\", by Claude (Anthropic), which refutes the Exponential Time Hypothesis; dated Oct 26, 2026, in "
         "Anthropic's formal-math repository from Oct 27. Each is unrefereed; the factoring proof builds on the "
         "preprint."),
        (["tomshardware_2026-06_nsa_anthropic_engineers"], "REPORTED (UNCONFIRMED): Tom's Hardware, June 5, 2026, "
         "citing the FT (not archived: bot check) and \"people familiar with the arrangement\"; about offensive cyber "
         "operations, not cryptography. The human kept it as unconfirmed reporting, attributed (human interventions 23)."),
        (["ccadb_chrome_p256_notice", "google_blog_chrome_p256", "google_research_2026-11-25_integer_factorization",
          "google_research_2026-11-25_cogentic_papers", "x_mixy1_2026-11-30_title_guess"],
         "Google's factoring paper: \"Unconditional Integer Factorization in Time L_N[1/3, O(1)]\", posted by Google "
         "Research on Nov 25, 2026, generated by Cogentic (a harness built at Google Research and Google DeepMind) on Gemini 4, with a Lean "
         "formalization announced and not yet released. Unrefereed. Gemini's part in the title: Debono credits \"my "
         "close friend gemini\". Google Research posted a second factoring paper the same day: \"Unconditional "
         "Deterministic Subexponential Integer Factoring and Quadratic Nonresidue Construction\" (its folder's own "
         "page isn't archived)."),
        (["joint_statement_anthropic_2026-12-05"], ""),
        (["joint_statement_anthropic_2026-12-05", "anthropic_2026-12-02_joint_statement_pqc"],
         "The M5 audits, verbatim: log/audits/2026-12-07_m5_chatgpt.md, _copilot.md and _gemini.md (Gemini without web "
         "access)."),
        (["anthropic_2026-12-02_joint_statement_pqc", "openai_2026-12-02_joint_statement_pqc"],
         "The creator's own statement, and the Dec 2 statement's nine signatories, Microsoft among them: the same text "
         "on both labs' pages, which asks organizations \"to accelerate the migration as soon as possible\". Dec 3 "
         "reports said eight, without Meta (V2b)."),
        ([], "The production's record: the planning chat and human interventions 1. No reason was given for the stop."),
        ([], "Human interventions 1; Suno's refusal as the planning chat records it."),
        (["anthropic_2026-12-02_joint_statement_pqc", "ccadb_chrome_p256_notice", "guardian_2026-11-30_explainer"],
         "The lyric's three known errors: V2b, V2d and V1g, found by Claude and the M5 audits (decisions 33). For a "
         "while there was a fourth, V2f (human interventions 28, decisions 39); Reuters' Dec 6 report bears the line "
         "out (human interventions 30, decisions 42)."),
    ]
    items = [i for s in E["sections"] for i in s["items"]]
    assert len(items) == len(ERRATA), "the errata slip changed: update ERRATA in scripts/sources.py"
    for i, (item, (pages, note)) in enumerate(zip(items, ERRATA), 1):
        md.append(f"{i}. {item}")
        md += [f"   - {link(p)}" for p in pages]
        if note:
            md.append(f"   - {note}")

    md += ["", "## Not claims", "",
           "The Much Hedging Amateur Operatic Society, its hall, cast and one-night run are invented, as are the "
           "Herald, the messengers and the chorus. The generated set dressing (the windmill, the ministry, the "
           "exchange board, the lab) stands for no real place, and no real person appears on stage. The cardboard "
           "planet is the lyric's \"Galactic\" (V1d). The lyric itself is satire; its claims are checked through the "
           "notes above, never on their own.", ""]
    (ROOT / "docs/sources.md").write_text("\n".join(md))
    print(f"docs/sources.md: {len(order)} notes shown, {len(CARDS) - len(order)} not shown, "
          f"{sum(len(c.get('quotes', [])) for c in CARDS)} quotes, {len(items)} errata lines")


if __name__ == "__main__":
    main()
