"""Tests of latex/tools/legacy_pages.py: the anchors that leave a page when its entry
is split (legacy/split-pages.tsv).

Run with ``python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'``.
"""
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "latex" / "tools"))

import legacy_pages  # noqa: E402

PAGE = '<html><head><title>Old</title></head><body><p id="kept">x</p></body></html>'


class SplitPages(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        base = Path(self.tmp.name)
        self.root, self.site = base / "repo", base / "site"
        (self.root / "legacy").mkdir(parents=True)
        (self.root / "legacy" / "split-pages.tsv").write_text(
            "# comment\n/area/old\t/area/new\n/latex/sec-old.html\t/latex/sec-new.html\n"
            "/area/gone\t/area/new\n", encoding="utf-8", newline="\n")
        for path in ("area/old/index.html", "latex/sec-old.html"):
            (self.site / path).parent.mkdir(parents=True, exist_ok=True)
            (self.site / path).write_text(PAGE, encoding="utf-8", newline="\n")

    def tearDown(self):
        self.tmp.cleanup()

    def run_it(self):
        with mock.patch.object(legacy_pages, "ROOT", self.root):
            return legacy_pages.split_pages(self.site)

    def test_the_old_pages_send_missing_anchors_on(self):
        self.assertEqual(self.run_it(), 2)
        myst = (self.site / "area/old/index.html").read_text(encoding="utf-8")
        latex = (self.site / "latex/sec-old.html").read_text(encoding="utf-8")
        self.assertIn('location.replace("/area/new/"+location.hash)', myst)
        self.assertIn('location.replace("/latex/sec-new.html"+location.hash)', latex)
        # in the head, and the body is untouched, so the page still hydrates
        self.assertLess(myst.index("<script>"), myst.index("</head>"))
        self.assertTrue(myst.endswith('<body><p id="kept">x</p></body></html>'))
        self.assertFalse((self.site / "area/gone").exists())

    def test_running_twice_adds_the_script_once(self):
        self.run_it()
        self.assertEqual(self.run_it(), 0)
        self.assertEqual((self.site / "area/old/index.html").read_text(encoding="utf-8").count("<script>"), 1)


if __name__ == "__main__":
    unittest.main()
