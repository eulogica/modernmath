---
description: "Mathematical logic: model theory, computability, ordinals and cardinals, and descriptive set theory, with classification by Borel reducibility."
---

(sec-about-mathematical-logic)=
# Mathematical logic and foundations

This area of [ModernMath](#sec-modernmath) is the area 03-XX of MSC2020, the
Mathematics Subject Classification. Its entries treat model theory, computability
theory, set theory, the part of proof theory and arithmetic that concerns ordinal
notations and Presburger arithmetic, Heyting algebras, and the hyperreal numbers of
nonstandard analysis.
The largest group of entries, in the sub-area
03Exx Set theory, treats descriptive set theory: the actions of Polish groups, standard Borel
spaces and the complexity of sets, definable equivalence relations under Borel
reducibility, and the Borel classes of Polish subgroups and operator ranges.
Permanent tags assigned in this area begin with 9; items that already had a
tag keep it.

Its entries are grouped by the sub-areas of MSC2020 that hold their primary
codes; the map on the [front page](#sec-modernmath) shows these groups, and
the [tree of ModernMath](https://modernmath.com/msc/03-XX/) shows the area
with its sub-areas and subjects. *03Cxx Model theory* begins with
[first-order languages and structures](#sec-first-order-structures) and
[first-order formulas and theories](#sec-first-order-formulas). Its main tools are
[ultraproducts and the compactness theorem](#sec-ultraproducts-compactness) and
[elementary substructures and the Löwenheim–Skolem theorems](#sec-elementary-substructures); with
them it treats [definable sets](#sec-definable-sets),
[types and type spaces](#sec-types),
[categorical theories, with the dense linear orders as the main example](#sec-categoricity),
[Fraïssé limits](#sec-fraisse-limits) and
[the model theory of algebraically closed fields](#sec-model-theory-acf).
*03Dxx Computability and recursion theory* treats
[finite automata, regular languages and context-free grammars](#sec-automata),
[primitive recursive functions](#sec-primitive-recursive) and
[partial recursive functions](#sec-partial-recursive), the
[Turing machines](#sec-turing-machines) that compute them,
[enumerable sets and many-one reducibility](#sec-enumerable-sets),
[relative computability and the Turing degrees](#sec-turing-degrees) and
[Diophantine sets](#sec-diophantine-sets).

*03Exx Set theory* opens with [well-founded relations](#sec-well-founded-relations),
[ordinals](#sec-ordinals), [cardinals](#sec-cardinals) and
[their arithmetic](#sec-cardinal-arithmetic),
[cofinality, regular cardinals and club sets](#sec-cofinality),
[normal functions and the Cantor normal form](#sec-normal-functions), and the
[sets and classes of Zermelo and Fraenkel](#sec-zfc-sets). It then goes on to
descriptive set theory, with
[continuous and Borel actions of Polish groups](#sec-actions), their orbits
and stabilisers, universal actions and the logic action of $S_\infty$ on
countable structures. It sets up [standard Borel spaces](#sec-standard-borel)
and [analytic and coanalytic sets](#sec-analytic), ranks sets by
[the Borel hierarchy](#sec-borel-hierarchy) and compares them by
[Wadge reducibility](#sec-wadge). It then turns to the orbit equivalence
relations of Polish group actions, which include most of the equivalence
relations that arise in classification problems: it collects
[the results on Polish groups and their actions](#sec-groups-and-actions) on
which these entries rely, with the Baire category methods of
[the Vaught transforms](#sec-vaught-transforms) and
[finer Polish topologies](#sec-finer-topologies), and compares
classification problems by
[Borel reducibility](#sec-borel-reducibility) and
[faithful reductions](#sec-faithful-reductions), with
[the Silver and Glimm–Effros dichotomies](#sec-dichotomies),
[selectors and transversals](#sec-selectors),
[countable Borel equivalence relations](#sec-countable-borel) and
[amenability](#sec-amenable-relations),
[the way the classes of Polish groups are reflected in their orbit equivalence relations](#sec-orbit-classes),
[hypersmooth and Borel orbit equivalence relations](#sec-borel-orbit-relations),
[equivalence relations](#sec-fsigma-pi03-relations) of the classes $F_\sigma$ and $\boldsymbol{\Pi}^0_3$,
[analytic equivalence relations](#sec-analytic-relations),
[classification by countable structures](#sec-countable-structures),
[infinitary logic](#sec-infinitary-logic),
[the Scott analysis](#sec-scott-analysis),
[generic ergodicity](#sec-generic-ergodicity),
[turbulence](#sec-turbulence) and its role in
[classification](#sec-turbulence-classification), and the
classification of [Polish metric spaces](#sec-polish-metric-spaces),
of [homeomorphisms](#sec-homeomorphisms) and of
[unitary representations](#sec-unitary-representations); it ends with
[the benchmark equivalence relations](#sec-benchmarks). Its last entries
introduce [Polish subgroups](#sec-polish-subgroups), determine
[which Borel classes they can have](#sec-complexity-classes), and do the same
for the ranges of continuous linear maps between
[Fréchet and Banach spaces](#sec-operator-ranges). Turing equivalence
and the other equivalence relations of computability theory have an entry of
[their own](#sec-computability-relations), and the $\ell^p$
equivalence relations are realised on [compact spaces](#sec-compact-realisations).
[A map of Borel reducibility](#sec-reducibility-map) draws the benchmarks together with
classification problems from algebra, dynamics and geometric group theory; the results on
quasi-isometry of finitely generated groups that it draws from two papers of
LogicArtificialis are proved in the entry on the classification of finitely generated
groups ([](#sec-fg-groups-classification)).

*03Fxx Proof theory and constructive mathematics* treats
[ordinal notations and fundamental sequences](#sec-ordinal-notations) and
[Presburger arithmetic, whose definable sets are the semilinear sets](#sec-presburger).

*03Gxx Algebraic logic* treats [Heyting algebras](#sec-heyting-algebras), the algebras of
intuitionistic propositional logic, among them the algebras of open sets of topological
spaces, and their regular elements, which form Boolean algebras. It uses Zorn's lemma
from the [entry on ordinals](#sec-ordinals).

*03Hxx Nonstandard models* treats [the hyperreal numbers](#sec-hyperreal-numbers), the
ultrapower of the real numbers on which nonstandard analysis does calculus with
infinitesimals. It relies on the entries on [ordered fields](#sec-ordered-fields) in the
area [Field theory and polynomials](#sec-about-field-theory) and on
[ultraproducts](#sec-ultraproducts-compactness).

The entries on descriptive set theory rely on the area
[Topological groups, Lie groups](#sec-about-topological-groups) for Polish
groups, and on the area [General topology](#sec-about-general-topology) for
[Polish spaces](#sec-polish-spaces). The area
[Functional analysis](#sec-about-functional-analysis) uses their analytic sets
and Borel reductions in its entry on
[the standard Borel space of separable Banach spaces](#sec-banach-descriptive).
Other areas measure their own classification problems against the benchmarks of
these entries: [finitely generated groups](#sec-fg-groups-classification)
and [countable abelian groups](#sec-abelian-classification) in
Group theory and generalizations,
[measure-preserving actions](#sec-measure-preserving-classification) and
[subshifts](#sec-subshift-conjugacy) in Dynamical systems and ergodic theory,
[separable operator algebras](#sec-operator-algebra-classification) in
Functional analysis,
[compact metrizable spaces](#sec-compact-metrizable-classification) in General topology, and
[Riemann surfaces](#sec-riemann-surfaces-classification) in Functions of a complex
variable.

**Conventions.** $\mathbb{N}=\{0,1,2,\dots\}$, and $\omega$ is the first infinite
ordinal. Ordinals are von Neumann ordinals, $\alpha=\{\beta:\beta<\alpha\}$, and
cardinals are initial ordinals; $|X|$ is the cardinality of a set $X$, and a set is
countable if it is finite or countably infinite. The axiom of choice is assumed. The
structures of model theory may be empty, and a statement that needs a nonempty
structure says so. A set of natural numbers is called enumerable when it is recursively
enumerable, and a function computable when it is total recursive. The Baire space
$\mathcal{N}=\mathbb{N}^{\mathbb{N}}$ and the Cantor space $2^{\mathbb{N}}$
carry the product of the discrete topologies. Topological groups are
Hausdorff and actions are left actions. The Borel classes are written in
boldface, $\boldsymbol{\Sigma}^0_\xi$, $\boldsymbol{\Pi}^0_\xi$,
$\boldsymbol{\Sigma}^1_1$, as in {cite}`Kechris1995`. In [](#sec-actions)
the identity of a group $G$ is $1_G$, and for a closed subgroup $H$ of $G$,
$G/H$ is the space of left cosets $gH$, as in {cite}`BeckerKechris1996`. In
[](#sec-polish-subgroups) to [](#sec-operator-ranges), whose results
come from the paper {cite}`LupiniPolishSubgroupsArXiv2026`, the conventions of
the paper apply: $\mathbb{N}=\{1,2,\dots\}$ and $\omega=\{0,1,\dots\}$.

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```
