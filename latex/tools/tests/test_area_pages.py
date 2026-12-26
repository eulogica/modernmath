"""Tests of the pages of the areas in the layout of area_page() (msc/tools/pages.py), and of
their sub-areas, and of the lists of both on the home pages.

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


def links(html):
    return {a["href"] for a in BeautifulSoup(html, "html.parser").find_all("a", href=True)}


class AreaPagesTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tree = pages.Tree()
        guides = pages.guides(cls.tree)
        cls.guides = guides
        cls.pages = {code: pages.page(cls.tree, code, guides.get(code)) for code in pages.AREA_LAYOUT}
        cls.subs = {sub: pages.page(cls.tree, sub, guides.get(sub))
                    for code in pages.AREA_LAYOUT for sub in cls.tree.children[code]}
        cls.all = cls.pages | cls.subs

    def test_the_layout_is_only_for_areas_and_their_sub_areas(self):
        for code in pages.AREA_LAYOUT:
            self.assertEqual(self.tree.node[code]["rank"], 1)
        self.assertEqual({c for c in self.tree.node if pages.in_area_layout(c)}, set(self.all))
        for code, page in self.all.items():
            self.assertIn('<body class="area">', page, code)

    def test_a_page_keeps_every_link_of_the_other_layout(self):
        with mock.patch.object(pages, "AREA_LAYOUT", set()):
            for code, page in self.all.items():
                self.assertEqual(links(pages.page(self.tree, code)) - links(page), set())

    def test_the_sub_areas_hold_every_subject_and_every_page_once_in_order(self):
        for code, page in self.pages.items():
            subs = BeautifulSoup(page, "html.parser").select("details.sub")
            self.assertEqual(len(subs), len(self.tree.children[code]))
            for sub, box in zip(self.tree.children[code], subs):
                subjects = self.tree.children[sub]
                shown = [a["href"] for a in box.select(".held > li > a, .empty a")]
                self.assertCountEqual(shown, [pages.url(c) for c in subjects])
                entries = [s for c in subjects for s in self.tree.children.get(c, [])]
                self.assertEqual([a["href"] for a in box.select(".held ul a")],
                                 [self.tree.entries[s]["url"] for s in entries])
                self.assertEqual("none-yet" in box["class"], not entries)

    def test_the_area_links_to_the_page_of_each_sub_area_which_leads_back(self):
        for code, page in self.pages.items():
            soup = BeautifulSoup(page, "html.parser")
            self.assertEqual([a["href"] for a in soup.select("details.sub .to a")],
                             list(map(pages.url, self.tree.children[code])))
        for sub, page in self.subs.items():
            crumbs = BeautifulSoup(page, "html.parser").select(".crumbs a")
            self.assertEqual([a["href"] for a in crumbs], ["/", pages.url(self.tree.node[sub]["parent"])])

    def test_a_sub_area_has_a_guide_its_subjects_and_its_pages_once_in_order(self):
        for sub, page in self.subs.items():
            self.assertIn(sub, self.guides)
            soup = BeautifulSoup(page, "html.parser")
            self.assertEqual(len(soup.find_all("h1")), 1)
            subjects = self.tree.children[sub]
            self.assertCountEqual([a["href"] for a in soup.select(".held > li > a, .empty a")],
                                  [pages.url(c) for c in subjects])
            self.assertEqual([a["href"] for a in soup.select(".held ul a")],
                             [self.tree.entries[s]["url"] for c in subjects for s in self.tree.children.get(c, [])])

    def test_the_related_pages_are_those_elsewhere_with_a_secondary_code_there(self):
        for sub, page in self.subs.items():
            shown = {a["href"] for a in BeautifulSoup(page, "html.parser").select(".related li a")}
            self.assertEqual(shown, {e["url"] for e in self.tree.entries.values() if e["primary"][:3] != sub[:3]
                                     and any(c[:3] == sub[:3] for c in e["secondary"])})

    def test_the_home_pages_list_the_sub_areas_under_their_area(self):
        with mock.patch.object(pages, "Tree", lambda: self.tree):
            lines, latex = pages.areas_markdown().split("\n"), BeautifulSoup(pages.areas_html(), "html.parser")
        for code in pages.AREA_LAYOUT:
            at = next(i for i, line in enumerate(lines) if f"/msc/{code}/)" in line)
            subs = self.tree.children[code]
            for line, sub in zip(lines[at + 1:], subs):
                self.assertTrue(line.startswith(f"  - [{pages.class_title(self.tree, sub)}]("
                                                f"https://modernmath.com/msc/{sub}/)"), line)
            self.assertFalse(lines[at + 1 + len(subs)].startswith("  "))
            item = latex.find("a", href=pages.url(code)).parent
            self.assertEqual([a["href"] for a in item.ul.find_all("a")], list(map(pages.url, subs)))
        self.assertEqual(sum(line.startswith("  - ") for line in lines), len(self.subs))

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
            self.assertEqual([a["href"] for a in soup.select("#side ul ul a")],
                             [intro(pages.part_of_area(code)), *map(pages.url, self.tree.children[area])])
            self.assertEqual([a["href"] for a in soup.select("#side [aria-current]")], [pages.url(code)])

    def test_the_pictures_of_the_page_are_in_the_repository(self):
        for code in pages.AREA_LAYOUT:
            part = pages.part_of_area(code)
            for name in ("logo.svg", "logo-dark.svg", *(f"art/areas/{layout.unnumbered(part)}-banner{s}.svg"
                                                        for s in ("", "-dark"))):
                self.assertTrue((pages.ART / name).is_file(), name)


if __name__ == "__main__":
    unittest.main()
