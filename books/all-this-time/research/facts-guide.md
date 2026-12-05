# Fact register guide (facts.csv)

The register covers every domain of authenticity, not only science: a travel time, a rank, a uniform,
an acronym or a briefing procedure is a fact just as much as a physical law.

domain — exactly one of:
  science, technology, procedure, institutions, geography, period, gear, jargon, logistics, medicine, culture

status — exactly one of:
- established   real and well sourced (needs at least one tier 1 or 2 source)
- contested     real but disputed among experts (name the sides in notes)
- extrapolation in-world science built on real science (must list the established/contested facts it builds on in notes, and an extrapolation_id)
- invention     pure in-world fiction (no source needed; must be planted before it resolves any conflict)

confidence      high / medium / low (your confidence that the status and claim are right)
load_bearing    yes if the premise, a world rule used at a climax, or the ending depends on it
scenes          scene IDs from outline/scenes.csv separated by ';' (empty = unused; unused facts stay out of the manuscript)
world_rules     W-IDs from bible/world-rules.md separated by ';'
last_verified   date the claim was last checked against its sources (re-checked in the revision fact-check pass)

Rules:
1. Text that presents a claim as real must cite an established or contested fact.
2. Every load-bearing extrapolation has an entry in extrapolations.md with the strongest expert objection answered.
3. Tier 4-5 sources may support what a character believes, never what the narrative asserts as science.
