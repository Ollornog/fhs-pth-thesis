#!/usr/bin/env python3
"""Write the empty screening protocol templates/screening-protocol.xlsx.

Four sheets for a literature review (PRISMA 2020): search, numbers, title/abstract screening,
full texts. Builds a flat OpenDocument spreadsheet and converts it with LibreOffice.
Usage: python3 tools/screening_protocol.py   (needs soffice)
"""
from __future__ import annotations

import shutil
import subprocess
import tempfile
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent

SHEETS = {
    "Suche": [["Datenbank", "Suchdatum", "Suchbegriffe", "Filter", "Treffer"]],
    "Zahlen": [
        ["Schritt", "n"],
        ["Treffer Datenbank 1", ""],
        ["Treffer Datenbank 2", ""],
        ["Duplikate entfernt", ""],
        ["Gesichtete Datensätze (Titel und Abstract)", ""],
        ["Ausgeschlossen nach Titel und Abstract", ""],
        ["Volltexte angefordert", ""],
        ["Volltexte nicht beschaffbar", ""],
        ["Volltexte geprüft", ""],
        ["Volltexte ausgeschlossen", ""],
        ["Eingeschlossene Studien", ""],
    ],
    "Titel_Abstract": [["ID (PMID oder DOI)", "Jahr", "Erstautor*in", "Titel", "Zeitschrift",
                        "Entscheidung", "Grund"]],
    "Volltexte": [["Nr.", "Publikation", "Quelle", "Volltext", "Entscheidung", "Grund"]],
}


def fods() -> str:
    tables = []
    for name, rows in SHEETS.items():
        body = []
        for i, row in enumerate(rows):
            style = ' table:style-name="Head"' if i == 0 else ""
            cells = "".join(
                f'<table:table-cell office:value-type="string"{style}><text:p>{escape(v)}</text:p>'
                f"</table:table-cell>" if v else "<table:table-cell/>" for v in row)
            body.append(f"<table:table-row>{cells}</table:table-row>")
        tables.append(f'<table:table table:name="{escape(name)}">'
                      f'<table:table-column table:number-columns-repeated="{len(rows[0])}" '
                      f'table:style-name="Col"/>{"".join(body)}</table:table>')
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<office:document xmlns:office="urn:oasis:names:tc:opendocument:xmlns:office:1.0"
 xmlns:table="urn:oasis:names:tc:opendocument:xmlns:table:1.0"
 xmlns:text="urn:oasis:names:tc:opendocument:xmlns:text:1.0"
 xmlns:style="urn:oasis:names:tc:opendocument:xmlns:style:1.0"
 xmlns:fo="urn:oasis:names:tc:opendocument:xmlns:xsl-fo-compatible:1.0"
 office:version="1.3" office:mimetype="application/vnd.oasis.opendocument.spreadsheet">
<office:automatic-styles>
 <style:style style:name="Col" style:family="table-column"><style:table-column-properties style:column-width="5cm"/></style:style>
 <style:style style:name="Head" style:family="table-cell"><style:text-properties fo:font-weight="bold"/></style:style>
</office:automatic-styles>
<office:body><office:spreadsheet>{"".join(tables)}</office:spreadsheet></office:body>
</office:document>
"""


def main() -> None:
    if not shutil.which("soffice"):
        raise SystemExit("soffice (LibreOffice) not found")
    out = ROOT / "templates"
    out.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "screening-protocol.fods"
        src.write_text(fods(), encoding="utf-8")
        subprocess.run(["soffice", "--headless", "--norestore", f"-env:UserInstallation=file://{tmp}/profile",
                        "--convert-to", "xlsx", "--outdir", str(out), str(src)],
                       check=True, capture_output=True)
    print("templates/screening-protocol.xlsx")


if __name__ == "__main__":
    main()
