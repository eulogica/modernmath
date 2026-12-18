namespace OutsideEquations

def count : Nat → Nat
  | 0 => 0
  | n + 1 => count n + 1

/-- This docstring belongs only to the next declaration. -/
theorem next : True := by trivial

structure Parent where
  value : Nat

structure Child extends Parent

attribute [simp] Child.toParent

end OutsideEquations

/-- Outer documentation /- nested note -/ continues here. -/
def quotedType : ("where :=" : String) = "where :=" := rfl
