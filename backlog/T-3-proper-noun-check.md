---
id: T-3
type: Task
title: Hint for proper nouns in English titles without braces
status: erledigt
milestone: M-2
points: 2
tags: [check]
created: 2026-11-30
---

biblatex-apa writes English titles in sentence case, proper nouns without braces become lower
case ("tour de france"). `scripts/check-thesis.sh` reports title words with capitals inside
(e.g. "SportsComp", "UCI") that are not protected by braces, as information.

## Closed (2026-12-31)

Backlog diet: an informational hint nobody asked for; BibLaTeX-APA users see lower-cased proper nouns in the PDF and the cheat sheet tells to brace them. Reopen when someone hits it.
