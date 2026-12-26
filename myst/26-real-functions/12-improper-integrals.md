(sec-improper-integrals)=
# Improper integrals

An integral over an unbounded interval, or of a function that is unbounded near an end point, is often computed as a limit of integrals
over smaller intervals. If the function is integrable, then the limit is its integral, for every way of exhausting the interval. The limit
can also exist for functions that are not integrable, and then it depends on the intervals. In this case it is a new notion, the improper
integral. The rules of calculus hold for improper integrals if the values at the end points are replaced by limits.

This page contains, as its main results, the theorem on the integrals over an exhausting sequence of sets
({prf:ref}`thm-integrals-over-exhausting-sequences`); the fundamental theorem of calculus, integration by parts, and substitution on
arbitrary open intervals ({prf:ref}`thm-fundamental-theorem-for-improper-integrals`
and {prf:ref}`thm-integration-by-parts-for-improper-integrals`, and {prf:ref}`thm-substitution-in-improper-integrals`); and two criteria for
the convergence, comparison with an integrable function ({prf:ref}`thm-comparison-with-integrable-functions`) and Dirichlet's test
({prf:ref}`thm-dirichlet-test-for-improper-integrals`).

It also contains the definition of exhausting sequences ({prf:ref}`def-exhausting-sequence-of-measurable-sets`) and of improper
integrals ({prf:ref}`def-improper-integral`); the relation between improper integrals and integrable functions
({prf:ref}`prop-absolutely-convergent-improper-integrals`); substitution by powers and by the exponential function
({prf:ref}`cor-substitution-by-powers-and-exponentials`); and the value $\frac\pi2$ of the integral of $\frac{\sin x}x$ over
$(0,\infty)$ ({prf:ref}`thm-integral-of-sine-over-x`).

**Conventions.** On this page $E$ is a real Banach space, and $\lambda$ is Lebesgue measure on $\mathbb{R}$. The integral of a
function with values in $E$ is the Bochner integral of {prf:ref}`def-bochner-integral`. An interval $(a,b)$ is allowed to have the
end points $a=-\infty$ and $b=\infty$, with $-\infty\leq a<b\leq\infty$. For the integral $\int_s^tf(x)\,dx$ between two points of $(a,b)$
and for its rules see {prf:ref}`def-integral-between-two-points` and {prf:ref}`prop-rules-for-integrals-between-two-points`.
A right derivative that exists outside a countable set is regarded as a function that is defined almost everywhere.

(sec-imp-limits)=
## Integrals as limits

:::{prf:definition} Exhausting sequence of sets
:label: def-exhausting-sequence-of-measurable-sets

Let $(X,\mathcal{A},\mu)$ be a measure space. A sequence $(A_n)$ of measurable sets *exhausts* $X$ *almost everywhere* if for
almost every $x\in X$ there is $m$ with $x\in A_n$ for all $n\geq m$.
:::

The sets need not increase. If $s_n\to a$ and $t_n\to b$ are points of $(a,b)$, then the intervals $(s_n,t_n)$, $(s_n,t_n]$, $[s_n,t_n)$,
and $[s_n,t_n]$ exhaust $(a,b)$ for every measure on $(a,b)$. If $r_n\to\infty$, then the balls with radius $r_n$ around a fixed point
exhaust a metric space.

:::{prf:theorem} Integrals over exhausting sequences
:label: thm-integrals-over-exhausting-sequences

Let $(X,\mathcal{A},\mu)$ be a $\sigma$-finite measure space, and let $(A_n)$ be a sequence of measurable sets that exhausts $X$ almost
everywhere.

1. If $f\colon X\to[0,\infty]$ is measurable, then $\int_{A_n}f\,d\mu\to\int_Xf\,d\mu$.
1. If $f\colon X\to E$ is integrable, then $\int_{A_n}f\,d\mu\to\int_Xf\,d\mu$.
1. Let $f\colon X\to E$ be a function that is integrable on every set $A_n$. If the numbers $\int_{A_n}\|f\|\,d\mu$ have a bounded
   subsequence, then $f$ is integrable. In particular this holds if they converge in $\mathbb{R}$.
:::

:::{prf:proof}
The functions $1_{A_n}f$ converge to $f$ almost everywhere.

(1) Fatou's lemma ({prf:ref}`thm-fatou`) gives $\int_Xf\,d\mu\leq\liminf_n\int_{A_n}f\,d\mu$, and $\int_{A_n}f\,d\mu\leq\int_Xf\,d\mu$
for every $n$.

(2) This is dominated convergence ({prf:ref}`prop-bochner-integral-properties`(2)) with the bound $\|f\|$.

(3) The function $f$ is strongly measurable as a limit of the strongly measurable functions $1_{A_n}f$
({prf:ref}`prop-strongly-measurable-operations`(1)). By (1) for $\|f\|$ the integral $\int_X\|f\|\,d\mu$ is the limit of the
numbers $\int_{A_n}\|f\|\,d\mu$, and so it is finite. Now use {prf:ref}`thm-bochner-integrability`(2).
:::

:::{prf:definition} Improper integral
:label: def-improper-integral

Let $-\infty\leq a<b\leq\infty$, and let $f\colon(a,b)\to E$ be integrable between any two points of $(a,b)$. The *improper integral*
of $f$ over $(a,b)$ *converges* if there is $v\in E$ with

$$
\int_s^tf(x)\,dx\to v\qquad\text{as }s\to a\text{ and }t\to b,\text{ with }a<s<t<b .
$$

The limit $v$ is the *value* of the improper integral, and it is denoted by $\int_a^bf(x)\,dx$. The improper integral *converges
absolutely* if the improper integral of $\|f\|$ converges.
:::

The points $s$ and $t$ tend to $a$ and $b$ independently of each other. The weaker condition that the integrals from $-t$ to $t$ converge
as $t\to\infty$ is not sufficient: for $f(x)=x$ on $\mathbb{R}$ these integrals are $0$, but the improper integral of $f$ does not
converge. If $f$ is integrable on $(a,t]$ for all $t\in(a,b)$, then only the limit $t\to b$ has to be considered.

:::{prf:proposition} Absolutely convergent improper integrals
:label: prop-absolutely-convergent-improper-integrals

Let $-\infty\leq a<b\leq\infty$, and let $f\colon(a,b)\to E$ be integrable between any two points of $(a,b)$.

1. The improper integral of $f$ converges if and only if for every $\varepsilon>0$ there are $s_0<t_0$ in $(a,b)$ with
   $\big\|\int_s^{s'}f(x)\,dx\big\|\leq\varepsilon$ for all $s,s'\in(a,s_0]$ and $\big\|\int_t^{t'}f(x)\,dx\big\|\leq\varepsilon$ for all
   $t,t'\in[t_0,b)$.
1. The function $f$ is integrable on $(a,b)$ if and only if its improper integral converges absolutely. In this case the improper
   integral of $f$ converges, and its value is the integral $\int_{(a,b)}f\,d\lambda$.
1. If $E=\mathbb{R}$ and $f\geq0$, then $f$ is integrable on $(a,b)$ if and only if the integrals $\int_s^tf(x)\,dx$ with $a<s<t<b$ are
   bounded.
:::

:::{prf:proof}
(1) Fix a point $c\in(a,b)$. If the condition holds, then $\int_s^cf(x)\,dx$ converges as $s\to a$, and $\int_c^tf(x)\,dx$ converges as
$t\to b$, because $E$ is complete. So the sum $\int_s^tf(x)\,dx$ converges. Conversely, let the improper integral converge to $v$, and let
$\varepsilon>0$. There are $s_0<t_0$ such that $\big\|\int_s^tf(x)\,dx-v\big\|\leq\frac\varepsilon2$ for all $s\leq s_0$ and $t\geq t_0$.
For $s,s'\leq s_0$ the integral $\int_s^{s'}f(x)\,dx$ is the difference of the integrals from $s$ to $t_0$ and from $s'$ to $t_0$, and so
its norm is at most $\varepsilon$. The same argument applies to $t$ and $t'$.

(2) and (3) Let $s_n\to a$ and $t_n\to b$ be points of $(a,b)$. The intervals $(s_n,t_n]$ exhaust $(a,b)$. If $f$ is integrable, then so
is $\|f\|$, and {prf:ref}`thm-integrals-over-exhausting-sequences`(2) shows that the integrals of $f$ and of $\|f\|$ from $s_n$ to
$t_n$ converge to the integrals over $(a,b)$. Since the sequences are arbitrary, the improper integrals converge with these values.
Conversely, if the improper integral of $\|f\|$ converges, or if the integrals of $f=\|f\|$ are bounded in the case (3), then the numbers
$\int_{s_n}^{t_n}\|f(x)\|\,dx$ have a bounded subsequence, and $f$ is integrable by
{prf:ref}`thm-integrals-over-exhausting-sequences`(3).
:::

So the notation $\int_a^bf(x)\,dx$ for the value of the improper integral agrees with the notation for the integral of an integrable
function.

(sec-imp-calculus)=
## The rules of calculus on arbitrary intervals

:::{prf:theorem} Fundamental theorem for improper integrals
:label: thm-fundamental-theorem-for-improper-integrals

Let $-\infty\leq a<b\leq\infty$, and let $f\colon(a,b)\to E$ be a continuous function that has a right derivative $f'_+(x)$ at every point
$x\in(a,b)\setminus N$, for a countable set $N$.

1. Let $f'_+$ be integrable between any two points of $(a,b)$. The improper integral of $f'_+$ converges if and only if the limits
   $f(a+)$ and $f(b-)$ of $f$ at $a$ and $b$ exist in $E$. In this case

   $$
   \int_a^bf'_+(x)\,dx=f(b-)-f(a+) .
   $$

   In particular the two limits exist if $f'_+$ is integrable on $(a,b)$.
1. Let $E=\mathbb{R}$, let $f$ be bounded, and let $f'_+(x)\geq0$ for all $x\in(a,b)\setminus N$. Then $f'_+$ is integrable on $(a,b)$,
   and the formula in (1) holds.
1. If $b=\infty$ and the functions $f$ and $f'_+$ are integrable on $(c,\infty)$ for some $c>a$, then $f(x)\to0$ as $x\to\infty$.
1. If $(a,b)=\mathbb{R}$ and the functions $f$ and $f'_+$ are integrable on $\mathbb{R}$, then $\int_{-\infty}^\infty f'_+(x)\,dx=0$,
   and $\|f(x)\|\leq\frac12\int_{-\infty}^\infty\|f'_+(t)\|\,dt$ for every $x\in\mathbb{R}$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-second-fundamental-theorem-of-calculus`(1) we have $\int_s^tf'_+(x)\,dx=f(t)-f(s)$ for all $s<t$ in $(a,b)$. If
the limits of $f$ exist, then the right side converges to $f(b-)-f(a+)$. If the improper integral converges, then
{prf:ref}`prop-absolutely-convergent-improper-integrals`(1) shows that $f$ satisfies the Cauchy condition at $a$ and at $b$. Hence
the limits exist, because $E$ is complete. The last claim follows from {prf:ref}`prop-absolutely-convergent-improper-integrals`(2).

(2) By {prf:ref}`thm-second-fundamental-theorem-of-calculus`(2) the function $f'_+$ is integrable between any two points of $(a,b)$,
and $\int_s^tf'_+(x)\,dx=f(t)-f(s)$. These numbers are bounded. So $f'_+$ is integrable on $(a,b)$ by
{prf:ref}`prop-absolutely-convergent-improper-integrals`(3), and (1) applies.

(3) By (1) the limit $v$ of $f$ at $\infty$ exists. If $v\neq0$, then $\|f(x)\|\geq\frac12\|v\|$ for all large $x$, and $f$ is not
integrable on $(c,\infty)$.

(4) By (1) the limits of $f$ at $\infty$ and at $-\infty$ exist, and they are $0$, because $f$ is integrable. So the integral of $f'_+$
over $\mathbb{R}$ is $0$. For $x\in\mathbb{R}$ we apply (1) on $(-\infty,x)$ and on $(x,\infty)$ and obtain
$f(x)=\int_{-\infty}^xf'_+(t)\,dt=-\int_x^\infty f'_+(t)\,dt$. The sum of the norms of the two integrals is at most
$\int_{-\infty}^\infty\|f'_+(t)\|\,dt$, and each of them is $\|f(x)\|$.
:::

:::{prf:theorem} Integration by parts for improper integrals
:label: thm-integration-by-parts-for-improper-integrals

Let $-\infty\leq a<b\leq\infty$, let $E$, $F$, and $G$ be Banach spaces, and let $(p,q)\mapsto p\cdot q$ be a bounded bilinear map
$E\times F\to G$. Let $u\colon(a,b)\to E$ and $v\colon(a,b)\to F$ be continuous functions with right derivatives $u'_+$ and $v'_+$ outside
a countable set, and let $u'_+$ and $v'_+$ be integrable between any two points of $(a,b)$.

1. Suppose that $u(x)\cdot v(x)$ has the limits $l_a$ and $l_b$ in $G$ as $x\to a$ and $x\to b$. Then the improper integral of
   $u\cdot v'_+$ converges if and only if the improper integral of $u'_+\cdot v$ converges, and in this case

   $$
   \int_a^bu(x)\cdot v'_+(x)\,dx=l_b-l_a-\int_a^bu'_+(x)\cdot v(x)\,dx .
   $$

1. If $(a,b)=\mathbb{R}$ and the functions $u\cdot v$, $u'_+\cdot v$, and $u\cdot v'_+$ are integrable on $\mathbb{R}$, then

   $$
   \int_{-\infty}^\infty u(x)\cdot v'_+(x)\,dx=-\int_{-\infty}^\infty u'_+(x)\cdot v(x)\,dx .
   $$
:::

:::{prf:proof}
(1) For $s<t$ in $(a,b)$ {prf:ref}`thm-integration-by-parts-on-an-interval` gives

$$
\int_s^tu(x)\cdot v'_+(x)\,dx+\int_s^tu'_+(x)\cdot v(x)\,dx=u(t)\cdot v(t)-u(s)\cdot v(s),
$$

and the right side converges to $l_b-l_a$ as $s\to a$ and $t\to b$.

(2) The continuous function $u\cdot v$ has the right derivative $u'_+\cdot v+u\cdot v'_+$ outside a countable set, as in the proof of
{prf:ref}`thm-integration-by-parts-on-an-interval`. The claim is {prf:ref}`thm-fundamental-theorem-for-improper-integrals`(4) for
this function.
:::

:::{prf:theorem} Substitution in improper integrals
:label: thm-substitution-in-improper-integrals

Let $(a,b)$ and $(\alpha,\beta)$ be open intervals with end points in $[-\infty,\infty]$. Let $\varphi\colon(a,b)\to(\alpha,\beta)$ be a
continuous function with $\varphi(x)\to\alpha$ as $x\to a$ and $\varphi(x)\to\beta$ as $x\to b$. Suppose that $\varphi$ has a right
derivative $\varphi'_+$ outside a countable set, and that $\varphi'_+$ is integrable between any two points of $(a,b)$. Let
$g\colon(\alpha,\beta)\to E$ be continuous. The improper integral of $g$ over $(\alpha,\beta)$ converges if and only if the improper
integral of $x\mapsto\varphi'_+(x)\,g(\varphi(x))$ over $(a,b)$ converges, and in this case

$$
\int_a^b\varphi'_+(x)\,g(\varphi(x))\,dx=\int_\alpha^\beta g(y)\,dy .
$$
:::

:::{prf:proof}
Fix $c\in(a,b)$, and let $H(z)=\int_{\varphi(c)}^zg(y)\,dy$ for $z\in(\alpha,\beta)$. By {prf:ref}`thm-substitution-rule-for-integrals`
we have $\int_s^t\varphi'_+(x)\,g(\varphi(x))\,dx=H(\varphi(t))-H(\varphi(s))$ for all $s<t$ in $(a,b)$. So the improper integral over
$(a,b)$ converges if and only if $H(\varphi(x))$ converges as $x\to a$ and as $x\to b$, and the improper integral of $g=H'$ converges if
and only if $H(z)$ converges as $z\to\alpha$ and as $z\to\beta$ ({prf:ref}`thm-fundamental-theorem-for-improper-integrals`(1)). If $H$
has the limit $v$ at $\alpha$, then $H(\varphi(x))\to v$ as $x\to a$. Conversely, let $H(\varphi(x))\to v$ as $x\to a$, let
$\varepsilon>0$, and let $s_0\in(a,b)$ be a point with $\|H(\varphi(x))-v\|\leq\varepsilon$ for all $x\in(a,s_0)$. The function $\varphi$
is continuous with values greater than $\alpha$, and it converges to $\beta>\alpha$ at $b$. So its infimum $m$ on $[s_0,b)$ is greater
than $\alpha$. By the intermediate value theorem every $z\in(\alpha,m)$ is a value $\varphi(x)$, and then $x<s_0$. Hence
$\|H(z)-v\|\leq\varepsilon$ for all $z\in(\alpha,m)$. The argument at $\beta$ is the same.
:::

For a decreasing substitution one uses the theorem with $x\mapsto\varphi(-x)$, and the integral changes its sign. If $\varphi$ is monotone
and differentiable at every point, then the formula also holds for functions $g$ that are only integrable. The next result is the most
common case.

:::{prf:corollary} Powers and the exponential function
:label: cor-substitution-by-powers-and-exponentials

Let $g\colon(0,\infty)\to E$ be a function.

1. Let $p\neq0$ be a real number. The function $g$ is integrable on $(0,\infty)$ if and only if $x\mapsto x^{p-1}g(x^p)$ is integrable
   on $(0,\infty)$, and in this case

   $$
   \int_0^\infty g(y)\,dy=|p|\int_0^\infty x^{p-1}g(x^p)\,dx .
   $$

1. If $c>0$ and $g$ is integrable, then $\int_0^\infty g(cx)\,dx=\frac1c\int_0^\infty g(y)\,dy$.
1. The function $g$ is integrable on $(0,\infty)$ if and only if $x\mapsto e^xg(e^x)$ is integrable on $\mathbb{R}$, and in this case

   $$
   \int_0^\infty g(y)\,dy=\int_{-\infty}^\infty e^xg(e^x)\,dx .
   $$
:::

:::{prf:proof}
Apply {prf:ref}`thm-monotone-substitution`(2) to the functions $x\mapsto x^p$ and $x\mapsto cx$ on $(0,\infty)$ and to the function
$x\mapsto e^x$ on $\mathbb{R}$. They are monotone bijections onto $(0,\infty)$, and their derivatives are $px^{p-1}$, $c$, and $e^x$ by
{prf:ref}`prop-exponential-logarithm-powers`.
:::

With $g(y)=\frac1yh(\log y)$ item (3) becomes $\int_{-\infty}^\infty h(x)\,dx=\int_0^\infty\frac{h(\log y)}y\,dy$ for integrable functions
$h$ on $\mathbb{R}$.

(sec-imp-criteria)=
## Criteria for convergence

:::{prf:theorem} Comparison with integrable functions
:label: thm-comparison-with-integrable-functions

1. Let $X$ be a topological space with a $\sigma$-finite measure $\mu$ on a $\sigma$-algebra that contains the open sets and the
   compact sets. Let $f\colon X\to E$ be strongly measurable, and integrable on every compact set. Suppose that there are a compact set $K$
   and an integrable function $g\colon X\setminus K\to[0,\infty)$ with $\|f(x)\|\leq g(x)$ for all $x\in X\setminus K$. Then $f$ is
   integrable.
1. Let $a$ and $C$ be real numbers, and let $f\colon[a,\infty)\to E$ be integrable on $[a,t]$ for every $t>a$. If there is $s>1$ with
   $\|f(x)\|\leq Cx^{-s}$ for all large $x$, or if there is $r>0$ with $\|f(x)\|\leq Ce^{-rx}$ for all large $x$, then $f$ is integrable on
   $[a,\infty)$.
1. Let $f$ be as in (2), and let $\gamma$ be a real number with $\|f(x)\|\leq Ce^{\gamma x}$ for all large $x$. Then
   $x\mapsto e^{-rx}f(x)$ is integrable on $[a,\infty)$ for every $r>\gamma$.
1. Let $b>0$, and let $f\colon(0,b]\to E$ be integrable on $[t,b]$ for every $t\in(0,b)$. If there are $C\geq0$ and $s<1$ with
   $\|f(x)\|\leq Cx^{-s}$ for all small $x>0$, then $f$ is integrable on $(0,b]$.
:::

:::{prf:proof}
(1) We have $\int_X\|f\|\,d\mu\leq\int_K\|f\|\,d\mu+\int_{X\setminus K}g\,d\mu<\infty$. Now use
{prf:ref}`thm-bochner-integrability`(2).

(2) Let $c>0$. The functions $x\mapsto-\frac1{s-1}x^{1-s}$ and $x\mapsto-\frac1re^{-rx}$ are bounded on $(c,\infty)$, and they have the
nonnegative derivatives $x^{-s}$ and $e^{-rx}$. So these derivatives are integrable on $(c,\infty)$ by
{prf:ref}`thm-fundamental-theorem-for-improper-integrals`(2). If the bound for $\|f(x)\|$ holds for $x>c$, then the numbers
$\int_a^t\|f(x)\|\,dx$ are bounded. So $f$ is integrable by {prf:ref}`thm-integrals-over-exhausting-sequences`(3).

(3) The norm of $e^{-rx}f(x)$ is at most $Ce^{-(r-\gamma)x}$ for large $x$, and (2) applies.

(4) The function $x\mapsto\frac1{1-s}x^{1-s}$ is bounded on $(0,b)$ and has the derivative $x^{-s}$. So $x^{-s}$ is integrable on $(0,b)$,
and the claim follows as in (2).
:::

The function $x^{-1}$ is not integrable near $\infty$ or near $0$, because $\log x$ is unbounded there. So the conditions $s>1$ and $s<1$
cannot be weakened (see also {prf:ref}`ex-locally-integrable-functions`). The next criterion applies to functions that are not
absolutely integrable.

:::{prf:theorem} Dirichlet's test for improper integrals
:label: thm-dirichlet-test-for-improper-integrals

Let $-\infty<a<b\leq\infty$. Let $\varphi\colon[a,b)\to[0,\infty)$ be a nonincreasing function with $\varphi(x)\to0$ as $x\to b$. Let
$g\colon[a,b)\to E$ be integrable on $[a,t]$ for every $t\in(a,b)$, and let $C\geq0$ be a number with $\big\|\int_a^tg(x)\,dx\big\|\leq C$
for all $t\in(a,b)$. Then the improper integral of $\varphi g$ over $(a,b)$ converges, and

$$
\Big\|\int_t^b\varphi(x)\,g(x)\,dx\Big\|\leq2C\varphi(t)\qquad\text{for all }t\in[a,b).
$$
:::

:::{prf:proof}
Let $a\leq t<t'<b$. By {prf:ref}`thm-second-mean-value-theorem-for-integrals`(2) there is $\xi\in[t,t']$ with

$$
\Big\|\int_t^{t'}\varphi(x)\,g(x)\,dx\Big\|\leq\varphi(t)\,\Big\|\int_t^\xi g(x)\,dx\Big\|\leq2C\varphi(t),
$$

because $\int_t^\xi g(x)\,dx$ is the difference of two integrals that begin at $a$. Since $\varphi(t)\to0$ as $t\to b$, the improper
integral converges by {prf:ref}`prop-absolutely-convergent-improper-integrals`(1). The estimate follows for $t'\to b$.
:::

:::{prf:theorem} Integral of $\frac{\sin x}x$
:label: thm-integral-of-sine-over-x

The function $x\mapsto\frac{\sin x}x$ is not integrable on $(0,\infty)$, but its improper integral converges, and

$$
\int_0^\infty\frac{\sin x}x\,dx=\frac\pi2 .
$$
:::

:::{prf:proof}
For $k\geq1$ the integral of $\frac{|\sin x|}x$ from $(k-1)\pi$ to $k\pi$ is at least $\frac1{k\pi}\int_0^\pi\sin x\,dx=\frac2{k\pi}$. The
sum of these numbers is infinite. So the function is not integrable.

For $\alpha\geq0$ and $R>0$ let

$$
I_R(\alpha)=\int_0^Re^{-\alpha x}\frac{\sin x}x\,dx\qquad\text{and}\qquad I(\alpha)=\int_0^\infty e^{-\alpha x}\frac{\sin x}x\,dx .
$$

The function $x\mapsto\frac1xe^{-\alpha x}$ is nonincreasing on $[R,\infty)$ and converges to $0$, and the integrals of $\sin x$ from $R$
to $t$ lie in $[-2,2]$. So {prf:ref}`thm-dirichlet-test-for-improper-integrals` shows that the improper integral $I(\alpha)$ converges,
and that $|I(\alpha)-I_R(\alpha)|\leq\frac4R$ for all $\alpha\geq0$. Since $\big|\frac{\sin x}x\big|\leq1$, the function $I_R$ is
continuous on $[0,\infty)$ by {prf:ref}`thm-integrals-with-parameter`(1). So $I$ is a uniform limit of continuous functions, and it is
continuous on $[0,\infty)$.

Let $\alpha>0$. Then the function under the integral is integrable by {prf:ref}`thm-comparison-with-integrable-functions`(2), and
$|I(\alpha)|\leq\int_0^\infty e^{-\alpha x}\,dx=\frac1\alpha$. By {prf:ref}`thm-integrals-with-parameter`(2), with the bound
$e^{-\delta x}$ on the interval $(\delta,\infty)$ for $\delta>0$, the function $I$ is differentiable on $(0,\infty)$, and

$$
I'(\alpha)=-\int_0^\infty e^{-\alpha x}\sin x\,dx=-\frac1{1+\alpha^2} .
$$

For the last equation note that $-\frac1{1+\alpha^2}e^{-\alpha x}(\alpha\sin x+\cos x)$ is a function of $x$ with the derivative
$e^{-\alpha x}\sin x$. Since $I(\alpha)\to0$ as $\alpha\to\infty$ and $I(\alpha)\to I(0)$ as $\alpha\to0$, we obtain

$$
I(0)=-\int_0^\infty I'(\alpha)\,d\alpha=\int_0^\infty\frac{d\alpha}{1+\alpha^2}=\int_0^{\pi/2}dx=\frac\pi2
$$

from {prf:ref}`thm-fundamental-theorem-for-improper-integrals`(1) and from {prf:ref}`thm-substitution-in-improper-integrals` for the
function $\varphi(x)=\frac{\sin x}{\cos x}$ on $(0,\frac\pi2)$. Its derivative is $1+\varphi(x)^2$, and its limits are $0$ and $\infty$.
:::

% history
Cauchy extended the integral in the lectures of 1823. For a function that is not finite and continuous between the limits, and for
infinite limits, the integral is defined there as the limit of the integrals between $\xi_0$ and $\xi$ as $\xi_0$ and $\xi$ converge to
the two end points (Twenty-fourth lesson, pp. 93–94 of {cite}`Cauchy1823`). According to Whittaker and Watson, the idea of infinite integrals
seems to go back to Maclaurin in 1742, Stokes distinguished absolutely convergent integrals from the others in 1847, and Dirichlet gave a
definition of this distinction in 1854 and 1858 (p. 77 of {cite}`WhittakerWatson1920`).

Bonnet derived the value $\frac\pi2$ for the integral of $\frac{\sin x}x$ in 1849 from the integrals with the factor $e^{-\alpha x}$, as
an application of the second mean value theorem, which justifies the limit $\alpha\to0$ (pp. 250–251 of {cite}`Bonnet1849`). Bonnet remarked
that this result was not always proved with sufficient rigour. The proof on this page follows this idea. In 1853 Chartier proved the test
that is now often named after Dirichlet, as a consequence of the inequality of Bonnet (Corollary II, p. 203 of {cite}`Chartier1853`). Whittaker
and Watson call it Chartier's test (p. 72 of {cite}`WhittakerWatson1920`).

Rudin's textbook introduces the two kinds of improper integrals of real functions, and their integration by parts, in exercises
(Exercises 6.7–6.9 of {cite}`Rudin1976`).

The text follows Mathlib in {prf:ref}`thm-integrals-over-exhausting-sequences` and in the rules of calculus, and
{cite:p}`WhittakerWatson1920` in the criteria for convergence.

% formalisation-note

The formalisation links on this page point to Mathlib: to `MeasureTheory.Integral.IntegralEqImproper` (by Anatole Dedecker and
Bhavik Mehta), `MeasureTheory.Integral.Asymptotics` (by Lawrence Wu), and `MeasureTheory.Integral.ExpDecay` (by David
Loeffler).
