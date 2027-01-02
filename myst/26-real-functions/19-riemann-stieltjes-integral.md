(sec-riemann-stieltjes-integral)=
# The Riemann–Stieltjes integral

In the sums of a Riemann integral the values of a function $f$ are multiplied by the lengths of small intervals. If instead they are
multiplied by the increments of a second function $g$ over these intervals, then the limit is the integral of $f$ with respect to $g$,
which is denoted by $\int f\,dg$. The function $g$ may describe a distribution of mass along a line, with point masses at its jumps, or
the movement of a quantity in time, as in the integrals of the theory of stochastic processes. The integral exists for every continuous
$f$ if $g$ is of bounded variation, and only then. For functions of bounded variation it obeys the rules of the differential calculus,
and the chain rule holds in the form $dF(g)=F'(g)\,dg$ if $g$ is continuous. If $g$ has jumps, then every jump contributes a correction.

This page contains, as its main results, the existence of the integral for continuous $f$ and $g$ of bounded variation
({prf:ref}`thm-existence-of-the-riemann-stieltjes-integral`) and the converse ({prf:ref}`prop-integrators-for-all-continuous-functions`);
integration by parts ({prf:ref}`thm-integration-by-parts-for-riemann-stieltjes-integrals`); the comparison with the integral with respect
to a measure ({prf:ref}`thm-riemann-stieltjes-and-lebesgue-stieltjes-integrals`); and the chain rule for continuous functions of bounded
variation and for functions with jumps ({prf:ref}`thm-chain-rule-for-continuous-functions-of-bounded-variation` and
{prf:ref}`thm-chain-rule-for-functions-of-bounded-variation-with-jumps`).

It also contains the definition ({prf:ref}`def-riemann-stieltjes-integral`) with first examples
({prf:ref}`ex-first-riemann-stieltjes-integrals`); rules ({prf:ref}`prop-rules-for-riemann-stieltjes-integrals`); functions with common
discontinuities ({prf:ref}`prop-common-discontinuities-and-riemann-stieltjes-integrals`); absolutely continuous integrators
({prf:ref}`prop-riemann-stieltjes-integral-for-absolutely-continuous-integrators`); the integral as a function of its upper limit
({prf:ref}`prop-indefinite-riemann-stieltjes-integral`); sums of products of increments ({prf:ref}`prop-sums-of-products-of-increments`);
a lemma on differentiable functions ({prf:ref}`lem-uniform-linear-approximation-on-compact-sets`); a linear equation for the exponential
function ({prf:ref}`ex-exponential-of-a-function-of-bounded-variation`); and squares of functions with jumps
({prf:ref}`ex-square-of-a-function-with-jumps`).

**Conventions.** Let $a<b$ be real numbers. Functions are real-valued, if nothing else is said. A *partition* $\pi$ of $[a,b]$ is a
finite sequence $a=t_0<t_1<\dots<t_n=b$, and its *mesh* is $|\pi|=\max_i(t_i-t_{i-1})$. *Tags* for $\pi$ are points
$\xi_i\in[t_{i-1},t_i]$, $i=1,\dots,n$, and $(\pi,\xi)$ is a *tagged partition*. For a function $f$ on $[a,b]$ and $\delta\geq0$ let
$w_f(\delta)$ be the supremum of the numbers $|f(s)-f(t)|$ with $|s-t|\leq\delta$. If $f$ is continuous, then $w_f(\delta)\to0$ for
$\delta\to0$, because $f$ is uniformly continuous ({prf:ref}`thm-heine-cantor`). $V(g;S)$ is the variation of $g$ on a set $S$
({prf:ref}`def-variation-of-a-function`), and $V(g)=V(g;[a,b])$. One-sided limits are written $g(t-)$ and $g(t+)$, with $g(a-)=g(a)$ and
$g(b+)=g(b)$, and $\Delta g(t)=g(t)-g(t-)$. The norm of $\mathbb{R}^d$ is the Euclidean norm $|\cdot|$, and $x\cdot y$ is the scalar
product. $\lambda$ is Lebesgue measure.

(sec-rsi-sums)=
## Sums and integrals

:::{prf:definition} Riemann–Stieltjes integral
:label: def-riemann-stieltjes-integral

Let $f$ and $g$ be functions on $[a,b]$.

1. The *Riemann–Stieltjes sum* of $f$ with respect to $g$ for a tagged partition $(\pi,\xi)$ of $[a,b]$ is

   $$
   S(f,g;\pi,\xi)=\sum_{i=1}^nf(\xi_i)\bigl(g(t_i)-g(t_{i-1})\bigr).
   $$
1. The function $f$ is *Riemann–Stieltjes integrable* with respect to $g$ if there is a real number $I$ with the following property: for
   every $\varepsilon>0$ there is $\delta>0$ such that $|S(f,g;\pi,\xi)-I|<\varepsilon$ for all tagged partitions $(\pi,\xi)$ of $[a,b]$
   with $|\pi|<\delta$. Then $I$ is unique. It is the *Riemann–Stieltjes integral* of the *integrand* $f$ with respect to the
   *integrator* $g$, and it is denoted by

   $$
   \int_a^bf\,dg=\int_a^bf(t)\,dg(t).
   $$

We also say that the integral $\int_a^bf\,dg$ exists. We let $\int_a^af\,dg=0$. For functions $f=(f_1,\dots,f_d)$ and $g=(g_1,\dots,g_d)$
with values in $\mathbb{R}^d$ let $\int_a^bf\cdot dg=\sum_{i=1}^d\int_a^bf_i\,dg_i$, if these integrals exist.
:::

For $g(t)=t$ this is the Riemann integral. By Cauchy's criterion, the integral exists if and only if for every $\varepsilon>0$ there is
$\delta>0$ such that any two sums for tagged partitions with a mesh smaller than $\delta$ differ by less than $\varepsilon$.

:::{prf:example} First integrals
:label: ex-first-riemann-stieltjes-integrals

1. If $f$ has the constant value $k$, then every sum is $k(g(b)-g(a))$, and so is $\int_a^bf\,dg$, for every function $g$.
1. We compute $\int_0^1t\,d(t^2)=\frac23$ from the definition. Let $0\leq s<t\leq1$ and $s\leq\xi\leq t$. The numbers $\xi(t+s)$ and
   $\frac23(t^2+ts+s^2)$ both lie between $2s^2$ and $2t^2$, so they differ by at most $2(t^2-s^2)\leq4(t-s)$. We multiply by $t-s$ and
   get

   $$
   \bigl|\xi(t^2-s^2)-\tfrac23(t^3-s^3)\bigr|\leq4(t-s)^2.
   $$

   For a tagged partition of $[0,1]$ we add these inequalities for the intervals. Since $\sum_i(t_i^3-t_{i-1}^3)=1$, the sum for $f(t)=t$
   and $g(t)=t^2$ differs from $\frac23$ by at most $4\sum_i(t_i-t_{i-1})^2\leq4|\pi|$.
1. Let $a<c<b$, and let $g$ have the value $\alpha$ on $[a,c)$, the value $\beta$ on $(c,b]$, and any value $\gamma$ at $c$. If $f$ is
   continuous at $c$, then

   $$
   \int_a^bf\,dg=f(c)(\beta-\alpha).
   $$

   Indeed, if $c$ is not a point of the partition, then the sum is $f(\xi_i)(\beta-\alpha)$ with a tag $\xi_i$ of an interval that
   contains $c$. If $c=t_i$, then it is $f(\xi_i)(\gamma-\alpha)+f(\xi_{i+1})(\beta-\gamma)$. In both cases the tags have at most the
   distance $|\pi|$ from $c$. So a jump of $g$ is a point mass, and the value of $g$ at the jump does not matter. At the left endpoint it
   does: if $g(a)=\gamma$ and $g=\beta$ on $(a,b]$, and if $f$ is continuous at $a$, then $\int_a^bf\,dg=f(a)(\beta-\gamma)$.
:::

:::{prf:proposition} Rules for the integral
:label: prop-rules-for-riemann-stieltjes-integrals

Let $f$, $\tilde f$, $g$, and $\tilde g$ be functions on $[a,b]$, and let $\alpha,\beta\in\mathbb{R}$.

1. If $\int_a^bf\,dg$ and $\int_a^b\tilde f\,dg$ exist, then $\int_a^b(\alpha f+\beta\tilde f)\,dg$ exists and is
   $\alpha\int_a^bf\,dg+\beta\int_a^b\tilde f\,dg$. If $\int_a^bf\,dg$ and $\int_a^bf\,d\tilde g$ exist, then
   $\int_a^bf\,d(\alpha g+\beta\tilde g)$ exists and is $\alpha\int_a^bf\,dg+\beta\int_a^bf\,d\tilde g$.
1. Let $a<c<b$. If $\int_a^bf\,dg$ exists, then $\int_a^cf\,dg$ and $\int_c^bf\,dg$ exist, and

   $$
   \int_a^bf\,dg=\int_a^cf\,dg+\int_c^bf\,dg.
   $$
1. If $\int_a^bf\,dg$ exists, $f$ is bounded, and $g$ is of bounded variation, then
   $\bigl|\int_a^bf\,dg\bigr|\leq\sup_{[a,b]}|f|\cdot V(g)$.
:::

:::{prf:proof}
The sums satisfy the formulas in (1), and this gives (1). Item (3) follows from

$$
|S(f,g;\pi,\xi)|\leq\sup_{[a,b]}|f|\sum_i|g(t_i)-g(t_{i-1})|\leq\sup_{[a,b]}|f|\cdot V(g).
$$

(2) Let $\varepsilon>0$, and let $\delta>0$ be such that the sums for two tagged partitions of $[a,b]$ with a mesh smaller than $\delta$
differ by less than $\varepsilon$. We fix a tagged partition $\rho$ of $[c,b]$ with a mesh smaller than $\delta$. Two tagged partitions
of $[a,c]$ with a mesh smaller than $\delta$ become tagged partitions of $[a,b]$ if we join $\rho$ to each of them, and this adds the
same number to both sums. So the sums for the two partitions of $[a,c]$ differ by less than $\varepsilon$, and $\int_a^cf\,dg$ exists by
Cauchy's criterion. The same argument shows that $\int_c^bf\,dg$ exists. The formula follows if we join partitions of $[a,c]$ and $[c,b]$
whose meshes tend to $0$.
:::

:::{prf:proposition} Common discontinuities
:label: prop-common-discontinuities-and-riemann-stieltjes-integrals

Let $f$ and $g$ be functions on $[a,b]$.

1. If $\int_a^bf\,dg$ exists, then there is no point of $[a,b]$ at which both $f$ and $g$ are discontinuous.
1. The converse of {prf:ref}`prop-rules-for-riemann-stieltjes-integrals`(2) fails. Let $a<c<b$, let $f=1_{(c,b]}$, and let $g=1_{[c,b]}$.
   Then $\int_a^cf\,dg=0$ and $\int_c^bf\,dg=0$, but $\int_a^bf\,dg$ does not exist.
:::

:::{prf:proof}
(1) Let $f$ and $g$ be discontinuous at $c\in[a,b]$. Then there is $\eta>0$ such that every neighbourhood of $c$ contains a point $u$
with $|g(u)-g(c)|\geq\eta$ and a point $x$ with $|f(x)-f(c)|\geq\eta$. Let $\delta>0$. We choose such a point $u$ with $|u-c|<\delta/2$,
and then such a point $x$ that is closer to $c$ than $u$. We claim that there is an interval $[s,t]\subseteq[a,b]$ that contains $c$ and
$x$ and satisfies $t-s<\delta$ and $|g(t)-g(s)|\geq\eta/2$. If $u$ and $x$ lie on the same side of $c$, we take the interval with the
endpoints $c$ and $u$. If they lie on different sides, then the increments of $g$ over the intervals with the endpoints $x,c$ and $x,u$
differ by $\pm(g(u)-g(c))$, so one of them has an absolute value of at least $\eta/2$, and we take this interval.

We complete $s,t$ to a partition of $[a,b]$ with a mesh smaller than $\delta$, and choose tags in the other intervals. The sums with the
tags $c$ and $x$ in the interval $[s,t]$ differ by $|f(x)-f(c)||g(t)-g(s)|\geq\eta^2/2$. Since $\delta$ was arbitrary, the integral does
not exist.

(2) On $[a,c]$ the function $f$ is $0$, and on $[c,b]$ the function $g$ is constant, so all sums for these intervals are $0$. Both
functions are discontinuous at $c$, so the integral over $[a,b]$ does not exist by (1).
:::

If the limit is taken along refinements, then the integral in (2) exists and is $0$: as soon as $c$ is a point of the partition, the sum
is $0$.

(sec-rsi-existence)=
## Existence

:::{prf:theorem} Existence of the Riemann–Stieltjes integral
:label: thm-existence-of-the-riemann-stieltjes-integral

Let $f$ be continuous on $[a,b]$, and let $g$ be of bounded variation on $[a,b]$. Then $\int_a^bf\,dg$ exists. For every tagged partition
$(\pi,\xi)$ of $[a,b]$

$$
\Bigl|S(f,g;\pi,\xi)-\int_a^bf\,dg\Bigr|\leq w_f(|\pi|)\,V(g).
$$
:::

:::{prf:proof}
Let $(\pi,\xi)$ be a tagged partition with the points $t_0<\dots<t_n$, and let $(\pi',\xi')$ be a tagged partition such that every point
of $\pi$ is a point of $\pi'$. Let $J$ be an interval of $\pi'$ that is contained in $[t_{i-1},t_i]$, with the tag $\xi'_J$ and the
increment $\Delta_Jg$ of $g$. The increment of $g$ over $[t_{i-1},t_i]$ is the sum of these $\Delta_Jg$. The points $\xi_i$ and $\xi'_J$
lie in $[t_{i-1},t_i]$, so that

$$
\begin{aligned}
|S(f,g;\pi,\xi)-S(f,g;\pi',\xi')|&=\Bigl|\sum_i\sum_{J\subseteq[t_{i-1},t_i]}(f(\xi_i)-f(\xi'_J))\,\Delta_Jg\Bigr|\\
&\leq w_f(|\pi|)\sum_J|\Delta_Jg|\leq w_f(|\pi|)\,V(g).
\end{aligned}
$$

If $(\pi_1,\xi_1)$ and $(\pi_2,\xi_2)$ are any tagged partitions with a mesh of at most $\delta$, we compare both with a tagged partition
whose points are those of $\pi_1$ and $\pi_2$. So their sums differ by at most $2w_f(\delta)V(g)$, which tends to $0$ for $\delta\to0$.
Hence the integral exists. The estimate follows if $(\pi',\xi')$ runs through tagged partitions that contain the points of $\pi$ and
whose meshes tend to $0$.
:::

:::{prf:proposition} Integrators for all continuous functions
:label: prop-integrators-for-all-continuous-functions

Let $g$ be a function on $[a,b]$ such that $\int_a^bf\,dg$ exists for every continuous function $f$ on $[a,b]$. Then $g$ is of bounded
variation.
:::

:::{prf:proof}
Suppose that $V(g)=\infty$. For $n\geq1$ there is a partition $\pi_n$ with $|\pi_n|\leq1/n$ for which the sum $v_n$ of the numbers
$|g(t_i)-g(t_{i-1})|$ is at least $n$, because this sum does not decrease if points are added to a partition. Let the tags $\xi_i$ for
$\pi_n$ be the midpoints of the intervals. The map $L_n(f)=S(f,g;\pi_n,\xi)$ is a linear functional on the Banach space of the continuous
functions on $[a,b]$ with the supremum norm, and $|L_n(f)|\leq v_n\|f\|$. Since the tags are distinct, there is a continuous function $f$
with $\|f\|\leq1$ such that $f(\xi_i)$ is the sign of $g(t_i)-g(t_{i-1})$ for every $i$, and so $\|L_n\|=v_n\geq n$. But $L_n(f)$
converges to $\int_a^bf\,dg$ for every continuous $f$. This contradicts {prf:ref}`thm-uniform-boundedness`.
:::

Almost every path of a Brownian motion is of unbounded variation on every interval of positive length
({prf:ref}`thm-quadratic-variation-of-brownian-motion`). So there is no integral with respect to such a path that is a limit of sums for
all continuous integrands. This is the reason for which stochastic integrals are limits in the mean or in probability, and not for single
paths.

(sec-rsi-calculation)=
## Calculation

:::{prf:theorem} Integration by parts
:label: thm-integration-by-parts-for-riemann-stieltjes-integrals

Let $f$ and $g$ be functions on $[a,b]$ such that $\int_a^bf\,dg$ exists. Then $\int_a^bg\,df$ exists, and

$$
\int_a^bf\,dg+\int_a^bg\,df=f(b)g(b)-f(a)g(a).
$$

In particular $\int_a^bg\,df$ exists if $f$ is continuous and $g$ is of bounded variation.
:::

:::{prf:proof}
Let $(\pi,\xi)$ be a tagged partition of $[a,b]$ with the points $t_0<\dots<t_n$, and let $\xi_0=a$ and $\xi_{n+1}=b$. Then

$$
\sum_{i=1}^ng(\xi_i)\bigl(f(t_i)-f(t_{i-1})\bigr)+\sum_{i=0}^nf(t_i)\bigl(g(\xi_{i+1})-g(\xi_i)\bigr)=f(b)g(b)-f(a)g(a).
$$

Indeed, the terms $f(t_i)g(\xi_i)$ with $1\leq i\leq n$ cancel, and so do the terms $f(t_{i-1})g(\xi_i)$ with $1\leq i\leq n$, and there
remain $f(t_n)g(\xi_{n+1})$ and $-f(t_0)g(\xi_0)$. We have $a=\xi_0\leq\xi_1\leq\dots\leq\xi_{n+1}=b$ and $t_i\in[\xi_i,\xi_{i+1}]$ for
$0\leq i\leq n$. If we leave out the intervals of the length $0$, which contribute nothing, then the second sum is a Riemann–Stieltjes
sum of $f$ with respect to $g$. The mesh of this partition is at most $2|\pi|$. So for $|\pi|\to0$ the second sum converges to
$\int_a^bf\,dg$, and the first sum converges to $f(b)g(b)-f(a)g(a)-\int_a^bf\,dg$. The last statement follows from
{prf:ref}`thm-existence-of-the-riemann-stieltjes-integral`.
:::

:::{prf:proposition} Absolutely continuous integrators
:label: prop-riemann-stieltjes-integral-for-absolutely-continuous-integrators

Let $g$ be absolutely continuous on $[a,b]$, and let $h$ be the integrable function on $[a,b]$ with $g(x)=g(a)+\int_{[a,x]}h\,d\lambda$
for all $x\in[a,b]$, which is unique up to equality almost everywhere. Then for every continuous function $f$ on $[a,b]$

$$
\int_a^bf\,dg=\int_{[a,b]}fh\,d\lambda.
$$

If $g$ is continuously differentiable, then $\int_a^bf\,dg=\int_a^bf(t)g'(t)\,dt$.
:::

:::{prf:proof}
By {prf:ref}`thm-absolutely-continuous-functions-and-measures`(3) the function $h$ exists and is unique up to equality almost everywhere,
and $g$ is of bounded variation. So $\int_a^bf\,dg$ exists. For a tagged partition of $[a,b]$

$$
\Bigl|S(f,g;\pi,\xi)-\int_{[a,b]}fh\,d\lambda\Bigr|=\Bigl|\sum_i\int_{[t_{i-1},t_i]}(f(\xi_i)-f)h\,d\lambda\Bigr|
\leq w_f(|\pi|)\int_{[a,b]}|h|\,d\lambda.
$$

This tends to $0$ with $|\pi|$. If $g$ is continuously differentiable, then $h=g'$ has the required property, by
{prf:ref}`thm-second-fundamental-theorem-of-calculus`.
:::

A function $g$ of bounded variation on $[a,b]$ is extended to $\mathbb{R}$ by the value $g(a)$ on $(-\infty,a)$ and the value $g(b)$ on
$(b,\infty)$. Let $\mu_g$ be the signed measure of the extension ({prf:ref}`thm-measure-of-a-function-of-bounded-variation`). So
$\mu_g((s,t])=g(t+)-g(s+)$ for $a\leq s\leq t\leq b$, and $\mu_g$ has the mass $g(a+)-g(a)$ at $a$ and no mass outside $[a,b]$. If $g$ is
right-continuous on $[a,b)$, then $\mu_g((s,t])=g(t)-g(s)$, and $\mu_g(\{a\})=0$.

:::{prf:theorem} Comparison with the integral with respect to a measure
:label: thm-riemann-stieltjes-and-lebesgue-stieltjes-integrals

Let $f$ be continuous on $[a,b]$, and let $g$ be of bounded variation on $[a,b]$.

1. We have

   $$
   \int_a^bf\,dg=\int_{[a,b]}f\,d\mu_g=f(a)\bigl(g(a+)-g(a)\bigr)+\int_{(a,b]}f\,d\mu_g.
   $$

   If $g$ is right-continuous at $a$, then $\int_a^bf\,dg=\int_{(a,b]}f\,d\mu_g$.
1. Let $\tilde g$ be of bounded variation on $[a,b]$ with $\tilde g(a)=g(a)$ and $\tilde g(b)=g(b)$, and let $\tilde g(t)=g(t)$ for all
   $t$ in a dense subset of $[a,b]$. Then $\int_a^bf\,d\tilde g=\int_a^bf\,dg$.
:::

:::{prf:proof}
(1) The function $g$ has at most countably many discontinuities ({prf:ref}`thm-limits-of-functions-of-bounded-variation`(3)). So for
every $\delta>0$ there is a partition $\pi$ with $|\pi|<\delta$ such that $g$ is continuous at $t_1,\dots,t_{n-1}$. Then
$g(t_i)-g(t_{i-1})=\mu_g((t_{i-1},t_i])$ for $2\leq i\leq n$, and $g(t_1)-g(a)=\mu_g([a,t_1])$. Let $f_\pi$ be the function with the
value $f(t_i)$ on $(t_{i-1},t_i]$, and with the value $f(t_1)$ at $a$. With the tags $\xi_i=t_i$ we get

$$
S(f,g;\pi,\xi)=\int_{[a,b]}f_\pi\,d\mu_g,\qquad|f_\pi-f|\leq w_f(\delta).
$$

For $\delta\to0$ the left side converges to $\int_a^bf\,dg$, and the right side to $\int_{[a,b]}f\,d\mu_g$, because $|\mu_g|$ is a finite
measure. The other formulas follow from $\mu_g(\{a\})=g(a+)-g(a)$.

(2) The one-sided limits of $g$ and $\tilde g$ can be computed along the dense subset, so they coincide, and $\mu_{\tilde g}=\mu_g$.
:::

So the integral with respect to $\mu_g$ extends the Riemann–Stieltjes integral of continuous functions to all integrands that are integrable
with respect to $|\mu_g|$, for example to all bounded Borel functions. With these integrals, integration by parts is
{prf:ref}`thm-integration-by-parts-bounded-variation`, which also holds if both functions have jumps at the same points.

:::{prf:proposition} The integral as a function of its upper limit
:label: prop-indefinite-riemann-stieltjes-integral

Let $f$ be continuous on $[a,b]$, let $g$ be of bounded variation on $[a,b]$, and let $h(t)=\int_a^tf\,dg$ for $t\in[a,b]$.

1. The function $h$ is of bounded variation, and $V(h;[s,t])\leq\max_{[s,t]}|f|\cdot V(g;[s,t])$ for $a\leq s\leq t\leq b$.
1. For every $t\in[a,b]$ we have $h(t)-h(t-)=f(t)(g(t)-g(t-))$ and $h(t+)-h(t)=f(t)(g(t+)-g(t))$. So $h$ is continuous, or
   right-continuous, at every point at which $g$ has this property.
1. For every continuous function $k$ on $[a,b]$

   $$
   \int_a^bk\,dh=\int_a^bkf\,dg.
   $$
:::

:::{prf:proof}
For $s\leq t$ we have $h(t)-h(s)=\int_s^tf\,dg$ by {prf:ref}`prop-rules-for-riemann-stieltjes-integrals`(2), and this is at most
$\max_{[s,t]}|f|\cdot V(g;[s,t])$ in absolute value. We apply this to the intervals of a partition of $[s,t]$ and use that the variation
is additive. This is (1).

(2) Let $s<t$. The integral of the constant $f(t)$ with respect to $g$ over $[s,t]$ is $f(t)(g(t)-g(s))$. So

$$
|h(t)-h(s)-f(t)(g(t)-g(s))|=\Bigl|\int_s^t(f-f(t))\,dg\Bigr|\leq w_f(t-s)V(g).
$$

This tends to $0$ if $s$ increases to $t$, and the first formula follows. The second one follows in the same way from the integral over
$[t,s]$ for $s>t$.

(3) For a tagged partition of $[a,b]$ we have

$$
\begin{aligned}
|S(k,h;\pi,\xi)-S(kf,g;\pi,\xi)|&=\Bigl|\sum_ik(\xi_i)\int_{t_{i-1}}^{t_i}(f-f(\xi_i))\,dg\Bigr|\\
&\leq\max_{[a,b]}|k|\cdot w_f(|\pi|)\,V(g).
\end{aligned}
$$

For $|\pi|\to0$ the two sums converge to the two integrals.
:::

(sec-rsi-chain-rule)=
## The chain rule

:::{prf:proposition} Sums of products of increments
:label: prop-sums-of-products-of-increments

Let $f$ be continuous on $[a,b]$, and let $g$ be of bounded variation on $[a,b]$. For every partition $\pi$ of $[a,b]$

$$
\sum_{i=1}^n|f(t_i)-f(t_{i-1})|\,|g(t_i)-g(t_{i-1})|\leq w_f(|\pi|)\,V(g).
$$

So these sums tend to $0$ for $|\pi|\to0$. In particular, if $g$ is continuous and of bounded variation, then
$\sum_i(g(t_i)-g(t_{i-1}))^2$ tends to $0$ for $|\pi|\to0$.
:::

:::{prf:proof}
Every factor $|f(t_i)-f(t_{i-1})|$ is at most $w_f(|\pi|)$, and $\sum_i|g(t_i)-g(t_{i-1})|\leq V(g)$.
:::

The following lemma compares a differentiable function with its linear approximations, uniformly on a compact set. The gradient of a
continuously differentiable function $F$ on an open subset of $\mathbb{R}^d$ is denoted by $\nabla F$, and its $i$-th partial derivative
by $\partial_iF$.

:::{prf:lemma} Uniform linear approximation on compact sets
:label: lem-uniform-linear-approximation-on-compact-sets

Let $F\colon U\to\mathbb{R}$ be a continuously differentiable function on an open set $U\subseteq\mathbb{R}^d$, and let $K\subseteq U$ be
compact.

1. For every $\varepsilon>0$ there is $\rho>0$ such that

   $$
   |F(y)-F(x)-\nabla F(x)\cdot(y-x)|\leq\varepsilon|y-x|\qquad\text{for all }x,y\in K\text{ with }|y-x|\leq\rho.
   $$
1. There is a number $L$ such that $|F(y)-F(x)|\leq L|y-x|$ for all $x,y\in K$.
:::

:::{prf:proof}
We can suppose that $K$ is not empty. There is $r>0$ such that the set $K_r$ of the points whose distance from $K$ is at most $r$ is
contained in $U$. It is compact. So $\nabla F$ is bounded on $K_r$, by a number $M$, and it is uniformly continuous on $K_r$. Let
$x,y\in K$ with $|y-x|\leq r$. The segment from $x$ to $y$ lies in $K_r$. By the chain rule and the mean value theorem, applied to
$\theta\mapsto F(x+\theta(y-x))$ on $[0,1]$, there is a point $z$ of the segment with $F(y)-F(x)=\nabla F(z)\cdot(y-x)$. Hence

$$
\begin{aligned}
|F(y)-F(x)-\nabla F(x)\cdot(y-x)|&\leq|\nabla F(z)-\nabla F(x)|\,|y-x|,\\
|F(y)-F(x)|&\leq M|y-x|.
\end{aligned}
$$

Since $|z-x|\leq|y-x|$, the uniform continuity gives (1). If $|y-x|>r$, then $|F(y)-F(x)|\leq(2/r)\max_K|F|\cdot|y-x|$. This and the
second inequality give (2).
:::

:::{prf:theorem} Chain rule for continuous functions of bounded variation
:label: thm-chain-rule-for-continuous-functions-of-bounded-variation

Let $g=(g_1,\dots,g_d)\colon[a,b]\to\mathbb{R}^d$ be continuous, with components of bounded variation.

1. Let $F\colon U\to\mathbb{R}$ be continuously differentiable on an open set $U\subseteq\mathbb{R}^d$ that contains $g([a,b])$. Then
   $F\circ g$ is of bounded variation, and

   $$
   F(g(b))-F(g(a))=\int_a^b\nabla F(g(t))\cdot dg(t)=\sum_{i=1}^d\int_a^b\partial_iF(g(t))\,dg_i(t).
   $$
1. Let $F$ be continuously differentiable on an open subset of $\mathbb{R}\times\mathbb{R}^d$ that contains the points $(t,g(t))$ for
   $t\in[a,b]$. Let $\partial_tF$ be its derivative in the first variable, and let $\partial_iF$ be the derivative in the $i$-th of the
   other variables. Then

   $$
   F(b,g(b))-F(a,g(a))=\int_a^b\partial_tF(t,g(t))\,dt+\sum_{i=1}^d\int_a^b\partial_iF(t,g(t))\,dg_i(t).
   $$
:::

:::{prf:proof}
(1) The set $K=g([a,b])$ is compact, and $V=\sum_iV(g_i)$ is finite. The function $F$ is Lipschitz continuous on $K$ by
{prf:ref}`lem-uniform-linear-approximation-on-compact-sets`(2), so $F\circ g$ is of bounded variation. Let $\varepsilon>0$, and let
$\rho$ be the number in part (1) of the lemma. Let $\pi$ be a partition whose mesh is so small that $|g(t_i)-g(t_{i-1})|\leq\rho$ for all
$i$. Then

$$
\begin{aligned}
\Bigl|F(g(b))-F(g(a))-\sum_i\nabla F(g(t_{i-1}))\cdot(g(t_i)-g(t_{i-1}))\Bigr|&\leq\varepsilon\sum_i|g(t_i)-g(t_{i-1})|\\
&\leq\varepsilon V,
\end{aligned}
$$

because $F(g(b))-F(g(a))$ is the sum of the increments of $F\circ g$. The functions $t\mapsto\partial_jF(g(t))$ are continuous. So for
$|\pi|\to0$ the sum converges to $\int_a^b\nabla F(g(t))\cdot dg(t)$, by {prf:ref}`thm-existence-of-the-riemann-stieltjes-integral`.
Since $\varepsilon$ was arbitrary, the formula follows.

(2) This is (1) for the function $t\mapsto(t,g(t))$.
:::

For $F(x,y)=xy$ the theorem is integration by parts for two continuous functions of bounded variation. In the calculus with differentials
the formula is written $dF(g)=\nabla F(g)\cdot dg$.

:::{prf:example} The exponential function
:label: ex-exponential-of-a-function-of-bounded-variation

Let $g$ be continuous and of bounded variation on $[a,b]$, and let $z_0\in\mathbb{R}$. Then $z(t)=z_0e^{g(t)-g(a)}$ is the only
continuous function on $[a,b]$ with

$$
z(t)=z_0+\int_a^tz\,dg\qquad\text{for all }t\in[a,b].
$$

Indeed, $z$ has this property by {prf:ref}`thm-chain-rule-for-continuous-functions-of-bounded-variation`(1) on the intervals $[a,t]$,
with $F(x)=z_0e^{x-g(a)}$. Let $y$ be another continuous function with this property. By
{prf:ref}`prop-indefinite-riemann-stieltjes-integral` it is continuous and of bounded variation, and $\int_a^tk\,dy=\int_a^tky\,dg$ for
continuous $k$. The chain rule for $F(x,u)=xe^{-u}$ and the pair $(y,g)$ gives

$$
y(t)e^{-g(t)}-z_0e^{-g(a)}=\int_a^te^{-g}\,dy-\int_a^tye^{-g}\,dg=0.
$$

So $y=z$.
:::

:::{prf:theorem} Chain rule for functions with jumps
:label: thm-chain-rule-for-functions-of-bounded-variation-with-jumps

Let $g\colon[a,b]\to\mathbb{R}^d$ be right-continuous, with components $g_1,\dots,g_d$ of bounded variation. Let $U\subseteq\mathbb{R}^d$
be an open set that contains the closure of $g([a,b])$, and let $F\colon U\to\mathbb{R}$ be continuously differentiable. Then $F\circ g$
is right-continuous and of bounded variation, and

$$
\begin{aligned}
F(g(b))-F(g(a))={}&\int_{(a,b]}\nabla F(g(t-))\cdot d\mu_g(t)\\
&+\sum_{a<t\leq b}\Bigl(F(g(t))-F(g(t-))-\nabla F(g(t-))\cdot\Delta g(t)\Bigr).
\end{aligned}
$$

Here $\mu_g=(\mu_{g_1},\dots,\mu_{g_d})$. In the sum at most countably many terms are not $0$, and it converges absolutely.
:::

:::{prf:proof}
Let $K$ be the closure of $g([a,b])$. It is compact, and it contains the limits $g(t-)$. Let $\nu=\sum_i|\mu_{g_i}|$, which is a finite
measure with $|g(t)-g(s)|\leq\nu((s,t])$ for $s\leq t$ and $|\Delta g(t)|\leq\nu(\{t\})$ for $t>a$. In particular
$\sum_{t\in(a,b]}|\Delta g(t)|\leq\nu((a,b])$. Let $h=F\circ g$. By {prf:ref}`lem-uniform-linear-approximation-on-compact-sets`(2) there
is $L$ with $|h(t)-h(s)|\leq L|g(t)-g(s)|$ for all $s$ and $t$, so $h$ is of bounded variation, and it is right-continuous with
$h(t-)=F(g(t-))$. With $\Delta h(t)=h(t)-h(t-)$, the terms of the sum are

$$
\sigma(t)=\Delta h(t)-\nabla F(g(t-))\cdot\Delta g(t),\qquad|\sigma(t)|\leq\bigl(L+\max_K|\nabla F|\bigr)|\Delta g(t)|.
$$

So the sum converges absolutely.

Let $\varepsilon>0$. By the lemma and the uniform continuity of $\nabla F$ on $K$ ({prf:ref}`thm-heine-cantor`) there is $\rho>0$ such that
$|F(y)-F(x)-\nabla F(x)\cdot(y-x)|\leq\varepsilon|y-x|$ and $|\nabla F(y)-\nabla F(x)|\leq\varepsilon$ for all $x,y\in K$ with
$|y-x|\leq\rho$. There is a partition $a=t_0<\dots<t_n=b$ such that $|g(s)-g(t)|\leq\rho$ whenever $s$ and $t$ lie in the same interval
$[t_{i-1},t_i)$. Indeed, let $c$ be the supremum of the points $s\in(a,b]$ for which $[a,s]$ has such a partition. This set is not empty,
because $g$ is right-continuous at $a$. Since $g$ has a limit from the left at $c$, the interval $[a,c]$ has such a partition, and if $c<b$,
then the right continuity at $c$ gives a longer interval. So $c=b$.

Let $I_i=(t_{i-1},t_i)$. We pass to the limit $t\to t_i$ in the first inequality for $x=g(t_{i-1})$ and $y=g(t)$ with $t\in I_i$, and get

$$
\bigl|h(t_i-)-h(t_{i-1})-\nabla F(g(t_{i-1}))\cdot(g(t_i-)-g(t_{i-1}))\bigr|\leq\varepsilon\,\nu(I_i).
$$

Since $g(t_i-)-g(t_{i-1})=\mu_g(I_i)$, and $|\nabla F(g(t-))-\nabla F(g(t_{i-1}))|\leq\varepsilon$ for $t\in I_i$, it follows that

$$
\Bigl|h(t_i-)-h(t_{i-1})-\int_{I_i}\nabla F(g(t-))\cdot d\mu_g(t)\Bigr|\leq2\varepsilon\,\nu(I_i).
$$

We add $\Delta h(t_i)=\sigma(t_i)+\int_{\{t_i\}}\nabla F(g(t-))\cdot d\mu_g(t)$ and sum over $i$. This gives

$$
\Bigl|h(b)-h(a)-\int_{(a,b]}\nabla F(g(t-))\cdot d\mu_g(t)-\sum_{i=1}^n\sigma(t_i)\Bigr|\leq2\varepsilon\,\nu((a,b]).
$$

If $t\in(a,b]$ is not one of the points $t_i$, then $|\Delta g(t)|\leq\rho$, and so $|\sigma(t)|\leq\varepsilon|\Delta g(t)|$. Hence we
can replace the sum of the numbers $\sigma(t_i)$ by the sum of all $\sigma(t)$ if we also replace $2\varepsilon$ by $3\varepsilon$. Since
$\varepsilon$ was arbitrary, the formula follows.
:::

:::{prf:example} The square of a function with jumps
:label: ex-square-of-a-function-with-jumps

Let $g\colon[a,b]\to\mathbb{R}$ be right-continuous and of bounded variation. For $F(x)=x^2$ the term of the sum for the point $t$ is
$g(t)^2-g(t-)^2-2g(t-)\Delta g(t)=\Delta g(t)^2$. So {prf:ref}`thm-chain-rule-for-functions-of-bounded-variation-with-jumps` gives

$$
g(b)^2-g(a)^2=2\int_{(a,b]}g(t-)\,d\mu_g(t)+\sum_{a<t\leq b}\Delta g(t)^2.
$$

Let $g$ be a counting function, which means that $g(a)=0$, that $g$ is constant between finitely many points $s_1<\dots<s_m$ of $(a,b]$,
and that it has a jump of the height $1$ at each of these points. Then $g(s_k-)=k-1$, and the formula is $m^2=2\sum_{k=1}^m(k-1)+m$. The
rule $d(g^2)=2g\,dg$ without a correction would give $m(m-1)$ for the values $g(t-)$ and $m(m+1)$ for the values $g(t)$.
:::

% history

Stieltjes introduced the integral in 1894, in his work on continued fractions. He describes a distribution of mass on a half-line by a
nondecreasing function, considers the moments of such a distribution, and then, for a continuous function $f$, the limit of the sums
$\sum_if(\xi_i)(\varphi(x_i)-\varphi(x_{i-1}))$. He says that the proof of the existence is the same as for an ordinary integral and
leaves it out. He remarks that the value of $\varphi$ at a discontinuity inside the interval does not matter, and he proves integration
by parts by a summation by parts (No. 38, pp. J.71–J.72 of {cite}`Stieltjes1894`). Riesz and Sz.-Nagy report that there was little
interest in the integral until Riesz connected it, fifteen years later, with the linear functionals on the space of the continuous
functions (Sections 49 and 50, pp. 105–107 of {cite}`RieszNagy1990`). They give the proof of integration by parts that is used above, for
any two functions for which one of the two integrals exists (Section 54, pp. 118–119 of {cite}`RieszNagy1990`), and compare ways to
extend the integral to more integrands (Section 56, pp. 122–123 of {cite}`RieszNagy1990`).

Textbooks use two definitions. The limit for the mesh tending to $0$ is taken by Conway, who proves the existence for continuous $f$ and $g$
of bounded variation and the formula for continuously differentiable $g$ (Theorems 1.1.8 and 1.1.11, pp. 6–8 of {cite}`Conway2012`). Apostol
takes the limit along refinements of partitions, and proves the rules, the change of the order of two integrations, and the theorem on
common discontinuities in this setting (Chapter 7 of {cite}`Apostol1974`). The text follows Pascucci, whose course on stochastic calculus
begins the construction of the stochastic integral with this integral. There the chain rule for continuous functions of bounded variation is
called the deterministic Itô formula (Sections 9.1 and 9.2, pp. 154–159 of {cite}`Pascucci2024`). The chain rule with jumps is the simplest
case of the substitution rule for semimartingales, for which Kallenberg names Kunita and Watanabe (Theorem 20.7, p. 446 of
{cite}`Kallenberg2021`). Its proof above does not need second derivatives. For $d=1$ it is a proposition of Bertoin and Yor, who call the
formula standard and prove it with the integral of $F'(g)$ with respect to the continuous part of $g$ and the sum of the jumps of $F(g)$
(Proposition 1, pp. 4–5 of the preprint of {cite}`BertoinYor2014`). The two forms agree, because the sum of the numbers
$|F'(g(t-))\Delta g(t)|$ is finite.

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. Both libraries treat integrals with respect to the vector measure of
a function of bounded variation, in the directories `Mathlib/MeasureTheory/VectorMeasure` (files `BoundedVariation.lean` and
`IntegrationByParts.lean`) and `TauCeti/MeasureTheory/VectorMeasure`. In the second one the file `RiemannSums.lean` contains the convergence
of the Riemann–Stieltjes sums for a right-continuous function of bounded variation. The sums of products of increments are in the file
`TauCeti/Analysis/QuadraticSums/BoundedVariation.lean`. Mathlib defines the limit of such sums in the directory
`Mathlib/Analysis/BoxIntegral`, for boxes and for additive functions of boxes. In dimension one, with the increments of $g$, this is the
Riemann–Stieltjes integral, but the theorems there are not stated for this case.
