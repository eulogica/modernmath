---
description: "Sequences, series, and summability, the area 40-XX of MSC2020: summable families, geometric series, the p-series, convergence tests, and series of functions."
---

(sec-about-sequences-series-summability)=
# Sequences, series, summability

This area of [ModernMath](#sec-modernmath) is the area 40-XX of MSC2020, the Mathematics
Subject Classification. Its pages are grouped by the sub-areas of MSC2020 that hold
their primary codes. Each sub-area below links to its page in the
[tree of ModernMath](https://modernmath.com/msc/40-XX/), with its subjects and the pages
in it. Permanent tags assigned in this area begin with U.

* [40Axx Convergence and divergence of infinite limiting processes](https://modernmath.com/msc/40Axx/):
  summable families in commutative topological monoids, geometric series, the
  $p$-series, the convergence tests for series of real numbers, and sequences and
  series of functions with their limits, derivatives, and integrals.
* [40Bxx Multiple sequences and series](https://modernmath.com/msc/40Bxx/).
* [40Cxx General summability methods](https://modernmath.com/msc/40Cxx/): matrix,
  integral, and function-theoretic methods.
* [40Dxx Direct theorems on summability](https://modernmath.com/msc/40Dxx/): summability
  fields, Tauberian constants, convergence factors, and the comparison of methods.
* [40Exx Inversion theorems](https://modernmath.com/msc/40Exx/): Tauberian theorems,
  growth estimates, and lacunary series.
* [40Fxx Absolute and strong summability](https://modernmath.com/msc/40Fxx/).
* [40Gxx Special methods of summability](https://modernmath.com/msc/40Gxx/): the Cesàro
  method, the Nörlund method, the Hausdorff method, the Abel method, the Borel method,
  and statistical convergence.
* [40Hxx Functional analytic methods in summability](https://modernmath.com/msc/40Hxx/).
* [40Jxx Summability in abstract structures](https://modernmath.com/msc/40Jxx/).

Unconditional convergence in Banach spaces is on [](#sec-unconditional-bases).

**Conventions.** The set $\mathbb{N}$ of natural numbers contains $0$. The sum of a family is the limit of its
sums over finite sets of indices, which are ordered by inclusion ({prf:ref}`def-has-sum`). The sum of a series is the
limit of its partial sums, which are the sums of its first $n$ terms. If the family of the terms of a series is summable,
the series converges to the sum of the family ({prf:ref}`prop-summable-series`), but a series can converge
without this. For series of nonnegative numbers
the two notions agree ({prf:ref}`lem-nonnegative-families`).

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

% history

Cauchy's textbook of 1821 has a chapter on series, with the definition of convergence by partial sums, Cauchy's
criterion, the condensation test, the root test, the ratio test, and the test for alternating series (Chapter VI of {cite}`Cauchy1821`). Bourbaki remarks that the
principles of the theory are given there correctly for the first time (Historical Note to Chapter IV,
p. 413 of {cite}`Bourbaki1989`), and defines the sum of a family in a Hausdorff commutative topological group as a limit over the finite sets
of indices (Chapter III, §5 of {cite}`Bourbaki1989`). The histories of the pages give the details.

% formalisation-note

% begin mathlib (msc/tools/mathlib.py)

**Mathlib in this area.** Mathlib, the community library of formalised mathematics for the Lean theorem prover, treats the subjects of this area in the folders and files below, at the commit to which the formal links of ModernMath are pinned ([`9a422c5`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52)). Each is listed under the most specific class of MSC2020 that it fits, and links to its source; each class links to its page in the tree of ModernMath. Folder links provide navigation to material whose contents may span several MSC classes; they do not assign every contained file to one class. More specific descendant links and links from different classes may also be listed.

* [**40Axx**](https://modernmath.com/msc/40Axx/) Convergence and divergence of infinite limiting processes: [`Mathlib/Topology/Algebra/InfiniteSum`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Topology/Algebra/InfiniteSum)
  * [**40A05**](https://modernmath.com/msc/40A05/) Convergence and divergence of series and sequences: [`Mathlib/Analysis/SpecificLimits`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/SpecificLimits), [`Mathlib/Analysis/PSeries.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/PSeries.lean), [`Mathlib/Analysis/PSeriesComplex.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/PSeriesComplex.lean), [`Mathlib/Analysis/Subadditive.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Subadditive.lean), [`Mathlib/Topology/Order/MonotoneConvergence.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Topology/Order/MonotoneConvergence.lean), [`Mathlib/Analysis/Normed/Group/InfiniteSum.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Normed/Group/InfiniteSum.lean), [`Mathlib/Analysis/Normed/Ring/InfiniteSum.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Normed/Ring/InfiniteSum.lean)
  * [**40A10**](https://modernmath.com/msc/40A10/) Convergence and divergence of integrals: [`Mathlib/MeasureTheory/Integral/IntegralEqImproper.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/MeasureTheory/Integral/IntegralEqImproper.lean), [`Mathlib/MeasureTheory/Integral/ExpDecay.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/MeasureTheory/Integral/ExpDecay.lean), [`Mathlib/Analysis/SpecialFunctions/ImproperIntegrals.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/SpecialFunctions/ImproperIntegrals.lean), [`Mathlib/Analysis/SpecialFunctions/NonIntegrable.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/SpecialFunctions/NonIntegrable.lean)
  * [**40A15**](https://modernmath.com/msc/40A15/) Convergence and divergence of continued fractions: [`Mathlib/Algebra/ContinuedFractions/Computation/ApproximationCorollaries.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Algebra/ContinuedFractions/Computation/ApproximationCorollaries.lean)
  * [**40A20**](https://modernmath.com/msc/40A20/) Convergence and divergence of infinite products: [`Mathlib/Analysis/Normed/Ring/InfiniteProd.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Normed/Ring/InfiniteProd.lean), [`Mathlib/Analysis/Normed/Module/MultipliableUniformlyOn.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Normed/Module/MultipliableUniformlyOn.lean), [`Mathlib/Analysis/SpecialFunctions/Log/Summable.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/SpecialFunctions/Log/Summable.lean)
  * [**40A30**](https://modernmath.com/msc/40A30/) Convergence and divergence of series and sequences of functions: [`Mathlib/Analysis/Normed/Group/FunctionSeries.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Normed/Group/FunctionSeries.lean), [`Mathlib/Analysis/Calculus/SmoothSeries.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Calculus/SmoothSeries.lean), [`Mathlib/Analysis/Calculus/UniformLimitsDeriv.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Calculus/UniformLimitsDeriv.lean), [`Mathlib/Topology/Algebra/InfiniteSum/UniformOn.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Topology/Algebra/InfiniteSum/UniformOn.lean), [`Mathlib/Topology/Algebra/InfiniteSum/TsumUniformlyOn.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Topology/Algebra/InfiniteSum/TsumUniformlyOn.lean)
* [**40Exx**](https://modernmath.com/msc/40Exx/) Inversion theorems
  * [**40E05**](https://modernmath.com/msc/40E05/) Tauberian theorems: [`Mathlib/NumberTheory/LSeries/WienerIkehara.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/NumberTheory/LSeries/WienerIkehara.lean)
* [**40Gxx**](https://modernmath.com/msc/40Gxx/) Special methods of summability
  * [**40G10**](https://modernmath.com/msc/40G10/) Abel, Borel and power series methods: [`Mathlib/Analysis/Complex/AbelLimit.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/Complex/AbelLimit.lean)
* [**40Jxx**](https://modernmath.com/msc/40Jxx/) Summability in abstract structures
  * [**40J05**](https://modernmath.com/msc/40J05/) Summability in abstract structures: [`Mathlib/Topology/Algebra/InfiniteSum/SummationFilter.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Topology/Algebra/InfiniteSum/SummationFilter.lean)
% end mathlib
