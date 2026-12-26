---
description: "Several complex variables: holomorphic functions on open subsets of the space of n-tuples of complex numbers, power series, and extension theorems."
---

(sec-about-several-complex-variables)=
# Several complex variables and analytic spaces

This area of [ModernMath](#sec-modernmath) is the area 32-XX of MSC2020, the Mathematics Subject
Classification. Its pages treat holomorphic functions of $n$ complex variables. Permanent tags
assigned in this area begin with Z1.

Its pages are grouped by the sub-areas of MSC2020 that hold their primary codes; the map on the
[front page](#sec-modernmath) shows these groups, and the [tree of
ModernMath](https://modernmath.com/msc/32-XX/) shows the area with its sub-areas and subjects.
*32Axx Holomorphic functions of several complex variables* treats [the basic properties of these
functions, and the theorems on extension that have no counterpart for one
variable](#sec-holomorphic-functions-several-variables).

The area rests on the area [Functions of a complex variable](#sec-about-complex-variable), and in
particular on the pages on [holomorphic functions](#sec-holomorphic-functions) and on [Cauchy's
integral formula](#sec-cauchy-integral-formula). Differentiable maps between normed spaces are on
the page on the [Fréchet derivative](#sec-frechet-derivative).

**Conventions.** The space $\mathbb{C}^n$ has the norm $|z|=\max_j|z_j|$, so its balls are
polydiscs. An open set need not be connected, unless this is said.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

% history

Gunning and Rossi trace the theorem that holomorphic functions of $n\ge2$ variables extend over
compact sets to a paper that Hartogs published in 1906 (p. 226 of {cite}`GunningRossi1965`),
{cite:p}`Hartogs1906`. The history of the page gives the details.

The page follows the books of Hörmander {cite:p}`Hormander1973` and of Gunning and Rossi
{cite:p}`GunningRossi1965`.

% formalisation-note

% begin mathlib (msc/tools/mathlib.py)

**Mathlib in this area.** Mathlib, the community library of formalised mathematics for the Lean theorem prover, treats the subjects of this area in the folders and files below, at the commit to which the formal links of ModernMath are pinned ([`9a422c5`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52)). Each is listed under the most specific class of MSC2020 that it fits, and links to its source; each class links to its page in the tree of ModernMath. Folder links provide navigation to material whose contents may span several MSC classes; they do not assign every contained file to one class. More specific descendant links and links from different classes may also be listed.

* [**32Axx**](https://modernmath.com/msc/32Axx/) Holomorphic functions of several complex variables
  * [**32A26**](https://modernmath.com/msc/32A26/) Integral representations, constructed kernels (e.g., Cauchy, Fantappiè-type kernels): [`Mathlib/MeasureTheory/Integral/TorusIntegral.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/MeasureTheory/Integral/TorusIntegral.lean)
* [**32Qxx**](https://modernmath.com/msc/32Qxx/) Complex manifolds: [`Mathlib/Geometry/Manifold/Complex.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Geometry/Manifold/Complex.lean)
% end mathlib
