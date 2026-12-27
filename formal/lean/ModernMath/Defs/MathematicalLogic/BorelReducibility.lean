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

* `ModernMath.IsGenericallyErgodic`: every invariant measurable set is meagre or comeagre.

## Implementation notes

The topology determines meagreness and comeagreness. The measurable structure determines
which invariant sets we test and which maps to Cantor space count as measurable reductions
in Tau Ceti's `Setoid.IsSmooth`. These structures need not be compatible. On a Polish space
with its Borel σ-algebra this gives the entry's generic ergodicity and smoothness.

Written with the assistance of Claude (Anthropic) and ChatGPT (OpenAI).
-/

@[expose] public section

open Topology

namespace ModernMath

variable {X : Type*} [TopologicalSpace X] [MeasurableSpace X]

/-- An equivalence relation `E` is *generically ergodic* for the given measurable structure
if every `E`-invariant measurable set is meagre or comeagre. A set is invariant if it is a
union of classes. On a Polish space with its Borel σ-algebra this is the definition in
ModernMath, `def:generically-ergodic`. -/
def IsGenericallyErgodic (E : Setoid X) : Prop :=
  ∀ s : Set X, MeasurableSet s → (∀ x y, E x y → x ∈ s → y ∈ s) →
    IsMeagre s ∨ s ∈ residual X

end ModernMath
