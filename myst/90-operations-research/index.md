---
description: "Operations research, mathematical programming, the area 90-XX of MSC2020 in ModernMath: minima under constraints, linear programs and their duality."
---

(sec-about-operations-research)=
# Operations research, mathematical programming

This area of [ModernMath](#sec-modernmath) is the area 90-XX of MSC2020, the Mathematics
Subject Classification. Its pages are grouped by the sub-areas of MSC2020 that hold
their primary codes. Each sub-area below links to its page in the
[tree of ModernMath](https://modernmath.com/msc/90-XX/), with its subjects and the pages
in it. Permanent tags assigned in this area begin with ZG.

* [90Bxx Operations research and management science](https://modernmath.com/msc/90Bxx/):
  inventories, transport and logistics, networks, traffic, queues, reliability,
  production, scheduling, decision making, marketing, and location problems.
* [90Cxx Mathematical programming](https://modernmath.com/msc/90Cxx/): the
  Karush–Kuhn–Tucker conditions for minima under constraints, and linear programs with
  their duality. The sub-area is also for integer, stochastic, quadratic, semidefinite, and
  convex programming, combinatorial optimization, and dynamic programming.

The pages rest on those on systems of linear inequalities
([](#sec-linear-inequalities-and-farkas-lemma)), on polyhedra
([](#sec-polyhedra-and-polytopes)), and on convex functions
([](#sec-convex-functions-of-several-variables)), in the area of convex geometry. The
existence of minima of functionals on spaces of infinite dimension is treated on
[](#sec-direct-method). The folders and files of Mathlib on the subjects of this area
are listed at the foot of the page.

**Conventions.** Vector spaces are real and of finite dimension, and
$x\cdot y=\sum_ix_iy_i$ for $x,y\in\mathbb{R}^n$. Inequalities between vectors are meant for each coordinate.
A nonlinear program is a minimum problem with constraints $g_i(x)\le0$ and $h_j(x)=0$. The
primal linear program is a maximum problem, and its dual is a minimum problem.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

% history

Kantorovich studied linear problems of the organisation of production in 1939, Hitchcock studied
the transport of goods at the least cost in 1941, and Dantzig found the simplex method for general
linear programs in 1947 (pp. 12–20 of {cite}`Schrijver2005`). Gale, Kuhn, and Tucker proved the duality theorem of linear
programming in a paper of 1951 (p. 344 of {cite}`Kjeldsen2000`). In the same year Kuhn and Tucker
published their conditions for nonlinear programs {cite:p}`KuhnTucker1951`, which Karush had
found in his master's thesis of 1939 {cite:p}`Cottle2012`. Each page gives its own history.

% formalisation-note

% begin mathlib (msc/tools/mathlib.py)

**Mathlib in this area.** Mathlib, the community library of formalised mathematics for the Lean theorem prover, treats the subjects of this area in the folders and files below, at the commit to which the formal links of ModernMath are pinned ([`9a422c5`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52)). Each is listed under the most specific class of MSC2020 that it fits, and links to its source; each class links to its page in the tree of ModernMath. Folder links provide navigation to material whose contents may span several MSC classes; they do not assign every contained file to one class. More specific descendant links and links from different classes may also be listed.

* [**90Cxx**](https://modernmath.com/msc/90Cxx/) Mathematical programming
  * [**90C27**](https://modernmath.com/msc/90C27/) Combinatorial optimization: [`Mathlib/Combinatorics/Optimization`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/Optimization)
% end mathlib
