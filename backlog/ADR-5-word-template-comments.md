---
id: ADR-5
type: Decision
title: The comments of the Word template are binding format rules
status: erledigt
tags: [layout, citation]
created: 2026-11-30
---

**Context:** The Word template carries comments with format rules that are not in its body
text: tables captioned above, figures below (10 pt, left, 6 pt after); font in tables 10 pt;
tables and figures centred; lists of figures and tables 10 pt with dot leaders; abbreviations
alphabetical as "Abkürzung: Begriff", 11 pt; bibliography with a hanging indent of 0.5 cm;
appendix with new page numbers and "A" in the footer, landscape allowed; submission date on the
title page; every table and figure referred to in the text.

**Choice:** The class follows the comments. This replaces ADR-3: the bibliography has a hanging
indent of 0.5 cm (not the 1.27 cm of APA, not flush like the sample entries); the option
`flatbib` is gone. `\tablefont` defaults to 10 pt; a smaller size is reported as a deviation.
`scripts/check-thesis.sh` checks that every `tab:`/`fig:` label is referenced.

**Consequences:** Where the comments and APA differ (indent), the comments win, because the
formal review checks "Formale Vorgaben der Formatvorlage".
