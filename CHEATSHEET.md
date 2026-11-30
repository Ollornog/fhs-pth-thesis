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

## Citing (APA)

The key (`racinais_2015`) is in `references.bib`, in the first line of an entry exported from Zotero.

```latex
… erhöht die Leistung \parencite{racinais_2015}.            % (Racinais et al., 2015)
… erhöht die Leistung \parencite[12]{racinais_2015}.        % (Racinais et al., 2015, S. 12)
… erhöht die Leistung \parencite[12--14]{racinais_2015}.    % … S. 12–14
\textcite{racinais_2015} zeigen, dass …                     % Racinais et al. (2015) zeigen, dass …
… \parencite{nybo_2016,racinais_2015}.                      % mehrere Quellen, alphabetisch
```

For precise statements always give the page, also in indirect quotations (guideline 5.4.1).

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

Declare once in `abbreviations.tex`:

```latex
\DeclareAcronym{HA}{short = HA, long = Hitzeakklimatisation}
```

In the text always write `\ac{HA}`: the first use prints „Hitzeakklimatisation (HA)“, later only
„HA“, and the list of abbreviations is built automatically. If an abbreviation occurs only in a
table, also write `\acuse{HA}` once.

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

## Figure

Upload the picture (PNG, JPG or PDF) to the folder `figures/`.

```latex
Abbildung~\ref{fig:prisma} zeigt die Studienauswahl.

\begin{figure}
  \includegraphics[width=0.8\textwidth]{figures/prisma.png}
  \caption{PRISMA-Flussdiagramm (in Anlehnung an \textcite{page_2021})}
  \label{fig:prisma}
\end{figure}
```

## Wide table in landscape

```latex
\begin{landscapepage*}
\begin{longtable}{@{}p{5cm}p{8cm}p{10cm}@{}}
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

<br /><br />
<p align="right"><img src="docs/logo.png" alt="fhs-pth-thesis" width="60" height="60"></p>
