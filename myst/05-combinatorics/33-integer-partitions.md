(sec-integer-partitions)=
# Partitions of integers

A partition of a nonnegative integer $n$ is a way to write $n$ as a sum of positive integers in which the order of the summands does not
matter. For example, the integer $4$ has the five partitions $4$, $3+1$, $2+2$, $2+1+1$, and $1+1+1+1$. This page contains the generating
functions of the numbers of partitions with various restrictions on the parts. It also contains Euler's theorem and Glaisher's theorem,
which say that two different restrictions lead to the same number of partitions.

This page contains the following statements.

* {prf:ref}`def-integer-partition`: partitions of integers.
* {prf:ref}`prop-partitions-compositions`: partitions and compositions.
* {prf:ref}`prop-partition-remove-part`: removing a part.
* {prf:ref}`def-infinite-product-power-series`: infinite sums and products of formal power series.
* {prf:ref}`thm-partition-weights`: the generating function for sums of weights of partitions.
* {prf:ref}`thm-restricted-partitions`: the generating functions for restrictions on the parts.
* {prf:ref}`cor-partition-generating-function`: the generating function of the numbers of all partitions.
* {prf:ref}`thm-glaisher`: Glaisher's theorem.
* {prf:ref}`cor-euler-odd-distinct`: Euler's theorem on partitions into odd parts and into distinct parts.
* {prf:ref}`ex-partitions-of-five`: the partitions of $5$.

Partitions of sets are defined in {prf:ref}`def-set-partition`. The numbers of elements of the blocks of a partition of a set with
$n$ elements form a partition of the integer $n$. The page about [Bell numbers](#sec-bell-numbers) contains the number of the partitions of a set that lead to
a given partition of $n$.

:::{prf:definition} Partition of an integer
:label: def-integer-partition

Let $n\geq0$ be an integer. A *partition* of $n$ is a finite multiset $\lambda$ of positive integers whose sum is $n$. The elements
of $\lambda$ are called the *parts* of $\lambda$. For every integer $i\geq1$ let $m_i(\lambda)$ be the number of times that $i$
occurs in $\lambda$. The number of the partitions of $n$ is denoted by $p(n)$.
:::

So a partition $\lambda$ of $n$ is given by the integers $m_i(\lambda)\geq0$ with $\sum_{i\geq1}i\,m_i(\lambda)=n$. We write partitions as
sums, usually with decreasing summands. The only partition of $0$ is the empty multiset, and hence $p(0)=1$. The next values are $p(1)=1$,
$p(2)=2$, $p(3)=3$, $p(4)=5$, $p(5)=7$, $p(6)=11$, and $p(7)=15$.

:::{prf:proposition} Partitions and compositions
:label: prop-partitions-compositions

Let $n\geq0$. The map that sends a composition of $n$ to the multiset of its parts is a surjective map from the set of the compositions of
$n$ to the set of the partitions of $n$. In particular, there are only finitely many partitions of $n$.
:::

:::{prf:proof}
If we write the parts of a partition of $n$ in some order, then we get a composition of $n$. So the map is surjective. There are only
finitely many compositions of $n$. For $n\geq1$ this is {prf:ref}`thm-number-of-compositions`, and for $n=0$ the empty sequence is the
only composition.
:::

So $p(n)\leq2^{n-1}$ for $n\geq1$.

:::{prf:proposition} Removing a part
:label: prop-partition-remove-part

Let $1\leq a\leq n$ be integers. If we remove $a$ once from a partition of $n$ that contains $a$, then we get a partition of $n-a$. This
is a bijection from the set of the partitions of $n$ in which $a$ occurs to the set of the partitions of $n-a$. So $a$ occurs in exactly
$p(n-a)$ partitions of $n$.
:::

:::{prf:proof}
The inverse map adds $a$ once to a partition of $n-a$.
:::

For the generating functions we need sums and products of infinitely many formal power series.

:::{prf:definition} Infinite sums and products of formal power series
:label: def-infinite-product-power-series

Let $R$ be a commutative ring with $1$, and let $(g_i)_{i\in I}$ be a family of formal power series in $R[[x]]$. Suppose that for every
$n\geq0$ the set $I_n$ of all $i\in I$ for which $g_i$ has a nonzero coefficient in some degree $\leq n$ is finite.

1. The *sum* $\sum_{i\in I}g_i$ is the formal power series whose coefficient of $x^n$ is the sum of the coefficients of $x^n$ in
   the series $g_i$ with $i\in I_n$.
1. Suppose that all series $g_i$ have the constant term $0$. The *product* $\prod_{i\in I}(1+g_i)$ is the formal power series
   whose coefficient of $x^n$ is the coefficient of $x^n$ in the finite product $\prod_{i\in I_n}(1+g_i)$.
:::

If $J$ is a finite subset of $I$ that contains $I_n$, then the sums over $J$ and over $I_n$ have the same coefficients up to the degree
$n$, and so do the products, because the series $g_i$ with $i\in J\setminus I_n$ contain only powers of $x$ with exponents greater than
$n$. So we can compute with infinite sums and products as with finite ones: their terms can be put in any order and into groups, and
$\prod_i(1+g_i)\cdot\prod_i(1+h_i)=\prod_i(1+g_i)(1+h_i)$. A series $1+g$ with constant term $1$ has the inverse $\sum_{j\geq0}(-g)^j$. So
$\prod_i(1+g_i)^{-1}$ is the inverse of $\prod_i(1+g_i)$.

:::{prf:theorem} Weights of partitions
:label: thm-partition-weights

Let $R$ be a commutative ring with $1$, and let $f(i,j)\in R$ for all integers $i,j\geq1$. For a partition $\lambda$ let $f(\lambda)$ be
the product of the elements $f(i,m_i(\lambda))$ over the integers $i$ that occur in $\lambda$. Then in $R[[x]]$

$$
\sum_{n=0}^\infty\Bigl(\sum_{\lambda}f(\lambda)\Bigr)x^n=\prod_{i=1}^\infty\Bigl(1+\sum_{j=1}^\infty f(i,j)\,x^{ij}\Bigr),
$$

where the inner sum on the left-hand side is over all partitions $\lambda$ of $n$.
:::

:::{prf:proof}
The series $g_i=\sum_{j\geq1}f(i,j)x^{ij}$ contains only powers of $x$ with exponents at least $i$. So the product exists, and its
coefficient of $x^n$ is the coefficient of $x^n$ in $\prod_{i=1}^n(1+g_i)$. Let $f(i,0)=1$. If we expand the finite product, we see that
this coefficient is the sum of the products $f(1,j_1)\,f(2,j_2)\cdots f(n,j_n)$ over all integers $j_1,\dots,j_n\geq0$ with
$\sum_{i=1}^ni\,j_i=n$. The parts of a partition of $n$ are at most $n$. So these sequences $(j_1,\dots,j_n)$ are the sequences
$(m_1(\lambda),\dots,m_n(\lambda))$ for the partitions $\lambda$ of $n$, and the product that belongs to $\lambda$ is $f(\lambda)$.
:::

:::{prf:theorem} Restrictions on the parts
:label: thm-restricted-partitions

1. Let $S$ be a set of positive integers, and let $a(n)$ be the number of the partitions of $n$ all of whose parts are in $S$. Then

   $$
   \sum_{n=0}^\infty a(n)\,x^n=\prod_{i\in S}\frac1{1-x^i}.
   $$

1. Let $m\geq1$ be an integer, and let $b(n)$ be the number of the partitions of $n$ in which every part occurs fewer than $m$ times.
   Then

   $$
   \sum_{n=0}^\infty b(n)\,x^n=\prod_{i=1}^\infty\bigl(1+x^i+x^{2i}+\dots+x^{(m-1)i}\bigr).
   $$
:::

:::{prf:proof}
We apply {prf:ref}`thm-partition-weights` to the ring of integers.

(1) Let $f(i,j)=1$ for $i\in S$ and $f(i,j)=0$ for $i\notin S$. Then $f(\lambda)$ is $1$ if all parts of $\lambda$ are in $S$, and it is
$0$ otherwise. For $i\in S$ the factor on the right-hand side is $1+x^i+x^{2i}+\dots=\frac1{1-x^i}$, and for $i\notin S$ it is $1$.

(2) Let $f(i,j)=1$ for $j<m$ and $f(i,j)=0$ for $j\geq m$. Then $f(\lambda)$ is $1$ if every part of $\lambda$ occurs fewer than $m$
times, and it is $0$ otherwise.
:::

:::{prf:corollary} Generating function of the numbers of partitions
:label: cor-partition-generating-function

We have

$$
\sum_{n=0}^\infty p(n)\,x^n=\prod_{i=1}^\infty\frac1{1-x^i}.
$$
:::

:::{prf:proof}
This is {prf:ref}`thm-restricted-partitions` (1) for the set $S$ of all positive integers.
:::

:::{prf:theorem} Glaisher's theorem
:label: thm-glaisher

Let $n\geq0$ and $m\geq1$ be integers. The number of the partitions of $n$ in which no part is divisible by $m$ is equal to the number of
the partitions of $n$ in which every part occurs fewer than $m$ times.
:::

:::{prf:proof}
If $m=1$, then in both cases only the empty partition of $0$ is allowed. Let $m\geq2$. We construct a bijection between the two sets of
partitions. Every positive integer can be written in exactly one way as $i\,m^s$ with integers $i\geq1$ and $s\geq0$ such that $i$ is not
divisible by $m$.

Let $\lambda$ be a partition of $n$ in which no part is divisible by $m$. For every integer $i\geq1$ that is not divisible by $m$ we write
the number $m_i(\lambda)$ in base $m$, that is, $m_i(\lambda)=\sum_{s\geq0}d_{i,s}m^s$ with digits $0\leq d_{i,s}<m$. Let $\mu$ be the
multiset in which $i\,m^s$ occurs $d_{i,s}$ times for all $i$ and $s$. Then every element of $\mu$ occurs fewer than $m$ times, and the
sum of $\mu$ is

$$
\sum_i\sum_{s\geq0}d_{i,s}\,i\,m^s=\sum_ii\,m_i(\lambda)=n.
$$

Conversely, let $\mu$ be a partition of $n$ in which every part occurs fewer than $m$ times. Then there is exactly one partition $\lambda$
of $n$ that is sent to $\mu$. It is given by $m_i(\lambda)=\sum_{s\geq0}m_{im^s}(\mu)\,m^s$ for all $i$ that are not divisible by $m$,
because the digits of an integer in base $m$ are uniquely determined.
:::

The theorem also follows from {prf:ref}`thm-restricted-partitions`. The product of the factors $\frac1{1-x^i}$ over all $i\geq1$ that
are not divisible by $m$ is equal to

$$
\prod_{i=1}^\infty\frac{1-x^{im}}{1-x^i}=\prod_{i=1}^\infty\bigl(1+x^i+\dots+x^{(m-1)i}\bigr).
$$

:::{prf:corollary} Euler's theorem on odd and distinct parts
:label: cor-euler-odd-distinct

For every integer $n\geq0$ there are as many partitions of $n$ into odd parts as partitions of $n$ into distinct parts.
:::

:::{prf:proof}
This is {prf:ref}`thm-glaisher` for $m=2$.
:::

:::{prf:example} Partitions of five
:label: ex-partitions-of-five

The seven partitions of $5$ are $5$, $4+1$, $3+2$, $3+1+1$, $2+2+1$, $2+1+1+1$, and $1+1+1+1+1$.

There are three partitions into odd parts, namely $5$, $3+1+1$, and $1+1+1+1+1$, and there are three partitions into distinct parts,
namely $5$, $4+1$, and $3+2$. The bijection in the proof of {prf:ref}`thm-glaisher` for $m=2$ sends $5$ to $5$ and $3+1+1$ to $3+2$. It
sends $1+1+1+1+1$ to $4+1$, because $5=2^2+1$.

For $m=3$ there are five partitions without parts that are divisible by $3$, namely $5$, $4+1$, $2+2+1$, $2+1+1+1$, and $1+1+1+1+1$. There
are also five partitions in which every part occurs at most twice, namely $5$, $4+1$, $3+2$, $3+1+1$, and $2+2+1$. The bijection sends
$2+1+1+1$ to $3+2$ and $1+1+1+1+1$ to $3+1+1$, and it does not change the other three partitions.
:::

% history

The theory of partitions begins with Euler, apart from some unpublished work of Leibniz (Notes to Chapter 1 of {cite}`Stanley2012`). Euler
wrote that the problem had been proposed to him by Naudé, who had asked in how many ways a number is a sum of a given number of parts,
first with different parts and then without this condition (Section 1 of {cite}`Euler1753Partitione`). The generating function of
{prf:ref}`cor-partition-generating-function` is in a paper that Euler presented to the Academy of St. Petersburg on 6 April 1741 and
in a letter to Nicolaus Bernoulli of 1 September 1742 (Section 2 of {cite}`Bell2005`). The sixteenth chapter of Euler's book of 1748 on the
analysis of the infinite is about partitions as well (Section 1 of {cite}`Pak2006`). It has the generating function and
{prf:ref}`cor-euler-odd-distinct`, which Euler proves there with infinite products (§§324–326, pp. 270–272 of {cite}`Euler1748`).

Euler's paper on the partition of numbers was presented in 1750 and printed in 1753 (Section 5 of {cite}`Bell2005`). It contains
{prf:ref}`cor-euler-odd-distinct` with a proof by infinite products, and Euler listed the ten partitions of $10$ of each kind
(Section 47 of {cite}`Euler1753Partitione`).

Glaisher published his generalisation in 1883. He wrote that he did not think that the theorem had been remarked before, and he proved it
by the conversion of the numbers of repetitions into base $m$ (Sections 1 and 4 of {cite}`Glaisher1883`). The proof on this page is his proof.
At about the same time Franklin found the theorem too. Sylvester reported it in his long paper on partitions, with an extension in which a
given number of parts may be divisible by $m$ (Article 19 of {cite}`Sylvester1882`).

{prf:ref}`thm-partition-weights` is taken from Mathlib. Stanley's book has the case in which all elements $f(i,j)$ are $0$ or $1$
(Corollary 1.8.2 of {cite}`Stanley2012`).

% formalisation-note

The definition of partitions and their first properties are formalised in Mathlib by Bhavik Mehta in the file
`Partition/Basic.lean` of the folder `Mathlib/Combinatorics/Enumerative`. The generating functions and Glaisher's theorem
are due to Weiyi Wang, in the files `Partition/GenFun.lean` and `Partition/Glaisher.lean`. Glaisher's theorem is proved
there with generating functions and not with the bijection on this page.
