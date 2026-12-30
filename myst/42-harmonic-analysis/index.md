---
description: "Harmonic analysis on Euclidean spaces: Fourier series, their pointwise convergence and their summability, the Stockwell transform, and the general theory of orthogonal polynomials."
---

(sec-about-harmonic-analysis)=
# Harmonic analysis on Euclidean spaces

This area of [ModernMath](#sec-modernmath) is the area 42-XX of MSC2020, the Mathematics
Subject Classification. Its pages are grouped by the sub-areas of MSC2020 that hold
their primary codes. Each sub-area below links to its page in the
[tree of ModernMath](https://modernmath.com/msc/42-XX/), with its subjects and the pages
in it. Permanent tags assigned in this area begin with Z6.

* [42Axx Harmonic analysis in one variable](https://modernmath.com/msc/42Axx/): Fourier
  series, their convergence at a point and their summability, and the Stockwell
  transform.
* [42Bxx Harmonic analysis in several variables](https://modernmath.com/msc/42Bxx/):
  Fourier series and transforms, multipliers, singular integrals, maximal functions,
  Hardy spaces, and relations with partial differential equations.
* [42Cxx Nontrigonometric harmonic analysis](https://modernmath.com/msc/42Cxx/):
  the orthogonal polynomials of a measure on the real line.

**Conventions.** Functions are complex-valued. The Fourier coefficients of a function $f$
with the period $2\pi$ are $\hat f(n)=\frac1{2\pi}\int_{-\pi}^\pi f(t)\,e^{-int}\,dt$
({prf:ref}`def-fourier-series`), and the Fourier transform of an integrable
function $f$ on $\mathbb{R}^n$ is
$\hat f(\eta)=(2\pi)^{-n/2}\int_{\mathbb{R}^n}e^{-ix\cdot\eta}f(x)\,dx$
({prf:ref}`def-fourier-transform-l1`).

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

% history

Stockwell, Mansinha, and Lowe introduced the Stockwell transform in 1996
{cite:p}`StockwellMansinhaLowe1996`. The History of [](#sec-stockwell-transform) tells how its
inversion formulas were found.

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
