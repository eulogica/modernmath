---
description: "Integral transforms: the Laplace transform of functions and measures, its rules, uniqueness, inversion, and completely monotone functions."
---

(sec-about-integral-transforms)=
# Integral transforms, operational calculus

This area of [ModernMath](#sec-modernmath) is the area 44-XX of MSC2020, the Mathematics Subject
Classification. Its pages treat transforms that are given by integrals, such as the Laplace
transform. Permanent tags assigned in this area begin with Z8.

Its pages are grouped by the sub-areas of MSC2020 that hold their primary codes; the map on the
[front page](#sec-modernmath) shows these groups, and the [tree of
ModernMath](https://modernmath.com/msc/44-XX/) shows the area with its sub-areas and subjects.
*44Axx Integral transforms, operational calculus* treats [the Laplace transform of functions and
of measures](#sec-laplace-transform).

The [Fourier transform](#sec-fourier-tempered-distributions) is on a page of the area [Functional
analysis](#sec-about-functional-analysis), and the transforms of time-frequency analysis are in
the area [Harmonic analysis on Euclidean spaces](#sec-about-harmonic-analysis). The transforms of
powers are values of the [gamma function](#sec-gamma-function).

**Conventions.** Integrals are Lebesgue integrals, so they converge absolutely. Functions are
complex-valued and measurable.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

% history

The theorem that the completely monotone functions are the Laplace transforms of measures has its
origin in a paper that Bernstein published in 1929 (p. 606 of {cite}`LukesMalyNetukaSpurny2010`),
{cite:p}`Bernstein1929`. The history of the page gives the details.

The page follows the books of Priestley {cite:p}`Priestley2003` and Billingsley
{cite:p}`Billingsley1995`.

% formalisation-note

% begin mathlib (msc/tools/mathlib.py)

**Mathlib in this area.** Mathlib, the community library of formalised mathematics for the Lean theorem prover, treats the subjects of this area in the folders and files below, at the commit to which the formal links of ModernMath are pinned ([`9a422c5`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52)). Each is listed under the most specific class of MSC2020 that it fits, and links to its source; each class links to its page in the tree of ModernMath. Folder links provide navigation to material whose contents may span several MSC classes; they do not assign every contained file to one class. More specific descendant links and links from different classes may also be listed.

* [**44Axx**](https://modernmath.com/msc/44Axx/) Integral transforms, operational calculus
  * [**44A15**](https://modernmath.com/msc/44A15/) Special integral transforms (Legendre, Hilbert, etc.): [`Mathlib/Analysis/MellinTransform.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/MellinTransform.lean), [`Mathlib/Analysis/MellinInversion.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/MellinInversion.lean), [`Mathlib/MeasureTheory/Measure/ResolventTransform.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/MeasureTheory/Measure/ResolventTransform.lean)
  * [**44A35**](https://modernmath.com/msc/44A35/) Convolution as an integral transform: [`Mathlib/Analysis/Convolution.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Convolution.lean), [`Mathlib/Analysis/LConvolution.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/LConvolution.lean)
% end mathlib
