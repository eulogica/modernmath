(sec-geometric-series)=
# Geometric series

A geometric series of real numbers converges when the absolute value of the common ratio is strictly less than one. The same closed form holds in a normed division ring, and a series dominated by a convergent geometric series has small tails.

This page contains the following statements.

* {prf:ref}`thm-geometric-series`: the sum of the powers of a real number.
* {prf:ref}`thm-geometric-series-normed-ring`: geometric series in a normed ring.
* {prf:ref}`prop-geometric-comparison`: comparison with a geometric series.
* {prf:ref}`thm-alternating-series`: Leibniz's test.
* {prf:ref}`prop-dirichlet-test`: Dirichlet's test.

Throughout, $\mathbb{N}$ contains $0$. For every real number $r$ and every integer $n\ge0$, the power $r^n$ is the product of $n$ factors equal to $r$, with the convention $r^0=1$, including the case $r=0$. Thus $0^n=0$ for every integer $n\ge1$. The sum of a family is the sum of {prf:ref}`def-tsum`, not the limit of the ordered partial sums. For a series indexed by $\mathbb{N}$, the ordered partial sums are the sums over the initial segments $\{0,\ldots,n-1\}$.

:::{prf:theorem} Sum of a geometric series
:label: thm-geometric-series

Let $r$ be a real number with $|r|<1$. The family $n\mapsto r^n$, indexed by $\mathbb{N}$, is summable, and its sum is $\frac{1}{1-r}$. If $0\le r<1$, the terms and the sum are nonnegative, so the same equality is the sum of the series in the nonnegative reals.
:::

:::{prf:proof}
The hypothesis $|r|<1$ forces $r\ne1$. For every integer $n\ge1$,

$$
(1-r)\sum_{k=0}^{n-1}r^k=1-r^n,
$$

because the product on the left is a telescoping sum. Thus $\sum_{k=0}^{n-1}r^k=(1-r^n)/(1-r)$.

The powers of $|r|$ tend to $0$. This is immediate if $r=0$. If $0<\varrho=|r|<1$, set $s=(1-\varrho)/\varrho$, so $s>0$ and $\varrho=1/(1+s)$. The inequality $(1+s)^n\ge1+ns$ holds for every integer $n\ge0$: it is equality for $n=0$, and if it holds for $n$ then $(1+s)^{n+1}\ge(1+ns)(1+s)=1+(n+1)s+ns^2\ge1+(n+1)s$. Hence $\varrho^n\le1/(ns)$ for $n\ge1$. The usual order of $\mathbb{R}$ is Archimedean ({prf:ref}`def-archimedean`), so for every $\varepsilon>0$ there is an integer $N>1/(\varepsilon s)$, and then $\varrho^n<\varepsilon$ for all $n\ge N$. Therefore $r^n\to0$, and the ordered partial sums tend to $1/(1-r)$.

Let $a=1/(1-r)$, and let $\varepsilon>0$. The identity above gives $\bigl|\sum_{k=0}^{M-1}r^k-a\bigr|=|r|^M/|1-r|$. Since $|1-r|\ge1-|r|$, this is at most $|r|^M/(1-|r|)$. Choose an integer $N\ge0$ such that $|r|^N/(1-|r|)<\varepsilon/2$. If $G$ is a finite set of natural numbers containing $\{0,\ldots,N-1\}$, choose an integer $M\ge N$ such that $G\subseteq\{0,\ldots,M-1\}$. The difference between the partial sum up to $M$ and the sum of the family over $G$ is a sum of powers $r^k$ with $k\ge N$, so its absolute value is at most

$$
\sum_{k=N}^{M-1}|r|^k=|r|^N\frac{1-|r|^{M-N}}{1-|r|}\le\frac{|r|^N}{1-|r|}<\frac{\varepsilon}2.
$$

The partial sum up to $M$ differs from $a$ by less than $\varepsilon/2$ as well. By the triangle inequality, the sum over $G$ differs from $a$ by less than $\varepsilon$. So the family has sum $a$ ({prf:ref}`def-has-sum`), and $a$ is the sum ({prf:ref}`def-tsum`).

If $0\le r<1$, every term is nonnegative and $a=1/(1-r)\ge1$ is nonnegative, so the equality is equally the sum computed in the nonnegative reals.
:::

:::{prf:theorem} Geometric series in a normed ring
:label: thm-geometric-series-normed-ring

1. Let $K$ be a division ring, not necessarily commutative, with a multiplicative norm: a function $\|\cdot\|$ from $K$ to the nonnegative reals such that $\|x\|=0$ if and only if $x=0$, $\|x+y\|\le\|x\|+\|y\|$, and $\|xy\|=\|x\|\,\|y\|$. Let $\xi\in K$ satisfy $\|\xi\|<1$. Then the family $n\mapsto\xi^n$, indexed by $\mathbb{N}$, has sum $(1-\xi)^{-1}$.
1. Let $R$ be a ring, not necessarily with a unit and not necessarily commutative, with a submultiplicative norm: $\|x\|=0$ if and only if $x=0$, $\|-x\|=\|x\|$, $\|x+y\|\le\|x\|+\|y\|$, and $\|xy\|\le\|x\|\,\|y\|$. Suppose that the metric $d(x,y)=\|x-y\|$ is complete. If $\|\xi\|<1$, the sequence defined by $u_0=\xi$ and $u_{n+1}=u_n\xi$ is summable.

:::

:::{prf:proof}
(1) Multiplicativity gives $\|1\|=\|1\|^2$, so $\|1\|$ is $0$ or $1$. It is not $0$, because $1\ne0$ in a division ring. Thus $\|1\|=1$, and $\xi\ne1$, so $1-\xi$ has an inverse. By induction, $\|\xi^n\|=\|\xi\|^n$. The scalar estimate in the proof of {prf:ref}`thm-geometric-series` gives $\|\xi\|^n\to0$. For $n\ge1$,

$$
\Bigl(\sum_{k=0}^{n-1}\xi^k\Bigr)(1-\xi)=1-\xi^n,
$$

so $\sum_{k=0}^{n-1}\xi^k=(1-\xi^n)(1-\xi)^{-1}$. The difference between this partial sum and $(1-\xi)^{-1}$ is $-\xi^n(1-\xi)^{-1}$, whose norm is $\|\xi\|^n\,\|(1-\xi)^{-1}\|$ and therefore tends to $0$.

Let $a=(1-\xi)^{-1}$ and let $\varepsilon>0$. Choose $N$ so that $\|\xi\|^N/(1-\|\xi\|)<\varepsilon/2$ and $\|\xi\|^N\,\|(1-\xi)^{-1}\|<\varepsilon/2$. If a finite set $G$ contains $\{0,\ldots,N-1\}$, and $M\ge N$ is large enough that $G$ is contained in $\{0,\ldots,M-1\}$, the difference between the partial sum up to $M$ and the sum over $G$ is a sum of terms $\xi^k$ with $k\ge N$. The triangle inequality and the finite geometric sum give it a norm at most $\|\xi\|^N/(1-\|\xi\|)<\varepsilon/2$. The partial sum up to $M$ differs from $a$ by a vector of norm less than $\varepsilon/2$. The triangle inequality puts the sum over $G$ at distance less than $\varepsilon$ from $a$. So the family has sum $a$.

(2) By induction, $\|u_n\|\le\|\xi\|^{n+1}$: the case $n=0$ is equality, and $\|u_{n+1}\|=\|u_n\xi\|\le\|u_n\|\,\|\xi\|$. Let $\varrho=\|\xi\|$, so $0\le\varrho<1$. If $t$ is a finite set of integers and every element of $t$ is at least $N$, choose $M$ large enough that $t$ is contained in $\{N,\ldots,M-1\}$. Then

$$
\Bigl\|\sum_{n\in t}u_n\Bigr\|\le\sum_{n\in t}\|u_n\|\le\sum_{n=N}^{M-1}\varrho^{n+1}=\varrho^{N+1}\frac{1-\varrho^{M-N}}{1-\varrho}\le\frac{\varrho^{N+1}}{1-\varrho}.
$$

The right-hand side tends to $0$ as $N$ grows, because $\varrho^N\to0$ as in {prf:ref}`thm-geometric-series`.

The norm makes the additive group of $R$ a commutative topological group: $d(x+x',y+y')\le d(x,y)+d(x',y')$ and $d(-x,-y)=d(x,y)$, so addition and inversion are continuous ({prf:ref}`def-topological-group`), and the topology is Hausdorff because the norm separates points. A Cauchy net in this group is a net whose tails have arbitrarily small diameter. The metric is complete, so such a net converges ({prf:ref}`thm-complete-criteria`). The additive group is therefore complete ({prf:ref}`def-raikov-weil-complete`). The estimate above is the vanishing condition of {prf:ref}`thm-cauchy-criterion-sum`, so $(u_n)$ is summable.
:::

:::{prf:proposition} Comparison with a geometric series
:label: prop-geometric-comparison

1. Let $m>1$ be a real number, and let $f$ be a map from $\mathbb{N}$ to $\mathbb{N}$ such that $i\le f(i)$ for every $i$. Then the family $i\mapsto 1/m^{f(i)}$ is summable.
1. Let $E$ be a commutative group with a seminorm $\|\cdot\|$, that is, a function from $E$ to the nonnegative reals with $\|0\|=0$, $\|-x\|=\|x\|$, and $\|x+y\|\le\|x\|+\|y\|$. Let $r<1$ and $C$ be real numbers, and let $f$ be a family in $E$ indexed by $\mathbb{N}$ with $\|f(n)\|\le C r^n$ for every $n$. Then for every $\varepsilon>0$ there is a finite set $s$ such that $\bigl\|\sum_{n\in t}f(n)\bigr\|<\varepsilon$ whenever $t$ is a finite set disjoint from $s$. If the seminorm is a norm and the metric $d(x,y)=\|x-y\|$ is complete, then $f$ is summable.

:::

:::{prf:proof}
(1) The hypothesis $m>1$ gives $0<1/m<1$. For every $i$, $m^{f(i)}\ge m^i$, because $f(i)\ge i$ and $t\mapsto m^t$ is increasing on the nonnegative integers. Thus $0\le 1/m^{f(i)}\le(1/m)^i$. The geometric family $(1/m)^i$ is summable by {prf:ref}`thm-geometric-series`, and the comparison of nonnegative families ({prf:ref}`lem-nonnegative-families`) gives the claim.

(2) The hypothesis forces $C r^n\ge0$ for every $n$, because a seminorm is nonnegative. Suppose that $r\le0$. If $r<0$, then $r^n$ is positive for even $n$ and negative for odd $n$, so $C\ge0$ and $C\le0$, hence $C=0$ and $\|f(n)\|=0$ for every $n$. If $r=0$, then $C r^0=C\ge\|f(0)\|$ and $C r^n=0$ for $n\ge1$, so $\|f(n)\|=0$ for every $n\ge1$. In both subcases a finite sum has seminorm $0$ as soon as it omits the index $0$, if that term is the only one that need not have seminorm $0$. The vanishing condition holds.

Now suppose that $0<r<1$. The same sign constraint forces $C\ge0$. For a finite set $t$ disjoint from $\{0,\ldots,N-1\}$,

$$
\Bigl\|\sum_{n\in t}f(n)\Bigr\|\le\sum_{n\in t}C r^n\le\sum_{k=N}^{M-1}C r^k=C r^N\frac{1-r^{M-N}}{1-r}\le\frac{C r^N}{1-r}
$$

for any $M$ large enough that $t$ is contained in $\{N,\ldots,M-1\}$. The right-hand side tends to $0$ as $N$ grows, because $|r|^N\to0$, as proved for {prf:ref}`thm-geometric-series`. This is the required vanishing.

If the seminorm is a norm and the metric is complete, the additive group is a complete Hausdorff commutative topological group, by the same argument as in {prf:ref}`thm-geometric-series-normed-ring`(2). {prf:ref}`thm-cauchy-criterion-sum` converts the vanishing condition into summability.
:::

:::{prf:theorem} Leibniz's test
:label: thm-alternating-series

Let $f$ be a decreasing map from $\mathbb{N}$ to $\mathbb{R}$ which tends to $0$. There is a real number $\ell$ such that the ordered partial sums $\sum_{i=0}^{n-1}(-1)^i f(i)$ converge to $\ell$. The conclusion is convergence of these ordered partial sums. It does not assert that the family $i\mapsto(-1)^i f(i)$ is summable.
:::

:::{prf:proof}
The values $f(n)$ are nonnegative. If $f(N)<0$, then $f(n)\le f(N)<0$ for every $n\ge N$, so $|f(n)|$ could not tend to $0$.

Write $s_n=\sum_{i=0}^{n-1}(-1)^i f(i)$. For $m\ge1$,

$$
s_{2m}=\sum_{j=0}^{m-1}\bigl(f(2j)-f(2j+1)\bigr).
$$

Each summand is nonnegative because $f$ is decreasing, so the even partial sums increase. They are bounded above by $f(0)$: the same partial sum is

$$
s_{2m}=f(0)-\sum_{j=0}^{m-2}\bigl(f(2j+1)-f(2j+2)\bigr)-f(2m-1)
$$

when $m\ge1$, with the sum omitted if $m=1$, and every term that is subtracted is nonnegative. The real line is a linear continuum, so the set of even partial sums, being nonempty and bounded above, has a supremum in $\mathbb{R}$ ({prf:ref}`ex-complete-linear-orders` and {prf:ref}`def-complete-linear-order`). The increasing sequence of even partial sums converges to that supremum ({prf:ref}`thm-monotone-convergence`). Let $\ell$ be that limit. The odd partial sums satisfy $s_{2m+1}=s_{2m}+f(2m)$. The extra term tends to $0$, so $s_{2m+1}\to\ell$. For every $\varepsilon>0$ there is $M$ such that both the even and the odd partial sums of index at least $M$ lie within $\varepsilon$ of $\ell$. Thus $s_n\to\ell$.
:::

:::{prf:proposition} Dirichlet's test
:label: prop-dirichlet-test

Let $E$ be a normed space over $\mathbb{R}$. Let $f$ be a decreasing map from $\mathbb{N}$ to $\mathbb{R}$ which tends to $0$, and let $z$ be a family in $E$ indexed by $\mathbb{N}$. Suppose that there is a real number $b$ such that $\bigl\|\sum_{i=0}^{n-1}z(i)\bigr\|\le b$ for every $n$. Then the ordered partial sums $\sum_{i=0}^{n-1}f(i)\,z(i)$ form a Cauchy sequence in $E$. If $E$ is a Banach space, these partial sums converge.
:::

:::{prf:proof}
The case $n=0$ of the bound is $\|0\|\le b$, so $b\ge0$. As in the proof of {prf:ref}`thm-alternating-series`, the values $f(n)$ are nonnegative. Let $B_n=\sum_{i=0}^{n-1}z(i)$, so $B_0=0$ and $\|B_n\|\le b$. For $0\le m<n$, summation by parts gives

$$
\begin{aligned}
\sum_{i=m}^{n-1}f(i)\,z(i)
&=\sum_{i=m}^{n-1}f(i)\,(B_{i+1}-B_i)\\
&=f(n-1)\,B_n-f(m)\,B_m+\sum_{i=m+1}^{n-1}\bigl(f(i-1)-f(i)\bigr)\,B_i.
\end{aligned}
$$

The differences $f(i-1)-f(i)$ are nonnegative. The triangle inequality and the bound on $B_i$ therefore give

$$
\begin{aligned}
\Bigl\|\sum_{i=m}^{n-1}f(i)\,z(i)\Bigr\|
&\le b\Bigl(f(n-1)+f(m)+\sum_{i=m+1}^{n-1}\bigl(f(i-1)-f(i)\bigr)\Bigr)\\
&=b\bigl(f(n-1)+f(m)+f(m)-f(n-1)\bigr)=2bf(m).
\end{aligned}
$$

The sum in the middle is empty when $n=m+1$, and the same bound holds. Let $\varepsilon>0$. If $b=0$, then $B_n=0$ for every $n$, so $z(i)=0$ and the partial sums vanish. If $b>0$, choose $M$ so that $f(m)<\varepsilon/(2b)$ for every $m\ge M$, which is possible because $f(m)\to0$. For $n>n'\ge M$ the difference of the partial sums has norm at most $2bf(n')<\varepsilon$. The partial sums are a Cauchy sequence ({prf:ref}`def-cauchy-sequence`). A Cauchy sequence in a Banach space converges ({prf:ref}`def-normed-space`).
:::

% history

Augustin-Louis Cauchy, in the *Résumé des leçons données à l'École royale polytechnique sur le calcul
infinitésimal*, tome premier, printed by the Imprimerie Royale in Paris and sold by Debure frères, treats a
geometric progression on the printed page 149, the 38th lesson, *Règles sur la convergence des séries*
{cite}`CauchyResume`. The scanned title page names Cauchy, the printer,
and the bookseller, and it prints no year. The progression is $a$, $ax$, $ax^2$, $ax^3$, $\ldots$, and the
general term is $ax^n$. The sum of the first $n$ terms is $a(1-x^n)/(1-x)$. As $n$ increases, that sum
tends to the fixed limit $a/(1-x)$ when the numerical value of the real variable $x$, or the modulus if $x$
is imaginary, is strictly less than $1$, and it does not tend to a limit otherwise. The series is
convergent in the first case and divergent in the second. The conclusion remains when $a$ is imaginary.
Cauchy states convergence of ordered partial sums.

{prf:ref}`thm-geometric-series` proves the unordered sum of $n\mapsto r^n$ for a real number $r$ with
$|r|<1$, equal to $1/(1-r)$. For this series the ordered and unordered sums agree. The page does not
attribute this unordered sum to the lesson.

The page does not attribute {prf:ref}`thm-geometric-series-normed-ring` or
{prf:ref}`prop-geometric-comparison`. It does not attribute {prf:ref}`thm-alternating-series` or
{prf:ref}`prop-dirichlet-test` to the lesson: those statements were not on the page that was read.
{prf:ref}`thm-alternating-series` is Leibniz's test, and {prf:ref}`prop-dirichlet-test` is Dirichlet's
test.

% formalisation-note

The formalisation note is written in a later pass.
