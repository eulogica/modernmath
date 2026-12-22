# The Tau Ceti pin and the axioms of the Tau Ceti declarations (21 December 2026)

This closes items C1 and C2 of [OBLIGATIONS.md](OBLIGATIONS.md). C2 asked whether the Tau Ceti declarations that ModernMath links to exist unchanged at the commit of
Tau Ceti that TauCetiRoadmap builds against. Nothing here was committed to Tau Ceti or
TauCetiRoadmap; their checkouts and the Lean workspace were outside the repository.

## The commits

- ModernMath pinned Tau Ceti `860c6c9a179f1e0b50ebf0c325d8c7ae5242a0f1` (6 December 2026,
  `formal/sources.yaml`, `formal/lean/lakefile.toml`). It now pins `f98bd9c3c` ("The move",
  below).
- TauCetiRoadmap `a47988c64e2efa5c54aed2e25890d6d3f5cb722a` builds against Tau Ceti
  `f98bd9c3c208db35fc8f57a4d28b8c152fb83008` (7 December 2026), the `rev` of `TauCeti` in its
  `lake-manifest.json`. The audit quoted it as `f98bd9c208db35fc8f57a4d28b8c152fb83008`,
  38 digits, which names no commit: the `3c` after `f98bd9c` was dropped.
- `860c6c9` is an ancestor of `f98bd9c3c`, 1,290 commits earlier, on Tau Ceti's `main`. The
  two have the same `lean-toolchain` (Lean 4.37.0-rc1), the same `lakefile.toml` and the same
  packages in `lake-manifest.json`, Mathlib `9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52` among
  them.

## What was checked, and how

The declarations are the 81 of `formal/data/tauceti.json`, every Tau Ceti declaration that
`formal/links/` names. The audit counted 62; commit `be51324` (batch A, operator theory) added
19. The audit also called the folder `formal/inventories/`.

1. **Source.** With `git diff` between the two commits: 40 of the 42 files that hold the
   declarations are byte-identical. The other two, `ModelTheory/RelationalConfiguration/Basic.lean`
   and `Topology.lean`, gain three theorems on finite cylinders (`measurableSet_setOf_forall_eval`,
   `isClopen_setOf_forall_eval`, `isTopologicalBasis_setOf_forall_eval`), an import and a
   rewritten module docstring. Of the 253 Tau Ceti files in the import closure of the 42 (the
   42 included), 16 changed, these two among them; at `f98bd9c3c` the closure has 6 more. `formal/tools/locate.py`, run on a checkout of
   `f98bd9c3c` (in a copy of `formal/` whose pin was changed to it), locates all 81, with the
   same code, statement, docstring, module and copyright notice; only
   `TauCeti.RelationalConfiguration.instMulActionPerm` moves, from line 422 to line 430.
2. **Lean.** The 42 modules were built with Lake (Lean 4.37.0-rc1, Mathlib `9a422c5` from its
   cache) at `860c6c9`, then at `f98bd9c3c` in the same checkout, with no error. At each
   commit a copy of `formal/lean/Extract.lean`, importing the 42 modules, read every
   declaration: its kind, its signature as Lean prints it, `collectAxioms` (what
   `#print axioms` prints), its declaration range, and the structural hashes (`Expr.hash`)
   of its type and of its value (the proof term, or the body of a definition). Lean found all
   81 at both commits. A declaration is *unchanged* below when its kind, printed signature
   and type hash are the same at both.
3. **The inventory.** `formal/data/tauceti-lean.json` was then written by the repository's
   own tools at ModernMath's pin, `860c6c9`: `formal/tools/lean_data.py input tauceti`, then
   `lake env lean ExtractTauCeti.lean` against the Tau Ceti checkout at `860c6c9` (whose
   Mathlib is the one `formal/lean/lakefile.toml` requires), then `lean_data.py output tauceti`. Its
   fields agree, declaration by declaration, with the copy's at `860c6c9`. It was written again
   the same way at `f98bd9c3c` when the pin moved ("The move").

## Results

All 81 declarations exist at `f98bd9c3c` unchanged: none changed and none is missing. The
hashes of their values (proofs and bodies) and their axioms are also the same at both commits. Every
declaration rests only on Lean's standard axioms: 74 on `propext`, `Classical.choice` and
`Quot.sound`; one on `propext` and `Quot.sound`; one on `Quot.sound`; five on none. None
depends on `sorryAx` or on any other axiom.

ModernMath's own Lean code imports two Tau Ceti modules,
`TauCeti.SetTheory.Descriptive.BorelReducibility` and `GenericErgodicity` (in
`formal/lean/ModernMath/{Statements,Proofs}/MathematicalLogic/BorelReducibility.lean`). Their
import closure, 10 Tau Ceti files, is byte-identical at the two commits. Copies of the three
files of that entry (`Defs`, `Statements`, `Proofs`), compiled one by one with `lean -o`
against the Tau Ceti checkout at `f98bd9c3c`, exit 0; the only warning is the `sorry` of the
statement file. At `f98bd9c3c`, `ModernMath.not_isSmooth_of_isGenericallyErgodic`, the theorem
that `formal/lean/comparator/03-mathematical-logic/09-borel-reducibility.json` checks, depends
on `propext`, `Classical.choice` and `Quot.sound`. `lake comparator` was not run, and the rest
of `formal/lean/ModernMath` imports no Tau Ceti module.

On 21 December 2026 the head of TauCetiRoadmap's `main`, `c1c913c51960aebfbfa449f401a95ca708952f2b`,
still pins Tau Ceti `f98bd9c3c` and Mathlib `9a422c5`.

## The move

On the maintainer's decision, on 21 December 2026 ModernMath's Tau Ceti pin moved to
`f98bd9c3c208db35fc8f57a4d28b8c152fb83008`: the `commit`, `date` and `licence_url` of `tauceti`
in `formal/sources.yaml` (the `LICENSE` file is the same at both commits) and the `rev` of
`TauCeti` in `formal/lean/lakefile.toml`. Then, as `formal/README.md` prescribes:

- `formal/tools/locate.py`, on the Tau Ceti checkout at `f98bd9c3c`, rewrote
  `formal/data/tauceti.json`. It changed only in its commit and in the lines of
  `TauCeti.RelationalConfiguration.instMulActionPerm` (421–426 to 429–434), and is
  byte-identical to the scratch copy's run of step 1.
- `lean_data.py input tauceti`, `lake env lean ExtractTauCeti.lean` against that checkout and
  `lean_data.py output tauceti` rewrote `formal/data/tauceti-lean.json`. Lean read all 81; the
  file changed only in its commit.
- The link of `def:logic-action`, the one link that names `instMulActionPerm`, was read again
  at `f98bd9c3c` against the definition in the entry (the action `σ • c = c.restrict σ⁻¹`,
  `perm_smul_def`, is the logic action of the definition), and its `checked` date set to
  21 December 2026.
- `formal/tools/ledger.py` rewrote `formal/LEDGER.md` and `formal/ledger.json` (the line of
  `instMulActionPerm`), and `formal/tools/formalization_yaml.py` rewrote
  `formal/lean/formalization.yaml` (the Tau Ceti revision).

With TauCetiRoadmap's manifest at `a47988c`, `roadmap.py`'s `tauceti_ids` now finds no pin of
TauCetiRoadmap that differs from ModernMath's, so `--tauceti-roadmap` prints no pin note.
Not done here: a build of the whole of `formal/lean` and `lake comparator` at the new pin.
`.github/workflows/certify.yml` runs both on a pull request or a push to `main` that changes
`formal/lean/`. The certificates are not made stale by the move: they record the Mathlib
commit and the text of ModernMath's own Lean files, not the Tau Ceti commit
(`formal/tools/formal.py`, `read_certificates`).

What this does not show: that each declaration states the ModernMath statement it is linked
to (C3); anything about the Tau Ceti declarations that ModernMath does not link to, or about
the other files of Tau Ceti that changed between the two commits.

| Declaration | Lean kind | File (`TauCeti/...`) | Lines at `860c6c9` | At `f98bd9c3c` | Axioms (`#print axioms`) |
|---|---|---|---|---|---|
| `BaireMeasurableSet.eventually_eventually_left_iff_mem_residual` | theorem | Topology/Baire/KuratowskiUlam.lean | 195-204 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `BaireMeasurableSet.eventually_eventually_right_iff_mem_residual` | theorem | Topology/Baire/KuratowskiUlam.lean | 221-229 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `ContinuousLinearMap.IsFredholm.add_of_isCompactOperator` | theorem | Analysis/Fredholm/CompactPerturbation.lean | 275-291 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `ContinuousLinearMap.IsFredholm.of_finite_ker_coker` | theorem | Analysis/Fredholm/ClosedRange.lean | 104-129 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `ContinuousLinearMap.index` | def | Topology/Algebra/Module/ContinuousLinearMap/Index.lean | 72-74 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `ContinuousLinearMap.index_add_of_isCompactOperator` | theorem | Analysis/Fredholm/CompactPerturbation.lean | 293-308 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `ContinuousLinearMap.index_one_sub_eq_zero` | theorem | Analysis/Fredholm/CompactPerturbation.lean | 310-321 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `ContinuousLinearMap.isClosed_range_of_finite_coker` | theorem | Analysis/Fredholm/ClosedRange.lean | 62-101 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `ContinuousOn.index_eq_of_isPreconnected` | theorem | Analysis/Fredholm/ContinuousFamily.lean | 74-82 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `FirstOrder.Language.BoundedFormulaInf` | inductive | ModelTheory/Infinitary/Syntax.lean | 72-90 | unchanged | none |
| `FirstOrder.Language.BoundedFormulaω` | def | ModelTheory/Infinitary/Syntax.lean | 92-94 | unchanged | none |
| `IsCompactOperator.exists_succ_eq_of_ascending_chain` | theorem | Analysis/Normed/Operator/Compact/RieszTheory.lean | 153-185 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `IsCompactOperator.finiteDimensional_ker_one_sub` | theorem | Analysis/Normed/Operator/Compact/RieszTheory.lean | 103-108 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `IsCompactOperator.finiteDimensional_quotient_range_one_sub` | theorem | Analysis/Normed/Operator/Compact/RieszTheory.lean | 277-290 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `IsCompactOperator.finite_spectrum_norm_ge` | theorem | Analysis/Normed/Operator/Compact/Spectrum.lean | 106-112 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `IsCompactOperator.isClosed_range_one_sub` | theorem | Analysis/Normed/Operator/Compact/RieszTheory.lean | 241-247 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `IsCompactOperator.zero_mem_spectrum` | theorem | Analysis/Normed/Operator/Compact/Spectrum.lean | 93-102 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `LinearMap.HasFiniteRange.isCompactOperator` | theorem | Analysis/Normed/Operator/Compact/Finite/Rank.lean | 50-60 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `MeasurableSet.exists_nat_bool_injection_of_not_countable` | theorem | MeasureTheory/Constructions/Polish/Perfect.lean | 49-58 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `MeasurableSet.mk_eq_continuum_of_not_countable` | theorem | MeasureTheory/Constructions/Polish/Perfect.lean | 60-67 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `MeasurableSet.vaughtTransform` | theorem | SetTheory/Descriptive/VaughtTransform.lean | 151-159 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `MeasureTheory.AnalyticSet.exists_measurable_uniformization` | theorem | MeasureTheory/MeasurableSpace/Uniformization.lean | 124-170 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `MeasureTheory.AnalyticSet.exists_nat_bool_injection_of_not_countable` | theorem | SetTheory/Descriptive/PerfectSet.lean | 99-109 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `MeasureTheory.analyticSet_setOf_orbitRel` | theorem | MeasureTheory/Constructions/Polish/Analytic.lean | 223-235 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `Path.index_eq` | theorem | Analysis/Fredholm/ContinuousFamily.lean | 92-97 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `Set.Countable.exists_polishSpace_forall_isClopen` | theorem | MeasureTheory/Constructions/Polish/BooleanSubalgebra.lean | 57-73 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `Set.smul_vaughtTransform` | theorem | SetTheory/Descriptive/VaughtTransform.lean | 230-235 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `Set.smul_vaughtTransform_univ` | theorem | SetTheory/Descriptive/VaughtTransform.lean | 237-240 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `Set.vaughtTransform` | def | SetTheory/Descriptive/VaughtTransform.lean | 101-104 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `Set.vaughtTransform_compl_left` | theorem | SetTheory/Descriptive/VaughtTransform.lean | 140-149 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `Set.vaughtTransform_iUnion_left` | theorem | SetTheory/Descriptive/VaughtTransform.lean | 126-131 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `Set.vaughtTransform_iUnion_right` | theorem | SetTheory/Descriptive/VaughtTransform.lean | 133-138 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `Set.vaughtTransform_subset` | theorem | SetTheory/Descriptive/VaughtTransform.lean | 110-114 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `Set.vaughtTransform_univ_eq_self` | theorem | SetTheory/Descriptive/VaughtTransform.lean | 254-263 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `Setoid.BorelBireducible` | def | SetTheory/Descriptive/BorelReducibility.lean | 286-288 | unchanged | none |
| `Setoid.BorelReducible` | def | SetTheory/Descriptive/BorelReducibility.lean | 211-214 | unchanged | none |
| `Setoid.BorelReducible.lift_mk_quotient_le` | theorem | SetTheory/Descriptive/BorelReducibility.lean | 258-262 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `Setoid.HasCantorAntichainOn.borelReducible_bot` | theorem | SetTheory/Descriptive/BorelReducibility.lean | 489-496 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `Setoid.IsSmooth` | def | SetTheory/Descriptive/BorelReducibility.lean | 344-346 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `Setoid.IsSmooth.measurableSet_setOf` | theorem | SetTheory/Descriptive/BorelReducibility.lean | 360-364 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `Setoid.borelReducibility_trichotomy` | theorem | SetTheory/Descriptive/NormalForms.lean | 44-54 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `Setoid.exists_invariant_measurableSet_separating` | theorem | SetTheory/Descriptive/InvariantSeparation.lean | 112-125 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `Setoid.hasCantorAntichainOn_iff_hasPerfectAntichainOn` | theorem | SetTheory/Descriptive/Antichain.lean | 258-263 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `Setoid.hasCantorAntichainOn_univ_of_isMeagre` | theorem | Topology/Baire/Mycielski.lean | 222-239 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `Setoid.isSmooth_iff_borelReducible_bot` | theorem | SetTheory/Descriptive/BorelReducibility.lean | 389-399 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `Setoid.isSmooth_iff_countablySeparated` | theorem | SetTheory/Descriptive/BorelReducibility.lean | 366-381 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `Setoid.isSmooth_of_isClosed` | theorem | SetTheory/Descriptive/ClosedEquivalence.lean | 92-96 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `Setoid.not_countablySeparated_quotient_of_isMeagre_or_mem_residual` | theorem | SetTheory/Descriptive/GenericErgodicity.lean | 125-148 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `Setoid.silver_dichotomy` | theorem | SetTheory/Descriptive/Silver.lean | 131-141 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `Setoid.silver_dichotomy_standardBorel` | theorem | SetTheory/Descriptive/Silver.lean | 143-153 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `TauCeti.CalkinAlgebra.isUnit_mk_iff` | theorem | Analysis/Fredholm/Calkin.lean | 49-59 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `TauCeti.RelationalConfiguration` | def | ModelTheory/RelationalConfiguration/Basic.lean | 83-85 | unchanged | none |
| `TauCeti.RelationalConfiguration.BorelComplete` | def | ModelTheory/RelationalConfiguration/BorelComplete.lean | 74-82 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `TauCeti.RelationalConfiguration.analyticSet_compl_wellOrderClass` | theorem | ModelTheory/RelationalConfiguration/WellOrder.lean | 213-257 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `TauCeti.RelationalConfiguration.analyticSet_setOf_isoSetoid` | theorem | ModelTheory/RelationalConfiguration/Isomorphism.lean | 264-270 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `TauCeti.RelationalConfiguration.borelComplete_graphClass` | theorem | ModelTheory/RelationalConfiguration/GraphClass.lean | 173-177 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `TauCeti.RelationalConfiguration.borelComplete_linearOrderClass` | theorem | ModelTheory/RelationalConfiguration/UnravelOrder.lean | 386-393 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `TauCeti.RelationalConfiguration.borelComplete_treeClass` | theorem | ModelTheory/RelationalConfiguration/UnravelTree.lean | 492-498 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `TauCeti.RelationalConfiguration.borelReducible_orbitRel_isoSetoid_universalLanguage` | theorem | ModelTheory/RelationalConfiguration/Universal.lean | 220-230 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `TauCeti.RelationalConfiguration.exists_measurableEmbedding_universalCode` | theorem | ModelTheory/RelationalConfiguration/Universal.lean | 209-218 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `TauCeti.RelationalConfiguration.exists_modelsOf_eq_iff` | theorem | ModelTheory/RelationalConfiguration/LopezEscobar.lean | 533-555 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `TauCeti.RelationalConfiguration.instContinuousSMulPerm` | theorem | ModelTheory/RelationalConfiguration/Topology.lean | 113-119 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `TauCeti.RelationalConfiguration.instMulActionPerm` | def | ModelTheory/RelationalConfiguration/Basic.lean | 421-426 | unchanged; moved to lines 429-434 | `propext`, `Classical.choice`, `Quot.sound` |
| `TauCeti.RelationalConfiguration.isClosed_linearOrderClass` | theorem | ModelTheory/RelationalConfiguration/OrderClass.lean | 100-102 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `TauCeti.RelationalConfiguration.isoSetoid_eq_orbitRel` | theorem | ModelTheory/RelationalConfiguration/Isomorphism.lean | 155-161 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `TauCeti.RelationalConfiguration.measurableSet_modelsOf` | theorem | ModelTheory/RelationalConfiguration/ModelsOf.lean | 284-289 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `TauCeti.RelationalConfiguration.modelsOf` | def | ModelTheory/RelationalConfiguration/ModelsOf.lean | 92-95 | unchanged | `Quot.sound` |
| `TauCeti.RelationalConfiguration.not_analyticSet_wellOrderClass` | theorem | ModelTheory/RelationalConfiguration/WellOrder.lean | 293-300 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `TauCeti.RelationalConfiguration.not_measurableSet_classIso_of_borelComplete` | theorem | ModelTheory/RelationalConfiguration/NotBorel.lean | 98-117 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `TauCeti.analyticSet_graph_iff_measurable` | theorem | MeasureTheory/Constructions/Polish/Graph.lean | 187-192 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `TauCeti.countable_infEquivAt_nat_iff_iso` | theorem | ModelTheory/BackAndForth/Karp.lean | 394-402 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `TauCeti.eZero` | def | SetTheory/Descriptive/EZero.lean | 84-87 | unchanged | `propext`, `Quot.sound` |
| `TauCeti.isFredholm_iff_exists_isCompactOperator_comp_sub_one` | theorem | Analysis/Fredholm/CompactPerturbation.lean | 266-273 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `TauCeti.isFredholm_iff_finite_ker_coker` | theorem | Analysis/Fredholm/ClosedRange.lean | 131-139 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `TauCeti.isFredholm_one_sub` | theorem | Analysis/Fredholm/CompactPerturbation.lean | 110-115 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `TauCeti.measurableSet_graph_iff_measurable` | theorem | MeasureTheory/Constructions/Polish/Graph.lean | 158-166 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `TauCeti.mycielski` | theorem | Topology/Baire/Mycielski.lean | 162-203 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `TauCeti.not_isSmooth_eZero` | theorem | SetTheory/Descriptive/EZero.lean | 205-208 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `TauCeti.realize_scottSentence_iff` | theorem | ModelTheory/Scott/Isomorphism.lean | 76-82 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `TauCeti.scott_isomorphism` | theorem | ModelTheory/Scott/Isomorphism.lean | 86-106 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
| `TauCeti.vitaliRel` | def | SetTheory/Descriptive/Vitali.lean | 73-77 | unchanged | `propext`, `Classical.choice`, `Quot.sound` |
