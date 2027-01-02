---
description: "Statistics: samples, point estimation, sufficient statistics, maximum likelihood, exponential families, posterior distributions, and decision problems."
---

(sec-about-statistics)=
# Statistics

This area of [ModernMath](#sec-modernmath) is the area 62-XX of MSC2020, the Mathematics
Subject Classification. Its pages are grouped by the sub-areas of MSC2020 that hold
their primary codes. Each sub-area below links to its page in the
[tree of ModernMath](https://modernmath.com/msc/62-XX/), with its subjects and the pages
in it. Permanent tags assigned in this area begin with ZD.

* [62Axx Foundational topics in statistics](https://modernmath.com/msc/62Axx/): the
  foundations of statistics, graphical methods, and fuzzy analysis.
* [62Bxx Sufficiency and information](https://modernmath.com/msc/62Bxx/): sufficient
  statistics, the relations of statistics with information theory, information geometry,
  and the theory of statistical experiments.
* [62Cxx Statistical decision theory](https://modernmath.com/msc/62Cxx/): posterior
  distributions and statistical decisions, with the Bayes risk and the minimax risk.
* [62Dxx Statistical sampling theory and related topics](https://modernmath.com/msc/62Dxx/):
  sampling theory and sample surveys, missing data, and causal inference.
* [62Exx Statistical distribution theory](https://modernmath.com/msc/62Exx/):
  the distributions of the sample mean and the sample variance, skewness and kurtosis, and
  characterization, exact distributions, approximations, and asymptotic theory.
* [62Fxx Parametric inference](https://modernmath.com/msc/62Fxx/): unbiased and
  efficient estimators, sufficient statistics, maximum likelihood, and exponential families,
  and tests of hypotheses, ranking and selection, Bayesian inference, confidence regions,
  robustness, and resampling methods.
* [62Gxx Nonparametric inference](https://modernmath.com/msc/62Gxx/): estimation of
  densities and regression functions, tests, confidence regions, order statistics,
  extreme values, and robustness.
* [62Hxx Multivariate analysis](https://modernmath.com/msc/62Hxx/): multivariate
  distributions and copulas, estimation and tests, contingency tables, graphical models,
  principal components, classification, and cluster analysis.
* [62Jxx Linear inference, regression](https://modernmath.com/msc/62Jxx/): linear,
  nonlinear, and generalized linear models, ridge regression and the Lasso, the analysis
  of variance, multiple testing, and diagnostics.
* [62Kxx Design of statistical experiments](https://modernmath.com/msc/62Kxx/): optimal,
  block, factorial, response surface, and robust designs.
* [62Lxx Sequential statistical methods](https://modernmath.com/msc/62Lxx/): design,
  analysis, and estimation, optimal stopping, and stochastic approximation.
* [62Mxx Inference from stochastic processes](https://modernmath.com/msc/62Mxx/): Markov
  and hidden Markov models, time series, spectral analysis, prediction, spatial
  processes, and neural nets.
* [62Nxx Survival analysis and censored data](https://modernmath.com/msc/62Nxx/):
  models, estimation, tests, and reliability.
* [62Pxx Applications of statistics](https://modernmath.com/msc/62Pxx/): applications of
  statistics in finance, biology and medicine, environmental sciences, psychology,
  economics, social sciences, engineering, and physics.
* [62Qxx Statistical tables](https://modernmath.com/msc/62Qxx/).
* [62Rxx Statistics on algebraic and topological structures](https://modernmath.com/msc/62Rxx/):
  algebraic statistics, big data, functional data, statistics on metric spaces and
  manifolds, and topological data analysis.

The area rests on the area [Probability theory and stochastic
processes](#sec-about-probability), in particular on the pages on [transition
kernels](#sec-transition-kernels) and on [regular conditional
distributions](#sec-regular-conditional-distributions). The learning of a predictor from
a sample is treated on the page on [empirical risk
minimisation](#sec-empirical-risk-minimisation) of the area Computer science.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

% history

Bayes's essay of 1763 finds the posterior distribution of an unknown probability from the results of
repeated trials {cite:p}`Bayes1763`. Student's paper of 1908 studies the means of small samples from a normal
population {cite:p}`Student1908`. Wald's paper of 1949 treats statistical decision functions, with the
Bayes risk and the minimax risk {cite:p}`Wald1949`. Halmos and Savage's paper of the same year defines sufficient
statistics by means of conditional probabilities and proves the factorisation theorem for dominated families
{cite:p}`HalmosSavage1949`. The histories of the pages give the details.

The page on posterior distributions and decisions follows the books of Polyanskiy and Wu
{cite:p}`PolyanskiyWu2024` and Billingsley {cite:p}`Billingsley1995`.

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
