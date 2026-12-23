---
description: "Statistics, the area 62-XX of MSC2020 in ModernMath: its sub-areas and subjects, and the folders and files of Mathlib on them."
---

(sec-about-statistics)=
# Statistics

This area of [ModernMath](#sec-modernmath) is the area 62-XX of MSC2020, the
Mathematics Subject Classification. Permanent tags assigned in this area begin
with ZD.

Its entries are grouped by the sub-areas of MSC2020 that hold their primary
codes; the map on the [front page](#sec-modernmath) shows these groups, and
the [tree of ModernMath](https://modernmath.com/msc/62-XX/) shows the area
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

* [**62Bxx**](https://modernmath.com/msc/62Bxx/) Sufficiency and information
  * [**62B10**](https://modernmath.com/msc/62B10/) Statistical aspects of information-theoretic topics: [`Mathlib/MeasureTheory/Measure/LogLikelihoodRatio.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/MeasureTheory/Measure/LogLikelihoodRatio.lean), [`Mathlib/Probability/Decision/Risk/RiskIncrease.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Probability/Decision/Risk/RiskIncrease.lean)
* [**62Cxx**](https://modernmath.com/msc/62Cxx/) Statistical decision theory: [`Mathlib/Probability/Decision`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Probability/Decision)
  * [**62C10**](https://modernmath.com/msc/62C10/) Bayesian problems; characterization of Bayes procedures: [`Mathlib/Probability/Decision/BayesEstimator.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Probability/Decision/BayesEstimator.lean)
* [**62Fxx**](https://modernmath.com/msc/62Fxx/) Parametric inference
  * [**62F15**](https://modernmath.com/msc/62F15/) Bayesian inference: [`Mathlib/Probability/Kernel/Posterior.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Probability/Kernel/Posterior.lean)
% end mathlib
