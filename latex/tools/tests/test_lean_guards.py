"""Tests of what formal/tools/check.py asks of ModernMath's Lean library: the rules on
options, metaprogramming and imports (formal/tools/lean_guards.py), and equal pins.

  python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'
"""
import json
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent.parent
sys.path.insert(0, str(ROOT / "formal" / "tools"))

import check  # noqa: E402
import formal  # noqa: E402
import lean_guards  # noqa: E402

PAGE = "Proofs/Area/Page.lean"


def lines(text, name=PAGE):
    return [line for line, _ in lean_guards.file_problems(name, text)]


class Tokens(unittest.TestCase):
    def test_each_forbidden_token_is_found_on_its_line(self):
        for word in lean_guards.FORBIDDEN:
            with self.subTest(word=word):
                self.assertEqual(lines(f"module\n\n{word} foo\n"), [3])

    def test_an_option_for_one_declaration_and_a_nolint_are_found(self):
        self.assertEqual(lines("set_option maxHeartbeats 0 in\ntheorem a : True := trivial"), [1])
        self.assertEqual(lines("@[simp, nolint simpNF] theorem a : True := trivial"), [1])

    def test_words_that_contain_a_token_are_names(self):
        self.assertEqual(lines("def metadata := 1\ndef x.meta := 1\ndef axiom' := 1\n"
                               "def is_unsafe := 1\ndef elab₁ := 1\n"), [])

    def test_comments_and_strings_do_not_count(self):
        self.assertEqual(lines('/- set_option /- nested -/ axiom -/\n-- unsafe\n'
                               'def s := "axiom \\" meta"\ndef r := r#"a " meta"#\n'), [])

    def test_code_after_a_comment_or_a_string_counts(self):
        self.assertEqual(lines('/- a /- b -/ c -/ axiom x : False'), [1])
        self.assertEqual(lines('def s := "a\\\\"\naxiom x : False'), [2])
        self.assertEqual(lines("def c := '\"'\naxiom x : False"), [2])
        self.assertEqual(lines('theorem a\' : b\' = "c" := d\naxiom x : False'), [2])

    def test_a_macro_must_be_local(self):
        self.assertEqual(lines('local macro "x" : tactic => `(tactic| simp)'), [])
        self.assertEqual(lines('macro "x" : tactic => `(tactic| simp)'), [1])
        self.assertEqual(lines("macro_rules | `(x) => `(y)"), [1])


class Imports(unittest.TestCase):
    def refused(self, module, folder="Proofs", how="public import"):
        return bool(lines(f"module\n\n{how} {module}\n", f"{folder}/Area/Page.lean"))

    def test_modules_of_mathlib_and_tau_ceti_are_allowed(self):
        self.assertFalse(self.refused("Mathlib.Topology.Basic"))
        self.assertFalse(self.refused("Mathlib.Tactic.Ring", how="import"))
        self.assertFalse(self.refused("TauCeti.SetTheory.Descriptive.BorelReducibility"))
        self.assertFalse(self.refused("Mathlib.Leaning.Basic"))

    def test_whole_libraries_and_programs_are_not(self):
        for module in ("Mathlib", "Mathlib.Tactic", "TauCeti", "Lean", "Lean.Elab.Command",
                       "Lake", "Mathlib.Lean.Expr"):
            with self.subTest(module=module):
                self.assertTrue(self.refused(module))
        self.assertTrue(self.refused("Mathlib.Topology.Basic", how="meta import"))

    def test_statements_and_proofs_do_not_import_each_other(self):
        for folder, module, refused in (
                ("Proofs", "Statements", True), ("Statements", "Proofs", True),
                ("Defs", "Proofs", True), ("Proofs", "Defs", False),
                ("Proofs", "Proofs", False), ("Statements", "Defs", False),
                ("ForMathlib", "Defs", True), ("ForMathlib", "ForMathlib", False)):
            with self.subTest(folder=folder, module=module):
                self.assertEqual(self.refused(f"ModernMath.{module}.Area.Other", folder), refused)
        self.assertTrue(self.refused("TauCeti.Order.Basic", "ForMathlib"))


class Library(unittest.TestCase):
    def test_the_library_keeps_the_rules(self):
        self.assertEqual(lean_guards.problems(), [])
        self.assertTrue(list((lean_guards.LEAN / "ModernMath").rglob("*.lean")))


class Pins(unittest.TestCase):
    SOURCES = {"mathlib": {"commit": "m1", "lean": "v1"}, "tauceti": {"commit": "t1"}}

    def problems(self, lakefile=("m1", "t1"), manifest=("m1", "t1"), toolchain="v1"):
        with tempfile.TemporaryDirectory() as d:
            lean = Path(d)
            (lean / "lakefile.toml").write_text("".join(
                f'[[require]]\nname = "{n}"\nrev = "{r}"\n'
                for n, r in zip(("mathlib", "TauCeti"), lakefile)), encoding="utf-8")
            (lean / "lake-manifest.json").write_text(json.dumps({"packages": [
                {"name": n, "rev": r} for n, r in zip(("mathlib", "TauCeti"), manifest)]}),
                encoding="utf-8")
            (lean / "lean-toolchain").write_text(toolchain + "\n", encoding="utf-8")
            return check.pin_problems(self.SOURCES, lean)

    def test_equal_pins_pass(self):
        self.assertEqual(self.problems(), [])

    def test_each_other_pin_is_found(self):
        for found, name in ((self.problems(lakefile=("m2", "t1")), "lakefile.toml"),
                            (self.problems(manifest=("m1", "t2")), "lake-manifest.json"),
                            (self.problems(manifest=("m1",)), "lake-manifest.json"),
                            (self.problems(toolchain="v2"), "lean-toolchain")):
            with self.subTest(name=name):
                self.assertEqual(len(found), 1)
                self.assertIn(name, found[0])

    def test_the_repository_has_equal_pins(self):
        self.assertEqual(check.pin_problems(formal.sources()), [])


if __name__ == "__main__":
    unittest.main()
