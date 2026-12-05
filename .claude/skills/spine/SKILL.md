---
name: spine
description: Stage 4-5 of the fiction harness. Place the beats, obligatory scenes, threads, reveals, clocks and villain timeline, expand them into scene cards with tension plans, and score the outline for tension before any prose. Use after the character gate and the research gate.
---

# /spine <book-slug> [beats | scenes | check]

Requires: character gate PASSED and research gate PASSED for what the spine depends on.

## beats
1. Read premise, characters, villain timeline, genre file, `craft/structure.md`, `craft/tension.md`.
2. Fill `outline/beats.md`: every beat with planned %, decider and what happens. The hero must be the decider at
   Break into 2, Midpoint, Break into 3 and Finale. Place every obligatory scene. Plan at least four set pieces.
3. Fill `threads.md` (MICE, nested), `reveals.md` (reveal ladder, clue and payoff map, dramatic irony),
   and complete `villain-timeline.md` so the villain acts in every act.
4. Offer 2-3 alternative beat placements where the choice is real (e.g. which event is the catalyst).

## scenes
1. Expand beats into `outline/scenes.csv` (from the template). Every row needs goal, conflict, opposition,
   turning point, crisis, outcome, value shift, and the tension plan: scene_stakes, open_question, reader_knows,
   reversal, clock, villain_pressure, hook_out. Chapter-final scenes need a hook_out.
2. Open the book in motion: scene one has a want under opposition and an open question on page one; the
   inciting event lands near 10%; danger is felt in chapter 1.
3. Tag research IDs on each scene; logistics between consecutive scenes must be physically possible.

## check
1. Run `python3 scripts/beat_check.py books/<slug>`, `python3 scripts/scene_lint.py books/<slug>` and
   `python3 scripts/facts_check.py books/<slug>`.
2. Run `/tension-review <slug> planned` to score the scene cards before drafting.
3. Score `rubrics/4-spine.md` and `rubrics/5-scenes.md` as a separate skeptical structural editor. Paste the
   script outputs. Record in `STATUS.md`; ask the author to sign off. A flat planned curve sends work back here.
