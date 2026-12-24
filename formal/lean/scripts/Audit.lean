import Mathlib.Tactic.Linter.Header

/-!
# The audit of ModernMath's Lean library

Checks of the compiled library that neither the build nor the linters make (formal/README.md,
"The checks of the Lean code"). They follow Tau Ceti's audits (`scripts/Axioms.lean`,
`scripts/ModuleSystem.lean` and `scripts/HeaderStyle.lean` of
<https://github.com/TauCetiProject/TauCetiTools>, under the Apache License 2.0), written
anew for a library whose statement files use `sorry` and declare the same names as its proof
files, so that the two cannot be imported together.

* Every file of `ModernMath/` is in one of the folders that the lakefile builds, starts with
  Mathlib's copyright header, as Mathlib's own header linter reads it, and opts into the
  module system: the last is read from the compiled file, not from the text. (Mathlib's
  linter skips the files that no root module of a library imports, so the build does not
  check the header.)
* The files of `Defs/`, `Proofs/` and `ForMathlib/` can be imported together, declare no
  name twice, nor one that a file they import declares, and rest on no axiom beyond
  `propext`, `Classical.choice` and `Quot.sound`: no `sorry`, no `native_decide`, no axiom
  of their own, not even through what they import.
* The same holds of `Statements/` with `Defs/`, except that a theorem of `Statements/` may
  use `sorry`. A definition there may not, since `def P : Prop := sorry` states nothing.

Run from formal/lean, after `lake build`:
    lake env lean --run scripts/Audit.lean proofs
    lake env lean --run scripts/Audit.lean statements
Two runs, since each loads some gigabytes of Mathlib, which Lean frees only at the end.
-/

open Lean

namespace ModernMath.Audit

/-- The axioms of a clean proof. -/
def allowed : List Name := [``propext, ``Classical.choice, ``Quot.sound]

/-- The folders of proved code, which the library `ModernMath` of the lakefile builds. -/
def proved : List Name := [`ModernMath.Defs, `ModernMath.Proofs, `ModernMath.ForMathlib]

/-- The folder of the statement files, the library `ModernMathStatements`. -/
def stated : Name := `ModernMath.Statements

/-- What each run imports together. -/
def folders : String → Option (List Name)
  | "proofs" => some proved
  | "statements" => some [`ModernMath.Defs, stated]
  | _ => none

/-- The Lean files under `dir`, with the names of their modules. -/
partial def leanFiles (dir : System.FilePath) : IO (Array (Name × System.FilePath)) := do
  let mut out := #[]
  for entry in ← dir.readDir do
    if ← entry.path.isDir then
      out := out ++ (← leanFiles entry.path)
    else if entry.path.extension == some "lean" then
      let parts := (entry.path.withExtension "").components
      out := out.push (parts.foldl Name.mkStr Name.anonymous, entry.path)
  return out.qsort (·.1.toString < ·.1.toString)

/-- Whether the compiled file of a module says that it opts into the module system, or `none`
if there is no compiled file. The flag is copied out before the file is unmapped. -/
def isModule? (mod : Name) : IO (Option Bool) := do
  let olean ← findOLean mod
  unless ← olean.pathExists do return none
  let (data, region) ← readModuleData olean
  let flag ← read data
  unsafe region.free
  return some flag
where
  /-- Ends the life of `data` before the caller frees its memory. -/
  @[noinline] read (data : ModuleData) : BaseIO Bool := return data.isModule

/-- The problems of one file: its folder, its copyright header, its module flag. -/
def fileProblems (mod : Name) (path : System.FilePath) : IO (Array String) := do
  let mut out := #[]
  unless (stated :: proved).any (·.isPrefixOf mod) do
    out := out.push "is in no folder that the lakefile builds (Defs, Statements, Proofs, \
      ForMathlib)"
  let text := (← IO.FS.readFile path).replace "\r\n" "\n"
  let license := Mathlib.Linter.linter.style.header.license.defValue
  for (_, message) in Mathlib.Linter.copyrightHeaderChecks text license do
    out := out.push message
  match ← isModule? mod with
  | none => out := out.push "has no compiled file: run `lake build` first"
  | some false => out := out.push "does not opt into the module system: write `module` before \
      its imports"
  | some true => pure ()
  return out

/-- The names that a module of `mods` declares and another module of the environment declares
too. Lean accepts two equal theorems of one name, so the import does not show them all. -/
def clashes (env : Environment) (mods : Std.HashSet Name) : Array (Name × Name × Name) := Id.run do
  let names := env.header.moduleNames
  let mut owner : Std.HashMap Name Name := {}
  let mut out := #[]
  for i in [:names.size] do
    if mods.contains names[i]! then
      for c in env.header.moduleData[i]!.constNames do
        if let some other := owner[c]? then
          out := out.push (c, other, names[i]!)
        owner := owner.insert c names[i]!
  for i in [:names.size] do
    unless mods.contains names[i]! do
      for c in env.header.moduleData[i]!.constNames do
        if let some other := owner[c]? then
          out := out.push (c, other, names[i]!)
  -- Lean makes some auxiliary declarations, such as the equations of a definition, in each
  -- file that needs them.
  return out.filter fun (c, _, _) => !c.isInternalDetail && !isReservedName env c

/-- The problems of the declarations of `mods`, imported together, and how many declarations
were read. The environment is loaded with its extensions, in which Lean keeps the axioms of
every declaration of a compiled file: without them, `collectAxioms` reads all the proofs of
Mathlib that a declaration uses, for each one anew. -/
unsafe def declProblems (mods : Array Name) (sorryIn : Name → Bool) :
    IO (Nat × Array String) := do
  let mine : Std.HashSet Name := .ofArray mods
  enableInitializersExecution
  let env ← importModules (mods.map ({ module := · })) {} (trustLevel := 1024) (loadExts := true)
  let ctx := { fileName := "<audit>", fileMap := default }
  let mut out := #[]
  for (c, a, b) in clashes env mine do
    out := out.push s!"{c} is declared in both {a} and {b}"
  let mut count := 0
  for i in [:env.header.moduleNames.size] do
    let mod := env.header.moduleNames[i]!
    unless mine.contains mod do continue
    for c in env.header.moduleData[i]!.constNames do
      count := count + 1
      let (axs, _) ← (collectAxioms c : CoreM (Array Name)).toIO ctx { env }
      let sorryAllowed := sorryIn mod && (env.find? c matches some (.thmInfo _))
      let bad := axs.filter fun a => !allowed.contains a && !(a == ``sorryAx && sorryAllowed)
      unless bad.isEmpty do
        out := out.push s!"{c} ({mod}) rests on {", ".intercalate (bad.toList.map toString)}"
  return (count, out)

end ModernMath.Audit

open ModernMath.Audit in
/-- Run the audit from formal/lean. -/
unsafe def main (args : List String) : IO UInt32 := do
  let [which] := args | IO.eprintln "usage: Audit.lean proofs|statements"; return 2
  let some wanted := folders which | IO.eprintln "usage: Audit.lean proofs|statements"; return 2
  initSearchPath (← findSysroot)
  -- A file in no known folder is a problem of either run.
  let files := (← leanFiles "ModernMath").filter fun (mod, _) =>
    wanted.any (·.isPrefixOf mod) || !(stated :: proved).any (·.isPrefixOf mod)
  if files.isEmpty then
    IO.eprintln "audit: no Lean files in ModernMath/: run it from formal/lean"
    return 1
  let mut problems := #[]
  for (mod, path) in files do
    problems := problems ++ (← fileProblems mod path).map (s!"{path}: {·}")
  if problems.isEmpty then
    try
      let (count, found) ← declProblems (files.map (·.1)) stated.isPrefixOf
      IO.println s!"audit: read {count} declarations"
      problems := found
    catch e => problems := #[s!"the files cannot be imported together: {e}"]
  else
    IO.eprintln "audit: the declarations were not read, because of the problems of the files"
  for p in problems do
    IO.eprintln s!"audit: {p}"
  IO.println s!"audit of the {which}: {files.size} files, {problems.size} problems"
  return if problems.isEmpty then 0 else 1
