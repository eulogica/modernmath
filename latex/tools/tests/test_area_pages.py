"""Tests of the pages of the areas in the layout of area_page() (msc/tools/pages.py), of their
sub-areas and of their subjects, with the highlights of the pages (msc/tools/highlights.py), and
of the list of the areas on the home pages.

Run with ``python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'``.
"""
import re
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import yaml
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "msc" / "tools"))
sys.path.insert(0, str(ROOT / "latex" / "tools"))

import layout  # noqa: E402
import pages  # noqa: E402
import highlights  # noqa: E402  (it imports pages, through myst/tools/head_tags.py)


def links(html):
    return {a["href"] for a in BeautifulSoup(html, "html.parser").find_all("a", href=True)}


class AreaPagesTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tree = pages.Tree()
        guides = pages.guides(cls.tree)
        cls.guides = guides

        def written(codes):
            return {c: pages.page(cls.tree, c, guides.get(c)) for c in codes}
        cls.pages = written(pages.AREA_LAYOUT)
        cls.subs = written(sub for code in cls.pages for sub in cls.tree.children[code])
        cls.subjects = written(c for sub in cls.subs for c in cls.tree.children[sub])
        cls.all = cls.pages | cls.subs | cls.subjects

    def test_the_layout_is_only_for_areas_and_the_classes_under_them(self):
        for code in pages.AREA_LAYOUT:
            self.assertEqual(self.tree.node[code]["rank"], 1)
        self.assertEqual({c for c in self.tree.node if pages.in_area_layout(c)}, set(self.all))
        for code, page in self.all.items():
            self.assertIn('<body class="area">', page, code)

    def test_a_page_keeps_every_link_of_the_other_layout(self):
        with mock.patch.object(pages, "AREA_LAYOUT", set()):
            for code, page in self.all.items():
                self.assertEqual(links(pages.page(self.tree, code)) - links(page), set(), code)

    def test_an_area_goes_from_what_it_is_to_its_sub_areas(self):
        for code, page in self.pages.items():
            headings = [h.get_text() for h in BeautifulSoup(page, "html.parser").find_all("h2")]
            self.assertEqual(headings[0], "Sub-areas", code)
            self.assertNotIn("Start here", headings)

    def test_the_area_dropdowns_list_every_subject_once_and_no_content_pages(self):
        for code, page in self.pages.items():
            subs = BeautifulSoup(page, "html.parser").select("details.sub")
            self.assertEqual(len(subs), len(self.tree.children[code]))
            for sub, box in zip(self.tree.children[code], subs):
                subjects = self.tree.children[sub]
                held = [c for c in subjects if self.tree.entries_under(c)]
                empty = [c for c in subjects if not self.tree.entries_under(c)]
                self.assertEqual([a["href"] for a in box.select(".held > li > a")],
                                 [pages.url(c) for c in held])
                self.assertEqual([a["href"] for a in box.select(".empty a")],
                                 [pages.url(c) for c in empty])
                # The dropdown links to the subjects only: the name above it is the link to the sub-area.
                self.assertEqual([a["href"] for a in box.select(".body a")],
                                 [*map(pages.url, held), *map(pages.url, empty)])
                self.assertEqual("none-yet" in box["class"], not held)

    def test_the_name_of_each_sub_area_is_the_link_to_its_page_which_leads_back(self):
        for code, page in self.pages.items():
            soup = BeautifulSoup(page, "html.parser")
            self.assertEqual([a["href"] for a in soup.select("details.sub > summary a")],
                             list(map(pages.url, self.tree.children[code])))
            self.assertEqual([a["href"] for a in soup.select("details.sub > summary > h3 > a")],
                             list(map(pages.url, self.tree.children[code])))
            # The arrow is outside the link, so that it unfolds the sub-area.
            self.assertEqual(len(soup.select("details.sub > summary > svg")), len(self.tree.children[code]))
        for sub, page in self.subs.items():
            crumbs = BeautifulSoup(page, "html.parser").select(".crumbs a")
            self.assertEqual([a["href"] for a in crumbs], ["/", pages.url(self.tree.node[sub]["parent"])])
        for code, page in self.subjects.items():
            crumbs = BeautifulSoup(page, "html.parser").select(".crumbs a")
            self.assertEqual([a["href"] for a in crumbs], ["/", *map(pages.url, self.tree.path(code)[1:-1])])

    def test_a_sub_area_has_a_guide_and_its_subjects_which_unfold_to_their_pages(self):
        for sub, page in self.subs.items():
            self.assertIn(sub, self.guides)
            soup = BeautifulSoup(page, "html.parser")
            self.assertEqual(len(soup.find_all("h1")), 1)
            self.assertEqual(soup.select_one(".kids h2").get_text(), "Subjects")
            held = [c for c in self.tree.children[sub] if self.tree.children.get(c)]
            boxes = soup.select("details.sub")
            self.assertEqual([a["href"] for a in soup.select("details.sub > summary > h3 > a")],
                             list(map(pages.url, held)))
            self.assertEqual([[a["href"] for a in box.select(".body a")] for box in boxes],
                             [[self.tree.entries[s]["url"] for s in self.tree.children[c]] for c in held])
            self.assertEqual([a["href"] for a in soup.select(".empty a")],
                             [pages.url(c) for c in self.tree.children[sub] if c not in held])

    def test_a_subject_has_each_of_its_pages_with_a_link_and_a_highlight(self):
        for code, page in self.subjects.items():
            soup = BeautifulSoup(page, "html.parser")
            self.assertEqual(len(soup.find_all("h1")), 1)
            stems = self.tree.children.get(code, [])
            boxes = soup.select("details.sub")
            self.assertEqual([box.select_one("summary a")["href"] for box in boxes],
                             [self.tree.entries[s]["url"] for s in stems], code)
            for stem, box in zip(stems, boxes):
                self.assertGreater(len(box.select_one(".body p").get_text()), 80, stem)
            self.assertEqual("no pages under this subject" in page, not stems)

    def test_the_statements_of_a_highlight_are_on_its_page(self):
        for code in self.subjects:
            for stem in self.tree.children.get(code, []):
                source = (ROOT / layout.myst_rel(stem)).read_text(encoding="utf-8")
                labels = {layout.myst_id(label) for label in re.findall(r"^:label: (\S+)$", source, re.M)}
                opening, _, statements = highlights.highlight(stem)
                self.assertLessEqual({anchor for _, anchor in statements}, labels, stem)
                for title, _ in statements:
                    self.assertNotRegex(re.sub(r"\\\(.*?\\\)", "x", title), r"--|``|''|[\\{}$\ue000]", stem)
                self.assertNotRegex(opening, r"\{\w+:?\w*\}`|\]\(|\$", stem)

    def test_an_opening_stops_before_what_the_page_contains(self):
        def of(text):
            return highlights.opening(f"(sec-x)=\n# A title\n\n{text}\n\nMore.\n")
        long = "A set $A<B$ is *small* if it is not large, which holds for all the sets that are studied on any of the pages of this area, and on others."
        shown = long.replace("$A<B$", r"\(A&lt;B\)").replace("*small*", "<em>small</em>")
        self.assertEqual(of(long + " This page defines it."), shown)
        self.assertEqual(of(long + " By {prf:ref}`thm-x`, it is."), shown)
        self.assertEqual(of("Short ([](#sec-y)). This page treats [sets](#sec-z)."), "Short. This page treats sets.")
        self.assertRaises(ValueError, of, "Some `code` here.")

    def test_the_related_pages_are_those_elsewhere_with_a_secondary_code_there(self):
        def shown(page):
            return {a["href"] for a in BeautifulSoup(page, "html.parser").select(".related li a")}
        for sub, page in self.subs.items():
            self.assertEqual(shown(page), {e["url"] for e in self.tree.entries.values() if e["primary"][:3] != sub[:3]
                                           and any(c[:3] == sub[:3] for c in e["secondary"])})
        for code, page in self.subjects.items():
            self.assertEqual(shown(page), {self.tree.entries[s]["url"] for s in self.tree.secondary_of(code)})

    def test_the_home_pages_list_the_areas_and_nothing_below_them(self):
        with mock.patch.object(pages, "Tree", lambda: self.tree):
            lines, latex = pages.areas_markdown().split("\n"), BeautifulSoup(pages.areas_html(), "html.parser")
        areas = self.tree.children[pages.msc.ROOT]
        self.assertEqual([re.search(r"/msc/([^/]+)/\)", line).group(1) for line in lines if "- [" in line],
                         [c for c in areas if self.tree.entries_under(c)])
        self.assertEqual([a["href"] for a in latex.find_all("a")], list(map(pages.url, areas)))

    def test_each_sub_area_has_the_text_of_the_introduction(self):
        for code in pages.AREA_LAYOUT:
            texts = pages.sub_area_texts(pages.part_of_area(code))
            self.assertEqual(list(texts), self.tree.children[code])

    def test_the_text_of_a_sub_area_has_its_formulas_and_no_other_markup(self):
        def read(text):
            with tempfile.TemporaryDirectory() as folder:
                (Path(folder) / "x").mkdir()
                (Path(folder) / "x" / "index.md").write_text(
                    f"* [03Exx Set theory](https://modernmath.com/msc/03Exx/): {text}\n", encoding="utf-8")
                with mock.patch.object(layout, "MYST", Path(folder)):
                    return pages.sub_area_texts("x")
        self.assertEqual(read("the $\\Delta$-system\n  [lemma](#sec-x)."), {"03Exx": "The \\(\\Delta\\)-system lemma."})
        self.assertRaises(ValueError, read, "see {cite:p}`Kechris1995`.")

    def test_a_list_of_cross_references_without_any_is_left_out(self):
        for code, page in self.all.items():
            self.assertEqual("It points to (" in page, bool(self.tree.msc_out(code)))
            self.assertEqual("Classes that point to it (" in page, bool(self.tree.msc_in(code)))

    def test_the_menu_at_the_top_is_that_of_the_myst_pages(self):
        nav = yaml.safe_load((ROOT / "myst" / "myst.yml").read_text(encoding="utf-8"))["site"]["nav"]

        def read(items):
            return [(i["title"], read(i["children"]) if "children" in i else
                     re.sub(r"^https://modernmath\.com", "", i["url"]).rstrip("/")) for i in items]

        def ours(items):
            return [(title, to.rstrip("/") if isinstance(to, str) else ours(to)) for title, to in items]
        self.assertEqual(ours(pages.SITE_NAV), read(nav))

    def test_the_menu_beside_the_page_opens_what_the_menu_of_the_site_opens(self):
        def intro(slug):
            return "/" + layout.myst_slug(f"{slug}/00-about")
        for code, page in self.all.items():
            soup = BeautifulSoup(page, "html.parser")
            self.assertEqual([a["href"] for a in soup.select("#side > ul > li > a")],
                             [pages.url(pages.menu_page(slug)) if pages.menu_page(slug) else intro(slug)
                              for slug, _, _ in layout.PARTS])
            area = f"{code[:2]}-XX"
            self.assertEqual([a["href"] for a in soup.select("#side > ul > li > ul > li > a")],
                             [intro(pages.part_of_area(code)), *map(pages.url, self.tree.children[area])])
            beside = self.tree.children[self.tree.node[code]["parent"]] if code in self.subjects else []
            self.assertEqual([a["href"] for a in soup.select("#side ul ul ul a")],
                             [pages.url(c) for c in beside if c == code or self.tree.children.get(c)])
            self.assertEqual([a["href"] for a in soup.select("#side [aria-current]")], [pages.url(code)])

    def test_the_pictures_of_the_page_are_in_the_repository(self):
        for code in pages.AREA_LAYOUT:
            part = pages.part_of_area(code)
            for name in ("logo.svg", "logo-dark.svg", *(f"art/areas/{layout.unnumbered(part)}-banner{s}.svg"
                                                        for s in ("", "-dark"))):
                self.assertTrue((pages.ART / name).is_file(), name)


if __name__ == "__main__":
    unittest.main()
