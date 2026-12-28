"""Tests of how the formal tools match the names of formal/links/ with the names that Lean
prints (formal.name_parts, lean_data.respeller, and two checks of formal/tools/check.py).

Lean reads `A.«structure»` and `A.structure` as one name, and prints it without the quotes;
`A.«b.c»`, whose last component is `b.c`, is another name than `A.b.c`, and Lean prints it
with the quotes.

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


class NameParts(unittest.TestCase):
    def test_as_lean_reads_them(self):
        self.assertEqual(formal.name_parts("Foo.bar"), ("Foo", "bar"))
        self.assertEqual(formal.name_parts("A.«structure»"), formal.name_parts("A.structure"))
        self.assertEqual(formal.name_parts("«x y».z"), ("x y", "z"))

    def test_a_quoted_dot_is_one_component(self):
        self.assertEqual(formal.name_parts("A.«b.c»"), ("A", "b.c"))
        self.assertEqual(formal.name_parts("A.b.c"), ("A", "b", "c"))
        self.assertNotEqual(formal.name_parts("A.«b.c»"), formal.name_parts("A.b.c"))

    def test_an_unclosed_quote_is_kept(self):
        self.assertEqual(formal.name_parts("A.«b"), ("A", "«b"))


class Respeller(unittest.TestCase):
    def test_lean_names_are_filed_under_the_spelling_of_the_links(self):
        respell = lean_data.respeller(["FirstOrder.Language.Ultraproduct.«structure»", "Foo.bar"])
        self.assertEqual(respell("FirstOrder.Language.Ultraproduct.structure"),
                         "FirstOrder.Language.Ultraproduct.«structure»")
        self.assertEqual(respell("Foo.bar"), "Foo.bar")
        self.assertEqual(respell("Not.linked"), "Not.linked")

    def test_a_quoted_dot_and_two_dots_stay_apart(self):
        respell = lean_data.respeller(["A.«b.c»", "A.b.c"])
        self.assertEqual(respell("A.«b.c»"), "A.«b.c»")
        self.assertEqual(respell("A.b.c"), "A.b.c")

    def test_one_name_spelt_two_ways_gets_one_spelling_every_time(self):
        for decls in (["A.«end»", "A.end"], ["A.end", "A.«end»"]):
            self.assertEqual(lean_data.respeller(decls)("A.end"), "A.end")

    def test_the_links_of_the_repository_are_filed_as_they_are_spelt(self):
        for source in lean_data.SOURCES:
            decls = lean_data.linked(source)
            respell = lean_data.respeller(decls)
            self.assertEqual([d for d in decls if respell(d) != d], [], source)


class Checks(unittest.TestCase):
    def test_a_record_of_the_lean_extraction_alone_is_not_located(self):
        self.assertFalse(check.located(None))
        self.assertFalse(check.located({"lean_kind": "theorem", "axioms": []}))
        self.assertTrue(check.located({"file": "Mathlib/Order/Heyting/Basic.lean", "line": 1}))

    def test_one_name_spelt_two_ways_is_reported(self):
        links = {"thm:a": [{"source": "mathlib", "decls": ["A.«end»"]}],
                 "thm:b": [{"source": "mathlib", "decls": ["A.end", "A.«b.c»", "A.b.c"]}]}
        problems = check.spelling_problems(links)
        self.assertEqual(len(problems), 1)
        self.assertIn("A.end, A.«end»", problems[0])

    def test_the_links_of_the_repository_spell_each_name_in_one_way(self):
        self.assertEqual(check.spelling_problems(formal.links()), [])


if __name__ == "__main__":
    unittest.main()
