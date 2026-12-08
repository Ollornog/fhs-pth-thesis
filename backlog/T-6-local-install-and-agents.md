---
id: T-6
type: Task
title: Local installation guide, AGENTS.md and an AI prompt
status: erledigt
milestone: M-2
points: 3
tags: [docs]
created: 2026-12-08
---

Students who outgrow Overleaf need one place that explains the local installation per operating
system (TeX distribution without admin rights where possible, editor, font, reference manager,
first test run, typical errors): `docs/local-install.md`, German in `i18n/local-install.de.md`.
Students who write with an AI tool that has file access get `AGENTS.md` (and `CLAUDE.md` pointing
to it) in the release ZIP: folder layout, build and check, what never changes, how to cite. The
README gets a prompt that lets such a tool do the installation step by step.

Done when both guides and `AGENTS.md`/`CLAUDE.md` are in the release ZIP, a test checks that the
files and commands they name exist and that the German guide has the structure of the English one.
