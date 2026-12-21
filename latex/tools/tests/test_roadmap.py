"""Tests of formal/tools/roadmap.py, which writes ModernMath's entries as roadmaps for Tau
Ceti (LEAN-PLAN.md, "Exporting to Tau Ceti as roadmaps"): the headings of the sections,
the reading of *Needs:* paragraphs, the checks of a roadmap against TauCetiRoadmap's
rules, and the export of entries of 03Exx, which must pass those checks.

  python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'
"""
import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent.parent
sys.path.insert(0, str(ROOT / "formal" / "tools"))

import roadmap  # noqa: E402


def item(label, title="", kind="theorem"):
    return dict(label=label, title=title, kind=kind)


class Headings(unittest.TestCase):
    def test_descriptive_title(self):
        self.assertEqual(roadmap.heading(item("def:g-space", "Polish and Borel $G$-spaces")),
                         "Polish and Borel $G$-spaces")

    def test_names_only(self):
        self.assertEqual(roadmap.heading(item("thm:topological-realisation", "Becker–Kechris")),
                         "Topological realisation (Becker–Kechris)")
        self.assertEqual(roadmap.heading(item("thm:effros", "Effros")), "Effros")
        self.assertEqual(roadmap.heading(item("cor:effros-dichotomy", "Effros")), "Effros dichotomy")

    def test_locator_and_citation(self):
        self.assertEqual(roadmap.heading(item("lem:cc-product", "Lemma 5.6 of {cite}`X2026`"), "cc"),
                         "Product")
        self.assertEqual(roadmap.heading(item("thm:cc-main", "Coset injections, Corollary 7.1 of {cite}`X`"),
                                         "cc"), "Coset injections")

    def test_no_title(self):
        self.assertEqual(roadmap.heading(item("prop:orbit-er-analytic")),
                         "Orbit equivalence relation analytic")


class Needs(unittest.TestCase):
    def test_parse(self):
        self.assertEqual(roadmap.parse_needs("§1.2, Layer 2; Other §3.1, §3.2; Whole; Mathlib `X`."),
                         [(None, ["§1.2", "Layer 2"]), ("Other", ["§3.1", "§3.2"]), ("Whole", [])])
        self.assertEqual(roadmap.parse_needs("Mathlib."), [])


README = """# Roadmap: {name}

**Summary.** Text.

## Conventions

None.

## Layer 1: One

### 1.1 First

**Theorem.** A.

*Needs:* {first}

### 1.2 Second

**Theorem.** B.

*Needs:* {second}

### Dependencies

Mathlib.

## Scope and ownership

All.

## Exact supplier contracts

None beyond Mathlib.

## Provenance

ModernMath.

## References

None.
"""


class Check(unittest.TestCase):
    def problems(self, **roadmaps):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name, (first, second) in roadmaps.items():
                (root / name).mkdir()
                (root / name / "README.md").write_text(
                    README.format(name=name, first=first, second=second), encoding="utf-8")
            return roadmap.check(root)

    def test_clean(self):
        self.assertEqual(self.problems(A=("Mathlib.", "§1.1."), B=("A §1.2.", "§1.1; A Layer 1.")), [])

    def test_missing_section(self):
        found = self.problems(A=("Mathlib.", "§1.3."))
        self.assertTrue(any("§1.3, which does not exist" in p for p in found), found)

    def test_cycle(self):
        found = self.problems(A=("§1.2.", "B §1.1."), B=("A §1.1.", "Mathlib."))
        self.assertTrue(any(p.startswith("a cycle of needs") for p in found), found)

    def test_timeless(self):
        found = self.problems(A=("Mathlib.", "Mathlib. This part is optional."))
        self.assertTrue(any("not timeless" in p for p in found), found)


class Export(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        with contextlib.redirect_stdout(io.StringIO()):
            roadmap.main(["03Exx", "--entries", "vaught-transforms", "borel-reducibility",
                          "--with-dependencies", "--out", cls.tmp.name])
        cls.root = Path(cls.tmp.name) / "SetTheory"

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_layout(self):
        self.assertEqual((self.root / "metadata.toml").read_text(encoding="utf-8"),
                         'topic = "math.LO"\ncore = true\n')
        for name in ("VaughtTransforms", "BorelReducibility", "PolishGroupActions"):
            self.assertTrue((self.root / name / "README.md").exists(), name)
            self.assertFalse((self.root / name / "metadata.toml").exists(), name)

    def test_checks_pass(self):
        self.assertEqual(roadmap.check(self.root), [])

    def test_markdown(self):
        text = (self.root / "VaughtTransforms" / "README.md").read_text(encoding="utf-8")
        for myst in ("{prf:ref}", "{cite}", "{eq}", ":::", "](#sec-"):
            self.assertNotIn(myst, text)
        self.assertIn("## Exact supplier contracts", text)
        self.assertIn("Tau Ceti `Set.vaughtTransform`", text)
        self.assertIn("- [Gao2009] Su Gao, *Invariant descriptive set theory*", text)

    def test_suggested(self):
        text = (self.root / "BorelReducibility" / "Suggested.lean").read_text(encoding="utf-8")
        self.assertIn("import Mathlib\nimport TauCeti.SetTheory.Descriptive.BorelReducibility\n", text)
        self.assertIn("namespace TauCetiRoadmap.SetTheory.BorelReducibility", text)
        self.assertIn("README.md` is the definitive roadmap document", text)
        for gone in ("ModernMath.", "public import", "public section", "\nmodule"):
            self.assertNotIn(gone, text)
        self.assertIn("sorry", text)


class Topics(unittest.TestCase):
    def test_every_strand_has_a_topic(self):
        strands = roadmap.strand_of_stems()
        self.assertEqual(sorted(set(strands) - set(roadmap.TOPIC)), [])


if __name__ == "__main__":
    unittest.main()
