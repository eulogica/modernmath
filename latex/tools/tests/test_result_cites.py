"""Tests of postprocess.result_cites, which gives the cited results of the proof trees: their
labels are shown as they are, so no TeX may be left in them.

Run with ``python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'``.
"""
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "latex" / "tools"))  # postprocess adds formal/tools and msc/tools

with mock.patch.object(sys, "argv", ["postprocess.py", "unused"]):
    import postprocess  # noqa: E402


class ResultCites(unittest.TestCase):
    def locators(self, tex):
        return [loc for _, loc in postprocess.result_cites(r"\source{" + tex + "}")]

    def test_section_signs(self):
        self.assertEqual(self.locators(r"\cite[Chapter~X, \S2, no.~5, Theorem~2]{A}"),
                         ["Chapter X, §2, no. 5, Theorem 2"])
        self.assertEqual(self.locators(r"\cite[\S~11.14, after Theorem~3]{A}"), ["§11.14, after Theorem 3"])

    def test_dashes_and_accents(self):
        self.assertEqual(self.locators(r"\cite[Lemmas~1--3, pp.~5--7]{A}"), ["Lemmas 1–3, pp. 5–7"])
        self.assertEqual(self.locators(r"\cite[Proposition~19, Th\'eor\`eme~31]{A}"),
                         ["Proposition 19, Théorème 31"])

    def test_a_locator_needs_one_identifiable_work(self):
        self.assertEqual(postprocess.result_cites(r"\source{\cite[Theorem~1]{A, B}}"), [])
        self.assertEqual(postprocess.result_cites(r"\cite[Theorem~1]{A}"), [])

    def test_explicit_locator_for_each_work(self):
        self.assertEqual(postprocess.result_cites(r"\source{\cite[Theorem~1]{A}; \cite[Theorem~1]{B}}"),
                         [("A", "Theorem 1"), ("B", "Theorem 1")])

    def test_sections_and_pointers_are_left_out(self):
        self.assertEqual(self.locators(r"\cite[\S2]{A}; see also \cite[Theorem~3]{B}"), [])

    def test_no_tex_in_the_labels_of_the_encyclopaedia(self):
        left = sorted({loc for d in postprocess.source_dependencies().values() for _, loc in d["cites"]
                       if any(sign in loc for sign in ("\\", "$", "{", "}", "~", "--"))})
        self.assertEqual(left, [])


if __name__ == "__main__":
    unittest.main()
