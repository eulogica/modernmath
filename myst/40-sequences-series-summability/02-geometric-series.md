(sec-geometric-series)=
# Geometric series

In a geometric series each term is obtained from the one before it by multiplication by a fixed number, the ratio. A geometric series of real numbers with first term $1$ converges if and only if the absolute value of the ratio is smaller than $1$. The family of its terms is then summable. The powers of an element of norm smaller than $1$ also form a summable family in division rings with a multiplicative norm and in complete normed rings. Series that are not summable as families can still converge if their signs alternate, or if the partial sums of a related series are bounded.

For example, $1+\frac12+\frac14+\frac18+\cdots=2$, and $1-\frac12+\frac14-\frac18+\cdots=\frac23$. The series $1-\frac12+\frac13-\frac14+\cdots$ is not geometric, and it converges because its terms alternate in sign and decrease in absolute value to $0$.

This page contains

* the sum of the powers of a real number of absolute value smaller than $1$ ({prf:ref}`thm-geometric-series`);
* the comparison of a family with a geometric series, in the real numbers and in groups with a seminorm ({prf:ref}`prop-geometric-comparison`);
* geometric series in normed division rings and in complete normed rings ({prf:ref}`thm-geometric-series-normed-ring`);
* Leibniz's test for alternating series ({prf:ref}`thm-alternating-series`), and Dirichlet's test for series of products ({prf:ref}`prop-dirichlet-test`).

Summable families and their sums are defined on [](#sec-summable-families). The partial sums of a series with the terms $u_0,u_1,\ldots$ are the sums $u_0+\cdots+u_{n-1}$ with $n\in\mathbb{N}$, and the series converges if the sequence of its partial sums does. As usual, $x^0=1$ in every ring with a unit, also for $x=0$. For an operator $A$ of norm smaller than $1$ on a Banach space, the sum of the powers of $A$ is the inverse of $I-A$ ({prf:ref}`prop-neumann-series`).

:::{prf:theorem} Sum of a geometric series
:label: thm-geometric-series

Let $r$ be a real number with $|r|<1$. The family of the powers $r^n$ with $n\in\mathbb{N}$ is summable, and
$$
\sum_{n\in\mathbb{N}}r^n=\frac1{1-r}.
$$
:::

:::{prf:proof}
Let $\varrho=|r|$. For every $n\in\mathbb{N}$ we have $(1-r)\sum_{k=0}^{n-1}r^k=1-r^n$. The same equation for $\varrho$ gives
$$
\sum_{k=N}^{M-1}\varrho^k=\varrho^N\,\frac{1-\varrho^{M-N}}{1-\varrho}\leq\frac{\varrho^N}{1-\varrho}
$$
for all natural numbers $N\leq M$.

The powers $\varrho^n$ tend to $0$. This is clear if $\varrho=0$. If $\varrho>0$, let $\delta=\frac1\varrho-1>0$. By induction on $n$ we have $(1+\delta)^n\geq1+n\delta$, so $\varrho^n\leq\frac1{1+n\delta}$, and this tends to $0$ because the order of $\mathbb{R}$ is Archimedean.

Let $a=\frac1{1-r}$ and $\varepsilon>0$, and choose $N$ with $\frac{2\varrho^N}{1-\varrho}<\varepsilon$. Let $G$ be a finite set of natural numbers that contains $0,\ldots,N-1$. Then
$$
a-\sum_{k\in G}r^k=\frac{r^N}{1-r}-\sum_{k\in G,\,k\geq N}r^k.
$$
The first term on the right has absolute value at most $\frac{\varrho^N}{1-\varrho}$, because $|1-r|\geq1-\varrho$, and so has the second one by the inequality above. So the left side has absolute value less than $\varepsilon$, and the family has the sum $a$.
:::

By {prf:ref}`prop-summable-series` the partial sums $1+r+\cdots+r^{n-1}$ also converge to $\frac1{1-r}$. If $|r|\geq1$, the powers $r^n$ do not tend to $0$. So their family is not summable by {prf:ref}`prop-summable-tendsto-zero`, and the series does not converge, because $r^n$ is the difference of two consecutive partial sums.

The next statements are about commutative groups with a seminorm. A *seminorm* on a commutative group $A$ is a function $x\mapsto\|x\|$ from $A$ to $[0,\infty)$ with $\|0\|=0$, $\|-x\|=\|x\|$, and $\|x+y\|\leq\|x\|+\|y\|$ for all $x,y\in A$. The pseudometric $(x,y)\mapsto\|x-y\|$ makes $A$ a commutative topological group. A net in $A$ is a Cauchy net if and only if its tails have arbitrarily small diameters, so by {prf:ref}`thm-complete-criteria` the topological group $A$ is complete if and only if it is complete as a pseudometric space.

:::{prf:proposition} Comparison with a geometric series
:label: prop-geometric-comparison

1. Let $m>1$ be a real number, and let $f\colon\mathbb{N}\to\mathbb{N}$ be a function with $f(i)\geq i$ for every $i$. Then the family of the numbers $\frac1{m^{f(i)}}$ with $i\in\mathbb{N}$ is summable.
1. Let $A$ be a commutative group with a seminorm, let $0\leq r<1$ and $C\geq0$ be real numbers, and let $f$ be a family in $A$ indexed by $\mathbb{N}$ with $\|f(n)\|\leq Cr^n$ for every $n$. Then the finite sums of $f$ form a Cauchy net. If $A$ is complete, $f$ is summable.

:::

:::{prf:proof}
(1) We have $0<\frac1{m^{f(i)}}\leq\bigl(\frac1m\bigr)^i$, and the powers of $\frac1m$ form a summable family by {prf:ref}`thm-geometric-series`. So the claim follows from {prf:ref}`lem-nonnegative-families` (2).

(2) By {prf:ref}`thm-geometric-series` the finite sums of the numbers $\|f(n)\|$ are at most $\frac C{1-r}$, so the family of these numbers is summable by {prf:ref}`lem-nonnegative-families` (1). Let $\varepsilon>0$. By {prf:ref}`thm-cauchy-criterion-sum` there is a finite set $s\subseteq\mathbb{N}$ such that $\bigl\|\sum_{n\in t}f(n)\bigr\|\leq\sum_{n\in t}\|f(n)\|<\varepsilon$ for every finite set $t\subseteq\mathbb{N}\setminus s$. So $f$ satisfies condition (3) of {prf:ref}`thm-cauchy-criterion-sum` in $A$, and both claims follow from that theorem.
:::

:::{prf:theorem} Geometric series in normed rings
:label: thm-geometric-series-normed-ring

1. Let $K$ be a division ring with a function $x\mapsto\|x\|$ from $K$ to $[0,\infty)$ such that $\|x\|=0$ if and only if $x=0$, and $\|x+y\|\leq\|x\|+\|y\|$ and $\|xy\|=\|x\|\,\|y\|$ for all $x,y\in K$. Let $K$ have the topology of the metric $(x,y)\mapsto\|x-y\|$. If $\xi\in K$ and $\|\xi\|<1$, then the family of the powers $\xi^n$ with $n\in\mathbb{N}$ has the sum $(1-\xi)^{-1}$.
1. Let $R$ be a ring, which need not have a unit, with a seminorm on its additive group such that $\|x\|=0$ only for $x=0$, and $\|xy\|\leq\|x\|\,\|y\|$ for all $x,y\in R$. Suppose that $R$ is complete. If $\xi\in R$ and $\|\xi\|<1$, then the family of the powers $\xi^{n+1}$ with $n\in\mathbb{N}$ is summable.

:::

:::{prf:proof}
(1) From $\|1\|^2=\|1\|\neq0$ we get $\|1\|=1$, and from $\|-1\|^2=\|1\|=1$ we get $\|-1\|=1$, so $\|-x\|=\|x\|$ for every $x\in K$. In particular $\xi\neq1$, and $\|1-\xi\|\geq1-\|\xi\|>0$. The proof of {prf:ref}`thm-geometric-series` is now valid with $\xi$ in the place of $r$ and with $\|\cdot\|$ in the place of $|\cdot|$, because $\|\xi^n\|=\|\xi\|^n$, and because $(1-\xi)\sum_{k=0}^{n-1}\xi^k=1-\xi^n$ gives $(1-\xi)^{-1}-\sum_{k=0}^{n-1}\xi^k=(1-\xi)^{-1}\xi^n$.

(2) We have $\|\xi^{n+1}\|\leq\|\xi\|^{n+1}=\|\xi\|\,\|\xi\|^n$, so {prf:ref}`prop-geometric-comparison` (2) applies with $r=C=\|\xi\|$.
:::

:::{prf:theorem} Leibniz's test
:label: thm-alternating-series

Let $f\colon\mathbb{N}\to\mathbb{R}$ be a decreasing function that tends to $0$. Then the partial sums $\sum_{i=0}^{n-1}(-1)^if(i)$ converge to a real number as $n$ tends to infinity.
:::

:::{prf:proof}
Since $f$ is decreasing and tends to $0$, its values are nonnegative. Let $s_n=\sum_{i=0}^{n-1}(-1)^if(i)$. For every $m$ we have

$$
\begin{aligned}
s_{2m+2}&=s_{2m}+f(2m)-f(2m+1)\geq s_{2m},\\
s_{2m+3}&=s_{2m+1}-f(2m+1)+f(2m+2)\leq s_{2m+1},
\end{aligned}
$$
and $s_{2m}\leq s_{2m}+f(2m)=s_{2m+1}\leq s_1=f(0)$. So the sequence of the numbers $s_{2m}$ is increasing and bounded above, and it converges to a real number $\ell$ by {prf:ref}`thm-monotone-convergence`, because $\mathbb{R}$ is Dedekind complete ({prf:ref}`ex-complete-linear-orders`). Since $s_{2m+1}=s_{2m}+f(2m)$ and $f(2m)$ tends to $0$, the numbers $s_{2m+1}$ converge to $\ell$ too.
:::

The family of the numbers $(-1)^if(i)$ need not be summable. For $f(i)=\frac1{i+1}$ it is not, as is shown at the beginning of [](#sec-summable-families). Leibniz's test is the case $E=\mathbb{R}$ and $z(i)=(-1)^i$ of the next statement.

:::{prf:proposition} Dirichlet's test
:label: prop-dirichlet-test

Let $E$ be a normed space over $\mathbb{R}$, let $f\colon\mathbb{N}\to\mathbb{R}$ be a decreasing function that tends to $0$, and let $z\colon\mathbb{N}\to E$ be a function for which there is a real number $b$ with $\bigl\|\sum_{i=0}^{n-1}z(i)\bigr\|\leq b$ for every $n$. Then the partial sums $\sum_{i=0}^{n-1}f(i)z(i)$ form a Cauchy sequence in $E$. If $E$ is a Banach space, they converge.
:::

:::{prf:proof}
The values of $f$ are nonnegative. Let $B_n=\sum_{i=0}^{n-1}z(i)$, so $z(i)=B_{i+1}-B_i$. For natural numbers $m<n$ we have
$$
\sum_{i=m}^{n-1}f(i)z(i)=f(n-1)B_n-f(m)B_m+\sum_{i=m+1}^{n-1}\bigl(f(i-1)-f(i)\bigr)B_i.
$$
Since $f$ is decreasing and $\|B_i\|\leq b$ for every $i$, the norm of this element is at most
$$
b\Bigl(f(n-1)+f(m)+\sum_{i=m+1}^{n-1}\bigl(f(i-1)-f(i)\bigr)\Bigr)=2bf(m),
$$
which tends to $0$ as $m$ tends to infinity.
:::

% history

The convergence of geometric series was known in antiquity (Historical Note to Chapter IV, p. 413 of {cite}`Bourbaki1989`). Leibniz observed that an alternating series converges if the absolute values of its terms decrease and tend to $0$ (Historical Note to Chapter IV, p. 413 of {cite}`Bourbaki1989`). Cauchy's textbook of 1821 has the first correct account of the principles of the theory (Historical Note to Chapter IV, p. 413 of {cite}`Bourbaki1989`). The geometric progression is Cauchy's first example. He computes its partial sums and deduces that it converges if the absolute value of the ratio is smaller than $1$, and that it diverges if the absolute value is greater than $1$ (Chapter VI, §1, p. 124 of {cite}`Cauchy1821`). With his criterion he then treats all ratios (Chapter VI, §1, pp. 126–127 of {cite}`Cauchy1821`). In the same chapter the root test is proved by a comparison with such a progression (Chapter VI, §2, Theorem 1, pp. 132–134 of {cite}`Cauchy1821`). The statement on alternating series is there with a proof for the series of the numbers $\pm\frac1n$, and Cauchy remarks that the argument is general (Chapter VI, §3, Theorem 3, pp. 144–145 of {cite}`Cauchy1821`).

Bourbaki gives the geometric series as an example of a summable family (Chapter IV, §7, no. 1, Example 1 of {cite}`Bourbaki1989`), and the proof of {prf:ref}`thm-alternating-series` is close to Bourbaki's (Chapter IV, §7, no. 6, Example of {cite}`Bourbaki1989`). The proof of {prf:ref}`prop-dirichlet-test` is Rudin's, who states the result for series of numbers and deduces Leibniz's test from it (Theorems 3.42 and 3.43 of {cite}`Rudin1976`). The geometric series of operators is named after C. Neumann, and its history is on [](#sec-invertible-operators).

% formalisation-note

The statements are formalised in Mathlib, in the files `Basic.lean` (Sébastien Gouëzel, Johannes Hölzl, Yury Kudryashov, and Patrick Massot) and `Normed.lean` (Anatole Dedecker, Sébastien Gouëzel, Yury Kudryashov, Dylan MacKenzie, and Patrick Massot) of the folder `Analysis/SpecificLimits`.
