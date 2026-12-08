"""Documentation for students: the release ZIP, AGENTS.md and the local installation guide.

What the guides name must exist (a file, a script, an option, a class command), the release ZIP
must carry the files for students, and links between the guides must resolve. Pure stdlib.
"""
from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _kit.report import Report  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
r = Report("Docs — release ZIP, AGENTS.md, local installation")

TRACKED = set(subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True,
                             check=True).stdout.splitlines())


def exists(path: str) -> bool:
    """A tracked file, or a folder with tracked files."""
    path = path.rstrip("/")
    return path in TRACKED or any(f.startswith(path + "/") for f in TRACKED)


def read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


# ---- Release ZIP: the list in .github/release_files ------------------------------------------
RELEASE_LIST = ".github/release_files"
release = [ln.strip() for ln in read(RELEASE_LIST).splitlines()
           if ln.strip() and not ln.startswith("#")]
missing = [p for p in release if not exists(p)]
r.check(f"every path of {RELEASE_LIST} exists ({len(release)} entries)",
        bool(release) and not missing, " | ".join(missing))

FOR_STUDENTS = ["AGENTS.md", "CLAUDE.md", "docs/local-install.md", "i18n/local-install.de.md",
                "README.md", "i18n/README.de.md", "thesis.tex", "latexmkrc", "scripts/check-thesis.sh"]
not_listed = [p for p in FOR_STUDENTS if p not in release]
r.check("the release ZIP contains AGENTS.md, CLAUDE.md and the installation guides",
        not not_listed, " | ".join(not_listed))

DEVELOPMENT = ("tests", "backlog", ".github", "scripts/check.sh", "CONTRIBUTING.md")
dev_in_zip = [p for p in release if p.startswith(DEVELOPMENT)]
r.check("no development files in the release ZIP", not dev_in_zip, " | ".join(dev_in_zip))

workflow = read(".github/workflows/release.yml")
r.check("release.yml builds the ZIP from .github/release_files",
        RELEASE_LIST in workflow and 'HEAD "${files[@]}"' in workflow)


def zip_closure(path: str) -> bool:
    """Is the path inside the ZIP: listed, below a listed folder, or a folder with listed files?"""
    path = path.rstrip("/")
    return any(path == p or path.startswith(p + "/") or p.startswith(path + "/") for p in release)


r.check("CLAUDE.md only imports AGENTS.md", read("CLAUDE.md") == "@AGENTS.md\n")

# ---- Named files, scripts, options and class commands exist ----------------------------------
# Paths in backticks that look like files of the folder. Outside names (files the build writes,
# editor settings, downloads, shell profiles) are listed with the reason.
NOT_IN_REPO = {
    "thesis.pdf": "written by latexmk", "abstract.pdf": "written by latexmk",
    "thesis.log": "written by latexmk", "build/": "output folder in a clone",
    ".vscode/settings.json": "created by the student for VS Code",
    "MacTeX.pkg": "download", "install-tl-unx.tar.gz": "download",
    "install-tl-windows.exe": "download", "~/.profile": "shell profile", "~/.bashrc": "shell profile",
    "bin/universal-darwin": "TeX Live folder", "bin/x86_64-linux": "TeX Live folder",
    "/usr/local/texlive/2026": "MacTeX folder", "C:\\texlive\\2026": "Windows folder",
}
PATH_RE = re.compile(r"`([\w.~/\\:-]+(?:\.(?:tex|bib|cls|sh|md|png|pdf|xlsx|py|json|log|pkg|exe|gz)"
                     r"|/))`")


def named_paths(text: str) -> set[str]:
    out = set()
    for m in PATH_RE.finditer(text):
        p = m.group(1)
        if "/" in p or "." in p:
            out.add(p)
    return out


GUIDES = ["AGENTS.md", "docs/local-install.md", "i18n/local-install.de.md"]
for guide in GUIDES:
    text = read(guide)
    paths = named_paths(text)
    # Short names in the folder table of AGENTS.md (`01-introduction.tex`) live in the folder
    # named in the same row; accept a unique match anywhere in the repository.
    bad = []
    for p in sorted(paths):
        if p in NOT_IN_REPO:
            continue
        if exists(p):
            continue
        if "/" not in p and len([f for f in TRACKED if f.endswith("/" + p)]) == 1:
            continue
        bad.append(p)
    r.check(f"{guide}: every named file exists ({len(paths)} names)", bool(paths) and not bad,
            " | ".join(bad))

# AGENTS.md is read inside the unpacked ZIP: what it names must be in the ZIP.
agents = read("AGENTS.md")
outside_zip = sorted(p for p in named_paths(agents)
                     if p not in NOT_IN_REPO and exists(p) and not zip_closure(p))
r.check("AGENTS.md names only files that are in the release ZIP", not outside_zip,
        " | ".join(outside_zip))

# Commands in the shell blocks: a script of the folder must exist and be executable, an option
# of scripts/check-thesis.sh must be one it knows.
SH_BLOCK = re.compile(r"```sh\n(.*?)```", re.S)
for guide in GUIDES:
    text = read(guide)
    lines = [ln for block in SH_BLOCK.findall(text) for ln in block.splitlines() if ln.strip()]
    bad = []
    for ln in lines:
        word = ln.split()[0]
        if word.startswith("scripts/"):
            if not (exists(word) and os.access(ROOT / word, os.X_OK)):
                bad.append(f"{word} missing or not executable")
    for opt in re.findall(r"check-thesis\.sh`?[^\n]*?(--[a-z-]+)", text):
        if opt not in read("scripts/check-thesis.sh"):
            bad.append(f"check-thesis.sh has no option {opt}")
    r.check(f"{guide}: commands and options exist ({len(lines)} shell lines)",
            bool(lines) and not bad, " | ".join(bad))

# LaTeX commands and environments AGENTS.md tells the AI to use: defined by the class, or by the
# packages the class loads (listed with the package).
FROM_PACKAGES = {
    "parencite": "biblatex", "textcite": "biblatex", "ac": "acro", "acp": "acro",
    "DeclareAcronym": "acro", "ref": "LaTeX", "label": "LaTeX", "caption": "LaTeX",
    "input": "LaTeX", "appendix": "LaTeX (redefined by the class)", "tableofcontents": "LaTeX",
    "vspace": "LaTeX (forbidden in AGENTS.md)", "newpage": "LaTeX (forbidden in AGENTS.md)",
}
cls = read("fhs-pth-thesis.cls")
commands = set(re.findall(r"\\([A-Za-z]+)", agents))
undefined = sorted(c for c in commands if c not in FROM_PACKAGES and not re.search(
    r"\\(?:NewDocumentCommand|newcommand\*?|renewcommand\*?)\s*\{?\\" + c + r"\b", cls))
r.check(f"AGENTS.md: every LaTeX command exists ({len(commands)} commands)",
        bool(commands) and not undefined, " | ".join(undefined))
environments = {"longquote", "landscapepage"}
named_env = {e for e in environments if f"`{e}`" in agents}
missing_env = sorted(e for e in named_env
                     if not re.search(r"\\NewDocumentEnvironment\{" + e + r"\}", cls))
r.check("AGENTS.md: the environments it names are defined by the class",
        named_env == environments and not missing_env, " | ".join(missing_env))

# ---- The tlmgr list in both guides is the CI package list --------------------------------------
ci_packages = [ln.split("#")[0].strip() for ln in read(".github/tl_packages").splitlines()]
ci_packages = [p for p in ci_packages if p and p != "scheme-basic"]
for guide in ("docs/local-install.md", "i18n/local-install.de.md"):
    m = re.search(r"<!-- tl-packages: start.*?```sh\n(.*?)```\n<!-- tl-packages: end -->",
                  read(guide), re.S)
    words = m.group(1).replace("\\\n", " ").split() if m else []
    listed = words[2:] if words[:2] == ["tlmgr", "install"] else []
    r.check(f"{guide}: tlmgr installs exactly .github/tl_packages",
            listed == ci_packages,
            f"only in the guide: {sorted(set(listed) - set(ci_packages))}, "
            f"missing: {sorted(set(ci_packages) - set(listed))}")

# ---- Relative links and anchors resolve (GitHub's heading slugs) -------------------------------
def slug(heading: str) -> str:
    text = re.sub(r"`|\*|_(?=\w)|(?<=\w)_", "", heading.strip().lower())
    text = re.sub(r"[^\w\- ]", "", text)
    return text.replace(" ", "-")


def anchors(rel: str) -> set[str]:
    seen: dict[str, int] = {}
    out = set()
    in_code = False
    for ln in read(rel).splitlines():
        if ln.startswith("```"):
            in_code = not in_code
            continue
        m = re.match(r"#{1,6} (.+)", ln) if not in_code else None
        if m:
            s = slug(m.group(1))
            n = seen.get(s, 0)
            seen[s] = n + 1
            out.add(s if n == 0 else f"{s}-{n}")
    return out


LINKED = ["AGENTS.md", "README.md", "i18n/README.de.md", "docs/local-install.md",
          "i18n/local-install.de.md"]
LINK_RE = re.compile(r"\]\(([^)\s]+)\)|href=\"([^\"]+)\"")
for doc in LINKED:
    broken = []
    count = 0
    for m in LINK_RE.finditer(read(doc)):
        target = m.group(1) or m.group(2)
        if re.match(r"[a-z]+:", target):
            continue
        count += 1
        path, _, anchor = target.partition("#")
        rel = os.path.normpath(os.path.join(os.path.dirname(doc), path)) if path else doc
        if not exists(rel):
            broken.append(target)
        elif anchor and rel.endswith(".md") and anchor not in anchors(rel):
            broken.append(target)
    r.check(f"{doc}: relative links and anchors resolve ({count} links)",
            count > 0 and not broken, " | ".join(broken))

sys.exit(r.done())
