module
import ModuleScope

#check LocatorModule.left
#check LocatorModule.right
#check LocatorModule.afterMutual
#check LocatorModule.explicitlyPublic
#check afterNamespace

example : Nat := by
  fail_if_success exact LocatorModule.explicitlyPrivate
  fail_if_success exact LocatorModule.hiddenLeft
  fail_if_success exact LocatorModule.hiddenRight
  fail_if_success exact LocatorModule.defaultPrivate
  exact 0
