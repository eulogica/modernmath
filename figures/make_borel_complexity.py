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


# --- Section 13: benchmark equivalence relations -----------------------------------------

def sub(s):
    return f'<tspan baseline-shift="sub" font-size="12">{s}</tspan>'


def sup(s):
    return f'<tspan baseline-shift="super" font-size="12">{s}</tspan>'


def upright(s):
    return f'<tspan font-style="normal">{s}</tspan>'


def benchmarks():
    """Theorem 13.1 and Proposition 13.2: the benchmarks and the strict reductions among them."""
    N = upright("&#8469;")
    A, B, C = 300, 510, 700
    nodes = {
        "id1": (A, 590, upright("id(1)")),
        "id2": (A, 535, upright("id(2)")),
        "idN": (A, 450, upright("id(") + N + upright(")")),
        "idC": (A, 390, upright("id(2") + sup("&#8469;") + upright(")")),
        "E0": (A, 325, "E" + sub("0")),
        "Einf": (A, 250, "E" + sub("&#8734;")),
        "jump": (A, 180, upright("=") + sup("+")),
        "graphs": (A, 110, upright("&#8773;") + sub(upright("graphs"))),
        "l1": (B, 250, "E" + sub("&#8467;" + sup("1"))),
        "lp": (B, 180, "E" + sub("&#8467;" + sup("p"))),
        "lq": (B, 110, "E" + sub("&#8467;" + sup("q"))),
        "orb": ((A + B) / 2, 40, "E" + sub(upright("orb"))),
        "E1": (C, 250, "E" + sub("1")),
    }
    W, H = 92, 34
    body = []

    def edge(a, b):
        x1, y1, _ = nodes[a]
        x2, y2, _ = nodes[b]
        dx, dy = x2 - x1, y2 - y1
        L = (dx * dx + dy * dy) ** 0.5
        ux, uy = dx / L, dy / L
        tx = (W / 2) / abs(ux) if ux else 1e9
        ty = (H / 2) / abs(uy) if uy else 1e9
        c = min(tx, ty) + 3
        body.append(line(x1 + ux * c, y1 + uy * c, x2 - ux * c, y2 - uy * c, arrow=True))

    for a, b in [("id1", "id2"), ("idN", "idC"), ("idC", "E0"), ("E0", "Einf"), ("Einf", "jump"),
                 ("jump", "graphs"), ("graphs", "orb"), ("E0", "l1"), ("l1", "lp"), ("lp", "lq"),
                 ("lq", "orb"), ("E0", "E1")]:
        edge(a, b)
    # id(2) < id(3) < ... < id(N): a line, three dots, an arrow
    body.append(line(A, 535 - H / 2 - 3, A, 507))
    for y in (499, 492, 485):
        body.append(circle(A, y, 1.6, fill=INK, width=0))
    body.append(line(A, 477, A, 450 + H / 2 + 3, arrow=True))
    for k, (x, y, label) in nodes.items():
        warm = k in ("graphs", "orb")
        body.append(rbox(x, y, W, H, fill=ORANGE_FILL if warm else BLUE_FILL,
                         stroke=ORANGE if warm else BLUE))
        body.append(math(x, y + 6, label, 18))
    left = A - W / 2 - 14
    for y, s, color in [(567, "finitely many classes", SOFT), (455, "countably many classes", SOFT),
                        (395, "smooth", SOFT), (330, "least non-smooth", SOFT),
                        (255, "universal countable", SOFT), (115, "not Borel", ORANGE)]:
        body.append(text(left, y, s, 13, anchor="end", color=color))
    right = B + W / 2 + 12
    body.append(text((A + B) / 2 + W / 2 + 12, 37, "universal orbit", 13, anchor="start", color=ORANGE))
    body.append(text((A + B) / 2 + W / 2 + 12, 53, "equivalence relation, not Borel", 13, anchor="start",
                     color=ORANGE))
    body.append(text(right, 175, "turbulent: not below any", 13, anchor="start", color=SOFT))
    body.append(text(right, 191, "orbit relation of S" + sub("&#8734;"), 13, anchor="start", color=SOFT))
    body.append(text(C, 290, "hypersmooth; not below any", 13, color=SOFT))
    body.append(text(C, 306, "orbit relation of a Polish group", 13, color=SOFT))
    return svg(820, 620, "\n".join(body),
               "The benchmark equivalence relations from id(1) to the universal orbit equivalence "
               "relation, with an arrow from each relation to the relations strictly above it: "
               "the identity relations, E0, then three branches, E-infinity, =+ and isomorphism of "
               "countable graphs; E-l1, E-lp and E-lq; and E1")


FIGURES = {
    "benchmarks": benchmarks,
}

if __name__ == "__main__":
    for name, draw in FIGURES.items():
        (HERE / f"{name}.svg").write_text(draw())
    print(f"Wrote {len(FIGURES)} figures in {HERE}")
