import Lean

namespace OutsideLexical

/- An outer documentation comment.
  /- Nested comment. -/
  namespace FalseScope
  def documentedOnly : Nat := 9
  end FalseScope
-/

def real : Nat := 1
  /-- Actual indented sibling. -/
  def indented : Nat := 2

def raw := r#"
"embedded quote"
namespace Imagined
def fake : Nat := 9
end Imagined
"#

def quoted : Lean.MacroM Lean.Syntax :=
  `(command|
    def quotedOnly : Nat := 0)

def final : Nat := 3

end OutsideLexical

#check OutsideLexical.real
#check OutsideLexical.indented
#check OutsideLexical.raw
#check OutsideLexical.quoted
#check OutsideLexical.final
