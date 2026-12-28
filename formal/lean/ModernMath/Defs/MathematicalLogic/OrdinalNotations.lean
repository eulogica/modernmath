/-
Copyright (c) 2026 Martino Lupini. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Martino Lupini
-/
module

public import Mathlib.SetTheory.Ordinal.Notation

/-!
# Ordinal notations

The definitions of the ModernMath entry *Ordinal notations and fundamental sequences*
(`03-mathematical-logic/58-ordinal-notations`,
<https://modernmath.com/mathematical-logic/ordinal-notations>) that Mathlib does not have.
The statement and proof files of the entry both import this file, so that the statements
they compare use the same definitions.

## Main definitions

* `ModernMath.ONote.coeffNorm`: the largest coefficient `c(α)` of a notation.
* `ModernMath.ONote.height`: the height `h(α)` of a notation.

The entry defines both numbers in the statement of its theorem on the growth along the
fast-growing hierarchy (`thm:fast-growing-domination`).

## Implementation notes

The entry defines `c(α)` and `h(α)` for an ordinal `α < ε₀` by recursion on its Cantor normal
form `ω ^ α₁ * m₁ + ⋯ + ω ^ αₖ * mₖ`. Here they are defined for every notation
`ONote.oadd e n a`, that is `ω ^ e * n + a`, by recursion on the notation. For a notation in
normal form, which is the Cantor normal form of its value, the two definitions agree: the
recursion through `a` runs over the remaining terms `ω ^ αᵢ * mᵢ`, and
`max (height e + 1) (height a)` is `1 + max h(αᵢ)` over all the exponents.

Written with the assistance of an AI model (Claude, by Anthropic).
-/

@[expose] public section

open ONote

namespace ModernMath.ONote

/-- The largest coefficient `c(α)` of a notation, at any depth: `c(0) = 0`, and `c(ω ^ e * n + a)`
is the largest of `n`, `c(e)` and `c(a)` (ModernMath, `thm:fast-growing-domination`). -/
def coeffNorm (o : ONote) : ℕ :=
  match o with
  | ONote.zero => 0
  | ONote.oadd e n a => max (n : ℕ) (max (coeffNorm e) (coeffNorm a))

/-- The height `h(α)` of a notation, the height of its tower of exponents: `h(0) = 0`, and
`h(ω ^ e * n + a)` is the larger of `h(e) + 1` and `h(a)`
(ModernMath, `thm:fast-growing-domination`). -/
def height (o : ONote) : ℕ :=
  match o with
  | ONote.zero => 0
  | ONote.oadd e _ a => max (height e + 1) (height a)

end ModernMath.ONote
