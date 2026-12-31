---
id: T-5
type: Task
title: Report pages of the main text that are mostly empty
status: erledigt
milestone: M-2
points: 5
tags: [check]
created: 2026-12-01
---

With placement H a table or figure that no longer fits moves to the next page and leaves the rest
of the page empty, especially when several floats follow each other. `scripts/check-thesis.sh`
could report main-text pages filled less than about 60 %. Needs the fill level per page from the
output routine (LuaTeX), because the PDF text alone does not see figures. Until then the cheat
sheet tells to put text between floats.

## Closed (2026-12-31)

Backlog diet: needs a LuaTeX output-routine hook (5 SP) for an advisory check; the cheat sheet already tells to put text between floats. Reopen when someone hits it.
