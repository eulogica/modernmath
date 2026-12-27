"""Tests that ModernMath keeps no copy of the code of Mathlib or Tau Ceti: what
formal/tools/check.py refuses in formal/data/, and how formal/tools/locate.py reads
Mathlib's lists of theorems from its checkout instead of from a copy.

  python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'
"""
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent.parent
sys.path.insert(0, str(ROOT / "formal" / "tools"))

import check  # noqa: E402
import formal  # noqa: E402
import lean_data  # noqa: E402
import locate  # noqa: E402

PLACE = dict(file="Mathlib/A.lean", module="Mathlib.A", line=3, start=1, end=5, kind="theorem",
             lean_kind="theorem", axioms=["propext"], uses=[], uses_linked=[])


def problems(source, **extra):
    return check.copy_problems({source: dict(commit="c", declarations={"A.b": dict(PLACE, **extra)})})


class NoCopies(unittest.TestCase):
    def test_places_axioms_and_dependencies_are_allowed(self):
        self.assertEqual(problems("mathlib"), [])

    def test_each_kind_of_copy_is_refused_for_every_library(self):
        for source in ("mathlib", "tauceti"):
            for field in ("code", "statement", "doc", "signature", "copyright", "authors"):
                with self.subTest(source=source, field=field):
                    found = problems(source, **{field: "x"})
                    self.assertEqual(len(found), 1)
                    self.assertIn(field, found[0])

    def test_the_repository_holds_no_copy(self):
        self.assertEqual(check.copy_problems(formal.data()), [])

    def test_the_lean_extraction_keeps_no_copy(self):
        self.assertFalse(set(lean_data.FIELDS) & check.COPIED)


class Lists(unittest.TestCase):
    def test_entries_name_their_declarations(self):
        texts = {"100": "1:\n  title: One\n  decl: A.b\n2:\n  title: Two\n  decls:\n    - A.b\n    - A.c\n",
                 "1000": "Q1:\n  title: No declaration\nQ2:\n"}
        self.assertEqual(locate.list_entries(texts),
                         {"A.b": [["100", "1", "One"], ["100", "2", "Two"]], "A.c": [["100", "2", "Two"]]})


if __name__ == "__main__":
    unittest.main()
