"""Tests of how formal/tools/locate.py tells the commands of a Lean file from what stands in
its comments, strings and quotations, and of where a declaration begins and ends. They read
the Lean files in fixtures/locator/, which Lean accepts; the expected names and lines are
written here by hand. test_locate.py has the tests of the scopes and the statements.

  python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'
"""
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "formal" / "tools"))

import locate  # noqa: E402

FIXTURES = HERE / "fixtures" / "locator"


class Lexical(unittest.TestCase):
    def read(self, name):
        lines, decls = locate.declarations(FIXTURES / name)
        return lines, {n: (kind, i, exported) for n, kind, i, exported in decls}

    def test_mutual_namespace_and_section(self):
        _, decls = self.read("MutualScope.lean")
        self.assertEqual(list(decls), [
            "LocatorRegression.even", "LocatorRegression.odd",
            "LocatorRegression.afterMutual", "LocatorRegression.afterSection",
            "afterNamespace",
        ])
        self.assertTrue(all(kind == "def" and exported
                            for kind, _, exported in decls.values()))

    def test_exact_member_excerpt(self):
        lines, decls = self.read("MutualScope.lean")
        expected = {
            "LocatorRegression.even": (
                5, 9, "Even numbers.", "  def even : Nat → Bool",
                "  /-- Even numbers. -/\n  @[inline]\n"
                "  def even : Nat → Bool\n    | 0 => true\n    | n + 1 => odd n",
            ),
            "LocatorRegression.odd": (
                11, 14, "Odd numbers.", "  def odd : Nat → Bool",
                "  /-- Odd numbers. -/\n  def odd : Nat → Bool\n"
                "    | 0 => false\n    | n + 1 => even n",
            ),
        }
        for name, (start, end, doc, stmt, code) in expected.items():
            with self.subTest(name=name):
                _, i, _ = decls[name]
                actual_doc, actual_stmt, last, attrs, first = locate.excerpt(lines, i)
                self.assertEqual((first + 1, last + 1), (start, end))
                self.assertEqual((actual_doc, actual_stmt), (doc, stmt))
                self.assertEqual("\n".join(lines[first:last + 1]), code)
                self.assertEqual(attrs.strip(), "@[inline]" if name.endswith(".even") else "")

    def test_module_exports(self):
        _, decls = self.read("ModuleScope.lean")
        self.assertEqual({name: exported for name, (_, _, exported) in decls.items()}, {
            "LocatorModule.left": True,
            "LocatorModule.right": True,
            "LocatorModule.explicitlyPrivate": False,
            "LocatorModule.afterMutual": True,
            "LocatorModule.hiddenLeft": False,
            "LocatorModule.hiddenRight": False,
            "LocatorModule.defaultPrivate": False,
            "LocatorModule.explicitlyPublic": True,
            "afterNamespace": True,
        })

    def test_mixed_indentation_and_quoted_command(self):
        lines, decls = self.read("MutualQuoted.lean")
        self.assertEqual(list(decls), ["LocatorQuoted.f", "LocatorQuoted.g"])
        _, i, _ = decls["LocatorQuoted.f"]
        doc, stmt, last, _, first = locate.excerpt(lines, i)
        self.assertEqual(doc, "")
        self.assertEqual(stmt, "  def f : Nat → Lean.MacroM Lean.Syntax")
        self.assertEqual("\n".join(lines[first:last + 1]),
                         "  def f : Nat → Lean.MacroM Lean.Syntax\n"
                         "    | 0 => `(command|\n"
                         "        def phantom : Nat := 0)\n"
                         "    /- Outer comment. /- Inner comment. -/\n"
                         "    namespace Bogus\n"
                         "    def commented : Nat := 0\n"
                         "    end Bogus\n"
                         "    -/\n"
                         "    | n + 1 => g n")
        _, i, _ = decls["LocatorQuoted.g"]
        doc, stmt, last, _, first = locate.excerpt(lines, i)
        self.assertEqual(doc, "A real member, despite the different indentation.")
        self.assertEqual(stmt, "   def g : Nat → Lean.MacroM Lean.Syntax")
        self.assertEqual(lines[last], "     | n + 1 => f n")

    def test_left_margin_member_before_indented_member(self):
        lines, decls = locate.declarations(FIXTURES / "LeftMarginMixed.lean")
        self.assertEqual([n for n, _, _, _ in decls],
                         ["LeftMarginMixed.f", "LeftMarginMixed.g"])
        _, _, i, _ = decls[0]
        _, stmt, last, _, first = locate.excerpt(lines, i)
        self.assertEqual(stmt, "def f : Nat → Nat")
        self.assertEqual("\n".join(lines[first:last + 1]),
                         "def f : Nat → Nat\n  | 0 => 0\n  | n + 1 => g n")

    def test_same_indent_equations_and_termination(self):
        # A lexical boundary test, independent of how Lean elaborates recursion.
        lines = [
            "mutual", "  def f : Nat → Nat", "  | 0 => 0",
            "  | n + 1 => g n", "  termination_by n => n",
            "  decreasing_by omega", "", "  def g : Nat := 0", "end",
        ]
        _, stmt, last, _, first = locate.excerpt(lines, 1)
        self.assertEqual(stmt, "  def f : Nat → Nat")
        self.assertEqual((first, last), (1, 5))

    def test_outside_scope_and_export_alias(self):
        lines, decls = self.read("OutsideScope.lean")
        self.assertEqual(list(decls), ["OutsideScope.indentedCommand",
                                      "OutsideScope.quotedEnd",
                                      "OutsideScope.afterQuotation"])
        _, i, _ = decls["OutsideScope.indentedCommand"]
        doc, stmt, last, _, first = locate.excerpt(lines, i)
        self.assertEqual((doc, stmt, first, last),
                         ("", "  def indentedCommand : Nat", i, i))
        _, i, _ = decls["OutsideScope.quotedEnd"]
        _, _, last, _, first = locate.excerpt(lines, i)
        self.assertEqual(lines[last].strip(), "end OutsideScope)")
        self.assertEqual(first, i)

    def test_ordinary_comment_raw_string_and_indented_sibling(self):
        lines, decls = self.read("OutsideLexical.lean")
        self.assertEqual(list(decls), [
            "OutsideLexical.real", "OutsideLexical.indented",
            "OutsideLexical.raw", "OutsideLexical.quoted", "OutsideLexical.final",
        ])
        _, i, _ = decls["OutsideLexical.real"]
        _, stmt, last, _, first = locate.excerpt(lines, i)
        self.assertEqual((stmt, first, last), ("def real : Nat", i, i))
        _, i, _ = decls["OutsideLexical.indented"]
        doc, stmt, last, _, first = locate.excerpt(lines, i)
        self.assertEqual((doc, stmt, first, last),
                         ("Actual indented sibling.", "  def indented : Nat", i - 1, i))
        _, i, _ = decls["OutsideLexical.raw"]
        _, stmt, last, _, first = locate.excerpt(lines, i)
        self.assertEqual((stmt, first, last), ("def raw", i, i + 5))
        self.assertEqual(lines[last], '"#')

    def test_left_margin_continuation_of_strings_and_brackets(self):
        lines, decls = self.read("LeftMarginContinuation.lean")
        expected = {
            "LeftMarginContinuation.xs": ("def xs : List String", 'def xs : List String := [\n"a",\n"b"]'),
            "LeftMarginContinuation.text": ("def text : String",
                                            'def text : String := "first line\nsecond line"'),
            "LeftMarginContinuation.after": ("def after : Nat", "def after : Nat := 0"),
        }
        for name, (stmt, code) in expected.items():
            with self.subTest(name=name):
                _, i, _ = decls[name]
                _, actual_stmt, last, _, first = locate.excerpt(lines, i)
                self.assertEqual(actual_stmt, stmt)
                self.assertEqual("\n".join(lines[first:last + 1]), code)

    def test_unclosed_string_does_not_extend_to_end_of_file(self):
        lines = ['def broken : String := "open', "next line", "", "more text"]
        _, _, last, _, first = locate.excerpt(lines, 0)
        self.assertEqual((first, last), (0, 0))

    def test_equation_body_and_sibling_boundary(self):
        lines, decls = self.read("OutsideEquations.lean")
        _, i, _ = decls["OutsideEquations.count"]
        _, stmt, last, _, first = locate.excerpt(lines, i)
        self.assertEqual(stmt, "def count : Nat → Nat")
        self.assertEqual("\n".join(lines[first:last + 1]),
                         "def count : Nat → Nat\n  | 0 => 0\n  | n + 1 => count n + 1")
        _, i, _ = decls["OutsideEquations.Child"]
        _, stmt, last, _, first = locate.excerpt(lines, i)
        self.assertEqual(stmt, "structure Child extends Parent")
        self.assertEqual((first, last), (i, i))

    def test_module_header_after_comments(self):
        for file in ("LateModule.lean", "LeadingModule.lean"):
            with self.subTest(file=file):
                _, decls = self.read(file)
                self.assertEqual({name: exported for name, (_, _, exported) in decls.items()},
                                 {"hidden": False, "visible": True})

    def test_nested_docstring_and_statement_literal(self):
        lines, decls = self.read("OutsideEquations.lean")
        _, i, _ = decls["quotedType"]
        doc, stmt, last, _, first = locate.excerpt(lines, i)
        self.assertEqual(doc, "Outer documentation /- nested note -/ continues here.")
        self.assertEqual(stmt, 'def quotedType : ("where :=" : String) = "where :="')
        self.assertEqual((first, last), (i - 1, i))

    def test_detached_modifiers_and_docstring(self):
        lines, decls = self.read("SplitModifier.lean")
        self.assertEqual({name: exported for name, (_, _, exported) in decls.items()},
                         {"hidden": False, "visible": True, "visibleOther": True})
        _, i, _ = decls["visible"]
        doc, stmt, last, _, first = locate.excerpt(lines, i)
        self.assertEqual(doc, "A public declaration with a separate modifier.")
        self.assertEqual(stmt, "def visible : Nat")
        self.assertEqual((first, last), (i - 2, i))

    def test_attached_components_and_anonymous_boundary(self):
        lines, decls = self.read("AttachedComponents.lean")
        _, i, _ = decls["AttachedComponents.attributed"]
        doc, stmt, last, attrs, first = locate.excerpt(lines, i)
        self.assertEqual((doc, stmt, attrs.strip()), ("", "def attributed : Nat", "@[inline]"))
        self.assertEqual((first, last), (i - 1, i))
        _, i, _ = decls["AttachedComponents.documented"]
        doc, _, last, _, first = locate.excerpt(lines, i)
        self.assertEqual(doc, "Documentation attached across an ordinary comment.")
        self.assertEqual((first, last), (i - 2, i))
        _, i, _ = decls["AttachedComponents.Item"]
        _, _, last, _, first = locate.excerpt(lines, i)
        self.assertEqual(lines[last], "deriving DecidableEq")
        _, i, _ = decls["AttachedComponents.Marker"]
        _, _, last, _, first = locate.excerpt(lines, i)
        self.assertEqual(lines[last], "  value : Nat")

    def test_the_declaration_that_other_files_see(self):
        places = []
        for file in ("DuplicatePrivate.lean", "DuplicatePublic.lean"):
            _, [(name, _, i, exported)] = locate.declarations(FIXTURES / file)
            self.assertEqual(name, "Duplicate.value")
            places.append((file, i + 1, exported))
        private, public = places
        self.assertEqual((private[2], public[2]), (False, True))
        self.assertEqual(locate.choose("Duplicate.value", places), public)
        self.assertEqual(locate.choose("Duplicate.value", places[::-1]), public)
        self.assertEqual(locate.choose("Duplicate.value", [private]), private)
        for twice in ([public, public], [private, private]):
            with self.assertRaisesRegex(SystemExit, "Duplicate.value is declared more than once"):
                locate.choose("Duplicate.value", twice)


def extents(text):
    """(name, first line, last line) of the declarations of a text, lines from 1."""
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "Test.lean"
        path.write_text(text, encoding="utf-8")
        lines, decls = locate.declarations(path)
    out = []
    for name, _, i, _ in decls:
        _, _, last, _, first = locate.excerpt(lines, i)
        out.append((name, first + 1, last + 1))
    return out


class AsInMathlib(unittest.TestCase):
    """Forms that Mathlib uses, with the lines that Lean records for them."""

    def test_docstrings_in_attributes(self):
        # The docstring in `to_additive` is not the first line of the declaration, and an
        # attribute does not end at a later bracket of its line.
        self.assertEqual(extents("""\
/-- A product. -/
@[to_additive /-- A sum. -/]
theorem one : True := trivial

@[simp] theorem two [Group G] [Finite G] : True := trivial

@[to_additive (attr := simp, norm_cast)
  /-- Over two lines. -/] theorem three : True := trivial
"""), [("one", 1, 3), ("two", 5, 5), ("three", 7, 8)])

    def test_examples_in_comments(self):
        # As in Mathlib/Algebra/HierarchyDesign.lean, whose note shows a theorem that
        # Mathlib proves in another file.
        self.assertEqual(extents("""\
library_note «a design» /-- For instance
```
theorem shown : True
```
-/

theorem proved : True := trivial
"""), [("proved", 7, 7)])

    def test_the_text_of_a_note_is_no_docstring(self):
        self.assertEqual(extents("""\
#adaptation_note
/-- Why the proof changed. -/
theorem one : True := trivial

library_note «another» /-- Its text. -/

/-- A docstring. -/
theorem two : True := trivial
"""), [("one", 3, 3), ("two", 7, 8)])

    def test_left_margin(self):
        # What continues a declaration at the left margin, and what does not.
        self.assertEqual(extents("""\
theorem one (a : Nat)
(b : Nat) :
a + b = b + a := by
  omega
-- a comment after it

def two : Nat → Nat
  | 0 => 0
  | n + 1 => two n
termination_by n => n
decreasing_by omega

structure Three where
  value : Nat
deriving Repr

deriving instance BEq for Three

structure Four extends Three

initialize_simps_projections Four

theorem five : 1 = 1 :=
rfl
"""), [("one", 1, 4), ("two", 7, 11), ("Three", 13, 15), ("Four", 19, 19), ("five", 23, 24)])

    def test_characters_and_primes(self):
        # A quote in a character opens no string, a prime no character, and a bracket
        # without its pair (as in the notation of an interval) hides nothing.
        self.assertEqual(extents("""\
def quote : Char := '"'
def bracket : Char := '('
theorem prime' (h' : True) : True := h'
def interval := [0, 1)
theorem last : True := trivial
"""), [("quote", 1, 1), ("bracket", 2, 2), ("prime'", 3, 3), ("interval", 4, 4), ("last", 5, 5)])


if __name__ == "__main__":
    unittest.main()
