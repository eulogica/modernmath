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

import layout  # noqa: E402  (latex/tools/layout.py)
import pages  # noqa: E402  (msc/tools/pages.py)

spec = importlib.util.spec_from_file_location("myst_site_map", ROOT / "myst" / "tools" / "site_map.py")
myst_site_map = importlib.util.module_from_spec(spec)
spec.loader.exec_module(myst_site_map)

YML = (ROOT / "myst" / "myst.yml").read_text(encoding="utf-8")


def stem_of(file):
    return layout.stem_of_myst(ROOT / "myst" / file)


class MenuTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tree = pages.Tree()
        cls.text = myst_site_map.menu(YML, cls.tree)
        cls.toc = yaml.safe_load(cls.text)["project"]["toc"]
        cls.areas = [a for a in cls.toc if a["file"].endswith("/index.md")]

    def test_the_menu_is_written_once_and_keeps_the_rest_of_the_file(self):
        self.assertIsNone(myst_site_map.menu(self.text, self.tree))
        start, end = YML.index("  toc:\n"), YML.index("  exclude:\n")
        self.assertTrue(self.text.startswith(YML[:start]))
        self.assertTrue(self.text.endswith(YML[end:]))
        self.assertEqual([a["file"] for a in self.toc[:2]], ["index.md", "guide.md"])

    def test_the_areas_come_in_the_order_of_the_document(self):
        intros = [s for s in layout.stems() if layout.is_intro(s) and s != layout.FRONT]
        self.assertEqual([a["file"] for a in self.areas],
                         [layout.myst_rel(s)[len("myst/"):] for s in intros])

    def test_a_sub_area_lists_every_subject_of_msc2020_under_it_in_order(self):
        for area in self.areas:
            for group in area.get("children", []):
                sub = group["title"].split()[0]
                subjects = [c for c in self.tree.children[sub] if self.tree.node[c]["rank"] == 3]
                self.assertEqual([s["title"] for s in group["children"]],
                                 [f"{c} {self.tree.title(c)}" for c in subjects])

    def test_every_entry_is_once_in_the_menu_under_its_primary_code(self):
        seen = []
        for area in self.areas:
            part = area["file"].split("/")[0]
            for group in area.get("children", []):
                sub = group["title"].split()[0]
                for subject in group["children"]:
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
            for group in area.get("children", []):
                for subject in group["children"]:
                    stems = [stem_of(p["file"]) for p in subject.get("children", [])]
                    self.assertEqual(stems, sorted(stems, key=order.get))

    def test_a_subject_without_entries_links_to_its_page_in_the_tree(self):
        for area in self.areas:
            for group in area.get("children", []):
                for subject in group["children"]:
                    code = subject["title"].split()[0]
                    if "children" in subject:
                        self.assertTrue(subject["children"])
                        self.assertNotIn("url", subject)
                    else:
                        self.assertEqual(subject["url"], f"https://modernmath.com/msc/{code}/")
                        self.assertEqual(self.tree.entries_under(code), 0)


if __name__ == "__main__":
    unittest.main()
