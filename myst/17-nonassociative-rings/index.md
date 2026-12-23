---
description: "Nonassociative rings and algebras, the area 17-XX of MSC2020 in ModernMath: its sub-areas and subjects, and the folders and files of Mathlib on them."
---

(sec-about-nonassociative-rings)=
# Nonassociative rings and algebras

This area of [ModernMath](#sec-modernmath) is the area 17-XX of MSC2020, the
Mathematics Subject Classification. Permanent tags assigned in this area begin
with Q.

Its entries are grouped by the sub-areas of MSC2020 that hold their primary
codes; the map on the [front page](#sec-modernmath) shows these groups, and
the [tree of ModernMath](https://modernmath.com/msc/17-XX/) shows the area
with its sub-areas and subjects. The folders and files of Mathlib on these
subjects are listed at the foot of the page.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

% formalisation-note

% begin mathlib (msc/tools/mathlib.py)

**Mathlib in this area.** Mathlib, the community library of formalised mathematics for the Lean theorem prover, treats the subjects of this area in the folders and files below, at the commit to which the formal links of ModernMath are pinned ([`9a422c5`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52)). Each is listed under the most specific class of MSC2020 that it fits, and links to its source; each class links to its page in the tree of ModernMath. Folder links provide navigation to material whose contents may span several MSC classes; they do not assign every contained file to one class. More specific descendant links and links from different classes may also be listed.

* [**17Axx**](https://modernmath.com/msc/17Axx/) General nonassociative rings
  * [**17A50**](https://modernmath.com/msc/17A50/) Free nonassociative algebras: [`Mathlib/Algebra/FreeNonUnitalNonAssocAlgebra.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Algebra/FreeNonUnitalNonAssocAlgebra.lean)
* [**17Bxx**](https://modernmath.com/msc/17Bxx/) Lie algebras and Lie superalgebras: [`Mathlib/Algebra/Lie`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Algebra/Lie)
  * [**17B01**](https://modernmath.com/msc/17B01/) Identities, free Lie (super)algebras: [`Mathlib/Algebra/Lie/Free.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Algebra/Lie/Free.lean)
  * [**17B10**](https://modernmath.com/msc/17B10/) Representations of Lie algebras and Lie superalgebras, algebraic theory (weights): [`Mathlib/Algebra/Lie/Weights`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Algebra/Lie/Weights), [`Mathlib/Algebra/Lie/Character.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Algebra/Lie/Character.lean), [`Mathlib/Algebra/Lie/Sl2.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Algebra/Lie/Sl2.lean)
  * [**17B20**](https://modernmath.com/msc/17B20/) Simple, semisimple, reductive (super)algebras: [`Mathlib/Algebra/Lie/Semisimple`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Algebra/Lie/Semisimple), [`Mathlib/Algebra/Lie/Killing.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Algebra/Lie/Killing.lean), [`Mathlib/Algebra/Lie/Classical.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Algebra/Lie/Classical.lean), [`Mathlib/Algebra/Lie/SerreConstruction.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Algebra/Lie/SerreConstruction.lean), [`Mathlib/Algebra/Lie/Basis`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Algebra/Lie/Basis), [`Mathlib/Algebra/Lie/CartanCriterion.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Algebra/Lie/CartanCriterion.lean)
  * [**17B22**](https://modernmath.com/msc/17B22/) Root systems: [`Mathlib/LinearAlgebra/RootSystem`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/RootSystem), [`Mathlib/LinearAlgebra/Matrix/Cartan`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Matrix/Cartan)
  * [**17B30**](https://modernmath.com/msc/17B30/) Solvable, nilpotent (super)algebras: [`Mathlib/Algebra/Lie/Solvable.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Algebra/Lie/Solvable.lean), [`Mathlib/Algebra/Lie/Nilpotent.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Algebra/Lie/Nilpotent.lean), [`Mathlib/Algebra/Lie/Engel.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Algebra/Lie/Engel.lean), [`Mathlib/Algebra/Lie/LieTheorem.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Algebra/Lie/LieTheorem.lean)
  * [**17B35**](https://modernmath.com/msc/17B35/) Universal enveloping (super)algebras: [`Mathlib/Algebra/Lie/UniversalEnveloping.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Algebra/Lie/UniversalEnveloping.lean)
  * [**17B40**](https://modernmath.com/msc/17B40/) Automorphisms, derivations, other operators for Lie algebras and super algebras: [`Mathlib/Algebra/Lie/Derivation`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Algebra/Lie/Derivation)
  * [**17B56**](https://modernmath.com/msc/17B56/) Cohomology of Lie (super)algebras: [`Mathlib/Algebra/Lie/Cochain.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Algebra/Lie/Cochain.lean)
  * [**17B60**](https://modernmath.com/msc/17B60/) Lie (super)algebras associated with other structures (associative, Jordan, etc.): [`Mathlib/Algebra/Lie/OfAssociative.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Algebra/Lie/OfAssociative.lean)
  * [**17B66**](https://modernmath.com/msc/17B66/) Lie algebras of vector fields and related (super) algebras: [`Mathlib/Algebra/LieRinehartAlgebra`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Algebra/LieRinehartAlgebra)
  * [**17B67**](https://modernmath.com/msc/17B67/) Kac-Moody (super)algebras; extended affine Lie algebras; toroidal Lie algebras: [`Mathlib/Algebra/Lie/Loop.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Algebra/Lie/Loop.lean)
  * [**17B69**](https://modernmath.com/msc/17B69/) Vertex operators; vertex operator algebras and related structures: [`Mathlib/Algebra/Vertex`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Algebra/Vertex)
  * [**17B70**](https://modernmath.com/msc/17B70/) Graded Lie (super)algebras: [`Mathlib/Algebra/Lie/Graded.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Algebra/Lie/Graded.lean)
* [**17Cxx**](https://modernmath.com/msc/17Cxx/) Jordan algebras (algebras, triples and pairs): [`Mathlib/Algebra/Jordan`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Algebra/Jordan)
  * [**17C50**](https://modernmath.com/msc/17C50/) Jordan structures associated with other structures: [`Mathlib/Algebra/Symmetrized.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Algebra/Symmetrized.lean)
* [**17Dxx**](https://modernmath.com/msc/17Dxx/) Other nonassociative rings and algebras
  * [**17D25**](https://modernmath.com/msc/17D25/) Lie-admissible algebras: [`Mathlib/Algebra/NonAssoc`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Algebra/NonAssoc)
% end mathlib
