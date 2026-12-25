(sec-p-series)=
# The $p$-series

The $p$-series is the series of the powers $n^{-p}$ of the positive integers $n$ with a fixed real exponent $-p$. It converges if and only if $p>1$. This follows from Cauchy's condensation test, which replaces a series with decreasing terms by the series of its terms at the powers of $2$, each multiplied by its index.

For example, $\sum_{n\geq1}\frac1{n^2}$ converges and the harmonic series $\sum_{n\geq1}\frac1n$ diverges. The condensation test replaces the first of them by the series of the numbers $2^k\cdot\frac1{4^k}=2^{-k}$ with $k\in\mathbb{N}$, and the second one by the series all of whose terms are $1$.

This page contains

* Cauchy's condensation test ({prf:ref}`lem-cauchy-condensation`);
* the powers of a positive integer with rational exponents ({prf:ref}`def-rational-powers`) and with real exponents ({prf:ref}`def-real-powers`), and the rules for them ({prf:ref}`prop-rational-powers` and {prf:ref}`prop-real-powers`);
* the exponents for which the $p$-series converges ({prf:ref}`thm-p-series`), and the case of integer exponents ({prf:ref}`cor-p-series-integer`);
* a lower bound for the partial sums of the harmonic series, which tend to infinity ({prf:ref}`thm-harmonic-series`).

Summable families are defined on [](#sec-summable-families). All series on this page have nonnegative terms, so by {prf:ref}`lem-nonnegative-families` their convergence is the summability of the family of their terms.

:::{prf:lemma} Cauchy's condensation test
:label: lem-cauchy-condensation

Let $f$ be a family of nonnegative real numbers indexed by $\mathbb{N}$ such that $f(n)\leq f(m)$ if $0<m\leq n$. Then $f$ is summable if and only if the family of the numbers $2^kf(2^k)$ with $k\in\mathbb{N}$ is summable.
:::

:::{prf:proof}
Let $m\geq1$. There are $2^j$ integers $n$ with $2^j\leq n<2^{j+1}$, and for each of them $f(n)\leq f(2^j)$. There are also $2^j$ integers $n$ with $2^j<n\leq2^{j+1}$, and for each of them $f(n)\geq f(2^{j+1})$. We add these inequalities for $j=0,\ldots,m-1$ and get
$$
\sum_{n=1}^{2^m-1}f(n)\leq\sum_{j=0}^{m-1}2^jf(2^j),\qquad
\sum_{n=2}^{2^m}f(n)\geq\sum_{j=0}^{m-1}2^jf(2^{j+1})=\frac12\sum_{j=1}^{m}2^jf(2^j).
$$
So the finite sums of one of the two families have a common upper bound if and only if those of the other one do, and the claim follows from {prf:ref}`lem-nonnegative-families` (1).
:::

:::{prf:definition} Rational powers of a positive integer
:label: def-rational-powers

Let $n\geq1$ be an integer. For an integer $k\geq1$ let $n^{1/k}$ be the positive real number whose $k$-th power is $n$. There is exactly one, because $x\mapsto x^k$ is a strictly increasing bijection of $[0,\infty)$ onto itself ({prf:ref}`thm-extended-multiplication`). Let $r$ be a rational number, and write $r=\frac ak$ with integers $a$ and $k\geq1$. The *rational power* $n^r$ is the integer power $(n^{1/k})^a$.
:::

The number $n^r$ does not depend on the choice of $a$ and $k$, by part (1) of the next proposition.

:::{prf:proposition} Rules for rational powers
:label: prop-rational-powers

Let $n\geq1$ be an integer, and let $r$ and $s$ be rational numbers.

1. If $\frac ak=\frac bl$ with integers $a,b$ and $k,l\geq1$, then $(n^{1/k})^a=(n^{1/l})^b$.
1. The power $n^r$ is positive, and $1^r=1$. If $r$ is an integer, $n^r$ is the usual integer power.
1. We have $n^{r+s}=n^rn^s$ and $n^{-r}=\frac1{n^r}$.
1. If $r\leq s$, then $n^r\leq n^s$. If $n\geq2$ and $r<s$, then $n^r<n^s$.
1. For every integer $k\geq0$ we have $(n^k)^r=n^{kr}$.

:::

:::{prf:proof}
(1) Let $c=n^{1/(kl)}$. The number $c^l$ is positive and its $k$-th power is $n$, so $c^l=n^{1/k}$. In the same way $c^k=n^{1/l}$. Since $al=bk$, we get $(n^{1/k})^a=c^{al}=c^{bk}=(n^{1/l})^b$.

(2) This follows from the definition, with $k=1$ for the last claim.

(3) By (1) we may write $r$ and $s$ with the same denominator $k$. Then both claims are rules for integer powers of $n^{1/k}$.

(4) Since $n^s=n^rn^{s-r}$ by (3), it is enough to show that $n^t\geq1$ for rational $t\geq0$, and that $n^t>1$ if $n\geq2$ and $t>0$. The function $x\mapsto x^k$ is strictly increasing on $[0,\infty)$, so $n^{1/k}\geq1$, and $n^{1/k}>1$ if $n\geq2$. The integer powers of $n^{1/k}$ with positive exponents have the same property.

(5) For $k=0$ both sides are $1$. Let $k\geq1$ and $r=\frac al$ with $l\geq1$. The number $(n^{1/l})^k$ is positive and its $l$-th power is $n^k$, so it is $(n^k)^{1/l}$. Hence $(n^k)^r=(n^{1/l})^{ka}=n^{kr}$.
:::

:::{prf:definition} Real powers of a positive integer
:label: def-real-powers

Let $n\geq1$ be an integer and let $p$ be a real number. The *real power* $n^p$ is the supremum of the rational powers $n^r$ with $r\in\mathbb{Q}$ and $r\leq p$.
:::

The supremum exists. Since $\mathbb{R}$ is Archimedean, there is an integer $m$ with $-m\leq p\leq m$, so the set of these powers contains $n^{-m}$, and $n^m$ is an upper bound of it by {prf:ref}`prop-rational-powers` (4). If $p$ is rational, the rational power $n^p$ is the greatest element of the set, so the two definitions of $n^p$ agree.

This power is also the number $\exp(p\ln n)$ with which powers are defined in {prf:ref}`prop-exponential-logarithm-powers` (3), and for complex exponents in {prf:ref}`lem-exponential-logarithm`. For a rational number $r=\frac ak$ the $k$-th power of the positive number $\exp(\frac1k\ln n)$ is $n$, so $\exp(r\ln n)=n^r$. The function $p\mapsto\exp(p\ln n)$ is increasing and continuous, so its value at $p$ is the supremum of its values at the rational numbers $r\leq p$.

:::{prf:proposition} Rules for real powers
:label: prop-real-powers

Let $n\geq1$ be an integer, and let $p$ and $q$ be real numbers.

1. The power $n^p$ is positive, and $1^p=1$. If $p$ is an integer, $n^p$ is the usual integer power.
1. If $p\leq q$, then $n^p\leq n^q$. If $n\geq2$ and $p<q$, then $n^p<n^q$.
1. We have $n^{p+q}=n^pn^q$ and $n^{-p}=\frac1{n^p}$. For every integer $k\geq0$ we have $(n^p)^k=n^{kp}=(n^k)^p$.
1. If $p\geq0$ and $m$ is an integer with $1\leq m\leq n$, then $m^p\leq n^p$, and so $n^{-p}\leq m^{-p}$.

:::

:::{prf:proof}
(1) This follows from {prf:ref}`prop-rational-powers` (2).

(2) The first claim is clear from the definition. If $n\geq2$ and $p<q$, there are rational numbers $r$ and $s$ with $p<r<s<q$ ({prf:ref}`prop-rationals-irrationals-dense`), and $n^p\leq n^r<n^s\leq n^q$ by the first claim and {prf:ref}`prop-rational-powers` (4).

(3) We first show that $n^p$ is also the supremum of the powers $n^r$ with $r\in\mathbb{Q}$ and $r<p$. This is clear if $p$ is irrational. Let $p$ be rational, and let $k\geq1$ be an integer. Then $n^{p-1/k}=\frac{n^p}{n^{1/k}}$. If $\delta=n^{1/k}-1\geq0$, then $n=(1+\delta)^k\geq1+k\delta$ by induction on $k$. So $0\leq\delta\leq\frac{n-1}k$, and $n^{p-1/k}$ is arbitrarily close to $n^p$ if $k$ is large.

The rational numbers $t<p+q$ are the sums $r+s$ of rational numbers $r<p$ and $s<q$. Indeed, for such a $t$ there is a rational number $r$ with $t-q<r<p$, and $s=t-r$ is smaller than $q$. So $n^{p+q}$ is the supremum of the products $n^rn^s$ with rational $r<p$ and $s<q$. Multiplication by a positive number preserves suprema, so this supremum is $n^pn^q$. The equation $n^{-p}=\frac1{n^p}$ follows from $n^pn^{-p}=n^0=1$, and $(n^p)^k=n^{kp}$ follows by induction on $k$. For $k=0$ we have $(n^k)^p=1=n^{kp}$. For $k\geq1$ the rational numbers $s\leq kp$ are the numbers $kr$ with $r\in\mathbb{Q}$ and $r\leq p$, and $(n^k)^r=n^{kr}$ by {prf:ref}`prop-rational-powers` (5). So $(n^k)^p=n^{kp}$.

(4) Let $r=\frac ak$ be rational with $r\leq p$ and $k\geq1$. If $r\leq0$, then $m^r\leq1\leq n^p$ by (2). If $r>0$, then $m^{1/k}\leq n^{1/k}$ because $x\mapsto x^k$ is strictly increasing on $[0,\infty)$, and so $m^r\leq n^r\leq n^p$. The supremum of the numbers $m^r$ is therefore at most $n^p$. The second claim follows with (3).
:::

:::{prf:theorem} Convergence of the $p$-series
:label: thm-p-series

Let $p$ be a real number. The family of the numbers $n^{-p}$, where $n$ runs through the positive integers, is summable if and only if $p>1$.
:::

:::{prf:proof}
If $p\leq0$, then $n^{-p}\geq1$ for every $n\geq1$ by {prf:ref}`prop-real-powers` (2), and the family is not summable by {prf:ref}`prop-summable-tendsto-zero`.

Let $p>0$. Let $f(0)=0$, and let $f(n)=n^{-p}$ for $n\geq1$. The finite sums of $f$ are those of the family in the theorem. By {prf:ref}`lem-nonnegative-families` (1) one of the two families is summable if and only if the other one is. By {prf:ref}`prop-real-powers` (4) the family $f$ satisfies the hypothesis of {prf:ref}`lem-cauchy-condensation`. By the rules of {prf:ref}`prop-real-powers` (3),
$$
2^kf(2^k)=2^k(2^k)^{-p}=2^k2^{-kp}=(2^{1-p})^k
$$
for every $k\in\mathbb{N}$. If $p>1$, then $0<2^{1-p}<1$, and these numbers form a summable family by {prf:ref}`thm-geometric-series`. If $p\leq1$, they are all at least $1$, and they do not form a summable family by {prf:ref}`prop-summable-tendsto-zero`. So the claim follows from {prf:ref}`lem-cauchy-condensation`.
:::

:::{prf:corollary} Integer exponents
:label: cor-p-series-integer

Let $p\in\mathbb{N}$. The series $\sum_{n=1}^{\infty}\frac1{n^p}$ converges if and only if $p\geq2$.
:::

:::{prf:proof}
By {prf:ref}`prop-real-powers` the terms are the real powers $n^{-p}$. So the claim follows from {prf:ref}`thm-p-series` and {prf:ref}`lem-nonnegative-families` (3).
:::

:::{prf:theorem} The harmonic series
:label: thm-harmonic-series

Let $H_n=\sum_{k=1}^{n}\frac1k$ for $n\geq1$. Then $H_{2^m}\geq1+\frac m2$ for every $m\in\mathbb{N}$. So for every $y\in\mathbb{R}$ there is $N\in\mathbb{N}$ with $H_n>y$ for all $n\geq N$, and the family of the numbers $\frac1k$, where $k$ runs through the positive integers, is not summable.
:::

:::{prf:proof}
There are $2^m$ integers $k$ with $2^m<k\leq2^{m+1}$, and $\frac1k\geq\frac1{2^{m+1}}$ for each of them. So $H_{2^{m+1}}\geq H_{2^m}+\frac12$, and the first claim follows by induction on $m$, because $H_1=1$. The sequence $(H_n)$ is increasing, and it is not bounded because $\mathbb{R}$ is Archimedean, so the second claim follows. The numbers $H_n$ are finite sums of the family, and the last claim follows from {prf:ref}`lem-nonnegative-families` (1).
:::

% history

Cauchy's textbook of 1821 shows that the harmonic series diverges, although its terms tend to $0$ (Chapter VI, §1, pp. 127–128 of {cite}`Cauchy1821`). He gives two proofs, and the second one is the bound $H_{2^m}\geq1+\frac m2$ of {prf:ref}`thm-harmonic-series`. The condensation test is one of the theorems with which he treats the series of positive terms for which the root test is not decisive (Chapter VI, §2, Theorem 3, pp. 135–136 of {cite}`Cauchy1821`). The $p$-series is the example that he derives from it (Chapter VI, §2, Corollary to Theorem 3, p. 137 of {cite}`Cauchy1821`). The page follows these proofs, which are also those of Rudin. Cauchy assumes in the condensation test that each term is smaller than the one before it, and Rudin, who assumes only that the terms do not increase, treats the exponents $p\leq0$ of the $p$-series separately (Theorems 3.27 and 3.28 of {cite}`Rudin1976`). For integer exponents $p>1$ and for the harmonic series Bourbaki gives similar estimates (Chapter IV, §7, no. 1, Examples 3 and 4 of {cite}`Bourbaki1989`).

Powers with positive fractional exponents appear in the 14th century, in the work of Oresme, who also states the rules for them, and they were taken up again by Stifel, who has negative exponents too (Historical Note to Chapter V of {cite}`Bourbaki1989b`). Bourbaki defines the powers of a positive real number $a$ with real exponents as the values of the continuous homomorphism from the additive group of real numbers to the multiplicative group of positive real numbers that has the value $a$ at $1$ (Chapter V, §4, no. 1 of {cite}`Bourbaki1989b`). The definition by suprema on this page is that of an exercise of Rudin, for a real base greater than $1$, which also contains the rule for the sum of two exponents (Chapter 1, Exercise 6 of {cite}`Rudin1976`).

% formalisation-note

The statements on series are formalised in Mathlib, in the file `PSeries.lean` (Yury Kudryashov) of the folder `Analysis`, except the lower bound for $H_{2^m}$ in {prf:ref}`thm-harmonic-series`. The real powers of Mathlib are defined with the exponential function and the logarithm.
