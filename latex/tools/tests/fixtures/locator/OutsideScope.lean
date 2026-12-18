import Lean

namespace OutsideScope

  def indentedCommand : Nat := 7

def quotedEnd : Lean.MacroM Lean.Syntax :=
  `(command|
    end OutsideScope)

def afterQuotation : Nat := 8

end OutsideScope

export OutsideScope (afterQuotation)

#check OutsideScope.indentedCommand
#check OutsideScope.afterQuotation
#check afterQuotation

run_cmd do
  let env ← Lean.getEnv
  unless env.contains `OutsideScope.afterQuotation do
    throwError "expected the actual declaration"
  if env.contains `afterQuotation then
    throwError "export unexpectedly produced a separate constant"
