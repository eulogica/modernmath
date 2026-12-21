---
description: "Operator theory: invertible operators, left and right inverses, the spectrum of an operator, Fredholm operators and their index, compact operators and the Fredholm alternative."
---

(sec-about-operator-theory)=
# Operator theory

This area of [ModernMath](#sec-modernmath) is the area 47-XX of MSC2020, the
Mathematics Subject Classification. Its entries treat bounded linear operators between
Banach spaces: invertibility and one-sided inverses, Fredholm operators and their index,
and compact operators with the Fredholm alternative. Permanent tags assigned in this area
begin with K.

Its entries are grouped by the sub-areas of MSC2020 that hold their primary
codes; the map on the [front page](#sec-modernmath) shows these groups, and
the [tree of ModernMath](https://modernmath.com/msc/47-XX/) shows the area
with its sub-areas and subjects. *47Axx General theory of linear operators* treats
[invertible operators, left and right inverses and the spectrum of an operator](#sec-invertible-operators),
and [Fredholm operators](#sec-fredholm-operators), with Atkinson's
theorem, the openness of the set of Fredholm operators and the stability and additivity
of the index. *47Bxx Special classes of linear
operators* treats [compact operators](#sec-compact-operator-theory): the Riesz theory of
$\lambda I-K$, the Fredholm alternative and the spectrum of a compact operator.

The area rests on the basic theory of Banach spaces in the area
[Functional analysis](#sec-about-functional-analysis):
[bounded operators and compact operators](#sec-normed-spaces),
[finite-dimensional spaces and Riesz's lemma](#sec-finite-dimension), and
[the open mapping theorem and complemented subspaces](#sec-baire-principles). The
[spectrum of an element of a Banach algebra](#sec-banach-algebras) is, for the algebra of
operators on a complex Banach space, the spectrum of an operator treated here, and the
[compact operators on a Hilbert space as a C\*-algebra](#sec-compact-operators) are treated
in their own entry. The statements of the area are linked to their formalisations in
Mathlib and, where Mathlib does not state them, in Tau Ceti.

**Conventions.** The scalar field $\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$,
and every statement of the area is asserted for both fields, also when its only source
treats one of them: Brezis ({cite}`Brezis2011`) works over $\mathbb{R}$ and Davidson
({cite}`Davidson2025`) over $\mathbb{F}$, with complex scalars for the spectrum, and the proofs
given here do not depend on the field. An *operator* is a bounded linear map,
$B(X,Y)$ is the space of operators from $X$ to $Y$ with the operator norm and
$B(X)=B(X,X)$ ({prf:ref}`def-operator-norm`), $B_X$ is the closed unit ball of $X$,
$I_X$ or $I$ is the identity of $X$, and $\ker T$ and $TX$ are the kernel and the range of
$T$. A *complement* of a closed subspace is as in
{prf:ref}`def-complemented-subspace`, and $X=V\oplus W$ means that $W$ is a
complement of $V$ in $X$.

Of the folders and files of Mathlib on the subjects of this area, the
[tree of ModernMath](https://modernmath.com/msc/47-XX/) lists only the files on
functions defined through the continuous functional calculus (47A60), below.

% begin mathlib (msc/tools/mathlib.py)
## Mathlib in this area

Mathlib, the community library of formalised mathematics for the Lean theorem prover, treats the subjects of this area in the folders and files below, at the commit to which the formal links of ModernMath are pinned ([`9a422c5`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52)). Each is listed under the most specific class of MSC2020 that it fits, and links to its source; each class links to its page in the tree of ModernMath. Folder links provide navigation to material whose contents may span several MSC classes; they do not assign every contained file to one class. More specific descendant links and links from different classes may also be listed.

* [**47Axx**](https://modernmath.com/msc/47Axx/) General theory of linear operators
  * [**47A60**](https://modernmath.com/msc/47A60/) Functional calculus for linear operators: [`Mathlib/Analysis/SpecialFunctions/ContinuousFunctionalCalculus/Abs.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/SpecialFunctions/ContinuousFunctionalCalculus/Abs.lean), [`Mathlib/Analysis/SpecialFunctions/ContinuousFunctionalCalculus/ExpLog/Basic.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/SpecialFunctions/ContinuousFunctionalCalculus/ExpLog/Basic.lean), [`Mathlib/Analysis/SpecialFunctions/ContinuousFunctionalCalculus/ExpLog/Order.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/SpecialFunctions/ContinuousFunctionalCalculus/ExpLog/Order.lean), [`Mathlib/Analysis/SpecialFunctions/ContinuousFunctionalCalculus/PosPart/Basic.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/SpecialFunctions/ContinuousFunctionalCalculus/PosPart/Basic.lean), [`Mathlib/Analysis/SpecialFunctions/ContinuousFunctionalCalculus/PosPart/Isometric.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/SpecialFunctions/ContinuousFunctionalCalculus/PosPart/Isometric.lean), [`Mathlib/Analysis/SpecialFunctions/ContinuousFunctionalCalculus/Rpow/Basic.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/SpecialFunctions/ContinuousFunctionalCalculus/Rpow/Basic.lean), [`Mathlib/Analysis/SpecialFunctions/ContinuousFunctionalCalculus/Rpow/ConjSqrt.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/SpecialFunctions/ContinuousFunctionalCalculus/Rpow/ConjSqrt.lean), [`Mathlib/Analysis/SpecialFunctions/ContinuousFunctionalCalculus/Rpow/IntegralRepresentation.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/SpecialFunctions/ContinuousFunctionalCalculus/Rpow/IntegralRepresentation.lean), [`Mathlib/Analysis/SpecialFunctions/ContinuousFunctionalCalculus/Rpow/Isometric.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/SpecialFunctions/ContinuousFunctionalCalculus/Rpow/Isometric.lean), [`Mathlib/Analysis/SpecialFunctions/ContinuousFunctionalCalculus/Rpow/Measurable.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/SpecialFunctions/ContinuousFunctionalCalculus/Rpow/Measurable.lean), [`Mathlib/Analysis/SpecialFunctions/ContinuousFunctionalCalculus/Rpow/Order.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/SpecialFunctions/ContinuousFunctionalCalculus/Rpow/Order.lean), [`Mathlib/Analysis/SpecialFunctions/ContinuousFunctionalCalculus/Rpow/RingInverseOrder.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/SpecialFunctions/ContinuousFunctionalCalculus/Rpow/RingInverseOrder.lean)
% end mathlib

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```
