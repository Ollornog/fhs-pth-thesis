# Contributing

<b>English</b> · <a href="i18n/CONTRIBUTING.de.md">Deutsch</a>
<br /><br />

Thanks for taking the time. Corrections are welcome, especially when the programme guideline,
the examination regulations or the official Word template change.

## Ground rules

1. **Every layout value has a source.** Name it in the class comment: the guideline section
   ("LF 5.1"), the examination regulations ("PO § 24") or the style of the Word template ("Word").
   A value without a source is a guess.
2. **Tests belong to the change.** If you change the layout or the checks, change a test in the
   same commit. Documentation and `CHANGELOG.md` move with it.
3. **The suite must be repeatable.** The same commit gives the same answer: the workflow
   `nightly-repeat` runs the full suite twice on `main` every night with new commits and is red if
   the two runs differ.
4. **No personal data.** No names of students or supervisors, no real theses. Example content is
   placeholder text and fictitious references.

## Workflow

Work on a feature branch and open a pull request; CI runs on the pull request and on `main`.

```bash
git switch -c my-change
git config core.hooksPath .githooks    # once per clone
# ... edit, then:
./scripts/check.sh
git commit -am "Describe the change, not the diff"
git push -u origin my-change
```

Requirements: TeX Live 2026 with LuaLaTeX and biber, Python 3, poppler-utils (`pdftotext`).

## AI assistants

`AGENTS.md` and `CLAUDE.md` in the root are for students who write their thesis with the template;
they go into the release ZIP (`.github/release_files`). They do not describe work on the repository.
An AI assistant that changes the template follows this guide instead: tests in the same commit,
`./scripts/check.sh` green, documentation and `CHANGELOG.md` along with the change.

## Style

- Code, comments and commit messages are English; the template text is German.
- Files are UTF-8 without BOM. Umlauts are written as umlauts.
- Comments explain **why**, not what the next line does.

<br /><br />
<p align="right"><img src="docs/logo.png" alt="fhs-pth-thesis" width="60" height="60"></p>
