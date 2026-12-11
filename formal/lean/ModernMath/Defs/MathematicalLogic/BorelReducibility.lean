/-
Copyright (c) 2026 Martino Lupini. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Martino Lupini
-/
module

public import Mathlib.Order.Setoid.Basic
public import Mathlib.MeasureTheory.MeasurableSpace.Defs
public import Mathlib.Topology.GDelta.Basic

/-!
# Borel reducibility

The definition of the ModernMath entry *Borel reducibility*
(`03-mathematical-logic/09-borel-reducibility`,
<https://modernmath.com/mathematical-logic/borel-reducibility>) that neither Mathlib nor
Tau Ceti has. The statement and proof files of the entry both import this file, so that
the statements they compare use the same definition.

## Main definitions

* `ModernMath.IsGenericallyErgodic`: every invariant Borel set is meagre or comeagre
  (`def:generically-ergodic`).

## Implementation notes

The entry's smooth equivalence relations (`def:smooth`), those Borel reducible to equality
on `2^ℕ`, are Tau Ceti's `Setoid.IsSmooth`, which asks for a reduction to equality on
`ℕ → Bool`.

The Borel sets of `X` are the measurable sets of a measurable structure on `X`: the
statements that use this definition assume `[BorelSpace X]`, so that the measurable sets
are exactly the Borel sets.

Written with the assistance of an AI model (Claude, by Anthropic).
-/

@[expose] public section

open Topology

namespace ModernMath

variable {X : Type*} [TopologicalSpace X] [MeasurableSpace X]

/-- An equivalence relation `E` on a topological space is *generically ergodic* if every
`E`-invariant Borel set is meagre or comeagre (ModernMath, `def:generically-ergodic`). A set
`s` is `E`-invariant if it contains, with each of its points, every point `E`-equivalent to
it. -/
def IsGenericallyErgodic (E : Setoid X) : Prop :=
  ∀ s : Set X, MeasurableSet s → (∀ x y, E x y → x ∈ s → y ∈ s) →
    IsMeagre s ∨ s ∈ residual X

end ModernMath
