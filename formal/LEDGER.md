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
declaration goes back to the first group until it is reviewed again. Only the person who
made a review records it (`formal/README.md`, "The ledger"); the proofs themselves are
checked by machine, by `lake comparator` (`.github/workflows/certify.yml`), whatever the
group.


## Summary

| | Mathlib | Tau Ceti | ModernMath | All |
|---|---:|---:|---:|---:|
| 1. Not reviewed by a person | 0 | 0 | 19 | 19 |
| 2. Reviewed by a person, or from Mathlib or Tau Ceti | 36 | 0 | 0 | 36 |

## 1. Not reviewed by a person (ModernMath)

| Declaration | Library | Kind | File | ModernMath statements | Review |
|---|---|---|---|---|---|
| `ModernMath.IsComplementedSubspace` | ModernMath | def | `ModernMath/Defs/FunctionalAnalysis/BairePrinciples.lean`, line 42 | `def:complemented-subspace` |  |
| `ModernMath.uniform_boundedness` | ModernMath | theorem | `ModernMath/Proofs/FunctionalAnalysis/BairePrinciples.lean`, line 42 | `thm:uniform-boundedness` |  |
| `ModernMath.open_mapping` | ModernMath | theorem | `ModernMath/Proofs/FunctionalAnalysis/BairePrinciples.lean`, line 49 | `thm:open-mapping` |  |
| `ModernMath.inverse_mapping` | ModernMath | theorem | `ModernMath/Proofs/FunctionalAnalysis/BairePrinciples.lean`, line 60 | `cor:inverse-mapping` |  |
| `ModernMath.closed_graph` | ModernMath | theorem | `ModernMath/Proofs/FunctionalAnalysis/BairePrinciples.lean`, line 67 | `thm:closed-graph` |  |
| `ModernMath.closed_graph_of_tendsto_zero` | ModernMath | theorem | `ModernMath/Proofs/FunctionalAnalysis/BairePrinciples.lean`, line 74 | `thm:closed-graph` |  |
| `ModernMath.uniform_boundedness` | ModernMath | theorem | `ModernMath/Statements/FunctionalAnalysis/BairePrinciples.lean`, line 57 | `thm:uniform-boundedness` |  |
| `ModernMath.uniform_boundedness_isMeagre` | ModernMath | theorem | `ModernMath/Statements/FunctionalAnalysis/BairePrinciples.lean`, line 64 | `thm:uniform-boundedness` |  |
| `ModernMath.banach_steinhaus_limit` | ModernMath | theorem | `ModernMath/Statements/FunctionalAnalysis/BairePrinciples.lean`, line 71 | `cor:banach-steinhaus` |  |
| `ModernMath.open_mapping` | ModernMath | theorem | `ModernMath/Statements/FunctionalAnalysis/BairePrinciples.lean`, line 80 | `thm:open-mapping` |  |
| `ModernMath.inverse_mapping` | ModernMath | theorem | `ModernMath/Statements/FunctionalAnalysis/BairePrinciples.lean`, line 87 | `cor:inverse-mapping` |  |
| `ModernMath.quotient_ker_equiv` | ModernMath | theorem | `ModernMath/Statements/FunctionalAnalysis/BairePrinciples.lean`, line 94 | `cor:inverse-mapping` |  |
| `ModernMath.norm_le_of_bounded_linearEquiv` | ModernMath | theorem | `ModernMath/Statements/FunctionalAnalysis/BairePrinciples.lean`, line 104 | `cor:inverse-mapping` |  |
| `ModernMath.closed_graph` | ModernMath | theorem | `ModernMath/Statements/FunctionalAnalysis/BairePrinciples.lean`, line 110 | `thm:closed-graph` |  |
| `ModernMath.closed_graph_of_tendsto_zero` | ModernMath | theorem | `ModernMath/Statements/FunctionalAnalysis/BairePrinciples.lean`, line 117 | `thm:closed-graph` |  |
| `ModernMath.isComplementedSubspace_iff` | ModernMath | theorem | `ModernMath/Statements/FunctionalAnalysis/BairePrinciples.lean`, line 126 | `prop:complemented-projections` |  |
| `ModernMath.complement_of_idempotent` | ModernMath | theorem | `ModernMath/Statements/FunctionalAnalysis/BairePrinciples.lean`, line 137 | `prop:complemented-projections` |  |
| `ModernMath.isBounded_iff_forall_dual` | ModernMath | theorem | `ModernMath/Statements/FunctionalAnalysis/BairePrinciples.lean`, line 152 | `cor:weakly-bounded` |  |
| `ModernMath.isBounded_iff_forall_apply` | ModernMath | theorem | `ModernMath/Statements/FunctionalAnalysis/BairePrinciples.lean`, line 159 | `cor:weakly-bounded` |  |

## 2. Reviewed by a person (ModernMath), or from Mathlib or Tau Ceti

| Declaration | Library | Kind | File | ModernMath statements | Review |
|---|---|---|---|---|---|
| `BaireSpace.of_completelyPseudoMetrizable` | Mathlib | instance | `Mathlib/Topology/Baire/CompleteMetrizable.lean`, line 30 | `thm:baire-category` | Mathlib |
| `CategoryTheory.Abelian` | Mathlib | class | `Mathlib/CategoryTheory/Abelian/Basic.lean`, line 111 | `def:abelian-category` | Mathlib |
| `CategoryTheory.Abelian.freyd_mitchell` | Mathlib | theorem | `Mathlib/CategoryTheory/Abelian/FreydMitchell.lean`, line 168 | `thm:freyd-mitchell` | Mathlib |
| `CategoryTheory.Abelian.ofCoimageImageComparisonIsIso` | Mathlib | def | `Mathlib/CategoryTheory/Abelian/Basic.lean`, line 259 | `def:abelian-category` | Mathlib |
| `CategoryTheory.Adjunction` | Mathlib | structure | `Mathlib/CategoryTheory/Adjunction/Basic.lean`, line 108 | `def:adjunction` | Mathlib |
| `CategoryTheory.Adjunction.homEquiv` | Mathlib | def | `Mathlib/CategoryTheory/Adjunction/Basic.lean`, line 159 | `def:adjunction` | Mathlib |
| `CategoryTheory.Adjunction.leftAdjoint_preservesColimits` | Mathlib | lemma | `Mathlib/CategoryTheory/Adjunction/Limits.lean`, line 87 | `thm:adjoints-preserve-limits` | Mathlib |
| `CategoryTheory.Adjunction.rightAdjoint_preservesLimits` | Mathlib | lemma | `Mathlib/CategoryTheory/Adjunction/Limits.lean`, line 197 | `thm:adjoints-preserve-limits` | Mathlib |
| `CategoryTheory.Category` | Mathlib | class | `Mathlib/CategoryTheory/Category/Basic.lean`, line 232 | `def:category` | Mathlib |
| `CategoryTheory.Functor` | Mathlib | structure | `Mathlib/CategoryTheory/Functor/Basic.lean`, line 40 | `def:functor` | Mathlib |
| `CategoryTheory.GrothendieckTopology` | Mathlib | structure | `Mathlib/CategoryTheory/Sites/Grothendieck.lean`, line 72 | `def:grothendieck-topology` | Mathlib |
| `CategoryTheory.Monad` | Mathlib | structure | `Mathlib/CategoryTheory/Monad/Basic.lean`, line 39 | `def:monad` | Mathlib |
| `CategoryTheory.Monad.createsGSplitCoequalizersOfMonadic` | Mathlib | def | `Mathlib/CategoryTheory/Monad/Monadicity.lean`, line 240 | `thm:beck-monadicity` | Mathlib |
| `CategoryTheory.Monad.monadicOfCreatesGSplitCoequalizers` | Mathlib | def | `Mathlib/CategoryTheory/Monad/Monadicity.lean`, line 353 | `thm:beck-monadicity` | Mathlib |
| `CategoryTheory.NatTrans` | Mathlib | structure | `Mathlib/CategoryTheory/NatTrans.lean`, line 53 | `def:natural-transformation` | Mathlib |
| `CategoryTheory.coyonedaEquiv` | Mathlib | def | `Mathlib/CategoryTheory/Yoneda.lean`, line 991 | `thm:yoneda` | Mathlib |
| `CategoryTheory.yonedaEquiv` | Mathlib | def | `Mathlib/CategoryTheory/Yoneda.lean`, line 717 | `thm:yoneda` | Mathlib |
| `CategoryTheory.yonedaLemma` | Mathlib | def | `Mathlib/CategoryTheory/Yoneda.lean`, line 831 | `thm:yoneda` | Mathlib |
| `ContinuousLinearMap.exists_preimage_norm_le` | Mathlib | theorem | `Mathlib/Analysis/Normed/Operator/Banach.lean`, line 165 | `thm:open-mapping` | Mathlib |
| `ContinuousLinearMap.isOpenMap` | Mathlib | theorem | `Mathlib/Analysis/Normed/Operator/Banach.lean`, line 232 | `thm:open-mapping` | Mathlib |
| `IsSemisimpleRing` | Mathlib | abbrev | `Mathlib/RingTheory/SimpleModule/Basic.lean`, line 79 | `def:semisimple-ring` | Mathlib |
| `IsSemisimpleRing.exists_algEquiv_pi_matrix_divisionRing` | Mathlib | theorem | `Mathlib/RingTheory/SimpleModule/WedderburnArtin.lean`, line 197 | `thm:wedderburn-artin` | Mathlib |
| `IsSemisimpleRing.exists_ringEquiv_pi_matrix_divisionRing` | Mathlib | theorem | `Mathlib/RingTheory/SimpleModule/WedderburnArtin.lean`, line 229 | `thm:wedderburn-artin` | Mathlib |
| `LinearMap.continuous_of_isClosed_graph` | Mathlib | theorem | `Mathlib/Analysis/Normed/Operator/Banach.lean`, line 544 | `thm:closed-graph` | Mathlib |
| `MonoidAlgebra.Submodule.exists_isCompl` | Mathlib | theorem | `Mathlib/RepresentationTheory/Maschke.lean`, line 163 | `thm:maschke` | Mathlib |
| `MonoidHom.isOpenMap_of_sigmaCompact` | Mathlib | theorem | `Mathlib/Topology/Algebra/Group/OpenMapping.lean`, line 114 | `thm:open-mapping-locally-compact` | Mathlib |
| `Submodule.eq_bot_of_le_smul_of_le_jacobson` | Mathlib | theorem | `Mathlib/RingTheory/Nakayama.lean`, line 120 | `thm:nakayama` | Mathlib |
| `WeakDual.isCompact_closedBall` | Mathlib | theorem | `Mathlib/Analysis/Normed/Module/WeakDual.lean`, line 271 | `thm:banach-alaoglu` | Mathlib |
| `banach_steinhaus` | Mathlib | theorem | `Mathlib/Analysis/Normed/Operator/BanachSteinhaus.lean`, line 40 | `thm:uniform-boundedness` | Mathlib |
| `closure_convexHull_extremePoints` | Mathlib | theorem | `Mathlib/Analysis/Convex/KreinMilman.lean`, line 95 | `thm:krein-milman` | Mathlib |
| `dense_iInter_of_isOpen` | Mathlib | theorem | `Mathlib/Topology/Baire/Lemmas.lean`, line 167 | `thm:baire-category` | Mathlib |
| `exists_extension_norm_eq` | Mathlib | theorem | `Mathlib/Analysis/Normed/Module/HahnBanach.lean`, line 43 | `thm:hahn-banach` | Mathlib |
| `gelfandStarTransform` | Mathlib | def | `Mathlib/Analysis/CStarAlgebra/GelfandDuality.lean`, line 191 | `thm:commutative-gelfand-naimark` | Mathlib |
| `hahnEmbedding_isOrderedAddMonoid` | Mathlib | theorem | `Mathlib/RingTheory/HahnSeries/HahnEmbedding.lean`, line 58 | `thm:hahn` | Mathlib |
| `jacobson_density` | Mathlib | theorem | `Mathlib/RingTheory/SimpleModule/Basic.lean`, line 567 | `thm:jacobson-density` | Mathlib |
| `littleWedderburn` | Mathlib | instance | `Mathlib/RingTheory/LittleWedderburn.lean`, line 168 | `thm:wedderburn-little` | Mathlib |
