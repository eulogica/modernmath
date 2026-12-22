"""Tests of the menu of the LaTeX site and of the contents of the PDF (latex/tools/menu.py),
which show the tree of ModernMath as the menu of the MyST site does, and of the dropdown at
the foot of the pages of the LaTeX site.

Run with ``python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'``.
"""
import importlib.util
import json
import re
import sys
import unittest
from pathlib import Path
from unittest import mock

import yaml
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[3]
for folder in ("latex", "msc"):
    sys.path.insert(0, str(ROOT / folder / "tools"))

import layout  # noqa: E402
import menu  # noqa: E402
import pages  # noqa: E402
import site_map  # noqa: E402

with mock.patch.object(sys, "argv", ["postprocess.py", "unused"]):
    import postprocess  # noqa: E402

spec = importlib.util.spec_from_file_location("myst_site_map", ROOT / "myst" / "tools" / "site_map.py")
myst_site_map = importlib.util.module_from_spec(spec)
spec.loader.exec_module(myst_site_map)

STEM = "46-functional-analysis/15-uniform-convexity"


class LatexMenuTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tree = pages.Tree()
        cls.entries = site_map.read(layout.LATEX)["entries"]
        cls.page = {e["file"]: e["label"].replace(":", "-") + ".html" for e in cls.entries}
        cls.menu = menu.Menu(cls.tree, cls.page, [("sect0001.html", "Bibliography")])

    def test_it_has_the_lines_of_the_menu_of_the_myst_site(self):
        text = myst_site_map.menu((ROOT / "myst" / "myst.yml").read_text(encoding="utf-8"), self.tree)
        toc = yaml.safe_load(text)["project"]["toc"]
        stem_of = {page: stem for stem, page in self.page.items()}

        def myst(node):
            if "file" in node:
                line = layout.stem_of_myst(ROOT / "myst" / node["file"])
            else:
                line = (node["title"], node.get("url", "").removeprefix("https://modernmath.com"))
            return line, [myst(n) for n in node.get("children", [])]

        def latex(node):
            line = stem_of[node["p"]] if "p" in node else (node["t"], f"/msc/{node['c']}/" if "c" in node else "")
            return line, [latex(n) for n in node.get("k", [])]
        areas = [n for n in toc if n["file"].endswith("/index.md")]
        self.assertEqual(list(map(latex, self.menu.nodes[2:-1])), list(map(myst, areas)))

    def test_every_entry_is_on_the_fourth_level_by_the_title_of_its_page(self):
        found = {}
        for area in self.menu.nodes:
            for sub in area.get("k", []):
                self.assertRegex(sub["t"], r"^\d\d[A-Z]xx \S")
                for subject in sub["k"]:
                    self.assertRegex(subject["t"], r"^\d\d[A-Z]\d\d \S")
                    self.assertNotEqual("k" in subject, "c" in subject)
                    found |= {n["p"]: n["t"] for n in subject.get("k", [])}
        self.assertEqual(found, {self.page[s]: e["title"] for s, e in self.tree.entries.items()})

    def test_the_titles_are_those_of_the_myst_pages(self):
        for e in self.entries:
            if layout.is_intro(e["file"]) or e["file"] == layout.FRONT:
                continue
            text = (ROOT / layout.myst_rel(e["file"])).read_text(encoding="utf-8")
            title = re.search(r"^# (.+)$", text, re.M).group(1)
            with self.subTest(e["file"]):
                self.assertEqual(self.tree.entries[e["file"]]["title"], site_map.plain(title))

    def test_a_title_with_two_readings_keeps_that_of_the_page(self):
        for tex, title in {
                r"\texorpdfstring{$\sigma$}{σ}-compact spaces": "σ-compact spaces",
                r"Copies of \texorpdfstring{$\ell^1$}{l1}": "Copies of ℓ¹",
                r"\texorpdfstring{$E_1$}{E1} and \texorpdfstring{$x_{\mathrm{a}}$}{\textup{x}}": "E₁ and xₐ",
        }.items():
            self.assertEqual(site_map.plain(tex), title)

    def test_a_page_has_the_areas_and_its_own_branch(self):
        page = BeautifulSoup('<html><head></head><body><nav class="toc"><form></form><ul class="sub-toc-0">'
                             '<li>Contents of plasTeX</li></ul></nav></body></html>', "html.parser")
        for _ in range(2):  # the second time changes nothing
            self.menu.put(page, self.page[STEM])
        self.assertEqual(len(page.select("nav.toc ul.mm-menu")), 1)
        self.assertNotIn("Contents of plasTeX", page.get_text())
        self.assertEqual(len(page.find_all("script", src="js/menu.js")), 1)
        top = page.find("ul", class_="mm-menu").find_all("li", recursive=False)
        self.assertEqual(len(top), len(self.menu.nodes))
        self.assertEqual([li.a.get_text() for li in top if "open" in li.get("class", [])], ["Functional analysis"])
        here = page.select("[aria-current=page]")
        self.assertEqual([a["href"] for a in here], [self.page[STEM]])
        path = [li.find("div", class_="row").get_text() for li in here[0].find_parents("li")][::-1]
        code = self.tree.entries[STEM]["primary"]
        self.assertEqual(path[1:], [pages.class_title(self.tree, code[:3] + "xx"),
                                    pages.class_title(self.tree, code), self.tree.entries[STEM]["title"]])
        self.assertLess(len(str(page)), 30_000)  # thousands of tag pages carry it

    def test_the_page_of_an_area_is_open_at_its_introduction(self):
        page = BeautifulSoup('<html><head></head><body><nav class="toc"></nav></body></html>', "html.parser")
        self.menu.put(page, "part-functional-analysis.html")
        self.assertEqual(page.select_one("[aria-current]").get_text(), "Functional analysis")

    def test_the_script_holds_the_whole_tree(self):
        line = re.search(r"^const MENU = (.*);$", self.menu.script(), re.M).group(1)
        self.assertEqual(json.loads(line), self.menu.nodes)

    def test_the_contents_of_the_pdf_list_every_entry_under_its_code(self):
        labels = {e["file"]: e["label"] for e in self.entries}
        lines = re.findall(r"^\\msc(area|subarea|subject|entry)\{([^}]*)\}",
                           menu.contents(self.tree, labels), re.M)
        self.assertEqual(lines[0], ("entry", labels[layout.FRONT]))
        above, found = {}, {}
        for kind, name in lines[1:]:
            if kind == "entry":
                found[name] = (above["area"], above["subarea"], above["subject"])
            above[kind] = name
        part = lambda s: "part:" + layout.unnumbered(layout.part_of(s))
        self.assertEqual(found, {labels[s]: (part(s), e["primary"][:3] + "xx", e["primary"])
                                 for s, e in self.tree.entries.items()})
        self.assertEqual([n for k, n in lines if k == "area"],
                         [f"part:{layout.unnumbered(slug)}" for slug, _, _ in layout.PARTS])


class FootTest(unittest.TestCase):
    """The dropdown at the foot of a page, as myst/tools/source_links.py writes it."""

    WORKS = {"B": (1, "bib.html#B", "2", "<p>Second.</p>"), "A": (0, "bib.html#A", "1", "<p>First.</p>"),
             "C": (2, "bib.html#C", "3", "<p>Not cited.</p>")}
    CITED = ('<p id="{}">{} <span class="cite">[<a href="bib.html#B">2</a>, '
             '<a href="bib.html#A">1</a>]</span></p>')

    def foot(self, stem, *paragraphs):
        text = "".join(self.CITED.format(i, p) for i, p in enumerate(paragraphs))
        main = BeautifulSoup(f'<div class="main-text"><h1>1 T</h1>{text}</div>', "html.parser").div
        postprocess.page_foot(stem, main, self.WORKS, {layout.myst_rel(stem): "2026-12-17"})
        return main

    def test_the_foot_of_an_entry(self):
        main = self.foot(STEM, "Text.")
        foot = main.find_all(True, recursive=False)[-1]
        self.assertEqual((foot.name, foot.summary.get_text()), ("details", "Source, licence and references"))
        self.assertFalse(foot.has_attr("open"))
        self.assertEqual([em.get_text() for em in foot.select("p > em")],
                         ["Source of this page:", "Last changed:", "For programs:",
                          "Licence of the text and the figures:"])
        self.assertIn("17 December 2026", foot.get_text())
        self.assertEqual([dd.get_text() for dd in foot.find_all("dd")], ["First.", "Second."])
        self.assertEqual([a["href"] for a in foot.select("dt a")], ["bib.html#A", "bib.html#B"])

    def test_the_note_on_the_formalisation_goes_first(self):
        stem = "03-mathematical-logic/35-first-order-structures"
        main = self.foot(stem, "Text.", "The statements of this entry are formalised in Mathlib.")
        foot = main.find("details", class_="mm-foot")
        self.assertEqual(foot.summary.get_text(), "Formalisation, source, licence and references")
        self.assertEqual(foot.div.find(True)["id"], "1")
        self.assertIsNotNone(main.find(id="0", recursive=False))
        with self.assertRaises(SystemExit):  # the page does not end with the note
            self.foot(stem, "Text.", "Something else.")


if __name__ == "__main__":
    unittest.main()
