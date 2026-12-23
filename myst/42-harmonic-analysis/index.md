---
description: "Harmonic analysis on Euclidean spaces, the area 42-XX of MSC2020 in ModernMath: its sub-areas and subjects, and the folders and files of Mathlib on them."
---

(sec-about-harmonic-analysis)=
# Harmonic analysis on Euclidean spaces

This area of [ModernMath](#sec-modernmath) is the area 42-XX of MSC2020, the
Mathematics Subject Classification. Permanent tags assigned in this area begin
with Z6.

Its entries are grouped by the sub-areas of MSC2020 that hold their primary
codes; the map on the [front page](#sec-modernmath) shows these groups, and
the [tree of ModernMath](https://modernmath.com/msc/42-XX/) shows the area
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

* [**42-XX**](https://modernmath.com/msc/42-XX/) Harmonic analysis on Euclidean spaces: [`Mathlib/Analysis/Fourier`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Fourier)
* [**42Axx**](https://modernmath.com/msc/42Axx/) Harmonic analysis in one variable
  * [**42A16**](https://modernmath.com/msc/42A16/) Fourier coefficients, Fourier series of functions with special properties, special Fourier series: [`Mathlib/Analysis/Fourier/AddCircle.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Fourier/AddCircle.lean), [`Mathlib/Analysis/Polynomial/Fourier.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Polynomial/Fourier.lean)
  * [**42A38**](https://modernmath.com/msc/42A38/) Fourier and Fourier-Stieltjes transforms and other transforms of Fourier type: [`Mathlib/Analysis/Fourier/PoissonSummation.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Fourier/PoissonSummation.lean)
* [**42Bxx**](https://modernmath.com/msc/42Bxx/) Harmonic analysis in several variables
  * [**42B05**](https://modernmath.com/msc/42B05/) Fourier series and coefficients in several variables: [`Mathlib/Analysis/Fourier/AddCircleMulti.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Fourier/AddCircleMulti.lean)
  * [**42B10**](https://modernmath.com/msc/42B10/) Fourier and Fourier-Stieltjes transforms and other transforms of Fourier type: [`Mathlib/Analysis/Fourier/FourierTransform.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Fourier/FourierTransform.lean), [`Mathlib/Analysis/Fourier/FourierTransformDeriv.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Fourier/FourierTransformDeriv.lean), [`Mathlib/Analysis/Fourier/Inversion.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Fourier/Inversion.lean), [`Mathlib/Analysis/Fourier/LpSpace.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Fourier/LpSpace.lean), [`Mathlib/Analysis/Fourier/RiemannLebesgueLemma.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Fourier/RiemannLebesgueLemma.lean), [`Mathlib/Analysis/Fourier/Convolution.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Fourier/Convolution.lean), [`Mathlib/Analysis/Distribution/SchwartzSpace/Fourier.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Distribution/SchwartzSpace/Fourier.lean), [`Mathlib/Analysis/SpecialFunctions/Gaussian/FourierTransform.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/SpecialFunctions/Gaussian/FourierTransform.lean)
  * [**42B15**](https://modernmath.com/msc/42B15/) Multipliers for harmonic analysis in several variables: [`Mathlib/Analysis/Distribution/FourierMultiplier.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Distribution/FourierMultiplier.lean)
% end mathlib
