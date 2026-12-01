#!/usr/bin/env python3
"""Write the pages of the tree of ModernMath into the built site, under /msc/.

The root of the tree is the home page of ModernMath; its children are the 63 areas
of MSC2020, listed there (myst/tools/site_map.py and latex/tools/postprocess.py call
areas_markdown() and areas_html()). This script writes, into SITE/msc/:

  * one page for every class of MSC2020, at /msc/<code>/ (46-XX, 46Bxx, 46B20, and
    the hyphen classes such as 46-01, which cross-references can point to): its
    place in the tree, all its children, its note, the cross-references from it and
    to it, and a drawing of its neighbourhood in the cross-reference graph;
  * /msc/, the interactive tree and cross-reference graph (msc/tools/viewer.html);
  * /msc/data/: msc.sqlite, msc-tree.json and msc-crossref.json (msc.py build), and
    the compact msc.json that the interactive page reads.

Titles keep their TeX, typeset by MathJax as on the LaTeX site; tab titles and
tooltips carry Unicode (site_map.untex).

Usage: python3 msc/tools/pages.py SITE    (the folder the workflow publishes)
"""

import html
import json
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "latex" / "tools"))
import msc  # noqa: E402
import site_map  # noqa: E402

SITE_URL = "https://modernmath.com"
BASE = "/msc/"
TYPE_CLASS = {"see also": "t-also", "see mainly": "t-mainly", "for ... see": "t-for"}
TYPE_LABEL = {"see also": "see also", "see mainly": "see mainly", "for ... see": "for … see"}
KIND = {0: "Root", 1: "Area", 2: "Sub-area", 3: "Subject"}
CHILDREN = {0: "Areas", 1: "Sub-areas", 2: "Subjects", 3: "Entries of ModernMath"}
MATHJAX = ('<script>MathJax={tex:{inlineMath:[["\\\\(","\\\\)"]]},svg:{fontCache:"global"}};</script>\n'
           '<script src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-svg.js" async></script>')


def esc(s):
    return html.escape(str(s), quote=True)


def plain(s):
    """Unicode text for tab titles, tooltips and the home page."""
    s = s.replace("\\{", "{").replace("\\}", "}").replace("\\dots", "…")
    return site_map.untex(s).replace("\\", "")


def tex(s):
    """Text of MSC2020 for a page: escaped, with its braces shown as MSC prints them."""
    return esc(s.replace("\\{", "{").replace("\\}", "}"))


def url(code):
    return f"{BASE}{code}/"


class Tree:
    def __init__(self):
        classes = msc.read()
        nodes, forms, tree, crossref, missing = msc.database(classes)
        self.classes = classes
        self.node = {n["id"]: n for n in nodes + forms}
        self.forms = {f["id"] for f in forms}
        self.children = {}
        for e in tree:
            self.children.setdefault(e["parent"], []).append(e["child"])
        self.out, self.inc = {}, {}
        for e in crossref:
            self.out.setdefault(e["source"], []).append(e)
            self.inc.setdefault(e["target"], []).append(e)
        self.nodes, self.forms_list, self.tree, self.crossref = nodes, forms, tree, crossref

    def path(self, code):
        out = []
        while code:
            out.append(code)
            code = self.node[code]["parent"] if code in self.node else None
        return out[::-1]

    def subjects_under(self, code):
        n = self.node[code]
        if n["rank"] == 3:
            return 1
        return sum(self.subjects_under(c) for c in self.children.get(code, []))

    def title(self, code):
        return "ModernMath" if code == msc.ROOT else self.node[code]["title"]


# ----------------------------------------------------------------------- page parts


def link(t, code, extra=""):
    if code == msc.ROOT:
        return f'<a href="/"><span class="code">ModernMath</span></a>'
    return (f'<a href="{url(code)}"><span class="code">{esc(code)}</span>'
            f'<span class="ttl">{tex(t.title(code))}</span>{extra}</a>')


def note_html(t, code):
    rec = t.classes.get(code)
    if not rec:
        return ""
    notes = msc.notes(code, rec)
    if not notes:
        return ""
    rest = rec["description"][len(rec["text"]):].strip() if rec["description"].startswith(rec["text"]) else ""
    body = tex(rest)
    body = msc.CODE.sub(lambda m: f'<a href="{url(m.group())}">{m.group()}</a>'
                        if m.group() in t.node else m.group(), body)
    return f'<p class="note"><span class="lbl">Note in MSC2020:</span> {body}</p>'


def why(e):
    s = f'<span class="why"><span class="{TYPE_CLASS[e["type"]]}">{TYPE_LABEL[e["type"]]}</span>'
    if e.get("scope"):
        s += f" for {tex(e['scope'])}"
    if e.get("qualifier") and e["qualifier"] not in ("also",):
        s += f" ({esc(e['qualifier'])})"
    return s + "</span>"


def neighbourhood(t, code):
    """An SVG: the path from the root, the class, its children, and the cross-references."""
    W, BW, BH, GAP = 660, 150, 28, 8
    path = t.path(code)
    kids = t.children.get(code, [])
    ins = sorted({e["source"] for e in t.inc.get(code, [])})
    outs = sorted({e["target"] for e in t.out.get(code, [])})
    kind_in = {e["source"]: e["type"] for e in t.inc.get(code, [])}
    kind_out = {e["target"]: e["type"] for e in t.out.get(code, [])}
    MAX = 9
    cx = W / 2 - BW / 2
    y = 10
    parts = []
    centre = {}
    for i, c in enumerate(path):
        y_c = y + i * (BH + 18)
        centre[c] = y_c
    node_y = centre[code]
    bottom = node_y + BH
    if kids or t.node[code]["rank"] == 3:
        bottom = node_y + BH + 18 + BH
    side_n = max(min(len(ins), MAX) + (len(ins) > MAX), min(len(outs), MAX) + (len(outs) > MAX))
    side_h = side_n * (BH + GAP) - GAP if side_n else 0
    top_side = max(10, node_y + BH / 2 - side_h / 2)
    H = int(max(bottom, top_side + side_h) + 12)

    def box(x, yy, c, cls, label=None):
        title = plain(t.title(c)) if c != msc.ROOT else "ModernMath, the root of the tree"
        href = "/" if c == msc.ROOT else url(c)
        text = label or ("ModernMath" if c == msc.ROOT else c)
        return (f'<a href="{href}"><title>{esc(text + " " + title if c != msc.ROOT else title)}</title>'
                f'<rect class="{cls}" x="{x:.0f}" y="{yy:.0f}" width="{BW}" height="{BH}" rx="6"/>'
                f'<text x="{x + BW / 2:.0f}" y="{yy + BH / 2 + 5:.0f}" text-anchor="middle">{esc(text)}</text></a>')

    for a, b in zip(path, path[1:]):
        parts.append(f'<line class="tree" x1="{W / 2}" y1="{centre[a] + BH}" x2="{W / 2}" y2="{centre[b]}"/>')
    for c in path:
        parts.append(box(cx, centre[c], c, "sel" if c == code else "anc"))
    if kids or t.node[code]["rank"] == 3:
        ky = node_y + BH + 18
        parts.append(f'<line class="tree" x1="{W / 2}" y1="{node_y + BH}" x2="{W / 2}" y2="{ky}"/>')
        n = len(kids)
        label = (f"{n} {CHILDREN[t.node[code]['rank']].lower()}" if n else "entries: none yet")
        if n == 1:
            label = label.rstrip("s")
        parts.append(f'<rect class="kid" x="{cx:.0f}" y="{ky:.0f}" width="{BW}" height="{BH}" rx="6"/>'
                     f'<text x="{W / 2:.0f}" y="{ky + BH / 2 + 5:.0f}" text-anchor="middle">{esc(label)}</text>')
    for side, items, kinds in (("in", ins, kind_in), ("out", outs, kind_out)):
        x = 8 if side == "in" else W - BW - 8
        for i, c in enumerate(items[:MAX]):
            yy = top_side + i * (BH + GAP)
            cls = TYPE_CLASS[kinds[c]]
            if side == "in":
                x1, x2 = x + BW, cx - 3
            else:
                x1, x2 = cx + BW, x - 3
            y1, y2 = (yy + BH / 2, node_y + BH / 2) if side == "in" else (node_y + BH / 2, yy + BH / 2)
            mx = (x1 + x2) / 2
            parts.append(f'<path class="x {cls}" d="M{x1:.0f},{y1:.0f} C{mx:.0f},{y1:.0f} {mx:.0f},{y2:.0f} {x2:.0f},{y2:.0f}" '
                         f'marker-end="url(#m-{cls})"/>')
            parts.append(box(x, yy, c, "nb"))
        if len(items) > MAX:
            yy = top_side + MAX * (BH + GAP)
            parts.append(f'<text class="more" x="{x + BW / 2:.0f}" y="{yy + BH / 2 + 5:.0f}" text-anchor="middle">'
                         f'and {len(items) - MAX} more</text>')
    markers = "".join(f'<marker id="m-{c}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
                      f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="{c}"/></marker>'
                      for c in TYPE_CLASS.values())
    heads = ""
    if ins:
        heads += f'<text class="head" x="{8 + BW / 2:.0f}" y="{max(top_side - 6, 8):.0f}" text-anchor="middle">points here</text>'
    if outs:
        heads += f'<text class="head" x="{W - 8 - BW / 2:.0f}" y="{max(top_side - 6, 8):.0f}" text-anchor="middle">it points to</text>'
    aria = (f"{code} in the tree, below {', '.join(path[:-1])}, with {len(kids)} children; "
            f"{len(ins)} classes point to it and it points to {len(outs)}")
    return (f'<svg viewBox="0 0 {W} {H + 10}" role="img" aria-label="{esc(aria)}"><defs>{markers}</defs>'
            f'{heads}{"".join(parts)}</svg>')


def page(t, code):
    n = t.node[code]
    form = code in t.forms
    rank = n["rank"]
    path = t.path(code)
    crumbs = "".join(f'<a href="/">ModernMath</a>' if c == msc.ROOT else
                     f'<a href="{url(c)}">{esc(c)}</a>' for c in path[:-1])
    kids = t.children.get(code, [])
    if form:
        kind = (f'Hyphen class of area <a href="{url(n["parent"])}">{esc(n["parent"])}</a>: it says what kind of '
                f'work something is, so it is not a node of the tree.')
    else:
        parent = n["parent"]
        kind = f"{KIND[rank]}, rank {rank}, "
        kind += ("child of the root, the home page of ModernMath" if parent == msc.ROOT else
                 f'in {KIND[rank - 1].lower()} <a href="{url(parent)}">{esc(parent)}</a>')
        if rank < 2:
            kind += f"; {len(kids)} {CHILDREN[rank].lower()}, {t.subjects_under(code)} subjects in all"
        elif rank == 2:
            kind += f"; {len(kids)} subjects"
    blocks = []
    if not form:
        if rank < 3:
            items = "".join("<li>" + link(t, c, f'<span class="n">{t.subjects_under(c)}</span>' if rank == 1 else "")
                            + "</li>" for c in kids)
            head = f"{CHILDREN[rank]} ({len(kids)})"
            if rank == 1:
                head += ' <span class="sub">with the number of subjects in each</span>'
            blocks.append(f'<section class="kids"><h2>{head}</h2><ol class="list">{items}</ol></section>')
        else:
            blocks.append('<section class="kids"><h2>Entries of ModernMath (0)</h2>'
                          '<p class="none">No entry of ModernMath is classified under this subject yet. '
                          'Entries are the nodes of rank 4: each will be placed under the subject of its '
                          'primary MSC2020 code.</p></section>')
    out = t.out.get(code, [])
    inc = t.inc.get(code, [])
    xr = '<section class="xref"><h2>Cross-references</h2>'
    xr += f'<figure class="hood">{neighbourhood(t, code)}<figcaption>Its place in the tree and in the cross-reference graph. ' \
          f'<a href="{BASE}#class={esc(code)}">Open it in the interactive graph</a>.</figcaption></figure>'
    out_items = "".join("<li>" + link(t, e["target"], why(e)) + "</li>" for e in out)
    inc_items = "".join("<li>" + link(t, e["source"], why(e)) + "</li>" for e in inc)
    xr += f'<h3>It points to ({len(out)})</h3>'
    xr += (f'<ul class="list">{out_items}</ul>' if out
           else '<p class="none">MSC2020 gives no cross-reference from this class.</p>')
    xr += f'<h3>Classes that point to it ({len(inc)})</h3>'
    xr += (f'<ul class="list">{inc_items}</ul>' if inc
           else '<p class="none">No class of MSC2020 points to this one.</p>')
    xr += "</section>"
    blocks.append(xr)
    title_plain = plain(t.title(code))
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(code)} {esc(title_plain)} · ModernMath</title>
<meta name="description" content="{esc(f'{code} {title_plain}: its place in the tree of ModernMath (MSC2020), its children and its cross-references.')}">
<link rel="icon" href="/favicon.ico">
<link rel="stylesheet" href="{BASE}msc.css">
{MATHJAX}
</head><body>
<header class="top"><a class="home" href="/">ModernMath</a><nav aria-label="ModernMath"><a href="{BASE}">Tree and cross-reference graph</a><a href="/latex/">LaTeX version</a><a href="/proof-tree/">Proof tree</a></nav></header>
<main>
<nav class="crumbs" aria-label="Path from the root">{crumbs}<span>{esc(code)}</span></nav>
<h1><span class="code">{esc(code)}</span> {tex(t.title(code))}</h1>
<p class="kind">{kind}</p>
{note_html(t, code)}
<div class="cols">{"".join(blocks)}</div>
</main>
<footer>{LICENCE_HTML}</footer>
</body></html>
'''


LICENCE_HTML = ('Ranks 1–3 of the tree of ModernMath are the classes of MSC2020, the Mathematics Subject '
                'Classification, © 2020 Mathematical Reviews and zbMATH, '
                '<a href="https://creativecommons.org/licenses/by-nc-sa/4.0/">CC BY-NC-SA 4.0</a>, from the official '
                'file at <a href="https://msc2020.org/">msc2020.org</a>; the data of these pages are under the same '
                'licence (<a href="/msc/data/msc.sqlite">SQLite</a>, '
                '<a href="/msc/data/msc-tree.json">tree</a>, <a href="/msc/data/msc-crossref.json">cross-reference '
                'graph</a>).')


def compact(t):
    """The data of the interactive page."""
    notes = {}
    for code, rec in t.classes.items():
        if rec["description"].startswith(rec["text"]):
            rest = rec["description"][len(rec["text"]):].strip()
            if rest:
                notes[code] = rest
    types = list(msc.TYPES)
    return {"nodes": [[n["id"], n["title"]] for n in t.nodes[1:]],
            "forms": [[f["id"], f["title"]] for f in t.forms_list],
            "notes": notes, "types": types,
            "edges": [[e["source"], e["target"], types.index(e["type"]), e.get("scope") or "", e.get("qualifier") or ""]
                      for e in t.crossref]}


# --------------------------------------------------------------------- the home page


def areas(t=None):
    t = t or Tree()
    return [(c, plain(t.title(c)), t.subjects_under(c)) for c in t.children[msc.ROOT]]


def areas_markdown():
    """The children of the root, for the MyST home page."""
    rows = [f"- [{c[:2]} {title}]({SITE_URL}{url(c)})" for c, title, _ in areas()]
    return "\n".join(rows)


def areas_html():
    """The children of the root, for the home page of the LaTeX site."""
    rows = "".join(f'<li><a href="{url(c)}"><span class="code">{esc(c[:2])}</span> {esc(title)}</a></li>'
                   for c, title, _ in areas())
    return f'<ul class="msc-areas">{rows}</ul>'


# ---------------------------------------------------------------------------- writing


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 2
    site = Path(argv[1])
    out = site / "msc"
    if out.exists():
        shutil.rmtree(out)
    (out / "data").mkdir(parents=True)
    t = Tree()
    msc.write(out / "data", t.nodes, t.forms_list, t.tree, t.crossref)
    (out / "data" / "msc.json").write_text(json.dumps(compact(t), ensure_ascii=False, separators=(",", ":")))
    shutil.copy(HERE / "msc.css", out / "msc.css")
    viewer = (HERE / "viewer.html").read_text().replace("<!-- licence -->", LICENCE_HTML)
    (out / "index.html").write_text(viewer)
    count = 0
    for code in t.node:
        if code == msc.ROOT:  # the root's page is the home page of ModernMath
            continue
        (out / code).mkdir()
        (out / code / "index.html").write_text(page(t, code))
        count += 1
    print(f"Wrote the pages of the tree of ModernMath: {count} classes of MSC2020 at /msc/<code>/, "
          f"the interactive tree and cross-reference graph at /msc/, and the data at /msc/data/")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
