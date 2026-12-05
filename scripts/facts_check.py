#!/usr/bin/env python3
"""Check the research and authenticity register for consistency.

usage: python3 scripts/facts_check.py books/<slug>
"""
import os
import re
import sys

from common import DOMAINS, STATUSES, Report, book_path, read_csv, split_ids


def main(argv):
    book = book_path(argv)
    rep = Report(f"Facts check: {book}")
    r = os.path.join(book, "research")
    facts = read_csv(os.path.join(r, "facts.csv"))
    sources = {s["id"]: s for s in read_csv(os.path.join(r, "sources.csv"))}
    scenes = {s["id"] for s in read_csv(os.path.join(book, "outline", "scenes.csv"))}
    xpath = os.path.join(r, "extrapolations.md")
    xids = set(re.findall(r"^## (X-\d+)", open(xpath, encoding="utf-8").read(), re.M)) if os.path.exists(xpath) else set()
    if not facts:
        rep.error("research/facts.csv is missing or empty")
        return rep.print()
    by_domain, by_status, unused = {}, {}, []
    for f in facts:
        fid = f.get("id") or "?"
        d, st = (f.get("domain") or "").strip(), (f.get("status") or "").strip()
        by_domain[d] = by_domain.get(d, 0) + 1
        by_status[st] = by_status.get(st, 0) + 1
        if d not in DOMAINS:
            rep.error(f"{fid}: domain '{d}' not one of {', '.join(DOMAINS)}")
        if st not in STATUSES:
            rep.error(f"{fid}: status '{st}' not one of {', '.join(STATUSES)}")
        srcs = split_ids(f.get("source_ids"))
        for s in srcs:
            if sources and s not in sources:
                rep.error(f"{fid}: source {s} not in sources.csv")
        tiers = [int(sources[s]["tier"]) for s in srcs if s in sources and (sources[s].get("tier") or "").isdigit()]
        if st == "established" and not any(t <= 2 for t in tiers):
            rep.error(f"{fid}: established fact needs a tier 1-2 source (has tiers {tiers or 'none'})")
        if st == "contested" and not srcs:
            rep.error(f"{fid}: contested fact needs sources for each side")
        if st in ("established", "contested") and tiers and min(tiers) >= 4:
            rep.error(f"{fid}: only tier 4-5 sources; that supports belief, not fact")
        if st == "extrapolation":
            x = (f.get("extrapolation_id") or "").strip()
            if not x:
                rep.error(f"{fid}: extrapolation without extrapolation_id")
            elif x not in xids:
                rep.error(f"{fid}: {x} has no entry in extrapolations.md")
        used = split_ids(f.get("scenes"))
        for s in used:
            if scenes and s not in scenes:
                rep.error(f"{fid}: scene {s} not in scenes.csv")
        if not used:
            unused.append(fid)
            if (f.get("load_bearing") or "").lower() == "yes" and scenes:
                rep.warn(f"{fid}: load-bearing but no scene uses it")
        if st in ("established", "contested") and not (f.get("last_verified") or "").strip():
            rep.warn(f"{fid}: never verified (last_verified empty)")
    for sid, s in sources.items():
        if not (s.get("tier") or "").isdigit():
            rep.error(f"{sid}: tier missing")
    rep.note(f"Facts: {len(facts)}   Sources: {len(sources)}   Extrapolation entries: {len(xids)}")
    rep.note("By status: " + ", ".join(f"{k or '?'} {v}" for k, v in sorted(by_status.items())))
    rep.note("By domain: " + ", ".join(f"{k or '?'} {v}" for k, v in sorted(by_domain.items())))
    missing = [d for d in DOMAINS if d not in by_domain]
    if missing:
        rep.note("Domains with no facts yet (confirm n/a or research them): " + ", ".join(missing))
    if unused:
        rep.note(f"Unused facts (stay out of the manuscript): {', '.join(unused[:30])}{' ...' if len(unused) > 30 else ''}")
    return rep.print()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
