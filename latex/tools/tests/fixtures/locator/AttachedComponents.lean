namespace AttachedComponents

-- Standalone comment: not an attached declaration component.
@[inline] -- comment after the attribute
def attributed : Nat := 8

/-- Documentation attached across an ordinary comment. -/
/- Explanation specific to the following definition. -/
def documented : Nat := 9

structure Item where
  value : Nat
deriving DecidableEq

class Marker where
  value : Nat

instance : Marker where
  value := 10

end AttachedComponents
