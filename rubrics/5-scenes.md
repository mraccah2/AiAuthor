# Gate 5: Scene cards

Score each item PASS / WEAK / FAIL with a one-line reason and the evidence (file, scene ID, script output).
The gate passes when no item is FAIL and the author signs off in STATUS.md.

Run `python3 scripts/scene_lint.py books/<slug>` and `python3 scripts/facts_check.py books/<slug>`; paste both outputs.

- [ ] scene_lint reports no errors (all required fields, value shift, one POV, hook_out on chapter-final scenes).
- [ ] No more than two consecutive scenes without villain pressure.
- [ ] Scene and sequel alternate sensibly; sequels are short where pace must be fast.
- [ ] Target words sum to the promise length (±10%).
- [ ] Every research ID on a card exists in facts.csv; every load-bearing fact is used by a scene.
- [ ] Locations, travel times and story times between consecutive scenes are physically possible (logistics).
