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
# The uniform boundedness principle and the open mapping theorem: proofs

Proofs of statements of `ModernMath.Statements.FunctionalAnalysis.BairePrinciples`, the
statement file of the ModernMath entry *The uniform boundedness principle and the open
mapping theorem* (`46-functional-analysis/02-baire-principles`). Each theorem here repeats
its statement there word for word, so that `lake comparator` can check that it proves
exactly that statement
(`formal/lean/comparator/46-functional-analysis/02-baire-principles.json`). This file
does not import the statement file, as the comparison requires.

The statements not proved here are `stated` until they are: they remain in the statement
file with `sorry`.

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
  _root_.banach_steinhaus h

/-- **Open mapping theorem** (ModernMath, `thm:open-mapping`): a surjective bounded operator
between Banach spaces maps the unit ball onto a set that contains a ball about zero, and
hence maps open sets to open sets. -/
theorem open_mapping [CompleteSpace E] [CompleteSpace F] (T : E →L[𝕜] F)
    (hT : Function.Surjective T) :
    (∃ c > 0, Metric.ball (0 : F) c ⊆ T '' Metric.ball 0 1) ∧ IsOpenMap T := by
  have hopen : IsOpenMap T := T.isOpenMap hT
  obtain ⟨c, hc, hsub⟩ :=
    Metric.isOpen_iff.mp (hopen _ (Metric.isOpen_ball (x := (0 : E)) (ε := 1))) 0
      ⟨0, Metric.mem_ball_self one_pos, map_zero T⟩
  exact ⟨⟨c, hc, hsub⟩, hopen⟩

/-- **Inverse mapping theorem** (ModernMath, `cor:inverse-mapping`, first assertion): a
bijective bounded operator between Banach spaces is an isomorphism. -/
theorem inverse_mapping [CompleteSpace E] [CompleteSpace F] (T : E →L[𝕜] F)
    (hT : Function.Bijective T) : ∃ e : E ≃L[𝕜] F, ⇑e = T :=
  ⟨(LinearEquiv.ofBijective (T : E →ₗ[𝕜] F) hT).toContinuousLinearEquivOfContinuous
    (by exact T.continuous), rfl⟩

/-- **Closed graph theorem** (ModernMath, `thm:closed-graph`): a linear map between Banach
spaces with closed graph is bounded. -/
theorem closed_graph [CompleteSpace E] [CompleteSpace F] (T : E →ₗ[𝕜] F)
    (hT : IsClosed (T.graph : Set (E × F))) : Continuous T :=
  T.continuous_of_isClosed_graph hT

/-- The sequential form of the closed graph theorem (ModernMath, `thm:closed-graph`): a
linear map `T` between Banach spaces is bounded as soon as `xₙ → 0` and `T xₙ → y` imply
`y = 0`. -/
theorem closed_graph_of_tendsto_zero [CompleteSpace E] [CompleteSpace F] (T : E →ₗ[𝕜] F)
    (h : ∀ (u : ℕ → E) (y : F), Tendsto u atTop (𝓝 0) → Tendsto (T ∘ u) atTop (𝓝 y) →
      y = 0) :
    Continuous T := by
  refine T.continuous_of_seq_closed_graph fun u x y hu hTu => ?_
  have h1 : Tendsto (fun n => u n - x) atTop (𝓝 0) := by
    simpa using hu.sub_const x
  have h2 : Tendsto (T ∘ fun n => u n - x) atTop (𝓝 (y - T x)) := by
    simpa [Function.comp_def] using hTu.sub_const (T x)
  exact sub_eq_zero.mp (h _ _ h1 h2)

end ModernMath
