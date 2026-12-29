---
description: "Partial differential equations, the area 35-XX of MSC2020 in ModernMath: weak solutions of the Dirichlet problem for elliptic equations of second order, Dirichlet’s principle, the regularity of weak solutions, the Neumann problem, the Fredholm alternative, maximum principles, Hölder continuity, Harnack’s inequality, Schauder estimates, the eigenvalues of the Laplacian, and the heat equation."
---

(sec-about-partial-differential-equations)=
# Partial differential equations

This area of [ModernMath](#sec-modernmath) is the area 35-XX of MSC2020, the Mathematics
Subject Classification. Its pages are grouped by the sub-areas of MSC2020 that hold
their primary codes. Each sub-area below links to its page in the
[tree of ModernMath](https://modernmath.com/msc/35-XX/), with its subjects and the pages
in it. Permanent tags assigned in this area begin with Z3.

* [35Axx General topics in partial differential equations](https://modernmath.com/msc/35Axx/):
  existence and uniqueness, fundamental solutions, variational and topological methods,
  characteristics, transforms, inequalities, and microlocal analysis.
* [35Bxx Qualitative properties of solutions to partial differential equations](https://modernmath.com/msc/35Bxx/):
  maximum principles for classical and weak solutions, the Aleksandrov–Bakelman–Pucci
  estimate, Harnack's inequality, the Hölder continuity of weak solutions and of their
  gradients, Schauder estimates, and maximum principles for parabolic equations.
* [35Cxx Representations of solutions to partial differential equations](https://modernmath.com/msc/35Cxx/):
  solutions in closed form, self-similar solutions, travelling waves and solitons,
  series, integral representations, and asymptotic expansions.
* [35Dxx Generalized solutions to partial differential equations](https://modernmath.com/msc/35Dxx/):
  weak, strong, and viscosity solutions.
* [35Exx Partial differential equations and systems of partial differential equations with constant coefficients](https://modernmath.com/msc/35Exx/):
  fundamental solutions, convexity, and initial value problems.
* [35Fxx General first-order partial differential equations and systems of first-order partial differential equations](https://modernmath.com/msc/35Fxx/):
  first-order partial differential equations and systems, linear and nonlinear, with
  their initial and boundary value problems, and Hamilton–Jacobi equations.
* [35Gxx General higher-order partial differential equations and systems of higher-order partial differential equations](https://modernmath.com/msc/35Gxx/):
  partial differential equations and systems of higher order, linear and nonlinear, with
  their initial and boundary value problems.
* [35Hxx Close-to-elliptic equations](https://modernmath.com/msc/35Hxx/): hypoelliptic,
  subelliptic, and quasielliptic equations.
* [35Jxx Elliptic equations and elliptic systems](https://modernmath.com/msc/35Jxx/):
  the Dirichlet problem and the Neumann problem for elliptic equations, the interior and
  boundary regularity of weak solutions, the Fredholm alternative, and the Dirichlet
  problem in Hölder spaces.
* [35Kxx Parabolic equations and parabolic systems](https://modernmath.com/msc/35Kxx/):
  the heat equation on the whole space, on bounded sets, on the circle, and on an interval,
  with the heat kernel, smoothing, and the behaviour for large times.
* [35Lxx Hyperbolic equations and hyperbolic systems](https://modernmath.com/msc/35Lxx/):
  the wave equation, initial and boundary value problems, conservation laws, shocks, and
  nonlinear hyperbolic equations.
* [35Mxx Partial differential equations of mixed type and mixed-type systems of partial differential equations](https://modernmath.com/msc/35Mxx/):
  partial differential equations of mixed type, with their initial and boundary value
  problems.
* [35Nxx Overdetermined problems for partial differential equations and systems of partial differential equations](https://modernmath.com/msc/35Nxx/):
  overdetermined systems of partial differential equations, and
  $\overline\partial$-Neumann problems.
* [35Pxx Spectral theory and eigenvalue problems for partial differential equations](https://modernmath.com/msc/35Pxx/):
  the eigenvalues and eigenfunctions of the Laplacian on bounded sets, the minimum-maximum
  principle, the first eigenvalue, and nodal domains.
* [35Qxx Partial differential equations of mathematical physics and other areas of application](https://modernmath.com/msc/35Qxx/):
  the partial differential equations of mathematical physics and of other sciences,
  among them the Navier–Stokes equations, the Boltzmann equation, the Schrödinger
  equation, the Korteweg–de Vries equation, the Maxwell equations, and the Einstein
  equations.
* [35Rxx Miscellaneous topics in partial differential equations](https://modernmath.com/msc/35Rxx/):
  equations on manifolds, graphs, and groups, with measures, with delay, or of
  fractional order, inverse and ill-posed problems, free boundary problems, and
  stochastic equations.
* [35Sxx Pseudodifferential operators and other generalizations of partial differential operators](https://modernmath.com/msc/35Sxx/):
  pseudodifferential, Fourier integral, and paradifferential operators applied to
  partial differential equations.

Solutions are sought in [Sobolev
spaces](#sec-sobolev-spaces),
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
