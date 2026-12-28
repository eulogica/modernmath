---
description: "Lie algebras: ideals and modules, solvable and semisimple Lie algebras, the Killing form, and enveloping algebras; root systems, Weyl groups, Cartan matrices, and Geck's construction."
---

(sec-about-nonassociative-rings)=
# Nonassociative rings and algebras

This area of [ModernMath](#sec-modernmath) is the area 17-XX of MSC2020, the Mathematics
Subject Classification. Its pages are grouped by the sub-areas of MSC2020 that hold
their primary codes. Each sub-area below links to its page in the
[tree of ModernMath](https://modernmath.com/msc/17-XX/), with its subjects and the pages
in it. Permanent tags assigned in this area begin with Q.

* [17Axx General nonassociative rings](https://modernmath.com/msc/17Axx/):
  power-associative, flexible, and Leibniz algebras, division and composition algebras,
  free algebras, superalgebras, and algebras with ternary and other operations.
* [17Bxx Lie algebras and Lie superalgebras](https://modernmath.com/msc/17Bxx/): Lie
  algebras with their ideals, modules, and derivations, solvable and nilpotent Lie
  algebras, the Killing form and semisimple Lie algebras, universal enveloping algebras,
  root systems with their Weyl groups, bases, and Cartan matrices, and Geck's
  construction of the Lie algebra of a root system.
* [17Cxx Jordan algebras (algebras, triples and pairs)](https://modernmath.com/msc/17Cxx/):
  identities, structure theory, simple and semisimple algebras, exceptional structures,
  and applications.
* [17Dxx Other nonassociative rings and algebras](https://modernmath.com/msc/17Dxx/):
  other nonassociative rings and algebras, among them alternative and Mal'tsev algebras.

A module over a Lie algebra is a module over its universal enveloping algebra, which is an associative
algebra. So the pages use the area [Associative rings and algebras](#sec-about-associative-rings), above all [simple modules](#sec-semisimple-modules)
and [the density theorem](#sec-density). The radical of a Lie algebra, which is the sum of
its solvable ideals, plays the part of [the Jacobson radical](#sec-jacobson-radical) of a ring.
In finite dimension over a field it is the largest solvable ideal
({prf:ref}`prop-lie-radical`).

Except for [Geck's construction](#sec-geck-construction), the pages on root systems do not depend on the pages on Lie algebras. They use linear algebra and,
for the Weyl group, word lengths and presentations of groups. The Weyl group of a root system is a
Coxeter group, so these pages belong together with the pages on [Coxeter
groups](#sec-coxeter-groups) and on [their geometric
representation](#sec-geometric-representation-coxeter-groups) in the area [Group theory and
generalizations](#sec-about-group-theory).

**Conventions.** $R$ is a commutative ring with $1$, and $K$ is a field. Associative algebras have
an identity element, and homomorphisms of associative algebras preserve it. Lie algebras are defined over $R$, and they may
have infinite dimension; every result states what it assumes of the dimension and of the
characteristic of $K$, and whether $K$ is algebraically closed. A simple Lie algebra is not abelian. A Lie algebra is semisimple if it
is the direct sum of ideals that are simple Lie algebras; in particular, the zero Lie algebra is semisimple. In finite dimension over a
field of characteristic $0$, a Lie algebra is semisimple if and only if its radical is zero, and
{prf:ref}`rem-lie-semisimple-terminology` compares the two conditions in general. Root systems are finite subsets of a vector space over a field of characteristic $0$.
They satisfy the integrality condition, but they need not be reduced.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

% history

Lie algebras arose in Lie's study of continuous groups of transformations. Killing, Engel, and Cartan
developed the theory of complex Lie algebras between 1888 and 1894. Weyl introduced the name Lie algebra in 1934, and Jacobson showed in 1935 that the
great majority of the classical results on the structure of Lie algebras remain true over every field of characteristic zero {cite:p}`BourbakiLie1` (Historical Note to
Chapters I to III, part IV). Kaplansky points out that the structure theory of Lie
algebras preceded the analogous theory of associative algebras {cite:p}`Kaplansky1963Lie` (pp. 121–122). The histories of the pages give the details.

The pages on Lie algebras follow the books of Bourbaki {cite:p}`BourbakiLie1` and Serre {cite:p}`Serre1987Lie`. The pages on root systems follow the later chapters of Bourbaki
{cite:p}`BourbakiLie2002` and the books of Serre {cite:p}`Serre1987Lie` and Humphreys {cite:p}`Humphreys1990`. The page on
Geck's construction follows his paper {cite:p}`Geck2017` and his lecture notes {cite:p}`Geck2026`.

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
