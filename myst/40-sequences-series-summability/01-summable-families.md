(sec-summable-families)=
# Summable families

A family of elements of a commutative monoid with a topology is summable if its finite partial sums converge when the finite sets of indices grow. The limit is the sum of the family. No order of the indices is involved, so for a sequence this condition is stronger than the convergence of the series.

For example, the family of the numbers $2^{-n-1}$ with $n\in\mathbb{N}$ has the sum $1$, because its sum over a finite set of indices that contains $0,\ldots,N-1$ lies between $1-2^{-N}$ and $1$. The series $1-\frac12+\frac13-\frac14+\cdots$ converges by {prf:ref}`thm-alternating-series`, but the family of its terms is not summable. The terms $\frac1{2k+1}$ of the series have unbounded finite sums, even if finitely many of them are omitted, because $\frac1{2k+1}\geq\frac12\cdot\frac1{k+1}$ and the harmonic series diverges ({prf:ref}`thm-harmonic-series`), and this contradicts condition (3) of {prf:ref}`thm-cauchy-criterion-sum`.

This page contains

* the definitions of a family that has a sum ({prf:ref}`def-has-sum`), of summable families ({prf:ref}`def-summable`), and of the sum of a summable family in a Hausdorff space ({prf:ref}`def-tsum`);
* the sum of a family with only finitely many nonzero members ({prf:ref}`prop-finite-family-summable`), and the sum of two families ({prf:ref}`prop-sum-of-summable`);
* the convergence of the series whose terms form a summable family ({prf:ref}`prop-summable-series`);
* families of nonnegative real numbers, which are summable if and only if their finite partial sums are bounded ({prf:ref}`lem-nonnegative-families`);
* Cauchy's criterion for families in complete commutative topological groups ({prf:ref}`thm-cauchy-criterion-sum`), and the fact that the members of a summable family tend to $0$ ({prf:ref}`prop-summable-tendsto-zero`).

The sum of a family is a limit along a directed set, a notion defined on [](#sec-filter-convergence). For the terms of a series in a Banach space, summability is the unconditional convergence of {prf:ref}`def-unconditional-convergence`. Monoids and groups are commutative on this page and are written additively, and the empty sum is $0$. The finite subsets of a set $I$ are ordered by inclusion. Two of them are contained in their union, so sums over finite subsets of $I$ form a net, and limits of this net are limits along the filter of sections ({prf:ref}`def-filter-convergence`).

:::{prf:definition} Families with a sum
:label: def-has-sum

Let $M$ be a commutative monoid with a topology, and let $f$ be a family of elements of $M$ indexed by a set $I$. The family $f$ *has the sum* $a\in M$ if the net of the finite sums $\sum_{i\in G}f(i)$, where $G$ runs through the finite subsets of $I$, converges to $a$. This means that for every neighbourhood $U$ of $a$ there is a finite set $F\subseteq I$ such that $\sum_{i\in G}f(i)\in U$ for every finite set $G$ with $F\subseteq G\subseteq I$.
:::

The addition of $M$ is not assumed to be continuous.

:::{prf:definition} Summable families
:label: def-summable

Let $M$ be a commutative monoid with a topology. A family of elements of $M$ is *summable* if it has a sum in $M$.
:::

:::{prf:definition} Sum of a summable family
:label: def-tsum

Let $M$ be a commutative monoid with a Hausdorff topology, and let $f$ be a summable family in $M$ indexed by $I$. By {prf:ref}`thm-hausdorff-criteria` a net in a Hausdorff space has at most one limit, so $f$ has exactly one sum. It is called *the sum* of $f$ and is written $\sum_{i\in I}f(i)$.
:::

:::{prf:proposition} Families with finitely many nonzero members
:label: prop-finite-family-summable

Let $M$ be a commutative monoid with a topology, let $f$ be a family in $M$ indexed by $I$, and let $s\subseteq I$ be a finite set such that $f(i)=0$ for every $i\in I\setminus s$. Then $f$ has the sum $\sum_{i\in s}f(i)$. In particular, every family with a finite index set is summable, and if $M$ is a Hausdorff space, its sum is the usual finite sum.
:::

:::{prf:proof}
If $G$ is a finite set with $s\subseteq G\subseteq I$, then $\sum_{i\in G}f(i)=\sum_{i\in s}f(i)$. So the net of the finite sums is constant from $s$ on.
:::

:::{prf:proposition} Sum of two families
:label: prop-sum-of-summable

Let $M$ be a commutative monoid with a topology for which the addition $M\times M\to M$ is continuous. If the families $f$ and $g$ in $M$ have the same index set and have the sums $a$ and $b$, then $f+g$ has the sum $a+b$. So $f+g$ is summable if $f$ and $g$ are summable, and if $M$ is a Hausdorff space, the sum of $f+g$ is the sum of $f$ plus the sum of $g$.
:::

:::{prf:proof}
Let $W$ be a neighbourhood of $a+b$. Since the addition is continuous, there are neighbourhoods $U$ of $a$ and $V$ of $b$ with $U+V\subseteq W$. There is a finite set $F$ of indices such that $\sum_{i\in G}f(i)\in U$ and $\sum_{i\in G}g(i)\in V$ for every finite set $G$ of indices that contains $F$. The sum of $f+g$ over such a set $G$ is the sum of these two elements, so it lies in $W$.
:::

:::{prf:proposition} Series of a summable family
:label: prop-summable-series

Let $M$ be a commutative monoid with a topology, and let $f$ be a family in $M$ indexed by $\mathbb{N}$. If $f$ has the sum $a$, then the partial sums $\sum_{i=0}^{n-1}f(i)$ converge to $a$ as $n$ tends to infinity.
:::

:::{prf:proof}
Let $U$ be a neighbourhood of $a$. There is a finite set $F\subseteq\mathbb{N}$ such that $\sum_{i\in G}f(i)\in U$ for every finite set $G$ of natural numbers that contains $F$. For all sufficiently large $n$ the set $\{0,\ldots,n-1\}$ contains $F$, and then the partial sum lies in $U$.
:::

:::{prf:lemma} Families of nonnegative real numbers
:label: lem-nonnegative-families

Let $f$ be a family of nonnegative real numbers indexed by a set $I$.

1. The family $f$ is summable if and only if its finite sums $\sum_{i\in G}f(i)$ have a common upper bound. The sum of $f$ is then the supremum of the finite sums.
1. If $f$ is summable and $g$ is a family with $0\leq g(i)\leq f(i)$ for every $i\in I$, then $g$ is summable and $\sum_{i\in I}g(i)\leq\sum_{i\in I}f(i)$.
1. Let $I=\mathbb{N}$ and $s_n=\sum_{k=0}^{n-1}f(k)$. If $f$ is summable, the sequence $(s_n)$ converges to the sum of $f$. If $f$ is not summable, then for every $y\in\mathbb{R}$ there is $N\in\mathbb{N}$ with $s_n>y$ for all $n\geq N$.

:::

:::{prf:proof}
(1) The members of $f$ are nonnegative, so $G\mapsto\sum_{i\in G}f(i)$ is an increasing net of real numbers. The real line is Dedekind complete ({prf:ref}`ex-complete-linear-orders`). By {prf:ref}`thm-monotone-convergence` the net converges if and only if it is bounded above, and its limit is then its supremum.

(2) Every finite sum of $g$ is at most the sum of $f$ over the same set, which is at most $\sum_{i\in I}f(i)$. So the claim follows from (1).

(3) Every finite set of natural numbers is contained in $\{0,\ldots,n-1\}$ for some $n$. So the numbers $s_n$ have the same upper bounds as the finite sums. The sequence $(s_n)$ is increasing, and both claims follow from (1) and {prf:ref}`thm-monotone-convergence`.
:::

:::{prf:theorem} Cauchy's criterion for sums
:label: thm-cauchy-criterion-sum

Let $A$ be a commutative topological group, let $f$ be a family in $A$ indexed by $I$, and consider the following conditions.

1. The family $f$ is summable.
1. The net of the finite sums of $f$ is a Cauchy net.
1. For every neighbourhood $U$ of $0$ there is a finite set $s\subseteq I$ such that $\sum_{i\in t}f(i)\in U$ for every finite set $t\subseteq I\setminus s$.

Then (1) implies (2), and (2) and (3) are equivalent. If $A$ is complete, the three conditions are equivalent.
:::

:::{prf:proof}
Write $\sigma(G)=\sum_{i\in G}f(i)$ for finite sets $G\subseteq I$. Let $U$ be a neighbourhood of $0$. By {prf:ref}`thm-identity-neighbourhoods` there is a neighbourhood $V$ of $0$ with $V-V\subseteq U$.

(1) implies (2). Let $f$ have the sum $a$. There is a finite set $s$ with $\sigma(G)\in a+V$ for every finite set $G\supseteq s$. If $G$ and $H$ are finite sets that contain $s$, then $\sigma(G)-\sigma(H)\in V-V\subseteq U$.

(2) implies (3). There is a finite set $s$ such that $\sigma(G)-\sigma(H)\in U$ for all finite sets $G$ and $H$ that contain $s$. If $t$ is finite and disjoint from $s$, then $\sum_{i\in t}f(i)=\sigma(s\cup t)-\sigma(s)\in U$.

(3) implies (2). Let $s$ be a finite set such that $\sigma(t)\in V$ for every finite set $t$ disjoint from $s$. If $G$ and $H$ are finite sets that contain $s$, then
$$
\sigma(G)-\sigma(H)=\sigma(G\setminus H)-\sigma(H\setminus G)\in V-V\subseteq U.
$$

If $A$ is complete, every Cauchy net in $A$ converges, so (2) implies (1).
:::

:::{prf:proposition} Members of a summable family
:label: prop-summable-tendsto-zero

Let $f$ be a summable family in a commutative topological group $A$, indexed by $I$. For every neighbourhood $U$ of $0$ the set of the indices $i\in I$ with $f(i)\notin U$ is finite.
:::

:::{prf:proof}
Condition (3) of {prf:ref}`thm-cauchy-criterion-sum` follows from summability in every commutative topological group. For the finite set $s$ that belongs to $U$ and for $t=\{i\}$ with $i\in I\setminus s$, it says that $f(i)\in U$.
:::

% history

In his textbook of 1821 Cauchy calls a series convergent if the sums of its first $n$ terms approach a limit, which he calls the sum of the series (Chapter VI, §1, p. 123 of {cite}`Cauchy1821`). He gives the criterion that is named after him, that the sum of any number of terms from a certain place on becomes as small as one likes (Chapter VI, §1, pp. 125–126 of {cite}`Cauchy1821`), and he regards it as evident (Historical Note to Chapter IV, p. 413 of {cite}`Bourbaki1989`). He also deduces that a series of real numbers converges if the series of the absolute values converges (Chapter VI, §3, p. 142 of {cite}`Cauchy1821`).

The definitions of the page are those of Bourbaki, who takes the limit of the finite sums along the finite sets of indices, for families of any size in a Hausdorff commutative topological group. He remarks that the definition makes sense in every Hausdorff space with an associative and commutative addition (Chapter III, §5, no. 1, Definition 1 and Remark 3 of {cite}`Bourbaki1989`). This page does not assume that the topology is Hausdorff. For a sequence in a Hausdorff commutative topological group, summability is equivalent to the convergence of the series in every order of its terms (Chapter III, §5, no. 7, Proposition 9 of {cite}`Bourbaki1989`), and for real numbers it is equivalent to absolute convergence (Chapter IV, §7, no. 6, Proposition 4 of {cite}`Bourbaki1989`). Limits along directed sets have their own history, which is on [](#sec-filter-convergence). The proofs of {prf:ref}`prop-summable-series`, {prf:ref}`lem-nonnegative-families` (1), {prf:ref}`thm-cauchy-criterion-sum`, and {prf:ref}`prop-summable-tendsto-zero` are those of Bourbaki.

% formalisation-note

The definitions and statements are formalised in Mathlib, in the files `Defs.lean` (Johannes Hölzl), `Basic.lean` (Johannes Hölzl and Mitchell Lee), `Group.lean`, `NatInt.lean`, and `Order.lean` (Johannes Hölzl), `Real.lean` (Sébastien Gouëzel and Yury Kudryashov), and `ENNReal.lean` (Johannes Hölzl and Edward van de Meent) of the folder `Topology/Algebra/InfiniteSum`. Most of them are written there for products in multiplicative monoids, and the versions for sums are derived from these automatically.
