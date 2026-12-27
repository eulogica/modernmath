/-
Copyright (c) 2026 Martino Lupini. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Martino Lupini
-/
module

public import ModernMath.Defs.MathematicalLogic.OrdinalNotations

/-!
# Ordinal notations: proofs

Proofs of the statements of `ModernMath.Statements.MathematicalLogic.OrdinalNotations`, the
statement file of the ModernMath entry *Ordinal notations and fundamental sequences*
(`03-mathematical-logic/58-ordinal-notations`). Each theorem there is repeated here word for
word, so that `lake comparator` can check that it proves exactly that statement
(`formal/lean/comparator/03-mathematical-logic/58-ordinal-notations.json`). This file does not
import the statement file, as the comparison requires.

## Main statements

The parts of `thm:fast-growing-domination`, for notations in normal form:

* `fastGrowing_lt_fastGrowing` and `fastGrowing_lt_fastGrowingε₀`: the two thresholds;
* `isLeast_fastGrowing_lt_fastGrowing` and `isLeast_fastGrowing_lt_fastGrowingε₀`: each is the
  least threshold that works for all `β` at once;
* `fastGrowing_four_lt`: for a particular pair, neither need be the least.

## Implementation notes

The proof follows the entry. An `n`-step (`Step`) leads from a successor to its predecessor and
from a limit `λ` to `λ[n]`, and `Reach n` is its reflexive transitive closure.

* `fastGrowing_ge`: `f_α(x) ≥ x + 1` for `x ≥ 1`; hence `f` does not decrease along `n`-steps
  for `n ≥ 1` (`Reach.fastGrowing_le`), and decreases strictly from `α + 1` to `α` for `n ≥ 2`
  (`fastGrowing_lt_of_succ`).
* `lt_fundamentalSequence`: if `λ` is a limit, `α < λ` and `c(α) ≤ n`, then `α < λ[n]`. With it,
  `fastGrowing_lt_fastGrowing` follows by induction on `β`.
* `reach_fundamentalSequence`, the interval lemma of the entry: if `λ[n] ≤ ξ < λ`, then
  `Reach n ξ λ[n]`. Together with `exists_straddle` (if `c(α) > n`, some limit `λ` has
  `λ[n] ≤ α < λ`), it gives `exists_fastGrowing_le`, the obstruction at `n < c(α)`.
* `tower i` is `τᵢ`, with `τ₀ = 0` and `τᵢ₊₁ = ω ^ τᵢ`, so that `f_{ε₀}(n) = f_{τₙ}(n)`
  (`fastGrowingε₀_eq`), and `τ_{h(α)} ≤ α < τ_{h(α)+1}` (`tower_height_le`, `lt_tower_height`).
* `coeffNorm_needed_at_ε₀` is the last paragraph of the entry's proof: for `n ≥ 2`, `α = τₙ[n]`
  has `h(α) + 1 = n` and `c(α) = n + 1`, and `f_α(n) = f_{ε₀}(n)`.

The entry takes, for the obstruction, a limit `λ = σ + ω ^ δ` with `λ[n] ≤ α < λ`. For notations
the last term of `σ` and `ω ^ δ` merge into one term when their exponents are equal, so
`exists_straddle` proves a second statement, for the last part `α` of a notation
`ω ^ e₀ * k + α`: either such a limit exists below `ω ^ e₀`, or `(ω ^ e₀)[n] ≤ α`.

Written with the assistance of an AI model (Claude, by Anthropic).
-/

public section

open Ordinal ONote

namespace ModernMath.ONote

/-! ### Equations of the coefficient norm and the height -/

@[simp] theorem coeffNorm_zero : coeffNorm 0 = 0 := rfl

@[simp] theorem coeffNorm_oadd (e : ONote) (n : ℕ+) (a : ONote) :
    coeffNorm (oadd e n a) = max (n : ℕ) (max (coeffNorm e) (coeffNorm a)) := rfl

@[simp] theorem height_zero : height 0 = 0 := rfl

@[simp] theorem height_oadd (e : ONote) (n : ℕ+) (a : ONote) :
    height (oadd e n a) = max (height e + 1) (height a) := rfl

/-! ### Iterates of inflationary functions -/

theorem iterate_ge {g : ℕ → ℕ} (hg : ∀ y, 1 ≤ y → y + 1 ≤ g y) :
    ∀ k y, 1 ≤ y → y + k ≤ g^[k] y
  | 0, y, _ => by simp
  | k + 1, y, hy => by
    rw [Function.iterate_succ_apply]
    have h1 := hg y hy
    have h2 := iterate_ge hg k (g y) (by omega)
    omega

theorem iterate_mono {g : ℕ → ℕ} (hg : ∀ y, 1 ≤ y → y + 1 ≤ g y) {j k : ℕ} (hjk : j ≤ k) (y : ℕ)
    (hy : 1 ≤ y) : g^[j] y ≤ g^[k] y := by
  obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le hjk
  rw [add_comm, Function.iterate_add_apply]
  have h1 := iterate_ge hg j y hy
  have h2 := iterate_ge hg d (g^[j] y) (by omega)
  omega

/-! ### Values of the hierarchy along single steps -/

/-- Induction on notations along the order of their values. -/
theorem onote_induction {C : ONote → Prop} (o : ONote)
    (h : ∀ o, (∀ o', o'.repr < o.repr → C o') → C o) : C o :=
  (InvImage.wf ONote.repr Ordinal.lt_wf).induction o h

/-- `f_α(x) ≥ x + 1` for every notation `α` and every `x ≥ 1`. -/
theorem fastGrowing_ge (o : ONote) : ∀ x, 1 ≤ x → x + 1 ≤ fastGrowing o x := by
  induction o using onote_induction with
  | h o IH =>
  intro x hx
  have hp := fundamentalSequence_has_prop o
  rcases h : fundamentalSequence o with (⟨_ | a⟩ | f)
  · rw [fastGrowing_zero' o h]
  · rw [h] at hp
    rw [fastGrowing_succ o h]
    dsimp only
    have hlt : a.repr < o.repr := by rw [hp.1]; exact Order.lt_succ _
    have := iterate_ge (IH a hlt) x x hx
    omega
  · rw [h] at hp
    rw [fastGrowing_limit o h]
    exact IH (f x) (hp.2.1 x).2.1 x hx

theorem fastGrowing_le_of_succ {o a : ONote} (h : fundamentalSequence o = Sum.inl (some a))
    {n : ℕ} (hn : 1 ≤ n) : fastGrowing a n ≤ fastGrowing o n := by
  rw [fastGrowing_succ o h]
  have := iterate_mono (fastGrowing_ge a) hn n hn
  simpa using this

theorem fastGrowing_lt_of_succ {o a : ONote} (h : fundamentalSequence o = Sum.inl (some a))
    {n : ℕ} (hn : 2 ≤ n) : fastGrowing a n < fastGrowing o n := by
  rw [fastGrowing_succ o h]
  dsimp only
  have h2 := iterate_mono (fastGrowing_ge a) hn n (by omega)
  have h1 := fastGrowing_ge a n (by omega)
  have h3 := fastGrowing_ge a (fastGrowing a n) (by omega)
  have : (fastGrowing a)^[2] n = fastGrowing a (fastGrowing a n) := rfl
  omega

/-- `f_ξ(1) = 2` for every notation `ξ`. -/
theorem fastGrowing_at_one (o : ONote) : fastGrowing o 1 = 2 := by
  induction o using onote_induction with
  | h o IH =>
  have hp := fundamentalSequence_has_prop o
  rcases h : fundamentalSequence o with (⟨_ | a⟩ | f)
  · rw [fastGrowing_zero' o h]
  · rw [h] at hp
    rw [fastGrowing_succ o h]
    have hlt : a.repr < o.repr := by rw [hp.1]; exact Order.lt_succ _
    simpa using IH a hlt
  · rw [h] at hp
    rw [fastGrowing_limit o h]
    exact IH (f 1) (hp.2.1 1).2.1

/-! ### Comparison of normal forms -/

theorem lt_oadd_cases {e r a b : ONote} {k m : ℕ+} (hα : NF (oadd e k r))
    (ho : NF (oadd a m b)) (h : oadd e k r < oadd a m b) :
    e < a ∨ (e = a ∧ (k : ℕ) < m) ∨ (e = a ∧ k = m ∧ r < b) := by
  have := hα.fst; have := ho.fst; have := hα.snd; have := ho.snd
  rcases lt_trichotomy e.repr a.repr with h1 | h1 | h1
  · exact Or.inl h1
  · obtain rfl : e = a := repr_inj.1 h1
    rcases lt_trichotomy (k : ℕ) (m : ℕ) with h2 | h2 | h2
    · exact Or.inr (Or.inl ⟨rfl, h2⟩)
    · obtain rfl : k = m := PNat.coe_inj.1 h2
      rcases lt_trichotomy r.repr b.repr with h3 | h3 | h3
      · exact Or.inr (Or.inr ⟨rfl, rfl, h3⟩)
      · obtain rfl : r = b := repr_inj.1 h3
        exact absurd h (lt_irrefl _)
      · exact absurd h (lt_asymm (oadd_lt_oadd_3 h3))
    · exact absurd h (lt_asymm (oadd_lt_oadd_2 ho h2))
  · exact absurd h (lt_asymm (oadd_lt_oadd_1 ho h1))

theorem lt_of_lt_omega_opow {e r a : ONote} {k : ℕ+} (hα : NF (oadd e k r)) [NF a]
    (h : oadd e k r < oadd a 1 0) : e < a := by
  rcases lt_oadd_cases hα inferInstance h with h | ⟨_, h⟩ | ⟨_, _, h⟩
  · exact h
  · exact absurd h (by simp)
  · exact absurd (lt_def.1 h) (by simp)

theorem lt_omega_opow_of_nfBelow {r a : ONote} (h : NFBelow r (repr a)) : r < oadd a 1 0 := by
  rw [lt_def]; simpa [ONote.repr] using h.repr_lt

theorem not_lt_zero (o : ONote) : ¬o < 0 := by
  rw [lt_def]; simp

/-! ### The no-crossing lemma -/

/-- Below `ω ^ (a' + 1)`, a notation whose coefficients are at most `n` is below
`ω ^ a' * (n + 1)`. -/
theorem lt_of_lt_omega_opow_succ {a a' r : ONote} [NF a] [NF a'] [hr : NF r]
    (ha : a.repr = Order.succ a'.repr) (h : r < oadd a 1 0) {n : ℕ} (hc : coeffNorm r ≤ n) :
    r < oadd a' n.succPNat 0 := by
  cases r with
  | zero => exact oadd_pos _ _ _
  | oadd e k r' =>
    have he : e < a := lt_of_lt_omega_opow hr h
    have he' : e.repr ≤ a'.repr := by
      rw [lt_def, ha] at he; exact Order.lt_succ_iff.1 he
    have := hr.fst
    rcases he'.lt_or_eq with h1 | h1
    · exact oadd_lt_oadd_1 hr h1
    · obtain rfl : e = a' := repr_inj.1 h1
      apply oadd_lt_oadd_2 hr
      simp only [coeffNorm_oadd, max_le_iff] at hc
      simp only [Nat.succPNat_coe]
      omega

/-- Below `ω ^ a`, the limit case. -/
theorem lt_of_lt_omega_opow_limit {a G r : ONote} [NF a] [hr : NF r] (h : r < oadd a 1 0)
    {n : ℕ} (hc : coeffNorm r ≤ n) (P : ∀ e, NF e → e < a → coeffNorm e ≤ n → e < G) :
    r < oadd G 1 0 := by
  cases r with
  | zero => exact oadd_pos _ _ _
  | oadd e k r' =>
    have he : e < a := lt_of_lt_omega_opow hr h
    simp only [coeffNorm_oadd, max_le_iff] at hc
    exact oadd_lt_oadd_1 hr (P e hr.fst he hc.2.1)

/-- **No-crossing lemma.** If `λ` is a limit notation, `α < λ` and every coefficient of `α` is at
most `n`, then `α < λ[n]`. -/
theorem lt_fundamentalSequence {n : ℕ} (o : ONote) : ∀ [NF o] {F : ℕ → ONote},
    fundamentalSequence o = Sum.inr F → ∀ (α : ONote) [NF α], α < o →
    coeffNorm α ≤ n → α < F n := by
  induction o with
  | zero => intro _ F hF; simp [fundamentalSequence] at hF
  | oadd a m b iha ihb =>
    intro hNFo F hF α hNFα hα hc
    have := hNFo.fst; have := hNFo.snd
    have hpa := fundamentalSequence_has_prop a
    have hpb := fundamentalSequence_has_prop b
    rcases hb : fundamentalSequence b with (⟨_ | b'⟩ | g)
    · -- `b = 0`
      rw [hb] at hpb
      have hb0 : b = 0 := hpb
      subst hb0
      rcases ha : fundamentalSequence a with (⟨_ | a'⟩ | g) <;> rw [ha] at hpa
      · -- `a = 0`: a successor, not a limit
        rcases hm : m.natPred with _ | m' <;>
          simp [fundamentalSequence, ha, hm] at hF
      · -- `a = a' + 1`
        have : NF a' := hpa.2 inferInstance
        rcases hm : m.natPred with _ | m'
        · simp only [fundamentalSequence, ha, hm, Sum.inr.injEq] at hF
          subst hF
          have hm1 : m = 1 := by
            have := PNat.natPred_add_one m; rw [hm] at this; exact PNat.coe_inj.1 this.symm
          subst hm1
          exact lt_of_lt_omega_opow_succ hpa.1 hα hc
        · simp only [fundamentalSequence, ha, hm, Sum.inr.injEq] at hF
          subst hF
          have hm2 : (m : ℕ) = m' + 2 := by
            have := PNat.natPred_add_one m; rw [hm] at this; omega
          cases α with
          | zero => exact oadd_pos _ _ _
          | oadd e k r =>
            have hα' : NF (oadd e k r) := ‹_›
            rcases lt_oadd_cases hα' hNFo hα with h1 | ⟨rfl, h1⟩ | ⟨_, _, h1⟩
            · exact oadd_lt_oadd_1 hα' h1
            · rcases Nat.lt_or_ge (k : ℕ) (m' + 1) with h2 | h2
              · exact oadd_lt_oadd_2 hα' (by simpa using h2)
              · have hk : k = m'.succPNat := PNat.eq (by simp; omega)
                subst hk
                apply oadd_lt_oadd_3
                have := hα'.snd
                simp only [coeffNorm_oadd, max_le_iff] at hc
                exact lt_of_lt_omega_opow_succ hpa.1 (lt_omega_opow_of_nfBelow hα'.snd') hc.2.2
            · exact absurd h1 (not_lt_zero _)
      · -- `a` a limit
        rcases hm : m.natPred with _ | m'
        · simp only [fundamentalSequence, ha, hm, Sum.inr.injEq] at hF
          subst hF
          have hm1 : m = 1 := by
            have := PNat.natPred_add_one m; rw [hm] at this; exact PNat.coe_inj.1 this.symm
          subst hm1
          exact lt_of_lt_omega_opow_limit hα hc fun e _ he hce => iha ha e he hce
        · simp only [fundamentalSequence, ha, hm, Sum.inr.injEq] at hF
          subst hF
          have hm2 : (m : ℕ) = m' + 2 := by
            have := PNat.natPred_add_one m; rw [hm] at this; omega
          cases α with
          | zero => exact oadd_pos _ _ _
          | oadd e k r =>
            have hα' : NF (oadd e k r) := ‹_›
            rcases lt_oadd_cases hα' hNFo hα with h1 | ⟨rfl, h1⟩ | ⟨_, _, h1⟩
            · exact oadd_lt_oadd_1 hα' h1
            · rcases Nat.lt_or_ge (k : ℕ) (m' + 1) with h2 | h2
              · exact oadd_lt_oadd_2 hα' (by simpa using h2)
              · have hk : k = m'.succPNat := PNat.eq (by simp; omega)
                subst hk
                apply oadd_lt_oadd_3
                have := hα'.snd
                simp only [coeffNorm_oadd, max_le_iff] at hc
                exact lt_of_lt_omega_opow_limit (lt_omega_opow_of_nfBelow hα'.snd') hc.2.2
                  fun e _ he hce => iha ha e he hce
            · exact absurd h1 (not_lt_zero _)
    · -- `b` a successor: then `oadd a m b` is a successor
      simp [fundamentalSequence, hb] at hF
    · -- `b` a limit
      simp only [fundamentalSequence, hb, Sum.inr.injEq] at hF
      subst hF
      cases α with
      | zero => exact oadd_pos _ _ _
      | oadd e k r =>
        have hα' : NF (oadd e k r) := ‹_›
        rcases lt_oadd_cases hα' hNFo hα with h1 | ⟨rfl, h1⟩ | ⟨rfl, rfl, h1⟩
        · exact oadd_lt_oadd_1 hα' h1
        · exact oadd_lt_oadd_2 hα' h1
        · have := hα'.snd
          simp only [coeffNorm_oadd, max_le_iff] at hc
          exact oadd_lt_oadd_3 (ihb hb r h1 hc.2.2)

/-! ### Domination below `ε₀` -/

/-- **Growth along the hierarchy below `ε₀`** (ModernMath, `thm:fast-growing-domination`): if
`α < β` are notations in normal form, then `f_α(n) < f_β(n)` for every `n ≥ max {2, c(α)}`. -/
theorem fastGrowing_lt_fastGrowing (α : ONote) [α.NF] {n : ℕ} (hn : max 2 (coeffNorm α) ≤ n)
    (β : ONote) [β.NF] (hαβ : α < β) : α.fastGrowing n < β.fastGrowing n := by
  have hn2 : 2 ≤ n := le_trans (le_max_left _ _) hn
  have hnc : coeffNorm α ≤ n := le_trans (le_max_right _ _) hn
  revert hαβ
  refine (InvImage.wf ONote.repr Ordinal.lt_wf).induction β (C := fun β => NF β → α < β →
    fastGrowing α n < fastGrowing β n) ?_ ‹NF β›
  intro β IH hβ hαβ
  have hp := fundamentalSequence_has_prop β
  rcases h : fundamentalSequence β with (⟨_ | a⟩ | f)
  · rw [h] at hp
    have hβ0 : β = 0 := hp
    subst hβ0
    exact absurd hαβ (not_lt_zero _)
  · rw [h] at hp
    have : NF a := hp.2 hβ
    have hle : α.repr ≤ a.repr := by
      rw [lt_def, hp.1] at hαβ; exact Order.lt_succ_iff.1 hαβ
    rcases hle.lt_or_eq with h1 | h1
    · calc fastGrowing α n < fastGrowing a n :=
            IH a (show a.repr < β.repr by rw [hp.1]; exact Order.lt_succ _) inferInstance h1
        _ ≤ fastGrowing β n := fastGrowing_le_of_succ h (by omega)
    · obtain rfl : α = a := repr_inj.1 h1
      exact fastGrowing_lt_of_succ h hn2
  · rw [h] at hp
    rw [fastGrowing_limit β h]
    have hlt : α < f n := lt_fundamentalSequence β h α hαβ hnc
    exact IH (f n) (hp.2.1 n).2.1 ((hp.2.1 n).2.2 hβ) hlt

/-! ### The tower `τ` and domination by `f_{ε₀}` -/

/-- `τ₀ = 0`, `τ_{i+1} = ω ^ τᵢ`, as in `ONote.fastGrowingε₀`. -/
@[expose] def tower (i : ℕ) : ONote := (fun a => a.oadd 1 0)^[i] 0

@[simp] theorem tower_zero : tower 0 = 0 := rfl

theorem tower_succ (i : ℕ) : tower (i + 1) = oadd (tower i) 1 0 :=
  Function.iterate_succ_apply' _ _ _

instance nf_tower (i : ℕ) : NF (tower i) := by
  induction i with
  | zero => exact NF.zero
  | succ i ih => rw [tower_succ]; infer_instance

theorem repr_tower_succ (i : ℕ) : ONote.repr (tower (i + 1)) = ω ^ ONote.repr (tower i) := by
  rw [tower_succ]; simp [ONote.repr]

theorem tower_le_tower_succ (i : ℕ) : tower i ≤ tower (i + 1) := by
  rw [le_def, repr_tower_succ]; exact right_le_opow _ one_lt_omega0

theorem tower_mono {i j : ℕ} (hij : i ≤ j) : tower i ≤ tower j := by
  induction hij with
  | refl => exact le_rfl
  | step _ ih => exact le_trans ih (tower_le_tower_succ _)

/-- `α < τ_{h(α)+1}`. -/
theorem lt_tower_height (α : ONote) : ∀ [NF α], α < tower (height α + 1) := by
  induction α with
  | zero => intro _; rw [tower_succ]; exact oadd_pos _ _ _
  | oadd e k r ihe _ =>
    intro hα
    have := hα.fst
    rw [tower_succ]
    apply oadd_lt_oadd_1 hα
    exact lt_of_lt_of_le (ihe) (tower_mono (by simp))

/-- `τ_{h(α)} ≤ α`. -/
theorem tower_height_le (α : ONote) : ∀ [NF α], tower (height α) ≤ α := by
  induction α with
  | zero => intro _; exact le_rfl
  | oadd e k r ihe ihr =>
    intro hα
    have := hα.fst; have := hα.snd
    rcases le_total (height r) (height e + 1) with h | h
    · rw [height_oadd, max_eq_left h, tower_succ, le_def]
      simp only [ONote.repr, add_zero, PNat.one_coe, Nat.cast_one, mul_one]
      calc ω ^ ONote.repr (tower (height e)) ≤ ω ^ ONote.repr e :=
            opow_le_opow_right omega0_pos (le_def.1 ihe)
        _ ≤ ω ^ ONote.repr e * (k : ℕ) := le_mul_left _ (by simp)
        _ ≤ ω ^ ONote.repr e * (k : ℕ) + ONote.repr r := le_self_add
    · rw [height_oadd, max_eq_right h]
      refine le_trans ihr (le_of_lt ?_)
      rw [lt_def]; simp only [ONote.repr]
      have h1 : ω ^ ONote.repr e ≤ ω ^ ONote.repr e * (k : ℕ) :=
        le_mul_left _ (by exact_mod_cast k.pos)
      exact lt_of_lt_of_le hα.snd'.repr_lt (le_trans h1 le_self_add)

theorem coeffNorm_tower_le (i : ℕ) : coeffNorm (tower i) ≤ 1 := by
  induction i with
  | zero => simp
  | succ i ih => rw [tower_succ]; simp [ih]

theorem fastGrowingε₀_eq (n : ℕ) : fastGrowingε₀ n = fastGrowing (tower n) n := rfl

/-- **Growth along the hierarchy up to `ε₀`** (ModernMath, `thm:fast-growing-domination`): if `α`
is a notation in normal form, then `f_α(n) < f_{ε₀}(n)` for every `n ≥ max {2, c(α), h(α) + 1}`. -/
theorem fastGrowing_lt_fastGrowingε₀ (α : ONote) [α.NF] {n : ℕ}
    (hn : max 2 (max (coeffNorm α) (height α + 1)) ≤ n) : α.fastGrowing n < fastGrowingε₀ n := by
  rw [fastGrowingε₀_eq]
  simp only [max_le_iff] at hn
  exact fastGrowing_lt_fastGrowing α (by simp [hn]) (tower n)
    (lt_of_lt_of_le (lt_tower_height α) (tower_mono hn.2.2))


/-! ### Steps and descent -/

/-- One `n`-step: from a successor `ξ + 1` to `ξ`, and from a limit `λ` to `λ[n]`. -/
def Step (n : ℕ) (o o' : ONote) : Prop :=
  fundamentalSequence o = Sum.inl (some o') ∨ ∃ F, fundamentalSequence o = Sum.inr F ∧ o' = F n

/-- `Reach n β α`: `α` is reached from `β` by finitely many `n`-steps, possibly none. -/
def Reach (n : ℕ) : ONote → ONote → Prop := Relation.ReflTransGen (Step n)

theorem Step.fastGrowing_le {n : ℕ} (hn : 1 ≤ n) {o o' : ONote} (h : Step n o o') :
    fastGrowing o' n ≤ fastGrowing o n := by
  rcases h with h | ⟨F, h, rfl⟩
  · exact fastGrowing_le_of_succ h hn
  · rw [fastGrowing_limit o h]

/-- For `n ≥ 1`, `f_ξ(n)` does not increase along `n`-steps. -/
theorem Reach.fastGrowing_le {n : ℕ} (hn : 1 ≤ n) {o o' : ONote} (h : Reach n o o') :
    fastGrowing o' n ≤ fastGrowing o n := by
  induction h with
  | refl => exact le_rfl
  | tail _ hs ih => exact le_trans (hs.fastGrowing_le hn) ih

/-- A step of the last summand is a step of the sum. -/
theorem Step.under {n : ℕ} {e : ONote} {k : ℕ+} {r r' : ONote} (h : Step n r r') :
    Step n (ONote.oadd e k r) (ONote.oadd e k r') := by
  rcases h with h | ⟨F, h, rfl⟩
  · left; simp [fundamentalSequence, h]
  · right; exact ⟨fun i => ONote.oadd e k (F i), by simp [fundamentalSequence, h], rfl⟩

theorem Reach.under {n : ℕ} {e : ONote} {k : ℕ+} {r r' : ONote} (h : Reach n r r') :
    Reach n (ONote.oadd e k r) (ONote.oadd e k r') := by
  induction h with
  | refl => exact .refl
  | tail _ hs ih => exact ih.tail hs.under

/-- Every notation descends to `0`. -/
theorem reach_zero (n : ℕ) (o : ONote) : Reach n o 0 := by
  induction o using onote_induction with
  | h o IH =>
  have hp := fundamentalSequence_has_prop o
  rcases h : fundamentalSequence o with (⟨_ | a⟩ | f)
  · rw [h] at hp
    have h0 : o = 0 := hp
    subst h0
    exact .refl
  · rw [h] at hp
    exact .head (Or.inl h) (IH a (by rw [hp.1]; exact Order.lt_succ _))
  · rw [h] at hp
    exact .head (Or.inr ⟨f, h, rfl⟩) (IH (f n) (hp.2.1 n).2.1)

/-- One copy of `ω ^ x` is removed. -/
theorem reach_oadd_pred (n : ℕ) (x : ONote) (j : ℕ) :
    Reach n (oadd x (j + 1).succPNat 0) (oadd x j.succPNat 0) := by
  have hpx := fundamentalSequence_has_prop x
  rcases hx : fundamentalSequence x with (⟨_ | x'⟩ | G)
  · rw [hx] at hpx
    have h0 : x = 0 := hpx
    subst h0
    exact .single (Or.inl rfl)
  · exact .head (Or.inr ⟨fun i => oadd x j.succPNat (oadd x' i.succPNat 0),
      by simp [fundamentalSequence, hx], rfl⟩) (reach_zero n _).under
  · exact .head (Or.inr ⟨fun i => oadd x j.succPNat (oadd (G i) 1 0),
      by simp [fundamentalSequence, hx], rfl⟩) (reach_zero n _).under

/-- `ω ^ x * k + r` descends to `ω ^ x * j` for `1 ≤ j ≤ k`. -/
theorem reach_oadd_le (n : ℕ) (x : ONote) {k j : ℕ+} (hjk : (j : ℕ) ≤ k) (r : ONote) :
    Reach n (oadd x k r) (oadd x j 0) := by
  refine Relation.ReflTransGen.trans (reach_zero n r).under ?_
  obtain ⟨i, rfl⟩ : ∃ i, k = i.succPNat := ⟨k.natPred, (PNat.succPNat_natPred k).symm⟩
  obtain ⟨l, rfl⟩ : ∃ l, j = l.succPNat := ⟨j.natPred, (PNat.succPNat_natPred j).symm⟩
  have hli : l ≤ i := by simpa using hjk
  obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le hli
  clear hli hjk
  induction d with
  | zero => exact .refl
  | succ d ih => rw [← add_assoc]; exact (reach_oadd_pred n x (l + d)).trans ih

@[simp] theorem natPred_one : (1 : ℕ+).natPred = 0 := rfl

/-- An `n`-step of the exponent gives a descent of the power of `ω`. -/
theorem Step.opow {n : ℕ} {e e' : ONote} (h : Step n e e') :
    Reach n (ONote.oadd e 1 0) (ONote.oadd e' 1 0) := by
  rcases h with h | ⟨G, h, rfl⟩
  · exact .head (Or.inr ⟨fun i => ONote.oadd e' i.succPNat 0,
      by simp [fundamentalSequence, h], rfl⟩) (reach_oadd_le n e' (by simp) 0)
  · exact .single (Or.inr ⟨fun i => ONote.oadd (G i) 1 0,
      by simp [fundamentalSequence, h], rfl⟩)

theorem Reach.opow {n : ℕ} {e e' : ONote} (h : Reach n e e') :
    Reach n (ONote.oadd e 1 0) (ONote.oadd e' 1 0) := by
  induction h with
  | refl => exact .refl
  | tail _ hs ih => exact ih.trans hs.opow

/-! ### The interval lemma -/

theorem le_of_not_lt' {a b : ONote} (h : ¬a < b) : b ≤ a := by
  rw [lt_def] at h; rw [le_def]; exact not_lt.1 h

theorem reach_of_succ_case {n : ℕ} {a a' : ONote} [NF a] [NF a']
    (ha : a.repr = Order.succ a'.repr) (ξ : ONote) [hξ : NF ξ] (h1 : oadd a' n.succPNat 0 ≤ ξ)
    (h2 : ξ < oadd a 1 0) : Reach n ξ (oadd a' n.succPNat 0) := by
  cases ξ with
  | zero => exact absurd h1 (not_le_of_gt (oadd_pos _ _ _))
  | oadd e k r =>
    have he : e < a := lt_of_lt_omega_opow hξ h2
    have he' : e.repr ≤ a'.repr := by
      rw [lt_def, ha] at he; exact Order.lt_succ_iff.1 he
    have := hξ.fst
    rcases he'.lt_or_eq with h3 | h3
    · exact absurd h1 (not_le_of_gt (oadd_lt_oadd_1 hξ h3))
    · obtain rfl : e = a' := repr_inj.1 h3
      rcases Nat.lt_or_ge (k : ℕ) (n + 1) with h4 | h4
      · exact absurd h1 (not_le_of_gt (oadd_lt_oadd_2 hξ (by simpa using h4)))
      · exact reach_oadd_le n e (by simpa using h4) r

theorem reach_of_limit_case {n : ℕ} {a G : ONote} [NF a]
    (P : ∀ e, NF e → G ≤ e → e < a → Reach n e G) (ξ : ONote) [hξ : NF ξ]
    (h1 : oadd G 1 0 ≤ ξ) (h2 : ξ < oadd a 1 0) : Reach n ξ (oadd G 1 0) := by
  cases ξ with
  | zero => exact absurd h1 (not_le_of_gt (oadd_pos _ _ _))
  | oadd e k r =>
    have he : e < a := lt_of_lt_omega_opow hξ h2
    have hGe : G ≤ e := le_of_not_lt' fun h => absurd h1 (not_le_of_gt (oadd_lt_oadd_1 hξ h))
    exact (reach_oadd_le n e (by have := k.pos; simp; omega) r).trans (P e hξ.fst hGe he).opow

/-- **Interval lemma.** If `λ` is a limit notation and `λ[n] ≤ ξ < λ`, then `ξ` descends to
`λ[n]` by `n`-steps. -/
theorem reach_fundamentalSequence {n : ℕ} (o : ONote) : ∀ [NF o] {F : ℕ → ONote},
    fundamentalSequence o = Sum.inr F → ∀ (ξ : ONote) [NF ξ], F n ≤ ξ → ξ < o →
    Reach n ξ (F n) := by
  induction o with
  | zero => intro _ F hF; simp [fundamentalSequence] at hF
  | oadd a m b iha ihb =>
    intro hNFo F hF ξ hNFξ h1 h2
    have := hNFo.fst; have := hNFo.snd
    have hpa := fundamentalSequence_has_prop a
    have hpb := fundamentalSequence_has_prop b
    rcases hb : fundamentalSequence b with (⟨_ | b'⟩ | g)
    · rw [hb] at hpb
      have hb0 : b = 0 := hpb
      subst hb0
      rcases ha : fundamentalSequence a with (⟨_ | a'⟩ | g) <;> rw [ha] at hpa
      · rcases hm : m.natPred with _ | m' <;>
          simp [fundamentalSequence, ha, hm] at hF
      · have : NF a' := hpa.2 inferInstance
        rcases hm : m.natPred with _ | m'
        · simp only [fundamentalSequence, ha, hm, Sum.inr.injEq] at hF
          subst hF
          have hm1 : m = 1 := by
            have := PNat.natPred_add_one m; rw [hm] at this; exact PNat.coe_inj.1 this.symm
          subst hm1
          exact reach_of_succ_case hpa.1 ξ h1 h2
        · simp only [fundamentalSequence, ha, hm, Sum.inr.injEq] at hF
          subst hF
          have hm2 : (m : ℕ) = m' + 2 := by
            have := PNat.natPred_add_one m; rw [hm] at this; omega
          cases ξ with
          | zero => exact absurd h1 (not_le_of_gt (oadd_pos _ _ _))
          | oadd e k r =>
            have hξ : NF (oadd e k r) := ‹_›
            rcases lt_oadd_cases hξ hNFo h2 with h3 | ⟨rfl, h3⟩ | ⟨_, _, h3⟩
            · exact absurd h1 (not_le_of_gt (oadd_lt_oadd_1 hξ h3))
            · rcases Nat.lt_or_ge (k : ℕ) (m' + 1) with h4 | h4
              · exact absurd h1 (not_le_of_gt (oadd_lt_oadd_2 hξ (by simpa using h4)))
              · have hk : k = m'.succPNat := PNat.eq (by simp; omega)
                subst hk
                have := hξ.snd
                have h5 : oadd a' n.succPNat 0 ≤ r :=
                  le_of_not_lt' fun h => absurd h1 (not_le_of_gt (oadd_lt_oadd_3 h))
                exact (reach_of_succ_case hpa.1 r h5 (lt_omega_opow_of_nfBelow hξ.snd')).under
            · exact absurd h3 (not_lt_zero _)
      · rcases hm : m.natPred with _ | m'
        · simp only [fundamentalSequence, ha, hm, Sum.inr.injEq] at hF
          subst hF
          have hm1 : m = 1 := by
            have := PNat.natPred_add_one m; rw [hm] at this; exact PNat.coe_inj.1 this.symm
          subst hm1
          exact reach_of_limit_case (fun e _ hGe hea => iha ha e hGe hea) ξ h1 h2
        · simp only [fundamentalSequence, ha, hm, Sum.inr.injEq] at hF
          subst hF
          have hm2 : (m : ℕ) = m' + 2 := by
            have := PNat.natPred_add_one m; rw [hm] at this; omega
          cases ξ with
          | zero => exact absurd h1 (not_le_of_gt (oadd_pos _ _ _))
          | oadd e k r =>
            have hξ : NF (oadd e k r) := ‹_›
            rcases lt_oadd_cases hξ hNFo h2 with h3 | ⟨rfl, h3⟩ | ⟨_, _, h3⟩
            · exact absurd h1 (not_le_of_gt (oadd_lt_oadd_1 hξ h3))
            · rcases Nat.lt_or_ge (k : ℕ) (m' + 1) with h4 | h4
              · exact absurd h1 (not_le_of_gt (oadd_lt_oadd_2 hξ (by simpa using h4)))
              · have hk : k = m'.succPNat := PNat.eq (by simp; omega)
                subst hk
                have := hξ.snd
                have h5 : oadd (g n) 1 0 ≤ r :=
                  le_of_not_lt' fun h => absurd h1 (not_le_of_gt (oadd_lt_oadd_3 h))
                exact (reach_of_limit_case (fun e _ hGe hea => iha ha e hGe hea) r h5
                  (lt_omega_opow_of_nfBelow hξ.snd')).under
            · exact absurd h3 (not_lt_zero _)
    · simp [fundamentalSequence, hb] at hF
    · simp only [fundamentalSequence, hb, Sum.inr.injEq] at hF
      subst hF
      cases ξ with
      | zero => exact absurd h1 (not_le_of_gt (oadd_pos _ _ _))
      | oadd e k r =>
        have hξ : NF (oadd e k r) := ‹_›
        rcases lt_oadd_cases hξ hNFo h2 with h3 | ⟨rfl, h3⟩ | ⟨rfl, rfl, h3⟩
        · exact absurd h1 (not_le_of_gt (oadd_lt_oadd_1 hξ h3))
        · exact absurd h1 (not_le_of_gt (oadd_lt_oadd_2 hξ h3))
        · have := hξ.snd
          have h5 : g n ≤ r :=
            le_of_not_lt' fun h => absurd h1 (not_le_of_gt (oadd_lt_oadd_3 h))
          exact (ihb hb r h5 h3).under


/-! ### A limit just above a notation with a large coefficient -/

theorem lt_add_one_onote (α : ONote) [NF α] : α < α + 1 := by
  rw [lt_def, repr_add]; simp

/-- The successor notation `e + 1` steps to `e`. -/
theorem exists_succ (e : ONote) [NF e] :
    ∃ s, NF s ∧ fundamentalSequence s = Sum.inl (some e) ∧ s.repr = Order.succ e.repr := by
  have hr : (e + 1).repr = Order.succ e.repr := by
    rw [repr_add]; simp [Order.succ_eq_add_one]
  refine ⟨e + 1, inferInstance, ?_, hr⟩
  have hp := fundamentalSequence_has_prop (e + 1)
  rcases h : fundamentalSequence (e + 1) with (⟨_ | x⟩ | f) <;> rw [h] at hp
  · have h0 : e + 1 = 0 := hp
    rw [h0, repr_zero] at hr
    have h0 : (0 : Ordinal) < Order.succ e.repr := lt_of_le_of_lt (by simp) (Order.lt_succ _)
    exact absurd hr (ne_of_lt h0)
  · have : NF x := hp.2 inferInstance
    have hp1 : (e + 1).repr = Order.succ x.repr := hp.1
    rw [hr] at hp1
    have hx : x.repr = e.repr := Order.succ_injective hp1.symm
    rw [repr_inj.1 hx]
  · have hp1 : Order.IsSuccLimit (e + 1).repr := hp.1
    rw [hr] at hp1
    exact absurd hp1 (Order.not_isSuccLimit_succ _)

theorem oadd_zero_le_oadd {e : ONote} {j k : ℕ+} (hjk : (j : ℕ) ≤ k) (r : ONote) :
    oadd e j 0 ≤ oadd e k r := by
  rw [le_def]; simp only [ONote.repr, add_zero]
  have : ω ^ ONote.repr e * ((j : ℕ) : Ordinal) ≤ ω ^ ONote.repr e * ((k : ℕ) : Ordinal) := by
    gcongr
  exact le_trans this le_self_add

theorem oadd_le_oadd_right {e : ONote} {k : ℕ+} {r r' : ONote} (h : r ≤ r') :
    oadd e k r ≤ oadd e k r' := by
  rw [le_def] at h ⊢; simp only [ONote.repr]; gcongr

theorem omega_opow_le_oadd {G e : ONote} (h : G ≤ e) (k : ℕ+) (r : ONote) :
    oadd G 1 0 ≤ oadd e k r := by
  rw [le_def] at h ⊢
  simp only [ONote.repr, add_zero, PNat.one_coe, Nat.cast_one, mul_one]
  calc ω ^ ONote.repr G ≤ ω ^ ONote.repr e := opow_le_opow_right omega0_pos h
    _ ≤ ω ^ ONote.repr e * (k : ℕ) := le_mul_left _ (by exact_mod_cast k.pos)
    _ ≤ ω ^ ONote.repr e * (k : ℕ) + ONote.repr r := le_self_add

/-- Adding one copy of `ω ^ e` to `ω ^ e * k`. -/
theorem fundamentalSequence_oadd_succ {e : ONote} {F₁ : ℕ → ONote}
    (h : fundamentalSequence (oadd e 1 0) = Sum.inr F₁) (j : ℕ) :
    fundamentalSequence (oadd e (j + 1).succPNat 0) =
      Sum.inr fun i => oadd e j.succPNat (F₁ i) := by
  rcases he : fundamentalSequence e with (⟨_ | e'⟩ | G)
  · simp [fundamentalSequence, he] at h
  · simp only [fundamentalSequence, he, natPred_one, Sum.inr.injEq] at h
    subst h
    simp [fundamentalSequence, he]
  · simp only [fundamentalSequence, he, natPred_one, Sum.inr.injEq] at h
    subst h
    simp [fundamentalSequence, he]

/-- If some coefficient of `α` exceeds `n`, there is a limit `λ` with `λ[n] ≤ α < λ`. The second
part is the form used inside a sum `ω ^ e₀ * k + α`: either such a `λ` exists below `ω ^ e₀`, or
`(ω ^ e₀)[n] ≤ α`. -/
theorem exists_straddle (n : ℕ) (α : ONote) :
    (∀ [NF α], n < coeffNorm α →
      ∃ l, NF l ∧ ∃ F, fundamentalSequence l = Sum.inr F ∧ F n ≤ α ∧ α < l) ∧
    (∀ (e₀ : ONote) [NF α] [NF e₀], NFBelow α (repr e₀) → coeffNorm e₀ ≤ n →
      n < coeffNorm α →
      (∃ l, NFBelow l (repr e₀) ∧ NF l ∧
        ∃ F, fundamentalSequence l = Sum.inr F ∧ F n ≤ α ∧ α < l) ∨
      (∃ F, fundamentalSequence (oadd e₀ 1 0) = Sum.inr F ∧ F n ≤ α)) := by
  induction α with
  | zero =>
    exact ⟨fun h => absurd h (Nat.not_lt_zero _), fun _ _ _ _ _ h => absurd h (Nat.not_lt_zero _)⟩
  | oadd e k r ihe ihr =>
    refine ⟨fun hc => ?_, fun e₀ hα he₀ hb hc₀ hc => ?_⟩
    · have hα : NF (oadd e k r) := ‹_›
      have := hα.fst; have := hα.snd
      simp only [coeffNorm_oadd] at hc
      by_cases hk : n < (k : ℕ)
      · obtain ⟨s, hs, hfs, hsr⟩ := exists_succ e
        refine ⟨oadd s 1 0, inferInstance, fun i => oadd e i.succPNat 0,
          by simp [fundamentalSequence, hfs], oadd_zero_le_oadd (by simpa using hk) r, ?_⟩
        exact oadd_lt_oadd_1 hα (by rw [lt_def, hsr]; exact Order.lt_succ _)
      by_cases hce : n < coeffNorm e
      · obtain ⟨δ, hδ, G, hG, h1, h2⟩ := ihe.1 hce
        exact ⟨oadd δ 1 0, inferInstance, fun i => oadd (G i) 1 0,
          by simp [fundamentalSequence, hG], omega_opow_le_oadd h1 k r, oadd_lt_oadd_1 hα h2⟩
      · have hcr : n < coeffNorm r := by omega
        rcases ihr.2 e hα.snd' (by omega) hcr with ⟨l, hl, _, F, hF, h1, h2⟩ | ⟨F₁, hF₁, h1⟩
        · exact ⟨oadd e k l, hα.fst.oadd k hl, fun i => oadd e k (F i),
            by simp [fundamentalSequence, hF], oadd_le_oadd_right h1, oadd_lt_oadd_3 h2⟩
        · obtain ⟨j, rfl⟩ : ∃ j, k = j.succPNat := ⟨k.natPred, (PNat.succPNat_natPred k).symm⟩
          exact ⟨oadd e (j + 1).succPNat 0, inferInstance, fun i => oadd e j.succPNat (F₁ i),
            fundamentalSequence_oadd_succ hF₁ j, oadd_le_oadd_right h1,
            oadd_lt_oadd_2 hα (by simp)⟩
    · have := hα.fst; have := hα.snd
      have heb : e.repr < e₀.repr := hb.lt
      simp only [coeffNorm_oadd] at hc
      by_cases hk : n < (k : ℕ)
      · obtain ⟨s, hs, hfs, hsr⟩ := exists_succ e
        have hse : s.repr ≤ e₀.repr := by rw [hsr]; exact Order.succ_le_of_lt heb
        rcases hse.lt_or_eq with hlt | heq
        · left
          refine ⟨oadd s 1 0, NFBelow.oadd hs NFBelow.zero hlt, inferInstance,
            fun i => oadd e i.succPNat 0, by simp [fundamentalSequence, hfs],
            oadd_zero_le_oadd (by simpa using hk) r, ?_⟩
          exact oadd_lt_oadd_1 hα (by rw [lt_def, hsr]; exact Order.lt_succ _)
        · right
          obtain rfl : s = e₀ := repr_inj.1 heq
          exact ⟨fun i => oadd e i.succPNat 0, by simp [fundamentalSequence, hfs],
            oadd_zero_le_oadd (by simpa using hk) r⟩
      by_cases hce : n < coeffNorm e
      · obtain ⟨δ, hδ, G, hG, h1, h2⟩ := ihe.1 hce
        have hδe : δ.repr ≤ e₀.repr := by
          refine not_lt.1 fun h => ?_
          have h3 : e₀ < G n := lt_fundamentalSequence δ hG e₀ h hc₀
          exact lt_irrefl e₀.repr (lt_trans (lt_of_lt_of_le h3 h1) heb)
        rcases hδe.lt_or_eq with hlt | heq
        · left
          exact ⟨oadd δ 1 0, NFBelow.oadd hδ NFBelow.zero hlt, inferInstance,
            fun i => oadd (G i) 1 0, by simp [fundamentalSequence, hG],
            omega_opow_le_oadd h1 k r, oadd_lt_oadd_1 hα h2⟩
        · right
          obtain rfl : δ = e₀ := repr_inj.1 heq
          exact ⟨fun i => oadd (G i) 1 0, by simp [fundamentalSequence, hG],
            omega_opow_le_oadd h1 k r⟩
      · have hcr : n < coeffNorm r := by omega
        left
        rcases ihr.2 e hα.snd' (by omega) hcr with ⟨l, hl, _, F, hF, h1, h2⟩ | ⟨F₁, hF₁, h1⟩
        · exact ⟨oadd e k l, NFBelow.oadd hα.fst hl heb, hα.fst.oadd k hl,
            fun i => oadd e k (F i), by simp [fundamentalSequence, hF],
            oadd_le_oadd_right h1, oadd_lt_oadd_3 h2⟩
        · obtain ⟨j, rfl⟩ : ∃ j, k = j.succPNat := ⟨k.natPred, (PNat.succPNat_natPred k).symm⟩
          exact ⟨oadd e (j + 1).succPNat 0, NFBelow.oadd hα.fst NFBelow.zero heb,
            inferInstance, fun i => oadd e j.succPNat (F₁ i),
            fundamentalSequence_oadd_succ hF₁ j, oadd_le_oadd_right h1,
            oadd_lt_oadd_2 hα (by simp)⟩

/-- If some coefficient of `α` exceeds `n ≥ 1`, then some `β > α` has `f_β(n) ≤ f_α(n)`. -/
theorem exists_fastGrowing_le (α : ONote) [NF α] {n : ℕ} (hn : 1 ≤ n)
    (hc : n < coeffNorm α) : ∃ β, NF β ∧ α < β ∧ fastGrowing β n ≤ fastGrowing α n := by
  obtain ⟨l, hl, F, hF, h1, h2⟩ := (exists_straddle n α).1 hc
  refine ⟨l, hl, h2, ?_⟩
  rw [fastGrowing_limit l hF]
  exact (reach_fundamentalSequence l hF α h1 h2).fastGrowing_le hn

/-! ### The least thresholds -/

/-- **The least threshold below `ε₀`** (ModernMath, `thm:fast-growing-domination`): for a notation
`α` in normal form, `max {2, c(α)}` is the least `n₀` such that `f_α(n) < f_β(n)` for every
`n ≥ n₀` and every notation `β` in normal form with `α < β`. -/
theorem isLeast_fastGrowing_lt_fastGrowing (α : ONote) [α.NF] :
    IsLeast {n₀ | ∀ n ≥ n₀, ∀ β : ONote, β.NF → α < β → α.fastGrowing n < β.fastGrowing n}
      (max 2 (coeffNorm α)) := by
  refine ⟨fun n hn β hβ hαβ => fastGrowing_lt_fastGrowing α hn β hαβ, fun n₀ hn₀ => ?_⟩
  by_contra hlt
  rw [not_le, lt_max_iff] at hlt
  rcases Nat.lt_or_ge n₀ 2 with h2 | h2
  · have h := hn₀ 1 (by omega) (α + 1) inferInstance (lt_add_one_onote α)
    rw [fastGrowing_at_one, fastGrowing_at_one] at h
    exact lt_irrefl _ h
  · have hc : n₀ < coeffNorm α := by omega
    obtain ⟨β, hβ, hαβ, hle⟩ := exists_fastGrowing_le α (by omega) hc
    exact absurd (hn₀ n₀ le_rfl β hβ hαβ) (not_lt.2 hle)

/-- **The least threshold up to `ε₀`** (ModernMath, `thm:fast-growing-domination`): for a notation
`α` in normal form, `max {2, c(α), h(α) + 1}` is the least `n₀` such that, for every `n ≥ n₀`,
`f_α(n) < f_β(n)` for every notation `β` in normal form with `α < β`, and
`f_α(n) < f_{ε₀}(n)`. -/
theorem isLeast_fastGrowing_lt_fastGrowingε₀ (α : ONote) [α.NF] :
    IsLeast {n₀ | ∀ n ≥ n₀, (∀ β : ONote, β.NF → α < β → α.fastGrowing n < β.fastGrowing n) ∧
        α.fastGrowing n < fastGrowingε₀ n}
      (max 2 (max (coeffNorm α) (height α + 1))) := by
  refine ⟨fun n hn => ⟨fun β hβ hαβ => fastGrowing_lt_fastGrowing α (le_trans ?_ hn) β hαβ,
    fastGrowing_lt_fastGrowingε₀ α hn⟩, fun n₀ hn₀ => ?_⟩
  · exact max_le_max le_rfl (le_max_left _ _)
  · have h1 := (isLeast_fastGrowing_lt_fastGrowing α).2 fun n hn => (hn₀ n hn).1
    have h2 : 2 ≤ n₀ := le_trans (le_max_left _ _) h1
    have hc : coeffNorm α ≤ n₀ := le_trans (le_max_right _ _) h1
    by_contra hlt
    rw [not_le, lt_max_iff, lt_max_iff] at hlt
    have hd : n₀ ≤ height α := by omega
    have h := (hn₀ (height α) hd).2
    rw [fastGrowingε₀_eq] at h
    rcases (le_def.1 (tower_height_le α)).lt_or_eq with h3 | h3
    · have h4 := fastGrowing_lt_fastGrowing (tower (height α)) (n := height α)
        (max_le (by omega) (le_trans (coeffNorm_tower_le _) (by omega))) α h3
      omega
    · rw [repr_inj.1 h3] at h
      exact lt_irrefl _ h

/-! ### The coefficient term cannot be dropped at `ε₀` -/

/-- `τ_{j+2}[i] = ω ^ ω ^ ⋯ ^ (i + 1)`, with `j` powers of `ω`. -/
theorem fundamentalSequence_tower (j : ℕ) :
    fundamentalSequence (tower (j + 2)) =
      Sum.inr fun i => (fun a => oadd a 1 0)^[j] (oadd 0 i.succPNat 0) := by
  induction j with
  | zero => rfl
  | succ j ih =>
    rw [show j + 1 + 2 = (j + 2) + 1 by omega, tower_succ]
    simp [fundamentalSequence, ih, Function.iterate_succ_apply']

theorem height_iterate (j : ℕ) (x : ONote) :
    height ((fun a => oadd a 1 0)^[j] x) = height x + j := by
  induction j with
  | zero => rfl
  | succ j ih => rw [Function.iterate_succ_apply', height_oadd, ih]; simp; omega

theorem coeffNorm_iterate (j : ℕ) (x : ONote) (hx : 1 ≤ coeffNorm x) :
    coeffNorm ((fun a => oadd a 1 0)^[j] x) = coeffNorm x := by
  induction j with
  | zero => rfl
  | succ j ih => rw [Function.iterate_succ_apply', coeffNorm_oadd, ih]; simp; omega

instance nf_iterate (j : ℕ) (x : ONote) [NF x] : NF ((fun a => oadd a 1 0)^[j] x) := by
  induction j with
  | zero => assumption
  | succ j ih => rw [Function.iterate_succ_apply']; infer_instance

/-- For every `n ≥ 2`, `α = τ_n[n]` satisfies `h(α) + 1 = n` and `c(α) = n + 1`, and
`f_α(n) = f_{ε₀}(n)`: the bound `n ≥ max 2 (h α + 1)` alone does not give
`f_α(n) < f_{ε₀}(n)`. -/
theorem coeffNorm_needed_at_ε₀ (n : ℕ) (hn : 2 ≤ n) :
    ∃ α, NF α ∧ height α + 1 = n ∧ coeffNorm α = n + 1 ∧ fastGrowing α n = fastGrowingε₀ n := by
  obtain ⟨j, rfl⟩ : ∃ j, n = j + 2 := ⟨n - 2, by omega⟩
  refine ⟨(fun a => oadd a 1 0)^[j] (oadd 0 (j + 2).succPNat 0), inferInstance, ?_, ?_, ?_⟩
  · rw [height_iterate]; simp; omega
  · rw [coeffNorm_iterate _ _ (by simp)]; simp
  · rw [fastGrowingε₀_eq, fastGrowing_limit _ (fundamentalSequence_tower j)]

/-! ### A pair with a smaller threshold -/

/-- **For a particular pair the thresholds need not be the least** (ModernMath,
`thm:fast-growing-domination`): for `α = 4` both thresholds are `4`, but `f_4(n) < f_{ω+1}(n)`
and `f_4(n) < f_{ε₀}(n)` for every `n ≥ 3`. -/
theorem fastGrowing_four_lt :
    max 2 (coeffNorm 4) = 4 ∧ max 2 (max (coeffNorm 4) (height 4 + 1)) = 4 ∧
      (4 : ONote) < ONote.omega + 1 ∧
      ∀ n ≥ 3, fastGrowing 4 n < (ONote.omega + 1).fastGrowing n ∧
        fastGrowing 4 n < fastGrowingε₀ n := by
  have hc : coeffNorm 4 = 4 := rfl
  have hh : height 4 = 1 := rfl
  have hω : ONote.omega + 1 = oadd 1 1 1 := rfl
  have : NF (4 : ONote) := nf_ofNat 4
  have : NF ONote.omega := inferInstanceAs (NF (oadd 1 1 0))
  have hlt : (4 : ONote) < ONote.omega + 1 := by
    rw [hω]
    exact oadd_lt_oadd_1 (inferInstanceAs (NF (oadd 0 (Nat.succPNat 3) 0))) (oadd_pos _ _ _)
  refine ⟨by decide, by decide, hlt, fun n hn => ?_⟩
  rcases Nat.lt_or_ge n 4 with h4 | h4
  · obtain rfl : n = 3 := by omega
    -- `f_4(3) = f_ω(3) < f_{ω+1}(3) < f_{ε₀}(3)`
    have hs : fundamentalSequence (ONote.omega + 1) = Sum.inl (some ONote.omega) := by
      rw [hω]; rfl
    have hl : fundamentalSequence ONote.omega = Sum.inr fun i => oadd 0 i.succPNat 0 := rfl
    have h1 : fastGrowing 4 3 = fastGrowing ONote.omega 3 := by rw [fastGrowing_limit _ hl]; rfl
    have h2 : fastGrowing ONote.omega 3 < fastGrowing (ONote.omega + 1) 3 :=
      fastGrowing_lt_of_succ hs (by omega)
    have h3 : fastGrowing (ONote.omega + 1) 3 < fastGrowingε₀ 3 :=
      fastGrowing_lt_fastGrowingε₀ _ (by rw [hω]; decide)
    exact ⟨h1 ▸ h2, h1 ▸ h2.trans h3⟩
  · exact ⟨fastGrowing_lt_fastGrowing 4 (by rw [hc]; exact max_le (by omega) h4) _ hlt,
      fastGrowing_lt_fastGrowingε₀ 4
        (by rw [hc, hh]; exact max_le (by omega) (max_le h4 (by omega)))⟩

end ModernMath.ONote
