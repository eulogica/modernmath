module
import LeadingModule

#check visible
example : Nat := by
  fail_if_success exact hidden
  exact 0
