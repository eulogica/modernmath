module
import SplitModifier

#check visible
#check visibleOther
example : Nat := by
  fail_if_success exact hidden
  exact 0
