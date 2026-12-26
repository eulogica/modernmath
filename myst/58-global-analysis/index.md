---
description: "Global analysis, analysis on manifolds, the area 58-XX of MSC2020 in ModernMath, with smooth manifolds, smooth maps, tangent bundles, partitions of unity, embeddings, vector fields, and integral curves."
---

(sec-about-global-analysis)=
# Global analysis, analysis on manifolds

This area of [ModernMath](#sec-modernmath) is the area 58-XX of MSC2020, the Mathematics Subject
Classification. Its pages extend the differential calculus of $\mathbb{R}^n$ to smooth manifolds:
they treat smooth maps, tangent bundles, partitions of unity, and vector fields with their
integral curves. Permanent tags assigned in this area begin with ZC.

Its pages are grouped by the sub-areas of MSC2020 that hold their primary codes; the map on the
[front page](#sec-modernmath) shows these groups, and the [tree of
ModernMath](https://modernmath.com/msc/58-XX/) shows the area with its sub-areas and subjects.
*58Axx General theory of differentiable manifolds* treats [smooth manifolds with their charts and
atlases, spheres, and projective spaces](#sec-smooth-manifolds), [smooth maps and
diffeomorphisms](#sec-smooth-maps-diffeomorphisms), [tangent vectors, derivatives of smooth maps,
and the tangent bundle](#sec-tangent-bundle-smooth-manifold), [smooth partitions of unity,
immersions, and embeddings](#sec-smooth-partitions-of-unity), and [vector fields with their Lie
brackets and integral curves](#sec-vector-fields-integral-curves).

**Conventions.** On these pages a smooth manifold has a finite dimension, which is the same at all
points, and no boundary, and it is a Hausdorff space with a countable base. *Smooth* means
infinitely differentiable. The Hausdorff property is used to extend functions by $0$ outside the
domain of a chart, and to show that integral curves are determined by one of their points. The
countable base is used for partitions of unity and for what follows from them. Neither is needed
for the tangent spaces and the derivatives of smooth maps. Each page says where it uses them.

The pages use [the derivative of maps between normed spaces](#sec-frechet-derivative) and [the
inverse function theorem](#sec-inverse-implicit-functions). [Vector bundles](#sec-vector-bundles)
are treated in the area of algebraic topology, [Riemannian metrics on open subsets of
$\mathbb{R}^n$](#sec-riemannian-metrics-open-sets) and [on smooth
manifolds](#sec-riemannian-manifolds) in the area of differential geometry, and [the
orientations of topological manifolds](#sec-orientations-and-fundamental-classes) in the area of
manifolds and cell complexes.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

% history

Riemann introduced the notion of an $n$-fold extended manifold in his lecture of 1854, which was published in 1868 {cite:p}`Riemann1868`. Weyl
defined two-dimensional manifolds by neighbourhoods and charts in his book of 1913 on Riemann surfaces {cite:p}`Weyl1913`. According to the textbook of Lee,
Whitney proved in 1936 that every smooth manifold can be embedded in a Euclidean space (p. 135 of {cite}`Lee2013`). Each page gives its own history.

% formalisation-note

% begin mathlib (msc/tools/mathlib.py)

**Mathlib in this area.** Mathlib, the community library of formalised mathematics for the Lean theorem prover, treats the subjects of this area in the folders and files below, at the commit to which the formal links of ModernMath are pinned ([`9a422c5`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52)). Each is listed under the most specific class of MSC2020 that it fits, and links to its source; each class links to its page in the tree of ModernMath. Folder links provide navigation to material whose contents may span several MSC classes; they do not assign every contained file to one class. More specific descendant links and links from different classes may also be listed.

* [**58Axx**](https://modernmath.com/msc/58Axx/) General theory of differentiable manifolds: [`Mathlib/Geometry/Manifold`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Manifold)
  * [**58A05**](https://modernmath.com/msc/58A05/) Differentiable manifolds, foundations: [`Mathlib/Geometry/Manifold/ChartedSpace.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Manifold/ChartedSpace.lean), [`Mathlib/Geometry/Manifold/IsManifold`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Manifold/IsManifold), [`Mathlib/Geometry/Manifold/LocalInvariantProperties.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Manifold/LocalInvariantProperties.lean), [`Mathlib/Geometry/Manifold/Instances/Real.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Manifold/Instances/Real.lean), [`Mathlib/Geometry/Manifold/Instances/Icc.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Manifold/Instances/Icc.lean), [`Mathlib/Geometry/Manifold/Instances/Sphere.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Manifold/Instances/Sphere.lean), [`Mathlib/Geometry/Manifold/BumpFunction.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Manifold/BumpFunction.lean), [`Mathlib/Geometry/Manifold/PartitionOfUnity.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Manifold/PartitionOfUnity.lean), [`Mathlib/Geometry/Manifold/Sheaf`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Manifold/Sheaf), [`Mathlib/Geometry/Manifold/Category`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Manifold/Category)
  * [**58A10**](https://modernmath.com/msc/58A10/) Differential forms in global analysis: [`Mathlib/Analysis/Calculus/DifferentialForm`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Calculus/DifferentialForm)
  * [**58A40**](https://modernmath.com/msc/58A40/) Differential spaces: [`Mathlib/Geometry/Diffeology`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Diffeology)
* [**58Bxx**](https://modernmath.com/msc/58Bxx/) Infinite-dimensional manifolds
  * [**58B25**](https://modernmath.com/msc/58B25/) Group structures and generalizations on infinite-dimensional manifolds: [`Mathlib/Geometry/Manifold/Instances/UnitsOfNormedAlgebra.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Manifold/Instances/UnitsOfNormedAlgebra.lean)
* [**58Cxx**](https://modernmath.com/msc/58Cxx/) Calculus on manifolds; nonlinear operators
  * [**58C10**](https://modernmath.com/msc/58C10/) Holomorphic maps on manifolds: [`Mathlib/Geometry/Manifold/Complex.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Manifold/Complex.lean)
  * [**58C20**](https://modernmath.com/msc/58C20/) Differentiation theory (Gateaux, Fréchet, etc.) on manifolds: [`Mathlib/Geometry/Manifold/MFDeriv`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Manifold/MFDeriv)
  * [**58C25**](https://modernmath.com/msc/58C25/) Differentiable maps on manifolds: [`Mathlib/Geometry/Manifold/ContMDiff`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Manifold/ContMDiff), [`Mathlib/Geometry/Manifold/ContMDiffMap.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Manifold/ContMDiffMap.lean), [`Mathlib/Geometry/Manifold/ContMDiffMFDeriv.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Manifold/ContMDiffMFDeriv.lean)
* [**58Hxx**](https://modernmath.com/msc/58Hxx/) Pseudogroups, differentiable groupoids and general structures on manifolds
  * [**58H05**](https://modernmath.com/msc/58H05/) Pseudogroups and differentiable groupoids: [`Mathlib/Geometry/Manifold/StructureGroupoid.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Manifold/StructureGroupoid.lean), [`Mathlib/Geometry/Manifold/HasGroupoid.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Manifold/HasGroupoid.lean), [`Mathlib/Geometry/Manifold/ConformalGroupoid.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Manifold/ConformalGroupoid.lean)
% end mathlib
