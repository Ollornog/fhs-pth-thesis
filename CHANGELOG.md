# Changelog

All notable changes to this project are documented in this file.
The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- `\signature{file}`: optional image of the signature on the statutory declaration.

## [0.1.0] - 2026-11-30

### Added
- Document class `fhs-pth-thesis` for the bachelor thesis in the Physiotherapy programme at
  FH Salzburg: layout rebuilt from the official Word template (Arial 11 pt, 1.5 lines, margins
  3/2.5 cm, heading styles, captions, title page with FH logo and claim, statutory declaration,
  lists, bibliography, appendix footer); order of parts and page numbering per guideline v5.0;
  wording of the statutory declaration per examination regulations 6.4, dated with the date
  of the title page.
- APA 7 citations with biblatex-apa in Austrian German, hanging indent in the bibliography
  (class option `flatbib` for flush entries).
- Word count of the running text while typesetting (LuaTeX), including citations, without
  headings, tables, captions and landscape pages.
- Landscape pages (`landscapepage`), `\tablefont`, `\tablenote`, `\researchquestion`,
  `\shortquote`, `longquote`, `\aiprompt`, abstract pages with one-page check.
- `scripts/check-thesis.sh`: scope, number and kind of sources, sources in the results chapter,
  abstract length, missing glyphs, unresolved references, common ungendered forms, share of
  citations with page numbers.
- Chapter skeleton with the guideline's hints, example bibliography, separate abstract PDF.
