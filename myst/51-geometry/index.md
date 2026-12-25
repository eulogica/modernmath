---
description: "Geometry, the area 51-XX of MSC2020 in ModernMath: the hyperbolic plane in the half-plane and disc models, its distance, isometries, lines, and triangles, and the area of a triangle."
---

(sec-about-geometry)=
# Geometry

This area of [ModernMath](#sec-modernmath) is the area 51-XX of MSC2020, the
Mathematics Subject Classification. Its pages treat the hyperbolic plane: its distance,
its isometries, its lines, and its triangles, in the models of the upper half-plane and of the disc. Permanent tags assigned in this area begin
with V.

Its pages are grouped by the sub-areas of MSC2020 that hold their primary
codes; the map on the [front page](#sec-modernmath) shows these groups, and
the [tree of ModernMath](https://modernmath.com/msc/51-XX/) shows the area
with its sub-areas and subjects.

*51Mxx Real and complex geometry* begins with the [upper half-plane and the formula for
the hyperbolic distance](#sec-hyperbolic-plane). The [isometries of the hyperbolic
plane](#sec-isometries-hyperbolic-plane) are the transformations given by the group
$\operatorname{PGL}_2(\mathbb{R})$. Its [lines](#sec-geodesics-hyperbolic-plane) are vertical half-lines and
semicircles, and through a point outside a line there are infinitely many lines that do
not meet it. The area of a [triangle](#sec-hyperbolic-triangles) is the difference
between two right angles and the sum of its angles, and the angles determine the triangle
up to an isometry.
The [Poincaré disc](#sec-poincare-disc) is a second model, in which one point is the centre.
Holomorphic maps between the disc and the half-plane do not increase
the hyperbolic distance, by the [Schwarz–Pick lemma](#sec-schwarz-lemma) in the area
Functions of a complex variable. The [lines of the disc](#sec-lines-poincare-disc) are its diameters and arcs of circles orthogonal
to its boundary.

These pages rest on the theory of [metric spaces](#sec-metric-spaces) and their
[isometries](#sec-isometries) in the area General topology. Discrete groups of isometries of
the hyperbolic plane are examples of the
[properly discontinuous actions](#sec-properly-discontinuous-actions) in the area Topological groups, Lie groups. In
the area Group theory and generalizations, the [hyperbolic groups](#sec-hyperbolic-groups) are the groups
whose large-scale geometry resembles that of the hyperbolic plane.

**Conventions.** The hyperbolic plane is the upper half-plane
$\mathbb{H}=\{z\in\mathbb{C}:\operatorname{Im}z>0\}$ with the hyperbolic distance, for which the
curvature is $-1$. The Poincaré disc $\mathbb{D}=\{z\in\mathbb{C}:|z|<1\}$ has the distance for which it is isometric
to the half-plane. A map between metric spaces is isometric if it preserves the distances, and an isometry
if it is also bijective. A line is the image of an isometric map $\mathbb{R}\to\mathbb{H}$.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

% history

Hyperbolic geometry arose from the question whether the parallel postulate follows from the other axioms of Euclid. After
attempts by Wallis, Saccheri, and Lambert, among others, to prove it, Gauss, János Bolyai, and Lobachevsky developed a geometry in
which it fails. Bolyai had the foundations by 1823, and Lobachevsky was the first to publish, in 1829
(Section 2 of {cite}`CannonFloydKenyonParry1997`).

In 1868 Beltrami showed that this geometry is the one of the surfaces and spaces of constant negative curvature, and gave
analytic models of it {cite:p}`Beltrami1869`. The line element of the disc is a special case of a formula in Riemann's
lecture of 1854 {cite:p}`Riemann1868`. Poincaré used the upper half-plane in his theory of Fuchsian groups, and noted
that Lobachevsky's theorems hold in it (Section II of {cite}`Poincare1882`). The pages of this area follow the lecture notes of Katok
{cite:p}`Katok2010` and the survey of Cannon, Floyd, Kenyon, and Parry {cite:p}`CannonFloydKenyonParry1997`. The History of each page gives the
details.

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
  * [**51M10**](https://modernmath.com/msc/51M10/) Hyperbolic and elliptic geometries (general) and generalizations: [`Mathlib/Analysis/Complex/UpperHalfPlane`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Complex/UpperHalfPlane)
  * [**51M20**](https://modernmath.com/msc/51M20/) Polyhedra and polytopes; regular figures, division of spaces: [`Mathlib/Geometry/Polygon`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Polygon)
  * [**51M25**](https://modernmath.com/msc/51M25/) Length, area and volume in real or complex geometry: [`Mathlib/Geometry/Euclidean/Volume`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Euclidean/Volume)
* [**51Nxx**](https://modernmath.com/msc/51Nxx/) Analytic and descriptive geometry
  * [**51N10**](https://modernmath.com/msc/51N10/) Affine analytic geometry: [`Mathlib/LinearAlgebra/AffineSpace`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/AffineSpace)
  * [**51N15**](https://modernmath.com/msc/51N15/) Projective analytic geometry: [`Mathlib/LinearAlgebra/Projectivization`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/Projectivization)
% end mathlib
