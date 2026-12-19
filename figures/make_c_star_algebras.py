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


# --- Section 10: Bratteli diagrams ------------------------------------------------------

def sub(s):
    return f'<tspan baseline-shift="sub" font-size="12">{s}</tspan>'


def sup(s):
    return f'<tspan baseline-shift="super" font-size="12">{s}</tspan>'


def bratteli():
    """Example 10.3: the Bratteli diagrams of the CAR algebra, of C1+K and of C(Cantor set)."""
    body = []
    top, dy, r = 70, 70, 14
    levels = 4

    def node(x, y, label, fill=BLUE_FILL, stroke=BLUE):
        body.append(circle(x, y, r, fill=fill, stroke=stroke, width=1.6))
        body.append(text(x, y + 5.5, label, 15))

    def edge(x1, y1, x2, y2, offset=0.0, color=INK):
        # a straight edge between two nodes, shifted sideways by `offset` for multiple edges
        import math as _m
        dx, dy_ = x2 - x1, y2 - y1
        L = _m.hypot(dx, dy_)
        ux, uy = dx / L, dy_ / L
        nx, ny = -uy * offset, ux * offset
        body.append(line(x1 + ux * r + nx, y1 + uy * r + ny, x2 - ux * r + nx, y2 - uy * r + ny,
                         color, 1.4))

    # (a) the CAR algebra: M_{2^k} embedded twice in M_{2^{k+1}}
    xa = 90
    for lvl in range(levels):
        y = top + lvl * dy
        if lvl < levels - 1:
            edge(xa, y, xa, y + dy, -4)
            edge(xa, y, xa, y + dy, 4)
        node(xa, y, str(2 ** (lvl + 1)))
    body.append(text(xa, top + levels * dy - 22, "⋮", 18, color=SOFT))
    body.append(text(xa, top + levels * dy + 12, "(a) the CAR algebra", 15, color=SOFT))

    # (b) C1 + K: A_n = C + M_n
    xl, xr = 200, 290
    for lvl in range(levels):
        y = top + lvl * dy
        if lvl < levels - 1:
            edge(xl, y, xl, y + dy)
            edge(xl, y, xr, y + dy, color=ORANGE)
            edge(xr, y, xr, y + dy)
        node(xl, y, "1")
        node(xr, y, str(lvl + 1), fill=ORANGE_FILL, stroke=ORANGE)
    body.append(text((xl + xr) / 2, top + levels * dy - 22, "⋮", 18, color=SOFT))
    body.append(text((xl + xr) / 2, top + levels * dy + 12, "(b) ℂ1 + 𝒦", 15, color=SOFT))

    # (c) C(X) for the Cantor set X: each minimal projection splits in two
    x0, width = 380, 360
    pos = {}
    for lvl in range(levels):
        n = 2 ** lvl
        for j in range(n):
            pos[lvl, j] = (x0 + (j + 0.5) * width / n, top + lvl * dy)
    for lvl in range(levels - 1):
        for j in range(2 ** lvl):
            for k in (2 * j, 2 * j + 1):
                edge(*pos[lvl, j], *pos[lvl + 1, k])
    for (lvl, j), (x, y) in pos.items():
        node(x, y, "1")
    body.append(text(x0 + width / 2, top + levels * dy - 22, "⋮", 18, color=SOFT))
    body.append(text(x0 + width / 2, top + levels * dy + 12, "(c) C(X), X the Cantor set", 15,
                     color=SOFT))
    body.append(text(400, 30, "Each vertex is a summand of size n, a copy of M" + sub("n") +
                     "; each edge, one copy of it in a summand below", 14, color=SOFT))
    return svg(760, top + levels * dy + 30, "\n".join(body),
               "Three Bratteli diagrams: the CAR algebra, a single vertex at each level with sizes "
               "2, 4, 8, 16 joined by double edges; the unitisation of the compact operators, with a "
               "vertex of size 1 and a vertex of size n at level n; and the continuous functions on "
               "the Cantor set, with 1, 2, 4, 8 vertices of size 1, each splitting into two")


def packet_root():
    """The figure of the preprint on exactness of groupoids (Lemma gex-packet-reconstruction),
    redrawn from its picture environment: one unit of the picture is 5 pixels."""
    k, h = 5.0, 43
    X = lambda x: 20 + k * x
    Y = lambda y: 18 + k * (h - y)
    frame = lambda x, y: (f'<rect x="{X(x):.1f}" y="{Y(y + 27):.1f}" width="{k * 30:.1f}" '
                          f'height="{k * 27:.1f}" fill="none" stroke="{INK}" stroke-width="1.4"/>')
    body = [frame(17, 7), frame(47, 7)]
    body.append(math(X(32), Y(20.5) + 6, "P", 20))
    body.append(math(X(62), Y(20.5) + 6, "Q", 20))
    body.append(line(X(22), Y(34), X(40), Y(34), width=2, arrow=True))
    body.append(line(X(47), Y(34), X(65), Y(34), width=2, arrow=True))
    body.append(circle(X(47), Y(34), 4, fill=INK))
    body.append(math(X(45), Y(37), "v", 18, anchor="start"))
    body.append(text(X(18), Y(37), "last edge", 15, anchor="start"))
    body.append(text(X(53), Y(37), "first edge", 15, anchor="start"))
    body.append(text(X(49), Y(10), "seam", 15, anchor="start"))
    body.append(text(X(15), Y(0), "terminal copy |" + '<tspan font-style="italic">p</tspan>|', 15,
                     anchor="start"))
    body.append(text(X(61), Y(0), "initial copy 0", 15, anchor="start"))
    return svg(int(X(105)) + 10, int(Y(0)) + 14, "\n".join(body),
               "Two adjacent boxes P and Q sharing a vertical side, the seam, whose top end is the "
               "vertex v. The last edge, an arrow along the top of P, ends at v; the first edge, an "
               "arrow along the top of Q, starts at v. Below P: terminal copy |p|; below Q: initial "
               "copy 0")


FIGURES = {
    "bratteli": bratteli,
    "packet-root": packet_root,
}

if __name__ == "__main__":
    for name, draw in FIGURES.items():
        (HERE / f"{name}.svg").write_text(draw(), encoding="utf-8", newline="\n")
    print(f"Wrote {len(FIGURES)} figures in {HERE}")
