"""Checks config/surtitles.json: every quote is found verbatim (grep -F semantics) in its saved page in docs/sources/,
every quotation inside a card's own words ('say', 'credit') is found in one of the card's pages (or a file in
'also_in'), every card's lines exist in timing/map.json, and every tier is one of the brief's. Prints the cards with
their times, and the ones waiting on the human (gate) or on release day.
Usage: .venv/bin/python -I scripts/surtitles_check.py
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CARDS = json.load(open(ROOT / "config/surtitles.json"))["cards"]
LINES = {l["key"]: l for l in json.load(open(ROOT / "timing/map.json"))["lines"]}
TIERS = {"RUMOUR", "REPORTED (UNCONFIRMED)", "REPORTED", "OFFICIAL STATEMENT", "PUBLISHED", "VERIFIED"}
QUOTED = re.compile(r"[“\"]([^”\"]+)[”\"]")
bad = 0
for c in CARDS:
    probs = []
    texts = {}
    for q in c.get("quotes", []):
        f = ROOT / "docs/sources" / q["file"]
        texts[f] = f.read_text() if f.exists() else ""
        if not f.exists():
            probs.append(f"missing file {q['file']}")
        elif q["q"] not in texts[f]:
            probs.append(f"not verbatim in {q['file']}: {q['q'][:60]}")
    for extra in c.get("also_in", []):
        texts[ROOT / extra] = (ROOT / extra).read_text()
    for field in ("say", "credit"):
        for m in QUOTED.findall(c.get(field, "")):
            if not any(m in t for t in texts.values()):
                probs.append(f"quotation in {field} not found in the card's pages: {m[:60]}")
    for g in c.get("gloss", []):   # the production's own words (decisions 29): no quotation marks at all
        if any(ch in g["term"] + g["means"] for ch in "\"“”‘"):
            probs.append(f"quotation mark in gloss: {g['term']}")
    for k in (c["from"], c["to"]):
        if k not in LINES:
            probs.append(f"no line {k}")
    if c["tier"] not in TIERS:
        probs.append(f"tier {c['tier']}")
    for w in c.get("redact", []):
        if w not in " ".join(q["q"] for q in c["quotes"]).split():
            probs.append(f"redact word not in quote: {w}")
    a, b = LINES.get(c["from"], {}).get("start", 0), LINES.get(c["to"], {}).get("end", 0)
    flags = " ".join(x for x in (f"gate {c['gate']}" if c.get("gate") else "", "release day" if c.get("release_day") else "",
                                 "optional" if c.get("optional") else "") if x)
    print(f"{c['id']:5} {c['shot']:5} {a:6.2f}–{b:6.2f} {c['tier']:24} {flags}")
    for p in probs:
        print(f"      PROBLEM: {p}")
    bad += len(probs)
print(f"{len(CARDS)} cards, {sum(len(c.get('quotes', [])) for c in CARDS)} quotes; {bad} problems")
sys.exit(1 if bad else 0)
