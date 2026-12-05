# AiAuthor

A staged harness for writing commercial fiction (action, thriller, hard science fiction) with Claude.
Claude reads `CLAUDE.md` for the rules; this file is the quick start for people.

## The idea
1. Plan in widening layers, each closed by a gate the author signs off: promise, premise, story bible, characters,
   spine and scene cards, then drafting and revision.
2. **Tension first.** Every scene is planned with a tension plan and scored on ten dimensions (/30) by a blind
   reader-critic. `scripts/tension_curve.py` charts the curve and blocks flat stretches and weak openings.
3. **Everything believable.** A research and authenticity workstream covers science, technology, procedure,
   institutions, geography, period, gear, jargon, logistics, medicine and culture, with a graded source list and a
   fact register that separates real from invented. Every drafted chapter gets an authenticity review.

## Skills
`/status <book>` · `/promise` · `/premise` · `/research` · `/characters` · `/spine` · `/tension-review` · `/authenticity-review`

## Scripts (Python 3, standard library)
```
python3 scripts/beat_check.py books/<book>            # beats vs targets; who decides each turn
python3 scripts/scene_lint.py books/<book>            # scene cards: turns, POV, hooks, threads, research IDs
python3 scripts/facts_check.py books/<book>           # fact register: statuses, source tiers, extrapolations
python3 scripts/tension_curve.py books/<book> --svg out.svg   # tension curve and gate thresholds
python3 scripts/authenticity_extract.py books/<book> <ch>     # worksheet of checkable details in a chapter
python3 scripts/tests/run_tests.py                     # smoke tests
```

## Books
- `books/all-this-time/` — the rewrite. Starts at stage 0. Legacy bible and research docs in `legacy/`.
- `books/all-this-time-2026-draft/` — the 2026 draft as an audit: beat check and a blind tension review of chapters 1-5.

Design doc: "Fiction Writing Harness: Research and Design" (Claude Doc).
