# Spickzettel: Textbausteine zum Kopieren

<a href="../CHEATSHEET.md">English</a> · <b>Deutsch</b>
<br /><br />

Alles hier kann man kopieren und an der passenden Stelle in die Kapiteldateien
(`chapters/01-introduction.tex` usw.) einfügen. Platzhalter in `<…>` ersetzen.

## Grundregeln

- **Neuer Absatz:** eine Leerzeile. Ein einfacher Zeilenumbruch im Quelltext ändert nichts.
- **Kommentar:** Alles nach `%` wird nicht gedruckt. Die Hinweise in den Kapiteldateien sind solche Kommentare.
- **Sonderzeichen:** `%`, `&`, `_`, `#` und `$` als `\%`, `\&`, `\_`, `\#` und `\$` schreiben.
- **Anführungszeichen:** `\enquote{Text}` ergibt „Text“.
- **Gendern:** einfach tippen, `Physiotherapeut*innen` funktioniert so.
- **Gedankenstrich:** `--` ergibt –, z. B. `Seite 12--14`.

## Überschriften

```latex
\chapter{Ergebnisse}          % 1   (höchstens 4 Ebenen)
\section{Hitze}               % 1.1
\subsection{Kerntemperatur}   % 1.1.1
\subsubsection{Messung}       % 1.1.1.1 (nicht im Inhaltsverzeichnis)
```

## Zitieren (APA)

Der Schlüssel (`racinais_2015`) steht in `references.bib`, bei Zotero-Export in der ersten Zeile
eines Eintrags.

```latex
… erhöht die Leistung \parencite{racinais_2015}.            % (Racinais et al., 2015)
… erhöht die Leistung \parencite[12]{racinais_2015}.        % (Racinais et al., 2015, S. 12)
… erhöht die Leistung \parencite[12--14]{racinais_2015}.    % … S. 12–14
\textcite{racinais_2015} zeigen, dass …                     % Racinais et al. (2015) zeigen, dass …
… \parencite{nybo_2016,racinais_2015}.                      % mehrere Quellen, alphabetisch
```

Bei genauen Aussagen immer die Seite angeben, auch beim indirekten Zitat (Leitfaden 5.4.1).

## Direkte Zitate

```latex
Kurz (unter 40 Wörtern): \shortquote{wörtlicher Text} \parencite[12]{racinais_2015}.

\begin{longquote}[\parencite[12]{racinais_2015}]
Langes wörtliches Zitat über 40 Wörter …
\end{longquote}
```

## Forschungsfrage

```latex
\researchquestion{Welchen Einfluss hat … auf …?}
```

## Aufzählung

```latex
\begin{itemize}
  \item erster Punkt
  \item zweiter Punkt
\end{itemize}
```

Nummeriert: `enumerate` statt `itemize`.

## Fußnote

```latex
… Text.\footnote{Ergänzung in der Fußnote.}
```

## Abkürzungen

In `abbreviations.tex` einmal anlegen:

```latex
\DeclareAcronym{HA}{short = HA, long = Hitzeakklimatisation}
```

Im Text immer `\ac{HA}` schreiben: Beim ersten Mal erscheint „Hitzeakklimatisation (HA)“, danach
nur „HA“, und das Abkürzungsverzeichnis entsteht von selbst. Kommt eine Abkürzung nur in einer
Tabelle vor, zusätzlich einmal `\acuse{HA}` schreiben.

## Tabelle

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

- Spalten werden mit `&` getrennt, jede Zeile endet mit `\\`.
- `X` ist eine Spalte, die umbricht; `l` heißt links, `c` mittig.
- Im Text immer auf die Tabelle verweisen, das prüft `scripts/check-thesis.sh`.

## Abbildung

Das Bild (PNG, JPG oder PDF) in den Ordner `figures/` hochladen.

```latex
Abbildung~\ref{fig:prisma} zeigt die Studienauswahl.

\begin{figure}
  \includegraphics[width=0.8\textwidth]{figures/prisma.png}
  \caption{PRISMA-Flussdiagramm (in Anlehnung an \textcite{page_2021})}
  \label{fig:prisma}
\end{figure}
```

## Breite Tabelle im Querformat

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

## KI-Dokumentation im Anhang (Leitfaden 2.2)

```latex
\aiprompt
  {30.11.2026}
  {Name des KI-Werkzeugs}
  {https://example.org}
  {Der verwendete Prompt.}
  {Das Ergebnis.}
```

## Häufige Fehlermeldungen

| Meldung | Ursache |
|---|---|
| `Undefined control sequence` | Befehl falsch geschrieben, z. B. `\parenctie` |
| `Missing $ inserted` | `_` oder `^` im Text, als `\_` schreiben |
| `Misplaced alignment tab character &` | `&` im Text, als `\&` schreiben |
| `File … not found` | Bild nicht in `figures/` oder Name falsch geschrieben |
| Zitat erscheint als **fett** gedruckter Schlüssel | Schlüssel fehlt in `references.bib` oder ist falsch geschrieben |
| `Citation … undefined` | Nochmal kompilieren; bleibt es, siehe Zeile davor |

<br /><br />
<p align="right"><img src="../docs/logo.png" alt="fhs-pth-thesis" width="60" height="60"></p>
