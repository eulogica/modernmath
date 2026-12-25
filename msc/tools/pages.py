#!/usr/bin/env python3
"""Write the pages of the tree of ModernMath into the built site, under /msc/.

The root of the tree is the home page of ModernMath; its children are the 63 areas
of MSC2020, listed there (myst/tools/site_map.py and latex/tools/postprocess.py call
areas_markdown() and areas_html()). The nodes of rank 4 are the pages of ModernMath
("entries" in the code): the same two scripts write under the title of each a dropdown
with its label ("Page 18A05.1"), its MSC2020 codes, its dependency graph and the links to its place in the
dependency graph of its area and in the atlas (entry_info_markdown() and
entry_info_html()), and the LaTeX site its breadcrumb above the title (crumbs_html()).
The introduction of an area that holds pages has the same dropdown, for the area
(area_info_markdown() and area_info_html()). menu() gives both versions their menu. This
script writes, into SITE/msc/:

  * one page for every class of MSC2020, at /msc/<code>/ (46-XX, 46Bxx, 46B20, and
    the hyphen classes such as 46-01, which cross-references can point to): its
    place in the tree, all its children (for a subject, the pages of ModernMath
    placed under it, msc/entries.tsv), its note, the cross-references from it and
    to it, and a drawing of its neighbourhood in the cross-reference graph; for the
    classes of msc/guides.yaml, all this follows a reading guide, what the subject is
    and the pages to start with; and for the classes of msc/mathlib.yaml, and those
    above them, the folders and files of Mathlib on the class (msc/tools/mathlib.py);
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
import depgraph  # noqa: E402  (latex/tools/depgraph.py: the addresses of the graphs)
import layout  # noqa: E402  (latex/tools/layout.py: the areas and their strands)
import mathlib  # noqa: E402
import msc  # noqa: E402
import page_tags  # noqa: E402  (latex/tools/page_tags.py: the tags of the pages)
import site_map  # noqa: E402

GUIDES = HERE.parent / "guides.yaml"
SITE_URL = "https://modernmath.com"
BASE = "/msc/"
TYPE_CLASS = {"see also": "t-also", "see mainly": "t-mainly", "for ... see": "t-for"}
TYPE_LABEL = {"see also": "see also", "see mainly": "see mainly", "for ... see": "for … see"}
KIND = {0: "Root", 1: "Area", 2: "Sub-area", 3: "Subject", 4: "Page"}
CHILDREN = {0: "Areas", 1: "Sub-areas", 2: "Subjects", 3: "Pages of ModernMath"}
# Classes that ModernMath's other domains forward to: pages that readers arrive at from
# outside, so they are in the sitemap even while they hold no entry.
SUBJECT_HUBS = {
    "03B38", "03B70", "03Cxx", "03Dxx", "03E15", "03Exx", "03Fxx", "03G30", "03Gxx",
    "05-XX", "05D10", "05Exx", "06Axx", "08-XX", "08Axx", "13-XX", "14-XX", "18Gxx",
    "20Cxx", "20F65", "22Axx", "26-XX", "28-XX", "37Axx", "46Lxx", "47-XX", "51F30",
    "51M10", "53C20", "55-XX", "58B34", "68Q15", "68Q19", "68T05", "90C25", "92C20",
}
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


def breadcrumb_json(t, code, current_path):
    """Describe the same classification path that readers can follow on the page."""
    path = t.path(code)
    items = []
    for position, item in enumerate(path, 1):
        if item == code:
            destination = current_path
        elif item == msc.ROOT:
            destination = "/"
        else:
            destination = url(item)
        name = plain(t.title(item))
        if item != msc.ROOT and item not in t.entries:
            name = f"{item} {name}"
        items.append({"@type": "ListItem", "position": position,
                      "name": name, "item": SITE_URL + destination})
    data = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}
    markup = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
    return f'<script type="application/ld+json">{markup}</script>'


class Tree:
    def __init__(self):
        classes = msc.read()
        entries = msc.read_entries(classes)
        nodes, forms, tree, crossref, missing = msc.database(classes, entries)
        self.classes = classes
        self.entries = {e["stem"]: e for e in entries}
        self._entries_under = {}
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
        self.tags = {stem: tag for stem, (_, tag) in page_tags.by_stem().items()}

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

    def entries_under(self, code):
        if code not in self._entries_under:
            if code in self.entries:
                self._entries_under[code] = 1
            else:
                self._entries_under[code] = sum(self.entries_under(c) for c in self.children.get(code, []))
        return self._entries_under[code]

    def secondary_of(self, code):
        """The entries that have this subject as a secondary code."""
        return [e["source"] for e in self.inc.get(code, []) if e["type"] == msc.SECONDARY]

    def is_hub(self, code):
        """Whether the page of a class is in the sitemap (sitemap.py): an area, a class of
        SUBJECT_HUBS, or a class that holds entries or is a secondary code of one. The
        others, most of MSC2020, only repeat its title and its place in the tree; search
        engines may still show them, since readers arrive at ModernMath from them."""
        return bool(self.node[code]["rank"] == 1 or code in SUBJECT_HUBS
                    or self.entries_under(code) or self.secondary_of(code))

    def msc_out(self, code):
        return [e for e in self.out.get(code, []) if e["type"] != msc.SECONDARY]

    def msc_in(self, code):
        return [e for e in self.inc.get(code, []) if e["type"] != msc.SECONDARY]

    def title(self, code):
        return "ModernMath" if code == msc.ROOT else self.node[code]["title"]


# ----------------------------------------------------------------------- page parts


def link(t, code, extra=""):
    if code == msc.ROOT:
        return f'<a href="/"><span class="code">ModernMath</span></a>'
    return (f'<a href="{url(code)}"><span class="code">{esc(code)}</span>'
            f'<span class="ttl">{tex(t.title(code))}</span>{extra}</a>')


def entry_link(t, stem):
    e = t.entries[stem]
    return (f'<a href="{esc(e["url"])}"><span class="code ent">{esc(e["label"])}</span>'
            f'<span class="ttl">{esc(e["title"])}<span class="why">{esc(e["part"])}</span></span></a>')


def plural(n, one, many):
    return f"{n} {one if n == 1 else many}"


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
    ins = sorted({e["source"] for e in t.msc_in(code)})
    outs = sorted({e["target"] for e in t.msc_out(code)})
    kind_in = {e["source"]: e["type"] for e in t.msc_in(code)}
    kind_out = {e["target"]: e["type"] for e in t.msc_out(code)}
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
        rank = t.node[code]["rank"]
        if rank == 3:
            label = plural(n, "page", "pages") if n else "no pages"
        else:
            label = plural(n, CHILDREN[rank].lower()[:-1], CHILDREN[rank].lower())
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


GUIDE_LINK = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")


def guides(t):
    """The reading guides of msc/guides.yaml, by class, checked against the tree."""
    import yaml
    found = yaml.safe_load(GUIDES.read_text(encoding="utf-8"))
    for code, guide in found.items():
        if code not in t.node:
            raise ValueError(f"{GUIDES.name}: {code} is not a class of MSC2020")
        linked = [stem for text in guide["about"] for _, stem in GUIDE_LINK.findall(text)]
        linked += [e["entry"] for group in guide["start"] for e in group["entries"]]
        unknown = [stem for stem in linked if stem not in t.entries]
        if unknown:
            raise ValueError(f"{GUIDES.name}: {code} links to unknown pages: {', '.join(unknown)}")
        if len(guide["description"]) > 160:
            raise ValueError(f"{GUIDES.name}: the description of {code} is longer than 160 characters")
    return found


def guide_html(t, code, guide):
    """What a subject is and the pages to start with, above its place in the tree."""
    def linked(text):
        return GUIDE_LINK.sub(lambda m: f'<a href="{esc(t.entries[m.group(2)]["url"])}">{m.group(1)}</a>', tex(text))
    about = "".join(f"<p>{linked(text)}</p>" for text in guide["about"])
    groups = "".join(
        f'<div><h3>{tex(group["heading"])}</h3><ol>' + "".join(
            f'<li><a href="{esc(t.entries[e["entry"]]["url"])}">{tex(e["text"])}</a>'
            f'<span>{tex(e["about"])}</span></li>' for e in group["entries"]) + "</ol></div>"
        for group in guide["start"])
    return (f'<section class="guide">{about}<h2>Start here</h2><div class="start">{groups}</div></section>'
            f'<h2 class="place">{esc(code)} in the tree of ModernMath</h2>')


def mathlib_html(t, code, lib):
    """The folders and files of Mathlib on a class, and on the classes under it."""
    own = lib.get(code, [])
    below = [c for c in lib if c != code and code in t.path(c)]
    if not own and not below:
        return ""
    def paths(ps):
        return ", ".join(f'<a href="{esc(mathlib.source_url(p))}"><code>{esc(p)}</code></a>' for p in ps)
    partial = " " + esc(mathlib.PARTIAL) if f"{code[:2]}-XX" in mathlib.PAGES_ONLY else ""
    out = ('<section class="kids mathlib"><details><summary>Formalisation in Mathlib</summary><p class="sub">Folders and files of '
           'Mathlib mainly about this class, at the commit pinned by ModernMath, each under the most '
           'specific class it fits (msc/mathlib.yaml). ' + esc(mathlib.SCOPE) + partial + '</p>')
    out += (f'<ul class="list">' + "".join(f"<li>{paths([p])}</li>" for p in own) + "</ul>" if own
            else '<p class="none">No folder or file of Mathlib is listed under this class itself.</p>')
    if below:
        out += (f'<h3>Under the classes below it ({len(below)})</h3><ul class="list">'
                + "".join("<li>" + link(t, c) + f'<span class="n">{paths(lib[c])}</span></li>' for c in below)
                + "</ul>")
    return out + "</details></section>"


def page(t, code, guide=None, lib=None):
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
        m = t.entries_under(code)
        if rank < 2:
            kind += f"; {len(kids)} {CHILDREN[rank].lower()}, {t.subjects_under(code)} subjects in all"
        elif rank == 2:
            kind += f"; {len(kids)} subjects"
        kind += "; " + (plural(m, "page", "pages") + " of ModernMath" if m else "no page of ModernMath yet")
        if m:
            kind += f' (<a href="/atlas/#msc={esc(code)}">show {"it" if m == 1 else "them"} in the atlas</a>)'
        elif rank == 3 and t.secondary_of(code):
            kind += f'; <a href="/atlas/#msc={esc(code)}">the pages with it as a secondary code, in the atlas</a>'
    blocks = []
    if not form:
        if rank < 3:
            def counts(c):
                m = t.entries_under(c)
                text = f"{t.subjects_under(c)} subj." if rank == 1 else ""
                if m:
                    text += (", " if text else "") + plural(m, "page", "pages")
                return f'<span class="n{" has" if m else ""}">{text}</span>' if text else ""
            items = "".join(f'<li{" class=has" if t.entries_under(c) else ""}>' + link(t, c, counts(c)) + "</li>"
                            for c in kids)
            head = f"{CHILDREN[rank]} ({len(kids)})"
            head += (' <span class="sub">with the number of subjects and of pages of ModernMath in each</span>'
                     if rank == 1 else ' <span class="sub">with the number of pages of ModernMath in each</span>')
            blocks.append(f'<section class="kids"><h2>{head}</h2><ol class="list">{items}</ol></section>')
        else:
            if kids:
                items = "".join("<li>" + entry_link(t, c) + "</li>" for c in kids)
                body = f'<ol class="list">{items}</ol>'
            else:
                body = '<p class="none">No page of ModernMath is placed under this subject.</p>'
            sec = t.secondary_of(code)
            if sec:
                body += (f'<h3>Pages with {esc(code)} as a secondary code ({len(sec)})</h3><ol class="list">'
                         + "".join("<li>" + entry_link(t, c) + "</li>" for c in sec) + "</ol>")
            blocks.append(f'<section class="kids"><h2>Pages of ModernMath ({len(kids)})</h2>'
                          f'<p class="sub">Each page is placed under the subject of its primary MSC2020 code, and its label is that code and its number under it.</p>'
                          f'{body}</section>')
    if lib and not form:
        blocks.append(mathlib_html(t, code, lib))
    out = t.msc_out(code)
    inc = t.msc_in(code)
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
    tab = f"{code} {title_plain}"
    description = f"{tab}: its place in the tree of ModernMath (MSC2020), its children and its cross-references."
    heading = f'<h1><span class="code">{esc(code)}</span> {tex(t.title(code))}</h1>'
    if guide:
        tab = f"{guide['title']}: {guide['topics']} ({code})"
        description = guide["description"]
        heading = (f'<h1>{tex(guide["title"])}</h1>'
                   f'<p class="class-title"><span class="code">{esc(code)}</span> {tex(t.title(code))}</p>'
                   + guide_html(t, code, guide))
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(tab)} · ModernMath</title>
<meta name="description" content="{esc(description)}">
{breadcrumb_json(t, code, url(code))}
<link rel="icon" href="/favicon.ico">
<link rel="stylesheet" href="{BASE}msc.css">
<script src="/search/search.js" defer></script>
{MATHJAX}
</head><body>
<header class="top"><a class="home" href="/">ModernMath</a><nav aria-label="ModernMath"><a href="{BASE}">Tree and cross-reference graph</a><a href="/latex/">LaTeX version</a><a href="/proof-tree/">Proof tree</a><a href="/atlas/">Atlas</a></nav><form class="mm-search" action="/search/" role="search"><input type="search" name="q" placeholder="Search ModernMath (/)" aria-label="Search ModernMath"></form></header>
<main>
<nav class="crumbs" aria-label="Path from the root">{crumbs}<span>{esc(code)}</span></nav>
{heading}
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
    types = list(msc.TYPES) + [msc.SECONDARY]
    return {"nodes": [[n["id"], n["title"]] for n in t.nodes[1:] if n["rank"] < 4],
            "entries": [[e["stem"], e["title"], e["url"], e["part"], e["primary"], e["secondary"], e["label"]]
                        for e in t.entries.values()],
            "forms": [[f["id"], f["title"]] for f in t.forms_list],
            "notes": notes, "types": types,
            "edges": [[e["source"], e["target"], types.index(e["type"]), e.get("scope") or "", e.get("qualifier") or ""]
                      for e in t.crossref]}


# --------------------------------------------------------------------- the home page


def areas(t=None):
    t = t or Tree()
    return [(c, plain(t.title(c)), t.entries_under(c)) for c in t.children[msc.ROOT]]


def areas_markdown():
    """The children of the root that hold pages, for the MyST home page, and a line
    that sends the reader to the tree of ModernMath for the others."""
    children = areas()
    rows = [f"- [{c[:2]} {title}]({SITE_URL}{url(c)}) ({plural(m, 'page', 'pages')})"
            for c, title, m in children if m]
    empty = len(children) - len(rows)
    if empty:
        rows += ["", f"The other {plural(empty, 'area', 'areas')} of MSC2020 hold no pages yet; "
                     f"the [tree of ModernMath]({SITE_URL}{BASE}) shows all {len(children)}, "
                     "with their sub-areas and subjects."]
    return "\n".join(rows)


def areas_html():
    """The children of the root, for the home page of the LaTeX site."""
    rows = "".join(f'<li><a href="{url(c)}"><span class="code">{esc(c[:2])}</span> {esc(title)}</a>'
                   + (f" ({plural(m, 'page', 'pages')})" if m else "") + "</li>"
                   for c, title, m in areas())
    return f'<ul class="msc-areas">{rows}</ul>'


# ------------------------------------------------------------- the menu of both versions


def class_title(t, code):
    """The code and the title of a class of MSC2020 as plain text, for the menus and the
    breadcrumbs: its maths in Unicode, as in the tooltips of the tree ("46L05 General theory
    of C*-algebras"), and TeX's quotation marks as typographic ones."""
    title = t.title(code).replace("``", "“").replace("''", "”")
    return f"{code} {plain(title)}"


def menu(t):
    """The menu of ModernMath, the same in both versions, in four levels: the areas, the
    sub-areas that hold pages, under each of them every subject of MSC2020 in it, in the
    order of MSC2020, and under each subject the pages whose primary code it is
    (msc/entries.tsv), in the order of part.tex. A list of
    (stem of the area's introduction, [(title of the sub-area, [(code, [stem, ...]), ...]), ...]).

    myst/tools/site_map.py writes it into the table of contents of myst.yml, and
    latex/tools/menu.py into the menu of the LaTeX site and the contents of the PDF."""
    starts = dict(layout.strands())
    areas = []
    for stem in layout.stems():
        if stem == layout.FRONT:
            continue
        if layout.is_intro(stem):
            areas.append((stem, []))
        elif stem in starts:
            areas[-1][1].append((starts[stem], [stem]))
        elif areas[-1][1]:
            areas[-1][1][-1][1].append(stem)
        else:
            raise SystemExit(f"{stem} comes before the first strand of {layout.part_of(stem)}/part.tex")
    out = []
    for intro, strands in areas:
        subs = []
        for title, stems in strands:
            sub = title.split()[0]
            subjects = [(code, [s for s in stems if t.entries[s]["primary"] == code])
                        for code in t.children.get(sub, []) if t.node[code]["rank"] == 3]
            placed = {s for _, held in subjects for s in held}
            lost = [s for s in stems if s not in placed]
            if lost:
                raise SystemExit(f"Not under a subject of {sub} in the menu: {', '.join(lost)}")
            subs.append((title, subjects))
        out.append((intro, subs))
    return out


# --------------------------------------------------- the dropdown under each title


# The dropdown under the title of every page (entry_info_markdown and entry_info_html): its
# codes, its dependency graph, the links to its place in the dependency graph of its area
# and in the atlas, and its tag, by which it is cited (latex/tools/page_tags.py). On the MyST site its summary opens with the label of the page, which the
# theme has no other place for; on the LaTeX site and in the PDF the label is in the heading.
# The introduction of an area has the same, with the class of the area as its label
# (area_info_markdown and area_info_html).
SUMMARY = "MSC2020 codes and dependency graph"


# CommonMark lets any ASCII punctuation be escaped; these are the ones that would
# otherwise start markup in a title of MSC2020.
MARKUP = re.compile(r"([\\`*_{}\[\]<>#+!|~^$&])")


def crumbs(t, stem, link):
    """The path from the root to the subject of an entry's primary code, as a compact
    breadcrumb, in the words of the menu: the title of the area, then the codes and titles of
    the sub-area and the subject. link(code) writes a class (None for the root)."""
    return " › ".join([link(None)] + [link(c) for c in t.path(stem)[1:-1]])


def classified(t, stem, link):
    """The rest of an entry's place in the tree, in the words of both versions: its primary
    code, then its secondary codes, which each version shows one to a line, with no word for
    their role: the first is the primary one. link(code) writes a class."""
    e = t.entries[stem]
    return [link(e["primary"])] + [link(c) for c in e["secondary"]]


def shown(graph, atlas):
    """The links to an entry's place in the dependency graph of its area
    (latex/tools/depgraph.py) and in the atlas (latex/tools/atlas.py), in the words of both
    versions: graph(text) and atlas(text) write them."""
    return (f"Show this page in {graph('the full dependency graph of its area')} "
            f"or {atlas('in the atlas')}.")


def area_shown(graph, atlas):
    """The same line for an area: the links to its whole graph and to its place in the
    atlas."""
    return f"Show this area in {graph('its full dependency graph')} or {atlas('in the atlas')}."


def cited(link, what="page"):
    """The line with the tag of a page, in the words of both versions: link is the tag, linked
    to its page. The label of the page, "Page 05C35.6", can change; the tag names it for ever."""
    return f"To cite this {what}, use its permanent tag, {link}."


def markdown(s):
    """A title of MSC2020 in MyST markdown: its maths as $...$, the rest escaped."""
    out = []
    for i, part in enumerate(re.split(r"\\\((.*?)\\\)", s)):
        if i % 2:
            out.append(f"${part}$")
        else:
            part = part.replace("\\{", "{").replace("\\}", "}").replace("\\dots", "…")
            out.append(MARKUP.sub(r"\\\1", part))
    return "".join(out)


def code_markdown(t, code):
    return f"[{code} {markdown(t.title(code))}]({SITE_URL}{url(code)})"


def code_html(t, code):
    return f'<a href="{url(code)}">{esc(code)} {tex(t.title(code))}</a>'


def info_markdown(label, codes, graph, title, links, tag):
    """The dropdown of the MyST page with this label: codes, one to a line, the graph at the address graph,
    the line of links, and the tag."""
    # A backslash at the end of a line breaks it (a hard line break of CommonMark).
    return "\n".join([f"::::{{dropdown}} Page {label} · {SUMMARY}", "\\\n".join(codes), "",
                      f":::{{iframe}} {graph}", ":width: 100%",
                      f":title: Dependency graph of {title}", ":::", "",
                      links, "", cited(f"[{tag}]({SITE_URL}{page_tags.address(tag)})"), "::::"])


def info_html(codes, graph, title, links, tag):
    """The same dropdown, for a LaTeX page, whose heading has the label."""
    return (f'<details class="mm-entry-info mm-fold"><summary>{SUMMARY}</summary>'
            f'<div class="mm-body"><p>{"<br>".join(codes)}</p>'
            f'<iframe src="{esc(graph)}" loading="lazy" title="Dependency graph of {esc(title)}" '
            'style="width:100%;height:32rem;border:1px solid #d6dbe0;border-radius:6px"></iframe>'
            f'<p>{links}</p>'
            f'<p>{cited(f"""<a href="{page_tags.address(tag)}">{tag}</a>""")}</p></div></details>')


def entry_info_markdown(t, stem):
    """The dropdown under the title of an entry's MyST page: its codes, its dependency
    graph, and the links to its place in the graph of its area and in the atlas."""
    return info_markdown(t.entries[stem]["label"], classified(t, stem, lambda c: code_markdown(t, c)),
                         depgraph.embed_url(stem), t.entries[stem]["title"],
                         shown(lambda text: f"[{text}]({depgraph.graph_url(stem)})",
                               lambda text: f"[{text}]({SITE_URL}/atlas/#entry={stem})"),
                         t.tags[stem])


def area_info_markdown(t, part):
    """The dropdown of the introduction of the area in the folder part, on its MyST page:
    its class of MSC2020, its dependency graph, and the links to the whole graph and to its
    place in the atlas. Only an area that holds pages has a graph
    (depgraph.area_has_graph)."""
    code = depgraph.area_code(part)
    return info_markdown(code, [code_markdown(t, code)], depgraph.area_embed_url(part), plain(t.title(code)),
                         area_shown(lambda text: f"[{text}]({depgraph.area_url(part)})",
                                    lambda text: f"[{text}]({SITE_URL}/atlas/#area={depgraph.slug(part)})"),
                         t.tags[f"{part}/00-about"])


def crumbs_html(t, stem):
    """The breadcrumb of an entry for the LaTeX site, which goes above its title as the theme
    of the MyST site puts its own, with the link to its page in the MyST version, which has
    the same text and is the one that search engines show."""
    def link(c):
        if c is None:
            return '<a href="/">ModernMath</a>'
        code = "" if t.node[c]["rank"] == 1 else f"{esc(c)} "
        return f'<a href="{url(c)}">{code}{tex(t.title(c))}</a>'
    return (f'<p class="msc-path mm-crumbs">{crumbs(t, stem, link)} · '
            f'<a href="{esc(t.entries[stem]["url"])}">MyST version of this page</a></p>')


def entry_info_html(t, stem):
    """The same dropdown, for under the title of an entry's LaTeX page."""
    return info_html(classified(t, stem, lambda c: code_html(t, c)),
                     depgraph.embed_url(stem, base=".."), t.entries[stem]["title"],
                     shown(lambda text: f'<a href="{esc(depgraph.graph_url(stem, base=".."))}">{text}</a>',
                           lambda text: f'<a href="/atlas/#entry={esc(stem)}">{text}</a>'),
                     t.tags[stem])


def area_info_html(t, part):
    """The dropdown of the introduction of an area, for its LaTeX page."""
    code = depgraph.area_code(part)
    return info_html([code_html(t, code)], depgraph.area_embed_url(part, base=".."), plain(t.title(code)),
                     area_shown(lambda text: f'<a href="{esc(depgraph.area_url(part, base=".."))}">{text}</a>',
                                lambda text: f'<a href="/atlas/#area={esc(depgraph.slug(part))}">{text}</a>'),
                     t.tags[f"{part}/00-about"])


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
    (out / "data" / "msc.json").write_text(json.dumps(compact(t), ensure_ascii=False, separators=(",", ":")),
                                           encoding="utf-8", newline="\n")
    shutil.copy(HERE / "msc.css", out / "msc.css")
    viewer = (HERE / "viewer.html").read_text(encoding="utf-8").replace("<!-- licence -->", LICENCE_HTML)
    (out / "index.html").write_text(viewer, encoding="utf-8", newline="\n")
    count = 0
    guided = guides(t)
    lib = mathlib.read(t.classes)
    for code in t.node:
        if code == msc.ROOT or code in t.entries:  # the home page, and the entries' own pages
            continue
        (out / code).mkdir()
        (out / code / "index.html").write_text(page(t, code, guided.get(code), lib), encoding="utf-8", newline="\n")
        count += 1
    print(f"Wrote the pages of the tree of ModernMath: {count} classes of MSC2020 at /msc/<code>/, "
          f"the interactive tree and cross-reference graph at /msc/, and the data at /msc/data/")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
