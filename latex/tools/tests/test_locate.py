"""Tests of how formal/tools/locate.py follows the scopes of a Lean file, which give each
declaration its namespace and tell whether it is exported (in a file of the module
system, inside a `public section`). An `end` closes what Lean closes: the block of a
`mutual`, an anonymous or `meta` section, or one scope for each component of its name.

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


if __name__ == "__main__":
    unittest.main()
