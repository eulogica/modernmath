/-
Copyright (c) 2026 Martino Lupini. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Martino Lupini
-/
module

public import ModernMath.Defs.MathematicalLogic.BorelReducibility
public import Mathlib.MeasureTheory.Constructions.BorelSpace.Basic
public import Mathlib.Topology.Baire.CompleteMetrizable
public import Mathlib.Topology.MetricSpace.Polish
public import TauCeti.SetTheory.Descriptive.BorelReducibility
public import TauCeti.SetTheory.Descriptive.GenericErgodicity

/-!
# Borel reducibility: proofs

Proofs of statements of `ModernMath.Statements.MathematicalLogic.BorelReducibility`, the
statement file of the ModernMath entry *Borel reducibility*
(`03-mathematical-logic/09-borel-reducibility`). Each tagged theorem repeats its statement
there word for word, so that `lake comparator` can check that it proves exactly that
statement (`formal/lean/comparator/03-mathematical-logic/09-borel-reducibility.json`).
This file does not import the statement file, as the comparison requires.

## Implementation notes

The auxiliary theorem works on a nonempty Baire space with any measurable structure.
Smoothness makes the graph measurable, hence its sections are measurable. Each class
is therefore meagre by generic ergodicity and the exclusion of comeagre classes.
Tau Ceti then rules out countable separation of the quotient, contradicting smoothness.
The tagged theorem specialises both predicates to the Borel σ-algebra of a Polish space.

Written with the assistance of Claude (Anthropic) and ChatGPT (OpenAI).
-/

public section

open Topology

namespace ModernMath

/-- On a nonempty Baire space with any measurable structure, a generically ergodic
relation with no comeagre class admits no measurable reduction to equality on Cantor space. -/
theorem IsGenericallyErgodic.not_isSmooth {X : Type*} [TopologicalSpace X] [BaireSpace X]
    [MeasurableSpace X] [Nonempty X] {E : Setoid X} (hE : IsGenericallyErgodic E)
    (hclass : ∀ x, {y | E x y} ∉ residual X) : ¬ E.IsSmooth := by
  intro hsmooth
  -- Each class is an invariant measurable section of the graph.
  have hmeagre : ∀ x, IsMeagre {y | E x y} := by
    intro x
    have hm : MeasurableSet {y | E x y} :=
      measurable_prodMk_left (x := x) hsmooth.measurableSet_setOf
    have hinv : ∀ y z, E y z → y ∈ {y | E x y} → z ∈ {y | E x y} :=
      fun y z hyz (hy : E x y) => (E.iseqv.trans hy hyz : E x z)
    exact (hE _ hm hinv).resolve_right (hclass x)
  -- Tau Ceti proves the case in which every class is meagre.
  refine Setoid.not_countablySeparated_quotient_of_isMeagre_or_mem_residual E hmeagre
    (fun s hs => hE _ (measurable_quotient_mk'' hs) fun x y hxy hx => ?_)
    (Setoid.isSmooth_iff_countablySeparated.1 hsmooth)
  have hxy' : Quotient.mk E x = Quotient.mk E y := Quotient.sound hxy
  change Quotient.mk E y ∈ s
  rw [← hxy']
  exact hx

/-- **Generically ergodic relations are not smooth** (ModernMath,
`prop:generically-ergodic-not-smooth`): on a nonempty Polish space, if every invariant
Borel set is meagre or comeagre and no class is comeagre, there is no Borel reduction to
equality on Cantor space. -/
theorem not_isSmooth_of_isGenericallyErgodic {X : Type*} [t : TopologicalSpace X] [PolishSpace X]
    [Nonempty X] (E : Setoid X) (hE : @IsGenericallyErgodic X t (borel X) E)
    (hclass : ∀ x, {y | E x y} ∉ residual X) :
    ¬ @Setoid.IsSmooth X (borel X) E :=
  @IsGenericallyErgodic.not_isSmooth X t inferInstance (borel X) inferInstance E hE hclass

end ModernMath
