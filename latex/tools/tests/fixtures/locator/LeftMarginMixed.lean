namespace LeftMarginMixed
mutual
def f : Nat → Nat
  | 0 => 0
  | n + 1 => g n
  def g : Nat → Nat
    | 0 => 1
    | n + 1 => f n
end
end LeftMarginMixed

#check LeftMarginMixed.f
#check LeftMarginMixed.g
