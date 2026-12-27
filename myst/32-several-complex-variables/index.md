---
description: "Several complex variables: holomorphic functions on open subsets of the space of n-tuples of complex numbers, power series, and extension theorems."
---

(sec-about-several-complex-variables)=
# Several complex variables and analytic spaces

This area of [ModernMath](#sec-modernmath) is the area 32-XX of MSC2020, the Mathematics
Subject Classification. Its pages are grouped by the sub-areas of MSC2020 that hold
their primary codes. Each sub-area below links to its page in the
[tree of ModernMath](https://modernmath.com/msc/32-XX/), with its subjects and the pages
in it. Permanent tags assigned in this area begin with Z1.

* [32Axx Holomorphic functions of several complex variables](https://modernmath.com/msc/32Axx/):
  holomorphic functions of several complex variables.
* [32Bxx Local analytic geometry](https://modernmath.com/msc/32Bxx/): analytic algebras
  and preparation theorems, germs of analytic sets, and semi-analytic and subanalytic
  sets.
* [32Cxx Analytic spaces](https://modernmath.com/msc/32Cxx/): real-analytic and complex
  spaces, their topology and embeddings, analytic subsets, currents, analytic sheaves
  and their cohomology, and $D$-modules.
* [32Dxx Analytic continuation](https://modernmath.com/msc/32Dxx/): domains and
  envelopes of holomorphy, removable singularities, and Riemann domains.
* [32Exx Holomorphic convexity](https://modernmath.com/msc/32Exx/): Stein spaces,
  polynomial and rational convexity, approximation and interpolation, and the Levi
  problem.
* [32Fxx Geometric convexity in several complex variables](https://modernmath.com/msc/32Fxx/):
  $q$-convexity, finite-type conditions, consequences of convexity, and invariant
  metrics.
* [32Gxx Deformations of analytic structures](https://modernmath.com/msc/32Gxx/):
  deformations of complex structures, bundles, and submanifolds, moduli of Riemann
  surfaces and Teichmüller theory, and the variation of Hodge structures.
* [32Hxx Holomorphic mappings and correspondences](https://modernmath.com/msc/32Hxx/):
  embeddings, meromorphic mappings, Picard-type theorems, value distribution, proper
  mappings, boundary regularity, and iteration.
* [32Jxx Compact analytic spaces](https://modernmath.com/msc/32Jxx/): compactifications,
  compact complex surfaces and manifolds of higher dimension, and compact Kähler
  manifolds.
* [32Kxx Generalizations of analytic spaces](https://modernmath.com/msc/32Kxx/): Banach
  analytic manifolds, formal and graded complex spaces, and holomorphic maps in infinite
  dimensions.
* [32Lxx Holomorphic fiber spaces](https://modernmath.com/msc/32Lxx/): holomorphic
  bundles and the cohomology of their sections, vanishing theorems, and twistor theory.
* [32Mxx Complex spaces with a group of automorphisms](https://modernmath.com/msc/32Mxx/):
  complex Lie groups, homogeneous complex manifolds, symmetric domains, automorphisms of
  $\mathbb{C}^n$, and holomorphic foliations.
* [32Nxx Automorphic functions](https://modernmath.com/msc/32Nxx/): automorphic
  functions and automorphic forms in several complex variables.
* [32Pxx Non-Archimedean analysis](https://modernmath.com/msc/32Pxx/): non-Archimedean
  analysis in several variables.
* [32Qxx Complex manifolds](https://modernmath.com/msc/32Qxx/): curvature, Kähler,
  Calabi–Yau, and Stein manifolds, uniformization, embeddings, hyperbolicity, Oka
  manifolds, almost complex manifolds, and pseudoholomorphic curves.
* [32Sxx Complex singularities](https://modernmath.com/msc/32Sxx/): invariants,
  equisingularity, deformations, resolution, mixed Hodge theory, monodromy, topology,
  and Milnor fibrations.
* [32Txx Pseudoconvex domains](https://modernmath.com/msc/32Txx/): strongly pseudoconvex
  and finite-type domains, worm domains, exhaustion functions, and peak functions.
* [32Uxx Pluripotential theory](https://modernmath.com/msc/32Uxx/): plurisubharmonic
  functions, capacities, Lelong numbers, extremal functions, and currents.
* [32Vxx CR manifolds](https://modernmath.com/msc/32Vxx/): CR structures and functions,
  boundaries of domains, analysis, extension, and embeddings.
* [32Wxx Differential operators in several variables](https://modernmath.com/msc/32Wxx/):
  the operators $\overline\partial$ and $\overline\partial_b$, complex Monge–Ampère
  operators, pseudodifferential operators, and heat kernels.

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
