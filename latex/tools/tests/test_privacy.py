"""Tests of the privacy notice (latex/tools/privacy.html): every view links to it, and it says who
is responsible and who the editor is.

Run with ``python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'``.
"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


class Privacy(unittest.TestCase):
    def test_every_view_links_to_the_notice(self):
        for f in ("latex/tools/search.html", "latex/tools/atlas.html", "latex/tools/depgraph.html", "latex/tools/depgraph.py",
                  "latex/tools/proof_tree_page.py", "latex/tools/postprocess.py", "latex/tools/legacy_pages.py",
                  "msc/tools/pages.py", "msc/tools/viewer.html", "myst/myst.yml", "tools/logibot/privacy.html"):
            with self.subTest(file=f):
                self.assertIn("/privacy/", read(f))

    def test_the_notices_name_the_controller_and_the_editor(self):
        for f in ("latex/tools/privacy.html", "tools/logibot/privacy.html"):
            with self.subTest(file=f):
                self.assertIn("Martino Lupini", read(f))
                self.assertIn("The editor of ModernMath is LogicArtificialis.", read(f))

    def test_the_words_of_a_search_stay_in_the_browser(self):
        """A browser sends the server what stands after "?" in an address, not what stands after "#"."""
        for f in ("latex/tools/search.js", "tools/logibot/page.html"):
            with self.subTest(file=f):
                self.assertNotIn("?q=", read(f))
                self.assertIn("#q=", read(f))

    def test_a_search_box_sends_nothing_before_its_script_runs(self):
        """A browser sends the fields of a form that have a name, and these have none."""
        for f in ("latex/tools/depgraph.py", "latex/tools/postprocess.py", "latex/tools/proof_tree_page.py",
                  "latex/tools/search.html", "latex/tools/search.js", "msc/tools/pages.py", "myst/widgets/search-box.mjs"):
            with self.subTest(file=f):
                boxes = re.findall(r'<input type="search"[^>]*', read(f))
                self.assertTrue(boxes)
                self.assertFalse([b for b in boxes if " name=" in b])


if __name__ == "__main__":
    unittest.main()
