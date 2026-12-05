# Gate 6A: Authenticity review (per chapter)

Score each item PASS / WEAK / FAIL with a one-line reason and the evidence (file, scene ID, script output).
The gate passes when no item is FAIL and the author signs off in STATUS.md.

Run `python3 scripts/authenticity_extract.py books/<slug> <chapter>` to build the worksheet, then review every row.
Use the expert personas in templates/research/domains.md. Write findings to review/authenticity/ch-NN.md.

Verdicts per detail: verified · unverified · wrong · anachronism · invention presented as real · deliberate departure (must be logged in the relevant procedure/place sheet or extrapolation).

- [ ] Every extracted detail has a verdict; nothing is skipped as "probably fine".
- [ ] No detail is marked wrong, anachronism, or invention presented as real (all fixed or the text changed).
- [ ] Every load-bearing detail (plot depends on it) is verified against a tier 1-3 source.
- [ ] Each domain present in the chapter was reviewed by its persona: science, technology, procedure, institutions, geography, period, gear, jargon, logistics, medicine, culture.
- [ ] Jargon: insiders do not explain terms to each other; terms match the glossary and are used by people who would use them.
- [ ] Logistics: every movement and message is possible in the time the chapter allows.
- [ ] Unverified details are either cut, softened, or turned into research questions with an owner.
- [ ] No invented citation, statistic or quotation appears anywhere in the review.
- [ ] Author sign-off.
