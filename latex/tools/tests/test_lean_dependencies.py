"""The list of what the linked Lean declarations rest on has a title and a fold of its own on
the tag pages (formal.lean_dependencies_html), apart from the dependencies of the statement."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT / "latex" / "tools"), str(ROOT / "formal" / "tools")]
import formal  # noqa: E402


class LeanDependenciesTest(unittest.TestCase):
    def test_folded_counted_and_marked(self):
        out = formal.lean_dependencies_html([("tag/93K3.html", "Theorem 1 (A & B)", True),
                                             ("tag/93G3.html", "Definition 2", False)])
        self.assertTrue(out.startswith("<details"))
        self.assertNotIn("<details open", out)
        self.assertIn("<summary>Dependencies of the linked Lean declarations (2)</summary>", out)
        self.assertIn("A &amp; B)</a>, ", out)
        self.assertEqual(out.count("</a> (not used here)"), 1)
        self.assertNotIn("its proof", out)

    def test_nothing_is_said_of_marks_that_are_not_there(self):
        self.assertNotIn("not used here", formal.lean_dependencies_html([("tag/9300.html", "T", True)]))


if __name__ == "__main__":
    unittest.main()
