"""Tests of postprocess.mend_formulas, which writes the few formulas that MathJax cannot typeset
as plasTeX leaves them in a form that it can.

Run with ``python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'``.
"""
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "latex" / "tools"))  # postprocess adds formal/tools and msc/tools

import check_site  # noqa: E402

with mock.patch.object(sys, "argv", ["postprocess.py", "unused"]):
    import postprocess  # noqa: E402


class MendFormulas(unittest.TestCase):
    # As plasTeX wrote them on the site of 24 December 2026.
    WRITTEN = {
        "\\substack { 0{\\lt}\\delta \\leq \\alpha \\\\ \\begin{bgroup} -1+\\delta +1\\leq \\gamma \n\n\\end{bgroup}}":
            "\\substack { 0{\\lt}\\delta \\leq \\alpha \\\\  -1+\\delta +1\\leq \\gamma \n\n}",
        "|C+B|.\\qedhere ": "|C+B|. ",
        "\\text{\\quad and\\quad } H_{\\lambda }": "{\\quad \\text{and}\\quad } H_{\\lambda }",
        "\\text{\\quad for every }j\\in \\mathbb {N}": "{\\quad \\text{for every }}j\\in \\mathbb {N}",
        "\\text{,\\qquad that is,\\qquad }\\beta": "{\\text{,}\\qquad \\text{that is,}\\qquad }\\beta",
        "\\text{a filtration as in \\textup{(2)} exists}": "\\text{a filtration as in (2) exists}",
    }

    def test_what_plastex_writes(self):
        for written, mended in self.WRITTEN.items():
            self.assertTrue(check_site.formula_problems(written), written)
            self.assertEqual(postprocess.mend_formulas(written), mended)
            self.assertEqual(check_site.formula_problems(mended), [], mended)

    def test_other_formulas_are_unchanged(self):
        for formula in ("\\substack {a\\\\b}", "\\text{for every }x\\quad y", "\\text{if $x\\quad y$ holds}",
                        "\\text{the preceding stage}", "\\{ \\text{no {inner} group}\\} ",
                        "\\begin{bmatrix} 1\\end{bmatrix}"):
            self.assertEqual(postprocess.mend_formulas(formula), formula)


if __name__ == "__main__":
    unittest.main()
