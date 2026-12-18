module

private
def hidden : Nat := 1

/-- A public declaration with a separate modifier. -/
public
def visible : Nat := 2

public
noncomputable
def visibleOther : Nat := 3
