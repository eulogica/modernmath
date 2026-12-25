---
description: "Convex and discrete geometry, the area 52-XX of MSC2020: convex sets, convex hulls, the Carathéodory theorem, the Radon theorem, the Helly theorem, and Jensen's inequality."
---

(sec-about-convex-and-discrete-geometry)=
# Convex and discrete geometry

This area of [ModernMath](#sec-modernmath) is the area 52-XX of MSC2020, the
Mathematics Subject Classification. Permanent tags assigned in this area begin
with W.

Its pages are grouped by the sub-areas of MSC2020 that hold their primary
codes; the map on the [front page](#sec-modernmath) shows these groups, and
the [tree of ModernMath](https://modernmath.com/msc/52-XX/) shows the area
with its sub-areas and subjects.

*52Axx General convexity* treats [convex sets and convex hulls](#sec-convex-sets), the [Carathéodory theorem, the Radon theorem, and the Helly theorem](#sec-caratheodory-radon-helly), and [convex functions, with Jensen's inequality](#sec-convex-functions). Extreme points of compact convex sets in topological vector spaces are on the page on [extreme points and dual spaces](#sec-extreme-points).

**Conventions.** A *module* over a semiring $K$ ({prf:ref}`def-semiring`) is a commutative monoid $E$, written additively, with a scalar multiplication $K\times E\to E$, written $(a,x)\mapsto a\cdot x$, such that $1\cdot x=x$, $(ab)\cdot x=a\cdot(b\cdot x)$, $(a+b)\cdot x=a\cdot x+b\cdot x$, and $a\cdot(x+y)=a\cdot x+a\cdot y$. A *vector space* is a module over a field whose additive monoid is a group. The dimension of a vector space is that of {prf:ref}`def-dimension`. An ordered field is that of {prf:ref}`def-ordered-field`; its order is a total order. On a page that names a partial order on a semiring, the order is not assumed to be compatible with the operations of the semiring unless the semiring is an ordered field or an ordered ring. A *partially ordered abelian group* is an abelian group whose order makes it a partially ordered group ({prf:ref}`def-po-group`); translation is then an isomorphism of the order, and $x\leq y$ if and only if $-y\leq -x$. The convex hull of a set $s$ is written $\operatorname{conv}_K(s)$.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

% history

The convex hull is stated for a semiring and, from the combinations onward, for an ordered field, and the convex combination is stated for an ordered field. The centre of mass is undefined when the weights sum to zero. No source for these statements was opened, so the pages do not attribute them. No source for Carathéodory's theorem, Radon's theorem, Helly's theorem, or Jensen's inequality was opened, so the pages do not attribute those statements. Extreme points are not restated here and are on the page on [extreme points and dual spaces](#sec-extreme-points).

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
