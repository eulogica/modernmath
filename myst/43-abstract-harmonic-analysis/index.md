---
description: "Abstract harmonic analysis, the area 43-XX of MSC2020 in ModernMath: its sub-areas and subjects, and the folders and files of Mathlib on them."
---

(sec-about-abstract-harmonic-analysis)=
# Abstract harmonic analysis

This area of [ModernMath](#sec-modernmath) is the area 43-XX of MSC2020, the
Mathematics Subject Classification. Permanent tags assigned in this area begin
with Z7.

Its entries are grouped by the sub-areas of MSC2020 that hold their primary
codes; the map on the [front page](#sec-modernmath) shows these groups, and
the [tree of ModernMath](https://modernmath.com/msc/43-XX/) shows the area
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

* [**43Axx**](https://modernmath.com/msc/43Axx/) Abstract harmonic analysis
  * [**43A05**](https://modernmath.com/msc/43A05/) Measures on groups and semigroups, etc.: [`Mathlib/MeasureTheory/Group/Measure.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/MeasureTheory/Group/Measure.lean), [`Mathlib/MeasureTheory/Group/ModularCharacter.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/MeasureTheory/Group/ModularCharacter.lean), [`Mathlib/MeasureTheory/Measure/Haar/Basic.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/MeasureTheory/Measure/Haar/Basic.lean), [`Mathlib/MeasureTheory/Measure/Haar/Unique.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/MeasureTheory/Measure/Haar/Unique.lean), [`Mathlib/MeasureTheory/Measure/Haar/MulEquivHaarChar.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/MeasureTheory/Measure/Haar/MulEquivHaarChar.lean), [`Mathlib/MeasureTheory/Measure/Haar/DistribChar.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/MeasureTheory/Measure/Haar/DistribChar.lean)
  * [**43A07**](https://modernmath.com/msc/43A07/) Means on groups, semigroups, etc.; amenable groups: [`Mathlib/MeasureTheory/Group/FoelnerFilter.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/MeasureTheory/Group/FoelnerFilter.lean)
  * [**43A10**](https://modernmath.com/msc/43A10/) Measure algebras on groups, semigroups, etc.: [`Mathlib/MeasureTheory/Group/Convolution.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/MeasureTheory/Group/Convolution.lean), [`Mathlib/MeasureTheory/Group/IntegralConvolution.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/MeasureTheory/Group/IntegralConvolution.lean)
  * [**43A25**](https://modernmath.com/msc/43A25/) Fourier and Fourier-Stieltjes transforms on locally compact and other abelian groups: [`Mathlib/Analysis/Fourier/ZMod.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Fourier/ZMod.lean)
  * [**43A40**](https://modernmath.com/msc/43A40/) Character groups and dual objects: [`Mathlib/Analysis/Fourier/FiniteAbelian`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Fourier/FiniteAbelian), [`Mathlib/Topology/Algebra/PontryaginDual.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Topology/Algebra/PontryaginDual.lean)
% end mathlib
