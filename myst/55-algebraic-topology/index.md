---
description: "Algebraic topology, the area 55-XX of MSC2020 in ModernMath: its sub-areas and subjects, and the folders and files of Mathlib on them."
---

(sec-about-algebraic-topology)=
# Algebraic topology

This area of [ModernMath](#sec-modernmath) is the area 55-XX of MSC2020, the
Mathematics Subject Classification. Permanent tags assigned in this area begin
with X.

Its entries are grouped by the sub-areas of MSC2020 that hold their primary
codes; the map on the [front page](#sec-modernmath) shows these groups, and
the [tree of ModernMath](https://modernmath.com/msc/55-XX/) shows the area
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

* [**55-XX**](https://modernmath.com/msc/55-XX/) Algebraic topology: [`Mathlib/AlgebraicTopology`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicTopology)
* [**55Nxx**](https://modernmath.com/msc/55Nxx/) Homology and cohomology theories in algebraic topology: [`Mathlib/AlgebraicTopology/SimplicialSet/Homology`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicTopology/SimplicialSet/Homology)
  * [**55N10**](https://modernmath.com/msc/55N10/) Singular homology and cohomology theory: [`Mathlib/AlgebraicTopology/SingularHomology`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicTopology/SingularHomology)
  * [**55N40**](https://modernmath.com/msc/55N40/) Axioms for homology theory and uniqueness theorems in algebraic topology: [`Mathlib/AlgebraicTopology/EilenbergSteenrod.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicTopology/EilenbergSteenrod.lean)
* [**55Pxx**](https://modernmath.com/msc/55Pxx/) Homotopy theory: [`Mathlib/Topology/Homotopy`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Topology/Homotopy)
  * [**55P10**](https://modernmath.com/msc/55P10/) Homotopy equivalences in algebraic topology: [`Mathlib/Topology/Homotopy/Equiv.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Topology/Homotopy/Equiv.lean), [`Mathlib/Topology/Homotopy/Contractible.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Topology/Homotopy/Contractible.lean)
  * [**55P45**](https://modernmath.com/msc/55P45/) $H$-spaces and duals: [`Mathlib/Topology/Homotopy/HSpaces.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Topology/Homotopy/HSpaces.lean)
* [**55Qxx**](https://modernmath.com/msc/55Qxx/) Homotopy groups
  * [**55Q05**](https://modernmath.com/msc/55Q05/) Homotopy groups, general; sets of homotopy classes: [`Mathlib/AlgebraicTopology/FundamentalGroupoid`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicTopology/FundamentalGroupoid), [`Mathlib/Topology/Homotopy/HomotopyGroup.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Topology/Homotopy/HomotopyGroup.lean)
  * [**55Q52**](https://modernmath.com/msc/55Q52/) Homotopy groups of special spaces: [`Mathlib/Topology/Covering/FundamentalGroupCircle.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Topology/Covering/FundamentalGroupCircle.lean)
* [**55Rxx**](https://modernmath.com/msc/55Rxx/) Fiber spaces and bundles in algebraic topology
  * [**55R10**](https://modernmath.com/msc/55R10/) Fiber bundles in algebraic topology: [`Mathlib/Topology/FiberBundle`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Topology/FiberBundle)
  * [**55R25**](https://modernmath.com/msc/55R25/) Sphere bundles and vector bundles in algebraic topology: [`Mathlib/Topology/VectorBundle`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Topology/VectorBundle)
* [**55Uxx**](https://modernmath.com/msc/55Uxx/) Applied homological algebra and category theory in algebraic topology
  * [**55U10**](https://modernmath.com/msc/55U10/) Simplicial sets and complexes in algebraic topology: [`Mathlib/AlgebraicTopology/SimplicialSet`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicTopology/SimplicialSet), [`Mathlib/AlgebraicTopology/SimplexCategory`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicTopology/SimplexCategory), [`Mathlib/AlgebraicTopology/SimplicialObject`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicTopology/SimplicialObject), [`Mathlib/AlgebraicTopology/SimplicialComplex`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicTopology/SimplicialComplex), [`Mathlib/AlgebraicTopology/CechNerve.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicTopology/CechNerve.lean), [`Mathlib/AlgebraicTopology/ExtraDegeneracy.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicTopology/ExtraDegeneracy.lean), [`Mathlib/AlgebraicTopology/SingularSet.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicTopology/SingularSet.lean), [`Mathlib/AlgebraicTopology/TopologicalSimplex.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicTopology/TopologicalSimplex.lean), [`Mathlib/AlgebraicTopology/SimplicialNerve.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicTopology/SimplicialNerve.lean)
  * [**55U15**](https://modernmath.com/msc/55U15/) Chain complexes in algebraic topology: [`Mathlib/AlgebraicTopology/AlternatingFaceMapComplex.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicTopology/AlternatingFaceMapComplex.lean), [`Mathlib/AlgebraicTopology/MooreComplex.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicTopology/MooreComplex.lean), [`Mathlib/AlgebraicTopology/DoldKan`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicTopology/DoldKan)
  * [**55U35**](https://modernmath.com/msc/55U35/) Abstract and axiomatic homotopy theory in algebraic topology: [`Mathlib/AlgebraicTopology/ModelCategory`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicTopology/ModelCategory), [`Mathlib/AlgebraicTopology/Reedy`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicTopology/Reedy), [`Mathlib/AlgebraicTopology/RelativeCellComplex`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicTopology/RelativeCellComplex), [`Mathlib/AlgebraicTopology/Quasicategory`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicTopology/Quasicategory), [`Mathlib/AlgebraicTopology/SimplicialCategory`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/AlgebraicTopology/SimplicialCategory)
  * [**55U40**](https://modernmath.com/msc/55U40/) Topological categories, foundations of homotopy theory: [`Mathlib/Topology/Convenient`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Topology/Convenient), [`Mathlib/Topology/Category/DeltaGenerated.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Topology/Category/DeltaGenerated.lean)
% end mathlib
