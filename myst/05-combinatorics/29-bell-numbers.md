(sec-bell-numbers)=
# Bell numbers

The Bell number $B(n)$ is the number of partitions of a set with $n$ elements. It is the sum of the numbers of partitions with given sizes
of the blocks, and for these numbers there is a simple formula with factorials.

This page contains the following statements.

* {prf:ref}`def-bell-number`: the Bell numbers.
* {prf:ref}`thm-bell-number-partitions`: they count the partitions of a finite set.
* {prf:ref}`def-partition-type-number`: the numbers $b(m)$ for multisets $m$.
* {prf:ref}`thm-partitions-given-type`: they count the partitions with given sizes of the blocks.
* {prf:ref}`prop-partition-type-recurrence`: a recurrence for the numbers $b(m)$.
* {prf:ref}`thm-bell-number-sum-types`: the Bell numbers are sums of the numbers $b(m)$.
* {prf:ref}`prop-uniform-bell-number`: partitions into blocks of equal size.
* {prf:ref}`thm-dobinski`: Dobinski's formula and the exponential generating function.

Partitions of sets and their blocks are defined in {prf:ref}`def-set-partition`. The Stirling numbers $S(n,k)$ of the second kind
are defined in {prf:ref}`def-stirling-second`.

:::{prf:definition} Bell numbers
:label: def-bell-number

The *Bell numbers* $B(n)$ for integers $n\geq0$ are defined by $B(0)=1$ and by the recurrence

$$
B(n+1)=\sum_{i=0}^n\binom ni\,B(n-i).
$$
:::

The first Bell numbers are

$$
B(0)=1,\quad B(1)=1,\quad B(2)=2,\quad B(3)=5,\quad B(4)=15,\quad B(5)=52,\quad B(6)=203.
$$

:::{prf:theorem} Number of partitions of a set
:label: thm-bell-number-partitions

The number of partitions of a set with $n$ elements is $B(n)$. In particular, $B(n)=\sum_{k=0}^nS(n,k)$.
:::

:::{prf:proof}
Let $B'(n)$ be the number of partitions of a set with $n$ elements. The empty set has exactly one partition, so $B'(0)=1$. In a partition
of $\{1,\dots,n+1\}$ let $i$ be the number of elements different from $n+1$ in the block that contains $n+1$. For each $i$ there are
$\binom ni$ ways to choose these elements. The other blocks form a partition of the remaining $n-i$ elements. So
$B'(n+1)=\sum_{i=0}^n\binom niB'(n-i)$, and hence $B'(n)=B(n)$ for all $n$. By {prf:ref}`thm-stirling-second-partitions` there are
$S(n,k)$ partitions with $k$ blocks, and a partition of a set with $n$ elements has at most $n$ blocks.
:::

A multiset $m$ of positive integers is a finite collection of positive integers in which an integer may occur several times. For an
integer $j\geq1$ let $a_j$ be the number of times that $j$ occurs in $m$. The sum of $m$ is $\sum_{j\geq1}ja_j$. The sizes of the blocks
of a partition of a set with $n$ elements form a multiset with the sum $n$. Such a multiset is also called a partition of the integer
$n$, see the page about [partitions of integers](#sec-integer-partitions).

:::{prf:definition} The numbers $b(m)$
:label: def-partition-type-number

Let $m$ be a multiset of positive integers in which the integer $j$ occurs $a_j$ times, and let $n$ be its sum. Then

$$
b(m)=\frac{n!}{\prod_{j\geq1}(j!)^{a_j}\,a_j!}.
$$
:::

:::{prf:theorem} Partitions with given sizes of the blocks
:label: thm-partitions-given-type

Let $m$ be a multiset of positive integers with the sum $n$. The number of partitions of a set with $n$ elements such that the sizes of
the blocks form the multiset $m$ is $b(m)$. In particular, $b(m)$ is an integer.
:::

:::{prf:proof}
Let $N$ be a set with $n$ elements, and let $j_1\leq j_2\leq\dots\leq j_r$ be the elements of $m$. We consider the sequences
$(B_1,\dots,B_r)$ of pairwise disjoint subsets of $N$ with $|B_i|=j_i$ for all $i$. Their union is $N$. We can list the elements of $N$ in
$n!$ ways and let $B_1$ be the set of the first $j_1$ elements, $B_2$ the set of the next $j_2$ elements, and so on. Every sequence arises
from $j_1!\cdots j_r!$ lists. So there are $n!/(j_1!\cdots j_r!)=n!/\prod_j(j!)^{a_j}$ sequences.

The sets of such a sequence form a partition of $N$ with the given sizes of the blocks. Every such partition arises from $\prod_ja_j!$
sequences, because for each $j$ the $a_j$ blocks with $j$ elements can be put in any order. This gives the formula.
:::

:::{prf:proposition} Recurrence for the numbers $b(m)$
:label: prop-partition-type-recurrence

Let $m$ be a multiset of positive integers with the sum $n+1$, where $n\geq0$. Then

$$
b(m)=\sum_a\binom n{a-1}\,b(m-a),
$$

where the sum is over the different elements $a$ of $m$, and $m-a$ is the multiset in which $a$ occurs one time less than in $m$.
:::

:::{prf:proof}
By {prf:ref}`thm-partitions-given-type` the left-hand side is the number of partitions of $\{1,\dots,n+1\}$ for which the sizes of the
blocks form the multiset $m$. In such a partition let $a$ be the number of elements of the block that contains $n+1$. There are
$\binom n{a-1}$ ways to choose the other elements of this block. The remaining blocks form a partition of a set with $n+1-a$ elements, and
the sizes of its blocks form the multiset $m-a$.
:::

:::{prf:theorem} Bell numbers as sums
:label: thm-bell-number-sum-types

For every integer $n\geq0$ we have $B(n)=\sum_mb(m)$, where the sum is over all multisets $m$ of positive integers with the sum $n$.
:::

:::{prf:proof}
We divide the partitions of a set with $n$ elements by the multisets of the sizes of their blocks. Then the equation follows from
{prf:ref}`thm-bell-number-partitions` and {prf:ref}`thm-partitions-given-type`.
:::

:::{prf:proposition} Blocks of equal size
:label: prop-uniform-bell-number

Let $r\geq0$ and $k\geq1$ be integers, and let $m$ be the multiset in which $k$ occurs $r$ times. Then

$$
b(m)=\frac{(rk)!}{(k!)^r\,r!}=\prod_{p=0}^{r-1}\binom{pk+k-1}{k-1}.
$$
:::

:::{prf:proof}
The first equation is the definition. If $r\geq1$, then {prf:ref}`prop-partition-type-recurrence` with $n+1=rk$ says that
$b(m)=\binom{rk-1}{k-1}b(m-k)$. This is the factor for $p=r-1$, and the second equation follows by induction on $r$.
:::

By {prf:ref}`thm-partitions-given-type` the number $b(m)$ of the proposition is the number of partitions of a set with $rk$ elements
into $r$ blocks with $k$ elements each. For $k=2$ the factors are the odd numbers. So a set with $2r$ elements can be divided into pairs
in $1\cdot3\cdot5\cdots(2r-1)$ ways.

:::{prf:theorem} Dobinski's formula
:label: thm-dobinski

1. For every integer $n\geq0$ we have

   $$
   B(n)=\frac1e\sum_{l=0}^\infty\frac{l^n}{l!},
   $$

   where $0^0=1$.
1. For every real number $x$ we have

   $$
   \sum_{n=0}^\infty\frac{B(n)}{n!}\,x^n=e^{e^x-1}.
   $$
:::

:::{prf:proof}
(1) For every integer $k\geq0$ we have

$$
\sum_{l=0}^\infty\frac{l(l-1)\cdots(l-k+1)}{l!}=\sum_{l=k}^\infty\frac1{(l-k)!}=e.
$$

We multiply this by $S(n,k)$ and add the equations for $k=0,\dots,n$. By {prf:ref}`thm-powers-falling-factorials` the left-hand side
becomes $\sum_{l=0}^\infty l^n/l!$, and by {prf:ref}`thm-bell-number-partitions` the right-hand side becomes $e\,B(n)$.

(2) By (1) the left-hand side is

$$
\frac1e\sum_{n=0}^\infty\sum_{l=0}^\infty\frac{l^nx^n}{l!\,n!}=\frac1e\sum_{l=0}^\infty\frac{e^{lx}}{l!}=\frac1e\,e^{e^x}.
$$

We may exchange the two sums, because the double series converges absolutely. In fact, if we replace $x$ by $|x|$, then all terms are
nonnegative, and the sum is $e^{e^{|x|}}$.
:::

% history

The $52$ partitions of a set with five elements appear as pictures above the chapters in some editions of the Tale of Genji by Lady
Murasaki, who lived around the year 1000 (Chapter 1, notes of {cite}`Stanley2012`). Dobinski found his formula in 1877
(Section II.3.1 of {cite}`FlajoletSedgewick2009`). We have not seen this paper. A triangular scheme for the computation of the Bell numbers
was given by Peirce in 1880, with the values up to $B(6)=203$ and without a proof. It counts the possible forms of the individuals in a
relation with several places, which differ in the places that have the same entry, and so correspond to the partitions of the set of the
places (p. 48 of {cite}`Peirce1880`; Chapter 1, Exercise 154 of {cite}`Stanley2012`). The numbers bear the name of Eric Temple Bell. In 1934 he studied the numbers $a_n$ in the expansions $e^{f(x)-f(0)}=\sum_na_nx^n/n!$ for arbitrary power series $f$ and called
them exponential numbers {cite:p}`Bell1934`. The Bell numbers are the case $f(x)=e^x$. We know this paper only from its review in zbMATH. In
Stanley's book the Bell numbers are defined as numbers of partitions (Section 1.9 of {cite}`Stanley2012`), and in the Handbook of Combinatorics
by the generating function $e^{e^x-1}$ (Chapter 21, Section 9 of {cite}`HandbookCombinatorics1995`). The definition by the recurrence is that
of Mathlib.

The numbers $b(m)$ and their recurrence are taken from Mathlib, where they are called the Bell numbers of multisets. The multisets of
positive integers with the sum $n$ are the partitions of the integer $n$. In Mathlib the number $0$ is allowed as an element of a
multiset. It changes neither the sum nor the value.

% formalisation-note

The Bell numbers, the numbers $b(m)$, and their relations are formalised in Mathlib by Antoine Chambert-Loir, María Inés de
Frutos-Fernández, Yu Shao, Beibei Xiong, Weijie Jiang, and Yi Yuan, in the file `Bell.lean` of the folder
`Mathlib/Combinatorics/Enumerative`. The file does not contain the theorems that these numbers count partitions.
