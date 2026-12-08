# Mitwirken

<a href="../CONTRIBUTING.md">English</a> · <b>Deutsch</b>
<br /><br />

Danke für die Zeit. Korrekturen sind willkommen, besonders wenn sich der Leitfaden, die
Prüfungsordnung oder die Word-Formatvorlage ändern.

## Grundregeln

1. **Jeder Layoutwert hat eine Quelle.** Sie steht im Kommentar der Klasse: Abschnitt des
   Leitfadens („LF 5.1“), Prüfungsordnung („PO § 24“) oder Formatvorlage der Word-Datei („Word“).
   Ein Wert ohne Quelle ist geraten.
2. **Tests gehören zur Änderung.** Wer Layout oder Prüfungen ändert, ändert im selben Commit einen
   Test. Doku und `CHANGELOG.md` gehen mit.
3. **Die Suite ist wiederholbar.** Derselbe Commit gibt dieselbe Antwort: Der Workflow
   `nightly-repeat` fährt die volle Suite jede Nacht mit neuen Commits zweimal auf `main` und ist
   rot, wenn die beiden Läufe abweichen.
4. **Keine personenbezogenen Daten.** Keine Namen von Studierenden oder Betreuenden, keine echten
   Arbeiten. Beispielinhalte sind Platzhaltertext und erfundene Quellen.

## Ablauf

Auf einem Feature-Branch arbeiten und einen Pull Request öffnen; die CI läuft im Pull Request und
auf `main`.

```bash
git switch -c meine-aenderung
git config core.hooksPath .githooks    # einmal je Klon
# ... ändern, dann:
./scripts/check.sh
git commit -am "Die Änderung beschreiben, nicht den Diff"
git push -u origin meine-aenderung
```

Voraussetzungen: TeX Live 2026 mit LuaLaTeX und biber, Python 3, poppler-utils (`pdftotext`).

## KI-Assistenten

`AGENTS.md` und `CLAUDE.md` im Wurzelordner sind für Studierende, die ihre Arbeit mit der Vorlage
schreiben; sie kommen ins Release-ZIP (`.github/release_files`). Die Arbeit am Repository
beschreiben sie nicht. Ein KI-Assistent, der die Vorlage ändert, folgt stattdessen dieser
Anleitung: Tests im selben Commit, `./scripts/check.sh` grün, Doku und `CHANGELOG.md` mit der
Änderung.

## Stil

- Code, Kommentare und Commit-Nachrichten auf Englisch, der Vorlagentext auf Deutsch.
- Dateien in UTF-8 ohne BOM, Umlaute als Umlaute.
- Kommentare erklären das **Warum**, nicht was die nächste Zeile tut.

<br /><br />
<p align="right"><img src="../docs/logo.png" alt="fhs-pth-thesis" width="60" height="60"></p>
