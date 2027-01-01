---
description: "Approximations and expansions: approximation of continuous functions by polynomials, interpolation, splines, best approximation, estimates of the error, peak functions, and the trapezoidal rule."
---

(sec-about-approximations-and-expansions)=
# Approximations and expansions

This area of [ModernMath](#sec-modernmath) is the area 41-XX of MSC2020, the Mathematics
Subject Classification. Its pages are grouped by the sub-areas of MSC2020 that hold
their primary codes. Each sub-area below links to its page in the
[tree of ModernMath](https://modernmath.com/msc/41-XX/), with its subjects and the pages
in it. Permanent tags assigned in this area begin with Z5.

* [41Axx Approximations and expansions](https://modernmath.com/msc/41Axx/):
  approximation by polynomials, divided differences and Hermite interpolation, splines, peak functions
  and approximate identities, and the trapezoidal rule.

That polynomials are dense in the space of the continuous functions on a compact interval is a
special case of the [Stone–Weierstrass theorem](#sec-stone-weierstrass) of general topology. On
the page on [Taylor's theorem](#sec-taylor-theorem) in the area [Real
functions](#sec-about-real-functions) a function is approximated near a point. Curves in space
that consist of polynomial pieces are in the area [Numerical analysis](#sec-about-numerical-analysis).

**Conventions.** Functions are real-valued, and the distance of two continuous functions on a
compact interval is the maximum of the absolute value of their difference.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

% history

Chebyshev studied the best approximation by polynomials in 1859, Weierstrass proved in 1885 that
the error tends to zero, and in 1911 Jackson estimated it for periodic functions (p. 71 of
{cite}`Kohlenbach1993`), (pp. 151–152 of {cite}`Deutsch2001`). The history of the page on
polynomials gives the details.

The page on polynomials follows the book of Powell {cite:p}`Powell1981`, and the page on the
trapezoidal rule follows the book of Atkinson {cite:p}`Atkinson1989`. The pages on divided differences and on splines use these two books and articles of de Boor
{cite:p}`deBoor2005`, {cite:p}`deBoor1993`.

% formalisation-note

% begin mathlib (msc/tools/mathlib.py)

**Mathlib in this area.** Mathlib, the community library of formalised mathematics for the Lean theorem prover, treats the subjects of this area in the folders and files below, at the commit to which the formal links of ModernMath are pinned ([`9a422c5`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52)). Each is listed under the most specific class of MSC2020 that it fits, and links to its source; each class links to its page in the tree of ModernMath. Folder links provide navigation to material whose contents may span several MSC classes; they do not assign every contained file to one class. More specific descendant links and links from different classes may also be listed.

* [**41Axx**](https://modernmath.com/msc/41Axx/) Approximations and expansions
  * [**41A05**](https://modernmath.com/msc/41A05/) Interpolation in approximation theory: [`Mathlib/LinearAlgebra/Lagrange.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Lagrange.lean)
  * [**41A10**](https://modernmath.com/msc/41A10/) Approximation by polynomials: [`Mathlib/Topology/ContinuousMap/Weierstrass.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Topology/ContinuousMap/Weierstrass.lean)
  * [**41A17**](https://modernmath.com/msc/41A17/) Inequalities in approximation (Bernstein, Jackson, Nikol'skiĭ-type inequalities): [`Mathlib/Analysis/SpecialFunctions/Trigonometric/Chebyshev/Extremal.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/SpecialFunctions/Trigonometric/Chebyshev/Extremal.lean)
  * [**41A35**](https://modernmath.com/msc/41A35/) Approximation by operators (in particular, by integral operators): [`Mathlib/MeasureTheory/Integral/PeakFunction.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/MeasureTheory/Integral/PeakFunction.lean)
  * [**41A36**](https://modernmath.com/msc/41A36/) Approximation by positive operators: [`Mathlib/Analysis/SpecialFunctions/Bernstein.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/SpecialFunctions/Bernstein.lean)
  * [**41A55**](https://modernmath.com/msc/41A55/) Approximate quadratures: [`Mathlib/MeasureTheory/Integral/IntervalIntegral/TrapezoidalRule.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/MeasureTheory/Integral/IntervalIntegral/TrapezoidalRule.lean), [`Mathlib/Analysis/SpecialFunctions/Trigonometric/Chebyshev/ChebyshevGauss.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/SpecialFunctions/Trigonometric/Chebyshev/ChebyshevGauss.lean)
  * [**41A58**](https://modernmath.com/msc/41A58/) Series expansions (e.g., Taylor, Lidstone series, but not Fourier series): [`Mathlib/Analysis/Calculus/Taylor.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Calculus/Taylor.lean), [`Mathlib/Analysis/Calculus/TaylorIntegral.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Calculus/TaylorIntegral.lean)
  * [**41A60**](https://modernmath.com/msc/41A60/) Asymptotic approximations, asymptotic expansions (steepest descent, etc.): [`Mathlib/Analysis/SpecialFunctions/Stirling.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/SpecialFunctions/Stirling.lean)
  * [**41A65**](https://modernmath.com/msc/41A65/) Abstract approximation theory (approximation in normed linear spaces and other abstract spaces): [`Mathlib/Topology/ContinuousMap/StoneWeierstrass.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Topology/ContinuousMap/StoneWeierstrass.lean)
% end mathlib
