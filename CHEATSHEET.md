# Cheat sheet: text snippets to copy

<b>English</b> · <a href="i18n/CHEATSHEET.de.md">Deutsch</a>
<br /><br />

Everything here can be copied into the chapter files (`chapters/01-introduction.tex` etc.).
Replace the placeholders in `<…>`. The example text in the snippets is German, like the thesis.

## Basic rules

- **New paragraph:** an empty line. A single line break in the source changes nothing.
- **Comment:** everything after `%` is not printed. The hints in the chapter files are comments.
- **Special characters:** write `%`, `&`, `_`, `#` and `$` as `\%`, `\&`, `\_`, `\#` and `\$`.
- **Quotation marks:** `\enquote{Text}` gives „Text“.
- **Gender star:** just type it, `Physiotherapeut*innen` works.
- **Dash:** `--` gives –, e.g. `Seite 12--14`.

## Headings

```latex
\chapter{Ergebnisse}          % 1   (höchstens 4 Ebenen)
\section{Hitze}               % 1.1
\subsection{Kerntemperatur}   % 1.1.1
\subsubsection{Messung}       % 1.1.1.1 (nicht im Inhaltsverzeichnis)
```

Between a heading and its first subheading there is always an introductory paragraph (two or three
sentences on what the chapter covers in turn). `scripts/check-thesis.sh` checks it.

## Citing (APA)

The key (`racinais_2015`) is in `references.bib`, in the first line of an entry exported from Zotero.

```latex
… erhöht die Leistung \parencite{racinais_2015}.            % (Racinais et al., 2015)
… erhöht die Leistung \parencite[12]{racinais_2015}.        % (Racinais et al., 2015, S. 12)
… erhöht die Leistung \parencite[12--14]{racinais_2015}.    % … S. 12–14
\textcite{racinais_2015} zeigen, dass …                     % Racinais et al. (2015) zeigen, dass …
… \parencite{nybo_2016,racinais_2015}.                      % mehrere Quellen, alphabetisch
```

For precise statements always give the page, also in indirect quotations (guideline 5.4.1). Use only
printed page numbers, never invent one. If the source has none (e.g. an online-only journal), give the
section:

```latex
… \parencite[Abschnitt „Results“]{racinais_2015}.            % (Racinais et al., 2015, Abschnitt „Results“)
```

## Direct quotations

```latex
Kurz (unter 40 Wörtern): \shortquote{wörtlicher Text} \parencite[12]{racinais_2015}.

\begin{longquote}[\parencite[12]{racinais_2015}]
Langes wörtliches Zitat über 40 Wörter …
\end{longquote}
```

## Research question

```latex
\researchquestion{Welchen Einfluss hat … auf …?}
```

## Lists

```latex
\begin{itemize}
  \item erster Punkt
  \item zweiter Punkt
\end{itemize}
```

Numbered: `enumerate` instead of `itemize`.

## Footnote

```latex
… Text.\footnote{Ergänzung in der Fußnote.}
```

## Abbreviations

Declare once in `abbreviations.tex`; every abbreviation declared there appears in the list of
abbreviations (alphabetical), so declare only what the thesis uses:

```latex
\DeclareAcronym{HA}{short = HA, long = Hitzeakklimatisation}
```

In the text always write `\ac{HA}`: the first use prints „Hitzeakklimatisation (HA)“, later only
„HA“. In tables and figures `\ac{HA}` always prints the short form; explain it in the table note
(`\tablenote{HA = Hitzeakklimatisation.}`).

## Table

```latex
Tabelle~\ref{tab:studien} zeigt die eingeschlossenen Studien.

\begin{table}
  \caption{Eingeschlossene Studien}
  \label{tab:studien}
  \begin{tabularx}{\textwidth}{@{}lXl@{}}
    \toprule
    \textbf{Studie} & \textbf{Intervention} & \textbf{Design}\\
    \midrule
    \textcite{racinais_2015} & Training in der Hitze & RCT\\ \tablerowsep
    \textcite{nybo_2016} & Kontrolle & Kohorte\\
    \bottomrule
  \end{tabularx}
  \tablenote{Eigene Darstellung.}
\end{table}

Danach geht der Text weiter.
```

- Columns are separated by `&`, every row ends with `\\`.
- `X` is a column that wraps; `l` means left, `c` centred.
- Always refer to the table in the text; `scripts/check-thesis.sh` checks it.

## Designing tables well

```latex
\begin{table}
  \caption{Merkmale der eingeschlossenen Studien}
  \label{tab:merkmale}
  \tablefont
  \begin{tabular}{@{}L{3.0cm}L{3.4cm}L{4.2cm}L{4.2cm}@{}}
    \toprule
    \textbf{Studie} & \textbf{Stichprobe} & \textbf{Intervention} & \textbf{Ergebnis}\\
    \midrule
    \textcite{racinais_2015} & 24 Personen & HA, 6 Wochen & Verbesserung\textsuperscript{a}\\ \tablerowsep
    \textcite{nybo_2016} & 40 Personen & Training\newline 3-mal pro Woche & kein Unterschied\newline zur Kontrolle\\
    \bottomrule
  \end{tabular}
  \tablenote{HA = Hitzeakklimatisation. \textsuperscript{a} Nur in der Hitze.}
\end{table}
```

- **Columns** with a fixed width, left-aligned: `L{3cm}`. The widths add up to about 14.8 cm
  (15.5 cm with the gaps, the text width).
- **Keep them slim:** 4 to 5 columns with short cells in the main text; the full table goes to the
  appendix, in landscape if needed.
- **One row per study.** If a cell must wrap, do it on purpose with `\newline`, the same in all
  affected cells of the row.
- **Note** below the table with `\tablenote{…}`: explain the table's abbreviations, footnotes as
  superscript letters (`\textsuperscript{a}`).
- **Too long for one page:** split at a boundary in the content; the second part is a new table
  with `\continuedcaption{Merkmale der eingeschlossenen Studien}` instead of `\caption` (same
  number, "(Fortsetzung)" added). The note goes only below the last part.

**Before-after values** that line up (column at least 4.1 cm):

```latex
\textcite{nybo_2016} & Zeitfahren & \prepost{412}{516}{s}[+25]\\   % 412 → 516 s (+25 %)
```

## Text between tables and figures

Tables and figures stand exactly where they are in the text. If one no longer fits on the page, it
moves to the next one and the rest of the page stays empty. So write a paragraph before and after
every table or figure, never put two directly after each other, and make a tall figure a bit
smaller (`width=0.8\textwidth`).

## Figure

Upload the picture (PNG, JPG or PDF) to the folder `figures/`. Own figures: 15.5 cm wide, Arial
10 pt, heading inside the figure 11 pt bold, black and white with hatching or marker shapes instead
of colours (printing, colour vision deficiency). Model to adapt: `tools/example_figures.py` (draws
a bar chart and a PRISMA flow diagram).

```latex
Abbildung~\ref{fig:prisma} zeigt die Studienauswahl.

\begin{figure}
  \includegraphics[width=0.8\textwidth]{figures/prisma.png}
  \caption{PRISMA-Flussdiagramm (eigene Darstellung in Anlehnung an \textcite{page_2021})}
  \label{fig:prisma}
\end{figure}
```

## Wide table in landscape

```latex
\begin{landscapepage*}
\tablefont
\begin{longtable}{@{}L{5cm}L{8cm}L{10cm}@{}}
  \caption{Ausgeschlossene Volltexte}\label{tab:ausgeschlossen}\\
  \toprule
  \textbf{Studie} & \textbf{Titel} & \textbf{Grund}\\
  \midrule
  \endhead
  \bottomrule
  \endfoot
  \textcite{nybo_2016} & … & …\\
\end{longtable}
\end{landscapepage*}
```

## AI documentation in the appendix (guideline 2.2)

```latex
\aiprompt
  {30.11.2026}
  {Name des KI-Werkzeugs}
  {https://example.org}
  {Der verwendete Prompt.}
  {Das Ergebnis.}
```

## Common error messages

| Message | Cause |
|---|---|
| `Undefined control sequence` | command misspelled, e.g. `\parenctie` |
| `Missing $ inserted` | `_` or `^` in the text, write `\_` |
| `Misplaced alignment tab character &` | `&` in the text, write `\&` |
| `File … not found` | picture not in `figures/` or name misspelled |
| A citation shows as a **bold** key | key missing in `references.bib` or misspelled |
| `Citation … undefined` | compile again; if it stays, see the row above |
| Much empty space at the bottom of a page | a table or figure no longer fitted; see "Text between tables and figures" |

If none of this helps: write to [mail@ollornog.de](mailto:mail@ollornog.de).

<br /><br />
<p align="right"><img src="docs/logo.png" alt="fhs-pth-thesis" width="60" height="60"></p>
