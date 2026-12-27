#!/usr/bin/env python3
"""Draw the figures of the encyclopaedia as SVG files, in this folder.

Both versions use these files: the MyST pages show them directly, the LaTeX site
shows them in place of the PDF copies that latex/build.sh makes for pdflatex.
Edit a figure here and run the script again; commit the SVG files with it.

Usage: python3 figures/make_figures.py
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
INK, SOFT, FAINT = "#25303b", "#5d6873", "#b7bfc6"
BLUE, BLUE_FILL, ORANGE, ORANGE_FILL = "#2f63b8", "#dbe6f7", "#c4661f", "#f8e3d2"
SERIF = "'STIX Two Text','Times New Roman',Times,serif"


def svg(width, height, body, title, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" role="img" aria-label="{title}">\n'
            f'<title>{title}</title>\n'
            '<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
            f'markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{INK}"/>'
            f'</marker>{defs}</defs>\n'
            f'<g font-family="{SERIF}" font-size="17" fill="{INK}">\n{body}\n</g>\n</svg>\n')


def text(x, y, s, size=17, anchor="middle", italic=False, color=INK, weight="normal"):
    style = ' font-style="italic"' if italic else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" '
            f'fill="{color}" font-weight="{weight}"{style}>{s}</text>')


def math(x, y, s, size=18, anchor="middle", color=INK):
    """A formula: letters in italic, everything else upright (pass <tspan> for mixtures)."""
    return text(x, y, s, size, anchor, italic=True, color=color)


def line(x1, y1, x2, y2, color=INK, width=1.5, dash=None, arrow=False):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    a = ' marker-end="url(#arrow)"' if arrow else ""
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" '
            f'stroke-width="{width}"{d}{a}/>')


def circle(x, y, r, fill="#fff", stroke=INK, width=1.5):
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" '
            f'stroke-width="{width}"/>')


def ellipse(cx, cy, rx, ry, fill="none", stroke=INK, width=1.5, rotate=0, opacity=1):
    t = f' transform="rotate({rotate} {cx:.1f} {cy:.1f})"' if rotate else ""
    return (f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{fill}" '
            f'fill-opacity="{opacity}" stroke="{stroke}" stroke-width="{width}"{t}/>')


def path(d, color=INK, width=1.5, fill="none", dash=None, arrow=False, arrow_start=False):
    s = f' stroke-dasharray="{dash}"' if dash else ""
    a = (' marker-end="url(#arrow)"' if arrow else "") + \
        (' marker-start="url(#arrow)"' if arrow_start else "")
    return f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{s}{a}/>'



def rbox(x, y, w, h, fill="#fff", stroke=INK, width=1.4):
    return (f'<rect x="{x - w / 2:.1f}" y="{y - h / 2:.1f}" width="{w:.1f}" height="{h:.1f}" '
            f'rx="7" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>')


# --- Subscripts and superscripts in labels ------------------------------------------

def sub(s):
    return f'<tspan baseline-shift="sub" font-size="12">{s}</tspan>'


def sup(s):
    return f'<tspan baseline-shift="super" font-size="12">{s}</tspan>'


def class_box(x, y, w, label, fill=BLUE_FILL, stroke=BLUE):
    return [rbox(x, y, w, 42, fill=fill, stroke=stroke), text(x, y + 6, label, 17)]


def polish_classes():
    body = [rbox(380, 185, 720, 330, fill="none", stroke=FAINT, width=1.2),
            text(36, 44, "Polish groups", 15, anchor="start", color=SOFT)]
    body += class_box(130, 90, 150, "abelian")
    body += class_box(310, 90, 150, "compact")
    body += class_box(505, 90, 170, "locally compact")
    body += class_box(670, 90, 110, "solvable")
    body += class_box(220, 185, 120, "TSI")
    body += class_box(430, 280, 120, "CLI", fill=ORANGE_FILL, stroke=ORANGE)
    for x1, y1, x2, y2 in ((130, 111, 196, 162), (310, 111, 246, 162), (282, 200, 372, 262),
                           (505, 111, 448, 257), (670, 111, 486, 262)):
        body.append(line(x1, y1, x2, y2, INK, 1.5, arrow=True))
    body.append(circle(48, 286, 4.5, fill=INK, stroke=INK))
    body.append(text(60, 291, "SL(2,ℝ): locally compact, not TSI", 14, anchor="start", color=SOFT))
    body.append(circle(48, 318, 4.5, fill=INK, stroke=INK))
    body.append(text(60, 323, "S" + sub("∞") + ": non-Archimedean, not CLI", 14,
                     anchor="start", color=SOFT))
    return svg(760, 370, "\n".join(body),
               "Inclusions among classes of Polish groups: abelian and compact groups are TSI; "
               "TSI, locally compact, and solvable groups are CLI. The group SL(2,R) is locally "
               "compact but not TSI, and the symmetric group S-infinity is not CLI")


FIGURES = {
    "polish-classes": polish_classes,
}

if __name__ == "__main__":
    for name, draw in FIGURES.items():
        (HERE / f"{name}.svg").write_text(draw(), encoding="utf-8", newline="\n")
    print(f"Wrote {len(FIGURES)} figures in {HERE}")
