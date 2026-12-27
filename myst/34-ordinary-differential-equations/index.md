---
description: "Ordinary differential equations, the area 34-XX of MSC2020 in ModernMath: local integral curves, the Picard–Lindelöf theorem, and Grönwall's inequality."
---

(sec-about-ordinary-differential-equations)=
# Ordinary differential equations

This area of [ModernMath](#sec-modernmath) is the area 34-XX of MSC2020, the Mathematics
Subject Classification. Its pages are grouped by the sub-areas of MSC2020 that hold
their primary codes. Each sub-area below links to its page in the
[tree of ModernMath](https://modernmath.com/msc/34-XX/), with its subjects and the pages
in it. Permanent tags assigned in this area begin with Z2.

* [34Axx General theory for ordinary differential equations](https://modernmath.com/msc/34Axx/):
  the Picard–Lindelöf theorem on integral curves of time-dependent vector fields, and
  Grönwall's inequality.
* [34Bxx Boundary value problems for ordinary differential equations](https://modernmath.com/msc/34Bxx/):
  linear and nonlinear problems, eigenvalue problems, Sturm–Liouville and Weyl theory,
  Green's functions, and problems on graphs.
* [34Cxx Qualitative theory for ordinary differential equations](https://modernmath.com/msc/34Cxx/):
  singular points and limit cycles, oscillation, periodic solutions, normal forms,
  bifurcation, chaotic systems, averaging, and invariant manifolds.
* [34Dxx Stability theory for ordinary differential equations](https://modernmath.com/msc/34Dxx/):
  asymptotic properties, Lyapunov exponents, dichotomies, perturbations, structural
  stability, and attractors.
* [34Exx Asymptotic theory for ordinary differential equations](https://modernmath.com/msc/34Exx/):
  asymptotic expansions, perturbations, multiple scales, canard solutions, and turning
  points.
* [34Fxx Ordinary differential equations and systems with randomness](https://modernmath.com/msc/34Fxx/):
  ordinary differential equations with randomness, their bifurcations, and resonance.
* [34Gxx Differential equations in abstract spaces](https://modernmath.com/msc/34Gxx/):
  linear and nonlinear equations, and evolution inclusions.
* [34Hxx Control problems involving ordinary differential equations](https://modernmath.com/msc/34Hxx/):
  control of chaos and of bifurcations, and stabilization.
* [34Kxx Functional-differential equations (including equations with delayed, advanced or state-dependent argument)](https://modernmath.com/msc/34Kxx/):
  general theory, stability, oscillation, periodic solutions, bifurcation, and control.
* [34Lxx Ordinary differential operators](https://modernmath.com/msc/34Lxx/): spectral
  theory, eigenvalues and eigenfunctions, scattering, and particular operators such as
  Schrödinger and Dirac operators.
* [34Mxx Ordinary differential equations in the complex domain](https://modernmath.com/msc/34Mxx/):
  meromorphic solutions, singularities and monodromy, Stokes phenomena, the
  Riemann–Hilbert problem, and Painlevé equations.
* [34Nxx Dynamic equations on time scales or measure chains](https://modernmath.com/msc/34Nxx/).

**Conventions.** On these pages a normed space is a normed space over $\mathbb{R}$, in the sense of {prf:ref}`def-normed-space`, and a Banach space is a complete one. The derivative of a curve is the limit of its difference quotients, as in {prf:ref}`def-integral-curve`. The closed ball of radius $a\ge0$ about a point $x$ is $\{y:\|y-x\|\le a\}$.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

% history

In 1868 Lipschitz proved the existence and the uniqueness of the solution of a system of ordinary differential equations with a given initial
value, under the condition that now bears his name ({cite}`Lipschitz1868`, Section 5 of {cite}`BufetovZavolokin2025`). Picard gave a proof by successive approximations in 1890
(Chapter V, pp. 197–200 of {cite}`Picard1890`), and Lindelöf enlarged in 1894 the interval on which they are known to converge
(pp. 121–123 of {cite}`Lindelof1894`). [The Picard–Lindelöf theorem](#sec-picard-lindelof) treats curves with values in a real Banach space, and
obtains the solution as a fixed point of a map on a space of curves.

Gronwall proved in 1919 a lemma on integral inequalities, in order to differentiate the solutions with respect to a
parameter (p. 293 of {cite}`Gronwall1919`). [Grönwall's inequality](#sec-gronwall) gives an inequality of this kind for a continuous curve $f$ in a
real normed space: if $f$ has at every time a right derivative of norm at most $K\|f(t)\|+\varepsilon$, then $\|f(t)\|$ is at most the
Grönwall bound of {prf:ref}`def-gronwall-bound`.

% formalisation-note

% begin mathlib (msc/tools/mathlib.py)

**Mathlib in this area.** Mathlib, the community library of formalised mathematics for the Lean theorem prover, treats the subjects of this area in the folders and files below, at the commit to which the formal links of ModernMath are pinned ([`9a422c5`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52)). Each is listed under the most specific class of MSC2020 that it fits, and links to its source; each class links to its page in the tree of ModernMath. Folder links provide navigation to material whose contents may span several MSC classes; they do not assign every contained file to one class. More specific descendant links and links from different classes may also be listed.

* [**34-XX**](https://modernmath.com/msc/34-XX/) Ordinary differential equations: [`Mathlib/Analysis/ODE`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/ODE)
* [**34Axx**](https://modernmath.com/msc/34Axx/) General theory for ordinary differential equations: [`Mathlib/Analysis/ODE/Basic.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/ODE/Basic.lean), [`Mathlib/Analysis/ODE/Transform.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/ODE/Transform.lean)
  * [**34A12**](https://modernmath.com/msc/34A12/) Initial value problems, existence, uniqueness, continuous dependence and continuation of solutions to ordinary differential equations: [`Mathlib/Analysis/ODE/ExistUnique.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/ODE/ExistUnique.lean), [`Mathlib/Analysis/ODE/PicardLindelof.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/ODE/PicardLindelof.lean)
  * [**34A40**](https://modernmath.com/msc/34A40/) Differential inequalities involving functions of a single real variable: [`Mathlib/Analysis/ODE/Gronwall.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/ODE/Gronwall.lean)
* [**34Cxx**](https://modernmath.com/msc/34Cxx/) Qualitative theory for ordinary differential equations
  * [**34C40**](https://modernmath.com/msc/34C40/) Ordinary differential equations and systems on manifolds: [`Mathlib/Geometry/Manifold/IntegralCurve`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Manifold/IntegralCurve)
% end mathlib
