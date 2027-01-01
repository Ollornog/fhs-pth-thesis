<p align="center"><img src="../docs/logo.png" alt="fhs-pth-thesis" width="250" height="250"></p>

<h1 align="center">fhs-pth-thesis</h1>

<p align="center"><a href="../README.md">English</a> · <b>Deutsch</b></p>

<p align="right"><a href="../LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue" alt="Lizenz: MIT"></a></p>

Inoffizielle LaTeX-Vorlage für die Bachelorarbeit im Studiengang Physiotherapie der
Fachhochschule Salzburg.

Sie bildet die Word-Formatvorlage der FH (Moodle-Kurs) nach und setzt die Vorgaben des
*Leitfadens zur Erstellung von Bachelorarbeiten, Version 5.0 vom 31. August 2026* und der
*Prüfungsordnung 6.4 vom 1. Juli 2026* um. Der Leitfaden verlangt die Word-Vorlage: **vorher mit
der Formalbegutachtung klären, ob eine LaTeX-Fassung akzeptiert wird.**

Studierende: Der [Schnellstart](#schnellstart-ohne-installation-overleaf) erklärt Schritt für
Schritt, wie man die Arbeit mit dieser Vorlage schreibt, ohne Vorkenntnisse.

## Schnellstart ohne Installation (Overleaf)

Zum Schreiben im Browser; nichts installieren, keine Programmierkenntnisse nötig.

1. **[Vorlage herunterladen (ZIP)](https://github.com/Ollornog/fhs-pth-thesis/releases/latest/download/fhs-pth-thesis.zip)**: alles in einer Datei, nicht entpacken.
2. **[Overleaf öffnen](https://www.overleaf.com/project)** und anmelden (ein kostenloses Konto reicht).
3. **New Project** → **Upload Project** → die heruntergeladene `fhs-pth-thesis.zip` auswählen.
4. Links oben **Menu** → **Compiler**: **LuaLaTeX** einstellen (vergessen? Die Vorlage nimmt es
   trotzdem). Main document: `thesis.tex`.
5. Grünen Knopf **Recompile** drücken. Rechts erscheint das PDF.
6. Name, Titel und Datum in `metadata.tex` eintragen, in `chapters/01-introduction.tex` und den
   folgenden Dateien schreiben. Textbausteine zum Kopieren (Zitate, Tabellen, Abbildungen,
   Abkürzungen): [Spickzettel](CHEATSHEET.de.md).
7. Literatur: in Zotero die Sammlung rechts anklicken → **Sammlung exportieren…** → Format
   **BibLaTeX**, die Datei in Overleaf als `references.bib` hochladen (das Beispiel ersetzen).

**Zeitlimit:** Das Gratis-Konto von Overleaf bricht das Kompilieren nach 10 Sekunden ab. Für den
Anfang reicht das, eine fertige Arbeit mit 40 Seiten braucht länger. Dann fragen, ob die FH eine
Overleaf-Lizenz hat, oder auf dem eigenen Rechner weiterarbeiten (nächster Abschnitt).

Die Wortzahl steht in Overleaf unter **Logs and output files**: nach `words of running text` suchen.

**Probleme oder Fragen?** Schreib an [mail@ollornog.de](mailto:mail@ollornog.de) oder lege ein
[Issue](https://github.com/Ollornog/fhs-pth-thesis/issues) an.

## Auf dem eigenen Rechner

Für die ganze Arbeit; kompiliert ohne Zeitlimit.

1. Eine TeX-Distribution und den Editor TeXstudio installieren:
   Windows: [MiKTeX](https://miktex.org/download) · macOS: [MacTeX](https://www.tug.org/mactex/) ·
   Linux: TeX Live aus der Paketverwaltung; Editor: [TeXstudio](https://www.texstudio.org/).
2. [Vorlage herunterladen (ZIP)](https://github.com/Ollornog/fhs-pth-thesis/releases/latest/download/fhs-pth-thesis.zip) und in einen Ordner entpacken.
3. In TeXstudio: **Optionen** → **TeXstudio konfigurieren** → **Erzeugen**: Standard-Compiler
   **LuaLaTeX**, Standard-Literaturverzeichnisprogramm **Biber**.
4. `thesis.tex` öffnen, **F5** drücken. MiKTeX fragt einmal, ob fehlende Pakete installiert werden
   sollen: bestätigen.

Mit eigener Installation prüft `scripts/check-thesis.sh` zusätzlich die Vorgaben des Leitfadens
(Linux und macOS; unter Windows in der Git Bash).

Schritt für Schritt je Betriebssystem, meist ohne Administratorrechte, mit VS Code als
Editor-Alternative und den typischen Fehlern: [Anleitung zur lokalen Installation](local-install.de.md).

## Lokale Installation mit einem KI-Assistenten

KI-Werkzeuge, die Befehle auf deinem Rechner ausführen können (Claude Code, Codex, Cursor, GitHub
Copilot im Agent-Modus und andere), können die Installation mit dir zusammen erledigen. Das ZIP
entpacken, das Werkzeug in diesem Ordner öffnen und einfügen:

```text
Lies i18n/local-install.de.md und richte das für mein System ein. Frag vor jedem
Installationsschritt nach, vermeide Administratorrechte, wo es geht, und baue zum Schluss
thesis.tex als Test.
```

Ein Chat im Browser kann nichts installieren; dort führt derselbe Prompt Schritt für Schritt durch
die Anleitung. Für das Schreiben mit so einem Werkzeug liegt im ZIP `AGENTS.md` (die meisten
Werkzeuge lesen sie von selbst; `CLAUDE.md` verweist darauf): Sie erklärt den Ordner, den Bau und
die Regeln fürs Zitieren. Die Verantwortung für den Text bleibt bei dir: Halte dich an die Regeln
der FH Salzburg zur KI-Nutzung und dokumentiere jedes KI-Werkzeug im Anhang (`\aiprompt`, LF 2.2).

## Was umgesetzt ist

| Vorgabe | Quelle | Umsetzung |
|---|---|---|
| Reihenfolge: Titelblatt, Eidesstattliche Erklärung, Zusammenfassung/Abstract, Inhaltsverzeichnis, Kapitel, Verzeichnisse, Literatur, Anhang | LF 5.1 | `thesis.tex` |
| Seitenzählung römisch ab I auf dem Titelblatt, arabisch ab 1 bei der Einleitung, Anhang eigene Zählung | LF 5.1, 4.2.7 | Klasse; Anhang ab 1 mit „A“ in der Fußzeile |
| Inhaltsverzeichnis max. 3 Ebenen, Überschriften max. 4 Ebenen | LF 5.1, 5.3.1 | `tocdepth`, `secnumdepth` |
| Kapitel: Einleitung, Methodik, Theoretischer Hintergrund, Ergebnisse, Diskussion (mit Fazit für die Praxis), Conclusio | LF 4.2, Formalprotokoll | `chapters/` |
| Eidesstattliche Erklärung im Wortlaut der Prüfungsordnung, eigenhändige Unterschrift | PO § 24 Abs. 8, Begriffsbestimmungen | `\makedeclaration` |
| Zusammenfassung und Abstract je einseitig mit Schlüsselwörtern, gesondert als PDF | LF 5.1 | `abstractpage`, `abstract.tex`, Warnung bei mehr als einer Seite |
| Abbildungs- und Tabellenverzeichnis nur wenn vorhanden, Abkürzungsverzeichnis | LF 5.1 | automatisch, `acro` |
| Abbildungen und Tabellen durchgehend nummeriert und beschriftet | LF 5.2.3 | `Tabelle 1: …` oben, `Abbildung 1: …` unten |
| APA in der aktuellen Version | LF 5.4.1 | `biblatex-apa` (APA 7), österreichisches Deutsch, hängender Einzug 0,5 cm |
| Je KI-Werkzeug ein Beispielprompt mit Datum, Name, Weblink, Prompt, Ergebnis | LF 2.2 | `\aiprompt` im Anhang |
| 7.000–9.000 Wörter Fließtext, ≥ 30 Quellen (empirisch ≥ 20), mehr als die Hälfte Zeitschriftenartikel, ≥ 10 Quellen im Ergebnisteil | LF 3.2.6, 4.3 | `scripts/check-thesis.sh` |
| Gleichstellungsorientierte Sprache (sonst „Nicht genügend“) | LF 2.4 | `scripts/check-thesis.sh` meldet häufige ungegenderte Formen |

## Layout

Nach den Formatvorlagen und Kommentaren der Word-Datei: A4, Rand links 3 cm, sonst 2,5 cm; Arial 11 pt (ohne
installiertes Arial die maßgleiche Arimo), 1,5-zeilig, Blocksatz, kein Abstand zwischen
Absätzen; Überschriften 14 pt fett / 14 pt / 10 pt, Nummern ohne Schlusspunkt; keine Kopfzeile,
Seitenzahl rechts unten, Vorspann ohne sichtbare Seitenzahl; Tabellentitel oben,
Abbildungstitel unten, beide zentriert, Schrift in Tabellen 10 pt; Titelblatt mit FH-Logo und
Claim; Literaturverzeichnis 10 pt mit hängendem Einzug 0,5 cm; Abkürzungen alphabetisch; Anhang mit „A“ in der Fußzeile und eigener Zählung. Alle Werte stehen mit Quelle
im Block „Layout“ in `fhs-pth-thesis.cls`. Wo die Quellen voneinander abweichen, ist die
Entscheidung im [Backlog](../backlog/README.md) festgehalten (ADR-2, ADR-3).

FH-Logo und Claim in `assets/` sind Marken der FH Salzburg und nur für Arbeiten dieses
Studiengangs gedacht.

## Verwendung

Voraussetzung: TeX Live 2026 (oder Overleaf) mit LuaLaTeX und biber.

Für die eigene Arbeit das ZIP des neuesten Releases nehmen: Es enthält nur die Vorlage,
`scripts/check-thesis.sh`, die Anleitungen für Studierende und `AGENTS.md` für KI-Werkzeuge (Liste:
`.github/release_files`). Die übrigen Dateien in `scripts/` und `tests/` des Repos dienen der
Entwicklung der Vorlage.

```sh
latexmk                      # erzeugt build/thesis.pdf und build/abstract.pdf
scripts/check-thesis.sh      # prüft Umfang, Quellen, Abstracts, Gendern
```

Auf Overleaf als Compiler LuaLaTeX einstellen. `scripts/check-thesis.sh` braucht einen lokalen
Build.

1. Titel, Name, Betreuung und Abgabedatum in `metadata.tex` eintragen. Das Datum steht auch auf
   der Eidesstattlichen Erklärung. Optional setzt `\signature{assets/signature.png}` ein Bild der
   Unterschrift darauf (für den PDF-Upload; die Prüfungsordnung verlangt eine eigenhändige
   Unterschrift, die gedruckten Exemplare also von Hand unterschreiben).
2. Kapitel in `chapters/` schreiben, Zusammenfassung und Abstract in `frontmatter/`.
3. `references.bib` durch den eigenen Export ersetzen (z. B. Zotero mit Better BibTeX, Format
   BibLaTeX). Jede Angabe von Hand prüfen (LF 5.4.1).
4. Abkürzungen in `abbreviations.tex` anlegen und mit `\ac{ID}` verwenden.
5. Für eine empirische Arbeit `\documentclass[empirical]{fhs-pth-thesis}`.

### Befehle für den Text

| Befehl | Zweck |
|---|---|
| `\researchquestion{…}` | Forschungsfrage in der Einleitung, eingerückt |
| `\shortquote{…}` | direktes Zitat unter 40 Wörtern |
| `\begin{longquote}[\parencite[12]{key}] … \end{longquote}` | direktes Zitat über 40 Wörter |
| `\begin{landscapepage} … \end{landscapepage}` | Querformatseiten für breite Tabellen (`longtable` darf umbrechen), beginnen genau hier |
| `\begin{landscapepage*} … \end{landscapepage*}` | dasselbe nach der laufenden Seite: der Text füllt erst die Seite, keine fast leere Seite davor |
| `\tablefont` | kompakte Tabelle: 10 pt einzeilig, Spaltenabstand 3 pt (`\tablefont[9]` ist kleiner, weicht aber von den 10 pt der Formatvorlage ab) |
| `\tablenote{…}` | „Anmerkung.“ unter einer Tabelle, 9 pt |
| `\tablerowsep` | 3 pt Abstand nach einer Tabellenzeile, hält mehrzeilige Zeilen auseinander |
| `L{3cm}` | Tabellenspalte mit fester Breite, linksbündig |
| `\continuedcaption{…}` | zweiter Teil einer geteilten Tabelle: gleiche Nummer, „(Fortsetzung)“, kein zweiter Verzeichniseintrag |
| `\prepost{412}{516}{s}[+25]` | Vorher-Nachher-Werte, die in einer Spalte fluchten: 412 → 516 s (+25 %) |
| `\aiprompt{Datum}{KI}{Link}{Prompt}{Ergebnis}` | KI-Dokumentation im Anhang (LF 2.2) |

Jede Tabelle und Abbildung im Text erwähnen (`Abbildung~\ref{fig:…}`, Labels beginnen mit `tab:`
oder `fig:`; prüft `scripts/check-thesis.sh`). Eine Querformatseite trägt nur ihre Tabelle; der Rest der letzten Querseite bleibt leer, der Text
geht auf der nächsten Hochformatseite weiter. Eine Überschrift, die zu einer Querformat-Tabelle
gehört, steht in der `landscapepage`-Umgebung vor der Tabelle; sonst bleibt sie allein auf der
Hochformatseite stehen.

Tabellen und Abbildungen stehen genau dort, wo sie im Quelltext stehen, zwischen zwei Absätzen,
wie es die Word-Vorlage verlangt (Platzierung `H` ist Standard; der Preis ist etwas Leerraum am
Seitenende vor einer hohen Abbildung). `\begin{figure}[htbp]` lässt eine einzelne Abbildung
wandern. Breite Tabellen lesen sich besser als mehrere schmale mit kurzen Zellen; die vollständige
Extraktionstabelle gehört in den Anhang, dort bei Bedarf im Querformat.

Zitieren: `\parencite[12]{key}` ergibt „(Autor, 2024, S. 12)“, `\parencite[12--14]{key}`
„S. 12–14“. biblatex-apa setzt englische Titel in Satzschreibung: Eigennamen und Abkürzungen in
der .bib-Datei in Klammern schützen, z. B. `title = {Heat training before the {Tour de France}}`.

### Begleitmaterial und Abgabe

- `templates/screening-protocol.xlsx`: leeres Screening-Protokoll für eine Literaturarbeit (Suche,
  Zahlen für das PRISMA-Diagramm, Screening nach Titel und Abstract, Volltexte).
- `tools/example_figures.py`: zeichnet die Beispielabbildungen (Balkendiagramm, PRISMA 2020) in
  Schwarz-Weiß, 15,5 cm breit, Arial 10 pt; Vorbild für eigene Abbildungen (Python mit Pillow).
- `appendix/d-prisma-flow.tex`: das PRISMA-2020-Flussdiagramm (Datenbanken und Register) als TikZ-Muster
  auf Deutsch; die Zahlen sind Makros (`\prismaDatabases`, `\prismaScreened`, …) am Anfang der Datei.
  Vorlage: Page et al. (2021), CC BY 4.0, siehe Kommentar in der Datei.
- Ein aufgeräumter Abgabeordner:

```text
Abgabe/
├── Bachelorarbeit_<Nachname>.pdf        Arbeit (FHSYS, Turnitin, zwei gedruckte Exemplare)
├── Abstract_<Nachname>.pdf              Zusammenfassung/Abstract, gesondert hochladen (LF 5.1)
├── Beiblatt_Zitierung_<Nachname>.pdf    Beiblatt zur Zitierung (Moodle, Fachbetreuung; LF 4.2.8)
├── Screening-Protokoll.xlsx             nur bei Literaturarbeiten
└── Quellen/                             Volltexte, nach dem Kurzbeleg benannt
```

### Wortzählung

Die Klasse zählt die Wörter des Fließtexts beim Setzen, so wie Word den fertigen Text zählt:
jeden Absatz von der Einleitung bis zur Conclusio, mit Kurzbelegen und Abkürzungen; nicht
gezählt werden Überschriften, Tabellen, Abbildungen, Beschriftungen, Tabellenanmerkungen und
Querformatseiten. Die Zahl steht im Log (`words of running text`) und wird von
`scripts/check-thesis.sh` geprüft.

Nicht Teil der Arbeit und daher nicht in der Vorlage: das Beiblatt zur Zitierung (LF 4.2.8),
der Turnitin-Upload und der Sperrvermerk (setzt die Studiengangsadministration).

## Entwicklung

`scripts/check.sh` baut die Vorlage und führt alle Tests aus (Layoutwerte, Wortzählung,
Prüfungen, Repo-Hygiene). Mitwirken: [CONTRIBUTING](CONTRIBUTING.de.md). Pläne und
Entscheidungen: [Backlog](../backlog/README.md).

## Lizenz

MIT, siehe [LICENSE](../LICENSE). Keine offizielle Vorlage der FH Salzburg.
