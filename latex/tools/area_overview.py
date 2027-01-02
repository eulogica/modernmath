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

So the drawing loses links on purpose, and with them paths and cycles: from A -> B and C -> A
with 30 uses each and B -> C with one, it leaves out B -> C and shows no cycle. The page says
so, and the table under the drawing (dependency_table) has every pair of uses_across. The
choice of the arrows (arrows) decides what is drawn and what the last column of the table says,
never which rows the table has.
"""
import collections
import html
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


def dependency_table(uses, drawn, base=".."):
    """Every pair of uses (uses_across) as a table, in the order of the areas: the area that is
    used, the area that uses it, how often, and whether the pair is one of `drawn` (arrows).
    The areas link to their graphs, as the boxes do. The table scrolls in a box of its own."""
    def link(part):
        return f'<a href="{html.escape(depgraph.area_url(part, base))}">{html.escape(layout.PART_TITLE[part])}</a>'
    rows = (f'<tr><th scope="row">{link(used)}</th><td>{link(user)}</td><td>{n:,}</td>'
            f'<td>{"Yes" if (used, user) in drawn else "No"}</td></tr>' for (used, user), n in sorted(uses.items()))
    return ('<div class="area-links" role="region" aria-labelledby="area-links-caption" tabindex="0"><table>'
            '<caption id="area-links-caption">How many times the statements of one area use those of another'
            '</caption><thead><tr><th scope="col">Area that is used</th><th scope="col">Area that uses it</th>'
            '<th scope="col">Uses</th><th scope="col">Arrow shown</th></tr></thead>'
            f'<tbody>{"".join(rows)}</tbody></table></div>')


def page(src, svg):
    """The text of /latex/graph.html around the drawing `svg`, with the table of all the links.
    The links to the table, past it and back to the drawing move the focus of the keyboard: their
    targets can hold it (tabindex)."""
    uses = uses_across(src)
    drawn = arrows(uses)
    shows = f"The graph shows every link between the areas ({count(len(uses), 'link')})." if len(drawn) == len(uses) else (
        f"The graph shows {len(drawn):,} of the {count(len(uses), 'link')} between the areas. It can hide paths and "
        "cycles, and two areas with no arrow between them can still use each other.")
    return (
        '<h1>Dependency graph of the areas</h1>'
        '<p>Each box is an area of ModernMath, with the number of its statements. An arrow from one '
        'area to another means that statements of the second use statements of the first, in the '
        'statement or in its proof: the thicker the arrow, the more often. Click a box to open the '
        'dependency graph of the area, with each of its statements; hold the pointer over an arrow '
        'to see how often the one area uses the other.</p>'
        '<p>All the statements are in the '
        f'<a href="{layout.SITE}/depgraph/">dependency graphs by area</a> and in the '
        f'<a href="{layout.SITE}/proof-tree/">interactive proof tree</a> of the whole encyclopaedia, '
        f'whose data can be <a href="{layout.SITE}/proof-tree/graph.json">downloaded as JSON</a>. '
        'The tag page of a statement shows its own proof tree: all that it rests on, with the results '
        'of other works that are cited there with a precise locator.</p>'
        f'<p class="area-notice"><strong>{shows}</strong> <a href="#area-dependencies">The table below the '
        f'graph</a> has every link. An arrow is drawn from {LEAST} uses upwards, and for each area at least for '
        'its strongest link, in either direction (of equally strong ones, the first in the order of the areas). '
        'Areas that hold no statement yet are left out.</p>'
        '<div class="graph-wrap areas" id="area-graph" role="region" aria-label="Graph of the areas" '
        f'tabindex="0">{svg}</div>'
        '<h2 id="area-dependencies" tabindex="-1">All the links between the areas</h2>'
        '<p>A statement that uses another in its text and in its proof counts once. Two areas can use each '
        'other, directly or through further areas, without any circular proof: the links are between '
        'different statements. <a href="#after-area-links">Skip the table</a></p>'
        + dependency_table(uses, drawn) +
        '<p id="after-area-links" tabindex="-1"><a href="#area-graph">Back to the graph</a></p>')


def interactive(src):
    """The text of /latex/dep_graph_document.html: where to find the interactive graphs. The page that
    plastexdepgraph writes there held every statement and drew the graph of them all in the browser:
    at 12,795 statements and 26,436 arrows it was 20 MB and stopped the browser for minutes."""
    size = statements_of(src)
    areas = "".join(f'<li><a href="{html.escape(depgraph.area_url(part, ".."))}">{html.escape(title)}</a> '
                    f'({count(size[part], "statement")})</li>'
                    for part, title, _ in layout.PARTS if size[part])
    return (
        '<h1>Interactive dependency graphs</h1>'
        f'<p>ModernMath has {count(sum(size.values()), "statement")}, too many to read in one drawing. These '
        'pages show the graph of what each statement rests on, and let you move through it:</p>'
        '<ul>'
        '<li><a href="../proof-tree/">The interactive proof tree</a> has every statement of the encyclopaedia, '
        'with its text. Select a statement and choose “Show what it rests on” to see only its proof tree.</li>'
        '<li><a href="../depgraph/">The dependency graphs by area</a> show the pages of an area, the statements '
        'of a page, or what lies around one statement. The areas are listed below.</li>'
        '<li><a href="../atlas/">The atlas</a> draws the statements of every area on one map.</li>'
        '<li><a href="graph.html">The dependency graph of the areas</a> shows how the areas use each other.</li>'
        '</ul>'
        f'<h2 id="graphs-of-the-areas">The graphs of the areas</h2><ul>{areas}</ul>')


def easy_to_point_at(svg):
    """The drawing with an unseen line, ten points wide, under each arrow: the arrows are too
    thin to hold the pointer over, which shows how often the one area uses the other."""
    return re.sub(r'<path fill="none" stroke="[^"]*"[^>]*? (d="[^"]*")/>',
                  r'<path fill="none" stroke="transparent" stroke-width="10" \1/>\g<0>', svg)
