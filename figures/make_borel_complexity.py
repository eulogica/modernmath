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
               "the identity relations, E0, then three branches, E-infinity, =+, and isomorphism of "
               "countable graphs; E-l1, E-lp, and E-lq; and E1")


# --- A map of Borel reducibility ---------------------------------------------

# Rows from the top: a relation is drawn above the relations reducible to it.
MAP_ROWS = [40, 95, 150, 205, 260, 315, 370, 425, 480, 535, 590, 650, 740, 800, 855, 905, 955, 1005]


def map_nodes():
    """The relations of the map: id -> (x, row, label, plain name, kind).

    kind is "borel", "nonborel" (shown not Borel in the entry) or "open" (Borelness not
    asserted in the entry). myst/widgets/reducibility-map.mjs repeats these data."""
    N = upright("&#8469;")
    E = lambda s: "E" + sub(s)
    iso = lambda s: upright("&#8773;") + sub(s)
    return {
        "id1": (470, 17, upright("id(1)"), "id(1)", "borel"),
        "id2": (470, 16, upright("id(2)"), "id(2)", "borel"),
        "id3": (470, 15, upright("id(3)"), "id(3)", "borel"),
        "idN": (470, 14, upright("id(") + N + upright(")"), "id(N)", "borel"),
        "id2N": (470, 13, upright("id(2") + sup("&#8469;") + upright(")"), "id(2^N)", "borel"),
        "Ew1": (950, 12, E("&#969;" + sub("1")), "E_omega1", "nonborel"),
        "E0": (470, 12, E("0"), "E0", "borel"),
        "E1": (70, 11, E("1"), "E1", "borel"),
        "iso22": (160, 11, upright("&#8773;") + sub("2") + sup("2"), "iso_2^2", "borel"),
        "iso23": (250, 11, upright("&#8773;") + sub("2") + sup("3"), "iso_2^3", "borel"),
        "eqT": (440, 11, upright("&#8801;") + sub("T"), "equiv_T", "borel"),
        "min": (535, 11, iso(upright("min")), "iso_min", "borel"),
        "E0N": (660, 11, "E" + sub("0") + sup("&#8469;"), "E0^N", "borel"),
        "l1": (800, 11, E("&#8467;" + sup("1")), "E_l1", "borel"),
        "iso2": (205, 10, iso("2"), "iso_2", "borel"),
        "c0": (680, 10, E("c" + sub("0")), "E_c0", "borel"),
        "l2": (800, 10, E("&#8467;" + sup("2")), "E_l2", "borel"),
        "iso3": (205, 9, iso("3"), "iso_3", "borel"),
        "Einf": (330, 8, E("&#8734;"), "E_infinity", "borel"),
        "QI": (200, 6, upright("&#8764;") + sub(upright("QI")), "quasi-isometry", "borel"),
        "VI": (80, 7, upright("&#8776;"), "virtual isomorphism", "borel"),
        "EinfN": (520, 7, "E" + sub("&#8734;") + sup("&#8469;"), "E_infinity^N", "borel"),
        "plus": (450, 6, upright("=") + sup("+"), "=+", "borel"),
        "plus2": (450, 5, upright("=") + sup("2+"), "=2+", "borel"),
        "CMS": (330, 5, iso(upright("CMS")), "iso_CMS", "open"),
        "meas": (820, 5, upright("&#8801;") + sub("m"), "measure equivalence", "borel"),
        "plus3": (450, 4, upright("=") + sup("3+"), "=3+", "borel"),
        "graphs": (500, 3, iso(upright("graphs")) + upright(" &#8764; ") + iso(upright("LO"))
                   + upright(" &#8764; ") + iso(upright("TFA")), "iso_graphs ~ iso_LO ~ iso_TFA",
                   "nonborel"),
        "iso0": (520, 2, upright("&#8773;") + sub("i") + sup("0"), "isometry of zero-dimensional spaces",
                 "nonborel"),
        "Elinf": (120, 1, E("&#8467;" + sup("&#8734;")), "E_l_infinity", "borel"),
        "orb": (640, 1, E(upright("orb")), "E_orb", "nonborel"),
        "Sig": (900, 0, "E" + sub("&#931;" + sup("1") + sub("1")), "E_Sigma11", "nonborel"),
    }


# (source, target, style): "s" a strict reduction, "n" a reduction whose strictness the
# entry does not assert, "p" a strict reduction resting on a preprint. Reductions that are
# composites of published arrows are not listed.
MAP_EDGES = [
    ("id1", "id2", "s"), ("id2", "id3", "s"), ("id3", "idN", "s"), ("idN", "id2N", "s"),
    ("id2N", "E0", "s"), ("idN", "Ew1", "s"), ("Ew1", "Sig", "s"),
    ("E0", "iso22", "s"), ("E0", "iso23", "s"), ("iso22", "iso2", "s"), ("iso23", "iso2", "s"),
    ("iso2", "iso3", "s"), ("iso3", "Einf", "s"), ("E0", "eqT", "s"), ("eqT", "Einf", "n"),
    ("E0", "min", "n"), ("min", "Einf", "n"),
    ("E0", "E1", "s"), ("E1", "VI", "s"), ("Einf", "VI", "s"), ("VI", "Elinf", "s"),
    ("E0", "QI", "n"), ("QI", "Elinf", "n"), ("Einf", "QI", "p"), ("E1", "QI", "p"),
    ("VI", "QI", "p"),
    ("E0", "E0N", "s"), ("E0N", "c0", "s"), ("E0N", "EinfN", "n"), ("Einf", "EinfN", "s"),
    ("EinfN", "plus", "n"), ("plus", "plus2", "s"), ("plus2", "plus3", "s"),
    ("plus3", "graphs", "s"), ("plus", "meas", "n"), ("plus", "CMS", "n"), ("CMS", "graphs", "n"),
    ("E0", "l1", "s"), ("l1", "l2", "s"), ("l2", "orb", "s"), ("l2", "Elinf", "s"), ("c0", "orb", "s"),
    ("graphs", "iso0", "s"), ("iso0", "orb", "n"),
    ("orb", "Sig", "s"), ("Elinf", "Sig", "s"), ("meas", "Sig", "s"),
]

# Bend points of the arrows that would otherwise cross a box: the arrow runs from its
# source through these points to its target. myst/widgets/reducibility-map.mjs repeats
# them (ROUTES).
MAP_ROUTES = {
    ("l2", "Elinf"): [(730, 140)],
    ("E0", "QI"): [(360, 695)],
}


def map_box_width(plain):
    return {
        "id(2^N)": 78, "id(N)": 66, "E_omega1": 62, "quasi-isometry": 64, "virtual isomorphism": 52,
        "E_infinity^N": 66, "iso_CMS": 74, "measure equivalence": 60, "isometry of zero-dimensional spaces": 58,
        "E_l_infinity": 66, "E_Sigma11": 66, "iso_min": 66, "E0^N": 60, "iso_graphs ~ iso_LO ~ iso_TFA": 236,
    }.get(plain, 60)


def reducibility_map():
    """The map of Borel reducibility: the relations and the reductions of its two theorems."""
    nodes = map_nodes()
    H = 32
    pos = {k: (x, MAP_ROWS[r]) for k, (x, r, _, _, _) in nodes.items()}
    width = {k: map_box_width(v[3]) for k, v in nodes.items()}
    body = []

    def clip(a, b):
        (x1, y1), (x2, y2) = pos[a], pos[b]
        dx, dy = x2 - x1, y2 - y1
        L = (dx * dx + dy * dy) ** 0.5
        ux, uy = dx / L, dy / L

        def c(k):
            tx = (width[k] / 2) / abs(ux) if ux else 1e9
            ty = (H / 2) / abs(uy) if uy else 1e9
            return min(tx, ty) + 3
        return x1 + ux * c(a), y1 + uy * c(a), x2 - ux * (c(b) + 1), y2 - uy * (c(b) + 1)

    def cut(k, p, q, extra):
        """The point where the arrow from the centre p of box k towards q leaves it."""
        dx, dy = q[0] - p[0], q[1] - p[1]
        L = (dx * dx + dy * dy) ** 0.5
        ux, uy = dx / L, dy / L
        tx = (width[k] / 2) / abs(ux) if ux else 1e9
        ty = (H / 2) / abs(uy) if uy else 1e9
        c = min(tx, ty) + 3 + extra
        return p[0] + ux * c, p[1] + uy * c

    for a, b, st in MAP_EDGES:
        if (a, b) in MAP_ROUTES:
            via = MAP_ROUTES[(a, b)]
            pts = [cut(a, pos[a], via[0], 0)] + via + [cut(b, pos[b], via[-1], 1)]
            colour, w, dash, mark = {"s": (INK, 1.3, "", "arrow"), "n": (INK, 1.3, ' stroke-dasharray="5 4"', "arrow"),
                                     "p": (ORANGE, 1.6, "", "arrow-pre")}[st]
            coords = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
            body.append(f'<polyline points="{coords}" fill="none" stroke="{colour}" '
                        f'stroke-width="{w}"{dash} marker-end="url(#{mark})"/>')
            continue
        x1, y1, x2, y2 = clip(a, b)
        if st == "s":
            body.append(line(x1, y1, x2, y2, width=1.3, arrow=True))
        elif st == "n":
            body.append(line(x1, y1, x2, y2, width=1.3, dash="5 4", arrow=True))
        else:
            body.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                        f'stroke="{ORANGE}" stroke-width="1.6" marker-end="url(#arrow-pre)"/>')
    fills = {"borel": (BLUE_FILL, BLUE), "nonborel": ("#eceef0", SOFT), "open": ("#ffffff", SOFT)}
    for k, (x, r, label, plain, kind) in nodes.items():
        fill, stroke = fills[kind]
        body.append(rbox(x, MAP_ROWS[r], width[k], H, fill=fill, stroke=stroke, width=1.2))
        body.append(math(x, MAP_ROWS[r] + 6, label, 17))
    # Legend, bottom left.
    lx, ly = 30, 860
    body.append(line(lx, ly, lx + 46, ly, width=1.3, arrow=True))
    body.append(text(lx + 58, ly + 5, "strictly Borel reducible", 13, anchor="start", color=SOFT))
    body.append(line(lx, ly + 26, lx + 46, ly + 26, width=1.3, dash="5 4", arrow=True))
    body.append(text(lx + 58, ly + 31, "Borel reducible, strictness not asserted", 13, anchor="start",
                     color=SOFT))
    body.append(f'<line x1="{lx}" y1="{ly + 52}" x2="{lx + 46}" y2="{ly + 52}" stroke="{ORANGE}" '
                f'stroke-width="1.6" marker-end="url(#arrow-pre)"/>')
    body.append(text(lx + 58, ly + 57, "strictly reducible, by a preprint", 13, anchor="start",
                     color=SOFT))
    for i, (kind, s) in enumerate([("borel", "Borel"), ("nonborel", "not Borel"),
                                   ("open", "Borelness not asserted")]):
        fill, stroke = fills[kind]
        body.append(rbox(lx + 23, ly + 84 + 26 * i, 46, 18, fill=fill, stroke=stroke, width=1.2))
        body.append(text(lx + 58, ly + 89 + 26 * i, s, 13, anchor="start", color=SOFT))
    defs = (f'<marker id="arrow-pre" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
            f'markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" '
            f'fill="{ORANGE}"/></marker>')
    return svg(1000, 1040, "\n".join(body),
               "A map of Borel reducibility: 32 equivalence relations, from id(1) at the bottom to "
               "the complete analytic equivalence relation at the top, with an arrow from a relation "
               "to each relation above it to which it is Borel reducible, solid when the reduction "
               "is strict, dashed when strictness is not asserted, and orange when it rests on a "
               "preprint", defs)


FIGURES = {
    "benchmarks": benchmarks,
    "reducibility-map": reducibility_map,
}

if __name__ == "__main__":
    for name, draw in FIGURES.items():
        (HERE / f"{name}.svg").write_text(draw(), encoding="utf-8", newline="\n")
    print(f"Wrote {len(FIGURES)} figures in {HERE}")
