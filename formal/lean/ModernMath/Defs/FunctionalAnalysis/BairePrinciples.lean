/-
Copyright (c) 2026 Martino Lupini. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Martino Lupini
-/
module

public import Mathlib.Analysis.Normed.Operator.Banach

/-!
# Complemented subspaces

The definition of the ModernMath entry *The uniform boundedness principle and the open
mapping theorem* (`46-functional-analysis/02-baire-principles`,
<https://modernmath.com/functional-analysis/baire-principles>), in the terms of Mathlib.
The statement and proof files of the entry both import this file, so that the
statements they compare use the same definition.

## Main definitions

* `ModernMath.IsComplementedSubspace`: a closed subspace with a closed complement
  (`def:complemented-subspace`).

## Implementation notes

Mathlib's `Submodule.ClosedComplemented` asks for a continuous projection onto the
subspace; the entry defines complemented subspaces by a closed complement, and proves
the two equivalent for Banach spaces (`prop:complemented-projections`).

Written with the assistance of an AI model (Claude, by Anthropic).
-/

@[expose] public section

namespace ModernMath

variable {𝕜 E : Type*} [NontriviallyNormedField 𝕜] [NormedAddCommGroup E] [NormedSpace 𝕜 E]

/-- A closed subspace `Y` of a normed space is *complemented* if it has a closed
*complement*: a closed subspace `Z` with `Y ⊓ Z = ⊥` and `Y ⊔ Z = ⊤`
(ModernMath, `def:complemented-subspace`). -/
def IsComplementedSubspace (Y : Submodule 𝕜 E) : Prop :=
  IsClosed (Y : Set E) ∧ ∃ Z : Submodule 𝕜 E, IsClosed (Z : Set E) ∧ IsCompl Y Z

end ModernMath
