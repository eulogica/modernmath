/-
Copyright (c) 2026 Martino Lupini. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Martino Lupini
-/
module

public import ModernMath.Defs.MathematicalLogic.BorelReducibility
public import Mathlib.MeasureTheory.Constructions.BorelSpace.Basic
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

The entry uses the Borel σ-algebra of the Polish space `X`. We pass `borel X` explicitly
both to `IsGenericallyErgodic`, which tests invariant Borel sets, and to `Setoid.IsSmooth`,
which asks for a Borel reduction to equality on `ℕ → Bool` (the entry's `2^ℕ`).

## Main statements

* `ModernMath.not_isSmooth_of_isGenericallyErgodic`: `prop:generically-ergodic-not-smooth`.

Written with the assistance of Claude (Anthropic) and ChatGPT (OpenAI).
-/

public section

open Topology

namespace ModernMath

/-- **Generically ergodic relations are not smooth** (ModernMath,
`prop:generically-ergodic-not-smooth`): on a nonempty Polish space, if every invariant
Borel set is meagre or comeagre and no class is comeagre, there is no Borel reduction to
equality on Cantor space. -/
theorem not_isSmooth_of_isGenericallyErgodic {X : Type*} [t : TopologicalSpace X] [PolishSpace X]
    [Nonempty X] (E : Setoid X) (hE : @IsGenericallyErgodic X t (borel X) E)
    (hclass : ∀ x, {y | E x y} ∉ residual X) :
    ¬ @Setoid.IsSmooth X (borel X) E :=
  sorry

end ModernMath
