---
description: "Potential theory, the area 31-XX of MSC2020 in ModernMath: harmonic functions, the Poisson integral, Newtonian potentials, Green functions, and the Dirichlet problem."
---

(sec-about-potential-theory)=
# Potential theory

This area of [ModernMath](#sec-modernmath) is the area 31-XX of MSC2020, the Mathematics
Subject Classification. Its pages are grouped by the sub-areas of MSC2020 that hold
their primary codes. Each sub-area below links to its page in the
[tree of ModernMath](https://modernmath.com/msc/31-XX/), with its subjects and the pages
in it. Permanent tags assigned in this area begin with Z0.

* [31Axx Two-dimensional potential theory](https://modernmath.com/msc/31Axx/): harmonic
  and subharmonic functions of two variables, integral representations, capacity and
  harmonic measure, boundary behaviour, and boundary value problems.
* [31Bxx Higher-dimensional potential theory](https://modernmath.com/msc/31Bxx/):
  harmonic functions, the Poisson integral, Newtonian potentials and Green functions,
  and Perron's method for the Dirichlet problem.
* [31Cxx Generalizations of potential theory](https://modernmath.com/msc/31Cxx/):
  plurisubharmonic functions, potential theory on manifolds and on graphs, Dirichlet
  forms, the Martin boundary, and fine and nonlinear potential theory.
* [31Dxx Axiomatic potential theory](https://modernmath.com/msc/31Dxx/).
* [31Exx Potential theory on fractals and metric spaces](https://modernmath.com/msc/31Exx/).

The results are used for elliptic equations with variable
coefficients, in the area of partial differential equations,
for example for [the Dirichlet problem](#sec-dirichlet-problem) and for [maximum principles](#sec-classical-maximum-principles).

**Conventions.** The pages treat the Laplace operator on open subsets of $\mathbb{R}^n$ with $n\ge1$, and functions are real-valued. The Newtonian kernel has the sign for which it is positive for $n\ge3$, so potentials solve the equation $-\Delta u=f$.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

% history

Green introduced the function that carries his name in 1828 {cite:p}`Green1828`. Gauss derived the mean value property for the potentials of masses in his memoir of 1840 {cite:p}`Gauss1840`. In 1870 Schwarz stated that the formula of Poisson solves the Dirichlet problem on a disc {cite:p}`Schwarz1870`. Perron’s method, which treats all bounded regions, dates from
1923 {cite:p}`Perron1923`. The book of Kellogg from 1929 is an account of the subject in three dimensions {cite:p}`Kellogg1929`. Each page gives its own history.

% formalisation-note

% begin mathlib (msc/tools/mathlib.py)

**Mathlib in this area.** Mathlib, the community library of formalised mathematics for the Lean theorem prover, treats the subjects of this area in the folders and files below, at the commit to which the formal links of ModernMath are pinned ([`9a422c5`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52)). Each is listed under the most specific class of MSC2020 that it fits, and links to its source; each class links to its page in the tree of ModernMath. Folder links provide navigation to material whose contents may span several MSC classes; they do not assign every contained file to one class. More specific descendant links and links from different classes may also be listed.

* [**31Axx**](https://modernmath.com/msc/31Axx/) Two-dimensional potential theory: [`Mathlib/Analysis/Complex/Harmonic`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Complex/Harmonic)
  * [**31A05**](https://modernmath.com/msc/31A05/) Harmonic, subharmonic, superharmonic functions in two dimensions: [`Mathlib/Analysis/Complex/Harmonic/Analytic.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Complex/Harmonic/Analytic.lean), [`Mathlib/Analysis/Complex/Harmonic/Liouville.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Complex/Harmonic/Liouville.lean), [`Mathlib/Analysis/Complex/Harmonic/MeanValue.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Complex/Harmonic/MeanValue.lean)
  * [**31A10**](https://modernmath.com/msc/31A10/) Integral representations, integral operators, integral equations methods in two dimensions: [`Mathlib/Analysis/Complex/Harmonic/Poisson.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Complex/Harmonic/Poisson.lean)
* [**31Bxx**](https://modernmath.com/msc/31Bxx/) Higher-dimensional potential theory
  * [**31B05**](https://modernmath.com/msc/31B05/) Harmonic, subharmonic, superharmonic functions in higher dimensions: [`Mathlib/Analysis/InnerProductSpace/Harmonic`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/InnerProductSpace/Harmonic)
% end mathlib
