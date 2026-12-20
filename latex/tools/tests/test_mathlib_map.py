"""Tests for the folders and files of Mathlib on the classes of MSC2020 (msc/mathlib.yaml,
msc/tools/mathlib.py).

Run with ``python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'``.
"""
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "msc" / "tools"))

import mathlib  # noqa: E402
import pages  # noqa: E402


class MathlibMapTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tree = pages.Tree()
        cls.map = mathlib.read(cls.tree.classes)

    def test_every_area_of_the_map_has_a_folder_and_a_current_list(self):
        for path, text in mathlib.targets(self.map, self.tree.classes):
            self.assertEqual(path.read_text(encoding="utf-8"), text, path)

    def test_the_classes_come_in_the_order_of_msc2020(self):
        codes = list(self.map)
        self.assertEqual(codes, sorted(codes, key=mathlib.sort_key))
        self.assertLess(mathlib.sort_key("13-XX"), mathlib.sort_key("13Axx"))
        self.assertLess(mathlib.sort_key("13Axx"), mathlib.sort_key("13A15"))
        self.assertLess(mathlib.sort_key("13A99"), mathlib.sort_key("13Bxx"))

    def read_text(self, text):
        with mock.patch.object(Path, "read_text", return_value=text):
            return mathlib.read(self.tree.classes)

    def test_a_path_is_not_listed_under_a_class_and_its_ancestor(self):
        with self.assertRaises(SystemExit):
            self.read_text("13-XX:\n  - Mathlib/RingTheory\n13A15:\n  - Mathlib/RingTheory\n")

    def test_codes_and_paths_are_checked(self):
        for text in ("13-01:\n  - Mathlib/RingTheory\n", "13Q99:\n  - Mathlib/RingTheory\n",
                     "13A15:\n  - RingTheory/Ideal\n", "13A15: []\n"):
            with self.assertRaises(SystemExit, msg=text):
                self.read_text(text)

    def test_a_class_page_lists_its_paths_and_those_below_it(self):
        area = next(c for c in self.map if c.endswith("-XX"))
        html = pages.page(self.tree, area, lib=self.map)
        self.assertIn('class="kids mathlib"', html)
        for p in self.map[area]:
            self.assertIn(mathlib.source_url(p), html)
        self.assertNotIn('class="kids mathlib"', pages.page(self.tree, "46Lxx", lib=self.map))


if __name__ == "__main__":
    unittest.main()
