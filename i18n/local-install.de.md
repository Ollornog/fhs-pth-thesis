# Die Vorlage auf dem eigenen Rechner installieren

<a href="../docs/local-install.md">English</a> · <b>Deutsch</b>
<br /><br />

Diese Anleitung ist für das Schreiben auf dem eigenen Rechner statt in Overleaf: ohne Zeitlimit,
und `scripts/check-thesis.sh` prüft die Vorgaben des Leitfadens. Die Kurzfassung steht im README
([Auf dem eigenen Rechner](README.de.md#auf-dem-eigenen-rechner)); hier stehen die Einzelheiten je
Betriebssystem, möglichst ohne Administratorrechte, und die typischen Fehler.

Ein KI-Assistent, der Befehle ausführen kann, kann die Installation mit dir zusammen erledigen:
siehe [Lokale Installation mit einem KI-Assistenten](README.de.md#lokale-installation-mit-einem-ki-assistenten)
und die [Hinweise für KI-Assistenten](#hinweise-für-ki-assistenten) am Ende dieser Seite.

## Was du brauchst

| Teil | Zweck | Empfehlung |
|---|---|---|
| TeX-Distribution | LuaLaTeX, biber und latexmk bauen das PDF | Windows: MiKTeX oder TeX Live · macOS: MacTeX · Linux: TeX Live |
| Editor | schreiben und bauen | TeXstudio, oder VS Code mit LaTeX Workshop |
| Schrift | Arial wie in der Word-Vorlage | Arial, falls installiert, sonst Arimo (gleiche Maße) |
| Literaturverwaltung | Quellen sammeln, `references.bib` exportieren | Zotero mit Better BibTeX |
| Bash (optional) | führt `scripts/check-thesis.sh` aus | unter Linux und macOS vorhanden; Windows: Git Bash |

Mit den Paketlisten unten reichen etwa 1–2 GB Platz; die vollen Distributionen (MacTeX, TeX Live
„full“) brauchen 7–8 GB.

## 1. TeX-Distribution

### Windows

**MiKTeX** (der einfachste Einstieg):

1. Installationsprogramm von [miktex.org/download](https://miktex.org/download) laden und starten.
2. **Set up a private (per-user) TeX installation** wählen: keine Administratorrechte nötig. Die
   Frage erscheint nur, wenn dein Konto Administratorrechte hat; sonst ist das die Vorgabe.
3. Fehlende Pakete: **Ask me first** oder **Always**. Die Vorlage braucht etwa 35 Pakete; MiKTeX
   holt sie beim ersten Bauen.
4. Nach der Installation die **MiKTeX Console** öffnen und die Updates installieren.

MiKTeX bringt kein Perl mit, und `latexmk` ist ein Perl-Skript: ohne Perl bricht es mit „script
engine not found“ ab ([MiKTeX-Wissensdatenbank](https://miktex.org/kb/fix-script-engine-not-found)).
Bauen in TeXstudio mit LuaLaTeX und Biber geht ohne Perl. Für `latexmk` Perl installieren
(z. B. [Strawberry Perl](https://strawberryperl.com/)) oder gleich TeX Live nehmen.

**TeX Live** (enthält Perl, `latexmk` läuft sofort):

1. [install-tl-windows.exe](https://mirror.ctan.org/systems/texlive/tlnet/install-tl-windows.exe)
   laden und als normaler Benutzer starten (nicht „Als Administrator ausführen“); dann installiert
   es nur für dein Konto.
2. Der Installationspfad darf keine Umlaute oder anderen Nicht-ASCII-Zeichen enthalten. Hat dein
   Benutzerordner welche, in einen Ordner wie `C:\texlive\2026` installieren.
3. Unter **Advanced** spart ein kleineres Schema (z. B. „basic“ plus die Pakete der
   [Linux-Liste](#linux)) Zeit; das volle Schema installiert alles.

### macOS

**MacTeX**: `MacTeX.pkg` von [tug.org/mactex](https://www.tug.org/mactex/) laden und öffnen (etwa
6 GB, ab macOS 11). Das Installationsprogramm fragt nach einem Administratorpasswort und
installiert nach `/usr/local/texlive/2026`; TeXstudio und VS Code finden es dort.

**Ohne Administratorrechte:** das TeX-Live-Installationsprogramm für Unix im eigenen
Benutzerordner verwenden, genau wie unter [Linux](#linux) beschrieben. Der Programmordner heißt
dann `bin/universal-darwin` statt `bin/x86_64-linux`.

### Linux

**Empfohlen: TeX Live mit dem offiziellen Installationsprogramm im eigenen Benutzerordner.** Kein
root nötig, die aktuelle Version und genau die Pakete, mit denen die Vorlage getestet wird. Braucht
Perl (auf fast jeder Distribution vorhanden).

```sh
cd /tmp
curl -L -o install-tl-unx.tar.gz https://mirror.ctan.org/systems/texlive/tlnet/install-tl-unx.tar.gz
zcat < install-tl-unx.tar.gz | tar xf -
cd install-tl-2*
perl ./install-tl --no-interaction --scheme=basic --no-doc-install --no-src-install \
  --texdir="$HOME/.local/texlive/2026"
```

Die Programme in den `PATH` aufnehmen (in `~/.profile` oder `~/.bashrc`, danach ein neues Terminal
öffnen; auf ARM heißt der Ordner `aarch64-linux`):

```sh
export PATH="$HOME/.local/texlive/2026/bin/x86_64-linux:$PATH"
```

Dann die Pakete der Vorlage installieren:

<!-- tl-packages: start (same list as .github/tl_packages without scheme-basic; checked by tests/test_docs.py) -->
```sh
tlmgr install collection-luatex collection-langgerman koma-script biblatex biblatex-apa biber \
  csquotes fontspec arimo microtype caption geometry tabularx booktabs xcolor hyperref latexmk \
  enumitem etoolbox float longtable tools graphics graphics-def multirow acro translations \
  l3packages l3kernel hyphen-german babel-german selnolig newunicodechar needspace pgf
```
<!-- tl-packages: end -->

Die Jahreszahl im Pfad ist die der aktuellen TeX-Live-Ausgabe; jedes Frühjahr erscheint eine neue.

**Alternative: Pakete der Distribution** (braucht Administratorrechte; oft ein älteres TeX Live.
Bricht der Bau mit einem unbekannten Befehl ab, das offizielle Installationsprogramm oben nehmen):

| Distribution | Befehl |
|---|---|
| Debian, Ubuntu, Mint | `sudo apt install texlive-luatex texlive-latex-extra texlive-lang-german texlive-bibtex-extra texlive-fonts-extra biber latexmk` |
| Fedora | `sudo dnf install texlive-collection-luatex texlive-collection-latexrecommended texlive-collection-latexextra texlive-collection-langgerman texlive-biblatex texlive-biblatex-apa texlive-arimo biber latexmk` |
| Arch | `sudo pacman -S texlive-luatex texlive-latexextra texlive-langgerman texlive-bibtexextra texlive-fontsextra texlive-binextra biber` |

`texlive-fonts-extra` (Debian) und `texlive-fontsextra` (Arch) sind groß; sie werden nur für die
Schrift Arimo gebraucht (siehe [Schrift](#3-schrift)).

## 2. Editor

### TeXstudio

Download von [texstudio.org](https://www.texstudio.org/). Die Einstellungen (LuaLaTeX, Biber)
stehen im README, [Auf dem eigenen Rechner](README.de.md#auf-dem-eigenen-rechner), Schritt 3.
**F5** baut und zeigt das PDF. Alternativ **Latexmk** als Standard-Compiler wählen: Es liest die
`latexmkrc` der Vorlage und ruft LuaLaTeX und biber so oft wie nötig auf (braucht unter Windows mit
MiKTeX Perl).

### VS Code mit LaTeX Workshop

1. [VS Code](https://code.visualstudio.com/) und die Erweiterung **LaTeX Workshop**
   (`James-Yu.latex-workshop`) installieren.
2. Den Ordner der Arbeit öffnen (**File → Open Folder**) und darin `.vscode/settings.json`
   anlegen:

```json
{
  "latex-workshop.latex.recipe.default": "latexmk (latexmkrc)"
}
```

Dieses Rezept ruft schlicht `latexmk` auf, das LuaLaTeX und biber aus der `latexmkrc` der Vorlage
nimmt. Bauen mit **Strg+Alt+B**, PDF ansehen mit **Strg+Alt+V** (macOS: **Cmd+Option+B**,
**Cmd+Option+V**).

## 3. Schrift

Die Klasse nimmt Arial, wenn es installiert ist, sonst Arimo, eine freie Schrift mit denselben
Maßen: Zeilen- und Seitenumbrüche bleiben gleich. Du musst nichts umstellen.

- **Windows und macOS** haben Arial.
- **Linux:** Arimo kommt mit dem TeX-Live-Paket `arimo` (in der Liste oben). Arial selbst:
  `sudo apt install ttf-mscorefonts-installer` (Debian/Ubuntu, braucht Administratorrechte). Nach
  dem Installieren einer Systemschrift einmal `luaotfload-tool --update` ausführen.
- Welche Schrift das PDF nutzt: die Dokumenteigenschaften im PDF-Betrachter, oder
  `pdffonts thesis.pdf`.

## 4. Literatur

Die Vorlage erwartet die Literatur in `references.bib`, zitiert mit `\parencite{schlüssel}` im
APA-Stil (biblatex-apa, verarbeitet von biber).

1. [Zotero](https://www.zotero.org/) und das Plugin
   [Better BibTeX](https://retorque.re/zotero-better-bibtex/) installieren; es gibt jeder Quelle
   einen festen Zitierschlüssel.
2. Die Sammlung rechts anklicken → **Sammlung exportieren…** → Format **Better BibLaTeX**,
   **Aktuell halten** (Keep updated) anhaken, als `references.bib` im Ordner der Arbeit speichern
   (das Beispiel ersetzen). Zotero aktualisiert die Datei dann bei jeder neuen Quelle.
3. Jeden Eintrag von Hand prüfen (LF 5.4.1); Eigennamen in Titeln mit geschweiften Klammern
   schützen, siehe README ([Zitieren](README.de.md#befehle-für-den-text)).

## 5. Erster Probelauf

Das [Vorlagen-ZIP](https://github.com/Ollornog/fhs-pth-thesis/releases/latest/download/fhs-pth-thesis.zip)
in einen Ordner ohne Umlaute im Pfad entpacken und dort ein Terminal öffnen:

```sh
latexmk
scripts/check-thesis.sh
```

`latexmk` schreibt `thesis.pdf` und `abstract.pdf` neben `thesis.tex` (in einem Klon des
Repositorys nach `build/`). Der erste Bau dauert eine Minute; MiKTeX fragt eventuell nach Paketen.
Beim Beispieltext meldet `scripts/check-thesis.sh` ❌ für die Wort- und Quellenzahl: Das Beispiel
ist kurz, das Werkzeug funktioniert. Unter Windows in Git Bash ausführen
([git-scm.com](https://git-scm.com/)).

Ohne `latexmk` (MiKTeX ohne Perl) derselbe Bau von Hand:

```sh
lualatex thesis
biber thesis
lualatex thesis
lualatex thesis
```

## 6. Typische Fehler

Fehler im eigenen Text (vertippte Befehle, Sonderzeichen, fehlende Schlüssel) stehen im
[Spickzettel](CHEATSHEET.de.md#häufige-fehlermeldungen).

| Meldung | Ursache | Lösung |
|---|---|---|
| `lualatex: command not found`, `'latexmk' is not recognized` | TeX-Programme nicht im `PATH` | Linux/macOS: `PATH` wie oben setzen und ein neues Terminal öffnen; Windows: nach der Installation ab- und wieder anmelden |
| `MiKTeX could not find the script engine 'perl'` | `latexmk` braucht Perl | Perl installieren, oder in TeXstudio bauen (LuaLaTeX, Biber), oder TeX Live nehmen |
| `File 'apa.bbx' not found`, `File 'acro.sty' not found` | Paket fehlt | TeX Live: `tlmgr install biblatex-apa acro`; MiKTeX: die Installation erlauben oder das Paket in der MiKTeX Console installieren |
| `Found biblatex control file version …, expected version …` | biber und biblatex passen nicht zusammen | beide aktualisieren: `tlmgr update --self --all` oder MiKTeX Console → Updates; Pakete der Distribution nicht mit TeX Live mischen |
| `The font "Arimo" cannot be found` | weder Arial noch Arimo installiert | `tlmgr install arimo` (Linux-Pakete: siehe Tabelle oben), danach `luaotfload-tool --update` |
| `Compiler must be LuaLaTeX` | mit pdfLaTeX oder XeLaTeX gebaut | Compiler auf LuaLaTeX stellen, oder mit `latexmk` bauen |
| Ein Zitat erscheint als fetter Schlüssel | biber lief nicht | mit `latexmk` bauen, oder im Editor Biber ausführen und noch zweimal bauen |
| `Permission denied` bei `scripts/check-thesis.sh` | die Datei hat ihr Ausführungsrecht verloren | `bash scripts/check-thesis.sh` |
| `tlmgr: Remote database … seems to be older than local` | der Spiegelserver ist noch nicht aktuell | einen Tag warten, oder mit `tlmgr option repository` einen anderen Spiegel wählen |

## Hinweise für KI-Assistenten

Wenn Studierende dich bitten, die Vorlage nach dieser Anleitung einzurichten:

- Erst das Betriebssystem feststellen und nur dessen Abschnitt folgen.
- Vor jedem Installationsschritt fragen und sagen, was er installiert und wie groß er ist.
- Installationen ohne Administratorrechte bevorzugen (MiKTeX pro Benutzer, TeX Live im
  Benutzerordner). `sudo` oder eine Administrator-Eingabeaufforderung nur nach Zustimmung.
- Keine Dateien der Vorlage ändern, damit der Bau durchläuft; `fhs-pth-thesis.cls` nie ändern.
- Mit dem [ersten Probelauf](#5-erster-probelauf) abschließen und das Ergebnis melden. Die ❌ für
  Wörter und Quellen beim Beispieltext sind erwartet.
- Für das Schreiben im Ordner der Arbeit [AGENTS.md](../AGENTS.md) lesen.

<br /><br />
<p align="right"><img src="../docs/logo.png" alt="fhs-pth-thesis" width="60" height="60"></p>
