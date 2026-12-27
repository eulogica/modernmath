"""Tests for the reading guides of the MSC2020 class pages (msc/guides.yaml).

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
        cls.guides = pages.guides(cls.tree)

    def test_a_guide_keeps_the_classification_of_its_class(self):
        for code, guide in self.guides.items():
            without, guided = pages.page(self.tree, code), pages.page(self.tree, code, guide)
            for part in ('class="crumbs"', 'class="kids"', 'class="xref"', "BreadcrumbList"):
                self.assertIn(part, guided)
            missing = set(re.findall(r'href="([^"]+)"', without)) - set(re.findall(r'href="([^"]+)"', guided))
            self.assertEqual(missing, set())

    def test_a_guide_gives_the_page_one_title_one_heading_and_links_to_its_entries(self):
        for code, guide in self.guides.items():
            page = pages.page(self.tree, code, guide)
            self.assertEqual(page.count("<h1"), 1)
            self.assertEqual(page.count('<meta name="description"'), 1)
            self.assertIn(f"<title>{pages.esc(guide['title'])}", page)
            for group in guide.get("start", []):
                for entry in group["entries"]:
                    self.assertIn(f'href="{self.tree.entries[entry["entry"]]["url"]}"', page)
            self.assertNotRegex(page, r"\]\(")


if __name__ == "__main__":
    unittest.main()
