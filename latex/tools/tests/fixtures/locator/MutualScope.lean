namespace LocatorRegression
section Inner

mutual
  /-- Even numbers. -/
  @[inline]
  def even : Nat → Bool
    | 0 => true
    | n + 1 => odd n

  /-- Odd numbers. -/
  def odd : Nat → Bool
    | 0 => false
    | n + 1 => even n
end

def afterMutual : Nat := 42
end Inner
def afterSection : Nat := 43
end LocatorRegression

def afterNamespace : Nat := 44

#check LocatorRegression.even
#check LocatorRegression.odd
#check LocatorRegression.afterMutual
#check LocatorRegression.afterSection
#check afterNamespace

example : LocatorRegression.even 4 = true := rfl
example : LocatorRegression.odd 4 = false := rfl
