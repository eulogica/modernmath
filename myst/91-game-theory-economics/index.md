---
description: "Game theory, economics, finance, and other social and behavioral sciences, the area 91-XX of MSC2020 in ModernMath: its sub-areas and subjects."
---

(sec-about-game-theory-economics)=
# Game theory, economics, finance, and other social and behavioral sciences

This area of [ModernMath](#sec-modernmath) is the area 91-XX of MSC2020, the Mathematics
Subject Classification. Its pages are grouped by the sub-areas of MSC2020 that hold
their primary codes. Each sub-area below links to its page in the
[tree of ModernMath](https://modernmath.com/msc/91-XX/), with its subjects and the pages
in it. Permanent tags assigned in this area begin with ZH.

* [91Axx Game theory](https://modernmath.com/msc/91Axx/): games with two and with more
  players, noncooperative and cooperative games, equilibria, stochastic, repeated,
  evolutionary, and differential games, incomplete information, and combinatorial and
  algorithmic game theory.
* [91Bxx Mathematical economics](https://modernmath.com/msc/91Bxx/): decision theory and
  preferences, voting and social choice, including Arrow's impossibility theorem for strict rankings, utility, markets and auctions, production,
  general equilibrium, growth, macroeconomic models, and matching.
* [91Cxx Social and behavioral sciences: general topics](https://modernmath.com/msc/91Cxx/):
  measurement, scaling, and clustering.
* [91Dxx Mathematical sociology (including anthropology)](https://modernmath.com/msc/91Dxx/):
  models of societies, social learning, geography and demography, and social networks.
* [91Exx Mathematical psychology](https://modernmath.com/msc/91Exx/): cognition,
  perception, memory and learning, and measurement.
* [91Fxx Other social and behavioral sciences (mathematical treatment)](https://modernmath.com/msc/91Fxx/):
  the mathematical treatment of history, political science, and linguistics.
* [91Gxx Actuarial science and mathematical finance](https://modernmath.com/msc/91Gxx/):
  insurance, portfolios, financial markets, derivative securities, interest rates,
  credit risk, financial networks, corporate finance, and risk measures.

**Conventions.** In social choice, rankings are strict and every voter ranks all alternatives.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

% history

Mossel distinguishes Arrow's formulation with monotonicity and non-imposition
from the version with unanimity and gives a proof for strict rankings (Section 1, p. 2 and Section 2.3, p. 6 of {cite}`Mossel2009Arrow`).

% formalisation-note

% begin mathlib (msc/tools/mathlib.py)

**Mathlib in this area.** Mathlib, the community library of formalised mathematics for the Lean theorem prover, treats the subjects of this area in the folders and files below, at the commit to which the formal links of ModernMath are pinned ([`9a422c5`](https://github.com/leanprover-community/mathlib4/tree/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52)). Each is listed under the most specific class of MSC2020 that it fits, and links to its source; each class links to its page in the tree of ModernMath. Folder links provide navigation to material whose contents may span several MSC classes; they do not assign every contained file to one class. More specific descendant links and links from different classes may also be listed.

* [**91Axx**](https://modernmath.com/msc/91Axx/) Game theory
  * [**91A05**](https://modernmath.com/msc/91A05/) 2-person games: [`Mathlib/Topology/Sion.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Topology/Sion.lean), [`Mathlib/Order/SaddlePoint.lean`](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Order/SaddlePoint.lean)
% end mathlib
