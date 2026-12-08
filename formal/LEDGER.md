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
| 2. Reviewed by a person, or from Mathlib or Tau Ceti | 36 | 62 | 0 | 98 |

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
| `BaireSpace.of_completelyPseudoMetrizable` | Mathlib | instance | `Mathlib/Topology/Baire/CompleteMetrizable.lean`, line 30 | `thm:baire-category` | Mathlib |  |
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
| `ContinuousLinearMap.exists_preimage_norm_le` | Mathlib | theorem | `Mathlib/Analysis/Normed/Operator/Banach.lean`, line 165 | `thm:open-mapping` | Mathlib |  |
| `ContinuousLinearMap.isOpenMap` | Mathlib | theorem | `Mathlib/Analysis/Normed/Operator/Banach.lean`, line 232 | `thm:open-mapping` | Mathlib |  |
| `IsSemisimpleRing` | Mathlib | abbrev | `Mathlib/RingTheory/SimpleModule/Basic.lean`, line 79 | `def:semisimple-ring` | Mathlib |  |
| `IsSemisimpleRing.exists_algEquiv_pi_matrix_divisionRing` | Mathlib | theorem | `Mathlib/RingTheory/SimpleModule/WedderburnArtin.lean`, line 197 | `thm:wedderburn-artin` | Mathlib |  |
| `IsSemisimpleRing.exists_ringEquiv_pi_matrix_divisionRing` | Mathlib | theorem | `Mathlib/RingTheory/SimpleModule/WedderburnArtin.lean`, line 229 | `thm:wedderburn-artin` | Mathlib |  |
| `LinearMap.continuous_of_isClosed_graph` | Mathlib | theorem | `Mathlib/Analysis/Normed/Operator/Banach.lean`, line 544 | `thm:closed-graph` | Mathlib |  |
| `MonoidAlgebra.Submodule.exists_isCompl` | Mathlib | theorem | `Mathlib/RepresentationTheory/Maschke.lean`, line 163 | `thm:maschke` | Mathlib |  |
| `MonoidHom.isOpenMap_of_sigmaCompact` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/OpenMapping.lean`, line 114 | `thm:open-mapping-locally-compact` | Mathlib |  |
| `Submodule.eq_bot_of_le_smul_of_le_jacobson` | Mathlib | theorem | `Mathlib/RingTheory/Nakayama.lean`, line 120 | `thm:nakayama` | Mathlib |  |
| `WeakDual.isCompact_closedBall` | Mathlib | theorem | `Mathlib/Analysis/Normed/Module/WeakDual.lean`, line 271 | `thm:banach-alaoglu` | Mathlib |  |
| `banach_steinhaus` | Mathlib | theorem | `Mathlib/Analysis/Normed/Operator/BanachSteinhaus.lean`, line 40 | `thm:uniform-boundedness` | Mathlib |  |
| `closure_convexHull_extremePoints` | Mathlib | theorem | `Mathlib/Analysis/Convex/KreinMilman.lean`, line 95 | `thm:krein-milman` | Mathlib |  |
| `dense_iInter_of_isOpen` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 167 | `thm:baire-category` | Mathlib |  |
| `exists_extension_norm_eq` | Mathlib | theorem | `Mathlib/Analysis/Normed/Module/HahnBanach.lean`, line 43 | `thm:hahn-banach` | Mathlib |  |
| `gelfandStarTransform` | Mathlib | def | `Mathlib/Analysis/CStarAlgebra/GelfandDuality.lean`, line 191 | `thm:commutative-gelfand-naimark` | Mathlib |  |
| `hahnEmbedding_isOrderedAddMonoid` | Mathlib | theorem | `Mathlib/RingTheory/HahnSeries/HahnEmbedding.lean`, line 58 | `thm:hahn` | Mathlib |  |
| `jacobson_density` | Mathlib | theorem | `Mathlib/RingTheory/SimpleModule/Basic.lean`, line 567 | `thm:jacobson-density` | Mathlib |  |
| `littleWedderburn` | Mathlib | instance | `Mathlib/RingTheory/LittleWedderburn.lean`, line 168 | `thm:wedderburn-little` | Mathlib |  |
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
