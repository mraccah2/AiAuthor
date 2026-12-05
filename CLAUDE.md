# Fiction harness

A staged, book-agnostic process for writing commercial fiction (action and thriller first) with Claude.
The author owns every creative decision. Claude generates options, drafts, critiques and keeps the books.

## Layout

- `templates/` — one file per artifact. Copy into a book folder; never edit a template to fit one book.
- `rubrics/` — one checklist per gate. A gate passes only when no item scores FAIL and the author signs off.
- `genres/` — genre promise files: conventions, obligatory scenes, pacing norms. `thriller.md` is the default.
- `craft/` — short reference notes from the craft literature, with sources. Cite them in critiques.
- `scripts/` — measurable checks (`beat_check.py`, `scene_lint.py`, `facts_check.py`, `authenticity_extract.py`, `tension_curve.py`). Run them; do not judge by feel what a script can count.
- `.claude/skills/` — `/promise`, `/premise`, `/research`, `/characters`, `/spine`, `/tension-review`, `/authenticity-review`, `/status`.
- `books/<slug>/` — one folder per book, built from the templates. `books/<slug>/STATUS.md` records gate state.

## Stages and gates

| # | Stage | Artifact(s) in `books/<slug>/` | Gate rubric |
|---|-------|--------------------------------|-------------|
| 0 | Promise | `promise.md` | `rubrics/0-promise.md` |
| 1 | Premise | `premise.md` | `rubrics/1-premise.md` |
| 2 | Story bible | `bible/canon.md`, `bible/world-rules.md`, `bible/timeline.md` | `rubrics/2-bible.md` |
| 3 | Characters | `characters/*.md`, `characters/cast-web.md`, `voice/*.md` | `rubrics/3-characters.md` |
| 4 | Spine | `outline/beats.md`, `outline/threads.md`, `outline/reveals.md`, `outline/villain-timeline.md` | `rubrics/4-spine.md` |
| 5 | Scene cards | `outline/scenes.csv` | `rubrics/5-scenes.md` + `scripts/scene_lint.py` |
| 6 | Draft | `draft/ch-NN.md`, `continuity-log.md` | `rubrics/6-chapter.md` |
| T | Tension review (scene cards, then every drafted chapter) | `review/tension/scores.csv`, `review/tension/*.md` | `rubrics/T-tension.md` + `scripts/tension_curve.py` |
| 6A | Authenticity review (per chapter) | `review/authenticity/ch-NN.md` | `rubrics/6a-authenticity.md` + `scripts/authenticity_extract.py` |
| 7 | Revise | `revision/pass-<name>.md` | `rubrics/7-revision-passes.md` |

### Tension engine (the harness's first job)

AI drafts tend to sound right and still bore the reader. Every scene is planned with a tension plan (scene card
fields), drafted under the rules in `craft/tension.md`, and scored on ten dimensions (0-3 each, /30) by a
separate reader-critic who has not seen the plan. `scripts/tension_curve.py` charts the curve and enforces the
thresholds in `rubrics/T-tension.md`. Skill: `/tension-review`. A chapter is not done until it passes 6, T and 6A.
The opening five chapters are held to a higher bar.

### Research and authenticity workstream (runs beside every stage)

Everything in the book must be believable: science, technology, procedures and actions, institutions and chain
of command, geography, period, clothing and gear, jargon and dialogue, logistics and timing, medicine, culture.
See `templates/research/domains.md`.

- Plan: `research/questions.md`, `research/sources.csv` (tiers 1-5), `research/facts.csv` (domain + status:
  established / contested / extrapolation / invention), `research/extrapolations.md`, `research/places/`,
  `research/procedures/`, `research/glossary.csv`. Skill: `/research`.
- Research gate: `rubrics/R-research.md`. It must pass before the spine (stage 4) is locked and is re-run in revision.
- Review: every drafted chapter passes the craft gate (6) and then its own authenticity gate (6A).
  Skill: `/authenticity-review`. Revision repeats it book-wide with cross-chapter checks.

Stages 6 and 7 have rubrics; drafting and revision skills come after the planning skills are proven.

## Rules for Claude

1. **Never skip a gate.** Do not start stage N+1 while stage N's gate is open, unless the author says so in words. Record any waiver in `STATUS.md`.
2. **The author signs off.** Claude scores a rubric; only the author marks a gate PASSED in `STATUS.md`.
3. **Generate, then critique separately.** Produce options first. Then score them in a separate pass that reads only the artifact, the rubric and the genre file, as a skeptical editor. Do not let the drafting reasoning grade itself.
4. **Offer real options.** At premise, character and spine stages give 3 to 5 genuinely different options with trade-offs and a recommendation, not one answer.
5. **Canon lives in `bible/canon.md`.** If a later stage changes a fact, update canon in the same change and note it in `STATUS.md` under "Canon changes".
6. **Research serves scenes.** Every row in `research/facts.csv` names the scene(s) that use it, or has none (unused). Unused research stays out of the manuscript.
7. **Measure what can be measured.** Run `scripts/beat_check.py`, `scripts/scene_lint.py` and `scripts/facts_check.py` whenever beats, scenes or facts change, and paste the summary into the critique.
8. **Keep the genre promise.** Check every gate against the obligatory scenes and conventions in the book's genre file.
9. **Write plainly in artifacts.** Fields are one or two sentences. Long prose belongs in the draft, not the plan.
10. **Flag, don't silently fix.** When an earlier artifact is the real cause of a problem (a weak want, a late catalyst), say which artifact and send the work back up the chain.
11. **Know the line between real and invented.** Every claim the prose presents as real must trace to an established or contested fact. Tier 4-5 sources support what characters believe, never what the narrative asserts. Never invent a citation; mark unknowns as unverified and raise a research question.
12. **Authenticity is reviewed, not assumed.** Drafting invents details. No chapter is done until its authenticity review passes and the author signs off.
13. **Tension before everything.** A scene that scores below the bar is rewritten or cut, never excused. Score blind to the plan.
14. **Each book lives in its own folder, in git.** Everything for a book (research, sources and notes, canon, outlines,
    drafts, reviews, decisions) is written under `books/<slug>/` and committed and pushed to the remote. Google Drive
    and chat are never the source of truth: import anything useful from them into the book folder (as `legacy/` or
    research notes), and record where it came from. Commit at the end of every working session.

## Starting a new book

Each book gets its own folder, `books/<slug>/`, holding everything for that book. It is committed and pushed.

```
cp -r templates books/<slug>/_templates   # reference copies
```
Then run `/promise <slug>`. Each skill creates the artifacts it needs from the templates.
