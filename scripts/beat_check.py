#!/usr/bin/env python3
"""Check beat positions against Save the Cat targets.

usage: python3 scripts/beat_check.py books/<slug> [--hero NAME]

Position source, in order of preference:
  1. drafted chapters (draft/ch-NN.md word counts) when beats name scenes and scenes.csv maps scenes to chapters
  2. scenes.csv target_words (planned position of the beat's scene)
  3. the "Planned %" column in outline/beats.md
"""
import glob
import os
import re
import sys

from common import Report, book_path, md_tables, read_csv, word_count, field

KEY_BEATS = ["Catalyst", "Break into 2", "Midpoint", "All Is Lost", "Break into 3", "Finale"]
# beats where the hero's own choice must cause the turn (catalyst and all-is-lost may happen TO the hero)
HERO_DECIDES = ["Break into 2", "Midpoint", "Break into 3", "Finale"]
TOL = 5.0  # percentage points


def parse_target(t):
    nums = [float(x) for x in re.findall(r"\d+(?:\.\d+)?", t or "")]
    if not nums:
        return None
    return (min(nums), max(nums))


def hero_name(book):
    for p in glob.glob(os.path.join(book, "characters", "*.md")):
        first = open(p, encoding="utf-8").readline()
        if "protagonist" in first.lower():
            return first.lstrip("# ").split("—")[0].split(" - ")[0].strip()
    return ""


def main(argv):
    book = book_path(argv)
    hero = argv[argv.index("--hero") + 1] if "--hero" in argv else hero_name(book)
    rep = Report(f"Beat check: {book}")
    tables = md_tables(os.path.join(book, "outline", "beats.md"))
    beats = next((t for t in tables if t and "Beat" in t[0] and "Target %" in t[0]), None)
    if not beats:
        rep.error("outline/beats.md has no beat table with 'Beat' and 'Target %' columns")
        return rep.print()

    scenes = read_csv(os.path.join(book, "outline", "scenes.csv"))
    order = [s["id"] for s in scenes]
    # planned positions from target_words
    planned_pos = {}
    total_t = sum(int(s.get("target_words") or 0) for s in scenes)
    if total_t:
        run = 0
        for s in scenes:
            planned_pos[s["id"]] = 100.0 * run / total_t
            run += int(s.get("target_words") or 0)
    # drafted positions from chapter word counts
    chapters = sorted(glob.glob(os.path.join(book, "draft", "ch-*.md")))
    ch_words = {}
    for p in chapters:
        n = int(re.search(r"ch-(\d+)", p).group(1))
        ch_words[n] = word_count(open(p, encoding="utf-8").read())
    total_d = sum(ch_words.values())
    ch_start, run = {}, 0
    for n in sorted(ch_words):
        ch_start[n] = 100.0 * run / total_d if total_d else 0
        run += ch_words[n]
    scene_ch = {s["id"]: int(s["chapter"]) for s in scenes if (s.get("chapter") or "").isdigit()}
    if total_d and not set(scene_ch.values()) <= set(ch_words):
        total_d = 0  # draft incomplete: measure against the plan instead

    target_len = field(os.path.join(book, "promise.md"), "target_length_words")
    if total_d:
        rep.note(f"Drafted words: {total_d:,} in {len(ch_words)} chapters (target {target_len or 'unset'})")
    elif total_t:
        rep.note(f"Planned words (scenes.csv): {total_t:,} (target {target_len or 'unset'})")
    rep.note(f"Hero: {hero or 'unknown (mark the protagonist file header with — protagonist, or pass --hero)'}\n")
    rep.note("| Beat | Target % | Position % | Source | Decider | Result |")
    rep.note("|---|---|---|---|---|---|")
    for b in beats:
        name = b.get("Beat", "")
        tgt = parse_target(b.get("Target %"))
        scene = (b.get("Scene") or "").split(";")[0].strip()
        pos, src = None, ""
        if scene and total_d and scene in scene_ch and scene_ch[scene] in ch_start:
            ch = scene_ch[scene]
            same = [s for s in scenes if s.get("chapter") == str(ch)]
            planned = [int(s.get("target_words") or 0) for s in same]
            before = sum(p for s, p in zip(same, planned) if order.index(s["id"]) < order.index(scene))
            frac = before / sum(planned) if sum(planned) else 0
            pos, src = ch_start[ch] + frac * 100.0 * ch_words[ch] / total_d, f"draft ch {ch}"
        elif scene and scene in planned_pos:
            pos, src = planned_pos[scene], f"plan {scene}"
        elif parse_target(b.get("Planned %")):
            pos, src = parse_target(b.get("Planned %"))[0], "beats.md"
        decider = b.get("Decider", "")
        result = "n/a"
        if tgt and pos is not None:
            lo, hi = tgt
            if lo - TOL <= pos <= hi + TOL:
                result = "ok"
            else:
                result = f"off by {min(abs(pos - lo), abs(pos - hi)):.0f} pts"
                (rep.error if name in KEY_BEATS else rep.warn)(f"{name} at {pos:.0f}% (target {b.get('Target %')})")
        elif name in KEY_BEATS:
            rep.warn(f"{name}: no position yet")
        if name in HERO_DECIDES:
            if not decider:
                rep.warn(f"{name}: decider not set")
            elif hero and hero.lower() not in decider.lower():
                rep.error(f"{name}: decided by {decider}, not the hero ({hero})")
        ptxt = f"{pos:.0f}" if pos is not None else "-"
        rep.note(f"| {name} | {b.get('Target %')} | {ptxt} | {src or '-'} | {decider or '-'} | {result} |")
    return rep.print()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
