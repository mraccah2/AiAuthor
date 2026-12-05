---
name: status
description: Show where a book stands in the fiction harness, which gates have passed, what each open gate still needs, and the next step. Use when resuming work on a book.
---

# /status <book-slug>

1. Read `books/<slug>/STATUS.md` and list each stage with its state.
2. For the current open gate, list the items scored WEAK or FAIL and what would fix them.
3. Run whichever scripts apply to existing artifacts (`beat_check`, `scene_lint`, `facts_check`, `tension_curve`)
   and summarise errors in one line each.
4. List open research questions marked load-bearing, and chapters missing a tension (T) or authenticity (6A) review.
5. End with the single most useful next step and the skill that does it.
