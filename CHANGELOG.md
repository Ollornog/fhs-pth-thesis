# Changelog

All notable changes to this project are documented in this file.
The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- `appendix/d-prisma-flow.tex`: PRISMA 2020 flow diagram (new reviews, databases and registers only)
  as a TikZ pattern in the appendix of the example, boxes and order as in the template of Page et
  al. (2021, CC BY 4.0), German labels (own translation, no official German version), black and
  white, 10 pt. The numbers are macros (`\prismaDatabases` … `\prismaIncludedReports`) at the top
  of the file. The class loads `tikz` (libraries `positioning`, `fit`, `arrows.meta`, `calc`);
  TeX Live package `pgf` added to `.github/tl_packages` and the installation guides.
- `tests/test_template.py`: the pattern shows all boxes, stays inside the text area and is in the
  list of figures.

### Fixed
- `scripts/check-thesis.sh` runs on macOS (bash 3.2, BSD grep/sed/paste): no `grep -P`, no `mapfile`,
  no `\s`/`\K`; the gender check, which used a lookahead, is a plain extended expression.
  The table-font check no longer misses decimal sizes such as 7.5 pt in a German locale.
  `tests/test_check_thesis.py` scans for GNU-only constructs and compares the report with
  BusyBox tools against the GNU one on a synthetic thesis (T-7).

### Changed
- Contact address in README and CHEATSHEET (en/de) is now `mail@ollornog.de`.

## [1.2.0] - 2026-12-08

### Added
- `docs/local-install.md` (German: `i18n/local-install.de.md`): local installation per operating
  system, mostly without admin rights (MiKTeX per user, TeX Live in the home folder), TeXstudio or
  VS Code with LaTeX Workshop, font, Zotero with Better BibTeX, first test run, typical errors.
- `AGENTS.md` (and `CLAUDE.md`, which imports it) for students who write with an AI tool that has
  file access: folder layout, build and check, what never changes, citing only with keys from
  `references.bib`, abbreviations and appendix through the class, AI documentation (LF 2.2).
  Both are in the release ZIP, together with the installation guides.
- README: "Local installation with an AI assistant" with a prompt to copy.
- Workflow `nightly-repeat`: runs the full suite twice on `main` every night with new commits
  (red if the runs differ); `ci.yml` can be called for it.
- `tests/test_docs.py`: the release ZIP contains the files for students, the files, scripts,
  options and class commands the guides name exist, the tlmgr list matches `.github/tl_packages`,
  relative links and anchors resolve.

### Changed
- The file list of the release ZIP is `.github/release_files`; the release checks that
  `AGENTS.md` and `CLAUDE.md` are in the ZIP.

## [1.1.0] - 2026-12-01

### Added
- `scripts/check-thesis.sh` reports a heading directly followed by a subheading; the example
  chapters have an introductory paragraph after each chapter heading, the cheat sheet says so.

### Fixed
- Overleaf: with the default compiler pdfLaTeX the build stopped with "Emergency stop". The
  latexmkrc now runs LuaLaTeX for pdfLaTeX, too; plain pdfLaTeX stops with a message that names
  the compiler setting.

## [1.0.0] - 2026-12-01

First stable version: structure and design checked against a finished literature review of the
programme.

### Added
- Example chapters and appendix modelled on a finished literature review: PRISMA figure, slim
  table with notes and footnote letters, table split with `\continuedcaption`, own bar chart in
  black and white, appendix with AI documentation, excluded full texts and landscape extraction
  tables.
- `L{width}` column type (left-aligned), `\continuedcaption`, `\prepost` for before-after values
  that line up.
- `tools/example_figures.py` (example figures), `templates/screening-protocol.xlsx`, submission
  folder in the README; cheat sheet on designing tables, figures, text between floats and
  citations without printed page numbers.
- Contact for problems in the README and the cheat sheet.

### Changed
- The list of abbreviations shows every declared abbreviation (acro ignores uses inside floats);
  `\ac` prints the short form in tables, figures and their list entries.
- `scripts/check-thesis.sh` counts citations with a section as locator, too.

## [0.5.0] - 2026-12-01

### Added
- Quick start for students without prior knowledge (Overleaf and TeXstudio) at the top of the
  README, and a cheat sheet with text snippets (`CHEATSHEET.md`, German in `i18n/`).

### Changed
- The release ZIP can be uploaded to Overleaf as it is: no folder inside, no output directory
  outside a clone of the repository; it contains the cheat sheet and an empty `figures/` folder.
  It is also published as `fhs-pth-thesis.zip`, so the README links to the latest one directly.

## [0.4.0] - 2026-11-30

### Changed
- The list of abbreviations starts on a new page; lists of figures and tables that fit on one
  page move to the next page as a whole instead of being split.
- No entry of the bibliography or of a list is split across pages; no single first or last line
  of a paragraph at a page break.
- The date on the statutory declaration starts at the text margin again.

## [0.3.0] - 2026-11-30

### Changed
- Tables and figures are placed exactly between the paragraphs where they stand (`H` by
  default), as the Word template asks; `[htbp]` still lets a float move.

## [0.2.0] - 2026-11-30

### Added
- `landscapepage*`: landscape pages after the current page (`\afterpage`), so the running text
  fills the page first and no almost empty portrait page remains.

### Changed
- Statutory declaration without dotted lines for date and signature; the date is indented 0.5 cm.

## [0.1.0] - 2026-11-30

### Added
- Document class `fhs-pth-thesis` for the bachelor thesis in the Physiotherapy programme at
  FH Salzburg: layout rebuilt from the official Word template (Arial 11 pt, 1.5 lines, margins
  3/2.5 cm, heading styles, captions, title page with FH logo and claim, statutory declaration,
  lists, bibliography, appendix footer); order of parts and page numbering per guideline v5.0;
  wording of the statutory declaration per examination regulations 6.4, dated with the date
  of the title page.
- APA 7 citations with biblatex-apa in Austrian German, hanging indent of 0.5 cm in the
  bibliography; tables and figures centred, font in tables 10 pt, abbreviations alphabetical
  (rules from the comments of the Word template).
- Word count of the running text while typesetting (LuaTeX), including citations, without
  headings, tables, captions and landscape pages.
- Landscape pages (`landscapepage`), `\tablefont`, `\tablenote`, `\tablerowsep`, `\researchquestion`,
  `\shortquote`, `longquote`, `\aiprompt`, abstract pages with one-page check.
- `scripts/check-thesis.sh`: scope, number and kind of sources, sources in the results chapter,
  abstract length, missing glyphs, unresolved references, common ungendered forms, tables and
  figures without reference in the text, table font below 10 pt, share of citations with page
  numbers.
- `\signature{file}`: optional image of the signature on the statutory declaration.
- Chapter skeleton with the guideline's hints, example bibliography, separate abstract PDF.
