#!/usr/bin/env python3
"""Draw the example figures of the template (figures/example-bars.png, figures/prisma.png).

A model for own figures, not a library: copy it and adapt the data. The rules come from the
comments of the Word template and from practice with printed theses:

- width 15.5 cm (the text width), 300 dpi;
- Arial 10 pt (here: the metric-identical Arimo from TeX Live), headings 11 pt bold;
- black and white: hatching and marker shapes instead of colour, so the figure survives
  printing and is readable with colour vision deficiency;
- the caption is set by LaTeX below the figure, not drawn into the picture.

Requires Pillow. Usage: python3 tools/example_figures.py
"""
from __future__ import annotations

import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
DPI = 300
WIDTH = round(15.5 / 2.54 * DPI)          # 15.5 cm text width
PT = DPI / 72                              # pixels per point


def font(bold: bool = False, size_pt: float = 10) -> ImageFont.FreeTypeFont:
    name = "Arimo-Bold.ttf" if bold else "Arimo-Regular.ttf"
    path = subprocess.run(["kpsewhich", name], capture_output=True, text=True).stdout.strip()
    if not path:
        raise SystemExit(f"{name} not found (TeX Live with the package arimo needed)")
    return ImageFont.truetype(path, round(size_pt * PT))


def hatch(draw: ImageDraw.ImageDraw, box: tuple[int, int, int, int], step: int = 18) -> None:
    """Diagonal hatching inside box (black lines on white)."""
    x0, y0, x1, y1 = box
    layer = Image.new("1", (x1 - x0, y1 - y0), 1)
    d = ImageDraw.Draw(layer)
    for x in range(-(y1 - y0), x1 - x0, step):
        d.line([(x, y1 - y0), (x + (y1 - y0), 0)], fill=0, width=3)
    draw._image.paste(layer.convert("L"), (x0, y0))
    draw.rectangle(box, outline=0, width=3)


def bars() -> Image.Image:
    """Horizontal bars, two groups distinguished by hatching (not by colour)."""
    data = [("Studie A", 5, 10), ("Studie B", 10, 14), ("Studie C", 14, 21), ("Studie D", 7, 7),
            ("Studie E", 21, 28)]
    f, fb = font(), font(bold=True, size_pt=11)
    height = round(7.5 / 2.54 * DPI)
    img = Image.new("L", (WIDTH, height), 255)
    d = ImageDraw.Draw(img)
    d.text((WIDTH // 2, 10), "Dauer der Intervention", font=fb, fill=0, anchor="mt")
    left, right, top, bottom = 330, WIDTH - 80, 110, height - 230
    vmax = 30
    row = (bottom - top) / len(data)
    for i, (label, a, b) in enumerate(data):
        y = top + i * row
        d.text((left - 20, y + row / 2), label, font=f, fill=0, anchor="rm")
        h = row * 0.32
        x = lambda v: left + (right - left) * v / vmax  # noqa: E731
        d.rectangle((left, y + row * 0.14, x(a), y + row * 0.14 + h), fill=0)
        hatch(d, (left, round(y + row * 0.52), round(x(b)), round(y + row * 0.52 + h)))
    d.line((left, top, left, bottom), fill=0, width=3)
    d.line((left, bottom, right, bottom), fill=0, width=3)
    for v in range(0, vmax + 1, 5):
        xv = left + (right - left) * v / vmax
        d.line((xv, bottom, xv, bottom + 14), fill=0, width=3)
        d.text((xv, bottom + 22), str(v), font=f, fill=0, anchor="mt")
    d.text(((left + right) / 2, bottom + 80), "Tage", font=f, fill=0, anchor="mt")
    # legend: shapes, not colours
    ly = height - 60
    d.rectangle((left, ly - 18, left + 60, ly + 18), fill=0)
    d.text((left + 80, ly), "Interventionsgruppe", font=f, fill=0, anchor="lm")
    lx = left + 620
    hatch(d, (lx, ly - 18, lx + 60, ly + 18))
    d.text((lx + 80, ly), "Kontrollgruppe", font=f, fill=0, anchor="lm")
    return img


def prisma() -> Image.Image:
    """PRISMA 2020 flow diagram for database searches (placeholders n = …)."""
    f, fb = font(), font(bold=True)
    height = round(15 / 2.54 * DPI)
    img = Image.new("L", (WIDTH, height), 255)
    d = ImageDraw.Draw(img)
    side_w, gap = 120, 60
    col_w = (WIDTH - side_w - 3 * gap) // 2
    lx = side_w + gap
    rx = lx + col_w + gap

    def box(x: int, y: int, h: int, lines: list[str], bold_first: bool = False) -> tuple[int, int, int, int]:
        d.rectangle((x, y, x + col_w, y + h), outline=0, width=3)
        ty = y + 24
        for i, line in enumerate(lines):
            d.text((x + 24, ty), line, font=fb if (bold_first and i == 0) else f, fill=0)
            ty += round(13 * PT)
        return x, y, x + col_w, y + h

    def arrow(x0: float, y0: float, x1: float, y1: float) -> None:
        d.line((x0, y0, x1, y1), fill=0, width=3)
        if x0 == x1:   # down
            d.polygon([(x1 - 14, y1 - 24), (x1 + 14, y1 - 24), (x1, y1)], fill=0)
        else:          # right
            d.polygon([(x1 - 24, y1 - 14), (x1 - 24, y1 + 14), (x1, y1)], fill=0)

    def side(y0: int, y1: int, label: str) -> None:
        d.rectangle((0, y0, side_w, y1), fill=225, outline=0, width=3)
        txt = Image.new("L", (y1 - y0, side_w), 225)
        ImageDraw.Draw(txt).text(((y1 - y0) // 2, side_w // 2), label, font=font(bold=True, size_pt=9),
                                 fill=0, anchor="mm")
        img.paste(txt.rotate(90, expand=True), (0, y0))

    h_first, h, h_reasons, h_last, vgap = 300, 190, 250, 300, 70
    heights = [h_first, h, h, h_reasons, h_last]
    rows = [30]
    for hh in heights[:-1]:
        rows.append(rows[-1] + hh + vgap)
    a = box(lx, rows[0], h_first, ["Treffer in Datenbanken", "(n = …)", "Datenbank 1 (n = …)", "Datenbank 2 (n = …)"])
    box(rx, rows[0], h_first, ["Vor dem Screening entfernt:", "Duplikate (n = …)"])
    b = box(lx, rows[1], h, ["Gesichtete Datensätze", "(n = …)"])
    box(rx, rows[1], h, ["Ausgeschlossen nach Titel", "und Abstract (n = …)"])
    c = box(lx, rows[2], h, ["Volltexte angefordert", "(n = …)"])
    box(rx, rows[2], h, ["Nicht beschaffbar", "(n = …)"])
    e = box(lx, rows[3], h_reasons, ["Volltexte geprüft", "(n = …)"])
    box(rx, rows[3], h_reasons, ["Ausgeschlossen (n = …):", "Grund 1 (n = …)", "Grund 2 (n = …)", "Grund 3 (n = …)"])
    g = box(lx, rows[4], h_last, ["Eingeschlossene Studien", "(n = …)"])
    for top, bot in [(a, b), (b, c), (c, e), (e, g)]:
        arrow((top[0] + top[2]) / 2, top[3], (top[0] + top[2]) / 2, bot[1])
    for r_, hh in zip(rows[:4], heights[:4]):
        arrow(lx + col_w, r_ + hh / 2, rx, r_ + hh / 2)
    side(rows[0], rows[0] + h_first, "Identifikation")
    side(rows[1], rows[3] + h_reasons, "Screening")
    side(rows[4], rows[4] + h_last, "Eingeschlossen")
    h2 = h_last
    return img.crop((0, 0, WIDTH, rows[4] + h2 + 30))


def main() -> None:
    out = ROOT / "figures"
    out.mkdir(exist_ok=True)
    bars().save(out / "example-bars.png", dpi=(DPI, DPI))
    prisma().save(out / "prisma.png", dpi=(DPI, DPI))
    print("figures/example-bars.png, figures/prisma.png")


if __name__ == "__main__":
    main()
