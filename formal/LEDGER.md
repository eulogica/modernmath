# Ledger of ModernMath's Lean code

This file is written by `formal/tools/ledger.py`; do not edit it by hand. It sorts every
declaration of Lean code that ModernMath contains or shows by provenance and human
review:

1. **Not reviewed by a person:** native to ModernMath (the library in
   `formal/lean/ModernMath`), with no current review in `formal/reviews.yaml`.
2. **Reviewed by a person, or from Mathlib or Tau Ceti:** native to ModernMath and
   reviewed by a person; or imported from Mathlib, whose code its own maintainers review
   before it is merged, or from Tau Ceti, whose code ModernMath accepts without review,
   as it accepts Mathlib's (`LEAN-PLAN.md`, "Decided").

A review covers a declaration's code as it was when it was made: if the code changes, the
declaration goes back to the first group until it is reviewed again. For ModernMath's own
code, the last column says how far it has gone towards Mathlib or Tau Ceti: where its folder
sends it (`ForMathlib/` to Mathlib, the files of the entries to a Tau Ceti roadmap) and the
stage recorded in `formal/upstream.yaml` (`formal/README.md`, "The way upstream"). Only the person who
made a review records it (`formal/README.md`, "The ledger"); the proofs themselves are
checked by machine, by `lake comparator` (`.github/workflows/certify.yml`), whatever the
group.


## Summary

| | Mathlib | Tau Ceti | ModernMath | All |
|---|---:|---:|---:|---:|
| 1. Not reviewed by a person | 0 | 0 | 22 | 22 |
| 2. Reviewed by a person, or from Mathlib or Tau Ceti | 3564 | 92 | 0 | 3656 |

## 1. Not reviewed by a person (ModernMath)

| Declaration | Library | Kind | File | ModernMath statements | Review | Upstream |
|---|---|---|---|---|---|---|
| `ModernMath.IsComplementedSubspace` | ModernMath | def | `ModernMath/Defs/FunctionalAnalysis/BairePrinciples.lean`, line 42 | `def:complemented-subspace` |  | candidate for a Tau Ceti roadmap |
| `ModernMath.IsGenericallyErgodic` | ModernMath | def | `ModernMath/Defs/MathematicalLogic/BorelReducibility.lean`, line 51 | `def:generically-ergodic` |  | candidate for a Tau Ceti roadmap |
| `ModernMath.uniform_boundedness` | ModernMath | theorem | `ModernMath/Proofs/FunctionalAnalysis/BairePrinciples.lean`, line 42 | `thm:uniform-boundedness` |  | candidate for a Tau Ceti roadmap |
| `ModernMath.open_mapping` | ModernMath | theorem | `ModernMath/Proofs/FunctionalAnalysis/BairePrinciples.lean`, line 49 | `thm:open-mapping` |  | candidate for a Tau Ceti roadmap |
| `ModernMath.inverse_mapping` | ModernMath | theorem | `ModernMath/Proofs/FunctionalAnalysis/BairePrinciples.lean`, line 60 | `cor:inverse-mapping` |  | candidate for a Tau Ceti roadmap |
| `ModernMath.closed_graph` | ModernMath | theorem | `ModernMath/Proofs/FunctionalAnalysis/BairePrinciples.lean`, line 67 | `thm:closed-graph` |  | candidate for a Tau Ceti roadmap |
| `ModernMath.closed_graph_of_tendsto_zero` | ModernMath | theorem | `ModernMath/Proofs/FunctionalAnalysis/BairePrinciples.lean`, line 74 | `thm:closed-graph` |  | candidate for a Tau Ceti roadmap |
| `ModernMath.not_isSmooth_of_isGenericallyErgodic` | ModernMath | theorem | `ModernMath/Proofs/MathematicalLogic/BorelReducibility.lean`, line 45 | `prop:generically-ergodic-not-smooth` |  | candidate for a Tau Ceti roadmap |
| `ModernMath.uniform_boundedness` | ModernMath | theorem | `ModernMath/Statements/FunctionalAnalysis/BairePrinciples.lean`, line 57 | `thm:uniform-boundedness` |  | candidate for a Tau Ceti roadmap |
| `ModernMath.uniform_boundedness_isMeagre` | ModernMath | theorem | `ModernMath/Statements/FunctionalAnalysis/BairePrinciples.lean`, line 64 | `thm:uniform-boundedness` |  | candidate for a Tau Ceti roadmap |
| `ModernMath.banach_steinhaus_limit` | ModernMath | theorem | `ModernMath/Statements/FunctionalAnalysis/BairePrinciples.lean`, line 71 | `cor:banach-steinhaus` |  | candidate for a Tau Ceti roadmap |
| `ModernMath.open_mapping` | ModernMath | theorem | `ModernMath/Statements/FunctionalAnalysis/BairePrinciples.lean`, line 80 | `thm:open-mapping` |  | candidate for a Tau Ceti roadmap |
| `ModernMath.inverse_mapping` | ModernMath | theorem | `ModernMath/Statements/FunctionalAnalysis/BairePrinciples.lean`, line 87 | `cor:inverse-mapping` |  | candidate for a Tau Ceti roadmap |
| `ModernMath.quotient_ker_equiv` | ModernMath | theorem | `ModernMath/Statements/FunctionalAnalysis/BairePrinciples.lean`, line 94 | `cor:inverse-mapping` |  | candidate for a Tau Ceti roadmap |
| `ModernMath.norm_le_of_bounded_linearEquiv` | ModernMath | theorem | `ModernMath/Statements/FunctionalAnalysis/BairePrinciples.lean`, line 104 | `cor:inverse-mapping` |  | candidate for a Tau Ceti roadmap |
| `ModernMath.closed_graph` | ModernMath | theorem | `ModernMath/Statements/FunctionalAnalysis/BairePrinciples.lean`, line 110 | `thm:closed-graph` |  | candidate for a Tau Ceti roadmap |
| `ModernMath.closed_graph_of_tendsto_zero` | ModernMath | theorem | `ModernMath/Statements/FunctionalAnalysis/BairePrinciples.lean`, line 117 | `thm:closed-graph` |  | candidate for a Tau Ceti roadmap |
| `ModernMath.isComplementedSubspace_iff` | ModernMath | theorem | `ModernMath/Statements/FunctionalAnalysis/BairePrinciples.lean`, line 126 | `prop:complemented-projections` |  | candidate for a Tau Ceti roadmap |
| `ModernMath.complement_of_idempotent` | ModernMath | theorem | `ModernMath/Statements/FunctionalAnalysis/BairePrinciples.lean`, line 137 | `prop:complemented-projections` |  | candidate for a Tau Ceti roadmap |
| `ModernMath.isBounded_iff_forall_dual` | ModernMath | theorem | `ModernMath/Statements/FunctionalAnalysis/BairePrinciples.lean`, line 152 | `cor:weakly-bounded` |  | candidate for a Tau Ceti roadmap |
| `ModernMath.isBounded_iff_forall_apply` | ModernMath | theorem | `ModernMath/Statements/FunctionalAnalysis/BairePrinciples.lean`, line 159 | `cor:weakly-bounded` |  | candidate for a Tau Ceti roadmap |
| `ModernMath.not_isSmooth_of_isGenericallyErgodic` | ModernMath | theorem | `ModernMath/Statements/MathematicalLogic/BorelReducibility.lean`, line 43 | `prop:generically-ergodic-not-smooth` |  | candidate for a Tau Ceti roadmap |

## 2. Reviewed by a person (ModernMath), or from Mathlib or Tau Ceti

| Declaration | Library | Kind | File | ModernMath statements | Review | Upstream |
|---|---|---|---|---|---|---|
| `AbsConvex` | Mathlib | def | `Mathlib/Analysis/LocallyConvex/AbsConvex.lean`, line 54 | `def:balanced-absorbent` | Mathlib |  |
| `Absorbent` | Mathlib | def | `Mathlib/Topology/Bornology/Absorbs.lean`, line 59 | `def:balanced-absorbent` | Mathlib |  |
| `Absorbs` | Mathlib | def | `Mathlib/Topology/Bornology/Absorbs.lean`, line 55 | `def:balanced-absorbent` | Mathlib |  |
| `Acc.cutExpand` | Mathlib | theorem | `Mathlib/Logic/Hydra.lean`, line 168 | `thm:hydra` | Mathlib |  |
| `Acc.of_fibration` | Mathlib | theorem | `Mathlib/Logic/Relation.lean`, line 200 | `prop:accessible-points` | Mathlib |  |
| `AccPt` | Mathlib | def | `Mathlib/Topology/Defs/Filter.lean`, line 289 | `def:accumulation-point` | Mathlib |  |
| `AccPt.isSuccLimit` | Mathlib | theorem | `Mathlib/Topology/Order/SuccPred.lean`, line 113 | `prop:order-topology-ordinals` | Mathlib |  |
| `AccPt.nhds_inter` | Mathlib | theorem | `Mathlib/Topology/Perfect.lean`, line 65 | `prop:preperfect-basic` | Mathlib |  |
| `AddMonoidHom.continuous_extension` | Mathlib | theorem | `Mathlib/Topology/Algebra/GroupCompletion.lean`, line 235 | `thm:raikov-completion` | Mathlib |  |
| `AddMonoidHom.extension` | Mathlib | def | `Mathlib/Topology/Algebra/GroupCompletion.lean`, line 218 | `thm:raikov-completion`, `thm:weil-completion` | Mathlib |  |
| `AddMonoidHom.extension_coe` | Mathlib | theorem | `Mathlib/Topology/Algebra/GroupCompletion.lean`, line 230 | `thm:raikov-completion` | Mathlib |  |
| `AlgHom.norm_toStrongDual_toNonUnitalAlgHom` | Mathlib | theorem | `Mathlib/Analysis/Normed/Algebra/Spectrum.lean`, line 831 | `thm:characters` | Mathlib |  |
| `AntilipschitzWith` | Mathlib | def | `Mathlib/Topology/MetricSpace/Antilipschitz.lean`, line 39 | `def:invertible-operator` | Mathlib |  |
| `BaireMeasurableSet` | Mathlib | def | `Mathlib/Topology/Baire/BaireMeasurable.lean`, line 88 | `def:baire-property` | Mathlib |  |
| `BaireMeasurableSet.compl` | Mathlib | theorem | `Mathlib/Topology/Baire/BaireMeasurable.lean`, line 107 | `prop:baire-property` | Mathlib |  |
| `BaireMeasurableSet.iUnion` | Mathlib | theorem | `Mathlib/Topology/Baire/BaireMeasurable.lean`, line 114 | `prop:baire-property` | Mathlib |  |
| `BaireMeasurableSet.iff_residualEq_isOpen` | Mathlib | theorem | `Mathlib/Topology/Baire/BaireMeasurable.lean`, line 179 | `def:baire-property`, `prop:baire-property` | Mathlib |  |
| `BaireMeasurableSet.preimage` | Mathlib | theorem | `Mathlib/Topology/Baire/BaireMeasurable.lean`, line 201 | `prop:baire-property` | Mathlib |  |
| `BaireMeasurableSet.residualEq_isOpen` | Mathlib | theorem | `Mathlib/Topology/Baire/BaireMeasurable.lean`, line 171 | `prop:baire-property` | Mathlib |  |
| `BaireSpace` | Mathlib | class | `Mathlib/Topology/Defs/Basic.lean`, line 245 | `def:baire-space` | Mathlib |  |
| `BaireSpace.instBarrelledSpace` | Mathlib | instance | `Mathlib/Analysis/LocallyConvex/Barrelled.lean`, line 122 | `thm:baire-barrelled` | Mathlib |  |
| `BaireSpace.of_completelyPseudoMetrizable` | Mathlib | instance | `Mathlib/Topology/Baire/CompleteMetrizable.lean`, line 30 | `thm:baire-barrelled`, `thm:baire-category` | Mathlib |  |
| `BaireSpace.of_t2Space_locallyCompactSpace` | Mathlib | instance | `Mathlib/Topology/Baire/LocallyCompactRegular.lean`, line 27 | `thm:baire-locally-compact` | Mathlib |  |
| `Balanced` | Mathlib | def | `Mathlib/Analysis/LocallyConvex/Basic.lean`, line 68 | `def:balanced-absorbent` | Mathlib |  |
| `Balanced.add` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/Basic.lean`, line 160 | `prop:balanced-sets` | Mathlib |  |
| `Balanced.closure` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/Basic.lean`, line 129 | `prop:balanced-sets` | Mathlib |  |
| `Balanced.image` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/Basic.lean`, line 169 | `prop:balanced-sets` | Mathlib |  |
| `Balanced.interior` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/Basic.lean`, line 270 | `prop:balanced-sets` | Mathlib |  |
| `Balanced.mulActionHom_preimage` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/Basic.lean`, line 120 | `prop:balanced-sets` | Mathlib |  |
| `Balanced.neg_mem_iff` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/Basic.lean`, line 153 | `prop:balanced-sets` | Mathlib |  |
| `Balanced.smul` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/Basic.lean`, line 137 | `prop:balanced-sets` | Mathlib |  |
| `Balanced.zero_mem` | Mathlib | lemma | `Mathlib/Analysis/LocallyConvex/BalancedCoreHull.lean`, line 151 | `prop:balanced-sets` | Mathlib |  |
| `BarrelledSpace` | Mathlib | class | `Mathlib/Analysis/LocallyConvex/Barrelled.lean`, line 90 | `def:barrelled-space` | Mathlib |  |
| `BddAbove` | Mathlib | def | `Mathlib/Order/Bounds/Defs.lean`, line 42 | `def:chain-partial-order`, `def:supremum-ordinals` | Mathlib |  |
| `BorelSpace` | Mathlib | class | `Mathlib/MeasureTheory/Constructions/BorelSpace/Basic.lean`, line 114 | `def:borel-sets` | Mathlib |  |
| `Bornology.IsVonNBounded` | Mathlib | def | `Mathlib/Analysis/LocallyConvex/Bounded.lean`, line 60 | `def:von-neumann-bounded` | Mathlib |  |
| `Bornology.IsVonNBounded.add` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/Bounded.lean`, line 123 | `prop:bounded-sets` | Mathlib |  |
| `Bornology.IsVonNBounded.closure` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/Bounded.lean`, line 267 | `prop:bounded-closure` | Mathlib |  |
| `Bornology.IsVonNBounded.image` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/Bounded.lean`, line 194 | `prop:bounded-continuity`, `prop:bounded-sets` | Mathlib |  |
| `Bornology.IsVonNBounded.neg` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/Bounded.lean`, line 135 | `prop:bounded-sets` | Mathlib |  |
| `Bornology.IsVonNBounded.smul_tendsto_zero` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/Bounded.lean`, line 206 | `prop:bounded-sequences` | Mathlib |  |
| `Bornology.IsVonNBounded.subset` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/Bounded.lean`, line 80 | `prop:bounded-sets` | Mathlib |  |
| `Bornology.IsVonNBounded.union` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/Bounded.lean`, line 89 | `prop:bounded-sets` | Mathlib |  |
| `Bornology.isVonNBounded_iUnion` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/Bounded.lean`, line 103 | `prop:bounded-sets` | Mathlib |  |
| `Bornology.isVonNBounded_iff` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/Bounded.lean`, line 70 | `def:von-neumann-bounded`, `lem:bounded-scalars` | Mathlib |  |
| `Bornology.isVonNBounded_iff_smul_tendsto_zero` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/Bounded.lean`, line 239 | `prop:bounded-sequences` | Mathlib |  |
| `CantorScheme.Antitone` | Mathlib | def | `Mathlib/Topology/MetricSpace/CantorScheme.lean`, line 62 | `def:scheme` | Mathlib |  |
| `CantorScheme.Antitone.closureAntitone` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/CantorScheme.lean`, line 86 | `prop:induced-map` | Mathlib |  |
| `CantorScheme.ClosureAntitone` | Mathlib | def | `Mathlib/Topology/MetricSpace/CantorScheme.lean`, line 67 | `def:scheme` | Mathlib |  |
| `CantorScheme.ClosureAntitone.antitone` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/CantorScheme.lean`, line 83 | `prop:induced-map` | Mathlib |  |
| `CantorScheme.ClosureAntitone.map_of_vanishingDiam` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/CantorScheme.lean`, line 157 | `prop:induced-map` | Mathlib |  |
| `CantorScheme.Disjoint` | Mathlib | def | `Mathlib/Topology/MetricSpace/CantorScheme.lean`, line 71 | `def:scheme` | Mathlib |  |
| `CantorScheme.Disjoint.map_injective` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/CantorScheme.lean`, line 91 | `prop:induced-map` | Mathlib |  |
| `CantorScheme.VanishingDiam` | Mathlib | def | `Mathlib/Topology/MetricSpace/CantorScheme.lean`, line 118 | `def:scheme` | Mathlib |  |
| `CantorScheme.VanishingDiam.map_continuous` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/CantorScheme.lean`, line 138 | `prop:induced-map` | Mathlib |  |
| `CantorScheme.inducedMap` | Mathlib | def | `Mathlib/Topology/MetricSpace/CantorScheme.lean`, line 56 | `def:induced-map` | Mathlib |  |
| `CantorScheme.map_mem` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/CantorScheme.lean`, line 78 | `def:induced-map` | Mathlib |  |
| `Cardinal` | Mathlib | def | `Mathlib/SetTheory/Cardinal/Defs.lean`, line 83 | `def:cardinality` | Mathlib |  |
| `Cardinal.Categorical` | Mathlib | def | `Mathlib/ModelTheory/Satisfiability.lean`, line 505 | `def:categorical-theory` | Mathlib |  |
| `Cardinal.Categorical.isComplete` | Mathlib | theorem | `Mathlib/ModelTheory/Satisfiability.lean`, line 509 | `thm:vaught-test` | Mathlib |  |
| `Cardinal.IsInaccessible` | Mathlib | structure | `Mathlib/SetTheory/Cardinal/Regular.lean`, line 309 | `def:regular-cardinal` | Mathlib |  |
| `Cardinal.IsInaccessible.aleph_ord` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Regular.lean`, line 366 | `prop:inaccessible-cardinals` | Mathlib |  |
| `Cardinal.IsInaccessible.beth_ord` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Regular.lean`, line 354 | `prop:inaccessible-cardinals` | Mathlib |  |
| `Cardinal.IsInaccessible.isRegular` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Regular.lean`, line 326 | `prop:inaccessible-cardinals` | Mathlib |  |
| `Cardinal.IsInaccessible.isSuccLimit` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Regular.lean`, line 332 | `prop:inaccessible-cardinals` | Mathlib |  |
| `Cardinal.IsInaccessible.preBeth_ord` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Regular.lean`, line 343 | `prop:inaccessible-hierarchy` | Mathlib |  |
| `Cardinal.IsInaccessible.univ` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Regular.lean`, line 340 | `rem:inaccessible-existence`, `rem:zfset-mathlib` | Mathlib |  |
| `Cardinal.IsRegular` | Mathlib | structure | `Mathlib/SetTheory/Cardinal/Regular.lean`, line 40 | `def:regular-cardinal` | Mathlib |  |
| `Cardinal.IsSingular` | Mathlib | structure | `Mathlib/SetTheory/Cardinal/Regular.lean`, line 225 | `def:regular-cardinal` | Mathlib |  |
| `Cardinal.IsSingular.aleph_omega0_le` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Regular.lean`, line 300 | `prop:regular-singular-cardinals` | Mathlib |  |
| `Cardinal.IsSingular.isSuccLimit` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Regular.lean`, line 267 | `prop:regular-singular-cardinals` | Mathlib |  |
| `Cardinal.IsStrongLimit` | Mathlib | structure | `Mathlib/SetTheory/Cardinal/Order.lean`, line 429 | `def:strong-limit-cardinal` | Mathlib |  |
| `Cardinal.IsStrongLimit.isSuccLimit` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Order.lean`, line 437 | `prop:limit-cardinals` | Mathlib |  |
| `Cardinal.IsStrongPrelimit` | Mathlib | def | `Mathlib/SetTheory/Cardinal/Order.lean`, line 421 | `def:strong-limit-cardinal` | Mathlib |  |
| `Cardinal.add_def` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Defs.lean`, line 255 | `def:cardinal-operations` | Mathlib |  |
| `Cardinal.add_eq_left_iff` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 307 | `prop:cardinal-cancellation` | Mathlib |  |
| `Cardinal.add_eq_max` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 249 | `thm:cardinal-absorption` | Mathlib |  |
| `Cardinal.add_eq_max'` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 255 | `thm:cardinal-absorption` | Mathlib |  |
| `Cardinal.add_le_add_iff_of_lt_aleph0` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 481 | `prop:cardinal-cancellation` | Mathlib |  |
| `Cardinal.add_le_of_le` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 278 | `thm:cardinal-absorption` | Mathlib |  |
| `Cardinal.add_lt_add` | Mathlib | lemma | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 504 | `prop:cardinal-cancellation` | Mathlib |  |
| `Cardinal.add_lt_aleph0_iff` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Basic.lean`, line 450 | `prop:finite-cardinals` | Mathlib |  |
| `Cardinal.add_lt_of_lt` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 281 | `thm:cardinal-absorption` | Mathlib |  |
| `Cardinal.add_one_eq` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 335 | `prop:finite-cardinals` | Mathlib |  |
| `Cardinal.add_right_inj_of_lt_aleph0` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 470 | `prop:cardinal-cancellation` | Mathlib |  |
| `Cardinal.aleph` | Mathlib | def | `Mathlib/SetTheory/Cardinal/Aleph.lean`, line 408 | `def:aleph-numbers` | Mathlib |  |
| `Cardinal.aleph0` | Mathlib | def | `Mathlib/SetTheory/Cardinal/Defs.lean`, line 484 | `def:cardinality` | Mathlib |  |
| `Cardinal.aleph0_add_aleph0` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Basic.lean`, line 547 | `prop:countable-sets` | Mathlib |  |
| `Cardinal.aleph0_add_nat` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Basic.lean`, line 575 | `prop:countable-sets` | Mathlib |  |
| `Cardinal.aleph0_le_of_isSuccLimit` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Basic.lean`, line 381 | `prop:limit-cardinals` | Mathlib |  |
| `Cardinal.aleph0_lt_continuum` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Continuum.lean`, line 65 | `thm:continuum-cardinality` | Mathlib |  |
| `Cardinal.aleph0_mul_aleph0` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Basic.lean`, line 550 | `prop:countable-sets` | Mathlib |  |
| `Cardinal.aleph0_power_aleph0` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Continuum.lean`, line 169 | `thm:continuum-cardinality` | Mathlib |  |
| `Cardinal.aleph_le_beth` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Aleph.lean`, line 733 | `prop:beth-numbers` | Mathlib |  |
| `Cardinal.aleph_limit` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Aleph.lean`, line 465 | `def:aleph-numbers` | Mathlib |  |
| `Cardinal.aleph_lt_aleph` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Aleph.lean`, line 433 | `prop:aleph-numbers` | Mathlib |  |
| `Cardinal.aleph_one_le_continuum` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Continuum.lean`, line 85 | `thm:continuum-cardinality` | Mathlib |  |
| `Cardinal.aleph_zero` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Aleph.lean`, line 450 | `def:aleph-numbers` | Mathlib |  |
| `Cardinal.bddAbove_iff_small` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Basic.lean`, line 158 | `cor:cardinals-unbounded` | Mathlib |  |
| `Cardinal.beth` | Mathlib | def | `Mathlib/SetTheory/Cardinal/Aleph.lean`, line 689 | `def:beth-numbers` | Mathlib |  |
| `Cardinal.beth_add_one` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Aleph.lean`, line 720 | `def:beth-numbers` | Mathlib |  |
| `Cardinal.beth_eq_preBeth` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Aleph.lean`, line 695 | `prop:hierarchy-cardinality` | Mathlib |  |
| `Cardinal.beth_limit` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Aleph.lean`, line 730 | `def:beth-numbers` | Mathlib |  |
| `Cardinal.beth_one` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Continuum.lean`, line 72 | `prop:beth-numbers` | Mathlib |  |
| `Cardinal.beth_strictMono` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Aleph.lean`, line 701 | `prop:beth-numbers`, `prop:inaccessible-cardinals` | Mathlib |  |
| `Cardinal.beth_zero` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Aleph.lean`, line 716 | `def:beth-numbers` | Mathlib |  |
| `Cardinal.canonicallyOrderedAdd` | Mathlib | instance | `Mathlib/SetTheory/Cardinal/Order.lean`, line 287 | `prop:cardinal-operations-laws` | Mathlib |  |
| `Cardinal.cantor` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Order.lean`, line 332 | `cor:cardinals-unbounded`, `thm:cantor-cardinality` | Mathlib |  |
| `Cardinal.cantor'` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Basic.lean`, line 308 | `thm:cantor-cardinality` | Mathlib |  |
| `Cardinal.card_iUnion_lt_iff_forall_of_isRegular` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Regular.lean`, line 151 | `prop:regular-singular-cardinals` | Mathlib |  |
| `Cardinal.card_le_of` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Basic.lean`, line 303 | `prop:finite-cardinals` | Mathlib |  |
| `Cardinal.card_lt_card_of_right_finite` | Mathlib | lemma | `Mathlib/SetTheory/Cardinal/Basic.lean`, line 833 | `prop:finite-cardinals` | Mathlib |  |
| `Cardinal.card_ord` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Basic.lean`, line 1009 | `prop:cardinality-basic` | Mathlib |  |
| `Cardinal.ciSup_add_ciSup` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 411 | `prop:cardinal-cancellation` | Mathlib |  |
| `Cardinal.ciSup_mul_ciSup` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 439 | `prop:cardinal-cancellation` | Mathlib |  |
| `Cardinal.commSemiring` | Mathlib | instance | `Mathlib/SetTheory/Cardinal/Order.lean`, line 216 | `prop:cardinal-operations-laws`, `prop:finite-cardinals` | Mathlib |  |
| `Cardinal.continuum` | Mathlib | def | `Mathlib/SetTheory/Cardinal/Continuum.lean`, line 31 | `thm:continuum-cardinality` | Mathlib |  |
| `Cardinal.continuum_add_self` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Continuum.lean`, line 111 | `thm:continuum-cardinality` | Mathlib |  |
| `Cardinal.continuum_mul_self` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Continuum.lean`, line 136 | `thm:continuum-cardinality` | Mathlib |  |
| `Cardinal.continuum_power_aleph0` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Continuum.lean`, line 177 | `thm:continuum-cardinality` | Mathlib |  |
| `Cardinal.countable_Iio_of_lt_omega_one` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Aleph.lean`, line 542 | `prop:aleph-numbers` | Mathlib |  |
| `Cardinal.denumerable_iff` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Basic.lean`, line 534 | `prop:countable-sets` | Mathlib |  |
| `Cardinal.dvd_of_le_of_aleph0_le` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 175 | `prop:cardinal-divisibility` | Mathlib |  |
| `Cardinal.empty_infinite_Theory_isComplete` | Mathlib | theorem | `Mathlib/ModelTheory/Satisfiability.lean`, line 530 | `prop:infinite-sets-complete` | Mathlib |  |
| `Cardinal.empty_theory_categorical` | Mathlib | theorem | `Mathlib/ModelTheory/Satisfiability.lean`, line 527 | `prop:empty-language-categorical` | Mathlib |  |
| `Cardinal.enat_gc` | Mathlib | lemma | `Mathlib/SetTheory/Cardinal/ENat.lean`, line 225 | `prop:number-of-elements` | Mathlib |  |
| `Cardinal.eq` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Defs.lean`, line 116 | `prop:cardinality-basic` | Mathlib |  |
| `Cardinal.eq_of_add_eq_of_aleph0_le` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 292 | `prop:cardinal-cancellation` | Mathlib |  |
| `Cardinal.eventuallyConst_of_antitone` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/EventuallyConst.lean`, line 62 | `prop:eventually-constant` | Mathlib |  |
| `Cardinal.eventuallyConst_of_monotone` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/EventuallyConst.lean`, line 58 | `prop:eventually-constant` | Mathlib |  |
| `Cardinal.exists_finset_eq_card` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Basic.lean`, line 289 | `prop:finite-cardinals` | Mathlib |  |
| `Cardinal.exists_infinite_fiber` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Pigeonhole.lean`, line 83 | `thm:infinite-pigeonhole` | Mathlib |  |
| `Cardinal.exists_rel_mk_fibers_lt` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 380 | `prop:small-subsets` | Mathlib |  |
| `Cardinal.exists_uncountable_fiber` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Pigeonhole.lean`, line 100 | `thm:infinite-pigeonhole` | Mathlib |  |
| `Cardinal.extend_function_finite` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 917 | `prop:small-subsets` | Mathlib |  |
| `Cardinal.extend_function_of_lt` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 924 | `prop:small-subsets` | Mathlib |  |
| `Cardinal.iSup_le_sum` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Order.lean`, line 464 | `prop:cardinal-operations-laws` | Mathlib |  |
| `Cardinal.iSup_lt_of_lt_cof_ord` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Ordinal.lean`, line 293 | `prop:cofinality-ordinals` | Mathlib |  |
| `Cardinal.infinite_iff` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Basic.lean`, line 511 | `prop:finite-cardinals` | Mathlib |  |
| `Cardinal.infinite_pigeonhole` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Pigeonhole.lean`, line 32 | `thm:infinite-pigeonhole` | Mathlib |  |
| `Cardinal.infinite_pigeonhole_card` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Pigeonhole.lean`, line 47 | `thm:infinite-pigeonhole` | Mathlib |  |
| `Cardinal.infinite_pigeonhole_card_lt` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Pigeonhole.lean`, line 71 | `thm:infinite-pigeonhole` | Mathlib |  |
| `Cardinal.isNormal_aleph` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Aleph.lean`, line 462 | `prop:aleph-numbers` | Mathlib |  |
| `Cardinal.isNormal_beth` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Aleph.lean`, line 727 | `prop:beth-numbers` | Mathlib |  |
| `Cardinal.isOrderedRing` | Mathlib | instance | `Mathlib/SetTheory/Cardinal/Order.lean`, line 298 | `prop:cardinal-operations-laws` | Mathlib |  |
| `Cardinal.isPrimePow_iff` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Divisibility.lean`, line 101 | `prop:cardinal-divisibility` | Mathlib |  |
| `Cardinal.isRegular_aleph0` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Regular.lean`, line 70 | `prop:regular-singular-cardinals` | Mathlib |  |
| `Cardinal.isRegular_aleph_add_one` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Regular.lean`, line 115 | `thm:successor-cardinal-regular` | Mathlib |  |
| `Cardinal.isRegular_cof` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Regular.lean`, line 62 | `prop:regular-singular-cardinals` | Mathlib |  |
| `Cardinal.isRegular_succ` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Regular.lean`, line 77 | `thm:successor-cardinal-regular` | Mathlib |  |
| `Cardinal.isSingular_aleph_iff` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Regular.lean`, line 288 | `prop:regular-singular-cardinals` | Mathlib |  |
| `Cardinal.isSingular_aleph_omega0` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Regular.lean`, line 298 | `prop:regular-singular-cardinals` | Mathlib |  |
| `Cardinal.isStrongLimit_aleph0` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Basic.lean`, line 385 | `prop:limit-cardinals` | Mathlib |  |
| `Cardinal.isStrongLimit_beth` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Aleph.lean`, line 752 | `prop:beth-numbers` | Mathlib |  |
| `Cardinal.isSuccLimit_aleph0` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Basic.lean`, line 367 | `prop:limit-cardinals` | Mathlib |  |
| `Cardinal.isSuccLimit_iff` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Order.lean`, line 411 | `def:successor-cardinal` | Mathlib |  |
| `Cardinal.isSuccLimit_ord` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 984 | `prop:finite-cardinals` | Mathlib |  |
| `Cardinal.le_aleph_ord` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Aleph.lean`, line 491 | `prop:aleph-numbers` | Mathlib |  |
| `Cardinal.le_beth_ord` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Aleph.lean`, line 748 | `prop:beth-numbers` | Mathlib |  |
| `Cardinal.le_def` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Order.lean`, line 103 | `prop:cardinality-basic` | Mathlib |  |
| `Cardinal.le_mk_iff_exists_set` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Order.lean`, line 115 | `prop:cardinality-basic` | Mathlib |  |
| `Cardinal.le_of_dvd` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 170 | `prop:cardinal-divisibility` | Mathlib |  |
| `Cardinal.le_range_of_union_finset_eq_univ` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Pigeonhole.lean`, line 113 | `thm:infinite-pigeonhole` | Mathlib |  |
| `Cardinal.linearOrder` | Mathlib | instance | `Mathlib/SetTheory/Cardinal/Order.lean`, line 96 | `thm:cardinal-comparability` | Mathlib |  |
| `Cardinal.lt_aleph0` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Basic.lean`, line 340 | `prop:finite-cardinals` | Mathlib |  |
| `Cardinal.lt_aleph0_iff_finite` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Basic.lean`, line 400 | `prop:finite-cardinals` | Mathlib |  |
| `Cardinal.lt_aleph_one_iff` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Aleph.lean`, line 528 | `prop:aleph-numbers` | Mathlib |  |
| `Cardinal.lt_cof_ord_power` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Ordinal.lean`, line 420 | `thm:koenig-cofinality` | Mathlib |  |
| `Cardinal.lt_omega_iff_card_lt` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Aleph.lean`, line 516 | `prop:aleph-numbers` | Mathlib |  |
| `Cardinal.lt_ord` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Basic.lean`, line 1031 | `prop:cardinality-basic` | Mathlib |  |
| `Cardinal.lt_power_cof_ord` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Ordinal.lean`, line 409 | `thm:koenig-cofinality` | Mathlib |  |
| `Cardinal.lt_wf` | Mathlib | instance | `Mathlib/SetTheory/Cardinal/Order.lean`, line 355 | `thm:cardinal-comparability` | Mathlib |  |
| `Cardinal.mk` | Mathlib | def | `Mathlib/SetTheory/Cardinal/Defs.lean`, line 89 | `def:cardinality` | Mathlib |  |
| `Cardinal.mkRat` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Rat.lean`, line 29 | `prop:countable-sets` | Mathlib |  |
| `Cardinal.mk_Icc_real` | Mathlib | theorem | `Mathlib/Analysis/Real/Cardinality.lean`, line 260 | `thm:continuum-cardinality` | Mathlib |  |
| `Cardinal.mk_Ici_real` | Mathlib | theorem | `Mathlib/Analysis/Real/Cardinality.lean`, line 230 | `thm:continuum-cardinality` | Mathlib |  |
| `Cardinal.mk_Ico_real` | Mathlib | theorem | `Mathlib/Analysis/Real/Cardinality.lean`, line 256 | `thm:continuum-cardinality` | Mathlib |  |
| `Cardinal.mk_Iic_lt` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 341 | `prop:small-subsets` | Mathlib |  |
| `Cardinal.mk_Iic_real` | Mathlib | theorem | `Mathlib/Analysis/Real/Cardinality.lean`, line 241 | `thm:continuum-cardinality` | Mathlib |  |
| `Cardinal.mk_Iio_real` | Mathlib | theorem | `Mathlib/Analysis/Real/Cardinality.lean`, line 234 | `thm:continuum-cardinality` | Mathlib |  |
| `Cardinal.mk_Ioc_real` | Mathlib | theorem | `Mathlib/Analysis/Real/Cardinality.lean`, line 264 | `thm:continuum-cardinality` | Mathlib |  |
| `Cardinal.mk_Ioi_real` | Mathlib | theorem | `Mathlib/Analysis/Real/Cardinality.lean`, line 210 | `thm:continuum-cardinality` | Mathlib |  |
| `Cardinal.mk_Ioo_real` | Mathlib | theorem | `Mathlib/Analysis/Real/Cardinality.lean`, line 245 | `thm:continuum-cardinality` | Mathlib |  |
| `Cardinal.mk_arrow` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Defs.lean`, line 290 | `prop:cardinality-set-operations` | Mathlib |  |
| `Cardinal.mk_biUnion_le_of_le` | Mathlib | lemma | `Mathlib/SetTheory/Cardinal/Ordinal.lean`, line 38 | `thm:cardinal-absorption` | Mathlib |  |
| `Cardinal.mk_bounded_set_le` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 813 | `prop:infinite-cardinal-powers` | Mathlib |  |
| `Cardinal.mk_bounded_set_le_of_infinite` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 780 | `prop:infinite-cardinal-powers` | Mathlib |  |
| `Cardinal.mk_bounded_subset` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Ordinal.lean`, line 355 | `prop:strong-limit-small-subsets` | Mathlib |  |
| `Cardinal.mk_compl_finset_of_infinite` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 871 | `prop:small-subsets` | Mathlib |  |
| `Cardinal.mk_compl_of_infinite` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 867 | `prop:small-subsets` | Mathlib |  |
| `Cardinal.mk_complex` | Mathlib | theorem | `Mathlib/Analysis/Complex/Cardinality.lean`, line 28 | `thm:continuum-cardinality` | Mathlib |  |
| `Cardinal.mk_embedding_eq_arrow_of_le` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 715 | `prop:function-sets-cardinality` | Mathlib |  |
| `Cardinal.mk_equiv_of_eq` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 703 | `prop:function-sets-cardinality` | Mathlib |  |
| `Cardinal.mk_filter_of_finite` | Mathlib | theorem | `Mathlib/Order/Filter/Ultrafilter/Cardinality.lean`, line 34 | `thm:number-of-ultrafilters` | Mathlib |  |
| `Cardinal.mk_filter_of_infinite` | Mathlib | theorem | `Mathlib/Order/Filter/Ultrafilter/Cardinality.lean`, line 125 | `thm:number-of-ultrafilters` | Mathlib |  |
| `Cardinal.mk_finset_of_infinite` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 772 | `thm:finite-sequences-cardinality` | Mathlib |  |
| `Cardinal.mk_finsupp_of_infinite` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Finsupp.lean`, line 45 | `thm:finite-sequences-cardinality` | Mathlib |  |
| `Cardinal.mk_finsupp_of_infinite'` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Finsupp.lean`, line 58 | `thm:finite-sequences-cardinality` | Mathlib |  |
| `Cardinal.mk_freeAddCommGroup` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Free.lean`, line 103 | `prop:free-constructions-cardinality` | Mathlib |  |
| `Cardinal.mk_freeCommRing` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Free.lean`, line 115 | `prop:free-constructions-cardinality` | Mathlib |  |
| `Cardinal.mk_freeGroup` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Free.lean`, line 86 | `prop:free-constructions-cardinality` | Mathlib |  |
| `Cardinal.mk_freeMonoid` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Free.lean`, line 82 | `prop:free-constructions-cardinality` | Mathlib |  |
| `Cardinal.mk_freeRing` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Free.lean`, line 111 | `prop:free-constructions-cardinality` | Mathlib |  |
| `Cardinal.mk_iUnion_eq_sum_mk` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Basic.lean`, line 727 | `prop:cardinality-set-operations` | Mathlib |  |
| `Cardinal.mk_iUnion_le` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Basic.lean`, line 741 | `prop:cardinality-set-operations`, `thm:cardinal-absorption` | Mathlib |  |
| `Cardinal.mk_iUnion_le_sum_mk` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Basic.lean`, line 715 | `prop:cardinality-set-operations` | Mathlib |  |
| `Cardinal.mk_image_eq_of_injOn` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Basic.lean`, line 687 | `prop:cardinality-basic` | Mathlib |  |
| `Cardinal.mk_image_le` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Basic.lean`, line 652 | `prop:cardinality-basic` | Mathlib |  |
| `Cardinal.mk_int` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Basic.lean`, line 593 | `prop:countable-sets` | Mathlib |  |
| `Cardinal.mk_le_aleph0_iff` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Basic.lean`, line 418 | `prop:countable-sets` | Mathlib |  |
| `Cardinal.mk_le_mk_mul_of_mk_preimage_le` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Order.lean`, line 484 | `prop:cardinality-set-operations` | Mathlib |  |
| `Cardinal.mk_le_of_surjective` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Order.lean`, line 112 | `prop:cardinality-basic` | Mathlib |  |
| `Cardinal.mk_list_eq_max` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 746 | `thm:finite-sequences-cardinality` | Mathlib |  |
| `Cardinal.mk_list_eq_mk` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 734 | `thm:finite-sequences-cardinality` | Mathlib |  |
| `Cardinal.mk_multiset_of_nonempty` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Finsupp.lean`, line 67 | `thm:finite-sequences-cardinality` | Mathlib |  |
| `Cardinal.mk_of_countable_eventually_mem` | Mathlib | lemma | `Mathlib/SetTheory/Cardinal/CountableCover.lean`, line 97 | `prop:countable-cover-cardinality` | Mathlib |  |
| `Cardinal.mk_perm_eq_self_power` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 675 | `prop:function-sets-cardinality` | Mathlib |  |
| `Cardinal.mk_perm_eq_two_power` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 686 | `prop:function-sets-cardinality` | Mathlib |  |
| `Cardinal.mk_pi` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Defs.lean`, line 412 | `prop:cardinality-set-operations` | Mathlib |  |
| `Cardinal.mk_preimage_of_injective` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Basic.lean`, line 910 | `prop:cardinality-basic` | Mathlib |  |
| `Cardinal.mk_preimage_of_subset_range` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Basic.lean`, line 915 | `prop:cardinality-basic` | Mathlib |  |
| `Cardinal.mk_prod` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Defs.lean`, line 280 | `prop:cardinality-set-operations` | Mathlib |  |
| `Cardinal.mk_real` | Mathlib | theorem | `Mathlib/Analysis/Real/Cardinality.lean`, line 186 | `prop:beth-numbers`, `thm:continuum-cardinality` | Mathlib |  |
| `Cardinal.mk_sdiff_eq_left'` | Mathlib | lemma | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 843 | `prop:small-subsets` | Mathlib |  |
| `Cardinal.mk_set` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Order.lean`, line 261 | `prop:cardinality-set-operations` | Mathlib |  |
| `Cardinal.mk_set_le` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Order.lean`, line 122 | `prop:cardinality-basic` | Mathlib |  |
| `Cardinal.mk_set_nat` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Continuum.lean`, line 77 | `thm:continuum-cardinality` | Mathlib |  |
| `Cardinal.mk_sigma` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Defs.lean`, line 345 | `prop:cardinality-set-operations` | Mathlib |  |
| `Cardinal.mk_subset_mk_lt_cof` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Ordinal.lean`, line 383 | `prop:strong-limit-small-subsets` | Mathlib |  |
| `Cardinal.mk_subtype_le_of_countable_eventually_mem` | Mathlib | lemma | `Mathlib/SetTheory/Cardinal/CountableCover.lean`, line 74 | `prop:countable-cover-cardinality` | Mathlib |  |
| `Cardinal.mk_sum_compl` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Basic.lean`, line 816 | `prop:cardinality-set-operations` | Mathlib |  |
| `Cardinal.mk_surjective_eq_arrow_of_le` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 728 | `prop:function-sets-cardinality` | Mathlib |  |
| `Cardinal.mk_surjective_eq_zero_iff` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 663 | `prop:cardinality-basic` | Mathlib |  |
| `Cardinal.mk_ultrafilter_of_finite` | Mathlib | theorem | `Mathlib/Order/Filter/Ultrafilter/Cardinality.lean`, line 29 | `thm:number-of-ultrafilters` | Mathlib |  |
| `Cardinal.mk_ultrafilter_of_infinite` | Mathlib | theorem | `Mathlib/Order/Filter/Ultrafilter/Cardinality.lean`, line 108 | `thm:number-of-ultrafilters` | Mathlib |  |
| `Cardinal.mk_union_add_mk_inter` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Basic.lean`, line 791 | `prop:cardinality-set-operations` | Mathlib |  |
| `Cardinal.mk_union_le` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Basic.lean`, line 798 | `prop:cardinality-set-operations` | Mathlib |  |
| `Cardinal.mk_union_of_disjoint` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Basic.lean`, line 801 | `prop:cardinality-set-operations` | Mathlib |  |
| `Cardinal.mul_def` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Defs.lean`, line 276 | `def:cardinal-operations` | Mathlib |  |
| `Cardinal.mul_eq_left_iff` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 178 | `prop:cardinal-cancellation` | Mathlib |  |
| `Cardinal.mul_eq_max_of_aleph0_le_left` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 122 | `thm:cardinal-absorption` | Mathlib |  |
| `Cardinal.mul_eq_max_of_aleph0_le_right` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 135 | `thm:cardinal-absorption` | Mathlib |  |
| `Cardinal.mul_eq_self` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 42 | `thm:infinite-cardinal-square` | Mathlib |  |
| `Cardinal.mul_le_of_le` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 106 | `thm:cardinal-absorption` | Mathlib |  |
| `Cardinal.mul_lt_aleph0_iff` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Basic.lean`, line 471 | `prop:finite-cardinals` | Mathlib |  |
| `Cardinal.mul_lt_of_lt` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 110 | `thm:cardinal-absorption` | Mathlib |  |
| `Cardinal.mul_power` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Defs.lean`, line 326 | `prop:cardinal-operations-laws` | Mathlib |  |
| `Cardinal.natCast_add_one_le_iff` | Mathlib | lemma | `Mathlib/SetTheory/Cardinal/Basic.lean`, line 272 | `prop:finite-cardinals` | Mathlib |  |
| `Cardinal.natCast_dvd_iff` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 223 | `prop:cardinal-divisibility` | Mathlib |  |
| `Cardinal.natCast_mul_inj` | Mathlib | lemma | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 534 | `prop:cardinal-cancellation` | Mathlib |  |
| `Cardinal.natCast_mul_le_natCast_mul` | Mathlib | lemma | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 542 | `prop:cardinal-cancellation` | Mathlib |  |
| `Cardinal.nat_mul_aleph0` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Basic.lean`, line 554 | `prop:countable-sets` | Mathlib |  |
| `Cardinal.nfpFamily_lt_ord_of_isRegular` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Regular.lean`, line 178 | `prop:iteration-below-cofinality` | Mathlib |  |
| `Cardinal.noZeroDivisors` | Mathlib | instance | `Mathlib/SetTheory/Cardinal/Order.lean`, line 301 | `prop:cardinal-operations-laws` | Mathlib |  |
| `Cardinal.not_countable_real` | Mathlib | theorem | `Mathlib/Analysis/Real/Cardinality.lean`, line 206 | `thm:continuum-cardinality` | Mathlib |  |
| `Cardinal.not_irreducible_of_aleph0_le` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Divisibility.lean`, line 62 | `prop:cardinal-divisibility` | Mathlib |  |
| `Cardinal.not_isStrongPrelimit_iff` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Order.lean`, line 444 | `prop:limit-cardinals` | Mathlib |  |
| `Cardinal.not_isSuccLimit_natCast` | Mathlib | lemma | `Mathlib/SetTheory/Cardinal/Basic.lean`, line 371 | `prop:limit-cardinals` | Mathlib |  |
| `Cardinal.ofENat_le_aleph0` | Mathlib | lemma | `Mathlib/SetTheory/Cardinal/ENat.lean`, line 95 | `prop:number-of-elements` | Mathlib |  |
| `Cardinal.one_power` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Defs.lean`, line 310 | `prop:cardinal-operations-laws` | Mathlib |  |
| `Cardinal.ord` | Mathlib | def | `Mathlib/SetTheory/Ordinal/Basic.lean`, line 980 | `def:cardinality` | Mathlib |  |
| `Cardinal.ord_aleph` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Aleph.lean`, line 430 | `def:aleph-numbers` | Mathlib |  |
| `Cardinal.ord_aleph0` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Basic.lean`, line 1114 | `prop:finite-cardinals` | Mathlib |  |
| `Cardinal.ord_card_le` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Basic.lean`, line 1040 | `prop:cardinality-basic` | Mathlib |  |
| `Cardinal.ord_le` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Basic.lean`, line 1028 | `prop:cardinality-basic` | Mathlib |  |
| `Cardinal.ord_le_ord` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Basic.lean`, line 1076 | `prop:cardinality-basic` | Mathlib |  |
| `Cardinal.ord_natCast` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Basic.lean`, line 1092 | `prop:finite-cardinals` | Mathlib |  |
| `Cardinal.power_add` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Defs.lean`, line 306 | `prop:cardinal-operations-laws` | Mathlib |  |
| `Cardinal.power_aleph0_of_le_continuum` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Continuum.lean`, line 180 | `thm:continuum-cardinality` | Mathlib |  |
| `Cardinal.power_def` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Defs.lean`, line 287 | `def:cardinal-operations` | Mathlib |  |
| `Cardinal.power_eq_two_power` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 592 | `prop:infinite-cardinal-powers` | Mathlib |  |
| `Cardinal.power_le_power_left` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Order.lean`, line 320 | `prop:cardinal-operations-laws` | Mathlib |  |
| `Cardinal.power_le_power_right` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Order.lean`, line 349 | `prop:cardinal-operations-laws` | Mathlib |  |
| `Cardinal.power_lt_aleph0` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Basic.lean`, line 501 | `prop:finite-cardinals` | Mathlib |  |
| `Cardinal.power_mul` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Order.lean`, line 241 | `prop:cardinal-operations-laws` | Mathlib |  |
| `Cardinal.power_natCast` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Order.lean`, line 246 | `prop:finite-cardinals` | Mathlib |  |
| `Cardinal.power_nat_eq` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 603 | `prop:infinite-cardinal-powers` | Mathlib |  |
| `Cardinal.power_one` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Defs.lean`, line 303 | `prop:cardinal-operations-laws` | Mathlib |  |
| `Cardinal.power_self_eq` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 576 | `prop:infinite-cardinal-powers` | Mathlib |  |
| `Cardinal.power_sum` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Defs.lean`, line 470 | `prop:cardinal-operations-laws` | Mathlib |  |
| `Cardinal.power_zero` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Defs.lean`, line 299 | `prop:cardinal-operations-laws` | Mathlib |  |
| `Cardinal.powerlt` | Mathlib | def | `Mathlib/SetTheory/Cardinal/Basic.lean`, line 990 | `def:weak-cardinal-power` | Mathlib |  |
| `Cardinal.powerlt_aleph0` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 614 | `prop:infinite-cardinal-powers` | Mathlib |  |
| `Cardinal.powerlt_le` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Basic.lean`, line 1001 | `prop:weak-cardinal-power` | Mathlib |  |
| `Cardinal.powerlt_mono_left` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Basic.lean`, line 1010 | `prop:weak-cardinal-power` | Mathlib |  |
| `Cardinal.powerlt_succ` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Basic.lean`, line 1012 | `prop:weak-cardinal-power` | Mathlib |  |
| `Cardinal.powerlt_zero` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Basic.lean`, line 1028 | `prop:weak-cardinal-power` | Mathlib |  |
| `Cardinal.preBeth_add_one` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Aleph.lean`, line 592 | `prop:hierarchy-cardinality` | Mathlib |  |
| `Cardinal.preBeth_natCast` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Aleph.lean`, line 614 | `prop:hierarchy-cardinality` | Mathlib |  |
| `Cardinal.preBeth_omega` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Aleph.lean`, line 625 | `prop:hierarchy-cardinality` | Mathlib |  |
| `Cardinal.preBeth_strictMono` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Aleph.lean`, line 562 | `prop:inaccessible-hierarchy` | Mathlib |  |
| `Cardinal.preBeth_zero` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Aleph.lean`, line 587 | `prop:hierarchy-cardinality` | Mathlib |  |
| `Cardinal.prime_iff` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Divisibility.lean`, line 93 | `prop:cardinal-divisibility` | Mathlib |  |
| `Cardinal.prime_of_aleph0_le` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Divisibility.lean`, line 53 | `prop:cardinal-divisibility` | Mathlib |  |
| `Cardinal.prod` | Mathlib | def | `Mathlib/SetTheory/Cardinal/Defs.lean`, line 408 | `def:cardinal-operations` | Mathlib |  |
| `Cardinal.prod_const'` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Defs.lean`, line 449 | `prop:cardinal-operations-laws` | Mathlib |  |
| `Cardinal.prod_eq_two_power` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 581 | `prop:infinite-cardinal-powers` | Mathlib |  |
| `Cardinal.prod_eq_zero` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Defs.lean`, line 453 | `prop:cardinal-operations-laws` | Mathlib |  |
| `Cardinal.prod_le_prod` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Order.lean`, line 566 | `prop:cardinal-operations-laws` | Mathlib |  |
| `Cardinal.range_aleph` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Aleph.lean`, line 507 | `prop:aleph-numbers` | Mathlib |  |
| `Cardinal.small_iff_lift_mk_lt_univ` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Univ.lean`, line 174 | `thm:zfc-axioms-model` | Mathlib |  |
| `Cardinal.succ_aleph` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Aleph.lean`, line 446 | `def:aleph-numbers` | Mathlib |  |
| `Cardinal.succ_aleph0` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Aleph.lean`, line 520 | `prop:aleph-numbers` | Mathlib |  |
| `Cardinal.succ_natCast` | Mathlib | lemma | `Mathlib/SetTheory/Cardinal/Basic.lean`, line 266 | `prop:finite-cardinals` | Mathlib |  |
| `Cardinal.sum` | Mathlib | def | `Mathlib/SetTheory/Cardinal/Defs.lean`, line 341 | `def:cardinal-operations` | Mathlib |  |
| `Cardinal.sum_add_distrib'` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Order.lean`, line 475 | `prop:cardinal-operations-laws` | Mathlib |  |
| `Cardinal.sum_const'` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Defs.lean`, line 388 | `prop:cardinal-operations-laws` | Mathlib |  |
| `Cardinal.sum_eq_iSup_of_mk_le_iSup` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Arithmetic.lean`, line 457 | `thm:cardinal-absorption` | Mathlib |  |
| `Cardinal.sum_le_mk_mul_iSup` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Basic.lean`, line 203 | `prop:cardinal-operations-laws`, `prop:cardinality-set-operations` | Mathlib |  |
| `Cardinal.sum_le_sum` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Order.lean`, line 480 | `prop:cardinal-operations-laws` | Mathlib |  |
| `Cardinal.sum_lt_of_isRegular` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Regular.lean`, line 141 | `prop:regular-singular-cardinals` | Mathlib |  |
| `Cardinal.sum_lt_prod` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Order.lean`, line 548 | `thm:koenig-sum-product` | Mathlib |  |
| `Cardinal.toENat` | Mathlib | def | `Mathlib/SetTheory/Cardinal/ENat.lean`, line 195 | `def:number-of-elements`, `prop:number-of-elements` | Mathlib |  |
| `Cardinal.toENat_le_natCast` | Mathlib | lemma | `Mathlib/SetTheory/Cardinal/ENat.lean`, line 256 | `prop:number-of-elements` | Mathlib |  |
| `Cardinal.toENat_ofENat` | Mathlib | lemma | `Mathlib/SetTheory/Cardinal/ENat.lean`, line 227 | `prop:number-of-elements` | Mathlib |  |
| `Cardinal.toENat_strictMonoOn` | Mathlib | lemma | `Mathlib/SetTheory/Cardinal/ENat.lean`, line 235 | `prop:number-of-elements` | Mathlib |  |
| `Cardinal.zero_power` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Defs.lean`, line 314 | `prop:cardinal-operations-laws` | Mathlib |  |
| `Cardinal.zero_powerlt` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Basic.lean`, line 1022 | `prop:weak-cardinal-power` | Mathlib |  |
| `CategoryTheory.Abelian` | Mathlib | class | `Mathlib/CategoryTheory/Abelian/Basic.lean`, line 111 | `def:abelian-category` | Mathlib |  |
| `CategoryTheory.Abelian.freyd_mitchell` | Mathlib | theorem | `Mathlib/CategoryTheory/Abelian/FreydMitchell.lean`, line 168 | `thm:freyd-mitchell` | Mathlib |  |
| `CategoryTheory.Abelian.ofCoimageImageComparisonIsIso` | Mathlib | def | `Mathlib/CategoryTheory/Abelian/Basic.lean`, line 259 | `def:abelian-category` | Mathlib |  |
| `CategoryTheory.Adjunction` | Mathlib | structure | `Mathlib/CategoryTheory/Adjunction/Basic.lean`, line 108 | `def:adjunction` | Mathlib |  |
| `CategoryTheory.Adjunction.homEquiv` | Mathlib | def | `Mathlib/CategoryTheory/Adjunction/Basic.lean`, line 159 | `def:adjunction` | Mathlib |  |
| `CategoryTheory.Adjunction.leftAdjoint_preservesColimits` | Mathlib | lemma | `Mathlib/CategoryTheory/Adjunction/Limits.lean`, line 87 | `thm:adjoints-preserve-limits` | Mathlib |  |
| `CategoryTheory.Adjunction.rightAdjoint_preservesLimits` | Mathlib | lemma | `Mathlib/CategoryTheory/Adjunction/Limits.lean`, line 197 | `thm:adjoints-preserve-limits` | Mathlib |  |
| `CategoryTheory.Category` | Mathlib | class | `Mathlib/CategoryTheory/Category/Basic.lean`, line 232 | `def:category` | Mathlib |  |
| `CategoryTheory.Functor` | Mathlib | structure | `Mathlib/CategoryTheory/Functor/Basic.lean`, line 40 | `def:functor` | Mathlib |  |
| `CategoryTheory.GrothendieckTopology` | Mathlib | structure | `Mathlib/CategoryTheory/Sites/Grothendieck.lean`, line 72 | `def:grothendieck-topology` | Mathlib |  |
| `CategoryTheory.Monad` | Mathlib | structure | `Mathlib/CategoryTheory/Monad/Basic.lean`, line 39 | `def:monad` | Mathlib |  |
| `CategoryTheory.Monad.createsGSplitCoequalizersOfMonadic` | Mathlib | def | `Mathlib/CategoryTheory/Monad/Monadicity.lean`, line 240 | `thm:beck-monadicity` | Mathlib |  |
| `CategoryTheory.Monad.monadicOfCreatesGSplitCoequalizers` | Mathlib | def | `Mathlib/CategoryTheory/Monad/Monadicity.lean`, line 353 | `thm:beck-monadicity` | Mathlib |  |
| `CategoryTheory.NatTrans` | Mathlib | structure | `Mathlib/CategoryTheory/NatTrans.lean`, line 53 | `def:natural-transformation` | Mathlib |  |
| `CategoryTheory.coyonedaEquiv` | Mathlib | def | `Mathlib/CategoryTheory/Yoneda.lean`, line 991 | `thm:yoneda` | Mathlib |  |
| `CategoryTheory.yonedaEquiv` | Mathlib | def | `Mathlib/CategoryTheory/Yoneda.lean`, line 717 | `thm:yoneda` | Mathlib |  |
| `CategoryTheory.yonedaLemma` | Mathlib | def | `Mathlib/CategoryTheory/Yoneda.lean`, line 831 | `thm:yoneda` | Mathlib |  |
| `CauchySeq.totallyBounded_range` | Mathlib | theorem | `Mathlib/Topology/UniformSpace/Cauchy.lean`, line 771 | `prop:quasi-complete`, `prop:totally-bounded-sets` | Mathlib |  |
| `ClusterPt` | Mathlib | def | `Mathlib/Topology/Defs/Filter.lean`, line 279 | `def:cluster-point` | Mathlib |  |
| `ClusterPt.mono` | Mathlib | theorem | `Mathlib/Topology/ClusterPt.lean`, line 113 | `prop:cluster-points` | Mathlib |  |
| `ClusterPt.of_le_nhds` | Mathlib | theorem | `Mathlib/Topology/ClusterPt.lean`, line 103 | `prop:cluster-points` | Mathlib |  |
| `CompactConvergenceCLM` | Mathlib | abbrev | `Mathlib/Topology/Algebra/Module/Spaces/CompactConvergenceCLM.lean`, line 54 | `def:s-topology` | Mathlib |  |
| `CompleteLattice` | Mathlib | class | `Mathlib/Order/CompleteLattice/Defs.lean`, line 142 | `def:transfinite-iteration` | Mathlib |  |
| `CompletePseudometrizable.iInf` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/Polish.lean`, line 104 | `lem:join-polish-topologies` | Mathlib |  |
| `CompleteSpace` | Mathlib | class | `Mathlib/Topology/UniformSpace/Cauchy.lean`, line 369 | `def:banach-algebra` | Mathlib |  |
| `CompleteType.isClopen_typesWith` | Mathlib | lemma | `Mathlib/ModelTheory/Topology/Types.lean`, line 57 | `prop:type-space-basis`, `thm:type-space-compact` | Mathlib |  |
| `CompleteType.isClosed_typesWith` | Mathlib | lemma | `Mathlib/ModelTheory/Topology/Types.lean`, line 54 | `prop:type-space-basis` | Mathlib |  |
| `CompleteType.isOpen_typesWith` | Mathlib | lemma | `Mathlib/ModelTheory/Topology/Types.lean`, line 51 | `prop:type-space-basis` | Mathlib |  |
| `CompleteType.isTopologicalBasis_range_typesWith` | Mathlib | lemma | `Mathlib/ModelTheory/Topology/Types.lean`, line 39 | `def:type-space`, `prop:type-space-basis`, `thm:type-space-compact` | Mathlib |  |
| `Complex.isAlgClosed` | Mathlib | instance | `Mathlib/Analysis/Complex/Polynomial/Basic.lean`, line 56 | `thm:lefschetz-principle` | Mathlib |  |
| `Computability.Encoding` | Mathlib | structure | `Mathlib/Computability/Encoding.lean`, line 38 | `def:encoding-words` | Mathlib |  |
| `Computability.Encoding.card_le_aleph0` | Mathlib | theorem | `Mathlib/Computability/Encoding.lean`, line 183 | `prop:encodings-examples` | Mathlib |  |
| `Computability.Encoding.encode_injective` | Mathlib | theorem | `Mathlib/Computability/Encoding.lean`, line 48 | `def:encoding-words` | Mathlib |  |
| `Computability.encodingBoolBool` | Mathlib | def | `Mathlib/Computability/Encoding.lean`, line 171 | `prop:encodings-examples` | Mathlib |  |
| `Computability.encodingList` | Mathlib | def | `Mathlib/Computability/Encoding.lean`, line 189 | `prop:encodings-examples` | Mathlib |  |
| `Computability.encodingNatBool` | Mathlib | def | `Mathlib/Computability/Encoding.lean`, line 131 | `prop:encodings-examples` | Mathlib |  |
| `Computability.encodingProd` | Mathlib | def | `Mathlib/Computability/Encoding.lean`, line 201 | `prop:encodings-examples` | Mathlib |  |
| `Computability.unaryEncodingNat` | Mathlib | def | `Mathlib/Computability/Encoding.lean`, line 155 | `prop:encodings-examples` | Mathlib |  |
| `Computable` | Mathlib | def | `Mathlib/Computability/Partrec.lean`, line 242 | `def:computable-function` | Mathlib |  |
| `Computable.comp` | Mathlib | theorem | `Mathlib/Computability/Partrec.lean`, line 465 | `prop:partial-recursive-closure` | Mathlib |  |
| `Computable.cond` | Mathlib | theorem | `Mathlib/Computability/Partrec.lean`, line 601 | `prop:partial-recursive-closure` | Mathlib |  |
| `Computable.decode` | Mathlib | theorem | `Mathlib/Computability/Partrec.lean`, line 365 | `prop:many-one-natural-numbers` | Mathlib |  |
| `Computable.eqv` | Mathlib | theorem | `Mathlib/Computability/Reduce.lean`, line 188 | `prop:many-one-bijection` | Mathlib |  |
| `Computable.find` | Mathlib | lemma | `Mathlib/Computability/RE.lean`, line 181 | `prop:computable-set-closure` | Mathlib |  |
| `Computable.fst` | Mathlib | theorem | `Mathlib/Computability/Partrec.lean`, line 289 | `prop:partial-recursive-closure` | Mathlib |  |
| `Computable.nat_casesOn` | Mathlib | theorem | `Mathlib/Computability/Partrec.lean`, line 596 | `prop:partial-recursive-closure` | Mathlib |  |
| `Computable.nat_rec` | Mathlib | theorem | `Mathlib/Computability/Partrec.lean`, line 591 | `prop:partial-recursive-closure` | Mathlib |  |
| `Computable.nat_strong_rec` | Mathlib | theorem | `Mathlib/Computability/Partrec.lean`, line 641 | `prop:partial-recursive-closure` | Mathlib |  |
| `Computable.option_getD` | Mathlib | theorem | `Mathlib/Computability/Partrec.lean`, line 621 | `prop:many-one-natural-numbers` | Mathlib |  |
| `Computable.pair` | Mathlib | theorem | `Mathlib/Computability/Partrec.lean`, line 295 | `prop:partial-recursive-closure` | Mathlib |  |
| `Computable.snd` | Mathlib | theorem | `Mathlib/Computability/Partrec.lean`, line 292 | `prop:partial-recursive-closure` | Mathlib |  |
| `ComputableIn` | Mathlib | def | `Mathlib/Computability/RecursiveIn.lean`, line 97 | `def:recursive-in` | Mathlib |  |
| `ComputablePred` | Mathlib | def | `Mathlib/Computability/RE.lean`, line 132 | `def:computable-set` | Mathlib |  |
| `ComputablePred.computable_iff` | Mathlib | theorem | `Mathlib/Computability/RE.lean`, line 199 | `def:computable-set` | Mathlib |  |
| `ComputablePred.computable_iff_re_compl_re` | Mathlib | theorem | `Mathlib/Computability/RE.lean`, line 228 | `thm:post-complementation` | Mathlib |  |
| `ComputablePred.computable_iff_re_compl_re'` | Mathlib | theorem | `Mathlib/Computability/RE.lean`, line 245 | `thm:post-complementation` | Mathlib |  |
| `ComputablePred.computable_of_manyOneReducible` | Mathlib | theorem | `Mathlib/Computability/Reduce.lean`, line 117 | `prop:many-one-preserves` | Mathlib |  |
| `ComputablePred.computable_of_oneOneReducible` | Mathlib | theorem | `Mathlib/Computability/Reduce.lean`, line 124 | `prop:many-one-preserves` | Mathlib |  |
| `ComputablePred.halting_problem` | Mathlib | theorem | `Mathlib/Computability/Halting.lean`, line 64 | `thm:halting-problem` | Mathlib |  |
| `ComputablePred.halting_problem_not_re` | Mathlib | theorem | `Mathlib/Computability/Halting.lean`, line 67 | `thm:halting-problem` | Mathlib |  |
| `ComputablePred.halting_problem_re` | Mathlib | theorem | `Mathlib/Computability/Halting.lean`, line 60 | `thm:halting-problem` | Mathlib |  |
| `ComputablePred.ite` | Mathlib | theorem | `Mathlib/Computability/RE.lean`, line 210 | `prop:computable-set-closure` | Mathlib |  |
| `ComputablePred.not` | Mathlib | theorem | `Mathlib/Computability/RE.lean`, line 204 | `prop:computable-set-closure` | Mathlib |  |
| `ComputablePred.rice` | Mathlib | theorem | `Mathlib/Computability/Halting.lean`, line 32 | `thm:rice` | Mathlib |  |
| `ComputablePred.rice₂` | Mathlib | theorem | `Mathlib/Computability/Halting.lean`, line 42 | `thm:rice` | Mathlib |  |
| `ComputablePred.to_re` | Mathlib | theorem | `Mathlib/Computability/RE.lean`, line 215 | `prop:enumerable-set-closure` | Mathlib |  |
| `Computable₂` | Mathlib | def | `Mathlib/Computability/Partrec.lean`, line 247 | `def:computable-function` | Mathlib |  |
| `Computable₂.comp` | Mathlib | theorem | `Mathlib/Computability/Partrec.lean`, line 482 | `prop:partial-recursive-closure` | Mathlib |  |
| `ContextFreeGrammar` | Mathlib | structure | `Mathlib/Computability/ContextFreeGrammar.lean`, line 57 | `def:context-free-grammar` | Mathlib |  |
| `ContextFreeGrammar.Derives` | Mathlib | abbrev | `Mathlib/Computability/ContextFreeGrammar.lean`, line 140 | `def:context-free-grammar` | Mathlib |  |
| `ContextFreeGrammar.Derives.append_left` | Mathlib | lemma | `Mathlib/Computability/ContextFreeGrammar.lean`, line 215 | `prop:context-free-derivations` | Mathlib |  |
| `ContextFreeGrammar.Derives.append_right` | Mathlib | lemma | `Mathlib/Computability/ContextFreeGrammar.lean`, line 223 | `prop:context-free-derivations` | Mathlib |  |
| `ContextFreeGrammar.Produces` | Mathlib | def | `Mathlib/Computability/ContextFreeGrammar.lean`, line 135 | `def:context-free-grammar` | Mathlib |  |
| `ContextFreeGrammar.Produces.exists_nonterminal_input_mem` | Mathlib | lemma | `Mathlib/Computability/ContextFreeGrammar.lean`, line 230 | `prop:context-free-derivations` | Mathlib |  |
| `ContextFreeGrammar.derives_nonterminal` | Mathlib | lemma | `Mathlib/Computability/ContextFreeGrammar.lean`, line 235 | `prop:context-free-derivations` | Mathlib |  |
| `ContextFreeGrammar.language` | Mathlib | def | `Mathlib/Computability/ContextFreeGrammar.lean`, line 151 | `def:context-free-grammar` | Mathlib |  |
| `ContextFreeGrammar.language_eq_zero_of_forall_input_ne_initial` | Mathlib | lemma | `Mathlib/Computability/ContextFreeGrammar.lean`, line 245 | `prop:context-free-derivations` | Mathlib |  |
| `ContextFreeGrammar.language_reverse` | Mathlib | lemma | `Mathlib/Computability/ContextFreeGrammar.lean`, line 349 | `thm:context-free-reversal` | Mathlib |  |
| `ContextFreeGrammar.reverse` | Mathlib | def | `Mathlib/Computability/ContextFreeGrammar.lean`, line 295 | `thm:context-free-reversal` | Mathlib |  |
| `ContextFreeRule` | Mathlib | structure | `Mathlib/Computability/ContextFreeGrammar.lean`, line 46 | `def:context-free-grammar` | Mathlib |  |
| `ContextFreeRule.rewrites_iff` | Mathlib | theorem | `Mathlib/Computability/ContextFreeGrammar.lean`, line 104 | `def:context-free-grammar` | Mathlib |  |
| `Continuous` | Mathlib | structure | `Mathlib/Topology/Defs/Basic.lean`, line 158 | `def:continuous-map` | Mathlib |  |
| `Continuous.codRestrict` | Mathlib | theorem | `Mathlib/Topology/Constructions.lean`, line 557 | `prop:subspace-maps` | Mathlib |  |
| `Continuous.comp` | Mathlib | theorem | `Mathlib/Topology/Continuous.lean`, line 115 | `prop:continuous-composition` | Mathlib |  |
| `Continuous.curry_left` | Mathlib | theorem | `Mathlib/Topology/Constructions/SumProd.lean`, line 395 | `prop:product-sections` | Mathlib |  |
| `Continuous.curry_right` | Mathlib | theorem | `Mathlib/Topology/Constructions/SumProd.lean`, line 401 | `prop:product-sections` | Mathlib |  |
| `Continuous.generalLinearGroup_map` | Mathlib | lemma | `Mathlib/Topology/Algebra/Group/Matrix.lean`, line 42 | `prop:general-linear-groups` | Mathlib |  |
| `Continuous.measurableEmbedding` | Mathlib | theorem | `Mathlib/MeasureTheory/Constructions/Polish/Basic.lean`, line 854 | `thm:lusin-souslin` | Mathlib |  |
| `Continuous.piMap` | Mathlib | theorem | `Mathlib/Topology/Constructions.lean`, line 815 | `prop:product-continuity` | Mathlib |  |
| `Continuous.piecewise` | Mathlib | theorem | `Mathlib/Topology/Piecewise.lean`, line 133 | `prop:pasting` | Mathlib |  |
| `Continuous.prodMap` | Mathlib | theorem | `Mathlib/Topology/Constructions/SumProd.lean`, line 180 | `prop:product-continuity` | Mathlib |  |
| `Continuous.quotient_lift` | Mathlib | theorem | `Mathlib/Topology/Constructions.lean`, line 768 | `prop:quotient-universal` | Mathlib |  |
| `Continuous.quotient_map'` | Mathlib | theorem | `Mathlib/Topology/Constructions.lean`, line 779 | `prop:quotient-universal` | Mathlib |  |
| `Continuous.restrict` | Mathlib | theorem | `Mathlib/Topology/Constructions.lean`, line 577 | `prop:subspace-maps` | Mathlib |  |
| `Continuous.specialLinearGroup_map` | Mathlib | lemma | `Mathlib/Topology/Algebra/Group/Matrix.lean`, line 96 | `prop:special-linear-groups` | Mathlib |  |
| `Continuous.subtype_mk` | Mathlib | theorem | `Mathlib/Topology/Constructions.lean`, line 431 | `prop:subspace-maps` | Mathlib |  |
| `ContinuousAt` | Mathlib | def | `Mathlib/Topology/Defs/Filter.lean`, line 182 | `def:continuous-map` | Mathlib |  |
| `ContinuousAt.comp` | Mathlib | theorem | `Mathlib/Topology/Continuous.lean`, line 128 | `prop:continuous-composition` | Mathlib |  |
| `ContinuousAt.continuousWithinAt` | Mathlib | theorem | `Mathlib/Topology/ContinuousOn.lean`, line 337 | `prop:relative-continuity` | Mathlib |  |
| `ContinuousAt.prodMap` | Mathlib | theorem | `Mathlib/Topology/Constructions/SumProd.lean`, line 363 | `prop:product-continuity` | Mathlib |  |
| `ContinuousAt.tendsto` | Mathlib | theorem | `Mathlib/Topology/Continuous.lean`, line 59 | `prop:continuity-at-point` | Mathlib |  |
| `ContinuousConstSMul.secondCountableTopology` | Mathlib | theorem | `Mathlib/Topology/Algebra/ConstMulAction.lean`, line 658 | `prop:properly-discontinuous-quotient` | Mathlib |  |
| `ContinuousLinearEquiv.ofBijective` | Mathlib | def | `Mathlib/Analysis/Normed/Operator/Banach.lean`, line 439 | `cor:inverse-mapping`, `prop:invertibility-criteria` | Mathlib |  |
| `ContinuousLinearEquiv.toCompactConvergenceCLM` | Mathlib | def | `Mathlib/Analysis/LocallyConvex/Montel.lean`, line 104 | `prop:montel-compact-convergence` | Mathlib |  |
| `ContinuousLinearMap.HasLeftInverse` | Mathlib | def | `Mathlib/Analysis/Normed/Module/ContinuousInverse.lean`, line 85 | `def:one-sided-inverse` | Mathlib |  |
| `ContinuousLinearMap.HasLeftInverse.closedComplemented_range` | Mathlib | lemma | `Mathlib/Analysis/Normed/Module/ContinuousInverse.lean`, line 206 | `thm:left-inverse-complemented-range` | Mathlib |  |
| `ContinuousLinearMap.HasLeftInverse.comp` | Mathlib | lemma | `Mathlib/Analysis/Normed/Module/ContinuousInverse.lean`, line 141 | `prop:one-sided-inverses` | Mathlib |  |
| `ContinuousLinearMap.HasLeftInverse.injective` | Mathlib | lemma | `Mathlib/Analysis/Normed/Module/ContinuousInverse.lean`, line 104 | `prop:one-sided-inverses` | Mathlib |  |
| `ContinuousLinearMap.HasLeftInverse.isClosed_range` | Mathlib | lemma | `Mathlib/Analysis/Normed/Module/ContinuousInverse.lean`, line 222 | `prop:one-sided-inverses`, `thm:left-inverse-complemented-range` | Mathlib |  |
| `ContinuousLinearMap.HasLeftInverse.of_comp` | Mathlib | lemma | `Mathlib/Analysis/Normed/Module/ContinuousInverse.lean`, line 149 | `prop:one-sided-inverses` | Mathlib |  |
| `ContinuousLinearMap.HasLeftInverse.of_injective_of_finiteDimensional` | Mathlib | lemma | `Mathlib/Analysis/Normed/Module/ContinuousInverse.lean`, line 185 | `prop:one-sided-inverses` | Mathlib |  |
| `ContinuousLinearMap.HasLeftInverse.of_injective_of_isClosed_range_of_closedComplement_range` | Mathlib | lemma | `Mathlib/Analysis/Normed/Module/ContinuousInverse.lean`, line 252 | `thm:left-inverse-complemented-range` | Mathlib |  |
| `ContinuousLinearMap.HasLeftInverse.of_isInvertible` | Mathlib | lemma | `Mathlib/Analysis/Normed/Module/ContinuousInverse.lean`, line 127 | `prop:one-sided-inverses` | Mathlib |  |
| `ContinuousLinearMap.HasRightInverse` | Mathlib | def | `Mathlib/Analysis/Normed/Module/ContinuousInverse.lean`, line 89 | `def:one-sided-inverse` | Mathlib |  |
| `ContinuousLinearMap.HasRightInverse.comp` | Mathlib | lemma | `Mathlib/Analysis/Normed/Module/ContinuousInverse.lean`, line 308 | `prop:one-sided-inverses` | Mathlib |  |
| `ContinuousLinearMap.HasRightInverse.of_comp` | Mathlib | lemma | `Mathlib/Analysis/Normed/Module/ContinuousInverse.lean`, line 316 | `prop:one-sided-inverses` | Mathlib |  |
| `ContinuousLinearMap.HasRightInverse.of_isInvertible` | Mathlib | lemma | `Mathlib/Analysis/Normed/Module/ContinuousInverse.lean`, line 294 | `prop:one-sided-inverses` | Mathlib |  |
| `ContinuousLinearMap.HasRightInverse.of_surjective_of_finiteDimensional` | Mathlib | lemma | `Mathlib/Analysis/Normed/Module/ContinuousInverse.lean`, line 350 | `prop:one-sided-inverses` | Mathlib |  |
| `ContinuousLinearMap.HasRightInverse.surjective` | Mathlib | lemma | `Mathlib/Analysis/Normed/Module/ContinuousInverse.lean`, line 276 | `prop:one-sided-inverses` | Mathlib |  |
| `ContinuousLinearMap.IsFredholm` | Mathlib | structure | `Mathlib/Analysis/Normed/Operator/Fredholm/Basic.lean`, line 123 | `def:fredholm-operator` | Mathlib |  |
| `ContinuousLinearMap.IsFredholm.add_hasFiniteRange` | Mathlib | theorem | `Mathlib/Analysis/Normed/Operator/Fredholm/Basic.lean`, line 534 | `cor:compact-perturbation` | Mathlib |  |
| `ContinuousLinearMap.IsFredholm.closedComplemented_range` | Mathlib | lemma | `Mathlib/Analysis/Normed/Operator/Fredholm/Basic.lean`, line 132 | `prop:fredholm-closed-range` | Mathlib |  |
| `ContinuousLinearMap.IsFredholm.comp` | Mathlib | theorem | `Mathlib/Analysis/Normed/Operator/Fredholm/Basic.lean`, line 544 | `thm:index-product` | Mathlib |  |
| `ContinuousLinearMap.IsFredholm.eventually_nhds_index_eq` | Mathlib | theorem | `Mathlib/Analysis/Normed/Operator/Fredholm/Open.lean`, line 89 | `thm:fredholm-open` | Mathlib |  |
| `ContinuousLinearMap.IsFredholm.index_comp` | Mathlib | lemma | `Mathlib/Analysis/Normed/Operator/Fredholm/Basic.lean`, line 613 | `thm:index-product` | Mathlib |  |
| `ContinuousLinearMap.IsIdempotentElem.isTopCompl` | Mathlib | theorem | `Mathlib/Topology/Algebra/Module/Complement.lean`, line 122 | `prop:complemented-projections` | Mathlib |  |
| `ContinuousLinearMap.IsInvertible` | Mathlib | def | `Mathlib/Topology/Algebra/Module/ContinuousLinearMap/Invertible.lean`, line 37 | `def:invertible-operator` | Mathlib |  |
| `ContinuousLinearMap.IsInvertible.isFredholm` | Mathlib | theorem | `Mathlib/Analysis/Normed/Operator/Fredholm/Basic.lean`, line 423 | `prop:invertible-fredholm` | Mathlib |  |
| `ContinuousLinearMap.closedComplemented_ker_of_rightInverse` | Mathlib | theorem | `Mathlib/Topology/Algebra/Module/Complement.lean`, line 385 | `thm:right-inverse-complemented-kernel` | Mathlib |  |
| `ContinuousLinearMap.exists_preimage_norm_le` | Mathlib | theorem | `Mathlib/Analysis/Normed/Operator/Banach.lean`, line 165 | `thm:open-mapping` | Mathlib |  |
| `ContinuousLinearMap.index_continuousOn_isFredholm` | Mathlib | theorem | `Mathlib/Analysis/Normed/Operator/Fredholm/Open.lean`, line 104 | `cor:index-homotopy` | Mathlib |  |
| `ContinuousLinearMap.instCompleteSpace` | Mathlib | instance | `Mathlib/Topology/Algebra/Module/Spaces/ContinuousLinearMap.lean`, line 180 | `prop:operator-space-complete` | Mathlib |  |
| `ContinuousLinearMap.isClosed_range_iff_antilipschitz_of_injective` | Mathlib | lemma | `Mathlib/Analysis/Normed/Operator/Banach.lean`, line 407 | `prop:closed-range-bounded-below` | Mathlib |  |
| `ContinuousLinearMap.isFredholm_tfae` | Mathlib | theorem | `Mathlib/Analysis/Normed/Operator/Fredholm/Basic.lean`, line 343 | `thm:fredholm-characterisations` | Mathlib |  |
| `ContinuousLinearMap.isInvertible_iff_isFredholm_and_bijective` | Mathlib | theorem | `Mathlib/Analysis/Normed/Operator/Fredholm/Basic.lean`, line 435 | `prop:invertible-fredholm` | Mathlib |  |
| `ContinuousLinearMap.isOpenMap` | Mathlib | theorem | `Mathlib/Analysis/Normed/Operator/Banach.lean`, line 232 | `thm:open-mapping` | Mathlib |  |
| `ContinuousLinearMap.isOpen_setOfPred_isFredholm` | Mathlib | theorem | `Mathlib/Analysis/Normed/Operator/Fredholm/Open.lean`, line 84 | `thm:fredholm-open` | Mathlib |  |
| `ContinuousLinearMap.isOpen_setOfPred_isInvertible` | Mathlib | theorem | `Mathlib/Analysis/Normed/Operator/BoundedLinearMaps.lean`, line 563 | `prop:invertible-operators-open` | Mathlib |  |
| `ContinuousLinearMap.lipschitz` | Mathlib | alias | `Mathlib/Analysis/Normed/Operator/NNNorm.lean`, line 140 | `prop:bounded-operators` | Mathlib |  |
| `ContinuousLinearMap.opNorm` | Mathlib | def | `Mathlib/Analysis/Normed/Operator/Basic.lean`, line 170 | `def:operator-norm` | Mathlib |  |
| `ContinuousLinearMap.topologicalSpace` | Mathlib | instance | `Mathlib/Topology/Algebra/Module/Spaces/ContinuousLinearMap.lean`, line 71 | `def:s-topology` | Mathlib |  |
| `ContinuousMulEquiv` | Mathlib | structure | `Mathlib/Topology/Algebra/ContinuousMonoidHom.lean`, line 306 | `def:topological-group` | Mathlib |  |
| `ContinuousMulEquiv.piUnits` | Mathlib | def | `Mathlib/Topology/Algebra/Group/Units.lean`, line 41 | `prop:units-products` | Mathlib |  |
| `ContinuousMulEquiv.quotientKerEquivRange` | Mathlib | def | `Mathlib/Topology/Maps/Strict/Group.lean`, line 66 | `prop:strict-morphisms` | Mathlib |  |
| `ContinuousOn` | Mathlib | def | `Mathlib/Topology/Defs/Filter.lean`, line 194 | `def:relative-continuity` | Mathlib |  |
| `ContinuousOn.comp` | Mathlib | theorem | `Mathlib/Topology/ContinuousOn.lean`, line 511 | `prop:relative-continuity` | Mathlib |  |
| `ContinuousOn.measurableEmbedding` | Mathlib | theorem | `Mathlib/MeasureTheory/Constructions/Polish/Basic.lean`, line 865 | `thm:lusin-souslin` | Mathlib |  |
| `ContinuousOn.mono` | Mathlib | theorem | `Mathlib/Topology/ContinuousOn.lean`, line 326 | `prop:relative-continuity` | Mathlib |  |
| `ContinuousOn.union_of_isClosed` | Mathlib | theorem | `Mathlib/Topology/ContinuousOn.lean`, line 885 | `prop:pasting` | Mathlib |  |
| `ContinuousSMul` | Mathlib | class | `Mathlib/Topology/Algebra/MulAction.lean`, line 43 | `def:topological-vector-space` | Mathlib |  |
| `ContinuousWithinAt` | Mathlib | def | `Mathlib/Topology/Defs/Filter.lean`, line 188 | `def:relative-continuity` | Mathlib |  |
| `ContinuousWithinAt.mono` | Mathlib | theorem | `Mathlib/Topology/ContinuousOn.lean`, line 242 | `prop:relative-continuity` | Mathlib |  |
| `Convex.toWeakSpace_closure` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/WeakSpace.lean`, line 40 | `thm:locally-convex-mazur`, `thm:mazur` | Mathlib |  |
| `DFA` | Mathlib | structure | `Mathlib/Computability/DFA.lean`, line 59 | `def:finite-automaton` | Mathlib |  |
| `DFA.accepts` | Mathlib | def | `Mathlib/Computability/DFA.lean`, line 124 | `def:finite-automaton` | Mathlib |  |
| `DFA.acceptsFrom` | Mathlib | def | `Mathlib/Computability/DFA.lean`, line 118 | `def:finite-automaton` | Mathlib |  |
| `DFA.accepts_comap` | Mathlib | theorem | `Mathlib/Computability/DFA.lean`, line 212 | `prop:regular-language-closure` | Mathlib |  |
| `DFA.eval` | Mathlib | def | `Mathlib/Computability/DFA.lean`, line 96 | `def:finite-automaton` | Mathlib |  |
| `DFA.evalFrom` | Mathlib | def | `Mathlib/Computability/DFA.lean`, line 75 | `def:finite-automaton` | Mathlib |  |
| `DFA.evalFrom_of_append` | Mathlib | theorem | `Mathlib/Computability/DFA.lean`, line 111 | `prop:automaton-runs` | Mathlib |  |
| `DFA.evalFrom_of_pow` | Mathlib | theorem | `Mathlib/Computability/DFA.lean`, line 150 | `prop:automaton-runs` | Mathlib |  |
| `DFA.evalFrom_split` | Mathlib | theorem | `Mathlib/Computability/DFA.lean`, line 128 | `prop:automaton-runs` | Mathlib |  |
| `DFA.pumping_lemma` | Mathlib | theorem | `Mathlib/Computability/DFA.lean`, line 165 | `lem:pumping` | Mathlib |  |
| `DFA.toNFA_correct` | Mathlib | theorem | `Mathlib/Computability/NFA.lean`, line 347 | `thm:subset-construction` | Mathlib |  |
| `Dense` | Mathlib | def | `Mathlib/Topology/Defs/Basic.lean`, line 149 | `def:dense` | Mathlib |  |
| `Dense.inter_of_Gδ` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 227 | `prop:baire-countable` | Mathlib |  |
| `Dense.inter_of_isOpen_left` | Mathlib | theorem | `Mathlib/Topology/Neighborhoods.lean`, line 325 | `prop:dense` | Mathlib |  |
| `Dense.mono` | Mathlib | theorem | `Mathlib/Topology/Closure.lean`, line 464 | `prop:dense` | Mathlib |  |
| `Dense.prod` | Mathlib | theorem | `Mathlib/Topology/Constructions/SumProd.lean`, line 575 | `prop:product-closure` | Mathlib |  |
| `DenseRange` | Mathlib | def | `Mathlib/Topology/Defs/Basic.lean`, line 153 | `def:dense` | Mathlib |  |
| `DenseRange.dense_image` | Mathlib | theorem | `Mathlib/Topology/Continuous.lean`, line 294 | `prop:continuous-composition` | Mathlib |  |
| `DenselyOrdered` | Mathlib | class | `Mathlib/Order/Basic.lean`, line 977 | `def:dense-linear-order-theory` | Mathlib |  |
| `Denumerable.denumerableList` | Mathlib | instance | `Mathlib/Logic/Equiv/List.lean`, line 153 | `prop:finite-sequences-primitive-recursive` | Mathlib |  |
| `Descriptive.Tree.mem_of_append` | Mathlib | lemma | `Mathlib/SetTheory/Descriptive/Tree.lean`, line 44 | `def:tree` | Mathlib |  |
| `Descriptive.Tree.mem_of_prefix` | Mathlib | lemma | `Mathlib/SetTheory/Descriptive/Tree.lean`, line 49 | `def:tree` | Mathlib |  |
| `Descriptive.Tree.mem_pullSub_long` | Mathlib | lemma | `Mathlib/SetTheory/Descriptive/Tree.lean`, line 112 | `def:tree-operations` | Mathlib |  |
| `Descriptive.Tree.mem_pullSub_short` | Mathlib | lemma | `Mathlib/SetTheory/Descriptive/Tree.lean`, line 108 | `def:tree-operations` | Mathlib |  |
| `Descriptive.Tree.mem_subAt` | Mathlib | lemma | `Mathlib/SetTheory/Descriptive/Tree.lean`, line 82 | `def:tree-operations` | Mathlib |  |
| `Descriptive.Tree.pullSub` | Mathlib | def | `Mathlib/SetTheory/Descriptive/Tree.lean`, line 99 | `def:tree-operations` | Mathlib |  |
| `Descriptive.Tree.pullSub_adjunction` | Mathlib | lemma | `Mathlib/SetTheory/Descriptive/Tree.lean`, line 138 | `prop:tree-operations` | Mathlib |  |
| `Descriptive.Tree.pullSub_append` | Mathlib | lemma | `Mathlib/SetTheory/Descriptive/Tree.lean`, line 145 | `prop:tree-operations` | Mathlib |  |
| `Descriptive.Tree.pullSub_mono` | Mathlib | lemma | `Mathlib/SetTheory/Descriptive/Tree.lean`, line 135 | `prop:tree-operations` | Mathlib |  |
| `Descriptive.Tree.pullSub_nil` | Mathlib | lemma | `Mathlib/SetTheory/Descriptive/Tree.lean`, line 142 | `prop:tree-operations` | Mathlib |  |
| `Descriptive.Tree.pullSub_subAt` | Mathlib | lemma | `Mathlib/SetTheory/Descriptive/Tree.lean`, line 127 | `prop:tree-operations` | Mathlib |  |
| `Descriptive.Tree.subAt` | Mathlib | def | `Mathlib/SetTheory/Descriptive/Tree.lean`, line 79 | `def:tree-operations` | Mathlib |  |
| `Descriptive.Tree.subAt_append` | Mathlib | lemma | `Mathlib/SetTheory/Descriptive/Tree.lean`, line 86 | `prop:tree-operations` | Mathlib |  |
| `Descriptive.Tree.subAt_mono` | Mathlib | lemma | `Mathlib/SetTheory/Descriptive/Tree.lean`, line 88 | `prop:tree-operations` | Mathlib |  |
| `Descriptive.Tree.subAt_nil` | Mathlib | lemma | `Mathlib/SetTheory/Descriptive/Tree.lean`, line 84 | `prop:tree-operations` | Mathlib |  |
| `Descriptive.Tree.subAt_pullSub` | Mathlib | lemma | `Mathlib/SetTheory/Descriptive/Tree.lean`, line 132 | `prop:tree-operations` | Mathlib |  |
| `Descriptive.Tree.tree_eq_bot` | Mathlib | lemma | `Mathlib/SetTheory/Descriptive/Tree.lean`, line 58 | `prop:tree-operations` | Mathlib |  |
| `Descriptive.tree` | Mathlib | def | `Mathlib/SetTheory/Descriptive/Tree.lean`, line 32 | `def:tree`, `prop:tree-operations` | Mathlib |  |
| `Dioph` | Mathlib | def | `Mathlib/NumberTheory/Dioph.lean`, line 264 | `def:diophantine-set` | Mathlib |  |
| `Dioph.DiophFn` | Mathlib | def | `Mathlib/NumberTheory/Dioph.lean`, line 360 | `def:diophantine-set` | Mathlib |  |
| `Dioph.abs_poly_dioph` | Mathlib | theorem | `Mathlib/NumberTheory/Dioph.lean`, line 408 | `prop:diophantine-arithmetic` | Mathlib |  |
| `Dioph.add_dioph` | Mathlib | theorem | `Mathlib/NumberTheory/Dioph.lean`, line 551 | `prop:diophantine-arithmetic` | Mathlib |  |
| `Dioph.const_dioph` | Mathlib | theorem | `Mathlib/NumberTheory/Dioph.lean`, line 525 | `prop:diophantine-arithmetic` | Mathlib |  |
| `Dioph.diophFn_comp` | Mathlib | theorem | `Mathlib/NumberTheory/Dioph.lean`, line 500 | `prop:diophantine-closure` | Mathlib |  |
| `Dioph.dioph_comp` | Mathlib | theorem | `Mathlib/NumberTheory/Dioph.lean`, line 495 | `prop:diophantine-closure` | Mathlib |  |
| `Dioph.div_dioph` | Mathlib | theorem | `Mathlib/NumberTheory/Dioph.lean`, line 632 | `prop:diophantine-arithmetic` | Mathlib |  |
| `Dioph.dvd_dioph` | Mathlib | theorem | `Mathlib/NumberTheory/Dioph.lean`, line 597 | `prop:diophantine-arithmetic` | Mathlib |  |
| `Dioph.eq_dioph` | Mathlib | theorem | `Mathlib/NumberTheory/Dioph.lean`, line 542 | `prop:diophantine-arithmetic` | Mathlib |  |
| `Dioph.ex_dioph` | Mathlib | theorem | `Mathlib/NumberTheory/Dioph.lean`, line 366 | `prop:diophantine-closure` | Mathlib |  |
| `Dioph.inter` | Mathlib | theorem | `Mathlib/NumberTheory/Dioph.lean`, line 336 | `prop:diophantine-closure` | Mathlib |  |
| `Dioph.le_dioph` | Mathlib | theorem | `Mathlib/NumberTheory/Dioph.lean`, line 565 | `prop:diophantine-arithmetic` | Mathlib |  |
| `Dioph.lt_dioph` | Mathlib | theorem | `Mathlib/NumberTheory/Dioph.lean`, line 573 | `prop:diophantine-arithmetic` | Mathlib |  |
| `Dioph.modEq_dioph` | Mathlib | theorem | `Mathlib/NumberTheory/Dioph.lean`, line 625 | `prop:diophantine-arithmetic` | Mathlib |  |
| `Dioph.mod_dioph` | Mathlib | theorem | `Mathlib/NumberTheory/Dioph.lean`, line 604 | `prop:diophantine-arithmetic` | Mathlib |  |
| `Dioph.mul_dioph` | Mathlib | theorem | `Mathlib/NumberTheory/Dioph.lean`, line 558 | `prop:diophantine-arithmetic` | Mathlib |  |
| `Dioph.ne_dioph` | Mathlib | theorem | `Mathlib/NumberTheory/Dioph.lean`, line 579 | `prop:diophantine-arithmetic` | Mathlib |  |
| `Dioph.of_no_dummies` | Mathlib | theorem | `Mathlib/NumberTheory/Dioph.lean`, line 275 | `prop:diophantine-arithmetic` | Mathlib |  |
| `Dioph.pell_dioph` | Mathlib | theorem | `Mathlib/NumberTheory/Dioph.lean`, line 653 | `cor:pell-diophantine` | Mathlib |  |
| `Dioph.pow_dioph` | Mathlib | theorem | `Mathlib/NumberTheory/Dioph.lean`, line 686 | `thm:matiyasevich-exponentiation` | Mathlib |  |
| `Dioph.proj_dioph` | Mathlib | theorem | `Mathlib/NumberTheory/Dioph.lean`, line 412 | `prop:diophantine-arithmetic` | Mathlib |  |
| `Dioph.sub_dioph` | Mathlib | theorem | `Mathlib/NumberTheory/Dioph.lean`, line 586 | `prop:diophantine-arithmetic` | Mathlib |  |
| `Dioph.union` | Mathlib | theorem | `Mathlib/NumberTheory/Dioph.lean`, line 339 | `prop:diophantine-closure` | Mathlib |  |
| `Dioph.xn_dioph` | Mathlib | theorem | `Mathlib/NumberTheory/Dioph.lean`, line 678 | `cor:pell-diophantine` | Mathlib |  |
| `DirSupClosed` | Mathlib | def | `Mathlib/Order/DirSupClosed.lean`, line 48 | `def:club-stationary` | Mathlib |  |
| `DirectLimit.mk_eq_iSup_lift_mk` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/DirectLimit.lean`, line 62 | `prop:direct-limit-cardinality` | Mathlib |  |
| `DirectLimit.mk_eq_of_forall_lift_mk_eq` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/DirectLimit.lean`, line 88 | `prop:direct-limit-cardinality` | Mathlib |  |
| `DirectLimit.mk_le_of_aleph0_le` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/DirectLimit.lean`, line 53 | `prop:direct-limit-cardinality` | Mathlib |  |
| `DirectLimit.mk_le_sum` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/DirectLimit.lean`, line 48 | `prop:direct-limit-cardinality` | Mathlib |  |
| `DiscreteTopology` | Mathlib | class | `Mathlib/Topology/Order.lean`, line 309 | `def:finer-topology` | Mathlib |  |
| `Dynamics.IsDynCoverOf` | Mathlib | def | `Mathlib/Dynamics/TopologicalEntropy/CoverEntropy.lean`, line 84 | `def:dynamical-cover` | Mathlib |  |
| `Dynamics.IsDynCoverOf.iterate_le_pow` | Mathlib | lemma | `Mathlib/Dynamics/TopologicalEntropy/CoverEntropy.lean`, line 121 | `lem:cover-multiple` | Mathlib |  |
| `Dynamics.IsDynNetIn` | Mathlib | def | `Mathlib/Dynamics/TopologicalEntropy/NetEntropy.lean`, line 74 | `def:dynamical-cover` | Mathlib |  |
| `Dynamics.IsDynNetIn.card_le_card_of_isDynCoverOf` | Mathlib | lemma | `Mathlib/Dynamics/TopologicalEntropy/NetEntropy.lean`, line 93 | `prop:covers-nets` | Mathlib |  |
| `Dynamics.coverEntropy` | Mathlib | def | `Mathlib/Dynamics/TopologicalEntropy/CoverEntropy.lean`, line 438 | `def:topological-entropy` | Mathlib |  |
| `Dynamics.coverEntropyEntourage` | Mathlib | def | `Mathlib/Dynamics/TopologicalEntropy/CoverEntropy.lean`, line 342 | `def:topological-entropy` | Mathlib |  |
| `Dynamics.coverEntropyEntourage_finite_of_isCompact_invariant` | Mathlib | lemma | `Mathlib/Dynamics/TopologicalEntropy/CoverEntropy.lean`, line 422 | `prop:entropy-compact` | Mathlib |  |
| `Dynamics.coverEntropyEntourage_le_coverEntropyInfEntourage` | Mathlib | lemma | `Mathlib/Dynamics/TopologicalEntropy/CoverEntropy.lean`, line 417 | `prop:entropy-upper-bound` | Mathlib |  |
| `Dynamics.coverEntropyEntourage_le_log_coverMincard_div` | Mathlib | lemma | `Mathlib/Dynamics/TopologicalEntropy/CoverEntropy.lean`, line 396 | `prop:entropy-upper-bound` | Mathlib |  |
| `Dynamics.coverEntropyInf` | Mathlib | def | `Mathlib/Dynamics/TopologicalEntropy/CoverEntropy.lean`, line 445 | `def:topological-entropy` | Mathlib |  |
| `Dynamics.coverEntropyInfEntourage` | Mathlib | def | `Mathlib/Dynamics/TopologicalEntropy/CoverEntropy.lean`, line 348 | `def:topological-entropy` | Mathlib |  |
| `Dynamics.coverEntropyInf_antitone` | Mathlib | lemma | `Mathlib/Dynamics/TopologicalEntropy/CoverEntropy.lean`, line 448 | `prop:entropy-basic` | Mathlib |  |
| `Dynamics.coverEntropyInf_closure` | Mathlib | lemma | `Mathlib/Dynamics/TopologicalEntropy/Subset.lean`, line 128 | `thm:entropy-closure` | Mathlib |  |
| `Dynamics.coverEntropyInf_empty` | Mathlib | lemma | `Mathlib/Dynamics/TopologicalEntropy/CoverEntropy.lean`, line 496 | `prop:entropy-basic` | Mathlib |  |
| `Dynamics.coverEntropyInf_eq_coverEntropy` | Mathlib | lemma | `Mathlib/Dynamics/TopologicalEntropy/CoverEntropy.lean`, line 506 | `thm:entropy-inf-sup` | Mathlib |  |
| `Dynamics.coverEntropyInf_eq_iSup_basis` | Mathlib | lemma | `Mathlib/Dynamics/TopologicalEntropy/CoverEntropy.lean`, line 477 | `prop:entropy-basic` | Mathlib |  |
| `Dynamics.coverEntropyInf_eq_iSup_netEntropyInfEntourage` | Mathlib | theorem | `Mathlib/Dynamics/TopologicalEntropy/NetEntropy.lean`, line 337 | `thm:entropy-nets` | Mathlib |  |
| `Dynamics.coverEntropyInf_image_le_of_uniformContinuous` | Mathlib | theorem | `Mathlib/Dynamics/TopologicalEntropy/Semiconj.lean`, line 206 | `cor:entropy-semiconjugacy` | Mathlib |  |
| `Dynamics.coverEntropyInf_image_of_comap` | Mathlib | theorem | `Mathlib/Dynamics/TopologicalEntropy/Semiconj.lean`, line 158 | `thm:entropy-semiconjugacy` | Mathlib |  |
| `Dynamics.coverEntropyInf_le_coverEntropy` | Mathlib | lemma | `Mathlib/Dynamics/TopologicalEntropy/CoverEntropy.lean`, line 486 | `prop:entropy-basic` | Mathlib |  |
| `Dynamics.coverEntropyInf_monotone` | Mathlib | lemma | `Mathlib/Dynamics/TopologicalEntropy/Subset.lean`, line 85 | `prop:entropy-basic` | Mathlib |  |
| `Dynamics.coverEntropyInf_nonneg` | Mathlib | lemma | `Mathlib/Dynamics/TopologicalEntropy/CoverEntropy.lean`, line 499 | `prop:entropy-basic` | Mathlib |  |
| `Dynamics.coverEntropyInf_restrict_subset` | Mathlib | lemma | `Mathlib/Dynamics/TopologicalEntropy/Semiconj.lean`, line 185 | `cor:entropy-semiconjugacy` | Mathlib |  |
| `Dynamics.coverEntropy_antitone` | Mathlib | lemma | `Mathlib/Dynamics/TopologicalEntropy/CoverEntropy.lean`, line 452 | `prop:entropy-basic` | Mathlib |  |
| `Dynamics.coverEntropy_biUnion_finset` | Mathlib | lemma | `Mathlib/Dynamics/TopologicalEntropy/Subset.lean`, line 212 | `prop:entropy-basic` | Mathlib |  |
| `Dynamics.coverEntropy_closure` | Mathlib | theorem | `Mathlib/Dynamics/TopologicalEntropy/Subset.lean`, line 135 | `thm:entropy-closure` | Mathlib |  |
| `Dynamics.coverEntropy_empty` | Mathlib | lemma | `Mathlib/Dynamics/TopologicalEntropy/CoverEntropy.lean`, line 492 | `prop:entropy-basic` | Mathlib |  |
| `Dynamics.coverEntropy_eq_iSup_basis` | Mathlib | lemma | `Mathlib/Dynamics/TopologicalEntropy/CoverEntropy.lean`, line 468 | `prop:entropy-basic` | Mathlib |  |
| `Dynamics.coverEntropy_eq_iSup_netEntropyEntourage` | Mathlib | theorem | `Mathlib/Dynamics/TopologicalEntropy/NetEntropy.lean`, line 352 | `thm:entropy-nets` | Mathlib |  |
| `Dynamics.coverEntropy_image_le_of_uniformContinuous` | Mathlib | theorem | `Mathlib/Dynamics/TopologicalEntropy/Semiconj.lean`, line 198 | `cor:entropy-semiconjugacy` | Mathlib |  |
| `Dynamics.coverEntropy_image_of_comap` | Mathlib | theorem | `Mathlib/Dynamics/TopologicalEntropy/Semiconj.lean`, line 137 | `thm:entropy-semiconjugacy` | Mathlib |  |
| `Dynamics.coverEntropy_monotone` | Mathlib | lemma | `Mathlib/Dynamics/TopologicalEntropy/Subset.lean`, line 89 | `prop:entropy-basic` | Mathlib |  |
| `Dynamics.coverEntropy_restrict` | Mathlib | theorem | `Mathlib/Dynamics/TopologicalEntropy/Semiconj.lean`, line 193 | `cor:entropy-semiconjugacy` | Mathlib |  |
| `Dynamics.coverEntropy_restrict_subset` | Mathlib | lemma | `Mathlib/Dynamics/TopologicalEntropy/Semiconj.lean`, line 179 | `cor:entropy-semiconjugacy` | Mathlib |  |
| `Dynamics.coverEntropy_union` | Mathlib | lemma | `Mathlib/Dynamics/TopologicalEntropy/Subset.lean`, line 177 | `prop:entropy-basic` | Mathlib |  |
| `Dynamics.coverMincard` | Mathlib | def | `Mathlib/Dynamics/TopologicalEntropy/CoverEntropy.lean`, line 217 | `def:dynamical-cover` | Mathlib |  |
| `Dynamics.coverMincard_antitone` | Mathlib | lemma | `Mathlib/Dynamics/TopologicalEntropy/CoverEntropy.lean`, line 228 | `prop:cover-numbers` | Mathlib |  |
| `Dynamics.coverMincard_eq_zero_iff` | Mathlib | lemma | `Mathlib/Dynamics/TopologicalEntropy/CoverEntropy.lean`, line 257 | `prop:cover-numbers` | Mathlib |  |
| `Dynamics.coverMincard_finite_of_isCompact_invariant` | Mathlib | lemma | `Mathlib/Dynamics/TopologicalEntropy/CoverEntropy.lean`, line 306 | `prop:entropy-compact` | Mathlib |  |
| `Dynamics.coverMincard_finite_of_isCompact_uniformContinuous` | Mathlib | lemma | `Mathlib/Dynamics/TopologicalEntropy/CoverEntropy.lean`, line 300 | `prop:entropy-compact` | Mathlib |  |
| `Dynamics.coverMincard_le_netMaxcard` | Mathlib | lemma | `Mathlib/Dynamics/TopologicalEntropy/NetEntropy.lean`, line 224 | `prop:covers-nets` | Mathlib |  |
| `Dynamics.coverMincard_monotone_subset` | Mathlib | lemma | `Mathlib/Dynamics/TopologicalEntropy/Subset.lean`, line 57 | `prop:cover-numbers` | Mathlib |  |
| `Dynamics.coverMincard_monotone_time` | Mathlib | lemma | `Mathlib/Dynamics/TopologicalEntropy/CoverEntropy.lean`, line 224 | `prop:cover-numbers` | Mathlib |  |
| `Dynamics.coverMincard_mul_le_pow` | Mathlib | lemma | `Mathlib/Dynamics/TopologicalEntropy/CoverEntropy.lean`, line 282 | `lem:cover-multiple` | Mathlib |  |
| `Dynamics.coverMincard_union_le` | Mathlib | lemma | `Mathlib/Dynamics/TopologicalEntropy/Subset.lean`, line 151 | `prop:cover-numbers` | Mathlib |  |
| `Dynamics.coverMincard_univ` | Mathlib | lemma | `Mathlib/Dynamics/TopologicalEntropy/CoverEntropy.lean`, line 274 | `prop:cover-numbers` | Mathlib |  |
| `Dynamics.coverMincard_zero` | Mathlib | lemma | `Mathlib/Dynamics/TopologicalEntropy/CoverEntropy.lean`, line 265 | `prop:cover-numbers` | Mathlib |  |
| `Dynamics.dynEntourage` | Mathlib | def | `Mathlib/Dynamics/TopologicalEntropy/DynamicalEntourage.lean`, line 52 | `def:dynamical-entourage` | Mathlib |  |
| `Dynamics.dynEntourage_comp_subset` | Mathlib | lemma | `Mathlib/Dynamics/TopologicalEntropy/DynamicalEntourage.lean`, line 99 | `prop:dynamical-entourage` | Mathlib |  |
| `Dynamics.dynEntourage_mem_uniformity` | Mathlib | lemma | `Mathlib/Dynamics/TopologicalEntropy/DynamicalEntourage.lean`, line 66 | `prop:dynamical-entourage` | Mathlib |  |
| `Dynamics.dynEntourage_mono` | Mathlib | lemma | `Mathlib/Dynamics/TopologicalEntropy/DynamicalEntourage.lean`, line 123 | `prop:dynamical-entourage` | Mathlib |  |
| `Dynamics.isRefl_dynEntourage` | Mathlib | instance | `Mathlib/Dynamics/TopologicalEntropy/DynamicalEntourage.lean`, line 91 | `prop:dynamical-entourage` | Mathlib |  |
| `Dynamics.isSymm_dynEntourage` | Mathlib | instance | `Mathlib/Dynamics/TopologicalEntropy/DynamicalEntourage.lean`, line 95 | `prop:dynamical-entourage` | Mathlib |  |
| `Dynamics.netEntropyEntourage` | Mathlib | def | `Mathlib/Dynamics/TopologicalEntropy/NetEntropy.lean`, line 258 | `def:topological-entropy` | Mathlib |  |
| `Dynamics.netEntropyInfEntourage` | Mathlib | def | `Mathlib/Dynamics/TopologicalEntropy/NetEntropy.lean`, line 264 | `def:topological-entropy` | Mathlib |  |
| `Dynamics.netMaxcard` | Mathlib | def | `Mathlib/Dynamics/TopologicalEntropy/NetEntropy.lean`, line 108 | `def:dynamical-cover` | Mathlib |  |
| `Dynamics.netMaxcard_antitone` | Mathlib | lemma | `Mathlib/Dynamics/TopologicalEntropy/NetEntropy.lean`, line 119 | `prop:cover-numbers` | Mathlib |  |
| `Dynamics.netMaxcard_eq_zero_iff` | Mathlib | lemma | `Mathlib/Dynamics/TopologicalEntropy/NetEntropy.lean`, line 166 | `prop:cover-numbers` | Mathlib |  |
| `Dynamics.netMaxcard_le_coverMincard` | Mathlib | lemma | `Mathlib/Dynamics/TopologicalEntropy/NetEntropy.lean`, line 213 | `prop:covers-nets` | Mathlib |  |
| `Dynamics.netMaxcard_monotone_subset` | Mathlib | lemma | `Mathlib/Dynamics/TopologicalEntropy/Subset.lean`, line 61 | `prop:cover-numbers` | Mathlib |  |
| `Dynamics.netMaxcard_monotone_time` | Mathlib | lemma | `Mathlib/Dynamics/TopologicalEntropy/NetEntropy.lean`, line 115 | `prop:cover-numbers` | Mathlib |  |
| `Dynamics.netMaxcard_univ` | Mathlib | lemma | `Mathlib/Dynamics/TopologicalEntropy/NetEntropy.lean`, line 189 | `prop:cover-numbers` | Mathlib |  |
| `Dynamics.netMaxcard_zero` | Mathlib | lemma | `Mathlib/Dynamics/TopologicalEntropy/NetEntropy.lean`, line 181 | `prop:cover-numbers` | Mathlib |  |
| `ENat.card` | Mathlib | def | `Mathlib/SetTheory/Cardinal/Finite.lean`, line 285 | `def:number-of-elements` | Mathlib |  |
| `ENat.card_le_card_of_injective` | Mathlib | lemma | `Mathlib/SetTheory/Cardinal/Finite.lean`, line 329 | `prop:number-of-elements` | Mathlib |  |
| `ENat.card_prod` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Finite.lean`, line 372 | `prop:number-of-elements` | Mathlib |  |
| `ENat.card_sum` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Finite.lean`, line 311 | `prop:number-of-elements` | Mathlib |  |
| `Encodable.encode_inl` | Mathlib | theorem | `Mathlib/Logic/Encodable/Basic.lean`, line 245 | `def:standard-codings` | Mathlib |  |
| `Encodable.encode_inr` | Mathlib | theorem | `Mathlib/Logic/Encodable/Basic.lean`, line 249 | `def:standard-codings` | Mathlib |  |
| `Encodable.encode_list_cons` | Mathlib | theorem | `Mathlib/Logic/Equiv/List.lean`, line 78 | `def:standard-codings` | Mathlib |  |
| `Encodable.encode_list_nil` | Mathlib | theorem | `Mathlib/Logic/Equiv/List.lean`, line 74 | `def:standard-codings` | Mathlib |  |
| `Encodable.encode_none` | Mathlib | theorem | `Mathlib/Logic/Encodable/Basic.lean`, line 151 | `def:standard-codings` | Mathlib |  |
| `Encodable.encode_prod_val` | Mathlib | theorem | `Mathlib/Logic/Encodable/Basic.lean`, line 337 | `def:standard-codings` | Mathlib |  |
| `Encodable.encode_some` | Mathlib | theorem | `Mathlib/Logic/Encodable/Basic.lean`, line 155 | `def:standard-codings` | Mathlib |  |
| `Equiv.Computable` | Mathlib | def | `Mathlib/Computability/Reduce.lean`, line 177 | `prop:many-one-bijection` | Mathlib |  |
| `Equiv.inducedStructure` | Mathlib | def | `Mathlib/ModelTheory/Basic.lean`, line 811 | `prop:transport-of-structure` | Mathlib |  |
| `Equiv.inducedStructureEquiv` | Mathlib | def | `Mathlib/ModelTheory/Basic.lean`, line 815 | `prop:transport-of-structure` | Mathlib |  |
| `Equivalence.eqvGen_eq` | Mathlib | theorem | `Mathlib/Logic/Relation.lean`, line 1036 | `prop:relation-closures` | Mathlib |  |
| `Filter` | Mathlib | structure | `Mathlib/Order/Filter/Defs.lean`, line 75 | `def:ultrafilter` | Mathlib |  |
| `Filter.EventuallyConst.of_antitone_of_lt_cof` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/EventuallyConst.lean`, line 49 | `prop:eventually-constant` | Mathlib |  |
| `Filter.EventuallyConst.of_monotone_of_lt_cof` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/EventuallyConst.lean`, line 40 | `prop:eventually-constant` | Mathlib |  |
| `Filter.HasBasis` | Mathlib | structure | `Mathlib/Order/Filter/Bases/Basic.lean`, line 206 | `def:neighbourhood` | Mathlib |  |
| `Filter.HasBasis.ge_iff` | Mathlib | theorem | `Mathlib/Order/Filter/Bases/Basic.lean`, line 367 | `prop:filter-convergence` | Mathlib |  |
| `Filter.HasBasis.iInter_mul_left_eq_closure` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Pointwise.lean`, line 334 | `prop:closures-in-groups` | Mathlib |  |
| `Filter.HasBasis.iInter_mul_right_eq_closure` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Pointwise.lean`, line 319 | `prop:closures-in-groups` | Mathlib |  |
| `Filter.HasBasis.tendsto_right_iff` | Mathlib | theorem | `Mathlib/Order/Filter/Bases/Basic.lean`, line 663 | `prop:continuity-at-point`, `prop:map-limits` | Mathlib |  |
| `Filter.NeBot` | Mathlib | class | `Mathlib/Order/Filter/Defs.lean`, line 271 | `def:ultrafilter` | Mathlib |  |
| `Filter.Product` | Mathlib | def | `Mathlib/Order/Filter/Germ/Basic.lean`, line 91 | `def:ultraproduct` | Mathlib |  |
| `Filter.Tendsto` | Mathlib | def | `Mathlib/Order/Filter/Defs.lean`, line 416 | `def:filter-convergence` | Mathlib |  |
| `Filter.Tendsto.comp` | Mathlib | theorem | `Mathlib/Order/Filter/Tendsto.lean`, line 125 | `prop:continuity-at-point` | Mathlib |  |
| `Filter.Tendsto.mapClusterPt` | Mathlib | theorem | `Mathlib/Topology/ClusterPt.lean`, line 175 | `prop:map-limits` | Mathlib |  |
| `Filter.atTop` | Mathlib | def | `Mathlib/Order/Filter/AtTopBot/Defs.lean`, line 43 | `def:filter-convergence` | Mathlib |  |
| `Filter.cofinite` | Mathlib | def | `Mathlib/Order/Filter/Cofinite.lean`, line 41 | `def:ultrafilter` | Mathlib |  |
| `Filter.cofinite_eq_bot_iff` | Mathlib | theorem | `Mathlib/Order/Filter/Cofinite.lean`, line 61 | `prop:filter-generation` | Mathlib |  |
| `Filter.empty_mem_iff_bot` | Mathlib | theorem | `Mathlib/Order/Filter/Basic.lean`, line 399 | `thm:number-of-ultrafilters` | Mathlib |  |
| `Filter.eq_principal_of_finite` | Mathlib | theorem | `Mathlib/Order/Filter/Finite.lean`, line 236 | `prop:filter-generation` | Mathlib |  |
| `Filter.generate` | Mathlib | def | `Mathlib/Order/Filter/Basic.lean`, line 170 | `prop:filter-generation` | Mathlib |  |
| `Filter.generate_neBot_iff` | Mathlib | theorem | `Mathlib/Order/Filter/Bases/Finite.lean`, line 59 | `prop:filter-generation` | Mathlib |  |
| `Filter.hyperfilter` | Mathlib | def | `Mathlib/Order/Filter/Ultrafilter/Basic.lean`, line 100 | `lem:ultrafilter-lemma` | Mathlib |  |
| `Filter.hyperfilter_le_cofinite` | Mathlib | theorem | `Mathlib/Order/Filter/Ultrafilter/Basic.lean`, line 105 | `lem:ultrafilter-lemma` | Mathlib |  |
| `Filter.inter_mem_iff` | Mathlib | theorem | `Mathlib/Order/Filter/Basic.lean`, line 100 | `prop:ultrafilter-properties` | Mathlib |  |
| `Filter.le_def` | Mathlib | theorem | `Mathlib/Order/Filter/Defs.lean`, line 188 | `def:filter-convergence` | Mathlib |  |
| `Filter.le_generate_iff` | Mathlib | theorem | `Mathlib/Order/Filter/Basic.lean`, line 179 | `prop:filter-generation` | Mathlib |  |
| `Filter.le_iff_ultrafilter` | Mathlib | theorem | `Mathlib/Order/Filter/Ultrafilter/Defs.lean`, line 349 | `prop:filter-convergence` | Mathlib |  |
| `Filter.le_pure_iff` | Mathlib | theorem | `Mathlib/Order/Filter/Map.lean`, line 840 | `prop:discrete-indiscrete` | Mathlib |  |
| `Filter.map` | Mathlib | def | `Mathlib/Order/Filter/Defs.lean`, line 407 | `def:filter-convergence` | Mathlib |  |
| `Filter.mem_cofinite` | Mathlib | theorem | `Mathlib/Order/Filter/Cofinite.lean`, line 45 | `def:ultrafilter` | Mathlib |  |
| `Filter.mem_generate_iff` | Mathlib | theorem | `Mathlib/Order/Filter/Finite.lean`, line 62 | `prop:filter-generation` | Mathlib |  |
| `Filter.mem_iff_ultrafilter` | Mathlib | theorem | `Mathlib/Order/Filter/Ultrafilter/Defs.lean`, line 343 | `lem:ultrafilter-lemma` | Mathlib |  |
| `Filter.notMem_hyperfilter_of_finite` | Mathlib | theorem | `Mathlib/Order/Filter/Ultrafilter/Basic.lean`, line 115 | `lem:ultrafilter-lemma` | Mathlib |  |
| `Filter.principal` | Mathlib | def | `Mathlib/Order/Filter/Defs.lean`, line 148 | `def:ultrafilter` | Mathlib |  |
| `Filter.productSetoid` | Mathlib | def | `Mathlib/Order/Filter/Germ/Basic.lean`, line 83 | `lem:ultraproduct-relation` | Mathlib |  |
| `Fin.Embedding.exists_embedding_disjoint_range_of_add_le_ENat_card` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Embedding.lean`, line 44 | `prop:extending-finite-injections` | Mathlib |  |
| `Fin.Embedding.restrictSurjective_of_le_ENatCard` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Embedding.lean`, line 82 | `prop:extending-finite-injections` | Mathlib |  |
| `Finite.to_wellFoundedLT` | Mathlib | instance | `Mathlib/Data/Fintype/Card.lean`, line 450 | `prop:finite-ordinals` | Mathlib |  |
| `FiniteDimensional.completeSpace` | Mathlib | theorem | `Mathlib/Topology/Algebra/Module/FiniteDimension.lean`, line 542 | `thm:finite-dimensional-norms` | Mathlib |  |
| `FiniteDimensional.of_isCompact_closedBall₀` | Mathlib | theorem | `Mathlib/Analysis/Normed/Module/FiniteDimension.lean`, line 474 | `thm:riesz-compact-ball` | Mathlib |  |
| `FiniteDimensional.proper` | Mathlib | theorem | `Mathlib/Analysis/Normed/Module/FiniteDimension.lean`, line 552 | `thm:riesz-compact-ball` | Mathlib |  |
| `Finsets` | Mathlib | def | `Mathlib/SetTheory/Lists.lean`, line 413 | `def:hereditarily-finite-list` | Mathlib |  |
| `FirstOrder.ACF_models_genericPolyMapSurjOnOfInjOn_of_prime` | Mathlib | theorem | `Mathlib/FieldTheory/AxGrothendieck.lean`, line 167 | `thm:ax-grothendieck` | Mathlib |  |
| `FirstOrder.ACF_models_genericPolyMapSurjOnOfInjOn_of_prime_or_zero` | Mathlib | theorem | `Mathlib/FieldTheory/AxGrothendieck.lean`, line 177 | `thm:ax-grothendieck` | Mathlib |  |
| `FirstOrder.Field.ACF_categorical` | Mathlib | theorem | `Mathlib/ModelTheory/Algebra/Field/IsAlgClosed.lean`, line 145 | `thm:acf-categorical` | Mathlib |  |
| `FirstOrder.Field.ACF_isComplete` | Mathlib | theorem | `Mathlib/ModelTheory/Algebra/Field/IsAlgClosed.lean`, line 165 | `thm:acf-complete`, `thm:lefschetz-principle` | Mathlib |  |
| `FirstOrder.Field.ACF_isSatisfiable` | Mathlib | theorem | `Mathlib/ModelTheory/Algebra/Field/IsAlgClosed.lean`, line 130 | `prop:models-of-acf` | Mathlib |  |
| `FirstOrder.Field.ACF_zero_realize_iff_finite_ACF_prime_not_realize` | Mathlib | theorem | `Mathlib/ModelTheory/Algebra/Field/IsAlgClosed.lean`, line 237 | `thm:lefschetz-principle` | Mathlib |  |
| `FirstOrder.Field.ACF_zero_realize_iff_infinite_ACF_prime_realize` | Mathlib | theorem | `Mathlib/ModelTheory/Algebra/Field/IsAlgClosed.lean`, line 224 | `thm:lefschetz-principle` | Mathlib |  |
| `FirstOrder.Field.FieldAxiom` | Mathlib | inductive | `Mathlib/ModelTheory/Algebra/Field/Basic.lean`, line 41 | `def:theory-acf` | Mathlib |  |
| `FirstOrder.Field.FieldAxiom.realize_toSentence_iff_toProp` | Mathlib | theorem | `Mathlib/ModelTheory/Algebra/Field/Basic.lean`, line 83 | `prop:models-of-acf` | Mathlib |  |
| `FirstOrder.Field.charP_iff_model_fieldOfChar` | Mathlib | theorem | `Mathlib/ModelTheory/Algebra/Field/CharP.lean`, line 67 | `prop:models-of-acf` | Mathlib |  |
| `FirstOrder.Field.charP_of_model_fieldOfChar` | Mathlib | theorem | `Mathlib/ModelTheory/Algebra/Field/CharP.lean`, line 90 | `prop:models-of-acf` | Mathlib |  |
| `FirstOrder.Field.eqZero` | Mathlib | def | `Mathlib/ModelTheory/Algebra/Field/CharP.lean`, line 37 | `def:theory-acf` | Mathlib |  |
| `FirstOrder.Field.fieldOfModelACF` | Mathlib | def | `Mathlib/ModelTheory/Algebra/Field/IsAlgClosed.lean`, line 110 | `prop:models-of-acf` | Mathlib |  |
| `FirstOrder.Field.fieldOfModelField` | Mathlib | abbrev | `Mathlib/ModelTheory/Algebra/Field/Basic.lean`, line 104 | `prop:models-of-acf` | Mathlib |  |
| `FirstOrder.Field.finite_ACF_prime_not_realize_of_ACF_zero_realize` | Mathlib | theorem | `Mathlib/ModelTheory/Algebra/Field/IsAlgClosed.lean`, line 181 | `thm:lefschetz-principle` | Mathlib |  |
| `FirstOrder.Field.genericMonicPolyHasRoot` | Mathlib | def | `Mathlib/ModelTheory/Algebra/Field/IsAlgClosed.lean`, line 71 | `def:theory-acf` | Mathlib |  |
| `FirstOrder.Field.isAlgClosed_of_model_ACF` | Mathlib | theorem | `Mathlib/ModelTheory/Algebra/Field/IsAlgClosed.lean`, line 116 | `prop:models-of-acf` | Mathlib |  |
| `FirstOrder.Field.modelField_of_modelACF` | Mathlib | theorem | `Mathlib/ModelTheory/Algebra/Field/IsAlgClosed.lean`, line 102 | `prop:models-of-acf` | Mathlib |  |
| `FirstOrder.Field.model_fieldOfChar_of_charP` | Mathlib | instance | `Mathlib/ModelTheory/Algebra/Field/CharP.lean`, line 84 | `prop:models-of-acf` | Mathlib |  |
| `FirstOrder.Field.realize_genericMonicPolyHasRoot` | Mathlib | theorem | `Mathlib/ModelTheory/Algebra/Field/IsAlgClosed.lean`, line 74 | `prop:models-of-acf` | Mathlib |  |
| `FirstOrder.Language` | Mathlib | structure | `Mathlib/ModelTheory/Basic.lean`, line 59 | `def:first-order-language` | Mathlib |  |
| `FirstOrder.Language.Amalgamation` | Mathlib | def | `Mathlib/ModelTheory/Fraisse.lean`, line 109 | `def:amalgamation-class` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula` | Mathlib | inductive | `Mathlib/ModelTheory/Syntax.lean`, line 309 | `def:first-order-formula` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.IsAtomic` | Mathlib | inductive | `Mathlib/ModelTheory/Complexity.lean`, line 49 | `def:quantifier-free-formula` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.IsAtomic.realize_comp_of_injective` | Mathlib | lemma | `Mathlib/ModelTheory/Complexity.lean`, line 357 | `lem:homomorphisms-atomic-formulas` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.IsExistential` | Mathlib | inductive | `Mathlib/ModelTheory/Complexity.lean`, line 342 | `def:quantifier-free-formula` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.IsExistential.realize_embedding` | Mathlib | lemma | `Mathlib/ModelTheory/Complexity.lean`, line 398 | `prop:satisfaction-isomorphism` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.IsPrenex` | Mathlib | inductive | `Mathlib/ModelTheory/Complexity.lean`, line 118 | `def:quantifier-free-formula` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.IsQF` | Mathlib | inductive | `Mathlib/ModelTheory/Complexity.lean`, line 71 | `def:quantifier-free-formula` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.IsQF.realize_embedding` | Mathlib | lemma | `Mathlib/ModelTheory/Complexity.lean`, line 374 | `lem:homomorphisms-atomic-formulas`, `prop:satisfaction-isomorphism` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.IsUniversal` | Mathlib | inductive | `Mathlib/ModelTheory/Complexity.lean`, line 330 | `def:quantifier-free-formula` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.IsUniversal.realize_embedding` | Mathlib | lemma | `Mathlib/ModelTheory/Complexity.lean`, line 387 | `prop:satisfaction-isomorphism` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.Realize` | Mathlib | def | `Mathlib/ModelTheory/Semantics.lean`, line 247 | `def:satisfaction` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.all_iff_not_ex_not` | Mathlib | theorem | `Mathlib/ModelTheory/Equivalence.lean`, line 226 | `prop:equivalence-modulo-theory` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.card_le` | Mathlib | theorem | `Mathlib/ModelTheory/Encoding.lean`, line 291 | `thm:number-of-formulas` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.constantsVarsEquiv` | Mathlib | def | `Mathlib/ModelTheory/Syntax.lean`, line 603 | `prop:satisfaction-expansion` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.ex` | Mathlib | def | `Mathlib/ModelTheory/Syntax.lean`, line 383 | `def:first-order-formula` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.ex_iff_not_all_not` | Mathlib | theorem | `Mathlib/ModelTheory/Equivalence.lean`, line 229 | `prop:equivalence-modulo-theory` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.freeVarFinset` | Mathlib | def | `Mathlib/ModelTheory/Syntax.lean`, line 403 | `def:first-order-formula` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.iInf` | Mathlib | def | `Mathlib/ModelTheory/Syntax.lean`, line 629 | `def:first-order-formula` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.iSup` | Mathlib | def | `Mathlib/ModelTheory/Syntax.lean`, line 621 | `def:first-order-formula` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.iff` | Mathlib | def | `Mathlib/ModelTheory/Syntax.lean`, line 396 | `def:first-order-formula` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.iff_not_not` | Mathlib | theorem | `Mathlib/ModelTheory/Equivalence.lean`, line 214 | `prop:equivalence-modulo-theory` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.iff_toPrenex` | Mathlib | theorem | `Mathlib/ModelTheory/Complexity.lean`, line 298 | `thm:prenex-normal-form` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.imp_iff_not_sup` | Mathlib | theorem | `Mathlib/ModelTheory/Equivalence.lean`, line 217 | `prop:equivalence-modulo-theory` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.inf_iff_not_sup_not` | Mathlib | theorem | `Mathlib/ModelTheory/Equivalence.lean`, line 223 | `prop:equivalence-modulo-theory` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.inf_not_iff_bot` | Mathlib | lemma | `Mathlib/ModelTheory/Equivalence.lean`, line 236 | `prop:equivalence-modulo-theory` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.listEncode` | Mathlib | def | `Mathlib/ModelTheory/Encoding.lean`, line 162 | `lem:unique-readability` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.listEncode_sigma_injective` | Mathlib | theorem | `Mathlib/ModelTheory/Encoding.lean`, line 287 | `lem:unique-readability` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.not` | Mathlib | def | `Mathlib/ModelTheory/Syntax.lean`, line 378 | `def:first-order-formula` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.realize_alls` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 799 | `prop:satisfaction-basic` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.realize_constantsVarsEquiv` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 474 | `prop:satisfaction-expansion` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.realize_ex` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 339 | `prop:satisfaction-basic` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.realize_exs` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 808 | `prop:satisfaction-basic` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.realize_iInf` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 905 | `prop:satisfaction-basic` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.realize_iSup` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 898 | `prop:satisfaction-basic` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.realize_iff` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 344 | `prop:satisfaction-basic` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.realize_inf` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 274 | `prop:satisfaction-basic` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.realize_not` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 262 | `prop:satisfaction-basic` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.realize_restrictFreeVar` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 441 | `prop:satisfaction-basic` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.realize_restrictFreeVar'` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 467 | `prop:satisfaction-basic` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.realize_subst` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 429 | `lem:renaming-bound-variables`, `prop:satisfaction-basic` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.realize_sup` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 321 | `prop:satisfaction-basic` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.realize_toPrenex` | Mathlib | theorem | `Mathlib/ModelTheory/Complexity.lean`, line 261 | `thm:prenex-normal-form` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.realize_top` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 271 | `prop:satisfaction-basic` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.subst` | Mathlib | def | `Mathlib/ModelTheory/Syntax.lean`, line 598 | `def:first-order-formula` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.sup_iff_not_inf_not` | Mathlib | theorem | `Mathlib/ModelTheory/Equivalence.lean`, line 220 | `prop:equivalence-modulo-theory` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.sup_not_iff_top` | Mathlib | lemma | `Mathlib/ModelTheory/Equivalence.lean`, line 240 | `prop:equivalence-modulo-theory` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.toPrenex` | Mathlib | def | `Mathlib/ModelTheory/Complexity.lean`, line 203 | `thm:prenex-normal-form` | Mathlib |  |
| `FirstOrder.Language.BoundedFormula.toPrenex_isPrenex` | Mathlib | theorem | `Mathlib/ModelTheory/Complexity.lean`, line 210 | `thm:prenex-normal-form` | Mathlib |  |
| `FirstOrder.Language.ClosedUnder` | Mathlib | def | `Mathlib/ModelTheory/Substructures.lean`, line 67 | `def:substructure` | Mathlib |  |
| `FirstOrder.Language.Constants` | Mathlib | abbrev | `Mathlib/ModelTheory/Basic.lean`, line 87 | `def:first-order-language` | Mathlib |  |
| `FirstOrder.Language.Constants.term` | Mathlib | def | `Mathlib/ModelTheory/Syntax.lean`, line 167 | `def:first-order-term` | Mathlib |  |
| `FirstOrder.Language.DefinableSet` | Mathlib | def | `Mathlib/ModelTheory/Definability.lean`, line 327 | `def:definable-set` | Mathlib |  |
| `FirstOrder.Language.DefinableSet.instBooleanAlgebra` | Mathlib | instance | `Mathlib/ModelTheory/Definability.lean`, line 424 | `prop:definable-sets-boolean-algebra` | Mathlib |  |
| `FirstOrder.Language.DirectLimit` | Mathlib | def | `Mathlib/ModelTheory/DirectLimit.lean`, line 154 | `def:direct-limit-structures` | Mathlib |  |
| `FirstOrder.Language.DirectLimit.Equiv_iSup` | Mathlib | def | `Mathlib/ModelTheory/DirectLimit.lean`, line 462 | `prop:direct-limit-universal` | Mathlib |  |
| `FirstOrder.Language.DirectLimit.cg` | Mathlib | theorem | `Mathlib/ModelTheory/DirectLimit.lean`, line 412 | `prop:direct-limit-basic` | Mathlib |  |
| `FirstOrder.Language.DirectLimit.cod_partialEquivLimit` | Mathlib | theorem | `Mathlib/ModelTheory/PartialEquiv.lean`, line 348 | `prop:partial-equivalence-basic` | Mathlib |  |
| `FirstOrder.Language.DirectLimit.dom_partialEquivLimit` | Mathlib | theorem | `Mathlib/ModelTheory/PartialEquiv.lean`, line 345 | `prop:partial-equivalence-basic` | Mathlib |  |
| `FirstOrder.Language.DirectLimit.equiv_iff` | Mathlib | theorem | `Mathlib/ModelTheory/DirectLimit.lean`, line 167 | `prop:direct-limit-basic` | Mathlib |  |
| `FirstOrder.Language.DirectLimit.equiv_lift` | Mathlib | def | `Mathlib/ModelTheory/DirectLimit.lean`, line 389 | `prop:direct-limit-universal` | Mathlib |  |
| `FirstOrder.Language.DirectLimit.equiv_lift_of` | Mathlib | theorem | `Mathlib/ModelTheory/DirectLimit.lean`, line 405 | `prop:direct-limit-universal` | Mathlib |  |
| `FirstOrder.Language.DirectLimit.exists_fg_substructure_in_Sigma` | Mathlib | theorem | `Mathlib/ModelTheory/DirectLimit.lean`, line 317 | `prop:direct-limit-basic` | Mathlib |  |
| `FirstOrder.Language.DirectLimit.exists_of` | Mathlib | theorem | `Mathlib/ModelTheory/DirectLimit.lean`, line 301 | `prop:direct-limit-basic` | Mathlib |  |
| `FirstOrder.Language.DirectLimit.funMap_quotient_mk'_sigma_mk'` | Mathlib | theorem | `Mathlib/ModelTheory/DirectLimit.lean`, line 233 | `def:direct-limit-structures` | Mathlib |  |
| `FirstOrder.Language.DirectLimit.funMap_unify_equiv` | Mathlib | theorem | `Mathlib/ModelTheory/DirectLimit.lean`, line 179 | `prop:direct-limit-basic` | Mathlib |  |
| `FirstOrder.Language.DirectLimit.iSup_range_of_eq_top` | Mathlib | theorem | `Mathlib/ModelTheory/DirectLimit.lean`, line 310 | `prop:direct-limit-basic` | Mathlib |  |
| `FirstOrder.Language.DirectLimit.le_partialEquivLimit` | Mathlib | theorem | `Mathlib/ModelTheory/PartialEquiv.lean`, line 360 | `prop:partial-equivalence-basic` | Mathlib |  |
| `FirstOrder.Language.DirectLimit.lift` | Mathlib | def | `Mathlib/ModelTheory/DirectLimit.lean`, line 335 | `prop:direct-limit-universal` | Mathlib |  |
| `FirstOrder.Language.DirectLimit.liftInclusion` | Mathlib | def | `Mathlib/ModelTheory/DirectLimit.lean`, line 448 | `prop:direct-limit-universal` | Mathlib |  |
| `FirstOrder.Language.DirectLimit.liftInclusion_of` | Mathlib | theorem | `Mathlib/ModelTheory/DirectLimit.lean`, line 453 | `prop:direct-limit-universal` | Mathlib |  |
| `FirstOrder.Language.DirectLimit.lift_of` | Mathlib | theorem | `Mathlib/ModelTheory/DirectLimit.lean`, line 368 | `prop:direct-limit-universal` | Mathlib |  |
| `FirstOrder.Language.DirectLimit.lift_unique` | Mathlib | theorem | `Mathlib/ModelTheory/DirectLimit.lean`, line 370 | `prop:direct-limit-universal` | Mathlib |  |
| `FirstOrder.Language.DirectLimit.of` | Mathlib | def | `Mathlib/ModelTheory/DirectLimit.lean`, line 268 | `def:direct-limit-structures`, `prop:direct-limit-basic` | Mathlib |  |
| `FirstOrder.Language.DirectLimit.of_f` | Mathlib | theorem | `Mathlib/ModelTheory/DirectLimit.lean`, line 293 | `prop:direct-limit-basic` | Mathlib |  |
| `FirstOrder.Language.DirectLimit.partialEquivLimit` | Mathlib | def | `Mathlib/ModelTheory/PartialEquiv.lean`, line 327 | `prop:partial-equivalence-basic` | Mathlib |  |
| `FirstOrder.Language.DirectLimit.rangeLiftInclusion` | Mathlib | lemma | `Mathlib/ModelTheory/DirectLimit.lean`, line 458 | `prop:direct-limit-universal` | Mathlib |  |
| `FirstOrder.Language.DirectLimit.range_lift` | Mathlib | lemma | `Mathlib/ModelTheory/DirectLimit.lean`, line 376 | `prop:direct-limit-universal` | Mathlib |  |
| `FirstOrder.Language.DirectLimit.relMap_quotient_mk'_sigma_mk'` | Mathlib | theorem | `Mathlib/ModelTheory/DirectLimit.lean`, line 243 | `def:direct-limit-structures` | Mathlib |  |
| `FirstOrder.Language.DirectLimit.relMap_unify_equiv` | Mathlib | theorem | `Mathlib/ModelTheory/DirectLimit.lean`, line 186 | `prop:direct-limit-basic` | Mathlib |  |
| `FirstOrder.Language.DirectLimit.setoid` | Mathlib | def | `Mathlib/ModelTheory/DirectLimit.lean`, line 126 | `def:direct-limit-structures`, `prop:direct-limit-basic` | Mathlib |  |
| `FirstOrder.Language.DirectedSystem.natLERec` | Mathlib | def | `Mathlib/ModelTheory/DirectLimit.lean`, line 56 | `def:direct-limit-structures` | Mathlib |  |
| `FirstOrder.Language.ElementarilyEquivalent` | Mathlib | def | `Mathlib/ModelTheory/Semantics.lean`, line 710 | `def:elementary-equivalence` | Mathlib |  |
| `FirstOrder.Language.ElementarilyEquivalent.infinite_iff` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 1148 | `ex:cardinality-sentences` | Mathlib |  |
| `FirstOrder.Language.ElementarilyEquivalent.nonempty_iff` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 1142 | `ex:cardinality-sentences`, `prop:elementary-substructures-basic` | Mathlib |  |
| `FirstOrder.Language.ElementarilyEquivalent.symm` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 1122 | `prop:models-of-theories` | Mathlib |  |
| `FirstOrder.Language.ElementarilyEquivalent.theory_model_iff` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 1135 | `prop:models-of-theories` | Mathlib |  |
| `FirstOrder.Language.ElementarilyEquivalent.trans` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 1126 | `prop:models-of-theories` | Mathlib |  |
| `FirstOrder.Language.ElementaryEmbedding` | Mathlib | structure | `Mathlib/ModelTheory/ElementaryMaps.lean`, line 44 | `def:elementary-map` | Mathlib |  |
| `FirstOrder.Language.ElementaryEmbedding.comp` | Mathlib | def | `Mathlib/ModelTheory/ElementaryMaps.lean`, line 183 | `prop:elementary-embeddings-basic` | Mathlib |  |
| `FirstOrder.Language.ElementaryEmbedding.elementarilyEquivalent` | Mathlib | theorem | `Mathlib/ModelTheory/ElementaryMaps.lean`, line 102 | `prop:elementary-embeddings-basic` | Mathlib |  |
| `FirstOrder.Language.ElementaryEmbedding.injective` | Mathlib | theorem | `Mathlib/ModelTheory/ElementaryMaps.lean`, line 106 | `prop:elementary-embeddings-basic` | Mathlib |  |
| `FirstOrder.Language.ElementaryEmbedding.liftWithConstants` | Mathlib | def | `Mathlib/ModelTheory/ElementaryMaps.lean`, line 197 | `lem:elementary-diagram`, `prop:elementary-embeddings-basic` | Mathlib |  |
| `FirstOrder.Language.ElementaryEmbedding.map_boundedFormula` | Mathlib | theorem | `Mathlib/ModelTheory/ElementaryMaps.lean`, line 74 | `def:elementary-map` | Mathlib |  |
| `FirstOrder.Language.ElementaryEmbedding.map_formula` | Mathlib | theorem | `Mathlib/ModelTheory/ElementaryMaps.lean`, line 92 | `def:elementary-map`, `thm:tarski-vaught` | Mathlib |  |
| `FirstOrder.Language.ElementaryEmbedding.map_fun` | Mathlib | theorem | `Mathlib/ModelTheory/ElementaryMaps.lean`, line 114 | `prop:elementary-embeddings-basic` | Mathlib |  |
| `FirstOrder.Language.ElementaryEmbedding.map_rel` | Mathlib | theorem | `Mathlib/ModelTheory/ElementaryMaps.lean`, line 121 | `prop:elementary-embeddings-basic` | Mathlib |  |
| `FirstOrder.Language.ElementaryEmbedding.ofModelsElementaryDiagram` | Mathlib | def | `Mathlib/ModelTheory/ElementaryMaps.lean`, line 224 | `lem:elementary-diagram` | Mathlib |  |
| `FirstOrder.Language.ElementaryEmbedding.refl` | Mathlib | def | `Mathlib/ModelTheory/ElementaryMaps.lean`, line 170 | `prop:elementary-embeddings-basic` | Mathlib |  |
| `FirstOrder.Language.ElementaryEmbedding.theory_model_iff` | Mathlib | theorem | `Mathlib/ModelTheory/ElementaryMaps.lean`, line 99 | `lem:elementary-diagram`, `prop:elementary-embeddings-basic` | Mathlib |  |
| `FirstOrder.Language.ElementaryEmbedding.toEmbedding` | Mathlib | def | `Mathlib/ModelTheory/ElementaryMaps.lean`, line 135 | `prop:elementary-embeddings-basic` | Mathlib |  |
| `FirstOrder.Language.ElementarySubstructure` | Mathlib | structure | `Mathlib/ModelTheory/ElementarySubstructures.lean`, line 48 | `def:elementary-substructure` | Mathlib |  |
| `FirstOrder.Language.ElementarySubstructure.elementarilyEquivalent` | Mathlib | theorem | `Mathlib/ModelTheory/ElementarySubstructures.lean`, line 120 | `prop:elementary-substructures-basic` | Mathlib |  |
| `FirstOrder.Language.ElementarySubstructure.instTop` | Mathlib | instance | `Mathlib/ModelTheory/ElementarySubstructures.lean`, line 92 | `prop:elementary-substructures-basic` | Mathlib |  |
| `FirstOrder.Language.ElementarySubstructure.meetsDefinable` | Mathlib | theorem | `Mathlib/ModelTheory/ElementarySubstructures.lean`, line 207 | `thm:tarski-vaught` | Mathlib |  |
| `FirstOrder.Language.ElementarySubstructure.realize_sentence` | Mathlib | theorem | `Mathlib/ModelTheory/ElementarySubstructures.lean`, line 107 | `prop:elementary-substructures-basic` | Mathlib |  |
| `FirstOrder.Language.ElementarySubstructure.subtype` | Mathlib | def | `Mathlib/ModelTheory/ElementarySubstructures.lean`, line 76 | `def:elementary-substructure` | Mathlib |  |
| `FirstOrder.Language.ElementarySubstructure.theory_model_iff` | Mathlib | theorem | `Mathlib/ModelTheory/ElementarySubstructures.lean`, line 111 | `prop:elementary-substructures-basic` | Mathlib |  |
| `FirstOrder.Language.Embedding` | Mathlib | structure | `Mathlib/ModelTheory/Basic.lean`, line 199 | `def:structure-homomorphism` | Mathlib |  |
| `FirstOrder.Language.Embedding.age_subset_age` | Mathlib | theorem | `Mathlib/ModelTheory/Fraisse.lean`, line 134 | `prop:age-properties` | Mathlib |  |
| `FirstOrder.Language.Embedding.codRestrict` | Mathlib | def | `Mathlib/ModelTheory/Substructures.lean`, line 875 | `prop:substructures-and-homomorphisms` | Mathlib |  |
| `FirstOrder.Language.Embedding.comp` | Mathlib | def | `Mathlib/ModelTheory/Basic.lean`, line 457 | `prop:structure-homomorphisms-basic` | Mathlib |  |
| `FirstOrder.Language.Embedding.domRestrict` | Mathlib | def | `Mathlib/ModelTheory/Substructures.lean`, line 865 | `prop:substructures-and-homomorphisms` | Mathlib |  |
| `FirstOrder.Language.Embedding.equivRange` | Mathlib | def | `Mathlib/ModelTheory/Substructures.lean`, line 931 | `prop:substructures-and-homomorphisms` | Mathlib |  |
| `FirstOrder.Language.Embedding.isElementary_of_exists` | Mathlib | theorem | `Mathlib/ModelTheory/ElementaryMaps.lean`, line 245 | `thm:tarski-vaught` | Mathlib |  |
| `FirstOrder.Language.Embedding.liftWithConstants` | Mathlib | def | `Mathlib/ModelTheory/LanguageMap.lean`, line 517 | `prop:language-expansion-basic` | Mathlib |  |
| `FirstOrder.Language.Embedding.ofInjective` | Mathlib | def | `Mathlib/ModelTheory/Basic.lean`, line 425 | `prop:structure-homomorphisms-basic` | Mathlib |  |
| `FirstOrder.Language.Embedding.refl` | Mathlib | def | `Mathlib/ModelTheory/Basic.lean`, line 444 | `prop:structure-homomorphisms-basic` | Mathlib |  |
| `FirstOrder.Language.Embedding.substructureEquivMap` | Mathlib | def | `Mathlib/ModelTheory/Substructures.lean`, line 906 | `prop:substructures-and-homomorphisms` | Mathlib |  |
| `FirstOrder.Language.Embedding.toElementaryEmbedding` | Mathlib | def | `Mathlib/ModelTheory/ElementaryMaps.lean`, line 282 | `thm:tarski-vaught` | Mathlib |  |
| `FirstOrder.Language.Embedding.toPartialEquiv` | Mathlib | def | `Mathlib/ModelTheory/PartialEquiv.lean`, line 281 | `def:partial-equivalence-structures` | Mathlib |  |
| `FirstOrder.Language.Equiv` | Mathlib | structure | `Mathlib/ModelTheory/Basic.lean`, line 212 | `def:structure-homomorphism` | Mathlib |  |
| `FirstOrder.Language.Equiv.age_eq_age` | Mathlib | theorem | `Mathlib/ModelTheory/Fraisse.lean`, line 137 | `prop:age-properties` | Mathlib |  |
| `FirstOrder.Language.Equiv.cg_iff` | Mathlib | theorem | `Mathlib/ModelTheory/FinitelyGenerated.lean`, line 302 | `prop:finitely-generated-structures` | Mathlib |  |
| `FirstOrder.Language.Equiv.comp` | Mathlib | def | `Mathlib/ModelTheory/Basic.lean`, line 632 | `prop:structure-homomorphisms-basic` | Mathlib |  |
| `FirstOrder.Language.Equiv.comp_assoc` | Mathlib | theorem | `Mathlib/ModelTheory/Basic.lean`, line 661 | `prop:structure-homomorphisms-basic` | Mathlib |  |
| `FirstOrder.Language.Equiv.fg_iff` | Mathlib | theorem | `Mathlib/ModelTheory/FinitelyGenerated.lean`, line 288 | `prop:finitely-generated-structures` | Mathlib |  |
| `FirstOrder.Language.Equiv.refl` | Mathlib | def | `Mathlib/ModelTheory/Basic.lean`, line 620 | `prop:structure-homomorphisms-basic` | Mathlib |  |
| `FirstOrder.Language.Equiv.self_comp_symm` | Mathlib | theorem | `Mathlib/ModelTheory/Basic.lean`, line 681 | `prop:structure-homomorphisms-basic` | Mathlib |  |
| `FirstOrder.Language.Equiv.symm` | Mathlib | def | `Mathlib/ModelTheory/Basic.lean`, line 535 | `prop:structure-homomorphisms-basic` | Mathlib |  |
| `FirstOrder.Language.Equiv.symm_comp_self` | Mathlib | theorem | `Mathlib/ModelTheory/Basic.lean`, line 685 | `prop:structure-homomorphisms-basic` | Mathlib |  |
| `FirstOrder.Language.Equiv.toElementaryEmbedding` | Mathlib | def | `Mathlib/ModelTheory/ElementaryMaps.lean`, line 295 | `prop:elementary-embeddings-basic` | Mathlib |  |
| `FirstOrder.Language.FGEquiv` | Mathlib | abbrev | `Mathlib/ModelTheory/PartialEquiv.lean`, line 377 | `def:partial-equivalence-structures` | Mathlib |  |
| `FirstOrder.Language.Formula` | Mathlib | abbrev | `Mathlib/ModelTheory/Syntax.lean`, line 320 | `def:first-order-formula` | Mathlib |  |
| `FirstOrder.Language.Formula.Realize` | Mathlib | def | `Mathlib/ModelTheory/Semantics.lean`, line 526 | `def:satisfaction` | Mathlib |  |
| `FirstOrder.Language.Formula.equivSentence` | Mathlib | def | `Mathlib/ModelTheory/Syntax.lean`, line 813 | `prop:satisfaction-expansion` | Mathlib |  |
| `FirstOrder.Language.Formula.realize_equivSentence` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 683 | `prop:satisfaction-expansion` | Mathlib |  |
| `FirstOrder.Language.Formula.realize_equivSentence_symm` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 687 | `prop:satisfaction-expansion` | Mathlib |  |
| `FirstOrder.Language.Formula.realize_iAlls` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 822 | `prop:satisfaction-basic` | Mathlib |  |
| `FirstOrder.Language.Formula.realize_iExs` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 846 | `prop:satisfaction-basic` | Mathlib |  |
| `FirstOrder.Language.Functions.term` | Mathlib | def | `Mathlib/ModelTheory/Syntax.lean`, line 179 | `def:first-order-term` | Mathlib |  |
| `FirstOrder.Language.Hereditary` | Mathlib | def | `Mathlib/ModelTheory/Fraisse.lean`, line 98 | `def:amalgamation-class` | Mathlib |  |
| `FirstOrder.Language.Hereditary.is_equiv_invariant_of_fg` | Mathlib | theorem | `Mathlib/ModelTheory/Fraisse.lean`, line 144 | `def:amalgamation-class`, `thm:countable-age` | Mathlib |  |
| `FirstOrder.Language.Hom` | Mathlib | structure | `Mathlib/ModelTheory/Basic.lean`, line 178 | `def:structure-homomorphism` | Mathlib |  |
| `FirstOrder.Language.Hom.codRestrict` | Mathlib | def | `Mathlib/ModelTheory/Substructures.lean`, line 774 | `prop:substructures-and-homomorphisms` | Mathlib |  |
| `FirstOrder.Language.Hom.comp` | Mathlib | def | `Mathlib/ModelTheory/Basic.lean`, line 332 | `prop:structure-homomorphisms-basic` | Mathlib |  |
| `FirstOrder.Language.Hom.domRestrict` | Mathlib | def | `Mathlib/ModelTheory/Substructures.lean`, line 768 | `prop:substructures-and-homomorphisms` | Mathlib |  |
| `FirstOrder.Language.Hom.eqLocus` | Mathlib | def | `Mathlib/ModelTheory/Substructures.lean`, line 834 | `prop:substructures-and-homomorphisms` | Mathlib |  |
| `FirstOrder.Language.Hom.eqOn_closure` | Mathlib | theorem | `Mathlib/ModelTheory/Substructures.lean`, line 847 | `prop:substructures-and-homomorphisms` | Mathlib |  |
| `FirstOrder.Language.Hom.id` | Mathlib | def | `Mathlib/ModelTheory/Basic.lean`, line 318 | `prop:structure-homomorphisms-basic` | Mathlib |  |
| `FirstOrder.Language.HomClass.monotone` | Mathlib | lemma | `Mathlib/ModelTheory/Order.lean`, line 438 | `def:order-language` | Mathlib |  |
| `FirstOrder.Language.HomClass.realize_term` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 229 | `lem:homomorphisms-atomic-formulas`, `prop:term-values` | Mathlib |  |
| `FirstOrder.Language.HomClass.strictMono` | Mathlib | lemma | `Mathlib/ModelTheory/Order.lean`, line 445 | `def:order-language` | Mathlib |  |
| `FirstOrder.Language.HomClass.strongHomClassOfIsAlgebraic` | Mathlib | theorem | `Mathlib/ModelTheory/Basic.lean`, line 261 | `prop:structure-homomorphisms-basic` | Mathlib |  |
| `FirstOrder.Language.Inhabited.trivialStructure` | Mathlib | def | `Mathlib/ModelTheory/Basic.lean`, line 169 | `ex:first-order-structures` | Mathlib |  |
| `FirstOrder.Language.IsAlgebraic` | Mathlib | abbrev | `Mathlib/ModelTheory/Basic.lean`, line 73 | `def:first-order-language` | Mathlib |  |
| `FirstOrder.Language.IsExtensionPair` | Mathlib | def | `Mathlib/ModelTheory/PartialEquiv.lean`, line 381 | `def:extension-pair` | Mathlib |  |
| `FirstOrder.Language.IsFraisse` | Mathlib | class | `Mathlib/ModelTheory/Fraisse.lean`, line 116 | `def:amalgamation-class` | Mathlib |  |
| `FirstOrder.Language.IsFraisseLimit` | Mathlib | structure | `Mathlib/ModelTheory/Fraisse.lean`, line 278 | `def:ultrahomogeneous-structure` | Mathlib |  |
| `FirstOrder.Language.IsFraisseLimit.isExtensionPair` | Mathlib | theorem | `Mathlib/ModelTheory/Fraisse.lean`, line 371 | `thm:fraisse-uniqueness` | Mathlib |  |
| `FirstOrder.Language.IsFraisseLimit.isFraisse` | Mathlib | theorem | `Mathlib/ModelTheory/Fraisse.lean`, line 361 | `thm:fraisse-necessity`, `thm:fraisse-theorem` | Mathlib |  |
| `FirstOrder.Language.IsFraisseLimit.nonempty_equiv` | Mathlib | theorem | `Mathlib/ModelTheory/Fraisse.lean`, line 387 | `thm:fraisse-theorem`, `thm:fraisse-uniqueness` | Mathlib |  |
| `FirstOrder.Language.IsOrdered` | Mathlib | class | `Mathlib/ModelTheory/Order.lean`, line 106 | `def:order-language` | Mathlib |  |
| `FirstOrder.Language.IsRelational` | Mathlib | abbrev | `Mathlib/ModelTheory/Basic.lean`, line 70 | `def:first-order-language` | Mathlib |  |
| `FirstOrder.Language.IsUltrahomogeneous` | Mathlib | def | `Mathlib/ModelTheory/Fraisse.lean`, line 270 | `def:ultrahomogeneous-structure` | Mathlib |  |
| `FirstOrder.Language.IsUltrahomogeneous.age_isFraisse` | Mathlib | theorem | `Mathlib/ModelTheory/Fraisse.lean`, line 353 | `thm:fraisse-necessity` | Mathlib |  |
| `FirstOrder.Language.IsUltrahomogeneous.amalgamation_age` | Mathlib | theorem | `Mathlib/ModelTheory/Fraisse.lean`, line 329 | `thm:fraisse-necessity` | Mathlib |  |
| `FirstOrder.Language.IsUltrahomogeneous.extend_embedding` | Mathlib | theorem | `Mathlib/ModelTheory/Fraisse.lean`, line 286 | `prop:ultrahomogeneous-extension` | Mathlib |  |
| `FirstOrder.Language.JointEmbedding` | Mathlib | def | `Mathlib/ModelTheory/Fraisse.lean`, line 103 | `def:amalgamation-class` | Mathlib |  |
| `FirstOrder.Language.LHom` | Mathlib | structure | `Mathlib/ModelTheory/LanguageMap.lean`, line 49 | `def:language-expansion` | Mathlib |  |
| `FirstOrder.Language.LHom.Injective` | Mathlib | structure | `Mathlib/ModelTheory/LanguageMap.lean`, line 179 | `def:language-expansion` | Mathlib |  |
| `FirstOrder.Language.LHom.Injective.isExpansionOn_default` | Mathlib | theorem | `Mathlib/ModelTheory/LanguageMap.lean`, line 262 | `prop:language-expansion-basic` | Mathlib |  |
| `FirstOrder.Language.LHom.IsExpansionOn` | Mathlib | class | `Mathlib/ModelTheory/LanguageMap.lean`, line 199 | `def:language-expansion` | Mathlib |  |
| `FirstOrder.Language.LHom.defaultExpansion` | Mathlib | def | `Mathlib/ModelTheory/LanguageMap.lean`, line 186 | `prop:language-expansion-basic` | Mathlib |  |
| `FirstOrder.Language.LHom.onFormula` | Mathlib | def | `Mathlib/ModelTheory/Syntax.lean`, line 673 | `prop:satisfaction-expansion` | Mathlib |  |
| `FirstOrder.Language.LHom.onTerm` | Mathlib | def | `Mathlib/ModelTheory/Syntax.lean`, line 274 | `prop:satisfaction-expansion` | Mathlib |  |
| `FirstOrder.Language.LHom.onTheory` | Mathlib | def | `Mathlib/ModelTheory/Syntax.lean`, line 681 | `prop:satisfaction-expansion` | Mathlib |  |
| `FirstOrder.Language.LHom.onTheory_model` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 746 | `prop:satisfaction-expansion` | Mathlib |  |
| `FirstOrder.Language.LHom.realize_onFormula` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 610 | `prop:satisfaction-expansion` | Mathlib |  |
| `FirstOrder.Language.LHom.realize_onTerm` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 220 | `prop:satisfaction-expansion` | Mathlib |  |
| `FirstOrder.Language.LHom.reduct` | Mathlib | def | `Mathlib/ModelTheory/LanguageMap.lean`, line 69 | `def:language-expansion` | Mathlib |  |
| `FirstOrder.Language.LHom.substructureReduct` | Mathlib | def | `Mathlib/ModelTheory/Substructures.lean`, line 693 | `prop:language-expansion-basic` | Mathlib |  |
| `FirstOrder.Language.LHom.sumInl` | Mathlib | def | `Mathlib/ModelTheory/LanguageMap.lean`, line 83 | `def:language-expansion` | Mathlib |  |
| `FirstOrder.Language.LHom.sumInr` | Mathlib | def | `Mathlib/ModelTheory/LanguageMap.lean`, line 88 | `def:language-expansion` | Mathlib |  |
| `FirstOrder.Language.MeetsDefinable` | Mathlib | def | `Mathlib/ModelTheory/ElementarySubstructures.lean`, line 148 | `thm:tarski-vaught` | Mathlib |  |
| `FirstOrder.Language.MeetsDefinable.closure_eq_self` | Mathlib | theorem | `Mathlib/ModelTheory/ElementarySubstructures.lean`, line 158 | `thm:tarski-vaught` | Mathlib |  |
| `FirstOrder.Language.MeetsDefinable.isElementary_closure` | Mathlib | theorem | `Mathlib/ModelTheory/ElementarySubstructures.lean`, line 170 | `thm:tarski-vaught` | Mathlib |  |
| `FirstOrder.Language.MeetsDefinable.toElementarySubstructure` | Mathlib | def | `Mathlib/ModelTheory/ElementarySubstructures.lean`, line 195 | `thm:tarski-vaught` | Mathlib |  |
| `FirstOrder.Language.OrderedStructure` | Mathlib | class | `Mathlib/ModelTheory/Order.lean`, line 212 | `def:order-language` | Mathlib |  |
| `FirstOrder.Language.PartialEquiv` | Mathlib | structure | `Mathlib/ModelTheory/PartialEquiv.lean`, line 55 | `def:partial-equivalence-structures` | Mathlib |  |
| `FirstOrder.Language.PartialEquiv.codRestrict` | Mathlib | def | `Mathlib/ModelTheory/PartialEquiv.lean`, line 223 | `prop:partial-equivalence-basic` | Mathlib |  |
| `FirstOrder.Language.PartialEquiv.codRestrict_le` | Mathlib | theorem | `Mathlib/ModelTheory/PartialEquiv.lean`, line 227 | `prop:partial-equivalence-basic` | Mathlib |  |
| `FirstOrder.Language.PartialEquiv.cod_le_cod` | Mathlib | theorem | `Mathlib/ModelTheory/PartialEquiv.lean`, line 103 | `def:partial-equivalence-structures` | Mathlib |  |
| `FirstOrder.Language.PartialEquiv.domRestrict` | Mathlib | def | `Mathlib/ModelTheory/PartialEquiv.lean`, line 206 | `prop:partial-equivalence-basic` | Mathlib |  |
| `FirstOrder.Language.PartialEquiv.domRestrict_le` | Mathlib | theorem | `Mathlib/ModelTheory/PartialEquiv.lean`, line 215 | `prop:partial-equivalence-basic` | Mathlib |  |
| `FirstOrder.Language.PartialEquiv.dom_fg_iff_cod_fg` | Mathlib | theorem | `Mathlib/ModelTheory/PartialEquiv.lean`, line 272 | `prop:partial-equivalence-basic` | Mathlib |  |
| `FirstOrder.Language.PartialEquiv.ext` | Mathlib | theorem | `Mathlib/ModelTheory/PartialEquiv.lean`, line 182 | `prop:partial-equivalence-basic` | Mathlib |  |
| `FirstOrder.Language.PartialEquiv.le_def` | Mathlib | theorem | `Mathlib/ModelTheory/PartialEquiv.lean`, line 96 | `def:partial-equivalence-structures` | Mathlib |  |
| `FirstOrder.Language.PartialEquiv.le_trans` | Mathlib | theorem | `Mathlib/ModelTheory/PartialEquiv.lean`, line 144 | `prop:partial-equivalence-basic` | Mathlib |  |
| `FirstOrder.Language.PartialEquiv.symm` | Mathlib | def | `Mathlib/ModelTheory/PartialEquiv.lean`, line 75 | `def:partial-equivalence-structures` | Mathlib |  |
| `FirstOrder.Language.PartialEquiv.symm_le_symm` | Mathlib | lemma | `Mathlib/ModelTheory/PartialEquiv.lean`, line 166 | `prop:partial-equivalence-basic` | Mathlib |  |
| `FirstOrder.Language.PartialEquiv.symm_symm` | Mathlib | theorem | `Mathlib/ModelTheory/PartialEquiv.lean`, line 81 | `prop:partial-equivalence-basic` | Mathlib |  |
| `FirstOrder.Language.PartialEquiv.toEmbedding` | Mathlib | def | `Mathlib/ModelTheory/PartialEquiv.lean`, line 236 | `def:partial-equivalence-structures` | Mathlib |  |
| `FirstOrder.Language.PartialEquiv.toEmbeddingOfEqTop` | Mathlib | def | `Mathlib/ModelTheory/PartialEquiv.lean`, line 246 | `def:partial-equivalence-structures` | Mathlib |  |
| `FirstOrder.Language.PartialEquiv.toEquivOfEqTop` | Mathlib | def | `Mathlib/ModelTheory/PartialEquiv.lean`, line 259 | `def:partial-equivalence-structures` | Mathlib |  |
| `FirstOrder.Language.Prestructure` | Mathlib | class | `Mathlib/ModelTheory/Quotients.lean`, line 39 | `def:structure-congruence` | Mathlib |  |
| `FirstOrder.Language.Relations.antisymmetric` | Mathlib | def | `Mathlib/ModelTheory/Syntax.lean`, line 842 | `ex:axioms-for-relations` | Mathlib |  |
| `FirstOrder.Language.Relations.irreflexive` | Mathlib | def | `Mathlib/ModelTheory/Syntax.lean`, line 834 | `ex:axioms-for-relations` | Mathlib |  |
| `FirstOrder.Language.Relations.isUniversal_antisymmetric` | Mathlib | lemma | `Mathlib/ModelTheory/Complexity.lean`, line 456 | `prop:order-theories-universal` | Mathlib |  |
| `FirstOrder.Language.Relations.isUniversal_reflexive` | Mathlib | lemma | `Mathlib/ModelTheory/Complexity.lean`, line 447 | `prop:order-theories-universal` | Mathlib |  |
| `FirstOrder.Language.Relations.isUniversal_total` | Mathlib | lemma | `Mathlib/ModelTheory/Complexity.lean`, line 462 | `prop:order-theories-universal` | Mathlib |  |
| `FirstOrder.Language.Relations.isUniversal_transitive` | Mathlib | lemma | `Mathlib/ModelTheory/Complexity.lean`, line 459 | `prop:order-theories-universal` | Mathlib |  |
| `FirstOrder.Language.Relations.realize_antisymmetric` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 1049 | `ex:axioms-for-relations` | Mathlib |  |
| `FirstOrder.Language.Relations.realize_irreflexive` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 1039 | `ex:axioms-for-relations` | Mathlib |  |
| `FirstOrder.Language.Relations.realize_reflexive` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 1034 | `ex:axioms-for-relations` | Mathlib |  |
| `FirstOrder.Language.Relations.realize_symmetric` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 1044 | `ex:axioms-for-relations` | Mathlib |  |
| `FirstOrder.Language.Relations.realize_total` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 1060 | `ex:axioms-for-relations` | Mathlib |  |
| `FirstOrder.Language.Relations.realize_transitive` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 1055 | `ex:axioms-for-relations` | Mathlib |  |
| `FirstOrder.Language.Relations.reflexive` | Mathlib | def | `Mathlib/ModelTheory/Syntax.lean`, line 830 | `ex:axioms-for-relations` | Mathlib |  |
| `FirstOrder.Language.Relations.symmetric` | Mathlib | def | `Mathlib/ModelTheory/Syntax.lean`, line 838 | `ex:axioms-for-relations` | Mathlib |  |
| `FirstOrder.Language.Relations.total` | Mathlib | def | `Mathlib/ModelTheory/Syntax.lean`, line 850 | `ex:axioms-for-relations` | Mathlib |  |
| `FirstOrder.Language.Relations.transitive` | Mathlib | def | `Mathlib/ModelTheory/Syntax.lean`, line 846 | `ex:axioms-for-relations` | Mathlib |  |
| `FirstOrder.Language.Sentence` | Mathlib | abbrev | `Mathlib/ModelTheory/Syntax.lean`, line 324 | `def:first-order-formula` | Mathlib |  |
| `FirstOrder.Language.Sentence.Realize` | Mathlib | def | `Mathlib/ModelTheory/Semantics.lean`, line 627 | `def:satisfaction` | Mathlib |  |
| `FirstOrder.Language.Sentence.cardGe` | Mathlib | def | `Mathlib/ModelTheory/Syntax.lean`, line 860 | `ex:cardinality-sentences` | Mathlib |  |
| `FirstOrder.Language.Sentence.realize_cardGe` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 1070 | `ex:cardinality-sentences` | Mathlib |  |
| `FirstOrder.Language.StrongHomClass.elementarilyEquivalent` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 1022 | `prop:models-of-theories` | Mathlib |  |
| `FirstOrder.Language.StrongHomClass.realize_boundedFormula` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 984 | `prop:satisfaction-isomorphism` | Mathlib |  |
| `FirstOrder.Language.StrongHomClass.realize_formula` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 1008 | `prop:satisfaction-isomorphism` | Mathlib |  |
| `FirstOrder.Language.StrongHomClass.toEquiv` | Mathlib | def | `Mathlib/ModelTheory/Basic.lean`, line 725 | `prop:structure-homomorphisms-basic` | Mathlib |  |
| `FirstOrder.Language.StrongHomClass.toOrderIsoClass` | Mathlib | lemma | `Mathlib/ModelTheory/Order.lean`, line 455 | `def:order-language` | Mathlib |  |
| `FirstOrder.Language.Structure` | Mathlib | class | `Mathlib/ModelTheory/Basic.lean`, line 155 | `def:first-order-structure` | Mathlib |  |
| `FirstOrder.Language.Structure.CG` | Mathlib | class | `Mathlib/ModelTheory/FinitelyGenerated.lean`, line 201 | `def:finitely-generated-structure` | Mathlib |  |
| `FirstOrder.Language.Structure.FG` | Mathlib | class | `Mathlib/ModelTheory/FinitelyGenerated.lean`, line 197 | `def:finitely-generated-structure` | Mathlib |  |
| `FirstOrder.Language.Structure.FG.countable_embedding` | Mathlib | theorem | `Mathlib/ModelTheory/FinitelyGenerated.lean`, line 240 | `prop:finitely-generated-structures` | Mathlib |  |
| `FirstOrder.Language.Structure.FG.countable_hom` | Mathlib | theorem | `Mathlib/ModelTheory/FinitelyGenerated.lean`, line 223 | `prop:finitely-generated-structures` | Mathlib |  |
| `FirstOrder.Language.Structure.cg_of_countable` | Mathlib | theorem | `Mathlib/ModelTheory/FinitelyGenerated.lean`, line 277 | `thm:fraisse-uniqueness` | Mathlib |  |
| `FirstOrder.Language.Substructure` | Mathlib | structure | `Mathlib/ModelTheory/Substructures.lean`, line 97 | `def:substructure` | Mathlib |  |
| `FirstOrder.Language.Substructure.CG` | Mathlib | def | `Mathlib/ModelTheory/FinitelyGenerated.lean`, line 116 | `def:finitely-generated-structure` | Mathlib |  |
| `FirstOrder.Language.Substructure.CG.map` | Mathlib | theorem | `Mathlib/ModelTheory/FinitelyGenerated.lean`, line 161 | `prop:finitely-generated-structures` | Mathlib |  |
| `FirstOrder.Language.Substructure.CG.of_map_embedding` | Mathlib | theorem | `Mathlib/ModelTheory/FinitelyGenerated.lean`, line 166 | `prop:finitely-generated-structures` | Mathlib |  |
| `FirstOrder.Language.Substructure.CG.sup` | Mathlib | theorem | `Mathlib/ModelTheory/FinitelyGenerated.lean`, line 156 | `prop:finitely-generated-structures` | Mathlib |  |
| `FirstOrder.Language.Substructure.FG` | Mathlib | def | `Mathlib/ModelTheory/FinitelyGenerated.lean`, line 48 | `def:finitely-generated-structure` | Mathlib |  |
| `FirstOrder.Language.Substructure.FG.cg` | Mathlib | theorem | `Mathlib/ModelTheory/FinitelyGenerated.lean`, line 122 | `prop:finitely-generated-structures` | Mathlib |  |
| `FirstOrder.Language.Substructure.FG.map` | Mathlib | theorem | `Mathlib/ModelTheory/FinitelyGenerated.lean`, line 83 | `prop:finitely-generated-structures` | Mathlib |  |
| `FirstOrder.Language.Substructure.FG.of_finite` | Mathlib | theorem | `Mathlib/ModelTheory/FinitelyGenerated.lean`, line 102 | `prop:finitely-generated-structures` | Mathlib |  |
| `FirstOrder.Language.Substructure.FG.of_map_embedding` | Mathlib | theorem | `Mathlib/ModelTheory/FinitelyGenerated.lean`, line 88 | `prop:direct-limit-basic`, `prop:finitely-generated-structures` | Mathlib |  |
| `FirstOrder.Language.Substructure.FG.sup` | Mathlib | theorem | `Mathlib/ModelTheory/FinitelyGenerated.lean`, line 78 | `prop:finitely-generated-structures` | Mathlib |  |
| `FirstOrder.Language.Substructure.IsElementary` | Mathlib | def | `Mathlib/ModelTheory/ElementarySubstructures.lean`, line 41 | `def:elementary-substructure` | Mathlib |  |
| `FirstOrder.Language.Substructure.cg_def` | Mathlib | theorem | `Mathlib/ModelTheory/FinitelyGenerated.lean`, line 119 | `def:finitely-generated-structure` | Mathlib |  |
| `FirstOrder.Language.Substructure.cg_iff_countable` | Mathlib | theorem | `Mathlib/ModelTheory/FinitelyGenerated.lean`, line 179 | `prop:finitely-generated-structures` | Mathlib |  |
| `FirstOrder.Language.Substructure.cg_iff_structure_cg` | Mathlib | theorem | `Mathlib/ModelTheory/FinitelyGenerated.lean`, line 307 | `def:finitely-generated-structure` | Mathlib |  |
| `FirstOrder.Language.Substructure.cg_of_countable` | Mathlib | theorem | `Mathlib/ModelTheory/FinitelyGenerated.lean`, line 185 | `prop:finitely-generated-structures` | Mathlib |  |
| `FirstOrder.Language.Substructure.closure` | Mathlib | def | `Mathlib/ModelTheory/Substructures.lean`, line 232 | `prop:substructure-lattice` | Mathlib |  |
| `FirstOrder.Language.Substructure.closure_eq` | Mathlib | theorem | `Mathlib/ModelTheory/Substructures.lean`, line 361 | `prop:substructure-lattice` | Mathlib |  |
| `FirstOrder.Language.Substructure.closure_eq_of_isRelational` | Mathlib | lemma | `Mathlib/ModelTheory/Substructures.lean`, line 315 | `prop:substructure-lattice` | Mathlib |  |
| `FirstOrder.Language.Substructure.closure_iUnion` | Mathlib | theorem | `Mathlib/ModelTheory/Substructures.lean`, line 375 | `prop:substructure-lattice` | Mathlib |  |
| `FirstOrder.Language.Substructure.closure_le` | Mathlib | theorem | `Mathlib/ModelTheory/Substructures.lean`, line 257 | `prop:substructure-lattice` | Mathlib |  |
| `FirstOrder.Language.Substructure.closure_mono` | Mathlib | theorem | `Mathlib/ModelTheory/Substructures.lean`, line 263 | `prop:substructure-lattice` | Mathlib |  |
| `FirstOrder.Language.Substructure.closure_withConstants_eq` | Mathlib | theorem | `Mathlib/ModelTheory/Substructures.lean`, line 753 | `prop:language-expansion-basic` | Mathlib |  |
| `FirstOrder.Language.Substructure.coe_closure_eq_range_term_realize` | Mathlib | theorem | `Mathlib/ModelTheory/Substructures.lean`, line 269 | `prop:term-values` | Mathlib |  |
| `FirstOrder.Language.Substructure.coe_sInf` | Mathlib | theorem | `Mathlib/ModelTheory/Substructures.lean`, line 198 | `prop:substructure-lattice` | Mathlib |  |
| `FirstOrder.Language.Substructure.comap` | Mathlib | def | `Mathlib/ModelTheory/Substructures.lean`, line 431 | `prop:substructure-lattice` | Mathlib |  |
| `FirstOrder.Language.Substructure.comap_map_eq_of_injective` | Mathlib | theorem | `Mathlib/ModelTheory/Substructures.lean`, line 555 | `prop:substructures-and-homomorphisms` | Mathlib |  |
| `FirstOrder.Language.Substructure.countable_fg_substructures_of_countable` | Mathlib | theorem | `Mathlib/ModelTheory/FinitelyGenerated.lean`, line 316 | `prop:finitely-generated-structures` | Mathlib |  |
| `FirstOrder.Language.Substructure.elementarySkolem₁Reduct` | Mathlib | def | `Mathlib/ModelTheory/Skolem.lean`, line 94 | `prop:skolem-expansion` | Mathlib |  |
| `FirstOrder.Language.Substructure.fg_def` | Mathlib | theorem | `Mathlib/ModelTheory/FinitelyGenerated.lean`, line 51 | `def:finitely-generated-structure` | Mathlib |  |
| `FirstOrder.Language.Substructure.fg_iff_finite` | Mathlib | theorem | `Mathlib/ModelTheory/FinitelyGenerated.lean`, line 111 | `prop:finitely-generated-structures` | Mathlib |  |
| `FirstOrder.Language.Substructure.fg_iff_structure_fg` | Mathlib | theorem | `Mathlib/ModelTheory/FinitelyGenerated.lean`, line 293 | `def:finitely-generated-structure` | Mathlib |  |
| `FirstOrder.Language.Substructure.iSup_eq_closure` | Mathlib | theorem | `Mathlib/ModelTheory/Substructures.lean`, line 386 | `prop:substructure-lattice` | Mathlib |  |
| `FirstOrder.Language.Substructure.inducedStructure` | Mathlib | instance | `Mathlib/ModelTheory/Substructures.lean`, line 630 | `def:substructure` | Mathlib |  |
| `FirstOrder.Language.Substructure.instCompleteLattice` | Mathlib | instance | `Mathlib/ModelTheory/Substructures.lean`, line 214 | `prop:substructure-lattice` | Mathlib |  |
| `FirstOrder.Language.Substructure.isElementary_of_exists` | Mathlib | theorem | `Mathlib/ModelTheory/ElementarySubstructures.lean`, line 128 | `thm:tarski-vaught` | Mathlib |  |
| `FirstOrder.Language.Substructure.lift_card_closure_le` | Mathlib | theorem | `Mathlib/ModelTheory/Substructures.lean`, line 294 | `thm:generated-substructure-cardinality` | Mathlib |  |
| `FirstOrder.Language.Substructure.map` | Mathlib | def | `Mathlib/ModelTheory/Substructures.lean`, line 451 | `prop:substructure-lattice` | Mathlib |  |
| `FirstOrder.Language.Substructure.map_closure` | Mathlib | theorem | `Mathlib/ModelTheory/Substructures.lean`, line 535 | `prop:substructure-lattice` | Mathlib |  |
| `FirstOrder.Language.Substructure.map_comap_eq_of_surjective` | Mathlib | theorem | `Mathlib/ModelTheory/Substructures.lean`, line 597 | `prop:substructures-and-homomorphisms` | Mathlib |  |
| `FirstOrder.Language.Substructure.mem_closed_iff` | Mathlib | lemma | `Mathlib/ModelTheory/Substructures.lean`, line 301 | `prop:substructure-lattice` | Mathlib |  |
| `FirstOrder.Language.Substructure.mem_closure` | Mathlib | theorem | `Mathlib/ModelTheory/Substructures.lean`, line 238 | `prop:substructure-lattice` | Mathlib |  |
| `FirstOrder.Language.Substructure.mem_closure_iff_exists_term` | Mathlib | theorem | `Mathlib/ModelTheory/Substructures.lean`, line 285 | `prop:term-values` | Mathlib |  |
| `FirstOrder.Language.Substructure.mem_iSup_of_directed` | Mathlib | theorem | `Mathlib/ModelTheory/Substructures.lean`, line 390 | `prop:substructure-lattice` | Mathlib |  |
| `FirstOrder.Language.Substructure.models_of_isUniversal` | Mathlib | instance | `Mathlib/ModelTheory/Complexity.lean`, line 425 | `prop:order-theories-universal`, `prop:universal-theories` | Mathlib |  |
| `FirstOrder.Language.Substructure.skolem₁_reduct_isElementary` | Mathlib | theorem | `Mathlib/ModelTheory/Skolem.lean`, line 82 | `prop:skolem-expansion` | Mathlib |  |
| `FirstOrder.Language.Substructure.subset_closure` | Mathlib | theorem | `Mathlib/ModelTheory/Substructures.lean`, line 243 | `prop:substructure-lattice` | Mathlib |  |
| `FirstOrder.Language.Substructure.subset_closure_withConstants` | Mathlib | theorem | `Mathlib/ModelTheory/Substructures.lean`, line 747 | `prop:language-expansion-basic` | Mathlib |  |
| `FirstOrder.Language.Substructure.subtype` | Mathlib | def | `Mathlib/ModelTheory/Substructures.lean`, line 635 | `def:substructure` | Mathlib |  |
| `FirstOrder.Language.Substructure.withConstants` | Mathlib | def | `Mathlib/ModelTheory/Substructures.lean`, line 722 | `prop:language-expansion-basic` | Mathlib |  |
| `FirstOrder.Language.Symbols` | Mathlib | abbrev | `Mathlib/ModelTheory/Basic.lean`, line 91 | `def:first-order-language` | Mathlib |  |
| `FirstOrder.Language.Term` | Mathlib | inductive | `Mathlib/ModelTheory/Syntax.lean`, line 79 | `def:first-order-term` | Mathlib |  |
| `FirstOrder.Language.Term.card_le` | Mathlib | theorem | `Mathlib/ModelTheory/Encoding.lean`, line 109 | `thm:number-of-formulas` | Mathlib |  |
| `FirstOrder.Language.Term.card_sigma` | Mathlib | theorem | `Mathlib/ModelTheory/Encoding.lean`, line 112 | `thm:number-of-formulas` | Mathlib |  |
| `FirstOrder.Language.Term.definableFun_realize` | Mathlib | theorem | `Mathlib/ModelTheory/Definability.lean`, line 474 | `prop:definable-functions` | Mathlib |  |
| `FirstOrder.Language.Term.listEncode` | Mathlib | def | `Mathlib/ModelTheory/Encoding.lean`, line 56 | `lem:unique-readability` | Mathlib |  |
| `FirstOrder.Language.Term.listEncode_injective` | Mathlib | theorem | `Mathlib/ModelTheory/Encoding.lean`, line 105 | `lem:unique-readability` | Mathlib |  |
| `FirstOrder.Language.Term.realize` | Mathlib | def | `Mathlib/ModelTheory/Semantics.lean`, line 69 | `def:satisfaction` | Mathlib |  |
| `FirstOrder.Language.Term.realize_mem` | Mathlib | theorem | `Mathlib/ModelTheory/Substructures.lean`, line 137 | `prop:term-values` | Mathlib |  |
| `FirstOrder.Language.Term.realize_restrictVar'` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 148 | `prop:term-values` | Mathlib |  |
| `FirstOrder.Language.Term.realize_subst` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 122 | `prop:term-values` | Mathlib |  |
| `FirstOrder.Language.Term.subst` | Mathlib | def | `Mathlib/ModelTheory/Syntax.lean`, line 247 | `def:first-order-formula` | Mathlib |  |
| `FirstOrder.Language.Term.varFinset` | Mathlib | def | `Mathlib/ModelTheory/Syntax.lean`, line 104 | `def:first-order-term` | Mathlib |  |
| `FirstOrder.Language.Theory` | Mathlib | abbrev | `Mathlib/ModelTheory/Syntax.lean`, line 328 | `def:first-order-theory` | Mathlib |  |
| `FirstOrder.Language.Theory.ACF` | Mathlib | def | `Mathlib/ModelTheory/Algebra/Field/IsAlgClosed.lean`, line 84 | `def:theory-acf` | Mathlib |  |
| `FirstOrder.Language.Theory.CompleteType` | Mathlib | structure | `Mathlib/ModelTheory/Types.lean`, line 59 | `def:complete-type`, `def:type-space` | Mathlib |  |
| `FirstOrder.Language.Theory.CompleteType.formula_mem_typeOf` | Mathlib | theorem | `Mathlib/ModelTheory/Types.lean`, line 203 | `prop:type-of-tuple` | Mathlib |  |
| `FirstOrder.Language.Theory.CompleteType.iInter_setOfPred_subset` | Mathlib | theorem | `Mathlib/ModelTheory/Types.lean`, line 168 | `prop:type-sets` | Mathlib |  |
| `FirstOrder.Language.Theory.CompleteType.mem_of_models` | Mathlib | theorem | `Mathlib/ModelTheory/Types.lean`, line 99 | `prop:complete-type-membership` | Mathlib |  |
| `FirstOrder.Language.Theory.CompleteType.mem_or_not_mem` | Mathlib | theorem | `Mathlib/ModelTheory/Types.lean`, line 91 | `prop:complete-type-membership` | Mathlib |  |
| `FirstOrder.Language.Theory.CompleteType.mem_typeOf` | Mathlib | theorem | `Mathlib/ModelTheory/Types.lean`, line 198 | `prop:type-of-tuple` | Mathlib |  |
| `FirstOrder.Language.Theory.CompleteType.nonempty_iff` | Mathlib | theorem | `Mathlib/ModelTheory/Types.lean`, line 159 | `prop:type-sets` | Mathlib |  |
| `FirstOrder.Language.Theory.CompleteType.not_mem_iff` | Mathlib | theorem | `Mathlib/ModelTheory/Types.lean`, line 105 | `prop:complete-type-membership` | Mathlib |  |
| `FirstOrder.Language.Theory.CompleteType.setOfPred_mem_eq_univ_iff` | Mathlib | theorem | `Mathlib/ModelTheory/Types.lean`, line 138 | `prop:type-sets` | Mathlib |  |
| `FirstOrder.Language.Theory.CompleteType.setOfPred_subset_eq_empty_iff` | Mathlib | theorem | `Mathlib/ModelTheory/Types.lean`, line 122 | `prop:type-sets`, `thm:types-realised` | Mathlib |  |
| `FirstOrder.Language.Theory.CompleteType.setOfPred_subset_eq_univ_iff` | Mathlib | theorem | `Mathlib/ModelTheory/Types.lean`, line 146 | `prop:type-sets` | Mathlib |  |
| `FirstOrder.Language.Theory.CompleteType.toList_foldr_inf_mem` | Mathlib | theorem | `Mathlib/ModelTheory/Types.lean`, line 176 | `prop:complete-type-membership` | Mathlib |  |
| `FirstOrder.Language.Theory.CompleteType.typesWith_eq_univ_of_mem_onTheory_lhomWithConstants` | Mathlib | lemma | `Mathlib/ModelTheory/Types.lean`, line 218 | `prop:type-sets` | Mathlib |  |
| `FirstOrder.Language.Theory.CompleteType.typesWith_inf` | Mathlib | lemma | `Mathlib/ModelTheory/Types.lean`, line 211 | `prop:type-sets` | Mathlib |  |
| `FirstOrder.Language.Theory.CompleteType.typesWith_not` | Mathlib | lemma | `Mathlib/ModelTheory/Types.lean`, line 225 | `prop:type-sets` | Mathlib |  |
| `FirstOrder.Language.Theory.CompleteType.typesWith_top` | Mathlib | lemma | `Mathlib/ModelTheory/Types.lean`, line 222 | `prop:type-sets` | Mathlib |  |
| `FirstOrder.Language.Theory.Iff` | Mathlib | def | `Mathlib/ModelTheory/Equivalence.lean`, line 110 | `def:semantic-consequence` | Mathlib |  |
| `FirstOrder.Language.Theory.Iff.all` | Mathlib | theorem | `Mathlib/ModelTheory/Equivalence.lean`, line 176 | `prop:equivalence-modulo-theory` | Mathlib |  |
| `FirstOrder.Language.Theory.Iff.ex` | Mathlib | theorem | `Mathlib/ModelTheory/Equivalence.lean`, line 182 | `prop:equivalence-modulo-theory` | Mathlib |  |
| `FirstOrder.Language.Theory.Iff.imp` | Mathlib | theorem | `Mathlib/ModelTheory/Equivalence.lean`, line 194 | `prop:equivalence-modulo-theory` | Mathlib |  |
| `FirstOrder.Language.Theory.Iff.not` | Mathlib | theorem | `Mathlib/ModelTheory/Equivalence.lean`, line 188 | `prop:equivalence-modulo-theory` | Mathlib |  |
| `FirstOrder.Language.Theory.Iff.realize_iff` | Mathlib | theorem | `Mathlib/ModelTheory/Equivalence.lean`, line 166 | `prop:equivalence-modulo-theory` | Mathlib |  |
| `FirstOrder.Language.Theory.Imp` | Mathlib | def | `Mathlib/ModelTheory/Equivalence.lean`, line 40 | `def:semantic-consequence` | Mathlib |  |
| `FirstOrder.Language.Theory.IsComplete` | Mathlib | def | `Mathlib/ModelTheory/Satisfiability.lean`, line 386 | `def:complete-theory` | Mathlib |  |
| `FirstOrder.Language.Theory.IsComplete.eq_complete_theory` | Mathlib | theorem | `Mathlib/ModelTheory/Satisfiability.lean`, line 412 | `prop:complete-theories`, `prop:maximal-theories` | Mathlib |  |
| `FirstOrder.Language.Theory.IsComplete.isComplete_iff_models_elementarily_equivalent` | Mathlib | theorem | `Mathlib/ModelTheory/Satisfiability.lean`, line 425 | `prop:complete-theories` | Mathlib |  |
| `FirstOrder.Language.Theory.IsComplete.models_elementarily_equivalent` | Mathlib | theorem | `Mathlib/ModelTheory/Satisfiability.lean`, line 445 | `prop:complete-theories`, `thm:dlo-complete` | Mathlib |  |
| `FirstOrder.Language.Theory.IsComplete.models_not_iff` | Mathlib | theorem | `Mathlib/ModelTheory/Satisfiability.lean`, line 391 | `prop:complete-theories`, `prop:maximal-theories` | Mathlib |  |
| `FirstOrder.Language.Theory.IsComplete.realize_sentence_iff` | Mathlib | theorem | `Mathlib/ModelTheory/Satisfiability.lean`, line 403 | `prop:complete-theories`, `prop:complete-type-membership`, `prop:infinite-sets-complete`, `thm:acf-complete`, `thm:lefschetz-principle` | Mathlib |  |
| `FirstOrder.Language.Theory.IsFinitelySatisfiable` | Mathlib | def | `Mathlib/ModelTheory/Satisfiability.lean`, line 70 | `def:satisfiable-theory` | Mathlib |  |
| `FirstOrder.Language.Theory.IsMaximal` | Mathlib | def | `Mathlib/ModelTheory/Satisfiability.lean`, line 456 | `def:maximal-theory` | Mathlib |  |
| `FirstOrder.Language.Theory.IsMaximal.isComplete` | Mathlib | theorem | `Mathlib/ModelTheory/Satisfiability.lean`, line 459 | `prop:maximal-theories`, `thm:complete-extension` | Mathlib |  |
| `FirstOrder.Language.Theory.IsMaximal.mem_iff_models` | Mathlib | theorem | `Mathlib/ModelTheory/Satisfiability.lean`, line 470 | `prop:complete-type-membership`, `prop:maximal-theories` | Mathlib |  |
| `FirstOrder.Language.Theory.IsSatisfiable` | Mathlib | def | `Mathlib/ModelTheory/Satisfiability.lean`, line 66 | `def:satisfiable-theory` | Mathlib |  |
| `FirstOrder.Language.Theory.IsSatisfiable.mono` | Mathlib | theorem | `Mathlib/ModelTheory/Satisfiability.lean`, line 79 | `prop:satisfiable-theories` | Mathlib |  |
| `FirstOrder.Language.Theory.IsUniversal` | Mathlib | class | `Mathlib/ModelTheory/Complexity.lean`, line 415 | `def:first-order-theory` | Mathlib |  |
| `FirstOrder.Language.Theory.IsUniversal.models_of_embedding` | Mathlib | lemma | `Mathlib/ModelTheory/Complexity.lean`, line 418 | `prop:order-theories-universal`, `prop:universal-theories` | Mathlib |  |
| `FirstOrder.Language.Theory.Model` | Mathlib | class | `Mathlib/ModelTheory/Semantics.lean`, line 729 | `def:first-order-theory` | Mathlib |  |
| `FirstOrder.Language.Theory.Model.isSatisfiable` | Mathlib | theorem | `Mathlib/ModelTheory/Satisfiability.lean`, line 75 | `def:satisfiable-theory` | Mathlib |  |
| `FirstOrder.Language.Theory.Model.mono` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 756 | `prop:models-of-theories` | Mathlib |  |
| `FirstOrder.Language.Theory.ModelType` | Mathlib | structure | `Mathlib/ModelTheory/Bundled.lean`, line 73 | `def:semantic-consequence` | Mathlib |  |
| `FirstOrder.Language.Theory.ModelsBoundedFormula` | Mathlib | def | `Mathlib/ModelTheory/Satisfiability.lean`, line 279 | `def:semantic-consequence` | Mathlib |  |
| `FirstOrder.Language.Theory.ModelsBoundedFormula.realize_formula` | Mathlib | theorem | `Mathlib/ModelTheory/Satisfiability.lean`, line 338 | `def:semantic-consequence` | Mathlib |  |
| `FirstOrder.Language.Theory.bot_imp` | Mathlib | lemma | `Mathlib/ModelTheory/Equivalence.lean`, line 63 | `prop:equivalence-modulo-theory` | Mathlib |  |
| `FirstOrder.Language.Theory.exists_large_model_of_infinite_model` | Mathlib | theorem | `Mathlib/ModelTheory/Satisfiability.lean`, line 162 | `thm:large-models` | Mathlib |  |
| `FirstOrder.Language.Theory.exists_modelType_is_realized_in` | Mathlib | theorem | `Mathlib/ModelTheory/Types.lean`, line 241 | `thm:types-realised` | Mathlib |  |
| `FirstOrder.Language.Theory.exists_model_card_eq` | Mathlib | theorem | `Mathlib/ModelTheory/Satisfiability.lean`, line 266 | `cor:lowenheim-skolem-theories` | Mathlib |  |
| `FirstOrder.Language.Theory.field` | Mathlib | def | `Mathlib/ModelTheory/Algebra/Field/Basic.lean`, line 80 | `def:theory-acf` | Mathlib |  |
| `FirstOrder.Language.Theory.fieldOfChar` | Mathlib | def | `Mathlib/ModelTheory/Algebra/Field/CharP.lean`, line 47 | `def:theory-acf` | Mathlib |  |
| `FirstOrder.Language.Theory.iffSetoid` | Mathlib | def | `Mathlib/ModelTheory/Equivalence.lean`, line 204 | `prop:equivalence-modulo-theory` | Mathlib |  |
| `FirstOrder.Language.Theory.iff_iff_imp_and_imp` | Mathlib | theorem | `Mathlib/ModelTheory/Equivalence.lean`, line 117 | `prop:equivalence-modulo-theory` | Mathlib |  |
| `FirstOrder.Language.Theory.imp_inf_iff` | Mathlib | lemma | `Mathlib/ModelTheory/Equivalence.lean`, line 100 | `prop:equivalence-modulo-theory` | Mathlib |  |
| `FirstOrder.Language.Theory.imp_top` | Mathlib | lemma | `Mathlib/ModelTheory/Equivalence.lean`, line 66 | `prop:equivalence-modulo-theory` | Mathlib |  |
| `FirstOrder.Language.Theory.isSatisfiable_directed_union_iff` | Mathlib | theorem | `Mathlib/ModelTheory/Satisfiability.lean`, line 121 | `cor:compactness-unions` | Mathlib |  |
| `FirstOrder.Language.Theory.isSatisfiable_empty` | Mathlib | theorem | `Mathlib/ModelTheory/Satisfiability.lean`, line 82 | `prop:satisfiable-theories` | Mathlib |  |
| `FirstOrder.Language.Theory.isSatisfiable_iUnion_iff_isSatisfiable_iUnion_finset` | Mathlib | theorem | `Mathlib/ModelTheory/Satisfiability.lean`, line 176 | `cor:compactness-unions` | Mathlib |  |
| `FirstOrder.Language.Theory.isSatisfiable_iff_isFinitelySatisfiable` | Mathlib | theorem | `Mathlib/ModelTheory/Satisfiability.lean`, line 101 | `thm:compactness-first-order`, `thm:complete-extension`, `thm:types-realised` | Mathlib |  |
| `FirstOrder.Language.Theory.isSatisfiable_onTheory_iff` | Mathlib | theorem | `Mathlib/ModelTheory/Satisfiability.lean`, line 89 | `prop:satisfaction-expansion` | Mathlib |  |
| `FirstOrder.Language.Theory.isSatisfiable_union_distinctConstantsTheory_of_card_le` | Mathlib | theorem | `Mathlib/ModelTheory/Satisfiability.lean`, line 129 | `lem:distinct-constants` | Mathlib |  |
| `FirstOrder.Language.Theory.isSatisfiable_union_distinctConstantsTheory_of_infinite` | Mathlib | theorem | `Mathlib/ModelTheory/Satisfiability.lean`, line 147 | `lem:distinct-constants` | Mathlib |  |
| `FirstOrder.Language.Theory.model_iff_subset_completeTheory` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 774 | `prop:models-of-theories`, `thm:complete-extension` | Mathlib |  |
| `FirstOrder.Language.Theory.model_union_iff` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 764 | `prop:models-of-theories` | Mathlib |  |
| `FirstOrder.Language.Theory.models_formula_iff` | Mathlib | theorem | `Mathlib/ModelTheory/Satisfiability.lean`, line 287 | `def:semantic-consequence` | Mathlib |  |
| `FirstOrder.Language.Theory.models_formula_iff_onTheory_models_equivSentence` | Mathlib | theorem | `Mathlib/ModelTheory/Satisfiability.lean`, line 325 | `prop:satisfaction-expansion` | Mathlib |  |
| `FirstOrder.Language.Theory.models_iff_finset_models` | Mathlib | theorem | `Mathlib/ModelTheory/Satisfiability.lean`, line 369 | `cor:compactness-consequence` | Mathlib |  |
| `FirstOrder.Language.Theory.models_iff_not_satisfiable` | Mathlib | theorem | `Mathlib/ModelTheory/Satisfiability.lean`, line 297 | `prop:satisfiable-theories` | Mathlib |  |
| `FirstOrder.Language.Theory.models_of_models_theory` | Mathlib | theorem | `Mathlib/ModelTheory/Satisfiability.lean`, line 360 | `prop:satisfiable-theories` | Mathlib |  |
| `FirstOrder.Language.Theory.models_sentence_iff` | Mathlib | theorem | `Mathlib/ModelTheory/Satisfiability.lean`, line 291 | `def:semantic-consequence` | Mathlib |  |
| `FirstOrder.Language.Theory.realizedTypes` | Mathlib | def | `Mathlib/ModelTheory/Types.lean`, line 235 | `def:complete-type`, `prop:type-of-tuple` | Mathlib |  |
| `FirstOrder.Language.Theory.simpleGraph` | Mathlib | def | `Mathlib/ModelTheory/Graph.lean`, line 68 | `ex:axioms-for-relations` | Mathlib |  |
| `FirstOrder.Language.Theory.simpleGraph_isSatisfiable` | Mathlib | theorem | `Mathlib/ModelTheory/Graph.lean`, line 111 | `ex:axioms-for-relations` | Mathlib |  |
| `FirstOrder.Language.Theory.simpleGraph_model_iff` | Mathlib | theorem | `Mathlib/ModelTheory/Graph.lean`, line 72 | `ex:axioms-for-relations` | Mathlib |  |
| `FirstOrder.Language.Theory.sup_imp_iff` | Mathlib | lemma | `Mathlib/ModelTheory/Equivalence.lean`, line 82 | `prop:equivalence-modulo-theory` | Mathlib |  |
| `FirstOrder.Language.Theory.typeOf` | Mathlib | def | `Mathlib/ModelTheory/Types.lean`, line 187 | `prop:type-of-tuple` | Mathlib |  |
| `FirstOrder.Language.Theory.typesWith` | Mathlib | def | `Mathlib/ModelTheory/Types.lean`, line 68 | `def:type-space` | Mathlib |  |
| `FirstOrder.Language.Ultraproduct.Product.instNonempty` | Mathlib | instance | `Mathlib/ModelTheory/Ultraproducts.lean`, line 160 | `def:ultraproduct` | Mathlib |  |
| `FirstOrder.Language.Ultraproduct.funMap_cast` | Mathlib | theorem | `Mathlib/ModelTheory/Ultraproducts.lean`, line 77 | `def:ultraproduct` | Mathlib |  |
| `FirstOrder.Language.Ultraproduct.realize_formula_cast` | Mathlib | theorem | `Mathlib/ModelTheory/Ultraproducts.lean`, line 146 | `thm:los` | Mathlib |  |
| `FirstOrder.Language.Ultraproduct.sentence_realize` | Mathlib | theorem | `Mathlib/ModelTheory/Ultraproducts.lean`, line 154 | `thm:los` | Mathlib |  |
| `FirstOrder.Language.Ultraproduct.setoidPrestructure` | Mathlib | instance | `Mathlib/ModelTheory/Ultraproducts.lean`, line 49 | `lem:ultraproduct-relation` | Mathlib |  |
| `FirstOrder.Language.Ultraproduct.term_realize_cast` | Mathlib | theorem | `Mathlib/ModelTheory/Ultraproducts.lean`, line 82 | `lem:ultraproduct-terms` | Mathlib |  |
| `FirstOrder.Language.Ultraproduct.«structure»` | Mathlib | instance | `Mathlib/ModelTheory/Ultraproducts.lean`, line 74 | `def:ultraproduct` | Mathlib |  |
| `FirstOrder.Language.age` | Mathlib | def | `Mathlib/ModelTheory/Fraisse.lean`, line 90 | `def:age` | Mathlib |  |
| `FirstOrder.Language.age.countable_quotient` | Mathlib | theorem | `Mathlib/ModelTheory/Fraisse.lean`, line 184 | `prop:age-properties` | Mathlib |  |
| `FirstOrder.Language.age.hereditary` | Mathlib | theorem | `Mathlib/ModelTheory/Fraisse.lean`, line 160 | `prop:age-properties` | Mathlib |  |
| `FirstOrder.Language.age.is_equiv_invariant` | Mathlib | theorem | `Mathlib/ModelTheory/Fraisse.lean`, line 126 | `prop:age-properties` | Mathlib |  |
| `FirstOrder.Language.age.jointEmbedding` | Mathlib | theorem | `Mathlib/ModelTheory/Fraisse.lean`, line 162 | `prop:age-properties` | Mathlib |  |
| `FirstOrder.Language.age.nonempty` | Mathlib | theorem | `Mathlib/ModelTheory/Fraisse.lean`, line 156 | `prop:age-properties` | Mathlib |  |
| `FirstOrder.Language.age_directLimit` | Mathlib | theorem | `Mathlib/ModelTheory/Fraisse.lean`, line 201 | `prop:age-properties` | Mathlib |  |
| `FirstOrder.Language.aleph0_categorical_dlo` | Mathlib | theorem | `Mathlib/ModelTheory/Order.lean`, line 540 | `thm:dlo-complete` | Mathlib |  |
| `FirstOrder.Language.card` | Mathlib | def | `Mathlib/ModelTheory/Basic.lean`, line 95 | `def:first-order-language` | Mathlib |  |
| `FirstOrder.Language.card_functions_sum_skolem₁` | Mathlib | theorem | `Mathlib/ModelTheory/Skolem.lean`, line 50 | `prop:skolem-expansion` | Mathlib |  |
| `FirstOrder.Language.card_functions_sum_skolem₁_le` | Mathlib | theorem | `Mathlib/ModelTheory/Skolem.lean`, line 64 | `prop:skolem-expansion` | Mathlib |  |
| `FirstOrder.Language.card_le_of_model_distinctConstantsTheory` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 1113 | `ex:cardinality-sentences`, `lem:distinct-constants` | Mathlib |  |
| `FirstOrder.Language.card_sum` | Mathlib | theorem | `Mathlib/ModelTheory/Basic.lean`, line 130 | `prop:language-expansion-basic` | Mathlib |  |
| `FirstOrder.Language.card_withConstants` | Mathlib | theorem | `Mathlib/ModelTheory/LanguageMap.lean`, line 388 | `prop:language-expansion-basic` | Mathlib |  |
| `FirstOrder.Language.completeTheory` | Mathlib | def | `Mathlib/ModelTheory/Semantics.lean`, line 704 | `def:first-order-theory` | Mathlib |  |
| `FirstOrder.Language.completeTheory.isComplete` | Mathlib | theorem | `Mathlib/ModelTheory/Satisfiability.lean`, line 489 | `def:complete-theory` | Mathlib |  |
| `FirstOrder.Language.completeTheory.isMaximal` | Mathlib | theorem | `Mathlib/ModelTheory/Satisfiability.lean`, line 486 | `prop:maximal-theories`, `thm:complete-extension` | Mathlib |  |
| `FirstOrder.Language.constantMap` | Mathlib | def | `Mathlib/ModelTheory/Basic.lean`, line 227 | `def:first-order-structure` | Mathlib |  |
| `FirstOrder.Language.constantsOn` | Mathlib | def | `Mathlib/ModelTheory/LanguageMap.lean`, line 329 | `def:language-expansion` | Mathlib |  |
| `FirstOrder.Language.constantsOn.structure` | Mathlib | def | `Mathlib/ModelTheory/LanguageMap.lean`, line 348 | `def:language-expansion` | Mathlib |  |
| `FirstOrder.Language.definableFun_const` | Mathlib | theorem | `Mathlib/ModelTheory/Definability.lean`, line 501 | `prop:definable-functions` | Mathlib |  |
| `FirstOrder.Language.definableFun_var` | Mathlib | theorem | `Mathlib/ModelTheory/Definability.lean`, line 491 | `prop:definable-functions` | Mathlib |  |
| `FirstOrder.Language.denselyOrderedSentence` | Mathlib | def | `Mathlib/ModelTheory/Order.lean`, line 183 | `def:dense-linear-order-theory` | Mathlib |  |
| `FirstOrder.Language.denselyOrdered_of_dlo` | Mathlib | theorem | `Mathlib/ModelTheory/Order.lean`, line 321 | `prop:models-of-dlo` | Mathlib |  |
| `FirstOrder.Language.distinctConstantsTheory` | Mathlib | def | `Mathlib/ModelTheory/Syntax.lean`, line 874 | `ex:cardinality-sentences`, `lem:distinct-constants` | Mathlib |  |
| `FirstOrder.Language.dlo` | Mathlib | def | `Mathlib/ModelTheory/Order.lean`, line 187 | `def:dense-linear-order-theory` | Mathlib |  |
| `FirstOrder.Language.dlo_age` | Mathlib | lemma | `Mathlib/ModelTheory/Order.lean`, line 509 | `thm:fraisse-linear-orders` | Mathlib |  |
| `FirstOrder.Language.dlo_isComplete` | Mathlib | theorem | `Mathlib/ModelTheory/Order.lean`, line 548 | `thm:dlo-complete` | Mathlib |  |
| `FirstOrder.Language.dlo_isExtensionPair` | Mathlib | lemma | `Mathlib/ModelTheory/Order.lean`, line 470 | `thm:fraisse-linear-orders` | Mathlib |  |
| `FirstOrder.Language.elementarilyEquivalent_iff` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 723 | `def:elementary-equivalence`, `prop:models-of-theories` | Mathlib |  |
| `FirstOrder.Language.elementaryDiagram` | Mathlib | abbrev | `Mathlib/ModelTheory/ElementaryMaps.lean`, line 217 | `def:elementary-diagram` | Mathlib |  |
| `FirstOrder.Language.embedding_from_cg` | Mathlib | theorem | `Mathlib/ModelTheory/PartialEquiv.lean`, line 479 | `thm:back-and-forth-structures` | Mathlib |  |
| `FirstOrder.Language.empty` | Mathlib | def | `Mathlib/ModelTheory/Basic.lean`, line 76 | `def:first-order-language` | Mathlib |  |
| `FirstOrder.Language.empty.isFraisseLimit_of_countable_infinite` | Mathlib | theorem | `Mathlib/ModelTheory/Fraisse.lean`, line 409 | `prop:fraisse-finite-sets` | Mathlib |  |
| `FirstOrder.Language.empty.isFraisse_finite` | Mathlib | theorem | `Mathlib/ModelTheory/Fraisse.lean`, line 428 | `prop:fraisse-finite-sets` | Mathlib |  |
| `FirstOrder.Language.empty.nonempty_embedding_iff` | Mathlib | theorem | `Mathlib/ModelTheory/Basic.lean`, line 780 | `prop:empty-language-structures` | Mathlib |  |
| `FirstOrder.Language.empty.nonempty_equiv_iff` | Mathlib | theorem | `Mathlib/ModelTheory/Basic.lean`, line 786 | `prop:empty-language-structures` | Mathlib |  |
| `FirstOrder.Language.emptyStructure` | Mathlib | def | `Mathlib/ModelTheory/Basic.lean`, line 767 | `ex:first-order-structures` | Mathlib |  |
| `FirstOrder.Language.equivSetoid` | Mathlib | instance | `Mathlib/ModelTheory/Bundled.lean`, line 62 | `prop:structure-homomorphisms-basic` | Mathlib |  |
| `FirstOrder.Language.equiv_between_cg` | Mathlib | theorem | `Mathlib/ModelTheory/PartialEquiv.lean`, line 502 | `thm:back-and-forth-structures`, `thm:fraisse-uniqueness` | Mathlib |  |
| `FirstOrder.Language.exists_cg_is_age_of` | Mathlib | theorem | `Mathlib/ModelTheory/Fraisse.lean`, line 224 | `thm:countable-age` | Mathlib |  |
| `FirstOrder.Language.exists_countable_is_age_of_iff` | Mathlib | theorem | `Mathlib/ModelTheory/Fraisse.lean`, line 253 | `thm:countable-age` | Mathlib |  |
| `FirstOrder.Language.exists_elementarilyEquivalent_card_eq` | Mathlib | theorem | `Mathlib/ModelTheory/Satisfiability.lean`, line 255 | `cor:lowenheim-skolem-any-cardinal` | Mathlib |  |
| `FirstOrder.Language.exists_elementaryEmbedding_card_eq` | Mathlib | theorem | `Mathlib/ModelTheory/Satisfiability.lean`, line 241 | `cor:lowenheim-skolem-any-cardinal` | Mathlib |  |
| `FirstOrder.Language.exists_elementaryEmbedding_card_eq_of_ge` | Mathlib | theorem | `Mathlib/ModelTheory/Satisfiability.lean`, line 215 | `thm:upward-lowenheim-skolem` | Mathlib |  |
| `FirstOrder.Language.exists_elementaryEmbedding_card_eq_of_le` | Mathlib | theorem | `Mathlib/ModelTheory/Satisfiability.lean`, line 197 | `thm:downward-lowenheim-skolem` | Mathlib |  |
| `FirstOrder.Language.exists_elementarySubstructure_card_eq` | Mathlib | theorem | `Mathlib/ModelTheory/Skolem.lean`, line 126 | `cor:small-elementary-substructure`, `thm:downward-lowenheim-skolem` | Mathlib |  |
| `FirstOrder.Language.exists_small_elementarySubstructure` | Mathlib | theorem | `Mathlib/ModelTheory/Skolem.lean`, line 115 | `cor:small-elementary-substructure` | Mathlib |  |
| `FirstOrder.Language.funMap_quotient_mk'` | Mathlib | theorem | `Mathlib/ModelTheory/Quotients.lean`, line 56 | `prop:quotient-structure` | Mathlib |  |
| `FirstOrder.Language.graph` | Mathlib | def | `Mathlib/ModelTheory/Graph.lean`, line 49 | `ex:first-order-structures` | Mathlib |  |
| `FirstOrder.Language.infiniteTheory` | Mathlib | def | `Mathlib/ModelTheory/Syntax.lean`, line 866 | `ex:cardinality-sentences` | Mathlib |  |
| `FirstOrder.Language.isExtensionPair_iff_cod` | Mathlib | lemma | `Mathlib/ModelTheory/PartialEquiv.lean`, line 425 | `prop:extension-pair-equivalent` | Mathlib |  |
| `FirstOrder.Language.isExtensionPair_iff_exists_embedding_closure_singleton_sup` | Mathlib | theorem | `Mathlib/ModelTheory/PartialEquiv.lean`, line 435 | `prop:extension-pair-equivalent` | Mathlib |  |
| `FirstOrder.Language.isFraisseLimit_of_countable_nonempty_dlo` | Mathlib | theorem | `Mathlib/ModelTheory/Order.lean`, line 523 | `thm:fraisse-linear-orders` | Mathlib |  |
| `FirstOrder.Language.isFraisse_finite_linear_order` | Mathlib | theorem | `Mathlib/ModelTheory/Order.lean`, line 531 | `thm:fraisse-linear-orders` | Mathlib |  |
| `FirstOrder.Language.isUltrahomogeneous_iff_IsExtensionPair` | Mathlib | theorem | `Mathlib/ModelTheory/Fraisse.lean`, line 306 | `prop:ultrahomogeneous-extension` | Mathlib |  |
| `FirstOrder.Language.leOfStructure` | Mathlib | def | `Mathlib/ModelTheory/Order.lean`, line 358 | `prop:models-of-order-theories` | Mathlib |  |
| `FirstOrder.Language.lhomWithConstants` | Mathlib | def | `Mathlib/ModelTheory/LanguageMap.lean`, line 394 | `def:language-expansion` | Mathlib |  |
| `FirstOrder.Language.linearOrderOfModels` | Mathlib | def | `Mathlib/ModelTheory/Order.lean`, line 395 | `prop:models-of-dlo`, `prop:models-of-order-theories` | Mathlib |  |
| `FirstOrder.Language.linearOrderTheory` | Mathlib | def | `Mathlib/ModelTheory/Order.lean`, line 162 | `def:order-language` | Mathlib |  |
| `FirstOrder.Language.model_completeTheory` | Mathlib | instance | `Mathlib/ModelTheory/Semantics.lean`, line 782 | `prop:models-of-theories` | Mathlib |  |
| `FirstOrder.Language.model_distinctConstantsTheory` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 1099 | `ex:cardinality-sentences`, `lem:distinct-constants` | Mathlib |  |
| `FirstOrder.Language.model_dlo` | Mathlib | instance | `Mathlib/ModelTheory/Order.lean`, line 344 | `prop:models-of-dlo` | Mathlib |  |
| `FirstOrder.Language.model_infiniteTheory_iff` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 1085 | `ex:cardinality-sentences`, `prop:infinite-sets-complete` | Mathlib |  |
| `FirstOrder.Language.model_linearOrder` | Mathlib | instance | `Mathlib/ModelTheory/Order.lean`, line 338 | `prop:models-of-order-theories` | Mathlib |  |
| `FirstOrder.Language.model_nonemptyTheory_iff` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 1092 | `ex:cardinality-sentences` | Mathlib |  |
| `FirstOrder.Language.model_partialOrder` | Mathlib | instance | `Mathlib/ModelTheory/Order.lean`, line 327 | `prop:models-of-order-theories` | Mathlib |  |
| `FirstOrder.Language.model_preorder` | Mathlib | instance | `Mathlib/ModelTheory/Order.lean`, line 293 | `prop:models-of-order-theories` | Mathlib |  |
| `FirstOrder.Language.noBotOrderSentence` | Mathlib | def | `Mathlib/ModelTheory/Order.lean`, line 178 | `def:dense-linear-order-theory` | Mathlib |  |
| `FirstOrder.Language.noBotOrder_of_dlo` | Mathlib | theorem | `Mathlib/ModelTheory/Order.lean`, line 277 | `prop:models-of-dlo` | Mathlib |  |
| `FirstOrder.Language.noTopOrderSentence` | Mathlib | def | `Mathlib/ModelTheory/Order.lean`, line 173 | `def:dense-linear-order-theory` | Mathlib |  |
| `FirstOrder.Language.noTopOrder_of_dlo` | Mathlib | theorem | `Mathlib/ModelTheory/Order.lean`, line 273 | `prop:models-of-dlo`, `thm:dlo-complete` | Mathlib |  |
| `FirstOrder.Language.nonemptyTheory` | Mathlib | def | `Mathlib/ModelTheory/Syntax.lean`, line 870 | `ex:cardinality-sentences` | Mathlib |  |
| `FirstOrder.Language.nonempty_of_nonempty_constants` | Mathlib | theorem | `Mathlib/ModelTheory/Basic.lean`, line 238 | `def:first-order-structure` | Mathlib |  |
| `FirstOrder.Language.order` | Mathlib | def | `Mathlib/ModelTheory/Order.lean`, line 75 | `def:order-language` | Mathlib |  |
| `FirstOrder.Language.orderLHom` | Mathlib | def | `Mathlib/ModelTheory/Order.lean`, line 134 | `def:order-language` | Mathlib |  |
| `FirstOrder.Language.orderStructure` | Mathlib | def | `Mathlib/ModelTheory/Order.lean`, line 208 | `def:order-language` | Mathlib |  |
| `FirstOrder.Language.partialOrderOfModels` | Mathlib | def | `Mathlib/ModelTheory/Order.lean`, line 388 | `prop:models-of-order-theories` | Mathlib |  |
| `FirstOrder.Language.partialOrderTheory` | Mathlib | def | `Mathlib/ModelTheory/Order.lean`, line 155 | `def:order-language` | Mathlib |  |
| `FirstOrder.Language.preorderOfModels` | Mathlib | def | `Mathlib/ModelTheory/Order.lean`, line 379 | `prop:models-of-order-theories` | Mathlib |  |
| `FirstOrder.Language.preorderTheory` | Mathlib | def | `Mathlib/ModelTheory/Order.lean`, line 147 | `def:order-language` | Mathlib |  |
| `FirstOrder.Language.presburger` | Mathlib | def | `Mathlib/ModelTheory/Arithmetic/Presburger/Basic.lean`, line 43 | `def:presburger-arithmetic` | Mathlib |  |
| `FirstOrder.Language.presburger.definable_iff_isSemilinearSet` | Mathlib | theorem | `Mathlib/ModelTheory/Arithmetic/Presburger/Definability.lean`, line 147 | `thm:presburger-definable-semilinear` | Mathlib |  |
| `FirstOrder.Language.presburger.definable₁_iff_ultimately_periodic` | Mathlib | theorem | `Mathlib/ModelTheory/Arithmetic/Presburger/Definability.lean`, line 153 | `cor:presburger-one-variable` | Mathlib |  |
| `FirstOrder.Language.presburger.isSemilinearSet_formula_realize_semilinear` | Mathlib | lemma | `Mathlib/ModelTheory/Arithmetic/Presburger/Definability.lean`, line 138 | `thm:presburger-definable-semilinear` | Mathlib |  |
| `FirstOrder.Language.presburger.mul_not_definable` | Mathlib | theorem | `Mathlib/ModelTheory/Arithmetic/Presburger/Definability.lean`, line 161 | `thm:multiplication-not-definable` | Mathlib |  |
| `FirstOrder.Language.presburger.realize_add` | Mathlib | theorem | `Mathlib/ModelTheory/Arithmetic/Presburger/Basic.lean`, line 107 | `lem:presburger-terms` | Mathlib |  |
| `FirstOrder.Language.presburger.realize_natCast` | Mathlib | theorem | `Mathlib/ModelTheory/Arithmetic/Presburger/Basic.lean`, line 112 | `lem:presburger-terms` | Mathlib |  |
| `FirstOrder.Language.presburger.realize_nsmul` | Mathlib | theorem | `Mathlib/ModelTheory/Arithmetic/Presburger/Basic.lean`, line 116 | `lem:presburger-terms` | Mathlib |  |
| `FirstOrder.Language.presburger.realize_sum` | Mathlib | theorem | `Mathlib/ModelTheory/Arithmetic/Presburger/Basic.lean`, line 120 | `lem:presburger-terms` | Mathlib |  |
| `FirstOrder.Language.presburger.term_realize_eq_add_dotProduct` | Mathlib | lemma | `Mathlib/ModelTheory/Arithmetic/Presburger/Definability.lean`, line 78 | `lem:presburger-terms` | Mathlib |  |
| `FirstOrder.Language.quotientStructure` | Mathlib | instance | `Mathlib/ModelTheory/Quotients.lean`, line 48 | `def:structure-congruence`, `prop:quotient-structure` | Mathlib |  |
| `FirstOrder.Language.realize_denselyOrdered_iff` | Mathlib | theorem | `Mathlib/ModelTheory/Order.lean`, line 305 | `prop:models-of-dlo` | Mathlib |  |
| `FirstOrder.Language.realize_iff_of_model_completeTheory` | Mathlib | theorem | `Mathlib/ModelTheory/Semantics.lean`, line 787 | `prop:models-of-theories` | Mathlib |  |
| `FirstOrder.Language.realize_noBotOrder_iff` | Mathlib | theorem | `Mathlib/ModelTheory/Order.lean`, line 256 | `prop:models-of-dlo` | Mathlib |  |
| `FirstOrder.Language.realize_noTopOrder_iff` | Mathlib | theorem | `Mathlib/ModelTheory/Order.lean`, line 249 | `prop:models-of-dlo` | Mathlib |  |
| `FirstOrder.Language.relMap_quotient_mk'` | Mathlib | theorem | `Mathlib/ModelTheory/Quotients.lean`, line 63 | `prop:quotient-structure` | Mathlib |  |
| `FirstOrder.Language.ring` | Mathlib | def | `Mathlib/ModelTheory/Algebra/Ring/Basic.lean`, line 59 | `def:language-of-rings` | Mathlib |  |
| `FirstOrder.Language.simpleGraphOfStructure` | Mathlib | def | `Mathlib/ModelTheory/Graph.lean`, line 87 | `ex:axioms-for-relations` | Mathlib |  |
| `FirstOrder.Language.skolem₁` | Mathlib | def | `Mathlib/ModelTheory/Skolem.lean`, line 45 | `def:skolem-functions` | Mathlib |  |
| `FirstOrder.Language.skolem₁Structure` | Mathlib | instance | `Mathlib/ModelTheory/Skolem.lean`, line 76 | `def:skolem-functions`, `prop:skolem-expansion` | Mathlib |  |
| `FirstOrder.Language.sum` | Mathlib | def | `Mathlib/ModelTheory/Basic.lean`, line 83 | `def:language-expansion` | Mathlib |  |
| `FirstOrder.Language.sumStructure` | Mathlib | instance | `Mathlib/ModelTheory/Basic.lean`, line 734 | `def:language-expansion` | Mathlib |  |
| `FirstOrder.Language.withConstants` | Mathlib | def | `Mathlib/ModelTheory/LanguageMap.lean`, line 381 | `def:language-expansion` | Mathlib |  |
| `FirstOrder.Language.withConstantsStructure` | Mathlib | instance | `Mathlib/ModelTheory/LanguageMap.lean`, line 454 | `def:language-expansion` | Mathlib |  |
| `FirstOrder.Ring.CompatibleRing` | Mathlib | class | `Mathlib/ModelTheory/Algebra/Ring/Basic.lean`, line 156 | `def:language-of-rings` | Mathlib |  |
| `FirstOrder.Ring.card_ring` | Mathlib | theorem | `Mathlib/ModelTheory/Algebra/Ring/Basic.lean`, line 141 | `def:language-of-rings` | Mathlib |  |
| `FirstOrder.Ring.compatibleRingOfRing` | Mathlib | def | `Mathlib/ModelTheory/Algebra/Ring/Basic.lean`, line 223 | `def:language-of-rings` | Mathlib |  |
| `FirstOrder.Ring.languageEquivEquivRingEquiv` | Mathlib | def | `Mathlib/ModelTheory/Algebra/Ring/Basic.lean`, line 239 | `prop:ring-terms` | Mathlib |  |
| `FirstOrder.Ring.mvPolynomial_zeroLocus_definable` | Mathlib | theorem | `Mathlib/ModelTheory/Algebra/Ring/Definability.lean`, line 30 | `prop:polynomial-zero-sets-definable` | Mathlib |  |
| `FirstOrder.Ring.realize_termOfFreeCommRing` | Mathlib | theorem | `Mathlib/ModelTheory/Algebra/Ring/FreeCommRing.lean`, line 62 | `prop:ring-terms` | Mathlib |  |
| `FirstOrder.Ring.termOfFreeCommRing` | Mathlib | def | `Mathlib/ModelTheory/Algebra/Ring/FreeCommRing.lean`, line 55 | `prop:ring-terms` | Mathlib |  |
| `FirstOrder.genericPolyMapSurjOnOfInjOn` | Mathlib | def | `Mathlib/FieldTheory/AxGrothendieck.lean`, line 94 | `lem:ax-grothendieck-sentences` | Mathlib |  |
| `FirstOrder.presburgerFunc` | Mathlib | inductive | `Mathlib/ModelTheory/Arithmetic/Presburger/Basic.lean`, line 36 | `def:presburger-arithmetic` | Mathlib |  |
| `FirstOrder.realize_genericPolyMapSurjOnOfInjOn` | Mathlib | theorem | `Mathlib/FieldTheory/AxGrothendieck.lean`, line 141 | `lem:ax-grothendieck-sentences` | Mathlib |  |
| `FirstOrder.ringFunc` | Mathlib | inductive | `Mathlib/ModelTheory/Algebra/Ring/Basic.lean`, line 50 | `def:language-of-rings` | Mathlib |  |
| `FreeGroup.Red.church_rosser` | Mathlib | theorem | `Mathlib/GroupTheory/FreeGroup/Basic.lean`, line 196 | `lem:newman-diamond` | Mathlib |  |
| `Function.Commute.minimalPeriod_of_comp_dvd_lcm` | Mathlib | theorem | `Mathlib/Dynamics/PeriodicPts/Defs.lean`, line 368 | `prop:minimal-period-operations` | Mathlib |  |
| `Function.Commute.minimalPeriod_of_comp_eq_mul_of_coprime` | Mathlib | theorem | `Mathlib/Dynamics/PeriodicPts/Lemmas.lean`, line 72 | `prop:minimal-period-operations` | Mathlib |  |
| `Function.Embedding.antisymm` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/SchroederBernstein.lean`, line 98 | `thm:schroeder-bernstein` | Mathlib |  |
| `Function.Embedding.min_injective` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/SchroederBernstein.lean`, line 116 | `thm:cardinal-comparability` | Mathlib |  |
| `Function.Embedding.schroeder_bernstein` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/SchroederBernstein.lean`, line 91 | `thm:schroeder-bernstein` | Mathlib |  |
| `Function.Embedding.schroeder_bernstein_of_rel` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/SchroederBernstein.lean`, line 49 | `thm:schroeder-bernstein` | Mathlib |  |
| `Function.Embedding.total` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/SchroederBernstein.lean`, line 147 | `thm:cardinal-comparability` | Mathlib |  |
| `Function.HasCompactFixedSupport` | Mathlib | def | `Mathlib/Dynamics/FixedPoints/Support.lean`, line 36 | `def:fixed-support` | Mathlib |  |
| `Function.HasCompactFixedSupport.comp` | Mathlib | theorem | `Mathlib/Dynamics/FixedPoints/Support.lean`, line 60 | `prop:fixed-support` | Mathlib |  |
| `Function.HasCompactFixedSupport.symm` | Mathlib | theorem | `Mathlib/Dynamics/FixedPoints/Support.lean`, line 68 | `prop:fixed-support` | Mathlib |  |
| `Function.HasCompactFixedSupport_iff'` | Mathlib | theorem | `Mathlib/Dynamics/FixedPoints/Support.lean`, line 41 | `prop:fixed-support` | Mathlib |  |
| `Function.Injective.wellFounded_map_iff` | Mathlib | theorem | `Mathlib/Order/WellFounded.lean`, line 87 | `prop:well-founded-constructions` | Mathlib |  |
| `Function.IsFixedPt` | Mathlib | def | `Mathlib/Logic/Function/Defs.lean`, line 217 | `def:periodic-point` | Mathlib |  |
| `Function.IsFixedPt.iterate` | Mathlib | theorem | `Mathlib/Dynamics/FixedPoints/Basic.lean`, line 47 | `prop:fixed-points` | Mathlib |  |
| `Function.IsFixedPt.left_of_comp` | Mathlib | theorem | `Mathlib/Dynamics/FixedPoints/Basic.lean`, line 51 | `prop:fixed-points` | Mathlib |  |
| `Function.IsPeriodicPt` | Mathlib | def | `Mathlib/Dynamics/PeriodicPts/Defs.lean`, line 62 | `def:periodic-point` | Mathlib |  |
| `Function.IsPeriodicPt.add` | Mathlib | theorem | `Mathlib/Dynamics/PeriodicPts/Defs.lean`, line 99 | `prop:periodic-points` | Mathlib |  |
| `Function.IsPeriodicPt.apply_iterate` | Mathlib | theorem | `Mathlib/Dynamics/PeriodicPts/Defs.lean`, line 93 | `prop:periodic-points` | Mathlib |  |
| `Function.IsPeriodicPt.comp_lcm` | Mathlib | theorem | `Mathlib/Dynamics/PeriodicPts/Defs.lean`, line 141 | `prop:periodic-points` | Mathlib |  |
| `Function.IsPeriodicPt.eq_of_apply_eq` | Mathlib | theorem | `Mathlib/Dynamics/PeriodicPts/Defs.lean`, line 173 | `prop:periodic-points` | Mathlib |  |
| `Function.IsPeriodicPt.gcd` | Mathlib | theorem | `Mathlib/Dynamics/PeriodicPts/Defs.lean`, line 157 | `prop:periodic-points` | Mathlib |  |
| `Function.IsPeriodicPt.iterate_mod_apply` | Mathlib | theorem | `Mathlib/Dynamics/PeriodicPts/Defs.lean`, line 150 | `prop:periodic-points` | Mathlib |  |
| `Function.IsPeriodicPt.mul_const` | Mathlib | theorem | `Mathlib/Dynamics/PeriodicPts/Defs.lean`, line 122 | `prop:periodic-points` | Mathlib |  |
| `Function.IsPeriodicPt.sub` | Mathlib | theorem | `Mathlib/Dynamics/PeriodicPts/Defs.lean`, line 114 | `prop:periodic-points` | Mathlib |  |
| `Function.Semiconj.mapsTo_fixedPoints` | Mathlib | theorem | `Mathlib/Dynamics/FixedPoints/Basic.lean`, line 111 | `prop:fixed-points` | Mathlib |  |
| `Function.Semiconj.mapsTo_periodicPts` | Mathlib | theorem | `Mathlib/Dynamics/PeriodicPts/Defs.lean`, line 237 | `prop:periodic-points` | Mathlib |  |
| `Function.Semiconj.mapsTo_ptsOfPeriod` | Mathlib | theorem | `Mathlib/Dynamics/PeriodicPts/Defs.lean`, line 187 | `prop:periodic-points` | Mathlib |  |
| `Function.Semiconj.preimage_dynEntourage` | Mathlib | lemma | `Mathlib/Dynamics/TopologicalEntropy/DynamicalEntourage.lean`, line 141 | `prop:dynamical-entourage` | Mathlib |  |
| `Function.bijOn_fixedPoints_comp` | Mathlib | theorem | `Mathlib/Dynamics/FixedPoints/Basic.lean`, line 126 | `prop:fixed-points` | Mathlib |  |
| `Function.bijOn_periodicPts` | Mathlib | theorem | `Mathlib/Dynamics/PeriodicPts/Lemmas.lean`, line 35 | `prop:periodic-points` | Mathlib |  |
| `Function.bijOn_ptsOfPeriod` | Mathlib | theorem | `Mathlib/Dynamics/PeriodicPts/Defs.lean`, line 191 | `prop:periodic-points` | Mathlib |  |
| `Function.cantor_injective` | Mathlib | theorem | `Mathlib/Logic/Function/Basic.lean`, line 380 | `thm:cantor-cardinality` | Mathlib |  |
| `Function.cantor_surjective` | Mathlib | theorem | `Mathlib/Logic/Function/Basic.lean`, line 374 | `thm:cantor-cardinality` | Mathlib |  |
| `Function.fixedPoints` | Mathlib | def | `Mathlib/Dynamics/FixedPoints/Defs.lean`, line 31 | `def:periodic-point` | Mathlib |  |
| `Function.fixedPoints_subset_range` | Mathlib | theorem | `Mathlib/Dynamics/FixedPoints/Defs.lean`, line 55 | `prop:fixed-points` | Mathlib |  |
| `Function.fixedPoints_symm` | Mathlib | theorem | `Mathlib/Dynamics/FixedPoints/Basic.lean`, line 101 | `prop:fixed-points` | Mathlib |  |
| `Function.fixedSupport` | Mathlib | def | `Mathlib/Dynamics/FixedPoints/Support.lean`, line 29 | `def:fixed-support` | Mathlib |  |
| `Function.hasCompactFixedSupport_id` | Mathlib | theorem | `Mathlib/Dynamics/FixedPoints/Support.lean`, line 56 | `prop:fixed-support` | Mathlib |  |
| `Function.injective_iff_iterate_factorial_card_eq_id` | Mathlib | theorem | `Mathlib/Dynamics/PeriodicPts/Lemmas.lean`, line 140 | `prop:periodic-finite` | Mathlib |  |
| `Function.injective_iff_periodicPts_eq_univ` | Mathlib | theorem | `Mathlib/Dynamics/PeriodicPts/Lemmas.lean`, line 135 | `prop:periodic-finite` | Mathlib |  |
| `Function.inter_subset_fixedPoints_comp` | Mathlib | theorem | `Mathlib/Dynamics/FixedPoints/Defs.lean`, line 50 | `prop:fixed-points` | Mathlib |  |
| `Function.invOn_fixedPoints_comp` | Mathlib | theorem | `Mathlib/Dynamics/FixedPoints/Basic.lean`, line 116 | `prop:fixed-points` | Mathlib |  |
| `Function.isPeriodicPt_iff_minimalPeriod_dvd` | Mathlib | theorem | `Mathlib/Dynamics/PeriodicPts/Defs.lean`, line 359 | `thm:minimal-period` | Mathlib |  |
| `Function.iterate_injOn_Iio_minimalPeriod` | Mathlib | theorem | `Mathlib/Dynamics/PeriodicPts/Defs.lean`, line 316 | `thm:minimal-period` | Mathlib |  |
| `Function.iterate_mod_minimalPeriod_eq` | Mathlib | theorem | `Mathlib/Dynamics/PeriodicPts/Defs.lean`, line 266 | `thm:minimal-period` | Mathlib |  |
| `Function.mem_periodicPts_iff_isPeriodicPt_factorial_card` | Mathlib | theorem | `Mathlib/Dynamics/PeriodicPts/Lemmas.lean`, line 122 | `prop:periodic-finite` | Mathlib |  |
| `Function.minimalPeriod` | Mathlib | def | `Mathlib/Dynamics/PeriodicPts/Defs.lean`, line 245 | `def:periodic-point` | Mathlib |  |
| `Function.minimalPeriod_apply_iterate` | Mathlib | theorem | `Mathlib/Dynamics/PeriodicPts/Defs.lean`, line 294 | `thm:minimal-period` | Mathlib |  |
| `Function.minimalPeriod_eq_one_iff_isFixedPt` | Mathlib | theorem | `Mathlib/Dynamics/PeriodicPts/Defs.lean`, line 329 | `thm:minimal-period` | Mathlib |  |
| `Function.minimalPeriod_eq_prime_iff` | Mathlib | theorem | `Mathlib/Dynamics/PeriodicPts/Lemmas.lean`, line 39 | `thm:minimal-period` | Mathlib |  |
| `Function.minimalPeriod_iterate_eq_div_gcd` | Mathlib | theorem | `Mathlib/Dynamics/PeriodicPts/Defs.lean`, line 388 | `prop:minimal-period-operations` | Mathlib |  |
| `Function.minimalPeriod_le_card` | Mathlib | theorem | `Mathlib/Dynamics/PeriodicPts/Lemmas.lean`, line 113 | `prop:periodic-finite` | Mathlib |  |
| `Function.minimalPeriod_piMap_fintype` | Mathlib | theorem | `Mathlib/Dynamics/PeriodicPts/Lemmas.lean`, line 178 | `prop:minimal-period-operations` | Mathlib |  |
| `Function.minimalPeriod_pos_iff_mem_periodicPts` | Mathlib | theorem | `Mathlib/Dynamics/PeriodicPts/Defs.lean`, line 280 | `thm:minimal-period` | Mathlib |  |
| `Function.minimalPeriod_prodMap` | Mathlib | theorem | `Mathlib/Dynamics/PeriodicPts/Lemmas.lean`, line 155 | `prop:minimal-period-operations` | Mathlib |  |
| `Function.periodicPts` | Mathlib | def | `Mathlib/Dynamics/PeriodicPts/Defs.lean`, line 199 | `def:periodic-point` | Mathlib |  |
| `Function.ptsOfPeriod` | Mathlib | def | `Mathlib/Dynamics/PeriodicPts/Defs.lean`, line 180 | `def:periodic-point` | Mathlib |  |
| `GaloisConnection.cof_le` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Basic.lean`, line 174 | `prop:cofinality-orders` | Mathlib |  |
| `GroupFilterBasis` | Mathlib | class | `Mathlib/Topology/Algebra/FilterBasis.lean`, line 53 | `thm:identity-neighbourhoods` | Mathlib |  |
| `GroupFilterBasis.isTopologicalGroup` | Mathlib | instance | `Mathlib/Topology/Algebra/FilterBasis.lean`, line 193 | `thm:identity-neighbourhoods` | Mathlib |  |
| `GroupFilterBasis.nhds_eq` | Mathlib | theorem | `Mathlib/Topology/Algebra/FilterBasis.lean`, line 149 | `thm:identity-neighbourhoods` | Mathlib |  |
| `GroupFilterBasis.topology` | Mathlib | def | `Mathlib/Topology/Algebra/FilterBasis.lean`, line 145 | `thm:identity-neighbourhoods` | Mathlib |  |
| `GroupTopology` | Mathlib | structure | `Mathlib/Topology/Algebra/Group/GroupTopology.lean`, line 36 | `def:topological-group` | Mathlib |  |
| `GroupTopology.coinduced` | Mathlib | def | `Mathlib/Topology/Algebra/Group/GroupTopology.lean`, line 188 | `prop:final-group-topology` | Mathlib |  |
| `GroupTopology.coinduced_continuous` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/GroupTopology.lean`, line 193 | `prop:final-group-topology` | Mathlib |  |
| `GroupTopology.toTopologicalSpace_sInf` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/GroupTopology.lean`, line 146 | `prop:final-group-topology` | Mathlib |  |
| `HasCardinalLT.exists_regular_cardinal_forall` | Mathlib | lemma | `Mathlib/SetTheory/Cardinal/HasCardinalLT.lean`, line 218 | `thm:successor-cardinal-regular` | Mathlib |  |
| `HasCompactSupport.eq_zero_or_locallyCompactSpace_of_group` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Pointwise.lean`, line 510 | `prop:one-compact-neighbourhood` | Mathlib |  |
| `HasCountableSeparatingOn` | Mathlib | class | `Mathlib/Order/Filter/CountableSeparatingOn.lean`, line 87 | `def:countably-generated` | Mathlib |  |
| `Homeomorph` | Mathlib | structure | `Mathlib/Topology/Homeomorph/Defs.lean`, line 43 | `def:homeomorphism` | Mathlib |  |
| `Homeomorph.Set.prod` | Mathlib | def | `Mathlib/Topology/Homeomorph/Lemmas.lean`, line 361 | `prop:product-subspaces` | Mathlib |  |
| `Homeomorph.image_closure` | Mathlib | theorem | `Mathlib/Topology/Homeomorph/Defs.lean`, line 304 | `prop:homeomorphisms` | Mathlib |  |
| `Homeomorph.image_frontier` | Mathlib | theorem | `Mathlib/Topology/Homeomorph/Defs.lean`, line 316 | `prop:homeomorphisms` | Mathlib |  |
| `Homeomorph.image_interior` | Mathlib | theorem | `Mathlib/Topology/Homeomorph/Defs.lean`, line 310 | `prop:homeomorphisms` | Mathlib |  |
| `Homeomorph.inv` | Mathlib | def | `Mathlib/Topology/Algebra/Group/ContinuousInv.lean`, line 182 | `prop:translations` | Mathlib |  |
| `Homeomorph.isClosed_image` | Mathlib | theorem | `Mathlib/Topology/Homeomorph/Defs.lean`, line 290 | `prop:homeomorphisms` | Mathlib |  |
| `Homeomorph.isClosed_preimage` | Mathlib | theorem | `Mathlib/Topology/Homeomorph/Defs.lean`, line 286 | `prop:homeomorphisms` | Mathlib |  |
| `Homeomorph.isEmbedding` | Mathlib | theorem | `Mathlib/Topology/Homeomorph/Defs.lean`, line 250 | `prop:embeddings` | Mathlib |  |
| `Homeomorph.isHomeomorph` | Mathlib | theorem | `Mathlib/Topology/Homeomorph/Defs.lean`, line 560 | `prop:homeomorphism-criteria` | Mathlib |  |
| `Homeomorph.isOpen_image` | Mathlib | theorem | `Mathlib/Topology/Homeomorph/Defs.lean`, line 277 | `prop:homeomorphisms` | Mathlib |  |
| `Homeomorph.isOpen_preimage` | Mathlib | theorem | `Mathlib/Topology/Homeomorph/Defs.lean`, line 273 | `prop:homeomorphisms` | Mathlib |  |
| `Homeomorph.isQuotientMap` | Mathlib | theorem | `Mathlib/Topology/Homeomorph/Defs.lean`, line 243 | `prop:quotient-maps` | Mathlib |  |
| `Homeomorph.map_nhds_eq` | Mathlib | theorem | `Mathlib/Topology/Homeomorph/Defs.lean`, line 401 | `prop:homeomorphisms` | Mathlib |  |
| `Homeomorph.mulLeft` | Mathlib | def | `Mathlib/Topology/Algebra/Group/Basic.lean`, line 54 | `prop:translations` | Mathlib |  |
| `Homeomorph.mulRight` | Mathlib | def | `Mathlib/Topology/Algebra/Group/Basic.lean`, line 88 | `prop:translations` | Mathlib |  |
| `Homeomorph.piCongrLeft` | Mathlib | def | `Mathlib/Topology/Homeomorph/Lemmas.lean`, line 226 | `prop:product-associativity` | Mathlib |  |
| `Homeomorph.piEquivPiSubtypeProd` | Mathlib | def | `Mathlib/Topology/Homeomorph/Lemmas.lean`, line 376 | `prop:product-associativity` | Mathlib |  |
| `Homeomorph.prodAssoc` | Mathlib | def | `Mathlib/Topology/Constructions/SumProd.lean`, line 706 | `prop:product-associativity` | Mathlib |  |
| `Homeomorph.prodComm` | Mathlib | def | `Mathlib/Topology/Constructions/SumProd.lean`, line 690 | `prop:product-associativity` | Mathlib |  |
| `Homeomorph.refl` | Mathlib | def | `Mathlib/Topology/Homeomorph/Defs.lean`, line 109 | `prop:homeomorphisms` | Mathlib |  |
| `Homeomorph.symm` | Mathlib | def | `Mathlib/Topology/Homeomorph/Defs.lean`, line 79 | `prop:homeomorphisms` | Mathlib |  |
| `Homeomorph.trans` | Mathlib | def | `Mathlib/Topology/Homeomorph/Defs.lean`, line 114 | `prop:homeomorphisms` | Mathlib |  |
| `Ideal.toCharacterSpace` | Mathlib | def | `Mathlib/Analysis/CStarAlgebra/GelfandDuality.lean`, line 84 | `thm:characters` | Mathlib |  |
| `Ideal.toCharacterSpace_apply_eq_zero_of_mem` | Mathlib | theorem | `Mathlib/Analysis/CStarAlgebra/GelfandDuality.lean`, line 90 | `thm:characters` | Mathlib |  |
| `IndiscreteTopology` | Mathlib | class | `Mathlib/Topology/Order.lean`, line 247 | `def:finer-topology` | Mathlib |  |
| `IndiscreteTopology.isOpen_iff` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 275 | `prop:discrete-indiscrete` | Mathlib |  |
| `IndiscreteTopology.nhds_eq` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 727 | `prop:discrete-indiscrete` | Mathlib |  |
| `Infinite.natEmbedding` | Mathlib | def | `Mathlib/Data/Fintype/EquivFin.lean`, line 547 | `prop:finite-cardinals` | Mathlib |  |
| `Infinite.of_injective` | Mathlib | theorem | `Mathlib/Data/Fintype/EquivFin.lean`, line 460 | `prop:finite-cardinals` | Mathlib |  |
| `InitialSeg` | Mathlib | structure | `Mathlib/Order/InitialSeg.lean`, line 56 | `def:well-order` | Mathlib |  |
| `InitialSeg.eq` | Mathlib | theorem | `Mathlib/Order/InitialSeg.lean`, line 167 | `cor:embedded-well-orders`, `prop:well-order-rigidity`, `thm:comparison-well-orders`, `thm:order-type` | Mathlib |  |
| `InitialSeg.eq_or_principal` | Mathlib | theorem | `Mathlib/Order/InitialSeg.lean`, line 191 | `prop:well-order-rigidity` | Mathlib |  |
| `IsAlgClosed.cardinal_eq_cardinal_transcendence_basis_of_aleph0_lt` | Mathlib | theorem | `Mathlib/FieldTheory/IsAlgClosed/Classification.lean`, line 123 | `prop:acf-transcendence-cardinality` | Mathlib |  |
| `IsAlgClosed.cardinal_eq_cardinal_transcendence_basis_of_aleph0_lt'` | Mathlib | theorem | `Mathlib/FieldTheory/IsAlgClosed/Classification.lean`, line 150 | `prop:acf-transcendence-cardinality` | Mathlib |  |
| `IsAlgClosed.cardinal_le_max_transcendence_basis` | Mathlib | theorem | `Mathlib/FieldTheory/IsAlgClosed/Classification.lean`, line 93 | `prop:acf-transcendence-cardinality` | Mathlib |  |
| `IsAlgClosed.cardinal_le_max_transcendence_basis'` | Mathlib | theorem | `Mathlib/FieldTheory/IsAlgClosed/Classification.lean`, line 114 | `prop:acf-transcendence-cardinality` | Mathlib |  |
| `IsAlgClosed.equivOfTranscendenceBasis` | Mathlib | def | `Mathlib/FieldTheory/IsAlgClosed/Classification.lean`, line 62 | `thm:acf-transcendence-isomorphism` | Mathlib |  |
| `IsAlgClosed.isAlgClosure_of_transcendence_basis` | Mathlib | theorem | `Mathlib/FieldTheory/IsAlgClosed/Classification.lean`, line 51 | `thm:acf-transcendence-isomorphism` | Mathlib |  |
| `IsAlgClosed.ringEquiv_of_equiv_of_charZero` | Mathlib | theorem | `Mathlib/FieldTheory/IsAlgClosed/Classification.lean`, line 160 | `thm:steinitz-classification` | Mathlib |  |
| `IsAlgClosed.ringEquiv_of_equiv_of_char_eq` | Mathlib | theorem | `Mathlib/FieldTheory/IsAlgClosed/Classification.lean`, line 194 | `thm:steinitz-classification` | Mathlib |  |
| `IsBoundedLinearMap.isLinearMap_and_continuous_iff_isBoundedLinearMap` | Mathlib | theorem | `Mathlib/Analysis/Normed/Operator/BoundedLinearMaps.lean`, line 317 | `prop:bounded-operators` | Mathlib |  |
| `IsChain` | Mathlib | def | `Mathlib/Order/Preorder/Chain.lean`, line 51 | `def:chain-partial-order` | Mathlib |  |
| `IsChain.exists_maxChain` | Mathlib | theorem | `Mathlib/Order/Zorn.lean`, line 168 | `cor:maximal-chain` | Mathlib |  |
| `IsClopen` | Mathlib | def | `Mathlib/Topology/Defs/Basic.lean`, line 111 | `def:topological-space` | Mathlib |  |
| `IsClopen.compl` | Mathlib | theorem | `Mathlib/Topology/Clopen.lean`, line 53 | `prop:open-closed-sets` | Mathlib |  |
| `IsClopen.inter` | Mathlib | theorem | `Mathlib/Topology/Clopen.lean`, line 46 | `prop:open-closed-sets` | Mathlib |  |
| `IsClopen.union` | Mathlib | theorem | `Mathlib/Topology/Clopen.lean`, line 43 | `prop:open-closed-sets` | Mathlib |  |
| `IsClosed` | Mathlib | class | `Mathlib/Topology/Defs/Basic.lean`, line 105 | `def:topological-space` | Mathlib |  |
| `IsClosed.exists_nat_bool_injection_of_not_countable` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/Perfect.lean`, line 136 | `cor:uncountable-polish` | Mathlib |  |
| `IsClosed.isClopenable` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/Polish.lean`, line 339 | `lem:join-polish-topologies`, `prop:clopenable` | Mathlib |  |
| `IsClosed.isClosedEmbedding_subtypeVal` | Mathlib | lemma | `Mathlib/Topology/Constructions.lean`, line 414 | `prop:open-closed-embeddings` | Mathlib |  |
| `IsClosed.isClosedMap_subtypeVal` | Mathlib | theorem | `Mathlib/Topology/Constructions.lean`, line 417 | `prop:open-closed-maps` | Mathlib |  |
| `IsClosed.isGδ` | Mathlib | theorem | `Mathlib/Topology/Separation/GDelta.lean`, line 107 | `prop:closed-gdelta` | Mathlib |  |
| `IsClosed.isLocallyClosed` | Mathlib | lemma | `Mathlib/Topology/Basic.lean`, line 147 | `prop:locally-closed` | Mathlib |  |
| `IsClosed.isNowhereDense_iff` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 241 | `prop:nowhere-dense` | Mathlib |  |
| `IsClosed.locallyCompactSpace` | Mathlib | theorem | `Mathlib/Topology/Compactness/LocallyCompact.lean`, line 235 | `prop:locally-compact-permanence` | Mathlib |  |
| `IsClosed.mono` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 231 | `prop:finer-topology` | Mathlib |  |
| `IsClosed.mul_left_of_isCompact` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Pointwise.lean`, line 233 | `prop:compact-sets-in-groups` | Mathlib |  |
| `IsClosed.mul_right_of_isCompact` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Pointwise.lean`, line 237 | `prop:compact-sets-in-groups` | Mathlib |  |
| `IsClosed.polishSpace` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/Polish.lean`, line 100 | `prop:polish-operations` | Mathlib |  |
| `IsClosed.prod` | Mathlib | theorem | `Mathlib/Topology/Constructions/SumProd.lean`, line 570 | `prop:product-closure` | Mathlib |  |
| `IsClosed.trans` | Mathlib | theorem | `Mathlib/Topology/Constructions.lean`, line 1441 | `prop:subspaces` | Mathlib |  |
| `IsClosed.union` | Mathlib | theorem | `Mathlib/Topology/Basic.lean`, line 151 | `prop:open-closed-sets` | Mathlib |  |
| `IsClosedMap` | Mathlib | def | `Mathlib/Topology/Defs/Basic.lean`, line 171 | `def:open-closed-map` | Mathlib |  |
| `IsClosedMap.closure_image_eq_of_continuous` | Mathlib | theorem | `Mathlib/Topology/Maps/Basic.lean`, line 679 | `prop:open-map-criteria` | Mathlib |  |
| `IsClosedMap.comp` | Mathlib | theorem | `Mathlib/Topology/Maps/Basic.lean`, line 545 | `prop:open-closed-maps` | Mathlib |  |
| `IsClosedMap.id` | Mathlib | theorem | `Mathlib/Topology/Maps/Basic.lean`, line 543 | `prop:open-closed-maps` | Mathlib |  |
| `IsClosedMap.isQuotientMap` | Mathlib | theorem | `Mathlib/Topology/Maps/Basic.lean`, line 575 | `prop:quotient-criteria` | Mathlib |  |
| `IsClosedMap.of_comp_surjective` | Mathlib | theorem | `Mathlib/Topology/Maps/Basic.lean`, line 550 | `prop:open-closed-maps` | Mathlib |  |
| `IsClosedMap.of_inverse` | Mathlib | theorem | `Mathlib/Topology/Maps/Basic.lean`, line 560 | `prop:open-closed-maps` | Mathlib |  |
| `IsClosedMap.restrictPreimage` | Mathlib | theorem | `Mathlib/Topology/LocalAtTarget.lean`, line 65 | `prop:open-closed-maps` | Mathlib |  |
| `IsClub` | Mathlib | structure | `Mathlib/SetTheory/Cardinal/Cofinality/Club.lean`, line 42 | `def:club-stationary` | Mathlib |  |
| `IsClub.diag` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Club.lean`, line 184 | `thm:club-intersection` | Mathlib |  |
| `IsClub.exists_between` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Club.lean`, line 264 | `prop:club-basics` | Mathlib |  |
| `IsClub.iInter` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Club.lean`, line 158 | `thm:club-intersection` | Mathlib |  |
| `IsClub.iInter_of_countable` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Club.lean`, line 174 | `thm:club-intersection` | Mathlib |  |
| `IsClub.inter` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Club.lean`, line 180 | `prop:stationary-basics`, `thm:club-intersection` | Mathlib |  |
| `IsClub.inter_Ici` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Club.lean`, line 80 | `prop:club-basics` | Mathlib |  |
| `IsClub.inter_Ioi` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Club.lean`, line 87 | `prop:club-basics` | Mathlib |  |
| `IsClub.isStationary` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Club.lean`, line 376 | `prop:stationary-basics` | Mathlib |  |
| `IsClub.sInter` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Club.lean`, line 138 | `thm:club-intersection` | Mathlib |  |
| `IsClub.union` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Club.lean`, line 66 | `prop:club-basics` | Mathlib |  |
| `IsClub.univ` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Club.lean`, line 57 | `prop:club-basics` | Mathlib |  |
| `IsCofinal` | Mathlib | def | `Mathlib/Order/Bounds/Defs.lean`, line 65 | `def:cofinality` | Mathlib |  |
| `IsCompact.exists_finite_cover_smul` | Mathlib | theorem | `Mathlib/Dynamics/Minimal.lean`, line 80 | `prop:minimal-action` | Mathlib |  |
| `IsCompact.isVonNBounded` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/Bounded.lean`, line 446 | `prop:bounded-sets` | Mathlib |  |
| `IsCompact.locallyCompactSpace_of_mem_nhds_of_group` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Pointwise.lean`, line 480 | `prop:one-compact-neighbourhood` | Mathlib |  |
| `IsCompact.mul` | Mathlib | theorem | `Mathlib/Topology/Algebra/Monoid.lean`, line 672 | `prop:compact-sets-in-groups` | Mathlib |  |
| `IsCompact.totallyBounded` | Mathlib | theorem | `Mathlib/Topology/UniformSpace/Cauchy.lean`, line 736 | `cor:closed-convex-hull-compact`, `prop:totally-bounded-sets` | Mathlib |  |
| `IsCompactOperator` | Mathlib | def | `Mathlib/Analysis/Normed/Operator/Compact/Basic.lean`, line 69 | `def:compact-operator` | Mathlib |  |
| `IsCompactOperator.antilipschitz_of_not_hasEigenvalue` | Mathlib | theorem | `Mathlib/Analysis/Normed/Operator/Compact/FredholmAlternative.lean`, line 55 | `cor:compact-bounded-below` | Mathlib |  |
| `IsCompactOperator.clm_comp` | Mathlib | theorem | `Mathlib/Analysis/Normed/Operator/Compact/Basic.lean`, line 285 | `prop:compact-identity`, `prop:compact-operator-ideal` | Mathlib |  |
| `IsCompactOperator.comp_clm` | Mathlib | theorem | `Mathlib/Analysis/Normed/Operator/Compact/Basic.lean`, line 271 | `prop:compact-operator-ideal` | Mathlib |  |
| `IsCompactOperator.hasEigenvalue_iff_mem_spectrum` | Mathlib | theorem | `Mathlib/Analysis/Normed/Operator/Compact/FredholmAlternative.lean`, line 222 | `thm:compact-operator-spectrum` | Mathlib |  |
| `IsCompactOperator.hasEigenvalue_or_mem_resolventSet` | Mathlib | theorem | `Mathlib/Analysis/Normed/Operator/Compact/FredholmAlternative.lean`, line 165 | `thm:fredholm-alternative` | Mathlib |  |
| `IsCompactOperator.restrict` | Mathlib | theorem | `Mathlib/Analysis/Normed/Operator/Compact/Basic.lean`, line 331 | `prop:compact-restriction` | Mathlib |  |
| `IsComplete` | Mathlib | def | `Mathlib/Topology/UniformSpace/Cauchy.lean`, line 35 | `def:quasi-complete` | Mathlib |  |
| `IsCoveringMap` | Mathlib | def | `Mathlib/Topology/Covering/Basic.lean`, line 290 | `def:covering-map` | Mathlib |  |
| `IsDenseInducing.extend_Z_bilin` | Mathlib | theorem | `Mathlib/Topology/Algebra/IsUniformGroup/Basic.lean`, line 551 | `thm:bilinear-extension` | Mathlib |  |
| `IsGreatest.csSup_eq` | Mathlib | theorem | `Mathlib/Order/ConditionallyCompletePartialOrder/Basic.lean`, line 70 | `prop:supremum-ordinals` | Mathlib |  |
| `IsGδ` | Mathlib | def | `Mathlib/Topology/GDelta/Basic.lean`, line 65 | `def:gdelta` | Mathlib |  |
| `IsGδ.baireSpace_of_dense` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 86 | `prop:baire-subspaces` | Mathlib |  |
| `IsGδ.baireSpace_of_t2Space_locallyCompactSpace` | Mathlib | theorem | `Mathlib/Topology/Baire/LocallyCompactRegular.lean`, line 66 | `thm:baire-locally-compact` | Mathlib |  |
| `IsGδ.biInter` | Mathlib | theorem | `Mathlib/Topology/GDelta/Basic.lean`, line 113 | `prop:gdelta-operations` | Mathlib |  |
| `IsGδ.biUnion` | Mathlib | theorem | `Mathlib/Topology/GDelta/Basic.lean`, line 147 | `prop:gdelta-operations` | Mathlib |  |
| `IsGδ.compl_singleton` | Mathlib | theorem | `Mathlib/Topology/Separation/GDelta.lean`, line 34 | `prop:gdelta-t1` | Mathlib |  |
| `IsGδ.dense_biUnion_interior_of_closed` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 251 | `thm:baire-closed-cover` | Mathlib |  |
| `IsGδ.dense_iUnion_interior_of_closed` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 234 | `thm:baire-closed-cover` | Mathlib |  |
| `IsGδ.dense_sUnion_interior_of_closed` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 260 | `thm:baire-closed-cover` | Mathlib |  |
| `IsGδ.iInter` | Mathlib | theorem | `Mathlib/Topology/GDelta/Basic.lean`, line 106 | `prop:gdelta-operations` | Mathlib |  |
| `IsGδ.iUnion` | Mathlib | theorem | `Mathlib/Topology/GDelta/Basic.lean`, line 153 | `prop:gdelta-operations` | Mathlib |  |
| `IsGδ.inter` | Mathlib | theorem | `Mathlib/Topology/GDelta/Basic.lean`, line 125 | `prop:gdelta-operations` | Mathlib |  |
| `IsGδ.isCompletelyMetrizableSpace` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/Polish.lean`, line 304 | `thm:gdelta-polish` | Mathlib |  |
| `IsGδ.polishSpace` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/Polish.lean`, line 311 | `thm:gdelta-polish` | Mathlib |  |
| `IsGδ.preimage` | Mathlib | theorem | `Mathlib/Topology/GDelta/Basic.lean`, line 157 | `prop:gdelta-operations` | Mathlib |  |
| `IsGδ.sInter` | Mathlib | theorem | `Mathlib/Topology/GDelta/Basic.lean`, line 121 | `prop:gdelta-operations` | Mathlib |  |
| `IsGδ.sUnion` | Mathlib | theorem | `Mathlib/Topology/GDelta/Basic.lean`, line 139 | `prop:gdelta-operations` | Mathlib |  |
| `IsGδ.setOfPred_continuousAt` | Mathlib | theorem | `Mathlib/Topology/GDelta/MetrizableSpace.lean`, line 54 | `prop:continuity-gdelta` | Mathlib |  |
| `IsGδ.singleton` | Mathlib | theorem | `Mathlib/Topology/Separation/GDelta.lean`, line 50 | `prop:gdelta-t1` | Mathlib |  |
| `IsGδ.union` | Mathlib | theorem | `Mathlib/Topology/GDelta/Basic.lean`, line 130 | `prop:gdelta-operations` | Mathlib |  |
| `IsHomeomorph` | Mathlib | structure | `Mathlib/Topology/Homeomorph/Defs.lean`, line 555 | `def:homeomorphism` | Mathlib |  |
| `IsHomeomorph.homeomorph` | Mathlib | def | `Mathlib/Topology/Homeomorph/Defs.lean`, line 567 | `prop:homeomorphism-criteria` | Mathlib |  |
| `IsLUB.isSuccLimit_of_notMem` | Mathlib | lemma | `Mathlib/Order/SuccPred/Limit.lean`, line 510 | `prop:supremum-ordinals` | Mathlib |  |
| `IsLeftUniformGroup` | Mathlib | class | `Mathlib/Topology/Algebra/IsUniformGroup/Defs.lean`, line 104 | `def:group-uniformities` | Mathlib |  |
| `IsLeftUniformGroup.completeSpace_of_weaklyLocallyCompactSpace` | Mathlib | theorem | `Mathlib/Topology/Algebra/IsUniformGroup/Basic.lean`, line 91 | `prop:locally-compact-complete` | Mathlib |  |
| `IsLinearSet` | Mathlib | def | `Mathlib/ModelTheory/Arithmetic/Presburger/Semilinear/Defs.lean`, line 63 | `def:semilinear-set` | Mathlib |  |
| `IsLinearSet.add` | Mathlib | theorem | `Mathlib/ModelTheory/Arithmetic/Presburger/Semilinear/Defs.lean`, line 98 | `prop:semilinear-basic` | Mathlib |  |
| `IsLinearSet.image` | Mathlib | theorem | `Mathlib/ModelTheory/Arithmetic/Presburger/Semilinear/Defs.lean`, line 103 | `prop:semilinear-basic` | Mathlib |  |
| `IsLinearSet.of_fg` | Mathlib | theorem | `Mathlib/ModelTheory/Arithmetic/Presburger/Semilinear/Defs.lean`, line 86 | `prop:semilinear-basic` | Mathlib |  |
| `IsLinearSet.univ` | Mathlib | theorem | `Mathlib/ModelTheory/Arithmetic/Presburger/Semilinear/Defs.lean`, line 91 | `prop:semilinear-basic` | Mathlib |  |
| `IsLinearSet.vadd` | Mathlib | theorem | `Mathlib/ModelTheory/Arithmetic/Presburger/Semilinear/Defs.lean`, line 94 | `prop:semilinear-basic` | Mathlib |  |
| `IsLocallyClosed` | Mathlib | def | `Mathlib/Topology/Defs/Basic.lean`, line 118 | `def:locally-closed` | Mathlib |  |
| `IsLocallyClosed.inter` | Mathlib | lemma | `Mathlib/Topology/LocallyClosed.lean`, line 305 | `prop:locally-closed` | Mathlib |  |
| `IsLocallyClosed.preimage` | Mathlib | lemma | `Mathlib/Topology/LocallyClosed.lean`, line 311 | `prop:locally-closed` | Mathlib |  |
| `IsLocallyClosedAt` | Mathlib | def | `Mathlib/Topology/Defs/Filter.lean`, line 258 | `def:locally-closed` | Mathlib |  |
| `IsMaxChain` | Mathlib | def | `Mathlib/Order/Preorder/Chain.lean`, line 59 | `def:chain-partial-order` | Mathlib |  |
| `IsMeagre` | Mathlib | def | `Mathlib/Topology/GDelta/Basic.lean`, line 293 | `def:baire-property` | Mathlib |  |
| `IsMeagre.baireMeasurableSet` | Mathlib | theorem | `Mathlib/Topology/Baire/BaireMeasurable.lean`, line 111 | `prop:baire-property` | Mathlib |  |
| `IsMeagre.empty` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 296 | `prop:meagre` | Mathlib |  |
| `IsMeagre.image_val` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 381 | `prop:meagre` | Mathlib |  |
| `IsMeagre.mono` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 302 | `prop:meagre` | Mathlib |  |
| `IsMeagre.preimage_of_isOpenMap` | Mathlib | theorem | `Mathlib/Topology/Baire/BaireMeasurable.lean`, line 196 | `prop:meagre` | Mathlib |  |
| `IsMeagre.union` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 310 | `prop:meagre` | Mathlib |  |
| `IsNormableSpace` | Mathlib | class | `Mathlib/Analysis/LocallyConvex/WithSeminorms.lean`, line 300 | `def:seminorm-topology` | Mathlib |  |
| `IsNowhereDense` | Mathlib | def | `Mathlib/Topology/GDelta/Basic.lean`, line 204 | `def:nowhere-dense` | Mathlib |  |
| `IsNowhereDense.biUnion` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 225 | `prop:nowhere-dense` | Mathlib |  |
| `IsNowhereDense.closure` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 246 | `prop:nowhere-dense` | Mathlib |  |
| `IsNowhereDense.iUnion` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 235 | `prop:nowhere-dense` | Mathlib |  |
| `IsNowhereDense.image_val` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 287 | `prop:nowhere-dense` | Mathlib |  |
| `IsNowhereDense.isMeagre` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 356 | `prop:meagre` | Mathlib |  |
| `IsNowhereDense.mono` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 213 | `prop:nowhere-dense` | Mathlib |  |
| `IsNowhereDense.subset_of_closed_isNowhereDense` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 251 | `prop:nowhere-dense` | Mathlib |  |
| `IsNowhereDense.union` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 217 | `prop:nowhere-dense` | Mathlib |  |
| `IsOpen` | Mathlib | def | `Mathlib/Topology/Defs/Basic.lean`, line 93 | `def:topological-space` | Mathlib |  |
| `IsOpen.baireMeasurableSet` | Mathlib | theorem | `Mathlib/Topology/Baire/BaireMeasurable.lean`, line 103 | `prop:baire-property` | Mathlib |  |
| `IsOpen.baireSpace` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 127 | `prop:baire-subspaces` | Mathlib |  |
| `IsOpen.continuousOn_iff` | Mathlib | theorem | `Mathlib/Topology/ContinuousOn.lean`, line 349 | `prop:relative-continuity` | Mathlib |  |
| `IsOpen.dense_of_preimage_smul_invariant` | Mathlib | theorem | `Mathlib/Dynamics/Transitive.lean`, line 96 | `prop:topologically-transitive` | Mathlib |  |
| `IsOpen.exists_smul_mem` | Mathlib | theorem | `Mathlib/Dynamics/Minimal.lean`, line 63 | `prop:minimal-action` | Mathlib |  |
| `IsOpen.iUnion_preimage_smul` | Mathlib | theorem | `Mathlib/Dynamics/Minimal.lean`, line 68 | `prop:minimal-action` | Mathlib |  |
| `IsOpen.iUnion_smul` | Mathlib | theorem | `Mathlib/Dynamics/Minimal.lean`, line 73 | `prop:minimal-action` | Mathlib |  |
| `IsOpen.inter` | Mathlib | theorem | `Mathlib/Topology/Defs/Basic.lean`, line 97 | `prop:open-closed-sets` | Mathlib |  |
| `IsOpen.inter_closure` | Mathlib | theorem | `Mathlib/Topology/Neighborhoods.lean`, line 311 | `prop:closure` | Mathlib |  |
| `IsOpen.isClopenable` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/Polish.lean`, line 364 | `prop:clopenable` | Mathlib |  |
| `IsOpen.isGδ` | Mathlib | theorem | `Mathlib/Topology/GDelta/Basic.lean`, line 69 | `prop:gdelta-operations` | Mathlib |  |
| `IsOpen.isLocallyClosed` | Mathlib | lemma | `Mathlib/Topology/Basic.lean`, line 143 | `prop:locally-closed` | Mathlib |  |
| `IsOpen.isOpenEmbedding_subtypeVal` | Mathlib | theorem | `Mathlib/Topology/Constructions.lean`, line 397 | `prop:open-closed-embeddings` | Mathlib |  |
| `IsOpen.isOpenMap_subtypeVal` | Mathlib | theorem | `Mathlib/Topology/Constructions.lean`, line 401 | `prop:open-closed-maps` | Mathlib |  |
| `IsOpen.mono` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 229 | `prop:finer-topology` | Mathlib |  |
| `IsOpen.mul_left` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Pointwise.lean`, line 98 | `prop:translations` | Mathlib |  |
| `IsOpen.mul_right` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Pointwise.lean`, line 124 | `prop:translations` | Mathlib |  |
| `IsOpen.perfect_closure` | Mathlib | theorem | `Mathlib/Topology/Perfect.lean`, line 142 | `prop:perfect-space` | Mathlib |  |
| `IsOpen.polishSpace` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/Polish.lean`, line 321 | `thm:gdelta-polish` | Mathlib |  |
| `IsOpen.preperfect` | Mathlib | theorem | `Mathlib/Topology/Perfect.lean`, line 135 | `prop:perfect-space` | Mathlib |  |
| `IsOpen.prod` | Mathlib | theorem | `Mathlib/Topology/Constructions/SumProd.lean`, line 247 | `prop:product-topology` | Mathlib |  |
| `IsOpen.trans` | Mathlib | theorem | `Mathlib/Topology/Constructions.lean`, line 1436 | `prop:subspaces` | Mathlib |  |
| `IsOpenMap` | Mathlib | def | `Mathlib/Topology/Defs/Basic.lean`, line 166 | `def:open-closed-map` | Mathlib |  |
| `IsOpenMap.comp` | Mathlib | theorem | `Mathlib/Topology/Maps/Basic.lean`, line 375 | `prop:open-closed-maps` | Mathlib |  |
| `IsOpenMap.id` | Mathlib | theorem | `Mathlib/Topology/Maps/Basic.lean`, line 373 | `prop:open-closed-maps` | Mathlib |  |
| `IsOpenMap.image_mem_nhds` | Mathlib | theorem | `Mathlib/Topology/Maps/Basic.lean`, line 388 | `prop:open-map-criteria` | Mathlib |  |
| `IsOpenMap.isQuotientMap` | Mathlib | theorem | `Mathlib/Topology/Maps/Basic.lean`, line 433 | `prop:quotient-criteria` | Mathlib |  |
| `IsOpenMap.of_comp` | Mathlib | theorem | `Mathlib/Topology/Maps/Basic.lean`, line 379 | `prop:open-closed-maps` | Mathlib |  |
| `IsOpenMap.of_inverse` | Mathlib | theorem | `Mathlib/Topology/Maps/Basic.lean`, line 428 | `prop:open-closed-maps` | Mathlib |  |
| `IsOpenMap.restrictPreimage` | Mathlib | theorem | `Mathlib/Topology/LocalAtTarget.lean`, line 73 | `prop:open-closed-maps` | Mathlib |  |
| `IsOpenQuotientMap` | Mathlib | structure | `Mathlib/Topology/Defs/Basic.lean`, line 187 | `def:open-quotient-map` | Mathlib |  |
| `IsOpenQuotientMap.baireSpace` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 131 | `prop:baire-subspaces` | Mathlib |  |
| `IsOpenQuotientMap.comp` | Mathlib | theorem | `Mathlib/Topology/Maps/OpenQuotient.lean`, line 48 | `prop:open-quotient-maps` | Mathlib |  |
| `IsOpenQuotientMap.isQuotientMap` | Mathlib | theorem | `Mathlib/Topology/Maps/OpenQuotient.lean`, line 38 | `prop:open-quotient-maps`, `prop:quotient-homomorphisms-open` | Mathlib |  |
| `IsOpenQuotientMap.piMap` | Mathlib | theorem | `Mathlib/Topology/Constructions.lean`, line 829 | `prop:open-quotient-maps` | Mathlib |  |
| `IsOpenQuotientMap.prodMap` | Mathlib | theorem | `Mathlib/Topology/Constructions/SumProd.lean`, line 649 | `prop:open-quotient-maps` | Mathlib |  |
| `IsOpenQuotientMap.weaklyLocallyCompactSpace` | Mathlib | theorem | `Mathlib/Topology/Compactness/LocallyCompact.lean`, line 53 | `prop:properly-discontinuous-quotient` | Mathlib |  |
| `IsOpenUnits` | Mathlib | class | `Mathlib/Topology/Algebra/IsOpenUnits.lean`, line 41 | `def:gelfand-ring` | Mathlib |  |
| `IsOpenUnits.of_isAdic` | Mathlib | lemma | `Mathlib/Topology/Algebra/IsOpenUnits.lean`, line 65 | `prop:adic-open-units` | Mathlib |  |
| `IsPoly` | Mathlib | inductive | `Mathlib/NumberTheory/Dioph.lean`, line 80 | `def:diophantine-set` | Mathlib |  |
| `IsPreconnected.preperfect_of_nontrivial` | Mathlib | lemma | `Mathlib/Topology/Perfect.lean`, line 192 | `prop:perfect-space` | Mathlib |  |
| `IsProperLinearSet` | Mathlib | def | `Mathlib/ModelTheory/Arithmetic/Presburger/Semilinear/Defs.lean`, line 267 | `def:proper-linear-set` | Mathlib |  |
| `IsProperMap` | Mathlib | structure | `Mathlib/Topology/Maps/Proper/Basic.lean`, line 77 | `def:proper-action` | Mathlib |  |
| `IsProperMap.universally_closed` | Mathlib | theorem | `Mathlib/Topology/Maps/Proper/Basic.lean`, line 345 | `def:proper-action` | Mathlib |  |
| `IsProperSemilinearSet` | Mathlib | def | `Mathlib/ModelTheory/Arithmetic/Presburger/Semilinear/Defs.lean`, line 286 | `prop:proper-decomposition` | Mathlib |  |
| `IsProperSemilinearSet.isSemilinearSet` | Mathlib | theorem | `Mathlib/ModelTheory/Arithmetic/Presburger/Semilinear/Defs.lean`, line 295 | `prop:proper-decomposition` | Mathlib |  |
| `IsQuotientCoveringMap.isCoveringMap` | Mathlib | lemma | `Mathlib/Topology/Covering/Quotient.lean`, line 226 | `prop:discrete-subgroup-covering`, `thm:properly-discontinuous-covering` | Mathlib |  |
| `IsRightUniformGroup` | Mathlib | class | `Mathlib/Topology/Algebra/IsUniformGroup/Defs.lean`, line 81 | `def:group-uniformities` | Mathlib |  |
| `IsRightUniformGroup.completeSpace_of_weaklyLocallyCompactSpace` | Mathlib | theorem | `Mathlib/Topology/Algebra/IsUniformGroup/Basic.lean`, line 114 | `prop:locally-compact-complete` | Mathlib |  |
| `IsSemilinearSet` | Mathlib | def | `Mathlib/ModelTheory/Arithmetic/Presburger/Semilinear/Defs.lean`, line 109 | `def:semilinear-set` | Mathlib |  |
| `IsSemilinearSet.add` | Mathlib | theorem | `Mathlib/ModelTheory/Arithmetic/Presburger/Semilinear/Defs.lean`, line 189 | `prop:semilinear-basic` | Mathlib |  |
| `IsSemilinearSet.biInter` | Mathlib | theorem | `Mathlib/ModelTheory/Arithmetic/Presburger/Semilinear/Basic.lean`, line 328 | `thm:semilinear-closure` | Mathlib |  |
| `IsSemilinearSet.closure` | Mathlib | theorem | `Mathlib/ModelTheory/Arithmetic/Presburger/Semilinear/Defs.lean`, line 257 | `prop:semilinear-basic` | Mathlib |  |
| `IsSemilinearSet.compl` | Mathlib | theorem | `Mathlib/ModelTheory/Arithmetic/Presburger/Semilinear/Basic.lean`, line 803 | `thm:semilinear-closure` | Mathlib |  |
| `IsSemilinearSet.definable` | Mathlib | theorem | `Mathlib/ModelTheory/Arithmetic/Presburger/Definability.lean`, line 64 | `thm:presburger-definable-semilinear` | Mathlib |  |
| `IsSemilinearSet.iInter` | Mathlib | theorem | `Mathlib/ModelTheory/Arithmetic/Presburger/Semilinear/Basic.lean`, line 322 | `thm:semilinear-closure` | Mathlib |  |
| `IsSemilinearSet.image` | Mathlib | theorem | `Mathlib/ModelTheory/Arithmetic/Presburger/Semilinear/Defs.lean`, line 198 | `prop:semilinear-basic` | Mathlib |  |
| `IsSemilinearSet.inter` | Mathlib | theorem | `Mathlib/ModelTheory/Arithmetic/Presburger/Semilinear/Basic.lean`, line 302 | `thm:semilinear-closure` | Mathlib |  |
| `IsSemilinearSet.isProperSemilinearSet` | Mathlib | theorem | `Mathlib/ModelTheory/Arithmetic/Presburger/Semilinear/Defs.lean`, line 384 | `prop:proper-decomposition` | Mathlib |  |
| `IsSemilinearSet.of_fg` | Mathlib | theorem | `Mathlib/ModelTheory/Arithmetic/Presburger/Semilinear/Defs.lean`, line 136 | `prop:semilinear-basic` | Mathlib |  |
| `IsSemilinearSet.of_finite` | Mathlib | theorem | `Mathlib/ModelTheory/Arithmetic/Presburger/Semilinear/Defs.lean`, line 178 | `prop:semilinear-basic` | Mathlib |  |
| `IsSemilinearSet.preimage` | Mathlib | theorem | `Mathlib/ModelTheory/Arithmetic/Presburger/Semilinear/Basic.lean`, line 234 | `prop:linear-equations-semilinear` | Mathlib |  |
| `IsSemilinearSet.proj` | Mathlib | theorem | `Mathlib/ModelTheory/Arithmetic/Presburger/Semilinear/Defs.lean`, line 212 | `prop:semilinear-basic` | Mathlib |  |
| `IsSemilinearSet.sInter` | Mathlib | theorem | `Mathlib/ModelTheory/Arithmetic/Presburger/Semilinear/Basic.lean`, line 314 | `thm:semilinear-closure` | Mathlib |  |
| `IsSemilinearSet.sUnion` | Mathlib | theorem | `Mathlib/ModelTheory/Arithmetic/Presburger/Semilinear/Defs.lean`, line 154 | `prop:semilinear-basic` | Mathlib |  |
| `IsSemilinearSet.sdiff` | Mathlib | theorem | `Mathlib/ModelTheory/Arithmetic/Presburger/Semilinear/Basic.lean`, line 788 | `thm:semilinear-closure` | Mathlib |  |
| `IsSemilinearSet.union` | Mathlib | theorem | `Mathlib/ModelTheory/Arithmetic/Presburger/Semilinear/Defs.lean`, line 145 | `prop:semilinear-basic` | Mathlib |  |
| `IsSemilinearSet.univ` | Mathlib | theorem | `Mathlib/ModelTheory/Arithmetic/Presburger/Semilinear/Defs.lean`, line 141 | `prop:semilinear-basic` | Mathlib |  |
| `IsSemilinearSet.vadd` | Mathlib | theorem | `Mathlib/ModelTheory/Arithmetic/Presburger/Semilinear/Defs.lean`, line 183 | `prop:semilinear-basic` | Mathlib |  |
| `IsSemisimpleRing` | Mathlib | abbrev | `Mathlib/RingTheory/SimpleModule/Basic.lean`, line 79 | `def:semisimple-ring` | Mathlib |  |
| `IsSemisimpleRing.exists_algEquiv_pi_matrix_divisionRing` | Mathlib | theorem | `Mathlib/RingTheory/SimpleModule/WedderburnArtin.lean`, line 197 | `thm:wedderburn-artin` | Mathlib |  |
| `IsSemisimpleRing.exists_ringEquiv_pi_matrix_divisionRing` | Mathlib | theorem | `Mathlib/RingTheory/SimpleModule/WedderburnArtin.lean`, line 229 | `thm:wedderburn-artin` | Mathlib |  |
| `IsStationary` | Mathlib | def | `Mathlib/SetTheory/Cardinal/Cofinality/Club.lean`, line 290 | `def:club-stationary` | Mathlib |  |
| `IsStationary.isCofinal` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Club.lean`, line 311 | `prop:stationary-basics` | Mathlib |  |
| `IsStationary.mono` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Club.lean`, line 297 | `prop:stationary-basics` | Mathlib |  |
| `IsStationary.of_not_isCofinal_compl` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Club.lean`, line 324 | `prop:stationary-basics` | Mathlib |  |
| `IsTopologicalGroup` | Mathlib | class | `Mathlib/Topology/Algebra/Group/Defs.lean`, line 110 | `def:topological-group` | Mathlib |  |
| `IsTopologicalGroup.completeSpace_rightUniformSpace_iff_leftUniformSpace` | Mathlib | lemma | `Mathlib/Topology/Algebra/IsUniformGroup/Basic.lean`, line 374 | `def:raikov-weil-complete` | Mathlib |  |
| `IsTopologicalGroup.continuous_conj` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Basic.lean`, line 195 | `prop:translations`, `thm:identity-neighbourhoods` | Mathlib |  |
| `IsTopologicalGroup.exist_openNormalSubgroup_sub_clopen_nhds_of_one` | Mathlib | theorem | `Mathlib/Topology/Algebra/ClopenNhdofOne.lean`, line 34 | `thm:van-dantzig` | Mathlib |  |
| `IsTopologicalGroup.exist_openSubgroup_sub_clopen_nhds_of_one` | Mathlib | theorem | `Mathlib/Topology/Algebra/OpenSubgroup.lean`, line 610 | `thm:van-dantzig` | Mathlib |  |
| `IsTopologicalGroup.ext` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Neighborhood.lean`, line 203 | `thm:identity-neighbourhoods` | Mathlib |  |
| `IsTopologicalGroup.isOpenMap_iff_nhds_one` | Mathlib | lemma | `Mathlib/Topology/Algebra/Group/Neighborhood.lean`, line 149 | `prop:continuous-homomorphisms`, `prop:strict-morphisms` | Mathlib |  |
| `IsTopologicalGroup.leftUniformSpace` | Mathlib | def | `Mathlib/Topology/Algebra/IsUniformGroup/Defs.lean`, line 670 | `def:group-uniformities` | Mathlib |  |
| `IsTopologicalGroup.regularSpace` | Mathlib | instance | `Mathlib/Topology/Algebra/Group/Pointwise.lean`, line 401 | `prop:separation-axioms` | Mathlib |  |
| `IsTopologicalGroup.rightUniformSpace` | Mathlib | def | `Mathlib/Topology/Algebra/IsUniformGroup/Defs.lean`, line 627 | `def:group-uniformities`, `thm:groups-completely-regular` | Mathlib |  |
| `IsTopologicalGroup.t2Space_iff_one_closed` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Pointwise.lean`, line 423 | `prop:separation-axioms` | Mathlib |  |
| `IsTopologicalGroup.t2Space_of_one_sep` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Pointwise.lean`, line 428 | `prop:separation-axioms` | Mathlib |  |
| `IsUniformAddGroup` | Mathlib | class | `Mathlib/Topology/Algebra/IsUniformGroup/Defs.lean`, line 204 | `def:uniform-group` | Mathlib |  |
| `IsUniformGroup` | Mathlib | class | `Mathlib/Topology/Algebra/IsUniformGroup/Defs.lean`, line 189 | `def:uniform-group` | Mathlib |  |
| `IsUniformGroup.isLeftUniformGroup` | Mathlib | instance | `Mathlib/Topology/Algebra/IsUniformGroup/Defs.lean`, line 404 | `prop:uniform-groups` | Mathlib |  |
| `IsUniformGroup.isRightUniformGroup` | Mathlib | instance | `Mathlib/Topology/Algebra/IsUniformGroup/Defs.lean`, line 395 | `prop:uniform-groups` | Mathlib |  |
| `IsUniformGroup.isTopologicalGroup` | Mathlib | instance | `Mathlib/Topology/Algebra/IsUniformGroup/Defs.lean`, line 363 | `prop:uniform-groups` | Mathlib |  |
| `IsUniformGroup.mk'` | Mathlib | theorem | `Mathlib/Topology/Algebra/IsUniformGroup/Defs.lean`, line 210 | `prop:uniform-groups` | Mathlib |  |
| `IsUniformGroup.of_compactSpace` | Mathlib | instance | `Mathlib/Topology/Algebra/IsUniformGroup/Basic.lean`, line 274 | `prop:uniform-groups`, `prop:uniformities-properties` | Mathlib |  |
| `IsUniformGroup.of_left_right` | Mathlib | theorem | `Mathlib/Topology/Algebra/IsUniformGroup/Defs.lean`, line 481 | `prop:uniform-groups` | Mathlib |  |
| `IsUniformGroup.rightUniformSpace_eq` | Mathlib | theorem | `Mathlib/Topology/Algebra/IsUniformGroup/Defs.lean`, line 731 | `prop:uniform-groups` | Mathlib |  |
| `IsUniformGroup.uniformContinuous_iff_isOpen_ker` | Mathlib | theorem | `Mathlib/Topology/Algebra/IsUniformGroup/Defs.lean`, line 573 | `cor:uniform-homomorphisms` | Mathlib |  |
| `IsWellOrder` | Mathlib | class | `Mathlib/Order/RelClasses.lean`, line 272 | `def:well-order` | Mathlib |  |
| `Language` | Mathlib | def | `Mathlib/Computability/Language.lean`, line 67 | `def:formal-language` | Mathlib |  |
| `Language.IsContextFree` | Mathlib | def | `Mathlib/Computability/ContextFreeGrammar.lean`, line 251 | `def:context-free-grammar` | Mathlib |  |
| `Language.IsRegular` | Mathlib | def | `Mathlib/Computability/DFA.lean`, line 346 | `def:regular-language` | Mathlib |  |
| `Language.IsRegular.add` | Mathlib | theorem | `Mathlib/Computability/DFA.lean`, line 381 | `prop:regular-language-closure` | Mathlib |  |
| `Language.IsRegular.inf` | Mathlib | theorem | `Mathlib/Computability/DFA.lean`, line 388 | `prop:regular-language-closure` | Mathlib |  |
| `Language.IsRegular_compl` | Mathlib | theorem | `Mathlib/Computability/DFA.lean`, line 377 | `prop:regular-language-closure` | Mathlib |  |
| `Language.accepts_toDFA` | Mathlib | theorem | `Mathlib/Computability/MyhillNerode.lean`, line 90 | `thm:myhill-nerode` | Mathlib |  |
| `Language.add_def` | Mathlib | theorem | `Mathlib/Computability/Language.lean`, line 108 | `def:formal-language` | Mathlib |  |
| `Language.iSup_mul` | Mathlib | theorem | `Mathlib/Computability/Language.lean`, line 228 | `prop:language-operations` | Mathlib |  |
| `Language.instSemiring` | Mathlib | instance | `Mathlib/Computability/Language.lean`, line 163 | `prop:language-operations` | Mathlib |  |
| `Language.isContextFree_reverse` | Mathlib | theorem | `Mathlib/Computability/ContextFreeGrammar.lean`, line 364 | `thm:context-free-reversal` | Mathlib |  |
| `Language.isRegular_iff` | Mathlib | theorem | `Mathlib/Computability/DFA.lean`, line 363 | `def:regular-language`, `thm:subset-construction` | Mathlib |  |
| `Language.isRegular_iff_finite_range_leftQuotient` | Mathlib | theorem | `Mathlib/Computability/MyhillNerode.lean`, line 105 | `thm:myhill-nerode` | Mathlib |  |
| `Language.isRegular_reverse_iff` | Mathlib | theorem | `Mathlib/Computability/NFA.lean`, line 412 | `prop:regular-reversal` | Mathlib |  |
| `Language.kstar_def` | Mathlib | lemma | `Mathlib/Computability/Language.lean`, line 121 | `def:formal-language` | Mathlib |  |
| `Language.kstar_def_nonempty` | Mathlib | theorem | `Mathlib/Computability/Language.lean`, line 212 | `prop:language-operations` | Mathlib |  |
| `Language.kstar_eq_iSup_pow` | Mathlib | theorem | `Mathlib/Computability/Language.lean`, line 265 | `prop:language-operations` | Mathlib |  |
| `Language.le_iff` | Mathlib | theorem | `Mathlib/Computability/Language.lean`, line 216 | `prop:language-operations` | Mathlib |  |
| `Language.leftQuotient` | Mathlib | def | `Mathlib/Computability/MyhillNerode.lean`, line 36 | `def:left-quotient` | Mathlib |  |
| `Language.leftQuotient_accepts` | Mathlib | theorem | `Mathlib/Computability/MyhillNerode.lean`, line 56 | `cor:minimal-automaton` | Mathlib |  |
| `Language.leftQuotient_accepts_apply` | Mathlib | theorem | `Mathlib/Computability/MyhillNerode.lean`, line 51 | `thm:myhill-nerode` | Mathlib |  |
| `Language.map` | Mathlib | def | `Mathlib/Computability/Language.lean`, line 185 | `def:formal-language`, `prop:language-operations` | Mathlib |  |
| `Language.map_kstar` | Mathlib | theorem | `Mathlib/Computability/Language.lean`, line 271 | `prop:language-operations` | Mathlib |  |
| `Language.mem_kstar_iff_exists_nonempty` | Mathlib | lemma | `Mathlib/Computability/Language.lean`, line 201 | `prop:language-operations` | Mathlib |  |
| `Language.mem_pow` | Mathlib | theorem | `Mathlib/Computability/Language.lean`, line 252 | `prop:language-operations` | Mathlib |  |
| `Language.mul_def` | Mathlib | theorem | `Mathlib/Computability/Language.lean`, line 114 | `def:formal-language` | Mathlib |  |
| `Language.mul_iSup` | Mathlib | theorem | `Mathlib/Computability/Language.lean`, line 232 | `prop:language-operations` | Mathlib |  |
| `Language.mul_self_kstar_comm` | Mathlib | theorem | `Mathlib/Computability/Language.lean`, line 276 | `prop:language-operations` | Mathlib |  |
| `Language.one_add_kstar_mul_self_eq_kstar` | Mathlib | theorem | `Mathlib/Computability/Language.lean`, line 285 | `prop:language-operations` | Mathlib |  |
| `Language.one_add_self_mul_kstar_eq_kstar` | Mathlib | theorem | `Mathlib/Computability/Language.lean`, line 280 | `prop:language-operations` | Mathlib |  |
| `Language.one_def` | Mathlib | theorem | `Mathlib/Computability/Language.lean`, line 105 | `def:formal-language` | Mathlib |  |
| `Language.reverse` | Mathlib | def | `Mathlib/Computability/Language.lean`, line 335 | `def:formal-language` | Mathlib |  |
| `Language.reverse_iInf` | Mathlib | lemma | `Mathlib/Computability/Language.lean`, line 383 | `prop:language-operations` | Mathlib |  |
| `Language.reverse_iSup` | Mathlib | lemma | `Mathlib/Computability/Language.lean`, line 379 | `prop:language-operations` | Mathlib |  |
| `Language.reverse_kstar` | Mathlib | lemma | `Mathlib/Computability/Language.lean`, line 402 | `prop:language-operations` | Mathlib |  |
| `Language.reverse_mul` | Mathlib | lemma | `Mathlib/Computability/Language.lean`, line 373 | `prop:language-operations` | Mathlib |  |
| `Language.reverse_reverse` | Mathlib | lemma | `Mathlib/Computability/Language.lean`, line 366 | `prop:language-operations` | Mathlib |  |
| `Language.self_eq_mul_add_iff` | Mathlib | theorem | `Mathlib/Computability/Language.lean`, line 307 | `thm:arden-lemma` | Mathlib |  |
| `Language.toDFA` | Mathlib | def | `Mathlib/Computability/MyhillNerode.lean`, line 68 | `cor:minimal-automaton`, `thm:myhill-nerode` | Mathlib |  |
| `Language.zero_def` | Mathlib | theorem | `Mathlib/Computability/Language.lean`, line 102 | `def:formal-language` | Mathlib |  |
| `LinearEquiv.continuous_symm` | Mathlib | theorem | `Mathlib/Analysis/Normed/Operator/Banach.lean`, line 320 | `cor:inverse-mapping` | Mathlib |  |
| `LinearEquiv.toContinuousLinearEquiv` | Mathlib | def | `Mathlib/Topology/Algebra/Module/FiniteDimension.lean`, line 372 | `thm:finite-dimensional-norms` | Mathlib |  |
| `LinearMap.IsWeak.continuous_iff` | Mathlib | lemma | `Mathlib/Topology/Algebra/Module/IsWeak.lean`, line 102 | `prop:weak-topology` | Mathlib |  |
| `LinearMap.IsWeak.tendsto_iff_forall_eval_tendsto` | Mathlib | theorem | `Mathlib/Topology/Algebra/Module/IsWeak.lean`, line 118 | `prop:weak-topology` | Mathlib |  |
| `LinearMap.SeparatingLeft` | Mathlib | def | `Mathlib/LinearAlgebra/SesquilinearForm/Basic.lean`, line 527 | `def:dual-pair` | Mathlib |  |
| `LinearMap.SeparatingRight` | Mathlib | def | `Mathlib/LinearAlgebra/SesquilinearForm/Basic.lean`, line 542 | `def:dual-pair` | Mathlib |  |
| `LinearMap.clmOfExistsBoundedImage` | Mathlib | def | `Mathlib/Analysis/LocallyConvex/ContinuousOfBounded.lean`, line 43 | `prop:bounded-continuity` | Mathlib |  |
| `LinearMap.continuous_of_finiteDimensional` | Mathlib | theorem | `Mathlib/Topology/Algebra/Module/FiniteDimension.lean`, line 288 | `thm:finite-dimensional-norms` | Mathlib |  |
| `LinearMap.continuous_of_isClosed_graph` | Mathlib | theorem | `Mathlib/Analysis/Normed/Operator/Banach.lean`, line 544 | `thm:closed-graph` | Mathlib |  |
| `LinearMap.continuous_of_locally_bounded` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/ContinuousOfBounded.lean`, line 125 | `prop:bounded-continuity` | Mathlib |  |
| `LinearMap.dualEmbedding_injective_of_separatingRight` | Mathlib | lemma | `Mathlib/Analysis/LocallyConvex/WeakDual.lean`, line 89 | `thm:weak-dual-representation` | Mathlib |  |
| `LinearMap.dualEmbedding_surjective` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/WeakDual.lean`, line 184 | `thm:weak-dual-representation` | Mathlib |  |
| `LinearMap.hasBasis_weakBilin` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/WeakDual.lean`, line 221 | `prop:weak-topology` | Mathlib |  |
| `LinearMap.index` | Mathlib | def | `Mathlib/Algebra/Module/LinearMap/Index.lean`, line 38 | `def:fredholm-operator` | Mathlib |  |
| `LinearMap.index_comp` | Mathlib | lemma | `Mathlib/Algebra/Module/LinearMap/Index.lean`, line 112 | `thm:index-product` | Mathlib |  |
| `LinearMap.index_of_bijective` | Mathlib | lemma | `Mathlib/Algebra/Module/LinearMap/Index.lean`, line 78 | `prop:invertible-fredholm` | Mathlib |  |
| `LinearMap.mem_span_iff_bound` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/WeakDual.lean`, line 161 | `lem:span-functionals` | Mathlib |  |
| `LinearMap.polar` | Mathlib | def | `Mathlib/Analysis/LocallyConvex/Polar.lean`, line 55 | `def:polar` | Mathlib |  |
| `LinearMap.polar_AbsConvex` | Mathlib | theorem | `Mathlib/Analysis/Normed/Module/Dual.lean`, line 151 | `prop:polar-properties` | Mathlib |  |
| `LinearMap.polar_antitone` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/Polar.lean`, line 101 | `prop:polar-properties` | Mathlib |  |
| `LinearMap.polar_empty` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/Polar.lean`, line 105 | `prop:polar-properties` | Mathlib |  |
| `LinearMap.polar_iUnion` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/Polar.lean`, line 94 | `prop:polar-properties` | Mathlib |  |
| `LinearMap.polar_isClosed` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/Polar.lean`, line 68 | `prop:polar-properties` | Mathlib |  |
| `LinearMap.polar_subMulAction` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/Polar.lean`, line 157 | `prop:polar-properties` | Mathlib |  |
| `LinearMap.polar_univ` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/Polar.lean`, line 145 | `prop:polar-properties` | Mathlib |  |
| `LinearMap.polar_zero` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/Polar.lean`, line 116 | `prop:polar-properties` | Mathlib |  |
| `LinearMap.rightDualEquiv` | Mathlib | def | `Mathlib/Analysis/LocallyConvex/WeakDual.lean`, line 194 | `thm:weak-dual-representation` | Mathlib |  |
| `LinearMap.subset_bipolar` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/Polar.lean`, line 120 | `prop:polar-properties` | Mathlib |  |
| `LinearMap.tripolar_eq_polar` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/Polar.lean`, line 125 | `prop:polar-properties` | Mathlib |  |
| `LinearMap.weakBilin_withSeminorms` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/WeakDual.lean`, line 215 | `prop:weak-topology` | Mathlib |  |
| `LinearMap.zero_mem_polar` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/Polar.lean`, line 75 | `prop:polar-properties` | Mathlib |  |
| `Lists` | Mathlib | def | `Mathlib/SetTheory/Lists.lean`, line 69 | `def:hereditarily-finite-list` | Mathlib |  |
| `Lists'.mem_def` | Mathlib | theorem | `Mathlib/SetTheory/Lists.lean`, line 147 | `prop:hereditarily-finite-lists` | Mathlib |  |
| `Lists'.mem_equiv_left` | Mathlib | theorem | `Mathlib/SetTheory/Lists.lean`, line 400 | `prop:hereditarily-finite-lists` | Mathlib |  |
| `Lists'.mem_of_subset` | Mathlib | theorem | `Mathlib/SetTheory/Lists.lean`, line 404 | `prop:hereditarily-finite-lists` | Mathlib |  |
| `Lists'.subset_def` | Mathlib | theorem | `Mathlib/SetTheory/Lists.lean`, line 190 | `prop:hereditarily-finite-lists` | Mathlib |  |
| `Lists.Equiv.antisymm_iff` | Mathlib | theorem | `Mathlib/SetTheory/Lists.lean`, line 274 | `prop:hereditarily-finite-lists` | Mathlib |  |
| `Lists.Equiv.symm` | Mathlib | theorem | `Mathlib/SetTheory/Lists.lean`, line 286 | `prop:hereditarily-finite-lists` | Mathlib |  |
| `Lists.Equiv.trans` | Mathlib | theorem | `Mathlib/SetTheory/Lists.lean`, line 289 | `prop:hereditarily-finite-lists` | Mathlib |  |
| `Lists.equiv_atom` | Mathlib | theorem | `Mathlib/SetTheory/Lists.lean`, line 282 | `prop:hereditarily-finite-lists` | Mathlib |  |
| `Lists.instSetoidLists` | Mathlib | instance | `Mathlib/SetTheory/Lists.lean`, line 315 | `def:hereditarily-finite-list` | Mathlib |  |
| `Lists.mem` | Mathlib | def | `Mathlib/SetTheory/Lists.lean`, line 263 | `def:hereditarily-finite-list` | Mathlib |  |
| `Lists.ofList` | Mathlib | def | `Mathlib/SetTheory/Lists.lean`, line 223 | `def:hereditarily-finite-list` | Mathlib |  |
| `LocallyCompactSpace` | Mathlib | class | `Mathlib/Topology/Defs/Filter.lean`, line 327 | `def:locally-compact-group` | Mathlib |  |
| `LocallyConvexSpace` | Mathlib | class | `Mathlib/Topology/Algebra/Module/LocallyConvex.lean`, line 50 | `def:locally-convex-space` | Mathlib |  |
| `LocallyConvexSpace.toPolynormableSpace` | Mathlib | instance | `Mathlib/Analysis/LocallyConvex/AbsConvexOpen.lean`, line 136 | `thm:locally-convex-seminorms` | Mathlib |  |
| `LowerSemicontinuous` | Mathlib | abbrev | `Mathlib/Topology/Semicontinuity/Defs.lean`, line 292 | `def:barrelled-space` | Mathlib |  |
| `LowerSemicontinuous.isClosed_preimage` | Mathlib | theorem | `Mathlib/Topology/Semicontinuity/Basic.lean`, line 237 | `prop:barrels` | Mathlib |  |
| `ManyOneDegree` | Mathlib | def | `Mathlib/Computability/Reduce.lean`, line 306 | `def:many-one-degree` | Mathlib |  |
| `ManyOneDegree.add_le` | Mathlib | theorem | `Mathlib/Computability/Reduce.lean`, line 415 | `thm:many-one-semilattice` | Mathlib |  |
| `ManyOneDegree.add_of` | Mathlib | theorem | `Mathlib/Computability/Reduce.lean`, line 405 | `def:many-one-join`, `thm:many-one-semilattice` | Mathlib |  |
| `ManyOneDegree.instAdd` | Mathlib | instance | `Mathlib/Computability/Reduce.lean`, line 392 | `def:many-one-join` | Mathlib |  |
| `ManyOneDegree.instLE` | Mathlib | instance | `Mathlib/Computability/Reduce.lean`, line 362 | `def:many-one-degree` | Mathlib |  |
| `ManyOneDegree.instPartialOrder` | Mathlib | instance | `Mathlib/Computability/Reduce.lean`, line 386 | `thm:many-one-semilattice` | Mathlib |  |
| `ManyOneDegree.instSemilatticeSup` | Mathlib | instance | `Mathlib/Computability/Reduce.lean`, line 429 | `thm:many-one-semilattice` | Mathlib |  |
| `ManyOneDegree.le_add_left` | Mathlib | theorem | `Mathlib/Computability/Reduce.lean`, line 422 | `thm:many-one-semilattice` | Mathlib |  |
| `ManyOneDegree.le_add_right` | Mathlib | theorem | `Mathlib/Computability/Reduce.lean`, line 426 | `thm:many-one-semilattice` | Mathlib |  |
| `ManyOneDegree.of` | Mathlib | def | `Mathlib/Computability/Reduce.lean`, line 313 | `def:many-one-degree` | Mathlib |  |
| `ManyOneDegree.of_eq_of` | Mathlib | theorem | `Mathlib/Computability/Reduce.lean`, line 352 | `thm:many-one-semilattice` | Mathlib |  |
| `ManyOneDegree.of_le_of` | Mathlib | theorem | `Mathlib/Computability/Reduce.lean`, line 368 | `thm:many-one-semilattice` | Mathlib |  |
| `ManyOneEquiv` | Mathlib | def | `Mathlib/Computability/Reduce.lean`, line 131 | `def:many-one-reducibility` | Mathlib |  |
| `ManyOneEquiv.le_congr_left` | Mathlib | theorem | `Mathlib/Computability/Reduce.lean`, line 203 | `prop:many-one-preorder` | Mathlib |  |
| `ManyOneEquiv.le_congr_right` | Mathlib | theorem | `Mathlib/Computability/Reduce.lean`, line 207 | `prop:many-one-preorder` | Mathlib |  |
| `ManyOneEquiv.of_equiv` | Mathlib | theorem | `Mathlib/Computability/Reduce.lean`, line 199 | `prop:many-one-bijection` | Mathlib |  |
| `ManyOneReducible` | Mathlib | def | `Mathlib/Computability/Reduce.lean`, line 41 | `def:many-one-reducibility` | Mathlib |  |
| `ManyOneReducible.trans` | Mathlib | theorem | `Mathlib/Computability/Reduce.lean`, line 56 | `prop:many-one-preorder` | Mathlib |  |
| `MapClusterPt` | Mathlib | def | `Mathlib/Topology/Defs/Filter.lean`, line 284 | `def:cluster-point` | Mathlib |  |
| `Matrix.GeneralLinearGroup` | Mathlib | abbrev | `Mathlib/LinearAlgebra/Matrix/GeneralLinearGroup/Defs.lean`, line 43 | `def:matrix-groups` | Mathlib |  |
| `Matrix.GeneralLinearGroup.continuous_det` | Mathlib | lemma | `Mathlib/Topology/Algebra/Group/Matrix.lean`, line 61 | `prop:general-linear-groups` | Mathlib |  |
| `Matrix.SpecialLinearGroup` | Mathlib | def | `Mathlib/LinearAlgebra/Matrix/SpecialLinearGroup.lean`, line 71 | `def:matrix-groups` | Mathlib |  |
| `Matrix.SpecialLinearGroup.isClosedEmbedding_toGL` | Mathlib | lemma | `Mathlib/Topology/Algebra/Group/Matrix.lean`, line 165 | `prop:special-linear-groups` | Mathlib |  |
| `Matrix.SpecialLinearGroup.isClosedEmbedding_val` | Mathlib | lemma | `Mathlib/Topology/Algebra/Group/Matrix.lean`, line 118 | `prop:special-linear-groups` | Mathlib |  |
| `Matrix.SpecialLinearGroup.isEmbedding_toGL` | Mathlib | lemma | `Mathlib/Topology/Algebra/Group/Matrix.lean`, line 155 | `prop:special-linear-groups` | Mathlib |  |
| `Matrix.SpecialLinearGroup.isTopologicalGroup` | Mathlib | instance | `Mathlib/Topology/Algebra/Group/Matrix.lean`, line 129 | `prop:special-linear-groups` | Mathlib |  |
| `Measurable` | Mathlib | def | `Mathlib/MeasureTheory/MeasurableSpace/Defs.lean`, line 492 | `def:borel-sets` | Mathlib |  |
| `Measurable.exists_continuous` | Mathlib | theorem | `Mathlib/MeasureTheory/Constructions/Polish/Basic.lean`, line 332 | `thm:borel-continuous` | Mathlib |  |
| `Measurable.measurableEmbedding` | Mathlib | theorem | `Mathlib/MeasureTheory/Constructions/Polish/Basic.lean`, line 882 | `thm:lusin-souslin` | Mathlib |  |
| `MeasurableEmbedding.schroederBernstein` | Mathlib | def | `Mathlib/MeasureTheory/MeasurableSpace/Embedding.lean`, line 727 | `thm:borel-schroeder-bernstein` | Mathlib |  |
| `MeasurableEquiv` | Mathlib | structure | `Mathlib/MeasureTheory/MeasurableSpace/Embedding.lean`, line 180 | `def:borel-sets` | Mathlib |  |
| `MeasurableSet.analyticSet` | Mathlib | theorem | `Mathlib/MeasureTheory/Constructions/Polish/Basic.lean`, line 318 | `prop:analytic-closure`, `thm:souslin` | Mathlib |  |
| `MeasurableSet.analyticSet_image` | Mathlib | theorem | `Mathlib/MeasureTheory/Constructions/Polish/Basic.lean`, line 354 | `def:analytic` | Mathlib |  |
| `MeasurableSet.baireMeasurableSet` | Mathlib | theorem | `Mathlib/Topology/Baire/BaireMeasurable.lean`, line 98 | `prop:baire-property` | Mathlib |  |
| `MeasurableSet.image_of_continuousOn_injOn` | Mathlib | theorem | `Mathlib/MeasureTheory/Constructions/Polish/Basic.lean`, line 821 | `thm:lusin-souslin` | Mathlib |  |
| `MeasurableSet.image_of_measurable_injOn` | Mathlib | theorem | `Mathlib/MeasureTheory/Constructions/Polish/Basic.lean`, line 835 | `thm:lusin-souslin` | Mathlib |  |
| `MeasurableSet.isClopenable` | Mathlib | theorem | `Mathlib/MeasureTheory/Constructions/Polish/Basic.lean`, line 309 | `thm:clopen-topology` | Mathlib |  |
| `MeasurableSet.isClopenable'` | Mathlib | theorem | `Mathlib/MeasureTheory/Constructions/Polish/Basic.lean`, line 1100 | `thm:clopen-topology` | Mathlib |  |
| `MeasurableSet.residualEq_isOpen` | Mathlib | theorem | `Mathlib/Topology/Baire/BaireMeasurable.lean`, line 158 | `prop:baire-property` | Mathlib |  |
| `MeasurableSet.standardBorel` | Mathlib | theorem | `Mathlib/MeasureTheory/Constructions/Polish/Basic.lean`, line 1110 | `cor:borel-subspace-standard` | Mathlib |  |
| `MeasurableSpace.CountablyGenerated` | Mathlib | class | `Mathlib/MeasureTheory/MeasurableSpace/CountablyGenerated.lean`, line 56 | `def:countably-generated` | Mathlib |  |
| `MeasurableSpace.CountablySeparated` | Mathlib | class | `Mathlib/MeasureTheory/MeasurableSpace/CountablyGenerated.lean`, line 321 | `def:countably-generated` | Mathlib |  |
| `MeasurableSpace.SeparatesPoints` | Mathlib | class | `Mathlib/MeasureTheory/MeasurableSpace/CountablyGenerated.lean`, line 273 | `def:countably-generated` | Mathlib |  |
| `MeasurableSpace.countableGeneratingSet` | Mathlib | def | `Mathlib/MeasureTheory/MeasurableSpace/CountablyGenerated.lean`, line 64 | `def:countably-generated` | Mathlib |  |
| `MeasurableSpace.countablySeparated_of_separatesPoints` | Mathlib | instance | `Mathlib/MeasureTheory/MeasurableSpace/CountablyGenerated.lean`, line 382 | `prop:countably-generated` | Mathlib |  |
| `MeasurableSpace.exists_countablyGenerated_le_of_countablySeparated` | Mathlib | theorem | `Mathlib/MeasureTheory/MeasurableSpace/CountablyGenerated.lean`, line 394 | `prop:countably-generated` | Mathlib |  |
| `MeasurableSpace.measurableEquiv_nat_bool_of_countablyGenerated` | Mathlib | theorem | `Mathlib/MeasureTheory/MeasurableSpace/CountablyGenerated.lean`, line 433 | `prop:countably-generated-cantor` | Mathlib |  |
| `MeasurableSpace.measurable_injection_nat_bool_of_countablySeparated` | Mathlib | theorem | `Mathlib/MeasureTheory/MeasurableSpace/CountablyGenerated.lean`, line 450 | `prop:countably-generated` | Mathlib |  |
| `MeasurableSpace.separatesPoints_of_measurableSingletonClass` | Mathlib | instance | `Mathlib/MeasureTheory/MeasurableSpace/CountablyGenerated.lean`, line 356 | `prop:countably-generated` | Mathlib |  |
| `MeasurableSpace.separating_of_generateFrom` | Mathlib | theorem | `Mathlib/MeasureTheory/MeasurableSpace/CountablyGenerated.lean`, line 292 | `prop:countably-generated` | Mathlib |  |
| `MeasureTheory.AnalyticSet` | Mathlib | def | `Mathlib/MeasureTheory/Constructions/Polish/Basic.lean`, line 187 | `def:analytic` | Mathlib |  |
| `MeasureTheory.AnalyticSet.iInter` | Mathlib | theorem | `Mathlib/MeasureTheory/Constructions/Polish/Basic.lean`, line 245 | `prop:analytic-closure` | Mathlib |  |
| `MeasureTheory.AnalyticSet.iUnion` | Mathlib | theorem | `Mathlib/MeasureTheory/Constructions/Polish/Basic.lean`, line 286 | `prop:analytic-closure` | Mathlib |  |
| `MeasureTheory.AnalyticSet.image_of_continuous` | Mathlib | theorem | `Mathlib/MeasureTheory/Constructions/Polish/Basic.lean`, line 240 | `prop:analytic-closure` | Mathlib |  |
| `MeasureTheory.AnalyticSet.image_of_continuousOn` | Mathlib | theorem | `Mathlib/MeasureTheory/Constructions/Polish/Basic.lean`, line 230 | `prop:analytic-closure` | Mathlib |  |
| `MeasureTheory.AnalyticSet.measurableSet_of_compl` | Mathlib | theorem | `Mathlib/MeasureTheory/Constructions/Polish/Basic.lean`, line 526 | `thm:souslin` | Mathlib |  |
| `MeasureTheory.AnalyticSet.measurablySeparable` | Mathlib | theorem | `Mathlib/MeasureTheory/Constructions/Polish/Basic.lean`, line 514 | `thm:lusin-separation` | Mathlib |  |
| `MeasureTheory.AnalyticSet.preimage` | Mathlib | lemma | `Mathlib/MeasureTheory/Constructions/Polish/Basic.lean`, line 367 | `prop:analytic-closure` | Mathlib |  |
| `MeasureTheory.MeasurablySeparable` | Mathlib | def | `Mathlib/MeasureTheory/Constructions/Polish/Basic.lean`, line 381 | `thm:lusin-separation` | Mathlib |  |
| `MeasureTheory.Measure.div_mem_nhds_one_of_haar_pos` | Mathlib | theorem | `Mathlib/MeasureTheory/Measure/Haar/Basic.lean`, line 640 | `thm:positive-haar-measure` | Mathlib |  |
| `MeasureTheory.Measure.div_mem_nhds_one_of_haar_pos_ne_top` | Mathlib | theorem | `Mathlib/MeasureTheory/Measure/Haar/Basic.lean`, line 626 | `thm:positive-haar-measure` | Mathlib |  |
| `MeasureTheory.Measure.haarMeasure` | Mathlib | def | `Mathlib/MeasureTheory/Measure/Haar/Basic.lean`, line 522 | `thm:haar`, `thm:haar-integral` | Mathlib |  |
| `MeasureTheory.Measure.haarMeasure_unique` | Mathlib | theorem | `Mathlib/MeasureTheory/Measure/Haar/Basic.lean`, line 670 | `thm:haar` | Mathlib |  |
| `MeasureTheory.Measure.isHaarMeasure_haarMeasure` | Mathlib | instance | `Mathlib/MeasureTheory/Measure/Haar/Basic.lean`, line 574 | `thm:haar`, `thm:haar-integral` | Mathlib |  |
| `MeasureTheory.Measure.isMulLeftInvariant_eq_smul_of_regular` | Mathlib | lemma | `Mathlib/MeasureTheory/Measure/Haar/Unique.lean`, line 908 | `thm:haar-integral` | Mathlib |  |
| `MeasureTheory.Measure.regular_haarMeasure` | Mathlib | instance | `Mathlib/MeasureTheory/Measure/Haar/Basic.lean`, line 552 | `thm:haar-integral` | Mathlib |  |
| `MeasureTheory.Measure.sigmaFinite_haarMeasure` | Mathlib | instance | `Mathlib/MeasureTheory/Measure/Haar/Basic.lean`, line 565 | `thm:haar` | Mathlib |  |
| `MeasureTheory.analyticSet_iff_exists_polishSpace_range` | Mathlib | theorem | `Mathlib/MeasureTheory/Constructions/Polish/Basic.lean`, line 213 | `def:analytic` | Mathlib |  |
| `MeasureTheory.borel_eq_borel_of_le` | Mathlib | theorem | `Mathlib/MeasureTheory/Constructions/Polish/Basic.lean`, line 891 | `thm:borel-continuous`, `thm:clopen-topology` | Mathlib |  |
| `MeasureTheory.embeddingReal` | Mathlib | def | `Mathlib/MeasureTheory/Constructions/Polish/EmbeddingReal.lean`, line 67 | `cor:standard-borel-real` | Mathlib |  |
| `MeasureTheory.exists_measurableEmbedding_real` | Mathlib | theorem | `Mathlib/MeasureTheory/Constructions/Polish/EmbeddingReal.lean`, line 61 | `cor:standard-borel-real` | Mathlib |  |
| `MeasureTheory.exists_subset_real_measurableEquiv` | Mathlib | theorem | `Mathlib/MeasureTheory/Constructions/Polish/EmbeddingReal.lean`, line 46 | `cor:standard-borel-real` | Mathlib |  |
| `MeasureTheory.isClopenable_iff_measurableSet` | Mathlib | theorem | `Mathlib/MeasureTheory/Constructions/Polish/Basic.lean`, line 903 | `cor:clopenable-borel` | Mathlib |  |
| `MeasureTheory.measurableEmbedding_embeddingReal` | Mathlib | lemma | `Mathlib/MeasureTheory/Constructions/Polish/EmbeddingReal.lean`, line 70 | `cor:standard-borel-real` | Mathlib |  |
| `MeasureTheory.measurableSet_range_of_continuous_injective` | Mathlib | theorem | `Mathlib/MeasureTheory/Constructions/Polish/Basic.lean`, line 662 | `thm:lusin-souslin` | Mathlib |  |
| `MeasureTheory.measurablySeparable_range_of_disjoint` | Mathlib | theorem | `Mathlib/MeasureTheory/Constructions/Polish/Basic.lean`, line 401 | `thm:lusin-separation` | Mathlib |  |
| `MeasureTheory.measure_univ_of_isMulLeftInvariant` | Mathlib | theorem | `Mathlib/MeasureTheory/Group/Measure.lean`, line 674 | `thm:haar-integral` | Mathlib |  |
| `Metric.PiNatEmbed` | Mathlib | structure | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 987 | `prop:separating-embedding` | Mathlib |  |
| `Metric.PiNatEmbed.TopologicalSpace.MetrizableSpace.of_countable_separating` | Mathlib | lemma | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 1102 | `prop:separating-embedding` | Mathlib |  |
| `Metric.PiNatEmbed.continuous_toPiNat` | Mathlib | lemma | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 1047 | `prop:separating-embedding` | Mathlib |  |
| `Metric.PiNatEmbed.distDenseSeq` | Mathlib | abbrev | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 1121 | `thm:hilbert-cube` | Mathlib |  |
| `Metric.PiNatEmbed.embed` | Mathlib | def | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 1015 | `prop:separating-embedding` | Mathlib |  |
| `Metric.PiNatEmbed.embed_injective` | Mathlib | lemma | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 1017 | `prop:separating-embedding` | Mathlib |  |
| `Metric.PiNatEmbed.exists_embedding_to_hilbert_cube` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 1160 | `thm:hilbert-cube` | Mathlib |  |
| `Metric.PiNatEmbed.isHomeomorph_toPiNat` | Mathlib | lemma | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 1083 | `prop:separating-embedding` | Mathlib |  |
| `Metric.PiNatEmbed.isometry_embed` | Mathlib | lemma | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 1032 | `prop:separating-embedding` | Mathlib |  |
| `Metric.PiNatEmbed.metricSpace` | Mathlib | abbrev | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 1076 | `prop:separating-embedding` | Mathlib |  |
| `Metric.PiNatEmbed.toPiNatHomeo` | Mathlib | def | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 1094 | `prop:separating-embedding` | Mathlib |  |
| `Minimal` | Mathlib | def | `Mathlib/Order/Defs/Unbundled.lean`, line 240 | `def:chain-partial-order` | Mathlib |  |
| `Module.Dual.exists_continuous_extension_of_le_seminorm` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/HahnBanach.lean`, line 82 | `thm:locally-convex-hahn-banach` | Mathlib |  |
| `Module.Dual.exists_extension_of_le_seminorm` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/HahnBanach.lean`, line 50 | `thm:locally-convex-hahn-banach` | Mathlib |  |
| `Module.End.HasEigenvalue` | Mathlib | abbrev | `Mathlib/LinearAlgebra/Eigenspace/Basic.lean`, line 443 | `def:operator-spectrum` | Mathlib |  |
| `MonoidAlgebra.Submodule.exists_isCompl` | Mathlib | theorem | `Mathlib/RepresentationTheory/Maschke.lean`, line 163 | `thm:maschke` | Mathlib |  |
| `MonoidHom.isOpenMap_of_sigmaCompact` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/OpenMapping.lean`, line 114 | `thm:open-mapping-locally-compact` | Mathlib |  |
| `MonoidHom.isOpenQuotientMap_iff_isQuotientMap` | Mathlib | lemma | `Mathlib/Topology/Algebra/Group/Neighborhood.lean`, line 196 | `prop:quotient-homomorphisms-open` | Mathlib |  |
| `MonoidHom.isOpenQuotientMap_of_isQuotientMap` | Mathlib | lemma | `Mathlib/Topology/Algebra/Group/Neighborhood.lean`, line 169 | `prop:quotient-homomorphisms-open` | Mathlib |  |
| `MonoidHom.isStrictMap_iff_isEmbedding_kerLift` | Mathlib | lemma | `Mathlib/Topology/Maps/Strict/Group.lean`, line 42 | `prop:strict-morphisms` | Mathlib |  |
| `MonoidHom.isStrictMap_iff_isHomeomorph_quotientKerEquivRange` | Mathlib | lemma | `Mathlib/Topology/Maps/Strict/Group.lean`, line 54 | `prop:strict-morphisms` | Mathlib |  |
| `MonoidHom.isStrictMap_iff_isOpenQuotientMap_rangeRestrict` | Mathlib | lemma | `Mathlib/Topology/Maps/Strict/Group.lean`, line 76 | `prop:strict-morphisms` | Mathlib |  |
| `MonoidHom.isStrictMap_prodMap` | Mathlib | lemma | `Mathlib/Topology/Maps/Strict/Group.lean`, line 98 | `cor:strict-morphisms-products` | Mathlib |  |
| `MonoidHom.isStrictMap_prodMap_iff` | Mathlib | lemma | `Mathlib/Topology/Maps/Strict/Group.lean`, line 87 | `cor:strict-morphisms-products` | Mathlib |  |
| `MonoidHom.uniformContinuous_of_continuousAt_one` | Mathlib | theorem | `Mathlib/Topology/Algebra/IsUniformGroup/Defs.lean`, line 565 | `prop:uniformities-properties` | Mathlib |  |
| `MontelSpace` | Mathlib | class | `Mathlib/Analysis/LocallyConvex/Montel.lean`, line 46 | `def:montel-space` | Mathlib |  |
| `MontelSpace.finiteDimensional_of_normedSpace` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/Montel.lean`, line 69 | `prop:heine-borel-normed` | Mathlib |  |
| `MulAction.IsMinimal` | Mathlib | class | `Mathlib/Dynamics/Minimal.lean`, line 40 | `def:minimal`, `def:minimal-action` | Mathlib |  |
| `MulAction.IsTopologicallyTransitive` | Mathlib | class | `Mathlib/Dynamics/Transitive.lean`, line 40 | `def:minimal-action` | Mathlib |  |
| `MulAction.isMinimal_of_pretransitive` | Mathlib | instance | `Mathlib/Dynamics/Minimal.lean`, line 58 | `prop:minimal-action` | Mathlib |  |
| `MulAction.isOpenQuotientMap_quotientMk` | Mathlib | theorem | `Mathlib/Topology/Algebra/ConstMulAction.lean`, line 615 | `prop:properly-discontinuous-quotient` | Mathlib |  |
| `MulAction.isTopologicallyTransitive_iff_dense_iUnion` | Mathlib | theorem | `Mathlib/Dynamics/Transitive.lean`, line 61 | `prop:topologically-transitive` | Mathlib |  |
| `MulAction.isTopologicallyTransitive_iff_dense_iUnion_preimage` | Mathlib | theorem | `Mathlib/Dynamics/Transitive.lean`, line 74 | `prop:topologically-transitive` | Mathlib |  |
| `MulAction.isTopologicallyTransitive_iff_dense_of_preimage_invariant` | Mathlib | theorem | `Mathlib/Dynamics/Transitive.lean`, line 106 | `prop:topologically-transitive` | Mathlib |  |
| `MulAction.isTopologicallyTransitive_of_isMinimal` | Mathlib | instance | `Mathlib/Dynamics/Transitive.lean`, line 118 | `prop:topologically-transitive` | Mathlib |  |
| `MulAction.period` | Mathlib | def | `Mathlib/Dynamics/PeriodicPts/Defs.lean`, line 557 | `prop:action-period` | Mathlib |  |
| `MulAction.period_eq_minimalPeriod` | Mathlib | theorem | `Mathlib/Dynamics/PeriodicPts/Defs.lean`, line 562 | `prop:action-period` | Mathlib |  |
| `MulAction.pow_smul_eq_iff_period_dvd` | Mathlib | theorem | `Mathlib/Dynamics/PeriodicPts/Defs.lean`, line 584 | `prop:action-period` | Mathlib |  |
| `MulAction.zpow_smul_eq_iff_period_dvd` | Mathlib | theorem | `Mathlib/Dynamics/PeriodicPts/Defs.lean`, line 589 | `prop:action-period` | Mathlib |  |
| `Multiset.IsDershowitzMannaLT` | Mathlib | def | `Mathlib/Data/Multiset/DershowitzManna.lean`, line 46 | `cor:multiset-ordering` | Mathlib |  |
| `Multiset.IsDershowitzMannaLT.trans` | Mathlib | lemma | `Mathlib/Data/Multiset/DershowitzManna.lean`, line 54 | `cor:multiset-ordering` | Mathlib |  |
| `Multiset.wellFounded_isDershowitzMannaLT` | Mathlib | theorem | `Mathlib/Data/Multiset/DershowitzManna.lean`, line 165 | `cor:multiset-ordering` | Mathlib |  |
| `NFA` | Mathlib | structure | `Mathlib/Computability/NFA.lean`, line 55 | `def:nondeterministic-automaton` | Mathlib |  |
| `NFA.Path` | Mathlib | inductive | `Mathlib/Computability/NFA.lean`, line 268 | `def:nondeterministic-automaton` | Mathlib |  |
| `NFA.accepts` | Mathlib | def | `Mathlib/Computability/NFA.lean`, line 252 | `def:nondeterministic-automaton` | Mathlib |  |
| `NFA.accepts_iff_exists_path` | Mathlib | theorem | `Mathlib/Computability/NFA.lean`, line 297 | `def:nondeterministic-automaton` | Mathlib |  |
| `NFA.evalFrom` | Mathlib | def | `Mathlib/Computability/NFA.lean`, line 97 | `def:nondeterministic-automaton` | Mathlib |  |
| `NFA.evalFrom_append` | Mathlib | theorem | `Mathlib/Computability/NFA.lean`, line 117 | `prop:nondeterministic-runs` | Mathlib |  |
| `NFA.evalFrom_iUnion` | Mathlib | theorem | `Mathlib/Computability/NFA.lean`, line 131 | `prop:nondeterministic-runs` | Mathlib |  |
| `NFA.evalFrom_nil` | Mathlib | theorem | `Mathlib/Computability/NFA.lean`, line 102 | `prop:nondeterministic-runs` | Mathlib |  |
| `NFA.evalFrom_singleton` | Mathlib | theorem | `Mathlib/Computability/NFA.lean`, line 106 | `prop:nondeterministic-runs` | Mathlib |  |
| `NFA.mem_accepts_reverse` | Mathlib | theorem | `Mathlib/Computability/NFA.lean`, line 396 | `prop:regular-reversal` | Mathlib |  |
| `NFA.mem_evalFrom_iff_nonempty_path` | Mathlib | theorem | `Mathlib/Computability/NFA.lean`, line 279 | `def:nondeterministic-automaton` | Mathlib |  |
| `NFA.mem_stepSet` | Mathlib | theorem | `Mathlib/Computability/NFA.lean`, line 75 | `prop:nondeterministic-runs` | Mathlib |  |
| `NFA.pumping_lemma` | Mathlib | theorem | `Mathlib/Computability/NFA.lean`, line 316 | `cor:pumping-nondeterministic` | Mathlib |  |
| `NFA.reverse` | Mathlib | def | `Mathlib/Computability/NFA.lean`, line 363 | `prop:regular-reversal` | Mathlib |  |
| `NFA.toDFA` | Mathlib | def | `Mathlib/Computability/NFA.lean`, line 305 | `thm:subset-construction` | Mathlib |  |
| `NFA.toDFA_correct` | Mathlib | theorem | `Mathlib/Computability/NFA.lean`, line 311 | `thm:subset-construction` | Mathlib |  |
| `NFA.toεNFA_correct` | Mathlib | theorem | `Mathlib/Computability/EpsilonNFA.lean`, line 350 | `thm:subset-construction` | Mathlib |  |
| `NONote` | Mathlib | def | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 1130 | `def:ordinal-notation` | Mathlib |  |
| `NONote.cmp_compares` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 1186 | `prop:ordinal-notation-comparison` | Mathlib |  |
| `NONote.lt_wf` | Mathlib | instance | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 1172 | `thm:ordinal-notation-values` | Mathlib |  |
| `NONote.repr` | Mathlib | def | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 1150 | `def:ordinal-notation` | Mathlib |  |
| `NONote.repr_add` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 1217 | `thm:ordinal-notation-arithmetic` | Mathlib |  |
| `NONote.repr_mul` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 1231 | `thm:ordinal-notation-arithmetic` | Mathlib |  |
| `NONote.repr_opow` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 1238 | `thm:ordinal-notation-arithmetic` | Mathlib |  |
| `NONote.repr_sub` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 1224 | `thm:ordinal-notation-arithmetic` | Mathlib |  |
| `Nat.Partrec` | Mathlib | inductive | `Mathlib/Computability/Partrec.lean`, line 157 | `def:partial-recursive` | Mathlib |  |
| `Nat.Partrec'` | Mathlib | inductive | `Mathlib/Computability/PartrecBasis.lean`, line 32 | `def:partial-recursive`, `prop:search-total-functions` | Mathlib |  |
| `Nat.Partrec'.part_iff` | Mathlib | theorem | `Mathlib/Computability/PartrecBasis.lean`, line 151 | `def:partial-recursive`, `prop:search-total-functions`, `thm:partial-recursive-sequence-functions` | Mathlib |  |
| `Nat.Partrec.Code` | Mathlib | inductive | `Mathlib/Computability/PartrecCode.lean`, line 74 | `def:recursive-index` | Mathlib |  |
| `Nat.Partrec.Code.computable_recOn` | Mathlib | theorem | `Mathlib/Computability/PartrecCode.lean`, line 360 | `prop:recursion-on-indices` | Mathlib |  |
| `Nat.Partrec.Code.curry` | Mathlib | def | `Mathlib/Computability/PartrecCode.lean`, line 111 | `thm:smn` | Mathlib |  |
| `Nat.Partrec.Code.curry_inj` | Mathlib | theorem | `Mathlib/Computability/PartrecCode.lean`, line 513 | `cor:smn-parameters`, `thm:smn` | Mathlib |  |
| `Nat.Partrec.Code.encodeCode` | Mathlib | def | `Mathlib/Computability/PartrecCode.lean`, line 115 | `def:recursive-index` | Mathlib |  |
| `Nat.Partrec.Code.eval` | Mathlib | def | `Mathlib/Computability/PartrecCode.lean`, line 458 | `def:recursive-index` | Mathlib |  |
| `Nat.Partrec.Code.eval_curry` | Mathlib | theorem | `Mathlib/Computability/PartrecCode.lean`, line 501 | `cor:smn-parameters`, `thm:smn` | Mathlib |  |
| `Nat.Partrec.Code.eval_eq_rfindOpt` | Mathlib | theorem | `Mathlib/Computability/PartrecCode.lean`, line 1006 | `thm:kleene-normal-form`, `thm:universal-function` | Mathlib |  |
| `Nat.Partrec.Code.eval_part` | Mathlib | theorem | `Mathlib/Computability/PartrecCode.lean`, line 1011 | `thm:universal-function` | Mathlib |  |
| `Nat.Partrec.Code.eval_prec_succ` | Mathlib | theorem | `Mathlib/Computability/PartrecCode.lean`, line 481 | `def:recursive-index` | Mathlib |  |
| `Nat.Partrec.Code.eval_prec_zero` | Mathlib | theorem | `Mathlib/Computability/PartrecCode.lean`, line 476 | `def:recursive-index` | Mathlib |  |
| `Nat.Partrec.Code.evaln` | Mathlib | def | `Mathlib/Computability/PartrecCode.lean`, line 565 | `def:stage-evaluation` | Mathlib |  |
| `Nat.Partrec.Code.evaln_bound` | Mathlib | theorem | `Mathlib/Computability/PartrecCode.lean`, line 601 | `prop:stage-evaluation-basic` | Mathlib |  |
| `Nat.Partrec.Code.evaln_complete` | Mathlib | theorem | `Mathlib/Computability/PartrecCode.lean`, line 702 | `prop:stage-evaluation-basic` | Mathlib |  |
| `Nat.Partrec.Code.evaln_mono` | Mathlib | theorem | `Mathlib/Computability/PartrecCode.lean`, line 608 | `prop:stage-evaluation-basic` | Mathlib |  |
| `Nat.Partrec.Code.evaln_sound` | Mathlib | theorem | `Mathlib/Computability/PartrecCode.lean`, line 649 | `prop:stage-evaluation-basic` | Mathlib |  |
| `Nat.Partrec.Code.exists_code` | Mathlib | theorem | `Mathlib/Computability/PartrecCode.lean`, line 530 | `thm:index-existence`, `thm:universal-function` | Mathlib |  |
| `Nat.Partrec.Code.fixed_point` | Mathlib | theorem | `Mathlib/Computability/PartrecCode.lean`, line 1021 | `thm:recursion-theorem` | Mathlib |  |
| `Nat.Partrec.Code.fixed_point₂` | Mathlib | theorem | `Mathlib/Computability/PartrecCode.lean`, line 1039 | `thm:recursion-theorem` | Mathlib |  |
| `Nat.Partrec.Code.ofNatCode` | Mathlib | def | `Mathlib/Computability/PartrecCode.lean`, line 128 | `def:recursive-index` | Mathlib |  |
| `Nat.Partrec.Code.primrec_evaln` | Mathlib | theorem | `Mathlib/Computability/PartrecCode.lean`, line 938 | `thm:kleene-normal-form`, `thm:stage-evaluation-primitive-recursive` | Mathlib |  |
| `Nat.Partrec.Code.primrec_recOn` | Mathlib | theorem | `Mathlib/Computability/PartrecCode.lean`, line 332 | `prop:recursion-on-indices` | Mathlib |  |
| `Nat.Partrec.Code.primrec_recOn'` | Mathlib | theorem | `Mathlib/Computability/PartrecCode.lean`, line 250 | `prop:recursion-on-indices` | Mathlib |  |
| `Nat.Partrec.Code.primrec₂_curry` | Mathlib | theorem | `Mathlib/Computability/PartrecCode.lean`, line 509 | `cor:smn-parameters`, `thm:smn` | Mathlib |  |
| `Nat.Partrec.Code.smn` | Mathlib | theorem | `Mathlib/Computability/PartrecCode.lean`, line 523 | `thm:smn` | Mathlib |  |
| `Nat.Partrec.merge'` | Mathlib | theorem | `Mathlib/Computability/RE.lean`, line 30 | `prop:merging-partial-functions` | Mathlib |  |
| `Nat.Partrec.recursiveIn` | Mathlib | lemma | `Mathlib/Computability/RecursiveIn.lean`, line 144 | `prop:recursive-in-basic` | Mathlib |  |
| `Nat.Primrec` | Mathlib | inductive | `Mathlib/Computability/Primrec/Basic.lean`, line 57 | `prop:primitive-recursive-unary` | Mathlib |  |
| `Nat.Primrec'` | Mathlib | inductive | `Mathlib/Computability/Primrec/List.lean`, line 617 | `def:primitive-recursive` | Mathlib |  |
| `Nat.Primrec'.add` | Mathlib | theorem | `Mathlib/Computability/Primrec/List.lean`, line 694 | `prop:primitive-recursive-closure` | Mathlib |  |
| `Nat.Primrec'.comp'` | Mathlib | theorem | `Mathlib/Computability/Primrec/List.lean`, line 676 | `prop:primitive-recursive-closure`, `prop:primitive-recursive-unary` | Mathlib |  |
| `Nat.Primrec'.const` | Mathlib | theorem | `Mathlib/Computability/Primrec/List.lean`, line 653 | `prop:primitive-recursive-closure` | Mathlib |  |
| `Nat.Primrec'.mul` | Mathlib | theorem | `Mathlib/Computability/Primrec/List.lean`, line 704 | `prop:primitive-recursive-closure` | Mathlib |  |
| `Nat.Primrec'.natPair` | Mathlib | theorem | `Mathlib/Computability/Primrec/List.lean`, line 718 | `prop:primitive-recursive-unary` | Mathlib |  |
| `Nat.Primrec'.prec'` | Mathlib | theorem | `Mathlib/Computability/Primrec/List.lean`, line 687 | `prop:primitive-recursive-closure` | Mathlib |  |
| `Nat.Primrec'.pred` | Mathlib | theorem | `Mathlib/Computability/Primrec/List.lean`, line 691 | `prop:primitive-recursive-closure` | Mathlib |  |
| `Nat.Primrec'.prim_iff` | Mathlib | theorem | `Mathlib/Computability/Primrec/List.lean`, line 782 | `prop:primitive-recursive-closure`, `prop:primitive-recursive-unary` | Mathlib |  |
| `Nat.Primrec'.prim_iff₁` | Mathlib | theorem | `Mathlib/Computability/Primrec/List.lean`, line 785 | `prop:primitive-recursive-unary` | Mathlib |  |
| `Nat.Primrec'.sub` | Mathlib | theorem | `Mathlib/Computability/Primrec/List.lean`, line 698 | `prop:primitive-recursive-closure` | Mathlib |  |
| `Nat.Primrec'.unpair₁` | Mathlib | theorem | `Mathlib/Computability/Primrec/List.lean`, line 750 | `prop:primitive-recursive-unary` | Mathlib |  |
| `Nat.Primrec'.unpair₂` | Mathlib | theorem | `Mathlib/Computability/Primrec/List.lean`, line 756 | `prop:primitive-recursive-unary` | Mathlib |  |
| `Nat.Primrec.pow` | Mathlib | theorem | `Mathlib/Computability/Primrec/Basic.lean`, line 113 | `prop:primitive-recursive-closure` | Mathlib |  |
| `Nat.Primrec.recursiveIn` | Mathlib | theorem | `Mathlib/Computability/RecursiveIn.lean`, line 158 | `prop:recursive-in-basic` | Mathlib |  |
| `Nat.RecursiveIn` | Mathlib | inductive | `Mathlib/Computability/RecursiveIn.lean`, line 61 | `def:recursive-in` | Mathlib |  |
| `Nat.RecursiveIn.partrec_of_oracle` | Mathlib | theorem | `Mathlib/Computability/RecursiveIn.lean`, line 131 | `prop:recursive-in-basic` | Mathlib |  |
| `Nat.RecursiveIn.subst` | Mathlib | theorem | `Mathlib/Computability/RecursiveIn.lean`, line 119 | `prop:recursive-in-basic` | Mathlib |  |
| `Nat.add_le_pair` | Mathlib | theorem | `Mathlib/Data/Nat/Pairing.lean`, line 148 | `prop:pairing-function-basic` | Mathlib |  |
| `Nat.beta` | Mathlib | def | `Mathlib/Logic/Godel/GodelBetaFunction.lean`, line 91 | `def:goedel-beta-function` | Mathlib |  |
| `Nat.beta_unbeta_coe` | Mathlib | lemma | `Mathlib/Logic/Godel/GodelBetaFunction.lean`, line 102 | `thm:goedel-beta` | Mathlib |  |
| `Nat.bijective_iff_injective_and_card` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Finite.lean`, line 111 | `prop:finite-cardinals` | Mathlib |  |
| `Nat.bijective_iff_surjective_and_card` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Finite.lean`, line 121 | `prop:finite-cardinals` | Mathlib |  |
| `Nat.cofinite_eq_atTop` | Mathlib | theorem | `Mathlib/Order/Filter/Cofinite.lean`, line 207 | `def:filter-convergence` | Mathlib |  |
| `Nat.isLinearSet_iff_exists_matrix` | Mathlib | theorem | `Mathlib/ModelTheory/Arithmetic/Presburger/Semilinear/Basic.lean`, line 206 | `prop:semilinear-basic` | Mathlib |  |
| `Nat.isSemilinearSet_iff_ultimately_periodic` | Mathlib | theorem | `Mathlib/ModelTheory/Arithmetic/Presburger/Semilinear/Defs.lean`, line 394 | `prop:semilinear-ultimately-periodic` | Mathlib |  |
| `Nat.isSemilinearSet_setOfPred_mulVec_eq` | Mathlib | theorem | `Mathlib/ModelTheory/Arithmetic/Presburger/Semilinear/Basic.lean`, line 189 | `prop:linear-equations-semilinear` | Mathlib |  |
| `Nat.max_sq_add_min_le_pair` | Mathlib | theorem | `Mathlib/Data/Nat/Pairing.lean`, line 140 | `prop:pairing-function-basic` | Mathlib |  |
| `Nat.pair` | Mathlib | def | `Mathlib/Data/Nat/Pairing.lean`, line 38 | `def:pairing-function` | Mathlib |  |
| `Nat.pairEquiv` | Mathlib | def | `Mathlib/Data/Nat/Pairing.lean`, line 74 | `prop:pairing-function-basic` | Mathlib |  |
| `Nat.pair_lt_max_add_one_sq` | Mathlib | theorem | `Mathlib/Data/Nat/Pairing.lean`, line 136 | `prop:pairing-function-basic` | Mathlib |  |
| `Nat.pair_lt_pair_left` | Mathlib | theorem | `Mathlib/Data/Nat/Pairing.lean`, line 112 | `prop:pairing-function-basic` | Mathlib |  |
| `Nat.pair_lt_pair_right` | Mathlib | theorem | `Mathlib/Data/Nat/Pairing.lean`, line 126 | `prop:pairing-function-basic` | Mathlib |  |
| `Nat.pair_unpair` | Mathlib | theorem | `Mathlib/Data/Nat/Pairing.lean`, line 48 | `prop:pairing-function-basic` | Mathlib |  |
| `Nat.unbeta` | Mathlib | def | `Mathlib/Logic/Godel/GodelBetaFunction.lean`, line 95 | `thm:goedel-beta` | Mathlib |  |
| `Nat.unpair` | Mathlib | def | `Mathlib/Data/Nat/Pairing.lean`, line 43 | `def:pairing-function` | Mathlib |  |
| `Nat.unpair_add_le` | Mathlib | theorem | `Mathlib/Data/Nat/Pairing.lean`, line 155 | `prop:pairing-function-basic` | Mathlib |  |
| `Nat.unpair_lt` | Mathlib | theorem | `Mathlib/Data/Nat/Pairing.lean`, line 84 | `prop:pairing-function-basic` | Mathlib |  |
| `Nat.unpair_pair` | Mathlib | theorem | `Mathlib/Data/Nat/Pairing.lean`, line 61 | `prop:pairing-function-basic` | Mathlib |  |
| `Nat.unpair_zero` | Mathlib | theorem | `Mathlib/Data/Nat/Pairing.lean`, line 94 | `prop:pairing-function-basic` | Mathlib |  |
| `NoBotOrder` | Mathlib | class | `Mathlib/Order/Max.lean`, line 44 | `def:dense-linear-order-theory` | Mathlib |  |
| `NoMaxOrder.infinite` | Mathlib | instance | `Mathlib/Order/Interval/Set/Infinite.lean`, line 29 | `thm:dlo-complete` | Mathlib |  |
| `NoTopOrder` | Mathlib | class | `Mathlib/Order/Max.lean`, line 50 | `def:dense-linear-order-theory` | Mathlib |  |
| `NonUnitalAlgHom.norm_apply_le_self` | Mathlib | theorem | `Mathlib/Analysis/Normed/Algebra/Spectrum.lean`, line 775 | `thm:characters` | Mathlib |  |
| `NonUnitalNormedRing` | Mathlib | class | `Mathlib/Analysis/Normed/Ring/Basic.lean`, line 68 | `def:banach-algebra` | Mathlib |  |
| `NormedAddCommGroup` | Mathlib | class | `Mathlib/Analysis/Normed/Group/Defs.lean`, line 282 | `def:normed-space` | Mathlib |  |
| `NormedAlgebra` | Mathlib | class | `Mathlib/Analysis/Normed/Module/Basic.lean`, line 271 | `def:banach-algebra` | Mathlib |  |
| `NormedRing` | Mathlib | class | `Mathlib/Analysis/Normed/Ring/Basic.lean`, line 84 | `def:banach-algebra` | Mathlib |  |
| `NormedRing.algEquivComplexOfComplete` | Mathlib | def | `Mathlib/Analysis/Normed/Algebra/GelfandFormula.lean`, line 223 | `thm:simple-abelian` | Mathlib |  |
| `NormedRing.inverse_continuousAt` | Mathlib | theorem | `Mathlib/Analysis/Normed/Ring/Units.lean`, line 183 | `prop:invertible-operators-open` | Mathlib |  |
| `NormedSpace` | Mathlib | class | `Mathlib/Analysis/Normed/Module/Basic.lean`, line 37 | `def:banach-algebra`, `def:normed-space` | Mathlib |  |
| `NormedSpace.inclusionInDoubleDualLi` | Mathlib | def | `Mathlib/Analysis/Normed/Module/DoubleDual.lean`, line 87 | `def:bidual` | Mathlib |  |
| `NormedSpace.isVonNBounded_iff` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/Bounded.lean`, line 516 | `prop:bounded-seminorms` | Mathlib |  |
| `NormedSpace.norm_le_dual_bound` | Mathlib | theorem | `Mathlib/Analysis/Normed/Module/DoubleDual.lean`, line 97 | `cor:norming-functionals` | Mathlib |  |
| `NormedSpace.toLocallyConvexSpace'` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/WithSeminorms.lean`, line 1131 | `ex:locally-convex-spaces` | Mathlib |  |
| `ONote` | Mathlib | inductive | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 41 | `def:ordinal-notation` | Mathlib |  |
| `ONote.FundamentalSequenceProp` | Mathlib | def | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 967 | `thm:fundamental-sequence-cantor` | Mathlib |  |
| `ONote.NF` | Mathlib | class | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 193 | `def:ordinal-notation` | Mathlib |  |
| `ONote.NF.of_dvd_omega0_opow` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 327 | `prop:cantor-normal-form-arithmetic` | Mathlib |  |
| `ONote.NFBelow` | Mathlib | inductive | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 180 | `def:ordinal-notation` | Mathlib |  |
| `ONote.NFBelow.repr_lt` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 234 | `thm:ordinal-notation-values` | Mathlib |  |
| `ONote.TopBelow` | Mathlib | def | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 341 | `prop:ordinal-notation-comparison` | Mathlib |  |
| `ONote.add` | Mathlib | def | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 375 | `def:ordinal-notation-arithmetic` | Mathlib |  |
| `ONote.addAux` | Mathlib | def | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 365 | `def:ordinal-notation-arithmetic` | Mathlib |  |
| `ONote.add_nf` | Mathlib | instance | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 420 | `thm:ordinal-notation-arithmetic` | Mathlib |  |
| `ONote.cmp` | Mathlib | def | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 155 | `prop:ordinal-notation-comparison` | Mathlib |  |
| `ONote.cmp_compares` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 281 | `prop:cantor-normal-form-comparison`, `prop:ordinal-notation-comparison` | Mathlib |  |
| `ONote.decidableNF` | Mathlib | instance | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 355 | `prop:ordinal-notation-comparison` | Mathlib |  |
| `ONote.eq_of_cmp_eq` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 162 | `prop:ordinal-notation-comparison` | Mathlib |  |
| `ONote.fastGrowing` | Mathlib | def | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 1057 | `def:fast-growing-hierarchy` | Mathlib |  |
| `ONote.fastGrowing_limit` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 1090 | `def:fast-growing-hierarchy`, `prop:fast-growing-values` | Mathlib |  |
| `ONote.fastGrowing_one` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 1099 | `prop:fast-growing-values` | Mathlib |  |
| `ONote.fastGrowing_succ` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 1086 | `def:fast-growing-hierarchy` | Mathlib |  |
| `ONote.fastGrowing_two` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 1104 | `prop:fast-growing-values` | Mathlib |  |
| `ONote.fastGrowing_zero` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 1095 | `prop:fast-growing-values` | Mathlib |  |
| `ONote.fastGrowing_zero'` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 1082 | `def:fast-growing-hierarchy` | Mathlib |  |
| `ONote.fastGrowingε₀` | Mathlib | def | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 1111 | `def:fast-growing-hierarchy` | Mathlib |  |
| `ONote.fastGrowingε₀_one` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 1116 | `prop:fast-growing-values` | Mathlib |  |
| `ONote.fastGrowingε₀_two` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 1119 | `prop:fast-growing-values` | Mathlib |  |
| `ONote.fastGrowingε₀_zero` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 1114 | `prop:fast-growing-values` | Mathlib |  |
| `ONote.fundamentalSequence` | Mathlib | def | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 925 | `def:fundamental-sequence-cantor`, `prop:fundamental-sequence-notation` | Mathlib |  |
| `ONote.fundamentalSequence_has_prop` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 989 | `prop:fundamental-sequence-notation`, `thm:fundamental-sequence-cantor` | Mathlib |  |
| `ONote.mul` | Mathlib | def | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 508 | `def:ordinal-notation-arithmetic` | Mathlib |  |
| `ONote.mulNat` | Mathlib | def | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 602 | `def:ordinal-notation-arithmetic` | Mathlib |  |
| `ONote.mulNat_eq_mul` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 725 | `thm:ordinal-notation-arithmetic` | Mathlib |  |
| `ONote.mul_nf` | Mathlib | instance | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 541 | `thm:ordinal-notation-arithmetic` | Mathlib |  |
| `ONote.nfBelow_iff_topBelow` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 349 | `prop:ordinal-notation-comparison`, `thm:ordinal-notation-values` | Mathlib |  |
| `ONote.nf_opow` | Mathlib | instance | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 741 | `thm:ordinal-notation-arithmetic` | Mathlib |  |
| `ONote.nf_repr_split` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 703 | `thm:ordinal-notation-arithmetic` | Mathlib |  |
| `ONote.nf_repr_split'` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 657 | `thm:ordinal-notation-arithmetic` | Mathlib |  |
| `ONote.oadd_lt_oadd_1` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 267 | `prop:cantor-normal-form-comparison`, `prop:ordinal-notation-comparison` | Mathlib |  |
| `ONote.oadd_lt_oadd_2` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 272 | `prop:cantor-normal-form-comparison`, `prop:ordinal-notation-comparison` | Mathlib |  |
| `ONote.oadd_lt_oadd_3` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 278 | `prop:cantor-normal-form-comparison`, `prop:ordinal-notation-comparison` | Mathlib |  |
| `ONote.oadd_mul` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 521 | `def:ordinal-notation-arithmetic` | Mathlib |  |
| `ONote.oadd_pos` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 148 | `prop:ordinal-notation-comparison` | Mathlib |  |
| `ONote.ofNat` | Mathlib | def | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 125 | `def:ordinal-notation` | Mathlib |  |
| `ONote.omega` | Mathlib | def | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 66 | `def:ordinal-notation` | Mathlib |  |
| `ONote.opow` | Mathlib | def | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 629 | `def:ordinal-notation-arithmetic` | Mathlib |  |
| `ONote.opowAux` | Mathlib | def | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 608 | `def:ordinal-notation-arithmetic` | Mathlib |  |
| `ONote.opowAux2` | Mathlib | def | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 614 | `def:ordinal-notation-arithmetic` | Mathlib |  |
| `ONote.repr` | Mathlib | def | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 70 | `def:ordinal-notation` | Mathlib |  |
| `ONote.repr_add` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 426 | `thm:ordinal-notation-arithmetic` | Mathlib |  |
| `ONote.repr_inj` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 320 | `thm:ordinal-notation-values` | Mathlib |  |
| `ONote.repr_mul` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 546 | `thm:ordinal-notation-arithmetic` | Mathlib |  |
| `ONote.repr_opow` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 881 | `thm:ordinal-notation-arithmetic` | Mathlib |  |
| `ONote.repr_opow_aux₁` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 770 | `prop:cantor-normal-form-arithmetic`, `thm:ordinal-notation-arithmetic` | Mathlib |  |
| `ONote.repr_opow_aux₂` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 799 | `thm:ordinal-notation-arithmetic` | Mathlib |  |
| `ONote.repr_scale` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 700 | `thm:ordinal-notation-arithmetic` | Mathlib |  |
| `ONote.repr_sub` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 472 | `thm:ordinal-notation-arithmetic` | Mathlib |  |
| `ONote.scale` | Mathlib | def | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 597 | `def:ordinal-notation-arithmetic` | Mathlib |  |
| `ONote.scale_eq_mul` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 684 | `thm:ordinal-notation-arithmetic` | Mathlib |  |
| `ONote.split` | Mathlib | def | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 588 | `def:ordinal-notation-arithmetic` | Mathlib |  |
| `ONote.split'` | Mathlib | def | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 577 | `def:ordinal-notation-arithmetic` | Mathlib |  |
| `ONote.split_dvd` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 711 | `thm:ordinal-notation-arithmetic` | Mathlib |  |
| `ONote.sub` | Mathlib | def | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 390 | `def:ordinal-notation-arithmetic` | Mathlib |  |
| `ONote.sub_nf` | Mathlib | instance | `Mathlib/SetTheory/Ordinal/Notation.lean`, line 468 | `thm:ordinal-notation-arithmetic` | Mathlib |  |
| `OneOneEquiv` | Mathlib | def | `Mathlib/Computability/Reduce.lean`, line 135 | `def:many-one-reducibility` | Mathlib |  |
| `OneOneEquiv.le_congr_left` | Mathlib | theorem | `Mathlib/Computability/Reduce.lean`, line 211 | `prop:many-one-preorder` | Mathlib |  |
| `OneOneEquiv.le_congr_right` | Mathlib | theorem | `Mathlib/Computability/Reduce.lean`, line 215 | `prop:many-one-preorder` | Mathlib |  |
| `OneOneEquiv.of_equiv` | Mathlib | theorem | `Mathlib/Computability/Reduce.lean`, line 195 | `prop:many-one-bijection` | Mathlib |  |
| `OneOneEquiv.to_many_one` | Mathlib | theorem | `Mathlib/Computability/Reduce.lean`, line 172 | `prop:many-one-preorder` | Mathlib |  |
| `OneOneReducible` | Mathlib | def | `Mathlib/Computability/Reduce.lean`, line 72 | `def:many-one-reducibility` | Mathlib |  |
| `OneOneReducible.disjoin_left` | Mathlib | theorem | `Mathlib/Computability/Reduce.lean`, line 250 | `prop:many-one-join` | Mathlib |  |
| `OneOneReducible.disjoin_right` | Mathlib | theorem | `Mathlib/Computability/Reduce.lean`, line 254 | `prop:many-one-join` | Mathlib |  |
| `OneOneReducible.of_equiv` | Mathlib | theorem | `Mathlib/Computability/Reduce.lean`, line 97 | `prop:many-one-bijection` | Mathlib |  |
| `OneOneReducible.of_equiv_symm` | Mathlib | theorem | `Mathlib/Computability/Reduce.lean`, line 101 | `prop:many-one-bijection` | Mathlib |  |
| `OneOneReducible.to_many_one` | Mathlib | theorem | `Mathlib/Computability/Reduce.lean`, line 93 | `prop:many-one-preorder` | Mathlib |  |
| `OneOneReducible.trans` | Mathlib | theorem | `Mathlib/Computability/Reduce.lean`, line 87 | `prop:many-one-preorder` | Mathlib |  |
| `OpenNormalSubgroup.instSemilatticeInfOpenNormalSubgroup` | Mathlib | instance | `Mathlib/Topology/Algebra/OpenSubgroup.lean`, line 525 | `prop:operations-open-subgroups` | Mathlib |  |
| `OpenNormalSubgroup.instSemilatticeSupOpenNormalSubgroup` | Mathlib | instance | `Mathlib/Topology/Algebra/OpenSubgroup.lean`, line 534 | `prop:operations-open-subgroups` | Mathlib |  |
| `OpenSubgroup.comap` | Mathlib | def | `Mathlib/Topology/Algebra/OpenSubgroup.lean`, line 218 | `prop:operations-open-subgroups` | Mathlib |  |
| `OpenSubgroup.iInfOfFinite` | Mathlib | abbrev | `Mathlib/Topology/Algebra/OpenSubgroup.lean`, line 248 | `prop:operations-open-subgroups` | Mathlib |  |
| `OpenSubgroup.instSemilatticeInfOpenSubgroup` | Mathlib | instance | `Mathlib/Topology/Algebra/OpenSubgroup.lean`, line 201 | `prop:operations-open-subgroups` | Mathlib |  |
| `OpenSubgroup.prod` | Mathlib | def | `Mathlib/Topology/Algebra/OpenSubgroup.lean`, line 161 | `prop:operations-open-subgroups` | Mathlib |  |
| `OpenSubgroup.toSubgroup_sup` | Mathlib | theorem | `Mathlib/Topology/Algebra/OpenSubgroup.lean`, line 428 | `prop:operations-open-subgroups` | Mathlib |  |
| `Order.IsNormal` | Mathlib | structure | `Mathlib/Order/IsNormal.lean`, line 41 | `def:normal-function` | Mathlib |  |
| `Order.IsNormal.comp` | Mathlib | theorem | `Mathlib/Order/IsNormal.lean`, line 116 | `prop:normal-function-basic` | Mathlib |  |
| `Order.IsNormal.exists_map_le_lt_map_succ` | Mathlib | theorem | `Mathlib/Order/IsNormal.lean`, line 257 | `prop:normal-function-basic` | Mathlib |  |
| `Order.IsNormal.isClub_fixedPoints` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Club.lean`, line 240 | `prop:club-fixed-points` | Mathlib |  |
| `Order.IsNormal.isClub_range` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Club.lean`, line 227 | `prop:club-enumeration` | Mathlib |  |
| `Order.IsNormal.le_iff_le_sSup'` | Mathlib | theorem | `Mathlib/Order/IsNormal.lean`, line 187 | `prop:normal-function-basic` | Mathlib |  |
| `Order.IsNormal.map_isSuccLimit` | Mathlib | theorem | `Mathlib/Order/IsNormal.lean`, line 74 | `prop:normal-function-basic` | Mathlib |  |
| `Order.IsNormal.map_sSup` | Mathlib | theorem | `Mathlib/Order/IsNormal.lean`, line 147 | `prop:normal-function-basic` | Mathlib |  |
| `Order.IsNormal.of_succ_lt` | Mathlib | theorem | `Mathlib/Order/IsNormal.lean`, line 210 | `prop:normal-function-basic` | Mathlib |  |
| `Order.IsSuccLimit` | Mathlib | structure | `Mathlib/Order/SuccPred/Limit.lean`, line 80 | `def:ordinal`, `def:successor-cardinal` | Mathlib |  |
| `Order.IsSuccPrelimit.sSup_Iio` | Mathlib | theorem | `Mathlib/Order/SuccPred/CompleteLinearOrder.lean`, line 81 | `prop:supremum-ordinals` | Mathlib |  |
| `Order.PartialIso.exists_across` | Mathlib | theorem | `Mathlib/Order/CountableDenseLinearOrder.lean`, line 125 | `lem:one-point-extension-orders` | Mathlib |  |
| `Order.aleph0_le_cof` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Basic.lean`, line 154 | `prop:cofinality-orders` | Mathlib |  |
| `Order.cof` | Mathlib | def | `Mathlib/SetTheory/Cardinal/Cofinality/Basic.lean`, line 35 | `def:cofinality` | Mathlib |  |
| `Order.cof_congr_of_strictMono` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Basic.lean`, line 132 | `prop:cofinality-orders` | Mathlib |  |
| `Order.cof_eq_aleph0` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Basic.lean`, line 158 | `prop:cofinality-orders` | Mathlib |  |
| `Order.cof_eq_of_isCofinal` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Basic.lean`, line 136 | `prop:cofinality-orders` | Mathlib |  |
| `Order.cof_eq_one_iff` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Basic.lean`, line 77 | `prop:cofinality-orders` | Mathlib |  |
| `Order.cof_eq_zero_iff` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Basic.lean`, line 61 | `prop:cofinality-orders` | Mathlib |  |
| `Order.cof_le_cardinalMk` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Basic.lean`, line 58 | `prop:cofinality-orders` | Mathlib |  |
| `Order.cof_lt_aleph0_iff` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Basic.lean`, line 140 | `prop:cofinality-orders` | Mathlib |  |
| `Order.cof_ord_cof` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Ordinal.lean`, line 165 | `prop:cofinality-orders` | Mathlib |  |
| `Order.embedding_from_countable_to_dense` | Mathlib | theorem | `Mathlib/Order/CountableDenseLinearOrder.lean`, line 227 | `thm:countable-orders-embed-dense` | Mathlib |  |
| `Order.enum` | Mathlib | def | `Mathlib/SetTheory/Cardinal/Cofinality/Enum.lean`, line 98 | `prop:club-enumeration` | Mathlib |  |
| `Order.enum_anti` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Enum.lean`, line 119 | `prop:club-enumeration` | Mathlib |  |
| `Order.enum_eq_iff` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Enum.lean`, line 127 | `prop:club-enumeration` | Mathlib |  |
| `Order.exists_between_finsets` | Mathlib | theorem | `Mathlib/Order/CountableDenseLinearOrder.lean`, line 45 | `lem:point-between-finite-sets` | Mathlib |  |
| `Order.exists_orderEmbedding_insert` | Mathlib | lemma | `Mathlib/Order/CountableDenseLinearOrder.lean`, line 70 | `lem:one-point-extension-orders` | Mathlib |  |
| `Order.isNormal_enum_iff_isClub` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Club.lean`, line 256 | `prop:club-enumeration` | Mathlib |  |
| `Order.isNormal_iff_dirSupClosed_range` | Mathlib | theorem | `Mathlib/Order/IsNormal.lean`, line 293 | `prop:enumerating-function`, `thm:normal-function-fixed-points` | Mathlib |  |
| `Order.isNormal_iff_isClub_range` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Club.lean`, line 230 | `prop:club-enumeration` | Mathlib |  |
| `Order.isNormal_iff_strictMono_and_continuous` | Mathlib | theorem | `Mathlib/Topology/Order/IsNormal.lean`, line 48 | `prop:normal-function-continuous` | Mathlib |  |
| `Order.isSuccPrelimit_iff_succ_lt` | Mathlib | theorem | `Mathlib/Order/SuccPred/Limit.lean`, line 405 | `prop:successor-ordinals` | Mathlib |  |
| `Order.iso_of_countable_dense` | Mathlib | theorem | `Mathlib/Order/CountableDenseLinearOrder.lean`, line 246 | `thm:cantor-dense-orders` | Mathlib |  |
| `Order.lt_succ_iff` | Mathlib | theorem | `Mathlib/Order/SuccPred/Basic.lean`, line 516 | `prop:successor-ordinals` | Mathlib |  |
| `Order.succ` | Mathlib | def | `Mathlib/Order/SuccPred/Basic.lean`, line 138 | `def:successor-cardinal` | Mathlib |  |
| `Order.succ_injective` | Mathlib | theorem | `Mathlib/Order/SuccPred/Basic.lean`, line 544 | `prop:successor-ordinals` | Mathlib |  |
| `Order.succ_le_iff` | Mathlib | theorem | `Mathlib/Order/SuccPred/Basic.lean`, line 281 | `prop:successor-ordinals` | Mathlib |  |
| `Order.type_eq_of_isCofinal` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Enum.lean`, line 91 | `prop:club-enumeration` | Mathlib |  |
| `OrderHom.isGreatest_gfp` | Mathlib | theorem | `Mathlib/Order/FixedPoints.lean`, line 123 | `thm:fixed-points-iteration` | Mathlib |  |
| `OrderHom.isLeast_lfp` | Mathlib | theorem | `Mathlib/Order/FixedPoints.lean`, line 89 | `thm:fixed-points-iteration` | Mathlib |  |
| `OrderHom.lfp` | Mathlib | def | `Mathlib/Order/FixedPoints.lean`, line 52 | `thm:fixed-points-iteration` | Mathlib |  |
| `OrderIso.cof_congr` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Basic.lean`, line 182 | `prop:cofinality-orders` | Mathlib |  |
| `OrderTopology` | Mathlib | class | `Mathlib/Topology/Order/Basic.lean`, line 76 | `def:order-topology-ordinals` | Mathlib |  |
| `Ordinal` | Mathlib | def | `Mathlib/SetTheory/Ordinal/Basic.lean`, line 104 | `def:ordinal` | Mathlib |  |
| `Ordinal.CNF` | Mathlib | def | `Mathlib/SetTheory/Ordinal/CantorNormalForm.lean`, line 70 | `thm:cantor-normal-form` | Mathlib |  |
| `Ordinal.CNF.coeff` | Mathlib | def | `Mathlib/SetTheory/Ordinal/CantorNormalForm.lean`, line 169 | `thm:cantor-normal-form` | Mathlib |  |
| `Ordinal.CNF.coeff_eval` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/CantorNormalForm.lean`, line 344 | `thm:cantor-normal-form` | Mathlib |  |
| `Ordinal.CNF.eval` | Mathlib | def | `Mathlib/SetTheory/Ordinal/CantorNormalForm.lean`, line 256 | `thm:cantor-normal-form` | Mathlib |  |
| `Ordinal.CNF.eval_coeff` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/CantorNormalForm.lean`, line 335 | `thm:cantor-normal-form` | Mathlib |  |
| `Ordinal.CNF.eval_lt` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/CantorNormalForm.lean`, line 310 | `thm:cantor-normal-form` | Mathlib |  |
| `Ordinal.CNF.foldr` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/CantorNormalForm.lean`, line 106 | `thm:cantor-normal-form` | Mathlib |  |
| `Ordinal.CNF.ne_zero` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/CantorNormalForm.lean`, line 78 | `thm:cantor-normal-form` | Mathlib |  |
| `Ordinal.CNF.snd_lt` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/CantorNormalForm.lean`, line 130 | `thm:cantor-normal-form` | Mathlib |  |
| `Ordinal.CNF.snd_pos` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/CantorNormalForm.lean`, line 122 | `thm:cantor-normal-form` | Mathlib |  |
| `Ordinal.CNF.sortedGT` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/CantorNormalForm.lean`, line 141 | `thm:cantor-normal-form` | Mathlib |  |
| `Ordinal.IsFundamentalSeq` | Mathlib | structure | `Mathlib/SetTheory/Ordinal/FundamentalSequence.lean`, line 34 | `def:fundamental-sequence` | Mathlib |  |
| `Ordinal.IsFundamentalSeq.add_one` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FundamentalSequence.lean`, line 81 | `thm:fundamental-sequences` | Mathlib |  |
| `Ordinal.IsFundamentalSeq.comp` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FundamentalSequence.lean`, line 87 | `thm:fundamental-sequences` | Mathlib |  |
| `Ordinal.IsFundamentalSeq.comp_isNormal` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FundamentalSequence.lean`, line 97 | `thm:fundamental-sequences` | Mathlib |  |
| `Ordinal.IsFundamentalSeq.iSup_add_one_eq` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FundamentalSequence.lean`, line 47 | `thm:fundamental-sequences` | Mathlib |  |
| `Ordinal.IsFundamentalSeq.iSup_eq` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FundamentalSequence.lean`, line 62 | `thm:fundamental-sequences` | Mathlib |  |
| `Ordinal.IsFundamentalSeq.id` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FundamentalSequence.lean`, line 69 | `thm:fundamental-sequences` | Mathlib |  |
| `Ordinal.IsFundamentalSeq.ord_cof` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FundamentalSequence.lean`, line 57 | `thm:fundamental-sequence-cantor`, `thm:fundamental-sequences` | Mathlib |  |
| `Ordinal.IsFundamentalSeq.zero` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FundamentalSequence.lean`, line 75 | `thm:fundamental-sequences` | Mathlib |  |
| `Ordinal.IsInitial` | Mathlib | def | `Mathlib/SetTheory/Cardinal/Aleph.lean`, line 61 | `def:cardinality` | Mathlib |  |
| `Ordinal.IsPrincipal` | Mathlib | def | `Mathlib/SetTheory/Ordinal/Principal.lean`, line 57 | `def:principal-ordinal` | Mathlib |  |
| `Ordinal.IsPrincipal.iSup` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Principal.lean`, line 113 | `prop:principal-ordinals` | Mathlib |  |
| `Ordinal.IsPrincipal.mul_natCast_lt` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Principal.lean`, line 154 | `prop:additively-principal-rules` | Mathlib |  |
| `Ordinal.IsPrincipal.mul_of_opow` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Principal.lean`, line 408 | `thm:exponentially-principal` | Mathlib |  |
| `Ordinal.IsPrincipal.sSup` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Principal.lean`, line 101 | `prop:principal-ordinals` | Mathlib |  |
| `Ordinal.add` | Mathlib | instance | `Mathlib/SetTheory/Ordinal/Basic.lean`, line 796 | `def:ordinal-arithmetic` | Mathlib |  |
| `Ordinal.addCommute_iff_eq_mul_natCast` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Commute.lean`, line 24 | `prop:commuting-ordinals` | Mathlib |  |
| `Ordinal.addMonoidWithOne` | Mathlib | instance | `Mathlib/SetTheory/Ordinal/Basic.lean`, line 800 | `prop:omega-arithmetic`, `prop:ordinal-arithmetic-laws` | Mathlib |  |
| `Ordinal.add_eq_right_iff_mul_omega0_le` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FixedPoint.lean`, line 410 | `prop:fixed-points-sum-product` | Mathlib |  |
| `Ordinal.add_le_iff_of_isSuccLimit` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 353 | `def:ordinal-arithmetic` | Mathlib |  |
| `Ordinal.add_log_le_log_mul` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Exponential.lean`, line 476 | `prop:ordinal-division-rules` | Mathlib |  |
| `Ordinal.add_mul_add_one` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 533 | `prop:cantor-normal-form-arithmetic`, `prop:limit-ordinal-arithmetic` | Mathlib |  |
| `Ordinal.add_mul_of_isSuccLimit` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 544 | `prop:cantor-normal-form-arithmetic`, `prop:limit-ordinal-arithmetic` | Mathlib |  |
| `Ordinal.add_of_omega0_opow_le` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Principal.lean`, line 227 | `prop:additively-principal-rules`, `prop:cantor-normal-form-arithmetic` | Mathlib |  |
| `Ordinal.add_sub_cancel` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 278 | `prop:ordinal-division-rules`, `thm:ordinal-division` | Mathlib |  |
| `Ordinal.add_sub_cancel_of_le` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 272 | `thm:ordinal-division` | Mathlib |  |
| `Ordinal.aleph0_le_cof_iff` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Ordinal.lean`, line 121 | `prop:cofinality-ordinals` | Mathlib |  |
| `Ordinal.bddAbove_iff_small` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Family.lean`, line 37 | `prop:supremum-ordinals` | Mathlib |  |
| `Ordinal.canonicallyOrderedAdd` | Mathlib | instance | `Mathlib/SetTheory/Ordinal/Basic.lean`, line 863 | `prop:ordinal-arithmetic-laws` | Mathlib |  |
| `Ordinal.card_add` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Basic.lean`, line 808 | `prop:ordinal-operations-cardinality` | Mathlib |  |
| `Ordinal.card_epsilon` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 745 | `prop:veblen-cardinality` | Mathlib |  |
| `Ordinal.card_gamma` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 750 | `prop:veblen-cardinality` | Mathlib |  |
| `Ordinal.card_iSup_le` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Ordinal.lean`, line 94 | `prop:ordinal-operations-cardinality` | Mathlib |  |
| `Ordinal.card_le_aleph` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Aleph.lean`, line 488 | `prop:aleph-numbers` | Mathlib |  |
| `Ordinal.card_le_aleph_iff` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Aleph.lean`, line 536 | `prop:aleph-numbers` | Mathlib |  |
| `Ordinal.card_le_beth` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Aleph.lean`, line 745 | `prop:beth-numbers` | Mathlib |  |
| `Ordinal.card_le_card` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Basic.lean`, line 498 | `prop:cardinality-basic` | Mathlib |  |
| `Ordinal.card_le_card_vonNeumann` | Mathlib | lemma | `Mathlib/SetTheory/ZFC/VonNeumann.lean`, line 137 | `prop:ordinals-hierarchy` | Mathlib |  |
| `Ordinal.card_lt_aleph0` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Basic.lean`, line 1217 | `prop:finite-ordinals` | Mathlib |  |
| `Ordinal.card_mul` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 417 | `prop:ordinal-operations-cardinality` | Mathlib |  |
| `Ordinal.card_nfpFamily_le` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Ordinal.lean`, line 118 | `prop:ordinal-operations-cardinality` | Mathlib |  |
| `Ordinal.card_opow_eq_of_omega0_le_left` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Ordinal.lean`, line 200 | `prop:ordinal-operations-cardinality` | Mathlib |  |
| `Ordinal.card_opow_eq_of_omega0_le_right` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Ordinal.lean`, line 206 | `prop:ordinal-operations-cardinality` | Mathlib |  |
| `Ordinal.card_opow_le` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Ordinal.lean`, line 192 | `prop:ordinal-operations-cardinality` | Mathlib |  |
| `Ordinal.card_toZFSet` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Ordinal.lean`, line 359 | `prop:ordinals-order-types` | Mathlib |  |
| `Ordinal.card_type` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Basic.lean`, line 489 | `prop:ordinals-order-types` | Mathlib |  |
| `Ordinal.card_veblen_le` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 719 | `prop:veblen-cardinality` | Mathlib |  |
| `Ordinal.card_veblen_of_left_ne_zero` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 734 | `prop:veblen-cardinality` | Mathlib |  |
| `Ordinal.card_veblen_of_right_ne_zero` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 739 | `prop:veblen-cardinality` | Mathlib |  |
| `Ordinal.coe_toZFSet` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Ordinal.lean`, line 318 | `prop:ordinals-order-types` | Mathlib |  |
| `Ordinal.cof` | Mathlib | def | `Mathlib/SetTheory/Cardinal/Cofinality/Ordinal.lean`, line 47 | `def:cofinality` | Mathlib |  |
| `Ordinal.cof_add` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Ordinal.lean`, line 321 | `prop:cofinality-ordinals` | Mathlib |  |
| `Ordinal.cof_eq_aleph0_of_isSuccLimit` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Ordinal.lean`, line 125 | `prop:cofinality-ordinals` | Mathlib |  |
| `Ordinal.cof_eq_one_iff` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Ordinal.lean`, line 96 | `prop:cofinality-ordinals` | Mathlib |  |
| `Ordinal.cof_eq_zero` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Ordinal.lean`, line 85 | `prop:cofinality-ordinals` | Mathlib |  |
| `Ordinal.cof_iSup_Iio` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Ordinal.lean`, line 211 | `prop:cofinality-ordinals` | Mathlib |  |
| `Ordinal.cof_iSup_Iio_add_one` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Ordinal.lean`, line 207 | `prop:cofinality-ordinals` | Mathlib |  |
| `Ordinal.cof_iSup_add_one_le` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Ordinal.lean`, line 278 | `prop:cofinality-ordinals` | Mathlib |  |
| `Ordinal.cof_le_card` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Ordinal.lean`, line 75 | `prop:cofinality-ordinals` | Mathlib |  |
| `Ordinal.cof_map_of_isNormal` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Ordinal.lean`, line 215 | `prop:cofinality-ordinals` | Mathlib |  |
| `Ordinal.cof_mul` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Ordinal.lean`, line 328 | `prop:cofinality-ordinals` | Mathlib |  |
| `Ordinal.cof_omega` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Ordinal.lean`, line 340 | `prop:cofinality-ordinals` | Mathlib |  |
| `Ordinal.cof_omega0` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Ordinal.lean`, line 132 | `prop:cofinality-ordinals` | Mathlib |  |
| `Ordinal.cof_ord_cof` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Ordinal.lean`, line 171 | `prop:cofinality-ordinals` | Mathlib |  |
| `Ordinal.deriv` | Mathlib | def | `Mathlib/SetTheory/Ordinal/FixedPoint.lean`, line 325 | `def:derivative-normal-function` | Mathlib |  |
| `Ordinal.derivFamily` | Mathlib | def | `Mathlib/SetTheory/Ordinal/FixedPoint.lean`, line 132 | `def:derivative-normal-function` | Mathlib |  |
| `Ordinal.derivFamily_add_one` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FixedPoint.lean`, line 142 | `prop:derivative-normal-function` | Mathlib |  |
| `Ordinal.derivFamily_eq_enumOrd` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FixedPoint.lean`, line 223 | `def:derivative-normal-function` | Mathlib |  |
| `Ordinal.derivFamily_limit` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FixedPoint.lean`, line 151 | `prop:derivative-normal-function` | Mathlib |  |
| `Ordinal.derivFamily_zero` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FixedPoint.lean`, line 137 | `prop:derivative-normal-function` | Mathlib |  |
| `Ordinal.deriv_add_eq_mul_omega0_add` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FixedPoint.lean`, line 424 | `prop:fixed-points-sum-product` | Mathlib |  |
| `Ordinal.deriv_add_one` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FixedPoint.lean`, line 337 | `prop:derivative-normal-function` | Mathlib |  |
| `Ordinal.deriv_eq_enumOrd` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FixedPoint.lean`, line 369 | `def:derivative-normal-function` | Mathlib |  |
| `Ordinal.deriv_limit` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FixedPoint.lean`, line 344 | `prop:derivative-normal-function` | Mathlib |  |
| `Ordinal.deriv_mul_eq_opow_omega0_mul` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FixedPoint.lean`, line 504 | `prop:fixed-points-sum-product` | Mathlib |  |
| `Ordinal.deriv_zero_right` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FixedPoint.lean`, line 333 | `prop:derivative-normal-function` | Mathlib |  |
| `Ordinal.div_add_mod` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 732 | `prop:omega-arithmetic`, `thm:ordinal-division` | Mathlib |  |
| `Ordinal.div_eq_iff` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 647 | `prop:omega-arithmetic`, `thm:ordinal-division` | Mathlib |  |
| `Ordinal.div_opow_log_lt` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Exponential.lean`, line 463 | `thm:ordinal-division` | Mathlib |  |
| `Ordinal.div_opow_log_pos` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Exponential.lean`, line 457 | `thm:ordinal-division` | Mathlib |  |
| `Ordinal.dvd_add_iff` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 689 | `prop:ordinal-division-rules` | Mathlib |  |
| `Ordinal.dvd_antisymm` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 702 | `prop:ordinal-division-rules` | Mathlib |  |
| `Ordinal.dvd_iff_mod_eq_zero` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 757 | `prop:ordinal-division-rules` | Mathlib |  |
| `Ordinal.enum` | Mathlib | def | `Mathlib/SetTheory/Ordinal/Basic.lean`, line 409 | `thm:order-type`, `thm:well-ordering` | Mathlib |  |
| `Ordinal.enumOrd` | Mathlib | def | `Mathlib/SetTheory/Ordinal/Enum.lean`, line 41 | `def:enumerating-function` | Mathlib |  |
| `Ordinal.enumOrd_le_of_subset` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Enum.lean`, line 116 | `prop:enumerating-function` | Mathlib |  |
| `Ordinal.enumOrd_range` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Enum.lean`, line 133 | `prop:enumerating-function` | Mathlib |  |
| `Ordinal.enumOrd_zero` | Mathlib | lemma | `Mathlib/SetTheory/Ordinal/Enum.lean`, line 156 | `prop:enumerating-function` | Mathlib |  |
| `Ordinal.epsilon` | Mathlib | abbrev | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 530 | `def:epsilon-gamma-numbers` | Mathlib |  |
| `Ordinal.epsilon_add_one_eq_nfp` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 545 | `prop:epsilon-numbers` | Mathlib |  |
| `Ordinal.epsilon_lt_omega_of_lt_omega` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 756 | `prop:veblen-cardinality` | Mathlib |  |
| `Ordinal.epsilon_zero_eq_nfp` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 542 | `prop:epsilon-numbers` | Mathlib |  |
| `Ordinal.epsilon_zero_le_of_omega0_opow_le` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 552 | `prop:epsilon-numbers` | Mathlib |  |
| `Ordinal.epsilon_zero_lt_gamma` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 677 | `prop:gamma-numbers` | Mathlib |  |
| `Ordinal.epsilon_zero_lt_omega_one` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 759 | `prop:veblen-cardinality` | Mathlib |  |
| `Ordinal.eq_enumOrd` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Enum.lean`, line 125 | `prop:enumerating-function` | Mathlib |  |
| `Ordinal.eventuallyConst_of_antitone` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/EventuallyConst.lean`, line 74 | `prop:eventually-constant` | Mathlib |  |
| `Ordinal.eventuallyConst_of_monotone` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/EventuallyConst.lean`, line 70 | `prop:eventually-constant` | Mathlib |  |
| `Ordinal.exists_isFundamentalSeq` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FundamentalSequence.lean`, line 114 | `thm:fundamental-sequences` | Mathlib |  |
| `Ordinal.exists_lt_cof` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Regular.lean`, line 103 | `thm:successor-cardinal-regular` | Mathlib |  |
| `Ordinal.exists_ord_cof_eq_of_isCofinal` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Ordinal.lean`, line 155 | `prop:cofinality-orders` | Mathlib |  |
| `Ordinal.gamma` | Mathlib | def | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 614 | `def:epsilon-gamma-numbers` | Mathlib |  |
| `Ordinal.gamma_add_one_eq_nfp` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 656 | `prop:gamma-numbers` | Mathlib |  |
| `Ordinal.gamma_lt_omega_of_lt_omega` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 765 | `prop:veblen-cardinality` | Mathlib |  |
| `Ordinal.gamma_zero_eq_nfp` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 653 | `prop:gamma-numbers` | Mathlib |  |
| `Ordinal.gamma_zero_le_of_veblen_le` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 663 | `prop:gamma-numbers` | Mathlib |  |
| `Ordinal.gamma_zero_lt_omega_one` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 768 | `prop:veblen-cardinality` | Mathlib |  |
| `Ordinal.iSup_add_one_le_iff` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Family.lean`, line 75 | `prop:supremum-ordinals` | Mathlib |  |
| `Ordinal.iSup_add_one_lt_of_lt_cof` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Ordinal.lean`, line 259 | `prop:cofinality-ordinals` | Mathlib |  |
| `Ordinal.iSup_iterate_eq_nfp` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FixedPoint.lean`, line 252 | `prop:derivative-normal-function`, `prop:epsilon-numbers`, `prop:gamma-numbers`, `thm:normal-function-fixed-points` | Mathlib |  |
| `Ordinal.iSup_le_iff` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Family.lean`, line 57 | `prop:supremum-ordinals` | Mathlib |  |
| `Ordinal.iSup_lt_of_lt_cof` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Ordinal.lean`, line 268 | `prop:cofinality-ordinals` | Mathlib |  |
| `Ordinal.iSup_ord` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Family.lean`, line 129 | `thm:cardinal-comparability` | Mathlib |  |
| `Ordinal.instAddLeftReflectLT` | Mathlib | instance | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 98 | `prop:ordinal-arithmetic-laws` | Mathlib |  |
| `Ordinal.instAddLeftStrictMono` | Mathlib | instance | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 95 | `prop:ordinal-arithmetic-laws` | Mathlib |  |
| `Ordinal.instAddRightMono` | Mathlib | instance | `Mathlib/SetTheory/Ordinal/Basic.lean`, line 851 | `prop:ordinal-arithmetic-laws` | Mathlib |  |
| `Ordinal.instPow` | Mathlib | instance | `Mathlib/SetTheory/Ordinal/Exponential.lean`, line 32 | `def:ordinal-arithmetic` | Mathlib |  |
| `Ordinal.invVeblen₁_le` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 426 | `thm:veblen-normal-form` | Mathlib |  |
| `Ordinal.invVeblen₂_le` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 495 | `thm:veblen-normal-form` | Mathlib |  |
| `Ordinal.invVeblen₂_lt` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 491 | `thm:veblen-normal-form` | Mathlib |  |
| `Ordinal.isClosed_iff_iSup` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Topology.lean`, line 91 | `prop:order-topology-ordinals` | Mathlib |  |
| `Ordinal.isInitial_ord` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Aleph.lean`, line 78 | `prop:cardinality-basic` | Mathlib |  |
| `Ordinal.isLeast_sub_lt_omega0_opow_log` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Principal.lean`, line 232 | `prop:additively-principal-rules` | Mathlib |  |
| `Ordinal.isNormal_add_right` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 357 | `prop:normal-function-basic` | Mathlib |  |
| `Ordinal.isNormal_deriv` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FixedPoint.lean`, line 347 | `prop:derivative-normal-function` | Mathlib |  |
| `Ordinal.isNormal_derivFamily` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FixedPoint.lean`, line 155 | `prop:derivative-normal-function`, `thm:normal-function-fixed-points` | Mathlib |  |
| `Ordinal.isNormal_enumOrd` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Enum.lean`, line 138 | `prop:enumerating-function` | Mathlib |  |
| `Ordinal.isNormal_gamma` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 625 | `prop:gamma-numbers` | Mathlib |  |
| `Ordinal.isNormal_mul_right` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 476 | `prop:normal-function-basic`, `prop:ordinal-arithmetic-laws` | Mathlib |  |
| `Ordinal.isNormal_omega` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Aleph.lean`, line 256 | `prop:aleph-numbers` | Mathlib |  |
| `Ordinal.isNormal_opow` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Exponential.lean`, line 121 | `prop:normal-function-basic` | Mathlib |  |
| `Ordinal.isNormal_veblen` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 290 | `prop:epsilon-numbers` | Mathlib |  |
| `Ordinal.isNormal_veblenWith` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 87 | `prop:veblen-functions` | Mathlib |  |
| `Ordinal.isNormal_veblenWith_zero` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 189 | `prop:veblen-functions` | Mathlib |  |
| `Ordinal.isPrincipal_add_iff_add_left_eq_self` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Principal.lean`, line 174 | `thm:additively-principal` | Mathlib |  |
| `Ordinal.isPrincipal_add_iff_add_lt_ne_self` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Principal.lean`, line 200 | `thm:additively-principal` | Mathlib |  |
| `Ordinal.isPrincipal_add_iff_add_self_lt` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Principal.lean`, line 150 | `thm:additively-principal` | Mathlib |  |
| `Ordinal.isPrincipal_add_iff_zero_or_omega0_opow` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Principal.lean`, line 238 | `thm:additively-principal` | Mathlib |  |
| `Ordinal.isPrincipal_add_mul_of_isPrincipal_add` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Principal.lean`, line 258 | `prop:additively-principal-rules` | Mathlib |  |
| `Ordinal.isPrincipal_add_of_isPrincipal_mul` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Principal.lean`, line 289 | `thm:multiplicatively-principal` | Mathlib |  |
| `Ordinal.isPrincipal_add_opow_of_isPrincipal_add` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Principal.lean`, line 248 | `prop:additively-principal-rules` | Mathlib |  |
| `Ordinal.isPrincipal_add_ord` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Ordinal.lean`, line 238 | `prop:ordinal-operations-cardinality` | Mathlib |  |
| `Ordinal.isPrincipal_mul_iff_le_two_or_omega0_opow_opow` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Principal.lean`, line 365 | `thm:multiplicatively-principal` | Mathlib |  |
| `Ordinal.isPrincipal_mul_iff_mul_left_eq` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Principal.lean`, line 300 | `thm:multiplicatively-principal` | Mathlib |  |
| `Ordinal.isPrincipal_mul_ord` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Ordinal.lean`, line 252 | `prop:ordinal-operations-cardinality` | Mathlib |  |
| `Ordinal.isPrincipal_one_iff` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Principal.lean`, line 82 | `prop:principal-ordinals` | Mathlib |  |
| `Ordinal.isPrincipal_opow_iff_zero_or_two_or_omega0_or_epsilon` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 570 | `prop:epsilon-numbers` | Mathlib |  |
| `Ordinal.isPrincipal_opow_iff_zero_or_two_or_omega0_or_omega0_opow_eq` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Principal.lean`, line 445 | `thm:exponentially-principal` | Mathlib |  |
| `Ordinal.isPrincipal_opow_ord` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Ordinal.lean`, line 232 | `prop:ordinal-operations-cardinality` | Mathlib |  |
| `Ordinal.isSuccLimit_add_iff` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 674 | `prop:limit-ordinal-arithmetic` | Mathlib |  |
| `Ordinal.isSuccLimit_iff` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 122 | `prop:successor-ordinals` | Mathlib |  |
| `Ordinal.isSuccLimit_mul_left` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 507 | `prop:limit-ordinal-arithmetic` | Mathlib |  |
| `Ordinal.isSuccLimit_mul_right` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 497 | `prop:limit-ordinal-arithmetic` | Mathlib |  |
| `Ordinal.isSuccLimit_of_isPrincipal_add` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Principal.lean`, line 169 | `prop:additively-principal-rules` | Mathlib |  |
| `Ordinal.isSuccLimit_omega0` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 918 | `prop:finite-ordinals` | Mathlib |  |
| `Ordinal.isSuccLimit_opow` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Exponential.lean`, line 167 | `prop:limit-ordinal-arithmetic` | Mathlib |  |
| `Ordinal.isSuccLimit_opow_left` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Exponential.lean`, line 170 | `prop:limit-ordinal-arithmetic` | Mathlib |  |
| `Ordinal.isSuccPrelimit_iff_omega0_dvd` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 957 | `prop:omega-arithmetic` | Mathlib |  |
| `Ordinal.isSuccPrelimit_type_lt_iff` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Basic.lean`, line 942 | `prop:successor-ordinals` | Mathlib |  |
| `Ordinal.iterate_omega0_opow_lt_epsilon_zero` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 579 | `prop:epsilon-numbers` | Mathlib |  |
| `Ordinal.iterate_veblen_lt_gamma_zero` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 672 | `prop:gamma-numbers` | Mathlib |  |
| `Ordinal.le_cof_map_of_isNormal` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Ordinal.lean`, line 219 | `prop:cofinality-ordinals` | Mathlib |  |
| `Ordinal.le_enumOrd_self` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Enum.lean`, line 89 | `prop:enumerating-function` | Mathlib |  |
| `Ordinal.le_mul_left` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 445 | `prop:ordinal-arithmetic-laws` | Mathlib |  |
| `Ordinal.le_mul_right` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 449 | `prop:ordinal-arithmetic-laws` | Mathlib |  |
| `Ordinal.le_nfp` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FixedPoint.lean`, line 268 | `thm:normal-function-fixed-points` | Mathlib |  |
| `Ordinal.le_nfpFamily` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FixedPoint.lean`, line 61 | `thm:normal-function-fixed-points` | Mathlib |  |
| `Ordinal.le_of_dvd` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 698 | `prop:ordinal-division-rules` | Mathlib |  |
| `Ordinal.le_omega_self` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Aleph.lean`, line 236 | `prop:aleph-numbers` | Mathlib |  |
| `Ordinal.le_sub_of_le` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 300 | `prop:ordinal-division-rules` | Mathlib |  |
| `Ordinal.leftDistribClass` | Mathlib | instance | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 420 | `prop:ordinal-arithmetic-laws` | Mathlib |  |
| `Ordinal.left_le_veblenWith` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 185 | `prop:veblen-functions` | Mathlib |  |
| `Ordinal.limitRecOn` | Mathlib | def | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 154 | `thm:transfinite-induction` | Mathlib |  |
| `Ordinal.limitRecOn_add_one` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 164 | `thm:transfinite-induction` | Mathlib |  |
| `Ordinal.limitRecOn_limit` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 174 | `thm:transfinite-induction` | Mathlib |  |
| `Ordinal.limitRecOn_zero` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 160 | `thm:transfinite-induction` | Mathlib |  |
| `Ordinal.log` | Mathlib | def | `Mathlib/SetTheory/Ordinal/Exponential.lean`, line 289 | `thm:ordinal-division` | Mathlib |  |
| `Ordinal.log_eq_iff` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Exponential.lean`, line 426 | `thm:ordinal-division` | Mathlib |  |
| `Ordinal.log_le_self` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Exponential.lean`, line 400 | `prop:ordinal-division-rules`, `thm:cantor-normal-form` | Mathlib |  |
| `Ordinal.log_mono_right` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Exponential.lean`, line 392 | `prop:ordinal-division-rules` | Mathlib |  |
| `Ordinal.log_opow` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Exponential.lean`, line 452 | `prop:ordinal-division-rules` | Mathlib |  |
| `Ordinal.log_opow_mul_add` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Exponential.lean`, line 436 | `prop:ordinal-division-rules` | Mathlib |  |
| `Ordinal.lt_epsilon_zero` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 575 | `prop:epsilon-numbers` | Mathlib |  |
| `Ordinal.lt_gamma_zero` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 668 | `prop:gamma-numbers` | Mathlib |  |
| `Ordinal.lt_iSup_add_one` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Family.lean`, line 71 | `prop:supremum-ordinals` | Mathlib |  |
| `Ordinal.lt_iSup_iff` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Family.lean`, line 67 | `prop:supremum-ordinals` | Mathlib |  |
| `Ordinal.lt_nfp_iff` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FixedPoint.lean`, line 271 | `thm:normal-function-fixed-points` | Mathlib |  |
| `Ordinal.lt_omega0` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 877 | `prop:finite-ordinals`, `prop:omega-arithmetic` | Mathlib |  |
| `Ordinal.lt_omega0_opow` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Exponential.lean`, line 499 | `prop:omega-arithmetic` | Mathlib |  |
| `Ordinal.lt_sub` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 292 | `prop:ordinal-division-rules` | Mathlib |  |
| `Ordinal.lt_veblen` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 371 | `thm:veblen-normal-form` | Mathlib |  |
| `Ordinal.lt_wf` | Mathlib | instance | `Mathlib/SetTheory/Ordinal/Basic.lean`, line 467 | `thm:order-type` | Mathlib |  |
| `Ordinal.mem_closure_iff_iSup` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Topology.lean`, line 80 | `prop:order-topology-ordinals` | Mathlib |  |
| `Ordinal.mem_closure_tfae` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Topology.lean`, line 49 | `prop:order-topology-ordinals` | Mathlib |  |
| `Ordinal.mem_range_deriv` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FixedPoint.lean`, line 365 | `prop:derivative-normal-function` | Mathlib |  |
| `Ordinal.mem_range_derivFamily` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FixedPoint.lean`, line 218 | `prop:derivative-normal-function`, `thm:normal-function-fixed-points` | Mathlib |  |
| `Ordinal.mem_range_epsilon` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 559 | `def:epsilon-gamma-numbers`, `prop:epsilon-numbers` | Mathlib |  |
| `Ordinal.mem_range_gamma` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 628 | `def:epsilon-gamma-numbers`, `prop:gamma-numbers` | Mathlib |  |
| `Ordinal.mem_range_veblenWith` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 92 | `prop:veblen-functions` | Mathlib |  |
| `Ordinal.mem_range_veblen_iff_le_invVeblen₁` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 438 | `thm:veblen-normal-form` | Mathlib |  |
| `Ordinal.mem_toZFSet_iff` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Ordinal.lean`, line 307 | `prop:ordinals-hierarchy`, `prop:ordinals-order-types` | Mathlib |  |
| `Ordinal.mod_eq_of_lt` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 726 | `thm:ordinal-division` | Mathlib |  |
| `Ordinal.mod_lt` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 735 | `prop:omega-arithmetic`, `thm:ordinal-division` | Mathlib |  |
| `Ordinal.monoidWithZero` | Mathlib | instance | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 401 | `prop:ordinal-arithmetic-laws` | Mathlib |  |
| `Ordinal.mulRightMono` | Mathlib | instance | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 436 | `prop:ordinal-arithmetic-laws` | Mathlib |  |
| `Ordinal.mul_add_div` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 607 | `prop:ordinal-division-rules` | Mathlib |  |
| `Ordinal.mul_add_mod_self` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 761 | `prop:ordinal-division-rules`, `thm:ordinal-division` | Mathlib |  |
| `Ordinal.mul_eq_opow_log_succ` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Principal.lean`, line 384 | `thm:multiplicatively-principal` | Mathlib |  |
| `Ordinal.mul_eq_right_iff_opow_omega0_dvd` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FixedPoint.lean`, line 467 | `prop:fixed-points-sum-product` | Mathlib |  |
| `Ordinal.mul_le_iff_le_div` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 567 | `prop:ordinal-division-rules` | Mathlib |  |
| `Ordinal.mul_le_iff_of_isSuccLimit` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 470 | `def:ordinal-arithmetic` | Mathlib |  |
| `Ordinal.mul_succ` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 424 | `def:ordinal-arithmetic` | Mathlib |  |
| `Ordinal.natCast_add_of_omega0_le` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 948 | `prop:omega-arithmetic` | Mathlib |  |
| `Ordinal.natCast_add_omega0` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 933 | `prop:omega-arithmetic` | Mathlib |  |
| `Ordinal.natCast_mul` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 821 | `prop:omega-arithmetic` | Mathlib |  |
| `Ordinal.natCast_mul_omega0` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Principal.lean`, line 326 | `prop:omega-arithmetic` | Mathlib |  |
| `Ordinal.natCast_opow_omega0` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Principal.lean`, line 465 | `prop:cantor-normal-form-arithmetic`, `prop:omega-arithmetic` | Mathlib |  |
| `Ordinal.natCast_pow` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Exponential.lean`, line 530 | `prop:omega-arithmetic` | Mathlib |  |
| `Ordinal.nfp` | Mathlib | def | `Mathlib/SetTheory/Ordinal/FixedPoint.lean`, line 246 | `thm:normal-function-fixed-points` | Mathlib |  |
| `Ordinal.nfpFamily` | Mathlib | def | `Mathlib/SetTheory/Ordinal/FixedPoint.lean`, line 54 | `thm:normal-function-fixed-points` | Mathlib |  |
| `Ordinal.nfpFamily_fp` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FixedPoint.lean`, line 98 | `thm:normal-function-fixed-points` | Mathlib |  |
| `Ordinal.nfpFamily_le_fp` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FixedPoint.lean`, line 91 | `thm:normal-function-fixed-points` | Mathlib |  |
| `Ordinal.nfpFamily_lt_ord` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Ordinal.lean`, line 310 | `prop:iteration-below-cofinality` | Mathlib |  |
| `Ordinal.nfp_add_eq_mul_omega0` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FixedPoint.lean`, line 404 | `prop:fixed-points-sum-product` | Mathlib |  |
| `Ordinal.nfp_fp` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FixedPoint.lean`, line 307 | `thm:normal-function-fixed-points` | Mathlib |  |
| `Ordinal.nfp_le_fp` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FixedPoint.lean`, line 304 | `thm:normal-function-fixed-points` | Mathlib |  |
| `Ordinal.nfp_mul_eq_opow_omega0` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FixedPoint.lean`, line 445 | `prop:fixed-points-sum-product` | Mathlib |  |
| `Ordinal.nfp_mul_opow_omega0_add` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FixedPoint.lean`, line 487 | `prop:fixed-points-sum-product` | Mathlib |  |
| `Ordinal.noZeroDivisors` | Mathlib | instance | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 405 | `prop:ordinal-arithmetic-laws` | Mathlib |  |
| `Ordinal.not_bddAbove_fp` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FixedPoint.lean`, line 318 | `thm:normal-function-fixed-points` | Mathlib |  |
| `Ordinal.not_bddAbove_fp_family` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FixedPoint.lean`, line 121 | `thm:normal-function-fixed-points` | Mathlib |  |
| `Ordinal.not_bddAbove_setOfPred_isPrincipal` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Principal.lean`, line 140 | `prop:principal-ordinals` | Mathlib |  |
| `Ordinal.omega` | Mathlib | def | `Mathlib/SetTheory/Cardinal/Aleph.lean`, line 205 | `def:aleph-numbers` | Mathlib |  |
| `Ordinal.omega0` | Mathlib | def | `Mathlib/SetTheory/Ordinal/Basic.lean`, line 765 | `def:ordinal` | Mathlib |  |
| `Ordinal.omega0_le_of_isSuccLimit` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 930 | `prop:finite-ordinals` | Mathlib |  |
| `Ordinal.omega0_lt_and_isPrincipal_opow_iff` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Principal.lean`, line 423 | `thm:exponentially-principal` | Mathlib |  |
| `Ordinal.omega0_lt_epsilon` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 584 | `prop:epsilon-numbers` | Mathlib |  |
| `Ordinal.one_add_of_omega0_le` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 952 | `prop:omega-arithmetic` | Mathlib |  |
| `Ordinal.one_lt_cof_iff` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Ordinal.lean`, line 112 | `prop:cofinality-ordinals` | Mathlib |  |
| `Ordinal.one_opow` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Exponential.lean`, line 87 | `prop:ordinal-arithmetic-laws` | Mathlib |  |
| `Ordinal.op_eq_self_of_isPrincipal` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Principal.lean`, line 92 | `prop:principal-ordinals` | Mathlib |  |
| `Ordinal.opow_add` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Exponential.lean`, line 219 | `prop:ordinal-arithmetic-laws` | Mathlib |  |
| `Ordinal.opow_add_one` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Exponential.lean`, line 59 | `def:ordinal-arithmetic` | Mathlib |  |
| `Ordinal.opow_le_iff_le_log` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Exponential.lean`, line 318 | `prop:ordinal-division-rules`, `thm:cantor-normal-form`, `thm:ordinal-division` | Mathlib |  |
| `Ordinal.opow_le_opow_left` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Exponential.lean`, line 184 | `prop:ordinal-arithmetic-laws` | Mathlib |  |
| `Ordinal.opow_le_opow_right` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Exponential.lean`, line 178 | `prop:ordinal-arithmetic-laws` | Mathlib |  |
| `Ordinal.opow_limit` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Exponential.lean`, line 69 | `def:ordinal-arithmetic` | Mathlib |  |
| `Ordinal.opow_lt_opow_iff_right` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Exponential.lean`, line 129 | `prop:ordinal-arithmetic-laws` | Mathlib |  |
| `Ordinal.opow_mul` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Exponential.lean`, line 248 | `prop:ordinal-arithmetic-laws` | Mathlib |  |
| `Ordinal.opow_mul_add_lt_opow` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Exponential.lean`, line 273 | `prop:ordinal-division-rules` | Mathlib |  |
| `Ordinal.opow_one` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Exponential.lean`, line 83 | `prop:ordinal-arithmetic-laws` | Mathlib |  |
| `Ordinal.opow_pos` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Exponential.lean`, line 96 | `prop:ordinal-arithmetic-laws` | Mathlib |  |
| `Ordinal.opow_zero` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Exponential.lean`, line 53 | `def:ordinal-arithmetic`, `prop:ordinal-arithmetic-laws` | Mathlib |  |
| `Ordinal.ord_cof_le` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Ordinal.lean`, line 81 | `prop:cofinality-ordinals` | Mathlib |  |
| `Ordinal.rank_toZFSet` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Ordinal.lean`, line 314 | `prop:ordinals-hierarchy`, `prop:ordinals-order-types` | Mathlib |  |
| `Ordinal.right_le_opow` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Exponential.lean`, line 212 | `prop:ordinal-arithmetic-laws` | Mathlib |  |
| `Ordinal.sSup_ord` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Family.lean`, line 121 | `thm:cardinal-comparability` | Mathlib |  |
| `Ordinal.sub_sub` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 321 | `prop:ordinal-division-rules` | Mathlib |  |
| `Ordinal.toZFSet` | Mathlib | def | `Mathlib/SetTheory/ZFC/Ordinal.lean`, line 300 | `prop:ordinals-order-types` | Mathlib |  |
| `Ordinal.toZFSetIso` | Mathlib | def | `Mathlib/SetTheory/ZFC/Ordinal.lean`, line 390 | `def:ordinal`, `prop:ordinals-as-sets`, `prop:ordinals-order-types` | Mathlib |  |
| `Ordinal.toZFSet_injective` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Ordinal.lean`, line 347 | `prop:ordinals-order-types` | Mathlib |  |
| `Ordinal.toZFSet_mem_toZFSet_iff` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Ordinal.lean`, line 333 | `prop:ordinals-order-types` | Mathlib |  |
| `Ordinal.toZFSet_subset_vonNeumann` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/VonNeumann.lean`, line 134 | `prop:ordinals-hierarchy` | Mathlib |  |
| `Ordinal.type` | Mathlib | def | `Mathlib/SetTheory/Ordinal/Basic.lean`, line 112 | `def:ordinal` | Mathlib |  |
| `Ordinal.type_eq` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Basic.lean`, line 131 | `prop:order-type-comparison`, `prop:ordinals-as-sets`, `prop:ordinals-order-types`, `thm:order-type` | Mathlib |  |
| `Ordinal.type_eq_zero_iff_isEmpty` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Basic.lean`, line 153 | `prop:successor-ordinals` | Mathlib |  |
| `Ordinal.type_fin` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Basic.lean`, line 1292 | `prop:finite-ordinals` | Mathlib |  |
| `Ordinal.type_fintype` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Basic.lean`, line 1289 | `prop:finite-ordinals` | Mathlib |  |
| `Ordinal.type_le_iff` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Basic.lean`, line 312 | `prop:order-type-comparison` | Mathlib |  |
| `Ordinal.type_le_iff'` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Basic.lean`, line 316 | `prop:order-type-comparison` | Mathlib |  |
| `Ordinal.type_lt_Iio` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Basic.lean`, line 639 | `prop:ordinals-as-sets`, `thm:order-type` | Mathlib |  |
| `Ordinal.type_lt_iff` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Basic.lean`, line 320 | `prop:order-type-comparison`, `prop:ordinals-order-types` | Mathlib |  |
| `Ordinal.type_lt_mem_range_succ_iff` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Basic.lean`, line 923 | `prop:successor-ordinals` | Mathlib |  |
| `Ordinal.type_nat_lt` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Basic.lean`, line 773 | `prop:finite-ordinals` | Mathlib |  |
| `Ordinal.type_prod_lex` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Arithmetic.lean`, line 387 | `def:ordinal-arithmetic`, `prop:order-type-sum-product` | Mathlib |  |
| `Ordinal.type_set_le` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Basic.lean`, line 324 | `prop:order-type-comparison` | Mathlib |  |
| `Ordinal.type_subrel` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Basic.lean`, line 354 | `thm:order-type` | Mathlib |  |
| `Ordinal.type_sum_lex` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Basic.lean`, line 815 | `def:ordinal-arithmetic`, `prop:order-type-sum-product` | Mathlib |  |
| `Ordinal.typein` | Mathlib | def | `Mathlib/SetTheory/Ordinal/Basic.lean`, line 340 | `thm:order-type` | Mathlib |  |
| `Ordinal.typein_lt_type` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Basic.lean`, line 362 | `prop:order-type-comparison` | Mathlib |  |
| `Ordinal.typein_lt_typein` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Basic.lean`, line 371 | `prop:order-type-comparison` | Mathlib |  |
| `Ordinal.typein_surj` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Basic.lean`, line 390 | `prop:order-type-comparison` | Mathlib |  |
| `Ordinal.veblen` | Mathlib | def | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 277 | `def:veblen-functions` | Mathlib |  |
| `Ordinal.veblenWith` | Mathlib | def | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 64 | `def:veblen-functions` | Mathlib |  |
| `Ordinal.veblenWith_add_one` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 114 | `prop:veblen-functions` | Mathlib |  |
| `Ordinal.veblenWith_eq_veblenWith_iff` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 259 | `prop:veblen-functions` | Mathlib |  |
| `Ordinal.veblenWith_le_veblenWith_iff` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 249 | `prop:veblen-functions` | Mathlib |  |
| `Ordinal.veblenWith_left_monotone` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 153 | `prop:veblen-functions` | Mathlib |  |
| `Ordinal.veblenWith_lt_veblenWith_iff` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 239 | `prop:veblen-functions` | Mathlib |  |
| `Ordinal.veblenWith_of_ne_zero` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 72 | `def:veblen-functions` | Mathlib |  |
| `Ordinal.veblenWith_veblenWith_of_lt` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 97 | `prop:veblen-functions` | Mathlib |  |
| `Ordinal.veblenWith_zero` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 69 | `def:veblen-functions` | Mathlib |  |
| `Ordinal.veblen_eq_opow_iff` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 513 | `thm:veblen-normal-form` | Mathlib |  |
| `Ordinal.veblen_invVeblen₁_invVeblen₂` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 473 | `thm:veblen-normal-form` | Mathlib |  |
| `Ordinal.veblen_mem_range_opow` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 302 | `thm:veblen-normal-form` | Mathlib |  |
| `Ordinal.veblen_of_ne_zero` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 287 | `def:veblen-functions` | Mathlib |  |
| `Ordinal.veblen_zero` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Veblen.lean`, line 281 | `def:veblen-functions` | Mathlib |  |
| `Ordinal.zero_opow` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Exponential.lean`, line 49 | `def:ordinal-arithmetic`, `prop:ordinal-arithmetic-laws` | Mathlib |  |
| `OrdinalApprox.exists_lfpApprox_eq_lfpApprox` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FixedPointApproximants.lean`, line 182 | `thm:fixed-points-iteration` | Mathlib |  |
| `OrdinalApprox.gfpApprox` | Mathlib | def | `Mathlib/SetTheory/Ordinal/FixedPointApproximants.lean`, line 255 | `def:transfinite-iteration` | Mathlib |  |
| `OrdinalApprox.gfpApprox_ord_eq_gfp` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FixedPointApproximants.lean`, line 328 | `thm:fixed-points-iteration` | Mathlib |  |
| `OrdinalApprox.lfpApprox` | Mathlib | def | `Mathlib/SetTheory/Ordinal/FixedPointApproximants.lean`, line 77 | `def:transfinite-iteration` | Mathlib |  |
| `OrdinalApprox.lfpApprox_add_one` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FixedPointApproximants.lean`, line 100 | `thm:fixed-points-iteration` | Mathlib |  |
| `OrdinalApprox.lfpApprox_eq_of_mem_fixedPoints` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FixedPointApproximants.lean`, line 129 | `thm:fixed-points-iteration` | Mathlib |  |
| `OrdinalApprox.lfpApprox_le_of_mem_fixedPoints` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FixedPointApproximants.lean`, line 203 | `thm:fixed-points-iteration` | Mathlib |  |
| `OrdinalApprox.lfpApprox_mem_fixedPoints_of_eq` | Mathlib | lemma | `Mathlib/SetTheory/Ordinal/FixedPointApproximants.lean`, line 154 | `thm:fixed-points-iteration` | Mathlib |  |
| `OrdinalApprox.lfpApprox_mono_left` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FixedPointApproximants.lean`, line 116 | `thm:fixed-points-iteration` | Mathlib |  |
| `OrdinalApprox.lfpApprox_mono_mid` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FixedPointApproximants.lean`, line 122 | `thm:fixed-points-iteration` | Mathlib |  |
| `OrdinalApprox.lfpApprox_mono_right` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FixedPointApproximants.lean`, line 81 | `thm:fixed-points-iteration` | Mathlib |  |
| `OrdinalApprox.lfpApprox_of_isSuccLimit` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FixedPointApproximants.lean`, line 107 | `thm:fixed-points-iteration` | Mathlib |  |
| `OrdinalApprox.lfpApprox_ord_eq_lfp` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FixedPointApproximants.lean`, line 213 | `thm:fixed-points-iteration` | Mathlib |  |
| `OrdinalApprox.lfpApprox_ord_mem_fixedPoint` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FixedPointApproximants.lean`, line 194 | `thm:fixed-points-iteration` | Mathlib |  |
| `OrdinalApprox.lfpApprox_zero` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FixedPointApproximants.lean`, line 87 | `thm:fixed-points-iteration` | Mathlib |  |
| `OrdinalApprox.nextFixed_eq_iSup_lfpApprox` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/FixedPointApproximants.lean`, line 241 | `thm:fixed-points-iteration` | Mathlib |  |
| `PFun.fix` | Mathlib | def | `Mathlib/Data/PFun.lean`, line 257 | `prop:partial-recursive-closure` | Mathlib |  |
| `PSet` | Mathlib | structure | `Mathlib/SetTheory/ZFC/PSet.lean`, line 45 | `def:pre-set` | Mathlib |  |
| `PSet.Equiv` | Mathlib | def | `Mathlib/SetTheory/ZFC/PSet.lean`, line 66 | `def:extensional-equivalence` | Mathlib |  |
| `PSet.Equiv.refl` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/PSet.lean`, line 81 | `prop:pre-set-equivalence` | Mathlib |  |
| `PSet.Equiv.symm` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/PSet.lean`, line 99 | `prop:pre-set-equivalence` | Mathlib |  |
| `PSet.Equiv.trans` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/PSet.lean`, line 106 | `prop:pre-set-equivalence` | Mathlib |  |
| `PSet.Mem` | Mathlib | def | `Mathlib/SetTheory/ZFC/PSet.lean`, line 164 | `def:extensional-equivalence` | Mathlib |  |
| `PSet.Mem.congr_left` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/PSet.lean`, line 201 | `prop:pre-set-equivalence` | Mathlib |  |
| `PSet.Mem.congr_right` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/PSet.lean`, line 184 | `prop:pre-set-equivalence` | Mathlib |  |
| `PSet.equiv_iff` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/PSet.lean`, line 69 | `def:extensional-equivalence` | Mathlib |  |
| `PSet.equiv_iff_mem` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/PSet.lean`, line 193 | `prop:pre-set-equivalence` | Mathlib |  |
| `PSet.mem_def` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/PSet.lean`, line 170 | `def:extensional-equivalence` | Mathlib |  |
| `PSet.mem_wf` | Mathlib | instance | `Mathlib/SetTheory/ZFC/PSet.lean`, line 219 | `prop:pre-set-equivalence` | Mathlib |  |
| `Partrec` | Mathlib | def | `Mathlib/Computability/Partrec.lean`, line 231 | `def:partial-recursive` | Mathlib |  |
| `Partrec.bind` | Mathlib | theorem | `Mathlib/Computability/Partrec.lean`, line 405 | `prop:partial-recursive-closure` | Mathlib |  |
| `Partrec.bind_decode₂_iff` | Mathlib | theorem | `Mathlib/Computability/Partrec.lean`, line 524 | `prop:partial-recursive-closure` | Mathlib |  |
| `Partrec.comp` | Mathlib | theorem | `Mathlib/Computability/Partrec.lean`, line 425 | `prop:partial-recursive-closure` | Mathlib |  |
| `Partrec.cond` | Mathlib | theorem | `Mathlib/Computability/RE.lean`, line 113 | `prop:partial-recursive-cases` | Mathlib |  |
| `Partrec.dom_re` | Mathlib | theorem | `Mathlib/Computability/RE.lean`, line 167 | `def:enumerable-set`, `prop:enumerable-set-closure` | Mathlib |  |
| `Partrec.fix` | Mathlib | theorem | `Mathlib/Computability/Partrec.lean`, line 769 | `prop:partial-recursive-closure` | Mathlib |  |
| `Partrec.map` | Mathlib | theorem | `Mathlib/Computability/Partrec.lean`, line 410 | `prop:partial-recursive-closure` | Mathlib |  |
| `Partrec.merge` | Mathlib | theorem | `Mathlib/Computability/RE.lean`, line 99 | `prop:merging-partial-functions` | Mathlib |  |
| `Partrec.merge'` | Mathlib | theorem | `Mathlib/Computability/RE.lean`, line 71 | `prop:merging-partial-functions` | Mathlib |  |
| `Partrec.nat_iff` | Mathlib | theorem | `Mathlib/Computability/Partrec.lean`, line 431 | `prop:partial-recursive-closure` | Mathlib |  |
| `Partrec.nat_rec` | Mathlib | theorem | `Mathlib/Computability/Partrec.lean`, line 417 | `prop:partial-recursive-closure` | Mathlib |  |
| `Partrec.none` | Mathlib | theorem | `Mathlib/Computability/Partrec.lean`, line 391 | `prop:partial-recursive-closure` | Mathlib |  |
| `Partrec.recursiveIn` | Mathlib | lemma | `Mathlib/Computability/RecursiveIn.lean`, line 154 | `prop:recursive-in-basic` | Mathlib |  |
| `Partrec.rfind` | Mathlib | theorem | `Mathlib/Computability/Partrec.lean`, line 499 | `prop:partial-recursive-closure` | Mathlib |  |
| `Partrec.rfindOpt` | Mathlib | theorem | `Mathlib/Computability/Partrec.lean`, line 505 | `prop:partial-recursive-closure` | Mathlib |  |
| `Partrec.sumCasesOn` | Mathlib | theorem | `Mathlib/Computability/RE.lean`, line 121 | `prop:partial-recursive-cases` | Mathlib |  |
| `Partrec.turingReducible` | Mathlib | lemma | `Mathlib/Computability/TuringDegree.lean`, line 60 | `thm:turing-degrees-order`, `thm:turing-preorder` | Mathlib |  |
| `Partrec₂` | Mathlib | def | `Mathlib/Computability/Partrec.lean`, line 236 | `def:partial-recursive` | Mathlib |  |
| `Partrec₂.comp` | Mathlib | theorem | `Mathlib/Computability/Partrec.lean`, line 450 | `prop:partial-recursive-closure` | Mathlib |  |
| `Pell.dvd_of_ysq_dvd` | Mathlib | theorem | `Mathlib/NumberTheory/PellMatiyasevic.lean`, line 423 | `prop:pell-congruences` | Mathlib |  |
| `Pell.eq_pell` | Mathlib | theorem | `Mathlib/NumberTheory/PellMatiyasevic.lean`, line 294 | `thm:pell-solutions` | Mathlib |  |
| `Pell.eq_pow_of_pell` | Mathlib | theorem | `Mathlib/NumberTheory/PellMatiyasevic.lean`, line 824 | `thm:power-pell-criterion` | Mathlib |  |
| `Pell.eq_pow_of_pell_lem` | Mathlib | theorem | `Mathlib/NumberTheory/PellMatiyasevic.lean`, line 813 | `thm:power-pell-criterion` | Mathlib |  |
| `Pell.matiyasevic` | Mathlib | theorem | `Mathlib/NumberTheory/PellMatiyasevic.lean`, line 724 | `thm:pell-index-criterion` | Mathlib |  |
| `Pell.modEq_of_xn_modEq` | Mathlib | theorem | `Mathlib/NumberTheory/PellMatiyasevic.lean`, line 687 | `lem:pell-index` | Mathlib |  |
| `Pell.n_lt_xn` | Mathlib | theorem | `Mathlib/NumberTheory/PellMatiyasevic.lean`, line 227 | `prop:pell-basic` | Mathlib |  |
| `Pell.pell` | Mathlib | def | `Mathlib/NumberTheory/PellMatiyasevic.lean`, line 95 | `def:pell-sequences` | Mathlib |  |
| `Pell.pell_eq` | Mathlib | theorem | `Mathlib/NumberTheory/PellMatiyasevic.lean`, line 203 | `prop:pell-basic`, `thm:pell-solutions` | Mathlib |  |
| `Pell.strictMono_x` | Mathlib | theorem | `Mathlib/NumberTheory/PellMatiyasevic.lean`, line 351 | `prop:pell-basic`, `thm:pell-solutions` | Mathlib |  |
| `Pell.strictMono_y` | Mathlib | theorem | `Mathlib/NumberTheory/PellMatiyasevic.lean`, line 341 | `prop:pell-basic` | Mathlib |  |
| `Pell.x_sub_y_dvd_pow` | Mathlib | theorem | `Mathlib/NumberTheory/PellMatiyasevic.lean`, line 484 | `prop:pell-congruences` | Mathlib |  |
| `Pell.xn` | Mathlib | def | `Mathlib/NumberTheory/PellMatiyasevic.lean`, line 100 | `def:pell-sequences` | Mathlib |  |
| `Pell.xn_add` | Mathlib | theorem | `Mathlib/NumberTheory/PellMatiyasevic.lean`, line 309 | `prop:pell-basic` | Mathlib |  |
| `Pell.xn_ge_a_pow` | Mathlib | theorem | `Mathlib/NumberTheory/PellMatiyasevic.lean`, line 221 | `prop:pell-basic` | Mathlib |  |
| `Pell.xn_modEq_x2n_add` | Mathlib | theorem | `Mathlib/NumberTheory/PellMatiyasevic.lean`, line 506 | `prop:pell-congruences` | Mathlib |  |
| `Pell.xn_modEq_x2n_sub` | Mathlib | theorem | `Mathlib/NumberTheory/PellMatiyasevic.lean`, line 528 | `prop:pell-congruences` | Mathlib |  |
| `Pell.xn_modEq_x4n_add` | Mathlib | theorem | `Mathlib/NumberTheory/PellMatiyasevic.lean`, line 535 | `prop:pell-congruences` | Mathlib |  |
| `Pell.xn_modEq_x4n_sub` | Mathlib | theorem | `Mathlib/NumberTheory/PellMatiyasevic.lean`, line 541 | `prop:pell-congruences` | Mathlib |  |
| `Pell.xn_succ` | Mathlib | theorem | `Mathlib/NumberTheory/PellMatiyasevic.lean`, line 122 | `def:pell-sequences`, `prop:pell-basic` | Mathlib |  |
| `Pell.xn_succ_succ` | Mathlib | theorem | `Mathlib/NumberTheory/PellMatiyasevic.lean`, line 447 | `prop:pell-basic` | Mathlib |  |
| `Pell.xy_coprime` | Mathlib | theorem | `Mathlib/NumberTheory/PellMatiyasevic.lean`, line 335 | `prop:pell-basic` | Mathlib |  |
| `Pell.xy_modEq_of_modEq` | Mathlib | theorem | `Mathlib/NumberTheory/PellMatiyasevic.lean`, line 712 | `prop:pell-basic` | Mathlib |  |
| `Pell.xy_modEq_yn` | Mathlib | theorem | `Mathlib/NumberTheory/PellMatiyasevic.lean`, line 390 | `prop:pell-congruences` | Mathlib |  |
| `Pell.xz_sub` | Mathlib | theorem | `Mathlib/NumberTheory/PellMatiyasevic.lean`, line 326 | `prop:pell-basic` | Mathlib |  |
| `Pell.y_dvd_iff` | Mathlib | theorem | `Mathlib/NumberTheory/PellMatiyasevic.lean`, line 372 | `prop:pell-congruences` | Mathlib |  |
| `Pell.yn` | Mathlib | def | `Mathlib/NumberTheory/PellMatiyasevic.lean`, line 104 | `def:pell-sequences` | Mathlib |  |
| `Pell.yn_add` | Mathlib | theorem | `Mathlib/NumberTheory/PellMatiyasevic.lean`, line 315 | `prop:pell-basic` | Mathlib |  |
| `Pell.yn_ge_n` | Mathlib | theorem | `Mathlib/NumberTheory/PellMatiyasevic.lean`, line 362 | `prop:pell-basic` | Mathlib |  |
| `Pell.yn_modEq_a_sub_one` | Mathlib | theorem | `Mathlib/NumberTheory/PellMatiyasevic.lean`, line 459 | `prop:pell-basic` | Mathlib |  |
| `Pell.yn_modEq_two` | Mathlib | theorem | `Mathlib/NumberTheory/PellMatiyasevic.lean`, line 467 | `prop:pell-basic` | Mathlib |  |
| `Pell.yn_succ` | Mathlib | theorem | `Mathlib/NumberTheory/PellMatiyasevic.lean`, line 126 | `def:pell-sequences` | Mathlib |  |
| `Pell.yn_succ_succ` | Mathlib | theorem | `Mathlib/NumberTheory/PellMatiyasevic.lean`, line 450 | `prop:pell-basic` | Mathlib |  |
| `Pell.ysq_dvd_yy` | Mathlib | theorem | `Mathlib/NumberTheory/PellMatiyasevic.lean`, line 418 | `prop:pell-congruences` | Mathlib |  |
| `Pell.yz_sub` | Mathlib | theorem | `Mathlib/NumberTheory/PellMatiyasevic.lean`, line 331 | `prop:pell-basic` | Mathlib |  |
| `Perfect` | Mathlib | structure | `Mathlib/Topology/Perfect.lean`, line 84 | `def:perfect-set` | Mathlib |  |
| `Perfect.closure_nhds_inter` | Mathlib | theorem | `Mathlib/Topology/Perfect.lean`, line 161 | `prop:preperfect-basic` | Mathlib |  |
| `Perfect.exists_nat_bool_injection` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/Perfect.lean`, line 78 | `thm:perfect-cantor` | Mathlib |  |
| `Perfect.small_diam_splitting` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/Perfect.lean`, line 61 | `lem:perfect-small-diam-splitting` | Mathlib |  |
| `Perfect.splitting` | Mathlib | theorem | `Mathlib/Topology/Perfect.lean`, line 171 | `lem:perfect-splitting` | Mathlib |  |
| `PerfectSpace` | Mathlib | class | `Mathlib/Topology/Perfect.lean`, line 103 | `def:perfect-set` | Mathlib |  |
| `PerfectSpace.univ_perfect` | Mathlib | theorem | `Mathlib/Topology/Perfect.lean`, line 106 | `def:perfect-set` | Mathlib |  |
| `PerfectlyNormalSpace` | Mathlib | class | `Mathlib/Topology/Separation/GDelta.lean`, line 65 | `prop:closed-gdelta` | Mathlib |  |
| `Pi.isTopologicalGroup` | Mathlib | instance | `Mathlib/Topology/Algebra/Group/Basic.lean`, line 227 | `prop:product-groups` | Mathlib |  |
| `Pi.locallyCompactSpace` | Mathlib | instance | `Mathlib/Topology/Compactness/LocallyCompact.lean`, line 114 | `prop:locally-compact-permanence` | Mathlib |  |
| `Pi.locallyCompactSpace_of_finite` | Mathlib | instance | `Mathlib/Topology/Compactness/LocallyCompact.lean`, line 103 | `prop:locally-compact-permanence` | Mathlib |  |
| `Pi.locallyConvexSpace` | Mathlib | instance | `Mathlib/Topology/Algebra/Module/LocallyConvex.lean`, line 215 | `ex:locally-convex-spaces` | Mathlib |  |
| `Pi.topologicalSpace` | Mathlib | instance | `Mathlib/Topology/Constructions.lean`, line 64 | `def:product-topology` | Mathlib |  |
| `Pi.wellQuasiOrderedLE` | Mathlib | instance | `Mathlib/Order/WellQuasiOrder.lean`, line 212 | `lem:minimal-elements-natural-tuples` | Mathlib |  |
| `PiCountable.dist` | Mathlib | def | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 923 | `def:countable-product-metric` | Mathlib |  |
| `PiCountable.dist_eq_tsum` | Mathlib | lemma | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 928 | `def:countable-product-metric` | Mathlib |  |
| `PiCountable.dist_le_dist_pi_of_dist_lt` | Mathlib | lemma | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 941 | `prop:countable-product-metric` | Mathlib |  |
| `PiCountable.dist_summable` | Mathlib | lemma | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 931 | `def:countable-product-metric` | Mathlib |  |
| `PiCountable.edist` | Mathlib | def | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 808 | `def:countable-product-metric` | Mathlib |  |
| `PiCountable.emetricSpace` | Mathlib | def | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 907 | `prop:countable-product-metric` | Mathlib |  |
| `PiCountable.metricSpace` | Mathlib | def | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 968 | `prop:countable-product-metric` | Mathlib |  |
| `PiCountable.min_dist_le_dist_pi` | Mathlib | lemma | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 937 | `prop:countable-product-metric` | Mathlib |  |
| `PiCountable.pseudoMetricSpace` | Mathlib | def | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 949 | `prop:countable-product-metric` | Mathlib |  |
| `PiNat.completeSpace` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 454 | `prop:first-difference-metric` | Mathlib |  |
| `PiNat.cylinder` | Mathlib | def | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 116 | `def:cylinder` | Mathlib |  |
| `PiNat.cylinder_anti` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 127 | `prop:cylinders` | Mathlib |  |
| `PiNat.cylinder_eq_res` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 241 | `def:cylinder` | Mathlib |  |
| `PiNat.cylinder_zero` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 125 | `prop:cylinders` | Mathlib |  |
| `PiNat.dist` | Mathlib | def | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 263 | `def:first-difference-metric` | Mathlib |  |
| `PiNat.dist_comm` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 273 | `prop:first-difference-metric` | Mathlib |  |
| `PiNat.dist_eq_of_ne` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 268 | `def:first-difference-metric` | Mathlib |  |
| `PiNat.dist_le_one` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 282 | `prop:first-difference-metric` | Mathlib |  |
| `PiNat.dist_triangle_nonarch` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 288 | `prop:first-difference-metric` | Mathlib |  |
| `PiNat.exists_lipschitz_retraction_of_isClosed` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 579 | `thm:retraction` | Mathlib |  |
| `PiNat.exists_retraction_of_isClosed` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 683 | `thm:retraction` | Mathlib |  |
| `PiNat.exists_retraction_subtype_of_isClosed` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 688 | `thm:retraction` | Mathlib |  |
| `PiNat.firstDiff` | Mathlib | def | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 79 | `def:cylinder` | Mathlib |  |
| `PiNat.firstDiff_comm` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 97 | `prop:cylinders` | Mathlib |  |
| `PiNat.isOpen_cylinder` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 351 | `prop:cylinders` | Mathlib |  |
| `PiNat.isOpen_iff_dist` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 379 | `prop:first-difference-metric` | Mathlib |  |
| `PiNat.isTopologicalBasis_cylinders` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 355 | `prop:cylinders` | Mathlib |  |
| `PiNat.lipschitz_with_one_iff_forall_dist_image_le_of_mem_cylinder` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 331 | `prop:lipschitz-cylinders` | Mathlib |  |
| `PiNat.mem_cylinder_comm` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 151 | `prop:cylinders` | Mathlib |  |
| `PiNat.mem_cylinder_iff` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 131 | `def:cylinder` | Mathlib |  |
| `PiNat.mem_cylinder_iff_dist_le` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 308 | `prop:first-difference-metric` | Mathlib |  |
| `PiNat.mem_cylinder_iff_eq` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 136 | `prop:cylinders` | Mathlib |  |
| `PiNat.mem_cylinder_iff_le_firstDiff` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 154 | `prop:cylinders` | Mathlib |  |
| `PiNat.metricSpace` | Mathlib | def | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 405 | `def:first-difference-metric` | Mathlib |  |
| `PiNat.metricSpaceNatNat` | Mathlib | def | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 449 | `def:first-difference-metric` | Mathlib |  |
| `PiNat.metricSpaceOfDiscreteUniformity` | Mathlib | def | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 413 | `def:first-difference-metric` | Mathlib |  |
| `PiNat.min_firstDiff_le` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 101 | `prop:cylinders` | Mathlib |  |
| `PiNat.res` | Mathlib | def | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 198 | `def:cylinder` | Mathlib |  |
| `PointwiseConvergenceCLM` | Mathlib | abbrev | `Mathlib/Topology/Algebra/Module/Spaces/PointwiseConvergenceCLM.lean`, line 59 | `def:s-topology` | Mathlib |  |
| `PointwiseConvergenceCLM.equivWeakDual` | Mathlib | def | `Mathlib/Topology/Algebra/Module/Spaces/PointwiseConvergenceCLM.lean`, line 163 | `prop:s-topology` | Mathlib |  |
| `PointwiseConvergenceCLM.withSeminorms` | Mathlib | lemma | `Mathlib/Analysis/LocallyConvex/PointwiseConvergence.lean`, line 65 | `prop:s-topology` | Mathlib |  |
| `PolishSpace` | Mathlib | class | `Mathlib/Topology/MetricSpace/Polish.lean`, line 65 | `def:polish-space` | Mathlib |  |
| `PolishSpace.Equiv.measurableEquiv` | Mathlib | def | `Mathlib/MeasureTheory/Constructions/Polish/Basic.lean`, line 1210 | `thm:isomorphism-theorem` | Mathlib |  |
| `PolishSpace.IsClopenable` | Mathlib | def | `Mathlib/Topology/MetricSpace/Polish.lean`, line 334 | `def:clopenable` | Mathlib |  |
| `PolishSpace.IsClopenable.compl` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/Polish.lean`, line 359 | `prop:clopenable` | Mathlib |  |
| `PolishSpace.IsClopenable.iUnion` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/Polish.lean`, line 369 | `prop:clopenable` | Mathlib |  |
| `PolishSpace.borelSchroederBernstein` | Mathlib | def | `Mathlib/MeasureTheory/Constructions/Polish/Basic.lean`, line 1186 | `thm:borel-schroeder-bernstein` | Mathlib |  |
| `PolishSpace.exists_nat_nat_continuous_surjective` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/Polish.lean`, line 77 | `thm:baire-space-surjection` | Mathlib |  |
| `PolishSpace.exists_polishSpace_forall_le` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/Polish.lean`, line 133 | `lem:join-polish-topologies` | Mathlib |  |
| `PolishSpace.iInf` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/Polish.lean`, line 116 | `lem:join-polish-topologies` | Mathlib |  |
| `PolishSpace.measurableEquivNatBoolOfNotCountable` | Mathlib | def | `Mathlib/MeasureTheory/Constructions/Polish/Basic.lean`, line 1193 | `thm:isomorphism-theorem` | Mathlib |  |
| `PolishSpace.measurableEquivOfNotCountable` | Mathlib | def | `Mathlib/MeasureTheory/Constructions/Polish/Basic.lean`, line 1205 | `thm:isomorphism-theorem` | Mathlib |  |
| `Poly` | Mathlib | def | `Mathlib/NumberTheory/Dioph.lean`, line 93 | `def:diophantine-set` | Mathlib |  |
| `PolynormableSpace` | Mathlib | class | `Mathlib/Analysis/LocallyConvex/WithSeminorms.lean`, line 309 | `def:seminorm-topology` | Mathlib |  |
| `PolynormableSpace.banach_steinhaus` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/Barrelled.lean`, line 192 | `thm:barrelled-banach-steinhaus` | Mathlib |  |
| `PolynormableSpace.withSeminorms` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/WithSeminorms.lean`, line 320 | `thm:locally-convex-seminorms` | Mathlib |  |
| `Preorder.topology` | Mathlib | def | `Mathlib/Topology/Order/Basic.lean`, line 67 | `def:order-topology-ordinals` | Mathlib |  |
| `Preperfect` | Mathlib | def | `Mathlib/Topology/Perfect.lean`, line 77 | `def:preperfect` | Mathlib |  |
| `Preperfect.open_inter` | Mathlib | theorem | `Mathlib/Topology/Perfect.lean`, line 114 | `prop:preperfect-basic` | Mathlib |  |
| `Preperfect.perfect_closure` | Mathlib | theorem | `Mathlib/Topology/Perfect.lean`, line 122 | `prop:preperfect-basic` | Mathlib |  |
| `Primcodable` | Mathlib | class | `Mathlib/Computability/Primrec/Basic.lean`, line 131 | `def:primitive-recursive` | Mathlib |  |
| `Primcodable.list` | Mathlib | instance | `Mathlib/Computability/Primrec/List.lean`, line 108 | `def:standard-codings`, `prop:finite-sequences-primitive-recursive` | Mathlib |  |
| `Primcodable.mem_range_encode` | Mathlib | theorem | `Mathlib/Computability/Primrec/Basic.lean`, line 829 | `def:primitive-recursive` | Mathlib |  |
| `Primcodable.option` | Mathlib | instance | `Mathlib/Computability/Primrec/Basic.lean`, line 156 | `def:standard-codings`, `prop:standard-codings-products` | Mathlib |  |
| `Primcodable.prod` | Mathlib | instance | `Mathlib/Computability/Primrec/Basic.lean`, line 268 | `def:standard-codings`, `prop:standard-codings-products` | Mathlib |  |
| `Primcodable.subtype` | Mathlib | def | `Mathlib/Computability/Primrec/Basic.lean`, line 809 | `def:standard-codings`, `prop:standard-codings-products` | Mathlib |  |
| `Primcodable.sum` | Mathlib | instance | `Mathlib/Computability/Primrec/Basic.lean`, line 750 | `def:standard-codings`, `prop:standard-codings-products` | Mathlib |  |
| `Primrec` | Mathlib | def | `Mathlib/Computability/Primrec/Basic.lean`, line 174 | `def:primitive-recursive` | Mathlib |  |
| `Primrec.comp` | Mathlib | theorem | `Mathlib/Computability/Primrec/Basic.lean`, line 215 | `prop:primitive-recursive-encoded` | Mathlib |  |
| `Primrec.const` | Mathlib | theorem | `Mathlib/Computability/Primrec/Basic.lean`, line 208 | `prop:primitive-recursive-encoded` | Mathlib |  |
| `Primrec.decode` | Mathlib | theorem | `Mathlib/Computability/Primrec/Basic.lean`, line 187 | `prop:standard-codings-products` | Mathlib |  |
| `Primrec.decode₂` | Mathlib | theorem | `Mathlib/Computability/Primrec/Basic.lean`, line 665 | `prop:standard-codings-products` | Mathlib |  |
| `Primrec.dom_finite` | Mathlib | theorem | `Mathlib/Computability/Primrec/Basic.lean`, line 678 | `prop:standard-codings-products` | Mathlib |  |
| `Primrec.encode` | Mathlib | theorem | `Mathlib/Computability/Primrec/Basic.lean`, line 184 | `prop:primitive-recursive-encoded` | Mathlib |  |
| `Primrec.encode_iff` | Mathlib | theorem | `Mathlib/Computability/Primrec/Basic.lean`, line 225 | `prop:primitive-recursive-encoded` | Mathlib |  |
| `Primrec.eq` | Mathlib | theorem | `Mathlib/Computability/Primrec/Basic.lean`, line 646 | `prop:primitive-recursive-closure`, `prop:primitive-recursive-encoded` | Mathlib |  |
| `Primrec.fst` | Mathlib | theorem | `Mathlib/Computability/Primrec/Basic.lean`, line 284 | `prop:standard-codings-products` | Mathlib |  |
| `Primrec.id` | Mathlib | theorem | `Mathlib/Computability/Primrec/Basic.lean`, line 212 | `prop:primitive-recursive-encoded` | Mathlib |  |
| `Primrec.ite` | Mathlib | theorem | `Mathlib/Computability/Primrec/Basic.lean`, line 601 | `prop:primitive-recursive-closure`, `prop:primitive-recursive-encoded` | Mathlib |  |
| `Primrec.list_append` | Mathlib | theorem | `Mathlib/Computability/Primrec/List.lean`, line 219 | `prop:finite-sequences-primitive-recursive` | Mathlib |  |
| `Primrec.list_concat` | Mathlib | theorem | `Mathlib/Computability/Primrec/List.lean`, line 223 | `prop:finite-sequences-primitive-recursive` | Mathlib |  |
| `Primrec.list_cons` | Mathlib | theorem | `Mathlib/Computability/Primrec/List.lean`, line 142 | `prop:finite-sequences-primitive-recursive` | Mathlib |  |
| `Primrec.list_drop` | Mathlib | theorem | `Mathlib/Computability/Primrec/List.lean`, line 399 | `prop:finite-sequences-primitive-recursive` | Mathlib |  |
| `Primrec.list_findIdx` | Mathlib | theorem | `Mathlib/Computability/Primrec/List.lean`, line 266 | `prop:primitive-recursive-closure`, `prop:primitive-recursive-encoded` | Mathlib |  |
| `Primrec.list_flatten` | Mathlib | theorem | `Mathlib/Computability/Primrec/List.lean`, line 236 | `prop:finite-sequences-primitive-recursive` | Mathlib |  |
| `Primrec.list_foldl` | Mathlib | theorem | `Mathlib/Computability/Primrec/List.lean`, line 151 | `prop:finite-sequences-primitive-recursive` | Mathlib |  |
| `Primrec.list_foldr` | Mathlib | theorem | `Mathlib/Computability/Primrec/List.lean`, line 159 | `prop:finite-sequences-primitive-recursive` | Mathlib |  |
| `Primrec.list_getD` | Mathlib | theorem | `Mathlib/Computability/Primrec/List.lean`, line 212 | `prop:finite-sequences-primitive-recursive` | Mathlib |  |
| `Primrec.list_getElem?` | Mathlib | theorem | `Mathlib/Computability/Primrec/List.lean`, line 187 | `prop:finite-sequences-primitive-recursive` | Mathlib |  |
| `Primrec.list_length` | Mathlib | theorem | `Mathlib/Computability/Primrec/List.lean`, line 255 | `prop:finite-sequences-primitive-recursive` | Mathlib |  |
| `Primrec.list_map` | Mathlib | theorem | `Mathlib/Computability/Primrec/List.lean`, line 226 | `prop:finite-sequences-primitive-recursive`, `prop:primitive-recursive-closure` | Mathlib |  |
| `Primrec.list_range` | Mathlib | theorem | `Mathlib/Computability/Primrec/List.lean`, line 232 | `prop:finite-sequences-primitive-recursive`, `prop:primitive-recursive-closure`, `prop:primitive-recursive-encoded` | Mathlib |  |
| `Primrec.list_rec` | Mathlib | theorem | `Mathlib/Computability/Primrec/List.lean`, line 175 | `prop:finite-sequences-primitive-recursive` | Mathlib |  |
| `Primrec.list_reverse` | Mathlib | theorem | `Mathlib/Computability/Primrec/List.lean`, line 156 | `prop:finite-sequences-primitive-recursive` | Mathlib |  |
| `Primrec.list_sum` | Mathlib | theorem | `Mathlib/Computability/Primrec/List.lean`, line 286 | `prop:finite-sequences-primitive-recursive`, `prop:primitive-recursive-closure` | Mathlib |  |
| `Primrec.list_take` | Mathlib | theorem | `Mathlib/Computability/Primrec/List.lean`, line 403 | `prop:finite-sequences-primitive-recursive` | Mathlib |  |
| `Primrec.nat_div` | Mathlib | theorem | `Mathlib/Computability/Primrec/Basic.lean`, line 705 | `prop:primitive-recursive-closure` | Mathlib |  |
| `Primrec.nat_findGreatest` | Mathlib | theorem | `Mathlib/Computability/Primrec/Basic.lean`, line 689 | `prop:primitive-recursive-closure` | Mathlib |  |
| `Primrec.nat_iff` | Mathlib | theorem | `Mathlib/Computability/Primrec/Basic.lean`, line 195 | `prop:primitive-recursive-encoded`, `prop:primitive-recursive-unary` | Mathlib |  |
| `Primrec.nat_le` | Mathlib | theorem | `Mathlib/Computability/Primrec/Basic.lean`, line 605 | `prop:primitive-recursive-closure` | Mathlib |  |
| `Primrec.nat_lt` | Mathlib | theorem | `Mathlib/Computability/Primrec/Basic.lean`, line 655 | `prop:primitive-recursive-closure` | Mathlib |  |
| `Primrec.nat_max` | Mathlib | theorem | `Mathlib/Computability/Primrec/Basic.lean`, line 615 | `prop:primitive-recursive-closure` | Mathlib |  |
| `Primrec.nat_min` | Mathlib | theorem | `Mathlib/Computability/Primrec/Basic.lean`, line 612 | `prop:primitive-recursive-closure` | Mathlib |  |
| `Primrec.nat_mod` | Mathlib | theorem | `Mathlib/Computability/Primrec/Basic.lean`, line 723 | `prop:primitive-recursive-closure` | Mathlib |  |
| `Primrec.nat_omega_rec` | Mathlib | theorem | `Mathlib/Computability/Primrec/List.lean`, line 386 | `prop:recursion-along-measure` | Mathlib |  |
| `Primrec.nat_omega_rec'` | Mathlib | theorem | `Mathlib/Computability/Primrec/List.lean`, line 325 | `prop:recursion-along-measure` | Mathlib |  |
| `Primrec.nat_rec` | Mathlib | theorem | `Mathlib/Computability/Primrec/Basic.lean`, line 499 | `prop:primitive-recursive-encoded` | Mathlib |  |
| `Primrec.nat_sqrt` | Mathlib | theorem | `Mathlib/Computability/Primrec/List.lean`, line 802 | `prop:primitive-recursive-closure` | Mathlib |  |
| `Primrec.nat_strong_rec` | Mathlib | theorem | `Mathlib/Computability/Primrec/List.lean`, line 294 | `prop:course-of-values-recursion` | Mathlib |  |
| `Primrec.of_graph` | Mathlib | theorem | `Mathlib/Computability/Primrec/Basic.lean`, line 698 | `prop:primitive-recursive-closure`, `prop:primitive-recursive-encoded` | Mathlib |  |
| `Primrec.option_casesOn` | Mathlib | theorem | `Mathlib/Computability/Primrec/Basic.lean`, line 543 | `prop:standard-codings-products` | Mathlib |  |
| `Primrec.option_some` | Mathlib | theorem | `Mathlib/Computability/Primrec/Basic.lean`, line 201 | `prop:standard-codings-products` | Mathlib |  |
| `Primrec.pair` | Mathlib | theorem | `Mathlib/Computability/Primrec/Basic.lean`, line 304 | `prop:standard-codings-products` | Mathlib |  |
| `Primrec.snd` | Mathlib | theorem | `Mathlib/Computability/Primrec/Basic.lean`, line 294 | `prop:standard-codings-products` | Mathlib |  |
| `Primrec.subtypeVal` | Mathlib | theorem | `Mathlib/Computability/Primrec/Basic.lean`, line 852 | `prop:standard-codings-products` | Mathlib |  |
| `Primrec.subtypeVal_iff` | Mathlib | theorem | `Mathlib/Computability/Primrec/Basic.lean`, line 861 | `prop:standard-codings-products` | Mathlib |  |
| `Primrec.sumCasesOn` | Mathlib | theorem | `Mathlib/Computability/Primrec/Basic.lean`, line 779 | `prop:standard-codings-products` | Mathlib |  |
| `Primrec.sumInl` | Mathlib | theorem | `Mathlib/Computability/Primrec/Basic.lean`, line 773 | `prop:standard-codings-products` | Mathlib |  |
| `Primrec.sumInr` | Mathlib | theorem | `Mathlib/Computability/Primrec/Basic.lean`, line 776 | `prop:standard-codings-products` | Mathlib |  |
| `Primrec.to_comp` | Mathlib | theorem | `Mathlib/Computability/Partrec.lean`, line 250 | `prop:partial-recursive-closure` | Mathlib |  |
| `Primrec.unpair` | Mathlib | theorem | `Mathlib/Computability/Primrec/Basic.lean`, line 312 | `prop:primitive-recursive-closure` | Mathlib |  |
| `PrimrecPred` | Mathlib | def | `Mathlib/Computability/Primrec/Basic.lean`, line 334 | `def:primitive-recursive` | Mathlib |  |
| `PrimrecPred.and` | Mathlib | theorem | `Mathlib/Computability/Primrec/Basic.lean`, line 638 | `prop:primitive-recursive-closure`, `prop:primitive-recursive-encoded` | Mathlib |  |
| `PrimrecPred.comp` | Mathlib | theorem | `Mathlib/Computability/Primrec/Basic.lean`, line 421 | `prop:primitive-recursive-closure`, `prop:primitive-recursive-encoded` | Mathlib |  |
| `PrimrecPred.computablePred` | Mathlib | lemma | `Mathlib/Computability/RE.lean`, line 152 | `prop:computable-set-closure` | Mathlib |  |
| `PrimrecPred.not` | Mathlib | theorem | `Mathlib/Computability/Primrec/Basic.lean`, line 634 | `prop:primitive-recursive-closure`, `prop:primitive-recursive-encoded` | Mathlib |  |
| `PrimrecPred.or` | Mathlib | theorem | `Mathlib/Computability/Primrec/Basic.lean`, line 642 | `prop:primitive-recursive-closure`, `prop:primitive-recursive-encoded` | Mathlib |  |
| `PrimrecRel` | Mathlib | def | `Mathlib/Computability/Primrec/Basic.lean`, line 340 | `def:primitive-recursive` | Mathlib |  |
| `PrimrecRel.exists_lt` | Mathlib | theorem | `Mathlib/Computability/Primrec/List.lean`, line 524 | `prop:primitive-recursive-closure`, `prop:primitive-recursive-encoded` | Mathlib |  |
| `PrimrecRel.exists_mem_list` | Mathlib | theorem | `Mathlib/Computability/Primrec/List.lean`, line 506 | `prop:finite-sequences-primitive-recursive`, `prop:primitive-recursive-closure` | Mathlib |  |
| `PrimrecRel.forall_lt` | Mathlib | theorem | `Mathlib/Computability/Primrec/List.lean`, line 529 | `prop:primitive-recursive-closure`, `prop:primitive-recursive-encoded` | Mathlib |  |
| `PrimrecRel.forall_mem_list` | Mathlib | theorem | `Mathlib/Computability/Primrec/List.lean`, line 514 | `prop:finite-sequences-primitive-recursive` | Mathlib |  |
| `PrimrecRel.listFilter` | Mathlib | theorem | `Mathlib/Computability/Primrec/List.lean`, line 497 | `prop:finite-sequences-primitive-recursive` | Mathlib |  |
| `Primrec₂` | Mathlib | def | `Mathlib/Computability/Primrec/Basic.lean`, line 328 | `def:primitive-recursive`, `prop:standard-codings-products` | Mathlib |  |
| `Primrec₂.comp` | Mathlib | theorem | `Mathlib/Computability/Primrec/Basic.lean`, line 400 | `prop:primitive-recursive-encoded` | Mathlib |  |
| `Primrec₂.natPair` | Mathlib | theorem | `Mathlib/Computability/Primrec/Basic.lean`, line 365 | `prop:primitive-recursive-closure` | Mathlib |  |
| `PrincipalSeg` | Mathlib | structure | `Mathlib/Order/InitialSeg.lean`, line 242 | `def:well-order` | Mathlib |  |
| `PrincipalSeg.irrefl` | Mathlib | theorem | `Mathlib/Order/InitialSeg.lean`, line 331 | `prop:well-order-rigidity`, `thm:comparison-well-orders` | Mathlib |  |
| `PrincipalSeg.top_eq` | Mathlib | theorem | `Mathlib/Order/InitialSeg.lean`, line 399 | `prop:well-order-rigidity`, `thm:comparison-well-orders` | Mathlib |  |
| `PrincipalSeg.trans` | Mathlib | def | `Mathlib/Order/InitialSeg.lean`, line 355 | `thm:comparison-well-orders` | Mathlib |  |
| `PrincipalSeg.trichotomy` | Mathlib | def | `Mathlib/Order/InitialSeg.lean`, line 564 | `thm:comparison-well-orders` | Mathlib |  |
| `Prod.Lex.instLinearOrder` | Mathlib | instance | `Mathlib/Order/Prod/Lex/Basic.lean`, line 183 | `def:sum-product-orders` | Mathlib |  |
| `Prod.Lex.lt_iff` | Mathlib | lemma | `Mathlib/Order/Prod/Lex/Basic.lean`, line 74 | `def:sum-product-orders` | Mathlib |  |
| `ProfiniteGrp.closedSubgroup_eq_sInf_open` | Mathlib | theorem | `Mathlib/Topology/Algebra/ClopenNhdofOne.lean`, line 68 | `prop:profinite-closed-intersection` | Mathlib |  |
| `ProfiniteGrp.exist_openNormalSubgroup_sub_open_nhds_of_one` | Mathlib | theorem | `Mathlib/Topology/Algebra/ClopenNhdofOne.lean`, line 51 | `thm:van-dantzig` | Mathlib |  |
| `ProperSMul` | Mathlib | class | `Mathlib/Topology/Algebra/ProperAction/Basic.lean`, line 55 | `def:proper-action` | Mathlib |  |
| `ProperlyDiscontinuousSMul` | Mathlib | class | `Mathlib/Topology/Algebra/ConstMulAction.lean`, line 533 | `def:properly-discontinuous-action` | Mathlib |  |
| `ProperlyDiscontinuousSMul.exists_nhds_disjoint_image` | Mathlib | lemma | `Mathlib/Topology/Algebra/ConstMulAction.lean`, line 585 | `prop:properly-discontinuous-stabilisers` | Mathlib |  |
| `ProperlyDiscontinuousSMul.finite_stabilizer` | Mathlib | lemma | `Mathlib/Topology/Algebra/ConstMulAction.lean`, line 600 | `prop:properly-discontinuous-stabilisers` | Mathlib |  |
| `QuasiCompleteSpace` | Mathlib | class | `Mathlib/Analysis/LocallyConvex/Bounded.lean`, line 569 | `def:quasi-complete` | Mathlib |  |
| `QuotientGroup.completeSpace_left'` | Mathlib | instance | `Mathlib/Topology/Algebra/IsUniformGroup/Basic.lean`, line 725 | `prop:metrizable-quotients-complete` | Mathlib |  |
| `QuotientGroup.continuous_mk` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Quotient.lean`, line 42 | `prop:quotient-groups` | Mathlib |  |
| `QuotientGroup.discreteTopology_iff` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Quotient.lean`, line 86 | `prop:quotient-groups` | Mathlib |  |
| `QuotientGroup.instContinuousConstSMul` | Mathlib | instance | `Mathlib/Topology/Algebra/Group/Quotient.lean`, line 73 | `prop:quotient-groups` | Mathlib |  |
| `QuotientGroup.instFirstCountableTopology` | Mathlib | instance | `Mathlib/Topology/Algebra/Group/Quotient.lean`, line 132 | `prop:metrizable-quotients-complete` | Mathlib |  |
| `QuotientGroup.instIsTopologicalGroup` | Mathlib | instance | `Mathlib/Topology/Algebra/Group/Quotient.lean`, line 149 | `prop:quotient-groups` | Mathlib |  |
| `QuotientGroup.instLocallyCompactSpace` | Mathlib | instance | `Mathlib/Topology/Algebra/Group/Quotient.lean`, line 119 | `prop:locally-compact-permanence` | Mathlib |  |
| `QuotientGroup.instT3Space` | Mathlib | instance | `Mathlib/Topology/Algebra/Group/Quotient.lean`, line 163 | `prop:quotient-groups` | Mathlib |  |
| `QuotientGroup.isClosedMap_coe` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Quotient.lean`, line 156 | `prop:compact-sets-in-groups` | Mathlib |  |
| `QuotientGroup.isOpenMap_coe` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Quotient.lean`, line 50 | `prop:quotient-groups` | Mathlib |  |
| `QuotientGroup.isQuotientMap_mk` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Quotient.lean`, line 38 | `prop:quotient-groups` | Mathlib |  |
| `QuotientGroup.nhds_eq` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Quotient.lean`, line 128 | `prop:quotient-groups` | Mathlib |  |
| `QuotientGroup.t1Space_iff` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Quotient.lean`, line 79 | `prop:quotient-groups` | Mathlib |  |
| `RCLike.geometric_hahn_banach_closed_compact` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/Separation.lean`, line 347 | `thm:separation` | Mathlib |  |
| `RCLike.geometric_hahn_banach_compact_closed` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/Separation.lean`, line 339 | `thm:locally-convex-separation` | Mathlib |  |
| `RCLike.geometric_hahn_banach_open` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/Separation.lean`, line 270 | `thm:locally-convex-separation`, `thm:separation` | Mathlib |  |
| `RCLike.iInter_halfSpaces_eq'` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/Separation.lean`, line 383 | `thm:locally-convex-separation` | Mathlib |  |
| `REPred` | Mathlib | def | `Mathlib/Computability/RE.lean`, line 160 | `def:enumerable-set` | Mathlib |  |
| `RecursiveIn` | Mathlib | def | `Mathlib/Computability/RecursiveIn.lean`, line 85 | `def:recursive-in` | Mathlib |  |
| `RecursiveIn.iff_nat` | Mathlib | lemma | `Mathlib/Computability/RecursiveIn.lean`, line 88 | `def:recursive-in` | Mathlib |  |
| `RecursiveIn.mono` | Mathlib | theorem | `Mathlib/Computability/RecursiveIn.lean`, line 212 | `prop:recursive-in-basic` | Mathlib |  |
| `RecursiveIn.partrec_of_const` | Mathlib | lemma | `Mathlib/Computability/RecursiveIn.lean`, line 222 | `prop:recursive-in-basic` | Mathlib |  |
| `RecursiveIn.partrec_of_oracle` | Mathlib | theorem | `Mathlib/Computability/RecursiveIn.lean`, line 217 | `prop:recursive-in-basic` | Mathlib |  |
| `RecursiveIn.subst` | Mathlib | theorem | `Mathlib/Computability/RecursiveIn.lean`, line 206 | `prop:recursive-in-basic` | Mathlib |  |
| `RegularExpression` | Mathlib | inductive | `Mathlib/Computability/RegularExpressions.lean`, line 48 | `def:regular-expression` | Mathlib |  |
| `RegularExpression.deriv` | Mathlib | def | `Mathlib/Computability/RegularExpressions.lean`, line 145 | `def:regular-expression-derivative` | Mathlib |  |
| `RegularExpression.map` | Mathlib | def | `Mathlib/Computability/RegularExpressions.lean`, line 326 | `def:regular-expression` | Mathlib |  |
| `RegularExpression.matchEpsilon` | Mathlib | def | `Mathlib/Computability/RegularExpressions.lean`, line 132 | `def:regular-expression-derivative` | Mathlib |  |
| `RegularExpression.matches'` | Mathlib | def | `Mathlib/Computability/RegularExpressions.lean`, line 99 | `def:regular-expression` | Mathlib |  |
| `RegularExpression.matches'_map` | Mathlib | theorem | `Mathlib/Computability/RegularExpressions.lean`, line 360 | `prop:regular-expression-operations` | Mathlib |  |
| `RegularExpression.matches'_pow` | Mathlib | theorem | `Mathlib/Computability/RegularExpressions.lean`, line 123 | `prop:regular-expression-operations` | Mathlib |  |
| `RegularExpression.rmatch` | Mathlib | def | `Mathlib/Computability/RegularExpressions.lean`, line 179 | `prop:regular-expression-derivative` | Mathlib |  |
| `RegularExpression.rmatch_iff_matches'` | Mathlib | theorem | `Mathlib/Computability/RegularExpressions.lean`, line 299 | `prop:regular-expression-derivative` | Mathlib |  |
| `RelEmbedding.collapse` | Mathlib | def | `Mathlib/Order/InitialSeg.lean`, line 533 | `cor:embedded-well-orders` | Mathlib |  |
| `RelEmbedding.isWellOrder` | Mathlib | theorem | `Mathlib/Order/RelIso/Basic.lean`, line 389 | `cor:embedded-well-orders` | Mathlib |  |
| `Relation.CutExpand` | Mathlib | def | `Mathlib/Logic/Hydra.lean`, line 58 | `def:multiset-move` | Mathlib |  |
| `Relation.EqvGen.equivalence` | Mathlib | theorem | `Mathlib/Logic/Relation.lean`, line 815 | `prop:relation-closures` | Mathlib |  |
| `Relation.Join` | Mathlib | def | `Mathlib/Logic/Relation.lean`, line 939 | `def:confluent-relation` | Mathlib |  |
| `Relation.ReflGen` | Mathlib | inductive | `Mathlib/Logic/Relation.lean`, line 390 | `def:relation-closures` | Mathlib |  |
| `Relation.ReflTransGen` | Mathlib | inductive | `Mathlib/Logic/Relation.lean`, line 382 | `def:relation-closures` | Mathlib |  |
| `Relation.ReflTransGen.lift` | Mathlib | theorem | `Mathlib/Logic/Relation.lean`, line 740 | `prop:relation-closures` | Mathlib |  |
| `Relation.ReflTransGen.total_of_right_unique` | Mathlib | theorem | `Mathlib/Logic/Relation.lean`, line 543 | `prop:relation-closures` | Mathlib |  |
| `Relation.SymmGen` | Mathlib | def | `Mathlib/Logic/Relation.lean`, line 399 | `def:relation-closures` | Mathlib |  |
| `Relation.TransGen.head'_iff` | Mathlib | theorem | `Mathlib/Logic/Relation.lean`, line 611 | `prop:relation-closures` | Mathlib |  |
| `Relation.TransGen.lift` | Mathlib | theorem | `Mathlib/Logic/Relation.lean`, line 686 | `prop:relation-closures` | Mathlib |  |
| `Relation.TransGen.tail'_iff` | Mathlib | theorem | `Mathlib/Logic/Relation.lean`, line 605 | `prop:relation-closures` | Mathlib |  |
| `Relation.acc_of_singleton` | Mathlib | theorem | `Mathlib/Logic/Hydra.lean`, line 157 | `thm:hydra` | Mathlib |  |
| `Relation.church_rosser` | Mathlib | theorem | `Mathlib/Logic/Relation.lean`, line 946 | `thm:church-rosser` | Mathlib |  |
| `Relation.cutExpand_iff` | Mathlib | theorem | `Mathlib/Logic/Hydra.lean`, line 96 | `def:multiset-move` | Mathlib |  |
| `Relation.equivalence_join` | Mathlib | theorem | `Mathlib/Logic/Relation.lean`, line 987 | `prop:confluence-conversion` | Mathlib |  |
| `Relation.equivalence_join_reflTransGen` | Mathlib | theorem | `Mathlib/Logic/Relation.lean`, line 991 | `thm:church-rosser` | Mathlib |  |
| `Relation.eqvGen_le` | Mathlib | lemma | `Mathlib/Logic/Relation.lean`, line 842 | `prop:confluence-conversion`, `prop:relation-closures` | Mathlib |  |
| `Relation.join_le_of_equivalence_of_le` | Mathlib | theorem | `Mathlib/Logic/Relation.lean`, line 996 | `prop:confluence-conversion` | Mathlib |  |
| `Relation.reflGen_eq_self` | Mathlib | lemma | `Mathlib/Logic/Relation.lean`, line 638 | `prop:relation-closures` | Mathlib |  |
| `Relation.reflGen_minimal` | Mathlib | lemma | `Mathlib/Logic/Relation.lean`, line 642 | `prop:relation-closures` | Mathlib |  |
| `Relation.reflGen_transGen` | Mathlib | lemma | `Mathlib/Logic/Relation.lean`, line 783 | `prop:relation-closures` | Mathlib |  |
| `Relation.reflTransGen_eq_self` | Mathlib | theorem | `Mathlib/Logic/Relation.lean`, line 748 | `prop:relation-closures` | Mathlib |  |
| `Relation.reflTransGen_iff_eq_or_transGen` | Mathlib | theorem | `Mathlib/Logic/Relation.lean`, line 731 | `prop:relation-closures` | Mathlib |  |
| `Relation.reflTransGen_le_of_le` | Mathlib | theorem | `Mathlib/Logic/Relation.lean`, line 1002 | `prop:relation-closures` | Mathlib |  |
| `Relation.reflTransGen_reflGen` | Mathlib | lemma | `Mathlib/Logic/Relation.lean`, line 795 | `prop:relation-closures` | Mathlib |  |
| `Relation.reflTransGen_swap` | Mathlib | theorem | `Mathlib/Logic/Relation.lean`, line 780 | `prop:relation-closures` | Mathlib |  |
| `Relation.reflTransGen_symmGen` | Mathlib | lemma | `Mathlib/Logic/Relation.lean`, line 924 | `def:relation-closures` | Mathlib |  |
| `Relation.reflTransGen_transGen` | Mathlib | lemma | `Mathlib/Logic/Relation.lean`, line 798 | `prop:relation-closures` | Mathlib |  |
| `Relation.transGen_eq_self` | Mathlib | theorem | `Mathlib/Logic/Relation.lean`, line 679 | `prop:relation-closures` | Mathlib |  |
| `Relation.transGen_minimal` | Mathlib | lemma | `Mathlib/Logic/Relation.lean`, line 708 | `prop:relation-closures` | Mathlib |  |
| `Relation.transGen_reflGen` | Mathlib | lemma | `Mathlib/Logic/Relation.lean`, line 787 | `prop:relation-closures` | Mathlib |  |
| `Relation.transGen_swap` | Mathlib | theorem | `Mathlib/Logic/Relation.lean`, line 717 | `prop:relation-closures` | Mathlib |  |
| `SemilinearMapClass.bound_of_continuous` | Mathlib | theorem | `Mathlib/Analysis/Normed/Operator/Basic.lean`, line 113 | `prop:bounded-operators` | Mathlib |  |
| `Seminorm` | Mathlib | structure | `Mathlib/Analysis/Normed/Module/Seminorm/Basic.lean`, line 50 | `def:seminorm` | Mathlib |  |
| `Seminorm.absorbent_ball_zero` | Mathlib | theorem | `Mathlib/Analysis/Normed/Module/Seminorm/Basic.lean`, line 939 | `prop:seminorm-properties` | Mathlib |  |
| `Seminorm.absorbent_closedBall_zero` | Mathlib | theorem | `Mathlib/Analysis/Normed/Module/Seminorm/Basic.lean`, line 945 | `prop:barrels` | Mathlib |  |
| `Seminorm.balanced_ball_zero` | Mathlib | theorem | `Mathlib/Analysis/Normed/Module/Seminorm/Basic.lean`, line 789 | `prop:seminorm-properties` | Mathlib |  |
| `Seminorm.balanced_closedBall_zero` | Mathlib | theorem | `Mathlib/Analysis/Normed/Module/Seminorm/Basic.lean`, line 797 | `prop:barrels` | Mathlib |  |
| `Seminorm.ball` | Mathlib | def | `Mathlib/Analysis/Normed/Module/Seminorm/Basic.lean`, line 605 | `def:seminorm` | Mathlib |  |
| `Seminorm.ball_finset_sup_eq_iInter` | Mathlib | theorem | `Mathlib/Analysis/Normed/Module/Seminorm/Basic.lean`, line 804 | `prop:seminorm-properties` | Mathlib |  |
| `Seminorm.bound_of_continuous` | Mathlib | lemma | `Mathlib/Analysis/LocallyConvex/WithSeminorms.lean`, line 1017 | `prop:seminorm-continuity` | Mathlib |  |
| `Seminorm.closedBall` | Mathlib | def | `Mathlib/Analysis/Normed/Module/Seminorm/Basic.lean`, line 610 | `def:seminorm` | Mathlib |  |
| `Seminorm.closedBall_zero_eq` | Mathlib | theorem | `Mathlib/Analysis/Normed/Module/Seminorm/Basic.lean`, line 634 | `prop:barrels` | Mathlib |  |
| `Seminorm.continuous` | Mathlib | theorem | `Mathlib/Analysis/Normed/Module/Seminorm/Basic.lean`, line 1144 | `prop:seminorm-continuity` | Mathlib |  |
| `Seminorm.continuous_of_continuousAt_zero` | Mathlib | theorem | `Mathlib/Analysis/Normed/Module/Seminorm/Basic.lean`, line 1104 | `prop:seminorm-continuity` | Mathlib |  |
| `Seminorm.continuous_of_le` | Mathlib | theorem | `Mathlib/Analysis/Normed/Module/Seminorm/Basic.lean`, line 1167 | `prop:seminorm-continuity` | Mathlib |  |
| `Seminorm.convex_ball` | Mathlib | theorem | `Mathlib/Analysis/Normed/Module/Seminorm/Basic.lean`, line 1017 | `prop:seminorm-properties` | Mathlib |  |
| `Seminorm.convex_closedBall` | Mathlib | theorem | `Mathlib/Analysis/Normed/Module/Seminorm/Basic.lean`, line 1021 | `prop:barrels` | Mathlib |  |
| `Seminorm.finset_sup_apply` | Mathlib | theorem | `Mathlib/Analysis/Normed/Module/Seminorm/Basic.lean`, line 339 | `def:seminorm` | Mathlib |  |
| `Seminorm.gauge_ball` | Mathlib | theorem | `Mathlib/Analysis/Convex/Gauge.lean`, line 538 | `prop:minkowski-functionals` | Mathlib |  |
| `Seminorm.norm_sub_map_le_sub` | Mathlib | theorem | `Mathlib/Analysis/Normed/Module/Seminorm/Basic.lean`, line 391 | `prop:seminorm-properties` | Mathlib |  |
| `SeparableWeaklyLocallyCompactGroup.sigmaCompactSpace` | Mathlib | instance | `Mathlib/Topology/Algebra/Group/Basic.lean`, line 378 | `prop:one-compact-neighbourhood` | Mathlib |  |
| `SeparatingDual` | Mathlib | class | `Mathlib/Analysis/LocallyConvex/SeparatingDual.lean`, line 46 | `def:topological-dual` | Mathlib |  |
| `Set.Countable.image` | Mathlib | theorem | `Mathlib/Data/Set/Countable.lean`, line 159 | `prop:countable-sets` | Mathlib |  |
| `Set.Countable.isGδ_compl` | Mathlib | theorem | `Mathlib/Topology/Separation/GDelta.lean`, line 37 | `prop:gdelta-t1` | Mathlib |  |
| `Set.Countable.mono` | Mathlib | theorem | `Mathlib/Data/Set/Countable.lean`, line 113 | `prop:countable-sets` | Mathlib |  |
| `Set.Countable.prod` | Mathlib | theorem | `Mathlib/Data/Set/Countable.lean`, line 304 | `prop:countable-sets` | Mathlib |  |
| `Set.Countable.substructure_closure` | Mathlib | theorem | `Mathlib/ModelTheory/Substructures.lean`, line 323 | `thm:generated-substructure-cardinality` | Mathlib |  |
| `Set.Definable` | Mathlib | def | `Mathlib/ModelTheory/Definability.lean`, line 53 | `def:definable-set`, `def:presburger-arithmetic` | Mathlib |  |
| `Set.Definable.compl` | Mathlib | theorem | `Mathlib/ModelTheory/Definability.lean`, line 158 | `prop:definable-points`, `prop:definable-sets-boolean-algebra` | Mathlib |  |
| `Set.Definable.diagonal` | Mathlib | theorem | `Mathlib/ModelTheory/Definability.lean`, line 311 | `prop:definable-points` | Mathlib |  |
| `Set.Definable.exists_of_finite` | Mathlib | lemma | `Mathlib/ModelTheory/Definability.lean`, line 273 | `thm:definable-projection` | Mathlib |  |
| `Set.Definable.forall_of_finite` | Mathlib | lemma | `Mathlib/ModelTheory/Definability.lean`, line 282 | `thm:definable-projection` | Mathlib |  |
| `Set.Definable.himp` | Mathlib | lemma | `Mathlib/ModelTheory/Definability.lean`, line 169 | `prop:definable-sets-boolean-algebra` | Mathlib |  |
| `Set.Definable.image_comp` | Mathlib | theorem | `Mathlib/ModelTheory/Definability.lean`, line 237 | `thm:definable-projection` | Mathlib |  |
| `Set.Definable.image_comp_equiv` | Mathlib | theorem | `Mathlib/ModelTheory/Definability.lean`, line 179 | `prop:definable-substitution` | Mathlib |  |
| `Set.Definable.inter` | Mathlib | theorem | `Mathlib/ModelTheory/Definability.lean`, line 104 | `prop:definable-sets-boolean-algebra` | Mathlib |  |
| `Set.Definable.map_expansion` | Mathlib | theorem | `Mathlib/ModelTheory/Definability.lean`, line 58 | `prop:definable-parameters` | Mathlib |  |
| `Set.Definable.mono` | Mathlib | theorem | `Mathlib/ModelTheory/Definability.lean`, line 87 | `prop:definable-parameters` | Mathlib |  |
| `Set.Definable.preimage_comp` | Mathlib | theorem | `Mathlib/ModelTheory/Definability.lean`, line 172 | `prop:definable-points`, `prop:definable-substitution` | Mathlib |  |
| `Set.Definable.preimage_map` | Mathlib | lemma | `Mathlib/ModelTheory/Definability.lean`, line 510 | `prop:definable-functions` | Mathlib |  |
| `Set.Definable.sdiff` | Mathlib | theorem | `Mathlib/ModelTheory/Definability.lean`, line 165 | `prop:definable-sets-boolean-algebra` | Mathlib |  |
| `Set.Definable.singleton` | Mathlib | theorem | `Mathlib/ModelTheory/Definability.lean`, line 301 | `prop:definable-points` | Mathlib |  |
| `Set.Definable.singleton_of_mem` | Mathlib | theorem | `Mathlib/ModelTheory/Definability.lean`, line 306 | `prop:definable-points` | Mathlib |  |
| `Set.Definable.union` | Mathlib | theorem | `Mathlib/ModelTheory/Definability.lean`, line 113 | `prop:definable-sets-boolean-algebra` | Mathlib |  |
| `Set.DefinableFun` | Mathlib | def | `Mathlib/ModelTheory/Definability.lean`, line 445 | `def:definable-function` | Mathlib |  |
| `Set.DefinableFun.comp` | Mathlib | theorem | `Mathlib/ModelTheory/Definability.lean`, line 526 | `prop:definable-functions` | Mathlib |  |
| `Set.DefinableFun.fun_symbol` | Mathlib | theorem | `Mathlib/ModelTheory/Definability.lean`, line 483 | `prop:definable-functions` | Mathlib |  |
| `Set.DefinableFun.ite` | Mathlib | theorem | `Mathlib/ModelTheory/Definability.lean`, line 543 | `prop:definable-functions` | Mathlib |  |
| `Set.DefinableFun.mono` | Mathlib | theorem | `Mathlib/ModelTheory/Definability.lean`, line 455 | `prop:definable-functions` | Mathlib |  |
| `Set.DefinableFun.ofPred_eq` | Mathlib | lemma | `Mathlib/ModelTheory/Definability.lean`, line 554 | `prop:definable-functions` | Mathlib |  |
| `Set.DefinableFun.ofPred_eq_const` | Mathlib | lemma | `Mathlib/ModelTheory/Definability.lean`, line 565 | `prop:definable-functions` | Mathlib |  |
| `Set.DefinableFun.proj` | Mathlib | theorem | `Mathlib/ModelTheory/Definability.lean`, line 496 | `prop:definable-functions` | Mathlib |  |
| `Set.DefinableMap` | Mathlib | def | `Mathlib/ModelTheory/Definability.lean`, line 449 | `def:definable-function` | Mathlib |  |
| `Set.Definable₁` | Mathlib | def | `Mathlib/ModelTheory/Definability.lean`, line 293 | `def:definable-set` | Mathlib |  |
| `Set.Definable₂` | Mathlib | def | `Mathlib/ModelTheory/Definability.lean`, line 297 | `def:definable-set` | Mathlib |  |
| `Set.Finite.dense_sInter` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 61 | `lem:finite-dense-open` | Mathlib |  |
| `Set.Finite.isClosed_biUnion` | Mathlib | theorem | `Mathlib/Topology/Basic.lean`, line 185 | `prop:open-closed-sets` | Mathlib |  |
| `Set.Finite.isGδ` | Mathlib | theorem | `Mathlib/Topology/Separation/GDelta.lean`, line 56 | `prop:gdelta-t1` | Mathlib |  |
| `Set.Finite.isGδ_compl` | Mathlib | theorem | `Mathlib/Topology/Separation/GDelta.lean`, line 41 | `prop:gdelta-t1` | Mathlib |  |
| `Set.Finite.isOpen_sInter` | Mathlib | theorem | `Mathlib/Topology/Basic.lean`, line 93 | `prop:open-closed-sets` | Mathlib |  |
| `Set.Finite.isVonNBounded` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/Bounded.lean`, line 289 | `prop:bounded-sets` | Mathlib |  |
| `Set.TermDefinable` | Mathlib | def | `Mathlib/ModelTheory/Definability.lean`, line 589 | `def:term-definable-function` | Mathlib |  |
| `Set.TermDefinable.comp` | Mathlib | theorem | `Mathlib/ModelTheory/Definability.lean`, line 688 | `prop:term-definable-functions` | Mathlib |  |
| `Set.TermDefinable.const` | Mathlib | theorem | `Mathlib/ModelTheory/Definability.lean`, line 679 | `prop:term-definable-functions` | Mathlib |  |
| `Set.TermDefinable.definable_tupleGraph` | Mathlib | theorem | `Mathlib/ModelTheory/Definability.lean`, line 593 | `prop:term-definable-functions` | Mathlib |  |
| `Set.TermDefinable.map_expansion` | Mathlib | theorem | `Mathlib/ModelTheory/Definability.lean`, line 603 | `prop:term-definable-functions` | Mathlib |  |
| `Set.TermDefinable.mono` | Mathlib | theorem | `Mathlib/ModelTheory/Definability.lean`, line 620 | `prop:term-definable-functions` | Mathlib |  |
| `Set.TermDefinable.trans` | Mathlib | theorem | `Mathlib/ModelTheory/Definability.lean`, line 629 | `prop:term-definable-functions` | Mathlib |  |
| `Set.TermDefinable₁` | Mathlib | def | `Mathlib/ModelTheory/Definability.lean`, line 643 | `def:term-definable-function` | Mathlib |  |
| `Set.countable_iUnion` | Mathlib | theorem | `Mathlib/Data/Set/Countable.lean`, line 212 | `prop:countable-sets` | Mathlib |  |
| `Set.countable_iff_exists_injective` | Mathlib | theorem | `Mathlib/Data/Set/Countable.lean`, line 58 | `prop:countable-sets` | Mathlib |  |
| `Set.countable_iff_exists_surjective` | Mathlib | theorem | `Mathlib/Data/Set/Countable.lean`, line 129 | `prop:countable-sets` | Mathlib |  |
| `Set.definableFun_iff_empty_definableFun_with_params` | Mathlib | theorem | `Mathlib/ModelTheory/Definability.lean`, line 468 | `prop:definable-functions` | Mathlib |  |
| `Set.definable_biInter_finset` | Mathlib | theorem | `Mathlib/ModelTheory/Definability.lean`, line 135 | `prop:definable-sets-boolean-algebra` | Mathlib |  |
| `Set.definable_biUnion_finset` | Mathlib | theorem | `Mathlib/ModelTheory/Definability.lean`, line 140 | `prop:definable-points`, `prop:definable-sets-boolean-algebra` | Mathlib |  |
| `Set.definable_empty` | Mathlib | theorem | `Mathlib/ModelTheory/Definability.lean`, line 92 | `prop:definable-sets-boolean-algebra` | Mathlib |  |
| `Set.definable_iInter_of_finite` | Mathlib | theorem | `Mathlib/ModelTheory/Definability.lean`, line 145 | `prop:definable-sets-boolean-algebra` | Mathlib |  |
| `Set.definable_iUnion_of_finite` | Mathlib | theorem | `Mathlib/ModelTheory/Definability.lean`, line 151 | `prop:definable-sets-boolean-algebra` | Mathlib |  |
| `Set.definable_iff_empty_definable_with_params` | Mathlib | theorem | `Mathlib/ModelTheory/Definability.lean`, line 83 | `prop:definable-parameters` | Mathlib |  |
| `Set.definable_iff_exists_formula_sum` | Mathlib | theorem | `Mathlib/ModelTheory/Definability.lean`, line 65 | `prop:definable-parameters` | Mathlib |  |
| `Set.definable_iff_finitely_definable` | Mathlib | theorem | `Mathlib/ModelTheory/Definability.lean`, line 190 | `prop:definable-parameters` | Mathlib |  |
| `Set.definable_univ` | Mathlib | theorem | `Mathlib/ModelTheory/Definability.lean`, line 98 | `prop:definable-sets-boolean-algebra` | Mathlib |  |
| `Set.empty_definable_iff` | Mathlib | theorem | `Mathlib/ModelTheory/Definability.lean`, line 78 | `prop:definable-parameters` | Mathlib |  |
| `Set.isClosed_centralizer` | Mathlib | lemma | `Mathlib/Topology/Algebra/Group/Basic.lean`, line 34 | `prop:extension-of-identities` | Mathlib |  |
| `Set.termDefinable_empty_withConstants_iff` | Mathlib | theorem | `Mathlib/ModelTheory/Definability.lean`, line 615 | `prop:term-definable-functions` | Mathlib |  |
| `Set.termDefinable₁_iff_exists_term` | Mathlib | theorem | `Mathlib/ModelTheory/Definability.lean`, line 656 | `def:term-definable-function` | Mathlib |  |
| `SimpleGraph.structure` | Mathlib | def | `Mathlib/ModelTheory/Graph.lean`, line 57 | `ex:first-order-structures` | Mathlib |  |
| `StandardBorelSpace` | Mathlib | class | `Mathlib/MeasureTheory/Constructions/Polish/Basic.lean`, line 84 | `def:standard-borel` | Mathlib |  |
| `StandardBorelSpace.pi_countable` | Mathlib | instance | `Mathlib/MeasureTheory/Constructions/Polish/Basic.lean`, line 155 | `def:standard-borel` | Mathlib |  |
| `StandardBorelSpace.prod` | Mathlib | instance | `Mathlib/MeasureTheory/Constructions/Polish/Basic.lean`, line 149 | `def:standard-borel` | Mathlib |  |
| `StarModule` | Mathlib | class | `Mathlib/Algebra/Star/Basic.lean`, line 421 | `def:banach-algebra` | Mathlib |  |
| `StarRing` | Mathlib | class | `Mathlib/Algebra/Star/Basic.lean`, line 293 | `def:banach-algebra` | Mathlib |  |
| `StateTransition.EvalsTo` | Mathlib | structure | `Mathlib/Computability/StateTransition.lean`, line 259 | `def:transition-system` | Mathlib |  |
| `StateTransition.EvalsToInTime` | Mathlib | structure | `Mathlib/Computability/StateTransition.lean`, line 269 | `def:transition-system` | Mathlib |  |
| `StateTransition.FRespects` | Mathlib | def | `Mathlib/Computability/StateTransition.lean`, line 230 | `def:simulation-transition-systems` | Mathlib |  |
| `StateTransition.Reaches` | Mathlib | def | `Mathlib/Computability/StateTransition.lean`, line 42 | `def:transition-system` | Mathlib |  |
| `StateTransition.Reaches₁` | Mathlib | def | `Mathlib/Computability/StateTransition.lean`, line 48 | `def:transition-system` | Mathlib |  |
| `StateTransition.Respects` | Mathlib | def | `Mathlib/Computability/StateTransition.lean`, line 154 | `def:simulation-transition-systems` | Mathlib |  |
| `StateTransition.eval` | Mathlib | def | `Mathlib/Computability/StateTransition.lean`, line 36 | `def:transition-system` | Mathlib |  |
| `StateTransition.eval_maximal` | Mathlib | theorem | `Mathlib/Computability/StateTransition.lean`, line 137 | `prop:transition-evaluation` | Mathlib |  |
| `StateTransition.fun_respects` | Mathlib | theorem | `Mathlib/Computability/StateTransition.lean`, line 239 | `def:simulation-transition-systems` | Mathlib |  |
| `StateTransition.mem_eval` | Mathlib | theorem | `Mathlib/Computability/StateTransition.lean`, line 112 | `prop:transition-evaluation` | Mathlib |  |
| `StateTransition.reaches_eval` | Mathlib | theorem | `Mathlib/Computability/StateTransition.lean`, line 141 | `prop:transition-evaluation`, `prop:turing-to-program-machine` | Mathlib |  |
| `StateTransition.reaches_total` | Mathlib | theorem | `Mathlib/Computability/StateTransition.lean`, line 55 | `prop:transition-evaluation` | Mathlib |  |
| `StateTransition.tr_eval` | Mathlib | theorem | `Mathlib/Computability/StateTransition.lean`, line 199 | `prop:stack-to-program-machine`, `thm:simulation-transition-systems` | Mathlib |  |
| `StateTransition.tr_eval'` | Mathlib | theorem | `Mathlib/Computability/StateTransition.lean`, line 244 | `prop:turing-to-program-machine`, `thm:simulation-transition-systems` | Mathlib |  |
| `StateTransition.tr_eval_dom` | Mathlib | theorem | `Mathlib/Computability/StateTransition.lean`, line 220 | `prop:stack-to-program-machine`, `thm:simulation-transition-systems` | Mathlib |  |
| `StateTransition.tr_eval_rev` | Mathlib | theorem | `Mathlib/Computability/StateTransition.lean`, line 206 | `thm:simulation-transition-systems` | Mathlib |  |
| `StateTransition.tr_reaches` | Mathlib | theorem | `Mathlib/Computability/StateTransition.lean`, line 172 | `thm:simulation-transition-systems` | Mathlib |  |
| `StateTransition.tr_reaches_rev` | Mathlib | theorem | `Mathlib/Computability/StateTransition.lean`, line 179 | `thm:simulation-transition-systems` | Mathlib |  |
| `StrictMono` | Mathlib | def | `Mathlib/Order/Monotone/Defs.lean`, line 86 | `def:well-order` | Mathlib |  |
| `StrictMono.isCofinal_range_of_wellFoundedLT` | Mathlib | theorem | `Mathlib/Order/WellFounded.lean`, line 287 | `prop:increasing-well-ordered` | Mathlib |  |
| `StrictMono.le_apply` | Mathlib | theorem | `Mathlib/Order/WellFounded.lean`, line 283 | `prop:increasing-well-ordered`, `prop:normal-function-basic`, `prop:veblen-functions`, `prop:well-order-rigidity` | Mathlib |  |
| `StrictMono.lt_iff_lt` | Mathlib | theorem | `Mathlib/Order/Monotone/Basic.lean`, line 402 | `prop:normal-function-basic` | Mathlib |  |
| `StrictMono.not_bddAbove_range_of_wellFoundedLT` | Mathlib | theorem | `Mathlib/Order/WellFounded.lean`, line 292 | `prop:increasing-well-ordered` | Mathlib |  |
| `StrictMono.range_inj_of_wellFoundedLT` | Mathlib | theorem | `Mathlib/Order/WellFounded.lean`, line 258 | `prop:increasing-well-ordered` | Mathlib |  |
| `StrongDual` | Mathlib | abbrev | `Mathlib/Topology/Algebra/Module/ContinuousLinearMap/Basic.lean`, line 98 | `def:topological-dual` | Mathlib |  |
| `StrongDual.exists_extension` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/HahnBanach.lean`, line 91 | `thm:locally-convex-hahn-banach` | Mathlib |  |
| `StrongDual.polar` | Mathlib | def | `Mathlib/Analysis/LocallyConvex/Polar.lean`, line 194 | `def:polar` | Mathlib |  |
| `Subfield.cardinalMk_closure` | Mathlib | lemma | `Mathlib/SetTheory/Cardinal/Subfield.lean`, line 89 | `prop:free-constructions-cardinality` | Mathlib |  |
| `Subfield.cardinalMk_closure_le_max` | Mathlib | lemma | `Mathlib/SetTheory/Cardinal/Subfield.lean`, line 76 | `prop:free-constructions-cardinality` | Mathlib |  |
| `Subgroup.Commensurable.discreteTopology_iff` | Mathlib | lemma | `Mathlib/Topology/Algebra/IsUniformGroup/DiscreteSubgroup.lean`, line 77 | `cor:commensurable-discrete` | Mathlib |  |
| `Subgroup.Commensurable.properlyDiscontinuousSMul_iff` | Mathlib | lemma | `Mathlib/Topology/Algebra/Group/DiscontinuousSubgroup.lean`, line 85 | `prop:properly-discontinuous-subgroups` | Mathlib |  |
| `Subgroup.IsArithmetic.properlyDiscontinuous` | Mathlib | instance | `Mathlib/NumberTheory/ModularForms/ProperlyDiscontinuous.lean`, line 35 | `prop:discrete-subgroups-half-plane` | Mathlib |  |
| `Subgroup.connectedComponentOfOne` | Mathlib | def | `Mathlib/Topology/Algebra/Group/Subgroup.lean`, line 107 | `prop:identity-component` | Mathlib |  |
| `Subgroup.discreteTopology_iff_of_finiteIndex` | Mathlib | lemma | `Mathlib/Topology/Algebra/IsUniformGroup/DiscreteSubgroup.lean`, line 61 | `prop:finite-index-discrete` | Mathlib |  |
| `Subgroup.discreteTopology_iff_of_isFiniteRelIndex` | Mathlib | lemma | `Mathlib/Topology/Algebra/IsUniformGroup/DiscreteSubgroup.lean`, line 70 | `prop:finite-index-discrete` | Mathlib |  |
| `Subgroup.isClosed_of_discreteTopology` | Mathlib | instance | `Mathlib/Topology/Algebra/OpenSubgroup.lean`, line 378 | `prop:open-subgroups` | Mathlib |  |
| `Subgroup.isClosed_of_isLocallyClosedAt` | Mathlib | lemma | `Mathlib/Topology/Algebra/OpenSubgroup.lean`, line 357 | `prop:open-subgroups` | Mathlib |  |
| `Subgroup.isClosed_of_isOpen` | Mathlib | lemma | `Mathlib/Topology/Algebra/OpenSubgroup.lean`, line 299 | `prop:open-subgroups` | Mathlib |  |
| `Subgroup.isMulCommutative_topologicalClosure` | Mathlib | instance | `Mathlib/Algebra/HierarchyDesign.lean`, line 310 | `prop:extension-of-identities` | Mathlib |  |
| `Subgroup.isOpen_mono` | Mathlib | theorem | `Mathlib/Topology/Algebra/OpenSubgroup.lean`, line 281 | `prop:operations-open-subgroups` | Mathlib |  |
| `Subgroup.isOpen_of_isClosed_of_finiteIndex` | Mathlib | lemma | `Mathlib/Topology/Algebra/Group/ClosedSubgroup.lean`, line 108 | `prop:open-subgroups` | Mathlib |  |
| `Subgroup.isOpen_of_mem_nhds` | Mathlib | theorem | `Mathlib/Topology/Algebra/OpenSubgroup.lean`, line 271 | `prop:open-subgroups` | Mathlib |  |
| `Subgroup.isQuotientCoveringMap` | Mathlib | lemma | `Mathlib/Topology/Covering/Quotient.lean`, line 328 | `prop:discrete-subgroup-covering` | Mathlib |  |
| `Subgroup.is_normal_topologicalClosure` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Subgroup.lean`, line 78 | `prop:closures-in-groups` | Mathlib |  |
| `Subgroup.normalCore_isClosed` | Mathlib | lemma | `Mathlib/Topology/Algebra/Group/ClosedSubgroup.lean`, line 99 | `prop:normal-core-closed` | Mathlib |  |
| `Subgroup.normalCore_le` | Mathlib | theorem | `Mathlib/Algebra/Group/Subgroup/Basic.lean`, line 740 | `prop:normal-core-closed` | Mathlib |  |
| `Subgroup.normal_le_normalCore` | Mathlib | theorem | `Mathlib/Algebra/Group/Subgroup/Basic.lean`, line 750 | `prop:normal-core-closed` | Mathlib |  |
| `Subgroup.properlyDiscontinuousSMul_iff_of_isFiniteRelIndex` | Mathlib | lemma | `Mathlib/Topology/Algebra/Group/DiscontinuousSubgroup.lean`, line 78 | `prop:properly-discontinuous-subgroups` | Mathlib |  |
| `Subgroup.properlyDiscontinuousSMul_of_le` | Mathlib | lemma | `Mathlib/Topology/Algebra/Group/DiscontinuousSubgroup.lean`, line 37 | `prop:properly-discontinuous-subgroups` | Mathlib |  |
| `Subgroup.properlyDiscontinuousSMul_of_tendsto_cofinite` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Subgroup.lean`, line 155 | `prop:discrete-subgroup-translations` | Mathlib |  |
| `Subgroup.properlyDiscontinuousSMul_opposite_of_tendsto_cofinite` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Subgroup.lean`, line 178 | `prop:discrete-subgroup-translations` | Mathlib |  |
| `Subgroup.quotient_finite_of_isOpen` | Mathlib | lemma | `Mathlib/Topology/Algebra/OpenSubgroup.lean`, line 313 | `prop:compact-open-subgroups` | Mathlib |  |
| `Subgroup.quotient_finite_of_isOpen'` | Mathlib | lemma | `Mathlib/Topology/Algebra/OpenSubgroup.lean`, line 324 | `prop:compact-open-subgroups` | Mathlib |  |
| `Subgroup.tendsto_coe_cofinite_of_isDiscrete` | Mathlib | lemma | `Mathlib/Topology/Algebra/OpenSubgroup.lean`, line 388 | `prop:discrete-subgroup-translations` | Mathlib |  |
| `Subgroup.topologicalClosure` | Mathlib | def | `Mathlib/Topology/Algebra/Group/Subgroup.lean`, line 40 | `prop:closures-in-groups` | Mathlib |  |
| `Submodule.ClosedComplemented` | Mathlib | def | `Mathlib/Topology/Algebra/Module/Complement.lean`, line 86 | `def:complemented-subspace` | Mathlib |  |
| `Submodule.ClosedComplemented.of_finiteDimensional` | Mathlib | lemma | `Mathlib/Analysis/LocallyConvex/HahnBanach.lean`, line 121 | `prop:finite-complemented` | Mathlib |  |
| `Submodule.ClosedComplemented.of_finiteDimensional_quotient` | Mathlib | theorem | `Mathlib/Topology/Algebra/Module/FiniteDimension.lean`, line 795 | `prop:finite-complemented` | Mathlib |  |
| `Submodule.IsTopCompl` | Mathlib | structure | `Mathlib/Topology/Algebra/Module/Complement.lean`, line 81 | `def:complemented-subspace` | Mathlib |  |
| `Submodule.closedComplemented_iff_isClosed_exists_isClosed_isCompl` | Mathlib | theorem | `Mathlib/Analysis/Normed/Module/Complemented.lean`, line 142 | `prop:complemented-projections` | Mathlib |  |
| `Submodule.eq_bot_of_le_smul_of_le_jacobson` | Mathlib | theorem | `Mathlib/RingTheory/Nakayama.lean`, line 120 | `thm:nakayama` | Mathlib |  |
| `Submodule.isClosed_of_finiteDimensional` | Mathlib | theorem | `Mathlib/Topology/Algebra/Module/FiniteDimension.lean`, line 569 | `thm:finite-dimensional-norms` | Mathlib |  |
| `Submodule.isTopCompl_iff_isCompl_isClosed` | Mathlib | theorem | `Mathlib/Analysis/Normed/Module/Complemented.lean`, line 93 | `prop:complemented-projections` | Mathlib |  |
| `Submodule.prodEquivOfIsTopCompl` | Mathlib | def | `Mathlib/Topology/Algebra/Module/Complement.lean`, line 435 | `prop:complemented-projections` | Mathlib |  |
| `Submodule.quotientEquivOfIsTopCompl` | Mathlib | def | `Mathlib/Topology/Algebra/Module/Complement.lean`, line 475 | `prop:complemented-projections` | Mathlib |  |
| `Submonoid.isOpen_units` | Mathlib | lemma | `Mathlib/Topology/Algebra/Group/Units.lean`, line 33 | `prop:units-products` | Mathlib |  |
| `Submonoid.units_isCompact` | Mathlib | lemma | `Mathlib/Topology/Algebra/Group/Units.lean`, line 143 | `prop:units-closed-embedding`, `prop:units-products` | Mathlib |  |
| `Subtype.dense_iff` | Mathlib | theorem | `Mathlib/Topology/Constructions.lean`, line 509 | `prop:subspace-closure` | Mathlib |  |
| `SuccOrder.accPt_principal` | Mathlib | theorem | `Mathlib/Topology/Order/SuccPred.lean`, line 99 | `prop:order-topology-ordinals` | Mathlib |  |
| `SuccOrder.isOpen_iff` | Mathlib | theorem | `Mathlib/Topology/Order/SuccPred.lean`, line 90 | `prop:order-topology-ordinals` | Mathlib |  |
| `SuccOrder.isOpen_singleton_iff` | Mathlib | theorem | `Mathlib/Topology/Order/SuccPred.lean`, line 50 | `prop:order-topology-ordinals` | Mathlib |  |
| `Sum.Lex.linearOrder` | Mathlib | instance | `Mathlib/Order/Sum/Order.lean`, line 416 | `def:sum-product-orders` | Mathlib |  |
| `TopologicalAbelianization` | Mathlib | abbrev | `Mathlib/Topology/Algebra/Group/TopologicalAbelianization.lean`, line 44 | `def:topological-abelianisation` | Mathlib |  |
| `TopologicalAbelianization.commGroup` | Mathlib | instance | `Mathlib/Topology/Algebra/Group/TopologicalAbelianization.lean`, line 50 | `def:topological-abelianisation` | Mathlib |  |
| `TopologicalAddGroup.IsSES` | Mathlib | structure | `Mathlib/Topology/Algebra/Group/Extension.lean`, line 38 | `def:short-exact-sequence-topological-groups` | Mathlib |  |
| `TopologicalGroup.IsSES` | Mathlib | structure | `Mathlib/Topology/Algebra/Group/Extension.lean`, line 31 | `def:short-exact-sequence-topological-groups` | Mathlib |  |
| `TopologicalGroup.IsSES.inducedMeasure` | Mathlib | def | `Mathlib/MeasureTheory/Measure/Haar/Extension.lean`, line 186 | `prop:haar-integral-extension` | Mathlib |  |
| `TopologicalGroup.IsSES.integral_inducedMeasure` | Mathlib | theorem | `Mathlib/MeasureTheory/Measure/Haar/Extension.lean`, line 194 | `prop:haar-integral-extension` | Mathlib |  |
| `TopologicalGroup.IsSES.isHaarMeasure_inducedMeasure` | Mathlib | instance | `Mathlib/MeasureTheory/Measure/Haar/Extension.lean`, line 199 | `prop:haar-integral-extension` | Mathlib |  |
| `TopologicalGroup.IsSES.ofClosedSubgroup` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Extension.lean`, line 51 | `prop:closed-normal-subgroup-extension` | Mathlib |  |
| `TopologicalGroup.IsSES.pushforward` | Mathlib | def | `Mathlib/MeasureTheory/Measure/Haar/Extension.lean`, line 82 | `prop:haar-integral-extension` | Mathlib |  |
| `TopologicalGroup.IsSES.pushforward_apply_apply` | Mathlib | theorem | `Mathlib/MeasureTheory/Measure/Haar/Extension.lean`, line 143 | `prop:haar-integral-extension` | Mathlib |  |
| `TopologicalSpace` | Mathlib | class | `Mathlib/Topology/Defs/Basic.lean`, line 71 | `def:topological-space` | Mathlib |  |
| `TopologicalSpace.GenerateOpen` | Mathlib | inductive | `Mathlib/Topology/Order.lean`, line 62 | `def:generated-topology` | Mathlib |  |
| `TopologicalSpace.IsCompletelyMetrizableSpace` | Mathlib | class | `Mathlib/Topology/Metrizable/CompletelyMetrizable.lean`, line 159 | `def:polish-space` | Mathlib |  |
| `TopologicalSpace.IsCompletelyMetrizableSpace.pi_countable` | Mathlib | instance | `Mathlib/Topology/Metrizable/CompletelyMetrizable.lean`, line 225 | `prop:polish-operations` | Mathlib |  |
| `TopologicalSpace.IsCompletelyMetrizableSpace.sigma` | Mathlib | instance | `Mathlib/Topology/Metrizable/CompletelyMetrizable.lean`, line 231 | `prop:polish-operations` | Mathlib |  |
| `TopologicalSpace.PositiveCompacts.locallyCompactSpace_of_group` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Compact.lean`, line 32 | `def:locally-compact-group` | Mathlib |  |
| `TopologicalSpace.coinduced` | Mathlib | def | `Mathlib/Topology/Defs/Induced.lean`, line 87 | `def:induced-coinduced` | Mathlib |  |
| `TopologicalSpace.ext` | Mathlib | theorem | `Mathlib/Topology/Basic.lean`, line 61 | `prop:open-closed-sets` | Mathlib |  |
| `TopologicalSpace.ext_iff_nhds` | Mathlib | theorem | `Mathlib/Topology/Neighborhoods.lean`, line 257 | `prop:topology-from-neighbourhoods` | Mathlib |  |
| `TopologicalSpace.generateFrom` | Mathlib | def | `Mathlib/Topology/Order.lean`, line 70 | `def:generated-topology` | Mathlib |  |
| `TopologicalSpace.induced` | Mathlib | def | `Mathlib/Topology/Defs/Induced.lean`, line 65 | `def:induced-coinduced` | Mathlib |  |
| `TopologicalSpace.isOpen_generateFrom_of_mem` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 76 | `prop:generated-topology` | Mathlib |  |
| `TopologicalSpace.isOpen_top_iff` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 288 | `prop:lattice-of-topologies` | Mathlib |  |
| `TopologicalSpace.isTopologicalBasis_of_subbasis` | Mathlib | theorem | `Mathlib/Topology/Bases.lean`, line 84 | `prop:generated-topology` | Mathlib |  |
| `TopologicalSpace.le_def` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 152 | `def:finer-topology` | Mathlib |  |
| `TopologicalSpace.le_generateFrom_iff_subset_isOpen` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 155 | `prop:generated-topology` | Mathlib |  |
| `TopologicalSpace.mkOfNhds` | Mathlib | def | `Mathlib/Topology/Order.lean`, line 101 | `prop:topology-from-neighbourhoods` | Mathlib |  |
| `TopologicalSpace.nhds_generateFrom` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 80 | `prop:generated-topology` | Mathlib |  |
| `TopologicalSpace.nhds_mkOfNhds` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 121 | `prop:topology-from-neighbourhoods` | Mathlib |  |
| `TopologicalSpace.ofClosed` | Mathlib | def | `Mathlib/Topology/Basic.lean`, line 44 | `prop:open-closed-sets` | Mathlib |  |
| `TopologicalSpace.upgradeIsCompletelyMetrizable` | Mathlib | def | `Mathlib/Topology/Metrizable/CompletelyMetrizable.lean`, line 210 | `def:polish-space` | Mathlib |  |
| `Topology.IsClosedEmbedding` | Mathlib | structure | `Mathlib/Topology/Defs/Induced.lean`, line 161 | `def:open-closed-embedding` | Mathlib |  |
| `Topology.IsClosedEmbedding.comp` | Mathlib | theorem | `Mathlib/Topology/Maps/Basic.lean`, line 862 | `prop:open-closed-embeddings` | Mathlib |  |
| `Topology.IsClosedEmbedding.generalLinearGroup_map` | Mathlib | lemma | `Mathlib/Topology/Algebra/Group/Matrix.lean`, line 56 | `prop:general-linear-groups` | Mathlib |  |
| `Topology.IsClosedEmbedding.inl` | Mathlib | theorem | `Mathlib/Topology/Constructions/SumProd.lean`, line 817 | `prop:sum-topology` | Mathlib |  |
| `Topology.IsClosedEmbedding.inr` | Mathlib | theorem | `Mathlib/Topology/Constructions/SumProd.lean`, line 820 | `prop:sum-topology` | Mathlib |  |
| `Topology.IsClosedEmbedding.isClosedEmbedding_iff_continuous_injective_isClosedMap` | Mathlib | lemma | `Mathlib/Topology/Maps/Basic.lean`, line 853 | `prop:open-closed-embeddings` | Mathlib |  |
| `Topology.IsClosedEmbedding.polishSpace` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/Polish.lean`, line 83 | `prop:polish-operations` | Mathlib |  |
| `Topology.IsClosedEmbedding.sigmaMk` | Mathlib | lemma | `Mathlib/Topology/Constructions.lean`, line 1295 | `prop:sum-topology` | Mathlib |  |
| `Topology.IsClosedEmbedding.specialLinearGroup_map` | Mathlib | lemma | `Mathlib/Topology/Algebra/Group/Matrix.lean`, line 122 | `prop:special-linear-groups` | Mathlib |  |
| `Topology.IsClosedEmbedding.units_map` | Mathlib | lemma | `Mathlib/Topology/Algebra/Group/Units.lean`, line 124 | `prop:units-closed-embedding` | Mathlib |  |
| `Topology.IsClosedEmbedding.weaklyLocallyCompactSpace` | Mathlib | theorem | `Mathlib/Topology/Compactness/LocallyCompact.lean`, line 43 | `prop:units-closed-embedding` | Mathlib |  |
| `Topology.IsCoinducing` | Mathlib | structure | `Mathlib/Topology/Defs/Induced.lean`, line 142 | `def:quotient-map` | Mathlib |  |
| `Topology.IsEmbedding` | Mathlib | structure | `Mathlib/Topology/Defs/Induced.lean`, line 149 | `def:embedding` | Mathlib |  |
| `Topology.IsEmbedding.comp` | Mathlib | lemma | `Mathlib/Topology/Maps/Basic.lean`, line 212 | `prop:embeddings` | Mathlib |  |
| `Topology.IsEmbedding.generalLinearGroup_map` | Mathlib | lemma | `Mathlib/Topology/Algebra/Group/Matrix.lean`, line 50 | `prop:general-linear-groups` | Mathlib |  |
| `Topology.IsEmbedding.inclusion` | Mathlib | lemma | `Mathlib/Topology/Constructions.lean`, line 625 | `prop:subspaces` | Mathlib |  |
| `Topology.IsEmbedding.of_comp_iff` | Mathlib | lemma | `Mathlib/Topology/Maps/Basic.lean`, line 215 | `prop:embeddings` | Mathlib |  |
| `Topology.IsEmbedding.prodMap` | Mathlib | lemma | `Mathlib/Topology/Constructions/SumProd.lean`, line 608 | `prop:product-subspaces` | Mathlib |  |
| `Topology.IsEmbedding.specialLinearGroup_map` | Mathlib | lemma | `Mathlib/Topology/Algebra/Group/Matrix.lean`, line 106 | `prop:special-linear-groups` | Mathlib |  |
| `Topology.IsEmbedding.subtypeVal` | Mathlib | lemma | `Mathlib/Topology/Constructions.lean`, line 376 | `prop:embeddings` | Mathlib |  |
| `Topology.IsEmbedding.toHomeomorph` | Mathlib | def | `Mathlib/Topology/Homeomorph/Lemmas.lean`, line 417 | `prop:embeddings` | Mathlib |  |
| `Topology.IsEmbedding.units_map` | Mathlib | lemma | `Mathlib/Topology/Algebra/Constructions.lean`, line 192 | `prop:unit-topology-maps`, `prop:units-products` | Mathlib |  |
| `Topology.IsInducing` | Mathlib | structure | `Mathlib/Topology/Defs/Induced.lean`, line 134 | `def:embedding` | Mathlib |  |
| `Topology.IsInducing.closure_eq_preimage_closure_image` | Mathlib | lemma | `Mathlib/Topology/Maps/Basic.lean`, line 136 | `prop:embeddings` | Mathlib |  |
| `Topology.IsInducing.comp` | Mathlib | lemma | `Mathlib/Topology/Maps/Basic.lean`, line 73 | `prop:embeddings` | Mathlib |  |
| `Topology.IsInducing.continuous` | Mathlib | lemma | `Mathlib/Topology/Maps/Basic.lean`, line 133 | `prop:embeddings` | Mathlib |  |
| `Topology.IsInducing.continuous_iff` | Mathlib | lemma | `Mathlib/Topology/Maps/Basic.lean`, line 124 | `prop:embeddings`, `prop:subspace-maps` | Mathlib |  |
| `Topology.IsInducing.isMeagre_image` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 367 | `prop:meagre` | Mathlib |  |
| `Topology.IsInducing.isNowhereDense_image` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 280 | `prop:nowhere-dense` | Mathlib |  |
| `Topology.IsInducing.isTopologicalGroup` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Basic.lean`, line 275 | `prop:topological-subgroups` | Mathlib |  |
| `Topology.IsInducing.of_comp_iff` | Mathlib | lemma | `Mathlib/Topology/Maps/Basic.lean`, line 77 | `prop:embeddings` | Mathlib |  |
| `Topology.IsInducing.piMap` | Mathlib | lemma | `Mathlib/Topology/Constructions.lean`, line 853 | `prop:product-subspaces` | Mathlib |  |
| `Topology.IsInducing.prodMap` | Mathlib | lemma | `Mathlib/Topology/Constructions/SumProd.lean`, line 585 | `prop:product-subspaces` | Mathlib |  |
| `Topology.IsInducing.subtypeVal` | Mathlib | lemma | `Mathlib/Topology/Constructions.lean`, line 370 | `prop:subspace-maps` | Mathlib |  |
| `Topology.IsOpenEmbedding` | Mathlib | structure | `Mathlib/Topology/Defs/Induced.lean`, line 155 | `def:open-closed-embedding` | Mathlib |  |
| `Topology.IsOpenEmbedding.baireSpace` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 98 | `prop:baire-subspaces` | Mathlib |  |
| `Topology.IsOpenEmbedding.comp` | Mathlib | lemma | `Mathlib/Topology/Maps/Basic.lean`, line 779 | `prop:open-closed-embeddings` | Mathlib |  |
| `Topology.IsOpenEmbedding.inl` | Mathlib | lemma | `Mathlib/Topology/Constructions/SumProd.lean`, line 795 | `prop:sum-topology` | Mathlib |  |
| `Topology.IsOpenEmbedding.inr` | Mathlib | lemma | `Mathlib/Topology/Constructions/SumProd.lean`, line 798 | `prop:sum-topology` | Mathlib |  |
| `Topology.IsOpenEmbedding.sigmaMk` | Mathlib | lemma | `Mathlib/Topology/Constructions.lean`, line 1292 | `prop:sum-topology` | Mathlib |  |
| `Topology.IsQuotientMap` | Mathlib | structure | `Mathlib/Topology/Defs/Induced.lean`, line 168 | `def:quotient-map` | Mathlib |  |
| `Topology.IsQuotientMap.comp` | Mathlib | theorem | `Mathlib/Topology/Maps/Basic.lean`, line 336 | `prop:quotient-map-composition` | Mathlib |  |
| `Topology.IsQuotientMap.continuous` | Mathlib | theorem | `Mathlib/Topology/Maps/Basic.lean`, line 361 | `prop:quotient-maps` | Mathlib |  |
| `Topology.IsQuotientMap.continuous_iff` | Mathlib | theorem | `Mathlib/Topology/Maps/Basic.lean`, line 357 | `prop:quotient-universal` | Mathlib |  |
| `Topology.IsQuotientMap.homeomorph` | Mathlib | def | `Mathlib/Topology/ContinuousMap/Basic.lean`, line 467 | `prop:quotient-maps` | Mathlib |  |
| `Topology.IsQuotientMap.of_comp` | Mathlib | theorem | `Mathlib/Topology/Maps/Basic.lean`, line 339 | `prop:quotient-map-composition` | Mathlib |  |
| `Topology.IsQuotientMap.of_inverse` | Mathlib | theorem | `Mathlib/Topology/Maps/Basic.lean`, line 354 | `prop:quotient-criteria` | Mathlib |  |
| `Topology.IsQuotientMap.restrictPreimage_isOpen` | Mathlib | theorem | `Mathlib/Topology/Constructions.lean`, line 673 | `prop:quotient-criteria` | Mathlib |  |
| `Topology.IsStrictMap` | Mathlib | def | `Mathlib/Topology/Maps/Strict/Basic.lean`, line 50 | `prop:strict-morphisms` | Mathlib |  |
| `Topology.IsStrictMap.continuous` | Mathlib | lemma | `Mathlib/Topology/Maps/Strict/Basic.lean`, line 84 | `prop:strict-morphisms` | Mathlib |  |
| `Topology.isInducing_iff_nhds` | Mathlib | lemma | `Mathlib/Topology/Maps/Basic.lean`, line 85 | `prop:embeddings` | Mathlib |  |
| `Topology.isOpenEmbedding_iff_continuous_injective_isOpenMap` | Mathlib | lemma | `Mathlib/Topology/Maps/Basic.lean`, line 767 | `prop:open-closed-embeddings` | Mathlib |  |
| `Topology.isOpenEmbedding_iff_isEmbedding_isOpenMap` | Mathlib | lemma | `Mathlib/Topology/Maps/Basic.lean`, line 757 | `prop:open-closed-embeddings` | Mathlib |  |
| `Topology.isQuotientMap_iff_isClosed` | Mathlib | theorem | `Mathlib/Topology/Maps/Basic.lean`, line 325 | `prop:quotient-maps` | Mathlib |  |
| `TotallyBounded` | Mathlib | def | `Mathlib/Topology/UniformSpace/Cauchy.lean`, line 484 | `def:quasi-complete` | Mathlib |  |
| `TotallyBounded.closure` | Mathlib | theorem | `Mathlib/Topology/UniformSpace/Cauchy.lean`, line 563 | `prop:totally-bounded-sets` | Mathlib |  |
| `TotallyBounded.convexHull` | Mathlib | lemma | `Mathlib/Analysis/Convex/TotallyBounded.lean`, line 36 | `cor:closed-convex-hull-compact`, `prop:totally-bounded-sets` | Mathlib |  |
| `TotallyBounded.isCompact_of_isComplete` | Mathlib | theorem | `Mathlib/Topology/UniformSpace/Cauchy.lean`, line 747 | `prop:totally-bounded-sets` | Mathlib |  |
| `TotallyBounded.isVonNBounded` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/Bounded.lean`, line 421 | `prop:quasi-complete`, `prop:totally-bounded-sets` | Mathlib |  |
| `TotallyBounded.subset` | Mathlib | theorem | `Mathlib/Topology/UniformSpace/Cauchy.lean`, line 540 | `prop:totally-bounded-sets` | Mathlib |  |
| `TotallyBounded.union` | Mathlib | lemma | `Mathlib/Topology/UniformSpace/Cauchy.lean`, line 639 | `prop:totally-bounded-sets` | Mathlib |  |
| `Turing.FinTM2` | Mathlib | structure | `Mathlib/Computability/TuringMachine/Computable.lean`, line 46 | `def:polynomial-time-computable` | Mathlib |  |
| `Turing.PartrecToTM2.codeSupp` | Mathlib | def | `Mathlib/Computability/TuringMachine/ToPartrec.lean`, line 1041 | `thm:sequence-functions-stack-machines` | Mathlib |  |
| `Turing.PartrecToTM2.halt` | Mathlib | def | `Mathlib/Computability/TuringMachine/ToPartrec.lean`, line 536 | `thm:sequence-functions-stack-machines` | Mathlib |  |
| `Turing.PartrecToTM2.init` | Mathlib | def | `Mathlib/Computability/TuringMachine/ToPartrec.lean`, line 933 | `thm:sequence-functions-stack-machines` | Mathlib |  |
| `Turing.PartrecToTM2.tr` | Mathlib | def | `Mathlib/Computability/TuringMachine/ToPartrec.lean`, line 300 | `thm:sequence-functions-stack-machines` | Mathlib |  |
| `Turing.PartrecToTM2.trList` | Mathlib | def | `Mathlib/Computability/TuringMachine/ToPartrec.lean`, line 462 | `def:turing-computable-function` | Mathlib |  |
| `Turing.PartrecToTM2.trNat` | Mathlib | def | `Mathlib/Computability/TuringMachine/ToPartrec.lean`, line 442 | `def:turing-computable-function` | Mathlib |  |
| `Turing.PartrecToTM2.tr_eval` | Mathlib | theorem | `Mathlib/Computability/TuringMachine/ToPartrec.lean`, line 941 | `thm:sequence-functions-stack-machines`, `thm:turing-computes-partial-recursive` | Mathlib |  |
| `Turing.PartrecToTM2.tr_supports` | Mathlib | theorem | `Mathlib/Computability/TuringMachine/ToPartrec.lean`, line 1273 | `thm:sequence-functions-stack-machines`, `thm:turing-computes-partial-recursive` | Mathlib |  |
| `Turing.TM0.Cfg` | Mathlib | structure | `Mathlib/Computability/TuringMachine/PostTuringMachine.lean`, line 142 | `def:turing-machine` | Mathlib |  |
| `Turing.TM0.Machine` | Mathlib | def | `Mathlib/Computability/TuringMachine/PostTuringMachine.lean`, line 133 | `def:turing-machine` | Mathlib |  |
| `Turing.TM0.Machine.map` | Mathlib | def | `Mathlib/Computability/TuringMachine/PostTuringMachine.lean`, line 220 | `prop:turing-machine-states` | Mathlib |  |
| `Turing.TM0.Machine.map_respects` | Mathlib | theorem | `Mathlib/Computability/TuringMachine/PostTuringMachine.lean`, line 239 | `prop:turing-machine-states` | Mathlib |  |
| `Turing.TM0.Machine.map_step` | Mathlib | theorem | `Mathlib/Computability/TuringMachine/PostTuringMachine.lean`, line 223 | `prop:turing-machine-states` | Mathlib |  |
| `Turing.TM0.Stmt` | Mathlib | inductive | `Mathlib/Computability/TuringMachine/PostTuringMachine.lean`, line 116 | `def:turing-machine` | Mathlib |  |
| `Turing.TM0.Supports` | Mathlib | def | `Mathlib/Computability/TuringMachine/PostTuringMachine.lean`, line 181 | `prop:turing-machine-states` | Mathlib |  |
| `Turing.TM0.eval` | Mathlib | def | `Mathlib/Computability/TuringMachine/PostTuringMachine.lean`, line 171 | `def:turing-machine` | Mathlib |  |
| `Turing.TM0.init` | Mathlib | def | `Mathlib/Computability/TuringMachine/PostTuringMachine.lean`, line 167 | `def:turing-machine` | Mathlib |  |
| `Turing.TM0.step` | Mathlib | def | `Mathlib/Computability/TuringMachine/PostTuringMachine.lean`, line 157 | `def:turing-machine` | Mathlib |  |
| `Turing.TM0.step_supports` | Mathlib | theorem | `Mathlib/Computability/TuringMachine/PostTuringMachine.lean`, line 184 | `prop:turing-machine-states` | Mathlib |  |
| `Turing.TM0to1.tr` | Mathlib | def | `Mathlib/Computability/TuringMachine/PostTuringMachine.lean`, line 984 | `prop:turing-to-program-machine` | Mathlib |  |
| `Turing.TM0to1.trCfg` | Mathlib | def | `Mathlib/Computability/TuringMachine/PostTuringMachine.lean`, line 994 | `prop:turing-to-program-machine` | Mathlib |  |
| `Turing.TM0to1.tr_respects` | Mathlib | theorem | `Mathlib/Computability/TuringMachine/PostTuringMachine.lean`, line 997 | `prop:turing-to-program-machine`, `thm:turing-model-equivalence` | Mathlib |  |
| `Turing.TM1.Cfg` | Mathlib | structure | `Mathlib/Computability/TuringMachine/PostTuringMachine.lean`, line 324 | `def:program-machine` | Mathlib |  |
| `Turing.TM1.Stmt` | Mathlib | inductive | `Mathlib/Computability/TuringMachine/PostTuringMachine.lean`, line 310 | `def:program-machine` | Mathlib |  |
| `Turing.TM1.eval` | Mathlib | def | `Mathlib/Computability/TuringMachine/PostTuringMachine.lean`, line 453 | `def:program-machine` | Mathlib |  |
| `Turing.TM1.init` | Mathlib | def | `Mathlib/Computability/TuringMachine/PostTuringMachine.lean`, line 448 | `def:program-machine` | Mathlib |  |
| `Turing.TM1.step` | Mathlib | def | `Mathlib/Computability/TuringMachine/PostTuringMachine.lean`, line 347 | `def:program-machine` | Mathlib |  |
| `Turing.TM1.stepAux` | Mathlib | def | `Mathlib/Computability/TuringMachine/PostTuringMachine.lean`, line 338 | `def:program-machine` | Mathlib |  |
| `Turing.TM1to0.tr` | Mathlib | def | `Mathlib/Computability/TuringMachine/PostTuringMachine.lean`, line 515 | `prop:program-to-turing-machine` | Mathlib |  |
| `Turing.TM1to0.trCfg` | Mathlib | def | `Mathlib/Computability/TuringMachine/PostTuringMachine.lean`, line 520 | `prop:program-to-turing-machine` | Mathlib |  |
| `Turing.TM1to0.trStmts` | Mathlib | def | `Mathlib/Computability/TuringMachine/PostTuringMachine.lean`, line 550 | `prop:program-to-turing-machine` | Mathlib |  |
| `Turing.TM1to0.tr_eval` | Mathlib | theorem | `Mathlib/Computability/TuringMachine/PostTuringMachine.lean`, line 540 | `prop:program-to-turing-machine`, `thm:turing-computes-partial-recursive`, `thm:turing-model-equivalence` | Mathlib |  |
| `Turing.TM1to0.tr_respects` | Mathlib | theorem | `Mathlib/Computability/TuringMachine/PostTuringMachine.lean`, line 523 | `prop:program-to-turing-machine` | Mathlib |  |
| `Turing.TM1to0.tr_supports` | Mathlib | theorem | `Mathlib/Computability/TuringMachine/PostTuringMachine.lean`, line 556 | `prop:program-to-turing-machine` | Mathlib |  |
| `Turing.TM1to1.exists_enc_dec` | Mathlib | theorem | `Mathlib/Computability/TuringMachine/PostTuringMachine.lean`, line 632 | `prop:two-letter-alphabet` | Mathlib |  |
| `Turing.TM1to1.tr` | Mathlib | def | `Mathlib/Computability/TuringMachine/PostTuringMachine.lean`, line 751 | `prop:two-letter-alphabet` | Mathlib |  |
| `Turing.TM1to1.trCfg` | Mathlib | def | `Mathlib/Computability/TuringMachine/PostTuringMachine.lean`, line 756 | `prop:two-letter-alphabet` | Mathlib |  |
| `Turing.TM1to1.trTape` | Mathlib | def | `Mathlib/Computability/TuringMachine/PostTuringMachine.lean`, line 742 | `prop:two-letter-alphabet` | Mathlib |  |
| `Turing.TM1to1.tr_respects` | Mathlib | theorem | `Mathlib/Computability/TuringMachine/PostTuringMachine.lean`, line 838 | `prop:two-letter-alphabet` | Mathlib |  |
| `Turing.TM1to1.tr_supports` | Mathlib | theorem | `Mathlib/Computability/TuringMachine/PostTuringMachine.lean`, line 901 | `prop:two-letter-alphabet` | Mathlib |  |
| `Turing.TM2.Cfg` | Mathlib | structure | `Mathlib/Computability/TuringMachine/StackTuringMachine.lean`, line 142 | `def:stack-machine` | Mathlib |  |
| `Turing.TM2.Stmt` | Mathlib | inductive | `Mathlib/Computability/TuringMachine/StackTuringMachine.lean`, line 125 | `def:stack-machine` | Mathlib |  |
| `Turing.TM2.eval` | Mathlib | def | `Mathlib/Computability/TuringMachine/StackTuringMachine.lean`, line 287 | `def:stack-machine` | Mathlib |  |
| `Turing.TM2.init` | Mathlib | def | `Mathlib/Computability/TuringMachine/StackTuringMachine.lean`, line 283 | `def:stack-machine` | Mathlib |  |
| `Turing.TM2.step` | Mathlib | def | `Mathlib/Computability/TuringMachine/StackTuringMachine.lean`, line 169 | `def:stack-machine` | Mathlib |  |
| `Turing.TM2.stepAux` | Mathlib | def | `Mathlib/Computability/TuringMachine/StackTuringMachine.lean`, line 159 | `def:stack-machine` | Mathlib |  |
| `Turing.TM2ComputableInPolyTime` | Mathlib | structure | `Mathlib/Computability/TuringMachine/Computable.lean`, line 174 | `def:polynomial-time-computable` | Mathlib |  |
| `Turing.TM2ComputableInTime` | Mathlib | structure | `Mathlib/Computability/TuringMachine/Computable.lean`, line 161 | `def:polynomial-time-computable` | Mathlib |  |
| `Turing.TM2OutputsInTime` | Mathlib | def | `Mathlib/Computability/TuringMachine/Computable.lean`, line 130 | `def:polynomial-time-computable` | Mathlib |  |
| `Turing.TM2to1.TrCfg` | Mathlib | inductive | `Mathlib/Computability/TuringMachine/StackTuringMachine.lean`, line 632 | `prop:stack-to-program-machine` | Mathlib |  |
| `Turing.TM2to1.tr` | Mathlib | def | `Mathlib/Computability/TuringMachine/StackTuringMachine.lean`, line 624 | `prop:stack-to-program-machine` | Mathlib |  |
| `Turing.TM2to1.trCfg_init` | Mathlib | theorem | `Mathlib/Computability/TuringMachine/StackTuringMachine.lean`, line 709 | `prop:stack-to-program-machine` | Mathlib |  |
| `Turing.TM2to1.tr_eval` | Mathlib | theorem | `Mathlib/Computability/TuringMachine/StackTuringMachine.lean`, line 735 | `prop:stack-to-program-machine`, `thm:turing-computes-partial-recursive`, `thm:turing-model-equivalence` | Mathlib |  |
| `Turing.TM2to1.tr_eval_dom` | Mathlib | theorem | `Mathlib/Computability/TuringMachine/StackTuringMachine.lean`, line 731 | `prop:stack-to-program-machine`, `thm:turing-model-equivalence` | Mathlib |  |
| `Turing.TM2to1.tr_respects` | Mathlib | theorem | `Mathlib/Computability/TuringMachine/StackTuringMachine.lean`, line 687 | `prop:stack-to-program-machine` | Mathlib |  |
| `Turing.TM2to1.tr_supports` | Mathlib | theorem | `Mathlib/Computability/TuringMachine/StackTuringMachine.lean`, line 758 | `prop:stack-to-program-machine` | Mathlib |  |
| `Turing.Tape` | Mathlib | structure | `Mathlib/Computability/TuringMachine/Tape.lean`, line 410 | `def:turing-machine` | Mathlib |  |
| `Turing.Tape.mk₁` | Mathlib | def | `Mathlib/Computability/TuringMachine/Tape.lean`, line 496 | `def:turing-machine` | Mathlib |  |
| `Turing.Tape.move` | Mathlib | def | `Mathlib/Computability/TuringMachine/Tape.lean`, line 438 | `def:turing-machine` | Mathlib |  |
| `Turing.Tape.nth` | Mathlib | def | `Mathlib/Computability/TuringMachine/Tape.lean`, line 501 | `def:turing-machine` | Mathlib |  |
| `Turing.Tape.write` | Mathlib | def | `Mathlib/Computability/TuringMachine/Tape.lean`, line 544 | `def:turing-machine` | Mathlib |  |
| `Turing.ToPartrec.Code` | Mathlib | inductive | `Mathlib/Computability/TuringMachine/Config.lean`, line 76 | `def:sequence-functions` | Mathlib |  |
| `Turing.ToPartrec.Code.case_eval` | Mathlib | theorem | `Mathlib/Computability/TuringMachine/Config.lean`, line 152 | `def:sequence-functions` | Mathlib |  |
| `Turing.ToPartrec.Code.comp_eval` | Mathlib | theorem | `Mathlib/Computability/TuringMachine/Config.lean`, line 148 | `def:sequence-functions` | Mathlib |  |
| `Turing.ToPartrec.Code.cons_eval` | Mathlib | theorem | `Mathlib/Computability/TuringMachine/Config.lean`, line 141 | `def:sequence-functions` | Mathlib |  |
| `Turing.ToPartrec.Code.eval` | Mathlib | def | `Mathlib/Computability/TuringMachine/Config.lean`, line 112 | `def:sequence-functions` | Mathlib |  |
| `Turing.ToPartrec.Code.exists_code` | Mathlib | theorem | `Mathlib/Computability/TuringMachine/Config.lean`, line 271 | `thm:partial-recursive-sequence-functions`, `thm:turing-computes-partial-recursive` | Mathlib |  |
| `Turing.ToPartrec.Code.fix_eval` | Mathlib | theorem | `Mathlib/Computability/TuringMachine/Config.lean`, line 157 | `def:sequence-functions` | Mathlib |  |
| `Turing.ToPartrec.Code.succ_eval` | Mathlib | theorem | `Mathlib/Computability/TuringMachine/Config.lean`, line 133 | `def:sequence-functions` | Mathlib |  |
| `Turing.ToPartrec.Code.tail_eval` | Mathlib | theorem | `Mathlib/Computability/TuringMachine/Config.lean`, line 137 | `def:sequence-functions` | Mathlib |  |
| `Turing.ToPartrec.Code.zero'_eval` | Mathlib | theorem | `Mathlib/Computability/TuringMachine/Config.lean`, line 129 | `def:sequence-functions` | Mathlib |  |
| `Turing.haltList` | Mathlib | def | `Mathlib/Computability/TuringMachine/Computable.lean`, line 118 | `def:polynomial-time-computable` | Mathlib |  |
| `Turing.idComputableInPolyTime` | Mathlib | def | `Mathlib/Computability/TuringMachine/Computable.lean`, line 216 | `prop:polynomial-time-functions` | Mathlib |  |
| `Turing.initList` | Mathlib | def | `Mathlib/Computability/TuringMachine/Computable.lean`, line 110 | `def:polynomial-time-computable` | Mathlib |  |
| `TuringDegree` | Mathlib | abbrev | `Mathlib/Computability/TuringDegree.lean`, line 100 | `def:turing-degree` | Mathlib |  |
| `TuringDegree.instPartialOrder` | Mathlib | instance | `Mathlib/Computability/TuringDegree.lean`, line 109 | `thm:turing-degrees-order` | Mathlib |  |
| `TuringEquivalent` | Mathlib | abbrev | `Mathlib/Computability/TuringDegree.lean`, line 51 | `def:turing-reducibility` | Mathlib |  |
| `TuringEquivalent.equivalence` | Mathlib | theorem | `Mathlib/Computability/TuringDegree.lean`, line 82 | `thm:turing-preorder` | Mathlib |  |
| `TuringReducible` | Mathlib | abbrev | `Mathlib/Computability/TuringDegree.lean`, line 45 | `def:turing-reducibility` | Mathlib |  |
| `TuringReducible.partrec_of_const` | Mathlib | lemma | `Mathlib/Computability/TuringDegree.lean`, line 64 | `thm:turing-degrees-order`, `thm:turing-preorder` | Mathlib |  |
| `TuringReducible.refl` | Mathlib | theorem | `Mathlib/Computability/TuringDegree.lean`, line 72 | `thm:turing-preorder` | Mathlib |  |
| `TuringReducible.trans` | Mathlib | theorem | `Mathlib/Computability/TuringDegree.lean`, line 75 | `thm:turing-preorder` | Mathlib |  |
| `Ultrafilter` | Mathlib | structure | `Mathlib/Order/Filter/Ultrafilter/Defs.lean`, line 44 | `def:ultrafilter`, `prop:ultrafilter-properties` | Mathlib |  |
| `Ultrafilter.clusterPt_iff` | Mathlib | theorem | `Mathlib/Topology/Ultrafilter.lean`, line 27 | `prop:cluster-points` | Mathlib |  |
| `Ultrafilter.comap` | Mathlib | def | `Mathlib/Order/Filter/Ultrafilter/Defs.lean`, line 201 | `prop:ultrafilter-images` | Mathlib |  |
| `Ultrafilter.compl_mem_iff_notMem` | Mathlib | theorem | `Mathlib/Order/Filter/Ultrafilter/Defs.lean`, line 120 | `prop:ultrafilter-properties` | Mathlib |  |
| `Ultrafilter.compl_notMem_iff` | Mathlib | theorem | `Mathlib/Order/Filter/Ultrafilter/Defs.lean`, line 108 | `def:ultrafilter`, `prop:ultrafilter-properties` | Mathlib |  |
| `Ultrafilter.eq_pure_of_finite` | Mathlib | theorem | `Mathlib/Order/Filter/Ultrafilter/Basic.lean`, line 59 | `prop:ultrafilter-properties` | Mathlib |  |
| `Ultrafilter.eq_pure_of_finite_mem` | Mathlib | theorem | `Mathlib/Order/Filter/Ultrafilter/Basic.lean`, line 54 | `prop:ultrafilter-properties` | Mathlib |  |
| `Ultrafilter.eventually_imp` | Mathlib | theorem | `Mathlib/Order/Filter/Ultrafilter/Defs.lean`, line 171 | `prop:ultrafilter-properties` | Mathlib |  |
| `Ultrafilter.exists_le` | Mathlib | theorem | `Mathlib/Order/Filter/Ultrafilter/Defs.lean`, line 296 | `lem:ultrafilter-lemma` | Mathlib |  |
| `Ultrafilter.exists_ultrafilter_of_finite_inter_nonempty` | Mathlib | theorem | `Mathlib/Order/Filter/Ultrafilter/Basic.lean`, line 71 | `lem:ultrafilter-lemma` | Mathlib |  |
| `Ultrafilter.finite_biUnion_mem_iff` | Mathlib | theorem | `Mathlib/Order/Filter/Ultrafilter/Basic.lean`, line 40 | `prop:ultrafilter-properties` | Mathlib |  |
| `Ultrafilter.finite_sUnion_mem_iff` | Mathlib | theorem | `Mathlib/Order/Filter/Ultrafilter/Basic.lean`, line 35 | `prop:ultrafilter-properties` | Mathlib |  |
| `Ultrafilter.le_cofinite_or_eq_pure` | Mathlib | theorem | `Mathlib/Order/Filter/Ultrafilter/Basic.lean`, line 65 | `prop:ultrafilter-properties` | Mathlib |  |
| `Ultrafilter.map` | Mathlib | def | `Mathlib/Order/Filter/Ultrafilter/Defs.lean`, line 175 | `prop:ultrafilter-images` | Mathlib |  |
| `Ultrafilter.map_map` | Mathlib | theorem | `Mathlib/Order/Filter/Ultrafilter/Defs.lean`, line 195 | `prop:ultrafilter-images` | Mathlib |  |
| `Ultrafilter.map_pure` | Mathlib | theorem | `Mathlib/Order/Filter/Ultrafilter/Defs.lean`, line 246 | `prop:ultrafilter-images` | Mathlib |  |
| `Ultrafilter.mem_comap` | Mathlib | theorem | `Mathlib/Order/Filter/Ultrafilter/Defs.lean`, line 209 | `prop:ultrafilter-images` | Mathlib |  |
| `Ultrafilter.mem_map` | Mathlib | theorem | `Mathlib/Order/Filter/Ultrafilter/Defs.lean`, line 183 | `prop:ultrafilter-images` | Mathlib |  |
| `Ultrafilter.mem_pure` | Mathlib | theorem | `Mathlib/Order/Filter/Ultrafilter/Defs.lean`, line 238 | `def:ultrafilter` | Mathlib |  |
| `Ultrafilter.ofComapInfPrincipal` | Mathlib | def | `Mathlib/Order/Filter/Ultrafilter/Defs.lean`, line 376 | `prop:ultrafilter-images` | Mathlib |  |
| `Ultrafilter.ofComapInfPrincipal_eq_of_map` | Mathlib | theorem | `Mathlib/Order/Filter/Ultrafilter/Defs.lean`, line 385 | `prop:ultrafilter-images` | Mathlib |  |
| `Ultrafilter.ofComapInfPrincipal_mem` | Mathlib | theorem | `Mathlib/Order/Filter/Ultrafilter/Defs.lean`, line 379 | `prop:ultrafilter-images` | Mathlib |  |
| `Ultrafilter.ofComplNotMemIff` | Mathlib | def | `Mathlib/Order/Filter/Ultrafilter/Defs.lean`, line 129 | `def:ultrafilter`, `prop:ultrafilter-properties` | Mathlib |  |
| `Ultrafilter.union_mem_iff` | Mathlib | theorem | `Mathlib/Order/Filter/Ultrafilter/Defs.lean`, line 155 | `prop:ultrafilter-properties` | Mathlib |  |
| `UniformContinuous` | Mathlib | def | `Mathlib/Topology/UniformSpace/Defs.lean`, line 663 | `def:uniform-structure` | Mathlib |  |
| `UniformContinuous.comp` | Mathlib | theorem | `Mathlib/Topology/UniformSpace/Defs.lean`, line 703 | `def:uniform-structure` | Mathlib |  |
| `UniformContinuous.continuous` | Mathlib | theorem | `Mathlib/Topology/UniformSpace/Basic.lean`, line 653 | `cor:uniform-homomorphisms`, `def:uniform-structure` | Mathlib |  |
| `UniformConvergenceCLM` | Mathlib | def | `Mathlib/Topology/Algebra/Module/Spaces/UniformConvergenceCLM.lean`, line 84 | `def:s-topology` | Mathlib |  |
| `UniformConvergenceCLM.locallyConvexSpace` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/StrongTopology.lean`, line 46 | `prop:s-topology` | Mathlib |  |
| `UniformConvergenceCLM.t2Space` | Mathlib | theorem | `Mathlib/Topology/Algebra/Module/Spaces/UniformConvergenceCLM.lean`, line 218 | `prop:s-topology` | Mathlib |  |
| `UniformConvergenceCLM.tendsto_iff_tendstoUniformlyOn` | Mathlib | theorem | `Mathlib/Topology/Algebra/Module/Spaces/UniformConvergenceCLM.lean`, line 355 | `prop:s-topology` | Mathlib |  |
| `UniformConvergenceCLM.topologicalSpace_mono` | Mathlib | theorem | `Mathlib/Topology/Algebra/Module/Spaces/UniformConvergenceCLM.lean`, line 408 | `prop:s-topology` | Mathlib |  |
| `UniformEquiv.inv` | Mathlib | def | `Mathlib/Topology/Algebra/IsUniformGroup/Basic.lean`, line 359 | `prop:uniformities-properties` | Mathlib |  |
| `UniformSpace` | Mathlib | class | `Mathlib/Topology/UniformSpace/Defs.lean`, line 195 | `def:uniform-structure` | Mathlib |  |
| `UniformSpace.Completion.addGroup` | Mathlib | instance | `Mathlib/Topology/Algebra/GroupCompletion.lean`, line 147 | `thm:raikov-completion`, `thm:weil-completion` | Mathlib |  |
| `UniformSpace.Completion.instAddCommGroup` | Mathlib | instance | `Mathlib/Topology/Algebra/GroupCompletion.lean`, line 188 | `thm:weil-completion` | Mathlib |  |
| `UniformSpace.Completion.isDenseInducing_toCompl` | Mathlib | theorem | `Mathlib/Topology/Algebra/GroupCompletion.lean`, line 179 | `thm:raikov-completion`, `thm:weil-completion` | Mathlib |  |
| `UniformSpace.Completion.isUniformAddGroup` | Mathlib | instance | `Mathlib/Topology/Algebra/GroupCompletion.lean`, line 156 | `thm:raikov-completion`, `thm:weil-completion` | Mathlib |  |
| `UniformSpace.Completion.isUniformEmbedding_coe` | Mathlib | theorem | `Mathlib/Topology/UniformSpace/Completion.lean`, line 356 | `thm:weil-completion` | Mathlib |  |
| `UniformSpace.toCompletelyRegularSpace` | Mathlib | instance | `Mathlib/Topology/UniformSpace/Uniformizable.lean`, line 81 | `thm:groups-completely-regular` | Mathlib |  |
| `Units.continuous_iff` | Mathlib | theorem | `Mathlib/Topology/Algebra/Constructions.lean`, line 158 | `prop:unit-topology-maps` | Mathlib |  |
| `Units.continuous_map` | Mathlib | lemma | `Mathlib/Topology/Algebra/Constructions.lean`, line 169 | `prop:unit-topology-maps` | Mathlib |  |
| `Units.continuous_val` | Mathlib | theorem | `Mathlib/Topology/Algebra/Constructions.lean`, line 154 | `prop:units-topological-group` | Mathlib |  |
| `Units.instDiscreteTopology` | Mathlib | instance | `Mathlib/Topology/Algebra/Constructions.lean`, line 118 | `prop:units-topological-group` | Mathlib |  |
| `Units.instT2Space` | Mathlib | instance | `Mathlib/Topology/Algebra/Constructions.lean`, line 115 | `prop:units-topological-group` | Mathlib |  |
| `Units.instTopologicalSpaceUnits` | Mathlib | instance | `Mathlib/Topology/Algebra/Constructions.lean`, line 104 | `def:unit-topology` | Mathlib |  |
| `Units.isClosedEmbedding_embedProduct` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Units.lean`, line 116 | `prop:units-closed-embedding` | Mathlib |  |
| `Units.isEmbedding_embedProduct` | Mathlib | theorem | `Mathlib/Topology/Algebra/Constructions.lean`, line 111 | `def:unit-topology` | Mathlib |  |
| `Units.isEmbedding_val` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Units.lean`, line 90 | `prop:unit-topology-induced` | Mathlib |  |
| `Units.isEmbedding_val_mk'` | Mathlib | lemma | `Mathlib/Topology/Algebra/Constructions.lean`, line 131 | `prop:unit-topology-induced` | Mathlib |  |
| `Units.isEmbedding_val₀` | Mathlib | theorem | `Mathlib/Topology/Algebra/GroupWithZero.lean`, line 139 | `prop:gelfand-ring-examples`, `prop:unit-topology-induced` | Mathlib |  |
| `Units.isOpenEmbedding_val` | Mathlib | theorem | `Mathlib/Analysis/Normed/Ring/Units.lean`, line 200 | `prop:gelfand-ring-examples` | Mathlib |  |
| `Units.ofNearby` | Mathlib | def | `Mathlib/Analysis/Normed/Ring/Units.lean`, line 62 | `prop:neumann-series` | Mathlib |  |
| `Units.oneSub` | Mathlib | def | `Mathlib/Analysis/SpecificLimits/Normed.lean`, line 472 | `prop:neumann-series`, `thm:spectrum-compact` | Mathlib |  |
| `Units.range_embedProduct` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Units.lean`, line 104 | `prop:units-closed-embedding` | Mathlib |  |
| `Units.topology_eq_inf` | Mathlib | lemma | `Mathlib/Topology/Algebra/Constructions.lean`, line 121 | `prop:unit-topology-maps` | Mathlib |  |
| `UpperHalfPlane.instContinuousSMulSL2R` | Mathlib | instance | `Mathlib/Analysis/Complex/UpperHalfPlane/ProperAction.lean`, line 45 | `prop:discrete-subgroups-half-plane` | Mathlib |  |
| `UpperHalfPlane.instProperlyDiscontinuousSL2RSubgroup` | Mathlib | instance | `Mathlib/Analysis/Complex/UpperHalfPlane/ProperAction.lean`, line 128 | `prop:discrete-subgroups-half-plane` | Mathlib |  |
| `WeakBilin` | Mathlib | def | `Mathlib/Topology/Algebra/Module/Spaces/WeakBilin.lean`, line 66 | `def:dual-pair` | Mathlib |  |
| `WeakBilin.locallyConvexSpace` | Mathlib | instance | `Mathlib/Analysis/LocallyConvex/WeakDual.lean`, line 232 | `prop:weak-topology` | Mathlib |  |
| `WeakDual` | Mathlib | def | `Mathlib/Topology/Algebra/Module/Spaces/WeakDual.lean`, line 56 | `def:dual-pair`, `def:weak-star-topology` | Mathlib |  |
| `WeakDual.CharacterSpace.exists_apply_eq_zero` | Mathlib | theorem | `Mathlib/Analysis/CStarAlgebra/GelfandDuality.lean`, line 100 | `thm:gelfand-transform` | Mathlib |  |
| `WeakDual.CharacterSpace.ext` | Mathlib | theorem | `Mathlib/Topology/Algebra/Module/Spaces/CharacterSpace.lean`, line 75 | `thm:gelfand-transform` | Mathlib |  |
| `WeakDual.CharacterSpace.ext_ker` | Mathlib | theorem | `Mathlib/Topology/Algebra/Module/Spaces/CharacterSpace.lean`, line 188 | `thm:characters` | Mathlib |  |
| `WeakDual.CharacterSpace.isClosed` | Mathlib | theorem | `Mathlib/Topology/Algebra/Module/Spaces/CharacterSpace.lean`, line 172 | `cor:maximal-ideal-space` | Mathlib |  |
| `WeakDual.CharacterSpace.mem_spectrum_iff_exists` | Mathlib | theorem | `Mathlib/Analysis/CStarAlgebra/GelfandDuality.lean`, line 108 | `thm:gelfand-transform` | Mathlib |  |
| `WeakDual.CharacterSpace.norm_toStrongDual_le_one` | Mathlib | theorem | `Mathlib/Analysis/Normed/Algebra/Basic.lean`, line 56 | `cor:maximal-ideal-space` | Mathlib |  |
| `WeakDual.characterSpace` | Mathlib | def | `Mathlib/Topology/Algebra/Module/Spaces/CharacterSpace.lean`, line 42 | `def:gelfand-transform` | Mathlib |  |
| `WeakDual.gelfandTransform` | Mathlib | def | `Mathlib/Topology/Algebra/Module/Spaces/CharacterSpace.lean`, line 220 | `def:gelfand-transform`, `thm:gelfand-transform` | Mathlib |  |
| `WeakDual.instT2Space` | Mathlib | instance | `Mathlib/Topology/Algebra/Module/Spaces/WeakDual.lean`, line 210 | `cor:maximal-ideal-space`, `prop:weak-topology` | Mathlib |  |
| `WeakDual.isClosed_closedBall` | Mathlib | theorem | `Mathlib/Analysis/Normed/Module/WeakDual.lean`, line 252 | `thm:mazur` | Mathlib |  |
| `WeakDual.isCompact_closedBall` | Mathlib | theorem | `Mathlib/Analysis/Normed/Module/WeakDual.lean`, line 271 | `thm:banach-alaoglu` | Mathlib |  |
| `WeakDual.isCompact_polar` | Mathlib | theorem | `Mathlib/Analysis/Normed/Module/WeakDual.lean`, line 315 | `thm:tvs-banach-alaoglu` | Mathlib |  |
| `WeakDual.ker_isMaximal` | Mathlib | instance | `Mathlib/Topology/Algebra/Module/Spaces/CharacterSpace.lean`, line 204 | `thm:characters` | Mathlib |  |
| `WeakSpace` | Mathlib | def | `Mathlib/Topology/Algebra/Module/Spaces/WeakDual.lean`, line 232 | `def:dual-pair`, `def:weak-topology` | Mathlib |  |
| `WellFounded.apply'` | Mathlib | theorem | `Mathlib/Order/RelClasses.lean`, line 216 | `prop:accessible-points` | Mathlib |  |
| `WellFounded.asymmetric` | Mathlib | theorem | `Mathlib/Order/RelClasses.lean`, line 237 | `lem:transitive-closure-well-founded`, `prop:comparable-well-founded` | Mathlib |  |
| `WellFounded.asymmetric₃` | Mathlib | theorem | `Mathlib/Order/RelClasses.lean`, line 241 | `lem:transitive-closure-well-founded`, `prop:comparable-well-founded` | Mathlib |  |
| `WellFounded.cutExpand` | Mathlib | instance | `Mathlib/Logic/Hydra.lean`, line 179 | `thm:hydra` | Mathlib |  |
| `WellFounded.fix'` | Mathlib | def | `Mathlib/Order/RelClasses.lean`, line 221 | `thm:well-founded-induction` | Mathlib |  |
| `WellFounded.fix'_eq` | Mathlib | theorem | `Mathlib/Order/RelClasses.lean`, line 226 | `thm:well-founded-induction` | Mathlib |  |
| `WellFounded.induction'` | Mathlib | theorem | `Mathlib/Order/RelClasses.lean`, line 211 | `thm:well-founded-induction` | Mathlib |  |
| `WellFounded.irrefl` | Mathlib | theorem | `Mathlib/Order/WellFounded.lean`, line 64 | `lem:transitive-closure-well-founded` | Mathlib |  |
| `WellFounded.isWellOrder_iff_exists_not_lt_and_eq_or_gt` | Mathlib | theorem | `Mathlib/Order/WellFounded.lean`, line 180 | `prop:comparable-well-founded` | Mathlib |  |
| `WellFounded.mem_range_rank_of_le` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Rank.lean`, line 80 | `thm:rank-function-properties` | Mathlib |  |
| `WellFounded.mono` | Mathlib | theorem | `Mathlib/Order/WellFounded.lean`, line 69 | `cor:ordinal-valued-well-founded`, `lem:transitive-closure-well-founded`, `prop:well-founded-constructions` | Mathlib |  |
| `WellFounded.onFun` | Mathlib | theorem | `Mathlib/Order/WellFounded.lean`, line 73 | `cor:ordinal-valued-well-founded`, `prop:well-founded-constructions` | Mathlib |  |
| `WellFounded.prod_gameAdd` | Mathlib | theorem | `Mathlib/Order/GameAdd.lean`, line 102 | `prop:well-founded-constructions` | Mathlib |  |
| `WellFounded.prod_lex` | Mathlib | lemma | `Mathlib/Order/RelClasses.lean`, line 178 | `prop:well-founded-constructions` | Mathlib |  |
| `WellFounded.psigma_lex` | Mathlib | theorem | `Mathlib/Order/RelClasses.lean`, line 187 | `prop:well-founded-constructions` | Mathlib |  |
| `WellFounded.rank` | Mathlib | def | `Mathlib/SetTheory/Ordinal/Rank.lean`, line 69 | `def:rank-function-relation` | Mathlib |  |
| `WellFounded.rank_eq` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Rank.lean`, line 72 | `def:rank-function-relation` | Mathlib |  |
| `WellFounded.rank_eq_typein` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Rank.lean`, line 95 | `thm:rank-function-properties` | Mathlib |  |
| `WellFounded.rank_lt_of_rel` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Rank.lean`, line 77 | `cor:ordinal-valued-well-founded`, `thm:rank-function-properties` | Mathlib |  |
| `WellFounded.wellFounded_iff_has_min` | Mathlib | theorem | `Mathlib/Order/WellFounded.lean`, line 158 | `def:well-founded-relation`, `prop:accessible-points` | Mathlib |  |
| `WellFoundedLT.fix` | Mathlib | def | `Mathlib/Order/RelClasses.lean`, line 308 | `thm:transfinite-induction` | Mathlib |  |
| `WellFoundedLT.fix_eq` | Mathlib | theorem | `Mathlib/Order/RelClasses.lean`, line 314 | `thm:transfinite-induction` | Mathlib |  |
| `WellFoundedLT.induction` | Mathlib | theorem | `Mathlib/Order/RelClasses.lean`, line 295 | `thm:transfinite-induction` | Mathlib |  |
| `WellOrderingRel` | Mathlib | def | `Mathlib/SetTheory/Cardinal/Order.lean`, line 521 | `thm:well-ordering` | Mathlib |  |
| `WellOrderingRel.isWellOrder` | Mathlib | instance | `Mathlib/SetTheory/Cardinal/Order.lean`, line 524 | `thm:well-ordering` | Mathlib |  |
| `WellQuasiOrderedLE.finite_of_isAntichain` | Mathlib | theorem | `Mathlib/Order/WellQuasiOrder.lean`, line 158 | `lem:minimal-elements-natural-tuples` | Mathlib |  |
| `WithSeminorms` | Mathlib | structure | `Mathlib/Analysis/LocallyConvex/WithSeminorms.lean`, line 288 | `def:seminorm-topology` | Mathlib |  |
| `WithSeminorms.T1_of_separating` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/WithSeminorms.lean`, line 429 | `prop:seminorm-hausdorff` | Mathlib |  |
| `WithSeminorms.banach_steinhaus` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/Barrelled.lean`, line 164 | `thm:barrelled-banach-steinhaus` | Mathlib |  |
| `WithSeminorms.continuousSMul` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/WithSeminorms.lean`, line 339 | `prop:seminorm-topology` | Mathlib |  |
| `WithSeminorms.continuous_finsetSup_seminorm` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/WithSeminorms.lean`, line 544 | `prop:seminorm-continuity`, `prop:seminorm-topology` | Mathlib |  |
| `WithSeminorms.continuous_iff_continuous_comp` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/WithSeminorms.lean`, line 800 | `prop:seminorm-continuity` | Mathlib |  |
| `WithSeminorms.continuous_of_isBounded` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/WithSeminorms.lean`, line 805 | `prop:seminorm-continuity` | Mathlib |  |
| `WithSeminorms.continuous_seminorm` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/WithSeminorms.lean`, line 538 | `prop:seminorm-topology` | Mathlib |  |
| `WithSeminorms.firstCountableTopology` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/WithSeminorms.lean`, line 1307 | `thm:locally-convex-metrizable` | Mathlib |  |
| `WithSeminorms.hasBasis` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/WithSeminorms.lean`, line 349 | `prop:seminorm-topology` | Mathlib |  |
| `WithSeminorms.isTopologicalAddGroup` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/WithSeminorms.lean`, line 324 | `prop:seminorm-topology` | Mathlib |  |
| `WithSeminorms.isVonNBounded_iff_seminorm_bounded` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/WithSeminorms.lean`, line 683 | `prop:bounded-seminorms` | Mathlib |  |
| `WithSeminorms.separating_iff_T1` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/WithSeminorms.lean`, line 450 | `prop:seminorm-hausdorff`, `thm:kolmogorov-normability` | Mathlib |  |
| `WithSeminorms.tendsto_nhds` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/WithSeminorms.lean`, line 472 | `prop:seminorm-topology` | Mathlib |  |
| `WithSeminorms.toLocallyConvexSpace` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/WithSeminorms.lean`, line 1105 | `prop:seminorm-topology`, `thm:locally-convex-seminorms` | Mathlib |  |
| `WithSeminorms.topologicalSpace_eq_iInf` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/WithSeminorms.lean`, line 532 | `prop:seminorm-topology` | Mathlib |  |
| `ZFClass` | Mathlib | abbrev | `Mathlib/SetTheory/ZFC/Class.lean`, line 29 | `def:class-of-sets` | Mathlib |  |
| `ZFClass.CMem` | Mathlib | def | `Mathlib/SetTheory/ZFC/Class.lean`, line 38 | `def:class-of-sets` | Mathlib |  |
| `ZFClass.cmem_univ` | Mathlib | lemma | `Mathlib/SetTheory/ZFC/Class.lean`, line 53 | `def:class-of-sets`, `thm:classes-over-v-kappa` | Mathlib |  |
| `ZFClass.coe_powerset` | Mathlib | lemma | `Mathlib/SetTheory/ZFC/Class.lean`, line 125 | `thm:classes-over-v-kappa` | Mathlib |  |
| `ZFClass.coe_sInter` | Mathlib | lemma | `Mathlib/SetTheory/ZFC/Class.lean`, line 140 | `thm:classes-over-v-kappa` | Mathlib |  |
| `ZFClass.coe_sUnion` | Mathlib | lemma | `Mathlib/SetTheory/ZFC/Class.lean`, line 131 | `thm:classes-over-v-kappa` | Mathlib |  |
| `ZFClass.eq_univ_of_powerset_subset` | Mathlib | lemma | `Mathlib/SetTheory/ZFC/Class.lean`, line 160 | `thm:classes-over-v-kappa`, `thm:membership-induction` | Mathlib |  |
| `ZFClass.powerset` | Mathlib | def | `Mathlib/SetTheory/ZFC/Class.lean`, line 84 | `def:class-of-sets` | Mathlib |  |
| `ZFClass.sInter` | Mathlib | def | `Mathlib/SetTheory/ZFC/Class.lean`, line 95 | `def:class-of-sets` | Mathlib |  |
| `ZFClass.sInter_empty` | Mathlib | lemma | `Mathlib/SetTheory/ZFC/Class.lean`, line 156 | `thm:classes-over-v-kappa` | Mathlib |  |
| `ZFClass.sUnion` | Mathlib | def | `Mathlib/SetTheory/ZFC/Class.lean`, line 88 | `def:class-of-sets` | Mathlib |  |
| `ZFClass.univ_notCMem_univ` | Mathlib | lemma | `Mathlib/SetTheory/ZFC/Class.lean`, line 72 | `thm:classes-over-v-kappa` | Mathlib |  |
| `ZFSet` | Mathlib | def | `Mathlib/SetTheory/ZFC/Basic.lean`, line 51 | `def:zfc-set-model` | Mathlib |  |
| `ZFSet.Hereditarily` | Mathlib | def | `Mathlib/SetTheory/ZFC/Basic.lean`, line 748 | `prop:hereditary-classes` | Mathlib |  |
| `ZFSet.IsFunc` | Mathlib | def | `Mathlib/SetTheory/ZFC/Basic.lean`, line 704 | `def:kuratowski-pair` | Mathlib |  |
| `ZFSet.IsOrdinal` | Mathlib | structure | `Mathlib/SetTheory/ZFC/Ordinal.lean`, line 112 | `def:ordinal`, `def:von-neumann-ordinal-set` | Mathlib |  |
| `ZFSet.IsOrdinal.mem` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Ordinal.lean`, line 140 | `prop:ordinals-as-sets` | Mathlib |  |
| `ZFSet.IsOrdinal.mem_trans` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Ordinal.lean`, line 123 | `prop:ordinals-as-sets` | Mathlib |  |
| `ZFSet.IsOrdinal.mem_trichotomous` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Ordinal.lean`, line 203 | `prop:ordinals-as-sets` | Mathlib |  |
| `ZFSet.IsOrdinal.subset_iff_eq_or_mem` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Ordinal.lean`, line 158 | `prop:ordinals-as-sets` | Mathlib |  |
| `ZFSet.IsOrdinal.toZFSet_rank_eq` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Ordinal.lean`, line 377 | `prop:ordinals-hierarchy` | Mathlib |  |
| `ZFSet.IsTransitive.inter` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Ordinal.lean`, line 56 | `prop:transitive-sets` | Mathlib |  |
| `ZFSet.IsTransitive.powerset` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Ordinal.lean`, line 86 | `prop:transitive-sets` | Mathlib |  |
| `ZFSet.IsTransitive.sUnion` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Ordinal.lean`, line 62 | `prop:transitive-sets` | Mathlib |  |
| `ZFSet.IsTransitive.sUnion'` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Ordinal.lean`, line 68 | `prop:transitive-sets` | Mathlib |  |
| `ZFSet.IsTransitive.union` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Ordinal.lean`, line 77 | `prop:transitive-sets` | Mathlib |  |
| `ZFSet.card_vonNeumann` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/VonNeumann.lean`, line 141 | `prop:hierarchy-cardinality`, `prop:inaccessible-hierarchy` | Mathlib |  |
| `ZFSet.choice` | Mathlib | def | `Mathlib/SetTheory/ZFC/Class.lean`, line 540 | `thm:zfc-axioms-model` | Mathlib |  |
| `ZFSet.choice_cmem` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Class.lean`, line 552 | `thm:zfc-axioms-model` | Mathlib |  |
| `ZFSet.choice_isFunc` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Class.lean`, line 548 | `thm:zfc-axioms-model` | Mathlib |  |
| `ZFSet.coeEquiv` | Mathlib | def | `Mathlib/SetTheory/ZFC/Class.lean`, line 569 | `thm:classes-over-v-kappa`, `thm:zfc-axioms-model` | Mathlib |  |
| `ZFSet.eq` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Basic.lean`, line 164 | `def:zfc-set-model` | Mathlib |  |
| `ZFSet.exists_mem_vonNeumann` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/VonNeumann.lean`, line 84 | `thm:von-neumann-hierarchy` | Mathlib |  |
| `ZFSet.ext` | Mathlib | lemma | `Mathlib/SetTheory/ZFC/Basic.lean`, line 189 | `thm:zfc-axioms-model` | Mathlib |  |
| `ZFSet.hereditarily_iff` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Basic.lean`, line 756 | `prop:hereditary-classes` | Mathlib |  |
| `ZFSet.iUnion_vonNeumann` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/VonNeumann.lean`, line 131 | `thm:von-neumann-hierarchy` | Mathlib |  |
| `ZFSet.inductionOn` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Basic.lean`, line 559 | `prop:hereditary-classes`, `thm:membership-induction` | Mathlib |  |
| `ZFSet.isOrdinal_iff_forall_mem_isOrdinal` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Ordinal.lean`, line 152 | `prop:von-neumann-ordinals` | Mathlib |  |
| `ZFSet.isOrdinal_iff_forall_mem_isTransitive` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Ordinal.lean`, line 146 | `prop:von-neumann-ordinals` | Mathlib |  |
| `ZFSet.isOrdinal_iff_isWellOrder` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Ordinal.lean`, line 230 | `def:ordinal`, `prop:von-neumann-ordinals` | Mathlib |  |
| `ZFSet.isOrdinal_iff_mem_range_toZFSet` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Ordinal.lean`, line 380 | `prop:ordinals-order-types` | Mathlib |  |
| `ZFSet.isOrdinal_iff_trichotomous` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Ordinal.lean`, line 213 | `prop:von-neumann-ordinals` | Mathlib |  |
| `ZFSet.isOrdinal_notCMem_univ` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Ordinal.lean`, line 399 | `thm:classes-over-v-kappa` | Mathlib |  |
| `ZFSet.isOrdinal_toZFSet` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Ordinal.lean`, line 368 | `prop:ordinals-hierarchy` | Mathlib |  |
| `ZFSet.isTransitive_empty` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Ordinal.lean`, line 47 | `prop:transitive-sets` | Mathlib |  |
| `ZFSet.isTransitive_iff_sUnion_subset` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Ordinal.lean`, line 91 | `prop:transitive-sets` | Mathlib |  |
| `ZFSet.isTransitive_iff_subset_powerset` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Ordinal.lean`, line 100 | `prop:transitive-sets` | Mathlib |  |
| `ZFSet.isTransitive_vonNeumann` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/VonNeumann.lean`, line 50 | `thm:von-neumann-hierarchy` | Mathlib |  |
| `ZFSet.le_succ_rank_sUnion` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Rank.lean`, line 193 | `prop:rank-rules` | Mathlib |  |
| `ZFSet.map` | Mathlib | def | `Mathlib/SetTheory/ZFC/Basic.lean`, line 719 | `prop:kuratowski-pairs` | Mathlib |  |
| `ZFSet.map_isFunc` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Basic.lean`, line 735 | `prop:kuratowski-pairs` | Mathlib |  |
| `ZFSet.mem_asymm` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Basic.lean`, line 565 | `thm:membership-induction` | Mathlib |  |
| `ZFSet.mem_funs` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Basic.lean`, line 712 | `prop:kuratowski-pairs` | Mathlib |  |
| `ZFSet.mem_image` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Basic.lean`, line 603 | `thm:zfc-axioms-model` | Mathlib |  |
| `ZFSet.mem_irrefl` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Basic.lean`, line 568 | `prop:ordinals-as-sets`, `thm:classes-over-v-kappa`, `thm:membership-induction` | Mathlib |  |
| `ZFSet.mem_pair` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Basic.lean`, line 318 | `thm:zfc-axioms-model` | Mathlib |  |
| `ZFSet.mem_powerset` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Basic.lean`, line 404 | `thm:zfc-axioms-model` | Mathlib |  |
| `ZFSet.mem_prod` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Basic.lean`, line 696 | `prop:kuratowski-pairs` | Mathlib |  |
| `ZFSet.mem_sUnion` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Basic.lean`, line 444 | `thm:zfc-axioms-model` | Mathlib |  |
| `ZFSet.mem_sep` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Basic.lean`, line 372 | `thm:zfc-axioms-model` | Mathlib |  |
| `ZFSet.mem_vonNeumann` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/VonNeumann.lean`, line 76 | `prop:ordinals-hierarchy`, `thm:von-neumann-hierarchy` | Mathlib |  |
| `ZFSet.mem_wf` | Mathlib | instance | `Mathlib/SetTheory/ZFC/Basic.lean`, line 553 | `lem:least-transitive-set`, `thm:membership-induction` | Mathlib |  |
| `ZFSet.mk` | Mathlib | def | `Mathlib/SetTheory/ZFC/Basic.lean`, line 57 | `def:zfc-set-model` | Mathlib |  |
| `ZFSet.mk_mem_iff` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Basic.lean`, line 186 | `def:zfc-set-model` | Mathlib |  |
| `ZFSet.notMem_empty` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Basic.lean`, line 237 | `thm:zfc-axioms-model` | Mathlib |  |
| `ZFSet.omega_succ` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Basic.lean`, line 348 | `thm:zfc-axioms-model` | Mathlib |  |
| `ZFSet.omega_zero` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Basic.lean`, line 344 | `thm:zfc-axioms-model` | Mathlib |  |
| `ZFSet.pair` | Mathlib | def | `Mathlib/SetTheory/ZFC/Basic.lean`, line 659 | `def:kuratowski-pair` | Mathlib |  |
| `ZFSet.pair_inj` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Basic.lean`, line 688 | `prop:kuratowski-pairs` | Mathlib |  |
| `ZFSet.prod` | Mathlib | def | `Mathlib/SetTheory/ZFC/Basic.lean`, line 692 | `def:kuratowski-pair` | Mathlib |  |
| `ZFSet.rank` | Mathlib | def | `Mathlib/SetTheory/ZFC/Rank.lean`, line 138 | `def:von-neumann-hierarchy` | Mathlib |  |
| `ZFSet.rank_empty` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Rank.lean`, line 160 | `prop:rank-rules` | Mathlib |  |
| `ZFSet.rank_eq_wfRank` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Rank.lean`, line 219 | `def:von-neumann-hierarchy` | Mathlib |  |
| `ZFSet.rank_iUnion` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Rank.lean`, line 210 | `prop:rank-rules` | Mathlib |  |
| `ZFSet.rank_le_iff` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Rank.lean`, line 148 | `def:von-neumann-hierarchy`, `prop:rank-rules` | Mathlib |  |
| `ZFSet.rank_lt_of_mem` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Rank.lean`, line 145 | `prop:rank-rules` | Mathlib |  |
| `ZFSet.rank_mono` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Rank.lean`, line 156 | `prop:rank-rules` | Mathlib |  |
| `ZFSet.rank_pair` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Rank.lean`, line 170 | `prop:rank-rules` | Mathlib |  |
| `ZFSet.rank_powerset` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Rank.lean`, line 182 | `prop:rank-rules` | Mathlib |  |
| `ZFSet.rank_range` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Rank.lean`, line 203 | `prop:rank-rules` | Mathlib |  |
| `ZFSet.rank_sUnion_le` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Rank.lean`, line 188 | `prop:rank-rules` | Mathlib |  |
| `ZFSet.rank_singleton` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Rank.lean`, line 167 | `prop:rank-rules` | Mathlib |  |
| `ZFSet.rank_union` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Rank.lean`, line 174 | `prop:rank-rules` | Mathlib |  |
| `ZFSet.rank_vonNeumann` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/VonNeumann.lean`, line 88 | `thm:von-neumann-hierarchy` | Mathlib |  |
| `ZFSet.regularity` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/Basic.lean`, line 577 | `lem:least-transitive-set`, `thm:zfc-axioms-model` | Mathlib |  |
| `ZFSet.subset_vonNeumann` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/VonNeumann.lean`, line 61 | `thm:von-neumann-hierarchy` | Mathlib |  |
| `ZFSet.vonNeumann` | Mathlib | def | `Mathlib/SetTheory/ZFC/VonNeumann.lean`, line 38 | `def:von-neumann-hierarchy` | Mathlib |  |
| `ZFSet.vonNeumann_add_one` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/VonNeumann.lean`, line 120 | `thm:von-neumann-hierarchy` | Mathlib |  |
| `ZFSet.vonNeumann_mem_vonNeumann_iff` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/VonNeumann.lean`, line 94 | `thm:von-neumann-hierarchy` | Mathlib |  |
| `ZFSet.vonNeumann_of_isSuccPrelimit` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/VonNeumann.lean`, line 127 | `thm:von-neumann-hierarchy` | Mathlib |  |
| `ZFSet.vonNeumann_subset_vonNeumann_iff` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/VonNeumann.lean`, line 98 | `thm:von-neumann-hierarchy` | Mathlib |  |
| `ZFSet.vonNeumann_zero` | Mathlib | theorem | `Mathlib/SetTheory/ZFC/VonNeumann.lean`, line 116 | `thm:von-neumann-hierarchy` | Mathlib |  |
| `absConvexHull` | Mathlib | def | `Mathlib/Analysis/LocallyConvex/AbsConvex.lean`, line 80 | `def:balanced-hull` | Mathlib |  |
| `absConvexHull_eq_convexHull_balancedHull` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/AbsConvex.lean`, line 215 | `prop:balanced-hulls` | Mathlib |  |
| `absorbent_nhds_zero` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/Basic.lean`, line 255 | `prop:balanced-sets` | Mathlib |  |
| `absorbs_iff_norm` | Mathlib | lemma | `Mathlib/Analysis/LocallyConvex/Basic.lean`, line 71 | `lem:bounded-scalars` | Mathlib |  |
| `accPt_iff_nhds` | Mathlib | theorem | `Mathlib/Topology/ClusterPt.lean`, line 209 | `def:accumulation-point` | Mathlib |  |
| `acc_def` | Mathlib | theorem | `Mathlib/Order/WellFounded.lean`, line 25 | `def:accessible-point`, `prop:accessible-points` | Mathlib |  |
| `acc_iff_isEmpty_descending_chain` | Mathlib | theorem | `Mathlib/Order/WellFounded.lean`, line 42 | `prop:accessible-points` | Mathlib |  |
| `ack` | Mathlib | def | `Mathlib/Computability/Ackermann.lean`, line 66 | `def:ackermann-function` | Mathlib |  |
| `ack_ack_lt_ack_max_add_two` | Mathlib | theorem | `Mathlib/Computability/Ackermann.lean`, line 246 | `prop:ackermann-function-basic` | Mathlib |  |
| `ack_add_one_sq_lt_ack_add_three` | Mathlib | theorem | `Mathlib/Computability/Ackermann.lean`, line 236 | `prop:ackermann-function-basic` | Mathlib |  |
| `ack_one` | Mathlib | theorem | `Mathlib/Computability/Ackermann.lean`, line 81 | `prop:ackermann-function-basic` | Mathlib |  |
| `ack_pair_lt` | Mathlib | theorem | `Mathlib/Computability/Ackermann.lean`, line 263 | `prop:ackermann-function-basic`, `thm:ackermann-domination` | Mathlib |  |
| `ack_strictMono_left` | Mathlib | theorem | `Mathlib/Computability/Ackermann.lean`, line 195 | `prop:ackermann-function-basic` | Mathlib |  |
| `ack_strictMono_right` | Mathlib | theorem | `Mathlib/Computability/Ackermann.lean`, line 125 | `prop:ackermann-function-basic` | Mathlib |  |
| `ack_succ_right_le_ack_succ_left` | Mathlib | theorem | `Mathlib/Computability/Ackermann.lean`, line 223 | `prop:ackermann-function-basic` | Mathlib |  |
| `ack_three` | Mathlib | theorem | `Mathlib/Computability/Ackermann.lean`, line 93 | `prop:ackermann-function-basic` | Mathlib |  |
| `ack_two` | Mathlib | theorem | `Mathlib/Computability/Ackermann.lean`, line 87 | `prop:ackermann-function-basic` | Mathlib |  |
| `add_lt_ack` | Mathlib | theorem | `Mathlib/Computability/Ackermann.lean`, line 156 | `prop:ackermann-function-basic` | Mathlib |  |
| `ax_grothendieck_of_definable` | Mathlib | theorem | `Mathlib/FieldTheory/AxGrothendieck.lean`, line 199 | `thm:ax-grothendieck` | Mathlib |  |
| `ax_grothendieck_of_locally_finite` | Mathlib | theorem | `Mathlib/FieldTheory/AxGrothendieck.lean`, line 45 | `lem:polynomial-maps-locally-finite` | Mathlib |  |
| `ax_grothendieck_univ` | Mathlib | theorem | `Mathlib/FieldTheory/AxGrothendieck.lean`, line 239 | `thm:ax-grothendieck` | Mathlib |  |
| `ax_grothendieck_zeroLocus` | Mathlib | theorem | `Mathlib/FieldTheory/AxGrothendieck.lean`, line 223 | `thm:ax-grothendieck` | Mathlib |  |
| `baireSpace_iff_interior_iUnion_eq_empty` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 49 | `prop:baire-space-equivalences` | Mathlib |  |
| `baire_of_finite` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 71 | `lem:finite-dense-open` | Mathlib |  |
| `balancedCore` | Mathlib | def | `Mathlib/Analysis/LocallyConvex/BalancedCoreHull.lean`, line 69 | `def:balanced-hull` | Mathlib |  |
| `balancedCore_eq_iInter` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/BalancedCoreHull.lean`, line 249 | `prop:balanced-hulls` | Mathlib |  |
| `balancedCore_mem_nhds_zero` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/BalancedCoreHull.lean`, line 298 | `prop:balanced-neighbourhoods` | Mathlib |  |
| `balancedCore_nonempty_iff` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/BalancedCoreHull.lean`, line 145 | `prop:balanced-hulls` | Mathlib |  |
| `balancedHull` | Mathlib | def | `Mathlib/Analysis/LocallyConvex/BalancedCoreHull.lean`, line 78 | `def:balanced-hull` | Mathlib |  |
| `balancedHull_eq_iUnion` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/BalancedCoreHull.lean`, line 156 | `prop:balanced-hulls` | Mathlib |  |
| `balanced_iInter` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/Basic.lean`, line 113 | `prop:balanced-sets` | Mathlib |  |
| `balanced_iUnion` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/Basic.lean`, line 100 | `prop:balanced-sets` | Mathlib |  |
| `banach_steinhaus` | Mathlib | theorem | `Mathlib/Analysis/Normed/Operator/BanachSteinhaus.lean`, line 40 | `thm:uniform-boundedness` | Mathlib |  |
| `borel` | Mathlib | def | `Mathlib/MeasureTheory/Constructions/BorelSpace/Basic.lean`, line 51 | `def:borel-sets` | Mathlib |  |
| `cantorSet` | Mathlib | def | `Mathlib/Topology/Instances/CantorSet.lean`, line 57 | `def:cantor-set` | Mathlib |  |
| `cantorSetEquivNatToBool` | Mathlib | def | `Mathlib/Topology/Instances/CantorSet.lean`, line 323 | `thm:cantor-set-homeomorphic` | Mathlib |  |
| `cantorSetHomeomorphNatToBool` | Mathlib | def | `Mathlib/Topology/Instances/CantorSet.lean`, line 345 | `thm:cantor-set-homeomorphic` | Mathlib |  |
| `cantorSet_eq_union_halves` | Mathlib | theorem | `Mathlib/Topology/Instances/CantorSet.lean`, line 105 | `prop:cantor-set-basic` | Mathlib |  |
| `cantorSet_eq_zero_two_ofDigits` | Mathlib | theorem | `Mathlib/Topology/Instances/CantorSet.lean`, line 305 | `thm:cantor-set-ternary` | Mathlib |  |
| `cantorSet_subset_unitInterval` | Mathlib | lemma | `Mathlib/Topology/Instances/CantorSet.lean`, line 101 | `prop:cantor-set-basic` | Mathlib |  |
| `cantorSpaceHomeomorphNatToCantorSpace` | Mathlib | def | `Mathlib/Topology/Instances/CantorSet.lean`, line 350 | `prop:cantor-space-power` | Mathlib |  |
| `cantorToTernary_ne_one` | Mathlib | theorem | `Mathlib/Topology/Instances/CantorSet.lean`, line 252 | `thm:cantor-set-ternary` | Mathlib |  |
| `closedAbsConvexHull` | Mathlib | def | `Mathlib/Analysis/LocallyConvex/AbsConvex.lean`, line 156 | `def:balanced-hull` | Mathlib |  |
| `closedAbsConvexHull_eq_closure_absConvexHull` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/AbsConvex.lean`, line 197 | `prop:balanced-hulls` | Mathlib |  |
| `closedConvexHull_eq_closure_convexHull` | Mathlib | theorem | `Mathlib/Analysis/Convex/Topology.lean`, line 351 | `cor:closed-convex-hull-compact` | Mathlib |  |
| `closure` | Mathlib | def | `Mathlib/Topology/Defs/Basic.lean`, line 127 | `def:interior-closure` | Mathlib |  |
| `closure.mono` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 234 | `prop:finer-topology` | Mathlib |  |
| `closure_closure` | Mathlib | theorem | `Mathlib/Topology/Closure.lean`, line 294 | `prop:closure` | Mathlib |  |
| `closure_compl` | Mathlib | theorem | `Mathlib/Topology/Closure.lean`, line 349 | `prop:closure` | Mathlib |  |
| `closure_convexHull_extremePoints` | Mathlib | theorem | `Mathlib/Analysis/Convex/KreinMilman.lean`, line 95 | `thm:krein-milman` | Mathlib |  |
| `closure_discrete` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 325 | `prop:discrete-indiscrete` | Mathlib |  |
| `closure_empty` | Mathlib | theorem | `Mathlib/Topology/Closure.lean`, line 278 | `prop:closure` | Mathlib |  |
| `closure_eq_iff_isClosed` | Mathlib | theorem | `Mathlib/Topology/Closure.lean`, line 272 | `prop:closure` | Mathlib |  |
| `closure_eq_interior_union_frontier` | Mathlib | theorem | `Mathlib/Topology/Closure.lean`, line 617 | `prop:frontier` | Mathlib |  |
| `closure_indiscrete` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 298 | `prop:discrete-indiscrete` | Mathlib |  |
| `closure_minimal` | Mathlib | theorem | `Mathlib/Topology/Closure.lean`, line 202 | `prop:closure` | Mathlib |  |
| `closure_mono` | Mathlib | theorem | `Mathlib/Topology/Closure.lean`, line 251 | `prop:closure` | Mathlib |  |
| `closure_pi_set` | Mathlib | theorem | `Mathlib/Topology/NhdsWithin.lean`, line 429 | `prop:product-closure` | Mathlib |  |
| `closure_prod_eq` | Mathlib | theorem | `Mathlib/Topology/Constructions/SumProd.lean`, line 531 | `prop:product-closure` | Mathlib |  |
| `closure_residualEq` | Mathlib | theorem | `Mathlib/Topology/Baire/BaireMeasurable.lean`, line 77 | `lem:locally-closed-boundary` | Mathlib |  |
| `closure_subtype` | Mathlib | theorem | `Mathlib/Topology/Constructions.lean`, line 537 | `prop:subspace-closure` | Mathlib |  |
| `closure_union` | Mathlib | theorem | `Mathlib/Topology/Closure.lean`, line 302 | `prop:closure` | Mathlib |  |
| `closure_univ` | Mathlib | theorem | `Mathlib/Topology/Closure.lean`, line 291 | `prop:closure` | Mathlib |  |
| `clusterPt_iff_forall_mem_closure` | Mathlib | theorem | `Mathlib/Topology/ClusterPt.lean`, line 87 | `def:cluster-point` | Mathlib |  |
| `clusterPt_iff_nonempty` | Mathlib | theorem | `Mathlib/Topology/ClusterPt.lean`, line 73 | `prop:cluster-points` | Mathlib |  |
| `clusterPt_iff_ultrafilter` | Mathlib | theorem | `Mathlib/Topology/Ultrafilter.lean`, line 30 | `prop:cluster-points` | Mathlib |  |
| `coborder_mem_residual` | Mathlib | theorem | `Mathlib/Topology/Baire/BaireMeasurable.lean`, line 74 | `lem:locally-closed-boundary` | Mathlib |  |
| `coinduced_compose` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 515 | `prop:final-topologies` | Mathlib |  |
| `coinduced_le_iff_le_induced` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 441 | `prop:final-topologies` | Mathlib |  |
| `compactOperator` | Mathlib | def | `Mathlib/Analysis/Normed/Operator/Compact/Basic.lean`, line 256 | `prop:compact-operators` | Mathlib |  |
| `compact_covered_by_mul_left_translates` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Basic.lean`, line 362 | `prop:translates-of-compact-sets` | Mathlib |  |
| `compact_open_separated_mul_right` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Basic.lean`, line 318 | `prop:compact-sets-in-groups` | Mathlib |  |
| `computable₂_ack` | Mathlib | theorem | `Mathlib/Computability/Ackermann.lean`, line 387 | `prop:ackermann-computable` | Mathlib |  |
| `continuousAt_const` | Mathlib | theorem | `Mathlib/Topology/Continuous.lean`, line 159 | `prop:continuous-composition` | Mathlib |  |
| `continuousAt_def` | Mathlib | theorem | `Mathlib/Topology/Continuous.lean`, line 63 | `def:continuous-map` | Mathlib |  |
| `continuousAt_id` | Mathlib | theorem | `Mathlib/Topology/Continuous.lean`, line 174 | `prop:continuous-composition` | Mathlib |  |
| `continuousAt_iff_ultrafilter` | Mathlib | theorem | `Mathlib/Topology/Ultrafilter.lean`, line 55 | `prop:continuity-at-point` | Mathlib |  |
| `continuousAt_pi` | Mathlib | theorem | `Mathlib/Topology/Constructions.lean`, line 838 | `prop:product-continuity` | Mathlib |  |
| `continuousLinearMapOfTendsto` | Mathlib | def | `Mathlib/Analysis/LocallyConvex/Barrelled.lean`, line 208 | `cor:barrelled-pointwise-limit` | Mathlib |  |
| `continuousOn_iff'` | Mathlib | theorem | `Mathlib/Topology/ContinuousOn.lean`, line 129 | `prop:relative-continuity` | Mathlib |  |
| `continuousOn_iff_continuous_domRestrict` | Mathlib | theorem | `Mathlib/Topology/ContinuousOn.lean`, line 110 | `prop:subspace-maps` | Mathlib |  |
| `continuousOn_iff_isClosed` | Mathlib | theorem | `Mathlib/Topology/ContinuousOn.lean`, line 155 | `prop:relative-continuity` | Mathlib |  |
| `continuousOn_union_iff_of_isClosed` | Mathlib | theorem | `Mathlib/Topology/ContinuousOn.lean`, line 895 | `prop:pasting` | Mathlib |  |
| `continuousOn_univ` | Mathlib | theorem | `Mathlib/Topology/ContinuousOn.lean`, line 47 | `prop:relative-continuity` | Mathlib |  |
| `continuousWithinAt_iff_continuousAt` | Mathlib | theorem | `Mathlib/Topology/ContinuousOn.lean`, line 341 | `prop:relative-continuity` | Mathlib |  |
| `continuous_apply` | Mathlib | theorem | `Mathlib/Topology/Constructions.lean`, line 799 | `prop:product-continuity` | Mathlib |  |
| `continuous_bot` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 862 | `prop:continuity-comparison` | Mathlib |  |
| `continuous_coinduced_dom` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 789 | `prop:final-topologies` | Mathlib |  |
| `continuous_coinduced_rng` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 785 | `prop:final-topologies` | Mathlib |  |
| `continuous_const` | Mathlib | theorem | `Mathlib/Topology/Continuous.lean`, line 163 | `prop:continuous-composition` | Mathlib |  |
| `continuous_def` | Mathlib | theorem | `Mathlib/Topology/Continuous.lean`, line 35 | `thm:continuity-criteria` | Mathlib |  |
| `continuous_discrete_rng` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 339 | `prop:continuity-comparison` | Mathlib |  |
| `continuous_fst` | Mathlib | theorem | `Mathlib/Topology/Constructions/SumProd.lean`, line 69 | `prop:product-continuity` | Mathlib |  |
| `continuous_gauge` | Mathlib | theorem | `Mathlib/Analysis/Convex/Gauge.lean`, line 482 | `prop:minkowski-functional-continuity` | Mathlib |  |
| `continuous_iInf_rng` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 857 | `prop:initial-topologies` | Mathlib |  |
| `continuous_iSup_dom` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 824 | `prop:final-topologies` | Mathlib |  |
| `continuous_id` | Mathlib | theorem | `Mathlib/Topology/Continuous.lean`, line 108 | `prop:continuous-composition` | Mathlib |  |
| `continuous_id_iff_le` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 869 | `prop:continuity-comparison` | Mathlib |  |
| `continuous_iff_coinduced_le` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 764 | `prop:final-topologies` | Mathlib |  |
| `continuous_iff_continuousAt` | Mathlib | theorem | `Mathlib/Topology/Continuous.lean`, line 154 | `thm:continuity-criteria` | Mathlib |  |
| `continuous_iff_image_closure_subset_closure_image` | Mathlib | theorem | `Mathlib/Topology/Continuous.lean`, line 231 | `thm:continuity-criteria` | Mathlib |  |
| `continuous_iff_isClosed` | Mathlib | theorem | `Mathlib/Topology/Continuous.lean`, line 184 | `thm:continuity-criteria` | Mathlib |  |
| `continuous_iff_le_induced` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 768 | `prop:initial-topologies` | Mathlib |  |
| `continuous_iff_ultrafilter` | Mathlib | theorem | `Mathlib/Topology/Ultrafilter.lean`, line 59 | `thm:continuity-criteria` | Mathlib |  |
| `continuous_induced_dom` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 778 | `prop:initial-topologies` | Mathlib |  |
| `continuous_induced_rng` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 781 | `prop:initial-topologies` | Mathlib |  |
| `continuous_le_dom` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 793 | `prop:continuity-comparison` | Mathlib |  |
| `continuous_le_rng` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 798 | `prop:continuity-comparison` | Mathlib |  |
| `continuous_of_continuousAt_one` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Neighborhood.lean`, line 118 | `prop:continuous-homomorphisms` | Mathlib |  |
| `continuous_of_cover_nhds` | Mathlib | theorem | `Mathlib/Topology/ContinuousOn.lean`, line 163 | `prop:pasting` | Mathlib |  |
| `continuous_of_discreteTopology` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 334 | `prop:continuity-comparison` | Mathlib |  |
| `continuous_of_indiscreteTopology` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 303 | `prop:continuity-comparison` | Mathlib |  |
| `continuous_pi_iff` | Mathlib | theorem | `Mathlib/Topology/Constructions.lean`, line 790 | `prop:product-continuity` | Mathlib |  |
| `continuous_prodMk` | Mathlib | theorem | `Mathlib/Topology/Constructions/SumProd.lean`, line 64 | `prop:product-continuity` | Mathlib |  |
| `continuous_sigma_iff` | Mathlib | theorem | `Mathlib/Topology/Constructions.lean`, line 1318 | `prop:sum-topology` | Mathlib |  |
| `continuous_snd` | Mathlib | theorem | `Mathlib/Topology/Constructions/SumProd.lean`, line 105 | `prop:product-continuity` | Mathlib |  |
| `continuous_subtypeVal` | Mathlib | theorem | `Mathlib/Topology/Constructions.lean`, line 385 | `prop:subspace-maps` | Mathlib |  |
| `continuous_sum_dom` | Mathlib | theorem | `Mathlib/Topology/Constructions/SumProd.lean`, line 743 | `prop:sum-topology` | Mathlib |  |
| `continuous_top` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 866 | `prop:continuity-comparison` | Mathlib |  |
| `convexHull_union_neg_eq_absConvexHull` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/AbsConvex.lean`, line 323 | `prop:balanced-hulls` | Mathlib |  |
| `countableInterFilter_residual` | Mathlib | instance | `Mathlib/Topology/GDelta/Basic.lean`, line 176 | `prop:comeagre` | Mathlib |  |
| `countablyGenerated_of_standardBorel` | Mathlib | instance | `Mathlib/MeasureTheory/Constructions/Polish/Basic.lean`, line 131 | `prop:countably-generated` | Mathlib |  |
| `dense_biInter_of_Gδ` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 220 | `prop:baire-countable` | Mathlib |  |
| `dense_biInter_of_isOpen` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 155 | `prop:baire-countable` | Mathlib |  |
| `dense_biUnion_interior_of_closed` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 267 | `thm:baire-closed-cover` | Mathlib |  |
| `dense_coborder` | Mathlib | theorem | `Mathlib/Topology/LocallyClosed.lean`, line 91 | `lem:locally-closed-boundary` | Mathlib |  |
| `dense_discrete` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 327 | `prop:discrete-indiscrete` | Mathlib |  |
| `dense_iInter_of_Gδ` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 214 | `prop:baire-countable` | Mathlib |  |
| `dense_iInter_of_isOpen` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 167 | `prop:baire-countable`, `thm:baire-category` | Mathlib |  |
| `dense_iInter_of_isOpen_nat` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 77 | `prop:baire-countable` | Mathlib |  |
| `dense_iUnion_interior_of_closed` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 279 | `thm:baire-closed-cover` | Mathlib |  |
| `dense_iff_closure_eq` | Mathlib | theorem | `Mathlib/Topology/Closure.lean`, line 403 | `prop:dense` | Mathlib |  |
| `dense_iff_inter_open` | Mathlib | theorem | `Mathlib/Topology/Closure.lean`, line 433 | `prop:dense` | Mathlib |  |
| `dense_indiscrete` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 295 | `prop:discrete-indiscrete` | Mathlib |  |
| `dense_of_mem_residual` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 192 | `prop:baire-space-equivalences` | Mathlib |  |
| `dense_of_nonempty_smul_invariant` | Mathlib | theorem | `Mathlib/Dynamics/Minimal.lean`, line 88 | `prop:minimal-action` | Mathlib |  |
| `dense_pi` | Mathlib | theorem | `Mathlib/Topology/NhdsWithin.lean`, line 433 | `prop:product-closure` | Mathlib |  |
| `dense_sInter_of_Gδ` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 207 | `prop:baire-countable` | Mathlib |  |
| `dense_sInter_of_isOpen` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 140 | `prop:baire-countable` | Mathlib |  |
| `dense_sUnion_interior_of_closed` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 273 | `thm:baire-closed-cover` | Mathlib |  |
| `dense_univ` | Mathlib | theorem | `Mathlib/Topology/Closure.lean`, line 430 | `prop:dense` | Mathlib |  |
| `discreteTopology_bot` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 313 | `prop:lattice-of-topologies` | Mathlib |  |
| `discreteTopology_iff_isOpen_singleton` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 370 | `prop:discrete-indiscrete` | Mathlib |  |
| `discreteTopology_iff_isOpen_singleton_one` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Basic.lean`, line 123 | `prop:translations` | Mathlib |  |
| `discreteTopology_iff_nhds` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 386 | `prop:discrete-indiscrete` | Mathlib |  |
| `disjoin_le` | Mathlib | theorem | `Mathlib/Computability/Reduce.lean`, line 265 | `prop:many-one-join` | Mathlib |  |
| `disjoin_manyOneReducible` | Mathlib | theorem | `Mathlib/Computability/Reduce.lean`, line 258 | `prop:many-one-join` | Mathlib |  |
| `disjoint_interior_frontier` | Mathlib | lemma | `Mathlib/Topology/Closure.lean`, line 514 | `prop:frontier` | Mathlib |  |
| `eq_borel_upgradeStandardBorel` | Mathlib | theorem | `Mathlib/MeasureTheory/Constructions/Polish/Basic.lean`, line 108 | `def:standard-borel` | Mathlib |  |
| `eq_empty_or_univ_of_smul_invariant_closed` | Mathlib | theorem | `Mathlib/Dynamics/Minimal.lean`, line 94 | `prop:minimal-action` | Mathlib |  |
| `eq_zero_or_locallyCompactSpace_of_support_subset_isCompact_of_group` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Pointwise.lean`, line 493 | `prop:one-compact-neighbourhood` | Mathlib |  |
| `equivalence_of_manyOneEquiv` | Mathlib | theorem | `Mathlib/Computability/Reduce.lean`, line 152 | `prop:many-one-preorder` | Mathlib |  |
| `equivalence_of_oneOneEquiv` | Mathlib | theorem | `Mathlib/Computability/Reduce.lean`, line 169 | `prop:many-one-preorder` | Mathlib |  |
| `eventually_mem_nhds_iff` | Mathlib | theorem | `Mathlib/Topology/Neighborhoods.lean`, line 143 | `prop:neighbourhood-axioms` | Mathlib |  |
| `eventually_residual` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 187 | `prop:baire-comeagre` | Mathlib |  |
| `exists_closed_nhds_one_inv_eq_mul_subset` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Pointwise.lean`, line 439 | `thm:identity-neighbourhoods` | Mathlib |  |
| `exists_countable_union_perfect_of_isClosed` | Mathlib | theorem | `Mathlib/Topology/Perfect.lean`, line 224 | `thm:cantor-bendixson`, `thm:cantor-bendixson-second-countable` | Mathlib |  |
| `exists_disjoint_smul_of_isCompact` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Basic.lean`, line 396 | `prop:translates-of-compact-sets` | Mathlib |  |
| `exists_dual_vector` | Mathlib | theorem | `Mathlib/Analysis/Normed/Module/HahnBanach.lean`, line 66 | `cor:norming-functionals` | Mathlib |  |
| `exists_dual_vector''` | Mathlib | theorem | `Mathlib/Analysis/Normed/Module/HahnBanach.lean`, line 85 | `cor:norming-functionals` | Mathlib |  |
| `exists_extension_norm_eq` | Mathlib | theorem | `Mathlib/Analysis/Normed/Module/HahnBanach.lean`, line 43 | `thm:hahn-banach` | Mathlib |  |
| `exists_isStationary_preimage_singleton` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Club.lean`, line 419 | `thm:fodor` | Mathlib |  |
| `exists_lt_ack_of_nat_primrec` | Mathlib | theorem | `Mathlib/Computability/Ackermann.lean`, line 268 | `thm:ackermann-domination` | Mathlib |  |
| `exists_nat_nat_continuous_surjective_of_completeSpace` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 704 | `thm:baire-space-surjection` | Mathlib |  |
| `exists_open_nhds_one_mul_subset` | Mathlib | theorem | `Mathlib/Topology/Algebra/Monoid.lean`, line 590 | `thm:identity-neighbourhoods` | Mathlib |  |
| `exists_perfect_nonempty_of_isClosed_of_not_countable` | Mathlib | theorem | `Mathlib/Topology/Perfect.lean`, line 259 | `cor:perfect-subset-closed` | Mathlib |  |
| `exists_wellFoundedLT` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Order.lean`, line 532 | `thm:well-ordering` | Mathlib |  |
| `frontier` | Mathlib | def | `Mathlib/Topology/Defs/Basic.lean`, line 132 | `def:interior-closure` | Mathlib |  |
| `frontier_compl` | Mathlib | theorem | `Mathlib/Topology/Closure.lean`, line 558 | `prop:frontier` | Mathlib |  |
| `frontier_eq_closure_inter_closure` | Mathlib | theorem | `Mathlib/Topology/Closure.lean`, line 539 | `prop:frontier` | Mathlib |  |
| `frontier_eq_inter_compl_interior` | Mathlib | theorem | `Mathlib/Topology/Closure.lean`, line 630 | `prop:frontier` | Mathlib |  |
| `frontier_subset_iff_isClosed` | Mathlib | theorem | `Mathlib/Topology/Closure.lean`, line 545 | `prop:frontier` | Mathlib |  |
| `gauge` | Mathlib | def | `Mathlib/Analysis/Convex/Gauge.lean`, line 56 | `def:minkowski-functional` | Mathlib |  |
| `gaugeSeminorm` | Mathlib | def | `Mathlib/Analysis/Convex/Gauge.lean`, line 520 | `prop:minkowski-functionals` | Mathlib |  |
| `gaugeSeminormFamily` | Mathlib | def | `Mathlib/Analysis/LocallyConvex/AbsConvexOpen.lean`, line 95 | `thm:locally-convex-seminorms` | Mathlib |  |
| `gauge_add_le` | Mathlib | theorem | `Mathlib/Analysis/Convex/Gauge.lean`, line 203 | `prop:minkowski-functionals` | Mathlib |  |
| `gauge_le_one_iff_mem_closure` | Mathlib | theorem | `Mathlib/Analysis/Convex/Gauge.lean`, line 501 | `prop:minkowski-functional-continuity` | Mathlib |  |
| `gauge_le_one_of_mem` | Mathlib | theorem | `Mathlib/Analysis/Convex/Gauge.lean`, line 199 | `prop:minkowski-functionals` | Mathlib |  |
| `gauge_lt_one_iff_mem_interior` | Mathlib | theorem | `Mathlib/Analysis/Convex/Gauge.lean`, line 497 | `prop:minkowski-functional-continuity` | Mathlib |  |
| `gauge_smul_of_nonneg` | Mathlib | theorem | `Mathlib/Analysis/Convex/Gauge.lean`, line 265 | `prop:minkowski-functionals` | Mathlib |  |
| `gelfandStarTransform` | Mathlib | def | `Mathlib/Analysis/CStarAlgebra/GelfandDuality.lean`, line 191 | `thm:commutative-gelfand-naimark` | Mathlib |  |
| `generateFrom_iUnion_isOpen` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 1017 | `prop:lattice-of-topologies` | Mathlib |  |
| `geom_series_eq_inverse` | Mathlib | theorem | `Mathlib/Analysis/SpecificLimits/Normed.lean`, line 478 | `prop:neumann-series` | Mathlib |  |
| `groupFilterBasisOfComm` | Mathlib | def | `Mathlib/Topology/Algebra/FilterBasis.lean`, line 74 | `thm:identity-neighbourhoods` | Mathlib |  |
| `group_inseparable_iff` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Pointwise.lean`, line 417 | `prop:closures-in-groups` | Mathlib |  |
| `hahnEmbedding_isOrderedAddMonoid` | Mathlib | theorem | `Mathlib/RingTheory/HahnSeries/HahnEmbedding.lean`, line 58 | `thm:hahn` | Mathlib |  |
| `hasCardinalLT_iUnion` | Mathlib | lemma | `Mathlib/SetTheory/Cardinal/HasCardinalLT.lean`, line 176 | `prop:regular-singular-cardinals` | Mathlib |  |
| `iSup` | Mathlib | def | `Mathlib/Order/SetNotation.lean`, line 42 | `def:supremum-ordinals` | Mathlib |  |
| `induced_compose` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 502 | `prop:initial-topologies` | Mathlib |  |
| `inducing_iInf_to_pi` | Mathlib | theorem | `Mathlib/Topology/Constructions.lean`, line 1232 | `prop:product-subspaces` | Mathlib |  |
| `instNormalCommutatorClosure` | Mathlib | instance | `Mathlib/Topology/Algebra/Group/TopologicalAbelianization.lean`, line 39 | `def:topological-abelianisation` | Mathlib |  |
| `instT3Space` | Mathlib | instance | `Mathlib/Topology/Separation/Regular.lean`, line 457 | `prop:separation-axioms` | Mathlib |  |
| `instTopologicalSpaceProd` | Mathlib | instance | `Mathlib/Topology/Constructions/SumProd.lean`, line 54 | `def:product-topology` | Mathlib |  |
| `instTopologicalSpaceQuotient` | Mathlib | instance | `Mathlib/Topology/Constructions.lean`, line 56 | `def:quotient-space` | Mathlib |  |
| `instTopologicalSpaceSigma` | Mathlib | instance | `Mathlib/Topology/Constructions.lean`, line 60 | `def:sum-topology` | Mathlib |  |
| `instTopologicalSpaceSubtype` | Mathlib | instance | `Mathlib/Topology/Defs/Induced.lean`, line 78 | `def:subspace` | Mathlib |  |
| `instTopologicalSpaceSum` | Mathlib | instance | `Mathlib/Topology/Constructions/SumProd.lean`, line 50 | `def:sum-topology` | Mathlib |  |
| `instUniformSpaceProd` | Mathlib | instance | `Mathlib/Topology/UniformSpace/Basic.lean`, line 880 | `def:uniform-structure` | Mathlib |  |
| `interior` | Mathlib | def | `Mathlib/Topology/Defs/Basic.lean`, line 122 | `def:interior-closure` | Mathlib |  |
| `interior_biUnion_of_isClosed` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 160 | `prop:baire-countable` | Mathlib |  |
| `interior_compl` | Mathlib | theorem | `Mathlib/Topology/Closure.lean`, line 345 | `prop:closure` | Mathlib |  |
| `interior_empty` | Mathlib | theorem | `Mathlib/Topology/Closure.lean`, line 91 | `prop:interior` | Mathlib |  |
| `interior_eq_empty_iff_dense_compl` | Mathlib | theorem | `Mathlib/Topology/Closure.lean`, line 412 | `prop:dense` | Mathlib |  |
| `interior_eq_iff_isOpen` | Mathlib | theorem | `Mathlib/Topology/Closure.lean`, line 67 | `prop:interior` | Mathlib |  |
| `interior_iUnion_eq_empty_of_isClosed_nat` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 81 | `prop:baire-countable` | Mathlib |  |
| `interior_iUnion_of_isClosed` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 171 | `prop:baire-countable` | Mathlib |  |
| `interior_inter` | Mathlib | theorem | `Mathlib/Topology/Closure.lean`, line 107 | `prop:interior` | Mathlib |  |
| `interior_interior` | Mathlib | theorem | `Mathlib/Topology/Closure.lean`, line 103 | `prop:interior` | Mathlib |  |
| `interior_maximal` | Mathlib | theorem | `Mathlib/Topology/Closure.lean`, line 52 | `prop:interior` | Mathlib |  |
| `interior_mono` | Mathlib | theorem | `Mathlib/Topology/Closure.lean`, line 84 | `prop:interior` | Mathlib |  |
| `interior_sUnion_eq_empty_of_isClosed` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 147 | `prop:baire-countable` | Mathlib |  |
| `interior_subset` | Mathlib | theorem | `Mathlib/Topology/Closure.lean`, line 49 | `prop:interior` | Mathlib |  |
| `interior_univ` | Mathlib | theorem | `Mathlib/Topology/Closure.lean`, line 95 | `prop:interior` | Mathlib |  |
| `isClopen_empty` | Mathlib | theorem | `Mathlib/Topology/Clopen.lean`, line 49 | `prop:open-closed-sets` | Mathlib |  |
| `isClopen_univ` | Mathlib | theorem | `Mathlib/Topology/Clopen.lean`, line 51 | `prop:open-closed-sets` | Mathlib |  |
| `isClosedMap_iff_closure_image` | Mathlib | theorem | `Mathlib/Topology/Maps/Basic.lean`, line 599 | `prop:open-map-criteria` | Mathlib |  |
| `isClosed_cantorSet` | Mathlib | lemma | `Mathlib/Topology/Instances/CantorSet.lean`, line 132 | `prop:cantor-set-basic` | Mathlib |  |
| `isClosed_closure` | Mathlib | theorem | `Mathlib/Topology/Closure.lean`, line 193 | `prop:closure` | Mathlib |  |
| `isClosed_coinduced` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 426 | `prop:final-topologies` | Mathlib |  |
| `isClosed_discrete` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 323 | `prop:discrete-indiscrete` | Mathlib |  |
| `isClosed_empty` | Mathlib | theorem | `Mathlib/Topology/Basic.lean`, line 137 | `prop:open-closed-sets` | Mathlib |  |
| `isClosed_fixedPoints` | Mathlib | theorem | `Mathlib/Dynamics/FixedPoints/Topology.lean`, line 42 | `prop:fixed-points` | Mathlib |  |
| `isClosed_frontier` | Mathlib | theorem | `Mathlib/Topology/Closure.lean`, line 605 | `prop:frontier` | Mathlib |  |
| `isClosed_iInter` | Mathlib | theorem | `Mathlib/Topology/Basic.lean`, line 159 | `prop:open-closed-sets` | Mathlib |  |
| `isClosed_iSup_iff` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 1044 | `prop:final-topologies` | Mathlib |  |
| `isClosed_iff_ultrafilter` | Mathlib | theorem | `Mathlib/Topology/Ultrafilter.lean`, line 49 | `prop:closure-filters` | Mathlib |  |
| `isClosed_induced_iff` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 416 | `prop:initial-topologies`, `prop:subspaces` | Mathlib |  |
| `isClosed_isNowhereDense_iff_compl` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 256 | `prop:nowhere-dense` | Mathlib |  |
| `isClosed_preCantorSet` | Mathlib | lemma | `Mathlib/Topology/Instances/CantorSet.lean`, line 121 | `prop:cantor-set-basic` | Mathlib |  |
| `isClosed_sInter` | Mathlib | theorem | `Mathlib/Topology/Basic.lean`, line 155 | `prop:open-closed-sets` | Mathlib |  |
| `isClosed_setOfPred_clusterPt` | Mathlib | theorem | `Mathlib/Topology/ClusterPt.lean`, line 254 | `prop:cluster-points` | Mathlib |  |
| `isClosed_setOfPred_isCompactOperator` | Mathlib | theorem | `Mathlib/Analysis/Normed/Operator/Compact/Basic.lean`, line 413 | `prop:compact-operator-ideal`, `prop:compact-operators` | Mathlib |  |
| `isClosed_set_pi` | Mathlib | theorem | `Mathlib/Topology/Constructions.lean`, line 1143 | `prop:product-closure` | Mathlib |  |
| `isClosed_sigma_iff` | Mathlib | theorem | `Mathlib/Topology/Constructions.lean`, line 1265 | `prop:sum-topology` | Mathlib |  |
| `isClosed_sum_iff` | Mathlib | theorem | `Mathlib/Topology/Constructions/SumProd.lean`, line 779 | `prop:sum-topology` | Mathlib |  |
| `isClosed_univ` | Mathlib | theorem | `Mathlib/Topology/Basic.lean`, line 140 | `prop:open-closed-sets` | Mathlib |  |
| `isCofinal_of_isCofinal_iUnion` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Basic.lean`, line 200 | `prop:cofinality-orders` | Mathlib |  |
| `isCompactOperator_id_iff_finiteDimensional` | Mathlib | theorem | `Mathlib/Analysis/Normed/Operator/Compact/FiniteDimension.lean`, line 29 | `prop:compact-identity` | Mathlib |  |
| `isCompactOperator_iff_isCompact_closure_image_ball` | Mathlib | theorem | `Mathlib/Analysis/Normed/Operator/Compact/Basic.lean`, line 184 | `def:compact-operator` | Mathlib |  |
| `isCompact_cantorSet` | Mathlib | lemma | `Mathlib/Topology/Instances/CantorSet.lean`, line 136 | `prop:cantor-set-basic` | Mathlib |  |
| `isCompact_closure_of_totallyBounded_quasiComplete` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/Bounded.lean`, line 582 | `cor:closed-convex-hull-compact`, `thm:quasi-complete-compact` | Mathlib |  |
| `isEmbedding_graph` | Mathlib | lemma | `Mathlib/Topology/Constructions/SumProd.lean`, line 640 | `prop:product-sections` | Mathlib |  |
| `isEmbedding_prodMkLeft` | Mathlib | lemma | `Mathlib/Topology/Constructions/SumProd.lean`, line 643 | `prop:product-sections` | Mathlib |  |
| `isEmbedding_prodMkRight` | Mathlib | lemma | `Mathlib/Topology/Constructions/SumProd.lean`, line 646 | `prop:product-sections` | Mathlib |  |
| `isFixedPt_of_tendsto_iterate` | Mathlib | theorem | `Mathlib/Dynamics/FixedPoints/Topology.lean`, line 35 | `prop:fixed-points` | Mathlib |  |
| `isGδ_iff_eq_iInter_nat` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 92 | `def:gdelta` | Mathlib |  |
| `isHomeomorph_iff_continuous_isClosedMap_bijective` | Mathlib | lemma | `Mathlib/Topology/Homeomorph/Lemmas.lean`, line 536 | `prop:homeomorphism-criteria` | Mathlib |  |
| `isHomeomorph_iff_exists_inverse` | Mathlib | lemma | `Mathlib/Topology/Homeomorph/Lemmas.lean`, line 508 | `prop:homeomorphism-criteria` | Mathlib |  |
| `isHomeomorph_iff_isEmbedding_surjective` | Mathlib | lemma | `Mathlib/Topology/Homeomorph/Lemmas.lean`, line 523 | `prop:homeomorphism-criteria` | Mathlib |  |
| `isHomeomorph_iff_isQuotientMap_injective` | Mathlib | lemma | `Mathlib/Topology/Homeomorph/Lemmas.lean`, line 529 | `prop:quotient-map-composition` | Mathlib |  |
| `isLinearSet_iff` | Mathlib | theorem | `Mathlib/ModelTheory/Arithmetic/Presburger/Semilinear/Defs.lean`, line 67 | `def:semilinear-set` | Mathlib |  |
| `isLinearSet_iff_exists_fin_addMonoidHom` | Mathlib | theorem | `Mathlib/ModelTheory/Arithmetic/Presburger/Semilinear/Basic.lean`, line 197 | `prop:semilinear-basic` | Mathlib |  |
| `isLocallyClosed_iff_isOpen_coborder` | Mathlib | lemma | `Mathlib/Topology/LocallyClosed.lean`, line 374 | `lem:locally-closed-boundary` | Mathlib |  |
| `isLocallyClosed_tfae` | Mathlib | lemma | `Mathlib/Topology/LocallyClosed.lean`, line 349 | `prop:locally-closed` | Mathlib |  |
| `isMeagre_biUnion` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 320 | `prop:meagre` | Mathlib |  |
| `isMeagre_iUnion` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 315 | `prop:meagre` | Mathlib |  |
| `isMeagre_iff_countable_union_isNowhereDense` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 329 | `def:baire-property`, `prop:comeagre` | Mathlib |  |
| `isMeagre_iff_eq_countable_union_isNowhereDense` | Mathlib | theorem | `Mathlib/Topology/GDelta/Basic.lean`, line 343 | `prop:meagre` | Mathlib |  |
| `isMinimal_iff_isClosed_smul_invariant` | Mathlib | theorem | `Mathlib/Dynamics/Minimal.lean`, line 100 | `prop:minimal-action` | Mathlib |  |
| `isNowhereDense_empty` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 208 | `prop:nowhere-dense` | Mathlib |  |
| `isNowhereDense_iff_disjoint` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 267 | `prop:nowhere-dense` | Mathlib |  |
| `isOpenMap_eval` | Mathlib | lemma | `Mathlib/Topology/Bases.lean`, line 658 | `prop:product-sections` | Mathlib |  |
| `isOpenMap_fst` | Mathlib | theorem | `Mathlib/Topology/Constructions/SumProd.lean`, line 482 | `prop:product-sections` | Mathlib |  |
| `isOpenMap_iff_image_interior` | Mathlib | theorem | `Mathlib/Topology/Maps/Basic.lean`, line 514 | `prop:open-map-criteria` | Mathlib |  |
| `isOpenMap_iff_nhds_le` | Mathlib | theorem | `Mathlib/Topology/Maps/Basic.lean`, line 502 | `prop:open-map-criteria` | Mathlib |  |
| `isOpenMap_snd` | Mathlib | theorem | `Mathlib/Topology/Constructions/SumProd.lean`, line 500 | `prop:product-sections` | Mathlib |  |
| `isOpen_coinduced` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 422 | `prop:final-topologies` | Mathlib |  |
| `isOpen_compl_iff` | Mathlib | theorem | `Mathlib/Topology/Basic.lean`, line 124 | `prop:open-closed-sets` | Mathlib |  |
| `isOpen_discrete` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 321 | `prop:discrete-indiscrete` | Mathlib |  |
| `isOpen_empty` | Mathlib | theorem | `Mathlib/Topology/Basic.lean`, line 90 | `prop:open-closed-sets` | Mathlib |  |
| `isOpen_iSup_iff` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 1036 | `prop:final-topologies`, `prop:lattice-of-topologies` | Mathlib |  |
| `isOpen_iUnion` | Mathlib | theorem | `Mathlib/Topology/Basic.lean`, line 74 | `prop:open-closed-sets` | Mathlib |  |
| `isOpen_iff_mem_nhds` | Mathlib | theorem | `Mathlib/Topology/Neighborhoods.lean`, line 263 | `prop:neighbourhoods` | Mathlib |  |
| `isOpen_iff_ultrafilter` | Mathlib | theorem | `Mathlib/Topology/Ultrafilter.lean`, line 39 | `prop:closure-filters` | Mathlib |  |
| `isOpen_induced_iff` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 412 | `prop:initial-topologies` | Mathlib |  |
| `isOpen_interior` | Mathlib | theorem | `Mathlib/Topology/Closure.lean`, line 46 | `prop:interior` | Mathlib |  |
| `isOpen_pi_iff` | Mathlib | theorem | `Mathlib/Topology/Constructions.lean`, line 1099 | `prop:product-topology` | Mathlib |  |
| `isOpen_prod_iff` | Mathlib | theorem | `Mathlib/Topology/Constructions/SumProd.lean`, line 448 | `prop:product-topology` | Mathlib |  |
| `isOpen_resolventSet` | Mathlib | theorem | `Mathlib/Analysis/Normed/Algebra/Spectrum.lean`, line 299 | `thm:spectrum-compact` | Mathlib |  |
| `isOpen_sUnion` | Mathlib | theorem | `Mathlib/Topology/Defs/Basic.lean`, line 100 | `prop:open-closed-sets` | Mathlib |  |
| `isOpen_set_pi` | Mathlib | theorem | `Mathlib/Topology/Constructions.lean`, line 1095 | `prop:product-topology` | Mathlib |  |
| `isOpen_sigma_iff` | Mathlib | theorem | `Mathlib/Topology/Constructions.lean`, line 1261 | `prop:sum-topology` | Mathlib |  |
| `isOpen_singleton_iff_punctured_nhds` | Mathlib | theorem | `Mathlib/Topology/Neighborhoods.lean`, line 273 | `def:accumulation-point` | Mathlib |  |
| `isOpen_sum_iff` | Mathlib | theorem | `Mathlib/Topology/Constructions/SumProd.lean`, line 776 | `prop:sum-topology` | Mathlib |  |
| `isOpen_univ` | Mathlib | theorem | `Mathlib/Topology/Defs/Basic.lean`, line 95 | `prop:open-closed-sets` | Mathlib |  |
| `isProperLinearSet_iff` | Mathlib | theorem | `Mathlib/ModelTheory/Arithmetic/Presburger/Semilinear/Defs.lean`, line 271 | `def:proper-linear-set` | Mathlib |  |
| `isProperMap_iff_universally_closed` | Mathlib | theorem | `Mathlib/Topology/Maps/Proper/UniversallyClosed.lean`, line 98 | `def:proper-action` | Mathlib |  |
| `isQuotientCoveringMap_quotientMk_of_properlyDiscontinuousSMul` | Mathlib | lemma | `Mathlib/Topology/Covering/Quotient.lean`, line 287 | `thm:properly-discontinuous-covering` | Mathlib |  |
| `isQuotientMap_quotient_mk'` | Mathlib | theorem | `Mathlib/Topology/Constructions.lean`, line 762 | `prop:quotient-maps` | Mathlib |  |
| `isSemilinearSet_iff` | Mathlib | theorem | `Mathlib/ModelTheory/Arithmetic/Presburger/Semilinear/Defs.lean`, line 113 | `def:semilinear-set` | Mathlib |  |
| `isSemilinearSet_image_iff` | Mathlib | theorem | `Mathlib/ModelTheory/Arithmetic/Presburger/Semilinear/Defs.lean`, line 203 | `prop:semilinear-basic` | Mathlib |  |
| `isSemilinearSet_setOfPred_eq` | Mathlib | theorem | `Mathlib/ModelTheory/Arithmetic/Presburger/Semilinear/Basic.lean`, line 176 | `prop:linear-equations-semilinear` | Mathlib |  |
| `isStationary_iUnion_iff` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Club.lean`, line 391 | `prop:stationary-basics` | Mathlib |  |
| `isTopologicalGroup_induced` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Basic.lean`, line 284 | `prop:topological-subgroups` | Mathlib |  |
| `isUniformGroup_iff_left_right` | Mathlib | theorem | `Mathlib/Topology/Algebra/IsUniformGroup/Defs.lean`, line 502 | `prop:uniform-groups` | Mathlib |  |
| `isUniformGroup_of_commGroup` | Mathlib | theorem | `Mathlib/Topology/Algebra/IsUniformGroup/Defs.lean`, line 708 | `prop:uniform-groups`, `prop:uniformities-properties` | Mathlib |  |
| `jacobson_density` | Mathlib | theorem | `Mathlib/RingTheory/SimpleModule/Basic.lean`, line 567 | `thm:jacobson-density` | Mathlib |  |
| `kstar_mul_le_self` | Mathlib | theorem | `Mathlib/Algebra/Order/Kleene.lean`, line 184 | `prop:language-operations` | Mathlib |  |
| `le_iff_nhds` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 672 | `prop:finer-topology` | Mathlib |  |
| `littleWedderburn` | Mathlib | instance | `Mathlib/RingTheory/LittleWedderburn.lean`, line 168 | `thm:wedderburn-little` | Mathlib |  |
| `locallyConvexSpace_iff_zero` | Mathlib | theorem | `Mathlib/Topology/Algebra/Module/LocallyConvex.lean`, line 94 | `prop:locally-convex-bases` | Mathlib |  |
| `lowerSemicontinuous_iff_isClosed_preimage` | Mathlib | theorem | `Mathlib/Topology/Semicontinuity/Basic.lean`, line 232 | `def:barrelled-space` | Mathlib |  |
| `manyOneReducible_refl` | Mathlib | theorem | `Mathlib/Computability/Reduce.lean`, line 52 | `prop:many-one-preorder` | Mathlib |  |
| `manyOneReducible_toNat` | Mathlib | theorem | `Mathlib/Computability/Reduce.lean`, line 287 | `prop:many-one-natural-numbers` | Mathlib |  |
| `mapClusterPt_atTop_iff_forall_mem_closure` | Mathlib | theorem | `Mathlib/Topology/ClusterPt.lean`, line 188 | `prop:map-limits` | Mathlib |  |
| `mapClusterPt_iff_frequently` | Mathlib | theorem | `Mathlib/Topology/ClusterPt.lean`, line 165 | `prop:map-limits` | Mathlib |  |
| `mapClusterPt_iff_ultrafilter` | Mathlib | theorem | `Mathlib/Topology/Ultrafilter.lean`, line 34 | `prop:map-limits` | Mathlib |  |
| `map_mul_left_nhds_one` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Neighborhood.lean`, line 52 | `prop:translations` | Mathlib |  |
| `map_mul_right_nhds_one` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Neighborhood.lean`, line 59 | `prop:translations` | Mathlib |  |
| `measurableSingleton_of_standardBorel` | Mathlib | instance | `Mathlib/MeasureTheory/Constructions/Polish/Basic.lean`, line 137 | `prop:countably-generated` | Mathlib |  |
| `mem_closure_iff` | Mathlib | theorem | `Mathlib/Topology/Closure.lean`, line 370 | `prop:closure` | Mathlib |  |
| `mem_closure_iff_clusterPt` | Mathlib | theorem | `Mathlib/Topology/ClusterPt.lean`, line 260 | `prop:closure-filters` | Mathlib |  |
| `mem_closure_iff_nhds` | Mathlib | theorem | `Mathlib/Topology/ClusterPt.lean`, line 301 | `prop:closure` | Mathlib |  |
| `mem_closure_iff_nhdsWithin_neBot` | Mathlib | theorem | `Mathlib/Topology/ClusterPt.lean`, line 268 | `prop:closure-filters` | Mathlib |  |
| `mem_closure_iff_ultrafilter` | Mathlib | theorem | `Mathlib/Topology/Ultrafilter.lean`, line 45 | `prop:closure-filters` | Mathlib |  |
| `mem_closure_image` | Mathlib | theorem | `Mathlib/Topology/Continuous.lean`, line 192 | `prop:continuity-at-point` | Mathlib |  |
| `mem_interior_iff_mem_nhds` | Mathlib | theorem | `Mathlib/Topology/Neighborhoods.lean`, line 78 | `prop:interior` | Mathlib |  |
| `mem_nhdsSet_iff_exists` | Mathlib | theorem | `Mathlib/Topology/NhdsSet.lean`, line 64 | `prop:neighbourhoods` | Mathlib |  |
| `mem_nhdsSet_iff_forall` | Mathlib | theorem | `Mathlib/Topology/NhdsSet.lean`, line 45 | `prop:neighbourhoods` | Mathlib |  |
| `mem_nhdsWithin_iff_exists_mem_nhds_inter` | Mathlib | theorem | `Mathlib/Topology/NhdsWithin.lean`, line 91 | `prop:neighbourhood-axioms` | Mathlib |  |
| `mem_nhds_iff` | Mathlib | theorem | `Mathlib/Topology/Neighborhoods.lean`, line 64 | `prop:neighbourhoods` | Mathlib |  |
| `mem_nhds_prod_iff` | Mathlib | theorem | `Mathlib/Topology/Constructions/SumProd.lean`, line 271 | `prop:product-topology` | Mathlib |  |
| `mem_nhds_subtype` | Mathlib | theorem | `Mathlib/Topology/Constructions.lean`, line 236 | `prop:subspaces` | Mathlib |  |
| `mem_of_mem_nhds` | Mathlib | theorem | `Mathlib/Topology/Neighborhoods.lean`, line 85 | `prop:neighbourhood-axioms` | Mathlib |  |
| `mem_residual` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 177 | `prop:baire-comeagre` | Mathlib |  |
| `mem_residual_iff` | Mathlib | theorem | `Mathlib/Topology/GDelta/Basic.lean`, line 191 | `prop:comeagre` | Mathlib |  |
| `mem_span_of_iInf_ker_le_ker` | Mathlib | theorem | `Mathlib/LinearAlgebra/Dual/Lemmas.lean`, line 401 | `lem:span-functionals` | Mathlib |  |
| `mul_kstar_le_self` | Mathlib | theorem | `Mathlib/Algebra/Order/Kleene.lean`, line 181 | `prop:language-operations` | Mathlib |  |
| `nhds` | Mathlib | def | `Mathlib/Topology/Defs/Filter.lean`, line 131 | `def:neighbourhood` | Mathlib |  |
| `nhdsSet` | Mathlib | def | `Mathlib/Topology/Defs/Filter.lean`, line 164 | `def:neighbourhood` | Mathlib |  |
| `nhdsWithin` | Mathlib | def | `Mathlib/Topology/Defs/Filter.lean`, line 141 | `def:neighbourhood` | Mathlib |  |
| `nhdsWithin_le_nhds` | Mathlib | theorem | `Mathlib/Topology/NhdsWithin.lean`, line 190 | `prop:neighbourhood-axioms` | Mathlib |  |
| `nhdsWithin_univ` | Mathlib | lemma | `Mathlib/Topology/NhdsWithin.lean`, line 76 | `prop:neighbourhood-axioms` | Mathlib |  |
| `nhds_basis_balanced` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/BalancedCoreHull.lean`, line 320 | `prop:balanced-neighbourhoods` | Mathlib |  |
| `nhds_basis_closed_balanced` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/BalancedCoreHull.lean`, line 335 | `prop:balanced-neighbourhoods` | Mathlib |  |
| `nhds_basis_open_balanced` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/BalancedCoreHull.lean`, line 328 | `prop:balanced-neighbourhoods` | Mathlib |  |
| `nhds_basis_opens` | Mathlib | theorem | `Mathlib/Topology/Neighborhoods.lean`, line 36 | `prop:filter-convergence`, `prop:neighbourhoods` | Mathlib |  |
| `nhds_discrete` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 346 | `prop:discrete-indiscrete` | Mathlib |  |
| `nhds_hasBasis_absConvex` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/AbsConvex.lean`, line 247 | `prop:locally-convex-bases` | Mathlib |  |
| `nhds_hasBasis_absConvex_closed` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/AbsConvex.lean`, line 261 | `prop:locally-convex-bases` | Mathlib |  |
| `nhds_hasBasis_absConvex_open` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/AbsConvex.lean`, line 274 | `prop:locally-convex-bases` | Mathlib |  |
| `nhds_iInf` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 706 | `prop:lattice-of-topologies` | Mathlib |  |
| `nhds_induced` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 886 | `prop:initial-topologies` | Mathlib |  |
| `nhds_mono` | Mathlib | theorem | `Mathlib/Topology/Order.lean`, line 668 | `prop:finer-topology` | Mathlib |  |
| `nhds_neBot` | Mathlib | instance | `Mathlib/Topology/Neighborhoods.lean`, line 213 | `prop:neighbourhood-axioms` | Mathlib |  |
| `nhds_one_symm'` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Basic.lean`, line 249 | `thm:identity-neighbourhoods` | Mathlib |  |
| `nhds_pi` | Mathlib | theorem | `Mathlib/Topology/Constructions.lean`, line 819 | `prop:product-topology` | Mathlib |  |
| `nhds_prod_eq` | Mathlib | theorem | `Mathlib/Topology/Constructions/SumProd.lean`, line 251 | `prop:product-topology` | Mathlib |  |
| `nhds_subtype_eq_comap` | Mathlib | theorem | `Mathlib/Topology/Constructions.lean`, line 530 | `prop:subspaces` | Mathlib |  |
| `nonempty_commRing_iff` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Free.lean`, line 136 | `prop:free-constructions-cardinality` | Mathlib |  |
| `nonempty_interior_of_iUnion_of_closed` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 287 | `thm:baire-closed-cover` | Mathlib |  |
| `nonempty_of_not_isMeagre` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 351 | `prop:meagre` | Mathlib |  |
| `norm_withSeminorms` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/WithSeminorms.lean`, line 586 | `ex:locally-convex-spaces`, `prop:seminorm-topology` | Mathlib |  |
| `not_acc_iff_exists_descending_chain` | Mathlib | theorem | `Mathlib/Order/WellFounded.lean`, line 34 | `prop:accessible-points` | Mathlib |  |
| `not_injective_of_ordinal` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Family.lean`, line 213 | `thm:burali-forti` | Mathlib |  |
| `not_isMeagre_of_isGδ_of_dense` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 292 | `prop:baire-comeagre` | Mathlib |  |
| `not_isMeagre_of_isOpen` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 200 | `prop:baire-space-equivalences` | Mathlib |  |
| `not_isMeagre_of_mem_residual` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 300 | `prop:baire-comeagre` | Mathlib |  |
| `not_isStationary_iff` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Cofinality/Club.lean`, line 293 | `prop:stationary-basics` | Mathlib |  |
| `not_nat_primrec_ack_self` | Mathlib | theorem | `Mathlib/Computability/Ackermann.lean`, line 333 | `thm:ackermann-not-primitive-recursive` | Mathlib |  |
| `not_primrec_ack_self` | Mathlib | theorem | `Mathlib/Computability/Ackermann.lean`, line 337 | `thm:ackermann-not-primitive-recursive` | Mathlib |  |
| `not_primrec₂_ack` | Mathlib | theorem | `Mathlib/Computability/Ackermann.lean`, line 342 | `thm:ackermann-not-primitive-recursive` | Mathlib |  |
| `not_small_cardinal` | Mathlib | theorem | `Mathlib/SetTheory/Cardinal/Basic.lean`, line 180 | `cor:cardinals-unbounded` | Mathlib |  |
| `not_small_ordinal` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Family.lean`, line 218 | `thm:burali-forti` | Mathlib |  |
| `not_surjective_of_ordinal` | Mathlib | theorem | `Mathlib/SetTheory/Ordinal/Family.lean`, line 205 | `thm:burali-forti` | Mathlib |  |
| `ofDigits_cantorToTernary` | Mathlib | theorem | `Mathlib/Topology/Instances/CantorSet.lean`, line 289 | `thm:cantor-set-ternary` | Mathlib |  |
| `ofDigits_zero_two_sequence_mem_cantorSet` | Mathlib | theorem | `Mathlib/Topology/Instances/CantorSet.lean`, line 149 | `thm:cantor-set-ternary` | Mathlib |  |
| `ofDigits_zero_two_sequence_unique` | Mathlib | theorem | `Mathlib/Topology/Instances/CantorSet.lean`, line 170 | `thm:cantor-set-ternary` | Mathlib |  |
| `oneOneReducible_refl` | Mathlib | theorem | `Mathlib/Computability/Reduce.lean`, line 83 | `prop:many-one-preorder` | Mathlib |  |
| `partrec_iff_forall_recursiveIn_singleton` | Mathlib | theorem | `Mathlib/Computability/RecursiveIn.lean`, line 235 | `prop:recursive-in-basic` | Mathlib |  |
| `partrec_iff_forall_turingReducible` | Mathlib | theorem | `Mathlib/Computability/TuringDegree.lean`, line 69 | `thm:turing-preorder` | Mathlib |  |
| `perfectSpace_iff_forall_not_isolated` | Mathlib | theorem | `Mathlib/Topology/Perfect.lean`, line 279 | `def:perfect-set` | Mathlib |  |
| `preCantorSet` | Mathlib | def | `Mathlib/Topology/Instances/CantorSet.lean`, line 42 | `def:cantor-set` | Mathlib |  |
| `preCantorSet_antitone` | Mathlib | theorem | `Mathlib/Topology/Instances/CantorSet.lean`, line 92 | `prop:cantor-set-basic` | Mathlib |  |
| `preperfect_iff_nhds` | Mathlib | theorem | `Mathlib/Topology/Perfect.lean`, line 91 | `def:preperfect` | Mathlib |  |
| `preperfect_iff_perfect_closure` | Mathlib | theorem | `Mathlib/Topology/Perfect.lean`, line 147 | `thm:preperfect-iff-perfect-closure` | Mathlib |  |
| `properlyDiscontinuousSL2ZRange` | Mathlib | instance | `Mathlib/NumberTheory/ModularForms/ProperlyDiscontinuous.lean`, line 26 | `prop:discrete-subgroups-half-plane` | Mathlib |  |
| `properlyDiscontinuousSMul_iff` | Mathlib | lemma | `Mathlib/Topology/Algebra/ConstMulAction.lean`, line 555 | `def:properly-discontinuous-action` | Mathlib |  |
| `properlyDiscontinuousSMul_iff_properSMul` | Mathlib | theorem | `Mathlib/Topology/Algebra/ProperAction/CompactlyGenerated.lean`, line 95 | `prop:properly-discontinuous-proper` | Mathlib |  |
| `pure_le_nhds` | Mathlib | theorem | `Mathlib/Topology/Neighborhoods.lean`, line 203 | `prop:filter-convergence` | Mathlib |  |
| `quarter_mem_cantorSet` | Mathlib | theorem | `Mathlib/Topology/Instances/CantorSet.lean`, line 80 | `prop:cantor-set-basic` | Mathlib |  |
| `recursiveIn_empty_iff` | Mathlib | lemma | `Mathlib/Computability/RecursiveIn.lean`, line 229 | `prop:recursive-in-basic` | Mathlib |  |
| `residual` | Mathlib | def | `Mathlib/Topology/GDelta/Basic.lean`, line 173 | `def:baire-property` | Mathlib |  |
| `residual_of_dense_Gδ` | Mathlib | theorem | `Mathlib/Topology/GDelta/Basic.lean`, line 184 | `prop:comeagre` | Mathlib |  |
| `residual_of_dense_open` | Mathlib | theorem | `Mathlib/Topology/GDelta/Basic.lean`, line 180 | `prop:comeagre` | Mathlib |  |
| `resolvent` | Mathlib | def | `Mathlib/Algebra/Algebra/Spectrum/Basic.lean`, line 80 | `def:spectrum` | Mathlib |  |
| `resolventSet` | Mathlib | def | `Mathlib/Algebra/Algebra/Spectrum/Basic.lean`, line 64 | `def:operator-spectrum`, `def:spectrum` | Mathlib |  |
| `riesz_lemma` | Mathlib | theorem | `Mathlib/Analysis/Normed/Module/RieszLemma.lean`, line 44 | `lem:riesz-lemma` | Mathlib |  |
| `riesz_lemma_of_lt_one` | Mathlib | theorem | `Mathlib/Analysis/Normed/Module/RieszLemma.lean`, line 124 | `lem:riesz-lemma` | Mathlib |  |
| `self_mem_nhdsWithin` | Mathlib | theorem | `Mathlib/Topology/NhdsWithin.lean`, line 149 | `prop:neighbourhood-axioms` | Mathlib |  |
| `setOfPred_gauge_lt_one_subset_self` | Mathlib | theorem | `Mathlib/Analysis/Convex/Gauge.lean`, line 188 | `prop:minkowski-functionals` | Mathlib |  |
| `smul_connectedComponent` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Basic.lean`, line 132 | `prop:identity-component` | Mathlib |  |
| `smul_eq_self_of_preimage_zpow_eq_self` | Mathlib | theorem | `Mathlib/Dynamics/FixedPoints/Prufer.lean`, line 36 | `prop:invariant-under-power-preimage` | Mathlib |  |
| `spectralRadius` | Mathlib | def | `Mathlib/Analysis/Normed/Algebra/Spectrum.lean`, line 78 | `def:spectrum` | Mathlib |  |
| `spectrum` | Mathlib | def | `Mathlib/Algebra/Algebra/Spectrum/Basic.lean`, line 72 | `def:operator-spectrum`, `def:spectrum` | Mathlib |  |
| `spectrum.gelfandTransform_eq` | Mathlib | theorem | `Mathlib/Analysis/CStarAlgebra/GelfandDuality.lean`, line 118 | `thm:gelfand-transform` | Mathlib |  |
| `spectrum.hasDerivAt_resolvent_const_left` | Mathlib | theorem | `Mathlib/Analysis/Normed/Algebra/GelfandFormula.lean`, line 54 | `thm:spectrum-compact` | Mathlib |  |
| `spectrum.isClosed` | Mathlib | theorem | `Mathlib/Analysis/Normed/Algebra/Spectrum.lean`, line 315 | `prop:operator-spectrum-compact` | Mathlib |  |
| `spectrum.isCompact` | Mathlib | theorem | `Mathlib/Analysis/Normed/Algebra/Spectrum.lean`, line 351 | `prop:operator-spectrum-compact`, `thm:spectrum-compact` | Mathlib |  |
| `spectrum.map_polynomial_aeval` | Mathlib | theorem | `Mathlib/Analysis/Normed/Algebra/GelfandFormula.lean`, line 193 | `lem:polynomial-spectral-mapping` | Mathlib |  |
| `spectrum.nonempty` | Mathlib | theorem | `Mathlib/Analysis/Normed/Algebra/GelfandFormula.lean`, line 159 | `thm:spectrum-compact` | Mathlib |  |
| `spectrum.pow_nnNorm_pow_one_div_tendsto_nhds_spectralRadius` | Mathlib | theorem | `Mathlib/Analysis/Normed/Algebra/GelfandFormula.lean`, line 124 | `prop:spectral-radius` | Mathlib |  |
| `spectrum.pow_norm_pow_one_div_tendsto_nhds_spectralRadius` | Mathlib | theorem | `Mathlib/Analysis/Normed/Algebra/GelfandFormula.lean`, line 139 | `prop:spectral-radius` | Mathlib |  |
| `spectrum.subset_closedBall_norm` | Mathlib | theorem | `Mathlib/Analysis/Normed/Algebra/Spectrum.lean`, line 332 | `prop:operator-spectrum-compact`, `thm:spectrum-compact` | Mathlib |  |
| `subset_closure` | Mathlib | theorem | `Mathlib/Topology/Closure.lean`, line 196 | `prop:closure` | Mathlib |  |
| `subset_interior_iff_mem_nhdsSet` | Mathlib | theorem | `Mathlib/Topology/NhdsSet.lean`, line 54 | `prop:interior` | Mathlib |  |
| `t2Space_of_properlyDiscontinuousSMul_of_t2Space` | Mathlib | instance | `Mathlib/Topology/Algebra/ConstMulAction.lean`, line 622 | `prop:properly-discontinuous-quotient` | Mathlib |  |
| `toNat` | Mathlib | def | `Mathlib/Computability/Reduce.lean`, line 276 | `prop:many-one-natural-numbers` | Mathlib |  |
| `toNat_manyOneEquiv` | Mathlib | theorem | `Mathlib/Computability/Reduce.lean`, line 297 | `prop:many-one-natural-numbers` | Mathlib |  |
| `toNat_manyOneReducible` | Mathlib | theorem | `Mathlib/Computability/Reduce.lean`, line 282 | `prop:many-one-natural-numbers` | Mathlib |  |
| `toTopologicalSpace_prod` | Mathlib | theorem | `Mathlib/Topology/UniformSpace/Basic.lean`, line 1014 | `def:uniform-structure` | Mathlib |  |
| `toWeakSpace` | Mathlib | def | `Mathlib/Topology/Algebra/Module/Spaces/WeakDual.lean`, line 259 | `def:weak-topology` | Mathlib |  |
| `toWeakSpaceCLM` | Mathlib | def | `Mathlib/Topology/Algebra/Module/Spaces/WeakDual.lean`, line 323 | `prop:weak-topology` | Mathlib |  |
| `tsum_geometric_le_of_norm_lt_one` | Mathlib | theorem | `Mathlib/Analysis/SpecificLimits/Normed.lean`, line 430 | `prop:neumann-series` | Mathlib |  |
| `uniformContinuous_inv` | Mathlib | theorem | `Mathlib/Topology/Algebra/IsUniformGroup/Defs.lean`, line 234 | `prop:uniform-groups` | Mathlib |  |
| `uniformContinuous_monoidHom_of_continuous` | Mathlib | theorem | `Mathlib/Topology/Algebra/IsUniformGroup/Defs.lean`, line 584 | `cor:uniform-homomorphisms` | Mathlib |  |
| `uniformContinuous_mul` | Mathlib | theorem | `Mathlib/Topology/Algebra/IsUniformGroup/Defs.lean`, line 255 | `prop:uniform-groups` | Mathlib |  |
| `uniformContinuous_of_continuousAt_one` | Mathlib | theorem | `Mathlib/Topology/Algebra/IsUniformGroup/Defs.lean`, line 558 | `cor:uniform-homomorphisms` | Mathlib |  |
| `uniformContinuous_prodMk` | Mathlib | theorem | `Mathlib/Topology/UniformSpace/Basic.lean`, line 992 | `def:uniform-structure` | Mathlib |  |
| `uniformity_prod` | Mathlib | theorem | `Mathlib/Topology/UniformSpace/Basic.lean`, line 888 | `def:uniform-structure` | Mathlib |  |
| `upgradeStandardBorel` | Mathlib | def | `Mathlib/MeasureTheory/Constructions/Polish/Basic.lean`, line 101 | `def:standard-borel` | Mathlib |  |
| `wellFounded_iff_isEmpty_descending_chain` | Mathlib | theorem | `Mathlib/Order/WellFounded.lean`, line 51 | `prop:accessible-points` | Mathlib |  |
| `withSeminorms_iff_mem_nhds_isVonNBounded` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/WithSeminorms.lean`, line 722 | `thm:kolmogorov-normability` | Mathlib |  |
| `withSeminorms_pi` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/WithSeminorms.lean`, line 1280 | `ex:locally-convex-spaces` | Mathlib |  |
| `with_gaugeSeminormFamily` | Mathlib | theorem | `Mathlib/Analysis/LocallyConvex/AbsConvexOpen.lean`, line 112 | `thm:locally-convex-seminorms` | Mathlib |  |
| `zero_mem_cantorSet` | Mathlib | theorem | `Mathlib/Topology/Instances/CantorSet.lean`, line 90 | `prop:cantor-set-basic` | Mathlib |  |
| `zorn_le_nonempty` | Mathlib | theorem | `Mathlib/Order/Zorn.lean`, line 108 | `thm:zorn-lemma` | Mathlib |  |
| `zorn_le_nonempty₀` | Mathlib | theorem | `Mathlib/Order/Zorn.lean`, line 126 | `thm:zorn-lemma` | Mathlib |  |
| `zorn_subset_nonempty` | Mathlib | theorem | `Mathlib/Order/Zorn.lean`, line 152 | `thm:zorn-lemma` | Mathlib |  |
| `zorn_superset_nonempty` | Mathlib | theorem | `Mathlib/Order/Zorn.lean`, line 161 | `thm:zorn-lemma` | Mathlib |  |
| `εNFA` | Mathlib | structure | `Mathlib/Computability/EpsilonNFA.lean`, line 40 | `def:epsilon-automaton` | Mathlib |  |
| `εNFA.IsPath` | Mathlib | inductive | `Mathlib/Computability/EpsilonNFA.lean`, line 189 | `def:epsilon-automaton` | Mathlib |  |
| `εNFA.accepts` | Mathlib | def | `Mathlib/Computability/EpsilonNFA.lean`, line 183 | `def:epsilon-automaton` | Mathlib |  |
| `εNFA.evalFrom` | Mathlib | def | `Mathlib/Computability/EpsilonNFA.lean`, line 135 | `def:epsilon-automaton` | Mathlib |  |
| `εNFA.evalFrom_append_singleton` | Mathlib | theorem | `Mathlib/Computability/EpsilonNFA.lean`, line 147 | `prop:nondeterministic-runs` | Mathlib |  |
| `εNFA.mem_accepts_iff_exists_path` | Mathlib | theorem | `Mathlib/Computability/EpsilonNFA.lean`, line 283 | `def:epsilon-automaton` | Mathlib |  |
| `εNFA.mem_evalFrom_iff_exists_path` | Mathlib | theorem | `Mathlib/Computability/EpsilonNFA.lean`, line 248 | `def:epsilon-automaton` | Mathlib |  |
| `εNFA.mem_stepSet_iff` | Mathlib | theorem | `Mathlib/Computability/EpsilonNFA.lean`, line 124 | `prop:nondeterministic-runs` | Mathlib |  |
| `εNFA.mem_εClosure_iff_exists` | Mathlib | theorem | `Mathlib/Computability/EpsilonNFA.lean`, line 104 | `prop:nondeterministic-runs` | Mathlib |  |
| `εNFA.mem_εClosure_of_mem_step` | Mathlib | lemma | `Mathlib/Computability/EpsilonNFA.lean`, line 70 | `prop:nondeterministic-runs` | Mathlib |  |
| `εNFA.pumping_lemma` | Mathlib | theorem | `Mathlib/Computability/EpsilonNFA.lean`, line 315 | `cor:pumping-nondeterministic` | Mathlib |  |
| `εNFA.subset_εClosure` | Mathlib | lemma | `Mathlib/Computability/EpsilonNFA.lean`, line 65 | `prop:nondeterministic-runs` | Mathlib |  |
| `εNFA.toNFA` | Mathlib | def | `Mathlib/Computability/EpsilonNFA.lean`, line 301 | `thm:subset-construction` | Mathlib |  |
| `εNFA.toNFA_correct` | Mathlib | theorem | `Mathlib/Computability/EpsilonNFA.lean`, line 312 | `thm:subset-construction` | Mathlib |  |
| `εNFA.εClosure` | Mathlib | def | `Mathlib/Computability/EpsilonNFA.lean`, line 63 | `def:epsilon-automaton` | Mathlib |  |
| `εNFA.εClosure_min` | Mathlib | lemma | `Mathlib/Computability/EpsilonNFA.lean`, line 90 | `prop:nondeterministic-runs` | Mathlib |  |
| `AbsConvex.bipolar_eq_closure` | Tau Ceti | theorem | `TauCeti/Analysis/LocallyConvex/Bipolar.lean`, line 76 | `thm:bipolar` | Tau Ceti |  |
| `AbsConvex.exists_mem_polar_norm_apply_gt_one` | Tau Ceti | theorem | `TauCeti/Analysis/LocallyConvex/Bipolar.lean`, line 52 | `cor:absolutely-convex-separation` | Tau Ceti |  |
| `BaireMeasurableSet.eventually_eventually_left_iff_mem_residual` | Tau Ceti | theorem | `TauCeti/Topology/Baire/KuratowskiUlam.lean`, line 198 | `thm:kuratowski-ulam` | Tau Ceti |  |
| `BaireMeasurableSet.eventually_eventually_right_iff_mem_residual` | Tau Ceti | theorem | `TauCeti/Topology/Baire/KuratowskiUlam.lean`, line 224 | `thm:kuratowski-ulam` | Tau Ceti |  |
| `ContinuousLinearMap.IsFredholm.add_of_isCompactOperator` | Tau Ceti | theorem | `TauCeti/Analysis/Fredholm/CompactPerturbation.lean`, line 277 | `cor:compact-perturbation` | Tau Ceti |  |
| `ContinuousLinearMap.IsFredholm.of_finite_ker_coker` | Tau Ceti | theorem | `TauCeti/Analysis/Fredholm/ClosedRange.lean`, line 109 | `prop:fredholm-closed-range` | Tau Ceti |  |
| `ContinuousLinearMap.index` | Tau Ceti | def | `TauCeti/Topology/Algebra/Module/ContinuousLinearMap/Index.lean`, line 74 | `def:fredholm-operator` | Tau Ceti |  |
| `ContinuousLinearMap.index_add_of_isCompactOperator` | Tau Ceti | theorem | `TauCeti/Analysis/Fredholm/CompactPerturbation.lean`, line 298 | `cor:compact-perturbation` | Tau Ceti |  |
| `ContinuousLinearMap.index_one_sub_eq_zero` | Tau Ceti | theorem | `TauCeti/Analysis/Fredholm/CompactPerturbation.lean`, line 312 | `prop:identity-minus-compact-index` | Tau Ceti |  |
| `ContinuousLinearMap.isClosed_range_of_finite_coker` | Tau Ceti | theorem | `TauCeti/Analysis/Fredholm/ClosedRange.lean`, line 69 | `prop:fredholm-closed-range` | Tau Ceti |  |
| `ContinuousOn.index_eq_of_isPreconnected` | Tau Ceti | theorem | `TauCeti/Analysis/Fredholm/ContinuousFamily.lean`, line 76 | `cor:index-homotopy` | Tau Ceti |  |
| `FirstOrder.Language.BoundedFormulaInf` | Tau Ceti | inductive | `TauCeti/ModelTheory/Infinitary/Syntax.lean`, line 75 | `def:infinitary-logic` | Tau Ceti |  |
| `FirstOrder.Language.BoundedFormulaω` | Tau Ceti | abbrev | `TauCeti/ModelTheory/Infinitary/Syntax.lean`, line 94 | `def:infinitary-logic` | Tau Ceti |  |
| `IsCompactOperator.exists_succ_eq_of_ascending_chain` | Tau Ceti | theorem | `TauCeti/Analysis/Normed/Operator/Compact/RieszTheory.lean`, line 159 | `lem:key-lemma` | Tau Ceti |  |
| `IsCompactOperator.finiteDimensional_ker_one_sub` | Tau Ceti | theorem | `TauCeti/Analysis/Normed/Operator/Compact/RieszTheory.lean`, line 105 | `thm:riesz-compact` | Tau Ceti |  |
| `IsCompactOperator.finiteDimensional_quotient_range_one_sub` | Tau Ceti | theorem | `TauCeti/Analysis/Normed/Operator/Compact/RieszTheory.lean`, line 278 | `thm:riesz-compact` | Tau Ceti |  |
| `IsCompactOperator.finite_spectrum_norm_ge` | Tau Ceti | theorem | `TauCeti/Analysis/Normed/Operator/Compact/Spectrum.lean`, line 108 | `thm:compact-operator-spectrum` | Tau Ceti |  |
| `IsCompactOperator.isClosed_range_one_sub` | Tau Ceti | theorem | `TauCeti/Analysis/Normed/Operator/Compact/RieszTheory.lean`, line 243 | `thm:riesz-compact` | Tau Ceti |  |
| `IsCompactOperator.zero_mem_spectrum` | Tau Ceti | theorem | `TauCeti/Analysis/Normed/Operator/Compact/Spectrum.lean`, line 95 | `thm:compact-operator-spectrum` | Tau Ceti |  |
| `LinearMap.HasFiniteRange.isCompactOperator` | Tau Ceti | theorem | `TauCeti/Analysis/Normed/Operator/Compact/Finite/Rank.lean`, line 52 | `prop:compact-operators` | Tau Ceti |  |
| `MeasurableSet.exists_nat_bool_injection_of_not_countable` | Tau Ceti | theorem | `TauCeti/MeasureTheory/Constructions/Polish/Perfect.lean`, line 51 | `thm:perfect-set-borel` | Tau Ceti |  |
| `MeasurableSet.mk_eq_continuum_of_not_countable` | Tau Ceti | theorem | `TauCeti/MeasureTheory/Constructions/Polish/Perfect.lean`, line 63 | `thm:perfect-set-borel` | Tau Ceti |  |
| `MeasurableSet.vaughtTransform` | Tau Ceti | theorem | `TauCeti/SetTheory/Descriptive/VaughtTransform.lean`, line 153 | `thm:vaught` | Tau Ceti |  |
| `MeasureTheory.AnalyticSet.exists_measurable_uniformization` | Tau Ceti | theorem | `TauCeti/MeasureTheory/MeasurableSpace/Uniformization.lean`, line 131 | `thm:jankov-von-neumann` | Tau Ceti |  |
| `MeasureTheory.AnalyticSet.exists_nat_bool_injection_of_not_countable` | Tau Ceti | theorem | `TauCeti/SetTheory/Descriptive/PerfectSet.lean`, line 101 | `thm:perfect-set-analytic` | Tau Ceti |  |
| `MeasureTheory.analyticSet_setOf_orbitRel` | Tau Ceti | theorem | `TauCeti/MeasureTheory/Constructions/Polish/Analytic.lean`, line 225 | `prop:orbit-er-analytic` | Tau Ceti |  |
| `MontelSpace.of_isClosedEmbedding` | Tau Ceti | theorem | `TauCeti/Analysis/LocallyConvex/Montel.lean`, line 42 | `prop:heine-borel-permanence` | Tau Ceti |  |
| `MontelSpace.pi` | Tau Ceti | instance | `TauCeti/Analysis/LocallyConvex/Montel.lean`, line 50 | `prop:heine-borel-permanence` | Tau Ceti |  |
| `Path.index_eq` | Tau Ceti | theorem | `TauCeti/Analysis/Fredholm/ContinuousFamily.lean`, line 93 | `cor:index-homotopy` | Tau Ceti |  |
| `SeminormFamily.frechetSeminorm` | Tau Ceti | def | `TauCeti/Analysis/LocallyConvex/SeminormMetric.lean`, line 62 | `thm:locally-convex-metrizable` | Tau Ceti |  |
| `Set.Countable.exists_polishSpace_forall_isClopen` | Tau Ceti | theorem | `TauCeti/MeasureTheory/Constructions/Polish/BooleanSubalgebra.lean`, line 60 | `thm:change-of-topology` | Tau Ceti |  |
| `Set.smul_vaughtTransform` | Tau Ceti | theorem | `TauCeti/SetTheory/Descriptive/VaughtTransform.lean`, line 232 | `prop:vaught-algebra` | Tau Ceti |  |
| `Set.smul_vaughtTransform_univ` | Tau Ceti | theorem | `TauCeti/SetTheory/Descriptive/VaughtTransform.lean`, line 238 | `prop:vaught-invariant` | Tau Ceti |  |
| `Set.vaughtTransform` | Tau Ceti | def | `TauCeti/SetTheory/Descriptive/VaughtTransform.lean`, line 103 | `def:vaught-transform` | Tau Ceti |  |
| `Set.vaughtTransform_compl_left` | Tau Ceti | theorem | `TauCeti/SetTheory/Descriptive/VaughtTransform.lean`, line 144 | `prop:vaught-duality` | Tau Ceti |  |
| `Set.vaughtTransform_iUnion_left` | Tau Ceti | theorem | `TauCeti/SetTheory/Descriptive/VaughtTransform.lean`, line 128 | `prop:vaught-algebra` | Tau Ceti |  |
| `Set.vaughtTransform_iUnion_right` | Tau Ceti | theorem | `TauCeti/SetTheory/Descriptive/VaughtTransform.lean`, line 135 | `prop:vaught-algebra` | Tau Ceti |  |
| `Set.vaughtTransform_subset` | Tau Ceti | theorem | `TauCeti/SetTheory/Descriptive/VaughtTransform.lean`, line 112 | `prop:vaught-algebra` | Tau Ceti |  |
| `Set.vaughtTransform_univ_eq_self` | Tau Ceti | theorem | `TauCeti/SetTheory/Descriptive/VaughtTransform.lean`, line 255 | `prop:vaught-invariant` | Tau Ceti |  |
| `Setoid.BorelBireducible` | Tau Ceti | def | `TauCeti/SetTheory/Descriptive/BorelReducibility.lean`, line 287 | `def:borel-reduction` | Tau Ceti |  |
| `Setoid.BorelReducible` | Tau Ceti | def | `TauCeti/SetTheory/Descriptive/BorelReducibility.lean`, line 213 | `def:borel-reduction` | Tau Ceti |  |
| `Setoid.BorelReducible.lift_mk_quotient_le` | Tau Ceti | theorem | `TauCeti/SetTheory/Descriptive/BorelReducibility.lean`, line 259 | `cor:silver-dichotomy` | Tau Ceti |  |
| `Setoid.HasCantorAntichainOn.borelReducible_bot` | Tau Ceti | theorem | `TauCeti/SetTheory/Descriptive/BorelReducibility.lean`, line 491 | `prop:perfectly-many-classes` | Tau Ceti |  |
| `Setoid.IsSmooth` | Tau Ceti | def | `TauCeti/SetTheory/Descriptive/BorelReducibility.lean`, line 345 | `def:smooth` | Tau Ceti |  |
| `Setoid.IsSmooth.measurableSet_setOf` | Tau Ceti | theorem | `TauCeti/SetTheory/Descriptive/BorelReducibility.lean`, line 362 | `def:smooth` | Tau Ceti |  |
| `Setoid.borelReducibility_trichotomy` | Tau Ceti | theorem | `TauCeti/SetTheory/Descriptive/NormalForms.lean`, line 47 | `cor:silver-dichotomy` | Tau Ceti |  |
| `Setoid.exists_invariant_measurableSet_separating` | Tau Ceti | theorem | `TauCeti/SetTheory/Descriptive/InvariantSeparation.lean`, line 117 | `lem:invariant-separation` | Tau Ceti |  |
| `Setoid.hasCantorAntichainOn_iff_hasPerfectAntichainOn` | Tau Ceti | theorem | `TauCeti/SetTheory/Descriptive/Antichain.lean`, line 260 | `prop:perfectly-many-classes` | Tau Ceti |  |
| `Setoid.hasCantorAntichainOn_univ_of_isMeagre` | Tau Ceti | theorem | `TauCeti/Topology/Baire/Mycielski.lean`, line 225 | `thm:mycielski` | Tau Ceti |  |
| `Setoid.isSmooth_iff_borelReducible_bot` | Tau Ceti | theorem | `TauCeti/SetTheory/Descriptive/BorelReducibility.lean`, line 392 | `def:smooth` | Tau Ceti |  |
| `Setoid.isSmooth_iff_countablySeparated` | Tau Ceti | theorem | `TauCeti/SetTheory/Descriptive/BorelReducibility.lean`, line 369 | `prop:generically-ergodic-not-smooth`, `prop:smooth-separating` | Tau Ceti |  |
| `Setoid.isSmooth_of_isClosed` | Tau Ceti | theorem | `TauCeti/SetTheory/Descriptive/ClosedEquivalence.lean`, line 94 | `cor:gdelta-smooth`, `prop:selector-smooth` | Tau Ceti |  |
| `Setoid.not_countablySeparated_quotient_of_isMeagre_or_mem_residual` | Tau Ceti | theorem | `TauCeti/SetTheory/Descriptive/GenericErgodicity.lean`, line 129 | `prop:generically-ergodic-not-smooth` | Tau Ceti |  |
| `Setoid.silver_dichotomy` | Tau Ceti | theorem | `TauCeti/SetTheory/Descriptive/Silver.lean`, line 134 | `thm:silver` | Tau Ceti |  |
| `Setoid.silver_dichotomy_standardBorel` | Tau Ceti | theorem | `TauCeti/SetTheory/Descriptive/Silver.lean`, line 146 | `thm:silver` | Tau Ceti |  |
| `StrongDual.bipolar_eq_closedAbsConvexHull` | Tau Ceti | theorem | `TauCeti/Analysis/LocallyConvex/Bipolar.lean`, line 92 | `thm:bipolar` | Tau Ceti |  |
| `TauCeti.CalkinAlgebra.isUnit_mk_iff` | Tau Ceti | theorem | `TauCeti/Analysis/Fredholm/Calkin.lean`, line 52 | `thm:fredholm-characterisations` | Tau Ceti |  |
| `TauCeti.RelationalConfiguration` | Tau Ceti | def | `TauCeti/ModelTheory/RelationalConfiguration/Basic.lean`, line 84 | `def:logic-action` | Tau Ceti |  |
| `TauCeti.RelationalConfiguration.BorelComplete` | Tau Ceti | def | `TauCeti/ModelTheory/RelationalConfiguration/BorelComplete.lean`, line 79 | `def:borel-complete` | Tau Ceti |  |
| `TauCeti.RelationalConfiguration.analyticSet_compl_wellOrderClass` | Tau Ceti | theorem | `TauCeti/ModelTheory/RelationalConfiguration/WellOrder.lean`, line 215 | `prop:lo-wo` | Tau Ceti |  |
| `TauCeti.RelationalConfiguration.analyticSet_setOf_isoSetoid` | Tau Ceti | theorem | `TauCeti/ModelTheory/RelationalConfiguration/Isomorphism.lean`, line 266 | `thm:complete-analytic` | Tau Ceti |  |
| `TauCeti.RelationalConfiguration.borelComplete_graphClass` | Tau Ceti | theorem | `TauCeti/ModelTheory/RelationalConfiguration/GraphClass.lean`, line 176 | `thm:complete-analytic`, `thm:graphs-complete` | Tau Ceti |  |
| `TauCeti.RelationalConfiguration.borelComplete_linearOrderClass` | Tau Ceti | theorem | `TauCeti/ModelTheory/RelationalConfiguration/UnravelOrder.lean`, line 389 | `thm:friedman-stanley-complete` | Tau Ceti |  |
| `TauCeti.RelationalConfiguration.borelComplete_treeClass` | Tau Ceti | theorem | `TauCeti/ModelTheory/RelationalConfiguration/UnravelTree.lean`, line 494 | `thm:friedman-stanley-complete` | Tau Ceti |  |
| `TauCeti.RelationalConfiguration.borelReducible_orbitRel_isoSetoid_universalLanguage` | Tau Ceti | theorem | `TauCeti/ModelTheory/RelationalConfiguration/Universal.lean`, line 223 | `thm:non-archimedean-classifiable` | Tau Ceti |  |
| `TauCeti.RelationalConfiguration.exists_measurableEmbedding_universalCode` | Tau Ceti | theorem | `TauCeti/ModelTheory/RelationalConfiguration/Universal.lean`, line 212 | `thm:logic-action-universal` | Tau Ceti |  |
| `TauCeti.RelationalConfiguration.exists_modelsOf_eq_iff` | Tau Ceti | theorem | `TauCeti/ModelTheory/RelationalConfiguration/LopezEscobar.lean`, line 536 | `thm:invariant-borel-classes` | Tau Ceti |  |
| `TauCeti.RelationalConfiguration.instContinuousSMulPerm` | Tau Ceti | instance | `TauCeti/ModelTheory/RelationalConfiguration/Topology.lean`, line 116 | `def:logic-action` | Tau Ceti |  |
| `TauCeti.RelationalConfiguration.instMulActionPerm` | Tau Ceti | instance | `TauCeti/ModelTheory/RelationalConfiguration/Basic.lean`, line 422 | `def:logic-action` | Tau Ceti |  |
| `TauCeti.RelationalConfiguration.isClosed_linearOrderClass` | Tau Ceti | theorem | `TauCeti/ModelTheory/RelationalConfiguration/OrderClass.lean`, line 101 | `prop:lo-wo` | Tau Ceti |  |
| `TauCeti.RelationalConfiguration.isoSetoid_eq_orbitRel` | Tau Ceti | theorem | `TauCeti/ModelTheory/RelationalConfiguration/Isomorphism.lean`, line 157 | `def:logic-action` | Tau Ceti |  |
| `TauCeti.RelationalConfiguration.measurableSet_modelsOf` | Tau Ceti | theorem | `TauCeti/ModelTheory/RelationalConfiguration/ModelsOf.lean`, line 286 | `def:infinitary-logic` | Tau Ceti |  |
| `TauCeti.RelationalConfiguration.modelsOf` | Tau Ceti | def | `TauCeti/ModelTheory/RelationalConfiguration/ModelsOf.lean`, line 94 | `def:infinitary-logic` | Tau Ceti |  |
| `TauCeti.RelationalConfiguration.not_analyticSet_wellOrderClass` | Tau Ceti | theorem | `TauCeti/ModelTheory/RelationalConfiguration/WellOrder.lean`, line 294 | `prop:lo-wo` | Tau Ceti |  |
| `TauCeti.RelationalConfiguration.not_measurableSet_classIso_of_borelComplete` | Tau Ceti | theorem | `TauCeti/ModelTheory/RelationalConfiguration/NotBorel.lean`, line 101 | `thm:complete-analytic` | Tau Ceti |  |
| `TauCeti.analyticSet_graph_iff_measurable` | Tau Ceti | theorem | `TauCeti/MeasureTheory/Constructions/Polish/Graph.lean`, line 189 | `thm:borel-graph` | Tau Ceti |  |
| `TauCeti.countable_infEquivAt_nat_iff_iso` | Tau Ceti | theorem | `TauCeti/ModelTheory/BackAndForth/Karp.lean`, line 397 | `lem:karp` | Tau Ceti |  |
| `TauCeti.eZero` | Tau Ceti | def | `TauCeti/SetTheory/Descriptive/EZero.lean`, line 86 | `def:e0` | Tau Ceti |  |
| `TauCeti.exists_tendsto_sum_smul_of_tendsto_weak` | Tau Ceti | theorem | `TauCeti/Analysis/LocallyConvex/Mazur.lean`, line 97 | `cor:weak-convex-combinations`, `thm:mazur` | Tau Ceti |  |
| `TauCeti.instSeparatingDualOfLocallyConvexSpace` | Tau Ceti | instance | `TauCeti/Analysis/LocallyConvex/Separation.lean`, line 63 | `cor:separating-dual` | Tau Ceti |  |
| `TauCeti.isFredholm_iff_exists_isCompactOperator_comp_sub_one` | Tau Ceti | theorem | `TauCeti/Analysis/Fredholm/CompactPerturbation.lean`, line 268 | `thm:fredholm-characterisations` | Tau Ceti |  |
| `TauCeti.isFredholm_iff_finite_ker_coker` | Tau Ceti | theorem | `TauCeti/Analysis/Fredholm/ClosedRange.lean`, line 134 | `def:fredholm-operator` | Tau Ceti |  |
| `TauCeti.isFredholm_one_sub` | Tau Ceti | theorem | `TauCeti/Analysis/Fredholm/CompactPerturbation.lean`, line 111 | `prop:identity-minus-compact-index` | Tau Ceti |  |
| `TauCeti.measurableSet_graph_iff_measurable` | Tau Ceti | theorem | `TauCeti/MeasureTheory/Constructions/Polish/Graph.lean`, line 160 | `thm:borel-graph` | Tau Ceti |  |
| `TauCeti.mycielski` | Tau Ceti | theorem | `TauCeti/Topology/Baire/Mycielski.lean`, line 166 | `thm:mycielski` | Tau Ceti |  |
| `TauCeti.not_isSmooth_eZero` | Tau Ceti | theorem | `TauCeti/SetTheory/Descriptive/EZero.lean`, line 207 | `prop:e0-not-smooth` | Tau Ceti |  |
| `TauCeti.realize_scottSentence_iff` | Tau Ceti | theorem | `TauCeti/ModelTheory/Scott/Isomorphism.lean`, line 79 | `thm:scott` | Tau Ceti |  |
| `TauCeti.scott_isomorphism` | Tau Ceti | theorem | `TauCeti/ModelTheory/Scott/Isomorphism.lean`, line 92 | `thm:scott` | Tau Ceti |  |
| `TauCeti.vitaliRel` | Tau Ceti | def | `TauCeti/SetTheory/Descriptive/Vitali.lean`, line 76 | `def:e0` | Tau Ceti |  |
| `WithSeminorms.hasBasis_frechetSeminorm_lt` | Tau Ceti | theorem | `TauCeti/Analysis/LocallyConvex/SeminormMetric.lean`, line 146 | `thm:locally-convex-metrizable` | Tau Ceti |  |
| `WithSeminorms.toNormedAddCommGroup` | Tau Ceti | abbrev | `TauCeti/Analysis/LocallyConvex/SeminormMetric.lean`, line 220 | `thm:locally-convex-metrizable` | Tau Ceti |  |
| `WithSeminorms.uniformity_eq_frechetSeminorm` | Tau Ceti | theorem | `TauCeti/Analysis/LocallyConvex/SeminormMetric.lean`, line 179 | `thm:locally-convex-metrizable` | Tau Ceti |  |
