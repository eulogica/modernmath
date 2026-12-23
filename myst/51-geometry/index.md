---
description: "Geometry, the area 51-XX of MSC2020 in ModernMath: its sub-areas and subjects, and the folders and files of Mathlib on them."
---

(sec-about-geometry)=
# Geometry

This area of [ModernMath](#sec-modernmath) is the area 51-XX of MSC2020, the
Mathematics Subject Classification. Permanent tags assigned in this area begin
with V.

Its entries are grouped by the sub-areas of MSC2020 that hold their primary
codes; the map on the [front page](#sec-modernmath) shows these groups, and
the [tree of ModernMath](https://modernmath.com/msc/51-XX/) shows the area
with its sub-areas and subjects. The folders and files of Mathlib on these
subjects are listed at the foot of the page.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

% formalisation-note

% begin mathlib (msc/tools/mathlib.py)

**Mathlib in this area.** Mathlib, the community library of formalised mathematics for the Lean theorem prover, treats the subjects of this area in the folders and files below, at the commit to which the formal links of ModernMath are pinned ([`9a422c5`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52)). Each is listed under the most specific class of MSC2020 that it fits, and links to its source; each class links to its page in the tree of ModernMath. Folder links provide navigation to material whose contents may span several MSC classes; they do not assign every contained file to one class. More specific descendant links and links from different classes may also be listed.

* [**51Exx**](https://modernmath.com/msc/51Exx/) Finite geometry and special incidence structures
  * [**51E15**](https://modernmath.com/msc/51E15/) Finite affine and projective planes (geometric aspects): [`Mathlib/Combinatorics/Configuration.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Combinatorics/Configuration.lean)
* [**51Fxx**](https://modernmath.com/msc/51Fxx/) Metric geometry: [`Mathlib/Analysis/Normed/Affine/MazurUlam.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Normed/Affine/MazurUlam.lean), [`Mathlib/Topology/MetricSpace/GromovProduct.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Topology/MetricSpace/GromovProduct.lean)
* [**51Gxx**](https://modernmath.com/msc/51Gxx/) Ordered geometries (ordered incidence structures, etc.)
  * [**51G05**](https://modernmath.com/msc/51G05/) Ordered geometries (ordered incidence structures, etc.): [`Mathlib/Analysis/Convex/Between.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Convex/Between.lean), [`Mathlib/Analysis/Convex/BetweenList.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Convex/BetweenList.lean), [`Mathlib/Analysis/Convex/Side.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Convex/Side.lean)
* [**51Mxx**](https://modernmath.com/msc/51Mxx/) Real and complex geometry
  * [**51M04**](https://modernmath.com/msc/51M04/) Elementary problems in Euclidean geometries: [`Mathlib/Geometry/Euclidean/Triangle.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Euclidean/Triangle.lean), [`Mathlib/Geometry/Euclidean/Congruence.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Euclidean/Congruence.lean), [`Mathlib/Geometry/Euclidean/Similarity.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Euclidean/Similarity.lean), [`Mathlib/Geometry/Euclidean/BritishFlag.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Euclidean/BritishFlag.lean), [`Mathlib/Geometry/Euclidean/EulerQuadrilateral.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Euclidean/EulerQuadrilateral.lean), [`Mathlib/Geometry/Euclidean/NinePointCircle.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Euclidean/NinePointCircle.lean), [`Mathlib/Geometry/Euclidean/MongePoint.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Euclidean/MongePoint.lean), [`Mathlib/Geometry/Euclidean/Sphere/Ptolemy.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Euclidean/Sphere/Ptolemy.lean), [`Mathlib/Geometry/Euclidean/Sphere/Power.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Euclidean/Sphere/Power.lean), [`Mathlib/LinearAlgebra/AffineSpace/Ceva.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/AffineSpace/Ceva.lean), [`Mathlib/Analysis/Normed/Affine/Ceva.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Normed/Affine/Ceva.lean)
  * [**51M05**](https://modernmath.com/msc/51M05/) Euclidean geometries (general) and generalizations: [`Mathlib/Geometry/Euclidean`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Euclidean)
  * [**51M20**](https://modernmath.com/msc/51M20/) Polyhedra and polytopes; regular figures, division of spaces: [`Mathlib/Geometry/Polygon`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Polygon)
  * [**51M25**](https://modernmath.com/msc/51M25/) Length, area and volume in real or complex geometry: [`Mathlib/Geometry/Euclidean/Volume`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Euclidean/Volume)
* [**51Nxx**](https://modernmath.com/msc/51Nxx/) Analytic and descriptive geometry
  * [**51N10**](https://modernmath.com/msc/51N10/) Affine analytic geometry: [`Mathlib/LinearAlgebra/AffineSpace`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/AffineSpace)
  * [**51N15**](https://modernmath.com/msc/51N15/) Projective analytic geometry: [`Mathlib/LinearAlgebra/Projectivization`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Projectivization)
% end mathlib
