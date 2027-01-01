# Installing the template on your own computer

<b>English</b> · <a href="../i18n/local-install.de.md">Deutsch</a>
<br /><br />

This guide is for writing the thesis on your own computer instead of Overleaf: no time limit, and
`scripts/check-thesis.sh` checks the requirements of the guideline. The short version is in the
README ([On your own computer](../README.md#on-your-own-computer)); this page has the details per
operating system, avoids admin rights where possible and lists the typical errors.

An AI assistant that can run commands can do the installation with you: see
[Local installation with an AI assistant](../README.md#local-installation-with-an-ai-assistant)
and the [notes for AI assistants](#notes-for-ai-assistants) at the end of this page.

## What you need

| Part | Purpose | Recommendation |
|---|---|---|
| TeX distribution | LuaLaTeX, biber and latexmk build the PDF | Windows: MiKTeX or TeX Live · macOS: MacTeX · Linux: TeX Live |
| Editor | write and build | TeXstudio, or VS Code with LaTeX Workshop |
| Font | Arial like the Word template | Arial if installed, otherwise Arimo (same metrics) |
| Reference manager | collect sources, export `references.bib` | Zotero with Better BibTeX |
| Bash (optional) | runs `scripts/check-thesis.sh` | built in on Linux and macOS; Windows: Git Bash |

About 1–2 GB of disk space is enough with the package lists below; the full distributions
(MacTeX, TeX Live "full") need 7–8 GB.

## 1. TeX distribution

### Windows

**MiKTeX** (simplest start):

1. Download the installer from [miktex.org/download](https://miktex.org/download) and run it.
2. Choose **Set up a private (per-user) TeX installation**: no admin rights needed. The question
   only appears if your account has admin rights; otherwise this is the default.
3. Missing packages: **Ask me first** or **Always**. The template needs about 35 packages; MiKTeX
   fetches them during the first build.
4. After the installation open the **MiKTeX Console** and install the updates.

MiKTeX does not ship Perl, and `latexmk` is a Perl script: without Perl it stops with "script engine
not found" ([MiKTeX knowledge base](https://miktex.org/kb/fix-script-engine-not-found)). Building
in TeXstudio with LuaLaTeX and Biber works without Perl. For `latexmk` install Perl
(e.g. [Strawberry Perl](https://strawberryperl.com/)) or take TeX Live instead.

**TeX Live** (includes Perl, so `latexmk` works at once):

1. Download [install-tl-windows.exe](https://mirror.ctan.org/systems/texlive/tlnet/install-tl-windows.exe)
   and run it as a normal user (not "Run as administrator"); it then installs for your account only.
2. The installation path must not contain umlauts or other non-ASCII characters. If your user
   folder has some, install to a folder like `C:\texlive\2026`.
3. Under **Advanced** a smaller scheme (e.g. "basic" plus the packages of the
   [Linux list](#linux)) saves time; the full scheme installs everything.

### macOS

**MacTeX**: download `MacTeX.pkg` from [tug.org/mactex](https://www.tug.org/mactex/) and open it
(about 6 GB, macOS 11 or later). The installer asks for an admin password and installs to
`/usr/local/texlive/2026`; TeXstudio and VS Code find it there.

**Without admin rights:** use the TeX Live installer for Unix in your home folder, exactly as
described for [Linux](#linux). The binary folder is then `bin/universal-darwin` instead of
`bin/x86_64-linux`.

### Linux

**Recommended: TeX Live from the official installer in your home folder.** No root needed, the
current version, and the same packages the template is tested with. Requires Perl (present on
almost every distribution).

```sh
cd /tmp
curl -L -o install-tl-unx.tar.gz https://mirror.ctan.org/systems/texlive/tlnet/install-tl-unx.tar.gz
zcat < install-tl-unx.tar.gz | tar xf -
cd install-tl-2*
perl ./install-tl --no-interaction --scheme=basic --no-doc-install --no-src-install \
  --texdir="$HOME/.local/texlive/2026"
```

Put the binaries on the `PATH` (in `~/.profile` or `~/.bashrc`, then open a new terminal; on ARM
the folder is `aarch64-linux`):

```sh
export PATH="$HOME/.local/texlive/2026/bin/x86_64-linux:$PATH"
```

Then install the packages of the template:

<!-- tl-packages: start (same list as .github/tl_packages without scheme-basic; checked by tests/test_docs.py) -->
```sh
tlmgr install collection-luatex collection-langgerman koma-script biblatex biblatex-apa biber \
  csquotes fontspec arimo microtype caption geometry tabularx booktabs xcolor hyperref latexmk \
  enumitem etoolbox float longtable tools graphics graphics-def multirow acro translations \
  l3packages l3kernel hyphen-german babel-german selnolig newunicodechar needspace pgf
```
<!-- tl-packages: end -->

The year in the path is that of the current TeX Live release; a new one comes out every spring.

**Alternative: packages of the distribution** (needs admin rights; often an older TeX Live, so if
the build fails with an unknown command, use the official installer above):

| Distribution | Command |
|---|---|
| Debian, Ubuntu, Mint | `sudo apt install texlive-luatex texlive-latex-extra texlive-lang-german texlive-bibtex-extra texlive-fonts-extra biber latexmk` |
| Fedora | `sudo dnf install texlive-collection-luatex texlive-collection-latexrecommended texlive-collection-latexextra texlive-collection-langgerman texlive-biblatex texlive-biblatex-apa texlive-arimo biber latexmk` |
| Arch | `sudo pacman -S texlive-luatex texlive-latexextra texlive-langgerman texlive-bibtexextra texlive-fontsextra texlive-binextra biber` |

`texlive-fonts-extra` (Debian) and `texlive-fontsextra` (Arch) are large; they are only needed for
the font Arimo (see [Font](#3-font)).

## 2. Editor

### TeXstudio

Download from [texstudio.org](https://www.texstudio.org/). The settings (LuaLaTeX, Biber) are in the
README, [On your own computer](../README.md#on-your-own-computer), step 3. **F5** builds and shows
the PDF. Alternatively choose **Latexmk** as the default compiler: it reads the template's
`latexmkrc` and runs LuaLaTeX and biber as often as needed (needs Perl on Windows with MiKTeX).

### VS Code with LaTeX Workshop

1. Install [VS Code](https://code.visualstudio.com/) and the extension **LaTeX Workshop**
   (`James-Yu.latex-workshop`).
2. Open the thesis folder (**File → Open Folder**), create `.vscode/settings.json` in it:

```json
{
  "latex-workshop.latex.recipe.default": "latexmk (latexmkrc)"
}
```

This recipe runs plain `latexmk`, which takes LuaLaTeX and biber from the template's `latexmkrc`.
Build with **Ctrl+Alt+B**, view the PDF with **Ctrl+Alt+V** (macOS: **Cmd+Option+B**, **Cmd+Option+V**).

## 3. Font

The class uses Arial if it is installed and otherwise Arimo, a free font with the same metrics:
the line and page breaks stay the same. You do not need to change anything.

- **Windows and macOS** have Arial.
- **Linux:** Arimo comes with the TeX Live package `arimo` (in the list above). Arial itself:
  `sudo apt install ttf-mscorefonts-installer` (Debian/Ubuntu, needs admin rights). After installing
  a system font run `luaotfload-tool --update` once.
- Which font the PDF uses: the document properties of the PDF viewer, or `pdffonts thesis.pdf`.

## 4. References

The template expects the references in `references.bib`, cited with `\parencite{key}` in APA style
(biblatex-apa, processed by biber).

1. Install [Zotero](https://www.zotero.org/) and the plugin
   [Better BibTeX](https://retorque.re/zotero-better-bibtex/); it gives every source a stable
   citation key.
2. Right-click the collection → **Export Collection…** → format **Better BibLaTeX**, tick **Keep
   updated**, save as `references.bib` in the thesis folder (replace the example). Zotero then
   updates the file whenever you add a source.
3. Check every entry by hand (LF 5.4.1); protect proper nouns in titles with braces, see the README
   ([citations](../README.md#commands-for-the-text)).

## 5. First test run

Unpack the [template ZIP](https://github.com/Ollornog/fhs-pth-thesis/releases/latest/download/fhs-pth-thesis.zip)
into a folder without umlauts in its path and open a terminal there:

```sh
latexmk
scripts/check-thesis.sh
```

`latexmk` writes `thesis.pdf` and `abstract.pdf` next to `thesis.tex` (in a clone of the repository:
to `build/`). The first build takes a minute; MiKTeX may ask to install packages. On the example
text `scripts/check-thesis.sh` reports ❌ for the number of words and sources: the example is short,
the tool works. On Windows run it in Git Bash ([git-scm.com](https://git-scm.com/)).

Without `latexmk` (MiKTeX without Perl) the same build by hand:

```sh
lualatex thesis
biber thesis
lualatex thesis
lualatex thesis
```

## 6. Typical errors

Errors in your own text (misspelled commands, special characters, missing keys) are in the
[cheat sheet](../CHEATSHEET.md#common-error-messages).

| Message | Cause | Solution |
|---|---|---|
| `lualatex: command not found`, `'latexmk' is not recognized` | TeX binaries not on the `PATH` | Linux/macOS: set `PATH` as above and open a new terminal; Windows: sign out and in again after the installation |
| `MiKTeX could not find the script engine 'perl'` | `latexmk` needs Perl | install Perl, or build in TeXstudio (LuaLaTeX, Biber), or use TeX Live |
| `File 'apa.bbx' not found`, `File 'acro.sty' not found` | package missing | TeX Live: `tlmgr install biblatex-apa acro`; MiKTeX: allow the installation, or install the package in the MiKTeX Console |
| `Found biblatex control file version …, expected version …` | biber and biblatex do not match | update both: `tlmgr update --self --all` or MiKTeX Console → Updates; do not mix distribution packages with TeX Live |
| `The font "Arimo" cannot be found` | neither Arial nor Arimo installed | `tlmgr install arimo` (Linux packages: see the table above), then `luaotfload-tool --update` |
| `Compiler must be LuaLaTeX` | built with pdfLaTeX or XeLaTeX | set the compiler to LuaLaTeX, or build with `latexmk` |
| A citation shows as a bold key | biber did not run | build with `latexmk`, or run Biber in the editor and build twice more |
| `Permission denied` for `scripts/check-thesis.sh` | the file lost its execute bit | `bash scripts/check-thesis.sh` |
| `tlmgr: Remote database … seems to be older than local` | the mirror is not yet up to date | wait a day, or choose another mirror with `tlmgr option repository` |

## Notes for AI assistants

When a student asks you to set up this template with this guide:

- Detect the operating system first and follow only its section.
- Ask before every installation step and say what it installs and how large it is.
- Prefer installations without admin rights (MiKTeX per user, TeX Live in the home folder). Use
  `sudo` or an admin prompt only after the student agreed.
- Do not change the template's files to make the build pass; never change `fhs-pth-thesis.cls`.
- Finish with the [first test run](#5-first-test-run) and report the result. The ❌ for words and
  sources on the example text is expected.
- For writing in the thesis folder read [AGENTS.md](../AGENTS.md).

<br /><br />
<p align="right"><img src="logo.png" alt="fhs-pth-thesis" width="60" height="60"></p>
