---
name: authenticity-review
description: Review drafted prose chapter by chapter for authenticity across every domain (science, technology, procedure, institutions, geography, period, gear, jargon, logistics, medicine, culture), checking each detail against the fact register and flagging unverified or wrong details. Use after a chapter passes its craft gate, and book-wide in revision.
---

# /authenticity-review <book-slug> <chapter | all>

1. Run `python3 scripts/authenticity_extract.py books/<slug> <chapter>` to build
   `review/authenticity/ch-NN.worksheet.csv` (candidate details with any register matches).
2. Read the whole chapter. Add details the script cannot catch: actions and procedures, physical feats, injuries,
   clothing and kit, travel and timing, how people talk, what a place looks and sounds like.
3. Review as a panel of skeptical expert readers, one per domain present (personas in
   `templates/research/domains.md`). For each detail give a verdict: verified (matches a register entry or a
   tier 1-3 source you opened) · unverified · wrong · anachronism · invention presented as real ·
   deliberate departure (must already be logged in a place/procedure sheet or extrapolation).
4. For every non-verified detail: what is wrong or unknown, the source or register entry that settles it (open it;
   never invent one), and a concrete fix. Unverified load-bearing details become research questions.
5. Jargon check: insiders do not explain terms to each other; the right people use the right terms.
   Logistics check: every movement and message fits the time the chapter allows.
6. Write `review/authenticity/ch-NN.md` from `templates/review/authenticity.md`; add new facts to the register
   when verified. Score `rubrics/6a-authenticity.md`, record in `STATUS.md`, ask the author to sign off.

Book-wide (`all`): also check consistency across chapters: timelines, travel times, ranks, kit, names, terms.
