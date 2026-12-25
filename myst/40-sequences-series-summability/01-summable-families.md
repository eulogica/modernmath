(sec-summable-families)=
# Summable families

A family in a commutative monoid is summable when the sums over finite sets of indices approach a limit as those sets grow to contain every index. That limit is the sum of the family. For a series indexed by the natural numbers, this is not the same condition as convergence of the ordered partial sums.

This page contains the following statements.

* {prf:ref}`def-has-sum`: a family has a sum.
* {prf:ref}`def-summable`: summable families.
* {prf:ref}`def-tsum`: the sum of a summable family.
* {prf:ref}`prop-finite-family-summable`: a finitely supported family.
* {prf:ref}`prop-sum-of-summable`: the sum of two summable families.
* {prf:ref}`lem-nonnegative-families`: nonnegative real families.
* {prf:ref}`thm-cauchy-criterion-sum`: the Cauchy criterion.
* {prf:ref}`prop-summable-tendsto-zero`: the terms tend to zero.

Throughout, a finite sum in a commutative monoid is independent of the order of the summands, and the empty sum is the identity element, written $0$ in additive notation. The set of finite subsets of an index set $I$ is ordered by inclusion. Any two finite sets are contained in a third, namely their union, so this ordered set has a filter of sections ({prf:ref}`def-filter-convergence`).

:::{prf:definition} A family has a sum
:label: def-has-sum

Let $M$ be a commutative monoid equipped with a topology, and let $f$ be a family of elements of $M$ indexed by a set $I$. The family $f$ *has sum* $a\in M$ if the net of finite sums $\sum_{i\in s}f(i)$, indexed by the finite subsets $s$ of $I$, converges to $a$. Equivalently, for every neighbourhood $U$ of $a$ there is a finite set $F\subseteq I$ such that $\sum_{i\in G}f(i)\in U$ whenever $G$ is a finite set containing $F$. Addition in $M$ is not assumed to be continuous.
:::

:::{prf:definition} Summable family
:label: def-summable

A family $f$ as in {prf:ref}`def-has-sum` is *summable* if it has a sum.
:::

:::{prf:definition} Sum of a family
:label: def-tsum

Let $f$ be a summable family in a commutative monoid $M$ equipped with a Hausdorff topology. The *sum* of $f$, written $\sum_{i\in I}f(i)$, is the unique element of $M$ which $f$ has as a sum. Uniqueness is the fact that a proper filter on a Hausdorff space has at most one limit ({prf:ref}`thm-hausdorff-criteria`).
:::

:::{prf:proposition} Finitely supported families
:label: prop-finite-family-summable

Let $M$ be a commutative monoid equipped with a topology, and let $f$ be a family in $M$ indexed by $I$. Suppose that there is a finite set $s\subseteq I$ such that $f(i)=0$ for every $i\notin s$. Then $f$ has sum $\sum_{i\in s}f(i)$. In particular every family indexed by a finite set is summable, and its finite sum is a sum in the sense of {prf:ref}`def-has-sum`. If the topology is Hausdorff, the sum of $f$ equals this finite sum.
:::

:::{prf:proof}
Let $a=\sum_{i\in s}f(i)$. If $G$ is a finite set containing $s$, the summands indexed by $G\setminus s$ are $0$, so $\sum_{i\in G}f(i)=a$. Thus the net of finite sums is eventually constant, and $f$ has sum $a$. The last claim is {prf:ref}`def-tsum`.
:::

:::{prf:proposition} Sum of two families
:label: prop-sum-of-summable

Let $M$ be a commutative monoid equipped with a topology in which addition $M\times M\to M$ is continuous. If a family $f$ has sum $a$ and a family $g$, with the same index set, has sum $b$, then $f+g$ has sum $a+b$. In particular the sum of two summable families is summable. If the topology is Hausdorff, the sum of $f+g$ is the sum of the sums.
:::

:::{prf:proof}
Let $W$ be a neighbourhood of $a+b$. By continuity of addition there are a neighbourhood $U$ of $a$ and a neighbourhood $V$ of $b$ such that $x+y\in W$ whenever $x\in U$ and $y\in V$. Choose a finite set $F$ large enough that every finite $G\supseteq F$ satisfies $\sum_{i\in G}f(i)\in U$ and $\sum_{i\in G}g(i)\in V$. The sum of $f+g$ over $G$ is the sum of those two sums, hence lies in $W$. The last claim is {prf:ref}`def-tsum`.
:::

:::{prf:lemma} Nonnegative real families
:label: lem-nonnegative-families

Let $f$ be a family of nonnegative real numbers, indexed by a set $I$.

1. The finite sums of $f$ are bounded above if and only if $f$ is summable. The sum is then the supremum of the finite sums.
1. If $0\le g(i)\le f(i)$ for every $i$ and $f$ is summable, then $g$ is summable and $\sum_i g(i)\le\sum_i f(i)$.
1. If $I=\mathbb{N}$, then $f$ is summable if and only if the partial sums $s_n=\sum_{k=0}^{n-1}f(k)$ converge in $\mathbb{R}$, and the sum equals that limit. The partial sums tend to $+\infty$ if and only if $f$ is not summable.

:::

:::{prf:proof}
The real line is a linear continuum, so every nonempty set of reals that is bounded above has a supremum ({prf:ref}`ex-complete-linear-orders` and {prf:ref}`def-complete-linear-order`). Write $\sigma(G)=\sum_{i\in G}f(i)$.

(1) Suppose that the finite sums are bounded above, and let $a$ be their supremum. For $\varepsilon>0$ there is a finite set $F$ with $\sigma(F)>a-\varepsilon$. If $G\supseteq F$, then $\sigma(F)\le\sigma(G)\le a$ because the remaining summands are nonnegative, so $|\sigma(G)-a|<\varepsilon$. Thus $f$ has sum $a$. Conversely, suppose that $f$ has sum $a$. There is a finite set $F$ such that $\sigma(G)<a+1$ whenever $G\supseteq F$. For an arbitrary finite set $H$ one has $\sigma(H)\le\sigma(H\cup F)<a+1$, so the finite sums are bounded above. By the first half they have a supremum $s$ which is a sum of $f$, and $s=a$ because $\mathbb{R}$ is Hausdorff.

(2) Every finite sum of $g$ is at most the corresponding finite sum of $f$, hence at most the sum of $f$. Part (1) gives the claim.

(3) The partial sums are increasing, and every finite set of natural numbers is contained in an initial segment $\{0,\ldots,n-1\}$. So the partial sums and the finite sums have the same upper bounds and the same supremum. If they are bounded above, the partial sums converge to that supremum ({prf:ref}`thm-monotone-convergence`), and (1) says that this supremum is the sum. If they are not bounded above, then for every real $y$ some partial sum exceeds $y$, and so do all later ones ({prf:ref}`thm-monotone-convergence`); by (1) the family is not summable.
:::

:::{prf:theorem} Cauchy criterion for sums
:label: thm-cauchy-criterion-sum

Let $G$ be a commutative topological group which is Hausdorff and complete: every Cauchy net converges ({prf:ref}`def-raikov-weil-complete`). For an abelian group the left, right, and two-sided uniformities agree, so completeness is unambiguous. Let $f$ be a family in $G$. The following are equivalent.

1. The family $f$ is summable.
1. The net of its finite sums is a Cauchy net.
1. For every neighbourhood $U$ of $0$ there is a finite set $s$ of indices such that $\sum_{i\in t}f(i)\in U$ whenever $t$ is a finite set of indices disjoint from $s$.

A summable family then has a unique sum.
:::

:::{prf:proof}
Write $\sigma(G)=\sum_{i\in G}f(i)$ for a finite set $G$ of indices; the letter $G$ is not used for the group in this proof. Let the group be called $A$. By {prf:ref}`thm-identity-neighbourhoods`, for every neighbourhood $U$ of $0$ there is a neighbourhood $V$ of $0$ with $V-V\subseteq U$. Indeed, there is $U_1$ with $U_1+U_1\subseteq U$ and $U_2$ with $-U_2\subseteq U_1$, and $V=U_1\cap U_2$ has the required property.

(1) implies (2). Suppose that $\sigma$ converges to $a$. Let $U$ be a neighbourhood of $0$ and choose $V$ with $V-V\subseteq U$. There is a finite set $s$ such that $\sigma(G)\in a+V$ whenever $G\supseteq s$. If $G_1$ and $G_2$ both contain $s$, then $\sigma(G_1)-\sigma(G_2)\in V-V\subseteq U$. So the net is Cauchy ({prf:ref}`def-cauchy-nets`).

(2) implies (3). Let $U$ be a neighbourhood of $0$, and choose a finite set $s$ such that $\sigma(G_1)-\sigma(G_2)\in U$ whenever $G_1$ and $G_2$ contain $s$. If $t$ is finite and disjoint from $s$, then $\sigma(s\cup t)-\sigma(s)$ is the sum over $t$, and both $s\cup t$ and $s$ contain $s$.

(3) implies (2). Let $U$ be a neighbourhood of $0$ and choose $V$ with $V-V\subseteq U$. By (3) there is a finite set $s$ such that a finite sum indexed by a set disjoint from $s$ lies in $V$. If $G_1$ and $G_2$ contain $s$, then

$$
\sigma(G_1)-\sigma(G_2)=\sigma(G_1\setminus G_2)-\sigma(G_2\setminus G_1),
$$

and both differences of sets are disjoint from $s$. So the difference of the sums lies in $V-V\subseteq U$.

(2) implies (1). A Cauchy net in the complete group $A$ converges, so the net of finite sums has a limit.

The filter of sections of the finite sets is proper, and a proper filter on a Hausdorff space has at most one limit ({prf:ref}`thm-hausdorff-criteria`).
:::

:::{prf:proposition} Terms of a summable family
:label: prop-summable-tendsto-zero

Let $G$ be a commutative topological group, not necessarily complete or Hausdorff, and let $f$ be a summable family in $G$. For every neighbourhood $U$ of $0$ there is a finite set $s$ of indices such that $f(i)\in U$ for every index $i\notin s$.
:::

:::{prf:proof}
Let $f$ have sum $a$, and let $U$ be a neighbourhood of $0$. As in the proof of {prf:ref}`thm-cauchy-criterion-sum`, there is a neighbourhood $V$ of $0$ with $V-V\subseteq U$. There is a finite set $s$ such that $\sum_{i\in G}f(i)\in a+V$ whenever $G$ is a finite set containing $s$. If $i\notin s$, the difference of the sums over $s\cup\{i\}$ and over $s$ is $f(i)$, and that difference lies in $V-V\subseteq U$.
:::

% history

This page does not attribute the definition of a family that has a sum, the definition of a summable family,
the definition of the sum of a summable family, the proposition on finitely supported families, the
proposition on the sum of two families, the lemma on nonnegative real families, the Cauchy criterion for
sums, or the proposition that the terms of a summable family tend to zero.

The Cauchy criterion, {prf:ref}`thm-cauchy-criterion-sum`, is not attributed to the *Résumé* cited on
[the geometric series](#sec-geometric-series). That statement was not on the printed page 149 of the 38th lesson that was read.

% formalisation-note

The formalisation note is written in a later pass.
