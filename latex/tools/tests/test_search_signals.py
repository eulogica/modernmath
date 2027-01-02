"""Tests of what the pages tell search engines: which pages to show (noindex, canonical
addresses, the sitemap), and under what title and description.

Run with ``python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'``.
"""
import importlib.util
import io
import re
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[3]
for folder in ("latex", "myst", "msc"):
    sys.path.insert(0, str(ROOT / folder / "tools"))

import check_site  # noqa: E402
import depgraph  # noqa: E402
import head_tags  # noqa: E402
import layout  # noqa: E402
import pages  # noqa: E402
import page_tags  # noqa: E402
import site_map  # noqa: E402
import sitemap  # noqa: E402

with mock.patch.object(sys, "argv", ["postprocess.py", "unused"]):
    import postprocess  # noqa: E402

# myst/tools/site_map.py has the name of latex/tools/site_map.py, which it imports.
SPEC = importlib.util.spec_from_file_location("myst_site_map", ROOT / "myst" / "tools" / "site_map.py")
myst_site_map = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(myst_site_map)

STEM = "22-topological-groups/01-topological-groups"
LATEX_PAGE = """<html><head><title>T</title></head><body><div class="main-text">
<h1 id="sec:x">1 Topological groups</h1>
<p class="fold-note">Proofs</p><p id="opening">A topological group is a group.</p>
<p id="second">More of the opening.</p>
<div class="definition_thmwrapper theorem-style-definition">Definition 1.1</div>
</div></body></html>"""


def soup_of(html):
    return BeautifulSoup(html, "html.parser")


class ClassPagesTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tree = pages.Tree()
        cls.codes = [c for c in cls.tree.node if c != pages.msc.ROOT and c not in cls.tree.entries]

    def test_no_class_is_marked_noindex(self):
        # Readers arrive from search results at classes without entries too, such as 62N05.
        for code in self.codes[::40] + ["62N05", "76X05"] + sorted(pages.SUBJECT_HUBS):
            self.assertIsNone(sitemap.ROBOTS.search(pages.page(self.tree, code)), code)

    def test_the_sitemap_leaves_out_the_subjects_without_entries(self):
        listed = set(sitemap.hub_paths(self.tree))
        self.assertNotIn(pages.url("62N05"), listed)
        self.assertEqual(listed & set(map(pages.url, self.codes)),
                         {pages.url(c) for c in self.codes if self.tree.is_hub(c)})

    def test_the_classes_of_entries_are_in_the_sitemap(self):
        for stem, entry in self.tree.entries.items():
            for code in (entry["primary"], *entry["secondary"]):
                self.assertTrue(self.tree.is_hub(code), (stem, code))
        for code in self.tree.guides:
            self.assertTrue(self.tree.is_hub(code), code)
        # Most classes are not in the sitemap, as Tree.is_hub says. Their share falls as entries are added.
        self.assertLess(sum(map(self.tree.is_hub, self.codes)), len(self.codes) / 2)

    def test_the_sitemap_refuses_a_page_marked_noindex(self):
        for robots in ('<meta name="robots" content="noindex,follow">',
                       '<meta content="noindex,follow" name="robots"/>'):
            self.assertTrue(sitemap.ROBOTS.search(robots))
        self.assertFalse(sitemap.ROBOTS.search('<meta name="robots" content="index"/>'
                                               '<meta name="x" content="noindex"/>'))


class EntryInfoTest(unittest.TestCase):
    """The dropdown under the title of a page: its label, its codes, its dependency graph, and its
    place in the graph of its area and in the atlas, but no link to the tree of ModernMath."""

    @classmethod
    def setUpClass(cls):
        cls.tree = pages.Tree()
        cls.entry = cls.tree.entries[STEM]
        cls.label = layout.page_labels()[STEM]
        cls.tag = page_tags.by_stem()[STEM][1]
        cls.graph = "/depgraph/topological-groups/"

    def test_the_myst_dropdown(self):
        block = pages.entry_info_markdown(self.tree, STEM)
        lines = block.split("\n")
        self.assertEqual(lines[0], f"::::{{dropdown}} Page {self.label} · subjects, graph, tag")
        self.assertEqual(lines[-1], "::::")
        # The codes one to a line, the primary one first, with no word for their role, and
        # no caption over the graph.
        link = lambda c: f"[{c} {pages.markdown(self.tree.title(c))}](https://modernmath.com/msc/{c}/)"
        codes = [link(c) for c in (self.entry["primary"], *self.entry["secondary"])]
        self.assertGreater(len(codes), 1)
        n = len(codes)
        self.assertEqual(lines[1:1 + n], [c + "\\" for c in codes[:-1]] + codes[-1:])
        self.assertEqual(lines[1 + n:3 + n],
                         ["", f":::{{iframe}} https://modernmath.com{self.graph}?embed#entry={STEM}"])
        for gone in ("(primary)", "(secondary)", "; ["):
            self.assertNotIn(gone, block)
        self.assertNotIn("The dependency graph of this page", block)
        for code in (self.entry["primary"], *self.entry["secondary"]):
            self.assertIn(f"(https://modernmath.com/msc/{code}/)", block)
        self.assertIn(f":::{{iframe}} https://modernmath.com{self.graph}?embed#entry={STEM}", lines)
        self.assertIn(f"(https://modernmath.com{self.graph}#entry={STEM})", block)
        self.assertIn(f"(https://modernmath.com/atlas/#entry={STEM})", block)
        self.assertNotIn("/msc/#entry=", block)
        self.assertEqual(lines[-3:], ["", f"To cite this page, use its permanent tag, [{self.tag}]"
                                          f"(https://modernmath.com/latex/tag/{self.tag}.html).", "::::"])

    def test_the_latex_dropdown(self):
        info = soup_of(pages.entry_info_html(self.tree, STEM)).details
        self.assertEqual(info["class"], ["mm-entry-info", "mm-fold"])
        self.assertEqual(info.summary.get_text(), "Subjects, graph, tag")
        hrefs = [a["href"] for a in info.find_all("a")]
        self.assertEqual(hrefs, [pages.url(c) for c in (self.entry["primary"], *self.entry["secondary"])]
                         + [f"..{self.graph}#entry={STEM}", f"/atlas/#entry={STEM}",
                            f"/latex/tag/{self.tag}.html"])
        self.assertEqual(info.iframe["src"], f"..{self.graph}?embed#entry={STEM}")
        codes, links, cited = info.find_all("p")
        self.assertEqual(cited.get_text(), f"To cite this page, use its permanent tag, {self.tag}.")
        # One code to a line, the primary one first, with nothing but a line break between.
        n = len(codes.find_all("a"))
        self.assertGreater(n, 1)
        self.assertEqual([el.name for el in codes.children], ["a"] + ["br", "a"] * (n - 1))
        self.assertNotIn("(primary)", info.get_text())
        self.assertNotIn(";", codes.get_text())
        self.assertEqual(codes.find_next_sibling().name, "iframe")
        self.assertNotIn("The dependency graph of this page", info.get_text())


class SameLabelTest(unittest.TestCase):
    """The dropdown has the same words on every page and area, and only the build writes it."""

    def test_every_page_and_area_has_the_same_words(self):
        tree, labels = pages.Tree(), layout.page_labels()
        stems = [s for s in layout.stems() if s != layout.FRONT]
        self.assertGreater(len(stems), 700)
        for stem in stems:
            if layout.is_intro(stem):
                part = stem.split("/")[0]
                label, myst = f"{part[:2]}-XX", pages.area_info_markdown(tree, part)
                latex = pages.area_info_html(tree, part)
            else:
                label, myst = labels[stem], pages.entry_info_markdown(tree, stem)
                latex = pages.entry_info_html(tree, stem)
            with self.subTest(page=stem):
                self.assertEqual(myst.split("\n")[0], f"::::{{dropdown}} Page {label} · subjects, graph, tag")
                self.assertIn("<summary>Subjects, graph, tag</summary>", latex)

    def test_no_source_writes_it(self):
        for path in sorted((layout.ROOT / "myst").glob("[0-9]*/*.md")):
            with self.subTest(page=path.name):
                self.assertNotRegex(path.read_text(encoding="utf-8"), r"(?m)^:{3,}\{dropdown\} Page ")


class AreaInfoTest(unittest.TestCase):
    """The same dropdown in the introduction of an area that holds entries: the class of the
    area, the graph of the area, and the links to it and to the area in the atlas."""
    PART = "22-topological-groups"
    TAG = "22-XX+about-topological-groups"

    @classmethod
    def setUpClass(cls):
        cls.tree = pages.Tree()
        cls.graph = "/depgraph/topological-groups/"
        cls.title = cls.tree.title("22-XX")

    def test_the_myst_dropdown(self):
        self.assertEqual(pages.area_info_markdown(self.tree, self.PART).split("\n"), [
            "::::{dropdown} Page 22-XX · subjects, graph, tag",
            f"[22-XX {pages.markdown(self.title)}](https://modernmath.com/msc/22-XX/)", "",
            f":::{{iframe}} https://modernmath.com{self.graph}?embed", ":width: 100%",
            f":title: Dependency graph of {pages.plain(self.title)}", ":::", "",
            f"Show this area in [its full dependency graph](https://modernmath.com{self.graph}) "
            "or [in the atlas](https://modernmath.com/atlas/#area=topological-groups).", "",
            f"To cite this page, use its permanent tag, [{self.TAG}](https://modernmath.com/latex/tag/{self.TAG}.html).",
            "::::"])

    def test_the_latex_dropdown(self):
        info = soup_of(pages.area_info_html(self.tree, self.PART)).details
        self.assertEqual(info["class"], ["mm-entry-info", "mm-fold"])
        self.assertEqual(info.summary.get_text(), "Subjects, graph, tag")
        self.assertEqual([a["href"] for a in info.find_all("a")],
                         ["/msc/22-XX/", f"..{self.graph}", "/atlas/#area=topological-groups",
                          f"/latex/tag/{self.TAG}.html"])
        self.assertEqual(info.iframe["src"], f"..{self.graph}?embed")

    def test_the_class_of_every_area_is_in_the_tree(self):
        for part, _, _ in layout.PARTS:
            self.assertIn(f"/msc/{part[:2]}-XX/", pages.area_info_markdown(self.tree, part))

    def test_it_comes_under_the_banner_of_the_area_once(self):
        banner = ["```{image} ../../images/x-banner.svg", ":class: mm-area-banner mm-area-banner-light", "```"]
        info = pages.area_info_markdown(self.tree, self.PART)
        for above in ([], [""] + banner, [""] + banner + [""] + banner):
            text = "\n".join(["(sec-x)=", "# Area", *above, "", "This area is an area."])
            placed = myst_site_map.place_info(text, info)
            self.assertEqual(placed, "\n".join(
                ["(sec-x)=", "# Area", *above, "", info, "", "", "This area is an area."]))
            self.assertIsNone(myst_site_map.place_info(placed, info))

    def test_only_an_area_that_holds_entries_has_a_graph(self):
        held = {stem.split("/")[0] for stem in self.tree.entries}
        for part, _, _ in layout.PARTS:
            self.assertEqual(depgraph.area_has_graph(part), part in held, part)


class LatexPagesTest(unittest.TestCase):
    def test_the_introduction_of_an_area_has_the_dropdown_under_its_title(self):
        soup = soup_of(LATEX_PAGE)
        postprocess.place_area(soup.h1, pages.Tree(), "22-topological-groups")
        postprocess.name_twin(soup, "22-topological-groups/00-about")
        order = [" ".join(el.get("class") or [el.get("id", "")])
                 for el in soup.find("div", class_="main-text").find_all(True, recursive=False)]
        self.assertEqual(order[:4], ["msc-path mm-crumbs", "sec:x", "mm-entry-info mm-fold", "fold-note"])

    def test_an_entry_shows_its_codes_and_graph_folded_under_its_title(self):
        soup = soup_of(LATEX_PAGE)
        tree = pages.Tree()
        postprocess.place_entry(soup.h1, tree, STEM)
        order = [" ".join(el.get("class") or [el.get("id", "")])
                 for el in soup.find("div", class_="main-text").find_all(True, recursive=False)]
        self.assertEqual(order, ["msc-path mm-crumbs", "sec:x", "mm-entry-info mm-fold", "opening",
                                 "second", "fold-note",
                                 "definition_thmwrapper theorem-style-definition"])
        # The breadcrumb in the words of the menu: the area, then codes and titles.
        area, sub, subject = tree.path(STEM)[1:-1]
        self.assertEqual([a.get_text() for a in soup.find("p", class_="mm-crumbs").find_all("a")],
                         ["ModernMath", "Topological groups, Lie groups", f"{sub} {tree.title(sub)}",
                          f"{subject} {tree.title(subject)}", "MyST version of this page"])

    def test_an_entry_names_its_myst_page_as_canonical_and_links_to_it_once(self):
        soup = soup_of(LATEX_PAGE)
        postprocess.place_entry(soup.h1, pages.Tree(), STEM)
        for _ in range(2):
            postprocess.name_twin(soup, STEM)
        twin = "/topological-groups/topological-groups/"
        self.assertEqual([link["href"] for link in soup.find_all("link", rel="canonical")],
                         [layout.SITE + twin])
        self.assertEqual(len(soup.find_all("a", href=twin)), 1)
        # head_tags.py --rest adds a canonical address only to a page without this.
        self.assertIn('rel="canonical"', str(soup.head))

    def test_the_introduction_of_an_area_does_so_too(self):
        soup = soup_of(LATEX_PAGE)
        postprocess.name_twin(soup, "22-topological-groups/00-about")
        self.assertEqual(soup.find("link", rel="canonical")["href"], layout.SITE + "/topological-groups/")
        self.assertEqual(len(soup.find_all("a", href="/topological-groups/")), 1)
        self.assertEqual(soup.find("p", class_="mm-crumbs").get_text(),
                         "ModernMath › Topological groups, Lie groups · MyST version of this page")

    def test_so_does_the_page_of_every_area_which_has_only_its_title(self):
        part = '<html><head></head><body><div class="main-text"><h1>7 Area</h1></div></body></html>'
        areas = {f"part-{layout.unnumbered(slug)}.html": f"/{layout.unnumbered(slug)}/"
                 for slug, _, _ in layout.PARTS}
        made = {name: soup_of(part) for name in [*areas, "index.html"]}
        self.assertEqual(postprocess.name_twins(made, {layout.FRONT: "index.html"}), len(areas))
        for name, twin in areas.items():
            self.assertEqual(made[name].find("link", rel="canonical")["href"], layout.SITE + twin)
            self.assertEqual(len(made[name].find_all("a", href=twin)), 1)
        self.assertIsNone(made["index.html"].find("link", rel="canonical"))

    def test_the_title_of_a_tag_page_says_what_it_holds(self):
        def title(kind, name, entry="Topological groups", **more):
            return postprocess.tag_page_title(dict(kind=kind, tag="7002", **more), name, entry)
        self.assertEqual(title("Definition", "Topological group"),
                         "Topological group (Definition in Topological groups, tag 7002)")
        self.assertEqual(title("Lemma", ""), "Lemma in Topological groups (tag 7002)")
        self.assertEqual(title("Section", "", title="Topological groups"),
                         "Topological groups (tag 7002)")
        self.assertIsNone(title("Equation", ""))

    def test_a_displayed_equation_is_not_taken_for_a_section(self):
        # Its TeX would be the title of its tag page.
        for kind in ("equation", "displaymath", "eq-anchor"):
            el = soup_of(f'<div class="{kind}" id="eq:x">\\begin{{equation}} bG\\cong bQ \\end{{equation}} 249</div>').div
            kind, _, title = postprocess.describe(el)
            self.assertEqual((kind, title), ("Equation", ""))
            self.assertIsNone(postprocess.tag_page_title(dict(kind=kind, title=title, tag="007O"), "", ""))

    def test_equations_show_the_numbers_that_references_to_them_give(self):
        # As plasTeX writes them, with its own count (390, 349) beside the equation.
        html = """<div class="equation" id="eq:x"><p><div class="equation_content">
            \\begin{equation} a=b \\label{eq:x} \\end{equation}</div>
            <span class="equation_label">390</span></p></div>
            <div class="equation" id="a0000002987"><p><div class="equation_content">
            \\begin{equation} c=d \\end{equation}</div><span class="equation_label">349</span></p></div>
            <div class="displaymath" id="eq:y">\\begin{align} e \\label{eq:y} \\end{align}</div>
            <a class="eqref" href="s.html#eq:x">(390)</a>"""
        with mock.patch.object(postprocess, "NUMBERS", {"eq:x": "296", "eq:y": "297"}):
            soup = soup_of(html)
            postprocess.anchor_equations_and_items({"s.html": soup})
        self.assertEqual([s.get_text() for s in soup.select(".equation_label")], ["296"])
        self.assertEqual(soup.select_one(".eqref").get_text(), "(296)")
        self.assertIn(r"\tag{297}\label{eq:y}", soup.find(id="eq:y").get_text())
        with mock.patch.object(postprocess, "NUMBERS", {}):  # no PDF was made: as it was
            soup = soup_of(html)
            postprocess.anchor_equations_and_items({"s.html": soup})
        self.assertEqual([s.get_text() for s in soup.select(".equation_label")], ["390", "349"])

    def test_names_of_statements_leave_out_the_works_they_cite(self):
        names = postprocess.statement_names(site_map.read(layout.LATEX))
        self.assertGreater(len(names), 1000)
        for label, name in names.items():
            self.assertRegex(name, r"\w", label)
            self.assertNotRegex(name, r"^(?:and\b|[,;])|\bcompare\b|refthm|[\\{}$]", label)


class DescriptionsTest(unittest.TestCase):
    def test_the_descriptions_are_plain_text(self):
        # The build reports an entry without one in its log (head_tags.py) and goes on.
        with redirect_stdout(io.StringIO()):
            found = head_tags.descriptions()
        self.assertGreater(len(found), 0.9 * len(layout.stems()))
        for page, text in found.items():
            self.assertNotRegex(text, r"^By LogicArtificialis|`|\]\(|\{|\*\*", page)
            self.assertIsNone(check_site.TEX.search(text), (page, text))

    def opening(self, text):
        return head_tags.opening_of("(sec-x)=\n# Title\n\n" + text)

    def test_the_first_sentence_without_its_references(self):
        self.assertEqual(
            self.opening("*By An Author.*\n\nEvery *Polish* group $G$ acts on\n$\\ell^1$ "
                         "({prf:ref}`thm-x`; see [](#sec-y)), and " + "so on " * 20 + "here. Then more.\n"),
            "Every Polish group G acts on ℓ¹, and " + "so on " * 20 + "here.")

    def test_a_short_first_sentence_is_followed_by_the_next(self):
        self.assertEqual(self.opening("C*-algebras are closed. They are S. Sakai's. Not {prf:ref}`thm-x`."),
                         "C*-algebras are closed. They are S. Sakai's.")

    def test_no_description_from_a_sentence_that_needs_its_page(self):
        self.assertIsNone(self.opening("By {prf:ref}`thm-x` it is closed."))
        self.assertIsNone(self.opening("The questions of [](#sec-y)."))
        self.assertIsNone(self.opening("The product $M\\mathbin{\\bar\\otimes}N$ is one."))

    def test_a_long_sentence_is_cut_between_words(self):
        text = self.opening("Word, " * 80 + "end.")
        self.assertLessEqual(len(text), head_tags.LONGEST)
        self.assertTrue(text.endswith("Word…"), text[-20:])

    def test_maths_in_unicode(self):
        for tex, text in ((r"$\ell^1$", "ℓ¹"), (r"$L_{\omega_1\omega}$", "L_ω₁ω"),
                          (r"$F^\Omega\rtimes\mathrm{Sym}(\Omega)$", "F^Ω⋊Sym(Ω)"),
                          (r"$\varphi(x)\cdot\varphi(y)=\varphi(xy)$", "φ(x)·φ(y)=φ(xy)"),
                          (r"$\lambda\neq1$", "λ≠1"), (r"$\mathbb R^\omega$", "ℝ^ω"),
                          (r"$E_0^{\mathbb N}$", "E₀^ℕ"),
                          (r"$\boldsymbol\Pi^0_3$", "Π⁰₃"), (r"$\mathbf H$", "H")):
            self.assertEqual(site_map.untex(tex), text)


class FrontPageTest(unittest.TestCase):
    def test_the_front_page_keeps_its_title_and_the_others_have_no_script_for_it(self):
        page = ('<html><head><title>{}</title><meta name="generator" content="mystmd"/>'
                '<meta property="og:image" content="/build/social-card.jpg"/></head><body></body></html>')
        with tempfile.TemporaryDirectory() as folder:
            site = Path(folder)
            entry = site / "topological-groups" / "topological-groups" / "index.html"
            entry.parent.mkdir(parents=True)
            (site / "index.html").write_text(page.format("ModernMath"), encoding="utf-8", newline="\n")
            entry.write_text(page.format("Topological groups - ModernMath"), encoding="utf-8", newline="\n")
            with mock.patch.object(sys, "argv", ["head_tags.py", folder]), redirect_stdout(io.StringIO()):
                head_tags.main()
            front, other = (p.read_text(encoding="utf-8") for p in (site / "index.html", entry))
        self.assertEqual(re.findall(r"<title>(.*?)</title>", front), [head_tags.HOME_TITLE])
        self.assertEqual(front.count("MutationObserver"), 1)
        self.assertNotIn("MutationObserver", other)
        self.assertEqual(other.count('<meta name="description"'), 1)


if __name__ == "__main__":
    unittest.main()
