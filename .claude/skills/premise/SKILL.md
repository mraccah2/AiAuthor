---
name: premise
description: Stage 1 of the fiction harness. Generate and score premise options (logline, dramatic question, controlling idea, stakes, clock, one-paragraph story) for a book. Use after the promise gate passes.
---

# /premise <book-slug>

Requires: promise gate PASSED (or a waiver in STATUS.md).

1. Read `promise.md`, the genre file, `craft/character.md`, `craft/suspense.md`, `craft/tension.md`, and any canon or
   research already in the book folder.
2. Generate 5-8 genuinely different premise options. Vary the hero's want, the opponent, the clock and the
   inciting crime, not just the wording. For each: logline (under 40 words), "what if", dramatic question, the
   inciting event and where it lands (aim for ~10% of the book), the personal stake, the clock.
3. Tension test each option before the author sees it: can page one open with the hero wanting something under
   opposition with a question open? Where does the reader first feel danger? Discard options whose danger starts late.
4. Present the options in a table with trade-offs and a recommendation. Let the author choose or combine.
5. Fill `premise.md` for the chosen option: controlling idea (value + cause), theme as argument, three stake layers,
   the clock, the five-sentence story. Keep the losing options under "Options considered".
6. List the load-bearing extrapolations and authenticity risks; add each as a research question in
   `research/questions.md` (create from `templates/research/` if missing) and suggest running `/research`.
7. Critique separately against `rubrics/1-premise.md` as a skeptical editor who has not seen your reasoning.
   Record scores in `STATUS.md` and ask the author to sign off.
