"""Tests of postprocess.breakable, which lets the long Lean names and file paths in the
tables of the Formalisation page wrap at their parts instead of anywhere.

Run with ``python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'``.
"""
import sys
import unittest
from pathlib import Path
from unittest import mock

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "latex" / "tools"))  # postprocess adds formal/tools and msc/tools

with mock.patch.object(sys, "argv", ["postprocess.py", "unused"]):
    import postprocess  # noqa: E402


class Breakable(unittest.TestCase):
    def test_a_break_after_each_part(self):
        self.assertEqual(postprocess.breakable("ModernMath.open_mapping", "."),
                         "ModernMath.<wbr>open_mapping")
        self.assertEqual(postprocess.breakable("Proofs/FunctionalAnalysis/BairePrinciples.lean", "/"),
                         "Proofs/<wbr>FunctionalAnalysis/<wbr>BairePrinciples.lean")

    def test_no_break_in_a_name_of_one_part(self):
        self.assertEqual(postprocess.breakable("PolishSpace", "."), "PolishSpace")

    def test_escapes_the_parts(self):
        self.assertEqual(postprocess.breakable("a<b.c&d", "."), "a&lt;b.<wbr>c&amp;d")

    def test_the_text_is_unchanged(self):
        # A reader who copies the name gets it whole: <wbr> adds no character.
        name = "FirstOrder.Language.Theory.CompleteType.typesWith_eq_univ_of_mem_onTheory_lhomWithConstants"
        code = BeautifulSoup(f"<code>{postprocess.breakable(name, '.')}</code>", "html.parser").code
        self.assertEqual(code.get_text(), name)
        self.assertEqual(len(code.find_all("wbr")), name.count("."))


if __name__ == "__main__":
    unittest.main()
