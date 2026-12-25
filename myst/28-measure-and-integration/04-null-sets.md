(sec-null-sets)=
# Null sets and the metric space of measurable sets

In measure theory sets of measure zero are disregarded: a statement about the points of a measure space is as good as true if it holds
outside a null set, and two sets, or two functions, that differ only on a null set are treated as equal. This page sets up this way of
speaking. It shows that an arbitrary set can be replaced by a measurable one that is as small as possible up to null sets, and then takes
the measure of the difference of two sets as a distance. The measurable sets of finite measure form in this way a complete metric space,
in which the sets of any generating semiring are dense.

This page contains, as its main results, the existence of measurable hulls, with the continuity from below of the outer measure
({prf:ref}`thm-measurable-hulls`); the Borel–Cantelli lemma for an arbitrary measure ({prf:ref}`lem-finite-membership`); the
completeness of the metric space of measurable sets ({prf:ref}`thm-metric-of-measurable-sets`); and the approximation of measurable
sets by the sets of a generating semiring ({prf:ref}`thm-approximation-by-generators`).

It also contains negligible sets and statements that hold almost everywhere ({prf:ref}`def-almost-everywhere` and
{prf:ref}`prop-negligible-sets`); sets that are disjoint up to null sets ({prf:ref}`prop-almost-disjoint-sets`); maps that
are measurable for the completion ({prf:ref}`prop-almost-everywhere-equal-maps`); and separable measures, with a criterion and an
example of a measure that is not separable ({prf:ref}`def-separable-measure` and
{prf:ref}`prop-separable-measure-criterion`).

**Conventions.** Measures, null sets, outer measures, and the completion $\overline{\mu}$ of a measure $\mu$, which is defined on
the $\sigma$-algebra $\mathcal{A}_\mu$, are as on [](#sec-measures-and-extension). A null set is measurable by definition. The
symmetric difference of two sets is $A\mathbin{\triangle}B=(A\setminus B)\cup(B\setminus A)$. Throughout, $(X,\mathcal{A},\mu)$ is a
measure space, and a subset of $X$ is measurable if it is in $\mathcal{A}$.

:::{prf:definition} Negligible sets, and almost everywhere
:label: def-almost-everywhere

Let $(X,\mathcal{A},\mu)$ be a measure space. A subset of $X$ is *negligible* for $\mu$ if it is contained in a null set. A statement
about points $x\in X$ holds *almost everywhere*, or for *almost every* $x$, if the set of the points for which it fails is
negligible. For subsets $A$ and $B$ of $X$ we say that $A\subseteq B$ almost everywhere if $A\setminus B$ is negligible, and that $A=B$
almost everywhere if $A\mathbin{\triangle}B$ is negligible. Two maps $f$ and $g$ on $X$ are equal almost everywhere if $f(x)=g(x)$ for
almost every $x$. The *outer measure* of an arbitrary set $E\subseteq X$ is

$$
\mu^*(E)=\inf\{\mu(A):A\in\mathcal{A},\ E\subseteq A\}.
$$
:::

The function $\mu^*$ is the outer measure of {prf:ref}`prop-outer-measure-covers` for $\rho=\mu$, because the union of a sequence
$A_1,A_2,\dots$ of measurable sets that covers $E$ is a measurable set that contains $E$, of measure at most $\sum_n\mu(A_n)$. In
particular $\mu^*$ is monotone and countably subadditive, and $\mu^*(A)=\mu(A)$ if $A$ is measurable.

:::{prf:proposition} Rules for negligible sets
:label: prop-negligible-sets

Let $(X,\mathcal{A},\mu)$ be a measure space.

1. A subset of a negligible set and the union of a sequence of negligible sets are negligible. So if each of countably many statements
   holds almost everywhere, then almost every point satisfies all of them.
1. A set $E\subseteq X$ is negligible if and only if $\mu^*(E)=0$.
1. If $E\subseteq F$ almost everywhere, then $\mu^*(E)\leq\mu^*(F)$. If $E=F$ almost everywhere, then $\mu^*(E)=\mu^*(F)$.
1. Equality almost everywhere is an equivalence relation on the subsets of $X$. If $E_n=F_n$ almost everywhere for $n\geq1$, then
   $X\setminus E_1=X\setminus F_1$, $\bigcup_nE_n=\bigcup_nF_n$, and $\bigcap_nE_n=\bigcap_nF_n$ almost everywhere.
1. A set $E\subseteq X$ is in $\mathcal{A}_\mu$ if and only if $E$ is equal almost everywhere to a measurable set, and then
   $\overline{\mu}(E)=\mu^*(E)$.
:::

:::{prf:proof}
(1) A union of a sequence of null sets is a null set by {prf:ref}`prop-measure-properties`(3). (2) If $\mu^*(E)=0$, there are
measurable sets $A_n\supseteq E$ with $\mu(A_n)<1/n$, and $E$ is contained in the null set $\bigcap_nA_n$. The converse is clear. (3) The
first statement follows from $\mu^*(E)\leq\mu^*(F)+\mu^*(E\setminus F)=\mu^*(F)$, and the second from the first.

(4) For the first statement note that $E\mathbin{\triangle}G\subseteq(E\mathbin{\triangle}F)\cup(F\mathbin{\triangle}G)$. The symmetric
difference of the two sets in each of the three equalities is contained in the union of the sets $E_n\mathbin{\triangle}F_n$, which is
negligible by (1).

(5) If $A\subseteq E\subseteq F$ with $A$ and $F$ measurable and $\mu(F\setminus A)=0$, then $E=A$ almost everywhere, and
$\overline{\mu}(E)=\mu(A)=\mu^*(E)$ by (3). Conversely, let $A$ be measurable and let $E\mathbin{\triangle}A$ be contained in the null set
$N$. Then $A\setminus N\subseteq E\subseteq A\cup N$ and the difference of these measurable sets is contained in $N$, so
$E\in\mathcal{A}_\mu$.
:::

:::{prf:theorem} Measurable hulls
:label: thm-measurable-hulls

Let $(X,\mathcal{A},\mu)$ be a measure space and $E\subseteq X$. A *measurable hull* of $E$ is a measurable set $H\supseteq E$ such
that $\mu(H\cap A)=\mu^*(E\cap A)$ for every $A\in\mathcal{A}$.

1. There is a measurable set $H\supseteq E$ with $\mu(H)=\mu^*(E)$. If $\mu^*(E)<\infty$, every such $H$ is a measurable hull of $E$.
1. If $\mu$ is $\sigma$-finite, every subset of $X$ has a measurable hull.
1. If $H$ is a measurable hull of $E$ and $F\supseteq E$ is measurable, then $H\subseteq F$ almost everywhere. So any two measurable
   hulls of $E$ are equal almost everywhere.
1. If $E_1\subseteq E_2\subseteq\cdots$ are arbitrary subsets of $X$, then $\mu^*(\bigcup_nE_n)=\lim_n\mu^*(E_n)$.
:::

:::{prf:proof}
(1) If $\mu^*(E)=\infty$, take $H=X$. Otherwise there are measurable sets $A_n\supseteq E$ with $\mu(A_n)<\mu^*(E)+1/n$, and
$H=\bigcap_nA_n$ has the required property. Let $\mu(H)=\mu^*(E)<\infty$ and $A\in\mathcal{A}$. Then $\mu^*(E\cap A)\leq\mu(H\cap A)$ and
$\mu^*(E\setminus A)\leq\mu(H\setminus A)$, while

$$
\mu(H\cap A)+\mu(H\setminus A)=\mu(H)=\mu^*(E)\leq\mu^*(E\cap A)+\mu^*(E\setminus A).
$$

All the terms are finite, so both inequalities are equalities.

(2) Let $X$ be the union of a disjoint sequence of measurable sets $X_n$ of finite measure. By (1) there is a measurable hull $H_n$ of
$E\cap X_n$, and we may replace it by $H_n\cap X_n$, which is again a hull. Let $H=\bigcup_nH_n$ and $A\in\mathcal{A}$. For every
measurable $B\supseteq E\cap A$,

$$
\mu(B)=\sum_n\mu(B\cap X_n)\geq\sum_n\mu^*(E\cap X_n\cap A)=\sum_n\mu(H_n\cap A)=\mu(H\cap A).
$$

So $\mu^*(E\cap A)\geq\mu(H\cap A)$, and the opposite inequality holds because $E\subseteq H$.

(3) $\mu(H\setminus F)=\mu^*(E\setminus F)=0$.

(4) By (1) there are measurable sets $H_n\supseteq E_n$ with $\mu(H_n)=\mu^*(E_n)$. The sets $G_n=\bigcap_{k\geq n}H_k$ are measurable and
increasing, and $E_n\subseteq G_n\subseteq H_n$, so $\mu(G_n)=\mu^*(E_n)$. Hence
$\mu^*(\bigcup_nE_n)\leq\mu(\bigcup_nG_n)=\lim_n\mu(G_n)=\lim_n\mu^*(E_n)$. The opposite inequality is clear.
:::

:::{prf:proposition} Almost disjoint sets
:label: prop-almost-disjoint-sets

Let $(A_i)_{i\in I}$ be a countable family of measurable subsets of a measure space $(X,\mathcal{A},\mu)$ such that $\mu(A_i\cap A_j)=0$
for $i\neq j$. Then there are null sets $N_i\subseteq A_i$ such that the sets $A_i\setminus N_i$ are disjoint. In particular
$\mu(\bigcup_iA_i)=\sum_i\mu(A_i)$.
:::

:::{prf:proof}
Let $N_i=\bigcup_{j\neq i}(A_i\cap A_j)$, a countable union of null sets. A point of $A_i\cap A_j$ with $i\neq j$ is in $N_i$, so the sets
$A_i\setminus N_i$ are disjoint. The set $\bigcup_iA_i$ is the union of $\bigcup_i(A_i\setminus N_i)$ and the null set $\bigcup_iN_i$, so
its measure is $\sum_i\mu(A_i\setminus N_i)=\sum_i\mu(A_i)$.
:::

:::{prf:proposition} Maps that are measurable for the completion
:label: prop-almost-everywhere-equal-maps

Let $(X,\mathcal{A},\mu)$ be a measure space, $Y$ a measurable space whose $\sigma$-algebra is countably generated, and $f\colon X\to Y$ a
map. Then $f$ is measurable from $(X,\mathcal{A}_\mu)$ to $Y$ if and only if there is a measurable map $g\colon(X,\mathcal{A})\to Y$ that
is equal to $f$ almost everywhere.
:::

:::{prf:proof}
If $f=g$ almost everywhere with $g$ measurable, then $f^{-1}(B)=g^{-1}(B)$ almost everywhere for every measurable $B\subseteq Y$, so
$f^{-1}(B)\in\mathcal{A}_\mu$ by {prf:ref}`prop-negligible-sets`(5). Conversely, let $f$ be measurable for $\mathcal{A}_\mu$, and
let $B_1,B_2,\dots$ generate the $\sigma$-algebra of $Y$. We may assume that $X$, and hence $Y$, is not empty. By the same proposition
there are sets $A_n\in\mathcal{A}$ and a null set $N$ such that $N$ contains all the sets $f^{-1}(B_n)\mathbin{\triangle}A_n$. Let $g$ be
equal to $f$ on $X\setminus N$, and to a fixed point $y_0$ of $Y$ on $N$. Then $g^{-1}(B_n)$ is $A_n\setminus N$ or
$(A_n\setminus N)\cup N$, according to whether $y_0\in B_n$. So $g$ is measurable by {prf:ref}`prop-measurable-maps`(2).
:::

:::{prf:lemma} Borel–Cantelli lemma for measures
:label: lem-finite-membership

Let $A_1,A_2,\dots$ be measurable subsets of a measure space $(X,\mathcal{A},\mu)$ with $\sum_n\mu(A_n)<\infty$. Then almost every point
of $X$ belongs to only finitely many of the sets $A_n$.
:::

:::{prf:proof}
The set of the points that belong to infinitely many of the sets $A_n$ is $\bigcap_{m\geq1}\bigcup_{n\geq m}A_n$. For every $m$ its
measure is at most $\mu(\bigcup_{n\geq m}A_n)\leq\sum_{n\geq m}\mu(A_n)$, which tends to $0$ as $m$ grows.
:::

For probability measures this is the first half of the Borel–Cantelli lemma; the second half needs independence
({prf:ref}`thm-borel-cantelli`).

:::{prf:theorem} The metric space of measurable sets
:label: thm-metric-of-measurable-sets

Let $(X,\mathcal{A},\mu)$ be a measure space, and let $\mathcal{A}_f$ be the set of the measurable sets of finite measure. For
$A,B\in\mathcal{A}_f$ let

$$
d_\mu(A,B)=\mu(A\mathbin{\triangle}B).
$$

1. $d_\mu$ is a pseudometric on $\mathcal{A}_f$, and $d_\mu(A,B)=0$ if and only if $A=B$ almost everywhere. So $d_\mu$ is a metric on
   the set of the classes of equality almost everywhere in $\mathcal{A}_f$.
1. $|\mu(A)-\mu(B)|\leq d_\mu(A,B)$ for all $A,B\in\mathcal{A}_f$. If $A',B'\in\mathcal{A}_f$ as well, then $d_\mu(A\cup B,A'\cup B')$,
   $d_\mu(A\cap B,A'\cap B')$, and $d_\mu(A\setminus B,A'\setminus B')$ are at most $d_\mu(A,A')+d_\mu(B,B')$.
1. $\mathcal{A}_f$ is complete for $d_\mu$: every Cauchy sequence converges.
:::

:::{prf:proof}
(1) The triangle inequality follows from $A\mathbin{\triangle}C\subseteq(A\mathbin{\triangle}B)\cup(B\mathbin{\triangle}C)$, and the rest
is clear.

(2) As $A\subseteq B\cup(A\mathbin{\triangle}B)$, we have $\mu(A)\leq\mu(B)+d_\mu(A,B)$, and the first inequality follows by symmetry. In
each of the three other cases the symmetric difference of the two sets is contained in
$(A\mathbin{\triangle}A')\cup(B\mathbin{\triangle}B')$.

(3) A Cauchy sequence converges if it has a convergent subsequence, so let $(A_n)$ be a sequence in $\mathcal{A}_f$ with
$\mu(A_n\mathbin{\triangle}A_{n+1})\leq2^{-n}$ for every $n$. Let $A=\bigcap_{m\geq1}\bigcup_{n\geq m}A_n$. If
$x\in A_n\mathbin{\triangle}A$, then $x\in A_k\mathbin{\triangle}A_{k+1}$ for some $k\geq n$: otherwise $x$ would belong to all the sets
$A_k$ with $k\geq n$ or to none of them, and to $A$ accordingly. So $\mu(A_n\mathbin{\triangle}A)\leq\sum_{k\geq n}2^{-k}=2^{1-n}$. In
particular $\mu(A)\leq\mu(A_1)+1<\infty$, and $(A_n)$ converges to $A$.
:::

:::{prf:theorem} Approximation by the sets of a generating semiring
:label: thm-approximation-by-generators

Let $(X,\mathcal{A},\mu)$ be a measure space, and let $\mathcal{S}$ be a semiring of sets with $\sigma(\mathcal{S})=\mathcal{A}$ such that
$X$ is the union of a sequence of members of $\mathcal{S}$ of finite measure. Then for every measurable set $A$ with $\mu(A)<\infty$ and
every $\varepsilon>0$ there is a finite disjoint family $S_1,\dots,S_n$ in $\mathcal{S}$ whose union $B$ satisfies
$\mu(A\mathbin{\triangle}B)<\varepsilon$. In particular, if $\mu$ is finite and $\mathcal{A}$ is generated by an algebra $\mathcal{R}$ of
sets, then every measurable set $A$ can be approximated by sets $B\in\mathcal{R}$ in this way.
:::

:::{prf:proof}
The restriction of $\mu$ to $\mathcal{S}$ is countably additive. By {prf:ref}`thm-measure-extension` the outer measure that it defines
by coverings restricts to a measure on $\mathcal{A}$, and this measure is $\mu$ by {prf:ref}`thm-uniqueness-of-measures`, since
$\mathcal{S}$ is a $\pi$-system and $X$ is a countable union of members of $\mathcal{S}$ of finite measure. So there are
$T_1,T_2,\dots\in\mathcal{S}$ with

$$
A\subseteq\bigcup_kT_k\qquad\text{and}\qquad\sum_k\mu(T_k)<\mu(A)+\varepsilon/2 .
$$

Choose $m$ with $\sum_{k>m}\mu(T_k)<\varepsilon/2$, and let $B=T_1\cup\cdots\cup T_m$. Then $A\setminus B$ is contained in
$\bigcup_{k>m}T_k$, so $\mu(A\setminus B)<\varepsilon/2$, and $\mu(B\setminus A)\leq\mu(\bigcup_kT_k)-\mu(A)<\varepsilon/2$. The set $B$
is the union of a finite disjoint family in $\mathcal{S}$ by {prf:ref}`prop-generated-ring`(2). For the last statement take
$\mathcal{S}=\mathcal{R}$, which contains $X$.
:::

:::{prf:definition} Separable measures
:label: def-separable-measure

A measure $\mu$ is *separable* if the space $\mathcal{A}_f$ of its measurable sets of finite measure, with the pseudometric $d_\mu$,
has a countable dense subset.
:::

:::{prf:proposition} A criterion for separability
:label: prop-separable-measure-criterion

1. A $\sigma$-finite measure on a countably generated $\sigma$-algebra is separable.
1. Counting measure on the Borel subsets of $\mathbb{R}$ is not separable, although the $\sigma$-algebra is countably generated.
:::

:::{prf:proof}
(1) Let $\mathcal{A}$ be generated by a countable set $\mathcal{C}$, to which we may add the terms of a sequence of measurable sets of
finite measure with union $X$. The algebra $\mathcal{R}$ generated by $\mathcal{C}$, which consists of the finite unions of finite
intersections of members of $\mathcal{C}$ and their complements, is countable. Let $\mathcal{S}$ be the set of the members of
$\mathcal{R}$ of finite measure. It is a ring, hence a semiring, and $X$ is a countable union of members of $\mathcal{S}$. Every member of
$\mathcal{R}$ is a countable union of members of $\mathcal{S}$, so $\sigma(\mathcal{S})=\mathcal{A}$. By
{prf:ref}`thm-approximation-by-generators` the countable set $\mathcal{S}$ is dense in $\mathcal{A}_f$.

(2) The Borel subsets of $\mathbb{R}$ are generated by the intervals $(a,b)$ with rational endpoints. The distance of two different sets
with one element is $2$. So a dense subset of $\mathcal{A}_f$ has a member at distance less than $1$ from $\{x\}$ for every
$x\in\mathbb{R}$, and these members are different for different $x$. Hence no dense subset is countable.
:::

% history

Nikodym defined the distance of two sets as the measure of their symmetric difference in the memoir of 1930 in which he proved the theorem
on densities that bears his name. He was looking for an analogue of ordinary continuity for the property that the integral over a set
tends to zero with the measure of the set: with this distance the measurable sets form a metric space, and the property says that the
integral is a continuous function on it (p. 133 of {cite}`Nikodym1930`). He verified the axioms, showed that the distance depends only on the
classes of sets that differ by null sets, and proved that the space is complete (pp. 137–140 of {cite}`Nikodym1930`). His measures are finite;
the proof of {prf:ref}`thm-metric-of-measurable-sets`(3) is the same in general.

The first half of the Borel–Cantelli lemma was proved for independent events by Borel, and Cantelli noticed that independence is not
needed (p. 855 of {cite}`Kallenberg2021`); see also [](#sec-probability-spaces-and-independence).

The text follows the books of Cohn {cite:p}`Cohn2013` and Billingsley {cite:p}`Billingsley1995`, and for the measurable hulls the treatise of
Fremlin, where they are called measurable envelopes {cite:p}`Fremlin2003`. In Cohn's book the criterion for separability is a statement about
the spaces $L^p$, and the present one is a step of its proof. Kallenberg states {prf:ref}`prop-almost-everywhere-equal-maps` for
maps into Borel spaces; the proof given here uses only countably many generators.

% formalisation-note

The formalisation links on this page point to Mathlib. The filter of the sets with negligible complement is in
`Mathlib/MeasureTheory/OuterMeasure/AE.lean` (by Mario Carneiro and Yury Kudryashov), and the Borel–Cantelli lemma is in
`Mathlib/MeasureTheory/OuterMeasure/BorelCantelli.lean` (by Markus Himmel and Yury Kudryashov). Measurable hulls are in
`Mathlib/MeasureTheory/Measure/MeasureSpaceDef.lean` (by Johannes Hölzl and Mario Carneiro), and sets that are measurable up to
null sets are in `Mathlib/MeasureTheory/Measure/NullMeasurable.lean` (by Johannes Hölzl, Mario Carneiro, and Yury Kudryashov).
The metric on the measurable sets is in `Mathlib/MeasureTheory/Measure/MeasuredSets.lean` (by Sébastien Gouëzel), and separable
measures are in `Mathlib/MeasureTheory/Measure/SeparableMeasure.lean` (by Etienne Marion). In Mathlib a measure is defined on
all subsets of the space, with the values of the outer measure $\mu^*$.
