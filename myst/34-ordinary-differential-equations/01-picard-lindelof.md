(sec-picard-lindelof)=
# The Picard–Lindelöf theorem

An integral curve of a time-dependent vector field is a curve whose velocity at each time is the value of the field at that time and at that point of the curve. For the constant field with value $v$, the straight line $t\mapsto x+(t-t_0)v$ is an integral curve through $x$ at time $t_0$.

The Picard–Lindelöf theorem produces a local integral curve when the field is Lipschitz continuous in the state, continuous in time, and bounded, on a closed ball in a real Banach space ({prf:ref}`thm-picard-lindelof`). Under a Lipschitz condition in the state alone, two integral curves with the same value at the left endpoint of a compact interval agree on that interval ({prf:ref}`thm-ode-uniqueness`). The local solution depends in a Lipschitz way on its initial value ({prf:ref}`thm-picard-flow-lipschitz`). A time-independent field that is continuously differentiable near a point satisfies the hypotheses, and therefore has a local integral curve on an open interval ({prf:ref}`cor-picard-cont-diff`).

The real exponential of this page is the exponential of {prf:ref}`def-banach-exponential` in the Banach algebra $\mathbb{R}$. Its addition formula and its derivative are cases of {prf:ref}`thm-exponential-sum` and {prf:ref}`thm-exponential-derivative`; they are proved here from the series, without Banach algebras.

This page contains the following statements.

* {prf:ref}`def-integral-curve`: integral curves, globally, on a set, and at a time.
* {prf:ref}`def-real-exponential` and {prf:ref}`prop-real-exponential`: the real exponential.
* {prf:ref}`lem-right-derivative-sign`: a continuous function whose upper right derivative is nonpositive does not exceed its initial value.
* {prf:ref}`lem-continuous-curves`: the supremum metric on continuous curves, and their integrals.
* {prf:ref}`thm-picard-lindelof`: the Picard–Lindelöf theorem.
* {prf:ref}`thm-ode-uniqueness`: uniqueness for a Lipschitz field.
* {prf:ref}`thm-picard-flow-lipschitz`: Lipschitz dependence on the initial value.
* {prf:ref}`cor-picard-cont-diff`: the continuously differentiable time-independent case.

:::{prf:definition} Integral curves
:label: def-integral-curve

Let $E$ be a normed space over $\mathbb{R}$, let $v\colon\mathbb{R}\times E\to E$, and let $\gamma\colon\mathbb{R}\to E$.

1. The curve $\gamma$ is differentiable at $t\in\mathbb{R}$, with derivative $\gamma'(t)\in E$, when
$$
\lim_{h\to0,\,h\neq0}\frac{\gamma(t+h)-\gamma(t)}{h}=\gamma'(t).
$$
For $s\subseteq\mathbb{R}$ and $t\in s$, the curve has derivative $w\in E$ within $s$ at $t$ when the same limit, restricted to those $h\neq0$ for which $t+h\in s$, equals $w$. If $t$ is not a limit point of $s$, every $w\in E$ is a derivative of $\gamma$ within $s$ at $t$. Only the values of $\gamma$ on $s$ enter, so the same definition applies to a map from $s$ to $E$.

1. The curve $\gamma$ is an *integral curve* of $v$ when, for every $t\in\mathbb{R}$, it is differentiable at $t$ and $\gamma'(t)=v(t,\gamma(t))$.
1. The curve $\gamma$ is an integral curve of $v$ on $s$ when, for every $t\in s$, it has derivative $v(t,\gamma(t))$ within $s$ at $t$.
1. The curve $\gamma$ is an integral curve of $v$ at $t_0$ when there is an open interval about $t_0$ on which $\gamma$ is an integral curve of $v$.
:::

:::{prf:definition} Real exponential
:label: def-real-exponential

For $x\in\mathbb{R}$ and $n\in\mathbb{N}$, write $n!$ for the product of the integers from $1$ to $n$, with $0!=1$, and $x^0=1$. The *real exponential* $\exp(x)$ is the sum of the series $\sum_{n=0}^\infty x^n/n!$.
:::

:::{prf:proposition} The real exponential
:label: prop-real-exponential

The series defining $\exp(x)$ converges for every $x\in\mathbb{R}$. For every real number $c$, the quotient $c^n/n!$ tends to $0$ as $n$ tends to infinity. The sum satisfies $\exp(0)=1$, $\exp(x+y)=\exp(x)\exp(y)$, and $\exp(x)>0$. It is differentiable, and its derivative at $x$ is $\exp(x)$.
:::

:::{prf:proof}
The space $\mathbb{R}$, as $\mathbb{R}^1$, is complete ({prf:ref}`ex-complete-metric-spaces`(1)). Let $c$ be a real number. If $c=0$, every term of $\sum c^n/n!$ after the first is $0$. If $c\neq0$, the absolute value of the ratio of successive terms is $|c|/(n+1)$, which is at most $1/2$ for all large $n$. From that index the remainder is dominated by a geometric series of ratio $1/2$, so the partial sums form a Cauchy sequence and the series converges absolutely. In particular $c^n/n!$ tends to $0$.

The constant term is $1$. By induction on $n$, $(x+y)^n=\sum_{k=0}^n\frac{n!}{k!(n-k)!}x^ky^{n-k}$. The case $n=0$ is $1=1$. If the formula holds for $n$, multiply by $x+y$ and collect the coefficient of $x^ky^{n+1-k}$. It is the sum of the two contributions $\frac{n!}{(k-1)!(n+1-k)!}$ and $\frac{n!}{k!(n-k)!}$, a term that contains the factorial of a negative number being zero, and
$$
\frac{n!}{k!(n-k)!}+\frac{n!}{(k-1)!(n+1-k)!}=\frac{(n+1)!}{k!(n+1-k)!}.
$$
Dividing the expansion by $n!$ gives
$$
\frac{(x+y)^n}{n!}=\sum_{k=0}^n\frac{x^k}{k!}\,\frac{y^{n-k}}{(n-k)!}.
$$
The right-hand side is the general term of the Cauchy product of the two series. If $s_N$ and $t_N$ are the partial sums of the series for $\exp(x)$ and $\exp(y)$, the product $s_Nt_N$ differs from the partial sum of index $N$ of the Cauchy product by the terms $x^k y^\ell/(k!\ell!)$ with $k,\ell\le N$ and $k+\ell>N$. The sum of their absolute values is at most the tail of the absolutely convergent series of the products $|x|^k|y|^\ell/(k!\ell!)$, which tends to $0$ as $N$ tends to infinity. Thus $\exp(x)\exp(y)=\exp(x+y)$. In particular $\exp(x)\exp(-x)=\exp(0)=1$, so $\exp(x)\neq0$. For $x>0$ every term is nonnegative and the constant term is $1$, so $\exp(x)\ge1$. For $x<0$ one has $\exp(x)=1/\exp(-x)>0$.

For $h\neq0$,
$$
\frac{\exp(h)-1}{h}=1+\sum_{n=2}^\infty\frac{h^{n-1}}{n!}.
$$
If $|h|\le1$, the absolute value of the sum is at most $|h|\sum_{n=2}^\infty 1/(n-1)!=|h|\sum_{m=1}^\infty 1/m!=|h|(\exp(1)-1)$. So the quotient tends to $1$ as $h\to0$. Therefore
$$
\frac{\exp(x+h)-\exp(x)}{h}=\exp(x)\,\frac{\exp(h)-1}{h}
$$
tends to $\exp(x)$.
:::

:::{prf:lemma} Sign of an upper right derivative
:label: lem-right-derivative-sign

Let $a\le b$, and let $\varphi\colon[a,b]\to\mathbb{R}$ be continuous. Suppose that for every $t\in[a,b)$,
$$
\limsup_{h\downarrow0}\frac{\varphi(t+h)-\varphi(t)}{h}\le0.
$$
Then $\varphi(t)\le\varphi(a)$ for every $t\in[a,b]$.
:::

:::{prf:proof}
Let $\eta>0$ and $\psi(t)=\varphi(t)-\varphi(a)-\eta(t-a)$. The upper right derivative of $\psi$ is at most $-\eta$. Suppose $\psi(t_1)>0$ for some $t_1$. Let $t_0$ be the supremum of the set of $t\in[a,t_1]$ with $\psi(t)\le0$. Continuity gives $\psi(t_0)=0$ and $t_0<t_1$, and $\psi$ is positive on $(t_0,t_1]$. The right difference quotients of $\psi$ at $t_0$ are then positive, so their upper limit is at least $0$, which is absurd. Thus $\psi\le0$ on $[a,b]$. Letting $\eta$ tend to $0$ gives the claim.
:::

:::{prf:lemma} Continuous curves and their integrals
:label: lem-continuous-curves

Let $E$ be a Banach space over $\mathbb{R}$, and let $I\subseteq\mathbb{R}$ be a nonempty compact interval, which may consist of one point.

1. The set $C(I,E)$ of continuous maps from $I$ to $E$, with the distance $d(\alpha,\beta)=\sup_{t\in I}\|\alpha(t)-\beta(t)\|$, is a complete metric space.
1. Let $g\in C(I,E)$ and $p,q\in I$. There is a vector $\int_p^q g\in E$, linear in $g$, such that $\int_p^p g=0$, $\int_q^p g=-\int_p^q g$, and $\int_p^r g+\int_r^q g=\int_p^q g$ whenever $r\in I$. If $C\ge0$ and $\|g(t)\|\le C$ for every $t$ between $p$ and $q$, then $\bigl\|\int_p^q g\bigr\|\le C\,|q-p|$. If $p\le q$ and $\rho\colon I\to\mathbb{R}$ is continuous with $\|g(t)\|\le\rho(t)$ for every $t\in I$, then $\bigl\|\int_p^q g\bigr\|\le\int_p^q\rho$. If $t_0\in I$ and $F(t)=\int_{t_0}^t g$, then $F$ has derivative $g(t)$ within $I$ at every $t\in I$.
:::

:::{prf:proof}
(1) The interval $I$ is a closed bounded subset of $\mathbb{R}^1$, so it is compact ({prf:ref}`thm-heine-borel`(3)) and nonempty. The distance is finite: $t\mapsto\|\alpha(t)-\beta(t)\|$ is continuous, and a continuous real function on a nonempty compact set attains its maximum ({prf:ref}`thm-extreme-values`). It is a metric because the norm separates points and the triangle inequality holds for the supremum. Let $(\alpha_n)$ be a Cauchy sequence. For each $t$ the sequence $(\alpha_n(t))$ is Cauchy in the Banach space $E$, so it converges to a vector $\alpha(t)$. If $n$ and $m$ are large, then $\|\alpha_n(t)-\alpha_m(t)\|\le d(\alpha_n,\alpha_m)$ for every $t$. Letting $m$ tend to infinity shows that the convergence is uniform. The uniform limit is continuous: given $\varepsilon>0$, choose $n$ with $d(\alpha_n,\alpha)<\varepsilon/3$; then $\|\alpha(t)-\alpha(s)\|\le 2d(\alpha_n,\alpha)+\|\alpha_n(t)-\alpha_n(s)\|$, and the last term is small for $s$ close to $t$. Thus $\alpha\in C(I,E)$ and $\alpha_n\to\alpha$.

(2) The interval $I$ is a closed bounded subset of $\mathbb{R}^1$, so it is compact ({prf:ref}`thm-heine-borel`(3)). Thus $g$ is uniformly continuous ({prf:ref}`thm-heine-cantor`(1)) and $g(I)$ is compact ({prf:ref}`prop-compact-sets`(3)), hence bounded ({prf:ref}`prop-bounded-sets`(4)). Let $\omega(\delta)$ be the supremum of $\|g(s)-g(s')\|$ over pairs in $I$ with $|s-s'|\le\delta$. Then $\omega(\delta)\to0$ as $\delta\to0$.

Suppose $p\le q$. A tagged partition of $[p,q]$ of mesh less than $\delta$ is a division $p=s_0<\cdots<s_n=q$ with $s_j-s_{j-1}<\delta$ and a choice of tags $s_j^*\in[s_{j-1},s_j]$. Its Riemann sum is $\sum_j g(s_j^*)(s_j-s_{j-1})$. Any two such sums differ by at most $2(q-p)\omega(\delta)$. Indeed, take a common refinement of the two divisions, with any tags. Each interval of either division is a union of intervals of the refinement, and $g$ varies by at most $\omega(\delta)$ on it; so each of the two sums differs by at most $(q-p)\omega(\delta)$ from the sum on the refinement. A sequence of Riemann sums with mesh tending to $0$ is therefore a Cauchy sequence in $E$, and it converges. Every Riemann sum of sufficiently small mesh is close to this limit, so the limit does not depend on the sequence. Call it $\int_p^q g$. Linearity is inherited from the sums, and the integral of the constant function with value $w$ is $(q-p)w$, because every Riemann sum has this value. If $\|g(t)\|\le C$ for every $t\in[p,q]$, the norm of every Riemann sum is at most $C(q-p)$, and the bound passes to the limit. If $\|g\|\le\rho$, the norm of a Riemann sum of $g$ is at most the corresponding Riemann sum of $\rho$, and the inequality passes to the limit; the integral of $\rho$ exists because $\mathbb{R}$ is a Banach space. For $q<p$ set $\int_p^q g=-\int_q^p g$. If $p\le r\le q$, a Riemann sum from $p$ to $r$ and one from $r$ to $q$ add up to a Riemann sum from $p$ to $q$, one of whose division points is $r$; passing to the limit gives $\int_p^r g+\int_r^q g=\int_p^q g$. The other orders of $p$, $r$, and $q$ follow from this identity and the sign convention, and $\int_p^p g=0$.

For the derivative, take $t\in I$ and $h\neq0$ with $t+h\in I$. Then $F(t+h)-F(t)=\int_t^{t+h} g$, and the integral of the constant $g(t)$ from $t$ to $t+h$ is $h\,g(t)$, so
$$
\frac{F(t+h)-F(t)}{h}-g(t)=\frac1h\int_t^{t+h}\bigl(g-g(t)\bigr),
$$
where $g(t)$ denotes the constant function. Since $\|g(\tau)-g(t)\|\le\omega(|h|)$ for every $\tau$ between $t$ and $t+h$, the norm of the right-hand side is at most $\omega(|h|)$, which tends to $0$ with $h$.
:::

:::{prf:theorem} Picard–Lindelöf theorem
:label: thm-picard-lindelof

Let $E$ be a Banach space over $\mathbb{R}$. Let $t_{\min}\le t_{\max}$, let $t_0\in[t_{\min},t_{\max}]$, let $x_0\in E$, and let $a,r,L,K\ge0$. Let $f\colon\mathbb{R}\times E\to E$ satisfy the following four conditions.

1. For every $t\in[t_{\min},t_{\max}]$, the map $x\mapsto f(t,x)$ is $K$-Lipschitz on the closed ball of radius $a$ about $x_0$.
1. For every $x$ in that closed ball, the map $t\mapsto f(t,x)$ is continuous on $[t_{\min},t_{\max}]$.
1. $\|f(t,x)\|\le L$ whenever $t\in[t_{\min},t_{\max}]$ and $x$ lies in that closed ball.
1. $L\cdot\max(t_{\max}-t_0,\,t_0-t_{\min})\le a-r$.
Then for every $x$ with $\|x-x_0\|\le r$ there is a map $\alpha\colon\mathbb{R}\to E$ with $\alpha(t_0)=x$ which is an integral curve of $(t,y)\mapsto f(t,y)$ on $[t_{\min},t_{\max}]$.
:::

:::{prf:proof}
Let $I=[t_{\min},t_{\max}]$ and $M=\max(t_{\max}-t_0,t_0-t_{\min})$, and write $B$ for the closed ball of radius $a$ about $x_0$. Condition (4) forces $a\ge r$, since $LM\ge0$. Fix $x$ with $\|x-x_0\|\le r$, and let $X$ be the set of $\alpha\in C(I,E)$ with $\alpha(I)\subseteq B$ and $\alpha(t_0)=x$. A uniform limit of such curves is continuous, takes values in the closed set $B$, and has value $x$ at $t_0$, so $X$ is closed in the complete space $C(I,E)$ ({prf:ref}`lem-continuous-curves`(1)). It is therefore complete ({prf:ref}`prop-complete-subspaces`(1)). The constant curve at $x$ lies in $X$, because $r\le a$.

The composition $t\mapsto f(t,\alpha(t))$ is continuous for every $\alpha\in X$. Indeed, if $s,t\in I$ and $y=\alpha(s)$, then for $z=\alpha(t)$
$$
\|f(t,z)-f(s,y)\|\le K\|z-y\|+\|f(t,y)-f(s,y)\|,
$$
and the second term tends to $0$ as $t\to s$ by (2), while $\alpha$ is continuous. Define
$$
(T\alpha)(t)=x+\int_{t_0}^t f\bigl(\tau,\alpha(\tau)\bigr)\,d\tau.
$$
By (3) and {prf:ref}`lem-continuous-curves`(2), $\|(T\alpha)(t)-x\|\le L|t-t_0|\le LM\le a-r$, so $(T\alpha)(t)$ lies in $B$. In the same way $\|(T\alpha)(t)-(T\alpha)(s)\|\le L|t-s|$ for $s,t\in I$, so $T\alpha$ is continuous. Also $(T\alpha)(t_0)=x$. Thus $T$ maps $X$ into itself.

Let $d(\alpha,\beta)$ be the supremum distance on $X$. For $\alpha,\beta\in X$, $n\in\mathbb{N}$, and $t\in I$,

$$
\bigl\|(T^n\alpha)(t)-(T^n\beta)(t)\bigr\|\le\frac{\bigl(K\,|t-t_0|\bigr)^n}{n!}\,d(\alpha,\beta).
$$ (eq-picard-iterate)
The case $n=0$ is the definition of $d$. Suppose the estimate holds for some $n$, and write $\gamma=T^n\alpha$ and $\delta=T^n\beta$. Condition (1) gives
$$
\bigl\|f\bigl(\tau,\gamma(\tau)\bigr)-f\bigl(\tau,\delta(\tau)\bigr)\bigr\|\le K\frac{\bigl(K\,|\tau-t_0|\bigr)^n}{n!}\,d(\alpha,\beta).
$$
The map $u\mapsto(u-t_0)^m$ has derivative $m(u-t_0)^{m-1}$ for every integer $m\ge1$. For $m=1$ the difference quotient is $1$. If the derivative of $u\mapsto(u-t_0)^m$ is $m(u-t_0)^{m-1}$, then
$$
\frac{(u+h-t_0)^{m+1}-(u-t_0)^{m+1}}{h}=(u+h-t_0)\frac{(u+h-t_0)^m-(u-t_0)^m}{h}+(u-t_0)^m
$$
tends to $(u-t_0)\cdot m(u-t_0)^{m-1}+(u-t_0)^m=(m+1)(u-t_0)^m$. By induction the derivative formula holds for every $m\ge1$. Consequently $p(u)=(u-t_0)^{n+1}/(n+1)$ has derivative $(u-t_0)^n$.

If $t\ge t_0$, {prf:ref}`lem-continuous-curves`(2) yields
$$
\bigl\|(T\gamma)(t)-(T\delta)(t)\bigr\|\le\int_{t_0}^t K^{n+1}\frac{|\tau-t_0|^n}{n!}\,d(\alpha,\beta)\,d\tau.
$$
Let $F(u)=\int_{t_0}^u(\tau-t_0)^n\,d\tau$ on $[t_0,t_{\max}]$, and let $H=p-F$. Then $H(t_0)=0$. The derivative of $F$ within $[t_0,t_{\max}]$ is $(u-t_0)^n$, so the right derivative of $H$ is $0$ on $[t_0,t_{\max})$. {prf:ref}`lem-right-derivative-sign`, applied to $H$ and to $-H$, gives $H=0$. The integral is therefore $(t-t_0)^{n+1}/(n+1)$, and the right-hand side equals $\bigl(K(t-t_0)\bigr)^{n+1}/(n+1)!$ times $d(\alpha,\beta)$.

If $t<t_0$, the norm of the integral from $t_0$ to $t$ equals the norm of the integral from $t$ to $t_0$. Since $(t_0-u)^{n+1}=(-1)^{n+1}(u-t_0)^{n+1}$, the power rule gives that $u\mapsto(t_0-u)^{n+1}$ has derivative $(n+1)(-1)^{n+1}(u-t_0)^n=-(n+1)(t_0-u)^n$. Thus $q(u)=(t_0-u)^{n+1}/(n+1)$ has derivative $-(t_0-u)^n$. By {prf:ref}`lem-continuous-curves`(2), the map $u\mapsto\int_{t_0}^u(t_0-\tau)^n\,d\tau$ has derivative $(t_0-u)^n$ within $[t_{\min},t_0]$. The same clause gives $\int_u^{t_0}=-\int_{t_0}^u$, so $u\mapsto\int_u^{t_0}(t_0-\tau)^n\,d\tau$ has derivative $-(t_0-u)^n$, the same derivative as $q$. Let $H$ be $q$ minus this integral. Then $H$ has right derivative $0$ at every point of $[t_{\min},t_0)$, and $H(t_0)=0$. {prf:ref}`lem-right-derivative-sign`, applied to $H$ and to $-H$ on the interval $[t_{\min},t_0]$, shows that $H$ is constant. The value at $t_0$ forces the constant to be $0$. Hence
$$
\int_t^{t_0}(t_0-\tau)^n\,d\tau=\frac{(t_0-t)^{n+1}}{n+1},
$$
and the norm of $(T\gamma)(t)-(T\delta)(t)$ is at most $\bigl(K(t_0-t)\bigr)^{n+1}/(n+1)!$ times $d(\alpha,\beta)$. This is the inductive step.

In particular $d(T^n\alpha,T^n\beta)\le\bigl((KM)^n/n!\bigr)\,d(\alpha,\beta)$, because $|t-t_0|\le M$. By {prf:ref}`prop-real-exponential` the sequence $c^n/n!$ tends to $0$ for $c=KM$. Choose $m\ge1$ with $c^m/m!<1$. Then $T^m$ is a contraction of the nonempty complete space $X$ ({prf:ref}`def-contracting-map`). By {prf:ref}`cor-contracting-iterate` the map $T$ has a fixed point $\alpha\in X$. {prf:ref}`lem-continuous-curves`(2) says that this fixed point has derivative $f(t,\alpha(t))$ within $I$ at every $t\in I$, and $\alpha(t_0)=x$. Extend $\alpha$ to $\mathbb{R}$ by the constant value $\alpha(t_{\min})$ to the left of $I$ and $\alpha(t_{\max})$ to the right. The values outside $I$ do not enter the difference quotients within $I$.
:::

:::{prf:theorem} Uniqueness for a Lipschitz field
:label: thm-ode-uniqueness

Let $E$ be a normed space over $\mathbb{R}$, let $K\ge0$, and let $v\colon\mathbb{R}\times E\to E$ be such that, for every $t\in\mathbb{R}$, the map $x\mapsto v(t,x)$ is $K$-Lipschitz on $E$. Let $a\le b$, and let $f,g\colon[a,b]\to E$ be continuous. Suppose that for every $t\in[a,b)$ the right derivatives
$$
\lim_{h\downarrow0}\frac{f(t+h)-f(t)}{h}=v\bigl(t,f(t)\bigr),\qquad\lim_{h\downarrow0}\frac{g(t+h)-g(t)}{h}=v\bigl(t,g(t)\bigr)
$$
exist, and that $f(a)=g(a)$. Then $f(t)=g(t)$ for every $t\in[a,b]$.
:::

:::{prf:proof}
Let $u(t)=\|f(t)-g(t)\|$. Then $u$ is continuous and $u(a)=0$. For $t\in[a,b)$ and $h>0$ small enough that $t+h\le b$,
$$
\frac{u(t+h)-u(t)}{h}\le\left\|\frac{(f-g)(t+h)-(f-g)(t)}{h}\right\|.
$$
The right-hand side tends to $\|v(t,f(t))-v(t,g(t))\|$, which is at most $K\,u(t)$. So the upper right derivative of $u$ is at most $K\,u$.

Let $\varphi(t)=\exp(-K(t-a))\,u(t)$. For $h>0$,
$$
\begin{aligned}
\frac{\varphi(t+h)-\varphi(t)}{h}&=\exp(-K(t-a))\Biggl(u(t)\,\frac{\exp(-Kh)-1}{h}\\
&\qquad+\exp(-Kh)\,\frac{u(t+h)-u(t)}{h}\Biggr).
\end{aligned}
$$
The first quotient tends to $-K$. Indeed, the derivative of $\exp$ at $0$ is $1$, so $(\exp(\theta)-1)/\theta$ tends to $1$ as $\theta\to0$. If $K\neq0$,
$$
\frac{\exp(-Kh)-1}{h}=-K\cdot\frac{\exp(-Kh)-1}{-Kh},
$$
which tends to $-K$; if $K=0$ the quotient is $0$. The second quotient is at most the norm of the difference quotient of $f-g$, and that norm tends to a limit at most $K\,u(t)$. Its product with $\exp(-Kh)$, which is positive and tends to $1$, therefore has upper limit at most $K\,u(t)$. The upper right derivative of $\varphi$ is therefore at most
$$
\exp(-K(t-a))\bigl(-K\,u(t)+K\,u(t)\bigr)=0.
$$
{prf:ref}`lem-right-derivative-sign` gives $\varphi(t)\le\varphi(a)=0$. Since $\exp$ is positive and $u$ is nonnegative, $u(t)=0$.
:::

:::{prf:theorem} Lipschitz dependence on the initial value
:label: thm-picard-flow-lipschitz

Let $E$, $f$, $t_{\min}$, $t_{\max}$, $t_0$, $x_0$, $a$, $r$, $L$, and $K$ be as in {prf:ref}`thm-picard-lindelof`. There is a map $\alpha$ which assigns to every point $x$ of the closed ball of radius $r$ about $x_0$ a curve $\alpha_x\colon\mathbb{R}\to E$ with $\alpha_x(t_0)=x$, such that $\alpha_x$ is an integral curve of $(t,y)\mapsto f(t,y)$ on $[t_{\min},t_{\max}]$, and there is a constant $L'\ge0$ for which
$$
\|\alpha_x(t)-\alpha_y(t)\|\le L'\,\|x-y\|
$$
whenever $t\in[t_{\min},t_{\max}]$ and $x,y$ lie in that closed ball.
:::

:::{prf:proof}
Keep the notation of the proof of {prf:ref}`thm-picard-lindelof`, and let $Y$ be the set of curves in $C(I,E)$ with values in $B$ and with value at $t_0$ in the closed ball of radius $r$ about $x_0$. A uniform limit of such curves has the same properties, so $Y$ is closed in $C(I,E)$ and therefore complete, and it contains the constant curve at $x_0$. For each $x$ in the closed ball of radius $r$, the operator
$$
(T_x\beta)(t)=x+\int_{t_0}^t f\bigl(\tau,\beta(\tau)\bigr)\,d\tau
$$
maps $Y$ into itself: the estimate $\|(T_x\beta)(t)-x\|\le L|t-t_0|\le a-r$ of the previous proof places the values in $B$, the curve $T_x\beta$ is continuous as before, and the value at $t_0$ is $x$. The computation leading to {eq}`eq-picard-iterate` uses only that the two curves take values in $B$, not their values at $t_0$, so it applies to every pair of curves in $Y$. It gives
$$
\bigl\|(T_x^n\beta)(t)-(T_x^n\gamma)(t)\bigr\|\le\frac{\bigl(K\,|t-t_0|\bigr)^n}{n!}\,d(\beta,\gamma),
$$
and therefore $d(T_x^n\beta,T_x^n\gamma)\le(c^n/n!)\,d(\beta,\gamma)$, with $c=KM$ independent of $x$. By {prf:ref}`prop-real-exponential`, choose $m\ge1$ with $C=c^m/m!<1$. Then each $T_x^m$ is a contraction of $Y$. Let $\alpha_x$ be the fixed point of $T_x$ given by {prf:ref}`cor-contracting-iterate`, extended outside $I$ by constants as before. It is the integral curve required for this initial value.

It remains to compare $\alpha_x$ and $\alpha_y$. For every $\beta\in Y$, the integrals cancel and $d(T_x\beta,T_y\beta)=\|x-y\|$. Write $S_x=T_x^m$. For $n\ge1$,
$$
d(\alpha_x,S_y^n(\alpha_x))\le\sum_{j=0}^{n-1}d\bigl(S_y^j(\alpha_x),S_y^{j+1}(\alpha_x)\bigr)\le\sum_{j=0}^{n-1}C^j\,d(\alpha_x,S_y(\alpha_x)),
$$
because $S_y$ is $C$-Lipschitz, and so its iterate $S_y^j$ is $C^j$-Lipschitz ({prf:ref}`prop-lipschitz-maps`(2)). Furthermore
$$
d(\alpha_x,T_y^m(\alpha_x))\le\sum_{i=0}^{m-1}d\bigl(T_y^i(\alpha_x),T_y^{i+1}(\alpha_x)\bigr)\le\sum_{i=0}^{m-1}\frac{c^i}{i!}\,d(\alpha_x,T_y(\alpha_x)),
$$
and $d(\alpha_x,T_y(\alpha_x))=d(T_x(\alpha_x),T_y(\alpha_x))=\|x-y\|$. The geometric sum is at most $1/(1-C)$. The iterates $S_y^n(\alpha_x)$ converge to the unique fixed point of the contraction $S_y$ ({prf:ref}`thm-banach-fixed-point`), which is $\alpha_y$. Passing to the limit,
$$
d(\alpha_x,\alpha_y)\le\Biggl(\sum_{i=0}^{m-1}\frac{c^i}{i!}\Biggr)\frac{1}{1-C}\,\|x-y\|.
$$
The constant on the right is finite and independent of $x$, $y$, and $t$. The distance of the values at any single time is at most the supremum distance.
:::

:::{prf:corollary} A continuously differentiable field
:label: cor-picard-cont-diff

Let $E$ be a Banach space over $\mathbb{R}$, let $x_0\in E$, and let $f\colon E\to E$. The map $f$ is *differentiable* at $x\in E$, with derivative $Df(x)\in B(E,E)$, when

$$
\lim_{h\to0,\,h\neq0}\frac{\|f(x+h)-f(x)-Df(x)(h)\|}{\|h\|}=0.
$$

Suppose that $f$ is differentiable at every point of an open neighbourhood of $x_0$, and that $x\mapsto Df(x)$ is continuous on that neighbourhood. Let $t_0\in\mathbb{R}$.

1. There exist $\varepsilon>0$ and $a,r,L,K\ge0$ with $r>0$ such that, for every $s\in\mathbb{R}$, the time-independent field $(t,y)\mapsto f(y)$ satisfies the four hypotheses of {prf:ref}`thm-picard-lindelof` on the interval $[s-\varepsilon,s+\varepsilon]$, with initial time $s$, with centre $x_0$, and with these constants $a$, $r$, $L$, and $K$.
1. There exist $\varepsilon>0$ and a map $\alpha\colon\mathbb{R}\to E$ with $\alpha(t_0)=x_0$ such that $\alpha$ is differentiable at every $t\in(t_0-\varepsilon,t_0+\varepsilon)$ and $\alpha'(t)=f(\alpha(t))$.
:::

:::{prf:proof}
Continuity of $Df$ at $x_0$ gives $\rho>0$ and $K=\|Df(x_0)\|+1$ such that the open ball of radius $\rho$ about $x_0$ lies in the neighbourhood and $\|Df\|\le K$ throughout that ball. Let $a=\rho/2$. If $y$ and $z$ lie in the closed ball of radius $a$, the segment between them lies in the open ball of radius $\rho$. Set $g(\theta)=f(y+\theta(z-y))$ for $\theta\in[0,1]$, and write $p_\theta=y+\theta(z-y)$. Then
$$
\frac{g(\theta+h)-g(\theta)}{h}=\frac{f(p_\theta+h(z-y))-f(p_\theta)-Df(p_\theta)\bigl(h(z-y)\bigr)}{h}+Df(p_\theta)(z-y).
$$
The norm of the first term on the right is $\|z-y\|$ times a quantity that tends to $0$ with $h$, by differentiability at $p_\theta$. So $g$ is differentiable and $g'(\theta)=Df(p_\theta)(z-y)$. If $v\neq0$, then $\|Df(p_\theta)(v)\|=\|v\|\,\bigl\|Df(p_\theta)(v/\|v\|)\bigr\|\le\|Df(p_\theta)\|\,\|v\|$, and the same bound holds for $v=0$. Thus $\|g'(\theta)\|\le K\|z-y\|$. The function $\varphi(\theta)=\|g(\theta)-g(0)\|-K\|z-y\|\,\theta$ has upper right derivative at most $0$: a difference quotient of the norm is at most the norm of the difference quotient of $g$, so its upper limit is at most $\|g'(\theta)\|\le K\|z-y\|$. {prf:ref}`lem-right-derivative-sign` gives $\|f(z)-f(y)\|\le K\|z-y\|$.

On the same closed ball, $\|f(y)\|\le K\|y-x_0\|+\|f(x_0)\|\le Ka+\|f(x_0)\|$. Let $L=Ka+\|f(x_0)\|+1$ and $r=a/2$, so $r>0$ and $a-r=a/2$. Let $\varepsilon=a/(2L)$. Then $L\varepsilon=a-r$. For every $s\in\mathbb{R}$ the field $(t,y)\mapsto f(y)$ is independent of $t$, hence continuous in $t$, it is $K$-Lipschitz and bounded by $L$ on the closed ball of radius $a$, and $L\cdot\max(\varepsilon,\varepsilon)=a-r$. This is (1).

Apply {prf:ref}`thm-picard-lindelof` at time $t_0$ with initial value $x_0$. The resulting curve has derivative $f(\alpha(t))$ within $[t_0-\varepsilon,t_0+\varepsilon]$ at every point of the interval. Every point of the open interval $(t_0-\varepsilon,t_0+\varepsilon)$ is interior to the closed interval, so the restricted limit is the two-sided derivative. This is (2).
:::

% history

In 1868 Lipschitz proved the existence and the uniqueness of the solution of a system of ordinary differential equations with a given
initial value, under the condition that now bears his name {cite:p}`Lipschitz1868`. He used the polygons of Euler, as
Moigno had done after Cauchy's lectures in a course of 1844, for a bounded and continuous derivative (Section 5 of {cite}`BufetovZavolokin2025`). In a second
paper, of 1876, Lipschitz assumed that the right-hand sides are continuous and bounded, and that their differences at two states at the
same time are at most sums of constant multiples of the differences of the coordinates, and obtained exactly one solution on an explicit interval
(pp. 150–151 of {cite}`Lipschitz1876`).

Picard gave another proof in 1890, by the successive approximations that he had developed for partial differential
equations (Chapter V, pp. 197–200 of {cite}`Picard1890`). For one equation, whose right-hand side is continuous on a rectangle
and satisfies the condition of Lipschitz with the constant $k$, the approximations converge at a distance from the initial
time that is less than $1/k$, and that is also bounded in terms of the rectangle and of the greatest value of the right-hand side.
In 1894 Lindelöf removed the restriction by $1/k$: he compared the successive differences with the terms of an
exponential series (pp. 121–123 of {cite}`Lindelof1894`). He treated systems, without derivatives of the right-hand sides, and
gave a separate proof of uniqueness (pp. 117–120 of {cite}`Lindelof1894`). The proof of {prf:ref}`thm-picard-lindelof`
contains an estimate of this kind.

Banach proved in the thesis of 1920, published in 1922, that a contraction of a complete normed space has a fixed point
(Chapter II, §2, Théorème 6, p. 160 of {cite}`Banach1922`). Caccioppoli stated the theorem in 1930 for complete metric spaces of functions
{cite:p}`Caccioppoli1930`, and applied it to ordinary differential equations (Section 5 of {cite}`BufetovZavolokin2025`). The proof given here applies the theorem for metric spaces,
in the form of {prf:ref}`cor-contracting-iterate`, to a set of curves with values in a Banach space, and the iterates of the map
on that set are the successive approximations.

The hypotheses of {prf:ref}`thm-picard-lindelof`, the uniqueness theorem for right derivatives, the Lipschitz
dependence on the initial value, and {prf:ref}`cor-picard-cont-diff` are stated as in Mathlib.

% formalisation-note

Integral curves and the theorems on them are formalised in Mathlib, in the folder `Analysis/ODE`: the definitions are in the file `Basic.lean`, by Winston Yin, the hypotheses of {prf:ref}`thm-picard-lindelof` and the first part of {prf:ref}`cor-picard-cont-diff` are in `PicardLindelof.lean`, by Yury Kudryashov and Winston Yin, and the theorems on existence, uniqueness, and dependence on the initial value are in `ExistUnique.lean`, by Winston Yin. Mathlib applies the contraction principle to a space of Lipschitz curves; the proof given here uses continuous curves. The real exponential and the integral of a continuous curve belong to other parts of Mathlib, where they are treated in greater generality, and {prf:ref}`prop-real-exponential`, {prf:ref}`lem-right-derivative-sign`, and {prf:ref}`lem-continuous-curves` are not linked to them here.
