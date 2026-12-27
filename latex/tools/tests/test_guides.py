"""Tests for the reading guides of the MSC2020 class pages (msc/guides/).

Run with ``python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'``.
"""
import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "msc" / "tools"))

import pages  # noqa: E402


class GuidesTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tree = pages.Tree()
        cls.guides = cls.tree.guides
        cls.pages = {code: pages.page(cls.tree, code) for code in cls.guides}

    def test_there_is_a_file_for_every_area_with_its_classes_in_the_order_of_msc2020(self):
        order = {code: i for i, code in enumerate(self.tree.node)}
        files = sorted(pages.GUIDES.glob("*.yaml"))
        self.assertEqual([f"{f.stem}-XX" for f in files], self.tree.children[pages.msc.ROOT])
        for file in files:
            codes = re.findall(r"^(\S+):$", file.read_text(encoding="utf-8"), re.M)
            self.assertEqual(codes, [c for c in self.guides if c[:2] == file.stem])
            self.assertEqual(codes, sorted(codes, key=lambda c: (self.tree.path(c)[2:3], len(self.tree.path(c)), order[c])))

    def test_a_guide_keeps_the_classification_of_its_class(self):
        for code, page in self.pages.items():
            for part in ('class="crumbs"', 'class="kids"', 'class="xref"', "BreadcrumbList"):
                self.assertIn(part, page)

    def test_a_sub_area_that_holds_pages_names_at_least_one_of_them(self):
        for code, guide in self.guides.items():
            if self.tree.node[code]["rank"] == 2 and self.tree.entries_under(code):
                linked = {to for text in guide["about"] for _, to in pages.GUIDE_LINK.findall(text)}
                linked |= {e["entry"] for group in guide.get("start", []) for e in group["entries"]}
                self.assertTrue(any(to in self.tree.entries and self.tree.entries[to]["primary"][:3] == code[:3]
                                    for to in linked),
                                f"the guide of {code} in msc/guides/{code[:2]}.yaml names none of its pages: write a new one "
                                '(AGENTS.md, "The pages of areas, sub-areas and subjects")')

    def test_a_guide_gives_the_page_one_title_one_heading_and_links_to_its_entries(self):
        for code, guide in self.guides.items():
            page = self.pages[code]
            self.assertEqual(page.count("<h1"), 1)
            self.assertEqual(page.count('<meta name="description"'), 1)
            self.assertIn(f"<title>{pages.esc(guide['title'])}", page)
            for group in guide.get("start", []):
                for entry in group["entries"]:
                    self.assertIn(f'href="{self.tree.entries[entry["entry"]]["url"]}"', page)
            self.assertNotRegex(page, r"\]\(")


if __name__ == "__main__":
    unittest.main()
