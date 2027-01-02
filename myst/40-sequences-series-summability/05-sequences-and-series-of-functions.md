(sec-sequences-and-series-of-functions)=
# Sequences and series of functions

The functions $f_n(x)=\frac{nx}{1+n^2x^2}$ with $n\ge1$ tend to $0$ at every point $x\ge0$, because $0\le f_n(x)\le\frac1{nx}$ for $x>0$. But they do not do so at the same speed at all
points: the value of $f_n$ at $\frac1n$ is $\frac12$ for every $n$. On an interval $[a,\infty)$ with $a>0$ the speed has a common bound, because $f_n(x)\le\frac1{na}$ for all $x\ge a$. This second kind of
convergence is called uniform. It is what one needs in order to exchange the limit of a sequence of functions with another limit, with an integral, or with a derivative.

The same questions arise for a series of functions, and above all for power series: when is the sum continuous, and when can it be integrated and differentiated term by term? A power series behaves inside its
interval of convergence like a polynomial. So the series of $\log(1+x)$ and $\arctan x$ can be found from the geometric series by integration.
Those of the exponential function, sine, and cosine come from Taylor's formula, and that of $(1+x)^a$ from a differential equation.

This page contains the following statements.

* {prf:ref}`def-convergence-of-sequences-and-series-of-functions`: pointwise, uniform, and normal convergence.
* {prf:ref}`ex-limits-of-functions-computed`: sequences and series for which everything can be computed, and what goes wrong without uniform convergence.
* {prf:ref}`prop-cauchy-criterion-for-functions` and {prf:ref}`thm-weierstrass-test`: Cauchy's criterion, and the Weierstrass test for series.
* {prf:ref}`thm-exchange-of-limits-of-functions`: exchange of limits, and continuity of the limit.
* {prf:ref}`thm-integral-of-a-uniform-limit` and {prf:ref}`thm-derivative-of-a-limit`: the integral and the derivative of the limit.
* {prf:ref}`cor-calculus-with-series-of-functions`: continuity, integration, and differentiation of series.
* {prf:ref}`thm-interval-of-convergence`: the interval of convergence of a power series.
* {prf:ref}`thm-calculus-with-power-series`: derivatives and integrals of power series.
* {prf:ref}`thm-abel-theorem-power-series`: Abel's theorem on the end points of the interval of convergence.
* {prf:ref}`prop-taylor-series-of-elementary-functions`: the series of the exponential function, sine, cosine, logarithm, arctangent, and powers.
* {prf:ref}`ex-smooth-functions-that-are-not-analytic`: functions with derivatives of all orders that are not the sums of their Taylor series.

**Conventions.** On this page $\mathbb{K}$ is $\mathbb{R}$ or $\mathbb{C}$, and functions have values in $\mathbb{K}$. An *interval* is an interval of $\mathbb{R}$ with more than one point; it can be
open, closed, bounded, or not. Derivatives are those of {prf:ref}`def-derivative`, one-sided at the end points of the interval. Integrals are those of
{prf:ref}`def-integral-between-two-points`; for continuous functions they are the usual ones. The sum $\sum_{n=0}^\infty a_n$ of a series is the limit of the partial sums $\sum_{k=0}^na_k$. Most series below begin
with $n=0$; the statements hold in the same way for series that begin with another index.

## Uniform convergence

:::{prf:definition} Convergence of sequences and series of functions
:label: def-convergence-of-sequences-and-series-of-functions

Let $X$ be a set, and let $f$ and $f_0,f_1,f_2,\dots$ be functions from $X$ to $\mathbb{K}$. For $g\colon X\to\mathbb{K}$ let $\|g\|_X=\sup_{x\in X}|g(x)|\in[0,\infty]$, with $\|g\|_X=0$ if $X$ is empty.

1. The sequence $(f_n)$ *converges pointwise* to $f$ if $f_n(x)\to f(x)$ for every $x\in X$.
1. The sequence $(f_n)$ *converges uniformly* to $f$ if $\|f_n-f\|_X\to0$. In other words, for every $\varepsilon>0$ there is an integer $N$ with $|f_n(x)-f(x)|\le\varepsilon$ for all $n\ge N$ and all $x\in X$.
1. The series $\sum_{n=0}^\infty f_n$ *converges pointwise*, or *uniformly*, to $s\colon X\to\mathbb{K}$ if the partial sums $s_n=\sum_{k=0}^nf_k$ do so.
1. The series $\sum_{n=0}^\infty f_n$ *converges normally* if $\sum_{n=0}^\infty\|f_n\|_X<\infty$. One also says that it *converges totally*.

For a subset $A\subseteq X$ the sequence or series has one of these properties *on $A$* if the restrictions of the functions to $A$ have it.
:::

In (2) the number $N$ depends on $\varepsilon$, but not on $x$; in (1) it can depend on both. So uniform convergence implies pointwise convergence. Parts (1) and (2) are
{prf:ref}`def-uniform-convergence` for sequences of functions with values in $\mathbb{K}$.

:::{prf:example} Limits that can be computed
:label: ex-limits-of-functions-computed

1. Let $f_n(x)=\frac{nx}{1+n^2x^2}$ for $x\ge0$ and $n\ge1$. Since $(1-nx)^2\ge0$, we have $2nx\le1+n^2x^2$, with equality only for $x=\frac1n$. So $\|f_n\|_{[0,\infty)}=\frac12$, and the sequence converges pointwise to $0$, but
   not uniformly. The same holds on $[0,1]$. On $[a,\infty)$ with $a>0$ it converges uniformly, because $f_n(x)\le\frac1{nx}\le\frac1{na}$.
1. For $-1<x<1$ we have $\sum_{k=0}^nx^k=\frac{1-x^{n+1}}{1-x}$. So the geometric series converges pointwise on $(-1,1)$ to $s(x)=\frac1{1-x}$, and $s(x)-s_n(x)=\frac{x^{n+1}}{1-x}$. This difference is not bounded on
   $(-1,1)$, so the convergence on $(-1,1)$ is not uniform. For $0\le r<1$ the series converges normally on $[-r,r]$, because $\sum_nr^n<\infty$. It also converges uniformly there: the greatest value of $|s-s_n|$ on
   $[-r,r]$ is $\frac{r^{n+1}}{1-r}$, which tends to $0$.
1. (The integrals need not converge to the integral of the limit.) Let $f_n(x)=nx(1-x^2)^n$ for $0\le x\le1$ and $n\ge1$. We have $f_n(0)=f_n(1)=0$. For $0<x<1$ let $q=1-x^2$ and write $\frac1q=1+h$ with $h>0$. By the binomial
   formula $q^{-n}\ge\frac{n(n-1)}2h^2$, so $nq^n\le\frac2{(n-1)h^2}$ for $n\ge2$, and $f_n(x)\to0$. So the sequence converges pointwise to $0$. But

   $$
   \int_0^1f_n(x)\,dx=\Bigl[-\frac n{2(n+1)}(1-x^2)^{n+1}\Bigr]_0^1=\frac n{2(n+1)}\longrightarrow\frac12.
   $$

1. (The derivatives need not converge.) Let $f_n(x)=\frac{\sin(nx)}{\sqrt n}$ for $x\in\mathbb{R}$ and $n\ge1$. Then $\|f_n\|_{\mathbb{R}}\le\frac1{\sqrt n}$, so the sequence converges uniformly to $0$. But $f_n'(x)=\sqrt n\cos(nx)$,
   and $f_n'(0)=\sqrt n$ tends to $\infty$.
1. (Uniform convergence does not imply normal convergence.) Let $f_n(x)=\frac{(-1)^{n-1}}nx^n$ for $0\le x\le1$ and $n\ge1$. For every $x$ the numbers $\frac{x^n}n$ decrease to $0$, so the series $\sum_{n\ge1}f_n(x)$
   converges by {prf:ref}`thm-alternating-series`. Its partial sums of even order increase and those of odd order decrease, so its sum $s(x)$ lies between any two successive partial sums, and
   $|s(x)-s_n(x)|\le\frac{x^{n+1}}{n+1}\le\frac1{n+1}$. So the series converges uniformly on $[0,1]$. But $\|f_n\|_{[0,1]}=\frac1n$, and $\sum_n\frac1n=\infty$ by {prf:ref}`thm-p-series`.
:::

:::{prf:proposition} Cauchy's criterion for uniform convergence
:label: prop-cauchy-criterion-for-functions

Let $f_0,f_1,f_2,\dots$ be functions from a set $X$ to $\mathbb{K}$.

1. The sequence $(f_n)$ converges uniformly to some function if and only if for every $\varepsilon>0$ there is an integer $N$ with $|f_m(x)-f_n(x)|\le\varepsilon$ for all $m,n\ge N$ and all $x\in X$.
1. The series $\sum_{n=0}^\infty f_n$ converges uniformly if and only if for every $\varepsilon>0$ there is an integer $N$ with $\bigl|\sum_{k=m}^nf_k(x)\bigr|\le\varepsilon$ for all $n\ge m\ge N$ and all $x\in X$. In this case $(f_n)$ converges
   uniformly to $0$.
:::

:::{prf:proof}
(1) If $(f_n)$ converges uniformly to $f$, there is an $N$ with $|f_n(x)-f(x)|\le\frac\varepsilon2$ for all $n\ge N$ and $x\in X$, and then $|f_m(x)-f_n(x)|\le\varepsilon$ for $m,n\ge N$. Conversely, let the condition hold. For every
$x\in X$ the numbers $f_n(x)$ form a Cauchy sequence in $\mathbb{K}$, which has a limit $f(x)$. Let $\varepsilon>0$, and let $N$ be as in the condition. In $|f_m(x)-f_n(x)|\le\varepsilon$ we let $m$ tend to $\infty$, with $n\ge N$ and $x$
fixed, and get $|f(x)-f_n(x)|\le\varepsilon$ for all $n\ge N$ and all $x\in X$.

(2) The first statement is (1) for the partial sums, because $\sum_{k=m}^nf_k=s_n-s_{m-1}$ for $n\ge m\ge1$. For $m=n$ the condition says that $|f_n(x)|\le\varepsilon$ for all $n\ge N$ and $x\in X$.
:::

:::{prf:theorem} Weierstrass test
:label: thm-weierstrass-test

Let $f_0,f_1,f_2,\dots$ be functions from a set $X$ to $\mathbb{K}$, and let $M_0,M_1,M_2,\dots$ be real numbers with $\sum_{n=0}^\infty M_n<\infty$ and $|f_n(x)|\le M_n$ for all $n$ and all $x\in X$. Then the series
$\sum_{n=0}^\infty f_n(x)$ converges absolutely for every $x\in X$, and the series $\sum_{n=0}^\infty f_n$ converges uniformly on $X$. Its sum $s$ satisfies
$$
\Bigl|s(x)-\sum_{k=0}^nf_k(x)\Bigr|\le\sum_{k=n+1}^\infty M_k\qquad\text{for all }n\ge0\text{ and }x\in X.
$$
In particular, a series of functions that converges normally converges uniformly.
:::

:::{prf:proof}
For $n\ge m$ and $x\in X$ we have
$$
\Bigl|\sum_{k=m}^nf_k(x)\Bigr|\le\sum_{k=m}^n|f_k(x)|\le\sum_{k=m}^nM_k.
$$
Since $\sum_nM_n$ converges, the right side is at most a given $\varepsilon>0$ if $m$ is large enough, for all $n\ge m$. So $\sum_n|f_n(x)|$ converges for every $x$, and $\sum_nf_n$ converges uniformly by
{prf:ref}`prop-cauchy-criterion-for-functions`(2). We write $n+1$ for $m$ and $p$ for $n$ in the inequality and let $p$ tend to $\infty$. This gives the bound for $s(x)-\sum_{k=0}^nf_k(x)$. If the series converges normally, all this holds
with $M_n=\|f_n\|_X$.
:::

For functions on a topological space with values in a Banach space, and for families in place of series, this is {prf:ref}`thm-normal-convergence`.

## Limits, integrals, and derivatives

:::{prf:theorem} Exchange of limits, and continuity of uniform limits
:label: thm-exchange-of-limits-of-functions

Let $X$ be a subset of a metric space $M$, for example of $\mathbb{R}^d$, and let the functions $f_n\colon X\to\mathbb{K}$ converge uniformly to $f\colon X\to\mathbb{K}$.

1. Let $a\in M$ be a limit of points of $X\setminus\{a\}$, and suppose that for every $n$ the limit $\ell_n$ of $f_n(x)$ as $x$ tends to $a$ with $x\in X\setminus\{a\}$ exists. Then the sequence $(\ell_n)$ converges, $f(x)$ has a limit as $x$ tends to $a$ with
   $x\in X\setminus\{a\}$, and

   $$
   \lim_{x\to a}\,\lim_{n\to\infty}f_n(x)=\lim_{n\to\infty}\,\lim_{x\to a}f_n(x).
   $$

1. If all $f_n$ are continuous at a point $a\in X$, then $f$ is continuous at $a$. In particular, a uniform limit of continuous functions is continuous.
:::

:::{prf:proof}
(1) Let $\varepsilon>0$. By {prf:ref}`prop-cauchy-criterion-for-functions`(1) there is an $N$ with $|f_m(x)-f_n(x)|\le\varepsilon$ for all $m,n\ge N$ and all $x\in X$. As $x$ tends to $a$, this gives $|\ell_m-\ell_n|\le\varepsilon$. So
$(\ell_n)$ is a Cauchy sequence. Let $\ell$ be its limit. As $m$ tends to $\infty$, we get $|f(x)-f_N(x)|\le\varepsilon$ for all $x\in X$ and $|\ell-\ell_N|\le\varepsilon$. If $x\in X\setminus\{a\}$ is close enough to $a$, then
$|f_N(x)-\ell_N|\le\varepsilon$, and so
$$
|f(x)-\ell|\le|f(x)-f_N(x)|+|f_N(x)-\ell_N|+|\ell_N-\ell|\le3\varepsilon.
$$
Hence $f(x)\to\ell$ as $x\to a$.

(2) If $a$ is not a limit of points of $X\setminus\{a\}$, every function on $X$ is continuous at $a$. Otherwise (1) applies with $\ell_n=f_n(a)$, and $f(x)$ tends to $\lim_n f_n(a)=f(a)$.
:::

Continuity at $a$ depends only on the values near $a$. So in (2) it is enough that the convergence is uniform on the intersection of $X$ with a neighbourhood of $a$. This is the case for the geometric series at every point of
$(-1,1)$, although the convergence on $(-1,1)$ is not uniform. {prf:ref}`thm-uniform-limits` is the general form of the theorem, and {prf:ref}`thm-dini` is a partial converse, for monotone sequences on compact spaces.

:::{prf:theorem} Integral of a uniform limit
:label: thm-integral-of-a-uniform-limit

Let $a<b$, and let $f_n\colon[a,b]\to\mathbb{K}$ be integrable functions, for example continuous functions, that converge uniformly to $f\colon[a,b]\to\mathbb{K}$. Then $f$ is integrable, and
$$
\int_a^bf(x)\,dx=\lim_{n\to\infty}\int_a^bf_n(x)\,dx.
$$
Moreover, the functions $F_n(x)=\int_a^xf_n(t)\,dt$ converge uniformly on $[a,b]$ to $F(x)=\int_a^xf(t)\,dt$, and $\|F_n-F\|_{[a,b]}\le(b-a)\,\|f_n-f\|_{[a,b]}$.
:::

:::{prf:proof}
The function $f$ is measurable, because it is a pointwise limit of measurable functions. There is an $n$ with $\|f_n-f\|_{[a,b]}\le1$, so $|f|\le|f_n|+1$, and $f$ is integrable on the bounded interval $[a,b]$. For $x\in[a,b]$ we have
$$
|F_n(x)-F(x)|\le\int_a^x|f_n(t)-f(t)|\,dt\le(x-a)\,\|f_n-f\|_{[a,b]}\le(b-a)\,\|f_n-f\|_{[a,b]}.
$$
The right side tends to $0$, and the first claim is the case $x=b$.
:::

Uniform convergence is sufficient here, but it is not necessary. The functions $x^n$ on $[0,1]$ do not converge uniformly, and their integrals $\frac1{n+1}$ converge to the integral $0$ of the limit. Weaker conditions are
in {prf:ref}`prop-bochner-integral-properties`(2), on dominated convergence.

:::{prf:theorem} Derivative of a limit
:label: thm-derivative-of-a-limit

Let $I$ be an interval, and let $f_n\colon I\to\mathbb{K}$ be differentiable functions. Suppose that the sequence $(f_n(x_0))$ converges for some $x_0\in I$, and that the derivatives $f_n'$ converge to a function $g\colon I\to\mathbb{K}$, uniformly on
every bounded closed interval contained in $I$. Then the functions $f_n$ converge to a differentiable function $f\colon I\to\mathbb{K}$, uniformly on every bounded closed interval contained in $I$, and $f'=g$. In other words,
$$
\Bigl(\lim_{n\to\infty}f_n\Bigr)'=\lim_{n\to\infty}f_n'.
$$
If all $f_n$ are of class $C^1$, then $f$ is of class $C^1$.
:::

:::{prf:proof}
Let $J\subseteq I$ be a bounded closed interval that contains $x_0$, and let $L$ be its length. Let $\varepsilon>0$. By {prf:ref}`prop-cauchy-criterion-for-functions`(1) there is an $N$ with $|f_m'(t)-f_n'(t)|\le\varepsilon$ for all $m,n\ge N$ and
$t\in J$. By {prf:ref}`thm-mean-value-inequality`(2), applied to $f_m-f_n$, we have

$$
\bigl|\bigl(f_m(x)-f_n(x)\bigr)-\bigl(f_m(c)-f_n(c)\bigr)\bigr|\le\varepsilon\,|x-c|\qquad\text{for all }x,c\in J\text{ and }m,n\ge N.
$$ (eq-increments-of-differences)

For $c=x_0$ this gives $|f_m(x)-f_n(x)|\le\varepsilon L+|f_m(x_0)-f_n(x_0)|$, and the last term is at most $\varepsilon$ if $m$ and $n$ are large enough. So $(f_n)$ converges uniformly on $J$ by
{prf:ref}`prop-cauchy-criterion-for-functions`(1). Every bounded closed interval in $I$ is contained in such an interval $J$. So there is a function $f\colon I\to\mathbb{K}$ to which $(f_n)$ converges uniformly on every bounded closed interval in $I$.

Let $c\in I$. We can choose $J$ such that it contains all points of $I$ in a neighbourhood of $c$. Let $n=N$ and let $m$ tend to $\infty$ in {eq}`eq-increments-of-differences`. For $x\in J$ with $x\ne c$ we get
$$
\Bigl|\frac{f(x)-f(c)}{x-c}-\frac{f_N(x)-f_N(c)}{x-c}\Bigr|\le\varepsilon.
$$
In the same way $|g(c)-f_N'(c)|\le\varepsilon$. If $x$ is close enough to $c$, the quotient $\frac{f_N(x)-f_N(c)}{x-c}$ differs from $f_N'(c)$ by at most $\varepsilon$. So $\frac{f(x)-f(c)}{x-c}$ differs from $g(c)$ by at most
$3\varepsilon$ for these $x$. Hence $f$ is differentiable at $c$, and $f'(c)=g(c)$.

If all $f_n'$ are continuous, then $g$ is continuous by {prf:ref}`thm-exchange-of-limits-of-functions`(2), applied on suitable intervals $J$.
:::

:::{prf:corollary} Calculus with series of functions
:label: cor-calculus-with-series-of-functions

Let $I$ be an interval and $f_0,f_1,f_2,\dots$ functions from $I$ to $\mathbb{K}$.

1. Let all $f_n$ be continuous, and let $\sum_nf_n$ converge uniformly on every bounded closed interval contained in $I$. Then the sum $s$ is continuous, and $\int_a^bs(x)\,dx=\sum_{n=0}^\infty\int_a^bf_n(x)\,dx$ for all
   $a,b\in I$.
1. Let all $f_n$ be differentiable, let $\sum_nf_n(x_0)$ converge for some $x_0\in I$, and let $\sum_nf_n'$ converge uniformly on every bounded closed interval contained in $I$. Then $\sum_nf_n$ converges uniformly on every bounded closed interval
   contained in $I$, its sum $s$ is differentiable, and $s'=\sum_{n=0}^\infty f_n'$.
1. Let $k\in\{0,1,2,\dots\}$ or $k=\infty$, and let all $f_n$ be of class $C^k$. Suppose that for every bounded closed interval $J\subseteq I$ and every integer $j$ with $0\le j\le k$ the series $\sum_nf_n^{(j)}$ converges normally on $J$. Then
   the sum $s$ of $\sum_nf_n$ is of class $C^k$, and $s^{(j)}=\sum_{n=0}^\infty f_n^{(j)}$ for all integers $j$ with $0\le j\le k$.
:::

:::{prf:proof}
Apply {prf:ref}`thm-exchange-of-limits-of-functions`(2), {prf:ref}`thm-integral-of-a-uniform-limit`, and {prf:ref}`thm-derivative-of-a-limit` to the partial sums. This gives (1) and (2); in (1) the case $a\ge b$ follows from the case
$a<b$, because both sides change their sign when $a$ and $b$ are exchanged. For (3) we note that normal convergence implies uniform convergence by {prf:ref}`thm-weierstrass-test`. For $j=0$ the sum $s$ is continuous by (1). Suppose that $j<k$
and that $s$ is of class $C^j$ with $s^{(j)}=\sum_nf_n^{(j)}$. Then (2), applied to the functions $f_n^{(j)}$, shows that $s^{(j)}$ is differentiable with the derivative $\sum_nf_n^{(j+1)}$, and this function is
continuous by (1). So the claim follows by induction on $j$.
:::

For example, the series $\sum_{n\ge1}\frac{\sin(nx)}{n^3}$ and the series $\sum_{n\ge1}\frac{\cos(nx)}{n^2}$ of the derivatives converge normally on $\mathbb{R}$. So the sum of the first series is of class $C^1$, and its derivative is the sum of the
second one.

## Power series

The theory of power series with a complex variable is on [](#sec-holomorphic-functions). We state the results for a real variable and prove them with the theorems above.

:::{prf:theorem} Interval of convergence
:label: thm-interval-of-convergence

Let $x_0\in\mathbb{R}$, let $a_0,a_1,a_2,\dots\in\mathbb{K}$, and let $R\in[0,\infty]$ be the radius of convergence of the power series $\sum_{n=0}^\infty a_n(x-x_0)^n$, that is, the supremum of the numbers $r\ge0$ for which the sequence $(|a_n|r^n)$ is
bounded.

1. For real $x$ the series converges absolutely if $|x-x_0|<R$, and it diverges if $|x-x_0|>R$. So if $0<R<\infty$, the set of the points $x\in\mathbb{R}$ where it converges is an interval with the end points $x_0-R$ and $x_0+R$, which may or may not belong
   to it. If $R=0$, this set is $\{x_0\}$, and if $R=\infty$, it is $\mathbb{R}$.
1. The series converges normally on $[x_0-r,x_0+r]$ for every $r$ with $0\le r<R$. So it converges uniformly on every bounded closed interval contained in $(x_0-R,x_0+R)$.
1. We have $\frac1R=\limsup_{n\to\infty}|a_n|^{1/n}$, where $\frac10=\infty$ and $\frac1\infty=0$.
1. If $a_n\ne0$ for all large $n$ and $\bigl|\frac{a_n}{a_{n+1}}\bigr|$ has a limit $L\in[0,\infty]$, then $R=L$.
:::

:::{prf:proof}
(2) Let $0\le r<R$. There is a number $\rho>r$ for which $|a_n|\rho^n\le C$ for all $n$, with a constant $C$. For $|x-x_0|\le r$ we have
$$
|a_n(x-x_0)^n|\le|a_n|r^n\le C\Bigl(\frac r\rho\Bigr)^n,
$$
and the geometric series $\sum_n(\frac r\rho)^n$ converges. The second statement follows from {prf:ref}`thm-weierstrass-test`, because every bounded closed interval in $(x_0-R,x_0+R)$ is contained in an interval $[x_0-r,x_0+r]$ with $r<R$.

(1) If $|x-x_0|<R$, the series converges absolutely by (2) with $r=|x-x_0|$. If $|x-x_0|>R$, the numbers $|a_n|\,|x-x_0|^n$ are not bounded, so the terms of the series do not tend to $0$.

(3) This is {prf:ref}`thm-cauchy-hadamard`(3) for the coefficients $a_n\in\mathbb{C}$.

(4) If $0<r<L$, then $|a_{n+1}|r\le|a_n|$ for all large $n$. So the numbers $|a_n|r^n$ decrease from some $n$ on, and they are bounded, so $r\le R$. Hence $L\le R$. If $r>L$, then $|a_{n+1}|r\ge|a_n|$ for all large $n$, so the positive numbers
$|a_n|r^n$ increase from some $n$ on. They do not tend to $0$, so $\sum_na_nr^n$ diverges, and $r\ge R$ by (1). Hence $L\ge R$.
:::

The series $\sum_{n\ge0}x^n$, $\sum_{n\ge1}\frac{x^n}n$, and $\sum_{n\ge1}\frac{x^n}{n^2}$ have the radius of convergence $1$ by (4). The first one diverges at $1$ and at $-1$, because its terms do not tend to $0$ there. The second one diverges at $1$ and
converges at $-1$, by {prf:ref}`thm-p-series` and {prf:ref}`thm-alternating-series`. The third one converges absolutely at both points. So the sets of convergence are $(-1,1)$, $[-1,1)$, and $[-1,1]$. The series
$\sum_nn!\,x^n$ converges only for $x=0$, and $\sum_n\frac{x^n}{n!}$ converges for all $x$.

:::{prf:theorem} Derivatives and integrals of power series
:label: thm-calculus-with-power-series

Let the power series $\sum_{n=0}^\infty a_n(x-x_0)^n$ have the radius of convergence $R>0$, let $I=(x_0-R,x_0+R)$, and let $f\colon I\to\mathbb{K}$ be its sum.

1. The function $f$ is of class $C^\infty$, and its derivatives are obtained by differentiation term by term: for $k\ge0$ and $x\in I$ we have

   $$
   f^{(k)}(x)=\sum_{n=k}^\infty n(n-1)\cdots(n-k+1)\,a_n(x-x_0)^{n-k}.
   $$

   These power series have the radius of convergence $R$. In particular $a_n=\frac{f^{(n)}(x_0)}{n!}$ for all $n$.
1. For $x\in I$ we have

   $$
   \int_{x_0}^xf(t)\,dt=\sum_{n=0}^\infty\frac{a_n}{n+1}(x-x_0)^{n+1},
   $$

   and this power series has the radius of convergence $R$.
1. If $\sum_{n=0}^\infty b_n(x-x_0)^n$ is a power series that converges to $f(x)$ for all $x$ in an interval $(x_0-\delta,x_0+\delta)$ with $0<\delta\le R$, then $b_n=a_n$ for all $n$.
:::

:::{prf:proof}
(1) We show first that the power series $\sum_{n\ge1}na_n(x-x_0)^{n-1}$ has the radius of convergence $R$. Let $0<r<R$, and choose $\rho>r$ and $C$ with $|a_n|\rho^n\le C$ for all $n$. Then
$$
n|a_n|r^{n-1}\le\frac Cr\,n\Bigl(\frac r\rho\Bigr)^n,
$$
and $nq^n\to0$ for $0<q<1$ by {prf:ref}`ex-limits-of-functions-computed`(3). So the numbers $n|a_n|r^{n-1}$ are bounded, and the radius of the new series is at least $R$. Conversely, $|a_n|r^n\le r\cdot n|a_n|r^{n-1}$ for $n\ge1$ and $r>0$. So if
the numbers $n|a_n|r^{n-1}$ are bounded, then so are the numbers $|a_n|r^n$, and the radius of the new series is at most $R$.

By {prf:ref}`thm-interval-of-convergence`(2) both series converge uniformly on every bounded closed interval in $I$. So {prf:ref}`cor-calculus-with-series-of-functions`(2) gives $f'(x)=\sum_{n\ge1}na_n(x-x_0)^{n-1}$ for
$x\in I$. We repeat this with $f',f'',\dots$ and get the formula for $f^{(k)}$. For $x=x_0$ only the term with $n=k$ is different from $0$, so $f^{(k)}(x_0)=k!\,a_k$.

(2) The formula is {prf:ref}`cor-calculus-with-series-of-functions`(1). When the series on the right is differentiated term by term, the result is the given series. So the two series have the same radius of convergence by the first part of the
proof.

(3) The radius of convergence of the second series is at least $\delta$. By (1), both $a_n$ and $b_n$ are equal to $\frac{f^{(n)}(x_0)}{n!}$.
:::

So a power series with a positive radius of convergence is the Taylor series of its sum. In the terms of {prf:ref}`def-real-analytic-map`, the sum is a real-analytic function near $x_0$.

:::{prf:theorem} Abel's theorem
:label: thm-abel-theorem-power-series

Let $0<R<\infty$, and let $\sum_{n=0}^\infty a_n(x-x_0)^n$ be a power series that converges at the point $x_0+R$. Then it converges uniformly on $[x_0,x_0+R]$. So its sum is continuous on this interval, and
$$
\lim_{x\to x_0+R,\ x<x_0+R}\ \sum_{n=0}^\infty a_n(x-x_0)^n=\sum_{n=0}^\infty a_nR^n.
$$
The same holds for the point $x_0-R$ and the interval $[x_0-R,x_0]$. In particular, the sum of a power series in a real variable is continuous on the set of all points where the series converges.
:::

:::{prf:proof}
We write $x=x_0+tR$ with $0\le t\le1$ and $b_n=a_nR^n$. So $\sum_nb_n$ converges, and we have to show that $\sum_nb_nt^n$ converges uniformly for $t\in[0,1]$. Let $\varepsilon>0$. There is an $N$ with $\bigl|\sum_{k=m}^nb_k\bigr|\le\varepsilon$ for all
$n\ge m\ge N$. Fix $m\ge N$, and let $B_n=\sum_{k=m}^nb_k$ for $n\ge m$ and $B_{m-1}=0$. For $n\ge m$ and $0\le t\le1$ we have
$$
\sum_{k=m}^nb_kt^k=\sum_{k=m}^n(B_k-B_{k-1})\,t^k=B_nt^n+\sum_{k=m}^{n-1}B_k\,(t^k-t^{k+1}).
$$
Since $t^k-t^{k+1}\ge0$ and $|B_k|\le\varepsilon$ for all $k$, we get
$$
\Bigl|\sum_{k=m}^nb_kt^k\Bigr|\le\varepsilon\Bigl(t^n+\sum_{k=m}^{n-1}(t^k-t^{k+1})\Bigr)=\varepsilon\,t^m\le\varepsilon.
$$
So the series converges uniformly by {prf:ref}`prop-cauchy-criterion-for-functions`(2), and its sum is continuous by {prf:ref}`thm-exchange-of-limits-of-functions`(2). For the point $x_0-R$ we apply this to the coefficients $(-1)^na_n$. The last
statement follows, because the sum is continuous at the points $x$ with $|x-x_0|<R$ by {prf:ref}`thm-interval-of-convergence`(2) and {prf:ref}`thm-exchange-of-limits-of-functions`(2), where $R$ can also be $\infty$; if $R=0$, there is nothing to show.
:::

The existence of the limit in the theorem does not imply that the series converges at the end point: $\sum_n(-1)^nx^n=\frac1{1+x}$ tends to $\frac12$ as $x$ tends to $1$. {prf:ref}`thm-cesaro-abel-regularity`
compares such limits with other methods of summation.

:::{prf:proposition} Series of the elementary functions
:label: prop-taylor-series-of-elementary-functions

For $a\in\mathbb{R}$ and an integer $n\ge0$ let $\binom an=\frac{a(a-1)\cdots(a-n+1)}{n!}$, with $\binom a0=1$. Let $\arctan\colon\mathbb{R}\to(-\frac\pi2,\frac\pi2)$ be the inverse function of $\tan=\frac{\sin}{\cos}$ on $(-\frac\pi2,\frac\pi2)$.

1. For all $x\in\mathbb{R}$ we have

   $$
   e^x=\sum_{n=0}^\infty\frac{x^n}{n!},\qquad\sin x=\sum_{n=0}^\infty\frac{(-1)^nx^{2n+1}}{(2n+1)!},\qquad\cos x=\sum_{n=0}^\infty\frac{(-1)^nx^{2n}}{(2n)!}.
   $$

1. For $-1<x\le1$ we have $\log(1+x)=\sum_{n=1}^\infty\frac{(-1)^{n-1}}nx^n$. In particular $\log2=1-\frac12+\frac13-\frac14+\cdots$.
1. For $-1\le x\le1$ we have $\arctan x=\sum_{n=0}^\infty\frac{(-1)^n}{2n+1}x^{2n+1}$. In particular $\frac\pi4=1-\frac13+\frac15-\frac17+\cdots$.
1. For $a\in\mathbb{R}$ and $-1<x<1$ we have $(1+x)^a=\sum_{n=0}^\infty\binom anx^n$. If $a>0$, this holds also for $x=1$ and $x=-1$, with $0^a=0$, and the series converges normally on $[-1,1]$.
:::

:::{prf:proof}
(1) All derivatives of $e^x$ are $e^x$, and those of $\sin$ and $\cos$ are $\pm\sin$ and $\pm\cos$. On the interval between $0$ and $x$ they have a common bound. So the three functions are the sums of their Taylor series at $0$ by
{prf:ref}`thm-taylor-bound`(2).

(2) For $|t|<1$ we have $\frac1{1+t}=\sum_{n=0}^\infty(-1)^nt^n$. By {prf:ref}`thm-calculus-with-power-series`(2), for $|x|<1$
$$
\log(1+x)=\int_0^x\frac{dt}{1+t}=\sum_{n=0}^\infty\frac{(-1)^n}{n+1}x^{n+1}.
$$
For $x=1$ the series converges by {prf:ref}`thm-alternating-series`. So its sum is continuous on $[0,1]$ by {prf:ref}`thm-abel-theorem-power-series`. The function $\log(1+x)$ is continuous there too, and the two functions agree on
$[0,1)$, so they agree at $1$.

(3) The function $\tan$ has the derivative $\frac{\cos^2+\sin^2}{\cos^2}=1+\tan^2>0$ on $(-\frac\pi2,\frac\pi2)$, where $\cos>0$. It tends to $\pm\infty$ at the points $\pm\frac\pi2$, because $\cos$ tends to $0$ and $\sin$ to $\pm1$ there. So it is a
strictly increasing bijection onto $\mathbb{R}$. By {prf:ref}`thm-derivative-inverse-function` the inverse function is differentiable with $\arctan'(x)=\frac1{1+x^2}$. For $|t|<1$ we have
$\frac1{1+t^2}=\sum_{n=0}^\infty(-1)^nt^{2n}$, and integration gives the formula for $|x|<1$, as in (2). For $x=\pm1$ the series converges by {prf:ref}`thm-alternating-series`, and the formula follows from
{prf:ref}`thm-abel-theorem-power-series` as before. We have $e^{i\pi/4}e^{i\pi/4}=e^{i\pi/2}=i$, so $2\cos\frac\pi4\sin\frac\pi4=1$ and $\cos^2\frac\pi4=\sin^2\frac\pi4$. Hence $\tan\frac\pi4=1$ and $\arctan1=\frac\pi4$.

(4) Let $c_n=\binom an$. Then

$$
(n+1)\,c_{n+1}=(a-n)\,c_n\qquad\text{for }n\ge0.
$$ (eq-recursion-of-binomial-coefficients)

If $a$ is an integer $\ge0$, then $c_n=0$ for $n>a$, and the radius of convergence $R$ is $\infty$. Otherwise all $c_n$ are different from $0$, and $\bigl|\frac{c_n}{c_{n+1}}\bigr|=\frac{n+1}{|a-n|}\to1$, so $R=1$ by
{prf:ref}`thm-interval-of-convergence`(4). Let $f(x)=\sum_nc_nx^n$ for $|x|<1$. By {prf:ref}`thm-calculus-with-power-series`(1) and {eq}`eq-recursion-of-binomial-coefficients`,
$$
(1+x)f'(x)=\sum_{n=0}^\infty\bigl((n+1)c_{n+1}+nc_n\bigr)x^n=a\sum_{n=0}^\infty c_nx^n=a\,f(x).
$$
So the derivative of $(1+x)^{-a}f(x)$ is $(1+x)^{-a-1}\bigl(-af(x)+(1+x)f'(x)\bigr)=0$. This function is constant, and its value at $0$ is $1$. Hence $f(x)=(1+x)^a$.

Now let $a>0$. For $n\ge a$ we have $(n+1)|c_{n+1}|=(n-a)|c_n|$ by {eq}`eq-recursion-of-binomial-coefficients`, that is, $a|c_n|=n|c_n|-(n+1)|c_{n+1}|$. We add these equations for $n=m,\dots,p$ with $m\ge a$ and get
$$
a\sum_{n=m}^p|c_n|=m|c_m|-(p+1)|c_{p+1}|\le m|c_m|.
$$
So $\sum_n|c_n|<\infty$, and $\sum_nc_nx^n$ converges normally on $[-1,1]$. Its sum is continuous on $[-1,1]$ by {prf:ref}`thm-weierstrass-test` and {prf:ref}`thm-exchange-of-limits-of-functions`(2). The function $(1+x)^a$ is
continuous on $[-1,1]$ too, with the value $0$ at $-1$. The two functions agree on $(-1,1)$, so they agree at $1$ and $-1$.
:::

:::{prf:example} Functions of class $C^\infty$ and their Taylor series
:label: ex-smooth-functions-that-are-not-analytic

1. Let $f(x)=e^{-1/x^2}$ for $x\ne0$ and $f(0)=0$. This function is of class $C^\infty$ on $\mathbb{R}$, because $f(x)=\varphi(x^2)$ with the function $\varphi$ of class $C^\infty$ in {prf:ref}`ex-taylor`(3). For $n\ge1$ we have
   $e^{1/x^2}\ge\frac1{n!\,x^{2n}}$ by the exponential series, so $0\le f(x)\le n!\,x^{2n}$ for $x\neq0$, and $\frac{f(x)}{x^n}\to0$ as $x\to0$. This holds also for $n=0$, because it holds for $n=1$. By {prf:ref}`thm-taylor-peano` the polynomial $0$ is the Taylor polynomial of $f$ of order $n$ at $0$. So $f^{(n)}(0)=0$ for all
   $n$. The Taylor series of $f$ at $0$ converges everywhere, and its sum is $0$, but $f(x)>0$ for $x\ne0$.
1. The Taylor series of a function of class $C^\infty$ can have the radius of convergence $0$. For $x\in\mathbb{R}$ let

   $$
   F(x)=\sum_{n=0}^\infty e^{-n}\cos(n^2x).
   $$

   The $j$-th derivative of the term with the index $n$ has at most the absolute value $n^{2j}e^{-n}$, and $\sum_nn^{2j}e^{-n}<\infty$. So $F$ is of class $C^\infty$ by {prf:ref}`cor-calculus-with-series-of-functions`(3), and
   $|F^{(2k)}(0)|=\sum_{n}n^{4k}e^{-n}$ for $k\ge1$. This is at least the term with $n=2k$, and $(2k)!\le(2k)^{2k}$. So for $r>0$

   $$
   \frac{|F^{(2k)}(0)|}{(2k)!}\,r^{2k}\ge\frac{(2k)^{4k}e^{-2k}}{(2k)^{2k}}\,r^{2k}=\Bigl(\frac{2kr}e\Bigr)^{2k}\longrightarrow\infty\qquad\text{as }k\to\infty.
   $$

   Hence the Taylor series of $F$ at $0$ converges only for $x=0$.
1. The function $g(x)=\frac1{1+x^2}$ is of class $C^\infty$ on $\mathbb{R}$, but its Taylor series $\sum_n(-1)^nx^{2n}$ at $0$ converges only for $|x|<1$. The reason can be seen with a complex variable: the function
   $\frac1{1+z^2}$ is not bounded near the points $i$ and $-i$, whose distance from $0$ is $1$.
:::

% history

In his *Cours d'analyse* of 1821 Cauchy found the interval of convergence of a power series from
the roots and the quotients of the coefficients (Chapter VI, §4, pp. 151–152 of
{cite}`Cauchy1821`), and the series of $(1+x)^a$, $e^x$, and $\log(1+x)$ (pp. 165–170 of
{cite}`Cauchy1821`). For the first of them he used his theorem that the sum of a convergent series
of continuous functions is continuous, and he obtained the other two from it by passing to the
limit in every term. Abel remarked in a paper of 1826 on the binomial series that the theorem on
the sum admits exceptions, and gave the series
$\sin\varphi-\frac12\sin2\varphi+\frac13\sin3\varphi-\cdots$ as an example (p. 71 of
{cite}`Abel1839`). In the same paper he proved {prf:ref}`thm-abel-theorem-power-series`, in the
form that the sum tends to its value at the end point (pp. 69–70 of {cite}`Abel1839`). The history
of uniform convergence itself is told on [](#sec-uniform-convergence).

The three series of Cauchy are correct. In his lectures of 1823 he derived them in another way, from
Taylor's formula with a remainder (Thirty-seventh and thirty-eighth lessons, pp. 148 and 152 of
{cite}`Cauchy1823`). There he also gave the function $e^{-1/x^2}$, as an example of a function that
is not the sum of its Taylor series although this series converges (Thirty-eighth lesson, p. 152 of
{cite}`Cauchy1823`).

The book of Dini of 1878 contains the main theorems on series of functions of a real variable, in
terms of remainders: uniform convergence (§91 of {cite}`Dini1878`), the comparison with a
convergent series of constants (§93 of {cite}`Dini1878`), the exchange of limits (§94 of
{cite}`Dini1878`), the continuity of the sum (§98 of {cite}`Dini1878`), and the derivative of the
sum when the series of the derivatives converges uniformly (§105 of {cite}`Dini1878`). The
theorems for sequences are in the textbooks of Rudin (Chapters 7 and 8 of {cite}`Rudin1976`),
Apostol (Chapter 9 of {cite}`Apostol1974`), Abbott (Chapter 6 of {cite}`Abbott2015`), and Knapp
(Chapter I of {cite}`Knapp2016c`). The proofs of {prf:ref}`thm-derivative-of-a-limit` and
{prf:ref}`thm-abel-theorem-power-series` follow Rudin and Abbott.

% formalisation-note

The definition of uniform convergence in Mathlib is in `Mathlib/Topology/UniformSpace/UniformConvergence.lean`. The continuity of uniform limits is in the same directory, in the file `UniformApproximation.lean` (both by Sébastien Gouëzel).
The Weierstrass test and the continuity of sums are in `Mathlib/Analysis/Normed/Group/FunctionSeries.lean`, and the derivatives of sums in `Mathlib/Analysis/Calculus/SmoothSeries.lean` (both by Sébastien Gouëzel). The
derivative of a limit is in `Mathlib/Analysis/Calculus/UniformLimitsDeriv.lean` (by Kevin H. Wilson), for functions on open sets, and the integral of a limit in
`Mathlib/MeasureTheory/Integral/DominatedConvergence.lean` (by Zhouhang Zhou, Yury Kudryashov, Patrick Massot, and Louis (Yiyang) Liu). Abel's theorem is in `Mathlib/Analysis/Complex/AbelLimit.lean` (by Jeremy Tan), as a
statement on the limit; the uniform convergence up to the end point was not found in Mathlib at this commit. The binomial series is in `Mathlib/Analysis/Analytic/Binomial.lean` (by Vasilii Nesterov and Andrew Yang).
Tau Ceti has the derivatives and the antiderivative of a power series with the centre $0$ in `TauCeti/Analysis/Analytic/OfScalars.lean`, the series of the logarithm on the closed unit disc without the point $1$ in
`TauCeti/Analysis/SpecialFunctions/Complex/Log/UnitCircle.lean`, and the derivative of a limit on convex sets that need not be open in `TauCeti/Analysis/Calculus/UniformLimitsDeriv.lean` (all by the Tau Ceti contributors).
