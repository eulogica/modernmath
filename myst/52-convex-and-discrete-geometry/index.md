---
description: "Convex and discrete geometry, the area 52-XX of MSC2020: convex sets and convex hulls, Carathéodory's theorem, Radon's theorem, and Helly's theorem, convex functions, Jensen's inequality, convex spaces, linear inequalities, polyhedra, the Brunn–Minkowski inequality, convex cones, strictly convex norms, convex bodies, convex conjugates, convexly independent points, and characters of lattices."
---

(sec-about-convex-and-discrete-geometry)=
# Convex and discrete geometry

This area of [ModernMath](#sec-modernmath) is the area 52-XX of MSC2020, the Mathematics
Subject Classification. Its pages are grouped by the sub-areas of MSC2020 that hold
their primary codes. Each sub-area below links to its page in the
[tree of ModernMath](https://modernmath.com/msc/52-XX/), with its subjects and the pages
in it. Permanent tags assigned in this area begin with W.

* [52Axx General convexity](https://modernmath.com/msc/52Axx/): convex sets and convex
  hulls, Carathéodory's theorem, Radon's theorem, Helly's theorem, convex functions with
  Jensen's inequality, convex spaces, in which convex combinations are given without an
  ambient vector space, systems of linear inequalities with Farkas's lemma, convex
  functions of several variables with their gradients, the Brunn–Minkowski inequality,
  convex cones with their dual cones, faces, and tensor products, strictly convex sets and
  norms, convex bodies with the Hausdorff distance, ample sets, the affine minorants
  and conjugates of convex functions, quasiconvex functions with Sion's minimax theorem,
  and convex spaces with a metric.
* [52Bxx Polytopes and polyhedra](https://modernmath.com/msc/52Bxx/): polyhedra and
  polytopes with their faces, vertices, and facets. The sub-area is also for symmetries and
  diagrams, lattice polytopes, shellability, dissections and valuations, and isoperimetric
  problems.
* [52Cxx Discrete geometry](https://modernmath.com/msc/52Cxx/): characters of lattices and
  the small vectors that represent them, and metrics that are adapted to an integral
  lattice; convexly independent points, with the Erdős–Szekeres theorem on convex
  polygons; and unit-distance embeddings of graphs.

The extreme points of compact convex sets in topological
vector spaces are on [](#sec-extreme-points). The minimisation of functions on convex sets
is continued in the area of operations research ([](#sec-about-operations-research)).

**Conventions.** Semirings and semimodules are those of {prf:ref}`def-semiring`
and {prf:ref}`def-semimodule`, and a semimodule is a left semimodule. The product of a scalar $a$ and
an element $x$ of a semimodule is written $a\cdot x$. The semimodules over a field are its vector
spaces, because $(-1)\cdot x$ is an additive inverse of $x$. A semiring with a partial order is a
semiring together with any partial order on it, which need not be compatible with the operations.
An ordered field is that of {prf:ref}`def-ordered-field`, and its order is total.
Ordered vector spaces over an ordered field are those of {prf:ref}`def-ordered-vector-space`,
and their order need not be total. The dimension of a vector
space is that of {prf:ref}`def-dimension`. The convex hull of a set $s$ is written
$\operatorname{conv}_K(s)$.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

% history

Minkowski studied convex bodies in his book on the geometry of numbers of 1896
(Section 52, pp. 200–201 of {cite}`Minkowski1896`), and Jensen introduced convex functions in 1905
(Preface of {cite}`Krantz2015`). In 1907 Carathéodory determined the smallest convex body that contains a certain
curve, with a bound for the number of points in the convex combinations (pp. 109–110 of {cite}`Caratheodory1907b`).
In 1921 Radon published the first proof of a theorem on common points of convex sets that Helly had found
before the First World War {cite:p}`Radon1921`, and Helly published his own proof in 1923 {cite:p}`Helly1923`.
Minkowski's book also contains his theorem on the solutions of systems of linear inequalities
(§19, pp. 39–45 of {cite}`Minkowski1896`).

% formalisation-note

% begin mathlib (msc/tools/mathlib.py)

**Mathlib in this area.** Mathlib, the community library of formalised mathematics for the Lean theorem prover, treats the subjects of this area in the folders and files below, at the commit to which the formal links of ModernMath are pinned ([`9a422c5`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52)). Each is listed under the most specific class of MSC2020 that it fits, and links to its source; each class links to its page in the tree of ModernMath. Folder links provide navigation to material whose contents may span several MSC classes; they do not assign every contained file to one class. More specific descendant links and links from different classes may also be listed.

* [**52Axx**](https://modernmath.com/msc/52Axx/) General convexity: [`Mathlib/Analysis/Convex`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Convex)
  * [**52A01**](https://modernmath.com/msc/52A01/) Axiomatic and generalized convexity: [`Mathlib/Geometry/Convex`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Convex)
  * [**52A05**](https://modernmath.com/msc/52A05/) Convex sets without dimension restrictions (aspects of convex geometry): [`Mathlib/Analysis/Convex/Basic.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Convex/Basic.lean), [`Mathlib/Analysis/Convex/Combination.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Convex/Combination.lean), [`Mathlib/Analysis/Convex/Hull.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Convex/Hull.lean), [`Mathlib/Analysis/Convex/Segment.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Convex/Segment.lean), [`Mathlib/Analysis/Convex/Join.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Convex/Join.lean), [`Mathlib/Analysis/Convex/Independent.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Convex/Independent.lean), [`Mathlib/Analysis/Convex/Extreme.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Convex/Extreme.lean), [`Mathlib/Analysis/Convex/StoneSeparation.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Convex/StoneSeparation.lean), [`Mathlib/Geometry/Convex/Cone`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Convex/Cone)
  * [**52A07**](https://modernmath.com/msc/52A07/) Convex sets in topological vector spaces (aspects of convex geometry): [`Mathlib/Analysis/Convex/Topology.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Convex/Topology.lean), [`Mathlib/Analysis/Convex/Gauge.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Convex/Gauge.lean), [`Mathlib/Analysis/Convex/Exposed.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Convex/Exposed.lean), [`Mathlib/Analysis/Convex/KreinMilman.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Convex/KreinMilman.lean), [`Mathlib/Analysis/Convex/Cone`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Convex/Cone)
  * [**52A30**](https://modernmath.com/msc/52A30/) Variants of convex sets (star-shaped, ($m, n$)-convex, etc.): [`Mathlib/Analysis/Convex/Star.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Convex/Star.lean), [`Mathlib/Geometry/Convex/Star.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Convex/Star.lean)
  * [**52A35**](https://modernmath.com/msc/52A35/) Helly-type theorems and geometric transversal theory: [`Mathlib/Analysis/Convex/Radon.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Convex/Radon.lean), [`Mathlib/Analysis/Convex/Caratheodory.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Convex/Caratheodory.lean)
  * [**52A37**](https://modernmath.com/msc/52A37/) Other problems of combinatorial convexity: [`Mathlib/Analysis/Convex/Visible.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Convex/Visible.lean)
  * [**52A41**](https://modernmath.com/msc/52A41/) Convex functions and convex programs in convex geometry: [`Mathlib/Analysis/Convex/Function.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Convex/Function.lean), [`Mathlib/Analysis/Convex/Jensen.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Convex/Jensen.lean), [`Mathlib/Analysis/Convex/Extrema.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Convex/Extrema.lean), [`Mathlib/Analysis/Convex/Continuous.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Convex/Continuous.lean)
* [**52Bxx**](https://modernmath.com/msc/52Bxx/) Polytopes and polyhedra
  * [**52B12**](https://modernmath.com/msc/52B12/) Special polytopes (linear programming, centrally symmetric, etc.): [`Mathlib/Analysis/Convex/Birkhoff.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Convex/Birkhoff.lean)
* [**52Cxx**](https://modernmath.com/msc/52Cxx/) Discrete geometry
  * [**52C07**](https://modernmath.com/msc/52C07/) Lattices and convex bodies in $n$ dimensions (aspects of discrete geometry): [`Mathlib/MeasureTheory/Group/GeometryOfNumbers.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/MeasureTheory/Group/GeometryOfNumbers.lean)
  * [**52C22**](https://modernmath.com/msc/52C22/) Tilings in $n$ dimensions (aspects of discrete geometry): [`Mathlib/Combinatorics/Tiling`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/Tiling)
% end mathlib
