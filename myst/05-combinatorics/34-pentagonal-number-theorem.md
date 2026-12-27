---
description: "Euler's pentagonal number theorem expands the infinite product of the factors 1 − xⁱ into a power series whose exponents are the pentagonal numbers. It leads to a recurrence for the numbers of partitions of integers."
---

(sec-pentagonal-number-theorem)=
# Euler's pentagonal number theorem

Euler's pentagonal number theorem is the expansion

$$
\prod_{i=1}^\infty(1-x^i)=1-x-x^2+x^5+x^7-x^{12}-x^{15}+x^{22}+x^{26}-\cdots
$$

of an infinite product into a power series. The exponents on the right-hand side are the pentagonal numbers $\frac{k(3k-1)}2$ for all
integers $k$. The product is the inverse of the generating function of the numbers of partitions from the page about [partitions of integers](#sec-integer-partitions).
So the theorem leads to a recurrence for these numbers.

This page contains the following statements.

* {prf:ref}`def-pentagonal-number`: pentagonal numbers.
* {prf:ref}`prop-pentagonal-numbers`: the order of the pentagonal numbers.
* {prf:ref}`lem-euler-telescoping`: a recurrence for certain infinite sums.
* {prf:ref}`thm-pentagonal-number-theorem`: the pentagonal number theorem.
* {prf:ref}`thm-pentagonal-number-theorem-analytic`: the theorem for complex numbers.
* {prf:ref}`cor-pentagonal-distinct-parts`: partitions into an even and into an odd number of distinct parts.
* {prf:ref}`cor-partition-recurrence`: Euler's recurrence for the numbers of partitions.
* {prf:ref}`ex-partition-recurrence`: some numbers of partitions.

Infinite sums and products of formal power series are defined in {prf:ref}`def-infinite-product-power-series`.

:::{prf:definition} Pentagonal number
:label: def-pentagonal-number

For every integer $k$ let

$$
g(k)=\frac{k(3k-1)}2.
$$

The numbers $g(k)$ are called *pentagonal numbers*.
:::

One of the integers $k$ and $3k-1$ is even, so $g(k)$ is an integer. For $k\geq1$ we have $g(k)=1+4+7+\dots+(3k-2)$ and
$g(-k)=\frac{k(3k+1)}2=g(k)+k$. The numbers $g(1),g(2),g(3),\dots$ are $1,5,12,22,35,\dots$. They count the dots in patterns that are made
of regular pentagons, and often only these numbers are called pentagonal. The numbers $g(-1),g(-2),g(-3),\dots$ are $2,7,15,26,40,\dots$.

:::{prf:proposition} Order of the pentagonal numbers
:label: prop-pentagonal-numbers

We have

$$
0=g(0)<g(1)<g(-1)<g(2)<g(-2)<g(3)<g(-3)<\cdots.
$$

In particular, the numbers $g(k)$ for $k\in\mathbb Z$ are nonnegative and pairwise different.
:::

:::{prf:proof}
We have $g(0)=0$. For $k\geq1$ we have $g(-k)-g(k)=k>0$, and for $k\geq0$ we have

$$
g(k+1)-g(-k)=\frac{(k+1)(3k+2)-k(3k+1)}2=2k+1>0.
$$

So the numbers increase in the order of the proposition.
:::

:::{prf:lemma} A recurrence for infinite sums
:label: lem-euler-telescoping

Let $x$ be the variable of the ring $\mathbb Z[[x]]$, or let $x$ be a complex number with $|x|<1$. In the second case let
$\prod_{i=1}^\infty(1-x^i)$ be the limit of the products $\prod_{i=1}^n(1-x^i)$. For every integer $k\geq1$ let

$$
A_k=\sum_{n=0}^\infty x^{kn}(1-x^k)(1-x^{k+1})\cdots(1-x^{k+n}).
$$

1. The sums $A_k$ and the product $\prod_{i=1}^\infty(1-x^i)$ exist. If $x$ is a complex number, then the sums converge absolutely, and
   the numbers $A_1,A_2,A_3,\dots$ are bounded.
1. We have $\prod_{i=1}^\infty(1-x^i)=1-x-x^2A_1$.
1. We have $A_k=1-x^{2k+1}-x^{3k+2}A_{k+1}$ for all $k\geq1$.
1. For every $m\geq1$

   $$
   \prod_{i=1}^\infty(1-x^i)=\sum_{k=-(m-1)}^{m}(-1)^kx^{g(k)}+(-1)^mx^{g(-m)}A_m.
   $$
:::

:::{prf:proof}
Let $P_n=(1-x)(1-x^2)\cdots(1-x^n)$ for $n\geq0$. Then $P_n-P_{n-1}=-x^nP_{n-1}$ for $n\geq1$, and hence

$$
P_n=1-\sum_{j=1}^nx^jP_{j-1}.
$$

(1) For formal power series this is clear, because the summand of $A_k$ with the index $n$ contains only powers of $x$ with exponents at
least $kn$. Let $x$ be a complex number, let $r=|x|$, and let $C=\exp\bigl(\sum_{i\geq1}r^i\bigr)$. Since $1+t\leq e^t$ for real $t$, the
absolute value of a product of finitely many factors $1-x^i$ with different $i\geq1$ is at most $\prod_i(1+r^i)\leq C$. So the summands of
$A_k$ have absolute values of at most $Cr^{kn}\leq Cr^n$. Hence the series converges absolutely, and $|A_k|\leq\frac C{1-r}$ for all
$k\geq1$. Since $|x^jP_{j-1}|\leq Cr^j$, the sequence $(P_n)$ converges as well.

In the rest of the proof we only split and join sums that exist. In the case of complex numbers they converge absolutely.

(2) The equation for $P_n$ gives

$$
\prod_{i=1}^\infty(1-x^i)=1-\sum_{j=1}^\infty x^jP_{j-1}=1-x-x^2\sum_{n=0}^\infty x^nP_{n+1}=1-x-x^2A_1.
$$

(3) Let $Q_n=(1-x^{k+1})(1-x^{k+2})\cdots(1-x^{k+n})$ for $n\geq0$. Then

$$
A_k=\sum_{n=0}^\infty x^{kn}(1-x^k)Q_n=\sum_{n=0}^\infty x^{kn}Q_n-\sum_{n=1}^\infty x^{kn}Q_{n-1}=1+\sum_{n=1}^\infty x^{kn}(Q_n-Q_{n-1}).
$$

Since $Q_n-Q_{n-1}=-x^{k+n}Q_{n-1}$, we get

$$
A_k=1-\sum_{n=1}^\infty x^{kn+k+n}Q_{n-1}=1-x^{2k+1}-\sum_{n=0}^\infty x^{(k+1)n+3k+2}Q_{n+1}.
$$

We have $Q_{n+1}=(1-x^{k+1})(1-x^{k+2})\cdots(1-x^{k+1+n})$, so the last sum is $x^{3k+2}A_{k+1}$.

(4) We use induction on $m$. For $m=1$ the equation is (2), because $g(0)=0$, $g(1)=1$, and $g(-1)=2$. For the step from $m$ to $m+1$ we
use (3) and get

$$
(-1)^mx^{g(-m)}A_m=(-1)^mx^{g(-m)}+(-1)^{m+1}x^{g(-m)+2m+1}+(-1)^{m+1}x^{g(-m)+3m+2}A_{m+1}.
$$

We have $g(-m)+2m+1=g(m+1)$ and

$$
g(-m)+3m+2=\frac{3m^2+7m+4}2=\frac{(m+1)(3m+4)}2=g(-(m+1)).
$$

This proves the equation for $m+1$.
:::

:::{prf:theorem} Pentagonal number theorem
:label: thm-pentagonal-number-theorem

Let $R$ be a commutative ring with $1$. Then in $R[[x]]$

$$
\prod_{i=1}^\infty(1-x^i)=\sum_{k\in\mathbb Z}(-1)^kx^{g(k)}.
$$
:::

:::{prf:proof}
It is enough to prove the equation for $R=\mathbb Z$. By {prf:ref}`prop-pentagonal-numbers` the numbers $g(k)$ are different, and
$g(-m)$ tends to infinity for $m\to\infty$. So the sum exists. The last term of the equation of {prf:ref}`lem-euler-telescoping` (4)
contains only powers of $x$ with exponents at least $g(-m)$. Since $m$ can be chosen as large as we want, the two sides of the theorem
have the same coefficients.
:::

:::{prf:theorem} The theorem for complex numbers
:label: thm-pentagonal-number-theorem-analytic

Let $x$ be a complex number with $|x|<1$. Then the sequence of the products $\prod_{i=1}^n(1-x^i)$ converges, the sum
$\sum_{k\in\mathbb Z}(-1)^kx^{g(k)}$ converges absolutely, and

$$
\lim_{n\to\infty}\prod_{i=1}^n(1-x^i)=\sum_{k\in\mathbb Z}(-1)^kx^{g(k)}.
$$
:::

:::{prf:proof}
By {prf:ref}`prop-pentagonal-numbers` the numbers $g(k)$ are different nonnegative integers. So the sum converges absolutely,
because the geometric series $\sum_{n\geq0}|x|^n$ converges. The products converge by {prf:ref}`lem-euler-telescoping` (1). In the
equation of {prf:ref}`lem-euler-telescoping` (4) the numbers $A_m$ are bounded, and $x^{g(-m)}$ tends to $0$ for $m\to\infty$. So the
theorem follows.
:::

:::{prf:corollary} Even and odd numbers of distinct parts
:label: cor-pentagonal-distinct-parts

Let $n\geq0$, let $e(n)$ be the number of the partitions of $n$ into an even number of distinct parts, and let $o(n)$ be the number of the
partitions of $n$ into an odd number of distinct parts. Then $e(n)-o(n)=(-1)^k$ if $n=g(k)$ for an integer $k$, and $e(n)=o(n)$ if $n$ is
not a pentagonal number.
:::

:::{prf:proof}
We apply {prf:ref}`thm-partition-weights` with $f(i,1)=-1$ and $f(i,j)=0$ for $j\geq2$. Then $f(\lambda)=0$ if a part occurs more than
once in $\lambda$, and otherwise $f(\lambda)=(-1)^l$, where $l$ is the number of parts of $\lambda$. So

$$
\sum_{n=0}^\infty\bigl(e(n)-o(n)\bigr)x^n=\prod_{i=1}^\infty(1-x^i).
$$

The assertion follows if we compare the coefficients with those in {prf:ref}`thm-pentagonal-number-theorem`. By
{prf:ref}`prop-pentagonal-numbers` there is at most one $k$ with $n=g(k)$.
:::

For example, the partitions of $6$ into distinct parts are $6$, $5+1$, $4+2$, and $3+2+1$, so $e(6)=o(6)=2$. The partitions of $5$ into
distinct parts are $5$, $4+1$, and $3+2$, so $e(5)-o(5)=1$, and $5=g(2)$.

:::{prf:corollary} Euler's recurrence for the numbers of partitions
:label: cor-partition-recurrence

For every integer $n\geq1$

$$
p(n)=\sum_{k\geq1}(-1)^{k-1}\bigl(p(n-g(k))+p(n-g(-k))\bigr),
$$

where $p(m)=0$ for $m<0$.
:::

:::{prf:proof}
By {prf:ref}`thm-pentagonal-number-theorem` and {prf:ref}`cor-partition-generating-function` the product of the series
$\sum_{k\in\mathbb Z}(-1)^kx^{g(k)}$ and $\sum_{n\geq0}p(n)x^n$ is $1$. For $n\geq1$ the coefficient of $x^n$ in this product is
$\sum_{k\in\mathbb Z}(-1)^kp(n-g(k))=0$. The term for $k=0$ is $p(n)$.
:::

So $p(n)=p(n-1)+p(n-2)-p(n-5)-p(n-7)+p(n-12)+p(n-15)-\cdots$. The sum has only about $\sqrt{8n/3}$ terms that are not $0$.

:::{prf:example} Numbers of partitions
:label: ex-partition-recurrence

We start with $p(0)=1$, $p(1)=1$, $p(2)=2$, $p(3)=3$, and $p(4)=5$. Then the recurrence gives

$$
\begin{aligned}
p(5)&=p(4)+p(3)-p(0)=5+3-1=7,\\
p(6)&=p(5)+p(4)-p(1)=7+5-1=11,\\
p(7)&=p(6)+p(5)-p(2)-p(0)=11+7-2-1=15,\\
p(8)&=p(7)+p(6)-p(3)-p(1)=15+11-3-1=22.
\end{aligned}
$$
:::

% history

Euler found the expansion by multiplying out many factors, and then he had no proof for almost ten years. It is first mentioned in a
letter that Daniel Bernoulli wrote to him on 28 January 1741. Euler stated it without proof in a paper that he presented on 6 April 1741,
and again in letters to Nicolaus Bernoulli, Goldbach, and d'Alembert and in his book of 1748 on the analysis of the infinite
(Section 2 of {cite}`Bell2005`). The book also gives the coefficients of the recurrence of {prf:ref}`cor-partition-recurrence`
(§§323–324, pp. 269–270 of {cite}`Euler1748`). In the paper on the partition of numbers he used it for the recurrence of
{prf:ref}`cor-partition-recurrence` and tested it for $p(30)=5604$ (Section 41 of {cite}`Euler1753Partitione`). The same paper contains
{prf:ref}`cor-pentagonal-distinct-parts` as a remark (Section 46 of {cite}`Euler1753Partitione`).

Euler sent a proof to Goldbach on 9 June 1750 (Section 3 of {cite}`Bell2005`) and published it in 1760 {cite:p}`Euler1760`. This is the proof on
this page. In the title of that paper he spoke of a theorem on the sums of the divisors, because the expansion leads to a recurrence of
the same form for the sum of the divisors of $n$. A later paper of Euler contains two proofs, and the first of them differs only a little
from this one (Section 3 of {cite}`Bell2005`).

Franklin gave a proof without power series. He paired off the partitions of $n$ into an even and into an odd number of distinct parts by
moving the smallest part or a diagonal of the diagram, and this proves {prf:ref}`cor-pentagonal-distinct-parts` directly. Sylvester
described the method in his long paper on partitions (Article 12 of {cite}`Sylvester1882`), and Stanley's book gives the proof in this form
(Proposition 1.8.7 of {cite}`Stanley2012`).

% formalisation-note

The theorem is formalised in Mathlib by Weiyi Wang in the files `Basic.lean`, `Ring.lean`, `PowerSeries.lean`, and
`EulerFunction.lean` of the folder `Mathlib/Combinatorics/Enumerative/Pentagonal`. The proof there is also Euler's proof.
The identities of {prf:ref}`lem-euler-telescoping` are proved there in `Ring.lean` for topological rings, and they are then
applied to formal power series and to complete normed rings.
