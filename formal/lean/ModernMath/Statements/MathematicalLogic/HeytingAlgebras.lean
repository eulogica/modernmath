/-
Copyright (c) 2026 Martino Lupini. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Martino Lupini
-/
module

public import Mathlib.Order.Heyting.Hom
public import Mathlib.Order.Heyting.Regular

/-!
# Heyting algebras: statements

Results of the ModernMath entry *Heyting algebras*
(`03-mathematical-logic/61-heyting-algebras`,
<https://modernmath.com/mathematical-logic/heyting-algebras>), stated in the terms of
Mathlib, each with `sorry` in place of its proof. This is the file that a person reads
against the entry; `ModernMath.Proofs.MathematicalLogic.HeytingAlgebras` proves the same
statements, and `lake comparator` checks that it proves exactly these
(`formal/lean/comparator/03-mathematical-logic/61-heyting-algebras.json`).

The Heyting algebras of the entry are Mathlib's `HeytingAlgebra`s, whose implication is
`himp` (`⇨`) and whose pseudocomplement is `compl` (`ᶜ`), with `aᶜ = a ⇨ ⊥`. An element
`a` is regular (`def:regular-element`) when `Heyting.IsRegular a`, that is `aᶜᶜ = a`, and
`Heyting.Regular H` is the type of the regular elements of `H`. A homomorphism of Heyting
algebras (`def:heyting-homomorphism`) is a `HeytingHom`: a lattice homomorphism that
preserves `⊥` and `⇨`.

## Main statements

The four parts of `thm:regular-boolean`:

* `ModernMath.isRegular_bot_top_compl_inf_himp`: (1); its last case, that `a ⇨ b` is
  regular when `b` is, whatever `a`, is also `ModernMath.isRegular_himp_of_isRegular`;
* `ModernMath.compl_compl_le_iff_le`: (2);
* `ModernMath.exists_booleanAlgebra_regular`: (3), for a Boolean algebra structure on
  `Heyting.Regular H` given with its order and its operations;
* `ModernMath.exists_heytingHom_toRegular`: (4), for the same structure.

Written with the assistance of an AI model (Claude, by Anthropic).
-/

public section

open Heyting

namespace ModernMath

/-- **The implication into a regular element is regular** (ModernMath, `thm:regular-boolean`,
part (1)): in a Heyting algebra, `a ⇨ b` is regular whenever `b` is, whatever `a`. -/
theorem isRegular_himp_of_isRegular {H : Type*} [HeytingAlgebra H] {a b : H}
    (hb : IsRegular b) : IsRegular (a ⇨ b) :=
  sorry

/-- **Regular elements**, part (1) (ModernMath, `thm:regular-boolean`): in a Heyting algebra,
`⊥` and `⊤` are regular, `aᶜ` is regular for every `a`, `a ⊓ b` is regular if `a` and `b`
are, and `a ⇨ b` is regular if `b` is. -/
theorem isRegular_bot_top_compl_inf_himp {H : Type*} [HeytingAlgebra H] :
    IsRegular (⊥ : H) ∧ IsRegular (⊤ : H) ∧ (∀ a : H, IsRegular aᶜ) ∧
      (∀ a b : H, IsRegular a → IsRegular b → IsRegular (a ⊓ b)) ∧
      ∀ a b : H, IsRegular b → IsRegular (a ⇨ b) :=
  sorry

/-- **Regularisation**, part (2) (ModernMath, `thm:regular-boolean`): for `a` in a Heyting
algebra and a regular `b`, `aᶜᶜ ≤ b` if and only if `a ≤ b`; so `aᶜᶜ` is the least regular
element above `a`. -/
theorem compl_compl_le_iff_le {H : Type*} [HeytingAlgebra H] (a : H) :
    (∀ b : H, IsRegular b → (aᶜᶜ ≤ b ↔ a ≤ b)) ∧
      IsLeast {b : H | IsRegular b ∧ a ≤ b} aᶜᶜ :=
  sorry

/-- **Regular elements form a Boolean algebra**, part (3) (ModernMath, `thm:regular-boolean`):
the regular elements of a Heyting algebra `H`, ordered as in `H`, form a Boolean algebra in
which the meet of `a` and `b` is `a ⊓ b`, their join is `(a ⊔ b)ᶜᶜ`, the implication is `⇨`
and the complement of `a` is `aᶜ`, all computed in `H`. -/
theorem exists_booleanAlgebra_regular {H : Type*} [HeytingAlgebra H] :
    ∃ B : BooleanAlgebra (Regular H), ∀ a b : Regular H,
      (B.le a b ↔ (a : H) ≤ b) ∧ ((B.inf a b : Regular H) : H) = (a : H) ⊓ b ∧
        ((B.sup a b : Regular H) : H) = ((a : H) ⊔ b)ᶜᶜ ∧
        ((B.himp a b : Regular H) : H) = (a : H) ⇨ b ∧ ((B.compl a : Regular H) : H) = (a : H)ᶜ :=
  sorry

/-- **Regularisation is a homomorphism**, part (4) (ModernMath, `thm:regular-boolean`): for the
Boolean algebra of part (3), the map `a ↦ aᶜᶜ` from `H` to its regular elements is a
surjective homomorphism of Heyting algebras, into the Heyting algebra of that Boolean
algebra. -/
theorem exists_heytingHom_toRegular {H : Type*} [HeytingAlgebra H] :
    ∃ B : BooleanAlgebra (Regular H),
      (∀ a b : Regular H,
        (B.le a b ↔ (a : H) ≤ b) ∧ ((B.inf a b : Regular H) : H) = (a : H) ⊓ b ∧
          ((B.sup a b : Regular H) : H) = ((a : H) ⊔ b)ᶜᶜ ∧
          ((B.himp a b : Regular H) : H) = (a : H) ⇨ b ∧
          ((B.compl a : Regular H) : H) = (a : H)ᶜ) ∧
      ∃ f : @HeytingHom H (Regular H) _
          (@BiheytingAlgebra.toHeytingAlgebra _ (@BooleanAlgebra.toBiheytingAlgebra _ B)),
        (∀ a : H, (f a : H) = aᶜᶜ) ∧ Function.Surjective f :=
  sorry

end ModernMath
