---
description: "Peak functions and approximate identities: integrals of a continuous function against functions of mass near 1, concentrated near a point, converge to its value there."
---

(sec-peak-functions)=
# Peak functions and approximate identities

If nonnegative functions $\varphi_1,\varphi_2,\dots$ have total mass close to $1$, and if their mass is concentrated near one point $x_0$,
then the integrals $\int\varphi_n(x)g(x)\,dx$ converge to the value $g(x_0)$ of a continuous function $g$. In this way integral operators
approximate the identity operator. Two constructions give many examples: the normalised powers $c^n$ of a function $c$ with only one point
of maximum, and the dilations $t^n\varphi(tx)$ of one integrable function $\varphi$ on $\mathbb{R}^n$.

This page contains, as its main results, the theorem on the limit of the integrals $\int\varphi_ng\,d\mu$ for functions that peak at a
point ({prf:ref}`thm-integrals-against-peak-functions`), and its two applications, to the powers of a function with a unique maximum
({prf:ref}`thm-powers-with-a-unique-maximum`) and to dilations of an integrable function
({prf:ref}`thm-dilations-of-an-integrable-function`).

It also contains the definition of sequences of functions that peak at a point ({prf:ref}`def-functions-peaking-at-a-point`), and
the approximation of a continuous function by polynomials that are obtained from the powers of $1-x^2$
({prf:ref}`ex-polynomials-from-peak-functions`).

**Conventions.** On this page $E$ is a real Banach space, and integrals of functions with values in $E$ are Bochner integrals
({prf:ref}`def-bochner-integral`). A neighbourhood of a point $x_0$ is a set that contains an open set $U$ with $x_0\in U$. On
$\mathbb{R}^n$ the norm $|x|$ is the Euclidean norm, $dx$ stands for Lebesgue measure, and $n\geq1$. For the convolution with smooth
functions with compact support see also [](#sec-sobolev-spaces).

:::{prf:definition} Functions peaking at a point
:label: def-functions-peaking-at-a-point

Let $X$ be a topological space with a $\sigma$-finite measure $\mu$ on a $\sigma$-algebra that contains the open sets, and let $x_0\in X$.
A sequence of measurable functions $\varphi_n\colon X\to[0,\infty)$ *peaks at* $x_0$ if it has the following two properties.

1. For every open set $U$ with $x_0\in U$ the functions $\varphi_n$ converge to $0$ uniformly on $X\setminus U$.
1. There is a measurable neighbourhood $V$ of $x_0$ with $\mu(V)<\infty$ and $\int_V\varphi_n\,d\mu\to1$.
:::

If (1) holds, and (2) holds for one set $V$, then (2) holds for every measurable neighbourhood $V'$ of $x_0$ with finite measure. Indeed,
by (1) the integrals of $\varphi_n$ over $V\setminus V'$ and over $V'\setminus V$ converge to $0$.

:::{prf:theorem} Integrals against peak functions
:label: thm-integrals-against-peak-functions

Let $X$, $\mu$, and $x_0$ be as in {prf:ref}`def-functions-peaking-at-a-point`, and let $(\varphi_n)$ be a sequence that peaks at
$x_0$. Let $g\colon X\to E$ be an integrable function, and let $v\in E$ be a vector such that for every $\varepsilon>0$ there is a
neighbourhood $U$ of $x_0$ with $\|g(x)-v\|\leq\varepsilon$ for all $x\in U$. Then $\varphi_ng$ is integrable for all large $n$, and

$$
\int_X\varphi_n(x)\,g(x)\,d\mu(x)\to v .
$$

In particular, if $g$ is continuous at $x_0$, then the limit is $g(x_0)$.
:::

:::{prf:proof}
Let $V$ be as in {prf:ref}`def-functions-peaking-at-a-point`(2). Let $\varepsilon>0$, and let $U$ be an open set with
$x_0\in U\subseteq V$ and $\|g(x)-v\|\leq\varepsilon$ for all $x\in U$. Let $s_n$ be the supremum of $\varphi_n$ on $X\setminus U$, or
$s_n=0$ if this set is empty. Then $s_n\to0$. For large $n$ the function $\varphi_n$ is integrable over $V$, and $s_n\leq1$. So

$$
\int_X\varphi_n\|g\|\,d\mu\leq(\|v\|+\varepsilon)\int_V\varphi_n\,d\mu+s_n\int_X\|g\|\,d\mu<\infty ,
$$

and $\varphi_ng$ is integrable. We have

$$
\int_X\varphi_ng\,d\mu-v\int_V\varphi_n\,d\mu
=\int_U\varphi_n\,(g-v)\,d\mu+\int_{X\setminus U}\varphi_ng\,d\mu-v\int_{V\setminus U}\varphi_n\,d\mu .
$$

The norm of the right side is at most $\varepsilon\int_V\varphi_n\,d\mu+s_n\int_X\|g\|\,d\mu+s_n\|v\|\,\mu(V)$, and this converges to
$\varepsilon$. Since $\varepsilon$ is arbitrary and $\int_V\varphi_n\,d\mu\to1$, the claim follows.
:::

If $S$ is a measurable subset of $X$ with $x_0\in S$, then the theorem can be applied to the subspace $S$. Then only the values of $g$ on
$S$ matter. If the functions $\varphi_t$ depend on a real parameter $t\to\infty$, then the theorem can be applied to all sequences
$t_n\to\infty$.

:::{prf:theorem} Powers of a function with a unique maximum
:label: thm-powers-with-a-unique-maximum

Let $X$ be a compact space with a finite measure $\mu$ on a $\sigma$-algebra that contains the open sets, and let $x_0\in X$ be a point
such that $\mu(U)>0$ for every open set $U$ with $x_0\in U$. Let $c\colon X\to[0,\infty)$ be a continuous function with $c(x_0)>0$ and
$c(x)<c(x_0)$ for all $x\neq x_0$, and let $g\colon X\to E$ be integrable, and continuous at $x_0$. Then $\int_Xc^n\,d\mu>0$ for every
$n$, and

$$
\frac{\int_Xc(x)^n\,g(x)\,d\mu(x)}{\int_Xc(x)^n\,d\mu(x)}\to g(x_0)\qquad\text{as }n\to\infty .
$$
:::

:::{prf:proof}
The set $\{x\in X:c(x)>\frac12c(x_0)\}$ is open and contains $x_0$. So its measure is positive, and $\int_Xc^n\,d\mu>0$. Let $\varphi_n$
be the quotient of $c^n$ and $\int_Xc^n\,d\mu$. We show that the sequence $(\varphi_n)$ peaks at $x_0$. Then the claim is
{prf:ref}`thm-integrals-against-peak-functions`. The second property holds with $V=X$, because $\int_X\varphi_n\,d\mu=1$. Let $U$ be an
open set with $x_0\in U$ and $U\neq X$. The set $X\setminus U$ is compact, and so $c$ has a maximum $s$ on it, with $s<c(x_0)$. Let
$s<r<c(x_0)$, and let $m$ be the measure of the open set $\{x\in X:c(x)>r\}$, which contains $x_0$. Then $m>0$, and
$\int_Xc^n\,d\mu\geq r^nm$. So $\varphi_n\leq\frac1m\big(\frac sr\big)^n$ on $X\setminus U$, and this converges to $0$.
:::

:::{prf:theorem} Dilations of an integrable function
:label: thm-dilations-of-an-integrable-function

Let $\varphi\colon\mathbb{R}^n\to\mathbb{R}$ be an integrable function, and let $a=\int\varphi(x)\,dx$. For a function
$g\colon\mathbb{R}^n\to E$, a point $x\in\mathbb{R}^n$, and $t>0$ let

$$
g_t(x)=\int t^n\varphi(t(x-y))\,g(y)\,dy=\int\varphi(z)\,g\Big(x-\frac zt\Big)\,dz ,
$$

if $y\mapsto\varphi(t(x-y))g(y)$ is integrable.

1. Suppose that $\varphi\geq0$ and that $|x|^n\varphi(x)\to0$ as $|x|\to\infty$. If $g$ is integrable, and continuous at $x$, then
   $g_t(x)$ is defined for all large $t$, and $g_t(x)\to a\,g(x)$ as $t\to\infty$.
1. If $g$ is bounded and strongly measurable, then $g_t(x)$ is defined for all $t>0$ and all $x$. If moreover $g$ is continuous at $x$,
   then $g_t(x)\to a\,g(x)$ as $t\to\infty$.
1. If $g$ is bounded and uniformly continuous, then $g_t\to a\,g$ uniformly on $\mathbb{R}^n$ as $t\to\infty$.
:::

:::{prf:proof}
The two integrals in the definition of $g_t(x)$ are equal by the substitution $z=t(x-y)$
({prf:ref}`thm-lebesgue-measure-on-euclidean-space`(2) and (3)).

(1) If $a=0$, then $\varphi=0$ almost everywhere, and $g_t(x)=0$. If $a>0$, we may assume that $a=1$. Let $t_k\to\infty$, and let
$\varphi_k(y)=t_k^n\varphi(t_k(x-y))$. We show that $(\varphi_k)$ peaks at $x$. Let $V$ be the ball with centre $x$ and radius $1$. By the
same substitution the integral of $\varphi_k$ over $V$ is the integral of $\varphi$ over the ball with centre $0$ and radius $t_k$, and it
converges to $1$. Let $\delta>0$. For $|y-x|\geq\delta$ we have

$$
\varphi_k(y)=|x-y|^{-n}\,|t_k(x-y)|^n\,\varphi(t_k(x-y))\leq\delta^{-n}\sup_{|z|\geq t_k\delta}|z|^n\varphi(z),
$$

and the right side converges to $0$. So the claim follows from {prf:ref}`thm-integrals-against-peak-functions`.

(2) The function $z\mapsto\varphi(z)g(x-\frac zt)$ is strongly measurable, and its norm is at most $C|\varphi(z)|$ if $\|g\|\leq C$. So it
is integrable. If $g$ is continuous at $x$, then it converges to $\varphi(z)g(x)$ as $t\to\infty$, for every $z$. The claim is dominated
convergence.

(3) Let $w(s)$ be the supremum of $\|g(y)-g(y')\|$ over all $y,y'$ with $|y-y'|\leq s$. This number is at most $2C$ if $\|g\|\leq C$, and
$w(s)\to0$ as $s\to0$. For all $x$ we have

$$
\|g_t(x)-a\,g(x)\|\leq\int|\varphi(z)|\,\Big\|g\Big(x-\frac zt\Big)-g(x)\Big\|\,dz\leq\int|\varphi(z)|\,w\Big(\frac{|z|}t\Big)\,dz .
$$

The right side does not depend on $x$, and it converges to $0$ by dominated convergence.
:::

In (1) the function $g$ can be unbounded far away from $x$, and this is the reason for the condition on the decrease of $\varphi$.

:::{prf:example} Polynomials from the powers of $1-x^2$
:label: ex-polynomials-from-peak-functions

Let $g\colon[0,1]\to E$ be a continuous function with $g(0)=g(1)=0$. For $m\geq1$ let $c_m$ be the integral of $(1-u^2)^m$ over $[-1,1]$.
The functions

$$
P_m(x)=\frac1{c_m}\int_0^1(1-(x-y)^2)^m\,g(y)\,dy
$$

are polynomials in $x$ with coefficients in $E$, and they converge to $g$ uniformly on $[0,1]$ as $m\to\infty$.
:::

:::{prf:proof}
The function $(1-(x-y)^2)^m$ is a polynomial in $x$ whose coefficients are polynomials in $y$. So $P_m$ is a polynomial in $x$ with
coefficients in $E$. Let $g(y)=0$ for $y\in\mathbb{R}\setminus[0,1]$. Then $g$ is continuous on $\mathbb{R}$ and vanishes outside a
compact set, and so it is uniformly continuous. For $s\geq0$ let $w(s)$ be the supremum of $\|g(y)-g(y')\|$ over all real numbers $y,y'$
with $|y-y'|\leq s$. Then $w(s)\to0$ as $s\to0$. Let $x\in[0,1]$. The substitution $u=x-y$ gives an integral over
$[x-1,x]\subseteq[-1,1]$, and $g(x-u)=0$ for all other $u\in[-1,1]$. So

$$
\|P_m(x)-g(x)\|=\Big\|\frac1{c_m}\int_{-1}^1(1-u^2)^m\,(g(x-u)-g(x))\,du\Big\|\leq\frac1{c_m}\int_{-1}^1(1-u^2)^m\,w(|u|)\,du .
$$

The function $u\mapsto w(|u|)$ on $[-1,1]$ is bounded and monotone on $[-1,0]$ and on $[0,1]$, it is continuous at $0$, and its value
there is $0$. The function $1-u^2$ has its only maximum on $[-1,1]$ at $u=0$. So the right side converges to $0$ by
{prf:ref}`thm-powers-with-a-unique-maximum`.
:::

A continuous function $g$ on $[0,1]$ is the sum of a function as in the example and of the polynomial $(1-x)g(0)+xg(1)$. So the example
shows again that polynomials are dense in the continuous functions on a compact interval. Another proof, with an estimate for the error,
uses the Bernstein polynomials ({prf:ref}`thm-bernstein-approximation`).

% history
Knapp calls a sequence of functions with these properties an approximate identity. In Knapp's book the first examples are the powers of
$1-x^2$, in the proof of Weierstrass's approximation theorem, and the kernels of Fejér for Fourier series (§§ I.9
and I.10 of {cite}`Knapp2016c`). The dilations of an integrable function are treated there for bounded functions $g$, and for the spaces $L^1$ and
$L^2$ (Theorem 6.20, p. 350 of {cite}`Knapp2016c`). {prf:ref}`thm-integrals-against-peak-functions` and item (1) of
{prf:ref}`thm-dilations-of-an-integrable-function`, where $g$ is only integrable, are taken from Mathlib.

The text follows Mathlib in the statements about integrable functions $g$, and {cite:p}`Knapp2016c` in items (2) and (3) of
{prf:ref}`thm-dilations-of-an-integrable-function` and in {prf:ref}`ex-polynomials-from-peak-functions`.

% formalisation-note

The formalisation links on this page point to Mathlib: to `MeasureTheory.Integral.PeakFunction` (by Sébastien Gouëzel).
