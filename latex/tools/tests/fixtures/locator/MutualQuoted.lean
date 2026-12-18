import Lean

namespace LocatorQuoted

mutual
  def f : Nat → Lean.MacroM Lean.Syntax
    | 0 => `(command|
        def phantom : Nat := 0)
    /- Outer comment. /- Inner comment. -/
    namespace Bogus
    def commented : Nat := 0
    end Bogus
    -/
    | n + 1 => g n
   /-- A real member, despite the different indentation. -/
   def g : Nat → Lean.MacroM Lean.Syntax
     | 0 => `(command| def otherPhantom : Nat := 1)
     | n + 1 => f n
end

#check LocatorQuoted.f
#check LocatorQuoted.g
end LocatorQuoted
