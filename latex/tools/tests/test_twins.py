"""Tests of the comparison of the two versions of a page (myst/tools/site_map.py):
check_statements() and check_proofs(), in both directions.

Run with ``python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'``.
"""
import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "latex" / "tools"))
spec = importlib.util.spec_from_file_location("myst_site_map", ROOT / "myst" / "tools" / "site_map.py")
twins = importlib.util.module_from_spec(spec)
spec.loader.exec_module(twins)

STEM = "01-area/02-entry"


def statement(kind, label):
    return f":::{{prf:{kind}}} Title\n:label: {label}\nText.\n:::\n"


def proof(text="Clear."):
    return f":::{{prf:proof}}\n{text}\n:::\n"


A, B = statement("theorem", "thm-a"), statement("lemma", "lem-b")


class Twins(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "02-entry.md"
        self.ctx = SimpleNamespace(
            st={"thm:a": dict(kind="theorem", label="thm:a", file=STEM),
                "lem:b": dict(kind="lemma", label="lem:b", file=STEM),
                "lem:c": dict(kind="lemma", label="lem:c", file="01-area/03-other")},
            proofs={STEM: [("thm:a", "proof-thm-a", None, True, 0), ("lem:b", "proof-lem-b", None, True, 1)]})
        stem_of = twins.layout.stem_of_myst
        twins.layout.stem_of_myst = lambda path: STEM
        self.addCleanup(setattr, twins.layout, "stem_of_myst", stem_of)

    def problems(self, *blocks):
        self.path.write_text("\n".join(blocks), encoding="utf-8")
        return twins.check_statements(self.path, self.ctx) + twins.check_proofs(self.path, self.ctx)

    def test_twins(self):
        self.assertEqual(self.problems(A, proof(), B, proof("By {prf:ref}`thm-a`, all is clear.")), [])

    def test_an_extra_proof_at_the_end(self):
        """The LaTeX proofs are used up before it, so nothing else would report it."""
        self.assertEqual(self.problems(A, proof(), B, proof(), proof()), [f"{STEM}: 3 MyST proofs, 2 LaTeX proofs"])

    def test_an_extra_proof_in_the_middle(self):
        self.assertEqual(len(self.problems(A, proof(), proof(), B, proof())), 2)

    def test_a_missing_proof(self):
        self.assertIn(f"{STEM}: 1 MyST proofs, 2 LaTeX proofs", self.problems(A, proof(), B))

    def test_swapped_proofs(self):
        pa, pb = proof("*Proof of {prf:ref}`thm-a`.* Clear."), proof("*Proof of {prf:ref}`Lemma 1 <lem-b>`.* Clear.")
        self.assertEqual(self.problems(A, B, pa, pb), [])
        self.assertEqual(len(self.problems(A, B, pb, pa)), 2)
        # Each stands under a statement, but under the wrong one.
        self.assertEqual(len(self.problems(A, pb, B, pa)), 2)

    def test_a_statement_that_one_version_lacks(self):
        self.assertIn(f"{STEM}: lemma lem:b only in LaTeX", self.problems(A, proof(), proof()))
        extra = statement("remark", "rem-c")
        self.assertEqual(self.problems(A, proof(), B, proof(), extra), [f"{STEM}: remark rem:c only in MyST"])

    def test_a_change_of_kind(self):
        found = self.problems(statement("proposition", "thm-a"), proof(), B, proof())
        self.assertEqual(found, [f"{STEM}: proposition thm:a only in MyST", f"{STEM}: theorem thm:a only in LaTeX"])

    def test_a_change_of_order(self):
        self.assertIn(f"{STEM}: lem:b stands where LaTeX has thm:a", self.problems(B, proof(), A, proof()))


if __name__ == "__main__":
    unittest.main()
