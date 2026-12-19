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


def lattice_panel(cx, cy, v, positive, label, unit=30, n=4):
    """Points of Z^2 around (cx, cy); positive(m1, m2) says which are in the cone."""
    body = []
    vx, vy = v
    # The line through 0 orthogonal to v, and the half-plane on the side of v.
    r = 2.2 * unit * (n + 1)
    ox, oy = -vy, vx
    norm = (ox * ox + oy * oy) ** 0.5
    ox, oy = ox / norm, oy / norm
    nx, ny = vx / (vx * vx + vy * vy) ** 0.5, vy / (vx * vx + vy * vy) ** 0.5
    a = (cx + r * ox, cy - r * oy)
    b = (cx - r * ox, cy + r * oy)
    c = (b[0] + r * nx, b[1] - r * ny)
    d = (a[0] + r * nx, a[1] - r * ny)
    body.append(f'<clipPath id="clip-{label}"><rect x="{cx - unit * (n + 0.5):.1f}" '
                f'y="{cy - unit * (n + 0.5):.1f}" width="{unit * (2 * n + 1):.1f}" '
                f'height="{unit * (2 * n + 1):.1f}"/></clipPath>')
    body.append(f'<path d="M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f} L{c[0]:.1f},{c[1]:.1f} '
                f'L{d[0]:.1f},{d[1]:.1f} z" fill="{BLUE_FILL}" stroke="none" '
                f'clip-path="url(#clip-{label})"/>')
    body.append(f'<g clip-path="url(#clip-{label})">'
                + line(a[0], a[1], b[0], b[1], SOFT, 1.2, dash="5,4") + '</g>')
    body.append(line(cx - unit * (n + 0.5), cy, cx + unit * (n + 0.5), cy, FAINT, 1))
    body.append(line(cx, cy + unit * (n + 0.5), cx, cy - unit * (n + 0.5), FAINT, 1))
    for i in range(-n, n + 1):
        for j in range(-n, n + 1):
            x, y = cx + unit * i, cy - unit * j
            if (i, j) == (0, 0):
                body.append(circle(x, y, 4.2, fill=INK, stroke=INK))
            elif positive(i, j):
                body.append(circle(x, y, 4.2, fill=BLUE, stroke=BLUE))
            else:
                body.append(circle(x, y, 4.2, fill="#fff", stroke=SOFT, width=1.2))
    tip = (cx + 2.3 * unit * nx, cy - 2.3 * unit * ny)
    body.append(line(cx, cy, tip[0], tip[1], ORANGE, 2.2, arrow=True))
    body.append(math(tip[0] + 14, tip[1] - 6, "v", 18, color=ORANGE))
    body.append(text(cx, cy + unit * (n + 0.5) + 30, f"({label})", 16, color=SOFT))
    return body


def z2_orders():
    body = []
    slope = 2 ** 0.5 / 2
    v = (1.0, slope)
    body += lattice_panel(170, 160, v, lambda i, j: i + slope * j > 0, "a")
    body += lattice_panel(530, 160, (1.0, 0.0), lambda i, j: i > 0 or (i == 0 and j > 0), "b")
    body.append(text(360, 362, "filled: positive cone; open: negative; black: the identity",
                     14, color=SOFT))
    return svg(720, 378, "\n".join(body),
               "Two bi-orders of the integer lattice in the plane: in the first, the positive "
               "elements are the lattice points on the side of a vector of irrational slope; in the "
               "second, the lexicographic order, they are the points with positive first "
               "coordinate together with the points on the positive vertical half-axis")


def orderings_rx():
    body = []
    y = 95
    body.append(line(60, y, 660, y, INK, 1.6))
    body.append(path(f"M60,{y} L48,{y}", INK, 1.6))
    body.append(path(f"M660,{y} L672,{y}", INK, 1.6, arrow=True))
    body.append(math(686, y + 6, "ℝ", 19))
    a = 360
    body.append(line(a, y - 9, a, y + 9, INK, 1.8))
    body.append(math(a, y + 34, "a", 19))
    for x, lab in ((a - 22, "a" + sub("−")), (a + 22, "a" + sub("+"))):
        body.append(circle(x, y - 26, 5, fill=BLUE, stroke=BLUE))
        body.append(path(f"M{x},{y - 21} L{x},{y - 6}", BLUE, 1.3, arrow=True))
        body.append(math(x + (-16 if x < a else 16), y - 40, lab, 17, color=BLUE))
    for x, lab in ((36, "−∞"), (684, "+∞")):
        body.append(circle(x, y - 26, 5, fill=ORANGE, stroke=ORANGE))
        body.append(math(x, y - 42, lab, 17, color=ORANGE))
    body.append(text(360, 165, "Where X can sit: just left or just right of a real number a, "
                     "or beyond all real numbers", 14, color=SOFT))
    return svg(720, 185, "\n".join(body),
               "The orderings of the field of real rational functions as positions of X on the "
               "real line: just left of a real number a, just right of it, or beyond all real "
               "numbers on the left or on the right")


FIGURES = {
    "z2-orders": z2_orders,
    "orderings-rx": orderings_rx,
}

if __name__ == "__main__":
    for name, draw in FIGURES.items():
        (HERE / f"{name}.svg").write_text(draw(), encoding="utf-8", newline="\n")
    print(f"Wrote {len(FIGURES)} figures in {HERE}")
