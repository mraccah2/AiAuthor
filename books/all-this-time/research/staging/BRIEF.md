# Research-gate brief for research agents (2026-12-06)

Book: "All This Time", a near-future (2027, unstated) techno-thriller. Read first:
- books/all-this-time/research/decisions/discovery-ladder.md (draft 8: the 60-chapter plot; cite chapters as ch-NN)
- books/all-this-time/research/sources-tiers.md, facts-guide.md, domains.md
- the existing source notes named in your task (do not redo work already sourced there; reuse it and open the sources)

Working names: the Neighbors (hidden Earth-native species), Lodestone (fictional black program), the Channel
(fictional diplomats/scientists). Hero: Mercer, 37, ex-Green Beret (1st SFG, 18F), ex-DIA case officer, leads AARO
field investigations in 2026-27. Witness: a Navy fighter pilot (F/A-18F or F-35C).

## Rules (hard)
- Search, then OPEN every source you cite. A search snippet is not a source. Never invent a source, statistic,
  quotation, date or citation. If you cannot verify something, say "unverified" and raise a follow-up question.
- Tiers: 1 primary/official/peer-reviewed; 2 expert synthesis/official reports; 3 quality journalism/reference;
  4 testimony/claims; 5 fringe/AI. Established facts need a tier 1-2 source. Contested facts need sources for each
  side (at least two source IDs) and name the sides in notes. Tier 4-5 only supports characters' beliefs.
- Real people and real companies are never villains; fictional entities are marked fictional.
- Today is 2026-12-06. Prefer current sources; note dates.

## Your output (write files; do not edit shared registers)
Use ONLY your assigned ID ranges and filenames.
1. `research/staging/<L>-facts.csv` with header:
   id,domain,claim,status,source_ids,confidence,load_bearing,scenes,world_rules,extrapolation_id,last_verified,notes
   domain one of: science, technology, procedure, institutions, geography, period, gear, jargon, logistics, medicine, culture
   status one of: established, contested, extrapolation, invention. scenes = ch-NN;ch-NN. last_verified 2026-12-06.
   One claim per row, one or two sentences. Quote CSV fields that contain commas.
2. `research/staging/<L>-sources.csv` with header: id,tier,type,citation,url,date_accessed,supports,cannot_support,notes
3. Place sheets `research/places/<name>.md` and procedure sheets `research/procedures/<name>.md` you are assigned,
   following the templates in research/places/place.md and research/procedures/procedure.md, citing your SRC ids.
4. `research/staging/<L>-glossary.csv` (optional) with header:
   term,expansion,domain,meaning,who_uses_it,how_it_is_said,period,source_ids,notes
5. `research/staging/<L>-report.md`: for each assigned question: answer in 2-4 sentences, fact IDs, what remains
   unverified, and any plot element that the research shows is implausible plus the smallest fix. Keep it under 1,500
   words.
