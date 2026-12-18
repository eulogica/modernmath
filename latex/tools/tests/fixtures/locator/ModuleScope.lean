module

namespace LocatorModule

public section Visible
mutual
  def left : Nat → Nat
    | 0 => 0
    | n + 1 => right n
  def right : Nat → Nat
    | 0 => 1
    | n + 1 => left n
end

private def explicitlyPrivate : Nat := 5
def afterMutual : Nat := 6
end Visible

mutual
  def hiddenLeft : Nat → Nat
    | 0 => 0
    | n + 1 => hiddenRight n
  def hiddenRight : Nat → Nat
    | 0 => 1
    | n + 1 => hiddenLeft n
end
def defaultPrivate : Nat := 7
public def explicitlyPublic : Nat := 8

end LocatorModule

public def afterNamespace : Nat := 9
