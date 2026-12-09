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

Zwischen einer Überschrift und der ersten Unterüberschrift steht immer ein einleitender Absatz
(zwei, drei Sätze: was das Kapitel der Reihe nach behandelt). `scripts/check-thesis.sh` prüft das.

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

Bei genauen Aussagen immer die Seite angeben, auch beim indirekten Zitat (Leitfaden 5.4.1). Nur
gedruckte Seitenzahlen verwenden, nie welche erfinden. Hat die Quelle keine (z. B. eine reine
Online-Zeitschrift), den Abschnitt angeben:

```latex
… \parencite[Abschnitt „Results“]{racinais_2015}.            % (Racinais et al., 2015, Abschnitt „Results“)
```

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

In `abbreviations.tex` einmal anlegen; jede dort angelegte Abkürzung steht im
Abkürzungsverzeichnis (alphabetisch), also nur anlegen, was die Arbeit verwendet:

```latex
\DeclareAcronym{HA}{short = HA, long = Hitzeakklimatisation}
```

Im Text immer `\ac{HA}` schreiben: Beim ersten Mal erscheint „Hitzeakklimatisation (HA)“, danach
nur „HA“. In Tabellen und Abbildungen druckt `\ac{HA}` immer die Kurzform; die Abkürzung dann in
der Tabellenanmerkung erklären (`\tablenote{HA = Hitzeakklimatisation.}`).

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

## Tabellen gut gestalten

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

- **Spalten** mit fester Breite und linksbündig: `L{3cm}`. Die Breiten zusammen ergeben etwa
  14,8 cm (mit den Abständen 15,5 cm, die Textbreite).
- **Schlank** halten: im Hauptteil 4 bis 5 Spalten mit kurzen Zellen; die vollständige Tabelle
  gehört in den Anhang, dort bei Bedarf im Querformat.
- **Eine Zeile je Studie.** Muss eine Zelle umbrechen, gezielt mit `\newline`, und in allen
  betroffenen Zellen der Zeile gleich.
- **Anmerkung** unter der Tabelle mit `\tablenote{…}`: Abkürzungen der Tabelle erklären, Fußnoten
  als hochgestellte Buchstaben (`\textsuperscript{a}`).
- **Zu lang für eine Seite:** an einer inhaltlichen Grenze teilen; der zweite Teil ist eine neue
  Tabelle mit `\continuedcaption{Merkmale der eingeschlossenen Studien}` statt `\caption`
  (gleiche Nummer, Zusatz „(Fortsetzung)“). Die Anmerkung steht nur unter dem letzten Teil.

**Vorher-Nachher-Werte**, die untereinander fluchten (Spalte mindestens 4,1 cm):

```latex
\textcite{nybo_2016} & Zeitfahren & \prepost{412}{516}{s}[+25]\\   % 412 → 516 s (+25 %)
```

## Text zwischen Tabellen und Abbildungen

Tabellen und Abbildungen stehen genau dort, wo sie im Text stehen. Passt eine nicht mehr auf die
Seite, rutscht sie auf die nächste, und der Rest der Seite bleibt leer. Deshalb vor und nach jeder
Tabelle oder Abbildung einen Absatz schreiben und nie zwei direkt hintereinander setzen; eine
hohe Abbildung etwas kleiner machen (`width=0.8\textwidth`).

## Abbildung

Das Bild (PNG, JPG oder PDF) in den Ordner `figures/` hochladen. Eigene Abbildungen: 15,5 cm
breit, Arial 10 pt, Überschrift in der Abbildung 11 pt fett, schwarz-weiß mit Schraffur oder
Markerformen statt Farben (Druck, Farbsehschwäche). Vorbild zum Nachbauen:
`tools/example_figures.py` (zeichnet ein Balkendiagramm und ein PRISMA-Flussdiagramm).

```latex
Abbildung~\ref{fig:prisma} zeigt die Studienauswahl.

\begin{figure}
  \includegraphics[width=0.8\textwidth]{figures/prisma.png}
  \caption{PRISMA-Flussdiagramm (eigene Darstellung in Anlehnung an \textcite{page_2021})}
  \label{fig:prisma}
\end{figure}
```

## Breite Tabelle im Querformat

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
| Viel leerer Platz unten auf einer Seite | Tabelle oder Abbildung passte nicht mehr; siehe „Text zwischen Tabellen und Abbildungen“ |

Hilft nichts davon: Schreib an [mail@ollornog.de](mailto:mail@ollornog.de).

<br /><br />
<p align="right"><img src="../docs/logo.png" alt="fhs-pth-thesis" width="60" height="60"></p>
