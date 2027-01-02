"""Tests of the menu of the LaTeX site and of the contents of the PDF (latex/tools/menu.py),
which show the tree of ModernMath as the menu of the MyST site does, and of the dropdown at
the foot of the pages of the LaTeX site.

Run with ``python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'``.
"""
import importlib.util
import json
import re
import sys
import tempfile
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
        # After the front page and the guide, and its own front pages and Bibliography.
        self.assertEqual(list(map(latex, self.menu.nodes[2:-1])), list(map(myst, toc[2:])))

    def test_an_area_opens_its_page_in_the_tree_and_has_its_introduction_first(self):
        for slug, title, _ in layout.PARTS:
            code = pages.menu_page(slug)
            intro = self.page[f"{slug}/00-about"]
            area = next(n for n in self.menu.nodes if n["t"] == title)
            self.assertEqual((area["c"], area["k"][0]), (code, {"t": "Introduction", "p": intro}))
            self.assertNotIn("p", area)
            markup = BeautifulSoup(self.menu.markup(intro), "html.parser")
            item = markup.select_one("ul.mm-menu > li.open")
            self.assertEqual(item.a["href"], f"../msc/{code}/")
            self.assertEqual(item["class"], ["fold", "open"])  # not "empty", as a subject with no pages
            self.assertEqual(item.select_one("[aria-current]").get_text(), "Introduction")
            subs = item.ul.find_all("li", recursive=False)[1:]
            self.assertEqual([li.a["href"] for li in subs], [f"../msc/{c}/" for c in self.tree.children[code]])
            self.assertEqual(["empty" in li["class"] for li in subs],
                             [not self.tree.entries_under(c) for c in self.tree.children[code]])

    def test_every_entry_is_on_the_fourth_level_by_the_title_of_its_page(self):
        found = {}
        for area in self.menu.nodes:
            for sub in area.get("k", []):
                if "p" in sub:  # the introduction of the area
                    continue
                self.assertRegex(sub["t"], r"^\d\d[A-Z]xx \S")
                self.assertIn("c", sub)
                for subject in sub.get("k", []):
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

    def test_the_letters_that_tex_writes_as_commands(self):
        for tex, title in ((r"J\o rgensen's inequality", "Jørgensen’s inequality"),
                           (r"J{\o}rgensen", "Jørgensen"), (r"\L o\'s and Erd\H{o}s", "Łoś and Erdős"),
                           (r"Gau\ss{} sums", "Gauß sums"), (r"$\ell^1$ and $\omega$", "ℓ¹ and ω")):
            self.assertEqual(site_map.plain(tex), title)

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
        here = page.select_one("[aria-current]")
        self.assertEqual(here.get_text(), "Introduction")
        self.assertEqual(here.find_parents("li")[1].a.get_text(), "Functional analysis")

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


class OtherViewsTest(unittest.TestCase):
    """The links to the other views, under the menu of every page."""

    def test_the_graphs_have_names_that_tell_them_apart_and_open_from_every_page(self):
        for depth, prefix in ((0, ""), (1, "../")):   # a page, and the page of a tag
            page = BeautifulSoup('<html><head></head><body><header></header><nav class="toc"></nav></body></html>',
                                 "html.parser")
            for _ in range(2):   # the second time changes nothing
                postprocess.add_chrome(page, depth)
            links = {a.get_text(): a["href"] for a in page.select("ul.extra-nav a")}
            self.assertEqual(len(page.select("ul.extra-nav")), 1)
            self.assertEqual(links["Dependency graphs by area"], f"{layout.SITE}/depgraph/")
            self.assertEqual(links["Dependency graph of the areas"], f"{prefix}graph.html")
            self.assertEqual(links["Interactive graphs"], f"{prefix}dep_graph_document.html")

    def test_what_takes_the_focus_on_the_graph_of_the_areas_can_be_seen(self):
        rules = dict(re.findall(r"^([^{}\n]+)\{([^{}]*)\}$", postprocess.CSS, re.M))
        for part in (".graph-wrap", ".area-links", ".graph-wrap.areas a", ".area-links a"):
            style, = [body for names, body in rules.items() if f"{part}:focus-visible" in names.split(",")]
            self.assertRegex(style, r"outline:[23]px solid #")
        # The row of headers stays at the top of the table, and must not cover the link with the focus.
        self.assertIn("position:sticky", rules[".area-links thead th"])
        self.assertIn("scroll-padding-top:5em", rules[".area-links"])


class FootTest(unittest.TestCase):
    """The dropdown at the foot of a page, as myst/tools/source_links.py writes it."""

    WORKS = {"B": (1, "bib.html#B", "2", "<p>Second.</p>"), "A": (0, "bib.html#A", "1", "<p>First.</p>"),
             "C": (2, "bib.html#C", "3", "<p>Not cited.</p>")}
    CITED = ('<p id="{}">{} <span class="cite">[<a href="bib.html#B">2</a>, '
             '<a href="bib.html#A">1</a>]</span></p>')

    def foot(self, *paragraphs, source="\\section{T}\n\nText.\n"):
        """The page of an entry with this source and these paragraphs, which cite A and B."""
        text = "".join(self.CITED.format(i, p) for i, p in enumerate(paragraphs))
        main = BeautifulSoup(f'<div class="main-text"><h1>1 T</h1>{text}</div>', "html.parser").div
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(postprocess, "ROOT", Path(tmp)):
            entry = Path(tmp) / "entries" / f"{STEM}.tex"
            entry.parent.mkdir(parents=True)
            entry.write_text(source, encoding="utf-8")
            postprocess.page_foot(STEM, main, self.WORKS, {layout.myst_rel(STEM): "2026-12-17"})
        return main

    def test_the_foot_of_an_entry(self):
        main = self.foot("Text.")
        foot = main.find_all(True, recursive=False)[-1]
        self.assertEqual((foot.name, foot.summary.get_text()), ("details", "References"))
        self.assertEqual([d.summary.get_text() for d in main.find_all("details", recursive=False)],
                         ["References"])  # no History without \history
        self.assertFalse(foot.has_attr("open"))
        self.assertEqual([em.get_text() for em in foot.select("p > em")],
                         ["Source of this page:", "Last changed:", "For programs:",
                          "Licence of the text and the figures:"])
        self.assertIn("17 December 2026", foot.get_text())
        self.assertEqual([h.get_text() for h in foot.find_all("h2")], ["Bibliography"])
        self.assertEqual([dd.get_text() for dd in foot.find_all("dd")], ["First.", "Second."])
        self.assertEqual([a["href"] for a in foot.select("dt a")], ["bib.html#A", "bib.html#B"])

    def test_the_note_on_the_formalisation_goes_first(self):
        source = "\\section{T}\n\nText.\n\n% formalisation-note\n\nIt is formalised in Mathlib.\n"
        main = self.foot("Text.", "It is formalised in Mathlib.", source=source)
        foot = main.find("details", class_="mm-foot")
        self.assertEqual(foot.summary.get_text(), "References")
        self.assertEqual(foot.div.find(True)["id"], "1")
        self.assertIsNotNone(main.find(id="0", recursive=False))
        with self.assertRaises(SystemExit):  # the page does not end with the note
            self.foot("Text.", "Something else.", source=source)

    def test_the_history_has_a_dropdown_of_its_own_right_before(self):
        """Its two paragraphs, out of the text and without the word that \\history prints; the
        references count the works that it cites."""
        with tempfile.TemporaryDirectory() as tmp:
            entry = Path(tmp) / "entries" / f"{STEM}.tex"
            entry.parent.mkdir(parents=True)
            for note in ("", "\n% formalisation-note\n\nIt is formalised in \\texttt{A.lean}.\n"):
                entry.write_text("\\section{T}\n\nText.\n\n\\history\n\nFound by A.\n\nThen by B.\n" + note,
                                 encoding="utf-8")
                word = '<b class="bfseries">History.</b>' + ("</p><p>" if note else " ")  # alone or not
                body = (f'<h1>1 T</h1><p>Text.</p><p>{word}Found by A <span class="cite">'
                        '[<a href="bib.html#A">1</a>]</span>.</p><p>Then by B.</p>'
                        + ("<p>It is formalised in <tt>A.lean</tt>.</p>" if note else ""))
                main = BeautifulSoup(f'<div class="main-text">{body}</div>', "html.parser").div
                with mock.patch.object(postprocess, "ROOT", Path(tmp)):
                    postprocess.page_foot(STEM, main, self.WORKS, {})
                self.assertEqual([e.name for e in main.find_all(True, recursive=False)],
                                 ["h1", "p", "hr", "details", "details"])
                past, foot = main.find_all("details", recursive=False)
                self.assertEqual((past.summary.get_text(), foot.summary.get_text()),
                                 ("History", "References"))
                self.assertEqual([p.get_text().strip() for p in past.div.find_all("p")],
                                 ["Found by A [1].", "Then by B."])
                self.assertEqual([dd.get_text() for dd in foot.find_all("dd")], ["First."])


if __name__ == "__main__":
    unittest.main()
