"""The dependency graph of the areas, which postprocess.py draws on /latex/graph.html.

Each area that holds statements is a box, which opens the graph of the area at
/depgraph/<area>/ (depgraph.py). An arrow leads from an area to one whose statements use its
statements, as declared with \\uses in the statements and in their proofs, and is the thicker
the more often they do.

Not every arrow is drawn, or nothing could be read: only those of at least LEAST uses, and
for each area its strongest link, so that every area with a link has an arrow. Raise LEAST
when the drawing gets crowded. The time that Graphviz takes depends on the number of areas,
not on that of the statements: the graph of all the statements, which stood on this page
before, took it six minutes at 7,777 statements and was too wide to read.
"""
import collections
import re
import textwrap

import depgraph
import layout

LEAST = 25  # uses of one area by another from which their arrow is always drawn


def statements_of(src):
    """How many statements each area holds: a Counter by the folder of the area. The areas
    are those of the statements of src (site_map.read), as in the graphs by area."""
    return collections.Counter(layout.part_of(s["file"]) for s in src["statements"])


def uses_across(src):
    """How often the statements of an area use those of another: a Counter by (the area that
    is used, the area that uses it). A statement that uses another in its text and in its
    proof counts once."""
    area = {s["label"]: layout.part_of(s["file"]) for s in src["statements"]}
    uses = collections.Counter()
    for label, d in src["deps"].items():
        for used in {*d["statement"], *d["proof"]}:
            if label in area and used in area and area[used] != area[label]:
                uses[area[used], area[label]] += 1
    return uses


def arrows(uses, least=LEAST):
    """The pairs of uses (uses_across) that are drawn: those of at least `least` uses, and the
    strongest of each area; of two equally strong, the first in the order of the areas."""
    drawn = {pair for pair, n in uses.items() if n >= least}
    for area in {a for pair in uses for a in pair}:
        drawn.add(min((pair for pair in uses if area in pair), key=lambda pair: (-uses[pair], pair)))
    return drawn


def count(n, what):
    return f"{n:,} {what}" + ("" if n == 1 else "s")


def dot(src, base=".."):
    """The graph of the areas for Graphviz; `base` leads from its page to the root of the site."""
    size, uses = statements_of(src), uses_across(src)
    lines = ['digraph "The areas of ModernMath" {',
             'graph [bgcolor=transparent, rankdir=LR, nodesep=0.12, ranksep=0.4];',
             'node [fontname="Helvetica", fontsize=11, margin="0.08,0.04", shape=box, '
             'style="filled,rounded", fillcolor="#e4ebf4", color="#2e4a6b"];',
             'edge [color="#6b7785", arrowsize=0.6];']
    for part, title, _ in layout.PARTS:
        if size[part]:
            text = "\\n".join([*textwrap.wrap(title, 16), f"{size[part]:,}"])
            lines.append(f'"{part}" [label="{text}", URL="{depgraph.area_url(part, base)}", target="_top", '
                         f'tooltip="{title}: {count(size[part], "statement")}. Open the graph of this area"];')
    for used, user in sorted(arrows(uses)):
        n = uses[used, user]
        lines.append(f'"{used}" -> "{user}" [penwidth={min(5, max(0.7, n ** 0.5 / 5)):.1f}, '
                     f'tooltip="{layout.PART_TITLE[user]} uses {layout.PART_TITLE[used]}: {count(n, "time")}"];')
    return "\n".join([*lines, "}"])


def easy_to_point_at(svg):
    """The drawing with an unseen line, ten points wide, under each arrow: the arrows are too
    thin to hold the pointer over, which shows how often the one area uses the other."""
    return re.sub(r'<path fill="none" stroke="[^"]*"[^>]*? (d="[^"]*")/>',
                  r'<path fill="none" stroke="transparent" stroke-width="10" \1/>\g<0>', svg)
