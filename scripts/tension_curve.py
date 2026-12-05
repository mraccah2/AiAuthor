#!/usr/bin/env python3
"""Chart the tension curve and enforce the tension gate thresholds (rubrics/T-tension.md).

usage: python3 scripts/tension_curve.py books/<slug> [--mode drafted|planned] [--svg out.svg]

Reads review/tension/scores.csv (one row per scene: ten 0-3 dimensions, skim/stop marks).
Positions come from drafted chapter word counts when available, else scenes.csv target_words, else row order.
"""
import glob
import os
import re
import sys

from common import Report, book_path, read_csv, word_count

DIMS = ["want", "opposition", "stakes", "question", "uncertainty", "irony", "turn", "escalation", "micro", "hook"]
MIN_SCENE, MIN_PAIR, MIN_OPENING, PEAK, OPENING_CHAPTERS = 15, 18, 20, 24, 5


def num(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def main(argv):
    book = book_path(argv)
    mode = argv[argv.index("--mode") + 1] if "--mode" in argv else None
    svg = argv[argv.index("--svg") + 1] if "--svg" in argv else None
    rep = Report(f"Tension curve: {book}" + (f" ({mode})" if mode else ""))
    rows = read_csv(os.path.join(book, "review", "tension", "scores.csv"))
    if mode:
        rows = [r for r in rows if (r.get("mode") or "").strip() == mode]
    if not rows:
        rep.error("no rows in review/tension/scores.csv" + (f" for mode {mode}" if mode else ""))
        return rep.print()
    for r in rows:
        dims = [num(r.get(d)) for d in DIMS]
        bad = [d for d, v in zip(DIMS, dims) if v is None or not 0 <= v <= 3]
        if bad:
            rep.error(f"{r.get('scene')}: missing or out-of-range scores for {', '.join(bad)}")
        r["_total"] = sum(v for v in dims if v is not None)
        given = num(r.get("total"))
        if given is not None and abs(given - r["_total"]) > 0.01:
            rep.warn(f"{r.get('scene')}: total column {given:g} != sum of dimensions {r['_total']:g} (using sum)")

    # positions
    scenes = {s["id"]: s for s in read_csv(os.path.join(book, "outline", "scenes.csv"))}
    ch_words = {}
    for p in glob.glob(os.path.join(book, "draft", "ch-*.md")):
        ch_words[int(re.search(r"ch-(\d+)", p).group(1))] = word_count(open(p, encoding="utf-8").read())
    by_ch = {}
    for r in rows:
        by_ch.setdefault(str(r.get("chapter")), []).append(r)
    if ch_words and all(str(r.get("chapter")).isdigit() and int(r["chapter"]) in ch_words for r in rows):
        # position against the whole drafted book, so a partial review is placed correctly
        total_w, starts, run = sum(ch_words.values()), {}, 0
        for n in sorted(ch_words):
            starts[n], run = run, run + ch_words[n]
        for ch, rs in by_ch.items():
            w = ch_words[int(ch)] / len(rs)
            for k, r in enumerate(rs):
                r["_pos"] = 100.0 * (starts[int(ch)] + w * (k + 0.5)) / total_w
        covered = 100.0 * sum(ch_words[int(c)] for c in by_ch) / total_w
    else:
        weights = []
        for r in rows:
            sc = scenes.get(r.get("scene"), {})
            weights.append(int(sc["target_words"]) if (sc.get("target_words") or "").isdigit() else 1)
        total_w, run = sum(weights), 0
        for r, w in zip(rows, weights):
            r["_pos"] = 100.0 * (run + w / 2) / total_w
            run += w
        covered = 100.0
    rep.note(f"Review covers {covered:.0f}% of the book ({len(rows)} scenes in {len(by_ch)} chapters)\n")

    # chart
    rep.note("| Scene | Ch | Pos % | Score | Curve (0-30) | Flags |")
    rep.note("|---|---|---|---|---|---|")
    for i, r in enumerate(rows):
        t = r["_total"]
        flags = []
        if t < MIN_SCENE:
            flags.append("below 15")
            rep.error(f"{r.get('scene')} (ch {r.get('chapter')}): {t:g}/30, below {MIN_SCENE}")
        if i and t < MIN_PAIR and rows[i - 1]["_total"] < MIN_PAIR:
            flags.append("2 weak in a row")
            rep.error(f"{rows[i - 1].get('scene')} and {r.get('scene')}: two consecutive scenes below {MIN_PAIR}")
        if (r.get("stop") or "").strip():
            flags.append("STOP")
            rep.error(f"{r.get('scene')}: reader would stop here: {r.get('stop')}")
        if (r.get("skim") or "").strip():
            flags.append("skim")
        weak = sorted(DIMS, key=lambda d: num(r.get(d)) or 0)[:3]
        bar = "#" * int(round(t)) + "." * (30 - int(round(t)))
        rep.note(f"| {r.get('scene')} | {r.get('chapter')} | {r['_pos']:.0f} | {t:g} | `{bar}` | {', '.join(flags) or '-'} (weakest: {', '.join(weak)}) |")

    # chapter averages and opening
    rep.note("\nChapter averages:")
    ch_avg = {}
    for ch, rs in by_ch.items():
        ch_avg[ch] = sum(x["_total"] for x in rs) / len(rs)
    ordered = sorted(ch_avg, key=lambda c: (not c.isdigit(), int(c) if c.isdigit() else 0, c))
    rep.note("  " + "  ".join(f"ch{c}:{ch_avg[c]:.1f}" for c in ordered))
    for c in ordered[:OPENING_CHAPTERS]:
        if ch_avg[c] < MIN_OPENING:
            rep.error(f"opening chapter {c} averages {ch_avg[c]:.1f}, below {MIN_OPENING}")
    first = rows[0]
    for d in ("want", "opposition", "question"):
        if (num(first.get(d)) or 0) < 2:
            rep.error(f"first scene scores {num(first.get(d)) or 0:g} on {d}; page one needs at least 2")

    # flat stretches: every fully reviewed 10% window needs a peak
    lo_pos = min(r["_pos"] for r in rows)
    hi_pos = max(r["_pos"] for r in rows)
    for start in (range(0, 100, 10) if len(rows) >= 6 else []):
        if start < lo_pos - 5 or start + 10 > hi_pos + 5:
            continue  # window not fully covered by this review
        win = [r for r in rows if start <= r["_pos"] < start + 10]
        if win and max(r["_total"] for r in win) < PEAK:
            rep.error(f"flat stretch {start}-{start + 10}% of the book: no scene at {PEAK}+ (max {max(r['_total'] for r in win):g})")
    if covered >= 90 and len(rows) >= 6:
        thirds = [[r["_total"] for r in rows if lo <= r["_pos"] < hi] for lo, hi in ((0, 25), (25, 75), (75, 101))]
        avgs = [sum(t) / len(t) if t else 0 for t in thirds]
        rep.note(f"Act averages (0-25 / 25-75 / 75-100%): {avgs[0]:.1f} / {avgs[1]:.1f} / {avgs[2]:.1f}")
        if not (avgs[0] <= avgs[1] <= avgs[2]):
            rep.warn("act averages do not rise from act to act")
    else:
        rep.note("(partial review: act-to-act check needs the whole book)")

    # dimension profile
    prof = {d: sum(num(r.get(d)) or 0 for r in rows) / len(rows) for d in DIMS}
    rep.note("Dimension averages (0-3): " + ", ".join(f"{d} {v:.1f}" for d, v in sorted(prof.items(), key=lambda x: x[1])))
    if svg:
        write_svg(svg, rows)
        rep.note(f"SVG written to {svg}")
    return rep.print()


def write_svg(path, rows):
    W, H, L, B = 760, 300, 48, 40
    x = lambda p: L + (W - L - 24) * p / 100
    y = lambda t: 24 + (H - 24 - B) * (1 - t / 30)
    pts = " ".join(f"{x(r['_pos']):.1f},{y(r['_total']):.1f}" for r in rows)
    out = [f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {W} {H}' font-family='sans-serif' font-size='11'>",
           f"<rect width='{W}' height='{H}' fill='white'/>"]
    for t, c in ((MIN_SCENE, "#c0392b"), (MIN_OPENING, "#e67e22"), (PEAK, "#27ae60")):
        out.append(f"<line x1='{L}' x2='{W - 24}' y1='{y(t):.1f}' y2='{y(t):.1f}' stroke='{c}' stroke-dasharray='4 4'/>"
                   f"<text x='{W - 22}' y='{y(t) + 4:.1f}' fill='{c}'>{t}</text>")
    for t in (0, 10, 20, 30):
        out.append(f"<text x='{L - 8}' y='{y(t) + 4:.1f}' text-anchor='end' fill='#555'>{t}</text>")
    for p in range(0, 101, 25):
        out.append(f"<text x='{x(p):.1f}' y='{H - 16}' text-anchor='middle' fill='#555'>{p}%</text>")
    out.append(f"<polyline points='{pts}' fill='none' stroke='#2c6fbb' stroke-width='2'/>")
    for r in rows:
        c = "#c0392b" if r["_total"] < MIN_SCENE else "#2c6fbb"
        out.append(f"<circle cx='{x(r['_pos']):.1f}' cy='{y(r['_total']):.1f}' r='3.5' fill='{c}'><title>{r.get('scene')} {r['_total']:g}</title></circle>")
    out.append("<text x='48' y='14' fill='#222' font-weight='bold'>Tension per scene (0-30) by position in book</text></svg>")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(out))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
