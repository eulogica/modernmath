---
description: "Integrals between two points of the line: the two fundamental theorems of calculus, integration by parts, and substitution, for functions with values in a Banach space."
---

(sec-integrals-over-intervals)=
# Integrals over intervals

The integral $\int_a^bf(x)\,dx$ between two points of the line has a sign: it changes its sign when $a$ and $b$ are exchanged. As a
function of its end points it is the inverse operation of the derivative, and this is the content of the two fundamental theorems of
calculus. The rules for the computation of integrals, integration by parts and substitution, follow from them. On this page the functions
have values in a Banach space, the integral is the Bochner integral, and the derivatives are allowed to be one-sided and to be missing at
countably many points.

This page contains, as its main results, the first fundamental theorem of calculus, on the derivative of the integral
({prf:ref}`thm-first-fundamental-theorem-of-calculus`); the second fundamental theorem, on the integral of the derivative
({prf:ref}`thm-second-fundamental-theorem-of-calculus`); integration by parts ({prf:ref}`thm-integration-by-parts-on-an-interval`);
the substitution rule ({prf:ref}`thm-substitution-rule-for-integrals`); and the two mean value theorems for integrals
({prf:ref}`thm-first-mean-value-theorem-for-integrals` and {prf:ref}`thm-second-mean-value-theorem-for-integrals`).

It also contains the definition of the integral between two points ({prf:ref}`def-integral-between-two-points`) and its rules
({prf:ref}`prop-rules-for-integrals-between-two-points`); a comparison of increments with integrals
({prf:ref}`lem-increments-bounded-by-integrals`); an example of a derivative that is not integrable
({prf:ref}`ex-derivative-that-is-not-integrable`); bounds for a displacement by the speed ({prf:ref}`cor-displacement-and-speed`);
and the integrals of periodic functions ({prf:ref}`prop-integrals-of-periodic-functions`).

**Conventions.** On this page $E$ is a real Banach space, and $I\subseteq\mathbb{R}$ is an interval with more than one point.
Lebesgue measure on $\mathbb{R}$ is denoted by $\lambda$, and an integral $\int f(x)\,dx$ refers to it. Integrable functions with values
in $E$ are the Bochner integrable functions of {prf:ref}`def-bochner-integral`. For $E=\mathbb{R}$ they are the integrable functions
of {prf:ref}`def-integrable-function`, up to the values on a null set. Derivatives and one-sided derivatives are those of
{prf:ref}`def-derivative`, and countable sets can be finite or empty. The integral of functions of bounded variation, and the
functions that are indefinite integrals, are studied on [](#sec-functions-of-bounded-variation)
and [](#sec-derivatives-almost-everywhere).

(sec-ioi-definition)=
## The integral between two points

:::{prf:definition} Integral between two points
:label: def-integral-between-two-points

Let $\mu$ be a measure on the Borel sets of $\mathbb{R}$ that is finite on bounded sets, let $f\colon I\to E$ be a function, and let
$a,b\in I$. The function $f$ is *integrable between $a$ and $b$* for $\mu$ if it is integrable for $\mu$ on the interval
$(\min\{a,b\},\max\{a,b\}]$. In this case

$$
\int_a^bf\,d\mu=\int_{(a,b]}f\,d\mu\quad\text{if }a\leq b,\qquad\int_a^bf\,d\mu=-\int_{(b,a]}f\,d\mu\quad\text{if }b<a
$$

is the *integral of $f$ from $a$ to $b$*. For $\mu=\lambda$ it is written $\int_a^bf(x)\,dx$, and the measure is not mentioned.
:::

If $\mu(\{a\})=\mu(\{b\})=0$, then the end points can be added to the interval or removed from it. This is always the case for Lebesgue
measure. With the half-open intervals the additivity (2) below holds for all measures $\mu$. A continuous function on $I$ is integrable
between any two points of $I$, because it is bounded on compact intervals.

:::{prf:proposition} Rules for the integral between two points
:label: prop-rules-for-integrals-between-two-points

Let $\mu$ be as in {prf:ref}`def-integral-between-two-points`, and let $f,g\colon I\to E$ be functions that are integrable for $\mu$
between any two points of $I$. Let $a,b,c\in I$.

1. We have $\int_b^af\,d\mu=-\int_a^bf\,d\mu$ and $\int_a^af\,d\mu=0$. For $s,t\in\mathbb{R}$ we have
   $\int_a^b(sf+tg)\,d\mu=s\int_a^bf\,d\mu+t\int_a^bg\,d\mu$, and $\int_a^bTf\,d\mu=T\int_a^bf\,d\mu$ for every bounded linear operator $T$
   from $E$ to a Banach space.
1. $\int_a^bf\,d\mu+\int_b^cf\,d\mu=\int_a^cf\,d\mu$.
1. $\big\|\int_a^bf\,d\mu\big\|\leq\big|\int_a^b\|f\|\,d\mu\big|$. If $C\geq0$ and $\|f(x)\|\leq C$ for almost every $x$ between $a$
   and $b$, then $\big\|\int_a^bf(x)\,dx\big\|\leq C\,|b-a|$.
1. Let $E=\mathbb{R}$ and $a\leq b$. If $f\leq g$ almost everywhere on $(a,b]$, then $\int_a^bf\,d\mu\leq\int_a^bg\,d\mu$. If $a<b$, if
   $f$ and $g$ are continuous on $[a,b]$ with $f\leq g$, and if $f(x)<g(x)$ for some $x\in[a,b]$, then $\int_a^bf(x)\,dx<\int_a^bg(x)\,dx$.
1. If $\mu(\{x\})=0$ for every $x\in I$, then $(u,v)\mapsto\int_u^vf\,d\mu$ is a continuous map on $I\times I$.
1. Let $r\neq0$ and $d$ be real numbers, and let $h$ be integrable between $ra+d$ and $rb+d$. Then
   $\int_a^bh(rx+d)\,dx=\frac1r\int_{ra+d}^{rb+d}h(y)\,dy$.
1. Let $a>0$, and let $h\colon[-a,a]\to E$ be integrable. If $h(-x)=h(x)$ for all $x$, then $\int_{-a}^ah(x)\,dx=2\int_0^ah(x)\,dx$. If
   $h(-x)=-h(x)$ for all $x$, then $\int_{-a}^ah(x)\,dx=0$.
:::

:::{prf:proof}
(1) and the first claim of (3) follow from the definition, {prf:ref}`thm-bochner-integrability`, and
{prf:ref}`prop-bochner-integral-properties`(1), and the second claim of (3) follows from the first one.

(2) If $a\leq b\leq c$, then $(a,c]$ is the disjoint union of $(a,b]$ and $(b,c]$, and the claim is the additivity of the integral. The
claim is equivalent to $\int_a^bf\,d\mu+\int_b^cf\,d\mu+\int_c^af\,d\mu=0$. By (1) this sum only changes its sign when two of the points
are exchanged. So the general case follows from the case $a\leq b\leq c$.

(4) The first claim holds for integrals over sets. For the second claim let $x\in[a,b]$ with $f(x)<g(x)$. By continuity there are
$\varepsilon>0$ and an interval $J\subseteq[a,b]$ of positive length with $g-f\geq\varepsilon$ on $J$. So
$\int_a^b(g-f)(x)\,dx\geq\varepsilon\lambda(J)>0$.

(5) By (2) the difference of the values at $(u',v')$ and $(u,v)$ is $\int_v^{v'}f\,d\mu-\int_u^{u'}f\,d\mu$. Let $v_n\to v$ in $I$. All
these points lie in a compact interval $K\subseteq I$. The indicator functions of the intervals between $v$ and $v_n$ converge to $0$ at
every point different from $v$, and so almost everywhere. So $\int_v^{v_n}f\,d\mu\to0$ by dominated convergence
({prf:ref}`prop-bochner-integral-properties`(2)) with the bound $1_K\|f\|$. The same holds for $u$.

(6) Let $a<b$. {prf:ref}`thm-monotone-substitution`(2) for the function $x\mapsto rx+d$ on $(a,b]$ shows that
$|r|\int_{(a,b]}h(rx+d)\,dx$ is the integral of $h$ over the interval with end points $ra+d$ and $rb+d$. This is
$\int_{ra+d}^{rb+d}h(y)\,dy$ if $r>0$, and it is the negative of this number if $r<0$.

(7) By (6) with $r=-1$ and $d=0$ we have $\int_{-a}^0h(x)\,dx=\int_0^ah(-x)\,dx$. Now use (2).
:::

(sec-ioi-fundamental-theorem)=
## The fundamental theorem of calculus

:::{prf:theorem} First fundamental theorem of calculus
:label: thm-first-fundamental-theorem-of-calculus

Let $f\colon I\to E$ be integrable between any two points of $I$, let $c\in I$, and let $F(x)=\int_c^xf(t)\,dt$ for $x\in I$.

1. Let $x\in I$ be a point that is not the right end point of $I$, and let $v\in E$. Suppose that for every $\varepsilon>0$ there is
   $\delta>0$ with $\|f(t)-v\|\leq\varepsilon$ for almost every $t\in I\cap(x,x+\delta)$. Then $F$ has the right derivative $F'_+(x)=v$.
   The same holds for the left side.
1. If $f$ is continuous at $x\in I$, then $F$ is differentiable at $x$, and $F'(x)=f(x)$. Moreover

   $$
   \frac1{z-y}\int_y^zf(t)\,dt\to f(x)\qquad\text{as }(y,z)\to(x,x)\text{ in }I\times I\text{ with }y\neq z .
   $$

1. If $f$ is continuous, then $F$ is continuously differentiable with $F'=f$. So every continuous function on an interval with values
   in a Banach space is a derivative.
1. If $f$ is continuous at the points $a$ and $b$ in the interior of $I$, then the map $(u,v)\mapsto\int_u^vf(t)\,dt$ is differentiable
   at $(a,b)$, and its derivative there is $(s,t)\mapsto t\,f(b)-s\,f(a)$.
:::

:::{prf:proof}
We use the following remark. If $\|f(t)-v\|\leq\varepsilon$ for almost every $t$ between two points $y\neq z$ of $I$, then

$$
\Big\|\frac1{z-y}\int_y^zf(t)\,dt-v\Big\|=\frac1{|z-y|}\Big\|\int_y^z(f(t)-v)\,dt\Big\|\leq\varepsilon
$$ (eq-mean-close-to-value)

by {prf:ref}`prop-rules-for-integrals-between-two-points`(3).

(1) We have $F(z)-F(x)=\int_x^zf(t)\,dt$, and {eq}`eq-mean-close-to-value` with $y=x$ gives the claim.

(2) Let $\varepsilon>0$, and let $\delta>0$ be a number with $\|f(t)-f(x)\|\leq\varepsilon$ for all $t\in I$ with $|t-x|<\delta$. If $y$
and $z$ have a distance less than $\delta$ from $x$, then the same is true for all points between them. So {eq}`eq-mean-close-to-value`
holds with $v=f(x)$. The case $y=x$ is the first claim.

(3) This follows from (2).

(4) By {prf:ref}`prop-rules-for-integrals-between-two-points`(2) we have $\int_{a+s}^{b+t}f-\int_a^bf=\int_b^{b+t}f-\int_a^{a+s}f$.
By (2) the two integrals on the right side are $t\,f(b)+o(t)$ and $s\,f(a)+o(s)$.
:::

At almost every point the derivative of $F$ exists and is equal to $f$, even if $f$ is nowhere continuous
({prf:ref}`thm-derivatives-of-indefinite-integrals`).

:::{prf:lemma} Increments bounded by integrals
:label: lem-increments-bounded-by-integrals

Let $a<b$ be real numbers, let $f\colon[a,b]\to\mathbb{R}$ be continuous, and let $\varphi\colon[a,b]\to\mathbb{R}$ be integrable. Suppose
that there is a countable set $N\subseteq[a,b)$ such that $f$ has a right derivative $f'_+(x)\leq\varphi(x)$ at every point
$x\in[a,b)\setminus N$. Then

$$
f(b)-f(a)\leq\int_a^b\varphi(x)\,dx .
$$
:::

:::{prf:proof}
Let $\varepsilon>0$. The restriction of $\lambda$ to $[a,b]$ is a finite measure on a metric space, and so it is weakly regular by
{prf:ref}`thm-regularity-metrizable`. By {prf:ref}`thm-vitali-caratheodory` there is an integrable lower semicontinuous function
$h\colon[a,b]\to(-\infty,\infty]$ with $h(x)>\varphi(x)$ for all $x\in[a,b]$ and $\int_a^bh(x)\,dx\leq\int_a^b\varphi(x)\,dx+\varepsilon$.
Let $N=\{x_1,x_2,\dots\}$ with distinct points $x_k$, and let $J(x)$ be the sum of the numbers $\varepsilon2^{-k}$ over all $k$ with
$x_k<x$. The function $J$ is nondecreasing, its values lie in $[0,\varepsilon]$, and $J(y)\to J(x)$ as $y\to x$ with $y<x$. Let

$$
G(x)=\int_a^xh(t)\,dt+J(x)-(f(x)-f(a))\qquad\text{for }x\in[a,b],
$$

and let $S$ be the set of the points $s\in[a,b]$ with $G\geq0$ on $[a,s]$. We have $a\in S$ because $G(a)=0$. Let $s=\sup S$. Since
$G(y)\to G(s)$ as $y\to s$ with $y<s$, we have $G(s)\geq0$ and $s\in S$.

Suppose that $s<b$. For $y\in(s,b]$ we have

$$
G(y)-G(s)=\int_s^yh(t)\,dt+(J(y)-J(s))-(f(y)-f(s)).
$$

If $s=x_k$ for some $k$, then $J(y)-J(s)\geq\varepsilon2^{-k}$ for all $y>s$, while the other two terms converge to $0$ as $y\to s$. If
$s\notin N$, let $r$ be a number with $f'_+(s)\leq\varphi(s)<r<h(s)$. Then for all $y>s$ close to $s$ we have $f(y)-f(s)\leq r(y-s)$, and
$h>r$ on $[s,y]$ because $h$ is lower semicontinuous. In both cases $G(y)\geq G(s)\geq0$ for all $y>s$ close to $s$. This contradicts the
definition of $s$. So $s=b$, and

$$
f(b)-f(a)\leq\int_a^bh(x)\,dx+J(b)\leq\int_a^b\varphi(x)\,dx+2\varepsilon .
$$

This holds for every $\varepsilon>0$.
:::

:::{prf:theorem} Second fundamental theorem of calculus
:label: thm-second-fundamental-theorem-of-calculus

Let $a<b$ be real numbers, let $f\colon[a,b]\to E$ be continuous, and let $N\subseteq[a,b)$ be a countable set such that $f$ has a right
derivative $f'_+(x)$ at every point $x\in[a,b)\setminus N$.

1. If the function $f'_+$, which is defined almost everywhere on $[a,b]$, is integrable, then

   $$
   \int_a^bf'_+(x)\,dx=f(b)-f(a).
   $$

1. If $E=\mathbb{R}$ and $f'_+(x)\geq0$ for all $x\in[a,b)\setminus N$, then $f$ is nondecreasing and $f'_+$ is integrable. So the
   formula in (1) holds.
1. Let $g\colon(a,b)\to E$ be differentiable outside a countable set, continuous, and with an integrable derivative. Then the limits
   $g(a+)$ and $g(b-)$ exist, and $\int_a^bg'(x)\,dx=g(b-)-g(a+)$.
:::

:::{prf:proof}
(1) For $E=\mathbb{R}$ we apply {prf:ref}`lem-increments-bounded-by-integrals` to $f$ and to $-f$, with $\varphi=f'_+$ and
$\varphi=-f'_+$ on $[a,b)\setminus N$, and $\varphi=0$ at the other points. In the general case let $\ell\colon E\to\mathbb{R}$ be a
bounded linear functional. The function $\ell\circ f$ has the right derivative $\ell(f'_+(x))$ at every $x\in[a,b)\setminus N$. So

$$
\ell\Big(\int_a^bf'_+(x)\,dx\Big)=\int_a^b\ell(f'_+(x))\,dx=\ell(f(b)-f(a))
$$

by {prf:ref}`prop-bochner-integral-properties`(1) and the case $E=\mathbb{R}$. By {prf:ref}`cor-norming-functionals` the
bounded functionals separate the points of $E$.

(2) {prf:ref}`lem-increments-bounded-by-integrals` for $-f$ and $\varphi=0$, on the intervals $[x,y]\subseteq[a,b]$, shows that $f$ is
nondecreasing. By {prf:ref}`thm-derivatives-of-monotone-functions` the function $f$ is differentiable almost everywhere, and its
derivative is integrable over $[a,b]$. This derivative is equal to $f'_+$ almost everywhere.

(3) By (1) we have $g(y)-g(x)=\int_x^yg'(t)\,dt$ for all $x<y$ in $(a,b)$. The right side converges as $x\to a$ and $y\to b$, by
{prf:ref}`prop-rules-for-integrals-between-two-points`(5) for the function $g'$ on $[a,b]$, extended by $0$. In particular
$g(x)=g(y)-\int_x^yg'(t)\,dt$ converges as $x\to a$ with $y$ fixed, and $g(y)$ converges as $y\to b$.
:::

In particular $\int_a^bf'(x)\,dx=f(b)-f(a)$ for every continuously differentiable function $f\colon[a,b]\to E$. The exceptional set $N$
cannot be an arbitrary null set: the Cantor function is continuous and nondecreasing with derivative $0$ almost everywhere, and it is not
constant ({prf:ref}`ex-derivative-of-the-cantor-function`). The integrability of the derivative also has to be assumed, as the next
example shows.

:::{prf:example} A derivative that is not integrable
:label: ex-derivative-that-is-not-integrable

Let $f(0)=0$ and $f(x)=x^2\sin\frac1{x^2}$ for $x\in(0,1]$. The function $f$ is differentiable at every point of $[0,1]$, and its
derivative $f'$ is not integrable on $[0,1]$.
:::

:::{prf:proof}
We have $|f(x)|\leq x^2$, and so $f'(0)=0$. For $x>0$ the function is a product of differentiable functions. For $k\geq1$ let
$y_k=(k\pi)^{-1/2}$ and $z_k=(k\pi+\frac\pi2)^{-1/2}$. Then $1>y_1>z_1>y_2>z_2>\cdots$, and $f(y_k)=0$ and $|f(z_k)|=z_k^2$. The
derivative is continuous on $[z_k,y_k]$. If $f'$ were integrable, then by {prf:ref}`thm-second-fundamental-theorem-of-calculus`(1) we
would have

$$
\int_0^1|f'(x)|\,dx\geq\sum_{k=1}^m\int_{z_k}^{y_k}|f'(x)|\,dx\geq\sum_{k=1}^m|f(y_k)-f(z_k)|=\sum_{k=1}^m\frac1{k\pi+\pi/2}
$$

for every $m$. This is impossible, because the harmonic series diverges.
:::

:::{prf:corollary} Displacement and speed
:label: cor-displacement-and-speed

Let $a<b$ be real numbers, let $f\colon[a,b]\to E$ be continuous, and let $f$ be differentiable at every point of $(a,b)\setminus N$ for a
countable set $N$.

1. If $\varphi\colon[a,b]\to[0,\infty)$ is integrable with $\|f'(x)\|\leq\varphi(x)$ for almost every $x\in(a,b)$, then
   $\|f(b)-f(a)\|\leq\int_a^b\varphi(x)\,dx$.
1. If $C\geq0$ and $\|f'(x)\|\leq C$ for almost every $x\in(a,b)$, then
   $\|f(b)-f(a)\|\leq C\,\lambda(\{x\in(a,b)\setminus N:f'(x)\neq0\})$.
1. Let $X$ be a normed space, let $z\in X$, let $r\geq0$, $C\geq0$, and $\varrho>0$ be real numbers, and let $g$ be a map from the ball
   $\{x\in X:\|x-z\|<\varrho\}$ to $E$ that is differentiable at every point, with $\|Dg(x)\|\leq C\|x-z\|^r$. Then
   $\|g(x)-g(z)\|\leq\frac C{r+1}\|x-z\|^{r+1}$ for every $x$ in this ball.
:::

:::{prf:proof}
(1) For $x\in(a,b)\setminus N$ the derivative $f'(x)$ is the limit of the difference quotients $n(f(x+\frac1n)-f(x))$. These are
continuous functions of $x$ on $(a,b-\frac1n)$. So $f'$ is strongly measurable by
{prf:ref}`prop-strongly-measurable-operations`(1), and it is integrable by {prf:ref}`thm-bochner-integrability`(2).
{prf:ref}`thm-second-fundamental-theorem-of-calculus`(1), with the countable set $(N\cap(a,b))\cup\{a\}$, gives

$$
\|f(b)-f(a)\|=\Big\|\int_a^bf'(x)\,dx\Big\|\leq\int_a^b\|f'(x)\|\,dx\leq\int_a^b\varphi(x)\,dx .
$$

(2) Apply (1) to the function $\varphi$ that is $C$ on the set $\{x\in(a,b)\setminus N:f'(x)\neq0\}$ and $0$ elsewhere.

(3) The function $t\mapsto g(z+t(x-z))$ on $[0,1]$ is differentiable, and the norm of its derivative at $t$ is at most
$C\|t(x-z)\|^r\|x-z\|=Ct^r\|x-z\|^{r+1}$. The integral of $t^r$ over $[0,1]$ is $\frac1{r+1}$. So the claim follows from (1).
:::

(sec-ioi-parts-substitution)=
## Integration by parts and substitution

:::{prf:theorem} Integration by parts
:label: thm-integration-by-parts-on-an-interval

Let $a<b$ be real numbers, let $E$, $F$, and $G$ be Banach spaces, and let $(p,q)\mapsto p\cdot q$ be a bounded bilinear map
$E\times F\to G$. Let $u\colon[a,b]\to E$ and $v\colon[a,b]\to F$ be continuous functions with right derivatives $u'_+$ and $v'_+$ outside
a countable subset of $[a,b)$. If $u'_+$ and $v'_+$ are integrable, then the functions $u'_+\cdot v$ and $u\cdot v'_+$ are integrable, and

$$
\int_a^bu(x)\cdot v'_+(x)\,dx=u(b)\cdot v(b)-u(a)\cdot v(a)-\int_a^bu'_+(x)\cdot v(x)\,dx .
$$
:::

:::{prf:proof}
The functions $u$ and $v$ are bounded. So $u'_+\cdot v$ and $u\cdot v'_+$ are integrable by
{prf:ref}`prop-strongly-measurable-operations` and {prf:ref}`thm-bochner-integrability`(2). Let $x\in[a,b)$ be a point where $u$
and $v$ have right derivatives. For $y>x$ we have

$$
\frac{u(y)\cdot v(y)-u(x)\cdot v(x)}{y-x}=\frac{u(y)-u(x)}{y-x}\cdot v(y)+u(x)\cdot\frac{v(y)-v(x)}{y-x} .
$$

So the continuous function $u\cdot v$ has the right derivative $u'_+(x)\cdot v(x)+u(x)\cdot v'_+(x)$ at $x$. Now apply
{prf:ref}`thm-second-fundamental-theorem-of-calculus`(1) to $u\cdot v$.
:::

For functions of bounded variation there is a formula of the same kind without derivatives
({prf:ref}`thm-integration-by-parts-bounded-variation`).

:::{prf:theorem} Substitution rule
:label: thm-substitution-rule-for-integrals

Let $a<b$ be real numbers, let $\varphi\colon[a,b]\to\mathbb{R}$ be a continuous function with a right derivative $\varphi'_+$ outside a
countable subset of $[a,b)$, and let $g\colon\varphi([a,b])\to E$ be continuous. If $\varphi'_+$ is integrable, then

$$
\int_a^b\varphi'_+(x)\,g(\varphi(x))\,dx=\int_{\varphi(a)}^{\varphi(b)}g(y)\,dy .
$$
:::

:::{prf:proof}
If $\varphi$ is constant, both sides are $0$. Otherwise $\varphi([a,b])$ is an interval with more than one point. Let
$H(z)=\int_{\varphi(a)}^zg(y)\,dy$ for $z\in\varphi([a,b])$. By {prf:ref}`thm-first-fundamental-theorem-of-calculus`(3) we have $H'=g$.
Let $x\in[a,b)$ be a point where $\varphi$ has a right derivative. Then

$$
H(z)-H(\varphi(x))=(z-\varphi(x))\,\big(g(\varphi(x))+r(z)\big)\qquad\text{with }r(z)\to0\text{ as }z\to\varphi(x).
$$

For $z=\varphi(y)$ with $y>x$ this shows that $H\circ\varphi$ has the right derivative $\varphi'_+(x)\,g(\varphi(x))$ at $x$. This
function is integrable, because $g\circ\varphi$ is continuous and bounded. {prf:ref}`thm-second-fundamental-theorem-of-calculus`(1) for
the continuous function $H\circ\varphi$ gives the claim.
:::

The function $\varphi$ need not be monotone in this theorem, but $g$ has to be continuous. If $\varphi$ is monotone and differentiable,
then the formula holds for all integrable functions $g$ ({prf:ref}`thm-monotone-substitution`).

(sec-ioi-mean-value)=
## Mean value theorems

:::{prf:theorem} First mean value theorem for integrals
:label: thm-first-mean-value-theorem-for-integrals

1. Let $X$ be a topological space, let $\mu$ be a measure on a $\sigma$-algebra on $X$ that contains the open sets, and let
   $S\subseteq X$ be a connected, measurable, nonempty set. Let $f\colon S\to\mathbb{R}$ be continuous, let $g\colon S\to\mathbb{R}$ be
   integrable with $g\geq0$ almost everywhere, and let $fg$ be integrable. Then there is $c\in S$ with

   $$
   \int_Sfg\,d\mu=f(c)\int_Sg\,d\mu .
   $$

1. Let $a<b$ be real numbers, let $\mu$ be a measure on the Borel sets of $\mathbb{R}$ that is finite on bounded sets, let
   $f\colon[a,b]\to\mathbb{R}$ be continuous, and let $g\colon[a,b]\to[0,\infty)$ be integrable for $\mu$. Then there is $c\in[a,b]$ with
   $\int_a^bfg\,d\mu=f(c)\int_a^bg\,d\mu$. In particular there is $c\in[a,b]$ with $\int_a^bf(x)\,dx=(b-a)\,f(c)$.
:::

:::{prf:proof}
(1) If $\int_Sg\,d\mu=0$, then $g=0$ almost everywhere, and every $c\in S$ has the property. Let $\int_Sg\,d\mu>0$, and let $m$ be the
quotient of $\int_Sfg\,d\mu$ and $\int_Sg\,d\mu$. The image $f(S)$ is connected, and so it is an interval or a point. Suppose that
$m\notin f(S)$. Then $f-m$ is positive on all of $S$, or it is negative on all of $S$. So the function $(f-m)g$ is nonnegative almost
everywhere, or it is nonpositive almost everywhere. Its integral is $0$, and so $(f-m)g=0$ almost everywhere. Hence $g=0$ almost
everywhere, which contradicts $\int_Sg\,d\mu>0$. So there is $c\in S$ with $f(c)=m$.

(2) The function $fg$ is integrable because $f$ is bounded. Apply (1) to the restriction of $\mu$ to $(a,b]$ and to the connected set
$[a,b]$. For the second claim let $\mu=\lambda$ and $g=1$.
:::

:::{prf:theorem} Second mean value theorem for integrals
:label: thm-second-mean-value-theorem-for-integrals

Let $a<b$ be real numbers, let $\varphi\colon[a,b]\to\mathbb{R}$ be a monotone function, and let $g\colon[a,b]\to E$ be integrable.

1. Let $E=\mathbb{R}$. If $\varphi$ is nonincreasing and $\varphi\geq0$, then there is $\xi\in[a,b]$ with

   $$
   \int_a^b\varphi(x)\,g(x)\,dx=\varphi(a)\int_a^\xi g(x)\,dx .
   $$

1. If $\varphi$ is nonincreasing and $\varphi\geq0$, then there is $\xi\in[a,b]$ with

   $$
   \Big\|\int_a^b\varphi(x)\,g(x)\,dx\Big\|\leq\varphi(a)\,\Big\|\int_a^\xi g(x)\,dx\Big\| .
   $$

1. If $\varphi$ is nondecreasing and $\varphi\geq0$, then (1) and (2) hold with $\varphi(b)$ in place of $\varphi(a)$ and with the
   integral from $\xi$ to $b$ in place of the integral from $a$ to $\xi$. For $E=\mathbb{R}$ and every monotone function $\varphi$ there is
   $\xi\in[a,b]$ with

   $$
   \int_a^b\varphi(x)\,g(x)\,dx=\varphi(a)\int_a^\xi g(x)\,dx+\varphi(b)\int_\xi^bg(x)\,dx .
   $$
:::

:::{prf:proof}
(1) and (2) Let $\Gamma(\xi)=\int_a^\xi g(x)\,dx$ for $\xi\in[a,b]$. This is a continuous function on $[a,b]$ by
{prf:ref}`prop-rules-for-integrals-between-two-points`(5). For $t\geq0$ the set $\{x\in[a,b]:\varphi(x)>t\}$ is empty, or it is an
interval with the left end point $a$. Let $\xi_t$ be its right end point, and $\xi_t=a$ if the set is empty. The function $t\mapsto\xi_t$
is nonincreasing, and so it is a Borel function. For every $x$ the number $\varphi(x)$ is the length of the set of the
$t\in[0,\varphi(a))$ with $t<\varphi(x)$. So {prf:ref}`thm-bochner-fubini` gives

$$
\int_a^b\varphi(x)\,g(x)\,dx=\int_0^{\varphi(a)}\int_{\{x:\varphi(x)>t\}}g(x)\,dx\,dt=\int_0^{\varphi(a)}\Gamma(\xi_t)\,dt .
$$

The norm of the last integral is at most $\varphi(a)\max_\xi\|\Gamma(\xi)\|$, and this proves (2). For $E=\mathbb{R}$ it lies between
$\varphi(a)\min_\xi\Gamma(\xi)$ and $\varphi(a)\max_\xi\Gamma(\xi)$. By the intermediate value theorem it is equal to
$\varphi(a)\Gamma(\xi)$ for some $\xi\in[a,b]$, and this proves (1).

(3) The first claim follows from (1) and (2) for the functions $x\mapsto\varphi(a+b-x)$ and $x\mapsto g(a+b-x)$. For the second claim we
can replace $\varphi$ by $-\varphi$, and so we may assume that $\varphi$ is nonincreasing. Then (1) for the function $\varphi-\varphi(b)$
gives a point $\xi$ with

$$
\int_a^b\varphi(x)\,g(x)\,dx-\varphi(b)\int_a^bg(x)\,dx=(\varphi(a)-\varphi(b))\int_a^\xi g(x)\,dx ,
$$

and this is the claim.
:::

(sec-ioi-periodic)=
## Periodic functions

:::{prf:proposition} Integrals of periodic functions
:label: prop-integrals-of-periodic-functions

Let $p>0$ be a real number, and let $f\colon\mathbb{R}\to E$ be a function with $f(x+p)=f(x)$ for all $x\in\mathbb{R}$. Suppose that $f$
is integrable on $[s,s+p]$ for some $s\in\mathbb{R}$, and let $M=\int_0^pf(x)\,dx$.

1. The function $f$ is integrable between any two real numbers, and $\int_s^{s+np}f(x)\,dx=nM$ for all $s\in\mathbb{R}$ and
   $n\in\mathbb{Z}$.
1. The function $t\mapsto\int_0^tf(x)\,dx-\frac tpM$ is continuous, bounded, and periodic with the period $p$. So
   $\frac1t\int_0^tf(x)\,dx\to\frac1pM$ as $t\to\infty$ and as $t\to-\infty$. If $E=\mathbb{R}$ and $M>0$, then $\int_0^tf(x)\,dx\to\infty$
   as $t\to\infty$.
1. Let $\pi_p\colon\mathbb{R}\to\mathbb{T}_p$ be the projection onto the group $\mathbb{T}_p=\mathbb{R}/p\mathbb{Z}$, and let $m$ be
   the Haar measure on $\mathbb{T}_p$ with $m(\mathbb{T}_p)=p$. For every $s\in\mathbb{R}$ the measure $m$ is the image of the restriction
   of $\lambda$ to $(s,s+p]$ under $\pi_p$. A function $h\colon\mathbb{T}_p\to E$ is integrable for $m$ if and only if $h\circ\pi_p$ is
   integrable on $(s,s+p]$, and then $\int_{\mathbb{T}_p}h\,dm=\int_s^{s+p}h(\pi_p(x))\,dx$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-rules-for-integrals-between-two-points`(6) the function $f$ is integrable on all intervals $[s+np,s+(n+1)p]$
with $n\in\mathbb{Z}$, and so on all bounded intervals. The same rule and the additivity give

$$
\int_s^{s+p}f(x)\,dx=\int_s^0f(x)\,dx+\int_0^pf(x)\,dx+\int_p^{s+p}f(x)\,dx=M ,
$$

because the last integral is equal to $\int_0^sf(x)\,dx$. The claim for all $n\geq0$ follows by the addition of $n$ such integrals, and
the claim for $n<0$ follows by the exchange of the end points.

(2) The function is continuous by {prf:ref}`prop-rules-for-integrals-between-two-points`(5), and (1) shows that it has the period
$p$. So it is bounded, and the other claims follow.

(3) Let $m_s$ be the image of the restriction of $\lambda$ to $(s,s+p]$. Let $B\subseteq\mathbb{T}_p$ be a Borel set. The indicator
function of $\pi_p^{-1}(B)$ has the period $p$, and so $m_s(B)=\lambda(\pi_p^{-1}(B)\cap(s,s+p])$ does not depend on $s$, by (1). For
$u\in\mathbb{R}$ the set $\pi_p^{-1}(B+\pi_p(u))=\pi_p^{-1}(B)+u$ meets $(s+u,s+u+p]$ in a translate of $\pi_p^{-1}(B)\cap(s,s+p]$. So
$m_s(B+\pi_p(u))=m_s(B)$. Hence $m_s$ is an invariant Borel measure with $m_s(\mathbb{T}_p)=p$ on the compact group $\mathbb{T}_p$, and it
is regular by {prf:ref}`thm-regularity-metrizable`. By {prf:ref}`thm-uniqueness-of-haar-measure` it is equal to $m$. The formula for
the integrals holds for simple functions. The projection $\pi_p$ is a bijection of $(s,s+p]$ onto $\mathbb{T}_p$, and it maps Borel sets
to Borel sets by {prf:ref}`thm-circle-topology`. So $h$ is strongly measurable if and only if $h\circ\pi_p$ is strongly measurable on
$(s,s+p]$, and the general case follows by the approximation with simple functions.
:::

% history
In the lectures of 1823 Cauchy defined the integral of a continuous function as a limit of sums (Twenty-first lesson of {cite}`Cauchy1823`).
The first mean value theorem for a product of two continuous functions, one of which does not change its sign, is proved there as a
property of these sums (Twenty-third lesson, p. 92 of {cite}`Cauchy1823`), and a simple case of it shows that the integral is differentiable
with respect to its end points, with the derivatives $f(b)$ and $-f(a)$ (Twenty-sixth lesson, pp. 101–102 of {cite}`Cauchy1823`). Rudin's book
contains the first fundamental theorem for bounded real functions, and the second one for Riemann integrable derivatives
(Theorems 6.20 and 6.21 of {cite}`Rudin1976`). For continuous functions with values in a Banach space the first theorem is proved in
Theorem 4.10.3 of {cite}`LoomisSternberg1990`. For the Lebesgue integral, Fremlin shows that a continuous real function on $[a,b]$ is
absolutely continuous if its derivative, where it exists, is integrable and if the set of the other points has a null set as its image
(225K of {cite}`Fremlin2003`). This contains the case of a countable exceptional set. The proof of
{prf:ref}`lem-increments-bounded-by-integrals` is similar to the proof there, which also uses a lower semicontinuous majorant and a least
upper bound.

The second mean value theorem goes back to Bonnet. The paper of 1849 derives from a theorem of Abel on series that the integral of a
product $\varphi g$ with a positive decreasing function $\varphi$ lies between $A\varphi(a)$ and $B\varphi(a)$ if the integrals of $g$
from $a$ to $\xi$ lie between $A$ and $B$ (pp. 249–250 of {cite}`Bonnet1849`). Whittaker and Watson attribute the form with two end points to
Du Bois-Reymond, and their proof is a modification of a proof of Hölder of 1889 (p. 66 of {cite}`WhittakerWatson1920`). Hölder's paper is
{cite:p}`Hoelder1889Mittelwerthssatz`. The proof on this page writes the monotone function as an integral of indicator functions instead.

The text follows Mathlib in the choice of the statements. The proofs are standard, and those of the rules for integrals follow
{cite:p}`Rudin1976`.

% formalisation-note

The formalisation links on this page point to Mathlib: to `MeasureTheory.Integral.IntervalIntegral.Basic`,
`MeasureTheory.Integral.IntervalIntegral.FundThmCalculus`, and
`MeasureTheory.Integral.IntervalIntegral.IntegrationByParts` (by Yury Kudryashov, Patrick Massot, and Sébastien Gouëzel),
`MeasureTheory.Integral.IntervalIntegral.ContDiff` (by Sébastien Gouëzel),
`MeasureTheory.Integral.IntervalIntegral.DistLEIntegral` (by Yury Kudryashov),
`MeasureTheory.Integral.IntervalIntegral.MeanValue` (by Louis Liu and Joris Roos), `MeasureTheory.Integral.MeanValue`
(by Louis Liu), `MeasureTheory.Integral.IntervalAverage` (by Yury Kudryashov and Louis Liu),
`MeasureTheory.Integral.IntervalIntegral.Periodic` (by Yury Kudryashov, Alex Kontorovich, and Heather Macbeth),
`MeasureTheory.Integral.DivergenceTheorem` (by Yury Kudryashov), and `MeasureTheory.Integral.DominatedConvergence` (by
Zhouhang Zhou, Yury Kudryashov, Patrick Massot, and Louis Liu).
