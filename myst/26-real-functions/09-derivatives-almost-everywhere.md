(sec-derivatives-almost-everywhere)=
# Derivatives almost everywhere

A monotone function of a real variable has a derivative at almost every point, although it can have a dense set of points of
discontinuity. The derivative does not determine the function in general: there are continuous nondecreasing functions that are not
constant and have the derivative $0$ almost everywhere. The absolutely continuous functions are exactly the functions that are the
integrals of their derivatives.

This page contains, as its main results, Lebesgue's theorem on the derivatives of monotone functions
({prf:ref}`thm-derivatives-of-monotone-functions`), the theorem that an indefinite integral has the integrated function as its
derivative almost everywhere ({prf:ref}`thm-derivatives-of-indefinite-integrals`), and the fundamental theorem of calculus for
absolutely continuous functions ({prf:ref}`thm-fundamental-theorem-absolutely-continuous`).

It also contains the derivatives of functions of bounded variation and of Lipschitz functions
({prf:ref}`cor-derivatives-of-functions-of-bounded-variation`); consequences for products, for monotone functions, and for functions
with derivative zero ({prf:ref}`cor-consequences-of-the-fundamental-theorem`); and the derivative of the Cantor function
({prf:ref}`ex-derivative-of-the-cantor-function`).

**Conventions.** On this page $\lambda$ is Lebesgue measure on $\mathbb{R}$, and $I\subseteq\mathbb{R}$ is an interval with more
than one point. Derivatives are those of {prf:ref}`def-derivative`; at an endpoint of $I$ they are one-sided. If $f$ is
differentiable at almost every point of $I$, then $f'$ is a function that is defined almost everywhere. We say that it is measurable, or
integrable, if it is equal almost everywhere to a function with this property. For $x\leq y$ in $I$ the function $f\colon I\to E$ with
values in a normed space $E$ has the variation $V(f;[x,y])$ on $[x,y]$ ({prf:ref}`def-variation-of-a-function`).

(sec-dae-monotone)=
## Monotone functions

:::{prf:theorem} Lebesgue's theorem on the derivatives of monotone functions
:label: thm-derivatives-of-monotone-functions

Let $f\colon I\to\mathbb{R}$ be nondecreasing.

1. The function $f$ is differentiable at almost every point of $I$.
1. The function $f'$ is measurable, and

   $$
   0\leq\int_{[x,y]}f'\,d\lambda\leq f(y)-f(x)\qquad\text{for all }x\leq y\text{ in }I.
   $$

1. Let $I=\mathbb{R}$, and let $\mu$ be the Borel measure on $\mathbb{R}$ with $\mu((x,y])=f(y+)-f(x+)$ for all $x\leq y$. Then
   $f'=\frac{d\mu}{d\lambda}$ almost everywhere.
:::

:::{prf:proof}
Let first $I=\mathbb{R}$. The function $F(x)=f(x+)$ is nondecreasing and right-continuous, and $F(x-)=f(x-)$. So the measure $\mu$ in (3)
exists by {prf:ref}`thm-lebesgue-stieltjes`. Let $g=\frac{d\mu}{d\lambda}$. We apply {prf:ref}`thm-differentiation-of-measures` with
the Vitali family of {prf:ref}`prop-examples-of-vitali-families`(3), which contains the intervals with the endpoint $x$. For almost
every $x\in\mathbb{R}$ the number $g(x)$ is finite and

$$
\frac{\mu([x,y])}{y-x}\to g(x)\quad\text{as }y\to x,\ y>x,\qquad\text{and}\qquad\frac{\mu([y,x])}{x-y}\to g(x)\quad\text{as }y\to x,\ y<x .
$$ (eq-quotients-of-stieltjes-measure)

The function $f$ has only countably many points of discontinuity by {prf:ref}`thm-limits-of-functions-of-bounded-variation`(3). Let $x$
be a point with {eq}`eq-quotients-of-stieltjes-measure` at which $f$ is continuous. We show that $f'(x)=g(x)$.

For $y>x$ we have $\mu([x,y])=F(y)-F(x-)=f(y+)-f(x)$. Let $x<y<x+1$, and put $y'=y-(y-x)^2$. Then $x<y'<y$, and so
$f(y'+)\leq f(y)\leq f(y+)$. It follows that

$$
\mu([x,y'])\leq f(y)-f(x)\leq\mu([x,y]).
$$

We divide by $y-x$. Since $y'-x=(y-x)(1-(y-x))$, both bounds converge to $g(x)$ as $y\to x$. Let now $x-1<y<x$, and put $y'=y+(x-y)^2$.
Then $y<y'<x$, and $\mu([y,x])=F(x)-F(y-)=f(x)-f(y-)$. From $f(y-)\leq f(y)\leq f(y'-)$ we obtain
$\mu([y',x])\leq f(x)-f(y)\leq\mu([y,x])$, and we divide by $x-y$. So the derivative of $f$ at $x$ is $g(x)$. This proves (1) and (3) for
$I=\mathbb{R}$. The function $g$ is a density of the absolutely continuous part of $\mu$. For $x<y$ we conclude that

$$
0\leq\int_{[x,y]}f'\,d\lambda=\int_{(x,y)}g\,d\lambda\leq\mu((x,y))=f(y-)-f(x+)\leq f(y)-f(x).
$$

Let $I$ be arbitrary, and let $x<y$ in $I$. We extend the restriction of $f$ to $[x,y]$ to a nondecreasing function on $\mathbb{R}$ that
is constant on $(-\infty,x]$ and on $[y,\infty)$. By the first part $f$ is differentiable at almost every point of $(x,y)$, its derivative
is measurable there, and (2) holds for $x$ and $y$. Since $I$ is the union of its endpoints and of a sequence of such intervals $(x,y)$,
this proves (1) and (2).
:::

:::{prf:corollary} Functions of bounded variation and Lipschitz functions
:label: cor-derivatives-of-functions-of-bounded-variation

Let $E$ be a real normed space of finite dimension, and let $f\colon I\to E$ be locally of bounded variation. Then $f$ is differentiable
at almost every point of $I$, the function $f'$ is measurable, and

$$
\int_{[x,y]}\|f'\|\,d\lambda\leq V(f;[x,y])\qquad\text{for all }x\leq y\text{ in }I.
$$

In particular this holds for every function $f\colon I\to E$ for which there is a number $C$ with $\|f(x)-f(y)\|\leq C|x-y|$ for all
$x,y\in I$, and then $\|f'\|\leq C$.
:::

:::{prf:proof}
All norms on $E$ are equivalent ({prf:ref}`thm-finite-dimensional-norms`). So it suffices to prove differentiability and measurability
for the coordinates of $f$ with respect to a basis of $E$. They are locally of bounded variation by
{prf:ref}`prop-rules-for-the-variation-of-functions`(4). By {prf:ref}`thm-jordan-decomposition-of-functions`(1) each of them is
the difference of two nondecreasing functions, and we apply {prf:ref}`thm-derivatives-of-monotone-functions`.

Let $v$ be a variation function of $f$. It is nondecreasing, and $\|f(t)-f(s)\|\leq V(f;[s,t])=v(t)-v(s)$ for $s\leq t$ in $I$. So
$\|f'\|\leq v'$ almost everywhere, and {prf:ref}`thm-derivatives-of-monotone-functions`(2) for $v$ gives
$\int_{[x,y]}\|f'\|\,d\lambda\leq v(y)-v(x)=V(f;[x,y])$. A Lipschitz function satisfies $V(f;[x,y])\leq C(y-x)$, and the bound for its
derivative is clear.
:::

For Lipschitz functions of several variables see also {prf:ref}`thm-rademacher`.

The assumption that $E$ has finite dimension is necessary. The function $f\colon[0,1]\to L^1([0,1])$ with $f(t)=1_{[0,t]}$ satisfies
$\|f(t)-f(s)\|=|t-s|$, and it is not differentiable at any point. For $s<t$ the difference quotient $\frac1{t-s}1_{(s,t]}$ has norm $1$.
If one of the numbers $s$ and $t$ is fixed and $t-s\to0$, then these functions converge to $0$ almost everywhere, and so they have no
limit in $L^1([0,1])$.

(sec-dae-integrals)=
## Indefinite integrals and absolutely continuous functions

:::{prf:theorem} Derivatives of indefinite integrals
:label: thm-derivatives-of-indefinite-integrals

Let $F$ be a Banach space, and let $h\colon I\to F$ be an almost everywhere strongly measurable function with
$\int_{[x,y]}\|h\|\,d\lambda<\infty$ for all $x<y$ in $I$. Let $c\in I$, and let

$$
H(x)=\int_{[c,x]}h\,d\lambda\quad\text{for }x\geq c,\qquad H(x)=-\int_{[x,c]}h\,d\lambda\quad\text{for }x<c.
$$

Then $H$ is differentiable at almost every $x\in I$, and $H'(x)=h(x)$.
:::

:::{prf:proof}
It suffices to consider the points $x$ in an open interval $(u,v)$ with $u,v\in I$. The function that is equal to $h$ on $[u,v]$ and to
$0$ outside of $[u,v]$ is locally integrable. We apply {prf:ref}`thm-lebesgue-differentiation` to it, with the Vitali family of
{prf:ref}`prop-examples-of-vitali-families`(3). For almost every $x\in(u,v)$ the means of $h$ over the intervals $[x,y]$ and over
the intervals $[y,x]$ converge to $h(x)$ as $y\to x$. These means are the difference quotients $\frac{H(y)-H(x)}{y-x}$.
:::

:::{prf:theorem} Fundamental theorem of calculus for absolutely continuous functions
:label: thm-fundamental-theorem-absolutely-continuous

Let $a<b$ be real numbers, let $E$ be a real normed space of finite dimension, and let $f\colon[a,b]\to E$ be a function. The following
are equivalent.

1. The function $f$ is absolutely continuous.
1. The function $f$ is differentiable at almost every point of $[a,b]$, its derivative is integrable, and

   $$
   f(x)=f(a)+\int_{[a,x]}f'\,d\lambda\qquad\text{for all }x\in[a,b].
   $$
:::

:::{prf:proof}
Both properties hold for $f$ if and only if they hold for the coordinates of $f$ with respect to a basis of $E$, because all norms on $E$
are equivalent. So let $E=\mathbb{R}$. If $f$ is absolutely continuous, then
{prf:ref}`thm-absolutely-continuous-functions-and-measures`(3) gives an integrable function $h$ with
$f(x)=f(a)+\int_{[a,x]}h\,d\lambda$ for all $x$. By {prf:ref}`thm-derivatives-of-indefinite-integrals` we have $f'=h$ almost
everywhere. This proves (2). If (2) holds, then $f$ is absolutely continuous by the other direction of
{prf:ref}`thm-absolutely-continuous-functions-and-measures`(3).
:::

:::{prf:corollary} Consequences of the fundamental theorem
:label: cor-consequences-of-the-fundamental-theorem

Let $a<b$ be real numbers, and let $\mathbb{K}$ be $\mathbb{R}$ or $\mathbb{C}$.

1. Let $E$ be a real normed space of finite dimension, and let $f\colon[a,b]\to E$ be absolutely continuous with $f'=0$ almost
   everywhere. Then $f$ is constant.
1. Let $f,g\colon[a,b]\to\mathbb{K}$ be absolutely continuous. Then

   $$
   \int_{[a,b]}f'g\,d\lambda+\int_{[a,b]}fg'\,d\lambda=f(b)g(b)-f(a)g(a).
   $$

1. Let $f\colon[a,b]\to\mathbb{R}$ be nondecreasing. Then $f$ is absolutely continuous if and only if
   $\int_{[a,b]}f'\,d\lambda=f(b)-f(a)$.
:::

:::{prf:proof}
(1) This follows from the formula in {prf:ref}`thm-fundamental-theorem-absolutely-continuous`(2).

(2) The product $fg$ is absolutely continuous by {prf:ref}`prop-rules-for-absolutely-continuous-functions`(4). At every point where
both functions are differentiable, its derivative is $f'g+fg'$. So the claim is the formula in
{prf:ref}`thm-fundamental-theorem-absolutely-continuous`(2) for $fg$ and $x=b$. The two integrals exist, because $f$ and $g$ are
bounded and $f'$ and $g'$ are integrable.

(3) If $f$ is absolutely continuous, the formula holds by {prf:ref}`thm-fundamental-theorem-absolutely-continuous`. Conversely, suppose
that it holds, and let $k(x)=f(x)-f(a)-\int_{[a,x]}f'\,d\lambda$. By {prf:ref}`thm-derivatives-of-monotone-functions`(2) the function
$k$ is nondecreasing. Since $k(a)=k(b)=0$, it is $0$. So $f$ has the property in
{prf:ref}`thm-fundamental-theorem-absolutely-continuous`(2), and it is absolutely continuous.
:::

:::{prf:example} Derivative of the Cantor function
:label: ex-derivative-of-the-cantor-function

Let $c\colon[0,1]\to[0,1]$ be the Cantor function of {prf:ref}`ex-functions-of-bounded-variation`(2). It is constant on each of the
open middle thirds that are removed in the construction of the Cantor set. So $c'=0$ on the union of these open intervals. The intervals
that remain after $n$ steps have the total length $(2/3)^n$, and this tends to $0$. Hence $c'=0$ almost everywhere, and

$$
\int_{[0,1]}c'\,d\lambda=0<1=c(1)-c(0).
$$

So the inequality in {prf:ref}`thm-derivatives-of-monotone-functions`(2) can be strict for continuous functions, and in
{prf:ref}`cor-consequences-of-the-fundamental-theorem`(1) it is not enough that $f$ is continuous and of bounded variation. The
measure that corresponds to $c$ is singular with respect to $\lambda$, by {prf:ref}`thm-derivatives-of-monotone-functions`(3).
:::

% history

Lebesgue proves in his lectures of 1904 that the indefinite integral of a summable function has this function as its derivative, except at
the points of a null set (pp. 123–125 of {cite}`Lebesgue1904`). There he also states that a function of bounded variation whose derived
numbers are finite is differentiable almost everywhere, and that it is the indefinite integral of its derivative
(p. 123 of {cite}`Lebesgue1904`). In 1905 Vitali characterised the indefinite integrals as the absolutely continuous functions
(p. 1021 of {cite}`Vitali1905a`), and in 1908 he applied his covering theorem to these questions. He shows that the derived numbers of a
continuous function of bounded variation are finite outside of a null set (pp. 237–238 of {cite}`Vitali1908`), that they are summable, and
that their integral gives back the function, up to a constant, if the function is absolutely continuous (p. 238 of {cite}`Vitali1908`). In 1910
Lebesgue proved that every additive interval function of bounded variation, in one or more dimensions, has a finite derivative almost
everywhere (no. 41, p. 419 of {cite}`Lebesgue1910`). In one dimension this contains the theorem on monotone functions.

The text follows Mathlib and Cohn (Section 6.3 of {cite}`Cohn2013`), who deduce the theorem on monotone functions from the differentiation of
measures. Fremlin gives a direct proof with Vitali's theorem (222A of {cite}`Fremlin2003`).

% formalisation-note

The formalisation links on this page point to Mathlib: to `Mathlib/Analysis/Calculus/Monotone.lean` and
`Mathlib/Analysis/BoundedVariation.lean` (by Sébastien Gouëzel), and, in the directory `Mathlib/MeasureTheory`, to
`Function/AbsolutelyContinuous.lean`, `Integral/IntervalIntegral/DerivIntegrable.lean`,
`Integral/IntervalIntegral/AbsolutelyContinuousFun.lean`, and
`Integral/IntervalIntegral/LebesgueDifferentiationThm.lean` (by Yizheng Zhu). Mathlib also treats functions that are monotone or
of bounded variation on an arbitrary subset of the line, with derivatives relative to this subset.
