---
description: "Calculus of variations and optimal control, the area 49-XX of MSC2020 in ModernMath: the direct method for the existence of minima, weak lower semicontinuity, integral functionals on Sobolev spaces, variational inequalities, and the minimax theorem."
---

(sec-about-calculus-of-variations)=
# Calculus of variations and optimal control; optimization

This area of [ModernMath](#sec-modernmath) is the area 49-XX of MSC2020, the Mathematics
Subject Classification. Its pages are grouped by the sub-areas of MSC2020 that hold
their primary codes. Each sub-area below links to its page in the
[tree of ModernMath](https://modernmath.com/msc/49-XX/), with its subjects and the pages
in it. Permanent tags assigned in this area begin with Z9.

* [49Jxx Existence theories in calculus of variations and optimal control](https://modernmath.com/msc/49Jxx/):
  the direct method in the calculus of variations, variational inequalities, and the minimax
  theorem.
* [49Kxx Optimality conditions](https://modernmath.com/msc/49Kxx/): the Euler–Lagrange
  equation, with its boundary conditions and multipliers, and the conditions that are
  satisfied at an optimum in optimal control and in minimax problems.
* [49Lxx Hamilton-Jacobi theories](https://modernmath.com/msc/49Lxx/): Hamilton–Jacobi
  equations in optimal control and differential games, dynamic programming, and
  viscosity solutions.
* [49Mxx Numerical methods in optimal control](https://modernmath.com/msc/49Mxx/):
  Newton-type methods, relaxation, discrete approximations, decomposition, duality, and
  nonlinear programming.
* [49Nxx Miscellaneous topics in calculus of variations and optimal control](https://modernmath.com/msc/49Nxx/):
  linear-quadratic problems, duality, periodic and impulsive control, incomplete
  information, feedback, regularity, differential games, and mean field games.
* [49Qxx Manifolds and measure-geometric topics](https://modernmath.com/msc/49Qxx/):
  minimal surfaces, the optimization of shapes, geometric measure theory with currents,
  and optimal transportation.
* [49Rxx Variational methods for eigenvalues of operators](https://modernmath.com/msc/49Rxx/).
* [49Sxx Variational principles of physics](https://modernmath.com/msc/49Sxx/).

The functions among which one
minimises belong to [Sobolev spaces](#sec-sobolev-spaces), in the area of functional analysis, and the results are applied to
elliptic equations in [](#sec-dirichlet-problem), in the area of partial differential equations.

**Conventions.** Vector spaces are real, and functionals may take the value $\infty$, but not the value $-\infty$.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

% history

The existence of minima was first studied for Dirichlet's principle, which Hilbert proved for potential functions on Riemann surfaces in a memoir of 1901,
reprinted in 1904 {cite:p}`Hilbert1904`. Tonelli based the calculus of variations for functions of one variable on the semicontinuity of the integrals
{cite:p}`Tonelli1934`. Stampacchia's theorem on variational inequalities, which he applied to elliptic equations in 1965 {cite:p}`Stampacchia1965`, was the starting point
of the theory of these inequalities according to Brezis {cite:p}`Brezis2011`. Each page gives its own history.

% formalisation-note

% begin mathlib (msc/tools/mathlib.py)

**Mathlib in this area.** Mathlib, the community library of formalised mathematics for the Lean theorem prover, treats the subjects of this area in the folders and files below, at the commit to which the formal links of ModernMath are pinned ([`9a422c5`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52)). Each is listed under the most specific class of MSC2020 that it fits, and links to its source; each class links to its page in the tree of ModernMath. Folder links provide navigation to material whose contents may span several MSC classes; they do not assign every contained file to one class. More specific descendant links and links from different classes may also be listed.

* [**49Jxx**](https://modernmath.com/msc/49Jxx/) Existence theories in calculus of variations and optimal control
  * [**49J35**](https://modernmath.com/msc/49J35/) Existence of solutions for minimax problems: [`Mathlib/Topology/Sion.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Topology/Sion.lean)
* [**49Kxx**](https://modernmath.com/msc/49Kxx/) Optimality conditions
  * [**49K27**](https://modernmath.com/msc/49K27/) Optimality conditions for problems in abstract spaces: [`Mathlib/Analysis/Calculus/LagrangeMultipliers.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Calculus/LagrangeMultipliers.lean), [`Mathlib/Analysis/Calculus/LocalExtr/Basic.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Calculus/LocalExtr/Basic.lean), [`Mathlib/Analysis/Calculus/LocalExtr/LineDeriv.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Calculus/LocalExtr/LineDeriv.lean)
% end mathlib
