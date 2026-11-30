---
id: ADR-4
type: Decision
title: Count the words of the running text while typesetting
status: erledigt
tags: [check]
created: 2026-11-30
---

**Context:** Guideline 3.2.6: 7,000 to 9,000 words of running text, otherwise "Nicht genügend".
The programme counts in Word, where citations count. texcount counts the source: citations and
abbreviations count 0, longtable cells count as text. In a real thesis texcount reported 7,087
words, a PDF estimate 8,491, a Word-like count 7,790.

**Choice:** The class counts the words of every paragraph of the main text in LuaTeX's
`pre_linebreak_filter`, including citations and abbreviations; headings, tables, figures,
captions, table notes, landscape pages and the page footer carry an attribute and are not
counted. Result in the `.aux` file, read by `scripts/check-thesis.sh`. The same thesis: 7,738.

**Consequences:** The count needs a build; a test fixture with a known number of words keeps it
honest.
