import Lean

namespace EdgeScope

  def indentedOutside : Nat := 7

mutual
  def f : Nat → Nat
    | 0 => 0
    | n + 1 => g n
   def g : Nat → Nat
     | 0 => 1
     | n + 1 => f n
end

def quoted : Lean.MacroM Lean.Syntax :=
  `(command|
    def phantom : Nat := 0)

def actual : Nat := 8

end EdgeScope
export EdgeScope (actual)

#check EdgeScope.indentedOutside
#check EdgeScope.f
#check EdgeScope.g
#check actual
