---
id: ADR-1
type: Decision
title: LuaLaTeX with Arial, otherwise the metric-identical Arimo
status: erledigt
tags: [layout]
created: 2026-11-30
---

**Context:** The Word template uses Arial throughout. Arial is not free and not part of TeX Live.

**Options:** pdfLaTeX with Helvetica clone · LuaLaTeX with Arial if installed, otherwise Arimo.

**Choice:** LuaLaTeX and fontspec; Arial if installed, otherwise Arimo from TeX Live. Arimo has the
same metrics as Arial, so lines break as in Word. LuaLaTeX also allows the word count while
typesetting (ADR-4) and real landscape pages.

**Consequences:** pdfLaTeX is not supported. On Overleaf the compiler must be set to LuaLaTeX.
