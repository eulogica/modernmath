---
description: "Difference and functional equations, the area 39-XX of MSC2020 in ModernMath: linear recurrence sequences over a commutative semiring."
---

(sec-about-difference-and-functional-equations)=
# Difference and functional equations

This area of [ModernMath](#sec-modernmath) is the area 39-XX of MSC2020, the
Mathematics Subject Classification. Permanent tags assigned in this area begin
with Z4.

Its pages treat linear recurrence sequences. In the sub-area 39Axx, a linear recurrence over a commutative semiring has a unique solution for each tuple of initial values, and the solutions form a free semimodule of rank equal to the order; when the coefficients lie in a field, this rank is the dimension of the solution space ([linear recurrence sequences](#sec-linear-recurrences)).

**Conventions.** A commutative semiring is a semiring, in the sense of {prf:ref}`def-semiring`, whose multiplication is commutative. A commutative ring is a commutative semiring in which every element has an additive inverse. Sequences are indexed by the natural numbers, beginning at $0$. The dimension of a vector space is that of {prf:ref}`def-dimension`.

Its pages are grouped by the sub-areas of MSC2020 that hold their primary
codes; the map on the [front page](#sec-modernmath) shows these groups, and
the [tree of ModernMath](https://modernmath.com/msc/39-XX/) shows the area
with its sub-areas and subjects.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

% history

Sequences in which each term is the sum of a fixed number of preceding terms, each multiplied by a constant, were treated
by Cassini and by de Moivre, and used by Daniel Bernoulli and Euler to solve algebraic equations. Lagrange connected them
with linear equations in finite differences, and expressed the general term by the powers of the roots of the characteristic
equation when these roots are distinct (Chapter XVII, p. 407 of {cite}`Dickson1919`).

The page on [linear recurrence sequences](#sec-linear-recurrences) treats these sequences over a commutative semiring. A linear recurrence has exactly one
solution with prescribed initial values, and the solutions form a free semimodule of rank equal to the order. Over a
commutative ring, a geometric sequence is a solution if and only if its ratio is a root of the characteristic polynomial.

% formalisation-note

% begin mathlib (msc/tools/mathlib.py)

**Mathlib in this area.** Mathlib, the community library of formalised mathematics for the Lean theorem prover, treats the subjects of this area in the folders and files below, at the commit to which the formal links of ModernMath are pinned ([`9a422c5`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52)). Each is listed under the most specific class of MSC2020 that it fits, and links to its source; each class links to its page in the tree of ModernMath. Folder links provide navigation to material whose contents may span several MSC classes; they do not assign every contained file to one class. More specific descendant links and links from different classes may also be listed.

* [**39Axx**](https://modernmath.com/msc/39Axx/) Difference equations
  * [**39A06**](https://modernmath.com/msc/39A06/) Linear difference equations: [`Mathlib/Algebra/LinearRecurrence.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Algebra/LinearRecurrence.lean)
  * [**39A22**](https://modernmath.com/msc/39A22/) Growth, boundedness, comparison of solutions to difference equations: [`Mathlib/Analysis/ODE/DiscreteGronwall.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/ODE/DiscreteGronwall.lean)
  * [**39A70**](https://modernmath.com/msc/39A70/) Difference operators: [`Mathlib/Algebra/Group/ForwardDiff.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Algebra/Group/ForwardDiff.lean)
* [**39Bxx**](https://modernmath.com/msc/39Bxx/) Functional equations and inequalities
  * [**39B62**](https://modernmath.com/msc/39B62/) Functional inequalities, including subadditivity, convexity, etc.: [`Mathlib/Analysis/Subadditive.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Subadditive.lean)
% end mathlib
