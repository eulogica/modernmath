---
description: "Numerical analysis, the area 65-XX of MSC2020 in ModernMath: Bézier and B-spline curves, quadrature, condition numbers, the QR algorithm, and methods for differential equations."
---

(sec-about-numerical-analysis)=
# Numerical analysis

This area of [ModernMath](#sec-modernmath) is the area 65-XX of MSC2020, the Mathematics
Subject Classification. Its pages are grouped by the sub-areas of MSC2020 that hold
their primary codes. Each sub-area below links to its page in the
[tree of ModernMath](https://modernmath.com/msc/65-XX/), with its subjects and the pages
in it. Permanent tags assigned in this area begin with ZE.

* [65Axx Tables in numerical analysis](https://modernmath.com/msc/65Axx/).
* [65Bxx Acceleration of convergence in numerical analysis](https://modernmath.com/msc/65Bxx/):
  extrapolation, the numerical summation of series, and the Euler–Maclaurin formula.
* [65Cxx Probabilistic methods, stochastic differential equations](https://modernmath.com/msc/65Cxx/):
  Monte Carlo methods, random numbers, stochastic differential equations, particle
  methods, and Markov chains.
* [65Dxx Numerical approximation and computational geometry (primarily algorithms)](https://modernmath.com/msc/65Dxx/):
  interpolation, splines, smoothing, Bézier curves and B-spline curves in computer-aided
  design, special functions, numerical differentiation, and quadrature formulas.
* [65Exx Numerical methods in complex analysis (potential theory, etc.)](https://modernmath.com/msc/65Exx/):
  numerical methods in complex analysis, potential theory, and conformal mapping.
* [65Fxx Numerical linear algebra](https://modernmath.com/msc/65Fxx/): condition
  numbers and rounding errors, the power method and the QR algorithm for eigenvalues,
  direct and iterative methods for linear systems, orthogonalization, sparse and low-rank
  matrices, and matrix functions.
* [65Gxx Error analysis and interval analysis](https://modernmath.com/msc/65Gxx/):
  roundoff errors, interval arithmetic, and algorithms that verify their results.
* [65Hxx Nonlinear algebraic or transcendental equations](https://modernmath.com/msc/65Hxx/):
  roots of polynomials, systems of equations, nonlinear eigenvalue problems, and
  homotopy methods.
* [65Jxx Numerical analysis in abstract spaces](https://modernmath.com/msc/65Jxx/):
  evolution equations, linear and nonlinear operator equations, and ill-posed and
  inverse problems.
* [65Kxx Numerical methods for mathematical programming, optimization and variational techniques](https://modernmath.com/msc/65Kxx/):
  numerical methods for mathematical programming, optimization, and variational
  inequalities.
* [65Lxx Numerical methods for ordinary differential equations](https://modernmath.com/msc/65Lxx/):
  one-step methods, Runge–Kutta methods, multistep methods, stability, stiff equations,
  boundary value problems, finite elements, and error bounds.
* [65Mxx Numerical methods for partial differential equations, initial value and time-dependent initial-boundary value problems](https://modernmath.com/msc/65Mxx/):
  finite differences, volumes, and elements, spectral methods, stability, error bounds,
  and adaptive and multigrid methods.
* [65Nxx Numerical methods for partial differential equations, boundary value problems](https://modernmath.com/msc/65Nxx/):
  finite differences, volumes, and elements, spectral and boundary element methods,
  error bounds, and multigrid methods.
* [65Pxx Numerical problems in dynamical systems](https://modernmath.com/msc/65Pxx/):
  symplectic integrators, chaos, bifurcation, and nonlinear stability.
* [65Qxx Numerical methods for difference and functional equations, recurrence relations](https://modernmath.com/msc/65Qxx/).
* [65Rxx Numerical methods for integral equations, integral transforms](https://modernmath.com/msc/65Rxx/).
* [65Sxx Graphical methods in numerical analysis](https://modernmath.com/msc/65Sxx/).
* [65Txx Numerical methods in Fourier analysis](https://modernmath.com/msc/65Txx/):
  trigonometric approximation, the fast Fourier transform, and wavelets.
* [65Yxx Computer aspects of numerical algorithms](https://modernmath.com/msc/65Yxx/):
  computer arithmetic, parallel computation, architectures, software packages, and
  complexity.
* [65Zxx Applications to the sciences](https://modernmath.com/msc/65Zxx/): applications
  of numerical analysis to the sciences.

The theory of splines as functions of one variable, with interpolation and estimates of the error,
is in the area [Approximations and expansions](#sec-about-approximations-and-expansions).
The trapezoidal rule is there too ([](#sec-trapezoidal-rule)). The theorems on the existence and uniqueness of the
solutions of differential equations are in the area
[Ordinary differential equations](#sec-about-ordinary-differential-equations).

**Conventions.** Curves are maps from an interval of the real line to $\mathbb{R}^d$, and
the numbers are exact: rounding errors are considered only where a page says so.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

% history

According to Buss, automobile designers were the first to develop Bézier curves. De Casteljau worked on
them at Citroën, and Bézier at Renault in the 1960s (p. 155 of {cite}`Buss2003`). The pages on Bézier curves and
on B-spline curves follow the books of Buss and Agoston on computer graphics {cite:p}`Buss2003`,
{cite:p}`Agoston2005`. Their histories give the details.

The pages on quadrature and on differential equations follow in part the textbooks of Atkinson and of Quarteroni, Sacco,
and Saleri {cite:p}`Atkinson1989`, {cite:p}`QuarteroniSaccoSaleri2000`.

% formalisation-note

% begin mathlib (msc/tools/mathlib.py)

**Mathlib in this area.** Mathlib, the community library of formalised mathematics for the Lean theorem prover, treats the subjects of this area in the folders and files below, at the commit to which the formal links of ModernMath are pinned ([`9a422c5`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52)). Each is listed under the most specific class of MSC2020 that it fits, and links to its source; each class links to its page in the tree of ModernMath. Folder links provide navigation to material whose contents may span several MSC classes; they do not assign every contained file to one class. More specific descendant links and links from different classes may also be listed.

* [**65Dxx**](https://modernmath.com/msc/65Dxx/) Numerical approximation and computational geometry (primarily algorithms)
  * [**65D05**](https://modernmath.com/msc/65D05/) Numerical interpolation: [`Mathlib/LinearAlgebra/Lagrange.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Lagrange.lean)
  * [**65D32**](https://modernmath.com/msc/65D32/) Numerical quadrature and cubature formulas: [`Mathlib/MeasureTheory/Integral/IntervalIntegral/TrapezoidalRule.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/MeasureTheory/Integral/IntervalIntegral/TrapezoidalRule.lean)
% end mathlib
