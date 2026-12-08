/-
Copyright (c) 2026 Martino Lupini. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Martino Lupini
-/
module

public import ModernMath.Defs.FunctionalAnalysis.BairePrinciples
public import Mathlib.Analysis.Normed.Operator.BanachSteinhaus
public import Mathlib.Analysis.Normed.Group.Quotient
public import Mathlib.Analysis.RCLike.Basic
public import Mathlib.Topology.GDelta.Basic

/-!
# The uniform boundedness principle and the open mapping theorem: statements

The results of the ModernMath entry *The uniform boundedness principle and the open
mapping theorem* (`46-functional-analysis/02-baire-principles`,
<https://modernmath.com/functional-analysis/baire-principles>), stated in the terms of
Mathlib, each with `sorry` in place of its proof. This is the file that a person reads
against the entry; `ModernMath.Proofs.FunctionalAnalysis.BairePrinciples` proves the
same statements, and `lake comparator` checks that it proves exactly these
(`formal/lean/comparator/46-functional-analysis/02-baire-principles.json`).

The entry works with Banach spaces over the real or complex numbers; most statements
here hold over any nontrivially normed field, and are stated so.

## Main statements

* `ModernMath.uniform_boundedness`, `ModernMath.uniform_boundedness_isMeagre`:
  `thm:uniform-boundedness`.
* `ModernMath.banach_steinhaus_limit`: `cor:banach-steinhaus`.
* `ModernMath.isBounded_iff_forall_dual`, `ModernMath.isBounded_iff_forall_apply`:
  `cor:weakly-bounded`.
* `ModernMath.open_mapping`: `thm:open-mapping`.
* `ModernMath.inverse_mapping`, `ModernMath.quotient_ker_equiv`,
  `ModernMath.norm_le_of_bounded_linearEquiv`: `cor:inverse-mapping`.
* `ModernMath.closed_graph`, `ModernMath.closed_graph_of_tendsto_zero`:
  `thm:closed-graph`.
* `ModernMath.isComplementedSubspace_iff`, `ModernMath.complement_of_idempotent`:
  `prop:complemented-projections`.

Written with the assistance of an AI model (Claude, by Anthropic).
-/

public section

open Filter Topology

namespace ModernMath

variable {𝕜 E F : Type*} [NontriviallyNormedField 𝕜]
  [NormedAddCommGroup E] [NormedSpace 𝕜 E] [NormedAddCommGroup F] [NormedSpace 𝕜 F]

/-- **Uniform boundedness principle** (ModernMath, `thm:uniform-boundedness`): a family of
bounded operators from a Banach space that is bounded at every point is bounded in norm. -/
theorem uniform_boundedness {ι : Type*} [CompleteSpace E] (T : ι → E →L[𝕜] F)
    (h : ∀ x, ∃ C, ∀ i, ‖T i x‖ ≤ C) : ∃ C, ∀ i, ‖T i‖ ≤ C :=
  sorry

/-- The second assertion of the uniform boundedness principle (ModernMath,
`thm:uniform-boundedness`): if a family of bounded operators from a Banach space is not
bounded in norm, the points where it is bounded form a meagre set. -/
theorem uniform_boundedness_isMeagre {ι : Type*} [CompleteSpace E] (T : ι → E →L[𝕜] F)
    (hT : ¬ ∃ C, ∀ i, ‖T i‖ ≤ C) : IsMeagre {x : E | ∃ C, ∀ i, ‖T i x‖ ≤ C} :=
  sorry

/-- **Banach–Steinhaus** (ModernMath, `cor:banach-steinhaus`): the pointwise limit of a
sequence of bounded operators between Banach spaces is a bounded operator, the sequence is
bounded in norm, and the norm of the limit is at most the lower limit of the norms. -/
theorem banach_steinhaus_limit [CompleteSpace E] [CompleteSpace F] (T : ℕ → E →L[𝕜] F)
    (f : E → F) (hf : ∀ x, Tendsto (fun n => T n x) atTop (𝓝 (f x))) :
    (∃ C, ∀ n, ‖T n‖ ≤ C) ∧
      ∃ S : E →L[𝕜] F, ⇑S = f ∧ ‖S‖ ≤ liminf (fun n => ‖T n‖) atTop :=
  sorry

/-- **Open mapping theorem** (ModernMath, `thm:open-mapping`): a surjective bounded operator
between Banach spaces maps the unit ball onto a set that contains a ball about zero, and
hence maps open sets to open sets. -/
theorem open_mapping [CompleteSpace E] [CompleteSpace F] (T : E →L[𝕜] F)
    (hT : Function.Surjective T) :
    (∃ c > 0, Metric.ball (0 : F) c ⊆ T '' Metric.ball 0 1) ∧ IsOpenMap T :=
  sorry

/-- **Inverse mapping theorem** (ModernMath, `cor:inverse-mapping`, first assertion): a
bijective bounded operator between Banach spaces is an isomorphism. -/
theorem inverse_mapping [CompleteSpace E] [CompleteSpace F] (T : E →L[𝕜] F)
    (hT : Function.Bijective T) : ∃ e : E ≃L[𝕜] F, ⇑e = T :=
  sorry

/-- The second assertion of the inverse mapping theorem (ModernMath, `cor:inverse-mapping`):
a surjective bounded operator between Banach spaces induces an isomorphism of the quotient
by its kernel onto its target. -/
theorem quotient_ker_equiv [CompleteSpace E] [CompleteSpace F] (T : E →L[𝕜] F)
    (hT : Function.Surjective T) :
    ∃ e : (E ⧸ LinearMap.ker (T : E →ₗ[𝕜] F)) ≃L[𝕜] F,
      ∀ x : E, e (Submodule.Quotient.mk x) = T x :=
  sorry

/-- The third assertion of the inverse mapping theorem (ModernMath, `cor:inverse-mapping`),
for a vector space complete for two norms, given as two Banach spaces and a linear
bijection `e` between them: if one norm is dominated by the other, the two are
equivalent. -/
theorem norm_le_of_bounded_linearEquiv [CompleteSpace E] [CompleteSpace F] (e : E ≃ₗ[𝕜] F)
    (he : ∃ C, ∀ x, ‖e x‖ ≤ C * ‖x‖) : ∃ C', ∀ x, ‖x‖ ≤ C' * ‖e x‖ :=
  sorry

/-- **Closed graph theorem** (ModernMath, `thm:closed-graph`): a linear map between Banach
spaces with closed graph is bounded. -/
theorem closed_graph [CompleteSpace E] [CompleteSpace F] (T : E →ₗ[𝕜] F)
    (hT : IsClosed (T.graph : Set (E × F))) : Continuous T :=
  sorry

/-- The sequential form of the closed graph theorem (ModernMath, `thm:closed-graph`): a
linear map `T` between Banach spaces is bounded as soon as `xₙ → 0` and `T xₙ → y` imply
`y = 0`. -/
theorem closed_graph_of_tendsto_zero [CompleteSpace E] [CompleteSpace F] (T : E →ₗ[𝕜] F)
    (h : ∀ (u : ℕ → E) (y : F), Tendsto u atTop (𝓝 0) → Tendsto (T ∘ u) atTop (𝓝 y) →
      y = 0) :
    Continuous T :=
  sorry

/-- Complemented subspaces and projections (ModernMath, `prop:complemented-projections`):
a closed subspace of a Banach space is complemented if and only if it is the range of a
bounded idempotent operator. -/
theorem isComplementedSubspace_iff [CompleteSpace E] (Y : Submodule 𝕜 E)
    (hY : IsClosed (Y : Set E)) :
    IsComplementedSubspace Y ↔
      ∃ P : E →L[𝕜] E, P.comp P = P ∧ LinearMap.range (P : E →ₗ[𝕜] E) = Y :=
  sorry

/-- Complemented subspaces and projections, second assertion (ModernMath,
`prop:complemented-projections`): for a bounded idempotent operator `P` on a Banach space,
the kernel of `P` is a closed complement of its range, the sum map from the product of the
range and the kernel is an isomorphism, and the kernel is isomorphic to the quotient by the
range. -/
theorem complement_of_idempotent [CompleteSpace E] (P : E →L[𝕜] E) (hP : P.comp P = P) :
    IsClosed (LinearMap.ker (P : E →ₗ[𝕜] E) : Set E) ∧
      IsCompl (LinearMap.range (P : E →ₗ[𝕜] E)) (LinearMap.ker (P : E →ₗ[𝕜] E)) ∧
      (∃ e : (LinearMap.range (P : E →ₗ[𝕜] E) × LinearMap.ker (P : E →ₗ[𝕜] E)) ≃L[𝕜] E,
        ∀ y z, e (y, z) = (y : E) + z) ∧
      Nonempty (LinearMap.ker (P : E →ₗ[𝕜] E) ≃L[𝕜] (E ⧸ LinearMap.range (P : E →ₗ[𝕜] E))) :=
  sorry

section Dual

variable {𝕂 X : Type*} [RCLike 𝕂] [NormedAddCommGroup X] [NormedSpace 𝕂 X]

/-- Weakly bounded sets are bounded (ModernMath, `cor:weakly-bounded`, first assertion): a
subset of a normed space is bounded if and only if its image under every bounded linear
functional is bounded. -/
theorem isBounded_iff_forall_dual (A : Set X) :
    Bornology.IsBounded A ↔ ∀ f : X →L[𝕂] 𝕂, Bornology.IsBounded (f '' A) :=
  sorry

/-- Weak* bounded sets of functionals are bounded (ModernMath, `cor:weakly-bounded`, second
assertion): a set of bounded linear functionals on a Banach space is bounded if and only if
it is bounded at every point. -/
theorem isBounded_iff_forall_apply [CompleteSpace X] (B : Set (X →L[𝕂] 𝕂)) :
    Bornology.IsBounded B ↔
      ∀ x : X, Bornology.IsBounded ((fun f : X →L[𝕂] 𝕂 => f x) '' B) :=
  sorry

end Dual

end ModernMath
