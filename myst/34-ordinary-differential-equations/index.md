---
description: "Ordinary differential equations, the area 34-XX of MSC2020 in ModernMath: its sub-areas and subjects, and the folders and files of Mathlib on them."
---

(sec-about-ordinary-differential-equations)=
# Ordinary differential equations

This area of [ModernMath](#sec-modernmath) is the area 34-XX of MSC2020, the
Mathematics Subject Classification. Permanent tags assigned in this area begin
with Z2.

Its entries are grouped by the sub-areas of MSC2020 that hold their primary
codes; the map on the [front page](#sec-modernmath) shows these groups, and
the [tree of ModernMath](https://modernmath.com/msc/34-XX/) shows the area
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

* [**34-XX**](https://modernmath.com/msc/34-XX/) Ordinary differential equations: [`Mathlib/Analysis/ODE`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/ODE)
* [**34Axx**](https://modernmath.com/msc/34Axx/) General theory for ordinary differential equations: [`Mathlib/Analysis/ODE/Basic.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/ODE/Basic.lean), [`Mathlib/Analysis/ODE/Transform.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/ODE/Transform.lean)
  * [**34A12**](https://modernmath.com/msc/34A12/) Initial value problems, existence, uniqueness, continuous dependence and continuation of solutions to ordinary differential equations: [`Mathlib/Analysis/ODE/ExistUnique.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/ODE/ExistUnique.lean), [`Mathlib/Analysis/ODE/PicardLindelof.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/ODE/PicardLindelof.lean)
  * [**34A40**](https://modernmath.com/msc/34A40/) Differential inequalities involving functions of a single real variable: [`Mathlib/Analysis/ODE/Gronwall.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/ODE/Gronwall.lean)
* [**34Cxx**](https://modernmath.com/msc/34Cxx/) Qualitative theory for ordinary differential equations
  * [**34C40**](https://modernmath.com/msc/34C40/) Ordinary differential equations and systems on manifolds: [`Mathlib/Geometry/Manifold/IntegralCurve`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Manifold/IntegralCurve)
% end mathlib
