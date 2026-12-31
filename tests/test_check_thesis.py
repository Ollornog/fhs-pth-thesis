"""scripts/check-thesis.sh must run on macOS (bash 3.2, BSD grep/sed/paste), not only with GNU tools.

Two checks: a static scan for GNU-only constructs, and a run with BusyBox tools (which know neither
`grep -P` nor `\\s`, `\\K` or `\\b`) on a synthetic thesis directory that triggers every check.
The report must be identical to the one with the GNU tools. No LaTeX build is needed: the script
only reads the build outputs (aux, bbl, log), which the test writes itself.
"""
from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _kit.report import Report  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
r = Report("check-thesis.sh without GNU-only tools (macOS)")

# ---- static: GNU-only constructs in the code lines (comments are skipped)
code = [ln for ln in (ROOT / "scripts/check-thesis.sh").read_text(encoding="utf-8").splitlines()
        if not ln.lstrip().startswith("#")]
gnu_only = {
    "grep -P": r"\bgrep\s+(-\w*\s+)*-\w*P",
    "mapfile/readarray (bash 4)": r"\b(mapfile|readarray)\b",
    "\\s, \\S, \\K or \\b in grep or sed": r"\b(grep|sed)\b.*\\[sSKb](?![a-z])",
    "paste -s without the file -": r"\bpaste\s+-s\w*(\s*'[^']*')?(?=[\s)|]|$)(?!\s+-(\s|\)|$))",
}
found = [f"{name}: {ln.strip()[:70]}" for name, rx in gnu_only.items() for ln in code if re.search(rx, ln)]
r.check("check-thesis.sh has no GNU-only construct", not found, " | ".join(found[:3]))

# ---- dynamic: same report with BusyBox tools as with GNU tools
busybox = shutil.which("busybox")
if busybox is None:
    r.skip("BusyBox run", "busybox not installed")
else:
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp) / "thesis"
        (work / "scripts").mkdir(parents=True)
        shutil.copy2(ROOT / "scripts/check-thesis.sh", work / "scripts/check-thesis.sh")
        for d in ("chapters", "frontmatter", "appendix"):
            (work / d).mkdir()
        (work / "thesis.tex").write_text("\\documentclass[empirical]{fhs-pth-thesis}\n", encoding="utf-8")
        (work / "frontmatter/abstract-de.tex").write_text("Die Autor*innen und der Arzt.\n", encoding="utf-8")
        (work / "chapters/04-results.tex").write_text(
            "% \\cite{commented}\n"
            "Text \\cite{a,b} und \\parencite[S.~3]{c} sowie \\textcite[vgl.][S.~4]{d, e}.\n"
            "Fließtext \\citeauthor*{f} ohne Seite \\autocite{g}.\n"
            "Die Patienten und Patient*innen, Teilnehmer:innen, Teilnehmer_innen, Ärzte.\n"
            "% Die Patienten im Kommentar\n"
            "  Der Läufer, die Sportlern; Autoren: Autoren) Studenten\n"
            "\\tablefont[8]\n\\tablefont[10]\n\\tablefont[7.5]\n"
            "\\label{tab:referenced} \\label{tab:lonely} \\label{fig:seen} \\label{sec:other}\n"
            "Siehe \\ref{tab:referenced} und \\autoref{fig:seen}.\n", encoding="utf-8")
        (work / "chapters/05-discussion.tex").write_text(
            "\\chapter{Titel}\n\\section{Direkt}\n\\label{sec:x}\n% Kommentar\n\n\\subsection{Danach}\nText.\n"
            "\\section{Mit Text}\nText.\n\\subsection{Ok}\n", encoding="utf-8")
        (work / "appendix/a.tex").write_text("\\aiprompt{eins}\n  \\aiprompt{zwei}\n", encoding="utf-8")
        (work / "thesis.aux").write_text("\\fhs@wordcount{100}\n\\fhs@wordcount{7500}\n", encoding="utf-8")
        (work / "thesis.log").write_text("Missing character: x\nMissing character: y\n", encoding="utf-8")
        entries = [("k1", "article"), ("k2", "book"), ("k3", "article")] + [(f"e{i}", "article") for i in range(18)]
        (work / "thesis.bbl").write_text(
            "".join(f"    \\entry{{{k}}}{{{t}}}{{}}\n" for k, t in entries), encoding="utf-8")

        posix_bin = Path(tmp) / "posix-bin"
        posix_bin.mkdir()
        for tool in ("grep", "sed", "awk", "paste", "cut", "sort", "uniq", "tail", "cat", "basename", "dirname",
                     "tr", "head", "wc"):
            os.symlink(busybox, posix_bin / tool)
        env = {**os.environ, "PATH": f"{posix_bin}:{os.environ['PATH']}"}
        cmd = ["bash", "scripts/check-thesis.sh"]
        gnu = subprocess.run(cmd, cwd=work, capture_output=True, text=True)
        posix = subprocess.run(cmd, cwd=work, capture_output=True, text=True, env=env)
        r.check("BusyBox run: same exit code, report and no stderr as with GNU tools",
                posix.returncode == gnu.returncode and posix.stdout == gnu.stdout and not posix.stderr,
                (posix.stderr or posix.stdout)[-500:])
        out = gnu.stdout
        # the report itself is right (a shared blind spot would pass the comparison above)
        wants = {
            "scope read from the last wordcount": "Umfang: 7500 Wörter" in out,
            "21 sources counted": "Quellen: 21 (mindestens 20)" in out,
            "ungendered forms found": "❌ Gendern: 3 Zeile(n)" in out,
            "unreferenced label found": "Ohne Bezug im Text (Formatvorlage): tab:lonely" in out,
            "heading without intro found": "❌ Überschrift direkt gefolgt" in out and "05-discussion.tex:2" in out,
            "small table fonts listed": "kleiner als 10 pt (7.5 8 pt)" in out,  # German locale: awk must not read 7.5 as text
            "citations with locator counted": "Fundstelle (Seite oder Abschnitt): 2 von 4" in out,
            "prompts counted": "2 Beispielprompt(s)" in out,
            "missing glyphs counted": "2 fehlende Zeichen" in out,
        }
        for name, ok in wants.items():
            r.check(f"report: {name}", ok, out[-700:])

sys.exit(r.done())
