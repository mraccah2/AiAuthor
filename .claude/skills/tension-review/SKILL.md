---
name: tension-review
description: Score tension scene by scene (ten dimensions, 0-3 each, /30) on scene cards or drafted chapters, chart the tension curve, flag flat stretches and stop points, and propose concrete fixes. Use after drafting any chapter, on the scene sheet before drafting, and in revision. This is the harness's core quality check.
---

# /tension-review <book-slug> <planned | chapters N-M | all>

The harness's first job is a book a thriller reader cannot put down. AI drafts tend to sound right and still bore.

## How to score
1. Use a separate critic (a subagent if available) that plays a demanding commercial-thriller reader.
   - drafted mode: give it ONLY the chapter files and `rubrics/T-tension.md`. It must not see the outline, scene
     cards, author notes or your reasoning: the planner knows what is supposed to be tense; the reader only sees
     the page.
   - planned mode: give it `outline/scenes.csv` (tension-plan columns) and the rubric; it scores the plan.
2. The critic splits chapters into scenes (time, place or situation changes), names them by scene ID if the
   chapter front matter lists them, else S-<chapter>-<n>, and scores the ten dimensions honestly (3 = gripping by
   bestseller standards). It marks `skim` and `stop` and writes one-line notes.
3. Rows go to `review/tension/scores.csv` (append; mode = drafted or planned). Write the review to
   `review/tension/<range>.md` from `templates/review/tension.md`.

## After scoring
1. Run `python3 scripts/tension_curve.py books/<slug> --mode <mode> --svg review/tension/curve.svg` and paste the
   output into the review's Curve summary.
2. Rank fixes by leverage: earliest and lowest scenes first, then stop marks, then flat stretches.
3. For each weak scene, give concrete fixes tied to its weakest dimensions, e.g. "move Rusk's threat into this
   room", "end on the photo, not the call", "withhold the answer until ch 6". Diagnose recurring failure modes from
   the rubric's list and name the upstream artifact if the cause is there (a passive want, an absent villain).
4. The gate (rubric T) blocks the chapter until fixed. Record the result in `STATUS.md`; the author signs off.
