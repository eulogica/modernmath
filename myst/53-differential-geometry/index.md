---
description: "Differential geometry, the area 53-XX of MSC2020 in ModernMath: its sub-areas and subjects, and the folders and files of Mathlib on them."
---

(sec-about-differential-geometry)=
# Differential geometry

This area of [ModernMath](#sec-modernmath) is the area 53-XX of MSC2020, the
Mathematics Subject Classification. Permanent tags assigned in this area begin
with ZA.

Its entries are grouped by the sub-areas of MSC2020 that hold their primary
codes; the map on the [front page](#sec-modernmath) shows these groups, and
the [tree of ModernMath](https://modernmath.com/msc/53-XX/) shows the area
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

* [**53Bxx**](https://modernmath.com/msc/53Bxx/) Local differential geometry
  * [**53B05**](https://modernmath.com/msc/53B05/) Linear and affine connections: [`Mathlib/Geometry/Manifold/VectorBundle/CovariantDerivative/Torsion.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Manifold/VectorBundle/CovariantDerivative/Torsion.lean), [`Mathlib/Geometry/Manifold/VectorBundle/CovariantDerivative/LeviCivita.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Manifold/VectorBundle/CovariantDerivative/LeviCivita.lean)
* [**53Cxx**](https://modernmath.com/msc/53Cxx/) Global differential geometry
  * [**53C05**](https://modernmath.com/msc/53C05/) Connections (general theory): [`Mathlib/Geometry/Manifold/VectorBundle/CovariantDerivative`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Manifold/VectorBundle/CovariantDerivative)
  * [**53C20**](https://modernmath.com/msc/53C20/) Global Riemannian geometry, including pinching: [`Mathlib/Geometry/Manifold/Riemannian`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Manifold/Riemannian)
  * [**53C23**](https://modernmath.com/msc/53C23/) Global geometric and topological methods (à la Gromov); differential geometric analysis on metric spaces: [`Mathlib/Topology/MetricSpace/GromovHausdorff.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Topology/MetricSpace/GromovHausdorff.lean), [`Mathlib/Topology/MetricSpace/GromovHausdorffRealized.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Topology/MetricSpace/GromovHausdorffRealized.lean)
% end mathlib
