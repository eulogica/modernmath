/-
Copyright (c) 2026 Martino Lupini. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Martino Lupini
-/
module

public import Mathlib.Order.Heyting.Hom
public import Mathlib.Order.Heyting.Regular

/-!
# Heyting algebras: proofs

Proofs of statements of `ModernMath.Statements.MathematicalLogic.HeytingAlgebras`, the
statement file of the ModernMath entry *Heyting algebras*
(`03-mathematical-logic/61-heyting-algebras`). Each theorem here repeats its statement
there word for word, so that `lake comparator` can check that it proves exactly that
statement (`formal/lean/comparator/03-mathematical-logic/61-heyting-algebras.json`).
This file does not import the statement file, as the comparison requires.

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

## Implementation notes

The proofs follow the entry, with Mathlib's lemmas: `compl_compl_himp_distrib` and
`compl_compl_inf_distrib` for the double pseudocomplement, the Galois insertion
`Heyting.Regular.gi` for the joins, and Mathlib's Boolean algebra on `Heyting.Regular H`
(the instance `Heyting.Regular.instBooleanAlgebra`), whose order and operations are those of
part (3) by definition. Mathlib's `Heyting.IsRegular.himp` asks that both `a` and `b` be
regular; `isRegular_himp_of_isRegular` asks it of `b` only, as the entry does.

Written with the assistance of an AI model (Claude, by Anthropic).
-/

public section

open Heyting

namespace ModernMath

/-- **The implication into a regular element is regular** (ModernMath, `thm:regular-boolean`,
part (1)): in a Heyting algebra, `a ⇨ b` is regular whenever `b` is, whatever `a`. -/
theorem isRegular_himp_of_isRegular {H : Type*} [HeytingAlgebra H] {a b : H}
    (hb : IsRegular b) : IsRegular (a ⇨ b) := by
  refine le_antisymm ?_ le_compl_compl
  rw [compl_compl_himp_distrib, hb.eq]
  exact himp_le_himp_right le_compl_compl

/-- **Regular elements**, part (1) (ModernMath, `thm:regular-boolean`): in a Heyting algebra,
`⊥` and `⊤` are regular, `aᶜ` is regular for every `a`, `a ⊓ b` is regular if `a` and `b`
are, and `a ⇨ b` is regular if `b` is. -/
theorem isRegular_bot_top_compl_inf_himp {H : Type*} [HeytingAlgebra H] :
    IsRegular (⊥ : H) ∧ IsRegular (⊤ : H) ∧ (∀ a : H, IsRegular aᶜ) ∧
      (∀ a b : H, IsRegular a → IsRegular b → IsRegular (a ⊓ b)) ∧
      ∀ a b : H, IsRegular b → IsRegular (a ⇨ b) :=
  ⟨isRegular_bot, isRegular_top, isRegular_compl, fun _ _ ha hb => ha.inf hb,
    fun _ _ hb => isRegular_himp_of_isRegular hb⟩

/-- **Regularisation**, part (2) (ModernMath, `thm:regular-boolean`): for `a` in a Heyting
algebra and a regular `b`, `aᶜᶜ ≤ b` if and only if `a ≤ b`; so `aᶜᶜ` is the least regular
element above `a`. -/
theorem compl_compl_le_iff_le {H : Type*} [HeytingAlgebra H] (a : H) :
    (∀ b : H, IsRegular b → (aᶜᶜ ≤ b ↔ a ≤ b)) ∧
      IsLeast {b : H | IsRegular b ∧ a ≤ b} aᶜᶜ :=
  have key : ∀ b : H, IsRegular b → (aᶜᶜ ≤ b ↔ a ≤ b) := fun _ hb =>
    ⟨le_compl_compl.trans, fun h => (compl_anti (compl_anti h)).trans_eq hb.eq⟩
  ⟨key, ⟨isRegular_compl _, le_compl_compl⟩, fun b hb => (key b hb.1).2 hb.2⟩

/-- **Regular elements form a Boolean algebra**, part (3) (ModernMath, `thm:regular-boolean`):
the regular elements of a Heyting algebra `H`, ordered as in `H`, form a Boolean algebra in
which the meet of `a` and `b` is `a ⊓ b`, their join is `(a ⊔ b)ᶜᶜ`, the implication is `⇨`
and the complement of `a` is `aᶜ`, all computed in `H`. -/
theorem exists_booleanAlgebra_regular {H : Type*} [HeytingAlgebra H] :
    ∃ B : BooleanAlgebra (Regular H), ∀ a b : Regular H,
      (B.le a b ↔ (a : H) ≤ b) ∧ ((B.inf a b : Regular H) : H) = (a : H) ⊓ b ∧
        ((B.sup a b : Regular H) : H) = ((a : H) ⊔ b)ᶜᶜ ∧
        ((B.himp a b : Regular H) : H) = (a : H) ⇨ b ∧ ((B.compl a : Regular H) : H) = (a : H)ᶜ :=
  ⟨inferInstance, fun _ _ => ⟨Iff.rfl, rfl, rfl, rfl, rfl⟩⟩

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
  ⟨inferInstance, fun _ _ => ⟨Iff.rfl, rfl, rfl, rfl, rfl⟩,
    { toFun := fun a => Regular.toRegular a
      map_sup' := fun _ _ => Regular.gi.gc.l_sup
      map_inf' := fun a b => Regular.coe_injective (compl_compl_inf_distrib a b)
      map_bot' := Regular.coe_injective (by simp)
      map_himp' := fun a b => Regular.coe_injective (compl_compl_himp_distrib a b) },
    fun _ => rfl, fun b => ⟨b, Regular.toRegular_coe b⟩⟩

end ModernMath
