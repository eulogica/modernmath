"""Tests of how formal/tools/formal.py joins the records of a declaration that two tools
spell differently. locate.py files a declaration under its name as written in the
library's source, which formal/links/ uses too (`FirstOrder.Language.Ultraproduct.«structure»`);
the Lean extraction files it under the name as Lean prints it, without the quotes around a
keyword (`FirstOrder.Language.Ultraproduct.structure`). Lean reads both as the same name,
while `A.«b.c»` (two components) and `A.b.c` (three) are different names. The expected
components below are those that Lean 4.37.0-rc1 gives (`String.toName`), except for a «
that is never closed, which Lean does not read as a name.

  python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'
"""
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent.parent
sys.path.insert(0, str(ROOT / "formal" / "tools"))

import formal  # noqa: E402
import check  # noqa: E402

QUOTED = "FirstOrder.Language.Ultraproduct.«structure»"
PRINTED = "FirstOrder.Language.Ultraproduct.structure"


def located(*names):
    """A document of formal/data as locate.py writes it."""
    return dict(source="mathlib", commit="c", declarations={
        n: dict(file="Mathlib/X.lean", line=1, code=f"-- {n}") for n in names})


def extracted(decls):
    """A document of formal/data as the Lean extraction writes it."""
    return dict(source="mathlib", commit="c", declarations={
        n: dict(signature=f"sig {n}", axioms=["propext"], uses_linked=u) for n, u in decls.items()})


class NameParts(unittest.TestCase):
    def test_as_lean_reads_them(self):
        self.assertEqual(formal.name_parts(QUOTED), ("FirstOrder", "Language", "Ultraproduct", "structure"))
        self.assertEqual(formal.name_parts(PRINTED), formal.name_parts(QUOTED))
        self.assertEqual(formal.name_parts("Order.Frame.ofMinimalAxioms"), ("Order", "Frame", "ofMinimalAxioms"))
        self.assertEqual(formal.name_parts("Foo.«def»"), ("Foo", "def"))
        self.assertEqual(formal.name_parts("Foo.«end».bar"), ("Foo", "end", "bar"))
        self.assertEqual(formal.name_parts("A.«b.c»"), ("A", "b.c"))
        self.assertEqual(formal.name_parts("A.b.c"), ("A", "b", "c"))
        self.assertEqual(formal.name_parts("«x y».z"), ("x y", "z"))

    def test_quoted_dot_is_one_component(self):
        self.assertNotEqual(formal.name_parts("A.«b.c»"), formal.name_parts("A.b.c"))
        self.assertNotEqual(formal.name_parts("A.«b.c»"), formal.name_parts("A.«b».c"))
        self.assertEqual(formal.name_parts("A.«b».c"), formal.name_parts("A.b.c"))

    def test_unclosed_quote_kept(self):
        self.assertEqual(formal.name_parts("A.«b"), ("A", "«b"))


class Merge(unittest.TestCase):
    def test_quoted_keyword_joined_under_source_spelling(self):
        # The mismatch of PR #227: Lean found the declaration, but the literal join kept its
        # signature apart from its location.
        for docs in ([located(QUOTED), extracted({PRINTED: []})],
                     [extracted({PRINTED: []}), located(QUOTED)]):  # mathlib-lean.json sorts first
            decls = formal.merge(docs, {"mathlib": {QUOTED}})["mathlib"]["declarations"]
            self.assertEqual(list(decls), [QUOTED])
            self.assertEqual(decls[QUOTED]["file"], "Mathlib/X.lean")
            self.assertEqual(decls[QUOTED]["signature"], f"sig {PRINTED}")

    def test_ordinary_dotted_names_unchanged(self):
        names = ["Order.Frame.ofMinimalAxioms", "Heyting.Regular.gi", "inf_sSup_eq"]
        decls = formal.merge([located(*names), extracted({n: [] for n in names})],
                             {"mathlib": set(names)})["mathlib"]["declarations"]
        self.assertEqual(sorted(decls), sorted(names))
        for n in names:
            self.assertEqual(set(decls[n]), {"file", "line", "code", "signature", "axioms", "uses_linked"})

    def test_escaped_keyword(self):
        decls = formal.merge([located("Foo.«def»"), extracted({"Foo.def": []})],
                             {"mathlib": {"Foo.«def»"}})["mathlib"]["declarations"]
        self.assertEqual(list(decls), ["Foo.«def»"])
        self.assertIn("signature", decls["Foo.«def»"])

    def test_distinct_quoted_identifiers_stay_apart(self):
        docs = [located("A.«b.c»", "A.b.c"), extracted({"A.«b.c»": [], "A.b.c": []})]
        decls = formal.merge(docs, {"mathlib": {"A.«b.c»", "A.b.c"}})["mathlib"]["declarations"]
        self.assertEqual(sorted(decls), ["A.b.c", "A.«b.c»"])
        self.assertEqual(decls["A.«b.c»"]["signature"], "sig A.«b.c»")
        self.assertEqual(decls["A.b.c"]["signature"], "sig A.b.c")
        # Only one of them linked: the other is not taken for it.
        decls = formal.merge([located("A.«b.c»"), extracted({"A.b.c": []})],
                             {"mathlib": {"A.«b.c»"}})["mathlib"]["declarations"]
        self.assertEqual(sorted(decls), ["A.b.c", "A.«b.c»"])
        self.assertNotIn("signature", decls["A.«b.c»"])

    def test_uses_linked_spelt_as_links(self):
        docs = [located(QUOTED, "Filter.Product"),
                extracted({PRINTED: [], "Filter.Product": [], "Other": [PRINTED, "Filter.Product"]})]
        decls = formal.merge(docs, {"mathlib": {QUOTED, "Filter.Product", "Other"}})["mathlib"]["declarations"]
        self.assertEqual(decls["Other"]["uses_linked"], [QUOTED, "Filter.Product"])

    def test_dependency_reaches_the_linked_statement(self):
        # Formal.lean_uses names the statements whose formalisations a link depends on, through
        # the uses_linked of the Lean extraction: it must find the statement linked to the
        # quoted spelling.
        f = formal.Formal.__new__(formal.Formal)
        f.links = {"thm:a": [dict(source="mathlib", decls=[QUOTED])],
                   "thm:b": [dict(source="mathlib", decls=["Other"])]}
        f.data = formal.merge([located(QUOTED, "Other"), extracted({PRINTED: [], "Other": [PRINTED]})],
                              {"mathlib": {QUOTED, "Other"}})
        self.assertEqual(f.lean_uses(f.links["thm:b"][0]), ["thm:a"])


class OneNameTwoSpellings(unittest.TestCase):
    def test_merge_chooses_the_same_spelling_every_time(self):
        # Which spelling a set yields first depends on PYTHONHASHSEED; the choice must not.
        spellings = {"mathlib": {"Foo.«def»", "Foo.def"}}
        out = formal.merge([extracted({"Foo.def": []})], spellings)["mathlib"]["declarations"]
        self.assertEqual(list(out), ["Foo.def"])

    def test_check_reports_two_spellings_of_one_name(self):
        def link(*decls):
            return [dict(source="mathlib", part="p", decls=list(decls))]
        self.assertEqual(len(check.spelling_problems({"x:a": link("Foo.«def»"), "x:b": link("Foo.def")})), 1)
        self.assertEqual(check.spelling_problems({"x:a": link("A.«b.c»"), "x:b": link("A.b.c")}), [])
        self.assertEqual(check.spelling_problems({"x:a": link(QUOTED), "x:b": link(QUOTED)}), [])


class Located(unittest.TestCase):
    def test_a_record_from_the_extraction_alone_is_not_located(self):
        # Once the records are joined by Lean name, the extraction's record of a quoted name
        # is filed under the link's spelling; without locate.py's file it is still not located.
        joined = formal.merge([extracted({PRINTED: []})], {"mathlib": {QUOTED}})["mathlib"]["declarations"]
        self.assertFalse(check.located(joined[QUOTED]))
        self.assertFalse(check.located(None))
        both = formal.merge([extracted({PRINTED: []}), located(QUOTED)], {"mathlib": {QUOTED}})
        self.assertTrue(check.located(both["mathlib"]["declarations"][QUOTED]))


class Repository(unittest.TestCase):
    """The committed data: the declaration of the mismatch has its location and its Lean data."""

    def test_ultraproduct_structure(self):
        f = formal.Formal()
        if not f.labels_of("mathlib", QUOTED):
            self.skipTest(f"{QUOTED} is no longer linked")
        info = f.info("mathlib", QUOTED)
        self.assertTrue(info.get("file"), "source location")
        # lean_kind, axioms and uses_linked come only from the Lean extraction.
        self.assertTrue(info.get("lean_kind"), "kind from the Lean extraction")
        self.assertIsNotNone(info.get("axioms"))
        self.assertNotIn(PRINTED, f.data["mathlib"]["declarations"])

    def test_every_extracted_record_joins_a_link(self):
        # After the join, a record of the Lean extraction that names no linked declaration
        # would be data that no page shows.
        f = formal.Formal()
        linked = {d for ls in f.links.values() for l in ls if l["source"] == "mathlib" for d in l["decls"]}
        for name, info in f.data["mathlib"]["declarations"].items():
            if "lean_kind" in info:
                self.assertIn(name, linked)


if __name__ == "__main__":
    unittest.main()
