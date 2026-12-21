"""Tests of formal/tools/formalization_yaml.py, which writes formal/lean/formalization.yaml."""
import sys
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "formal" / "tools"))

import formalization_yaml as fy  # noqa: E402

PROOFS = '''/-! Module docstring: `sorry` here is no sorry. -/
namespace ModernMath

/-- A docstring that says sorry. -/
theorem done : True := by
  -- a sorry in a comment
  /- a block comment /- nested, with sorry -/ still a comment -/
  trivial

theorem open_one : 1 = 1 := by
  sorry

def s : String := "sorry"

end ModernMath
'''


class CodeOnly(unittest.TestCase):
    def test_comments_docstrings_and_strings_are_not_code(self):
        self.assertEqual(fy.sorries(PROOFS), 1)

    def test_sorries_of_one_theorem(self):
        self.assertEqual(fy.theorem_sorries(PROOFS, "ModernMath.done"), 0)
        self.assertEqual(fy.theorem_sorries(PROOFS, "ModernMath.open_one"), 1)

    def test_missing_theorem(self):
        with self.assertRaises(SystemExit):
            fy.theorem_sorries(PROOFS, "ModernMath.absent")


class HandPart(unittest.TestCase):
    def hand(self, **review):
        return yaml.safe_dump({
            "version": fy.VERSION,
            "project": {"name": "n", "authors": ["a"], "license": "Apache-2.0"},
            "automation": {"methods": [{"method": "agent"}]},
            "review": review or {"status": "unchecked"},
        })

    def test_complete(self):
        self.assertEqual(fy.check_hand(self.hand(), reviews=[]), [])

    def test_unchecked_with_a_review(self):
        problems = fy.check_hand(self.hand(), reviews=[{"source": "modernmath"}])
        self.assertTrue(any("unchecked" in p for p in problems))

    def test_required_fields_and_vocabulary(self):
        hand = yaml.safe_load(self.hand())
        del hand["project"]["authors"]
        hand["automation"]["methods"][0]["method"] = "by hand"
        hand["sources"] = []
        problems = fy.check_hand(yaml.safe_dump(hand), reviews=[])
        self.assertTrue(any("project.authors" in p for p in problems))
        self.assertTrue(any("method must be one of" in p for p in problems))
        self.assertTrue(any("sources belongs below the marker" in p for p in problems))


class Rendering(unittest.TestCase):
    def test_strings_that_read_as_numbers_are_quoted(self):
        text = yaml.dump({"msc2020": ["03E15", "46A30"], "tag": "9300", "flag": "no"},
                         Dumper=fy.Dumper, sort_keys=False)
        self.assertIn('- "03E15"', text)
        self.assertIn("- 46A30", text)
        self.assertIn('tag: "9300"', text)
        self.assertIn('flag: "no"', text)

    def test_no_aliases(self):
        shared = ["propext"]
        text = yaml.dump({"a": shared, "b": shared}, Dumper=fy.Dumper)
        self.assertNotIn("&id", text)
        self.assertNotIn("*id", text)

    def test_the_committed_file_is_up_to_date(self):
        text = fy.OUT.read_text(encoding="utf-8")
        hand = text.split(fy.MARKER, 1)[0]
        self.assertEqual(fy.check_hand(hand), [])
        self.assertEqual(fy.render(hand), text)

    def test_main_results_are_the_comparator_theorems(self):
        data = fy.generated()
        decls = [r["declaration"] for r in data["status"]["main_results"]]
        self.assertIn("ModernMath.not_isSmooth_of_isGenericallyErgodic", decls)
        self.assertIn("ModernMath.open_mapping", decls)
        proved = [s["lean"] for s in data["alignment"]["statements"] if s["status"] == "proved"]
        self.assertEqual(sorted(decls), sorted(proved))


if __name__ == "__main__":
    unittest.main()
