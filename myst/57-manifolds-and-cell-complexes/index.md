---
description: "Manifolds and cell complexes, the area 57-XX of MSC2020 in ModernMath, with covering maps, the lifting of paths, homotopies, and maps, deck transformations, the classification of covering spaces, the Seifert–van Kampen theorem, orientations and fundamental classes, simplicial volume, hyperbolic manifolds, and relative CW complexes."
---

(sec-about-manifolds-and-cell-complexes)=
# Manifolds and cell complexes

This area of [ModernMath](#sec-modernmath) is the area 57-XX of MSC2020, the Mathematics
Subject Classification. Its pages are grouped by the sub-areas of MSC2020 that hold
their primary codes. Each sub-area below links to its page in the
[tree of ModernMath](https://modernmath.com/msc/57-XX/), with its subjects and the pages
in it. Permanent tags assigned in this area begin with ZB.

* [57Kxx Low-dimensional topology in specific dimensions](https://modernmath.com/msc/57Kxx/):
  the rigidity and the volume of hyperbolic manifolds.
* [57Mxx General low-dimensional topology](https://modernmath.com/msc/57Mxx/): covering
  maps, the lifting of paths and homotopies, group actions with deck transformations, the
  classification of covering spaces, and the Seifert–van Kampen theorem.
* [57Nxx Topological manifolds](https://modernmath.com/msc/57Nxx/): orientations and
  fundamental classes, simplicial volume, also with a fixed fundamental group, and
  hyperbolic manifolds.
* [57Pxx Generalized manifolds](https://modernmath.com/msc/57Pxx/): local properties,
  and Poincaré duality spaces.
* [57Qxx PL-topology](https://modernmath.com/msc/57Qxx/): relative CW complexes.
* [57Rxx Differential topology](https://modernmath.com/msc/57Rxx/): smoothing and
  triangulation, characteristic classes, vector fields, foliations, embeddings and
  immersions, singularities of maps, diffeomorphisms, exotic structures, Morse theory,
  surgery, and cobordism.
* [57Sxx Topological transformation groups](https://modernmath.com/msc/57Sxx/): groups
  of homeomorphisms and diffeomorphisms, toric topology, actions of compact Lie groups,
  finite groups, and noncompact Lie groups, and discontinuous groups.
* [57Txx Homology and homotopy of topological groups and related structures](https://modernmath.com/msc/57Txx/):
  the homology and the homotopy of topological groups, Lie groups, homogeneous spaces,
  and H-spaces, with Hopf algebras and bar constructions.
* [57Zxx Relations of manifolds and cell complexes with science and engineering](https://modernmath.com/msc/57Zxx/):
  relations of manifolds and cell complexes with physics, biology, chemistry,
  engineering, and computer and data science.

Homotopies, the fundamental group, and the higher homotopy groups are treated in the area of
[algebraic topology](#sec-about-algebraic-topology), which has a page on [the fundamental group of the circle](#sec-fundamental-group-circle).
Homotopies of maps on CW complexes are treated [in the same area](#sec-homotopy-groups).
[Hyperbolic space](#sec-hyperbolic-space-riemannian) is treated in the area Geometry, and [Riemannian manifolds](#sec-riemannian-manifolds) in the area
Differential geometry.
[Properly discontinuous actions](#sec-properly-discontinuous-actions) are treated in the area of topological groups.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

% history

Poincaré constructed a simply connected covering surface with infinitely many sheets in 1883 {cite:p}`Poincare1883`. Weyl gave general
definitions of covering surfaces in his book of 1913 on Riemann surfaces {cite:p}`Weyl1913`. CW complexes were introduced by
J. H. C. Whitehead in 1949 {cite:p}`Whitehead1949`. Brouwer defined the degree of a map between manifolds in 1911 {cite:p}`Brouwer1911`, and
Gromov developed the theory of the simplicial volume in 1982 {cite:p}`Gromov1982`. Each page gives its own history.

% formalisation-note

% begin mathlib (msc/tools/mathlib.py)

**Mathlib in this area.** Mathlib, the community library of formalised mathematics for the Lean theorem prover, treats the subjects of this area in the folders and files below, at the commit to which the formal links of ModernMath are pinned ([`9a422c5`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52)). Each is listed under the most specific class of MSC2020 that it fits, and links to its source; each class links to its page in the tree of ModernMath. Folder links provide navigation to material whose contents may span several MSC classes; they do not assign every contained file to one class. More specific descendant links and links from different classes may also be listed.

* [**57-XX**](https://modernmath.com/msc/57-XX/) Manifolds and cell complexes: [`Mathlib/Topology/CWComplex`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Topology/CWComplex)
* [**57Mxx**](https://modernmath.com/msc/57Mxx/) General low-dimensional topology
  * [**57M10**](https://modernmath.com/msc/57M10/) Covering spaces and low-dimensional topology: [`Mathlib/Topology/Covering`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Topology/Covering), [`Mathlib/Topology/Homotopy/Lifting.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Topology/Homotopy/Lifting.lean), [`Mathlib/Analysis/Complex/CoveringMap.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Complex/CoveringMap.lean)
  * [**57M15**](https://modernmath.com/msc/57M15/) Relations of low-dimensional topology with graph theory: [`Mathlib/Topology/CWComplex/Classical/Graph.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Topology/CWComplex/Classical/Graph.lean)
* [**57Nxx**](https://modernmath.com/msc/57Nxx/) Topological manifolds: [`Mathlib/Geometry/Manifold/Metrizable.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Manifold/Metrizable.lean)
* [**57Qxx**](https://modernmath.com/msc/57Qxx/) PL-topology
  * [**57Q05**](https://modernmath.com/msc/57Q05/) General topology of complexes: [`Mathlib/Analysis/Convex/SimplicialComplex`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Convex/SimplicialComplex)
* [**57Rxx**](https://modernmath.com/msc/57Rxx/) Differential topology
  * [**57R12**](https://modernmath.com/msc/57R12/) Smooth approximations in differential topology: [`Mathlib/Geometry/Manifold/SmoothApprox.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Manifold/SmoothApprox.lean)
  * [**57R22**](https://modernmath.com/msc/57R22/) Topology of vector bundles and fiber bundles: [`Mathlib/Geometry/Manifold/VectorBundle`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Manifold/VectorBundle)
  * [**57R25**](https://modernmath.com/msc/57R25/) Vector fields, frame fields in differential topology: [`Mathlib/Geometry/Manifold/VectorField`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Manifold/VectorField), [`Mathlib/Geometry/Manifold/IntegralCurve`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Manifold/IntegralCurve)
  * [**57R35**](https://modernmath.com/msc/57R35/) Differentiable mappings in differential topology: [`Mathlib/Geometry/Manifold/Submersion.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Manifold/Submersion.lean)
  * [**57R40**](https://modernmath.com/msc/57R40/) Embeddings in differential topology: [`Mathlib/Geometry/Manifold/SmoothEmbedding.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Manifold/SmoothEmbedding.lean), [`Mathlib/Geometry/Manifold/WhitneyEmbedding.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Manifold/WhitneyEmbedding.lean)
  * [**57R42**](https://modernmath.com/msc/57R42/) Immersions in differential topology: [`Mathlib/Geometry/Manifold/Immersion.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Manifold/Immersion.lean), [`Mathlib/Geometry/Manifold/ImmersionDiff.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Manifold/ImmersionDiff.lean)
  * [**57R75**](https://modernmath.com/msc/57R75/) $\mathrm{O}$- and $\mathrm{SO}$-cobordism: [`Mathlib/Geometry/Manifold/Bordism.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Manifold/Bordism.lean)
* [**57Sxx**](https://modernmath.com/msc/57Sxx/) Topological transformation groups: [`Mathlib/Geometry/Manifold/Algebra/SMul.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Manifold/Algebra/SMul.lean)
  * [**57S30**](https://modernmath.com/msc/57S30/) Discontinuous groups of transformations: [`Mathlib/Topology/Algebra/Group/DiscontinuousSubgroup.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Topology/Algebra/Group/DiscontinuousSubgroup.lean)
% end mathlib
