"""Tests of the map of the areas on the front page of the LaTeX site (latex/tools/site_map.py,
myst/widgets/encyclopaedia-map.mjs), which the front page of the MyST site does not show.

Run with ``python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'``.
"""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "latex" / "tools"))

import site_map  # noqa: E402  (latex/tools/site_map.py)

WIDGET = (ROOT / "myst" / "widgets" / "encyclopaedia-map.mjs").read_text(encoding="utf-8")


class FrontMapTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = site_map.map_data(site_map.read(ROOT / "latex"))

    def test_the_widget_holds_no_data(self):
        self.assertIn('const D = model.get("data");', WIDGET)
        self.assertNotIn("DATA", WIDGET)
        self.assertTrue(self.data["nodes"])

    def test_a_page_is_named_by_its_label_and_not_by_the_number_of_its_main_results(self):
        """SECTION 108 · 3 MAIN RESULTS was the old name of Page 18A05.1."""
        self.assertEqual({e["title"]: e["page"] for e in self.data["entries"]}["Categories, objects, and morphisms"],
                         "18A05.1")
        self.assertIn("const pageName = n => `Page ${entries.get(n).page}`;", WIDGET)
        self.assertNotRegex(WIDGET, r"SECTION|MAIN RESULT|Section \$\{|\bmains\}|\} main result")

    def test_the_links_lead_to_the_pages_of_the_latex_site(self):
        for item in self.data["entries"] + self.data["nodes"]:
            self.assertRegex(item["href"], r"^[^/#]+\.html(#|$)")

    def test_the_introductions_of_the_myst_site_do_not_send_the_reader_to_the_map(self):
        for path in [*(ROOT / "myst").glob("*/index.md"), ROOT / "myst" / "index.md", ROOT / "myst" / "guide.md"]:
            self.assertNotRegex(" ".join(path.read_text(encoding="utf-8").split()),
                                r"map on the \[front page\]|areas on a map|% map-of-the-encyclopaedia", str(path))


if __name__ == "__main__":
    unittest.main()
