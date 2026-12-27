(sec-double-counting)=
# Double counting

Double counting means to count the pairs of a relation between two finite sets in two ways, first by their first entries and then by their
second entries. The two results are equal, and this gives equations and inequalities between the sizes of the two sets.

This page contains the following statements.

* {prf:ref}`def-elements-above-below`: the elements above and below a given element.
* {prf:ref}`thm-double-counting`: the two ways of counting give the same result.
* {prf:ref}`cor-double-counting-inequality`: an inequality between the sizes of the two sets.
* {prf:ref}`cor-double-counting-equality`: the case in which all elements of a set are related to equally many elements.
* {prf:ref}`cor-double-counting-unique`: a comparison of the sizes of two sets.
* {prf:ref}`cor-double-counting-family`: the sum of the sizes of the members of a family of sets.
* {prf:ref}`ex-double-counting`: binomial coefficients and the average number of divisors.

The number of elements of a finite set $A$ is denoted by $|A|$. A relation between $A$ and $B$ is a subset of $A\times B$. It can be seen
as a bipartite graph with the parts $A$ and $B$, whose edges are the pairs in the relation.

:::{prf:definition} Elements above and below
:label: def-elements-above-below

Let $A$ and $B$ be finite sets and let $R\subseteq A\times B$ be a relation. For $a\in A$ and $b\in B$ let

$$
R_a=\{b\in B:(a,b)\in R\}\qquad\text{and}\qquad R^b=\{a\in A:(a,b)\in R\}.
$$

The elements of $R_a$ are called the elements *above* $a$, and the elements of $R^b$ are called the elements *below* $b$.
:::

In the language of graphs, $|R_a|$ and $|R^b|$ are the degrees of the vertices $a$ and $b$ of the bipartite graph.

:::{prf:theorem} Double counting
:label: thm-double-counting

Let $A$ and $B$ be finite sets and let $R\subseteq A\times B$.

1. We have $\sum_{a\in A}|R_a|=|R|=\sum_{b\in B}|R^b|$.
1. If $f\colon A\times B\to M$ is a map to a commutative monoid, written additively, then

   $$
   \sum_{a\in A}\sum_{b\in R_a}f(a,b)=\sum_{b\in B}\sum_{a\in R^b}f(a,b).
   $$
:::

:::{prf:proof}
(2) Both sides are the sum of $f(a,b)$ over all pairs $(a,b)\in R$. On the left-hand side the pairs are grouped by their first entries,
and on the right-hand side they are grouped by their second entries.

(1) This is (2) for the constant map $f$ with the value $1\in\mathbb{N}$.
:::

:::{prf:corollary} Inequality of double counting
:label: cor-double-counting-inequality

Let $A$ and $B$ be finite sets, let $R\subseteq A\times B$, and let $m$ and $n$ be real numbers. Suppose that $|R_a|\geq m$ for all
$a\in A$ and $|R^b|\leq n$ for all $b\in B$. Then

$$
m\,|A|\leq n\,|B|.
$$

The inequality is strict if $A\neq\emptyset$ and $|R_a|>m$ for all $a\in A$, and also if $B\neq\emptyset$ and $|R^b|<n$ for all $b\in B$.
:::

:::{prf:proof}
By {prf:ref}`thm-double-counting` we have

$$
m\,|A|\leq\sum_{a\in A}|R_a|=\sum_{b\in B}|R^b|\leq n\,|B|.
$$

In the first of the two further cases the first inequality is strict, and in the second case the last one is strict.
:::

:::{prf:corollary} Regular relations
:label: cor-double-counting-equality

Let $A$ and $B$ be finite sets, let $R\subseteq A\times B$, and let $m$ and $n$ be natural numbers. If $|R_a|=m$ for all $a\in A$ and
$|R^b|=n$ for all $b\in B$, then $m\,|A|=n\,|B|$.
:::

:::{prf:proof}
By {prf:ref}`thm-double-counting` both numbers are equal to $|R|$.
:::

:::{prf:corollary} Comparison of two sets by a relation
:label: cor-double-counting-unique

Let $A$ and $B$ be finite sets and let $R\subseteq A\times B$. Suppose that every element of $A$ is related to at least one element of
$B$, and that every element of $B$ is related to at most one element of $A$. Then $|A|\leq|B|$.
:::

:::{prf:proof}
This is {prf:ref}`cor-double-counting-inequality` for $m=n=1$.
:::

If $R$ is the graph of a map $A\to B$, then every element of $A$ is related to exactly one element of $B$, and the corollary says that
$|A|\leq|B|$ if there is an injective map from $A$ to $B$.

:::{prf:corollary} Sizes of the members of a family
:label: cor-double-counting-family

Let $(B_i)_{i\in I}$ be a finite family of finite sets. For $x\in\bigcup_{i\in I}B_i$ let $d(x)$ be the number of indices $i\in I$ with
$x\in B_i$. Then

$$
\sum_{i\in I}|B_i|=\sum_{x\in\bigcup_{i\in I}B_i}d(x).
$$
:::

:::{prf:proof}
We apply {prf:ref}`thm-double-counting` (1) to the sets $I$ and $\bigcup_{i\in I}B_i$ and to the relation of all pairs $(i,x)$ with
$x\in B_i$.
:::

:::{prf:example} Binomial coefficients and divisors
:label: ex-double-counting

1. For integers $1\leq k\leq n$ we have $k\binom nk=n\binom{n-1}{k-1}$.
1. Let $\tau(m)$ be the number of positive divisors of the integer $m\geq1$. For every integer $n\geq1$ we have

   $$
   \sum_{m=1}^n\tau(m)=\sum_{d=1}^n\Bigl\lfloor\frac nd\Bigr\rfloor.
   $$

   So the average number of divisors of the integers from $1$ to $n$ differs from $1+\frac12+\dots+\frac1n$ by less than $1$.
:::

:::{prf:proof}
(1) Let $A$ be the set of all subsets of $\{1,\dots,n\}$ with $k$ elements, and let $B=\{1,\dots,n\}$. A set $S\in A$ is related to the
elements of $S$. So $S$ is related to $k$ elements of $B$. An element $x\in B$ is related to the $\binom{n-1}{k-1}$ sets that consist of
$x$ and $k-1$ other elements. The equation follows from {prf:ref}`cor-double-counting-equality`.

(2) Let $A=B=\{1,\dots,n\}$, and let $R$ be the relation of all pairs $(m,d)$ such that $d$ divides $m$. Then $|R_m|=\tau(m)$, and $|R^d|$
is the number of multiples of $d$ between $1$ and $n$, which is $\lfloor n/d\rfloor$. So the equation is
{prf:ref}`thm-double-counting` (1). If we replace $\lfloor n/d\rfloor$ by $n/d$, then each of the $n$ summands grows by less than $1$.
We divide by $n$ and obtain the last assertion.
:::

% history

Counting in two ways is used throughout combinatorics, and we do not know who used it first. In the Handbook of Combinatorics, for
example, Gessel and Stanley count permutations with restricted positions by counting pairs in two ways (Chapter 21,
Theorem 10.1 of {cite}`HandbookCombinatorics1995`). The theorem on the sum of the degrees of a graph on the page about [graphs and degrees](#sec-graphs-and-degrees) is another
example. There the pairs consist of a vertex and an edge that contains it. The general statements of this page are taken from Mathlib,
where a relation between two finite sets is regarded as a bipartite graph.

% formalisation-note

The results of this page are formalised in Mathlib by Yaël Dillies, in the file `DoubleCounting.lean` of the folder
`Mathlib/Combinatorics/Enumerative`.
