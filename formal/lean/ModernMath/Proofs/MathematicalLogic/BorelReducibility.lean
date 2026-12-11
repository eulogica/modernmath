/-
Copyright (c) 2026 Martino Lupini. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Martino Lupini
-/
module

public import ModernMath.Defs.MathematicalLogic.BorelReducibility
public import Mathlib.Topology.Baire.CompleteMetrizable
public import Mathlib.Topology.MetricSpace.Polish
public import TauCeti.SetTheory.Descriptive.BorelReducibility
public import TauCeti.SetTheory.Descriptive.GenericErgodicity

/-!
# Borel reducibility: proofs

Proofs of statements of `ModernMath.Statements.MathematicalLogic.BorelReducibility`, the
statement file of the ModernMath entry *Borel reducibility*
(`03-mathematical-logic/09-borel-reducibility`). Each theorem here repeats its statement
there word for word, so that `lake comparator` can check that it proves exactly that
statement (`formal/lean/comparator/03-mathematical-logic/09-borel-reducibility.json`).
This file does not import the statement file, as the comparison requires.

## Implementation notes

The proof follows the entry. Tau Ceti proves the case in which every class is meagre
(`Setoid.not_countablySeparated_quotient_of_isMeagre_or_mem_residual`), with smoothness as
countable separation of the quotient (`Setoid.isSmooth_iff_countablySeparated`). The
remaining step is that of the entry: the classes of a smooth relation are Borel
(`Setoid.IsSmooth.measurableSet_setOf`), so, being invariant and not comeagre, they are
meagre.

Written with the assistance of an AI model (Claude, by Anthropic).
-/

public section

open Topology

namespace ModernMath

/-- **Generically ergodic relations are not smooth** (ModernMath,
`prop:generically-ergodic-not-smooth`): an equivalence relation on a nonempty Polish space
that is generically ergodic and has no comeagre class is not smooth. -/
theorem not_isSmooth_of_isGenericallyErgodic {X : Type*} [TopologicalSpace X] [PolishSpace X]
    [MeasurableSpace X] [BorelSpace X] [Nonempty X] (E : Setoid X)
    (hE : IsGenericallyErgodic E) (hclass : ∀ x, {y | E x y} ∉ residual X) :
    ¬ E.IsSmooth := by
  intro hsmooth
  -- The classes of a smooth relation are Borel, and they are invariant, so each is meagre.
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

end ModernMath
