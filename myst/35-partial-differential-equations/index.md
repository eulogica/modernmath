---
description: "Partial differential equations, the area 35-XX of MSC2020 in ModernMath: weak solutions of the Dirichlet problem for elliptic equations of second order, Dirichlet’s principle, the regularity of weak solutions, the Neumann problem, the Fredholm alternative, maximum principles, Hölder continuity, Harnack’s inequality, and Schauder estimates."
---

(sec-about-partial-differential-equations)=
# Partial differential equations

This area of [ModernMath](#sec-modernmath) is the area 35-XX of MSC2020, the
Mathematics Subject Classification. Its pages treat, in the
sub-area 35Bxx Qualitative properties of solutions to partial differential equations, maximum principles for elliptic equations of second order, for [classical solutions](#sec-classical-maximum-principles),
for [weak solutions](#sec-maximum-principle-weak-solutions), and for [functions with weak derivatives of second order in $L^n$](#sec-aleksandrov-bakelman-pucci), the Hölder continuity of weak solutions [in the interior](#sec-holder-continuity-weak-solutions) and [up to the boundary](#sec-holder-continuity-boundary), [Harnack's inequality](#sec-harnack-inequality-weak-solutions), [the Hölder continuity of the gradient](#sec-holder-continuity-gradient), and [Schauder estimates](#sec-schauder-estimates) for the second derivatives, and in the sub-area 35Jxx Elliptic equations and elliptic systems, [the Dirichlet problem](#sec-dirichlet-problem) for elliptic equations of second order, with weak solutions
and Dirichlet's principle, the regularity of the weak solutions [in the interior](#sec-interior-regularity) and [up to
the boundary](#sec-boundary-regularity), [the Neumann problem](#sec-neumann-problem) and mixed boundary conditions, [the Fredholm alternative](#sec-elliptic-fredholm-alternative), and [the Dirichlet problem in Hölder spaces](#sec-dirichlet-problem-holder-spaces). Permanent tags assigned in this area begin
with Z3.

Its pages are grouped by the sub-areas of MSC2020 that hold their primary
codes; the map on the [front page](#sec-modernmath) shows these groups, and
the [tree of ModernMath](https://modernmath.com/msc/35-XX/) shows the area
with its sub-areas and subjects. Solutions are sought in [Sobolev spaces](#sec-sobolev-spaces),
in the area of functional analysis, and they are found by the methods of the calculus of variations, in [](#sec-direct-method) and
[](#sec-variational-inequalities).

**Conventions.** Equations are considered on open subsets of $\mathbb{R}^n$, and functions are real-valued. No regularity of the boundary is assumed unless this is stated.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

% history

Gauss, Thomson, and Dirichlet solved boundary value problems by assuming that an integral has a minimum. According to Hilbert, Weierstrass was the first to see that
this inference is inadmissible, and Hilbert gave a rigorous proof for potential functions on Riemann surfaces in a memoir of 1901, reprinted in 1904
{cite:p}`Hilbert1904`. Stampacchia treated elliptic equations with discontinuous coefficients in 1965 {cite:p}`Stampacchia1965`, with weak solutions and boundary values in the
sense of Sobolev spaces. The pages give their own histories.

% formalisation-note

% begin mathlib (msc/tools/mathlib.py)

**Mathlib in this area.** Mathlib, the community library of formalised mathematics for the Lean theorem prover, treats the subjects of this area in the folders and files below, at the commit to which the formal links of ModernMath are pinned ([`9a422c5`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52)). Each is listed under the most specific class of MSC2020 that it fits, and links to its source; each class links to its page in the tree of ModernMath. Folder links provide navigation to material whose contents may span several MSC classes; they do not assign every contained file to one class. More specific descendant links and links from different classes may also be listed.

* [**35Jxx**](https://modernmath.com/msc/35Jxx/) Elliptic equations and elliptic systems
  * [**35J05**](https://modernmath.com/msc/35J05/) Laplace operator, Helmholtz equation (reduced wave equation), Poisson equation: [`Mathlib/Analysis/InnerProductSpace/Laplacian.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/InnerProductSpace/Laplacian.lean)
% end mathlib
