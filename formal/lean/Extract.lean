/-
What ModernMath reads from Mathlib with Lean itself (see formal/README.md).

For each declaration named in `decls.txt` (one per line: the declarations that
formal/links/ links to statements of the encyclopaedia), write to `out.json`:
* `axioms`: the axioms its definition or proof rests on (as `#print axioms`);
* `uses_linked`: the other declarations of `decls.txt` that it depends on, directly or
  through declarations that are not in `decls.txt`. What it depends on only through another
  declaration of `decls.txt` stands in the list of that one: every dependency on a
  declaration of `decls.txt` is a chain of such steps, so the lists together tell all of
  them (`reached` in formal/tools/formal.py), and formal/tools/lean_data.py keeps the
  shortest lists that do;
* `uses`: the named theorems and definitions that it refers to directly.

Run from formal/lean, after `lake exe cache get`:
    lake env lean Extract.lean
-/
import Mathlib

open Lean Meta

namespace ModernMath

/-- The constants that a constant refers to: in its type, in its value, and, for an
inductive type or structure, in the types of its constructors. -/
def refs (env : Environment) (c : ConstantInfo) : Array Name := Id.run do
  let mut out := c.type.getUsedConstants
  match c with
  | .thmInfo v => out := out ++ v.value.getUsedConstants
  | .defnInfo v => out := out ++ v.value.getUsedConstants
  | .opaqueInfo v => out := out ++ v.value.getUsedConstants
  | .inductInfo v =>
    for ctor in v.ctors do
      if let some ci := env.find? ctor then
        out := out ++ ci.type.getUsedConstants
  | _ => pure ()
  return out

/-- Whether a constant is worth naming to a reader: a theorem or definition with a
name a person gave it. -/
def named (env : Environment) (n : Name) : Bool :=
  !n.isInternal && match env.find? n with
    | some (.thmInfo _) | some (.defnInfo _) | some (.inductInfo _) | some (.opaqueInfo _) => true
    | _ => false

def kindOf : ConstantInfo → String
  | .thmInfo _ => "theorem"
  | .defnInfo _ => "def"
  | .inductInfo _ => "inductive"
  | .opaqueInfo _ => "opaque"
  | .axiomInfo _ => "axiom"
  | .ctorInfo _ => "constructor"
  | .recInfo _ => "recursor"
  | .quotInfo _ => "quotient"

/-- The declarations of `targets` that `start` depends on through constants that are not in
`targets`: the search stops at each declaration of `targets` that it meets. -/
def reach (env : Environment) (cache : IO.Ref (Std.HashMap Name (Array Name)))
    (targets : NameSet) (start : Name) : IO (Array Name) := do
  let mut seen : NameSet := {}
  let mut stack := #[start]
  let mut hits := #[]
  while !stack.isEmpty do
    let n := stack.back!
    stack := stack.pop
    if seen.contains n then continue
    seen := seen.insert n
    if n != start && targets.contains n then
      hits := hits.push n
      continue
    let rs ← match (← cache.get).get? n with
      | some rs => pure rs
      | none => do
        let rs := match env.find? n with
          | some c => refs env c
          | none => #[]
        cache.modify (·.insert n rs)
        pure rs
    for m in rs do
      if !seen.contains m then
        stack := stack.push m
  return hits

def main : MetaM Unit := do
  let env ← getEnv
  let text ← IO.FS.readFile "decls.txt"
  let wanted := (text.splitOn "\n").filter (· ≠ "") |>.map String.toName
  let targets : NameSet := wanted.foldl (·.insert ·) {}
  let cache ← IO.mkRef ({} : Std.HashMap Name (Array Name))
  let mut entries : Array (String × Json) := #[]
  let mut missing : Array String := #[]
  for n in wanted do
    match env.find? n with
    | none => missing := missing.push n.toString
    | some c =>
      let axioms ← collectAxioms n
      let linked ← reach env cache targets n
      let direct := (refs env c).foldl (fun (acc : Array Name) m =>
        if named env m && !acc.contains m && m != n then acc.push m else acc) #[]
      entries := entries.push (n.toString, Json.mkObj [
        ("lean_kind", Json.str (kindOf c)),
        ("axioms", toJson (axioms.map (·.toString))),
        ("uses_linked", toJson (linked.map (·.toString))),
        ("uses", toJson ((direct.extract 0 80).map (·.toString)))])
  IO.FS.writeFile "out.json" (Json.mkObj [
    ("declarations", Json.mkObj entries.toList),
    ("missing", toJson missing)]).pretty
  IO.println s!"{entries.size} declarations read, {missing.size} missing: {missing}"

end ModernMath

#eval ModernMath.main
