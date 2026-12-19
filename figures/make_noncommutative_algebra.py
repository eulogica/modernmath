#!/usr/bin/env python3
"""Draw the figures of the part Noncommutative algebra as SVG files, in this folder.

Both versions use these files: the MyST pages show them directly, the LaTeX site
shows them in place of the PDF copies that latex/build.sh makes for pdflatex.
Edit a figure here and run the script again; commit the SVG files with it.

Usage: python3 figures/make_noncommutative_algebra.py
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
INK, SOFT, FAINT = "#25303b", "#5d6873", "#b7bfc6"
BLUE, BLUE_FILL, ORANGE, ORANGE_FILL = "#2f63b8", "#dbe6f7", "#c4661f", "#f8e3d2"
SERIF = "'STIX Two Text','Times New Roman',Times,serif"


def svg(width, height, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" '
            f'width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" role="img" aria-label="{title}">\n'
            f'<title>{title}</title>\n'
            '<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
            f'markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{INK}"/>'
            '</marker></defs>\n'
            f'<g font-family="{SERIF}" font-size="17" fill="{INK}">\n{body}\n</g>\n</svg>\n')


def text(x, y, s, size=17, anchor="middle", italic=False, color=INK):
    style = ' font-style="italic"' if italic else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" '
            f'fill="{color}"{style}>{s}</text>')


def line(x1, y1, x2, y2, color=INK, width=1.5, dash=None, arrow=False):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    a = ' marker-end="url(#arrow)"' if arrow else ""
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" '
            f'stroke-width="{width}"{d}{a}/>')


def rbox(x, y, w, h, fill="#fff", stroke=INK, width=1.4):
    return (f'<rect x="{x - w / 2:.1f}" y="{y - h / 2:.1f}" width="{w:.1f}" height="{h:.1f}" '
            f'rx="7" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>')


def ring_classes():
    """The implications between classes of rings: two rows of three boxes."""
    body = []
    xs = (130, 380, 630)
    top, bottom = 70, 210
    w, h = 170, 44
    top_row = ("semisimple", "J-semisimple", "semiprime")
    bottom_row = ("simple", "left primitive", "prime")
    for x, label in zip(xs, top_row):
        body.append(rbox(x, top, w, h, fill=BLUE_FILL, stroke=BLUE))
        body.append(text(x, top + 6, label))
    for x, label in zip(xs, bottom_row):
        body.append(rbox(x, bottom, w, h, fill=ORANGE_FILL, stroke=ORANGE))
        body.append(text(x, bottom + 6, label))
    # Horizontal implications in each row.
    for y in (top, bottom):
        for x1, x2 in zip(xs, xs[1:]):
            body.append(line(x1 + w / 2 + 6, y, x2 - w / 2 - 8, y, INK, 1.6, arrow=True))
    # Vertical implications: left primitive => J-semisimple, prime => semiprime.
    for x in xs[1:]:
        body.append(line(x, bottom - h / 2 - 4, x, top + h / 2 + 8, INK, 1.6, arrow=True))
    # Simple and left artinian => semisimple.
    body.append(line(xs[0], bottom - h / 2 - 4, xs[0], top + h / 2 + 8, SOFT, 1.6,
                     dash="6,4", arrow=True))
    body.append(text(xs[0] - 12, (top + bottom) / 2 + 5, "if left artinian", 14,
                     anchor="end", italic=True, color=SOFT))
    body.append(text(380, 272, "For left artinian rings each horizontal implication "
                     "is an equivalence", 14, color=SOFT))
    return svg(760, 290, "\n".join(body),
               "Implications between classes of rings: semisimple implies J-semisimple "
               "implies semiprime; simple implies left primitive implies prime; left "
               "primitive implies J-semisimple and prime implies semiprime; a simple left "
               "artinian ring is semisimple; for left artinian rings the horizontal "
               "implications are equivalences")


def regular_classes():
    """Classes of rings around von Neumann regularity: a row and two branches."""
    body = []
    w, h = 170, 44
    xs = (110, 330, 550, 770)
    top = 110
    row = ("semisimple", "unit-regular", "von Neumann regular", "exchange ring")
    for x, label in zip(xs, row):
        body.append(rbox(x, top, w if x != 550 else 190, h, fill=BLUE_FILL, stroke=BLUE))
        body.append(text(x, top + 6, label))
    for (x1, w1), (x2, w2) in zip(((110, w), (330, w), (550, 190)),
                                  ((330, w), (550, 190), (770, w))):
        body.append(line(x1 + w1 / 2 + 6, top, x2 - w2 / 2 - 8, top, INK, 1.6, arrow=True))
    bottom = 240
    below = ((330, "stably finite"), (550, "J-semisimple"),
             (770, "C*-algebra, real rank 0"))
    for x, label in below:
        ww = 200 if x == 770 else w
        body.append(rbox(x, bottom, ww, h, fill=ORANGE_FILL, stroke=ORANGE))
        body.append(text(x, bottom + 6, label, 16))
    # unit-regular => stably finite, regular => J-semisimple (downwards).
    for x in (330, 550):
        body.append(line(x, top + h / 2 + 4, x, bottom - h / 2 - 8, INK, 1.6, arrow=True))
    # real rank zero C*-algebras are exchange rings (upwards).
    body.append(line(770, bottom - h / 2 - 4, 770, top + h / 2 + 8, INK, 1.6, arrow=True))
    # left noetherian regular rings are semisimple: dashed arc above the row.
    body.append(f'<path d="M 550 {top - h / 2 - 4} C 500 {top - 90}, 160 {top - 90}, '
                f'110 {top - h / 2 - 8}" fill="none" stroke="{SOFT}" stroke-width="1.6" '
                f'stroke-dasharray="6,4" marker-end="url(#arrow)"/>')
    body.append(text(330, top - 84, "if left noetherian", 14, italic=True, color=SOFT))
    return svg(890, 280, "\n".join(body),
               "Implications between classes of rings: semisimple implies unit-regular "
               "implies von Neumann regular implies exchange ring; unit-regular implies "
               "stably finite; von Neumann regular implies J-semisimple; C*-algebras of "
               "real rank zero are exchange rings; a left noetherian von Neumann regular "
               "ring is semisimple")


FIGURES = {
    "ring-classes": ring_classes,
    "regular-classes": regular_classes,
}

if __name__ == "__main__":
    for name, draw in FIGURES.items():
        (HERE / f"{name}.svg").write_text(draw(), encoding="utf-8", newline="\n")
    print(f"Wrote {len(FIGURES)} figures in {HERE}")
