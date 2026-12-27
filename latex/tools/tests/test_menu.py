"""Tests of the menu of the MyST site, the table of contents that myst/tools/site_map.py
writes into myst/myst.yml at build time: area, sub-area, subject (the full code of
MSC2020), entry.

Run with ``python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'``.
"""
import importlib.util
import sys
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "msc" / "tools"))
sys.path.insert(0, str(ROOT / "latex" / "tools"))

import check_site  # noqa: E402  (latex/tools/check_site.py)
import layout  # noqa: E402  (latex/tools/layout.py)
import msc  # noqa: E402  (msc/tools/msc.py)
import pages  # noqa: E402  (msc/tools/pages.py)

spec = importlib.util.spec_from_file_location("myst_site_map", ROOT / "myst" / "tools" / "site_map.py")
myst_site_map = importlib.util.module_from_spec(spec)
spec.loader.exec_module(myst_site_map)

YML = (ROOT / "myst" / "myst.yml").read_text(encoding="utf-8")


def stem_of(file):
    return layout.stem_of_myst(ROOT / "myst" / file)


def intro_of(area):
    """The introduction of an area: its own page or, if the area opens its page in the tree of
    ModernMath, the first line under it."""
    return area["file"] if "file" in area else area["children"][0]["file"]


def groups_of(area):
    """The sub-areas of an area."""
    return [n for n in area.get("children", []) if "file" not in n]


class MenuTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tree = pages.Tree()
        cls.text = myst_site_map.menu(YML, cls.tree)
        cls.toc = yaml.safe_load(cls.text)["project"]["toc"]
        cls.areas = cls.toc[2:]  # after the front page and the guide

    def test_the_menu_is_written_once_and_keeps_the_rest_of_the_file(self):
        self.assertIsNone(myst_site_map.menu(self.text, self.tree))
        start, end = YML.index("  toc:\n"), YML.index("  exclude:\n")
        self.assertTrue(self.text.startswith(YML[:start]))
        self.assertTrue(self.text.endswith(YML[end:]))
        self.assertEqual([a["file"] for a in self.toc[:2]], ["index.md", "guide.md"])

    def test_no_page_of_the_mystmd_build_lists_all_the_areas(self):
        """mystmd writes the first level of the menu where Sphinx lists the pages of an area."""
        pages_with_one = [ROOT / "myst" / "index.md", *sorted((ROOT / "myst").glob("[0-9]*/index.md"))]
        self.assertEqual(len(pages_with_one), 1 + len(layout.PARTS))
        for path in pages_with_one:
            with self.subTest(path.parent.name):
                text = path.read_text(encoding="utf-8")
                start = text.index("```{toctree}")   # Sphinx and latex/tools/copies.py read it
                end = text.index("```", start + 3) + 3
                made = myst_site_map.without_toctree(text)
                self.assertEqual(made, text[:start].rstrip("\n") + text[end:])
                self.assertEqual(myst_site_map.without_toctree(made), made)

    def test_the_areas_come_in_the_order_of_the_document(self):
        intros = [s for s in layout.stems() if layout.is_intro(s) and s != layout.FRONT]
        self.assertEqual([intro_of(a) for a in self.areas],
                         [layout.myst_rel(s)[len("myst/"):] for s in intros])

    def test_an_area_opens_its_introduction_or_its_page_in_the_tree(self):
        opened = {}
        for area in self.areas:
            part = intro_of(area).split("/")[0]
            if "url" in area:
                opened[f"{part[:2]}-XX"] = area["url"]
                self.assertEqual(area["title"], layout.PART_TITLE[part])
                self.assertEqual(area["children"][0], {"title": "Introduction", "file": f"{part}/index.md"})
        self.assertEqual(opened, {c: f"https://modernmath.com/msc/{c}/" for c in pages.AREA_LAYOUT})

    def test_the_sub_areas_of_such_an_area_are_all_there_and_open_their_pages(self):
        for area in self.areas:
            code = f"{intro_of(area)[:2]}-XX"
            groups = groups_of(area)
            if "url" in area:
                self.assertEqual([(g["title"], g["url"]) for g in groups],
                                 [(pages.class_title(self.tree, c), f"https://modernmath.com/msc/{c}/")
                                  for c in self.tree.children[code]])
                for group, c in zip(groups, self.tree.children[code]):
                    self.assertEqual("children" in group, bool(self.tree.entries_under(c)), c)
            else:
                self.assertFalse([g for g in groups if "url" in g])

    def test_a_sub_area_lists_every_subject_of_msc2020_under_it_in_order(self):
        for area in self.areas:
            for group in groups_of(area):
                sub = group["title"].split()[0]
                subjects = [c for c in self.tree.children[sub] if self.tree.node[c]["rank"] == 3]
                if "children" not in group:  # it only opens its page, which lists them
                    self.assertEqual(self.tree.entries_under(sub), 0)
                    continue
                self.assertEqual([s["title"] for s in group["children"]],
                                 [pages.class_title(self.tree, c) for c in subjects])

    def test_no_title_of_a_subject_of_msc2020_shows_tex(self):
        # mystmd shows the titles of the menu as they are, and check_site.py fails the build
        # on raw TeX; every subject is checked, for the sub-areas that later entries open.
        for code in self.tree.classes:
            if msc.SUBJECT.fullmatch(code):
                title = pages.class_title(self.tree, code)
                self.assertIsNone(check_site.TEX.search(title), title)
                self.assertNotRegex(title, r"\\|``|''")
        self.assertEqual(pages.class_title(self.tree, "46L05"),
                         "46L05 General theory of C*-algebras")
        self.assertEqual(pages.class_title(self.tree, "16Y80"), "16Y80 Γ and fuzzy structures")
        self.assertEqual(pages.class_title(self.tree, "16W55"),
                         "16W55 \u201cSuper\u201d (or \u201cskew\u201d) structure")

    def test_the_titles_of_msc2020_have_typographic_marks_everywhere(self):
        # The pages of the tree, the breadcrumbs, the search, the atlas, and the vaults all
        # take the title of a class from msc.title, and none of them runs TeX on it.
        for code, record in self.tree.classes.items():
            title = msc.title(code, record)
            self.assertEqual(self.tree.title(code), title)
            outside = "".join(msc.MATHS.split(title)[::2])
            self.assertNotRegex(outside, r"``|''|--", code)
        self.assertEqual(self.tree.title("46E35"),
                         "Sobolev spaces and other spaces of \u201csmooth\u201d functions, "
                         "embedding theorems, trace theorems")
        self.assertEqual(self.tree.title("54D25"),
                         "\u201c\\(P\\)-minimal\u201d and \u201c\\(P\\)-closed\u201d spaces")
        self.assertEqual(self.tree.title("54D10"),
                         "Lower separation axioms (\\(T_0\\)\u2013\\(T_3\\), etc.)")

    def test_maths_and_single_primes_stay_as_they_are(self):
        self.assertEqual(msc.typographic("the \\(a--b\\) of ``f'' and C'"),
                         "the \\(a--b\\) of \u201cf\u201d and C'")

    def test_every_entry_is_once_in_the_menu_under_its_primary_code(self):
        seen = []
        for area in self.areas:
            part = intro_of(area).split("/")[0]
            for group in groups_of(area):
                sub = group["title"].split()[0]
                for subject in group.get("children", []):
                    code = subject["title"].split()[0]
                    self.assertTrue(code.startswith(sub[:3]), code)
                    for page in subject.get("children", []):
                        stem = stem_of(page["file"])
                        self.assertEqual(layout.part_of(stem), part)
                        self.assertEqual(self.tree.entries[stem]["primary"], code, stem)
                        seen.append(stem)
        self.assertEqual(sorted(seen), sorted(self.tree.entries))
        self.assertEqual(len(seen), len(set(seen)))

    def test_the_entries_of_a_subject_come_in_the_order_of_part_tex(self):
        order = {s: i for i, s in enumerate(layout.stems())}
        for area in self.areas:
            for group in groups_of(area):
                for subject in group.get("children", []):
                    stems = [stem_of(p["file"]) for p in subject.get("children", [])]
                    self.assertEqual(stems, sorted(stems, key=order.get))

    def test_a_subject_without_entries_links_to_its_page_in_the_tree(self):
        for area in self.areas:
            for group in groups_of(area):
                for subject in group.get("children", []):
                    code = subject["title"].split()[0]
                    if "children" in subject:
                        self.assertTrue(subject["children"])
                        self.assertNotIn("url", subject)
                    else:
                        self.assertEqual(subject["url"], f"https://modernmath.com/msc/{code}/")
                        self.assertEqual(self.tree.entries_under(code), 0)


if __name__ == "__main__":
    unittest.main()
