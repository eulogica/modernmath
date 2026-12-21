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
| 2. Reviewed by a person, or from Mathlib or Tau Ceti | 1204 | 62 | 0 | 1266 |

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
| `AccPt` | Mathlib | def | `Mathlib/Topology/Defs/Filter.lean`, line 289 | `def:accumulation-point` | Mathlib |  |
| `AccPt.nhds_inter` | Mathlib | theorem | `Mathlib/Topology/Perfect.lean`, line 65 | `prop:preperfect-basic` | Mathlib |  |
| `AddMonoidHom.continuous_extension` | Mathlib | theorem | `Mathlib/Topology/Algebra/GroupCompletion.lean`, line 235 | `thm:raikov-completion` | Mathlib |  |
| `AddMonoidHom.extension` | Mathlib | def | `Mathlib/Topology/Algebra/GroupCompletion.lean`, line 218 | `thm:raikov-completion`, `thm:weil-completion` | Mathlib |  |
| `AddMonoidHom.extension_coe` | Mathlib | theorem | `Mathlib/Topology/Algebra/GroupCompletion.lean`, line 230 | `thm:raikov-completion` | Mathlib |  |
| `BaireMeasurableSet` | Mathlib | def | `Mathlib/Topology/Baire/BaireMeasurable.lean`, line 88 | `def:baire-property` | Mathlib |  |
| `BaireMeasurableSet.compl` | Mathlib | theorem | `Mathlib/Topology/Baire/BaireMeasurable.lean`, line 107 | `prop:baire-property` | Mathlib |  |
| `BaireMeasurableSet.iUnion` | Mathlib | theorem | `Mathlib/Topology/Baire/BaireMeasurable.lean`, line 114 | `prop:baire-property` | Mathlib |  |
| `BaireMeasurableSet.iff_residualEq_isOpen` | Mathlib | theorem | `Mathlib/Topology/Baire/BaireMeasurable.lean`, line 179 | `def:baire-property`, `prop:baire-property` | Mathlib |  |
| `BaireMeasurableSet.preimage` | Mathlib | theorem | `Mathlib/Topology/Baire/BaireMeasurable.lean`, line 201 | `prop:baire-property` | Mathlib |  |
| `BaireMeasurableSet.residualEq_isOpen` | Mathlib | theorem | `Mathlib/Topology/Baire/BaireMeasurable.lean`, line 171 | `prop:baire-property` | Mathlib |  |
| `BaireSpace` | Mathlib | class | `Mathlib/Topology/Defs/Basic.lean`, line 245 | `def:baire-space` | Mathlib |  |
| `BaireSpace.of_completelyPseudoMetrizable` | Mathlib | instance | `Mathlib/Topology/Baire/CompleteMetrizable.lean`, line 30 | `thm:baire-category` | Mathlib |  |
| `BaireSpace.of_t2Space_locallyCompactSpace` | Mathlib | instance | `Mathlib/Topology/Baire/LocallyCompactRegular.lean`, line 27 | `thm:baire-locally-compact` | Mathlib |  |
| `BorelSpace` | Mathlib | class | `Mathlib/MeasureTheory/Constructions/BorelSpace/Basic.lean`, line 114 | `def:borel-sets` | Mathlib |  |
| `CStarAlgebra.nonneg_iff_eq_star_mul_self` | Mathlib | theorem | `Mathlib/Analysis/SpecialFunctions/ContinuousFunctionalCalculus/Rpow/Basic.lean`, line 375 | `prop:positive-spectrum` | Mathlib |  |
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
| `CompletePseudometrizable.iInf` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/Polish.lean`, line 104 | `lem:join-polish-topologies` | Mathlib |  |
| `Continuous.generalLinearGroup_map` | Mathlib | lemma | `Mathlib/Topology/Algebra/Group/Matrix.lean`, line 42 | `prop:general-linear-groups` | Mathlib |  |
| `Continuous.measurableEmbedding` | Mathlib | theorem | `Mathlib/MeasureTheory/Constructions/Polish/Basic.lean`, line 854 | `thm:lusin-souslin` | Mathlib |  |
| `Continuous.specialLinearGroup_map` | Mathlib | lemma | `Mathlib/Topology/Algebra/Group/Matrix.lean`, line 96 | `prop:special-linear-groups` | Mathlib |  |
| `ContinuousConstSMul.secondCountableTopology` | Mathlib | theorem | `Mathlib/Topology/Algebra/ConstMulAction.lean`, line 658 | `prop:properly-discontinuous-quotient` | Mathlib |  |
| `ContinuousLinearMap.IsIdempotentElem.TFAE` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Positive.lean`, line 535 | `prop:projections` | Mathlib |  |
| `ContinuousLinearMap.IsIdempotentElem.isClosed_range` | Mathlib | theorem | `Mathlib/Topology/Algebra/Module/ContinuousLinearMap/Idempotent.lean`, line 104 | `prop:projections` | Mathlib |  |
| `ContinuousLinearMap.IsPositive` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/Positive.lean`, line 274 | `def:positive-operator` | Mathlib |  |
| `ContinuousLinearMap.IsPositive.adjoint_conj` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Positive.lean`, line 375 | `prop:hilbert-positive-operators` | Mathlib |  |
| `ContinuousLinearMap.IsPositive.conj_adjoint` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Positive.lean`, line 363 | `prop:hilbert-positive-operators` | Mathlib |  |
| `ContinuousLinearMap.IsPositive.isSelfAdjoint` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Positive.lean`, line 289 | `prop:positive-spectrum` | Mathlib |  |
| `ContinuousLinearMap.IsPositive.spectrumRestricts` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/StarOrder.lean`, line 37 | `prop:positive-spectrum` | Mathlib |  |
| `ContinuousLinearMap.IsStarNormal.ker_adjoint_eq_ker` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 432 | `prop:normal-operators` | Mathlib |  |
| `ContinuousLinearMap.IsStarNormal.orthogonal_range` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 440 | `prop:normal-operators` | Mathlib |  |
| `ContinuousLinearMap.abs` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/Abs.lean`, line 51 | `def:operator-absolute-value` | Mathlib |  |
| `ContinuousLinearMap.abs_abs` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Abs.lean`, line 74 | `prop:operator-absolute-value` | Mathlib |  |
| `ContinuousLinearMap.abs_adjoint_comp_self` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Abs.lean`, line 139 | `prop:operator-absolute-value` | Mathlib |  |
| `ContinuousLinearMap.abs_comp_abs` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Abs.lean`, line 94 | `prop:operator-absolute-value` | Mathlib |  |
| `ContinuousLinearMap.abs_eq_neg_self` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Abs.lean`, line 149 | `prop:operator-absolute-value` | Mathlib |  |
| `ContinuousLinearMap.abs_eq_self` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Abs.lean`, line 146 | `prop:operator-absolute-value` | Mathlib |  |
| `ContinuousLinearMap.abs_eq_zero` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Abs.lean`, line 89 | `prop:operator-absolute-value` | Mathlib |  |
| `ContinuousLinearMap.abs_linearIsometry_comp` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Abs.lean`, line 168 | `prop:operator-absolute-value` | Mathlib |  |
| `ContinuousLinearMap.abs_neg` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Abs.lean`, line 60 | `prop:operator-absolute-value` | Mathlib |  |
| `ContinuousLinearMap.abs_one` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Abs.lean`, line 157 | `prop:operator-absolute-value` | Mathlib |  |
| `ContinuousLinearMap.abs_rayleighQuotient_le_of_norm_mem_resolventSet` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Rayleigh.lean`, line 172 | `prop:rayleigh-norm` | Mathlib |  |
| `ContinuousLinearMap.abs_self_comp_adjoint` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Abs.lean`, line 143 | `prop:operator-absolute-value` | Mathlib |  |
| `ContinuousLinearMap.abs_smul` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Abs.lean`, line 160 | `prop:operator-absolute-value` | Mathlib |  |
| `ContinuousLinearMap.adjoint` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 111 | `def:hilbert-adjoint`, `lem:hilbert-adjoint-existence`, `prop:hilbert-adjoint` | Mathlib |  |
| `ContinuousLinearMap.adjoint_adjoint` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 129 | `prop:bh-cstar-algebra`, `prop:hilbert-adjoint` | Mathlib |  |
| `ContinuousLinearMap.adjoint_comp` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 135 | `prop:bh-cstar-algebra`, `prop:hilbert-adjoint` | Mathlib |  |
| `ContinuousLinearMap.adjoint_comp_self_eq_zero_iff` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 300 | `prop:hilbert-adjoint` | Mathlib |  |
| `ContinuousLinearMap.adjoint_id` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 170 | `prop:hilbert-adjoint`, `prop:self-adjoint-symmetric` | Mathlib |  |
| `ContinuousLinearMap.adjoint_inner_left` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 120 | `lem:hilbert-adjoint-existence` | Mathlib |  |
| `ContinuousLinearMap.adjoint_inner_right` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 124 | `lem:hilbert-adjoint-existence`, `prop:adjoint-wot-continuous` | Mathlib |  |
| `ContinuousLinearMap.antilipschitz_of_forall_le_inner_map` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Positive.lean`, line 435 | `lem:coercive-invertible` | Mathlib |  |
| `ContinuousLinearMap.eq_adjoint_iff` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 160 | `lem:hilbert-adjoint-existence` | Mathlib |  |
| `ContinuousLinearMap.exists_preimage_norm_le` | Mathlib | theorem | `Mathlib/Analysis/Normed/Operator/Banach.lean`, line 165 | `thm:open-mapping` | Mathlib |  |
| `ContinuousLinearMap.forall_norm_sub_apply_le_iff_adjoint_apply_sub_eq_zero` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 212 | `prop:least-squares` | Mathlib |  |
| `ContinuousLinearMap.innerSL_apply_comp` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 322 | `prop:banach-hilbert-adjoint` | Mathlib |  |
| `ContinuousLinearMap.inner_map_map_iff_adjoint_comp_self` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 846 | `prop:isometries-unitaries` | Mathlib |  |
| `ContinuousLinearMap.instCompleteSpace` | Mathlib | instance | `Mathlib/Topology/Algebra/Module/Spaces/ContinuousLinearMap.lean`, line 180 | `prop:bh-cstar-algebra` | Mathlib |  |
| `ContinuousLinearMap.instLoewnerPartialOrder` | Mathlib | instance | `Mathlib/Analysis/InnerProductSpace/Positive.lean`, line 472 | `def:positive-operator` | Mathlib |  |
| `ContinuousLinearMap.instStarOrderedRing` | Mathlib | instance | `Mathlib/Analysis/InnerProductSpace/StarOrder.lean`, line 81 | `prop:positive-spectrum` | Mathlib |  |
| `ContinuousLinearMap.isOpenMap` | Mathlib | theorem | `Mathlib/Analysis/Normed/Operator/Banach.lean`, line 232 | `thm:open-mapping` | Mathlib |  |
| `ContinuousLinearMap.isPositive_abs` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Abs.lean`, line 67 | `prop:operator-absolute-value` | Mathlib |  |
| `ContinuousLinearMap.isPositive_adjoint_comp_self` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Positive.lean`, line 381 | `prop:hilbert-positive-operators` | Mathlib |  |
| `ContinuousLinearMap.isPositive_iff'` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Positive.lean`, line 321 | `def:positive-operator` | Mathlib |  |
| `ContinuousLinearMap.isPositive_iff_eq_sum_rankOne` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Positive.lean`, line 579 | `cor:spectral-invariants` | Mathlib |  |
| `ContinuousLinearMap.isPositive_self_comp_adjoint` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Positive.lean`, line 370 | `prop:hilbert-positive-operators` | Mathlib |  |
| `ContinuousLinearMap.isSelfAdjoint_abs` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Abs.lean`, line 71 | `prop:operator-absolute-value` | Mathlib |  |
| `ContinuousLinearMap.isSelfAdjoint_iff'` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 276 | `prop:unbounded-adjoint-bounded` | Mathlib |  |
| `ContinuousLinearMap.isSelfAdjoint_iff_isSymmetric` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 384 | `prop:self-adjoint-symmetric`, `prop:unbounded-adjoint-bounded` | Mathlib |  |
| `ContinuousLinearMap.isStarNormal_iff_norm_eq_adjoint` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 413 | `prop:normal-operators` | Mathlib |  |
| `ContinuousLinearMap.isUnit_of_forall_le_norm_inner_map` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Positive.lean`, line 446 | `lem:coercive-invertible` | Mathlib |  |
| `ContinuousLinearMap.ker_abs` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Abs.lean`, line 104 | `prop:operator-absolute-value` | Mathlib |  |
| `ContinuousLinearMap.ker_adjoint_comp_self` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 229 | `prop:hilbert-adjoint` | Mathlib |  |
| `ContinuousLinearMap.le_def` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Positive.lean`, line 478 | `def:positive-operator` | Mathlib |  |
| `ContinuousLinearMap.mem_invtSubmodule_adjoint_iff` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 496 | `prop:invariant-subspaces` | Mathlib |  |
| `ContinuousLinearMap.nonneg_iff_isPositive` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Positive.lean`, line 485 | `prop:positive-spectrum` | Mathlib |  |
| `ContinuousLinearMap.norm_abs` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Abs.lean`, line 108 | `prop:operator-absolute-value` | Mathlib |  |
| `ContinuousLinearMap.norm_abs_apply` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Abs.lean`, line 99 | `prop:operator-absolute-value` | Mathlib |  |
| `ContinuousLinearMap.norm_adjoint_comp_self` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 281 | `prop:bh-cstar-algebra`, `prop:hilbert-adjoint` | Mathlib |  |
| `ContinuousLinearMap.norm_eq_iInf_range_iff_adjoint_apply_eq_zero` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 205 | `prop:least-squares` | Mathlib |  |
| `ContinuousLinearMap.norm_eq_iSup_rayleighQuotient` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Rayleigh.lean`, line 120 | `prop:rayleigh-norm` | Mathlib |  |
| `ContinuousLinearMap.norm_map_iff_adjoint_comp_self` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 853 | `prop:isometries-unitaries` | Mathlib |  |
| `ContinuousLinearMap.norm_map_le_norm_iff_le` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Positive.lean`, line 516 | `prop:hilbert-positive-operators` | Mathlib |  |
| `ContinuousLinearMap.norm_map_le_norm_map_iff_le` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Positive.lean`, line 508 | `prop:hilbert-positive-operators` | Mathlib |  |
| `ContinuousLinearMap.opNorm_le_of_re_inner_le` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/LinearMap.lean`, line 412 | `lem:operator-norm-inner` | Mathlib |  |
| `ContinuousLinearMap.orthogonal_ker` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 189 | `prop:hilbert-adjoint` | Mathlib |  |
| `ContinuousLinearMap.orthogonal_mem_invtSubmodule` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 489 | `prop:invariant-subspaces` | Mathlib |  |
| `ContinuousLinearMap.orthogonal_range` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 199 | `prop:hilbert-adjoint` | Mathlib |  |
| `ContinuousLinearMap.rayleighQuotient` | Mathlib | abbrev | `Mathlib/Analysis/InnerProductSpace/Rayleigh.lean`, line 56 | `prop:rayleigh-norm` | Mathlib |  |
| `ContinuousLinearMap.rayleighQuotient_le_norm` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Rayleigh.lean`, line 112 | `prop:rayleigh-norm` | Mathlib |  |
| `ContinuousLinearMap.spectralRadius_eq_eNorm` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Rayleigh.lean`, line 182 | `prop:rayleigh-norm` | Mathlib |  |
| `ContinuousLinearMap.star_eq_adjoint` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 272 | `def:hilbert-adjoint`, `prop:bh-cstar-algebra` | Mathlib |  |
| `ContinuousLinearMap.tendsto_birkhoffAverage_orthogonalProjection` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/MeanErgodic.lean`, line 89 | `thm:mean-ergodic-hilbert` | Mathlib |  |
| `ContinuousLinearMap.toNormedAlgebra` | Mathlib | instance | `Mathlib/Analysis/Normed/Operator/Basic.lean`, line 421 | `prop:bh-cstar-algebra` | Mathlib |  |
| `ContinuousLinearMap.toPMap_adjoint_eq_adjoint_toPMap_of_dense` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/LinearPMap.lean`, line 211 | `prop:unbounded-adjoint-bounded` | Mathlib |  |
| `ContinuousLinearMapWOT.continuous_iff` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/WeakOperatorTopology.lean`, line 71 | `prop:adjoint-wot-continuous` | Mathlib |  |
| `ContinuousLinearMapWOT.star_apply` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/WeakOperatorTopology.lean`, line 83 | `prop:adjoint-wot-continuous` | Mathlib |  |
| `ContinuousMulEquiv` | Mathlib | structure | `Mathlib/Topology/Algebra/ContinuousMonoidHom.lean`, line 306 | `def:topological-group` | Mathlib |  |
| `ContinuousMulEquiv.piUnits` | Mathlib | def | `Mathlib/Topology/Algebra/Group/Units.lean`, line 41 | `prop:units-products` | Mathlib |  |
| `ContinuousMulEquiv.quotientKerEquivRange` | Mathlib | def | `Mathlib/Topology/Maps/Strict/Group.lean`, line 66 | `prop:strict-morphisms` | Mathlib |  |
| `ContinuousOn.measurableEmbedding` | Mathlib | theorem | `Mathlib/MeasureTheory/Constructions/Polish/Basic.lean`, line 865 | `thm:lusin-souslin` | Mathlib |  |
| `Dense.eq_zero_of_inner_left` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Continuous.lean`, line 105 | `prop:orthogonality` | Mathlib |  |
| `Dense.inter_of_Gδ` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 227 | `prop:baire-countable` | Mathlib |  |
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
| `EuclideanSpace` | Mathlib | abbrev | `Mathlib/Analysis/InnerProductSpace/PiL2.lean`, line 113 | `def:hilbert-sum`, `ex:hilbert-spaces` | Mathlib |  |
| `Filter.HasBasis.iInter_mul_left_eq_closure` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Pointwise.lean`, line 334 | `prop:closures-in-groups` | Mathlib |  |
| `Filter.HasBasis.iInter_mul_right_eq_closure` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Pointwise.lean`, line 319 | `prop:closures-in-groups` | Mathlib |  |
| `FiniteDimensional.complete` | Mathlib | alias | `Mathlib/Topology/Algebra/Module/FiniteDimension.lean`, line 547 | `ex:hilbert-spaces`, `thm:orthonormal-basis-existence` | Mathlib |  |
| `FiniteDimensional.completeSpace` | Mathlib | theorem | `Mathlib/Topology/Algebra/Module/FiniteDimension.lean`, line 542 | `prop:adjoint-finite-dimensional` | Mathlib |  |
| `Function.Commute.minimalPeriod_of_comp_dvd_lcm` | Mathlib | theorem | `Mathlib/Dynamics/PeriodicPts/Defs.lean`, line 368 | `prop:minimal-period-operations` | Mathlib |  |
| `Function.Commute.minimalPeriod_of_comp_eq_mul_of_coprime` | Mathlib | theorem | `Mathlib/Dynamics/PeriodicPts/Lemmas.lean`, line 72 | `prop:minimal-period-operations` | Mathlib |  |
| `Function.HasCompactFixedSupport` | Mathlib | def | `Mathlib/Dynamics/FixedPoints/Support.lean`, line 36 | `def:fixed-support` | Mathlib |  |
| `Function.HasCompactFixedSupport.comp` | Mathlib | theorem | `Mathlib/Dynamics/FixedPoints/Support.lean`, line 60 | `prop:fixed-support` | Mathlib |  |
| `Function.HasCompactFixedSupport.symm` | Mathlib | theorem | `Mathlib/Dynamics/FixedPoints/Support.lean`, line 68 | `prop:fixed-support` | Mathlib |  |
| `Function.HasCompactFixedSupport_iff'` | Mathlib | theorem | `Mathlib/Dynamics/FixedPoints/Support.lean`, line 41 | `prop:fixed-support` | Mathlib |  |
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
| `GroupFilterBasis` | Mathlib | class | `Mathlib/Topology/Algebra/FilterBasis.lean`, line 53 | `thm:identity-neighbourhoods` | Mathlib |  |
| `GroupFilterBasis.isTopologicalGroup` | Mathlib | instance | `Mathlib/Topology/Algebra/FilterBasis.lean`, line 193 | `thm:identity-neighbourhoods` | Mathlib |  |
| `GroupFilterBasis.nhds_eq` | Mathlib | theorem | `Mathlib/Topology/Algebra/FilterBasis.lean`, line 149 | `thm:identity-neighbourhoods` | Mathlib |  |
| `GroupFilterBasis.topology` | Mathlib | def | `Mathlib/Topology/Algebra/FilterBasis.lean`, line 145 | `thm:identity-neighbourhoods` | Mathlib |  |
| `GroupTopology` | Mathlib | structure | `Mathlib/Topology/Algebra/Group/GroupTopology.lean`, line 36 | `def:topological-group` | Mathlib |  |
| `GroupTopology.coinduced` | Mathlib | def | `Mathlib/Topology/Algebra/Group/GroupTopology.lean`, line 188 | `prop:final-group-topology` | Mathlib |  |
| `GroupTopology.coinduced_continuous` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/GroupTopology.lean`, line 193 | `prop:final-group-topology` | Mathlib |  |
| `GroupTopology.toTopologicalSpace_sInf` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/GroupTopology.lean`, line 146 | `prop:final-group-topology` | Mathlib |  |
| `HasCompactSupport.eq_zero_or_locallyCompactSpace_of_group` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Pointwise.lean`, line 510 | `prop:one-compact-neighbourhood` | Mathlib |  |
| `HasCountableSeparatingOn` | Mathlib | class | `Mathlib/Order/Filter/CountableSeparatingOn.lean`, line 87 | `def:countably-generated` | Mathlib |  |
| `HilbertBasis` | Mathlib | structure | `Mathlib/Analysis/InnerProductSpace/l2Space.lean`, line 376 | `def:orthonormal-basis`, `prop:hilbert-dimension` | Mathlib |  |
| `HilbertBasis.dense_span` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/l2Space.lean`, line 452 | `thm:orthonormal-basis-characterisation` | Mathlib |  |
| `HilbertBasis.hasSum_inner_mul_inner` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/l2Space.lean`, line 464 | `thm:orthonormal-basis-characterisation` | Mathlib |  |
| `HilbertBasis.hasSum_norm_inner_sq` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/l2Space.lean`, line 480 | `thm:orthonormal-basis-characterisation`, `thm:orthonormal-sets` | Mathlib |  |
| `HilbertBasis.hasSum_orthogonalProjectionOnto` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/l2Space.lean`, line 562 | `thm:orthonormal-sets` | Mathlib |  |
| `HilbertBasis.hasSum_repr` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/l2Space.lean`, line 448 | `thm:orthonormal-basis-characterisation` | Mathlib |  |
| `HilbertBasis.hasSum_repr_symm` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/l2Space.lean`, line 431 | `thm:orthonormal-sets` | Mathlib |  |
| `HilbertBasis.mk` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/l2Space.lean`, line 586 | `cor:separable-orthonormal-basis`, `def:orthonormal-basis`, `thm:orthonormal-basis-characterisation`, `thm:orthonormal-sets` | Mathlib |  |
| `HilbertBasis.mkOfOrthogonalEqBot` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/l2Space.lean`, line 602 | `thm:orthonormal-basis-characterisation` | Mathlib |  |
| `HilbertBasis.reindex` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/l2Space.lean`, line 653 | `prop:hilbert-dimension` | Mathlib |  |
| `HilbertBasis.repr_apply_apply` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/l2Space.lean`, line 416 | `thm:orthonormal-basis-characterisation`, `thm:orthonormal-sets` | Mathlib |  |
| `HilbertBasis.toSchauderBasis` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/l2Space.lean`, line 556 | `thm:orthonormal-basis-characterisation` | Mathlib |  |
| `HilbertBasis.toUnconditionalSchauderBasis` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/l2Space.lean`, line 543 | `thm:orthonormal-basis-characterisation` | Mathlib |  |
| `HilbertSpace` | Mathlib | structure | `Mathlib/Analysis/InnerProductSpace/Defs.lean`, line 607 | `def:hilbert-space` | Mathlib |  |
| `Homeomorph.inv` | Mathlib | def | `Mathlib/Topology/Algebra/Group/ContinuousInv.lean`, line 182 | `prop:translations` | Mathlib |  |
| `Homeomorph.mulLeft` | Mathlib | def | `Mathlib/Topology/Algebra/Group/Basic.lean`, line 54 | `prop:translations` | Mathlib |  |
| `Homeomorph.mulRight` | Mathlib | def | `Mathlib/Topology/Algebra/Group/Basic.lean`, line 88 | `prop:translations` | Mathlib |  |
| `InnerProductSpace` | Mathlib | class | `Mathlib/Analysis/InnerProductSpace/Defs.lean`, line 113 | `def:hilbert-space` | Mathlib |  |
| `InnerProductSpace.Core` | Mathlib | structure | `Mathlib/Analysis/InnerProductSpace/Defs.lean`, line 158 | `def:hilbert-space` | Mathlib |  |
| `InnerProductSpace.Core.inner_mul_inner_self_le` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Defs.lean`, line 358 | `prop:cauchy-schwarz` | Mathlib |  |
| `InnerProductSpace.Core.toNormedAddCommGroup` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/Defs.lean`, line 476 | `prop:inner-product-norm` | Mathlib |  |
| `InnerProductSpace.Core.toNormedSpace` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/Defs.lean`, line 423 | `prop:inner-product-norm` | Mathlib |  |
| `InnerProductSpace.Core.toSeminormedAddCommGroup` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/Defs.lean`, line 403 | `prop:inner-product-norm` | Mathlib |  |
| `InnerProductSpace.adjoint_rankOne` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 331 | `prop:rank-one-operators` | Mathlib |  |
| `InnerProductSpace.comp_rankOne` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/LinearMap.lean`, line 327 | `prop:rank-one-operators` | Mathlib |  |
| `InnerProductSpace.continuousLinearMapOfBilin` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/Dual.lean`, line 193 | `prop:bounded-sesquilinear-forms` | Mathlib |  |
| `InnerProductSpace.continuousLinearMapOfBilin_apply` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Dual.lean`, line 205 | `prop:bounded-sesquilinear-forms` | Mathlib |  |
| `InnerProductSpace.gramSchmidt` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/GramSchmidtOrtho.lean`, line 51 | `thm:gram-schmidt` | Mathlib |  |
| `InnerProductSpace.gramSchmidtNormed_orthonormal` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/GramSchmidtOrtho.lean`, line 259 | `thm:gram-schmidt` | Mathlib |  |
| `InnerProductSpace.gramSchmidtNormed_orthonormal'` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/GramSchmidtOrtho.lean`, line 273 | `cor:separable-orthonormal-basis`, `thm:gram-schmidt` | Mathlib |  |
| `InnerProductSpace.gramSchmidt_def''` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/GramSchmidtOrtho.lean`, line 65 | `thm:gram-schmidt` | Mathlib |  |
| `InnerProductSpace.gramSchmidt_ne_zero` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/GramSchmidtOrtho.lean`, line 208 | `thm:gram-schmidt` | Mathlib |  |
| `InnerProductSpace.gramSchmidt_of_orthogonal` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/GramSchmidtOrtho.lean`, line 167 | `thm:gram-schmidt` | Mathlib |  |
| `InnerProductSpace.gramSchmidt_orthogonal` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/GramSchmidtOrtho.lean`, line 80 | `thm:gram-schmidt` | Mathlib |  |
| `InnerProductSpace.inner_left_rankOne_apply` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/LinearMap.lean`, line 343 | `prop:rank-one-operators` | Mathlib |  |
| `InnerProductSpace.isIdempotentElem_rankOne_self_iff` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/LinearMap.lean`, line 362 | `prop:rank-one-operators` | Mathlib |  |
| `InnerProductSpace.isPositive_rankOne_self` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Positive.lean`, line 571 | `prop:hilbert-positive-operators` | Mathlib |  |
| `InnerProductSpace.isStarProjection_rankOne_self` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 485 | `prop:projections` | Mathlib |  |
| `InnerProductSpace.isSymmetric_rankOne_self` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Symmetric.lean`, line 227 | `prop:rank-one-operators` | Mathlib |  |
| `InnerProductSpace.norm_rankOne` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/LinearMap.lean`, line 312 | `prop:rank-one-operators` | Mathlib |  |
| `InnerProductSpace.ofCore` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/Defs.lean`, line 575 | `prop:inner-product-norm` | Mathlib |  |
| `InnerProductSpace.ofNorm` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/OfNorm.lean`, line 206 | `thm:jordan-von-neumann` | Mathlib |  |
| `InnerProductSpace.rankOne` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/LinearMap.lean`, line 302 | `def:rank-one-kernel`, `def:rank-one-operator` | Mathlib |  |
| `InnerProductSpace.rankOne_comp` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 335 | `prop:rank-one-operators` | Mathlib |  |
| `InnerProductSpace.rankOne_comp_rankOne` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/LinearMap.lean`, line 339 | `prop:rank-one-operators` | Mathlib |  |
| `InnerProductSpace.rankOne_eq_zero` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/LinearMap.lean`, line 355 | `prop:rank-one-operators` | Mathlib |  |
| `InnerProductSpace.rclikeToReal` | Mathlib | abbrev | `Mathlib/Analysis/InnerProductSpace/Basic.lean`, line 972 | `ex:uniformly-convex-spaces` | Mathlib |  |
| `InnerProductSpace.span_gramSchmidt` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/GramSchmidtOrtho.lean`, line 160 | `cor:separable-orthonormal-basis`, `thm:gram-schmidt` | Mathlib |  |
| `InnerProductSpace.span_gramSchmidtNormed` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/GramSchmidtOrtho.lean`, line 282 | `thm:gram-schmidt` | Mathlib |  |
| `InnerProductSpace.span_gramSchmidtNormed_range` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/GramSchmidtOrtho.lean`, line 294 | `cor:separable-orthonormal-basis` | Mathlib |  |
| `InnerProductSpace.span_gramSchmidt_Iic` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/GramSchmidtOrtho.lean`, line 147 | `thm:gram-schmidt` | Mathlib |  |
| `InnerProductSpace.toDual` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/Dual.lean`, line 136 | `prop:banach-hilbert-adjoint`, `thm:lax-milgram`, `thm:riesz-frechet` | Mathlib |  |
| `InnerProductSpace.toDualMap` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/Dual.lean`, line 67 | `thm:riesz-frechet` | Mathlib |  |
| `InnerProductSpace.toDual_apply_apply` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Dual.lean`, line 175 | `thm:riesz-frechet` | Mathlib |  |
| `InnerProductSpace.toDual_symm_apply` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Dual.lean`, line 178 | `thm:riesz-frechet` | Mathlib |  |
| `InnerProductSpace.toUniformConvexSpace` | Mathlib | instance | `Mathlib/Analysis/InnerProductSpace/Convex.lean`, line 35 | `ex:uniformly-convex-spaces` | Mathlib |  |
| `InnerProductSpace.trace_rankOne` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Trace.lean`, line 51 | `cor:spectral-invariants` | Mathlib |  |
| `InnerProductSpace.unique_continuousLinearMapOfBilin` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Dual.lean`, line 208 | `prop:bounded-sesquilinear-forms` | Mathlib |  |
| `InnerProductSpaceable.to_uniformConvexSpace` | Mathlib | instance | `Mathlib/Analysis/InnerProductSpace/OfNorm.lean`, line 235 | `ex:uniformly-convex-spaces` | Mathlib |  |
| `IsClosed.completeSpace_coe` | Mathlib | instance | `Mathlib/Topology/UniformSpace/UniformEmbedding.lean`, line 323 | `ex:hilbert-spaces` | Mathlib |  |
| `IsClosed.exists_nat_bool_injection_of_not_countable` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/Perfect.lean`, line 136 | `cor:uncountable-polish` | Mathlib |  |
| `IsClosed.isClopenable` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/Polish.lean`, line 339 | `lem:join-polish-topologies`, `prop:clopenable` | Mathlib |  |
| `IsClosed.isGδ` | Mathlib | theorem | `Mathlib/Topology/Separation/GDelta.lean`, line 107 | `prop:closed-gdelta` | Mathlib |  |
| `IsClosed.isNowhereDense_iff` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 241 | `prop:nowhere-dense` | Mathlib |  |
| `IsClosed.locallyCompactSpace` | Mathlib | theorem | `Mathlib/Topology/Compactness/LocallyCompact.lean`, line 235 | `prop:locally-compact-permanence` | Mathlib |  |
| `IsClosed.mul_left_of_isCompact` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Pointwise.lean`, line 233 | `prop:compact-sets-in-groups` | Mathlib |  |
| `IsClosed.mul_right_of_isCompact` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Pointwise.lean`, line 237 | `prop:compact-sets-in-groups` | Mathlib |  |
| `IsClosed.polishSpace` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/Polish.lean`, line 100 | `prop:polish-operations` | Mathlib |  |
| `IsClosed.submodule_topologicalClosure_eq` | Mathlib | theorem | `Mathlib/Topology/Algebra/Module/Basic.lean`, line 201 | `prop:closure`, `prop:symmetric-operators` | Mathlib |  |
| `IsCoercive` | Mathlib | def | `Mathlib/Analysis/Normed/Operator/NormedSpace.lean`, line 339 | `thm:lax-milgram` | Mathlib |  |
| `IsCoercive.continuousLinearEquivOfBilin` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/LaxMilgram.lean`, line 105 | `thm:lax-milgram` | Mathlib |  |
| `IsCoercive.continuousLinearEquivOfBilin_apply` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/LaxMilgram.lean`, line 109 | `thm:lax-milgram` | Mathlib |  |
| `IsCoercive.unique_continuousLinearEquivOfBilin` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/LaxMilgram.lean`, line 113 | `thm:lax-milgram` | Mathlib |  |
| `IsCompact.exists_finite_cover_smul` | Mathlib | theorem | `Mathlib/Dynamics/Minimal.lean`, line 80 | `prop:minimal-action` | Mathlib |  |
| `IsCompact.locallyCompactSpace_of_mem_nhds_of_group` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Pointwise.lean`, line 480 | `prop:one-compact-neighbourhood` | Mathlib |  |
| `IsCompact.mul` | Mathlib | theorem | `Mathlib/Topology/Algebra/Monoid.lean`, line 672 | `prop:compact-sets-in-groups` | Mathlib |  |
| `IsCoveringMap` | Mathlib | def | `Mathlib/Topology/Covering/Basic.lean`, line 290 | `def:covering-map` | Mathlib |  |
| `IsDenseInducing.extend_Z_bilin` | Mathlib | theorem | `Mathlib/Topology/Algebra/IsUniformGroup/Basic.lean`, line 551 | `thm:bilinear-extension` | Mathlib |  |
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
| `IsHilbertSum.linearIsometryEquiv` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/l2Space.lean`, line 297 | `prop:orthogonal-family` | Mathlib |  |
| `IsHilbertSum.mkInternal` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/l2Space.lean`, line 287 | `prop:orthogonal-family` | Mathlib |  |
| `IsLeftUniformGroup` | Mathlib | class | `Mathlib/Topology/Algebra/IsUniformGroup/Defs.lean`, line 104 | `def:group-uniformities` | Mathlib |  |
| `IsLeftUniformGroup.completeSpace_of_weaklyLocallyCompactSpace` | Mathlib | theorem | `Mathlib/Topology/Algebra/IsUniformGroup/Basic.lean`, line 91 | `prop:locally-compact-complete` | Mathlib |  |
| `IsMeagre` | Mathlib | def | `Mathlib/Topology/GDelta/Basic.lean`, line 293 | `def:baire-property` | Mathlib |  |
| `IsMeagre.baireMeasurableSet` | Mathlib | theorem | `Mathlib/Topology/Baire/BaireMeasurable.lean`, line 111 | `prop:baire-property` | Mathlib |  |
| `IsMeagre.empty` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 296 | `prop:meagre` | Mathlib |  |
| `IsMeagre.image_val` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 381 | `prop:meagre` | Mathlib |  |
| `IsMeagre.mono` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 302 | `prop:meagre` | Mathlib |  |
| `IsMeagre.preimage_of_isOpenMap` | Mathlib | theorem | `Mathlib/Topology/Baire/BaireMeasurable.lean`, line 196 | `prop:meagre` | Mathlib |  |
| `IsMeagre.union` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 310 | `prop:meagre` | Mathlib |  |
| `IsNowhereDense` | Mathlib | def | `Mathlib/Topology/GDelta/Basic.lean`, line 204 | `def:nowhere-dense` | Mathlib |  |
| `IsNowhereDense.biUnion` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 225 | `prop:nowhere-dense` | Mathlib |  |
| `IsNowhereDense.closure` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 246 | `prop:nowhere-dense` | Mathlib |  |
| `IsNowhereDense.iUnion` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 235 | `prop:nowhere-dense` | Mathlib |  |
| `IsNowhereDense.image_val` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 287 | `prop:nowhere-dense` | Mathlib |  |
| `IsNowhereDense.isMeagre` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 356 | `prop:meagre` | Mathlib |  |
| `IsNowhereDense.mono` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 213 | `prop:nowhere-dense` | Mathlib |  |
| `IsNowhereDense.subset_of_closed_isNowhereDense` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 251 | `prop:nowhere-dense` | Mathlib |  |
| `IsNowhereDense.union` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 217 | `prop:nowhere-dense` | Mathlib |  |
| `IsOpen.baireMeasurableSet` | Mathlib | theorem | `Mathlib/Topology/Baire/BaireMeasurable.lean`, line 103 | `prop:baire-property` | Mathlib |  |
| `IsOpen.baireSpace` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 127 | `prop:baire-subspaces` | Mathlib |  |
| `IsOpen.dense_of_preimage_smul_invariant` | Mathlib | theorem | `Mathlib/Dynamics/Transitive.lean`, line 96 | `prop:topologically-transitive` | Mathlib |  |
| `IsOpen.exists_smul_mem` | Mathlib | theorem | `Mathlib/Dynamics/Minimal.lean`, line 63 | `prop:minimal-action` | Mathlib |  |
| `IsOpen.iUnion_preimage_smul` | Mathlib | theorem | `Mathlib/Dynamics/Minimal.lean`, line 68 | `prop:minimal-action` | Mathlib |  |
| `IsOpen.iUnion_smul` | Mathlib | theorem | `Mathlib/Dynamics/Minimal.lean`, line 73 | `prop:minimal-action` | Mathlib |  |
| `IsOpen.isClopenable` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/Polish.lean`, line 364 | `prop:clopenable` | Mathlib |  |
| `IsOpen.isGδ` | Mathlib | theorem | `Mathlib/Topology/GDelta/Basic.lean`, line 69 | `prop:gdelta-operations` | Mathlib |  |
| `IsOpen.mul_left` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Pointwise.lean`, line 98 | `prop:translations` | Mathlib |  |
| `IsOpen.mul_right` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Pointwise.lean`, line 124 | `prop:translations` | Mathlib |  |
| `IsOpen.perfect_closure` | Mathlib | theorem | `Mathlib/Topology/Perfect.lean`, line 142 | `prop:perfect-space` | Mathlib |  |
| `IsOpen.polishSpace` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/Polish.lean`, line 321 | `thm:gdelta-polish` | Mathlib |  |
| `IsOpen.preperfect` | Mathlib | theorem | `Mathlib/Topology/Perfect.lean`, line 135 | `prop:perfect-space` | Mathlib |  |
| `IsOpenQuotientMap.baireSpace` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 131 | `prop:baire-subspaces` | Mathlib |  |
| `IsOpenQuotientMap.isQuotientMap` | Mathlib | theorem | `Mathlib/Topology/Maps/OpenQuotient.lean`, line 38 | `prop:quotient-homomorphisms-open` | Mathlib |  |
| `IsOpenQuotientMap.weaklyLocallyCompactSpace` | Mathlib | theorem | `Mathlib/Topology/Compactness/LocallyCompact.lean`, line 53 | `prop:properly-discontinuous-quotient` | Mathlib |  |
| `IsOpenUnits` | Mathlib | class | `Mathlib/Topology/Algebra/IsOpenUnits.lean`, line 41 | `def:gelfand-ring` | Mathlib |  |
| `IsOpenUnits.of_isAdic` | Mathlib | lemma | `Mathlib/Topology/Algebra/IsOpenUnits.lean`, line 65 | `prop:adic-open-units` | Mathlib |  |
| `IsPreconnected.preperfect_of_nontrivial` | Mathlib | lemma | `Mathlib/Topology/Perfect.lean`, line 192 | `prop:perfect-space` | Mathlib |  |
| `IsProperMap` | Mathlib | structure | `Mathlib/Topology/Maps/Proper/Basic.lean`, line 77 | `def:proper-action` | Mathlib |  |
| `IsProperMap.universally_closed` | Mathlib | theorem | `Mathlib/Topology/Maps/Proper/Basic.lean`, line 345 | `def:proper-action` | Mathlib |  |
| `IsQuotientCoveringMap.isCoveringMap` | Mathlib | lemma | `Mathlib/Topology/Covering/Quotient.lean`, line 226 | `prop:discrete-subgroup-covering`, `thm:properly-discontinuous-covering` | Mathlib |  |
| `IsRightUniformGroup` | Mathlib | class | `Mathlib/Topology/Algebra/IsUniformGroup/Defs.lean`, line 81 | `def:group-uniformities` | Mathlib |  |
| `IsRightUniformGroup.completeSpace_of_weaklyLocallyCompactSpace` | Mathlib | theorem | `Mathlib/Topology/Algebra/IsUniformGroup/Basic.lean`, line 114 | `prop:locally-compact-complete` | Mathlib |  |
| `IsSelfAdjoint` | Mathlib | def | `Mathlib/Algebra/Star/SelfAdjoint.lean`, line 54 | `def:self-adjoint-operator`, `def:unbounded-self-adjoint` | Mathlib |  |
| `IsSelfAdjoint.adjoint_conj` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 378 | `prop:self-adjoint-symmetric` | Mathlib |  |
| `IsSelfAdjoint.conj_adjoint` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 371 | `prop:self-adjoint-symmetric` | Mathlib |  |
| `IsSelfAdjoint.dense_domain` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/LinearPMap.lean`, line 240 | `def:unbounded-self-adjoint`, `prop:self-adjoint-closed` | Mathlib |  |
| `IsSelfAdjoint.hasEigenvector_of_isMaxOn` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Rayleigh.lean`, line 278 | `thm:rayleigh-quotient` | Mathlib |  |
| `IsSelfAdjoint.hasEigenvector_of_isMinOn` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Rayleigh.lean`, line 297 | `thm:rayleigh-quotient` | Mathlib |  |
| `IsSelfAdjoint.isClosed` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/LinearPMap.lean`, line 339 | `prop:self-adjoint-closed` | Mathlib |  |
| `IsSelfAdjoint.mem_spectrum_eq_re` | Mathlib | theorem | `Mathlib/Analysis/CStarAlgebra/Spectrum.lean`, line 178 | `prop:positive-spectrum` | Mathlib |  |
| `IsSemisimpleRing` | Mathlib | abbrev | `Mathlib/RingTheory/SimpleModule/Basic.lean`, line 79 | `def:semisimple-ring` | Mathlib |  |
| `IsSemisimpleRing.exists_algEquiv_pi_matrix_divisionRing` | Mathlib | theorem | `Mathlib/RingTheory/SimpleModule/WedderburnArtin.lean`, line 197 | `thm:wedderburn-artin` | Mathlib |  |
| `IsSemisimpleRing.exists_ringEquiv_pi_matrix_divisionRing` | Mathlib | theorem | `Mathlib/RingTheory/SimpleModule/WedderburnArtin.lean`, line 229 | `thm:wedderburn-artin` | Mathlib |  |
| `IsStarNormal` | Mathlib | class | `Mathlib/Algebra/Star/SelfAdjoint.lean`, line 59 | `def:self-adjoint-operator` | Mathlib |  |
| `IsStarProjection` | Mathlib | structure | `Mathlib/Algebra/Star/StarProjection.lean`, line 29 | `def:self-adjoint-operator` | Mathlib |  |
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
| `LinearIsometry` | Mathlib | structure | `Mathlib/Analysis/Normed/Operator/LinearIsometry.lean`, line 47 | `def:self-adjoint-operator` | Mathlib |  |
| `LinearIsometry.inner_map_map` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/LinearMap.lean`, line 111 | `prop:orthogonal-family`, `prop:polarization` | Mathlib |  |
| `LinearIsometryEquiv` | Mathlib | structure | `Mathlib/Analysis/Normed/Operator/LinearIsometry.lean`, line 438 | `def:self-adjoint-operator` | Mathlib |  |
| `LinearIsometryEquiv.adjoint_eq_symm` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 862 | `prop:isometries-unitaries` | Mathlib |  |
| `LinearIsometryEquiv.conjStarAlgEquiv` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 905 | `prop:unitary-conjugation` | Mathlib |  |
| `LinearIsometryEquiv.conjStarAlgEquiv_apply` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 915 | `prop:unitary-conjugation` | Mathlib |  |
| `LinearIsometryEquiv.conjStarAlgEquiv_ext_iff` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 928 | `prop:unitary-conjugation` | Mathlib |  |
| `LinearIsometryEquiv.inner_map_map` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/LinearMap.lean`, line 116 | `prop:orthogonal-decomposition` | Mathlib |  |
| `LinearIsometryEquiv.symm_conjStarAlgEquiv_apply_apply` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 912 | `prop:unitary-conjugation` | Mathlib |  |
| `LinearMap.IsPositive` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/Positive.lean`, line 61 | `def:positive-operator` | Mathlib |  |
| `LinearMap.IsPositive.add` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Positive.lean`, line 126 | `prop:hilbert-positive-operators` | Mathlib |  |
| `LinearMap.IsPositive.isPositive_smul_iff` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Positive.lean`, line 150 | `prop:hilbert-positive-operators` | Mathlib |  |
| `LinearMap.IsPositive.nonneg_eigenvalues` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Positive.lean`, line 157 | `cor:spectral-invariants` | Mathlib |  |
| `LinearMap.IsPositive.smul_of_nonneg` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Positive.lean`, line 142 | `prop:hilbert-positive-operators` | Mathlib |  |
| `LinearMap.IsPositive.toLinearMap_symm` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Positive.lean`, line 562 | `prop:hilbert-positive-operators` | Mathlib |  |
| `LinearMap.IsPositive.trace_nonneg` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Positive.lean`, line 250 | `cor:spectral-invariants` | Mathlib |  |
| `LinearMap.IsSymmetric` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/Symmetric.lean`, line 58 | `def:self-adjoint-operator` | Mathlib |  |
| `LinearMap.IsSymmetric.apply_eigenvectorBasis` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Spectrum.lean`, line 318 | `thm:finite-dimensional-spectral-theorem` | Mathlib |  |
| `LinearMap.IsSymmetric.card_filter_eigenvalues_eq` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Spectrum.lean`, line 286 | `thm:finite-dimensional-spectral-theorem` | Mathlib |  |
| `LinearMap.IsSymmetric.charpoly_eq` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Spectrum.lean`, line 349 | `cor:spectral-invariants` | Mathlib |  |
| `LinearMap.IsSymmetric.conj_eigenvalue_eq_self` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Spectrum.lean`, line 93 | `prop:self-adjoint-eigenvalues` | Mathlib |  |
| `LinearMap.IsSymmetric.continuous` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Symmetric.lean`, line 255 | `thm:hellinger-toeplitz` | Mathlib |  |
| `LinearMap.IsSymmetric.det_eq_prod_eigenvalues` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Spectrum.lean`, line 383 | `cor:spectral-invariants` | Mathlib |  |
| `LinearMap.IsSymmetric.diagonalization_apply_self_apply` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Spectrum.lean`, line 191 | `thm:finite-dimensional-spectral-theorem` | Mathlib |  |
| `LinearMap.IsSymmetric.directSum_isInternal_of_pairwise_commute` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/JointEigenspace.lean`, line 136 | `thm:simultaneous-diagonalisation` | Mathlib |  |
| `LinearMap.IsSymmetric.direct_sum_isInternal` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Spectrum.lean`, line 168 | `thm:finite-dimensional-spectral-theorem` | Mathlib |  |
| `LinearMap.IsSymmetric.eigenvalues` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/Spectrum.lean`, line 276 | `thm:finite-dimensional-spectral-theorem` | Mathlib |  |
| `LinearMap.IsSymmetric.eigenvalues_antitone` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Spectrum.lean`, line 308 | `thm:finite-dimensional-spectral-theorem` | Mathlib |  |
| `LinearMap.IsSymmetric.eigenvectorBasis` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/Spectrum.lean`, line 296 | `thm:finite-dimensional-spectral-theorem` | Mathlib |  |
| `LinearMap.IsSymmetric.eigenvectorBasis_apply_self_apply` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Spectrum.lean`, line 325 | `thm:finite-dimensional-spectral-theorem` | Mathlib |  |
| `LinearMap.IsSymmetric.exists_eigenvalues_eq` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Spectrum.lean`, line 280 | `thm:finite-dimensional-spectral-theorem` | Mathlib |  |
| `LinearMap.IsSymmetric.hasEigenvalue_eigenvalues` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Spectrum.lean`, line 313 | `thm:finite-dimensional-spectral-theorem` | Mathlib |  |
| `LinearMap.IsSymmetric.hasEigenvalue_iInf_of_finiteDimensional` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Rayleigh.lean`, line 346 | `thm:rayleigh-quotient` | Mathlib |  |
| `LinearMap.IsSymmetric.hasEigenvalue_iSup_of_finiteDimensional` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Rayleigh.lean`, line 327 | `thm:rayleigh-quotient` | Mathlib |  |
| `LinearMap.IsSymmetric.iSup_iInf_eq_top_of_commute` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/JointEigenspace.lean`, line 121 | `thm:simultaneous-diagonalisation` | Mathlib |  |
| `LinearMap.IsSymmetric.inner_map_polarization` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Symmetric.lean`, line 199 | `prop:quadratic-form` | Mathlib |  |
| `LinearMap.IsSymmetric.inner_map_self_eq_zero` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Symmetric.lean`, line 272 | `prop:quadratic-form` | Mathlib |  |
| `LinearMap.IsSymmetric.invariant_orthogonalComplement_eigenspace` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Spectrum.lean`, line 86 | `prop:self-adjoint-eigenvalues` | Mathlib |  |
| `LinearMap.IsSymmetric.isFinitelySemisimple` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Semisimple.lean`, line 37 | `prop:invariant-subspaces` | Mathlib |  |
| `LinearMap.IsSymmetric.orthogonalComplement_iSup_eigenspaces` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Spectrum.lean`, line 124 | `prop:self-adjoint-eigenvalues` | Mathlib |  |
| `LinearMap.IsSymmetric.orthogonalComplement_iSup_eigenspaces_eq_bot` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Spectrum.lean`, line 137 | `thm:finite-dimensional-spectral-theorem` | Mathlib |  |
| `LinearMap.IsSymmetric.orthogonalComplement_iSup_eigenspaces_invariant` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Spectrum.lean`, line 117 | `prop:self-adjoint-eigenvalues` | Mathlib |  |
| `LinearMap.IsSymmetric.orthogonalComplement_mem_invtSubmodule` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Semisimple.lean`, line 32 | `prop:invariant-subspaces` | Mathlib |  |
| `LinearMap.IsSymmetric.orthogonalFamily_eigenspaces` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Spectrum.lean`, line 100 | `prop:self-adjoint-eigenvalues`, `thm:finite-dimensional-spectral-theorem` | Mathlib |  |
| `LinearMap.IsSymmetric.orthogonalFamily_iInf_eigenspaces` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/JointEigenspace.lean`, line 72 | `thm:simultaneous-diagonalisation` | Mathlib |  |
| `LinearMap.IsSymmetric.toMatrix_eigenvectorBasis` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Spectrum.lean`, line 341 | `thm:finite-dimensional-spectral-theorem` | Mathlib |  |
| `LinearMap.IsSymmetric.toSelfAdjoint` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 531 | `thm:hellinger-toeplitz` | Mathlib |  |
| `LinearMap.IsSymmetric.trace_eq_sum_eigenvalues` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Trace.lean`, line 40 | `cor:spectral-invariants` | Mathlib |  |
| `LinearMap.IsSymmetricProjection.sub_of_range_le_range` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Symmetric.lean`, line 358 | `prop:projections` | Mathlib |  |
| `LinearMap.adjoint` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 549 | `prop:adjoint-finite-dimensional` | Mathlib |  |
| `LinearMap.adjoint_toContinuousLinearMap` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 565 | `prop:adjoint-finite-dimensional` | Mathlib |  |
| `LinearMap.card_support_singularValues` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/SingularValues.lean`, line 174 | `prop:singular-values` | Mathlib |  |
| `LinearMap.continuous_of_isClosed_graph` | Mathlib | theorem | `Mathlib/Analysis/Normed/Operator/Banach.lean`, line 544 | `thm:closed-graph` | Mathlib |  |
| `LinearMap.eq_adjoint_iff` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 615 | `prop:adjoint-finite-dimensional` | Mathlib |  |
| `LinearMap.finrank_range_adjoint` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 680 | `prop:adjoint-finite-dimensional` | Mathlib |  |
| `LinearMap.hasEigenvalue_adjoint_comp_self_sq_singularValues` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/SingularValues.lean`, line 137 | `prop:singular-values` | Mathlib |  |
| `LinearMap.injective_iff_forall_lt_finrank_singularValues_pos` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/SingularValues.lean`, line 156 | `prop:singular-values` | Mathlib |  |
| `LinearMap.instIsOrderedModule` | Mathlib | instance | `Mathlib/Analysis/InnerProductSpace/Positive.lean`, line 188 | `prop:hilbert-positive-operators` | Mathlib |  |
| `LinearMap.instLoewnerPartialOrder` | Mathlib | instance | `Mathlib/Analysis/InnerProductSpace/Positive.lean`, line 168 | `def:positive-operator`, `prop:hilbert-positive-operators` | Mathlib |  |
| `LinearMap.isPositive_iff` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Positive.lean`, line 92 | `def:positive-operator` | Mathlib |  |
| `LinearMap.isPositive_iff_complex` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Positive.lean`, line 79 | `prop:hilbert-positive-operators` | Mathlib |  |
| `LinearMap.isPositive_one` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Positive.lean`, line 109 | `prop:hilbert-positive-operators` | Mathlib |  |
| `LinearMap.isPositive_zero` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Positive.lean`, line 106 | `prop:hilbert-positive-operators` | Mathlib |  |
| `LinearMap.isSymmetricProjection_iff_eq_coe_starProjection_range` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Projection/Basic.lean`, line 684 | `prop:orthogonal-projection` | Mathlib |  |
| `LinearMap.isSymmetric_iff_inner_map_self_real` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Symmetric.lean`, line 179 | `prop:quadratic-form` | Mathlib |  |
| `LinearMap.le_def` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Positive.lean`, line 181 | `def:positive-operator`, `prop:hilbert-positive-operators` | Mathlib |  |
| `LinearMap.norm_map_iff_inner_map_map` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/LinearMap.lean`, line 151 | `prop:isometries-unitaries` | Mathlib |  |
| `LinearMap.orthogonal_ker` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 631 | `prop:adjoint-finite-dimensional` | Mathlib |  |
| `LinearMap.orthogonal_range` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 638 | `prop:adjoint-finite-dimensional` | Mathlib |  |
| `LinearMap.range_adjoint_comp_self` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 671 | `prop:adjoint-finite-dimensional` | Mathlib |  |
| `LinearMap.range_self_comp_adjoint` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 676 | `prop:adjoint-finite-dimensional` | Mathlib |  |
| `LinearMap.singularValues` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/SingularValues.lean`, line 95 | `def:singular-values` | Mathlib |  |
| `LinearMap.singularValues_antitone` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/SingularValues.lean`, line 142 | `prop:singular-values` | Mathlib |  |
| `LinearMap.singularValues_eq_zero_iff` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/SingularValues.lean`, line 217 | `prop:singular-values` | Mathlib |  |
| `LinearMap.singularValues_nonneg` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/SingularValues.lean`, line 101 | `prop:singular-values` | Mathlib |  |
| `LinearMap.singularValues_pos_iff_lt_finrank_range` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/SingularValues.lean`, line 197 | `prop:singular-values` | Mathlib |  |
| `LinearMap.tendsto_birkhoffAverage_of_ker_subset_closure` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/MeanErgodic.lean`, line 47 | `lem:mean-ergodic-normed` | Mathlib |  |
| `LinearMap.toContinuousLinearMap` | Mathlib | def | `Mathlib/Topology/Algebra/Module/FiniteDimension.lean`, line 311 | `prop:adjoint-finite-dimensional` | Mathlib |  |
| `LinearMap.toMatrixOrthonormal` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 1034 | `prop:adjoint-finite-dimensional` | Mathlib |  |
| `LinearMap.toMatrixOrthonormal_apply_apply` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 1039 | `prop:adjoint-finite-dimensional` | Mathlib |  |
| `LinearMap.toMatrix_adjoint` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 1027 | `prop:adjoint-finite-dimensional` | Mathlib |  |
| `LinearMap.toPMap` | Mathlib | def | `Mathlib/LinearAlgebra/LinearPMap.lean`, line 708 | `def:partially-defined-operator` | Mathlib |  |
| `LinearMap.trace_eq_sum_inner` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Trace.lean`, line 28 | `cor:spectral-invariants` | Mathlib |  |
| `LinearPMap` | Mathlib | structure | `Mathlib/LinearAlgebra/LinearPMap.lean`, line 40 | `def:partially-defined-operator` | Mathlib |  |
| `LinearPMap.HasCore` | Mathlib | structure | `Mathlib/Topology/Algebra/Module/LinearPMap.lean`, line 141 | `def:core` | Mathlib |  |
| `LinearPMap.IsClosable` | Mathlib | def | `Mathlib/Topology/Algebra/Module/LinearPMap.lean`, line 66 | `def:closed-operator` | Mathlib |  |
| `LinearPMap.IsClosable.closureIsClosable` | Mathlib | theorem | `Mathlib/Topology/Algebra/Module/LinearPMap.lean`, line 129 | `prop:closure` | Mathlib |  |
| `LinearPMap.IsClosable.closure_isClosed` | Mathlib | theorem | `Mathlib/Topology/Algebra/Module/LinearPMap.lean`, line 124 | `prop:closure` | Mathlib |  |
| `LinearPMap.IsClosable.closure_mono` | Mathlib | theorem | `Mathlib/Topology/Algebra/Module/LinearPMap.lean`, line 116 | `prop:closure`, `prop:symmetric-operators` | Mathlib |  |
| `LinearPMap.IsClosable.existsUnique` | Mathlib | theorem | `Mathlib/Topology/Algebra/Module/LinearPMap.lean`, line 85 | `def:closed-operator` | Mathlib |  |
| `LinearPMap.IsClosable.graph_closure_eq_closure_graph` | Mathlib | theorem | `Mathlib/Topology/Algebra/Module/LinearPMap.lean`, line 103 | `def:closed-operator`, `prop:closure`, `prop:symmetric-operators` | Mathlib |  |
| `LinearPMap.IsClosable.leIsClosable` | Mathlib | theorem | `Mathlib/Topology/Algebra/Module/LinearPMap.lean`, line 74 | `prop:closure` | Mathlib |  |
| `LinearPMap.IsClosed` | Mathlib | def | `Mathlib/Topology/Algebra/Module/LinearPMap.lean`, line 59 | `def:closed-operator` | Mathlib |  |
| `LinearPMap.IsClosed.isClosable` | Mathlib | theorem | `Mathlib/Topology/Algebra/Module/LinearPMap.lean`, line 70 | `prop:closure`, `prop:symmetric-operators` | Mathlib |  |
| `LinearPMap.IsFormalAdjoint` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/LinearPMap.lean`, line 72 | `def:formal-adjoint`, `def:unbounded-self-adjoint` | Mathlib |  |
| `LinearPMap.IsFormalAdjoint.le_adjoint` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/LinearPMap.lean`, line 193 | `prop:symmetric-operators`, `prop:unbounded-adjoint` | Mathlib |  |
| `LinearPMap.IsFormalAdjoint.symm` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/LinearPMap.lean`, line 78 | `def:formal-adjoint`, `prop:unbounded-adjoint` | Mathlib |  |
| `LinearPMap.adjoint` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/LinearPMap.lean`, line 150 | `def:unbounded-adjoint` | Mathlib |  |
| `LinearPMap.adjointDomain` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/LinearPMap.lean`, line 88 | `def:unbounded-adjoint` | Mathlib |  |
| `LinearPMap.adjoint_apply_eq` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/LinearPMap.lean`, line 182 | `def:unbounded-adjoint`, `prop:unbounded-adjoint` | Mathlib |  |
| `LinearPMap.adjoint_apply_of_dense` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/LinearPMap.lean`, line 176 | `def:unbounded-adjoint` | Mathlib |  |
| `LinearPMap.adjoint_apply_of_not_dense` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/LinearPMap.lean`, line 171 | `def:unbounded-adjoint` | Mathlib |  |
| `LinearPMap.adjoint_graph_eq_graph_adjoint` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/LinearPMap.lean`, line 291 | `thm:unbounded-adjoint-closed` | Mathlib |  |
| `LinearPMap.adjoint_isClosed` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/LinearPMap.lean`, line 331 | `prop:symmetric-operators`, `thm:unbounded-adjoint-closed` | Mathlib |  |
| `LinearPMap.adjoint_isFormalAdjoint` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/LinearPMap.lean`, line 188 | `prop:symmetric-operators`, `prop:unbounded-adjoint` | Mathlib |  |
| `LinearPMap.closure` | Mathlib | def | `Mathlib/Topology/Algebra/Module/LinearPMap.lean`, line 93 | `def:closed-operator` | Mathlib |  |
| `LinearPMap.closureHasCore` | Mathlib | theorem | `Mathlib/Topology/Algebra/Module/LinearPMap.lean`, line 152 | `prop:closure-core` | Mathlib |  |
| `LinearPMap.closure_def` | Mathlib | theorem | `Mathlib/Topology/Algebra/Module/LinearPMap.lean`, line 96 | `def:closed-operator` | Mathlib |  |
| `LinearPMap.closure_def'` | Mathlib | theorem | `Mathlib/Topology/Algebra/Module/LinearPMap.lean`, line 99 | `def:closed-operator` | Mathlib |  |
| `LinearPMap.closure_inverse_graph` | Mathlib | theorem | `Mathlib/Topology/Algebra/Module/LinearPMap.lean`, line 182 | `prop:inverse-closed` | Mathlib |  |
| `LinearPMap.domRestrict` | Mathlib | def | `Mathlib/LinearAlgebra/LinearPMap.lean`, line 767 | `def:partially-defined-operator` | Mathlib |  |
| `LinearPMap.domain_sup` | Mathlib | theorem | `Mathlib/LinearAlgebra/LinearPMap.lean`, line 348 | `prop:extension-order` | Mathlib |  |
| `LinearPMap.eqLocus` | Mathlib | def | `Mathlib/LinearAlgebra/LinearPMap.lean`, line 258 | `prop:extension-order` | Mathlib |  |
| `LinearPMap.eq_of_eq_graph` | Mathlib | theorem | `Mathlib/LinearAlgebra/LinearPMap.lean`, line 933 | `prop:closure`, `prop:partially-defined-graph`, `prop:symmetric-operators` | Mathlib |  |
| `LinearPMap.eq_of_le_of_domain_eq` | Mathlib | theorem | `Mathlib/LinearAlgebra/LinearPMap.lean`, line 252 | `prop:extension-order` | Mathlib |  |
| `LinearPMap.ext_iff` | Mathlib | theorem | `Mathlib/LinearAlgebra/LinearPMap.lean`, line 95 | `def:partially-defined-operator` | Mathlib |  |
| `LinearPMap.graph` | Mathlib | def | `Mathlib/LinearAlgebra/LinearPMap.lean`, line 792 | `def:partially-defined-operator` | Mathlib |  |
| `LinearPMap.graph_adjoint_toLinearPMap_eq_adjoint` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/LinearPMap.lean`, line 312 | `thm:unbounded-adjoint-closed` | Mathlib |  |
| `LinearPMap.graph_fst_eq_zero_snd` | Mathlib | theorem | `Mathlib/LinearAlgebra/LinearPMap.lean`, line 880 | `prop:closure`, `prop:partially-defined-graph` | Mathlib |  |
| `LinearPMap.graph_map_fst_eq_domain` | Mathlib | theorem | `Mathlib/LinearAlgebra/LinearPMap.lean`, line 807 | `prop:partially-defined-graph` | Mathlib |  |
| `LinearPMap.graph_map_snd_eq_range` | Mathlib | theorem | `Mathlib/LinearAlgebra/LinearPMap.lean`, line 818 | `prop:partially-defined-graph` | Mathlib |  |
| `LinearPMap.hasCore_def` | Mathlib | theorem | `Mathlib/Topology/Algebra/Module/LinearPMap.lean`, line 145 | `def:core` | Mathlib |  |
| `LinearPMap.instStar` | Mathlib | instance | `Mathlib/Analysis/InnerProductSpace/LinearPMap.lean`, line 228 | `def:unbounded-self-adjoint` | Mathlib |  |
| `LinearPMap.inverse` | Mathlib | def | `Mathlib/LinearAlgebra/LinearPMap.lean`, line 1056 | `def:partially-defined-inverse` | Mathlib |  |
| `LinearPMap.inverse_apply_eq` | Mathlib | theorem | `Mathlib/LinearAlgebra/LinearPMap.lean`, line 1090 | `def:partially-defined-inverse` | Mathlib |  |
| `LinearPMap.inverse_closed_iff` | Mathlib | theorem | `Mathlib/Topology/Algebra/Module/LinearPMap.lean`, line 173 | `prop:inverse-closed` | Mathlib |  |
| `LinearPMap.inverse_closure` | Mathlib | theorem | `Mathlib/Topology/Algebra/Module/LinearPMap.lean`, line 218 | `prop:inverse-closed` | Mathlib |  |
| `LinearPMap.inverse_domain` | Mathlib | theorem | `Mathlib/LinearAlgebra/LinearPMap.lean`, line 1061 | `def:partially-defined-inverse` | Mathlib |  |
| `LinearPMap.inverse_graph` | Mathlib | theorem | `Mathlib/LinearAlgebra/LinearPMap.lean`, line 1079 | `def:partially-defined-inverse` | Mathlib |  |
| `LinearPMap.inverse_isClosable_iff` | Mathlib | theorem | `Mathlib/Topology/Algebra/Module/LinearPMap.lean`, line 197 | `prop:inverse-closed` | Mathlib |  |
| `LinearPMap.inverse_range` | Mathlib | theorem | `Mathlib/LinearAlgebra/LinearPMap.lean`, line 1083 | `def:partially-defined-inverse` | Mathlib |  |
| `LinearPMap.isClosable_iff_exists_closed_extension` | Mathlib | theorem | `Mathlib/Topology/Algebra/Module/LinearPMap.lean`, line 132 | `prop:closure`, `prop:symmetric-operators` | Mathlib |  |
| `LinearPMap.isSelfAdjoint_def` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/LinearPMap.lean`, line 233 | `def:unbounded-self-adjoint`, `prop:symmetric-operators`, `prop:unbounded-adjoint-bounded` | Mathlib |  |
| `LinearPMap.ker` | Mathlib | def | `Mathlib/LinearAlgebra/LinearPMap.lean`, line 136 | `def:partially-defined-operator` | Mathlib |  |
| `LinearPMap.ker_eq_bot` | Mathlib | theorem | `Mathlib/LinearAlgebra/LinearPMap.lean`, line 143 | `def:partially-defined-operator` | Mathlib |  |
| `LinearPMap.le` | Mathlib | instance | `Mathlib/LinearAlgebra/LinearPMap.lean`, line 241 | `def:partially-defined-operator` | Mathlib |  |
| `LinearPMap.le_closure` | Mathlib | theorem | `Mathlib/Topology/Algebra/Module/LinearPMap.lean`, line 109 | `prop:closure` | Mathlib |  |
| `LinearPMap.le_graph_iff` | Mathlib | theorem | `Mathlib/LinearAlgebra/LinearPMap.lean`, line 930 | `prop:partially-defined-graph` | Mathlib |  |
| `LinearPMap.le_sSup` | Mathlib | theorem | `Mathlib/LinearAlgebra/LinearPMap.lean`, line 684 | `prop:extension-order` | Mathlib |  |
| `LinearPMap.left_le_sup` | Mathlib | theorem | `Mathlib/LinearAlgebra/LinearPMap.lean`, line 358 | `prop:extension-order` | Mathlib |  |
| `LinearPMap.mem_adjoint_domain_iff` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/LinearPMap.lean`, line 157 | `def:unbounded-adjoint`, `prop:unbounded-adjoint` | Mathlib |  |
| `LinearPMap.mem_adjoint_domain_of_exists` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/LinearPMap.lean`, line 162 | `prop:unbounded-adjoint` | Mathlib |  |
| `LinearPMap.mem_domain_sSup_iff` | Mathlib | theorem | `Mathlib/LinearAlgebra/LinearPMap.lean`, line 677 | `prop:extension-order` | Mathlib |  |
| `LinearPMap.mem_graph_iff` | Mathlib | theorem | `Mathlib/LinearAlgebra/LinearPMap.lean`, line 799 | `def:partially-defined-operator` | Mathlib |  |
| `LinearPMap.orderBot` | Mathlib | instance | `Mathlib/LinearAlgebra/LinearPMap.lean`, line 294 | `prop:extension-order` | Mathlib |  |
| `LinearPMap.right_le_sup` | Mathlib | theorem | `Mathlib/LinearAlgebra/LinearPMap.lean`, line 365 | `prop:extension-order` | Mathlib |  |
| `LinearPMap.sSup` | Mathlib | def | `Mathlib/LinearAlgebra/LinearPMap.lean`, line 670 | `prop:extension-order` | Mathlib |  |
| `LinearPMap.sSup_apply` | Mathlib | theorem | `Mathlib/LinearAlgebra/LinearPMap.lean`, line 696 | `prop:extension-order` | Mathlib |  |
| `LinearPMap.sSup_le` | Mathlib | theorem | `Mathlib/LinearAlgebra/LinearPMap.lean`, line 688 | `prop:extension-order` | Mathlib |  |
| `LinearPMap.semilatticeInf` | Mathlib | instance | `Mathlib/LinearAlgebra/LinearPMap.lean`, line 276 | `prop:extension-order` | Mathlib |  |
| `LinearPMap.sup` | Mathlib | def | `Mathlib/LinearAlgebra/LinearPMap.lean`, line 343 | `prop:extension-order` | Mathlib |  |
| `LinearPMap.sup_apply` | Mathlib | theorem | `Mathlib/LinearAlgebra/LinearPMap.lean`, line 353 | `prop:extension-order` | Mathlib |  |
| `LinearPMap.sup_le` | Mathlib | theorem | `Mathlib/LinearAlgebra/LinearPMap.lean`, line 372 | `prop:extension-order` | Mathlib |  |
| `LocallyCompactSpace` | Mathlib | class | `Mathlib/Topology/Defs/Filter.lean`, line 327 | `def:locally-compact-group` | Mathlib |  |
| `Matrix.GeneralLinearGroup` | Mathlib | abbrev | `Mathlib/LinearAlgebra/Matrix/GeneralLinearGroup/Defs.lean`, line 43 | `def:matrix-groups` | Mathlib |  |
| `Matrix.GeneralLinearGroup.continuous_det` | Mathlib | lemma | `Mathlib/Topology/Algebra/Group/Matrix.lean`, line 61 | `prop:general-linear-groups` | Mathlib |  |
| `Matrix.IsHermitian` | Mathlib | def | `Mathlib/LinearAlgebra/Matrix/Hermitian.lean`, line 44 | `def:positive-semidefinite-kernel` | Mathlib |  |
| `Matrix.PosSemidef` | Mathlib | def | `Mathlib/LinearAlgebra/Matrix/PosDef.lean`, line 63 | `def:positive-semidefinite-kernel`, `prop:positive-semidefinite-kernel-forms` | Mathlib |  |
| `Matrix.PosSemidef.add` | Mathlib | lemma | `Mathlib/LinearAlgebra/Matrix/PosDef.lean`, line 106 | `cor:rkhs-kernel-sum` | Mathlib |  |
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
| `MeasureTheory.L2.innerProductSpace` | Mathlib | instance | `Mathlib/MeasureTheory/Function/L2Space.lean`, line 191 | `ex:hilbert-spaces` | Mathlib |  |
| `MeasureTheory.L2.inner_def` | Mathlib | theorem | `Mathlib/MeasureTheory/Function/L2Space.lean`, line 136 | `ex:hilbert-spaces` | Mathlib |  |
| `MeasureTheory.Lp.instCompleteSpace` | Mathlib | instance | `Mathlib/MeasureTheory/Function/LpSpace/Complete.lean`, line 387 | `ex:hilbert-spaces` | Mathlib |  |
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
| `Module.End.invtSubmodule.inf_mem` | Mathlib | lemma | `Mathlib/Algebra/Module/Submodule/Invariant.lean`, line 96 | `prop:invariant-subspaces` | Mathlib |  |
| `Module.End.isFinitelySemisimple_iff` | Mathlib | lemma | `Mathlib/LinearAlgebra/Semisimple.lean`, line 101 | `prop:invariant-subspaces` | Mathlib |  |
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
| `OpenNormalSubgroup.instSemilatticeInfOpenNormalSubgroup` | Mathlib | instance | `Mathlib/Topology/Algebra/OpenSubgroup.lean`, line 525 | `prop:operations-open-subgroups` | Mathlib |  |
| `OpenNormalSubgroup.instSemilatticeSupOpenNormalSubgroup` | Mathlib | instance | `Mathlib/Topology/Algebra/OpenSubgroup.lean`, line 534 | `prop:operations-open-subgroups` | Mathlib |  |
| `OpenSubgroup.comap` | Mathlib | def | `Mathlib/Topology/Algebra/OpenSubgroup.lean`, line 218 | `prop:operations-open-subgroups` | Mathlib |  |
| `OpenSubgroup.iInfOfFinite` | Mathlib | abbrev | `Mathlib/Topology/Algebra/OpenSubgroup.lean`, line 248 | `prop:operations-open-subgroups` | Mathlib |  |
| `OpenSubgroup.instSemilatticeInfOpenSubgroup` | Mathlib | instance | `Mathlib/Topology/Algebra/OpenSubgroup.lean`, line 201 | `prop:operations-open-subgroups` | Mathlib |  |
| `OpenSubgroup.prod` | Mathlib | def | `Mathlib/Topology/Algebra/OpenSubgroup.lean`, line 161 | `prop:operations-open-subgroups` | Mathlib |  |
| `OpenSubgroup.toSubgroup_sup` | Mathlib | theorem | `Mathlib/Topology/Algebra/OpenSubgroup.lean`, line 428 | `prop:operations-open-subgroups` | Mathlib |  |
| `OrthogonalFamily` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/Subspace.lean`, line 94 | `prop:orthogonal-family` | Mathlib |  |
| `OrthogonalFamily.hasSum_linearIsometry` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/l2Space.lean`, line 212 | `prop:orthogonal-family`, `thm:orthonormal-sets` | Mathlib |  |
| `OrthogonalFamily.linearIsometry` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/l2Space.lean`, line 192 | `prop:orthogonal-family` | Mathlib |  |
| `OrthogonalFamily.range_linearIsometry` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/l2Space.lean`, line 233 | `prop:orthogonal-family` | Mathlib |  |
| `OrthogonalFamily.summable_iff_norm_sq_summable` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Subspace.lean`, line 211 | `prop:orthogonal-family` | Mathlib |  |
| `Orthonormal` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/Orthonormal.lean`, line 51 | `def:orthonormal-basis` | Mathlib |  |
| `Orthonormal.exists_hilbertBasis_extension` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/l2Space.lean`, line 628 | `thm:orthonormal-basis-existence` | Mathlib |  |
| `Orthonormal.inner_products_summable` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Orthonormal.lean`, line 466 | `thm:orthonormal-sets` | Mathlib |  |
| `Orthonormal.inner_sum` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Orthonormal.lean`, line 171 | `prop:orthogonality` | Mathlib |  |
| `Orthonormal.linearIndependent` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Orthonormal.lean`, line 187 | `prop:orthogonality` | Mathlib |  |
| `Orthonormal.orthogonalFamily` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Subspace.lean`, line 102 | `thm:orthonormal-sets` | Mathlib |  |
| `Orthonormal.tmul` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/TensorProduct.lean`, line 830 | `prop:tensor-product-inner-product` | Mathlib |  |
| `Orthonormal.tsum_inner_products_le` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Orthonormal.lean`, line 460 | `thm:orthonormal-sets` | Mathlib |  |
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
| `PreInnerProductSpace.Core` | Mathlib | structure | `Mathlib/Analysis/InnerProductSpace/Defs.lean`, line 143 | `def:hilbert-space` | Mathlib |  |
| `Preperfect` | Mathlib | def | `Mathlib/Topology/Perfect.lean`, line 77 | `def:preperfect` | Mathlib |  |
| `Preperfect.open_inter` | Mathlib | theorem | `Mathlib/Topology/Perfect.lean`, line 114 | `prop:preperfect-basic` | Mathlib |  |
| `Preperfect.perfect_closure` | Mathlib | theorem | `Mathlib/Topology/Perfect.lean`, line 122 | `prop:preperfect-basic` | Mathlib |  |
| `ProfiniteGrp.closedSubgroup_eq_sInf_open` | Mathlib | theorem | `Mathlib/Topology/Algebra/ClopenNhdofOne.lean`, line 68 | `prop:profinite-closed-intersection` | Mathlib |  |
| `ProfiniteGrp.exist_openNormalSubgroup_sub_open_nhds_of_one` | Mathlib | theorem | `Mathlib/Topology/Algebra/ClopenNhdofOne.lean`, line 51 | `thm:van-dantzig` | Mathlib |  |
| `ProperSMul` | Mathlib | class | `Mathlib/Topology/Algebra/ProperAction/Basic.lean`, line 55 | `def:proper-action` | Mathlib |  |
| `ProperlyDiscontinuousSMul` | Mathlib | class | `Mathlib/Topology/Algebra/ConstMulAction.lean`, line 533 | `def:properly-discontinuous-action` | Mathlib |  |
| `ProperlyDiscontinuousSMul.exists_nhds_disjoint_image` | Mathlib | lemma | `Mathlib/Topology/Algebra/ConstMulAction.lean`, line 585 | `prop:properly-discontinuous-stabilisers` | Mathlib |  |
| `ProperlyDiscontinuousSMul.finite_stabilizer` | Mathlib | lemma | `Mathlib/Topology/Algebra/ConstMulAction.lean`, line 600 | `prop:properly-discontinuous-stabilisers` | Mathlib |  |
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
| `RKHS` | Mathlib | class | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 66 | `def:reproducing-kernel-hilbert-space` | Mathlib |  |
| `RKHS.Add'.OfKernelAddEquiv` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/Reproducing/Operations.lean`, line 105 | `cor:rkhs-kernel-sum` | Mathlib |  |
| `RKHS.Add'.exists_eq_add_and_norm_sq_eq_add` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Reproducing/Operations.lean`, line 147 | `cor:rkhs-kernel-sum`, `thm:rkhs-sum` | Mathlib |  |
| `RKHS.Add'.generator` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/Reproducing/Operations.lean`, line 40 | `def:rkhs-sum` | Mathlib |  |
| `RKHS.Add'.generator_apply` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Reproducing/Operations.lean`, line 46 | `cor:rkhs-kernel-sum`, `def:rkhs-sum` | Mathlib |  |
| `RKHS.Add'.kerFun_apply_eq_mk` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Reproducing/Operations.lean`, line 80 | `thm:rkhs-sum` | Mathlib |  |
| `RKHS.Add'.kerFun_mem_orthogonal` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Reproducing/Operations.lean`, line 74 | `thm:rkhs-sum` | Mathlib |  |
| `RKHS.Add'.kernel_sum_eq_sum_of_kernel` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Reproducing/Operations.lean`, line 91 | `thm:rkhs-sum` | Mathlib |  |
| `RKHS.Add'.mk_eq` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Reproducing/Operations.lean`, line 67 | `cor:rkhs-kernel-sum`, `def:rkhs-sum` | Mathlib |  |
| `RKHS.Add'.mk_projection` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Reproducing/Operations.lean`, line 130 | `thm:rkhs-sum` | Mathlib |  |
| `RKHS.Add'.norm_sq_kerFun_add` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Reproducing/Operations.lean`, line 143 | `thm:rkhs-sum` | Mathlib |  |
| `RKHS.Add'.norm_sq_le` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Reproducing/Operations.lean`, line 159 | `cor:rkhs-kernel-sum`, `thm:rkhs-sum` | Mathlib |  |
| `RKHS.Add'.projection` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/Reproducing/Operations.lean`, line 114 | `thm:rkhs-sum` | Mathlib |  |
| `RKHS.Add'.projection_kerFun` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Reproducing/Operations.lean`, line 138 | `thm:rkhs-sum` | Mathlib |  |
| `RKHS.Add'.range_projection` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Reproducing/Operations.lean`, line 124 | `thm:rkhs-sum` | Mathlib |  |
| `RKHS.Add'.sumSpace` | Mathlib | abbrev | `Mathlib/Analysis/InnerProductSpace/Reproducing/Operations.lean`, line 54 | `def:rkhs-sum` | Mathlib |  |
| `RKHS.OfKernel` | Mathlib | abbrev | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 424 | `thm:moore-aronszajn` | Mathlib |  |
| `RKHS.OfKernel.instRKHS` | Mathlib | instance | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 456 | `thm:moore-aronszajn` | Mathlib |  |
| `RKHS.OfKernel.kernel_ofKernel` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 479 | `prop:rank-one-kernel`, `thm:moore-aronszajn` | Mathlib |  |
| `RKHS.adjoint_kerFun` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 158 | `prop:rkhs-reproducing` | Mathlib |  |
| `RKHS.apply_eq_zero_of_mem_orthogonal_span_kerFun` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 280 | `prop:rkhs-kernel-functions-dense` | Mathlib |  |
| `RKHS.coe_equiv` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 547 | `cor:rkhs-kernel-sum`, `prop:rank-one-kernel`, `prop:rkhs-same-kernel`, `thm:moore-aronszajn` | Mathlib |  |
| `RKHS.continuous_eval_const` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 131 | `def:reproducing-kernel-hilbert-space` | Mathlib |  |
| `RKHS.continuous_eval_iff_continuous_kerFun` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 224 | `thm:rkhs-continuous-kernel` | Mathlib |  |
| `RKHS.continuous_kernel_iff_continuous_eval` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 228 | `thm:rkhs-continuous-kernel` | Mathlib |  |
| `RKHS.continuous_kernel_iff_continuous_kerFun` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 220 | `thm:rkhs-continuous-kernel` | Mathlib |  |
| `RKHS.continuous_kernel_tfae` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 204 | `thm:rkhs-continuous-kernel` | Mathlib |  |
| `RKHS.continuous_of_continuous_kernel` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 233 | `thm:rkhs-continuous-kernel` | Mathlib |  |
| `RKHS.equiv` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 534 | `prop:rank-one-kernel`, `prop:rkhs-same-kernel`, `thm:moore-aronszajn` | Mathlib |  |
| `RKHS.equiv_kerFun` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 537 | `prop:rkhs-same-kernel` | Mathlib |  |
| `RKHS.eval` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 123 | `def:reproducing-kernel-hilbert-space` | Mathlib |  |
| `RKHS.ext` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 101 | `prop:rkhs-same-kernel` | Mathlib |  |
| `RKHS.inner_kerFun` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 170 | `prop:rkhs-reproducing` | Mathlib |  |
| `RKHS.instRKHSSubmodule` | Mathlib | instance | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 558 | `prop:rkhs-closed-subspace` | Mathlib |  |
| `RKHS.isHermitian_kernel` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 309 | `thm:rkhs-kernel` | Mathlib |  |
| `RKHS.kerFun` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 140 | `def:rkhs-kernel` | Mathlib |  |
| `RKHS.kerFun_apply` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 149 | `prop:rkhs-reproducing`, `thm:moore-aronszajn` | Mathlib |  |
| `RKHS.kerFun_dense` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 270 | `prop:rkhs-kernel-functions-dense`, `thm:moore-aronszajn` | Mathlib |  |
| `RKHS.kerFun_eq_adjoint_eval` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 142 | `def:rkhs-kernel` | Mathlib |  |
| `RKHS.kerFun_inner` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 164 | `prop:rkhs-reproducing` | Mathlib |  |
| `RKHS.kerFun_submodule` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 570 | `prop:rkhs-closed-subspace` | Mathlib |  |
| `RKHS.kernel` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 146 | `def:rkhs-kernel` | Mathlib |  |
| `RKHS.kernel_apply` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 152 | `def:rkhs-kernel` | Mathlib |  |
| `RKHS.kernel_inner` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 174 | `prop:rkhs-reproducing`, `thm:moore-aronszajn` | Mathlib |  |
| `RKHS.kernel_orthogonal` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 582 | `prop:rkhs-closed-subspace` | Mathlib |  |
| `RKHS.kernel_span_singleton` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 633 | `prop:rank-one-kernel` | Mathlib |  |
| `RKHS.kernel_submodule` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 576 | `prop:rkhs-closed-subspace` | Mathlib |  |
| `RKHS.mem_topologicalClosure_span_kerFun` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 293 | `thm:representer` | Mathlib |  |
| `RKHS.norm_apply_le` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 242 | `prop:rkhs-kernel-norms` | Mathlib |  |
| `RKHS.norm_kerFun_eq_sqrt_norm_kernel` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 181 | `prop:rkhs-kernel-norms` | Mathlib |  |
| `RKHS.norm_kerFun_sub_kerFun` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 189 | `prop:rkhs-kernel-norms` | Mathlib |  |
| `RKHS.norm_kerFun_sub_kerFun_sq` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 184 | `prop:rkhs-kernel-norms` | Mathlib |  |
| `RKHS.norm_kernel_eq_norm_kerFun_sq` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 178 | `prop:rkhs-kernel-norms` | Mathlib |  |
| `RKHS.norm_kernel_le` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 193 | `prop:rkhs-kernel-norms` | Mathlib |  |
| `RKHS.norm_kernel_sq_le` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 197 | `prop:rkhs-kernel-norms` | Mathlib |  |
| `RKHS.outerKernel` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 593 | `def:rank-one-kernel` | Mathlib |  |
| `RKHS.outerKernel_apply` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 599 | `def:rank-one-kernel` | Mathlib |  |
| `RKHS.posSemidef_iff_re_sum_kernel` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 372 | `prop:positive-semidefinite-kernel-forms` | Mathlib |  |
| `RKHS.posSemidef_iff_re_sum_kernel'` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 378 | `def:positive-semidefinite-kernel`, `prop:positive-semidefinite-kernel-forms`, `thm:rkhs-kernel` | Mathlib |  |
| `RKHS.posSemidef_kernel` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 317 | `thm:rkhs-kernel` | Mathlib |  |
| `RKHS.posSemidef_norm_sq_smul_kernel_sub_outerKernel` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 639 | `prop:rank-one-kernel` | Mathlib |  |
| `RKHS.posSemidef_outerKernel` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 622 | `prop:rank-one-kernel` | Mathlib |  |
| `RKHS.posSemidef_tfae` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 339 | `prop:positive-semidefinite-kernel-forms` | Mathlib |  |
| `RKHS.tendstoUniformlyOn_of_norm_kerFun_le` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 248 | `prop:rkhs-uniform-convergence` | Mathlib |  |
| `RKHS.tendstoUniformly_of_norm_kerFun_le` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Reproducing.lean`, line 263 | `prop:rkhs-uniform-convergence` | Mathlib |  |
| `SeparableWeaklyLocallyCompactGroup.sigmaCompactSpace` | Mathlib | instance | `Mathlib/Topology/Algebra/Group/Basic.lean`, line 378 | `prop:one-compact-neighbourhood` | Mathlib |  |
| `SeparationQuotient.inner_mk_mk` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Completion.lean`, line 43 | `prop:inner-product-norm` | Mathlib |  |
| `Set.Countable.isGδ_compl` | Mathlib | theorem | `Mathlib/Topology/Separation/GDelta.lean`, line 37 | `prop:gdelta-t1` | Mathlib |  |
| `Set.Finite.dense_sInter` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 61 | `lem:finite-dense-open` | Mathlib |  |
| `Set.Finite.isGδ` | Mathlib | theorem | `Mathlib/Topology/Separation/GDelta.lean`, line 56 | `prop:gdelta-t1` | Mathlib |  |
| `Set.Finite.isGδ_compl` | Mathlib | theorem | `Mathlib/Topology/Separation/GDelta.lean`, line 41 | `prop:gdelta-t1` | Mathlib |  |
| `Set.isClosed_centralizer` | Mathlib | lemma | `Mathlib/Topology/Algebra/Group/Basic.lean`, line 34 | `prop:extension-of-identities` | Mathlib |  |
| `StandardBorelSpace` | Mathlib | class | `Mathlib/MeasureTheory/Constructions/Polish/Basic.lean`, line 84 | `def:standard-borel` | Mathlib |  |
| `StandardBorelSpace.pi_countable` | Mathlib | instance | `Mathlib/MeasureTheory/Constructions/Polish/Basic.lean`, line 155 | `def:standard-borel` | Mathlib |  |
| `StandardBorelSpace.prod` | Mathlib | instance | `Mathlib/MeasureTheory/Constructions/Polish/Basic.lean`, line 149 | `def:standard-borel` | Mathlib |  |
| `StarOrderedRing.nonneg_iff_spectrum_nonneg` | Mathlib | lemma | `Mathlib/Analysis/CStarAlgebra/ContinuousFunctionalCalculus/Unital.lean`, line 942 | `prop:positive-spectrum` | Mathlib |  |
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
| `Submodule.HasOrthogonalProjection` | Mathlib | class | `Mathlib/Analysis/InnerProductSpace/Projection/Basic.lean`, line 50 | `def:orthogonal-projection` | Mathlib |  |
| `Submodule.HasOrthogonalProjection.ofCompleteSpace` | Mathlib | instance | `Mathlib/Analysis/InnerProductSpace/Projection/Basic.lean`, line 55 | `def:orthogonal-projection` | Mathlib |  |
| `Submodule.IsOrtho` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/Orthogonal.lean`, line 259 | `def:orthonormal-basis` | Mathlib |  |
| `Submodule.Quotient.inner_mk_mk` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/ProdL2.lean`, line 192 | `prop:orthogonal-decomposition` | Mathlib |  |
| `Submodule.adjoint` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/LinearPMap.lean`, line 265 | `thm:unbounded-adjoint-closed` | Mathlib |  |
| `Submodule.coe_iSup_of_directed` | Mathlib | theorem | `Mathlib/LinearAlgebra/Span/Defs.lean`, line 349 | `prop:projection-limits` | Mathlib |  |
| `Submodule.eq_bot_of_le_smul_of_le_jacobson` | Mathlib | theorem | `Mathlib/RingTheory/Nakayama.lean`, line 120 | `thm:nakayama` | Mathlib |  |
| `Submodule.eq_starProjection_of_mem_of_inner_eq_zero` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Projection/Basic.lean`, line 182 | `prop:orthogonal-projection` | Mathlib |  |
| `Submodule.existsUnique_from_graph` | Mathlib | theorem | `Mathlib/LinearAlgebra/LinearPMap.lean`, line 949 | `prop:partially-defined-graph` | Mathlib |  |
| `Submodule.exists_add_mem_mem_orthogonal` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Projection/Basic.lean`, line 488 | `prop:orthogonal-complement` | Mathlib |  |
| `Submodule.exists_norm_eq_iInf_of_complete_subspace` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Projection/Minimal.lean`, line 237 | `thm:closed-convex-projection` | Mathlib |  |
| `Submodule.inf_orthogonal_eq_bot` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Orthogonal.lean`, line 112 | `prop:invariant-subspaces`, `prop:orthogonality` | Mathlib |  |
| `Submodule.innerProductSpace` | Mathlib | instance | `Mathlib/Analysis/InnerProductSpace/Subspace.lean`, line 36 | `ex:hilbert-spaces` | Mathlib |  |
| `Submodule.inner_quotient_eq` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/ProdL2.lean`, line 188 | `prop:orthogonal-decomposition` | Mathlib |  |
| `Submodule.inner_starProjection_left_eq_right` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Projection/Basic.lean`, line 664 | `prop:orthogonal-projection` | Mathlib |  |
| `Submodule.instQuotientInnerProductSpace` | Mathlib | instance | `Mathlib/Analysis/InnerProductSpace/ProdL2.lean`, line 179 | `prop:orthogonal-decomposition`, `thm:rkhs-sum` | Mathlib |  |
| `Submodule.isClosed_orthogonal` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Orthogonal.lean`, line 128 | `prop:orthogonality`, `prop:rkhs-closed-subspace` | Mathlib |  |
| `Submodule.isCompl_orthogonal` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Projection/Basic.lean`, line 98 | `prop:orthogonal-complement` | Mathlib |  |
| `Submodule.isIdempotentElem_starProjection` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Projection/Basic.lean`, line 309 | `prop:orthogonal-projection` | Mathlib |  |
| `Submodule.isOrtho_span` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Orthogonal.lean`, line 366 | `prop:orthogonality` | Mathlib |  |
| `Submodule.isSymmetric_projection_iff` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Symmetric.lean`, line 290 | `prop:projections` | Mathlib |  |
| `Submodule.ker_starProjection` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Projection/Basic.lean`, line 346 | `prop:orthogonal-projection`, `thm:orthonormal-sets` | Mathlib |  |
| `Submodule.le_orthogonal_orthogonal` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Orthogonal.lean`, line 182 | `prop:orthogonality` | Mathlib |  |
| `Submodule.mem_adjoint_iff` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/LinearPMap.lean`, line 271 | `thm:unbounded-adjoint-closed` | Mathlib |  |
| `Submodule.norm_eq_iInf_iff_inner_eq_zero` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Projection/Minimal.lean`, line 292 | `prop:orthogonal-projection`, `thm:closed-convex-projection` | Mathlib |  |
| `Submodule.norm_sq_eq_add_norm_sq_starProjection` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Projection/Basic.lean`, line 619 | `prop:orthogonal-complement`, `prop:orthogonal-projection` | Mathlib |  |
| `Submodule.norm_starProjection` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Projection/Basic.lean`, line 448 | `prop:orthogonal-projection` | Mathlib |  |
| `Submodule.orthogonal` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/Orthogonal.lean`, line 42 | `def:orthonormal-basis` | Mathlib |  |
| `Submodule.orthogonalDecomposition` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/ProdL2.lean`, line 88 | `prop:orthogonal-decomposition` | Mathlib |  |
| `Submodule.orthogonalProjectionOnto` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/Projection/Basic.lean`, line 122 | `def:orthogonal-projection` | Mathlib |  |
| `Submodule.orthogonal_closure` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Orthogonal.lean`, line 225 | `prop:orthogonality` | Mathlib |  |
| `Submodule.orthogonal_eq_bot_iff` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Projection/Submodule.lean`, line 125 | `prop:orthogonal-complement` | Mathlib |  |
| `Submodule.orthogonal_le` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Orthogonal.lean`, line 173 | `prop:orthogonality` | Mathlib |  |
| `Submodule.orthogonal_orthogonal` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Projection/Submodule.lean`, line 59 | `prop:orthogonal-complement` | Mathlib |  |
| `Submodule.orthogonal_orthogonal_eq_closure` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Projection/Submodule.lean`, line 106 | `prop:orthogonal-complement` | Mathlib |  |
| `Submodule.quotientEquivOrthogonal` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/ProdL2.lean`, line 143 | `prop:orthogonal-decomposition`, `thm:rkhs-sum` | Mathlib |  |
| `Submodule.range_starProjection` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Projection/Basic.lean`, line 313 | `prop:orthogonal-projection`, `prop:projections` | Mathlib |  |
| `Submodule.re_inner_starProjection_eq_normSq` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Projection/Basic.lean`, line 710 | `prop:orthogonal-projection` | Mathlib |  |
| `Submodule.reflection` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/Projection/Reflection.lean`, line 53 | `prop:reflection` | Mathlib |  |
| `Submodule.reflection_apply` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Projection/Reflection.lean`, line 68 | `prop:reflection` | Mathlib |  |
| `Submodule.reflection_eq_self_iff` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Projection/Reflection.lean`, line 115 | `prop:reflection` | Mathlib |  |
| `Submodule.reflection_mem_subspace_orthogonalComplement_eq_neg` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Projection/Reflection.lean`, line 144 | `prop:reflection` | Mathlib |  |
| `Submodule.reflection_orthogonal_apply` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Projection/Reflection.lean`, line 102 | `prop:reflection` | Mathlib |  |
| `Submodule.reflection_reflection` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Projection/Reflection.lean`, line 85 | `prop:reflection` | Mathlib |  |
| `Submodule.reflection_sub` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Projection/Reflection.lean`, line 157 | `prop:reflection` | Mathlib |  |
| `Submodule.starProjection` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/Projection/Basic.lean`, line 133 | `def:orthogonal-projection`, `prop:orthogonal-projection`, `thm:closed-convex-projection` | Mathlib |  |
| `Submodule.starProjection_comp_starProjection_eq_zero_iff` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Projection/Basic.lean`, line 530 | `prop:orthogonal-projection` | Mathlib |  |
| `Submodule.starProjection_comp_starProjection_of_le` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Projection/Basic.lean`, line 566 | `prop:orthogonal-projection` | Mathlib |  |
| `Submodule.starProjection_eq_self_iff` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Projection/Basic.lean`, line 301 | `prop:orthogonal-projection` | Mathlib |  |
| `Submodule.starProjection_inj` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Positive.lean`, line 557 | `prop:projections` | Mathlib |  |
| `Submodule.starProjection_le_starProjection_iff` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Positive.lean`, line 549 | `prop:projections` | Mathlib |  |
| `Submodule.starProjection_minimal` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Projection/Basic.lean`, line 229 | `prop:orthogonal-complement`, `prop:orthogonal-projection` | Mathlib |  |
| `Submodule.starProjection_norm_le` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Projection/Basic.lean`, line 397 | `prop:orthogonal-projection` | Mathlib |  |
| `Submodule.starProjection_orthogonal` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Projection/Basic.lean`, line 218 | `prop:orthogonal-complement`, `prop:orthogonal-projection` | Mathlib |  |
| `Submodule.starProjection_tendsto_closure_iSup` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Projection/Submodule.lean`, line 138 | `prop:projection-limits` | Mathlib |  |
| `Submodule.starProjection_tendsto_self` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Projection/Submodule.lean`, line 166 | `prop:projection-limits` | Mathlib |  |
| `Submodule.sup_orthogonal_inf_of_hasOrthogonalProjection` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Projection/Submodule.lean`, line 39 | `prop:invariant-subspaces` | Mathlib |  |
| `Submodule.sup_orthogonal_of_hasOrthogonalProjection` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Projection/Submodule.lean`, line 52 | `thm:orthonormal-sets` | Mathlib |  |
| `Submodule.toLinearPMap` | Mathlib | def | `Mathlib/LinearAlgebra/LinearPMap.lean`, line 997 | `prop:partially-defined-graph` | Mathlib |  |
| `Submodule.toLinearPMap_domain` | Mathlib | theorem | `Mathlib/LinearAlgebra/LinearPMap.lean`, line 1002 | `prop:partially-defined-graph` | Mathlib |  |
| `Submodule.toLinearPMap_graph_eq` | Mathlib | theorem | `Mathlib/LinearAlgebra/LinearPMap.lean`, line 1023 | `prop:closure`, `prop:partially-defined-graph` | Mathlib |  |
| `Submodule.toLinearPMap_range` | Mathlib | theorem | `Mathlib/LinearAlgebra/LinearPMap.lean`, line 1040 | `prop:partially-defined-graph` | Mathlib |  |
| `Submodule.top_orthogonal_eq_bot` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Orthogonal.lean`, line 200 | `prop:orthogonality` | Mathlib |  |
| `Submodule.topologicalClosure` | Mathlib | def | `Mathlib/Topology/Algebra/Module/Basic.lean`, line 171 | `prop:closure` | Mathlib |  |
| `Submodule.topologicalClosure_eq_top_iff` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Projection/Submodule.lean`, line 182 | `prop:orthogonal-complement` | Mathlib |  |
| `Submodule.triorthogonal_eq_orthogonal` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Projection/Submodule.lean`, line 178 | `prop:orthogonality` | Mathlib |  |
| `Submonoid.isOpen_units` | Mathlib | lemma | `Mathlib/Topology/Algebra/Group/Units.lean`, line 33 | `prop:units-products` | Mathlib |  |
| `Submonoid.units_isCompact` | Mathlib | lemma | `Mathlib/Topology/Algebra/Group/Units.lean`, line 143 | `prop:units-closed-embedding`, `prop:units-products` | Mathlib |  |
| `Summable.of_norm` | Mathlib | theorem | `Mathlib/Analysis/Normed/Group/InfiniteSum.lean`, line 215 | `lem:unconditional-cauchy` | Mathlib |  |
| `TensorProduct.inner_tmul` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/TensorProduct.lean`, line 69 | `prop:tensor-product-inner-product` | Mathlib |  |
| `TensorProduct.instInnerProductSpace` | Mathlib | instance | `Mathlib/Analysis/InnerProductSpace/TensorProduct.lean`, line 144 | `prop:tensor-product-inner-product` | Mathlib |  |
| `TensorProduct.norm_tmul` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/TensorProduct.lean`, line 146 | `prop:tensor-product-inner-product` | Mathlib |  |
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
| `TopologicalSpace.IsCompletelyMetrizableSpace` | Mathlib | class | `Mathlib/Topology/Metrizable/CompletelyMetrizable.lean`, line 159 | `def:polish-space` | Mathlib |  |
| `TopologicalSpace.IsCompletelyMetrizableSpace.pi_countable` | Mathlib | instance | `Mathlib/Topology/Metrizable/CompletelyMetrizable.lean`, line 225 | `prop:polish-operations` | Mathlib |  |
| `TopologicalSpace.IsCompletelyMetrizableSpace.sigma` | Mathlib | instance | `Mathlib/Topology/Metrizable/CompletelyMetrizable.lean`, line 231 | `prop:polish-operations` | Mathlib |  |
| `TopologicalSpace.PositiveCompacts.locallyCompactSpace_of_group` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Compact.lean`, line 32 | `def:locally-compact-group` | Mathlib |  |
| `TopologicalSpace.upgradeIsCompletelyMetrizable` | Mathlib | def | `Mathlib/Topology/Metrizable/CompletelyMetrizable.lean`, line 210 | `def:polish-space` | Mathlib |  |
| `Topology.IsClosedEmbedding.generalLinearGroup_map` | Mathlib | lemma | `Mathlib/Topology/Algebra/Group/Matrix.lean`, line 56 | `prop:general-linear-groups` | Mathlib |  |
| `Topology.IsClosedEmbedding.polishSpace` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/Polish.lean`, line 83 | `prop:polish-operations` | Mathlib |  |
| `Topology.IsClosedEmbedding.specialLinearGroup_map` | Mathlib | lemma | `Mathlib/Topology/Algebra/Group/Matrix.lean`, line 122 | `prop:special-linear-groups` | Mathlib |  |
| `Topology.IsClosedEmbedding.units_map` | Mathlib | lemma | `Mathlib/Topology/Algebra/Group/Units.lean`, line 124 | `prop:units-closed-embedding` | Mathlib |  |
| `Topology.IsClosedEmbedding.weaklyLocallyCompactSpace` | Mathlib | theorem | `Mathlib/Topology/Compactness/LocallyCompact.lean`, line 43 | `prop:units-closed-embedding` | Mathlib |  |
| `Topology.IsEmbedding.generalLinearGroup_map` | Mathlib | lemma | `Mathlib/Topology/Algebra/Group/Matrix.lean`, line 50 | `prop:general-linear-groups` | Mathlib |  |
| `Topology.IsEmbedding.specialLinearGroup_map` | Mathlib | lemma | `Mathlib/Topology/Algebra/Group/Matrix.lean`, line 106 | `prop:special-linear-groups` | Mathlib |  |
| `Topology.IsEmbedding.units_map` | Mathlib | lemma | `Mathlib/Topology/Algebra/Constructions.lean`, line 192 | `prop:unit-topology-maps`, `prop:units-products` | Mathlib |  |
| `Topology.IsInducing.isMeagre_image` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 367 | `prop:meagre` | Mathlib |  |
| `Topology.IsInducing.isNowhereDense_image` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 280 | `prop:nowhere-dense` | Mathlib |  |
| `Topology.IsInducing.isTopologicalGroup` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Basic.lean`, line 275 | `prop:topological-subgroups` | Mathlib |  |
| `Topology.IsOpenEmbedding.baireSpace` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 98 | `prop:baire-subspaces` | Mathlib |  |
| `Topology.IsStrictMap` | Mathlib | def | `Mathlib/Topology/Maps/Strict/Basic.lean`, line 50 | `prop:strict-morphisms` | Mathlib |  |
| `Topology.IsStrictMap.continuous` | Mathlib | lemma | `Mathlib/Topology/Maps/Strict/Basic.lean`, line 84 | `prop:strict-morphisms` | Mathlib |  |
| `UniformContinuous` | Mathlib | def | `Mathlib/Topology/UniformSpace/Defs.lean`, line 663 | `def:uniform-structure` | Mathlib |  |
| `UniformContinuous.comp` | Mathlib | theorem | `Mathlib/Topology/UniformSpace/Defs.lean`, line 703 | `def:uniform-structure` | Mathlib |  |
| `UniformContinuous.continuous` | Mathlib | theorem | `Mathlib/Topology/UniformSpace/Basic.lean`, line 653 | `cor:uniform-homomorphisms`, `def:uniform-structure` | Mathlib |  |
| `UniformEquiv.inv` | Mathlib | def | `Mathlib/Topology/Algebra/IsUniformGroup/Basic.lean`, line 359 | `prop:uniformities-properties` | Mathlib |  |
| `UniformSpace` | Mathlib | class | `Mathlib/Topology/UniformSpace/Defs.lean`, line 195 | `def:uniform-structure` | Mathlib |  |
| `UniformSpace.Completion.addGroup` | Mathlib | instance | `Mathlib/Topology/Algebra/GroupCompletion.lean`, line 147 | `thm:raikov-completion`, `thm:weil-completion` | Mathlib |  |
| `UniformSpace.Completion.completeSpace` | Mathlib | instance | `Mathlib/Topology/UniformSpace/Completion.lean`, line 302 | `prop:hilbert-completion` | Mathlib |  |
| `UniformSpace.Completion.denseRange_coe` | Mathlib | theorem | `Mathlib/Topology/UniformSpace/Completion.lean`, line 326 | `prop:hilbert-completion` | Mathlib |  |
| `UniformSpace.Completion.innerProductSpace` | Mathlib | instance | `Mathlib/Analysis/InnerProductSpace/Completion.lean`, line 92 | `prop:hilbert-completion` | Mathlib |  |
| `UniformSpace.Completion.inner_coe` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Completion.lean`, line 69 | `prop:hilbert-completion` | Mathlib |  |
| `UniformSpace.Completion.instAddCommGroup` | Mathlib | instance | `Mathlib/Topology/Algebra/GroupCompletion.lean`, line 188 | `thm:weil-completion` | Mathlib |  |
| `UniformSpace.Completion.isDenseInducing_toCompl` | Mathlib | theorem | `Mathlib/Topology/Algebra/GroupCompletion.lean`, line 179 | `thm:raikov-completion`, `thm:weil-completion` | Mathlib |  |
| `UniformSpace.Completion.isUniformAddGroup` | Mathlib | instance | `Mathlib/Topology/Algebra/GroupCompletion.lean`, line 156 | `thm:raikov-completion`, `thm:weil-completion` | Mathlib |  |
| `UniformSpace.Completion.isUniformEmbedding_coe` | Mathlib | theorem | `Mathlib/Topology/UniformSpace/Completion.lean`, line 356 | `thm:weil-completion` | Mathlib |  |
| `UniformSpace.Completion.toComplₗᵢ` | Mathlib | def | `Mathlib/Analysis/Normed/Module/Completion.lean`, line 49 | `prop:hilbert-completion` | Mathlib |  |
| `UniformSpace.toCompletelyRegularSpace` | Mathlib | instance | `Mathlib/Topology/UniformSpace/Uniformizable.lean`, line 81 | `thm:groups-completely-regular` | Mathlib |  |
| `Unitary.linearIsometryEquiv` | Mathlib | def | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 968 | `prop:isometries-unitaries` | Mathlib |  |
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
| `Units.range_embedProduct` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Units.lean`, line 104 | `prop:units-closed-embedding` | Mathlib |  |
| `Units.topology_eq_inf` | Mathlib | lemma | `Mathlib/Topology/Algebra/Constructions.lean`, line 121 | `prop:unit-topology-maps` | Mathlib |  |
| `UpperHalfPlane.instContinuousSMulSL2R` | Mathlib | instance | `Mathlib/Analysis/Complex/UpperHalfPlane/ProperAction.lean`, line 45 | `prop:discrete-subgroups-half-plane` | Mathlib |  |
| `UpperHalfPlane.instProperlyDiscontinuousSL2RSubgroup` | Mathlib | instance | `Mathlib/Analysis/Complex/UpperHalfPlane/ProperAction.lean`, line 128 | `prop:discrete-subgroups-half-plane` | Mathlib |  |
| `WeakDual.isCompact_closedBall` | Mathlib | theorem | `Mathlib/Analysis/Normed/Module/WeakDual.lean`, line 271 | `thm:banach-alaoglu` | Mathlib |  |
| `WithLp.instProdInnerProductSpace` | Mathlib | instance | `Mathlib/Analysis/InnerProductSpace/ProdL2.lean`, line 31 | `def:hilbert-sum`, `prop:hilbert-dimension` | Mathlib |  |
| `accPt_iff_nhds` | Mathlib | theorem | `Mathlib/Topology/ClusterPt.lean`, line 209 | `def:accumulation-point` | Mathlib |  |
| `baireSpace_iff_interior_iUnion_eq_empty` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 49 | `prop:baire-space-equivalences` | Mathlib |  |
| `baire_of_finite` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 71 | `lem:finite-dense-open` | Mathlib |  |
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
| `closure_convexHull_extremePoints` | Mathlib | theorem | `Mathlib/Analysis/Convex/KreinMilman.lean`, line 95 | `thm:krein-milman` | Mathlib |  |
| `closure_residualEq` | Mathlib | theorem | `Mathlib/Topology/Baire/BaireMeasurable.lean`, line 77 | `lem:locally-closed-boundary` | Mathlib |  |
| `coborder_mem_residual` | Mathlib | theorem | `Mathlib/Topology/Baire/BaireMeasurable.lean`, line 74 | `lem:locally-closed-boundary` | Mathlib |  |
| `compact_covered_by_mul_left_translates` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Basic.lean`, line 362 | `prop:translates-of-compact-sets` | Mathlib |  |
| `compact_open_separated_mul_right` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Basic.lean`, line 318 | `prop:compact-sets-in-groups` | Mathlib |  |
| `continuous_inner` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Continuous.lean`, line 63 | `prop:inner-product-norm` | Mathlib |  |
| `continuous_of_continuousAt_one` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Neighborhood.lean`, line 118 | `prop:continuous-homomorphisms` | Mathlib |  |
| `countableInterFilter_residual` | Mathlib | instance | `Mathlib/Topology/GDelta/Basic.lean`, line 176 | `prop:comeagre` | Mathlib |  |
| `countablyGenerated_of_standardBorel` | Mathlib | instance | `Mathlib/MeasureTheory/Constructions/Polish/Basic.lean`, line 131 | `prop:countably-generated` | Mathlib |  |
| `dense_biInter_of_Gδ` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 220 | `prop:baire-countable` | Mathlib |  |
| `dense_biInter_of_isOpen` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 155 | `prop:baire-countable` | Mathlib |  |
| `dense_biUnion_interior_of_closed` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 267 | `thm:baire-closed-cover` | Mathlib |  |
| `dense_coborder` | Mathlib | theorem | `Mathlib/Topology/LocallyClosed.lean`, line 91 | `lem:locally-closed-boundary` | Mathlib |  |
| `dense_iInter_of_Gδ` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 214 | `prop:baire-countable` | Mathlib |  |
| `dense_iInter_of_isOpen` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 167 | `prop:baire-countable`, `thm:baire-category` | Mathlib |  |
| `dense_iInter_of_isOpen_nat` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 77 | `prop:baire-countable` | Mathlib |  |
| `dense_iUnion_interior_of_closed` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 279 | `thm:baire-closed-cover` | Mathlib |  |
| `dense_of_mem_residual` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 192 | `prop:baire-space-equivalences` | Mathlib |  |
| `dense_of_nonempty_smul_invariant` | Mathlib | theorem | `Mathlib/Dynamics/Minimal.lean`, line 88 | `prop:minimal-action` | Mathlib |  |
| `dense_sInter_of_Gδ` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 207 | `prop:baire-countable` | Mathlib |  |
| `dense_sInter_of_isOpen` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 140 | `prop:baire-countable` | Mathlib |  |
| `dense_sUnion_interior_of_closed` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 273 | `thm:baire-closed-cover` | Mathlib |  |
| `discreteTopology_iff_isOpen_singleton_one` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Basic.lean`, line 123 | `prop:translations` | Mathlib |  |
| `eigenvalue_nonneg_of_nonneg` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Spectrum.lean`, line 401 | `prop:self-adjoint-eigenvalues` | Mathlib |  |
| `eigenvalue_pos_of_pos` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Spectrum.lean`, line 410 | `prop:self-adjoint-eigenvalues` | Mathlib |  |
| `eq_borel_upgradeStandardBorel` | Mathlib | theorem | `Mathlib/MeasureTheory/Constructions/Polish/Basic.lean`, line 108 | `def:standard-borel` | Mathlib |  |
| `eq_empty_or_univ_of_smul_invariant_closed` | Mathlib | theorem | `Mathlib/Dynamics/Minimal.lean`, line 94 | `prop:minimal-action` | Mathlib |  |
| `eq_zero_or_locallyCompactSpace_of_support_subset_isCompact_of_group` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Pointwise.lean`, line 493 | `prop:one-compact-neighbourhood` | Mathlib |  |
| `eventually_residual` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 187 | `prop:baire-comeagre` | Mathlib |  |
| `exists_closed_nhds_one_inv_eq_mul_subset` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Pointwise.lean`, line 439 | `thm:identity-neighbourhoods` | Mathlib |  |
| `exists_countable_union_perfect_of_isClosed` | Mathlib | theorem | `Mathlib/Topology/Perfect.lean`, line 224 | `thm:cantor-bendixson`, `thm:cantor-bendixson-second-countable` | Mathlib |  |
| `exists_disjoint_smul_of_isCompact` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Basic.lean`, line 396 | `prop:translates-of-compact-sets` | Mathlib |  |
| `exists_extension_norm_eq` | Mathlib | theorem | `Mathlib/Analysis/Normed/Module/HahnBanach.lean`, line 43 | `thm:hahn-banach` | Mathlib |  |
| `exists_forall_closed_ball_dist_add_le_two_sub` | Mathlib | theorem | `Mathlib/Analysis/Convex/Uniform.lean`, line 55 | `ex:uniformly-convex-spaces` | Mathlib |  |
| `exists_hilbertBasis` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/l2Space.lean`, line 640 | `thm:orthonormal-basis-existence` | Mathlib |  |
| `exists_maximal_orthonormal` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Orthonormal.lean`, line 268 | `thm:orthonormal-basis-existence` | Mathlib |  |
| `exists_nat_nat_continuous_surjective_of_completeSpace` | Mathlib | theorem | `Mathlib/Topology/MetricSpace/PiNat.lean`, line 704 | `thm:baire-space-surjection` | Mathlib |  |
| `exists_norm_eq_iInf_of_complete_convex` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Projection/Minimal.lean`, line 40 | `thm:closed-convex-projection` | Mathlib |  |
| `exists_open_nhds_one_mul_subset` | Mathlib | theorem | `Mathlib/Topology/Algebra/Monoid.lean`, line 590 | `thm:identity-neighbourhoods` | Mathlib |  |
| `exists_orthonormalBasis` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/PiL2.lean`, line 1054 | `thm:orthonormal-basis-existence` | Mathlib |  |
| `exists_perfect_nonempty_of_isClosed_of_not_countable` | Mathlib | theorem | `Mathlib/Topology/Perfect.lean`, line 259 | `cor:perfect-subset-closed` | Mathlib |  |
| `ext_inner_left` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Basic.lean`, line 323 | `prop:orthogonality` | Mathlib |  |
| `ext_inner_map` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/LinearMap.lean`, line 98 | `prop:quadratic-form` | Mathlib |  |
| `ext_inner_right` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Basic.lean`, line 329 | `lem:hilbert-adjoint-existence` | Mathlib |  |
| `gelfandStarTransform` | Mathlib | def | `Mathlib/Analysis/CStarAlgebra/GelfandDuality.lean`, line 191 | `thm:commutative-gelfand-naimark` | Mathlib |  |
| `groupFilterBasisOfComm` | Mathlib | def | `Mathlib/Topology/Algebra/FilterBasis.lean`, line 74 | `thm:identity-neighbourhoods` | Mathlib |  |
| `group_inseparable_iff` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Pointwise.lean`, line 417 | `prop:closures-in-groups` | Mathlib |  |
| `hahnEmbedding_isOrderedAddMonoid` | Mathlib | theorem | `Mathlib/RingTheory/HahnSeries/HahnEmbedding.lean`, line 58 | `thm:hahn` | Mathlib |  |
| `inner_eq_sum_norm_sq_div_four` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Basic.lean`, line 553 | `prop:polarization`, `thm:jordan-von-neumann` | Mathlib |  |
| `inner_eq_zero_of_left` | Mathlib | lemma | `Mathlib/Analysis/InnerProductSpace/Basic.lean`, line 481 | `prop:inner-product-norm` | Mathlib |  |
| `inner_map_polarization'` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/LinearMap.lean`, line 65 | `prop:quadratic-form` | Mathlib |  |
| `inner_map_self_eq_zero` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/LinearMap.lean`, line 84 | `prop:quadratic-form` | Mathlib |  |
| `inner_mul_inner_self_le` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Basic.lean`, line 280 | `prop:cauchy-schwarz` | Mathlib |  |
| `instNormalCommutatorClosure` | Mathlib | instance | `Mathlib/Topology/Algebra/Group/TopologicalAbelianization.lean`, line 39 | `def:topological-abelianisation` | Mathlib |  |
| `instT3Space` | Mathlib | instance | `Mathlib/Topology/Separation/Regular.lean`, line 457 | `prop:separation-axioms` | Mathlib |  |
| `instUniformSpaceProd` | Mathlib | instance | `Mathlib/Topology/UniformSpace/Basic.lean`, line 880 | `def:uniform-structure` | Mathlib |  |
| `interior_biUnion_of_isClosed` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 160 | `prop:baire-countable` | Mathlib |  |
| `interior_iUnion_eq_empty_of_isClosed_nat` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 81 | `prop:baire-countable` | Mathlib |  |
| `interior_iUnion_of_isClosed` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 171 | `prop:baire-countable` | Mathlib |  |
| `interior_sUnion_eq_empty_of_isClosed` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 147 | `prop:baire-countable` | Mathlib |  |
| `isClosed_cantorSet` | Mathlib | lemma | `Mathlib/Topology/Instances/CantorSet.lean`, line 132 | `prop:cantor-set-basic` | Mathlib |  |
| `isClosed_fixedPoints` | Mathlib | theorem | `Mathlib/Dynamics/FixedPoints/Topology.lean`, line 42 | `prop:fixed-points` | Mathlib |  |
| `isClosed_isNowhereDense_iff_compl` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 256 | `prop:nowhere-dense` | Mathlib |  |
| `isClosed_preCantorSet` | Mathlib | lemma | `Mathlib/Topology/Instances/CantorSet.lean`, line 121 | `prop:cantor-set-basic` | Mathlib |  |
| `isCompact_cantorSet` | Mathlib | lemma | `Mathlib/Topology/Instances/CantorSet.lean`, line 136 | `prop:cantor-set-basic` | Mathlib |  |
| `isFixedPt_of_tendsto_iterate` | Mathlib | theorem | `Mathlib/Dynamics/FixedPoints/Topology.lean`, line 35 | `prop:fixed-points` | Mathlib |  |
| `isGδ_iff_eq_iInter_nat` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 92 | `def:gdelta` | Mathlib |  |
| `isLocallyClosed_iff_isOpen_coborder` | Mathlib | lemma | `Mathlib/Topology/LocallyClosed.lean`, line 374 | `lem:locally-closed-boundary` | Mathlib |  |
| `isMeagre_biUnion` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 320 | `prop:meagre` | Mathlib |  |
| `isMeagre_iUnion` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 315 | `prop:meagre` | Mathlib |  |
| `isMeagre_iff_countable_union_isNowhereDense` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 329 | `def:baire-property`, `prop:comeagre` | Mathlib |  |
| `isMeagre_iff_eq_countable_union_isNowhereDense` | Mathlib | theorem | `Mathlib/Topology/GDelta/Basic.lean`, line 343 | `prop:meagre` | Mathlib |  |
| `isMinimal_iff_isClosed_smul_invariant` | Mathlib | theorem | `Mathlib/Dynamics/Minimal.lean`, line 100 | `prop:minimal-action` | Mathlib |  |
| `isNowhereDense_empty` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 208 | `prop:nowhere-dense` | Mathlib |  |
| `isNowhereDense_iff_disjoint` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 267 | `prop:nowhere-dense` | Mathlib |  |
| `isOpen_singleton_iff_punctured_nhds` | Mathlib | theorem | `Mathlib/Topology/Neighborhoods.lean`, line 273 | `def:accumulation-point` | Mathlib |  |
| `isProperMap_iff_universally_closed` | Mathlib | theorem | `Mathlib/Topology/Maps/Proper/UniversallyClosed.lean`, line 98 | `def:proper-action` | Mathlib |  |
| `isQuotientCoveringMap_quotientMk_of_properlyDiscontinuousSMul` | Mathlib | lemma | `Mathlib/Topology/Covering/Quotient.lean`, line 287 | `thm:properly-discontinuous-covering` | Mathlib |  |
| `isStarProjection_iff_eq_starProjection_range` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 512 | `prop:projections` | Mathlib |  |
| `isStarProjection_starProjection` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, line 506 | `prop:projections` | Mathlib |  |
| `isTopologicalGroup_induced` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Basic.lean`, line 284 | `prop:topological-subgroups` | Mathlib |  |
| `isUniformGroup_iff_left_right` | Mathlib | theorem | `Mathlib/Topology/Algebra/IsUniformGroup/Defs.lean`, line 502 | `prop:uniform-groups` | Mathlib |  |
| `isUniformGroup_of_commGroup` | Mathlib | theorem | `Mathlib/Topology/Algebra/IsUniformGroup/Defs.lean`, line 708 | `prop:uniform-groups`, `prop:uniformities-properties` | Mathlib |  |
| `jacobson_density` | Mathlib | theorem | `Mathlib/RingTheory/SimpleModule/Basic.lean`, line 567 | `thm:jacobson-density` | Mathlib |  |
| `linearIndependent_of_ne_zero_of_inner_eq_zero` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Basic.lean`, line 351 | `prop:orthogonality` | Mathlib |  |
| `littleWedderburn` | Mathlib | instance | `Mathlib/RingTheory/LittleWedderburn.lean`, line 168 | `thm:wedderburn-little` | Mathlib |  |
| `lp` | Mathlib | def | `Mathlib/Analysis/Normed/Lp/lpSpace.lean`, line 378 | `def:hilbert-sum` | Mathlib |  |
| `lp.completeSpace` | Mathlib | instance | `Mathlib/Analysis/Normed/Lp/lpSpace.lean`, line 1364 | `ex:hilbert-spaces`, `prop:hilbert-sum` | Mathlib |  |
| `lp.hasSum_inner` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/l2Space.lean`, line 156 | `prop:hilbert-sum` | Mathlib |  |
| `lp.hasSum_norm` | Mathlib | theorem | `Mathlib/Analysis/Normed/Lp/lpSpace.lean`, line 474 | `prop:orthogonal-family` | Mathlib |  |
| `lp.inner_eq_tsum` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/l2Space.lean`, line 153 | `prop:hilbert-sum` | Mathlib |  |
| `lp.instInnerProductSpace` | Mathlib | instance | `Mathlib/Analysis/InnerProductSpace/l2Space.lean`, line 116 | `def:hilbert-sum`, `prop:hilbert-sum` | Mathlib |  |
| `lp.summable_inner` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/l2Space.lean`, line 108 | `prop:hilbert-sum` | Mathlib |  |
| `map_mul_left_nhds_one` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Neighborhood.lean`, line 52 | `prop:translations` | Mathlib |  |
| `map_mul_right_nhds_one` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Neighborhood.lean`, line 59 | `prop:translations` | Mathlib |  |
| `maximal_orthonormal_iff_orthogonalComplement_eq_bot` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Projection/FiniteDimensional.lean`, line 343 | `thm:orthonormal-basis-characterisation` | Mathlib |  |
| `measurableSingleton_of_standardBorel` | Mathlib | instance | `Mathlib/MeasureTheory/Constructions/Polish/Basic.lean`, line 137 | `prop:countably-generated` | Mathlib |  |
| `mem_closure_iff_seq_limit` | Mathlib | theorem | `Mathlib/Topology/Sequences.lean`, line 108 | `prop:closure` | Mathlib |  |
| `mem_residual` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 177 | `prop:baire-comeagre` | Mathlib |  |
| `mem_residual_iff` | Mathlib | theorem | `Mathlib/Topology/GDelta/Basic.lean`, line 191 | `prop:comeagre` | Mathlib |  |
| `nhds_one_symm'` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Basic.lean`, line 249 | `thm:identity-neighbourhoods` | Mathlib |  |
| `nonempty_innerProductSpace` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/OfNorm.lean`, line 223 | `thm:jordan-von-neumann` | Mathlib |  |
| `nonempty_interior_of_iUnion_of_closed` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 287 | `thm:baire-closed-cover` | Mathlib |  |
| `nonempty_of_not_isMeagre` | Mathlib | lemma | `Mathlib/Topology/GDelta/Basic.lean`, line 351 | `prop:meagre` | Mathlib |  |
| `norm_add_sq` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Basic.lean`, line 401 | `prop:polarization` | Mathlib |  |
| `norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Basic.lean`, line 586 | `prop:polarization` | Mathlib |  |
| `norm_eq_iInf_iff_real_inner_le_zero` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Projection/Minimal.lean`, line 145 | `thm:closed-convex-projection` | Mathlib |  |
| `norm_inner_eq_norm_tfae` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Basic.lean`, line 729 | `prop:cauchy-schwarz` | Mathlib |  |
| `norm_inner_le_norm` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Basic.lean`, line 454 | `prop:cauchy-schwarz` | Mathlib |  |
| `norm_sub_sq` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Basic.lean`, line 429 | `prop:polarization` | Mathlib |  |
| `not_isMeagre_of_isGδ_of_dense` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 292 | `prop:baire-comeagre` | Mathlib |  |
| `not_isMeagre_of_isOpen` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 200 | `prop:baire-space-equivalences` | Mathlib |  |
| `not_isMeagre_of_mem_residual` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 300 | `prop:baire-comeagre` | Mathlib |  |
| `nullSubmodule` | Mathlib | def | `Mathlib/Analysis/Normed/Group/NullSubmodule.lean`, line 62 | `prop:inner-product-norm` | Mathlib |  |
| `ofDigits_cantorToTernary` | Mathlib | theorem | `Mathlib/Topology/Instances/CantorSet.lean`, line 289 | `thm:cantor-set-ternary` | Mathlib |  |
| `ofDigits_zero_two_sequence_mem_cantorSet` | Mathlib | theorem | `Mathlib/Topology/Instances/CantorSet.lean`, line 149 | `thm:cantor-set-ternary` | Mathlib |  |
| `ofDigits_zero_two_sequence_unique` | Mathlib | theorem | `Mathlib/Topology/Instances/CantorSet.lean`, line 170 | `thm:cantor-set-ternary` | Mathlib |  |
| `parallelogram_law_with_norm` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Basic.lean`, line 499 | `prop:parallelogram-law` | Mathlib |  |
| `perfectSpace_iff_forall_not_isolated` | Mathlib | theorem | `Mathlib/Topology/Perfect.lean`, line 279 | `def:perfect-set` | Mathlib |  |
| `preCantorSet` | Mathlib | def | `Mathlib/Topology/Instances/CantorSet.lean`, line 42 | `def:cantor-set` | Mathlib |  |
| `preCantorSet_antitone` | Mathlib | theorem | `Mathlib/Topology/Instances/CantorSet.lean`, line 92 | `prop:cantor-set-basic` | Mathlib |  |
| `preperfect_iff_nhds` | Mathlib | theorem | `Mathlib/Topology/Perfect.lean`, line 91 | `def:preperfect` | Mathlib |  |
| `preperfect_iff_perfect_closure` | Mathlib | theorem | `Mathlib/Topology/Perfect.lean`, line 147 | `thm:preperfect-iff-perfect-closure` | Mathlib |  |
| `properlyDiscontinuousSL2ZRange` | Mathlib | instance | `Mathlib/NumberTheory/ModularForms/ProperlyDiscontinuous.lean`, line 26 | `prop:discrete-subgroups-half-plane` | Mathlib |  |
| `properlyDiscontinuousSMul_iff` | Mathlib | lemma | `Mathlib/Topology/Algebra/ConstMulAction.lean`, line 555 | `def:properly-discontinuous-action` | Mathlib |  |
| `properlyDiscontinuousSMul_iff_properSMul` | Mathlib | theorem | `Mathlib/Topology/Algebra/ProperAction/CompactlyGenerated.lean`, line 95 | `prop:properly-discontinuous-proper` | Mathlib |  |
| `quarter_mem_cantorSet` | Mathlib | theorem | `Mathlib/Topology/Instances/CantorSet.lean`, line 80 | `prop:cantor-set-basic` | Mathlib |  |
| `re_inner_eq_norm_add_mul_self_sub_norm_sub_mul_self_div_four` | Mathlib | theorem | `Mathlib/Analysis/InnerProductSpace/Basic.lean`, line 541 | `prop:polarization` | Mathlib |  |
| `residual` | Mathlib | def | `Mathlib/Topology/GDelta/Basic.lean`, line 173 | `def:baire-property` | Mathlib |  |
| `residual_of_dense_Gδ` | Mathlib | theorem | `Mathlib/Topology/GDelta/Basic.lean`, line 184 | `prop:comeagre` | Mathlib |  |
| `residual_of_dense_open` | Mathlib | theorem | `Mathlib/Topology/GDelta/Basic.lean`, line 180 | `prop:comeagre` | Mathlib |  |
| `smul_connectedComponent` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/Basic.lean`, line 132 | `prop:identity-component` | Mathlib |  |
| `smul_eq_self_of_preimage_zpow_eq_self` | Mathlib | theorem | `Mathlib/Dynamics/FixedPoints/Prufer.lean`, line 36 | `prop:invariant-under-power-preimage` | Mathlib |  |
| `summable_iff_vanishing_norm` | Mathlib | theorem | `Mathlib/Analysis/Normed/Group/InfiniteSum.lean`, line 54 | `lem:unconditional-cauchy` | Mathlib |  |
| `t2Space_of_properlyDiscontinuousSMul_of_t2Space` | Mathlib | instance | `Mathlib/Topology/Algebra/ConstMulAction.lean`, line 622 | `prop:properly-discontinuous-quotient` | Mathlib |  |
| `toTopologicalSpace_prod` | Mathlib | theorem | `Mathlib/Topology/UniformSpace/Basic.lean`, line 1014 | `def:uniform-structure` | Mathlib |  |
| `uniformContinuous_inv` | Mathlib | theorem | `Mathlib/Topology/Algebra/IsUniformGroup/Defs.lean`, line 234 | `prop:uniform-groups` | Mathlib |  |
| `uniformContinuous_monoidHom_of_continuous` | Mathlib | theorem | `Mathlib/Topology/Algebra/IsUniformGroup/Defs.lean`, line 584 | `cor:uniform-homomorphisms` | Mathlib |  |
| `uniformContinuous_mul` | Mathlib | theorem | `Mathlib/Topology/Algebra/IsUniformGroup/Defs.lean`, line 255 | `prop:uniform-groups` | Mathlib |  |
| `uniformContinuous_of_continuousAt_one` | Mathlib | theorem | `Mathlib/Topology/Algebra/IsUniformGroup/Defs.lean`, line 558 | `cor:uniform-homomorphisms` | Mathlib |  |
| `uniformContinuous_prodMk` | Mathlib | theorem | `Mathlib/Topology/UniformSpace/Basic.lean`, line 992 | `def:uniform-structure` | Mathlib |  |
| `uniformity_prod` | Mathlib | theorem | `Mathlib/Topology/UniformSpace/Basic.lean`, line 888 | `def:uniform-structure` | Mathlib |  |
| `unitary` | Mathlib | def | `Mathlib/Algebra/Star/Unitary.lean`, line 38 | `def:self-adjoint-operator` | Mathlib |  |
| `upgradeStandardBorel` | Mathlib | def | `Mathlib/MeasureTheory/Constructions/Polish/Basic.lean`, line 101 | `def:standard-borel` | Mathlib |  |
| `zero_mem_cantorSet` | Mathlib | theorem | `Mathlib/Topology/Instances/CantorSet.lean`, line 90 | `prop:cantor-set-basic` | Mathlib |  |
| `BaireMeasurableSet.eventually_eventually_left_iff_mem_residual` | Tau Ceti | theorem | `TauCeti/Topology/Baire/KuratowskiUlam.lean`, line 198 | `thm:kuratowski-ulam` | Tau Ceti |  |
| `BaireMeasurableSet.eventually_eventually_right_iff_mem_residual` | Tau Ceti | theorem | `TauCeti/Topology/Baire/KuratowskiUlam.lean`, line 224 | `thm:kuratowski-ulam` | Tau Ceti |  |
| `FirstOrder.Language.BoundedFormulaInf` | Tau Ceti | inductive | `TauCeti/ModelTheory/Infinitary/Syntax.lean`, line 75 | `def:infinitary-logic` | Tau Ceti |  |
| `FirstOrder.Language.BoundedFormulaω` | Tau Ceti | abbrev | `TauCeti/ModelTheory/Infinitary/Syntax.lean`, line 94 | `def:infinitary-logic` | Tau Ceti |  |
| `MeasurableSet.exists_nat_bool_injection_of_not_countable` | Tau Ceti | theorem | `TauCeti/MeasureTheory/Constructions/Polish/Perfect.lean`, line 51 | `thm:perfect-set-borel` | Tau Ceti |  |
| `MeasurableSet.mk_eq_continuum_of_not_countable` | Tau Ceti | theorem | `TauCeti/MeasureTheory/Constructions/Polish/Perfect.lean`, line 63 | `thm:perfect-set-borel` | Tau Ceti |  |
| `MeasurableSet.vaughtTransform` | Tau Ceti | theorem | `TauCeti/SetTheory/Descriptive/VaughtTransform.lean`, line 153 | `thm:vaught` | Tau Ceti |  |
| `MeasureTheory.AnalyticSet.exists_measurable_uniformization` | Tau Ceti | theorem | `TauCeti/MeasureTheory/MeasurableSpace/Uniformization.lean`, line 131 | `thm:jankov-von-neumann` | Tau Ceti |  |
| `MeasureTheory.AnalyticSet.exists_nat_bool_injection_of_not_countable` | Tau Ceti | theorem | `TauCeti/SetTheory/Descriptive/PerfectSet.lean`, line 101 | `thm:perfect-set-analytic` | Tau Ceti |  |
| `MeasureTheory.analyticSet_setOf_orbitRel` | Tau Ceti | theorem | `TauCeti/MeasureTheory/Constructions/Polish/Analytic.lean`, line 225 | `prop:orbit-er-analytic` | Tau Ceti |  |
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
| `TauCeti.measurableSet_graph_iff_measurable` | Tau Ceti | theorem | `TauCeti/MeasureTheory/Constructions/Polish/Graph.lean`, line 160 | `thm:borel-graph` | Tau Ceti |  |
| `TauCeti.mycielski` | Tau Ceti | theorem | `TauCeti/Topology/Baire/Mycielski.lean`, line 166 | `thm:mycielski` | Tau Ceti |  |
| `TauCeti.not_isSmooth_eZero` | Tau Ceti | theorem | `TauCeti/SetTheory/Descriptive/EZero.lean`, line 207 | `prop:e0-not-smooth` | Tau Ceti |  |
| `TauCeti.realize_scottSentence_iff` | Tau Ceti | theorem | `TauCeti/ModelTheory/Scott/Isomorphism.lean`, line 79 | `thm:scott` | Tau Ceti |  |
| `TauCeti.scott_isomorphism` | Tau Ceti | theorem | `TauCeti/ModelTheory/Scott/Isomorphism.lean`, line 92 | `thm:scott` | Tau Ceti |  |
| `TauCeti.vitaliRel` | Tau Ceti | def | `TauCeti/SetTheory/Descriptive/Vitali.lean`, line 76 | `def:e0` | Tau Ceti |  |
