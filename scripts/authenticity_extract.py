#!/usr/bin/env python3
"""Extract checkable details from a drafted chapter into an authenticity worksheet.

usage: python3 scripts/authenticity_extract.py books/<slug> <chapter-number>

Writes review/authenticity/ch-NN.worksheet.csv with one row per detail:
  kind, text, context, domain_guess, register_match, verdict (blank), note (blank)
register_match lists fact IDs, glossary terms or place sheets whose text contains the detail.
The script finds candidates; Claude (and the author) judge them. Unmatched details need research or a fix.
"""
import csv
import glob
import os
import re
import sys

from common import book_path, read_csv

RANKS = r"(?:General|Lieutenant General|Major General|Brigadier General|Colonel|Lieutenant Colonel|Major|Captain|Lieutenant|Sergeant|Admiral|Vice Admiral|Rear Admiral|Commander|Ensign|Chief|Director|Deputy Director|Secretary|Undersecretary|Senator|Ambassador|Agent|Special Agent|Dr\.|Professor)"
UNITS = r"(?:km|kilometers?|kilometres?|miles?|mi|meters?|metres?|m|feet|ft|yards?|knots?|kts|mph|km/h|kg|kilograms?|pounds?|lbs?|tons?|tonnes?|kilotons?|megatons?|kt|Mt|degrees?|°[CF]?|percent|%|hours?|minutes?|seconds?|days?|weeks?|months?|years?|Hz|kHz|MHz|GHz|watts?|kW|MW|GW|volts?|rounds?|calibre|caliber|mm)"
PATTERNS = [
    ("acronym", r"\b[A-Z][A-Z0-9&/\-]{1,9}s?\b", "jargon"),
    ("rank_or_title", rf"\b{RANKS}\s+[A-Z][a-z]+", "institutions"),
    ("number_unit", rf"\b\d[\d,\.]*\s?{UNITS}\b", "logistics"),
    ("clock_time", r"\b(?:[01]?\d|2[0-3])[:.]?[0-5]\d\s?(?:hours|hrs|a\.m\.|p\.m\.|am|pm)?\b(?=[\s,\.])", "logistics"),
    ("date_or_year", r"\b(?:1[6-9]\d\d|20\d\d)\b|\b(?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{1,2}\b", "period"),
    ("proper_noun", r"(?<![\.\!\?\u201c\"]\s)(?<![\u201c\"\n])(?<!^)\b[A-Z][a-z\u2019']+(?:[\s\-][A-Z][a-z]+)*\b", "geography"),
]
STOP_ACRONYMS = {"I", "A", "OK", "TV", "US", "AM", "PM"}
STOP_WORDS = {"I", "The", "A", "An", "He", "She", "It", "They", "We", "You", "His", "Her", "Their", "Mr", "Mrs", "Ms",
              "This", "That", "There", "What", "When", "Then", "But", "And", "If", "In", "On", "At", "No", "Yes", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday", "Chapter"}


def load_register(book):
    r = os.path.join(book, "research")
    entries = []
    for f in read_csv(os.path.join(r, "facts.csv")):
        entries.append((f["id"], (f.get("claim") or "") + " " + (f.get("notes") or ""), f.get("domain") or ""))
    for g in read_csv(os.path.join(r, "glossary.csv")):
        entries.append(("glossary:" + (g.get("term") or ""), " ".join(g.values()), g.get("domain") or "jargon"))
    for p in glob.glob(os.path.join(r, "places", "*.md")) + glob.glob(os.path.join(r, "procedures", "*.md")):
        entries.append((os.path.relpath(p, r), open(p, encoding="utf-8").read(), "geography" if "places" in p else "procedure"))
    return entries


def main(argv):
    book = book_path(argv)
    if len(argv) < 2 or not argv[1].isdigit():
        sys.exit("usage: authenticity_extract.py books/<slug> <chapter-number>")
    n = int(argv[1])
    matches = glob.glob(os.path.join(book, "draft", f"ch-{n:02d}*.md")) + glob.glob(os.path.join(book, "draft", f"ch-{n}.md"))
    if not matches:
        sys.exit(f"no draft/ch-{n:02d}.md in {book}")
    text = open(matches[0], encoding="utf-8").read()
    text = re.sub(r"^---\n.*?\n---\n", "", text, flags=re.S)
    register = load_register(book)
    cast = set()
    for cp in glob.glob(os.path.join(book, "characters", "*.md")):
        head = open(cp, encoding="utf-8").readline().lstrip("# ").split("\u2014")[0]
        cast.update(w for w in re.findall(r"[A-Z][a-z]+", head))
    seen, rows = set(), []
    for kind, pat, domain in PATTERNS:
        for m in re.finditer(pat, text, flags=re.M):
            t = m.group(0).strip()
            if kind == "acronym" and (t in STOP_ACRONYMS or len(t) < 2):
                continue
            base = re.sub(r"[\u2019']s$", "", t)
            if kind == "proper_noun" and (base.split()[0] in STOP_WORDS or all(w in cast for w in base.split())):
                continue
            key = (kind, t.lower())
            if key in seen:
                continue
            seen.add(key)
            a, b = max(0, m.start() - 60), min(len(text), m.end() + 60)
            ctx = " ".join(text[a:b].split())
            hits = [eid for eid, body, _ in register if t.lower() in body.lower()]
            rows.append({"kind": kind, "text": t, "context": ctx, "domain_guess": domain,
                         "register_match": ";".join(hits[:5]), "verdict": "", "note": ""})
    out_dir = os.path.join(book, "review", "authenticity")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, f"ch-{n:02d}.worksheet.csv")
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else ["kind", "text"])
        w.writeheader()
        w.writerows(rows)
    matched = sum(1 for r in rows if r["register_match"])
    print(f"# Authenticity worksheet: chapter {n}\n")
    print(f"Details extracted: {len(rows)}   Matched to register: {matched}   Unmatched: {len(rows) - matched}")
    by_kind = {}
    for r in rows:
        by_kind[r["kind"]] = by_kind.get(r["kind"], 0) + 1
    print("By kind: " + ", ".join(f"{k} {v}" for k, v in by_kind.items()))
    print(f"Worksheet: {out}")
    print("\nThe script only finds candidates. Also read the chapter for uncapitalised details it cannot")
    print("catch: actions and procedures, clothing and gear, physical feats, injuries, dialogue register.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
