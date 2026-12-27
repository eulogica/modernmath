#!/usr/bin/env python3
"""The menu of the LaTeX site and the contents of the PDF: the tree of ModernMath.

Both show what the menu of the MyST site shows, in the same four levels (menu() in
msc/tools/pages.py, which both versions read): the areas of MSC2020, their sub-areas
("46Bxx Normed linear spaces and Banach spaces; Banach lattices"), the subjects ("46B20
Geometry and structure of normed linear spaces") and the pages ("entries" in the code), by
their titles. An area opens its introduction, or its page in the tree if it has one in
the menu (menu_page() in msc/tools/pages.py); a subject that holds no page links to its own
place in the tree, /msc/<code>/.

  * On the site, postprocess.py puts the menu in the navigation of every page (Menu.put()).
    The whole tree has about a thousand lines and there are thousands of tag pages, so the
    pages do not carry it: it is once in js/menu.js (menu.js here, with the tree written
    into its line ``const MENU = null;``), and each page has the areas and the branch
    that leads to it, open, which readers see before the script runs or without it.
  * The PDF has it as its table of contents. ``python3 tools/menu.py contents`` (run by
    build.sh before pdflatex) writes the lines to latex/_msccontents.tex, which
    msccontents.sty prints. A subject that holds no page has nothing there, so it is left
    out. The same command writes latex/_pagelabels.tex: the label of each page (18A05.1,
    layout.page_labels), which modernmath.tex makes its number, for the PDF and for plasTeX.

Usage: python3 tools/menu.py contents
"""
import html
import json
import re
import sys
from pathlib import Path

from bs4 import BeautifulSoup

import layout
import site_map

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "msc" / "tools"))
import pages as msc_pages  # noqa: E402  (msc/tools/pages.py: the tree of ModernMath)

SCRIPT = Path(__file__).resolve().parent / "menu.js"
DATA = re.compile(r"^const MENU = null;.*$", re.M)  # the line of the script that holds the tree
CONTENTS = layout.LATEX / "_msccontents.tex"
LABELS = layout.LATEX / "_pagelabels.tex"


class Menu:
    """The menu, from the tree and the page of each stem (its file name on the site). A node
    is a dict: its title "t", its page "p" or, for a subject without pages and for an area or
    a sub-area that opens its page in the tree (menu_page() in msc/tools/pages.py), its code
    "c", and its children "k"."""

    def __init__(self, tree, page_of_file, last=()):
        self.nodes = [{"t": layout.TITLE, "p": "index.html"},
                      {"t": f"About {layout.TITLE}", "p": page_of_file[layout.FRONT]}]
        for intro, subs in msc_pages.menu(tree):
            part = layout.part_of(intro)
            area, code = {"t": layout.PART_TITLE[part]}, msc_pages.menu_page(part)
            if code:
                area |= {"c": code, "k": [{"t": "Introduction", "p": page_of_file[intro]}]}
            else:
                area["p"] = page_of_file[intro]
            for title, subjects in subs:
                sub, opens = {"t": title}, msc_pages.menu_page(part, title.split()[0])
                if opens:
                    sub["c"] = opens
                if subjects:
                    sub["k"] = []
                for code, stems in subjects:
                    subject = {"t": msc_pages.class_title(tree, code)}
                    if stems:
                        subject["k"] = [{"t": tree.entries[s]["title"], "p": page_of_file[s]} for s in stems]
                    else:
                        subject["c"] = code
                    sub["k"].append(subject)
                area.setdefault("k", []).append(sub)
            self.nodes.append(area)
        # The pages after the areas, such as the bibliography: (page, title).
        self.nodes += [{"t": title, "p": page} for page, title in last]
        # The page of an area itself has only its title: its place is that of its introduction.
        self.same = {f"part-{layout.unnumbered(slug)}.html": page_of_file[f"{slug}/00-about"]
                     for slug, _, _ in layout.PARTS}

    def pages(self):
        """Every page of the site that the menu names, in order."""
        def walk(nodes):
            for n in nodes:
                if "p" in n:
                    yield n["p"]
                yield from walk(n.get("k", ()))
        return list(walk(self.nodes))

    def markup(self, current):
        """The menu as a page has it: the areas, and the branch of the page current, open.
        menu.js writes the same markup, for the whole tree."""
        def holds(node):
            return node.get("p") == current or any(map(holds, node.get("k", ())))

        def item(node):
            kids, on = node.get("k"), node.get("p") == current
            opened = bool(kids) and current is not None and holds(node)
            text = html.escape(node["t"])
            href = node.get("p") or (f'../msc/{node["c"]}/' if "c" in node else None)
            row = (f'<a href="{href}"{" aria-current=" + chr(34) + "page" + chr(34) if on else ""}>{text}</a>'
                   if href else f"<span>{text}</span>")
            classes = " ".join(c for c, when in (("fold", kids), ("open", opened), ("empty", "c" in node and not kids)) if when)
            return (f'<li{f" class={chr(34)}{classes}{chr(34)}" if classes else ""}>'
                    f'<div class="row">{row}</div>'
                    + (f'<ul>{"".join(map(item, kids))}</ul>' if opened else "") + "</li>")
        mark = f' data-current="{html.escape(current)}"' if current else ""
        return f'<ul class="mm-menu"{mark}>{"".join(map(item, self.nodes))}</ul>'

    def put(self, soup, page=None):
        """Replace plasTeX's table of contents in the navigation of a page by the menu, open at
        page (None: at no page), and load the script that completes it."""
        toc = soup.find("nav", class_="toc")
        if toc is None:
            return
        page = self.same.get(page, page)
        for old in toc.find_all("ul", class_=["sub-toc-0", "mm-menu"], recursive=False):
            if "extra-nav" not in old["class"]:
                old.decompose()
        new = BeautifulSoup(self.markup(page if page in self.pages() else None), "html.parser").ul
        first = toc.find("ul", recursive=False)
        first.insert_before(new) if first else toc.append(new)
        toc["aria-label"] = f"Menu of {layout.TITLE}"
        if not soup.head.find("script", src=re.compile(r"js/menu\.js$")):
            soup.head.append(soup.new_tag("script", src="js/menu.js", defer=""))

    def script(self):
        """menu.js with the tree in it."""
        data = json.dumps(self.nodes, ensure_ascii=False, separators=(",", ":"))
        text, n = DATA.subn(lambda _: f"const MENU = {data};", SCRIPT.read_text(encoding="utf-8"))
        if n != 1:
            raise SystemExit(f"{SCRIPT}: no line 'const MENU = null;'")
        return text


def contents(tree, label_of):
    """The table of contents of the PDF, for msccontents.sty: a line for each area, sub-area,
    subject that holds pages, and page, in the order of the menu. label_of gives the
    \\label of each stem, which has its label (18A05.1), title and page number."""
    out = ["% Written by latex/tools/menu.py for msccontents.sty: the contents of the PDF, by area,",
           "% sub-area and subject of MSC2020. Do not edit.",
           f"\\mscentry{{{label_of[layout.FRONT]}}}"]
    for intro, subs in msc_pages.menu(tree):
        out.append(f"\\mscarea{{part:{layout.unnumbered(layout.part_of(intro))}}}")
        for title, subjects in subs:
            if not subjects:
                continue  # a sub-area with no pages (menu() in msc/tools/pages.py)
            sub = title.split()[0]
            out.append(f"\\mscsubarea{{{sub}}}{{{tree.title(sub)}}}")
            for code, stems in subjects:
                if stems:
                    out.append(f"\\mscsubject{{{code}}}{{{tree.title(code)}}}")
                    out += [f"\\mscentry{{{label_of[s]}}}" for s in stems]
    return "\n".join(out) + "\n"


def page_labels():
    """The label of each page, for modernmath.tex: \\csname page:<k>\\endcsname is that of the
    k-th \\section. Every line is written out in full, since plasTeX does not define a name
    that a macro would build."""
    out = ["% Written by latex/tools/menu.py for modernmath.tex: the label of each page, by its place",
           "% in the document (layout.page_labels). Do not edit."]
    out += [f"\\expandafter\\gdef\\csname page:{k}\\endcsname{{{label}}}"
            for k, label in enumerate(layout.page_labels().values(), 1)]
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    if sys.argv[1:] != ["contents"]:
        sys.exit(__doc__)
    LABELS.write_text(page_labels(), encoding="utf-8", newline="\n")
    labels = {e["file"]: e["label"] for e in site_map.read(layout.LATEX)["entries"]}
    CONTENTS.write_text(contents(msc_pages.Tree(), labels), encoding="utf-8", newline="\n")
