(sec-jensens-inequality-for-integrals)=
# Jensen's inequality for integrals

The value of a convex function at the mean of a function is at most the mean of its values. For finitely many numbers this is Jensen's inequality for weighted means ({prf:ref}`thm-jensen`). This page treats means that are integrals over a finite measure space, first for real functions and then for functions with values in a Banach space. For example, if $X$ is a random variable with a finite expectation, then $(\mathbb{E}X)^2\le\mathbb{E}(X^2)$, because the function $t\mapsto t^2$ is convex.

The mean of a function with values in a closed convex set belongs to this set, and Jensen's inequality says the same for the set of the points above the graph of the convex function. If the set is strictly convex, then the mean lies in its interior, unless the function is constant almost everywhere. In the same way the inequality is strict for strictly convex functions.

This page contains the following statements.

* {prf:ref}`thm-jensen-for-integrals` and {prf:ref}`cor-geometric-means-of-functions`: Jensen's inequality for real functions, and the means of a positive function.
* {prf:ref}`thm-jensen-in-banach-spaces` and {prf:ref}`ex-jensen-without-semicontinuity`: Jensen's inequality in Banach spaces, and the role of semicontinuity.
* {prf:ref}`lem-means-over-complementary-sets`, {prf:ref}`thm-strict-jensen-inequality`, and {prf:ref}`cor-means-in-strictly-convex-spaces`: means in the interior of a convex set, strict inequalities, and means in strictly convex spaces.

Throughout, $(X,\mathcal{A},\mu)$ is a measure space with $0<\mu(X)<\infty$, and $E$ is a real Banach space. Functions $f\colon X\to E$ are integrated in the sense of {prf:ref}`def-bochner-integral`, and real functions in the sense of {prf:ref}`def-integrable-function`. For an integrable function $f$ and a set $A\in\mathcal{A}$ with $\mu(A)>0$ we write

$$
m_A(f)=\frac1{\mu(A)}\int_Af\,d\mu\qquad\text{and}\qquad m(f)=m_X(f)
$$

for the *means* of $f$ over $A$ and over $X$. If $\varphi$ is a function on a set $C$ and $f(x)\in C$ for almost every $x$, then $\varphi\circ f$ is defined almost everywhere. Statements for a convex function $\varphi$ give statements for the concave function $-\varphi$, with the opposite inequalities.

(sec-jensens-inequality-for-real-functions)=
## Real functions

:::{prf:theorem} Jensen's inequality for integrals
:label: thm-jensen-for-integrals

Let $I\subseteq\mathbb{R}$ be an interval, let $\varphi\colon I\to\mathbb{R}$ be a convex function, and let $f\colon X\to\mathbb{R}$ be a measurable function with $f(x)\in I$ for almost every $x$.

1. If $f$ is integrable, then $m(f)\in I$, the integral of $\varphi\circ f$ exists in $(-\infty,\infty]$, and

   $$
   \varphi\Bigl(\frac1{\mu(X)}\int f\,d\mu\Bigr)\le\frac1{\mu(X)}\int\varphi\circ f\,d\mu.
   $$

1. Let $f$ be integrable and $\varphi$ strictly convex. Then equality holds in (1) if and only if $f(x)=m(f)$ for almost every $x$.
1. Let $g\colon X\to[0,\infty)$ be an integrable function with $\int g\,d\mu>0$ such that $gf$ is integrable. Then

   $$
   \varphi\Bigl(\frac{\int gf\,d\mu}{\int g\,d\mu}\Bigr)\le\frac{\int g\,(\varphi\circ f)\,d\mu}{\int g\,d\mu},
   $$

   where the argument on the left-hand side belongs to $I$ and the integral on the right-hand side exists in $(-\infty,\infty]$.
:::

:::{prf:proof}
(1) and (2) Let $m=m(f)$. If $a\in\mathbb{R}$ is a lower bound of $I$, then $f-a\ge0$ almost everywhere. So $m\ge a$, and $m=a$ only if $f=a$ almost everywhere. The same holds for upper bounds. Hence either $m$ is an inner point of $I$, or $m$ is an endpoint of $I$ and $f=m$ almost everywhere. In the second case $m\in I$ because $\mu(X)>0$, and both sides of the inequality are equal to $\varphi(m)$.

Let $m$ be an inner point of $I$. The function $\varphi$ is continuous in the interior of $I$ by {prf:ref}`thm-convex-one-sided-derivatives`, and $I$ has at most two other points. So $\varphi$ is Borel measurable, and $\varphi\circ f$ is measurable. By the same theorem and by {prf:ref}`prop-support-lines`(1) there is a number $k$ with $\varphi(y)\ge\varphi(m)+k(y-m)$ for all $y\in I$. So

$$
h=\varphi\circ f-\varphi(m)-k(f-m)
$$

is nonnegative almost everywhere. The function $\varphi(m)+k(f-m)$ is integrable, and its integral is $\varphi(m)\mu(X)$. So the integral of $\varphi\circ f$ exists, and it is equal to $\varphi(m)\mu(X)+\int h\,d\mu\ge\varphi(m)\mu(X)$.

If equality holds, then $h=0$ almost everywhere. If $\varphi$ is strictly convex, then $\varphi(y)>\varphi(m)+k(y-m)$ for all $y\ne m$ in $I$, because otherwise $\varphi$ would be smaller than $\varphi(m)+k(z-m)$ at the midpoint $z$ of $m$ and $y$. So $f=m$ almost everywhere. Conversely, equality holds if $f=m$ almost everywhere.

(3) Apply (1) to the measure $\nu$ with $\nu(A)=\int_Ag\,d\mu$. It is finite and not zero, and $\int h\,d\nu=\int gh\,d\mu$ for all measurable functions $h$ for which one of the two integrals exists ({prf:ref}`thm-integration-with-density`).
:::

The inequality for densities ({prf:ref}`prop-jensen-for-densities`) is the case $I=[0,\infty)$. The theorem does not assume that $\varphi$ is continuous at the endpoints of $I$, where a convex function can have a jump.

:::{prf:corollary} Geometric means and means with exponents
:label: cor-geometric-means-of-functions

Let $f\colon X\to(0,\infty)$ be a measurable function.

1. If $\log f$ is integrable, then $\exp(m(\log f))\le\frac1{\mu(X)}\int f\,d\mu$. If $f$ is also integrable, then equality holds if and only if $f$ is constant almost everywhere.
1. Let $0<r<s$, and let $f^s$ be integrable. Then $f^r$ is integrable, and $m(f^r)^{1/r}\le m(f^s)^{1/s}$. Equality holds if and only if $f$ is constant almost everywhere.
:::

:::{prf:proof}
The exponential function on $\mathbb{R}$ and, for $s>r$, the function $t\mapsto t^{s/r}$ on $[0,\infty)$ are strictly convex by {prf:ref}`prop-convex-elementary-functions`. So (1) is {prf:ref}`thm-jensen-for-integrals` for the function $\log f$ and $\varphi=\exp$. In (2) we have $f^r\le1+f^s$, so $f^r$ is integrable, and the theorem for $f^r$ and $\varphi(t)=t^{s/r}$ gives $m(f^r)^{s/r}\le m(f^s)$.
:::

The number $\exp(m(\log f))$ is the *geometric mean* of $f$. For a finite set $X$ the corollary contains the inequality of the arithmetic and the geometric mean for positive numbers ({prf:ref}`thm-weighted-am-gm`) and a part of {prf:ref}`thm-power-means`.

(sec-jensens-inequality-in-banach-spaces)=
## Functions with values in a Banach space

:::{prf:theorem} Jensen's inequality in Banach spaces
:label: thm-jensen-in-banach-spaces

Let $C$ be a closed convex subset of $E$, let $\varphi\colon C\to\mathbb{R}$ be a convex and lower semicontinuous function, and let $f\colon X\to E$ be an integrable function with $f(x)\in C$ for almost every $x$ such that $\varphi\circ f$ is integrable. Then $m(f)\in C$, and

$$
\varphi(m(f))\le m(\varphi\circ f).
$$
:::

:::{prf:proof}
The set $K=\{(y,t)\in C\times\mathbb{R}:\varphi(y)\le t\}$ is a closed convex subset of the Banach space $E\times\mathbb{R}$ by {prf:ref}`prop-epigraphs-of-convex-functions`(1) and (3). The function $F(x)=(f(x),\varphi(f(x)))$ has its values in $K$ for almost every $x$, and it is integrable. Its mean is $(m(f),m(\varphi\circ f))$, by {prf:ref}`prop-bochner-integral-properties`(1) for the two projections. By {prf:ref}`prop-bochner-integral-properties`(3) the mean belongs to $K$.
:::

For example, the norm is a continuous convex function, and for it the theorem says that $\|m(f)\|\le m(\|f\|)$.

:::{prf:example} A convex function that is not lower semicontinuous
:label: ex-jensen-without-semicontinuity

In infinite dimensions the theorem does not hold for all convex functions. Let $E=\ell^1$ with the unit vectors $e_1,e_2,\dots$, let $X=\{1,2,\dots\}$ with the measure $\mu(\{n\})=2^{-n}$, and let $f(n)=e_n$. Then $f$ is integrable, and $m(f)=\sum_n2^{-n}e_n$. This vector is not a linear combination of finitely many of the vectors $e_n$. So there is a linear map $\varphi\colon E\to\mathbb{R}$ with $\varphi(e_n)=0$ for all $n$ and $\varphi(m(f))=1$. It is convex, and $\varphi(m(f))=1>0=m(\varphi\circ f)$.
:::

(sec-strict-jensen-inequalities)=
## Strict inequalities

:::{prf:lemma} Means over complementary sets
:label: lem-means-over-complementary-sets

Let $f\colon X\to E$ be an integrable function for which $f=m(f)$ almost everywhere does not hold. Then there is a set $A\in\mathcal{A}$ with $\mu(A)>0$ and $\mu(X\setminus A)>0$ such that $m_A(f)\ne m_{X\setminus A}(f)$.
:::

:::{prf:proof}
By {prf:ref}`prop-bochner-integral-properties`(5) for the function $f-m(f)$ there is a set $A\in\mathcal{A}$ with $\int_Af\,d\mu\ne\mu(A)\,m(f)$. So $\mu(A)>0$ and $m_A(f)\ne m(f)$. If $\mu(X\setminus A)=0$, then $m_A(f)=m(f)$. So $\mu(X\setminus A)>0$. Since

$$
m(f)=\frac{\mu(A)}{\mu(X)}m_A(f)+\frac{\mu(X\setminus A)}{\mu(X)}m_{X\setminus A}(f),
$$

the two means on the right-hand side are different.
:::

:::{prf:theorem} Means in the interior and the strict inequality
:label: thm-strict-jensen-inequality

Let $C$ be a convex subset of $E$, and let $f\colon X\to E$ be an integrable function with $f(x)\in C$ for almost every $x$.

1. If $m_A(f)$ is an inner point of $C$ for some $A\in\mathcal{A}$ with $\mu(A)>0$, then $m(f)$ is an inner point of $C$.
1. Let $C$ be closed and strictly convex. Then $f=m(f)$ almost everywhere, or $m(f)$ is an inner point of $C$.
1. Let $C$ be closed, let $\varphi\colon C\to\mathbb{R}$ be strictly convex and lower semicontinuous, and let $\varphi\circ f$ be integrable. Then $f=m(f)$ almost everywhere, or $\varphi(m(f))<m(\varphi\circ f)$.
:::

:::{prf:proof}
(1) If $\mu(X\setminus A)=0$, then $m(f)=m_A(f)$. Otherwise let $p=m_A(f)$ and $q=m_{X\setminus A}(f)$. By {prf:ref}`prop-bochner-integral-properties`(3) the point $q$ belongs to the closure of $C$. We have $m(f)=sp+tq$ with $s,t>0$ and $s+t=1$. Let $\rho>0$ be such that $C$ contains all points $p+v$ with $\|v\|<\rho$, and choose $q'\in C$ with $t\|q-q'\|<\frac12s\rho$. If $\|v\|<\frac12s\rho$, then

$$
m(f)+v=s\Bigl(p+\frac1s\bigl(v+t(q-q')\bigr)\Bigr)+tq'\in C .
$$

So $m(f)$ is an inner point of $C$.

(2) and (3) Suppose that $f=m(f)$ almost everywhere does not hold, and let $A$ be a set as in {prf:ref}`lem-means-over-complementary-sets`. The means $p=m_A(f)$ and $q=m_{X\setminus A}(f)$ belong to $C$ and are different, and $m(f)=sp+tq$ with $s=\mu(A)/\mu(X)$ and $t=\mu(X\setminus A)/\mu(X)$. If $C$ is strictly convex, then $m(f)$ is an inner point of $C$. If $\varphi$ is as in (3), then

$$
\varphi(m(f))<s\varphi(p)+t\varphi(q)\le s\,m_A(\varphi\circ f)+t\,m_{X\setminus A}(\varphi\circ f)=m(\varphi\circ f)
$$

by {prf:ref}`thm-jensen-in-banach-spaces` for the restrictions of $\mu$ to $A$ and to $X\setminus A$.
:::

:::{prf:corollary} Means in strictly convex spaces
:label: cor-means-in-strictly-convex-spaces

Let $E$ be strictly convex, let $r\ge0$, and let $f\colon X\to E$ be an integrable function with $\|f(x)\|\le r$ for almost every $x$. Then $f$ is constant almost everywhere, or

$$
\Bigl\|\int f\,d\mu\Bigr\|<r\,\mu(X).
$$
:::

:::{prf:proof}
If $r=0$, then $f=0$ almost everywhere. Let $r>0$. The closed ball $C$ with the centre $0$ and the radius $r$ is strictly convex, because it is a multiple of the closed unit ball. So $f=m(f)$ almost everywhere or $\|m(f)\|<r$ by {prf:ref}`thm-strict-jensen-inequality`(2), since every inner point of $C$ has a norm smaller than $r$.
:::

The assumption on the space is necessary. In $\mathbb{R}^2$ with the norm $\|(u,v)\|=\max(|u|,|v|)$ the function $f(x)=(1,x)$ on the interval $[0,1]$ with Lebesgue measure is not constant. But $\|f(x)\|=1$ for all $x$, and $m(f)=(1,\frac12)$ also has the norm $1$. The corollary for finitely many points is {prf:ref}`prop-convex-combinations-in-strictly-convex-sets`(2).

% history

Jensen's paper of 1906 on convex functions first proves the inequality for finite weighted means and then passes to integrals over the interval from $0$ to $1$, with a positive weight function and for continuous convex functions (§4, pp. 186–187 of {cite}`Jensen1906`). The examples there include powers and the geometric mean (p. 187 of {cite}`Jensen1906`). In their book of 2016, Hytönen, van Neerven, Veraar, and Weis trace the recognition of convexity in general, and of this inequality in particular, for scalar-valued functions back to that paper. They prove the inequality for functions with values in a Banach space, by means of a sequence of affine functions whose supremum is the convex function (Lemma 1.2.10 and Proposition 1.2.11, p. 19, and p. 61 of {cite}`HytonenNeervenVeraarWeis2016`). The proof by means of the set of the points above the graph, which is given here, is the one in Mathlib.

% formalisation-note

Jensen's inequality in Banach spaces, the statements on means in the interior, and the strict inequalities are formalised in Mathlib, in `Mathlib/Analysis/Convex/Integral.lean` (by Yury Kudryashov). There $\varphi$ is assumed to be continuous on $C$. The version for intervals that are not closed and the version with a weight function were not found there.
