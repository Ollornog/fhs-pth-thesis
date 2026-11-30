---
id: ADR-2
type: Decision
title: The official Word template is the source of the layout; margins left 3 cm throughout
status: erledigt
tags: [layout]
created: 2026-11-30
---

**Context:** Guideline 2.6 requires the FH Word template, the guideline and the examination
regulations give no typographic values. A thesis document built with the Word template has
sections with different margins: title page and main text left 3 cm, right/top/bottom 2.5 cm;
front matter and appendix left 2.5 cm, bottom 2 cm.

**Choice:** All values come from the styles and comments of the Word template (ADR-5) (measured, named "Word" in the
class). The margins are left 3 cm and 2.5 cm otherwise on all pages. The deviating sections have
exactly Word's default margins for German (2.5/2.5/2.0/2.5 cm), which points to sections inserted
later with the defaults, not to a decision of the template. 3 cm on the left also leaves room for
the binding of the printed copies (guideline 3.2.8).

**Consequences:** Front matter and appendix differ from such a Word document by 0.5 cm on the left.
