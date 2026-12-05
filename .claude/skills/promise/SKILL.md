---
name: promise
description: Stage 0 of the fiction harness. Define what a book promises its reader (genre, comps, length, obligatory scenes, authenticity domains) and score the promise gate. Use when starting a new book or revisiting its genre promise.
---

# /promise <book-slug>

1. If `books/<slug>/` does not exist, create it and copy `templates/STATUS.md` and `templates/promise.md` into it.
2. Ask the author only what you cannot infer: working title, genre and any secondary genre, POV plan, target length.
   Read any existing notes in the book folder first.
3. Research 6-8 candidate comparable titles published in the last five years (web search; open the pages you cite).
   Propose the best 3-5 with "what we share / how we differ". Never invent a title, author or year.
4. Copy the obligatory scenes and conventions from the genre file (`genres/<genre>.md`) into the promise and tailor
   each with a one-line plan. For a science-fiction secondary genre, include the overlay section.
5. Name the authenticity domains the book depends on (see `templates/research/domains.md`) and the hardness level
   promised for any speculative element.
6. Critique separately: re-read only `promise.md`, `rubrics/0-promise.md` and the genre file, as a skeptical
   acquisitions editor. Score every item PASS / WEAK / FAIL with a reason.
7. Write the scores into the Gate log in `STATUS.md` (state: in review). Report the weakest items and ask the
   author to sign off. Only the author sets PASSED.
