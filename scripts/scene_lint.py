#!/usr/bin/env python3
"""Lint outline/scenes.csv against the scene rubric.

usage: python3 scripts/scene_lint.py books/<slug>
"""
import os
import re
import sys

from common import Report, book_path, field, read_csv, split_ids

REQUIRED = ["chapter", "beat", "pov", "location", "goal", "conflict", "turning_point",
            "crisis", "outcome", "value_start", "value_end"]


def main(argv):
    book = book_path(argv)
    rep = Report(f"Scene lint: {book}")
    path = os.path.join(book, "outline", "scenes.csv")
    scenes = read_csv(path)
    if not scenes:
        rep.error("outline/scenes.csv is missing or empty")
        return rep.print()
    facts = {r["id"] for r in read_csv(os.path.join(book, "research", "facts.csv"))}
    ids, quiet_run = set(), 0
    opened, closed = {}, {}
    for i, s in enumerate(scenes):
        sid = s.get("id") or f"row {i + 2}"
        if sid in ids:
            rep.error(f"{sid}: duplicate id")
        ids.add(sid)
        missing = [f for f in REQUIRED if not (s.get(f) or "").strip()]
        if missing:
            rep.error(f"{sid}: missing {', '.join(missing)}")
        vs, ve = (s.get("value_start") or "").strip().lower(), (s.get("value_end") or "").strip().lower()
        if vs and ve and vs == ve:
            rep.error(f"{sid}: value does not shift ({vs}) — scene does not turn")
        if re.search(r"[;/&]| and ", s.get("pov") or ""):
            rep.error(f"{sid}: more than one POV ({s.get('pov')})")
        nxt = scenes[i + 1] if i + 1 < len(scenes) else None
        if (nxt is None or nxt.get("chapter") != s.get("chapter")) and not (s.get("hook_out") or "").strip():
            rep.warn(f"{sid}: last scene of chapter {s.get('chapter')} has no hook_out")
        if (s.get("villain_pressure") or "").strip():
            quiet_run = 0
        else:
            quiet_run += 1
            if quiet_run == 3:
                rep.warn(f"{sid}: third consecutive scene with no villain pressure")
        for r in split_ids(s.get("research")):
            if facts and r not in facts:
                rep.error(f"{sid}: research id {r} not in research/facts.csv")
        for t in split_ids(s.get("threads_open")):
            opened.setdefault(t, i)
        for t in split_ids(s.get("threads_close")):
            closed.setdefault(t, i)
    for t, i in opened.items():
        if t not in closed:
            rep.warn(f"thread {t} opens in {scenes[i]['id']} and never closes")
        elif closed[t] < i:
            rep.error(f"thread {t} closes before it opens")
    # nesting: threads opened later should close earlier
    pairs = sorted((opened[t], closed[t], t) for t in opened if t in closed)
    for a in range(len(pairs)):
        for b in range(a + 1, len(pairs)):
            oa, ca, ta = pairs[a]
            ob, cb, tb = pairs[b]
            if oa < ob < ca < cb:
                rep.warn(f"threads {ta} and {tb} overlap without nesting (MICE: last opened, first closed)")
    total = sum(int(s.get("target_words") or 0) for s in scenes)
    target = field(os.path.join(book, "promise.md"), "target_length_words")
    target_n = int(re.sub(r"\D", "", target) or 0)
    rep.note(f"Scenes: {len(scenes)}   Chapters: {len({s.get('chapter') for s in scenes})}   Planned words: {total:,}   Target: {target_n:,}")
    if target_n and total and abs(total - target_n) > 0.1 * target_n:
        rep.warn(f"planned words {total:,} differ from target {target_n:,} by more than 10%")
    povs = {}
    for s in scenes:
        povs[s.get("pov") or "?"] = povs.get(s.get("pov") or "?", 0) + int(s.get("target_words") or 0)
    if total:
        rep.note("POV share: " + ", ".join(f"{k} {100 * v / total:.0f}%" for k, v in sorted(povs.items(), key=lambda x: -x[1])))
    return rep.print()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
