(sec-log-lipschitz-vector-fields)=
# Log-Lipschitz vector fields

A log-Lipschitz vector field on a Banach space still has exactly one integral curve through every point, although its flow need not be
Lipschitz. The condition is that the values of the field at two points at a distance $r$ with $0<r\leq1$ differ by at most $Cr(1-\log r)$,
with a constant $C$. Let $t\geq0$. Two integral curves whose distance $r$ at some time is sufficiently small have after the further time $t$
a distance of at most $e\,r^{\sigma}$, where the exponent $\sigma=e^{-Ct}$ decreases exponentially with $t$. For example, the equation
$x'=-x\log x$ on the interval $[0,1]$, with the value $0$ of the right side at $0$, has the solutions $t\mapsto x^{e^{-t}}$ with
$0\leq x\leq1$. For $t>0$ the time map $x\mapsto x^{e^{-t}}$ is not Lipschitz near $0$, but only Hölder continuous with the exponent
$e^{-t}$.

This page contains log-Lipschitz maps ({prf:ref}`def-log-lipschitz-map`) with their bounds at large distances
({prf:ref}`prop-log-lipschitz-maps`); a comparison lemma, which takes the place of Grönwall's inequality
({prf:ref}`lem-log-lipschitz-comparison`); the existence and uniqueness of integral curves for all times
({prf:ref}`thm-integral-curves-of-log-lipschitz-fields`); the Hölder estimate for the evolution family
({prf:ref}`thm-hoelder-estimate-log-lipschitz`), whose maps are homeomorphisms ({prf:ref}`cor-homeomorphisms-of-log-lipschitz-fields`); the
stability under a change of the field ({prf:ref}`prop-stability-of-log-lipschitz-flows`); and the example above, a field for which the
estimate is an equality, and a field with a slightly weaker condition that has two integral curves through one point
({prf:ref}`ex-log-lipschitz-field`).

**Conventions.** Throughout, $E$ is a real Banach space, and $J\subseteq\mathbb{R}$ is an interval. The interval $J$, and every interval
$I\subseteq J$ on which an integral curve is considered, has more than one point. Derivatives of curves on intervals are one-sided at end
points. An integral curve of a map $v\colon J\times E\to E$ on an interval $I\subseteq J$ is a curve $\gamma\colon I\to E$ with
$\gamma'(t)=v(t,\gamma(t))$ for all $t\in I$, as in {prf:ref}`def-integral-curve`(3). For Lipschitz fields, whose evolution maps are
Lipschitz, see [](#sec-time-dependent-vector-fields).

(sec-ll-maps)=
## Log-Lipschitz maps

:::{prf:definition} Log-Lipschitz map
:label: def-log-lipschitz-map

For $0\leq r\leq1$ let

$$
\ell(r)=r(1-\log r)\quad\text{if }r>0,\qquad\ell(0)=0 .
$$

Let $Y$ and $Z$ be metric spaces with the metrics $d$, and let $C\geq0$. A map $f\colon Y\to Z$ is *log-Lipschitz* with the constant $C$ if

$$
d(f(x),f(y))\leq C\,\ell(d(x,y))\qquad\text{for all }x,y\in Y\text{ with }d(x,y)\leq1 .
$$
:::

The function $\ell$ is continuous on $[0,1]$, because $0\leq-r\log r\leq2\sqrt r$ for $0<r\leq1$. Its derivative on $(0,1]$ is
$-\log r\geq0$ and is decreasing. So $\ell$ is nondecreasing and concave, and $r\leq\ell(r)\leq\ell(1)=1$. Since $\ell$ is concave with
$\ell(0)=0$, we have $\ell(r)-\ell(r')\leq\ell(r-r')$ for $0\leq r'\leq r\leq1$.

:::{prf:proposition} Properties of log-Lipschitz maps
:label: prop-log-lipschitz-maps

1. A $C$-Lipschitz map is log-Lipschitz with the constant $C$.
1. A log-Lipschitz map is uniformly continuous. More precisely, if $f$ is log-Lipschitz with the constant $C$, then
   $d(f(x),f(y))\leq C\,\ell(\delta)$ for all $x,y$ with $d(x,y)\leq\delta\leq1$.
1. Let $f\colon E\to F$ be a log-Lipschitz map with the constant $C$ between normed spaces. Then $\|f(x)-f(y)\|\leq C(\|x-y\|+1)$ for all
   $x,y\in E$.
:::

:::{prf:proof}
(1) For $0<r\leq1$ we have $r\leq\ell(r)$.

(2) The function $\ell$ is nondecreasing on $[0,1]$, and $\ell(\delta)\to0$ as $\delta\to0$.

(3) Let $x\neq y$, and let $m\geq1$ be the integer with $m-1<\|x-y\|\leq m$. The points $x_i=x+\frac im(y-x)$ for $0\leq i\leq m$ satisfy
$0<\|x_i-x_{i-1}\|\leq1$, so $\|f(x_i)-f(x_{i-1})\|\leq C$ because $\ell\leq1$. The sum of these $m$ numbers is at most
$Cm\leq C(\|x-y\|+1)$.
:::

The solutions of the differential equation $B'=c\,\ell(B)$ with values in $(0,1)$ are the functions $B(t)=e^{1-\sigma(t)}r^{\sigma(t)}$ with
$\sigma(t)=e^{-c(t-a)}$ and $r=B(a)$. A function that grows at most as fast as this equation allows stays below its solution.

:::{prf:lemma} Comparison lemma
:label: lem-log-lipschitz-comparison

Let $a\leq b$ and $c\geq0$ be real numbers, let $\ell$ be the function in {prf:ref}`def-log-lipschitz-map`, and let
$u\colon[a,b]\to[0,\infty)$ be a continuous function such that

$$
\limsup_{h\downarrow0}\frac{u(t+h)-u(t)}h\leq c\,\ell(u(t))\qquad\text{for all }t\in[a,b)\text{ with }u(t)<1 .
$$

Let $r$ be a number with $u(a)\leq r$ and $0<r<\exp(1-e^{c(b-a)})$. Then

$$
u(t)\leq e^{1-\sigma(t)}\,r^{\sigma(t)}\quad\text{for all }t\in[a,b],\qquad\text{where }\sigma(t)=e^{-c(t-a)} .
$$

In particular $u=0$ if $u(a)=0$.
:::

:::{prf:proof}
Choose $c'>c$ and $r'>r$ with $r'<\exp(1-e^{c'(b-a)})$. For $t\in[a,b]$ let $\sigma'(t)=e^{-c'(t-a)}$ and
$B(t)=e^{1-\sigma'(t)}(r')^{\sigma'(t)}$. Then $1-\log B(t)=\sigma'(t)(1-\log r')$. Since $1-\log r'>e^{c'(b-a)}\geq1/\sigma'(t)$, this
number is greater than $1$, and $0<B(t)<1$. Moreover

$$
B'(t)=c'\sigma'(t)(1-\log r')\,B(t)=c'B(t)(1-\log B(t))=c'\ell(B(t)) .
$$

We claim that $u\leq B$ on $[a,b]$. Otherwise let $t_0$ be the supremum of the $t\in[a,b]$ with $u\leq B$ on $[a,t]$. Since
$u(a)\leq r<r'=B(a)$ and $u$ and $B$ are continuous, we have $t_0<b$ and $u(t_0)=B(t_0)<1$. The upper right derivative of $u$ at $t_0$ is at
most $c\,\ell(B(t_0))$, which is less than $c'\ell(B(t_0))=B'(t_0)$. So $u\leq B$ on $[t_0,t_0+h]$ for some $h>0$, a contradiction. For
fixed $t$ we let $c'\to c$ and $r'\to r$ and obtain the assertion.

If $u(a)=0$, the assertion holds for all sufficiently small $r>0$, and $e^{1-\sigma(t)}r^{\sigma(t)}\to0$ as $r\to0$.
:::

(sec-ll-evolution-family)=
## Integral curves and the evolution family

:::{prf:theorem} Integral curves of log-Lipschitz fields
:label: thm-integral-curves-of-log-lipschitz-fields

Let $C\geq0$, and let $v\colon J\times E\to E$ be a map such that $t\mapsto v(t,x)$ is continuous for every $x\in E$ and $x\mapsto v(t,x)$
is log-Lipschitz with the constant $C$ for every $t\in J$. Let $s\in J$ and $x\in E$. Then there is exactly one integral curve
$\gamma\colon J\to E$ of $v$ with $\gamma(s)=x$. Every integral curve of $v$ on an interval $I\subseteq J$ with $s\in I$ that has the value
$x$ at $s$ is the restriction of $\gamma$ to $I$.

For $s,t\in J$ let $X(t,s)\colon E\to E$ be the map that takes $x$ to the value $\gamma(t)$ of this curve. Then $X(s,s)=\mathrm{id}_E$ and
$X(t,s)\circ X(s,r)=X(t,r)$ for all $r,s,t\in J$. The maps $X(t,s)$ form the *evolution family* of $v$.
:::

:::{prf:proof}
The map $v$ is continuous on $J\times E$, because $\|v(t,y)-v(t_0,y_0)\|\leq C\ell(\|y-y_0\|)+\|v(t,y_0)-v(t_0,y_0)\|$ if $\|y-y_0\|\leq1$.

*Uniqueness.* Let $\gamma_1$ and $\gamma_2$ be integral curves on $I$ with $\gamma_1(s)=\gamma_2(s)$, let $t\in I$ with $t>s$, and let
$u(\tau)=\|\gamma_1(\tau)-\gamma_2(\tau)\|$ for $\tau\in[s,t]$. The upper right derivative of $u$ at $\tau$ is at most
$\|v(\tau,\gamma_1(\tau))-v(\tau,\gamma_2(\tau))\|$, and this is at most $C\ell(u(\tau))$ if $u(\tau)<1$. So $u=0$ by
{prf:ref}`lem-log-lipschitz-comparison`. For $t<s$ we apply this to the curves $\tau\mapsto\gamma_i(-\tau)$ and the field
$(\tau,y)\mapsto-v(-\tau,y)$.

*Existence on $[s,b]$.* Let $b\in J$ with $b>s$. Let $M$ be the maximum of $\|v(t,x)\|$ for $t\in[s,b]$, and let $L=(M+C)e^{(M+C)(b-s)}$.
For an integer $N\geq1$ let $\delta=(b-s)/N$ and $t_i=s+i\delta$. Let $y_N\colon[s,b]\to E$ be the continuous curve with $y_N(s)=x$ and

$$
y_N(t)=y_N(t_i)+\int_{t_i}^tv(\tau,y_N(t_i))\,d\tau\qquad\text{for }t\in[t_i,t_{i+1}]\text{ and }0\leq i<N .
$$

Let $g_i=\|y_N(t_i)-x\|$. By {prf:ref}`prop-log-lipschitz-maps`(3) we have $\|v(\tau,y_N(t_i))\|\leq M+C(g_i+1)\leq(M+C)(1+g_i)$. So
$1+g_{i+1}\leq(1+\delta(M+C))(1+g_i)$, and by induction $1+g_i\leq e^{(M+C)(t_i-s)}$. Hence $\|v(\tau,y_N(t_i))\|\leq L$ for all
$\tau\in[s,b]$ and $i<N$, and $y_N$ is $L$-Lipschitz. The curve $y_N$ has the right derivative $v(t,y_N(t_i))$ at $t\in[t_i,t_{i+1})$. If
$N$ is so large that $L\delta\leq1$, then

$$
\|v(t,y_N(t_i))-v(t,y_N(t))\|\leq\varepsilon_N\qquad\text{with }\varepsilon_N=C\ell(L\delta),
$$

and $\varepsilon_N\to0$ as $N\to\infty$.

Let $N$ and $N'$ be large, let $\varepsilon=\varepsilon_N+\varepsilon_{N'}$, and let $u=\|y_N-y_{N'}\|$. Let $t\in[s,b)$ with
$u(t)+\varepsilon<1$. The upper right derivative of $u$ at $t$ is at most

$$
\|v(t,y_N(t))-v(t,y_{N'}(t))\|+\varepsilon\leq C\ell(u(t))+\varepsilon\leq(C+1)\,\ell(u(t)+\varepsilon),
$$

because $\ell$ is nondecreasing and $\varepsilon\leq u(t)+\varepsilon\leq\ell(u(t)+\varepsilon)$. So $u+\varepsilon$ satisfies the
hypothesis of {prf:ref}`lem-log-lipschitz-comparison` with the constant $C+1$, and its value at $s$ is $\varepsilon$. With
$q=e^{-(C+1)(b-s)}$ the lemma gives $u(t)\leq e\,\varepsilon^{q}$ for all $t\in[s,b]$ if $\varepsilon>0$ is small enough, and $u=0$ if
$\varepsilon=0$. Hence $(y_N)$ is a Cauchy sequence for the uniform distance, and it converges uniformly to a continuous curve
$\gamma\colon[s,b]\to E$ ({prf:ref}`lem-continuous-curves`(1)). By the definition of $y_N$,

$$
\Bigl\|y_N(t)-x-\int_s^tv(\tau,y_N(\tau))\,d\tau\Bigr\|\leq\varepsilon_N(b-s) .
$$

By {prf:ref}`prop-log-lipschitz-maps`(2), $v(\tau,y_N(\tau))\to v(\tau,\gamma(\tau))$ uniformly for $\tau\in[s,b]$. So
$\gamma(t)=x+\int_s^tv(\tau,\gamma(\tau))\,d\tau$, and $\gamma$ is an integral curve with $\gamma(s)=x$ by
{prf:ref}`thm-first-fundamental-theorem-of-calculus`(2).

*Existence on $J$.* By a change of the sign of the time there are integral curves with the value $x$ at $s$ also on the intervals
$[a,s]\subseteq J$. Two such curves on $[a,s]$ and on $[s,b]$ form an integral curve on $[a,b]$. By the uniqueness the integral curves on
the compact intervals in $J$ that contain $s$ extend each other, and together they are an integral curve on $J$.

*Composition.* The curves $t\mapsto X(t,s)X(s,r)x$ and $t\mapsto X(t,r)x$ are integral curves on $J$ with the same value at $s$, so they are
equal.
:::

:::{prf:theorem} Hölder estimate for log-Lipschitz fields
:label: thm-hoelder-estimate-log-lipschitz

Let $v$ be a map as in {prf:ref}`thm-integral-curves-of-log-lipschitz-fields` with the constant $C$ and the evolution family $X$. Let
$s,t\in J$, let $\sigma=e^{-C|t-s|}$, and let $x,y\in E$ with $\|x-y\|<\exp(1-e^{C|t-s|})$. Then

$$
\|X(t,s)x-X(t,s)y\|\leq e^{1-\sigma}\,\|x-y\|^{\sigma} .
$$
:::

:::{prf:proof}
We may assume that $x\neq y$. Let $s\leq t$. As in the proof of the uniqueness in {prf:ref}`thm-integral-curves-of-log-lipschitz-fields`,
the function $u(\tau)=\|X(\tau,s)x-X(\tau,s)y\|$ on $[s,t]$ satisfies the hypothesis of {prf:ref}`lem-log-lipschitz-comparison` with the
constant $C$. The lemma with $r=\|x-y\|$ gives the assertion. For $t<s$ we apply this to the field $(\tau,y)\mapsto-v(-\tau,y)$, whose
evolution family is $(\tau,\tau')\mapsto X(-\tau,-\tau')$.
:::

:::{prf:corollary} Homeomorphisms
:label: cor-homeomorphisms-of-log-lipschitz-fields

Let $v$ be a map as in {prf:ref}`thm-integral-curves-of-log-lipschitz-fields` with the evolution family $X$. The map
$(t,s,x)\mapsto X(t,s)x$ is continuous on $J\times J\times E$, and every $X(t,s)$ is a homeomorphism of $E$ with the inverse $X(s,t)$.
:::

:::{prf:proof}
The composition rule shows that $X(s,t)$ is the inverse of $X(t,s)$. Let $(t_0,s_0,x_0)\in J\times J\times E$. We have
$x_0=X(s_0,s)X(s,s_0)x_0$, and $X(s,s_0)x_0\to x_0$ as $s\to s_0$. If $s\to s_0$ and $x\to x_0$, then $\|x-X(s,s_0)x_0\|\to0$, and by
{prf:ref}`thm-hoelder-estimate-log-lipschitz` for the times $s$ and $s_0$ we obtain $X(s_0,s)x\to x_0$. By the same theorem for the times
$s_0$ and $t$, where $t$ is in a bounded neighbourhood of $t_0$ in $J$,

$$
\|X(t,s)x-X(t,s_0)x_0\|=\|X(t,s_0)X(s_0,s)x-X(t,s_0)x_0\|\to0
$$

as $(s,x)\to(s_0,x_0)$, uniformly in $t$. Since $X(t,s_0)x_0\to X(t_0,s_0)x_0$ as $t\to t_0$, the map is continuous at $(t_0,s_0,x_0)$.
:::

:::{prf:proposition} Stability under a change of the field
:label: prop-stability-of-log-lipschitz-flows

Let $v$ be a map as in {prf:ref}`thm-integral-curves-of-log-lipschitz-fields` with the constant $C$ and the evolution family $X$.

1. Let $\gamma\colon J\to E$ be continuously differentiable, let $s,t\in J$, $x\in E$, and $\varepsilon\geq0$, and suppose that
   $\|\gamma'(\tau)-v(\tau,\gamma(\tau))\|\leq\varepsilon$ for all $\tau$ between $s$ and $t$. Let $\sigma=e^{-(C+1)|t-s|}$ and
   $r=\|x-\gamma(s)\|+\varepsilon$. If $r<\exp(1-e^{(C+1)|t-s|})$, then

   $$
   \|X(t,s)x-\gamma(t)\|\leq e^{1-\sigma}\,r^{\sigma} .
   $$

1. Let $v_1,v_2,\dots$ be maps $J\times E\to E$ as in {prf:ref}`thm-integral-curves-of-log-lipschitz-fields`, with constants that may depend
   on $n$, and with the evolution families $X_n$. Suppose that $v_n\to v$ uniformly on $I\times E$ for every compact interval
   $I\subseteq J$. Then $X_n(t,s)x\to X(t,s)x$ uniformly for $s,t\in I$ and $x\in E$, for every compact interval $I\subseteq J$.
:::

:::{prf:proof}
(1) If $r=0$, then $\varepsilon=0$, and $\gamma$ is an integral curve of $v$ between $s$ and $t$ with the value $x$ at $s$, so that both
sides are $0$. Let $r>0$ and $s\leq t$, and let $u(\tau)=\|X(\tau,s)x-\gamma(\tau)\|$ for $\tau\in[s,t]$. If $u(\tau)+\varepsilon<1$, the
upper right derivative of $u$ at $\tau$ is at most $C\ell(u(\tau))+\varepsilon\leq(C+1)\ell(u(\tau)+\varepsilon)$. So
{prf:ref}`lem-log-lipschitz-comparison` for the function $u+\varepsilon$ and the constant $C+1$ gives the assertion. For $t<s$ we change the
sign of the time.

(2) Let $\varepsilon_n$ be the supremum of $\|v_n-v\|$ on $I\times E$. We apply (1) to the curves $\tau\mapsto X_n(\tau,s)x$, which have the
value $x$ at $s$. If $|I|$ is the length of $I$ and $q=e^{-(C+1)|I|}$, then $\|X(t,s)x-X_n(t,s)x\|\leq e\,\varepsilon_n^{\,q}$ for all
$s,t\in I$ and $x\in E$ as soon as $\varepsilon_n<\exp(1-e^{(C+1)|I|})$.
:::

:::{prf:example} Sharp estimates, and a field without uniqueness
:label: ex-log-lipschitz-field

1. Let $v(x)=-x\log x$ for $0<x\leq1$, and let $v(x)=0$ for all other $x\in\mathbb{R}$. This field on $\mathbb{R}$ is log-Lipschitz with the
   constant $1$. For on $[0,1]$ the function $v$ is concave with $v(0)=0$, and $v'\geq-1$ on $(0,1]$. So for $0\leq y<x\leq1$ and $r=x-y$ we
   have $v(x)-v(y)\leq v(r)\leq\ell(r)$ and $v(y)-v(x)\leq r\leq\ell(r)$. If $x$ or $y$ does not lie in $[0,1]$, it can be replaced by the
   nearest point of $[0,1]$; this does not change the values of $v$ and does not increase the distance, and $\ell$ is nondecreasing. For
   $0<x\leq1$ the curve $t\mapsto x^{e^{-t}}$ has the logarithm $e^{-t}\log x$, so it is the integral curve with the value $x$ at $0$. Hence
   $X(t,0)x=x^{e^{-t}}$ for $0<x\leq1$, and $X(t,0)0=0$.
1. Let $v(x)=0$ for $x\leq0$, $v(x)=\ell(x)$ for $0\leq x\leq1$, and $v(x)=1$ for $x\geq1$. This field on $\mathbb{R}$ is log-Lipschitz with
   the constant $1$. For let $x>y$ and $r=x-y\leq1$. The function $v$ is nondecreasing, and $v(x)-v(y)$ does not change if $x$ and $y$ are
   replaced by the nearest points $x'$ and $y'$ of $[0,1]$. Then $0\leq x'-y'\leq r$, and
   $v(x)-v(y)=\ell(x')-\ell(y')\leq\ell(x'-y')\leq\ell(r)$. For $t\geq0$ and $0<x<\exp(1-e^t)$ we have

   $$
   X(t,0)x=e^{1-\sigma}x^{\sigma}\quad\text{with }\sigma=e^{-t},\qquad X(t,0)0=0,
   $$

   because the function $B(t)=e^{1-\sigma}x^\sigma$ satisfies $B'=B(1-\log B)$ and $B<1$. So the estimate in
   {prf:ref}`thm-hoelder-estimate-log-lipschitz` is an equality for the points $x$ and $0$. For $t>0$ and $\alpha>e^{-t}$ the quotient
   $X(t,0)x/x^\alpha$ is not bounded as $x\to0$. So $X(t,0)$ is not Hölder continuous with the exponent $\alpha$ near $0$, and it is not
   Lipschitz.
1. Let $g(x)=x(1-\log x)^2$ for $0<x\leq1$, and let $v(x)=0$ for $x\leq0$, $v(x)=g(x)$ for $0<x\leq1$, and $v(x)=1$ for $x\geq1$. This
   function is continuous. Let $\gamma(t)=0$ for $t\leq0$, $\gamma(t)=e^{1-1/t}$ for $0<t\leq1$, and $\gamma(t)=t$ for $t\geq1$. For
   $0<t\leq1$ we have $1-\log\gamma(t)=\frac1t$ and $\gamma'(t)=\gamma(t)/t^2=v(\gamma(t))$, and $\gamma'(0)=0$ because $\gamma(t)/t\to0$ as
   $t\downarrow0$. So $\gamma$ and the zero curve are two integral curves of $v$ with the value $0$ at $0$. On the other hand
   $|v(x)-v(y)|\leq2g(|x-y|)$ for $0<|x-y|\leq1$. Indeed, $g$ is concave with $g(x)\to0$ as $x\downarrow0$, and $g'\geq-1$. As in (1), if
   $r'\leq|x-y|$ is the distance of the nearest points of $[0,1]$, then $|v(x)-v(y)|\leq\max(g(r'),r')=g(r')$ for $r'>0$. The function $g$
   is increasing on $(0,\frac1e]$, and its values on $[\frac1e,1]$ lie between $1$ and $\frac4e<2$, so $g(r')\leq2g(|x-y|)$. Hence the
   factor $1-\log r$ of $\ell(r)$ in {prf:ref}`def-log-lipschitz-map` cannot be replaced by its square in
   {prf:ref}`thm-integral-curves-of-log-lipschitz-fields`.
:::

% history

In 1898 Osgood considered one equation $y'=f(x,y)$ with a continuous function $f$ such that $|f(x,y)-f(x,y')|\leq\omega(|y-y'|)$, where
$\omega$ is continuous with $\omega(0)=0$ and $\omega(u)>0$ for $u>0$. The paper proves that only one solution goes through each point if
the integral of $1/\omega$ diverges at $0$, and names $\omega(u)=ku\log\frac1u$ among the examples (§9, pp. 343–345 of {cite}`Osgood1898`).

In 1933 Wolibner studied the velocity field of an incompressible fluid in a plane region that is bounded by analytic curves, and showed that
its values at two points of the distance $r\leq\frac12$ differ by at most $Hr\log\frac1r$ with a constant $H$. The paper concludes that the
equations of the trajectories have exactly one solution for given initial values, and it states that two trajectories which start at a
distance $r\leq(\frac12)^{e^{Ht}}$ have after the time $t\geq0$ a distance between $r^{e^{Ht}}$ and $r^{e^{-Ht}}$ (Propriétés I, III, and
IV, pp. 701 and 712 of {cite}`Wolibner1933`).

Bahouri and Chemin use the word log-Lipschitz in a talk of October 1993 for the condition of {prf:ref}`def-log-lipschitz-map`. They
attribute to Wolibner the theorem that a time-dependent log-Lipschitz field on $\mathbb{R}^d$ has a unique continuous flow of homeomorphisms
with the estimate of {prf:ref}`thm-hoelder-estimate-log-lipschitz`, where the integral of the constant over the time takes the place of
$C|t-s|$ (pp. VII-1 and VII-2 of {cite}`BahouriChemin1994`). They also construct a solution of the Euler equations in the plane whose flow
at the time $t$ is in no Hölder class with an exponent greater than $e^{-t}$ (Théorème 1.4, p. VII-6 of {cite}`BahouriChemin1994`).

% formalisation-note

The formalisation links on this page point to Tau Ceti (by the Tau Ceti contributors). Log-Lipschitz maps are in
`TauCeti/Topology/MetricSpace/LogLipschitz.lean`. The comparison lemma is in `Gronwall/LogLipschitz.lean` in the directory
`TauCeti/Analysis/ODE`, for the distance of two integral curves, and the existence of integral curves is in `LogLipschitz.lean` in the same
directory. The estimates for the evolution family on a compact interval of times are in `TauCeti/Dynamics/Flow/LogLipschitz.lean`.
