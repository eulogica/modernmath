---
description: "Sequences, series, and summability, the area 40-XX of MSC2020: sums of families, geometric series, reciprocal powers."
---

(sec-about-sequences-series-summability)=
# Sequences, series, summability

This area of [ModernMath](#sec-modernmath) is the area 40-XX of MSC2020, the
Mathematics Subject Classification. Permanent tags assigned in this area begin
with U.

Its pages are grouped by the sub-areas of MSC2020 that hold their primary
codes; the map on the [front page](#sec-modernmath) shows these groups, and
the [tree of ModernMath](https://modernmath.com/msc/40-XX/) shows the area
with its sub-areas and subjects. The pages treat the sum of a family, geometric
series, and the series of reciprocal powers. *40Axx Convergence and
divergence of infinite limiting processes* treats [sums of families in a
commutative monoid](#sec-summable-families), [geometric series, comparison,
alternating series, and Dirichlet's test](#sec-geometric-series), and [the
$p$-series, the harmonic series, and Cauchy's condensation
test](#sec-p-series).

**Conventions.** The set $\mathbb{N}$ of natural numbers contains $0$.
The sum of a family is the limit of its finite sums, indexed by all finite sets
of indices and ordered by inclusion. Convergence of the ordered partial sums of
a series indexed by $\mathbb{N}$ is a different condition, and it is not the
unconditional convergence of a series in a Banach space
({prf:ref}`def-unconditional-convergence`). A sum is named only when the
family is summable and the codomain is a Hausdorff space. In a $p$-series the
sum starts at the positive integers: the power $0^p$ is left undefined.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

% history

Augustin-Louis Cauchy states the convergence of ordered partial sums of a geometric progression in the
*Résumé des leçons données à l'École royale polytechnique sur le calcul infinitésimal*, tome premier,
printed by the Imprimerie Royale in Paris and sold by Debure frères (38th lesson, printed page 149, of
{cite}`CauchyResume`). The scanned title page names Cauchy, the printer, and the bookseller, and it prints
no year. On the printed page 149, the 38th lesson, the sum of the first $n$ terms of the progression $a$,
$ax$, $ax^2$, $ax^3$, $\ldots$ is $a(1-x^n)/(1-x)$, and as $n$ increases it tends to the fixed limit
$a/(1-x)$ when the numerical value of the real variable $x$, or the modulus if $x$ is imaginary, is
strictly less than $1$, and it does not tend to a limit otherwise. The series is convergent in the first
case and divergent in the second. The conclusion remains when $a$ is imaginary.

[The geometric series](#sec-geometric-series) proves the unordered sum of $n\mapsto r^n$ for a real number $r$ with $|r|<1$,
equal to $1/(1-r)$, and for this series the ordered and unordered sums agree. That page does not attribute
the unordered sum to the lesson. It does not attribute the geometric series in a normed ring or comparison
with a geometric series. It does not attribute Leibniz's test or Dirichlet's test to the lesson: those
statements were not on the page that was read. [Sums of families](#sec-summable-families) does not attribute its
statements. The Cauchy criterion was not on the page that was read. [The $p$-series](#sec-p-series) does not attribute
its statements. The $p$-series was not on the page that was read. The name Cauchy's condensation test is
the name of the lemma on [the $p$-series](#sec-p-series), and this scan of the 38th lesson was not the source of that
lemma.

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
