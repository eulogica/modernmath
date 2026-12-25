(sec-sigma-finite-measures-and-atoms)=
# Sigma-finite measures and atoms

Many theorems on measures need a hypothesis which says that the space is not too large, or that sets of infinite measure are made of sets
of finite measure. The usual one is $\sigma$-finiteness. This page compares it with two weaker conditions, and shows that all of them
concern the null sets more than the values of the measure. It then studies how finely a measure divides sets. An atom is a set of positive
measure that cannot be divided into two parts of positive measure. A $\sigma$-finite measure consists of countably many atoms and a part
without atoms, and on the latter part every value between zero and the measure of a set is the measure of a subset.

This page contains, as its main results, the principle of exhaustion ({prf:ref}`thm-principle-of-exhaustion`); the equivalent forms of
$\sigma$-finiteness ({prf:ref}`thm-sigma-finite-criteria`); the decomposition of a measure into atoms and an atomless part
({prf:ref}`thm-atomic-decomposition`); Sierpiński's theorem on the values of an atomless measure
({prf:ref}`thm-values-of-atomless-measures`); and a measure on the countable ordinals for which every point has a neighbourhood of
measure zero ({prf:ref}`prop-dieudonne-measure`).

It also contains s-finite and semi-finite measures ({prf:ref}`def-s-finite-measure` and {prf:ref}`prop-s-finite-measures`);
the countability of disjoint families of sets of positive measure ({prf:ref}`lem-disjoint-positive-sets`); atoms
({prf:ref}`def-atom-of-measure` and {prf:ref}`prop-atoms-of-measures`); partitions into sets of prescribed measure
({prf:ref}`cor-atomless-partitions`); an atom that contains no point of positive measure
({prf:ref}`ex-countable-cocountable-measure`); and locally finite measures and supports ({prf:ref}`def-locally-finite-measure`
and {prf:ref}`prop-locally-finite-measures`).

**Conventions.** Measures, finite and $\sigma$-finite measures, and point masses are as on [](#sec-measures-and-extension).
The words almost everywhere are used for sets as in {prf:ref}`def-almost-everywhere`, and restrictions, images, sums, and
equivalence of measures are as on [](#sec-operations-on-measures). A set is countable if it is finite or countably infinite.

(sec-finiteness-conditions-measures)=
## Finiteness conditions

:::{prf:definition} s-finite and semi-finite measures
:label: def-s-finite-measure

Let $(X,\mathcal{A},\mu)$ be a measure space.

1. The measure $\mu$ is *s-finite* if it is the sum of a sequence of finite measures on $X$.
1. The measure $\mu$ is *semi-finite* if every measurable set $A$ with $\mu(A)=\infty$ contains a measurable set $B$ with
   $0<\mu(B)<\infty$.
:::

:::{prf:proposition} Properties of s-finite measures
:label: prop-s-finite-measures

1. Every $\sigma$-finite measure is s-finite and semi-finite.
1. The sum of a sequence of s-finite measures is s-finite. The restrictions of an s-finite measure to measurable sets and its images
   under measurable maps are s-finite.
1. Every s-finite measure is equivalent to a finite measure.
1. The measure $\infty\cdot\delta_x$ on a set with one element $x$ is s-finite but not semi-finite, and so it is not $\sigma$-finite.
   Counting measure on an uncountable set is semi-finite but not s-finite.
:::

:::{prf:proof}
(1) Let $X$ be the union of a disjoint sequence of measurable sets $X_n$ with $\mu(X_n)<\infty$. Then $\mu$ is the sum of the finite
measures $\mu|_{X_n}$. If $\mu(A)=\infty$, then $0<\mu(A\cap X_n)<\infty$ for some $n$.

(2) The first statement holds because a double sequence can be arranged in one sequence. Restrictions and images of finite measures are
finite, and the operations commute with sums by {prf:ref}`prop-sums-of-measures`(2).

(3) Let $\mu=\sum_{n\geq1}\mu_n$ with $\mu_n$ finite, and choose $a_n>0$ with $a_n\mu_n(X)\leq2^{-n}$. Then $\nu=\sum_na_n\mu_n$ is a
finite measure. A measurable set is a null set of $\mu$, or of $\nu$, if and only if it is a null set of every $\mu_n$.

(4) The first measure is the sum of the sequence $\delta_x,\delta_x,\dots$, and it has only the values $0$ and $\infty$. For counting
measure an infinite set contains a set with one element, of measure $1$. A finite measure $\nu$ equivalent to counting measure on $X$
would satisfy $\nu(\{x\})>0$ for every $x\in X$. For each $k\geq1$ there are at most $k\nu(X)$ points with $\nu(\{x\})\geq1/k$, so $X$
would be countable.
:::

:::{prf:lemma} Disjoint sets of positive measure
:label: lem-disjoint-positive-sets

Let $(X,\mathcal{A},\mu)$ be a measure space, and let $(A_i)_{i\in I}$ be a family of measurable sets with $\mu(A_i\cap A_j)=0$ for
$i\neq j$.

1. If $\mu$ is finite and $\varepsilon>0$, then there are at most $\mu(X)/\varepsilon$ indices $i$ with $\mu(A_i)\geq\varepsilon$.
1. If $\mu$ is s-finite, then $\mu(A_i)>0$ for only countably many $i$.
:::

:::{prf:proof}
(1) If $J$ is a finite set of such indices, then $|J|\varepsilon\leq\sum_{i\in J}\mu(A_i)=\mu(\bigcup_{i\in J}A_i)\leq\mu(X)$ by
{prf:ref}`prop-almost-disjoint-sets`. (2) By {prf:ref}`prop-s-finite-measures`(3) there is a finite measure $\nu$ equivalent
to $\mu$. By (1) there are finitely many $i$ with $\nu(A_i)\geq1/k$ for every $k\geq1$, and hence countably many with $\nu(A_i)>0$, that
is, with $\mu(A_i)>0$.
:::

:::{prf:theorem} Principle of exhaustion
:label: thm-principle-of-exhaustion

Let $(X,\mathcal{A},\mu)$ be a measure space with $\mu$ s-finite, and let $\mathcal{E}$ be a set of measurable subsets of $X$. There is a
countable set $\mathcal{E}_0\subseteq\mathcal{E}$ such that every member of $\mathcal{E}$ is contained almost everywhere in
$\bigcup\mathcal{E}_0$. In particular, if $\mathcal{E}$ contains the union of each of its countable subsets, then it has a member that
contains every other member almost everywhere.
:::

:::{prf:proof}
By {prf:ref}`prop-s-finite-measures`(3) we may replace $\mu$ by an equivalent finite measure, and so assume that $\mu$ is finite.
Let $s$ be the supremum of the numbers $\mu(\bigcup\mathcal{F})$ over the countable subsets $\mathcal{F}$ of $\mathcal{E}$. For every
$n\geq1$ choose a countable set $\mathcal{F}_n\subseteq\mathcal{E}$ with $\mu(\bigcup\mathcal{F}_n)>s-1/n$. The set
$\mathcal{E}_0=\bigcup_n\mathcal{F}_n$ is countable, and $\mu(\bigcup\mathcal{E}_0)=s$. If $E\in\mathcal{E}$, then
$\mathcal{E}_0\cup\{E\}$ is countable, so $\mu(E\cup\bigcup\mathcal{E}_0)\leq s$ and $\mu(E\setminus\bigcup\mathcal{E}_0)=0$.
:::

:::{prf:theorem} Equivalent forms of sigma-finiteness
:label: thm-sigma-finite-criteria

Let $(X,\mathcal{A},\mu)$ be a measure space with $\mu$ semi-finite. The following conditions are equivalent.

1. $\mu$ is $\sigma$-finite.
1. $\mu$ is s-finite.
1. $\mu$ is equivalent to a finite measure.
1. Every disjoint family of measurable sets of positive measure is countable.
1. For every set $\mathcal{E}$ of measurable sets there is a countable $\mathcal{E}_0\subseteq\mathcal{E}$ such that every member of
   $\mathcal{E}$ is contained almost everywhere in $\bigcup\mathcal{E}_0$.
:::

:::{prf:proof}
(1)$\Rightarrow$(2)$\Rightarrow$(3) by {prf:ref}`prop-s-finite-measures`(1) and (3). Conditions (4) and (5) depend only on the null
sets of $\mu$, and they hold for finite measures by {prf:ref}`lem-disjoint-positive-sets` and {prf:ref}`thm-principle-of-exhaustion`;
so (3) implies both. Since $\mu$ is semi-finite, every measurable set of positive measure contains a measurable set of positive finite
measure.

(4)$\Rightarrow$(1) By Zorn's lemma there is a maximal disjoint set $\mathcal{D}$ of measurable sets of positive finite measure. By (4) it
is countable. Its union $D$ is measurable, and $X\setminus D$ contains no measurable set of positive finite measure, because $\mathcal{D}$
is maximal. So $\mu(X\setminus D)=0$, and $X$ is the union of $X\setminus D$ and the members of $\mathcal{D}$.

(5)$\Rightarrow$(1) Apply (5) to the set $\mathcal{E}$ of all measurable sets of finite measure, and let $D=\bigcup\mathcal{E}_0$. If
$B\subseteq X\setminus D$ is measurable of finite measure, then $B$ is contained almost everywhere in $D$, so $\mu(B)=0$. Hence
$\mu(X\setminus D)=0$, and $X$ is the union of $X\setminus D$ and the members of $\mathcal{E}_0$.
:::

The hypothesis that $\mu$ is semi-finite cannot be omitted: the measure $\infty\cdot\delta_x$ satisfies (2)–(5) but not (1).

(sec-atoms-of-measures)=
## Atoms

:::{prf:definition} Atoms, atomless and purely atomic measures
:label: def-atom-of-measure

Let $(X,\mathcal{A},\mu)$ be a measure space. An *atom* of $\mu$ is a measurable set $A$ with $\mu(A)>0$ such that $\mu(B)=0$ or
$\mu(A\setminus B)=0$ for every measurable set $B\subseteq A$. The measure $\mu$ is *atomless* if it has no atoms, and *purely
atomic* if every measurable set of positive measure contains an atom.
:::

:::{prf:proposition} Properties of atoms
:label: prop-atoms-of-measures

Let $(X,\mathcal{A},\mu)$ be a measure space.

1. A measurable set $A$ with $0<\mu(A)<\infty$ is an atom if and only if $\mu(B)$ is $0$ or $\mu(A)$ for every measurable
   $B\subseteq A$. If $\mu$ is semi-finite, every atom has finite measure.
1. If $A$ is an atom and $B$ is measurable, then either $\mu(A\cap B)=0$, or $\mu(A\setminus B)=0$ and $A\cap B$ is an atom. Two atoms
   $A$ and $B$ satisfy either $\mu(A\cap B)=0$ or $A=B$ almost everywhere.
1. Suppose that $X$ is countably separated. If $A$ is an atom, then there is exactly one $x\in A$ with $\mu(\{x\})>0$, and $A=\{x\}$
   almost everywhere. So $\mu$ is atomless if and only if $\mu(\{x\})=0$ for every $x\in X$.
:::

:::{prf:proof}
(1) If $\mu(A)<\infty$, then $\mu(A\setminus B)=0$ means that $\mu(B)=\mu(A)$. Let $\mu$ be semi-finite, and let $A$ be a measurable set
with $\mu(A)=\infty$. There is a measurable $B\subseteq A$ with $0<\mu(B)<\infty$, and then $\mu(A\setminus B)=\infty$. So $A$ is not an
atom.

(2) By definition $\mu(A\cap B)=0$ or $\mu(A\setminus B)=0$. In the second case $\mu(A\cap B)=\mu(A)>0$. If $C\subseteq A\cap B$ is
measurable, then $\mu(C)=0$ or $\mu(A\setminus C)=0$, so $A\cap B$ is an atom. If $A$ and $B$ are atoms with $\mu(A\cap B)>0$, then
$\mu(A\setminus B)=0$ and $\mu(B\setminus A)=0$.

(3) The sets $\{x\}$ are measurable, because $\{x\}$ is the intersection of countably many of the separating sets and their complements.
Let $B_1,B_2,\dots$ be measurable sets that separate the points, and let $A$ be an atom. For every $n$ let $C_n$ be one of the sets $B_n$
and $X\setminus B_n$, chosen such that $\mu(A\setminus C_n)=0$; this is possible by (2). Let $C=A\cap\bigcap_nC_n$. Then
$\mu(A\setminus C)=0$, so $\mu(C)=\mu(A)>0$ and $C$ is not empty. Two different points of $C$ would be separated by some $B_n$, but they
both belong to $C_n$. So $C=\{x\}$ for some $x$. If $y\in A$ and $y\neq x$, then $\mu(\{y\})\leq\mu(A\setminus C)=0$. The last statement
follows, since a measurable set $\{x\}$ of positive measure is an atom.
:::

:::{prf:theorem} Decomposition into atoms and an atomless part
:label: thm-atomic-decomposition

Let $(X,\mathcal{A},\mu)$ be a measure space with $\mu$ s-finite. There is a countable disjoint family $(A_i)_{i\in I}$ of atoms of $\mu$
such that every atom is equal almost everywhere to exactly one $A_i$. If $D=X\setminus\bigcup_iA_i$, then $\mu|_D$ is atomless, the
restriction of $\mu$ to $\bigcup_iA_i$ is purely atomic, and

$$
\mu=\mu|_D+\sum_{i\in I}\mu|_{A_i}.
$$

In particular, if $X$ is countably separated, then $\mu=\mu|_D+\sum_{x\in P}\mu(\{x\})\delta_x$, where $P=\{x\in X:\mu(\{x\})>0\}$ is
countable, $D=X\setminus P$, and $\mu|_D(\{x\})=0$ for every $x\in X$.
:::

:::{prf:proof}
Choose one atom in each class of equality almost everywhere. By {prf:ref}`prop-atoms-of-measures`(2) any two of the chosen atoms
have an intersection of measure $0$, so there are only countably many by {prf:ref}`lem-disjoint-positive-sets`. By
{prf:ref}`prop-almost-disjoint-sets` we can remove a null set from each of them and obtain a disjoint family $(A_i)_{i\in I}$,
whose members are again atoms, in the same classes.

Let $A$ be an atom of $\mu|_D$. Then $\mu(A\cap D)>0$, and for measurable $B\subseteq A\cap D$ we have $\mu(B)=0$ or
$\mu((A\cap D)\setminus B)=0$. So $A\cap D$ is an atom of $\mu$, and it is equal almost everywhere to some $A_i$, from which it is
disjoint. This is a contradiction, since $\mu(A_i)>0$. So $\mu|_D$ is atomless. A set of positive measure for the restriction of $\mu$ to
$\bigcup_iA_i$ satisfies $\mu(B\cap A_i)>0$ for some $i$, and then $B\cap A_i$ is an atom. The formula is
{prf:ref}`prop-restrictions-of-measures`(3).

If $X$ is countably separated, then by {prf:ref}`prop-atoms-of-measures`(3) the atoms are, up to null sets, the sets $\{x\}$ with
$x\in P$, and these can be taken as the family $(A_i)$.
:::

:::{prf:theorem} Sierpiński's theorem on the values of an atomless measure
:label: thm-values-of-atomless-measures

Let $(X,\mathcal{A},\mu)$ be a measure space with $\mu$ atomless, and let $A$ be a measurable set.

1. If $\mu(A)<\infty$ and $0\leq t\leq\mu(A)$, then there is a measurable set $B\subseteq A$ with $\mu(B)=t$.
1. If $\mu(A)=\infty$ and $\mu$ is semi-finite, then the same holds for every $t\in[0,\infty]$.
:::

:::{prf:proof}
(1) We first show that every measurable set $C$ with $0<\mu(C)<\infty$ contains, for every $\varepsilon>0$, a measurable set $H$ with
$0<\mu(H)\leq\varepsilon$. As $C$ is not an atom, it is the union of two disjoint measurable sets of positive measure, and one of them has
measure at most $\mu(C)/2$. This set is not an atom either, and after finitely many such steps we obtain a set of measure at most
$\varepsilon$.

We construct disjoint measurable subsets $H_1,H_2,\dots$ of $A$ with $\sum_{i\leq n}\mu(H_i)\leq t$ for every $n$. When $H_1,\dots,H_n$
are defined, let $B_n=H_1\cup\cdots\cup H_n$, let $s_n$ be the supremum of $\mu(H)$ over the measurable sets $H\subseteq A\setminus B_n$
with $\mu(H)\leq t-\mu(B_n)$, and choose for $H_{n+1}$ such a set with $\mu(H_{n+1})\geq s_n/2$. Let $B=\bigcup_nH_n$. Then
$\mu(B)=\sum_n\mu(H_n)\leq t$, and therefore $s_n\leq2\mu(H_{n+1})$ tends to $0$. Suppose that $\mu(B)<t$. Then
$0<\mu(A\setminus B)<\infty$, so $A\setminus B$ contains a measurable set $H$ with $0<\mu(H)\leq t-\mu(B)$. For every $n$ we have
$H\subseteq A\setminus B_n$ and $\mu(H)\leq t-\mu(B_n)$, so $\mu(H)\leq s_n$. This is a contradiction. Hence $\mu(B)=t$.

(2) For $t=\infty$ take $B=A$. By (1) it remains to see that $A$ contains measurable sets of arbitrarily large finite measure. Let $s$ be
the supremum of the measures of the measurable subsets of $A$ of finite measure, and suppose that $s<\infty$. A finite union of such sets
is again such a set, so there is an increasing sequence of them whose measures tend to $s$. Its union $F$ satisfies $\mu(F)=s$. Then
$\mu(A\setminus F)=\infty$, and since $\mu$ is semi-finite there is a measurable $G\subseteq A\setminus F$ with $0<\mu(G)<\infty$. So
$s<\mu(F\cup G)<\infty$, a contradiction.
:::

:::{prf:corollary} Partitions into sets of prescribed measure
:label: cor-atomless-partitions

Let $(X,\mathcal{A},\mu)$ be a measure space with $\mu$ atomless.

1. If $A$ is a measurable set of finite measure and $t_1,t_2,\dots$ are numbers in $[0,\infty)$ with $\sum_nt_n=\mu(A)$, then $A$ is
   the union of a disjoint sequence $A_1,A_2,\dots$ of measurable sets with $\mu(A_n)=t_n$ for every $n$.
1. If $\mu$ is $\sigma$-finite and $\varepsilon>0$, then $X$ is the union of a disjoint sequence of measurable sets of measure at most
   $\varepsilon$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-values-of-atomless-measures` we can choose one after another measurable sets
$B_n\subseteq A\setminus(B_1\cup\cdots\cup B_{n-1})$ with $\mu(B_n)=t_n$, since this difference has measure
$\mu(A)-t_1-\cdots-t_{n-1}\geq t_n$. The set $N=A\setminus\bigcup_nB_n$ is a null set. Let $A_1=B_1\cup N$ and $A_n=B_n$ for $n>1$. (2)
The space $X$ is the union of a disjoint sequence of measurable sets of finite measure, and by (1) each of them is a finite disjoint union
of measurable sets of measure at most $\varepsilon$.
:::

:::{prf:example} Countable and cocountable sets
:label: ex-countable-cocountable-measure

Let $X$ be an uncountable set, and let $\mathcal{A}$ be the $\sigma$-algebra of the sets $A\subseteq X$ such that $A$ or $X\setminus A$ is
countable. Put $\mu(A)=0$ if $A$ is countable and $\mu(A)=1$ otherwise. This is a measure: a disjoint sequence in $\mathcal{A}$ has at
most one uncountable member, because two sets with countable complements intersect. We have $\mu(\{x\})=0$ for every $x\in X$, but $X$ is
an atom. So the hypothesis in {prf:ref}`prop-atoms-of-measures`(3) that $X$ is countably separated cannot be omitted, not even for
a measurable space in which all sets with one element are measurable.
:::

(sec-locally-finite-measures-and-supports)=
## Locally finite measures and supports

:::{prf:definition} Locally finite measures, and the support of a measure
:label: def-locally-finite-measure

Let $X$ be a topological space, and let $\mu$ be a measure on a $\sigma$-algebra that contains the open subsets of $X$. The measure $\mu$
is *locally finite* if every point of $X$ has an open neighbourhood of finite measure. The *support* of $\mu$ is the set of the
points $x\in X$ such that $\mu(U)>0$ for every open neighbourhood $U$ of $x$.
:::

:::{prf:proposition} Locally finite measures and supports in second countable spaces
:label: prop-locally-finite-measures

Let $X$ be a topological space, and let $\mu$ be a measure on a $\sigma$-algebra that contains the open subsets of $X$.

1. If $\mu$ is locally finite, then every compact set $K\subseteq X$ is contained in an open set of finite measure. If $X$ is weakly
   locally compact and every compact set is contained in a measurable set of finite measure, then $\mu$ is locally finite.
1. If $\mu$ is locally finite and $X$ is second countable, then $X$ is the union of a sequence of open sets of finite measure. In
   particular $\mu$ is $\sigma$-finite.
1. The support of $\mu$ is closed, and its complement is the union of all open null sets. If $X$ is second countable, the complement is
   a null set. So if moreover $\mu\neq0$, the support is not empty.
:::

:::{prf:proof}
(1) A compact set is covered by finitely many open sets of finite measure, and their union has finite measure. For the second statement, a
compact neighbourhood of a point is contained in a measurable set of finite measure, and it contains an open neighbourhood of the point.
(2) By {prf:ref}`thm-second-countable-lindelof` the cover of $X$ by the open sets of finite measure has a countable subcover. (3) A
point is not in the support if and only if it belongs to an open null set. If $X$ is second countable, the union of all open null sets is
the union of countably many of them by the same theorem.
:::

Without a countability condition a measure can be carried by a set each of whose points has a neighbourhood of measure zero. The following
example uses the closed unbounded subsets, or clubs, of the first uncountable ordinal $\omega_1$ ({prf:ref}`def-club-stationary`).

:::{prf:proposition} The Dieudonné measure on the countable ordinals
:label: prop-dieudonne-measure

Let $\mathcal{D}$ be the set of the subsets $A$ of $\omega_1$ such that $A$ or $\omega_1\setminus A$ contains a club. Put $\mu(A)=1$ if
$A$ contains a club and $\mu(A)=0$ if $\omega_1\setminus A$ contains a club.

1. $\mathcal{D}$ is a $\sigma$-algebra, and $\mu$ is a complete measure on it. A set $A\in\mathcal{D}$ has measure $1$ if and only if
   it is stationary.
1. $\mathcal{D}$ contains the Borel sets of $\omega_1$ for the order topology.
1. Every countable subset of $\omega_1$ is a null set. So $\omega_1$ is an atom, although $\mu(\{\alpha\})=0$ for every
   $\alpha<\omega_1$, and the support of $\mu$ is empty.
:::

:::{prf:proof}
The cardinal $\omega_1=\aleph_1$ is regular by {prf:ref}`thm-successor-cardinal-regular`, so it has uncountable cofinality, and the
intersection of a sequence of clubs is a club by {prf:ref}`thm-club-intersection`(1). In particular two clubs intersect, and $\mu$ is
well defined.

(1) Clearly $\omega_1\in\mathcal{D}$, and $\mathcal{D}$ is closed under complements. Let $A_1,A_2,\dots\in\mathcal{D}$ have union $A$. If
some $A_n$ contains a club, then so does $A$. Otherwise there are clubs $C_n\subseteq\omega_1\setminus A_n$, and $\omega_1\setminus A$
contains the club $\bigcap_nC_n$. So $\mathcal{D}$ is a $\sigma$-algebra. If the sets $A_n$ are disjoint, at most one of them contains a
club, and $\mu(A)=\sum_n\mu(A_n)$ in both cases. A subset of a null set is in $\mathcal{D}$ and is a null set, so $\mu$ is complete. A set
that contains a club is stationary, since two clubs intersect. A set whose complement contains a club is not.

(2) Let $F$ be a closed subset of $\omega_1$. For a nonempty $B\subseteq F$ with $\sup B<\omega_1$ the ordinal $\sup B$ is in $B$ or is a
limit of points of $B$, so it is in $F$. Hence $F$ is a club if it is unbounded. If $F$ is bounded by $\alpha<\omega_1$, its complement
contains the club $\{\beta:\alpha<\beta<\omega_1\}$. So $\mathcal{D}$ contains the closed sets, and with them the Borel sets.

(3) A countable set $B$ of countable ordinals is bounded in $\omega_1$, so its complement contains a club, as in (2). The set $\omega_1$
is an atom because the values of $\mu$ are $0$ and $1$ and $\mu(\omega_1)=1$. Every $\alpha<\omega_1$ has the open neighbourhood
$\{\beta:\beta<\alpha+1\}$, which is countable, and so a null set.
:::

% history

Sierpiński proved in 1922 that a function of sets in a Euclidean space which is additive, and which tends to zero with the diameter of the
set, takes on the subsets of a bounded set all values between two of its values (p. 241 of {cite}`Sierpinski1922`). He deduced that the values
of a countably additive function with this continuity property form a closed interval (p. 246 of {cite}`Sierpinski1922`). The general form for
atomless measures, with a proof by exhaustion, is the one in Fremlin's treatise (215D of {cite}`Fremlin2003`), where it is called the
intermediate value theorem.

Kallenberg writes that the usefulness of s-finite measures was recognised by Sharpe in 1988 and Getoor in 1990
(p. 855 of {cite}`Kallenberg2021`). The measure of {prf:ref}`prop-dieudonne-measure` is known as the Dieudonné measure, after Jean
Dieudonné. Cohn gives it as an example of a Borel measure on a locally compact space that is not regular (Exercise 7.2.7 of {cite}`Cohn2013`).

The first two parts of the page follow Fremlin's treatise {cite:p}`Fremlin2003`, which studies many more conditions of this kind, together
with a problem in the book of Billingsley {cite:p}`Billingsley1995`. The decomposition in {prf:ref}`thm-atomic-decomposition` is an
exercise there, for a wider class of semi-finite measures. The definition of the support is that of Kallenberg, who proves that its
complement is a null set in separable complete metric spaces (p. 20 and Lemma 1.19 of {cite}`Kallenberg2021`). A locally finite measure is
there a measure that is finite on a given class of bounded sets; in this page the topology takes the place of such a class.

% formalisation-note

The formalisation links on this page point to Mathlib. The files are in the directory `Mathlib/MeasureTheory`: s-finite and
$\sigma$-finite measures are in `Measure/Typeclasses/SFinite.lean`, and locally finite measures in
`Measure/Typeclasses/Finite.lean` (both by Johannes Hölzl and Mario Carneiro); atoms are in
`Measure/Typeclasses/NoAtoms.lean` (by Leo Diedering), supports in `Measure/Support.lean` (by Jon Bannon and Jireh
Loreaux), and the Dieudonné measure in `Constructions/Dieudonne.lean` (by Violeta Hernández Palacios). Mathlib defines an atom
as a measurable set of positive measure whose measurable subsets have measure zero or the measure of the whole set. By
{prf:ref}`prop-atoms-of-measures`(1) the two definitions agree for sets of finite measure, and so for semi-finite measures.
