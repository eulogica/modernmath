---
description: "Mathematical logic: model theory, computability, ordinals and cardinals, and descriptive set theory, with classification by Borel reducibility."
---

(sec-about-mathematical-logic)=
# Mathematical logic and foundations

This area of [ModernMath](#sec-modernmath) is the area 03-XX of MSC2020, the
Mathematics Subject Classification. Its pages are grouped by the sub-areas of
MSC2020 that hold their primary codes. Each sub-area below links to its page in the
[tree of ModernMath](https://modernmath.com/msc/03-XX/), with its subjects and the
pages in it. Permanent tags assigned in this area begin with 9; items that already
had a tag keep it.

* [03Axx Philosophical aspects of logic and foundations](https://modernmath.com/msc/03Axx/):
  the philosophical and critical aspects of logic and foundations, and logic in the
  philosophy of science.
* [03Bxx General logic](https://modernmath.com/msc/03Bxx/): classical and nonclassical
  logics (modal, many-valued, intuitionistic, and others), type theory, the lambda
  calculus, and the decidability of theories.
* [03Cxx Model theory](https://modernmath.com/msc/03Cxx/): first-order structures and
  formulas, ultraproducts and the compactness theorem, elementary substructures,
  definable sets, types, categorical theories, Fraïssé limits, projective Fraïssé limits, and algebraically closed
  fields.
* [03Dxx Computability and recursion theory](https://modernmath.com/msc/03Dxx/):
  automata and formal languages, primitive recursive and partial recursive functions,
  Turing machines, enumerable sets, the Turing degrees, and Diophantine sets.
* [03Exx Set theory](https://modernmath.com/msc/03Exx/): ordinals, cardinals, and
  Zermelo–Fraenkel set theory; forcing notions with their generic filters, chain conditions, names, and
  Boolean completions, Boolean-valued models, and the $\Delta$-system lemma; and descriptive set theory: actions of Polish groups, standard Borel
  spaces and the Borel hierarchy, the classification of equivalence relations by Borel
  reducibility, and ideals on the natural numbers.
* [03Fxx Proof theory and constructive mathematics](https://modernmath.com/msc/03Fxx/):
  ordinal notations and fundamental sequences, and Presburger arithmetic.
* [03Gxx Algebraic logic](https://modernmath.com/msc/03Gxx/): Heyting algebras, the
  algebras of intuitionistic propositional logic, among them the algebras of open sets of
  topological spaces, and their regular elements, which form Boolean algebras.
* [03Hxx Nonstandard models](https://modernmath.com/msc/03Hxx/): the hyperreal numbers, the
  ultrapower of the real numbers on which nonstandard analysis does calculus with
  infinitesimals.

The pages on descriptive set theory rely on the areas
[Topological groups, Lie groups](#sec-about-topological-groups) and
[General topology](#sec-about-general-topology), and other areas measure their own
classification problems against [the benchmark equivalence relations](#sec-benchmarks).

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
$\boldsymbol{\Sigma}^1_1$. In [](#sec-actions)
the identity of a group $G$ is $1_G$, and for a closed subgroup $H$ of $G$,
$G/H$ is the space of left cosets $gH$. In
[](#sec-polish-subgroups) to [](#sec-operator-ranges) other conventions apply: $\mathbb{N}=\{1,2,\dots\}$ and $\omega=\{0,1,\dots\}$.

[](#sec-borel-upper-bounds) asks whether all $F_\sigma$ equivalence relations have a common Borel upper bound. [](#sec-reductions-on-conull-sets) asks what changes if one can discard null sets. Two sources of examples are shifts on a quadrant ([](#sec-quadrant-shifts)) and actions of solvable groups ([](#sec-hyperfinite-solvable-actions)). Other pages treat graphings ([](#sec-borel-graphings)), cones of degrees ([](#sec-splitting-game)) and countable families of analytic sets ([](#sec-analytic-generators)).

```{toctree}
:maxdepth: 1
:glob:

[0-9]*
```

% history

In model theory, Löwenheim showed in 1915 that a first-order sentence with a model has a
countable model {cite:p}`Loewenheim1915`, and Skolem extended this to countable sets of
sentences in 1920 {cite:p}`Skolem1920`. Gödel proved the completeness theorem in 1930, and with
it the compactness theorem for countable sets of sentences {cite:p}`Goedel1930`; Mal'cev treated
sets of any cardinality in 1936 {cite:p}`Malcev1936`. Tarski defined truth in formal languages
(Definition 23, p. 313 of {cite}`Tarski1935`), and the paper with Vaught of 1957 gave the definitions for arbitrary
structures {cite:p}`TarskiVaught1957`. Morley proved in 1965 that a theory in a countable
language which is categorical in one uncountable cardinal is categorical in all of them
{cite:p}`Morley1965`.

In 1936 Church proposed to identify the effectively calculable functions with the recursive ones
{cite:p}`Church1936`, and Turing described the machines that bear Turing's name
{cite:p}`Turing1936`. Post made the enumerable sets and their reducibilities a subject of their
own in 1944 {cite:p}`Post1944`. Hilbert's tenth problem was settled in 1970, when Matiyasevich
completed the work of Davis, Putnam, and Robinson {cite:p}`Matiyasevich1970`.

Set theory began with Cantor, who proved in 1874 that the real numbers cannot be enumerated
{cite:p}`Cantor1874` and introduced the transfinite ordinals in 1883 {cite:p}`Cantor1883`.
Zermelo derived the well-ordering of every set from the axiom of choice in 1904
{cite:p}`Zermelo1904` and gave the first system of axioms in 1908 {cite:p}`Zermelo1908`. Cohen
introduced forcing in 1963 to prove that the continuum hypothesis does not follow from the axioms
{cite:p}`Cohen1963`.
Descriptive set theory grew out of Lebesgue's memoir of 1905 on the Borel sets
{cite:p}`Lebesgue1905`, in which Souslin found an error that led to the analytic sets
{cite:p}`Souslin1917`. Borel reducibility of equivalence relations was introduced at the end of
the 1980s by Friedman and Stanley {cite:p}`FriedmanStanley1989` and by Harrington, Kechris, and
Louveau {cite:p}`HKL1990`. The book of Becker and Kechris {cite:p}`BeckerKechris1996` develops
the theory for the actions of Polish groups, and that of Hjorth the theory of turbulence
{cite:p}`Hjorth2000`.

In proof theory, Gentzen proved the consistency of arithmetic in 1936 by an induction up to the
ordinal $\varepsilon_0$ {cite:p}`Gentzen1936`. Presburger had shown a few years before that the
arithmetic of addition alone is complete and decidable ({cite}`Presburger1930`;
pp. 67–68 of {cite}`Haase2018`). The algebras of
intuitionistic logic are named after Heyting, whose formal system dates from 1930
{cite:p}`Heyting1930`, and the hyperreal numbers became the basis of nonstandard analysis in the
work of Robinson from 1961 {cite:p}`Robinson1961`.

The notation for the Borel classes is that of Kechris's book {cite:p}`Kechris1995`, and the
notation of [](#sec-actions) that of Becker and Kechris {cite:p}`BeckerKechris1996`.
[](#sec-polish-subgroups) to [](#sec-operator-ranges) keep the conventions of the preprint of
Lupini from which most of their results come {cite:p}`LupiniPolishSubgroupsArXiv2026`; the
preprint has not been refereed. The Histories of the single pages give the details.
