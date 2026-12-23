(sec-stirling-numbers)=
# Stirling numbers

The Stirling numbers of the first kind count the permutations of a finite set with a given number of cycles. Those of the second kind
count the partitions of a finite set into a given number of blocks. Both kinds appear when powers of a variable are expressed by falling
factorials, and conversely.

This page contains the following statements.

* {prf:ref}`def-stirling-first`: the Stirling numbers of the first kind.
* {prf:ref}`def-stirling-second`: the Stirling numbers of the second kind.
* {prf:ref}`thm-stirling-first-cycles`: the number of permutations with a given number of cycles.
* {prf:ref}`def-set-partition`: partitions of a set.
* {prf:ref}`thm-stirling-second-partitions`: the number of partitions into a given number of blocks.
* {prf:ref}`prop-stirling-first-values`: special values of the first kind.
* {prf:ref}`prop-stirling-second-values`: special values of the second kind.
* {prf:ref}`thm-rising-factorial-stirling`: products of consecutive factors and the numbers of the first kind.
* {prf:ref}`thm-powers-falling-factorials`: powers and the numbers of the second kind.
* {prf:ref}`cor-stirling-inverse`: the two kinds give inverse matrices.
* {prf:ref}`thm-stirling-surjections`: the number of surjective maps and an explicit formula.

The numbers of the first kind are taken without signs. The two kinds are defined by similar recurrences. For $x$ and an integer $k\geq0$
let

$$
x^{\underline k}=x(x-1)\cdots(x-k+1)
$$

be the *falling factorial*, with $x^{\underline0}=1$.

:::{prf:definition} Stirling numbers of the first kind
:label: def-stirling-first

The *Stirling numbers of the first kind* without signs are the numbers $c(n,k)$ for integers $n,k\geq0$ that are defined by
$c(0,0)=1$, by $c(0,k)=c(n,0)=0$ for $n,k\geq1$, and by the recurrence

$$
c(n+1,k+1)=n\,c(n,k+1)+c(n,k).
$$
:::

:::{prf:definition} Stirling numbers of the second kind
:label: def-stirling-second

The *Stirling numbers of the second kind* are the numbers $S(n,k)$ for integers $n,k\geq0$ that are defined by $S(0,0)=1$, by
$S(0,k)=S(n,0)=0$ for $n,k\geq1$, and by the recurrence

$$
S(n+1,k+1)=(k+1)\,S(n,k+1)+S(n,k).
$$
:::

For $n=4$ and $k=1,2,3,4$ the numbers $c(n,k)$ are $6,11,6,1$, and the numbers $S(n,k)$ are $1,7,6,1$.

Every permutation of a finite set is a product of disjoint cycles. Its cycles correspond to its orbits, and in this page a fixed point
counts as a cycle of length $1$.

:::{prf:theorem} Permutations with a given number of cycles
:label: thm-stirling-first-cycles

The number of permutations of a set with $n$ elements that have exactly $k$ cycles is $c(n,k)$.
:::

:::{prf:proof}
Let $c'(n,k)$ be the number of permutations of $\{1,\dots,n\}$ with exactly $k$ cycles. The empty set has one permutation, and it has no
cycles. A permutation of a nonempty set has at least one cycle. So $c'(n,k)=c(n,k)$ if $n=0$ or $k=0$. We show that the numbers $c'(n,k)$
satisfy the recurrence.

Let $\sigma$ be a permutation of $\{1,\dots,n+1\}$ with $k+1$ cycles. If $n+1$ is a fixed point of $\sigma$, then we remove it and obtain
a permutation of $\{1,\dots,n\}$ with $k$ cycles. Every such permutation arises exactly once. If $n+1$ is not a fixed point, then we take
it out of its cycle, and we obtain a permutation of $\{1,\dots,n\}$ with $k+1$ cycles. Every such permutation arises exactly $n$ times,
because $n+1$ can be inserted into its cycle directly after each of the elements $1,\dots,n$. So $c'(n+1,k+1)=c'(n,k)+n\,c'(n,k+1)$.
:::

:::{prf:definition} Partition of a set
:label: def-set-partition

A *partition* of a set $X$ is a set of nonempty subsets of $X$ such that every element of $X$ lies in exactly one of them. These
subsets are called the *blocks* of the partition.
:::

The empty set has exactly one partition, and this partition has no blocks.

:::{prf:theorem} Partitions with a given number of blocks
:label: thm-stirling-second-partitions

The number of partitions of a set with $n$ elements into exactly $k$ blocks is $S(n,k)$.
:::

:::{prf:proof}
Let $S'(n,k)$ be the number of partitions of $\{1,\dots,n\}$ into exactly $k$ blocks. The empty set has one partition, and it has no
blocks. A partition of a nonempty set has at least one block. So $S'(n,k)=S(n,k)$ if $n=0$ or $k=0$. We consider the partitions of
$\{1,\dots,n+1\}$ into $k+1$ blocks. Those with the block $\{n+1\}$ correspond to the partitions of $\{1,\dots,n\}$ into $k$ blocks. In
the others we remove $n+1$ from its block and obtain a partition of $\{1,\dots,n\}$ into $k+1$ blocks. Every such partition arises $k+1$
times, because $n+1$ can be put into each of its blocks. So $S'(n+1,k+1)=S'(n,k)+(k+1)S'(n,k+1)$.
:::

:::{prf:proposition} Values of the first kind
:label: prop-stirling-first-values

Let $n,k\geq0$ be integers.

1. If $k>n$, then $c(n,k)=0$.
1. We have $c(n,n)=1$.
1. We have $c(n+1,n)=\binom{n+1}2$.
1. We have $c(n+1,1)=n!$.
:::

:::{prf:proof}
All assertions follow from the recurrence by induction on $n$. For $n=0$ they hold by the definition, since $c(1,0)=0=\binom12$ and
$c(1,1)=c(0,0)=1$.

(1) If $k+1>n+1$, then $c(n+1,k+1)=n\,c(n,k+1)+c(n,k)=0$.

(2) By (1) we have $c(n+1,n+1)=n\,c(n,n+1)+c(n,n)=c(n,n)=1$.

(3) By (2) we have $c(n+2,n+1)=(n+1)\,c(n+1,n+1)+c(n+1,n)=(n+1)+\binom{n+1}2=\binom{n+2}2$.

(4) We have $c(n+2,1)=(n+1)\,c(n+1,1)+c(n+1,0)=(n+1)\,n!=(n+1)!$.
:::

:::{prf:proposition} Values of the second kind
:label: prop-stirling-second-values

Let $n,k\geq0$ be integers.

1. If $k>n$, then $S(n,k)=0$.
1. We have $S(n,n)=1$.
1. We have $S(n+1,n)=\binom{n+1}2$.
1. We have $S(n+1,1)=1$.
:::

:::{prf:proof}
Again we use induction on $n$. For $n=0$ the assertions hold, since $S(1,0)=0=\binom12$ and $S(1,1)=S(0,0)=1$.

(1) If $k+1>n+1$, then $S(n+1,k+1)=(k+1)\,S(n,k+1)+S(n,k)=0$.

(2) By (1) we have $S(n+1,n+1)=(n+1)\,S(n,n+1)+S(n,n)=S(n,n)=1$.

(3) By (2) we have $S(n+2,n+1)=(n+1)\,S(n+1,n+1)+S(n+1,n)=(n+1)+\binom{n+1}2=\binom{n+2}2$.

(4) We have $S(n+2,1)=S(n+1,1)+S(n+1,0)=1$.
:::

:::{prf:theorem} Products of consecutive factors
:label: thm-rising-factorial-stirling

For every integer $n\geq0$ the following equation holds in the polynomial ring $\mathbb{Z}[x]$:

$$
x(x+1)\cdots(x+n-1)=\sum_{k=0}^nc(n,k)\,x^k.
$$
:::

:::{prf:proof}
For $n=0$ both sides are $1$. Suppose that the equation holds for $n$. We multiply it by $x+n$. On the right-hand side the coefficient of
$x^{k+1}$ becomes $n\,c(n,k+1)+c(n,k)=c(n+1,k+1)$, and the constant term becomes $n\,c(n,0)=0=c(n+1,0)$. By
{prf:ref}`prop-stirling-first-values` (1) there are no terms of a degree larger than $n+1$.
:::

For $x=1$ the theorem says that $\sum_{k=0}^nc(n,k)=n!$. This is the number of all permutations of a set with $n$ elements.

:::{prf:theorem} Powers and falling factorials
:label: thm-powers-falling-factorials

For all integers $m,n\geq0$ we have

$$
m^n=\sum_{k=0}^nS(n,k)\,m^{\underline k}.
$$
:::

:::{prf:proof}
The number $m^n$ is the number of all maps $f\colon N\to M$ from a set $N$ with $n$ elements to a set $M$ with $m$ elements. The nonempty
sets among the sets $f^{-1}(y)$ with $y\in M$ form a partition of $N$. The maps that belong to a given partition with $k$ blocks
correspond to the injective maps from the set of its blocks to $M$, and there are $m(m-1)\cdots(m-k+1)=m^{\underline k}$ of these. By
{prf:ref}`thm-stirling-second-partitions` there are $S(n,k)$ partitions with $k$ blocks.
:::

:::{prf:corollary} Inversion
:label: cor-stirling-inverse

Let $m,n\geq0$ be integers.

1. In the polynomial ring $\mathbb{Z}[x]$ we have $x^n=\sum_{k=0}^nS(n,k)\,x^{\underline k}$.
1. In the polynomial ring $\mathbb{Z}[x]$ we have $x^{\underline n}=\sum_{k=0}^n(-1)^{n-k}c(n,k)\,x^k$.
1. The sum $\sum_{k=n}^mS(m,k)\,(-1)^{k-n}c(k,n)$ is $1$ if $m=n$, and it is $0$ otherwise.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-powers-falling-factorials` the two polynomials have the same value at every integer $m\geq0$. So they are equal.

(2) We replace $x$ by $-x$ in {prf:ref}`thm-rising-factorial-stirling` and multiply by $(-1)^n$.

(3) We insert (2) into (1) and obtain $x^m=\sum_{k=0}^m\sum_{j=0}^kS(m,k)(-1)^{k-j}c(k,j)\,x^j$. The sum in (3) is the coefficient of
$x^n$ on the right-hand side, since $c(k,n)=0$ for $k<n$.
:::

The numbers $(-1)^{n-k}c(n,k)$ are the Stirling numbers of the first kind with signs. Part (3) says that the infinite triangular matrix of
these numbers is the inverse of the matrix of the numbers $S(n,k)$.

:::{prf:theorem} Surjective maps
:label: thm-stirling-surjections

Let $n,k\geq0$ be integers. The number of surjective maps from a set with $n$ elements to a set with $k$ elements is

$$
k!\,S(n,k)=\sum_{j=0}^k(-1)^{k-j}\binom kj\,j^n,
$$

where $0^0=1$.
:::

:::{prf:proof}
Let $N$ be a set with $n$ elements. For a surjective map $f\colon N\to\{1,\dots,k\}$ the sets $f^{-1}(i)$ form a partition of $N$ into $k$
blocks. The maps that belong to a given partition correspond to the bijections from the set of its blocks to $\{1,\dots,k\}$, and there
are $k!$ of these. So by {prf:ref}`thm-stirling-second-partitions` the number of surjective maps is $k!\,S(n,k)$.

Now let $X$ be the set of all maps from $N$ to $\{1,\dots,k\}$, and for $1\leq i\leq k$ let $A_i$ be the set of the maps whose image does
not contain $i$. For a set $T$ of $k-j$ elements of $\{1,\dots,k\}$ there are $j^n$ maps in $\bigcap_{i\in T}A_i$, and there are
$\binom kj$ such sets $T$. The surjective maps are those that lie in none of the sets $A_i$. So the formula is
{prf:ref}`thm-inclusion-exclusion-complement` (2).
:::

% history

James Stirling introduced both kinds of numbers in his book Methodus Differentialis of 1730, as coefficients. On page 8 of the book there
is a table of the numbers of the second kind, for the expansion of the powers of a variable into products such as those in
{prf:ref}`cor-stirling-inverse` (1). A second table contains the numbers of the first kind (Sections 2 and 10 of {cite}`Boyadzhiev2012`).
We know the book only from later accounts. Knuth found values of the numbers of the first kind for $n\leq7$ in manuscripts of Thomas
Harriot from about 1600, which were not published. The name was given by Niels Nielsen in 1904, who followed a suggestion of Thiele
{cite:p}`Knuth1992`.

There are many notations. Knuth recommends square brackets for the numbers of the first kind and curly brackets for those of the second
kind, both in the style of the binomial coefficients. Imanuel Marx and Antonio Salmeri had made similar proposals before. In Knuth's
notation the numbers of the first kind have no signs {cite:p}`Knuth1992`. The notations $c(n,k)$ and $S(n,k)$ of this page are those of
Stanley, who writes $s(n,k)$ for the numbers of the first kind with signs. His definitions are those by permutations and by partitions,
and the recurrences are derived from them (Sections 1.3 and 1.9 of {cite}`Stanley2012`). Gessel and Stanley also define the numbers of the
first kind by permutations, but those of the second kind by a generating function (Chapter 21, Sections 2
and 9 of {cite}`HandbookCombinatorics1995`). The sum in {prf:ref}`thm-stirling-surjections` is also derived by Flajolet and Sedgewick, who use
generating functions (Section II.3.1 of {cite}`FlajoletSedgewick2009`).

% formalisation-note

The definitions by the recurrences, the special values, and the formula for powers are formalised in Mathlib by Beibei Xiong, Yu Shao,
Weijie Jiang, and Zhengfeng Yang, in the file `Stirling.lean` of the folder `Mathlib/Combinatorics/Enumerative`. The file
does not contain the theorems on permutations, on partitions, and on surjective maps.
