"""Tests of status.kind_of, which reads the flag of a result off the works it cites.

Run with ``python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'``.
"""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "latex" / "tools"))

import status  # noqa: E402

TYPES = {"Book": "book", "Paper": "article", "Preprint": "misc", "Manuscript": "unpublished",
         "StacksProject": "misc"}


class KindOf(unittest.TestCase):
    def kind(self, *keys):
        return status.kind_of(list(keys), TYPES)

    def test_published_works(self):
        self.assertEqual(self.kind("Book", "Paper"), "published")

    def test_a_preprint_beside_a_published_work(self):
        self.assertEqual(self.kind("Book", "Preprint"), "preprint")
        self.assertEqual(self.kind("Manuscript", "Paper"), "preprint")

    def test_the_stacks_project_beside_a_published_work(self):
        self.assertEqual(self.kind("StacksProject", "Book"), "published")
        self.assertEqual(self.kind("Paper", "StacksProject"), "published")

    def test_the_stacks_project_without_a_published_work(self):
        self.assertEqual(self.kind("StacksProject"), "preprint")
        self.assertEqual(self.kind("StacksProject", "Preprint"), "preprint")
        self.assertEqual(self.kind("StacksProject", "Unknown"), "preprint")

    def test_a_preprint_still_decides(self):
        self.assertEqual(self.kind("StacksProject", "Book", "Preprint"), "preprint")

    def test_no_known_work(self):
        self.assertIsNone(self.kind())
        self.assertIsNone(self.kind("Unknown"))

    def test_the_works_of_reference_are_in_the_bibliography(self):
        types = status.bib_types()
        for key in status.REFERENCE_WORKS:
            self.assertIn(types.get(key), status.PREPRINT_TYPES)


if __name__ == "__main__":
    unittest.main()
