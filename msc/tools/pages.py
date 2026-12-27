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
    above them, the folders and files of Mathlib on the class (msc/tools/mathlib.py).
    The areas of AREA_LAYOUT, their sub-areas and their subjects have a page of another form,
    area_page(), in the style of the MyST pages (area.css and area.js): the guide first, then
    what the class holds, each item unfolding to what is in it (the sub-areas to their
    subjects only, the subjects to their pages, and the pages to a highlight of each,
    highlights.py), and the cross-references last;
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
ART = HERE.parents[1] / "images" / "modernmath"
# The areas whose page, and the pages of whose sub-areas and subjects, have the layout of
# area_page(), and whose items in the menu open those pages (menu_page()): a pilot on one area.
# The other areas, and every other class, have the page that page() writes, and the item of such
# an area opens its introduction.
AREA_LAYOUT = {"03-XX"}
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
           '<script src="/libraries/mathjax@3.2.2/es5/tex-svg.js" async></script>')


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


def in_area_layout(code):
    """Whether a class is an area of AREA_LAYOUT, or one of its sub-areas or subjects; its
    hyphen classes (03-01) are not nodes of the tree."""
    return f"{code[:2]}-XX" in AREA_LAYOUT and (code[2] != "-" or code[2:] == "-XX")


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
        SUBJECT_HUBS, a sub-area of an area of AREA_LAYOUT, whose page says what it is, or a
        class that holds entries or is a secondary code of one. The
        others, most of MSC2020, only repeat its title and its place in the tree; search
        engines may still show them, since readers arrive at ModernMath from them."""
        rank = self.node[code]["rank"]
        return bool(rank == 1 or code in SUBJECT_HUBS or rank == 2 and in_area_layout(code)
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
        linked = [to for text in guide["about"] for _, to in GUIDE_LINK.findall(text) if to not in t.classes]
        linked += [e["entry"] for group in guide.get("start", []) for e in group["entries"]]
        unknown = [stem for stem in linked if stem not in t.entries]
        if unknown:
            raise ValueError(f"{GUIDES.name}: {code} links to unknown pages: {', '.join(unknown)}")
        if len(guide["description"]) > 160:
            raise ValueError(f"{GUIDES.name}: the description of {code} is longer than 160 characters")
    return found


def guide_section(t, guide, more=""):
    """What a class is, with more (HTML) after it, and the pages to start with, if the guide
    names any."""
    def linked(text):
        def to(name):
            return t.entries[name]["url"] if name in t.entries else url(name)
        return GUIDE_LINK.sub(lambda m: f'<a href="{esc(to(m.group(2)))}">{m.group(1)}</a>', tex(text))
    about = "".join(f"<p>{linked(text)}</p>" for text in guide["about"])
    groups = "".join(
        f'<div><h3>{tex(group["heading"])}</h3><ol>' + "".join(
            f'<li><a href="{esc(t.entries[e["entry"]]["url"])}">{tex(e["text"])}</a>'
            f'<span>{tex(e["about"])}</span></li>' for e in group["entries"]) + "</ol></div>"
        for group in guide.get("start", []))
    start = f'<h2>Start here</h2><div class="start">{groups}</div>' if groups else ""
    return f'<section class="guide">{about}{more}{start}</section>'


def guide_html(t, code, guide):
    """The guide of a subject, above its place in the tree."""
    return guide_section(t, guide) + f'<h2 class="place">{esc(code)} in the tree of ModernMath</h2>'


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


def head_html(t, code, guide, styles):
    """The head of the page of a class: its tab title, its description, and its styles."""
    tab = f"{code} {plain(t.title(code))}"
    description = f"{tab}: its place in the tree of ModernMath (MSC2020), its children and its cross-references."
    if guide:
        tab = f"{guide['title']}: {guide['topics']} ({code})"
        description = guide["description"]
    return f'''<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(tab)} · ModernMath</title>
<meta name="description" content="{esc(description)}">
{breadcrumb_json(t, code, url(code))}
<link rel="icon" href="/favicon.ico">
{styles}
<script src="/search/search.js" defer></script>
{MATHJAX}
</head>'''


def page(t, code, guide=None, lib=None):
    if in_area_layout(code):
        return area_page(t, code, guide, lib)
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
    heading = f'<h1><span class="code">{esc(code)}</span> {tex(t.title(code))}</h1>'
    if guide:
        heading = (f'<h1>{tex(guide["title"])}</h1>'
                   f'<p class="class-title"><span class="code">{esc(code)}</span> {tex(t.title(code))}</p>'
                   + guide_html(t, code, guide))
    return f'''<!DOCTYPE html>
<html lang="en">{head_html(t, code, guide, f'<link rel="stylesheet" href="{BASE}msc.css">')}<body>
<header class="top"><a class="home" href="/">ModernMath</a><nav aria-label="ModernMath"><a href="{BASE}">Tree and cross-reference graph</a><a href="/latex/">LaTeX version</a><a href="/proof-tree/">Proof tree</a><a href="/atlas/">Atlas</a><a href="/privacy/">Privacy</a></nav><form class="mm-search" action="/search/" role="search"><input type="search" name="q" placeholder="Search ModernMath (/)" aria-label="Search ModernMath"></form></header>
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


# ------------------------------------------------- the pages of the areas of AREA_LAYOUT


def icon(path, cls=""):
    """An icon of the MyST theme (Heroicons, 24 by 24), as the MyST pages draw it."""
    return (f'<svg{f" class={cls}" if cls else ""} viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">'
            f'<path fill-rule="evenodd" clip-rule="evenodd" d="{path}"/></svg>')


CHEVRON = "M16.28 11.47a.75.75 0 0 1 0 1.06l-7.5 7.5a.75.75 0 0 1-1.06-1.06L14.69 12 7.72 5.03a.75.75 0 0 1 1.06-1.06l7.5 7.5Z"
HOUSE = ("M11.47 3.841a.75.75 0 0 1 1.06 0l8.69 8.69a.75.75 0 1 0 1.06-1.061l-8.689-8.69a2.25 2.25 0 0 0-3.182 0l-8.69 "
         "8.69a.75.75 0 1 0 1.061 1.06l8.69-8.689ZM12 5.432l8.159 8.159c.03.03.06.058.091.086v6.198c0 1.035-.84 1.875-1.875 "
         "1.875H15a.75.75 0 0 1-.75-.75v-4.5a.75.75 0 0 0-.75-.75h-3a.75.75 0 0 0-.75.75V21a.75.75 0 0 1-.75.75H5.625a1.875 "
         "1.875 0 0 1-1.875-1.875v-6.198a2.29 2.29 0 0 0 .091-.086L12 5.432Z")
BARS = ("M3 6.75A.75.75 0 0 1 3.75 6h16.5a.75.75 0 0 1 0 1.5H3.75A.75.75 0 0 1 3 6.75ZM3 12a.75.75 0 0 1 .75-.75h16.5a.75.75 "
        "0 0 1 0 1.5H3.75A.75.75 0 0 1 3 12Zm0 5.25a.75.75 0 0 1 .75-.75h16.5a.75.75 0 0 1 0 1.5H3.75a.75.75 0 0 1-.75-.75Z")
LENS = ("M10.5 3.75a6.75 6.75 0 1 0 0 13.5 6.75 6.75 0 0 0 0-13.5ZM2.25 10.5a8.25 8.25 0 1 1 14.59 5.28l4.69 4.69a.75.75 0 1 "
        "1-1.06 1.06l-4.69-4.69A8.25 8.25 0 0 1 2.25 10.5Z")
MOON = ("M9.528 1.718a.75.75 0 0 1 .162.819A8.97 8.97 0 0 0 9 6a9 9 0 0 0 9 9 8.97 8.97 0 0 0 3.463-.69.75.75 0 0 1 .981.98 "
        "10.503 10.503 0 0 1-9.694 6.46c-5.799 0-10.5-4.7-10.5-10.5 0-4.368 2.667-8.112 6.46-9.694a.75.75 0 0 1 .818.162Z")
SUN = ("M12 2.25a.75.75 0 0 1 .75.75v2.25a.75.75 0 0 1-1.5 0V3a.75.75 0 0 1 .75-.75ZM7.5 12a4.5 4.5 0 1 1 9 0 4.5 4.5 0 0 1-9 "
       "0ZM18.894 6.166a.75.75 0 0 0-1.06-1.06l-1.591 1.59a.75.75 0 1 0 1.06 1.061l1.591-1.59ZM21.75 12a.75.75 0 0 1-.75.75h-2.25a"
       ".75.75 0 0 1 0-1.5H21a.75.75 0 0 1 .75.75ZM17.834 18.894a.75.75 0 0 0 1.06-1.06l-1.59-1.591a.75.75 0 1 0-1.061 1.06l1.59 "
       "1.591ZM12 18a.75.75 0 0 1 .75.75V21a.75.75 0 0 1-1.5 0v-2.25A.75.75 0 0 1 12 18ZM7.758 17.303a.75.75 0 0 0-1.061-1.06l-"
       "1.591 1.59a.75.75 0 0 0 1.06 1.061l1.591-1.59ZM6 12a.75.75 0 0 1-.75.75H3a.75.75 0 0 1 0-1.5h2.25A.75.75 0 0 1 6 12ZM6.697 "
       "7.757a.75.75 0 0 0 1.06-1.06l-1.59-1.591a.75.75 0 0 0-1.061 1.06l1.59 1.591Z")
# The menu at the top of every MyST page (site.nav in myst/myst.yml).
SITE_NAV = [("Guide", "/guide/"), ("Search", "/search/"),
            ("Explore", [("Tree of subjects", BASE), ("Dependency graphs", "/depgraph/"),
                         ("Proof trees", "/proof-tree/"), ("Atlas", "/atlas/")]),
            ("LaTeX version", "/latex/"), ("Privacy", "/privacy/")]
# The theme that the reader chose on a MyST page holds here too, and the other way round.
THEME = ('<script>document.documentElement.classList.add(localStorage.getItem("myst:theme")??'
         '(matchMedia("(prefers-color-scheme: light)").matches?"light":"dark"))</script>')
SUB_AREA = re.compile(r"^\* \[(\d\d[A-Z]xx) [^\]]*\]\(https://modernmath\.com/msc/\1/\):\s+(.+(?:\n  .+)*)", re.M)


def part_of_area(code):
    """The folder of an area in the sources, or None if the area holds no page."""
    return next((slug for slug, _, _ in layout.PARTS if slug[:2] == code[:2]), None)


def sub_area_texts(part):
    """What the introduction of an area (myst/<part>/index.md) says of each of its
    sub-areas, in its list "* [03Cxx Model theory](https://modernmath.com/msc/03Cxx/): ...",
    as HTML by code. An introduction without such a list gives nothing."""
    out = {}
    for code, text in SUB_AREA.findall((layout.MYST / part / "index.md").read_text(encoding="utf-8")):
        text = re.sub(r"\[([^\]]+)\]\([^)\s]+\)", r"\1", " ".join(text.split()))
        text = re.sub(r"\$([^$]+)\$", r"\(\1\)", text)
        if re.search(r"[`$]|\]\(|\*", text):
            raise ValueError(f"{part}/index.md: the text on {code} has markup that its page cannot show: {text}")
        out[code] = tex(text[0].upper() + text[1:])
    return out


def nav_html():
    out = ""
    for title, to in SITE_NAV:
        if isinstance(to, str):
            out += f'<a href="{to}">{title}</a>'
        else:
            items = "".join(f'<a href="{u}">{name}</a>' for name, u in to)
            out += f'<details class="more"><summary>{title}{icon(CHEVRON)}</summary><div>{items}</div></details>'
    return out


def side_html(t, part, code):
    """The menu beside the page: the areas that hold pages, as on the MyST pages, with the
    introduction and the sub-areas under the area of the page, with the subjects that hold
    pages, and that of the page, under the sub-area of a subject, and, where the top bar has no
    room for them, the links of the site."""
    def item(to, title, kids="", empty=False):
        names = " ".join(name for name, when in (("on", to == url(code)), ("faint", empty)) if when)
        mark = (f' class="{names}"' if names else "") + (' aria-current="page"' if to == url(code) else "")
        return f'<li><a href="{to}"{mark}>{esc(title)}</a>{kids}</li>'
    def subjects(sub):
        if t.node[code]["parent"] != sub:
            return ""
        return "<ul>" + "".join(item(url(c), class_title(t, c), empty=not t.entries_under(c))
                                for c in t.children[sub] if c == code or t.entries_under(c)) + "</ul>"
    areas = ""
    for slug, title, _ in layout.PARTS:
        area, intro, kids = menu_page(slug), "/" + layout.myst_slug(f"{slug}/00-about"), ""
        if slug == part:
            subs = "".join(item(url(c), class_title(t, c), subjects(c), empty=not t.entries_under(c))
                           for c in t.children[area])
            kids = f'<ul>{item(intro, "Introduction")}{subs}</ul>'
        areas += item(url(area) if area else intro, title, kids)
    links = "".join(f'<a href="{u}">{name}</a>' for title, to in SITE_NAV
                    for name, u in ([(title, to)] if isinstance(to, str) else to))
    return (f'<nav id="side" class="side" aria-label="Areas of ModernMath"><div class="links">{links}</div>'
            f'<ul>{areas}</ul></nav>')


def pages_html(t, code):
    """The pages under a subject, as a list of links."""
    items = "".join(f'<li><a href="{esc(t.entries[s]["url"])}">{esc(t.entries[s]["title"])}</a></li>'
                    for s in t.children.get(code, []))
    return f'<ul class="pages">{items}</ul>'


def empty_html(t, subjects, held):
    """The subjects that hold no page, small, below the others if there are any (held)."""
    if not subjects:
        return ""
    items = "".join(f'<li><a href="{url(c)}"><span class="code">{esc(c)}</span> <span>{tex(t.title(c))}</span></a></li>'
                    for c in subjects)
    return (f'<h4>{"Other subjects" if held else "Subjects"} with no pages yet ({len(subjects)})</h4>'
            f'<ul class="empty">{items}</ul>')


def subjects_html(t, code):
    """The subjects of a sub-area on the page of its area: those that hold pages, then the
    others. Link to the subject rather than listing its individual pages here."""
    held = [c for c in t.children.get(code, []) if t.entries_under(c)]
    body = "".join(f'<li><a href="{url(c)}"><span class="code">{esc(c)}</span> <span>{tex(t.title(c))}</span></a>'
                   '</li>' for c in held)
    return ((f'<ul class="held">{body}</ul>' if held else "")
            + empty_html(t, [c for c in t.children.get(code, []) if c not in held], held))


def unfold_html(t, code, inside, text=None):
    """A class on the page of the one above it, folded: its name, which is the link to its own
    page, and what is inside (HTML). The rest of the bar, with the arrow, unfolds it."""
    m = t.entries_under(code)
    about = f'<span class="about">{text}</span>' if text else ""
    return (f'<details class="sub{"" if m else " none-yet"}"><summary><h3><a href="{url(code)}">'
            f'<span class="code">{esc(code)}</span> {tex(t.title(code))}</a></h3>'
            f'<span class="n">{plural(m, "page", "pages") if m else "no pages yet"}</span>'
            f'{icon(CHEVRON)}{about}</summary><div class="body">{inside}</div></details>')


def highlight_html(t, stem):
    """A page on the page of its subject: the link to it, and, folded, a highlight of what it
    holds, its first sentences and its theorems or definitions (highlights.py)."""
    import highlights  # it imports this module, through myst/tools/head_tags.py
    e = t.entries[stem]
    opening, kind, statements = highlights.highlight(stem)
    named = "".join(f'<li><a href="{esc(e["url"])}#{esc(anchor)}">{title}</a></li>' for title, anchor in statements)
    if named:
        named = f'<h4>{kind.capitalize()}{"s" if len(statements) > 1 else ""}</h4><ul class="named">{named}</ul>'
    return (f'<details class="sub entry"><summary><h3><span class="code">{esc(e["label"])}</span> '
            f'<a href="{esc(e["url"])}">{esc(e["title"])}</a></h3><span class="n">Highlights</span>'
            f'{icon(CHEVRON)}</summary><div class="body"><p>{opening}</p>{named}</div></details>')


def held_html(heading, items, more=""):
    """The part of a page that lists what its class holds, with a button that unfolds every item
    if there are several."""
    button = '<button class="fold" type="button" hidden>Unfold all</button>' if len(items) > 1 else ""
    listed = "\n".join(items)
    return (f'<section class="kids"><div class="heading"><h2>{heading}</h2>{button}</div>\n{listed}'
            + (f'<div class="sub rest"><div class="body">{more}</div></div>' if more else "") + "</section>")


def related_html(t, code):
    """The pages of ModernMath outside a sub-area or a subject that have a secondary code in it:
    each with those codes, in the order of the subjects, or, for a subject, with its own."""
    whole = t.node[code]["rank"] == 2
    found = {}
    for c in t.children.get(code, []) if whole else [code]:
        for stem in t.secondary_of(c):
            if not whole:
                found[stem] = [t.entries[stem]["primary"]]
            elif t.entries[stem]["primary"][:3] != code[:3]:
                found.setdefault(stem, []).append(c)
    if not found:
        return ""
    items = "".join(f'<li><a href="{esc(t.entries[s]["url"])}">{esc(t.entries[s]["title"])}</a> '
                    f'<span class="why">{", ".join(codes)}</span></li>' for s, codes in found.items())
    return (f'<section class="related"><h2>Related pages</h2><p>Pages under other '
            f'{"classes that have a subject of " if whole else "subjects that have "}'
            f'{esc(code)} as a secondary code.</p><ul>{items}</ul></section>')


def area_page(t, code, guide=None, lib=None):
    """The page of an area of AREA_LAYOUT, or of one of its sub-areas or subjects, in the style of
    the MyST pages: what the class is, if a guide says it; the sub-areas of an area, which unfold
    to their subjects, the subjects of a sub-area, which unfold to their pages, or the
    pages of a subject, which unfold to a highlight of each; and the cross-references."""
    rank = t.node[code]["rank"]
    whole = rank == 1
    kids, m, part = t.children.get(code, []), t.entries_under(code), part_of_area(code)
    texts = sub_area_texts(part) if part else {}
    title = tex(t.title(code))
    facts = [f'<span class="code">{esc(code)}</span> in MSC2020']
    if whole:
        facts.append(plural(len(kids), "sub-area", "sub-areas"))
    if rank < 3:
        facts.append(plural(t.subjects_under(code), "subject", "subjects"))
    atlas = f'<a href="/atlas/#msc={esc(code)}">'
    facts.append(plural(m, "page", "pages") + f' ({atlas}in the atlas</a>)' if m else "no pages yet" + (
        f' ({atlas}related pages in the atlas</a>)' if rank == 3 and t.secondary_of(code) else ""))
    if whole:
        above, noun = "", "area"
        banner = "".join(
            f'<img class="banner {theme}" src="{BASE}img/{layout.unnumbered(part)}-banner{suffix}.svg" alt="">'
            for theme, suffix in (("light", ""), ("dark", "-dark"))) if part else ""
        intro = (f'<p>The conventions and the history of the area are in '
                 f'<a href="/{layout.myst_slug(f"{part}/00-about")}">its introduction</a>.</p>' if part else "")
        body = held_html("Sub-areas", [unfold_html(t, c, subjects_html(t, c), texts.get(c)) for c in kids])
    else:
        above = "".join(f'<a href="{url(c)}">{tex(t.title(c))}</a>{icon(CHEVRON)}' for c in t.path(code)[1:-1])
        banner, intro = "", "" if guide or code not in texts else f"<p>{texts[code]}</p>"
        if rank == 2:
            noun, held = "sub-area", [c for c in kids if t.entries_under(c)]
            body = held_html("Subjects", [unfold_html(t, c, pages_html(t, c)) for c in held],
                             empty_html(t, [c for c in kids if c not in held], held))
        else:
            noun = "subject"
            body = (held_html("Pages", [highlight_html(t, s) for s in kids]) if kids else
                    '<section class="kids"><h2>Pages</h2><p>ModernMath has no pages under this subject yet.</p></section>')
        body += "\n" + related_html(t, code)
    opening = guide_section(t, guide, intro) if guide else intro
    groups = ""
    for heading, edges, end in (("It points to", t.msc_out(code), "target"),
                                ("Classes that point to it", t.msc_in(code), "source")):
        if edges:
            items = "".join("<li>" + link(t, e[end], why(e)) + "</li>" for e in edges)
            groups += f'<div><h3>{heading} ({len(edges)})</h3><ul class="list">{items}</ul></div>'
    styles = (f'{THEME}\n<link rel="stylesheet" href="{BASE}msc.css">\n<link rel="stylesheet" href="{BASE}area.css">\n'
              f'<script src="{BASE}area.js" defer></script>')
    return f'''<!DOCTYPE html>
<html lang="en">{head_html(t, code, guide, styles)}<body class="area">
<a class="skip" href="#main">Skip to the content</a>
<header class="site"><div class="bar">
<button class="burger" type="button" aria-label="Menu" aria-controls="side" aria-expanded="false">{icon(BARS)}</button>
<a class="home" href="/"><img class="light" src="{BASE}img/logo.svg" alt=""><img class="dark" src="{BASE}img/logo-dark.svg" alt="">ModernMath</a>
<nav aria-label="ModernMath">{nav_html()}</nav>
<form class="mm-search" action="/search/" role="search">{icon(LENS)}<input type="search" name="q" placeholder="Search" aria-label="Search ModernMath"><span class="keys" aria-hidden="true"><kbd>Ctrl</kbd><kbd>K</kbd></span></form>
<a class="lens" href="/search/" aria-label="Search">{icon(LENS)}</a>
<button class="theme" type="button" aria-label="Switch between the light and the dark theme">{icon(SUN, "light")}{icon(MOON, "dark")}</button>
</div></header>
<div class="layout">
{side_html(t, part, code)}
<main id="main">
<nav class="crumbs" aria-label="Path from the root"><a href="/" aria-label="ModernMath">{icon(HOUSE)}</a>{icon(CHEVRON)}{above}<span aria-current="page">{title}</span></nav>
<h1>{title}</h1>
<p class="kind">{" · ".join(facts)}</p>
{note_html(t, code)}
{banner}
{opening}
{body}
{mathlib_html(t, code, lib) if lib else ""}
<section class="xref"><h2>Cross-references</h2>
{f'<div class="groups">{groups}</div>' if groups else ""}
<figure class="hood">{neighbourhood(t, code)}<figcaption>The place of the {noun} in the tree and in the cross-reference graph of MSC2020. <a href="{BASE}#class={esc(code)}">Open it in the interactive graph</a>.</figcaption></figure></section>
<footer>{LICENCE_HTML}</footer>
</main>
</div>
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
    """The children of the root, each with its title and the number of its pages."""
    t = t or Tree()
    return [(c, plain(t.title(c)), t.entries_under(c)) for c in t.children[msc.ROOT]]


def areas_markdown():
    """The children of the root that hold pages, for the MyST home page, and a line
    that sends the reader to the tree of ModernMath for the others."""
    children = areas()
    rows = [f"- [{c[:2]} {title}]({SITE_URL}{url(c)}) ({plural(m, 'page', 'pages')})" for c, title, m in children if m]
    empty = sum(not m for _, _, m in children)
    if empty:
        rows += ["", f"The other {plural(empty, 'area', 'areas')} of MSC2020 hold no pages yet; "
                     f"the [tree of ModernMath]({SITE_URL}{BASE}) shows all {len(children)}, "
                     "with their sub-areas and subjects."]
    return "\n".join(rows)


def areas_html():
    """The children of the root, for the home page of the LaTeX site."""
    rows = "".join(f'<li><a href="{url(c)}"><span class="code">{esc(c[:2])}</span> {esc(title)}</a>'
                   + (f" ({plural(m, 'page', 'pages')})" if m else "") + "</li>" for c, title, m in areas())
    return f'<ul class="msc-areas">{rows}</ul>'


# ------------------------------------------------------------- the menu of both versions


def class_title(t, code):
    """The code and the title of a class of MSC2020 as plain text, for the menus and the
    breadcrumbs: its maths in Unicode, as in the tooltips of the tree ("46L05 General theory
    of C*-algebras")."""
    return f"{code} {plain(t.title(code))}"


def menu_page(part, sub=None):
    """The class whose page in the tree an item of the menu opens, for the areas of AREA_LAYOUT:
    the area for the item of a part, whose introduction is then the first line under it,
    "Introduction", and the sub-area for that of its sub-area sub. None for the others: the item
    of such a part opens the introduction itself, and that of a sub-area only unfolds."""
    code = f"{part[:2]}-XX"
    return (sub or code) if code in AREA_LAYOUT else None


def menu(t):
    """The menu of ModernMath, the same in both versions, in four levels: the areas, the
    sub-areas that hold pages, under each of them every subject of MSC2020 in it, in the
    order of MSC2020, and under each subject the pages whose primary code it is
    (msc/entries.tsv), in the order of part.tex. A list of
    (stem of the area's introduction, [(title of the sub-area, [(code, [stem, ...]), ...]), ...]).
    An area of AREA_LAYOUT has all its sub-areas, those that hold no pages with no subjects.
    menu_page() says which page the item of an area or of a sub-area opens.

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
        area = menu_page(layout.part_of(intro))
        if area:
            held = {title.split()[0]: (title, subjects) for title, subjects in subs}
            subs = [held.get(c, (class_title(t, c), [])) for c in t.children[area]]
        out.append((intro, subs))
    return out


# --------------------------------------------------- the dropdown under each title


# The dropdown under the title of every page (entry_info_markdown and entry_info_html): its
# codes, its dependency graph, the links to its place in the dependency graph of its area
# and in the atlas, and its tag, by which it is cited (latex/tools/page_tags.py). On the MyST site its summary opens with the label of the page, which the
# theme has no other place for; on the LaTeX site and in the PDF the label is in the heading.
# The introduction of an area has the same, with the class of the area as its label
# (area_info_markdown and area_info_html). The summary is short so that it stays on one line on
# a phone, after the label too: "Page 46L05.27 · subjects, graph, tag".
SUMMARY = "subjects, graph, tag"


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
    return (f'<details class="mm-entry-info mm-fold"><summary>{SUMMARY.capitalize()}</summary>'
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
    for name in ("msc.css", "area.css", "area.js"):
        shutil.copy(HERE / name, out / name)
    (out / "img").mkdir()
    banners = [f"art/areas/{layout.unnumbered(part)}-banner{suffix}.svg"
               for part in map(part_of_area, sorted(AREA_LAYOUT)) if part for suffix in ("", "-dark")]
    for name in ["logo.svg", "logo-dark.svg", *banners]:
        shutil.copy(ART / name, out / "img")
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
