"""Tests of how formal/tools/locate.py follows the scopes of a Lean file, which give each
declaration its namespace and tell whether it is exported (in a file of the module
system, inside a `public section`). An `end` closes what Lean closes: the block of a
`mutual`, an anonymous or `meta` section, or one scope for each component of its name.

Also of where it ends a declaration's statement and its code, which the ledger hashes
and the sites show: the statement ends at its `:=`, its `where` or its first match
alternative, and the code at the next line that starts at the left margin.

  python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'
"""
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent.parent
sys.path.insert(0, str(ROOT / "formal" / "tools"))

import locate  # noqa: E402


def declarations(body):
    """full name -> exported, for a file of the module system with this body."""
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "Test.lean"
        path.write_text("module\n\n" + body, encoding="utf-8")
        _, decls = locate.declarations(path)
    return {full: exported for full, _, _, exported in decls}


class Scopes(unittest.TestCase):
    def test_mutual_block(self):
        # As in Mathlib/SetTheory/Lists.lean: the `end` of the `mutual` block closes the
        # block, not the public section around it.
        found = declarations("""\
@[expose] public section

namespace Lists'

def ofList (l : List (Lists α)) : Lists' α true := sorry

end Lists'

mutual
  inductive Lists.Equiv : Lists α → Lists α → Prop
    | refl (l) : Lists.Equiv l l
  inductive Lists'.Subset : Lists' α true → Lists' α true → Prop
    | nil {l} : Lists'.Subset Lists'.nil l
end

namespace Lists'

theorem subset_def {l₁ l₂ : Lists' α true} : l₁ ⊆ l₂ ↔ ∀ a ∈ l₁.toList, a ∈ l₂ := sorry

end Lists'

theorem Lists.Equiv.symm {l₁ l₂ : Lists α} (h : l₁ ~ l₂) : l₂ ~ l₁ := sorry
""")
        for name in ("Lists'.ofList", "Lists'.subset_def", "Lists.Equiv.symm"):
            self.assertIs(found.get(name), True, name)

    def test_section_closed_by_end(self):
        found = declarations("""\
public section
def a := 1
end
def b := 2
""")
        self.assertEqual(found, {"a": True, "b": False})

    def test_dotted_names(self):
        # `namespace Equiv.Perm` opens two scopes, which `end Perm` and `end Equiv` close
        # one at a time; `end A.B` closes both `namespace A` and `namespace B`.
        found = declarations("""\
@[expose] public section
namespace Equiv.Perm
theorem one : True := trivial
end Perm
theorem two : True := trivial
end Equiv
namespace A
namespace B
def three := 3
end A.B
def four := 4
end
def five := 5
""")
        self.assertEqual(found, {"Equiv.Perm.one": True, "Equiv.two": True, "A.B.three": True,
                                 "four": True, "five": False})

    def test_meta_section_and_nested_comments(self):
        # A module docstring may show code with docstrings of its own (comments nest), and a
        # `meta section` is closed by a bare `end`, here followed by a comment.
        found = declarations("""\
/-!
/-- Not a declaration of this file. -/
def sample := 0

end Sample
-/

@[expose] public section

namespace Tactic

meta section
def helper := 0
end -- meta section

end Tactic

def after := 0
""")
        self.assertEqual(found, {"Tactic.helper": True, "after": True})


def excerpts(body):
    """full name -> (statement, code), for a file with this body; the code runs from the
    docstring to the declaration's last line, as formal/tools/ledger.py takes it."""
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "Test.lean"
        path.write_text(body, encoding="utf-8")
        lines, decls = locate.declarations(path)
    out = {}
    for full, _, i, _ in decls:
        _, stmt, last, _, first = locate.excerpt(lines, i)
        out[full] = stmt, "\n".join(lines[first:last + 1]).rstrip()
    return out


class Extents(unittest.TestCase):
    def test_indented_alternatives(self):
        # Mathlib's style indents the alternatives of a definition by pattern matching:
        # the statement ends before the first, and the code after the last, not at the
        # next `:=` (that of `height`) nor at the `end` of the namespace.
        found = excerpts("""\
namespace ModernMath.ONote

/-- The largest coefficient of a notation. -/
def coeffNorm : ONote → ℕ
  | ONote.zero => 0
  | ONote.oadd e n a => max (n : ℕ) (max (coeffNorm e) (coeffNorm a))

/-- The height of a notation. -/
def height : ONote → ℕ
  | ONote.zero => 0
  | ONote.oadd e _ a => max (height e + 1) (height a)

theorem height_zero : height ONote.zero = 0 := rfl

end ModernMath.ONote
""")
        self.assertEqual(found["ModernMath.ONote.coeffNorm"], (
            "def coeffNorm : ONote → ℕ", """\
/-- The largest coefficient of a notation. -/
def coeffNorm : ONote → ℕ
  | ONote.zero => 0
  | ONote.oadd e n a => max (n : ℕ) (max (coeffNorm e) (coeffNorm a))"""))
        self.assertEqual(found["ModernMath.ONote.height"][0], "def height : ONote → ℕ")
        self.assertTrue(found["ModernMath.ONote.height"][1].endswith(
            "  | ONote.oadd e _ a => max (height e + 1) (height a)"))
        self.assertEqual(found["ModernMath.ONote.height_zero"][1],
                         "theorem height_zero : height ONote.zero = 0 := rfl")

    def test_alternatives_at_the_margin_and_constructors(self):
        # Alternatives at the left margin belong to the code too; so do the constructors
        # of an `inductive` without `where`, and its `deriving` clause.
        found = excerpts("""\
def pred : ℕ → ℕ
| 0 => 0
| n + 1 => n

inductive Tree : Type
  | leaf : Tree
  | node : Tree → Tree → Tree
  deriving DecidableEq

def size : Tree → ℕ := fun _ => 0
""")
        self.assertEqual(found["pred"], ("def pred : ℕ → ℕ", "def pred : ℕ → ℕ\n| 0 => 0\n| n + 1 => n"))
        self.assertEqual(found["Tree"], ("inductive Tree : Type", """\
inductive Tree : Type
  | leaf : Tree
  | node : Tree → Tree → Tree
  deriving DecidableEq"""))

    def test_bars_that_are_not_alternatives(self):
        # In a statement, a line may start with an absolute value `|x|`, and a `match` may
        # have alternatives of its own; after the `:=`, the proof may match as it likes.
        found = excerpts("""\
theorem abs_sub_le (a b c : ℤ) :
    |a - c| ≤ |a - b| + |b - c| := by
  exact abs_sub_le a b c

theorem shape_eq (n : ℕ) : Shape n = match n with
    | 0 => Unit
    | _ + 1 => Bool := by
  cases n <;> rfl

theorem zero_le' : ∀ n : ℕ, 0 ≤ n := fun
  | 0 => le_rfl
  | n + 1 => Nat.zero_le _

theorem two_le (n : ℕ) (h : 2 ≤ n) : 1 ≤ n := by
  induction h with
  | refl => decide
  | step _ ih => exact ih.trans (Nat.le_succ _)

def last := 0
""")
        self.assertEqual(found["abs_sub_le"][0],
                         "theorem abs_sub_le (a b c : ℤ) :\n    |a - c| ≤ |a - b| + |b - c|")
        self.assertEqual(found["shape_eq"][0], """\
theorem shape_eq (n : ℕ) : Shape n = match n with
    | 0 => Unit
    | _ + 1 => Bool""")
        self.assertEqual(found["zero_le'"][0], "theorem zero_le' : ∀ n : ℕ, 0 ≤ n")
        self.assertTrue(found["zero_le'"][1].endswith("  | n + 1 => Nat.zero_le _"))
        self.assertEqual(found["two_le"][0], "theorem two_le (n : ℕ) (h : 2 ≤ n) : 1 ≤ n")
        self.assertTrue(found["two_le"][1].endswith("  | step _ ih => exact ih.trans (Nat.le_succ _)"))
        for name in ("abs_sub_le", "shape_eq", "zero_le'", "two_le"):
            self.assertNotIn("def last", found[name][1], name)

    def test_names_with_universes(self):
        found = excerpts("""\
inductive BinTree.{u} (α : Type u) : Type u
  | nil : BinTree α
  | node (a : α) (l r : BinTree α) : BinTree α

theorem BinTree.eq_self.{u} {α : Type u} (t : BinTree α) : t = t := rfl

def next.{u, v} : ℕ := 0
""")
        self.assertEqual(sorted(found), ["BinTree", "BinTree.eq_self", "next"])

    def test_names_on_the_next_line(self):
        found = excerpts("""\
/-- A theorem with a long name. -/
theorem
    a_name_that_does_not_fit_on_the_line_of_the_keyword
    (n : ℕ) : n = n := rfl

@[simp] private theorem
    another_name (n : ℕ) : n = n := rfl

instance
    (priority := low) : Inhabited ℕ := ⟨0⟩

instance
    : Inhabited ℕ := ⟨0⟩
""")
        self.assertEqual(sorted(found), ["a_name_that_does_not_fit_on_the_line_of_the_keyword",
                                         "another_name"])
        self.assertEqual(found["a_name_that_does_not_fit_on_the_line_of_the_keyword"][0], """\
theorem
    a_name_that_does_not_fit_on_the_line_of_the_keyword
    (n : ℕ) : n = n""")


if __name__ == "__main__":
    unittest.main()
