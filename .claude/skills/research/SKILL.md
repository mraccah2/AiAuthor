---
name: research
description: Research and authenticity workstream of the fiction harness. Work research questions, grade sources, maintain the fact register (science, procedure, geography, gear, jargon, institutions, period, logistics, medicine, culture), extrapolations, place and procedure sheets, and run the research gate. Use at any stage, and always before the spine is locked.
---

# /research <book-slug> [question-id | domain | gate | import <path-or-doc>]

Everything in the book must be believable. The author must always know what is real and what is invented.

## Setup
If `books/<slug>/research/` is missing, copy `templates/research/` into it.

## Working questions (default)
1. Read `research/questions.md`. Pick open questions by priority: load-bearing first.
2. For each: search, then OPEN the sources you use (a search snippet is not a source). Prefer tier 1-2
   (`research/sources-tiers.md`). Record each source in `sources.csv` with its tier and what it cannot support.
3. Write each finding as one claim per row in `facts.csv` with domain and status
   (established / contested / extrapolation / invention), sources, confidence, load_bearing, last_verified.
4. Speculative leaps get an entry in `extrapolations.md`: real basis, exact departure, mechanism, plausibility
   argument, strongest expert objection, in-world answer, what the book must never claim.
5. Places used in set pieces get a sheet in `research/places/`; operations the plot depends on get a sheet in
   `research/procedures/`; professional terms go into `glossary.csv` with who says them and how.
6. Mark the question answered with its fact IDs, or raise follow-up questions.

## Import (`import <path-or-doc>`)
Read the document in full. Treat AI-generated research as tier 5 until each claim is traced to a real source.
Extract claims into `facts.csv` (status by evidence, not by the document's confidence) and list the sources it cites
in `sources.csv` only after opening them. Note claims that could not be traced.

## Gate (`gate`)
Run `python3 scripts/facts_check.py books/<slug>`. Score `rubrics/R-research.md` as a skeptical domain expert panel
(personas in `templates/research/domains.md`). Record results in `STATUS.md` and ask the author to sign off.

## Never
Never invent a source, statistic, quotation or citation. If something cannot be verified, say so and mark it unverified.
