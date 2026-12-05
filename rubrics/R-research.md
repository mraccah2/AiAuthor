# Gate R: Research and authenticity

Score each item PASS / WEAK / FAIL with a one-line reason and the evidence (file, scene ID, script output).
The gate passes when no item is FAIL and the author signs off in STATUS.md.

Must pass before the spine (stage 4) is locked. Re-run in revision. Run `python3 scripts/facts_check.py books/<slug>`.

- [ ] Every load-bearing research question is answered or the story no longer depends on it.
- [ ] Every established fact has at least one tier 1-2 source; contested facts name the sides.
- [ ] Every extrapolation names the established/contested facts it builds on, and has an entry with the strongest expert objection answered.
- [ ] Tier 4-5 sources appear only as in-world testimony or belief, never as the basis for what the narrative asserts.
- [ ] AI-generated research docs are treated as tier 5 until their claims are traced to real sources.
- [ ] Every place used in a set piece has a place sheet; every operation the plot depends on has a procedure sheet.
- [ ] The glossary covers every professional term used by POV characters.
- [ ] All eleven domains in domains.md were considered; domains the book does not touch are marked "n/a".
- [ ] facts_check reports no errors.
