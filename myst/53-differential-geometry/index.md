---
description: "Differential geometry, the area 53-XX of MSC2020 in ModernMath: Riemannian metrics and Riemannian manifolds, their distances, connections, curvature, and volumes, and hyperbolic metrics on closed surfaces."
---

(sec-about-differential-geometry)=
# Differential geometry

This area of [ModernMath](#sec-modernmath) is the area 53-XX of MSC2020, the
Mathematics Subject Classification. Its pages treat Riemannian metrics on open subsets of Euclidean space and on manifolds, with their distances, their
Levi-Civita connections, their curvature, and their volumes. Permanent tags assigned in this area begin
with ZA.

Its pages are grouped by the sub-areas of MSC2020 that hold their primary
codes; the map on the [front page](#sec-modernmath) shows these groups, and
the [tree of ModernMath](https://modernmath.com/msc/53-XX/) shows the area
with its sub-areas and subjects.

*53Bxx Local differential geometry* begins with [Riemannian metrics](#sec-riemannian-metrics-open-sets). A metric gives the lengths of curves
and a distance, it has exactly one Levi-Civita connection, and this connection gives the curvature tensor and the sectional, Ricci, and scalar
curvatures. All of these are preserved by Riemannian isometries.

*53Cxx Global differential geometry* begins with [Riemannian manifolds](#sec-riemannian-manifolds), their local isometries, and their coverings.
A local isometry from a complete manifold is a covering map. The next page treats [conformal metrics on closed
surfaces](#sec-conformal-hyperbolic-metrics): a conformal class with negative total curvature contains exactly one metric of curvature $-1$.

The first application is in the area Geometry: hyperbolic space is the upper half-space with a
[conformal metric of constant sectional curvature $-1$](#sec-hyperbolic-space-riemannian). [Hyperbolic manifolds](#sec-hyperbolic-manifolds) are in the
area Manifolds and cell complexes. Riemannian metrics on
[vector bundles](#sec-vector-bundle-constructions) are in the area Algebraic topology.

**Conventions.** Smooth means infinitely differentiable, and Riemannian metrics are smooth. The curvature tensor is
$R(X,Y)Z=\nabla_X\nabla_YZ-\nabla_Y\nabla_XZ-\nabla_{[X,Y]}Z$, and the signs are such that spheres have positive sectional curvature.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

% history

Riemann introduced the metrics that carry his name, and their curvature, in a lecture of 1854, which appeared in 1868
(Part II of {cite}`Riemann1868`). According to Petersen, Lipschitz, Killing, and Christoffel then introduced the connection in various ways as a step in the
computation of the curvature, and Levi-Civita, Ricci, Bianchi, and others studied Riemannian metrics systematically by means of tensor analysis
(Chapter 2, p. 41 of {cite}`Petersen2016`). Each page gives its own history.

% formalisation-note

% begin mathlib (msc/tools/mathlib.py)

**Mathlib in this area.** Mathlib, the community library of formalised mathematics for the Lean theorem prover, treats the subjects of this area in the folders and files below, at the commit to which the formal links of ModernMath are pinned ([`9a422c5`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52)). Each is listed under the most specific class of MSC2020 that it fits, and links to its source; each class links to its page in the tree of ModernMath. Folder links provide navigation to material whose contents may span several MSC classes; they do not assign every contained file to one class. More specific descendant links and links from different classes may also be listed.

* [**53Bxx**](https://modernmath.com/msc/53Bxx/) Local differential geometry
  * [**53B05**](https://modernmath.com/msc/53B05/) Linear and affine connections: [`Mathlib/Geometry/Manifold/VectorBundle/CovariantDerivative/Torsion.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Manifold/VectorBundle/CovariantDerivative/Torsion.lean), [`Mathlib/Geometry/Manifold/VectorBundle/CovariantDerivative/LeviCivita.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Manifold/VectorBundle/CovariantDerivative/LeviCivita.lean)
* [**53Cxx**](https://modernmath.com/msc/53Cxx/) Global differential geometry
  * [**53C05**](https://modernmath.com/msc/53C05/) Connections (general theory): [`Mathlib/Geometry/Manifold/VectorBundle/CovariantDerivative`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Manifold/VectorBundle/CovariantDerivative)
  * [**53C20**](https://modernmath.com/msc/53C20/) Global Riemannian geometry, including pinching: [`Mathlib/Geometry/Manifold/Riemannian`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Manifold/Riemannian)
  * [**53C23**](https://modernmath.com/msc/53C23/) Global geometric and topological methods (à la Gromov); differential geometric analysis on metric spaces: [`Mathlib/Topology/MetricSpace/GromovHausdorff.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Topology/MetricSpace/GromovHausdorff.lean), [`Mathlib/Topology/MetricSpace/GromovHausdorffRealized.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Topology/MetricSpace/GromovHausdorffRealized.lean)
% end mathlib
