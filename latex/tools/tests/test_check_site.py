"""Tests of latex/tools/check_site.py, which reads the built site as readers see it.

Run with ``python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'``.
"""
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "latex" / "tools"))

import check_site  # noqa: E402


class CheckSite(unittest.TestCase):
    def problems(self, body):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "page.html"
            path.write_text(f"<html><head><title>Page</title></head><body>{body}</body></html>",
                            encoding="utf-8")
            return check_site.problems(path)

    def test_unresolved_reference(self):
        found = self.problems("<p>as shown in Sections ?? and ??.</p>")
        self.assertEqual(len(found), 1)
        self.assertTrue(found[0].startswith("unresolved reference"), found)

    def test_resolved_reference_question_and_code(self):
        self.assertEqual(self.problems(
            '<p>By Section <a href="#a">46L40.5.1.2</a>, is it closed? <code>a ?? b</code></p>'
            "<script>const c = a ?? b;</script>"), [])

    def test_raw_tex(self):
        self.assertEqual(len(self.problems("<p>a stray \\label{sec:a}</p>")), 1)


class SectionNumbers(unittest.TestCase):
    def test_website_numbers_sections_as_the_pdf(self):
        """The class of the PDF numbers sections to depth 3; plasTeX must do the same."""
        self.assertIn("--sec-num-depth=3", (ROOT / "latex" / "build.sh").read_text(encoding="utf-8"))
        self.assertNotIn("secnumdepth", (ROOT / "latex" / "modernmath.tex").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
