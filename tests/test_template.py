"""Build the template and check the layout against the measured Word template values.

Every value checked here has a source in the class comments (guideline section,
examination regulations or the Word template). The build runs in a fresh temporary
directory each time, so the suite is repeatable.
"""
from __future__ import annotations

import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _kit.report import Report  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
FIXTURES = Path(__file__).resolve().parent / "fixtures"
r = Report("Template — build and layout")

TEMPLATE_FILES = ["fhs-pth-thesis.cls", "thesis.tex", "abstract.tex", "metadata.tex",
                  "abbreviations.tex", "references.bib", "latexmkrc"]
TEMPLATE_DIRS = ["chapters", "frontmatter", "appendix", "assets", "figures", "scripts"]


def copy_template(dest: Path) -> None:
    for f in TEMPLATE_FILES:
        shutil.copy2(ROOT / f, dest / f)
    for d in TEMPLATE_DIRS:
        shutil.copytree(ROOT / d, dest / d)


def build(workdir: Path, *files: str) -> subprocess.CompletedProcess:
    return subprocess.run(["latexmk", *files], cwd=workdir, capture_output=True, text=True)


def pdftext_bbox(pdf: Path, page: int) -> list[tuple[float, float, float, float, str]]:
    out = subprocess.run(["pdftotext", "-f", str(page), "-l", str(page), "-bbox", str(pdf), "-"],
                         capture_output=True, text=True, check=True).stdout
    words = re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">'
                       r'([^<]*)</word>', out)
    return [(float(a), float(b), float(c), float(d), w) for a, b, c, d, w in words]


def page_size(pdf: Path, page: int) -> tuple[float, float]:
    out = subprocess.run(["pdfinfo", "-f", str(page), "-l", str(page), str(pdf)],
                         capture_output=True, text=True, check=True).stdout
    m = re.search(rf"Page\s+{page} size:\s+([\d.]+) x ([\d.]+)", out)
    return float(m.group(1)), float(m.group(2))


def page_count(pdf: Path) -> int:
    out = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True, check=True).stdout
    return int(re.search(r"^Pages:\s+(\d+)", out, re.M).group(1))


def near(a: float, b: float, tol: float = 0.6) -> bool:
    return abs(a - b) <= tol


def page_text(pdf: Path, page: int) -> str:
    return subprocess.run(["pdftotext", "-f", str(page), "-l", str(page), str(pdf), "-"],
                          capture_output=True, text=True).stdout


def find_page(pdf: Path, needle: str) -> int:
    """First page whose text starts with (or, failing that, contains) needle; 0 if none."""
    n = page_count(pdf)
    texts = {p: page_text(pdf, p) for p in range(1, n + 1)}
    for p, t in texts.items():
        if t.lstrip().startswith(needle):
            return p
    return next((p for p, t in texts.items() if needle in t), 0)


with tempfile.TemporaryDirectory() as tmp:
    work = Path(tmp)
    copy_template(work)
    res = build(work)
    r.check("template builds (latexmk, LuaLaTeX + biber)", res.returncode == 0,
            res.stdout[-500:] + res.stderr[-500:])
    # outside a clone of the repository the output stays next to thesis.tex (Overleaf)
    build_dir = work
    pdf = build_dir / "thesis.pdf"
    log = (build_dir / "thesis.log").read_text(encoding="utf-8", errors="replace") \
        if (build_dir / "thesis.log").exists() else ""

    warnings = [line for line in log.splitlines()
                if re.search(r"warning", line, re.I) and "infwarerr" not in line]
    r.check("no warnings in the log", not warnings, " | ".join(warnings[:3]))
    r.check("no missing glyphs", "Missing character" not in log)
    r.check("outside a clone the output stays next to thesis.tex (Overleaf)",
            (work / "thesis.pdf").exists() and not (work / "build").exists())
    r.check("thesis has 16 pages", pdf.exists() and page_count(pdf) == 16,
            str(page_count(pdf)) if pdf.exists() else "no PDF")
    r.check("abstract PDF has 2 pages (one per language, LF 5.1)",
            page_count(build_dir / "abstract.pdf") == 2)

    fonts = subprocess.run(["pdffonts", str(pdf)], capture_output=True, text=True).stdout
    body_fonts = [l for l in fonts.splitlines()[2:] if "Arimo" in l or "Arial" in l]
    not_embedded = [l for l in fonts.splitlines()[2:] if l.split() and " no " in f" {l} "
                    and l.split()[-5] == "no"]
    r.check("body font is Arial or metric-identical Arimo (Word)", bool(body_fonts))
    r.check("all fonts embedded", not not_embedded, " | ".join(not_embedded[:2]))

    # Page 1: title page (Roman I, no visible page number)
    p1 = pdftext_bbox(pdf, 1)
    r.check("title page shows BACHELORARBEIT", any(w[4] == "BACHELORARBEIT" for w in p1))
    r.check("title page details start 3 cm from the left (Word)",
            any(w[4].startswith("Studierende") and near(w[0], 85.04, 1.0) for w in p1))
    r.check("front matter shows no page number (Word)",
            not any(re.fullmatch(r"[IVX]+", w[4]) and w[1] > 780 for w in pdftext_bbox(pdf, 2)))

    # Page 6: first page of the main text (Arabic 1, LF 5.1)
    intro = find_page(pdf, "1 Einleitung")
    p6 = pdftext_bbox(pdf, intro)
    r.check("introduction starts on Arabic page 1, number bottom right (Word)",
            any(w[4] == "1" and w[1] > 780 and near(w[2], 524.4, 1.0) for w in p6))
    lefts = sorted({round(w[0], 1) for w in p6 if w[1] < 780})
    r.check("text starts 3 cm from the left edge (Word)", bool(lefts) and near(lefts[0], 85.04, 1.0),
            str(lefts[:3]))
    lines = sorted({round(w[1], 1) for w in p6 if w[4].startswith("Platzhaltertext")})
    body_tops = sorted({round(w[1], 1) for w in p6 if near(w[0], 85.04, 1.0) and 90 < w[1] < 200})
    pitches = [b - a for a, b in zip(body_tops, body_tops[1:])]
    r.check("body line pitch 18.95 pt = 1.5 lines at 11 pt (Word)",
            any(near(p, 18.95, 0.2) for p in pitches), str(pitches[:4]))

    # \tablerowsep: rows of a \tablefont table (10 pt single = 11.5 pt) are 3 pt further apart
    p7 = pdftext_bbox(pdf, find_page(pdf, "Anhang"))
    row_a = [w[1] for w in p7 if w[4] == "Example" and w[0] < 100]
    row_b = [w[1] for w in p7 if w[4] == "Beispiel" and w[0] < 100]
    gap = (row_b[-1] - row_a[0]) if row_a and row_b else 0
    r.check("\\tablerowsep adds 3 pt between table rows", near(gap, 14.5, 0.6), f"{gap:.2f}")

    # \continuedcaption: same number with "(Fortsetzung)", one entry in the list of tables
    alltext = "".join(page_text(pdf, p) for p in range(1, page_count(pdf) + 1))
    lot = page_text(pdf, find_page(pdf, "Abbildungsverzeichnis"))
    r.check("split table: second part 'Tabelle 2: … (Fortsetzung)', one list entry",
            "Tabelle 2: Ergebnisse der Studien (Fortsetzung)" in alltext
            and lot.count("Ergebnisse der Studien") == 1 and "Fortsetzung" not in lot)
    # \prepost: the arrows of two rows line up
    pp = pdftext_bbox(pdf, find_page(pdf, "Tabelle 2: Ergebnisse der Studien") or 1)
    arrows = sorted(round(w[0], 1) for w in pp if w[4] == "→")
    r.check("\\prepost values line up (arrows at the same position)",
            len(arrows) >= 2 and abs(arrows[0] - arrows[-1]) < 0.3, str(arrows))
    acr = page_text(pdf, find_page(pdf, "Abkürzungsverzeichnis"))
    r.check("an abbreviation used only in a table is listed", "RCT: randomisierte kontrollierte Studie" in acr)

    # Bibliography: hanging indent 0.5 cm (Word template comment) = 14.17 pt
    bib = pdftext_bbox(pdf, find_page(pdf, "Literaturverzeichnis"))
    starts = sorted({round(w[0], 1) for w in bib if w[1] > 100 and w[1] < 780})
    r.check("bibliography has a hanging indent of 0.5 cm (Word comment)",
            len(starts) >= 2 and near(starts[0], 85.04, 1.0) and any(near(x, 85.04 + 14.17, 0.8) for x in starts),
            str(starts[:4]))

    # Lists: "Abbildung 1: Title" (Word)
    lof = page_text(pdf, find_page(pdf, "Abbildungsverzeichnis")) + page_text(pdf, find_page(pdf, "Abkürzungsverzeichnis"))
    r.check("list of figures entry reads 'Abbildung 1: …' (Word)",
            "Abbildung 1: Studienauswahl nach PRISMA" in lof, lof[:200])
    r.check("list of abbreviations reads 'ID: long form' (Word)", "ROM: Range of Motion" in lof)

    # Landscape page in the appendix: real landscape page size, page number at the bottom
    land = find_page(pdf, "Vollständige Extraktionstabellen")
    w12, h12 = page_size(pdf, land)
    r.check("landscape page is 297 x 210 mm", near(w12, 841.89, 1) and near(h12, 595.28, 1))
    p12 = pdftext_bbox(pdf, land)
    r.check("landscape page shows 'A' and the page number at its bottom (Word)",
            any(w[4] == "A" and w[1] > 520 for w in p12) and any(w[4] == "2" and w[1] > 520 for w in p12))
    w11, h11 = page_size(pdf, find_page(pdf, "Anhang"))
    r.check("appendix starts in portrait", near(w11, 595.28, 1))

    # PRISMA 2020 flow diagram (TikZ pattern, appendix D): boxes with the template wording, inside the text area
    pr = find_page(pdf, "PRISMA-Flussdiagramm als TikZ-Muster")
    pr_words = pdftext_bbox(pdf, pr)
    pr_text = page_text(pdf, pr)
    r.check("PRISMA TikZ pattern shows all boxes of the template",
            all(t in pr_text for t in ["Identifikation", "Screening", "Eingeschlossen", "Identifizierte Datensätze",
                                       "Gescreente Datensätze", "Zum Abruf gesuchte Berichte",
                                       "Nicht abrufbare Berichte", "Auf Eignung beurteilte Berichte",
                                       "Ausgeschlossene Berichte", "eingeschlossene Studien"]))
    r.check("PRISMA TikZ pattern stays inside the text area",
            all(w[0] >= 84 and w[2] <= 525.5 for w in pr_words if w[1] < 780),
            str([w[4] for w in pr_words if w[2] > 525.5][:3]))
    r.check("PRISMA TikZ pattern is in the list of figures", "PRISMA 2020" in lof and "Abbildung 3" in
            page_text(pdf, find_page(pdf, "Abbildungsverzeichnis")))

    # Statutory declaration: wording of the examination regulations 6.4
    p2 = " ".join(w[4] for w in pdftext_bbox(pdf, 2))
    r.check("statutory declaration with the PO wording",
            "Hiermit erkläre ich an Eides statt" in p2 and "durch künstliche" in p2)
    p2w = pdftext_bbox(pdf, 2)
    r.check("statutory declaration has no dotted lines (PO 2026-11-30)",
            not any("....." in w[4] for w in p2w))
    title_date = re.search(r"Salzburg, am (\S+)", " ".join(w[4] for w in p1))
    r.check("date on the declaration starts at the text margin (PO 2026-11-30)",
            title_date is not None and any(w[4] == title_date.group(1) and near(w[0], 85.04, 0.6)
                                           for w in p2w))
    r.check("statutory declaration carries the date of the title page",
            title_date is not None and title_date.group(1) in p2.split(),
            title_date.group(1) if title_date else "no date on the title page")

    # check-thesis.sh on the template: placeholders are too short -> exit 1, scope red
    chk = subprocess.run(["scripts/check-thesis.sh"], cwd=work, capture_output=True, text=True)
    r.check("check-thesis.sh fails on the placeholder template", chk.returncode == 1, chk.stdout[-300:])
    r.check("check-thesis.sh reports the scope as red", "❌ Umfang" in chk.stdout)
    r.check("check-thesis.sh finds no ungendered forms in the template", "✅ Gendern" in chk.stdout)

    # Gender check: an ungendered form is found, gendered forms are not
    chapter = work / "chapters" / "05-discussion.tex"
    original = chapter.read_text(encoding="utf-8")
    chapter.write_text(original + "\nDie Patient*innen und Teilnehmer:innen.\n", encoding="utf-8")
    chk = subprocess.run(["scripts/check-thesis.sh"], cwd=work, capture_output=True, text=True)
    r.check("gendered forms pass the gender check", "✅ Gendern" in chk.stdout)
    chapter.write_text(original + "\nDie Patienten wurden befragt.\n", encoding="utf-8")
    chk = subprocess.run(["scripts/check-thesis.sh"], cwd=work, capture_output=True, text=True)
    r.check("an ungendered form fails the gender check", "❌ Gendern" in chk.stdout)
    chapter.write_text(original, encoding="utf-8")

    # A heading directly followed by a subheading is reported (PO 2026-12-01)
    r.check("headings of the template have text before their subheadings", "✅ Nach jeder Überschrift" in chk.stdout)
    chapter.write_text(original + "\n\\section{Ohne Einleitung}\n\\label{sec:x}\n% Kommentar\n\n"
                       "\\subsection{Direkt danach}\nText.\n", encoding="utf-8")
    chk = subprocess.run(["scripts/check-thesis.sh"], cwd=work, capture_output=True, text=True)
    r.check("a heading directly followed by a subheading is reported",
            "❌ Überschrift direkt gefolgt" in chk.stdout and "05-discussion.tex" in chk.stdout, chk.stdout[-300:])
    chapter.write_text(original, encoding="utf-8")
    chk = subprocess.run(["scripts/check-thesis.sh"], cwd=work, capture_output=True, text=True)

    # Every table and figure must be referred to in the text (Word comment)
    results = work / "chapters" / "04-results.tex"
    original = results.read_text(encoding="utf-8")
    chk = subprocess.run(["scripts/check-thesis.sh"], cwd=work, capture_output=True, text=True)
    r.check("all tables and figures of the template are referred to", "✅ Jede Tabelle" in chk.stdout)
    results.write_text(original.replace("Tabelle~\\ref{tab:characteristics}", "Tabelle"), encoding="utf-8")
    chk = subprocess.run(["scripts/check-thesis.sh"], cwd=work, capture_output=True, text=True)
    r.check("a table without reference in the text is reported", "❌ Ohne Bezug" in chk.stdout
            and "tab:characteristics" in chk.stdout)
    results.write_text(original.replace("\\tablefont\n", "\\tablefont[8]\n", 1), encoding="utf-8")
    chk = subprocess.run(["scripts/check-thesis.sh"], cwd=work, capture_output=True, text=True)
    r.check("a table font below 10 pt is reported as a deviation", "kleiner als 10 pt (8 pt)" in chk.stdout)
    results.write_text(original, encoding="utf-8")

def images_on_page(pdf: Path, page: int) -> int:
    out = subprocess.run(["pdfimages", "-list", "-f", str(page), "-l", str(page), str(pdf)],
                         capture_output=True, text=True, check=True).stdout
    # one line per image; a soft mask (alpha channel) is listed as "smask" and not counted
    return sum(1 for line in out.splitlines()[2:] if len(line.split()) > 2 and line.split()[2] == "image")


# Signature image on the statutory declaration (optional, \\signature in metadata.tex)
with tempfile.TemporaryDirectory() as tmp:
    work = Path(tmp)
    copy_template(work)
    shutil.copy2(FIXTURES / "signature.png", work / "signature.png")
    res = build(work, "thesis.tex")
    r.check("without \\signature the declaration has no image", images_on_page(work / "thesis.pdf", 2) == 0)
    with (work / "metadata.tex").open("a", encoding="utf-8") as fh:
        fh.write("\n\\signature{signature.png}\n")
    res = build(work, "thesis.tex")
    r.check("with \\signature the declaration shows the signature image",
            res.returncode == 0 and images_on_page(work / "thesis.pdf", 2) == 1,
            res.stdout[-300:])

# landscapepage*: the landscape page follows the current page, the text fills it first
with tempfile.TemporaryDirectory() as tmp:
    work = Path(tmp)
    shutil.copy2(ROOT / "fhs-pth-thesis.cls", work / "fhs-pth-thesis.cls")
    shutil.copy2(FIXTURES / "landscape-afterpage.tex", work / "landscape-afterpage.tex")
    res = subprocess.run(["latexmk", "-lualatex", "-interaction=nonstopmode", "-halt-on-error",
                          "landscape-afterpage.tex"], cwd=work, capture_output=True, text=True)
    lpdf = work / "landscape-afterpage.pdf"
    ok_build = res.returncode == 0 and lpdf.exists()
    first = " ".join(w[4] for w in pdftext_bbox(lpdf, 1)) if ok_build else ""
    second_w = page_size(lpdf, 2)[0] if ok_build and page_count(lpdf) >= 2 else 0
    r.check("landscapepage*: text after it stays on the first page, landscape page follows",
            "Folgetext" in first and "Querformatinhalt" not in first and near(second_w, 841.89, 1),
            first[:120])

# Float placement: between the paragraphs (Word template comments)
with tempfile.TemporaryDirectory() as tmp:
    work = Path(tmp)
    shutil.copy2(ROOT / "fhs-pth-thesis.cls", work / "fhs-pth-thesis.cls")
    shutil.copy2(FIXTURES / "float-here.tex", work / "float-here.tex")
    res = subprocess.run(["latexmk", "-lualatex", "-interaction=nonstopmode", "-halt-on-error",
                          "float-here.tex"], cwd=work, capture_output=True, text=True)
    words = pdftext_bbox(work / "float-here.pdf", 1) if res.returncode == 0 else []
    ys = {w[4]: w[1] for w in words}
    r.check("a figure stands between the paragraphs around it",
            all(k in ys for k in ("Vorabsatz.", "Abbildungstitel", "Nachabsatz."))
            and ys["Vorabsatz."] < ys["Abbildungstitel"] < ys["Nachabsatz."], str(ys)[:150])

# Lists: kept together, list of abbreviations on a new page (PO 2026-11-30)
with tempfile.TemporaryDirectory() as tmp:
    work = Path(tmp)
    shutil.copy2(ROOT / "fhs-pth-thesis.cls", work / "fhs-pth-thesis.cls")
    shutil.copy2(FIXTURES / "lists-keep-together.tex", work / "lists.tex")
    res = subprocess.run(["latexmk", "-lualatex", "-interaction=nonstopmode", "-halt-on-error", "lists.tex"],
                         cwd=work, capture_output=True, text=True)
    lpdf = work / "lists.pdf"
    pages = {}
    if res.returncode == 0:
        for p in range(1, page_count(lpdf) + 1):
            pages[p] = " ".join(w[4] for w in pdftext_bbox(lpdf, p))
    lot = [p for p, t in pages.items() if "Tabellenverzeichnis" in t]
    lof = [p for p, t in pages.items() if "Abbildungsverzeichnis" in t]
    lot_entries = [p for p, t in pages.items() if lof and p >= lof[0]
                   and ("Tabelle 1: Tabelle" in t or "Tabelle 6: Tabelle" in t)]
    r.check("a list that does not fit on the rest of the page moves as a whole",
            len(lot) == 1 and set(lot_entries) == set(lot) and lof and lot[0] > lof[0],
            f"lof {lof} lot {lot} entries {lot_entries}")
    acr = [p for p, t in pages.items() if "Abkürzungsverzeichnis" in t]
    r.check("the list of abbreviations starts on a new page",
            len(acr) == 1 and pages[acr[0]].lstrip().startswith("Abkürzungsverzeichnis"),
            pages.get(acr[0], "")[:80] if acr else "missing")

# Bibliography: no entry is split across pages (PO 2026-11-30). Long entries with a
# hanging indent: every bibliography page starts with the first line of an entry
# (at the margin), never with a continuation line (indented 0.5 cm).
with tempfile.TemporaryDirectory() as tmp:
    work = Path(tmp)
    shutil.copy2(ROOT / "fhs-pth-thesis.cls", work / "fhs-pth-thesis.cls")
    entries = []
    for i in range(40):
        words = " ".join(f"Wort{i}x{j}" for j in range(28 + (i % 5) * 6))
        entries.append(f"@book{{b{i:02d},\n  author = {{Autor{i:02d}, Anna}},\n  title = {{{words}}},\n"
                       f"  publisher = {{Verlag}},\n  date = {{2020}},\n}}\n")
    (work / "long.bib").write_text("".join(entries), encoding="utf-8")
    (work / "bib.tex").write_text("\\documentclass{fhs-pth-thesis}\n\\addbibresource{long.bib}\n"
                                  "\\begin{document}\n\\mainmatter\nText.\\nocite{*}\n\\backmatter\n"
                                  "\\end{document}\n", encoding="utf-8")
    res = subprocess.run(["latexmk", "-lualatex", "-interaction=nonstopmode", "-halt-on-error", "bib.tex"],
                         cwd=work, capture_output=True, text=True)
    bpdf = work / "bib.pdf"
    split = []
    if res.returncode == 0:
        bib_pages = [p for p in range(1, page_count(bpdf) + 1)
                     if any(w[4].startswith("Autor") for w in pdftext_bbox(bpdf, p))]
        for p in bib_pages[1:]:
            body = [w for w in pdftext_bbox(bpdf, p) if w[1] < 780]
            first = min(body, key=lambda w: (round(w[1]), w[0])) if body else None
            if first is None or not near(first[0], 85.04, 1.0):
                split.append(p)
    r.check("no bibliography entry is split across pages",
            res.returncode == 0 and len(bib_pages) >= 3 and not split,
            f"pages {bib_pages if res.returncode == 0 else res.stdout[-200:]} split {split}")

# No single last line of a paragraph at the top of a page (widow, PO 2026-11-30): a paragraph
# of 6 lines where only 5 fit takes at least one more line to the next page.
with tempfile.TemporaryDirectory() as tmp:
    work = Path(tmp)
    shutil.copy2(ROOT / "fhs-pth-thesis.cls", work / "fhs-pth-thesis.cls")
    lines = "\\\\ ".join(f"Zeile{i}" for i in range(1, 7))
    (work / "widow.tex").write_text(
        "\\documentclass{fhs-pth-thesis}\n\\begin{document}\n\\mainmatter\n"
        "\\vspace*{\\dimexpr\\textheight-5\\baselineskip-\\topskip\\relax}\n\n"
        f"{lines}\n\n\\end{{document}}\n", encoding="utf-8")
    res = subprocess.run(["latexmk", "-lualatex", "-interaction=nonstopmode", "-halt-on-error", "widow.tex"],
                         cwd=work, capture_output=True, text=True)
    p2 = [w[4] for w in pdftext_bbox(work / "widow.pdf", 2)] if res.returncode == 0 and \
        page_count(work / "widow.pdf") >= 2 else []
    r.check("no single last line of a paragraph at the top of a page",
            sum(1 for w in p2 if w.startswith("Zeile")) >= 2, str(p2))

# Overleaf's default compiler is pdfLaTeX ("latexmk -pdf"): latexmkrc runs LuaLaTeX anyway
with tempfile.TemporaryDirectory() as tmp:
    work = Path(tmp)
    copy_template(work)
    res = subprocess.run(["latexmk", "-pdf", "thesis.tex"], cwd=work, capture_output=True, text=True)
    fonts = subprocess.run(["pdffonts", str(work / "thesis.pdf")], capture_output=True, text=True).stdout \
        if (work / "thesis.pdf").exists() else ""
    r.check("with pdfLaTeX selected (Overleaf default) the template still builds with LuaLaTeX",
            res.returncode == 0 and ("Arimo" in fonts or "Arial" in fonts), res.stdout[-300:])
    # without the latexmkrc, pdfLaTeX stops with a message that names the fix
    (work / "latexmkrc").unlink()
    res = subprocess.run(["pdflatex", "-interaction=nonstopmode", "thesis.tex"], cwd=work,
                         capture_output=True, text=True)
    r.check("plain pdfLaTeX stops with a message naming the compiler setting",
            res.returncode != 0 and "Compiler must be LuaLaTeX" in (work / "thesis.log").read_text(
                encoding="utf-8", errors="replace"))

# Word count: fixture with a known number of counted words
with tempfile.TemporaryDirectory() as tmp:
    work = Path(tmp)
    for f in ["fhs-pth-thesis.cls", "references.bib", "abbreviations.tex"]:
        shutil.copy2(ROOT / f, work / f)
    shutil.copy2(FIXTURES / "wordcount.tex", work / "wordcount.tex")
    res = subprocess.run(["latexmk", "-lualatex", "-interaction=nonstopmode", "-halt-on-error",
                          "wordcount.tex"], cwd=work, capture_output=True, text=True)
    aux = (work / "wordcount.aux").read_text(encoding="utf-8") if (work / "wordcount.aux").exists() else ""
    m = re.search(r"\\fhs@wordcount\{(\d+)\}", aux)
    # 7 words + citation "(Beispiel, 2022)." = 2 + "Range of Motion (ROM) sechs." = 5 -> 14;
    # not counted: front matter, headings, table, caption, table note, landscape page, back matter.
    r.check("word count of the fixture is 14 (running text incl. citations, LF 3.2.6)",
            res.returncode == 0 and m is not None and int(m.group(1)) == 14,
            m.group(1) if m else res.stdout[-300:])

sys.exit(r.done())
