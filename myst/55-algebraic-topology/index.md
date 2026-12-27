---
description: "Algebraic topology, the area 55-XX of MSC2020 in ModernMath, with the Borsuk–Ulam theorem, singular homology, bounded cohomology of spaces, equivariant CW complexes, infinite loop spaces, homotopy equivalences, homotopy groups, CW complexes, the fundamental groupoid, loop spaces, H-spaces, the fundamental group of the circle, fibre bundles, and vector bundles."
---

(sec-about-algebraic-topology)=
# Algebraic topology

This area of [ModernMath](#sec-modernmath) is the area 55-XX of MSC2020, the
Mathematics Subject Classification. Its pages treat, in the sub-area 55Mxx Classical topics in algebraic
topology, [the Borsuk–Ulam theorem](#sec-borsuk-ulam) and its version for free actions of finite groups;
in the sub-area 55Nxx Homology and cohomology theories in algebraic topology, [singular homology and cohomology](#sec-singular-homology), and
[bounded cohomology and $\ell^1$-homology of spaces](#sec-bounded-cohomology-of-spaces);
in the sub-area 55Pxx Homotopy theory, [equivariant CW complexes](#sec-equivariant-cw-complexes),
[infinite loop spaces](#sec-infinite-loop-spaces) with their maps to finite complexes,
[homotopy equivalences](#sec-homotopy-equivalences) with contractible and locally contractible spaces, and
[H-spaces](#sec-h-spaces); in the
sub-area 55Qxx Homotopy groups, [homotopy groups and CW complexes](#sec-homotopy-groups), with the
contractibility of the unitary group of an infinite-dimensional separable Hilbert space, [the fundamental groupoid](#sec-fundamental-groupoid) of a space,
[the fundamental group](#sec-fundamental-group) with simply connected spaces, [loop spaces](#sec-loop-spaces) with the
higher homotopy groups, and [the fundamental group of the circle](#sec-fundamental-group-circle) with winding numbers; and, in the sub-area 55Rxx Fiber spaces and
bundles in algebraic topology, [fibre bundles](#sec-fibre-bundles) with their local trivialisations and coordinate changes,
[their pullbacks, products, and construction from coordinate changes](#sec-fibre-bundle-constructions),
[vector bundles](#sec-vector-bundles) with their homomorphisms and frames, and
[direct sums, bundles of linear maps, and Riemannian metrics](#sec-vector-bundle-constructions). Permanent tags assigned in this area begin
with X.

*55Uxx Applied homological algebra and category theory in algebraic topology* treats
[the simplex category and simplicial operators](#sec-simplex-category-and-simplicial-operators),
[nondegenerate simplices and skeleta](#sec-nondegenerate-simplices-and-skeleta),
[boundaries and horns](#sec-boundaries-and-horns-of-standard-simplices),
[finite simplicial sets, products, and function complexes](#sec-finite-simplicial-sets-and-products),
[the nerve of a category](#sec-nerve-of-a-category),
[the homotopy category and the connected components of a simplicial set](#sec-homotopy-category-of-a-simplicial-set),
and [the geometric realisation](#sec-geometric-realisation-of-simplicial-sets).

Its pages are grouped by the sub-areas of MSC2020 that hold their primary
codes; the [tree of ModernMath](https://modernmath.com/msc/55-XX/) shows the area with
its sub-areas and subjects. The page on homotopy groups contains the notions that the
other pages use. The
results are applied to the actions of topological groups on compact spaces in
[](#sec-torsion-fixed-points), in the area of dynamical systems.

**Conventions.** Compact spaces are not assumed to be Hausdorff unless this is stated. Actions are left actions.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

% history

The fundamental group was introduced by Poincaré in 1895 {cite:p}`Poincare1895`, and CW complexes by Whitehead in 1949
{cite:p}`Whitehead1949`. Hurewicz defined the homotopy type of a compact space in 1936 {cite:p}`Hurewicz1936`. Borsuk published the theorem on maps from spheres to Euclidean spaces in 1933 {cite:p}`Borsuk1933`, and
Dold gave a short proof of a version for all finite groups in 1983 {cite:p}`Dold1983`.

Singular homology in its present form was defined by Eilenberg in 1944 (Section 1.4 of {cite}`Weibel1999`), and Eilenberg and Steenrod
based homology theory on axioms in their book of 1952 {cite:p}`EilenbergSteenrod1952`. Gromov introduced the bounded cohomology of spaces in 1982
{cite:p}`Gromov1982`.

Bott proved in 1959 that the homotopy groups of the infinite classical groups are periodic {cite:p}`Bott1959`. Miller proved in
1984 that maps from the classifying space of a finite group to a finite complex are trivial up to homotopy {cite:p}`Miller1984`, and
McGibbon deduced a theorem on maps from infinite loop spaces in 1996 {cite:p}`McGibbon1996`. The first general definition of a fibre bundle with a
structure group was given by Ehresmann and Feldbau in 1941 (p. 611 of {cite}`Zisman1999`). Each page gives its own history.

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
