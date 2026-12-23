---
description: "Potential theory, the area 31-XX of MSC2020 in ModernMath: its sub-areas and subjects, and the folders and files of Mathlib on them."
---

(sec-about-potential-theory)=
# Potential theory

This area of [ModernMath](#sec-modernmath) is the area 31-XX of MSC2020, the
Mathematics Subject Classification. Permanent tags assigned in this area begin
with Z0.

Its entries are grouped by the sub-areas of MSC2020 that hold their primary
codes; the map on the [front page](#sec-modernmath) shows these groups, and
the [tree of ModernMath](https://modernmath.com/msc/31-XX/) shows the area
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

* [**31Axx**](https://modernmath.com/msc/31Axx/) Two-dimensional potential theory: [`Mathlib/Analysis/Complex/Harmonic`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Complex/Harmonic)
  * [**31A05**](https://modernmath.com/msc/31A05/) Harmonic, subharmonic, superharmonic functions in two dimensions: [`Mathlib/Analysis/Complex/Harmonic/Analytic.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Complex/Harmonic/Analytic.lean), [`Mathlib/Analysis/Complex/Harmonic/Liouville.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Complex/Harmonic/Liouville.lean), [`Mathlib/Analysis/Complex/Harmonic/MeanValue.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Complex/Harmonic/MeanValue.lean)
  * [**31A10**](https://modernmath.com/msc/31A10/) Integral representations, integral operators, integral equations methods in two dimensions: [`Mathlib/Analysis/Complex/Harmonic/Poisson.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Complex/Harmonic/Poisson.lean)
* [**31Bxx**](https://modernmath.com/msc/31Bxx/) Higher-dimensional potential theory
  * [**31B05**](https://modernmath.com/msc/31B05/) Harmonic, subharmonic, superharmonic functions in higher dimensions: [`Mathlib/Analysis/InnerProductSpace/Harmonic`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/InnerProductSpace/Harmonic)
% end mathlib
