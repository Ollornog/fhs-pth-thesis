<p align="center"><img src="docs/logo.png" alt="fhs-pth-thesis" width="250" height="250"></p>

<h1 align="center">fhs-pth-thesis</h1>

<p align="center"><b>English</b> · <a href="i18n/README.de.md">Deutsch</a></p>

<p align="right"><a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue" alt="License: MIT"></a></p>

Unofficial LaTeX template for the bachelor thesis in the Physiotherapy programme
(Studiengang Physiotherapie) at Salzburg University of Applied Sciences (FH Salzburg).

It rebuilds the official FH Word template ("Formatvorlage", Moodle course) and implements the
requirements of the programme guideline *Leitfaden zur Erstellung von Bachelorarbeiten,
Version 5.0 (31 August 2026)* and the *Prüfungsordnung 6.4 (1 July 2026)*. The guideline asks
for the Word template: **ask your formal reviewer whether a LaTeX version is accepted.**

Students: the [quick start in German](i18n/README.de.md#schnellstart-ohne-installation-overleaf)
explains step by step how to write the thesis with this template, without prior knowledge.

## Quick start without installing anything (Overleaf)

For writing in the browser; nothing to install, no programming knowledge needed.

1. **[Download the template (ZIP)](https://github.com/Ollornog/fhs-pth-thesis/releases/latest/download/fhs-pth-thesis.zip)**: everything in one file, do not unpack it.
2. **[Open Overleaf](https://www.overleaf.com/project)** and sign in (a free account is enough).
3. **New Project** → **Upload Project** → choose the downloaded `fhs-pth-thesis.zip`.
4. Top left **Menu** → **Compiler**: choose **LuaLaTeX** (the template switches to it by itself
   if this is forgotten). Main document: `thesis.tex`.
5. Click the green **Recompile** button. The PDF appears on the right.
6. Enter your name, title and date in `metadata.tex`, write in `chapters/01-introduction.tex` and the
   following files. Snippets to copy (citations, tables, figures, abbreviations):
   [cheat sheet](CHEATSHEET.md).
7. References: in Zotero, right-click the collection → **Export Collection…** → format **BibLaTeX**,
   upload the file to Overleaf as `references.bib` (replace the example).

**Time limit:** Overleaf's free account stops compiling after 10 seconds. That is enough to start
with; a finished thesis of 40 pages takes longer. Then ask whether the FH has an Overleaf licence,
or continue on your own computer (next section).

The word count is in Overleaf under **Logs and output files**: search for `words of running text`.

**Problems or questions?** Write to [mail@ollornog.de](mailto:mail@ollornog.de) or open an
[issue](https://github.com/Ollornog/fhs-pth-thesis/issues).

## On your own computer

For the whole thesis; compiles without a time limit.

1. Install a TeX distribution and the editor TeXstudio:
   Windows: [MiKTeX](https://miktex.org/download) · macOS: [MacTeX](https://www.tug.org/mactex/) ·
   Linux: TeX Live from the package manager; editor: [TeXstudio](https://www.texstudio.org/).
2. [Download the template (ZIP)](https://github.com/Ollornog/fhs-pth-thesis/releases/latest/download/fhs-pth-thesis.zip) and unpack it into a folder.
3. In TeXstudio: **Options** → **Configure TeXstudio** → **Build**: default compiler **LuaLaTeX**,
   default bibliography tool **Biber**.
4. Open `thesis.tex`, press **F5**. MiKTeX asks once whether to install missing packages: confirm.

With your own installation `scripts/check-thesis.sh` also checks the requirements of the guideline
(Linux and macOS; on Windows in Git Bash).

Step by step per operating system, mostly without admin rights, with VS Code as an alternative
editor and the typical errors: [local installation guide](docs/local-install.md).

## Local installation with an AI assistant

AI tools that can run commands on your computer (Claude Code, Codex, Cursor, GitHub Copilot in
agent mode and others) can do the installation with you. Unpack the ZIP, open the tool in that
folder and paste:

```text
Read docs/local-install.md and set this up for my system. Ask before every installation step,
avoid admin rights where possible, and finish by building thesis.tex as a test.
```

A chat in the browser cannot install anything; there the same prompt walks you through the guide
step by step. For writing with such a tool the ZIP contains `AGENTS.md` (read by most tools
automatically; `CLAUDE.md` points to it): it explains the folder, the build and the rules for
citing. The responsibility for the text stays with you: follow the rules of FH Salzburg on AI use
and document every AI tool in the appendix (`\aiprompt`, LF 2.2).

## What is implemented

| Requirement | Source | Implementation |
|---|---|---|
| Order: title page, statutory declaration, abstracts DE/EN, contents, chapters, lists, bibliography, appendix | LF 5.1 | `thesis.tex` |
| Page numbers: Roman from I on the title page, Arabic from 1 at the introduction, appendix numbered separately | LF 5.1, 4.2.7 | class; appendix from 1 with "A" in the footer |
| Contents max. 3 levels, headings max. 4 levels | LF 5.1, 5.3.1 | `tocdepth`, `secnumdepth` |
| Chapters: introduction, methods, background, results, discussion (ends with recommendations for practice), conclusion | LF 4.2, formal review sheet | `chapters/` |
| Statutory declaration in the wording of the examination regulations, handwritten signature | PO § 24 (8), glossary | `\makedeclaration` |
| Abstract one page each in German and English, with keywords; separate PDF for upload | LF 5.1 | `abstractpage`, `abstract.tex`, warning if longer than one page |
| Lists of figures and tables only if present, list of abbreviations | LF 5.1 | automatic, `acro` |
| Figures and tables numbered through the whole thesis, captioned | LF 5.2.3 | `Tabelle 1: …` above, `Abbildung 1: …` below |
| APA style, current version | LF 5.4.1 | `biblatex-apa` (APA 7), Austrian German, hanging indent 0.5 cm |
| One example prompt per AI tool: date, name, link, prompt, result | LF 2.2 | `\aiprompt` in the appendix |
| 7,000–9,000 words of running text, ≥ 30 sources (empirical: ≥ 20), more than half journal articles, ≥ 10 sources in the results | LF 3.2.6, 4.3 | `scripts/check-thesis.sh` |
| Gender-inclusive language (otherwise "Nicht genügend") | LF 2.4 | `scripts/check-thesis.sh` lists common ungendered forms |

## Layout

Taken from the styles and the comments of the Word template: A4, margins left 3 cm, otherwise 2.5 cm; Arial 11 pt
(Arimo if Arial is not installed; same metrics), 1.5 lines, justified, no space between
paragraphs; headings 14 pt bold / 14 pt / 10 pt, numbers without final period; no header, page
number bottom right, front matter without visible page number; table caption above, figure
caption below, both centred, font in tables 10 pt; title page with FH logo and claim;
bibliography 10 pt with a hanging indent of 0.5 cm; abbreviations alphabetical; appendix with
"A" in the footer and its own page numbers. All values are in the "Layout" block of
`fhs-pth-thesis.cls`, each with its source. Decisions where the sources differ are recorded in
[`backlog/`](backlog/README.md) (ADR-2, ADR-3).

The FH logo and claim in `assets/` are trademarks of FH Salzburg and are used for theses of
this programme only.

## Usage

Requirements: TeX Live 2026 (or Overleaf) with LuaLaTeX and biber.

For your own thesis, take the ZIP of the latest release: it contains only the template,
`scripts/check-thesis.sh`, the guides for students and `AGENTS.md` for AI tools (list:
`.github/release_files`). The other files in `scripts/` and `tests/` of the repository are for
developing the template.

```sh
latexmk                      # builds build/thesis.pdf and build/abstract.pdf
scripts/check-thesis.sh      # checks scope, sources, abstracts, gendering
```

On Overleaf, set the compiler to LuaLaTeX. `scripts/check-thesis.sh` needs a local build.

1. Enter title, name, supervisor and submission date in `metadata.tex`. The date also dates the
   statutory declaration. Optionally `\signature{assets/signature.png}` puts an image of your signature on
   it (for the PDF upload; the examination regulations require a handwritten signature, so sign
   the printed copies by hand).
2. Write the chapters in `chapters/`, the abstracts in `frontmatter/`.
3. Replace `references.bib` with your own export (e.g. Zotero with Better BibTeX, format
   BibLaTeX). Check every reference by hand (LF 5.4.1).
4. Declare abbreviations in `abbreviations.tex`, use them with `\ac{ID}`.
5. For an empirical thesis use `\documentclass[empirical]{fhs-pth-thesis}`.

### Commands for the text

| Command | Purpose |
|---|---|
| `\researchquestion{…}` | research question in the introduction, indented |
| `\shortquote{…}` | direct quotation under 40 words |
| `\begin{longquote}[\parencite[12]{key}] … \end{longquote}` | direct quotation over 40 words |
| `\begin{landscapepage} … \end{landscapepage}` | landscape pages for wide tables (`longtable` may span pages), starting right here |
| `\begin{landscapepage*} … \end{landscapepage*}` | the same after the current page: the text fills the page first, no almost empty page before |
| `\tablefont` | compact table: 10 pt single-spaced, column gap 3 pt (`\tablefont[9]` is smaller, but deviates from the Word template's 10 pt) |
| `\tablenote{…}` | "Anmerkung." below a table, 9 pt |
| `\tablerowsep` | 3 pt space after a table row, keeps rows with several lines apart |
| `L{3cm}` | table column with fixed width, left-aligned |
| `\continuedcaption{…}` | second part of a split table: same number, "(Fortsetzung)", no second list entry |
| `\prepost{412}{516}{s}[+25]` | before-after values that line up in a column: 412 → 516 s (+25 %) |
| `\aiprompt{date}{AI}{link}{prompt}{result}` | AI documentation in the appendix (LF 2.2) |

Refer to every table and figure in the text (`Abbildung~\ref{fig:…}`, labels start with `tab:`
or `fig:`; checked by `scripts/check-thesis.sh`). A landscape page holds only its table; the rest of the last landscape page stays empty, the
text continues on the next portrait page. A heading that belongs to a landscape table goes inside
the `landscapepage` environment, before the table; otherwise it stays alone on the portrait page.

Tables and figures stand exactly where they are in the source, between two paragraphs, as the
Word template asks (placement `H` is the default; the price is some space at the bottom of a
page before a tall figure). `\begin{figure}[htbp]` lets a single float move. Wide tables read
better split into several narrow ones with short cells; the full extraction table goes to the
appendix, in landscape if needed.

Citations: `\parencite[12]{key}` gives "(Author, 2024, S. 12)", `\parencite[12--14]{key}`
"S. 12–14". biblatex-apa writes English titles in sentence case: protect proper nouns and
abbreviations in the .bib file with braces, e.g. `title = {Heat training before the {Tour de France}}`.

### Accompanying material and submission

- `templates/screening-protocol.xlsx`: empty screening protocol for a literature review (search,
  numbers for the PRISMA diagram, title/abstract screening, full texts).
- `tools/example_figures.py`: draws the example figures (bar chart, PRISMA 2020) in black and white,
  15.5 cm wide, Arial 10 pt; a model for own figures (Python with Pillow).
- `appendix/d-prisma-flow.tex`: the PRISMA 2020 flow diagram (databases and registers) as a TikZ
  pattern, in German; the numbers are macros (`\prismaDatabases`, `\prismaScreened`, …) at the top
  of the file. Template: Page et al. (2021), CC BY 4.0, see the comment in the file.
- A tidy submission folder:

```text
Abgabe/
├── Bachelorarbeit_<Nachname>.pdf        thesis (FHSYS, Turnitin, two printed copies)
├── Abstract_<Nachname>.pdf              abstracts, uploaded separately (LF 5.1)
├── Beiblatt_Zitierung_<Nachname>.pdf    citation supplement (Moodle, supervisor; LF 4.2.8)
├── Screening-Protokoll.xlsx             literature review only
└── Quellen/                             full texts, named after the citation
```

### Word count

The class counts the words of the running text while typesetting, like Word counts the finished
text: every paragraph from the introduction to the conclusion, including citations and
abbreviations; not counted are headings, tables, figures, captions, table notes and landscape
pages. The number is in the log (`words of running text`) and is checked by
`scripts/check-thesis.sh`.

Not part of the thesis and therefore not in this template: the citation supplement ("Beiblatt
zur Zitierung", LF 4.2.8), the Turnitin upload and the blocking notice ("Sperrvermerk", added by
the programme office).

## Development

`scripts/check.sh` builds the template and runs all tests (layout values, word count, checks,
repository hygiene). Contributions: [CONTRIBUTING.md](CONTRIBUTING.md). Plans and decisions:
[backlog](backlog/README.md).

## License

MIT, see [LICENSE](LICENSE). Not affiliated with or endorsed by FH Salzburg.
