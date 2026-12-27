/-
Copyright (c) 2026 Martino Lupini. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Martino Lupini
-/
module

public import ModernMath.Defs.MathematicalLogic.OrdinalNotations

/-!
# Ordinal notations: statements

Results of the ModernMath entry *Ordinal notations and fundamental sequences*
(`03-mathematical-logic/58-ordinal-notations`,
<https://modernmath.com/mathematical-logic/ordinal-notations>), stated in the terms of
Mathlib, each with `sorry` in place of its proof. This is the file that a person reads
against the entry; `ModernMath.Proofs.MathematicalLogic.OrdinalNotations` proves the same
statements, and `lake comparator` checks that it proves exactly these
(`formal/lean/comparator/03-mathematical-logic/58-ordinal-notations.json`).

The entry states its results for the ordinals below `ε₀`. Mathlib defines the standard
fundamental sequences and the fast-growing hierarchy for notations (`ONote.fundamentalSequence`,
`ONote.fastGrowing`), so the statements here are for notations in normal form (`ONote.NF`),
compared by their values (`α < β` means `α.repr < β.repr`). Every ordinal below `ε₀` is the
value of exactly one notation in normal form (`thm:ordinal-notation-values`), which Mathlib does
not prove; through it, the statements here are those of the entry. The function with the index
`ε₀` is `ONote.fastGrowingε₀`, and `c` and `h` are `ModernMath.ONote.coeffNorm` and
`ModernMath.ONote.height`.

## Main statements

The parts of `thm:fast-growing-domination`:

* `ModernMath.ONote.fastGrowing_lt_fastGrowing`: the threshold `max {2, c(α)}` for `β < ε₀`;
* `ModernMath.ONote.fastGrowing_lt_fastGrowingε₀`: the threshold `max {2, c(α), h(α) + 1}` for
  `β = ε₀`;
* `ModernMath.ONote.isLeast_fastGrowing_lt_fastGrowing` and
  `ModernMath.ONote.isLeast_fastGrowing_lt_fastGrowingε₀`: each is the least threshold that
  works for all `β` at once;
* `ModernMath.ONote.fastGrowing_four_lt`: for a particular pair, neither need be the least.

Written with the assistance of an AI model (Claude, by Anthropic).
-/

public section

open ONote

namespace ModernMath.ONote

/-- **Growth along the hierarchy below `ε₀`** (ModernMath, `thm:fast-growing-domination`): if
`α < β` are notations in normal form, then `f_α(n) < f_β(n)` for every `n ≥ max {2, c(α)}`. -/
theorem fastGrowing_lt_fastGrowing (α : ONote) [α.NF] {n : ℕ} (hn : max 2 (coeffNorm α) ≤ n)
    (β : ONote) [β.NF] (hαβ : α < β) : α.fastGrowing n < β.fastGrowing n :=
  sorry

/-- **Growth along the hierarchy up to `ε₀`** (ModernMath, `thm:fast-growing-domination`): if `α`
is a notation in normal form, then `f_α(n) < f_{ε₀}(n)` for every `n ≥ max {2, c(α), h(α) + 1}`. -/
theorem fastGrowing_lt_fastGrowingε₀ (α : ONote) [α.NF] {n : ℕ}
    (hn : max 2 (max (coeffNorm α) (height α + 1)) ≤ n) : α.fastGrowing n < fastGrowingε₀ n :=
  sorry

/-- **The least threshold below `ε₀`** (ModernMath, `thm:fast-growing-domination`): for a notation
`α` in normal form, `max {2, c(α)}` is the least `n₀` such that `f_α(n) < f_β(n)` for every
`n ≥ n₀` and every notation `β` in normal form with `α < β`. -/
theorem isLeast_fastGrowing_lt_fastGrowing (α : ONote) [α.NF] :
    IsLeast {n₀ | ∀ n ≥ n₀, ∀ β : ONote, β.NF → α < β → α.fastGrowing n < β.fastGrowing n}
      (max 2 (coeffNorm α)) :=
  sorry

/-- **The least threshold up to `ε₀`** (ModernMath, `thm:fast-growing-domination`): for a notation
`α` in normal form, `max {2, c(α), h(α) + 1}` is the least `n₀` such that, for every `n ≥ n₀`,
`f_α(n) < f_β(n)` for every notation `β` in normal form with `α < β`, and
`f_α(n) < f_{ε₀}(n)`. -/
theorem isLeast_fastGrowing_lt_fastGrowingε₀ (α : ONote) [α.NF] :
    IsLeast {n₀ | ∀ n ≥ n₀, (∀ β : ONote, β.NF → α < β → α.fastGrowing n < β.fastGrowing n) ∧
        α.fastGrowing n < fastGrowingε₀ n}
      (max 2 (max (coeffNorm α) (height α + 1))) :=
  sorry

/-- **For a particular pair the thresholds need not be the least** (ModernMath,
`thm:fast-growing-domination`): for `α = 4` both thresholds are `4`, but `f_4(n) < f_{ω+1}(n)`
and `f_4(n) < f_{ε₀}(n)` for every `n ≥ 3`. -/
theorem fastGrowing_four_lt :
    max 2 (coeffNorm 4) = 4 ∧ max 2 (max (coeffNorm 4) (height 4 + 1)) = 4 ∧
      (4 : ONote) < ONote.omega + 1 ∧
      ∀ n ≥ 3, fastGrowing 4 n < (ONote.omega + 1).fastGrowing n ∧
        fastGrowing 4 n < fastGrowingε₀ n :=
  sorry

end ModernMath.ONote
