/-
Copyright (c) 2026 Martino Lupini. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Martino Lupini
-/
module

public import ModernMath.Defs.MathematicalLogic.BorelReducibility
public import Mathlib.Topology.MetricSpace.Polish
public import TauCeti.SetTheory.Descriptive.BorelReducibility

/-!
# Borel reducibility: statements

Results of the ModernMath entry *Borel reducibility*
(`03-mathematical-logic/09-borel-reducibility`,
<https://modernmath.com/mathematical-logic/borel-reducibility>), stated in the terms of
Mathlib and Tau Ceti, each with `sorry` in place of its proof. This is the file that a
person reads against the entry; `ModernMath.Proofs.MathematicalLogic.BorelReducibility`
proves the same statements, and `lake comparator` checks that it proves exactly these
(`formal/lean/comparator/03-mathematical-logic/09-borel-reducibility.json`).

The equivalence relations of the entry are `Setoid`s, and its smooth relations are Tau
Ceti's `Setoid.IsSmooth`: Borel reducible to equality on `ℕ → Bool`, that is, on `2^ℕ`
(`def:smooth`). A Polish space carries its Borel σ-algebra (`[BorelSpace X]`).

## Main statements

* `ModernMath.not_isSmooth_of_isGenericallyErgodic`: `prop:generically-ergodic-not-smooth`.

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
    ¬ E.IsSmooth :=
  sorry

end ModernMath
