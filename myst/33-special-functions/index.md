---
description: "Special functions in ModernMath, the area 33-XX of MSC2020: the gamma function, its functional equation, poles, and formulas, and the beta function."
---

(sec-about-special-functions)=
# Special functions

This area of [ModernMath](#sec-modernmath) is the area 33-XX of MSC2020, the Mathematics
Subject Classification. Its pages are grouped by the sub-areas of MSC2020 that hold
their primary codes. Each sub-area below links to its page in the
[tree of ModernMath](https://modernmath.com/msc/33-XX/), with its subjects and the pages
in it. Permanent tags assigned in this area begin with T.

* [33Bxx Elementary classical functions](https://modernmath.com/msc/33Bxx/): the gamma
  function and the beta function.
* [33Cxx Hypergeometric functions](https://modernmath.com/msc/33Cxx/): the classical,
  confluent, and generalized ones, Bessel functions, orthogonal polynomials, spherical
  harmonics, elliptic integrals, and functions of several variables.
* [33Dxx Basic hypergeometric functions](https://modernmath.com/msc/33Dxx/): $q$-gamma
  and $q$-beta functions, basic orthogonal polynomials, Macdonald polynomials, and
  relations with quantum groups.
* [33Exx Other special functions](https://modernmath.com/msc/33Exx/): elliptic functions
  and integrals, Lamé functions, Mathieu functions, and other wave functions,
  Mittag-Leffler functions, Painlevé-type functions, and special functions in
  characteristic $p$.
* [33Fxx Computational aspects of special functions](https://modernmath.com/msc/33Fxx/):
  the numerical evaluation and the symbolic computation of special functions.

**Conventions.** For a real number $x>0$ and $s\in\mathbb{C}$ the power $x^s$ is $\exp(s\ln x)$
({prf:ref}`lem-exponential-logarithm`). Integrals are Lebesgue integrals. The gamma function is not defined at the
non-positive integers, where it has poles ({prf:ref}`thm-gamma-poles`).

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

% history

Daniel Bernoulli and Euler extended the factorial to other numbers in 1729, and Euler represented it by an infinite product
and by an integral. The notation $\Gamma$ is due to Legendre. From the middle of the 19th century the gamma function was
studied as a function of a complex variable, and in 1922 Bohr and Mollerup characterised it on the positive real numbers by
its functional equation and a convexity condition. Aycock gives a detailed account of this development
(Sections 1.1.3.2 and 1.2 of {cite}`Aycock2019`). The histories of the pages give the details.

% formalisation-note

% begin mathlib (msc/tools/mathlib.py)

**Mathlib in this area.** Mathlib, the community library of formalised mathematics for the Lean theorem prover, treats the subjects of this area in the folders and files below, at the commit to which the formal links of ModernMath are pinned ([`9a422c5`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52)). Each is listed under the most specific class of MSC2020 that it fits, and links to its source; each class links to its page in the tree of ModernMath. Folder links provide navigation to material whose contents may span several MSC classes; they do not assign every contained file to one class. More specific descendant links and links from different classes may also be listed.

* [**33-XX**](https://modernmath.com/msc/33-XX/) Special functions: [`Mathlib/Analysis/SpecialFunctions`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/SpecialFunctions)
* [**33Bxx**](https://modernmath.com/msc/33Bxx/) Elementary classical functions: [`Mathlib/Analysis/SpecialFunctions/Log`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/SpecialFunctions/Log), [`Mathlib/Analysis/SpecialFunctions/Pow`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/SpecialFunctions/Pow), [`Mathlib/Analysis/SpecialFunctions/Complex/Log.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/SpecialFunctions/Complex/Log.lean), [`Mathlib/Analysis/SpecialFunctions/Complex/LogDeriv.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/SpecialFunctions/Complex/LogDeriv.lean), [`Mathlib/Analysis/SpecialFunctions/Complex/LogBounds.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/SpecialFunctions/Complex/LogBounds.lean), [`Mathlib/Analysis/SpecialFunctions/Complex/Arg.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/SpecialFunctions/Complex/Arg.lean)
  * [**33B10**](https://modernmath.com/msc/33B10/) Exponential and trigonometric functions: [`Mathlib/Analysis/Complex/Exponential.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Complex/Exponential.lean), [`Mathlib/Analysis/Complex/Trigonometric.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Complex/Trigonometric.lean), [`Mathlib/Analysis/SpecialFunctions/Exp.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/SpecialFunctions/Exp.lean), [`Mathlib/Analysis/SpecialFunctions/ExpDeriv.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/SpecialFunctions/ExpDeriv.lean), [`Mathlib/Analysis/SpecialFunctions/Arcosh.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/SpecialFunctions/Arcosh.lean), [`Mathlib/Analysis/SpecialFunctions/Arsinh.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/SpecialFunctions/Arsinh.lean), [`Mathlib/Analysis/SpecialFunctions/Artanh.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/SpecialFunctions/Artanh.lean), [`Mathlib/Analysis/SpecialFunctions/Trigonometric`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/SpecialFunctions/Trigonometric), [`Mathlib/Analysis/SpecialFunctions/Complex/Arctan.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/SpecialFunctions/Complex/Arctan.lean)
  * [**33B15**](https://modernmath.com/msc/33B15/) Gamma, beta and polygamma functions: [`Mathlib/Analysis/SpecialFunctions/Gamma`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/SpecialFunctions/Gamma), [`Mathlib/MeasureTheory/Integral/Gamma.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/MeasureTheory/Integral/Gamma.lean), [`Mathlib/NumberTheory/Harmonic/GammaDeriv.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/NumberTheory/Harmonic/GammaDeriv.lean)
* [**33Cxx**](https://modernmath.com/msc/33Cxx/) Hypergeometric functions
  * [**33C05**](https://modernmath.com/msc/33C05/) Classical hypergeometric functions, ${}_2F_1$: [`Mathlib/Analysis/SpecialFunctions/OrdinaryHypergeometric.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/SpecialFunctions/OrdinaryHypergeometric.lean)
  * [**33C10**](https://modernmath.com/msc/33C10/) Bessel and Airy functions, cylinder functions, ${}_0F_1$: [`Mathlib/Analysis/SpecialFunctions/Bessel.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/SpecialFunctions/Bessel.lean)
  * [**33C20**](https://modernmath.com/msc/33C20/) Generalized hypergeometric series, ${}_pF_q$: [`Mathlib/Analysis/SpecialFunctions/RegularizedHypergeometric.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/SpecialFunctions/RegularizedHypergeometric.lean)
  * [**33C45**](https://modernmath.com/msc/33C45/) Orthogonal polynomials and functions of hypergeometric type (Jacobi, Laguerre, Hermite, Askey scheme, etc.): [`Mathlib/Analysis/SpecialFunctions/Trigonometric/Chebyshev`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/SpecialFunctions/Trigonometric/Chebyshev), [`Mathlib/RingTheory/Polynomial/Chebyshev.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/RingTheory/Polynomial/Chebyshev.lean), [`Mathlib/RingTheory/Polynomial/Hermite`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/RingTheory/Polynomial/Hermite), [`Mathlib/RingTheory/Polynomial/ShiftedLegendre.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/RingTheory/Polynomial/ShiftedLegendre.lean)
* [**33Exx**](https://modernmath.com/msc/33Exx/) Other special functions
  * [**33E05**](https://modernmath.com/msc/33E05/) Elliptic functions and integrals: [`Mathlib/Analysis/SpecialFunctions/Elliptic`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/SpecialFunctions/Elliptic)
% end mathlib
