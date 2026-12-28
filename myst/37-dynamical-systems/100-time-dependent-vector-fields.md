(sec-time-dependent-vector-fields)=
# Time-dependent Lipschitz vector fields

A time-dependent vector field on a Banach space that is continuous in the time, and Lipschitz in the space variable with a constant that
depends continuously on the time, has exactly one integral curve through every point at every time. This curve exists for all times at which
the field is defined. In other words, the non-autonomous differential equation $x'=v(t,x)$ has exactly one solution with a given value at a
given time. The maps $X(t,s)$ that take the position at the time $s$ to the position at the time $t$ form the evolution family of the field.
For example, the equation $x'=-x+\cos t$ on the real line has the evolution family

$$
X(t,s)x=e^{s-t}x+\tfrac12(\cos t+\sin t)-\tfrac12e^{s-t}(\cos s+\sin s).
$$

The map $X(2\pi,0)$ is a contraction with the fixed point $\frac12$, and this point is the value at $0$ of the only integral curve with the
period $2\pi$.

This page contains the definition of these fields ({prf:ref}`def-time-dependent-lipschitz-field`), the existence and uniqueness of integral
curves for all times ({prf:ref}`thm-integral-curves-of-time-dependent-fields`), the evolution family ({prf:ref}`def-evolution-family`) with
its composition rule and its integral equation ({prf:ref}`thm-evolution-family`), an estimate for the distance between an integral curve and
an arbitrary continuously differentiable curve ({prf:ref}`prop-comparison-with-integral-curves`), and the theorem that the maps $X(t,s)$ are
Lipschitz homeomorphisms that depend continuously on $t$ and $s$ ({prf:ref}`thm-evolution-maps-bi-lipschitz`). It shows how the addition of
time as a new coordinate turns the evolution family into a flow ({prf:ref}`prop-suspension-of-a-time-dependent-field`). It characterises the
closed sets that no integral curve leaves in positive time ({prf:ref}`thm-nagumo-invariant-closed-sets`), with the cases of affine subspaces
and of strips ({prf:ref}`cor-invariant-affine-subspaces-and-strips`). For fields that are periodic in time it describes the periodic
integral curves by the fixed points of the return map ({prf:ref}`thm-return-map-of-a-periodic-field` and
{prf:ref}`cor-isolated-periodic-integral-curves`). {prf:ref}`ex-time-dependent-fields` contains the linear fields on the line and shows what
fails without the hypotheses.

**Conventions.** Throughout, $E$ is a real Banach space, and $J\subseteq\mathbb{R}$ is an interval, which may be open, closed, or neither,
and bounded or not. Every interval has more than one point. The derivative of a curve that is defined on an interval $I$ is the derivative
within $I$ ({prf:ref}`def-integral-curve`(1)), so it is one-sided at an end point of $I$ that belongs to $I$. A curve $\gamma\colon I\to E$
is continuously differentiable if it has a derivative $\gamma'(t)$ at every $t\in I$ and $\gamma'$ is continuous. Integrals between two
points are those of {prf:ref}`def-integral-between-two-points`. The distance of a point $x$ from a nonempty set $F$ is
$d(x,F)=\inf_{q\in F}\|x-q\|$. The existence of integral curves for short times, and their uniqueness for fields whose Lipschitz constant
does not depend on the time, are taken from [](#sec-picard-lindelof).

(sec-td-integral-curves)=
## Integral curves for all times

:::{prf:definition} Time-dependent Lipschitz vector field
:label: def-time-dependent-lipschitz-field

A *time-dependent Lipschitz vector field* on $E$ over $J$ is a map $v\colon J\times E\to E$ such that $t\mapsto v(t,x)$ is continuous on $J$
for every $x\in E$, and such that there is a continuous function $\kappa\colon J\to[0,\infty)$ with

$$
\|v(t,x)-v(t,y)\|\leq\kappa(t)\,\|x-y\|\qquad\text{for all }t\in J\text{ and }x,y\in E .
$$

Then $\kappa$ is a *Lipschitz rate* of $v$. If $\kappa$ is constant with the value $K$, then $v$ is $K$-Lipschitz in the space variable. An
*integral curve* of $v$ on an interval $I\subseteq J$ is a curve $\gamma\colon I\to E$ with $\gamma'(t)=v(t,\gamma(t))$ for all $t\in I$, as
in {prf:ref}`def-integral-curve`(3).
:::

Such a field is continuous on $J\times E$, because $\|v(t,x)-v(t_0,x_0)\|\leq\kappa(t)\,\|x-x_0\|+\|v(t,x_0)-v(t_0,x_0)\|$. An integral
curve $\gamma$ is continuous, so $\gamma'=v(\cdot,\gamma(\cdot))$ is continuous, and $\gamma$ is continuously differentiable.

A Lipschitz condition on the whole space excludes that an integral curve tends to infinity in a finite time. So the integral curves for
short times can be continued to all of $J$.

:::{prf:theorem} Integral curves for all times
:label: thm-integral-curves-of-time-dependent-fields

Let $v$ be a time-dependent Lipschitz vector field on $E$ over $J$, let $s\in J$, and let $x\in E$. Then there is exactly one integral curve
$\gamma\colon J\to E$ of $v$ with $\gamma(s)=x$. Every integral curve of $v$ on an interval $I\subseteq J$ with $s\in I$ that has the value
$x$ at $s$ is the restriction of $\gamma$ to $I$.
:::

:::{prf:proof}
Let $\kappa$ be a Lipschitz rate of $v$.

*Uniqueness.* Let $\gamma_1$ and $\gamma_2$ be integral curves on an interval $I\subseteq J$ with $\gamma_1(s)=\gamma_2(s)$, and let
$t\in I$ with $t>s$. The continuous function $\kappa$ is bounded on $[s,t]$ by a number $K$ ({prf:ref}`thm-heine-borel` and
{prf:ref}`thm-extreme-values`). The map $(\tau,y)\mapsto v(\min(\max(\tau,s),t),y)$ on $\mathbb{R}\times E$ is $K$-Lipschitz in $y$, and it
is equal to $v$ for $\tau\in[s,t]$. So $\gamma_1=\gamma_2$ on $[s,t]$ by {prf:ref}`thm-ode-uniqueness`. For $t<s$ we apply this to the
curves $\tau\mapsto\gamma_i(-\tau)$, which are integral curves of the field $(\tau,y)\mapsto-v(-\tau,y)$ over $\{-\tau:\tau\in J\}$. So
$\gamma_1=\gamma_2$.

*Existence on a compact interval.* Let $[a,b]\subseteq J$ with $s\in[a,b]$ and $a<b$, and let $K$ be a bound of $\kappa$ on $[a,b]$. Let
$N\geq1$ be an integer so large that $T=(b-a)/N$ satisfies $KT\leq\frac12$. We show that for all $t_0\in[a,b]$ and $y\in E$ there is an
integral curve of $v$ on $I=[a,b]\cap[t_0-T,t_0+T]$ with the value $y$ at $t_0$. Let $M$ be the maximum of $\|v(t,y)\|$ for $t\in[a,b]$, let
$r=2MT$, and let $L=M+Kr$. In the closed ball of radius $r$ about $y$ we have $\|v(t,z)\|\leq M+K\|z-y\|\leq L$ for $t\in[a,b]$, and
$LT=MT+KT\cdot2MT\leq2MT=r$. So the hypotheses of {prf:ref}`thm-picard-lindelof` hold on $I$ for the ball of radius $r$ about $y$ and the
one initial value $y$, where $v$ is extended to $\mathbb{R}\times E$ in any way.

We start with such a curve for $t_0=s$ and $y=x$. If a curve is found on $[s,c]$ with $c<b$, we continue it by the curve for $t_0=c$ whose
value at $c$ is the value found, on $[c,\min(c+T,b)]$. At the point $c$ the two one-sided derivatives are equal, because both are the value
of $v$ at the same point. After at most $N$ steps to the right, and in the same way at most $N$ steps to the left, we have an integral curve
on $[a,b]$.

*Existence on $J$.* The interval $J$ is the union of an increasing sequence of compact intervals $J_1\subseteq J_2\subseteq\cdots$ that
contain $s$, such that every point of $J$ has a neighbourhood in $J$ that is contained in some $J_n$. The integral curves on the $J_n$ with
the value $x$ at $s$ extend each other by the uniqueness, and together they are an integral curve on $J$. The last assertion of the theorem
is the uniqueness on $I$.
:::

:::{prf:definition} Evolution family
:label: def-evolution-family

Let $v$ be a time-dependent Lipschitz vector field on $E$ over $J$. For $s,t\in J$ let $X(t,s)\colon E\to E$ be the map that takes $x\in E$
to $\gamma(t)$, where $\gamma\colon J\to E$ is the integral curve of $v$ with $\gamma(s)=x$. The family of the maps $X(t,s)$ is the
*evolution family* of $v$.
:::

The evolution family is also called the two-parameter flow, or the process, of the differential equation $x'=v(t,x)$. If $J=\mathbb{R}$ and
the field does not depend on the time, then $X(t,s)$ depends only on $t-s$, and the maps $X(t,0)$ form the flow of the field
({prf:ref}`thm-flow-of-a-lipschitz-field`).

:::{prf:theorem} Composition rule and integral equation
:label: thm-evolution-family

Let $X$ be the evolution family of a time-dependent Lipschitz vector field $v$ on $E$ over $J$.

1. We have $X(s,s)=\mathrm{id}_E$ and $X(t,s)\circ X(s,r)=X(t,r)$ for all $r,s,t\in J$. So every map $X(t,s)$ is bijective, with the inverse
   $X(s,t)$.
1. Let $s\in J$ and $x\in E$. A continuous curve $\gamma\colon J\to E$ is equal to $t\mapsto X(t,s)x$ if and only if

   $$
   \gamma(t)=x+\int_s^tv(\tau,\gamma(\tau))\,d\tau\qquad\text{for all }t\in J .
   $$
:::

:::{prf:proof}
(1) The first equation is clear. Let $x\in E$. The curves $t\mapsto X(t,s)X(s,r)x$ and $t\mapsto X(t,r)x$ are integral curves of $v$ on $J$,
and both have the value $X(s,r)x$ at $t=s$. So they are equal by {prf:ref}`thm-integral-curves-of-time-dependent-fields`. With $r=t$ we
obtain $X(t,s)X(s,t)=\mathrm{id}_E$ for all $s,t\in J$.

(2) Let $\gamma$ be continuous. Then $\tau\mapsto v(\tau,\gamma(\tau))$ is continuous. If the integral equation holds, then $\gamma(s)=x$
and $\gamma'(t)=v(t,\gamma(t))$ for all $t\in J$ by {prf:ref}`thm-first-fundamental-theorem-of-calculus`(2), so $\gamma(t)=X(t,s)x$. If
$\gamma(t)=X(t,s)x$ for all $t$, then the integral equation follows from {prf:ref}`thm-second-fundamental-theorem-of-calculus`(1).
:::

(sec-td-estimates)=
## Estimates and continuity

The next estimate compares an integral curve with an arbitrary curve. The second term measures how far that curve is from being an integral
curve. For a constant rate, and with a constant bound for the distance of $\gamma'(\tau)$ from $v(\tau,\gamma(\tau))$, it is a case of
Grönwall's inequality ({prf:ref}`thm-gronwall`).

:::{prf:proposition} Distance from an integral curve
:label: prop-comparison-with-integral-curves

Let $v$ be a time-dependent Lipschitz vector field on $E$ over $J$ with the Lipschitz rate $\kappa$ and the evolution family $X$, let
$\gamma\colon J\to E$ be continuously differentiable, and let $s,t\in J$ and $x\in E$. Then

$$
\|X(t,s)x-\gamma(t)\|\leq e^{|\int_s^t\kappa(r)\,dr|}\,\|x-\gamma(s)\|
+\Bigl|\int_s^te^{|\int_\tau^t\kappa(r)\,dr|}\,\|\gamma'(\tau)-v(\tau,\gamma(\tau))\|\,d\tau\Bigr| .
$$

In particular, let $w$ be a time-dependent Lipschitz vector field on $E$ over $J$ with the evolution family $Y$, let $\kappa$ be constant
with the value $K>0$, and let $\|v(\tau,z)-w(\tau,z)\|\leq\varepsilon$ for all $\tau$ between $s$ and $t$ and all $z\in E$. Then

$$
\|X(t,s)x-Y(t,s)x\|\leq\frac{\varepsilon}{K}\bigl(e^{K|t-s|}-1\bigr)\qquad\text{for all }x\in E .
$$
:::

:::{prf:proof}
Let first $s<t$. For $\tau\in[s,t]$ let $f(\tau)=\|X(\tau,s)x-\gamma(\tau)\|$, let
$\varepsilon(\tau)=\|\gamma'(\tau)-v(\tau,\gamma(\tau))\|$, and let $k(\tau)=\int_s^\tau\kappa(r)\,dr$. These functions are continuous, and
$k$ has the derivative $\kappa$ ({prf:ref}`thm-first-fundamental-theorem-of-calculus`(2)). For $\tau\in[s,t)$ and small $h>0$ the quotient
$\frac{f(\tau+h)-f(\tau)}h$ is at most the norm of the difference quotient of $X(\cdot,s)x-\gamma$, so

$$
\limsup_{h\downarrow0}\frac{f(\tau+h)-f(\tau)}h\leq\|v(\tau,X(\tau,s)x)-\gamma'(\tau)\|\leq\kappa(\tau)f(\tau)+\varepsilon(\tau) .
$$

The continuous function $\varphi(\tau)=e^{-k(\tau)}f(\tau)-\int_s^\tau e^{-k(r)}\varepsilon(r)\,dr$ satisfies

$$
\begin{aligned}
\frac{\varphi(\tau+h)-\varphi(\tau)}h={}&e^{-k(\tau+h)}\,\frac{f(\tau+h)-f(\tau)}h+f(\tau)\,\frac{e^{-k(\tau+h)}-e^{-k(\tau)}}h\\
&-\frac1h\int_\tau^{\tau+h}e^{-k(r)}\varepsilon(r)\,dr .
\end{aligned}
$$

Hence its upper right derivative at $\tau$ is at most
$e^{-k(\tau)}(\kappa(\tau)f(\tau)+\varepsilon(\tau))-\kappa(\tau)e^{-k(\tau)}f(\tau)-e^{-k(\tau)}\varepsilon(\tau)=0$. By
{prf:ref}`lem-right-derivative-sign` we have $\varphi(t)\leq\varphi(s)=\|x-\gamma(s)\|$. We multiply by $e^{k(t)}$ and use
$k(t)-k(\tau)=\int_\tau^t\kappa(r)\,dr$.

For $s=t$ both sides are $\|x-\gamma(s)\|$. For $t<s$ we apply the first case to the field $(\tau,y)\mapsto-v(-\tau,y)$ over
$\{-\tau:\tau\in J\}$, which has the Lipschitz rate $\tau\mapsto\kappa(-\tau)$ and the evolution family
$(\tau,\sigma)\mapsto X(-\tau,-\sigma)$, to the curve $\tau\mapsto\gamma(-\tau)$, and to the times $-s<-t$.

For the last assertion let $\gamma(\tau)=Y(\tau,s)x$. This curve is continuously differentiable with
$\|\gamma'(\tau)-v(\tau,\gamma(\tau))\|=\|w(\tau,\gamma(\tau))-v(\tau,\gamma(\tau))\|\leq\varepsilon$ for $\tau$ between $s$ and $t$. So the
bound is $\varepsilon\,\bigl|\int_s^te^{K|t-\tau|}\,d\tau\bigr|=\frac\varepsilon K(e^{K|t-s|}-1)$.
:::

If $\kappa=0$ in the situation of the last assertion, then the first inequality gives $\|X(t,s)x-Y(t,s)x\|\leq\varepsilon|t-s|$.

:::{prf:theorem} Evolution maps are Lipschitz homeomorphisms
:label: thm-evolution-maps-bi-lipschitz

Let $v$ be a time-dependent Lipschitz vector field on $E$ over $J$ with the Lipschitz rate $\kappa$ and the evolution family $X$.

1. For all $s,t\in J$ and $x,y\in E$ we have

   $$
   e^{-|\int_s^t\kappa(r)\,dr|}\,\|x-y\|\leq\|X(t,s)x-X(t,s)y\|\leq e^{|\int_s^t\kappa(r)\,dr|}\,\|x-y\| .
   $$

1. The map $(t,s,x)\mapsto X(t,s)x$ is continuous on $J\times J\times E$. In particular every $X(t,s)$ is a homeomorphism of $E$.
:::

:::{prf:proof}
(1) The curve $\gamma(\tau)=X(\tau,s)y$ is continuously differentiable with $\gamma'(\tau)=v(\tau,\gamma(\tau))$, so the second inequality
is {prf:ref}`prop-comparison-with-integral-curves`. We apply it to $X(s,t)$ and to the points $X(t,s)x$ and $X(t,s)y$. Since
$X(s,t)X(t,s)=\mathrm{id}_E$, this is the first inequality.

(2) Let $(t_0,s_0,x_0)\in J\times J\times E$. By {prf:ref}`thm-evolution-family`(1) we have $X(t,s)x=X(t,s_0)X(s_0,s)x$ and
$x_0=X(s_0,s)X(s,s_0)x_0$. So two applications of (1) give

$$
\begin{aligned}
\|X(t,s)x-X(t,s_0)x_0\|&\leq e^{|\int_{s_0}^t\kappa(r)\,dr|}\,\|X(s_0,s)x-x_0\|\\
&\leq e^{|\int_{s_0}^t\kappa(r)\,dr|+|\int_{s}^{s_0}\kappa(r)\,dr|}\,\|x-X(s,s_0)x_0\| .
\end{aligned}
$$

As $(t,s,x)\to(t_0,s_0,x_0)$, the right side tends to $0$, because $\tau\mapsto X(\tau,s_0)x_0$ is continuous with the value $x_0$ at $s_0$,
and $X(t,s_0)x_0\to X(t_0,s_0)x_0$. The inverse of $X(t,s)$ is $X(s,t)$, and both are continuous.
:::

If time is added to the space as a coordinate, the evolution family becomes a flow in the sense of {prf:ref}`def-topological-flow`.

:::{prf:proposition} Time as a coordinate
:label: prop-suspension-of-a-time-dependent-field

Let $v$ be a time-dependent Lipschitz vector field on $E$ over $\mathbb{R}$ with the evolution family $X$.

1. The maps $\Phi_r(s,x)=(s+r,\,X(s+r,s)x)$ form a flow of $\mathbb{R}$ on $\mathbb{R}\times E$. Its trajectories are integral curves of the
   field $V(s,x)=(1,v(s,x))$, that is, $\frac{d}{dr}\Phi_r(s,x)=V(\Phi_r(s,x))$.
1. Let $T\in\mathbb{R}$. We have $v(t+T,x)=v(t,x)$ for all $t\in\mathbb{R}$ and $x\in E$ if and only if $X(t+T,s+T)=X(t,s)$ for all
   $s,t\in\mathbb{R}$. In particular $v$ does not depend on the time if and only if $X(t,s)=X(t-s,0)$ for all $s,t\in\mathbb{R}$.
:::

:::{prf:proof}
(1) The map $(r,s,x)\mapsto\Phi_r(s,x)$ is continuous by {prf:ref}`thm-evolution-maps-bi-lipschitz`(2). We have $\Phi_0(s,x)=(s,x)$, and
$\Phi_q(\Phi_r(s,x))=(s+r+q,\,X(s+r+q,s+r)X(s+r,s)x)=\Phi_{q+r}(s,x)$ by {prf:ref}`thm-evolution-family`(1). The derivative of
$r\mapsto X(s+r,s)x$ is $v(s+r,X(s+r,s)x)$.

(2) If $v(t+T,x)=v(t,x)$ for all $t$ and $x$, then $t\mapsto X(t+T,s+T)x$ is an integral curve of $v$ with the value $x$ at $s$, so it is
$t\mapsto X(t,s)x$. Conversely, let the second condition hold. The derivatives of $t\mapsto X(t+T,s+T)x$ and of $t\mapsto X(t,s)x$ at $t=s$
are $v(s+T,x)$ and $v(s,x)$, so these are equal. The field does not depend on the time if and only if this holds for every $T\in\mathbb{R}$.
If $X(t+T,s+T)=X(t,s)$ for all $s$, $t$, and $T$, then the choice $T=-s$ gives $X(t,s)=X(t-s,0)$. If $X(t,s)=X(t-s,0)$ for all $s$ and $t$,
then $X(t+T,s+T)=X(t-s,0)=X(t,s)$.
:::

(sec-td-invariant-sets)=
## Closed sets that integral curves do not leave

Whether an integral curve can leave a closed set in positive time is decided by the values of the field on the set alone. The condition says
that at every point of the set the vector of the field is tangent to the set or points into it.

:::{prf:theorem} Nagumo's criterion for Lipschitz fields
:label: thm-nagumo-invariant-closed-sets

Let $v$ be a time-dependent Lipschitz vector field on $E$ over $J$ with the evolution family $X$, and let $F\subseteq E$ be a nonempty
closed set. The following are equivalent:

- (a) $X(t,s)(F)\subseteq F$ for all $s,t\in J$ with $s\leq t$;
- (b) for every $p\in F$ and every $s\in J$ that is not the right end point of $J$ we have

  $$
  \liminf_{h\downarrow0}\frac1h\,d\bigl(p+hv(s,p),\,F\bigr)=0 .
  $$
:::

:::{prf:proof}
Since $h\mapsto X(s+h,s)p$ has the right derivative $v(s,p)$ at $0$,

$$
\frac1h\,\|X(s+h,s)p-p-hv(s,p)\|\to0\qquad\text{as }h\downarrow0 .
$$ (eq-nagumo-first-order)

If (a) holds, then $X(s+h,s)p\in F$ for small $h>0$, and (b) follows from {eq}`eq-nagumo-first-order`.

Let (b) hold, let $s<T$ in $J$, let $p\in F$, and let $K$ be a bound of a Lipschitz rate of $v$ on $[s,T]$. By
{prf:ref}`thm-evolution-maps-bi-lipschitz`(1) the map $X(t,r)$ is $e^{K(t-r)}$-Lipschitz for $s\leq r\leq t\leq T$. Let
$0<\varepsilon\leq1$. For $t\in[s,T)$ and $q\in F$ let a *step* from $(t,q)$ be a number $h\in(0,\varepsilon]$ with $t+h\leq T$ for which
there is $q'\in F$ with $\|q'-X(t+h,t)q\|\leq\varepsilon h$. By (b) and {eq}`eq-nagumo-first-order`, for every $\eta>0$ there are
arbitrarily small $h>0$ with

$$
\|q'-X(t+h,t)q\|\leq\eta h\qquad\text{for some }q'\in F .
$$ (eq-nagumo-small-steps)

So there are steps from $(t,q)$. Let $\sigma(t,q)$ be the supremum of the steps from $(t,q)$.

Let $t_0=s$ and $q_0=p$. As long as $t_i<T$, choose a step $h_i\geq\frac12\sigma(t_i,q_i)$ from $(t_i,q_i)$ with a point $q_{i+1}\in F$ as
in the definition, and let $t_{i+1}=t_i+h_i$. We claim that

$$
\|X(t_i,s)p-q_i\|\leq\varepsilon(t_i-s)e^{K(t_i-s)} .
$$ (eq-nagumo-error)

It holds for $i=0$. If it holds for $i$, then

$$
\begin{aligned}
\|X(t_{i+1},s)p-q_{i+1}\|&\leq\|X(t_{i+1},t_i)X(t_i,s)p-X(t_{i+1},t_i)q_i\|+\varepsilon h_i\\
&\leq e^{Kh_i}\varepsilon(t_i-s)e^{K(t_i-s)}+\varepsilon h_i\leq\varepsilon(t_{i+1}-s)e^{K(t_{i+1}-s)} .
\end{aligned}
$$

If $t_n=T$ for some $n$, then $d(X(T,s)p,F)\leq\varepsilon(T-s)e^{K(T-s)}$ by {eq}`eq-nagumo-error`. Otherwise the sequence $(t_i)$ is
infinite and increases to a number $t_*\leq T$, and $\sum_ih_i=t_*-s$ is finite. Let $r_i=X(t_*,t_i)q_i$. Then

$$
\|r_{i+1}-r_i\|=\|X(t_*,t_{i+1})q_{i+1}-X(t_*,t_{i+1})X(t_{i+1},t_i)q_i\|\leq e^{K(T-s)}\varepsilon h_i,
$$

so $(r_i)$ is a Cauchy sequence. Let $r$ be its limit. By {prf:ref}`thm-evolution-maps-bi-lipschitz`(2) we have $q_i=X(t_i,t_*)r_i\to r$,
and so $r\in F$.

Suppose that $t_*<T$. By {eq}`eq-nagumo-small-steps` there are $h\in(0,\varepsilon)$ with $t_*+h\leq T$ and $q'\in F$ with
$\|q'-X(t_*+h,t_*)r\|\leq\frac\varepsilon2h$. Let $h_i'=t_*+h-t_i$, so that $h_i'>h$, and $h_i'\leq\varepsilon$ for large $i$. Since
$X(t_*+h,t_i)q_i=X(t_*+h,t_*)r_i\to X(t_*+h,t_*)r$, we have $\|q'-X(t_i+h_i',t_i)q_i\|\leq\varepsilon h\leq\varepsilon h_i'$ for large $i$.
Then $h_i'$ is a step from $(t_i,q_i)$, and $h_i\geq\frac12h_i'\geq\frac12h$ for all large $i$. This contradicts the convergence of
$\sum_ih_i$. So $t_*=T$, and with $i\to\infty$ in {eq}`eq-nagumo-error` we obtain $\|X(T,s)p-r\|\leq\varepsilon(T-s)e^{K(T-s)}$.

In both cases $d(X(T,s)p,F)\leq\varepsilon(T-s)e^{K(T-s)}$ for every $\varepsilon\in(0,1]$. Hence $X(T,s)p\in F$, because $F$ is closed.
:::

The proof shows that (a) implies more than (b): then $\frac1hd(p+hv(s,p),F)$ tends to $0$ as $h\downarrow0$, and not only its lower limit is
$0$. Condition (b) holds in particular if for all $p\in F$ and all $s$ the point $p+hv(s,p)$ belongs to $F$ for all sufficiently small
$h>0$. In the next corollary the criterion is used in this form.

:::{prf:corollary} Affine subspaces and strips
:label: cor-invariant-affine-subspaces-and-strips

Let $v$ be a time-dependent Lipschitz vector field on $E$ over $J$ with the evolution family $X$.

1. Let $V\subseteq E$ be a closed linear subspace, let $q_0\in E$, and let $F=q_0+V$. We have $X(t,s)(F)=F$ for all $s,t\in J$ if and only
   if $v(t,q)\in V$ for all $t\in J$ and $q\in F$.
1. Let $\ell$ be a continuous linear functional on $E$, let $a\leq b$ be real numbers, and let $F=\{x\in E:a\leq\ell(x)\leq b\}$. Suppose
   that for every $t\in J$ we have $\ell(v(t,x))\geq0$ if $\ell(x)=a$, and $\ell(v(t,x))\leq0$ if $\ell(x)=b$. Then $X(t,s)(F)\subseteq F$
   for all $s,t\in J$ with $s\leq t$.
:::

:::{prf:proof}
(1) Let $v(t,q)\in V$ for all $t\in J$ and $q\in F$. Then $q+hv(t,q)\in F$ for all $h\in\mathbb{R}$. By
{prf:ref}`thm-nagumo-invariant-closed-sets` we have $X(t,s)(F)\subseteq F$ for $s\leq t$. The same holds for the field
$(\tau,y)\mapsto-v(-\tau,y)$ with the evolution family $(\tau,\sigma)\mapsto X(-\tau,-\sigma)$, and so $X(t,s)(F)\subseteq F$ also for
$t\leq s$. Since $X(s,t)$ is the inverse of $X(t,s)$, equality follows. Conversely, let $X(t,s)(F)=F$ for all $s,t\in J$, and let $s\in J$
and $q\in F$. Then $\frac1h(X(s+h,s)q-q)\in V$ for all $h\neq0$ with $s+h\in J$, and the limit $v(s,q)$ belongs to $V$, because $V$ is
closed.

(2) We may assume that $F$ is not empty. Let $p\in F$ and $s\in J$, and let $c=\ell(v(s,p))$, so that $\ell(p+hv(s,p))=\ell(p)+hc$. If
$a<\ell(p)<b$, this number lies in $[a,b]$ for small $h>0$. If $\ell(p)=a<b$, then $c\geq0$, and if $\ell(p)=b>a$, then $c\leq0$, and again
the number lies in $[a,b]$ for small $h>0$. If $\ell(p)=a=b$, then $c=0$. So $p+hv(s,p)\in F$ for small $h>0$, and
{prf:ref}`thm-nagumo-invariant-closed-sets` gives the assertion.
:::

(sec-td-periodic-fields)=
## Fields that are periodic in time

If the field has the period $T$ in the time, the points move by the same rule in every period. So the map $X(s+T,s)$, which follows the
motion for one period, and its iterates give the positions at the times $s+nT$.

:::{prf:theorem} Return map of a periodic field
:label: thm-return-map-of-a-periodic-field

Let $T>0$, and let $v$ be a time-dependent Lipschitz vector field on $E$ over $\mathbb{R}$ with $v(t+T,x)=v(t,x)$ for all $t\in\mathbb{R}$
and $x\in E$. Let $X$ be its evolution family, and for $s\in\mathbb{R}$ let $P_s=X(s+T,s)$, the *return map* for the time $s$.

1. For all $n\in\mathbb{Z}$ and $s,t\in\mathbb{R}$ we have $X(t+nT,s+nT)=X(t,s)$ and $X(s+nT,s)=P_s^n$.
1. For all $r,s\in\mathbb{R}$ we have $X(r,s)\circ P_s=P_r\circ X(r,s)$.
1. Let $s\in\mathbb{R}$. The map $\gamma\mapsto\gamma(s)$ is a bijection from the set of the integral curves $\gamma\colon\mathbb{R}\to E$
   of $v$ with $\gamma(t+T)=\gamma(t)$ for all $t\in\mathbb{R}$ onto the set of the fixed points of $P_s$.
:::

:::{prf:proof}
(1) We have $v(t+nT,x)=v(t,x)$ for every $n\in\mathbb{Z}$. So the first equation is {prf:ref}`prop-suspension-of-a-time-dependent-field`(2).
It gives

$$
X(s+(n+1)T,s)=X(s+(n+1)T,s+nT)\circ X(s+nT,s)=P_s\circ X(s+nT,s)
$$

for every $n\in\mathbb{Z}$. Since $P_s$ is bijective and $X(s,s)=\mathrm{id}_E$, the second equation follows by induction in both
directions.

(2) By (1) and {prf:ref}`thm-evolution-family`(1),

$$
X(r,s)X(s+T,s)=X(r+T,s+T)X(s+T,s)=X(r+T,s)=X(r+T,r)X(r,s) .
$$

(3) An integral curve is determined by its value at $s$ ({prf:ref}`thm-integral-curves-of-time-dependent-fields`). If $\gamma$ has the
period $T$, then $P_s(\gamma(s))=\gamma(s+T)=\gamma(s)$. Conversely, let $P_s(x)=x$, and let $\gamma(t)=X(t,s)x$. Then
$\gamma(t+T)=X(t+T,s+T)X(s+T,s)x=X(t,s)x=\gamma(t)$ for all $t\in\mathbb{R}$.
:::

A field with the period $T$ has also the period $nT$ for every integer $n\geq1$, and by (1) the return map for this period is $P_s^n$. So
the integral curves with the period $nT$ correspond to the fixed points of $P_s^n$, which are the periodic points of $P_s$ of period $n$.

:::{prf:corollary} Isolated periodic integral curves
:label: cor-isolated-periodic-integral-curves

In the situation of {prf:ref}`thm-return-map-of-a-periodic-field` let $\gamma\colon\mathbb{R}\to E$ be an integral curve of $v$ with the
period $T$, and let $s\in\mathbb{R}$. Suppose that $\gamma(s)$ has a neighbourhood in which it is the only fixed point of $P_s$. Then there
is $\varepsilon>0$ with the following property. If $\eta\colon\mathbb{R}\to E$ is an integral curve of $v$ with the period $T$ and
$\|\eta(t)-\gamma(t)\|<\varepsilon$ for some $t\in\mathbb{R}$, then $\eta=\gamma$.
:::

:::{prf:proof}
Let $\delta>0$ be such that $P_s$ has no fixed point $x\neq\gamma(s)$ with $\|x-\gamma(s)\|<\delta$. Let $\kappa$ be a Lipschitz rate of
$v$, let $C=\exp\int_s^{s+T}\kappa(r)\,dr$, and let $\varepsilon=\delta/C$. Since $\eta$ and $\gamma$ have the period $T$, we may assume
that $t\in[s,s+T]$. Then $\|\eta(s)-\gamma(s)\|=\|X(s,t)\eta(t)-X(s,t)\gamma(t)\|\leq C\,\|\eta(t)-\gamma(t)\|<\delta$ by
{prf:ref}`thm-evolution-maps-bi-lipschitz`(1). By {prf:ref}`thm-return-map-of-a-periodic-field`(3) the point $\eta(s)$ is a fixed point of
$P_s$, so $\eta(s)=\gamma(s)$, and $\eta=\gamma$.
:::

:::{prf:example} Linear fields on the line, and hypotheses
:label: ex-time-dependent-fields

1. Let $a,b\colon J\to\mathbb{R}$ be continuous, and let $v(t,x)=a(t)x+b(t)$ for $x\in\mathbb{R}$. This field has the Lipschitz rate $|a|$.
   Differentiation shows that its evolution family is

   $$
   X(t,s)x=e^{\int_s^ta(r)\,dr}\,x+\int_s^te^{\int_\tau^ta(r)\,dr}\,b(\tau)\,d\tau .
   $$

   Let $J=\mathbb{R}$, and let $a$ and $b$ have the period $T>0$. Then $P_s(x)=\lambda x+\beta_s$ with $\lambda=\exp\int_0^Ta(r)\,dr$ and a
   number $\beta_s$. If $\int_0^Ta(r)\,dr\neq0$, the return map $P_s$ has exactly one fixed point, and there is exactly one integral curve
   with the period $T$. If $\int_0^Ta(r)\,dr=0$, then $P_s$ is a translation, and either all integral curves have the period $T$ or none
   has.
1. For $a\geq0$ and $b=0$ we have $|X(t,s)x-X(t,s)y|=e^{|\int_s^ta(r)\,dr|}\,|x-y|$ if $s\leq t$, and
   $|X(t,s)x-X(t,s)y|=e^{-|\int_s^ta(r)\,dr|}\,|x-y|$ if $t\leq s$. So both constants in {prf:ref}`thm-evolution-maps-bi-lipschitz`(1) are
   attained.
1. The field $v(t,x)=x^2$ on $\mathbb{R}$ over $\mathbb{R}$ has no Lipschitz rate. For $x>0$ the integral curve with the value $x$ at $0$ is
   $t\mapsto\frac x{1-tx}$. It exists only for $t<\frac1x$, and no integral curve on $\mathbb{R}$ has the value $x$ at $0$
   ({prf:ref}`ex-vector-fields`(2)). The field $v(t,x)=2\sqrt{|x|}$ has no Lipschitz rate either, and two of its integral curves on
   $\mathbb{R}$ with the value $0$ at $0$ are the zero curve and the curve that is $t^2$ for $t\geq0$ and $0$ for $t<0$.
1. It is not enough that every map $x\mapsto v(t,x)$ is Lipschitz. On $\mathbb{R}$ over $\mathbb{R}$ let $v(t,x)=0$ for $t\leq0$, and for
   $t>0$ let

   $$
   v(t,x)=\frac{2x}t\quad\text{if }|x|\leq t^2,\qquad v(t,x)=\frac{2tx}{|x|}\quad\text{if }|x|>t^2 .
   $$

   For $t>0$ the map $x\mapsto v(t,x)$ is continuous, linear with the slope $\frac2t$ on $[-t^2,t^2]$, and constant on each side of this
   interval. So its smallest Lipschitz constant is $\frac2t$. This number is not bounded as $t\downarrow0$, and hence $v$ has no Lipschitz
   rate. The field is continuous on $\mathbb{R}\times\mathbb{R}$. For $t>0$ this is clear, because the two formulas agree if $|x|=t^2$, and
   at the points with $t\leq0$ it follows from $|v(t,x)|\leq2\max(t,0)$. Let $|c|\leq1$, and let $\gamma(t)=ct^2$ for $t\geq0$ and
   $\gamma(t)=0$ for $t<0$. For $t>0$ we have $|\gamma(t)|\leq t^2$ and $\gamma'(t)=2ct=v(t,\gamma(t))$, and for $t\leq0$ we have
   $\gamma'(t)=0=v(t,\gamma(t))$. So all these curves are integral curves of $v$ on $\mathbb{R}$ with the value $0$ at $0$.
1. In {prf:ref}`thm-nagumo-invariant-closed-sets` the set $F$ has to be closed. For $v(t,x)=1$ on $\mathbb{R}$ over $\mathbb{R}$ the set
   $[0,1)$ satisfies (b), but not (a). The condition concerns only positive times: for $v(t,x)=-x$ the closed set $[-1,1]$ satisfies (a),
   but $X(t,s)$ does not map it into itself if $t<s$.
:::

Existence and uniqueness of the integral curves hold also for log-Lipschitz fields, which satisfy a weaker condition
({prf:ref}`thm-integral-curves-of-log-lipschitz-fields`).

% history

The history of the theorems on existence and uniqueness that are used here is on [](#sec-picard-lindelof). In 1882 Poincaré considers the
integral curves of a differential equation in two variables, and an algebraic arc that is without contact with them. If the half of an
integral curve that leaves a point $M_0$ of the arc to a given side meets the arc again at $M_1$, before it has passed through a singular
point, then $M_1$ is called the consequent of $M_0$. The integral curve is closed if $M_1=M_0$, and otherwise it is a spiral (pp. 252–254,
Théorème XI of {cite}`Poincare1882Courbes`). In 1899, in the third volume of the book on celestial mechanics, Poincaré considers a field in
space, not depending on the time, whose integral curves turn around an axis with a positive angular velocity. The angle $\omega$ becomes the
independent variable, so that two equations with the period $2\pi$ in $\omega$ remain. If the curve through a point $M_0$ of a half-plane
that is bounded by the axis meets this half-plane again for the first time at $M_1$, then $M_1$ is again called the consequent of $M_0$ (no.
305, pp. 175–177 of {cite}`Poincare1899`). A periodic solution that turns once around the axis in its period gives a point that is its own
consequent (no. 307, pp. 178–179 of {cite}`Poincare1899`). The map that takes a point to its consequent is the return map of
{prf:ref}`thm-return-map-of-a-periodic-field` for these equations.

In 1915 Perron used regions that a solution need not leave to prove the existence of solutions. The paper considers one equation $y'=f(x,y)$
with a function $f$ that is continuous for $x_0\leq x\leq X$ and $\omega_1(x)\leq y\leq\omega_2(x)$. The bounds are continuous functions
with one-sided derivatives and with the same value at $x_0$, and the derivatives of $\omega_1$ are at most $f(x,\omega_1(x))$, those of
$\omega_2$ at least $f(x,\omega_2(x))$. Then there is a solution on the whole interval that stays between the two bounds (§1, pp. 471–472 of
{cite}`Perron1915`). In 1942 Nagumo considered a continuous field $f(x,y)$ on an open subset $D$ of $\mathbb{R}\times\mathbb{R}^k$ and a set
$A\subseteq D$ that is closed in $D$. The paper proves that through every point of $A$ there is an integral curve that stays in $A$ for some
time to the right if and only if every point of $A$ has points of $A$ to its right, arbitrarily near, such that the slope of the segment to
them is arbitrarily near to the value of $f$ (Satz 1, p. 552 of {cite}`Nagumo1942`). For a field that is Lipschitz in the space variable
there is only one integral curve through a point, and this gives the case of finite dimension of
{prf:ref}`thm-nagumo-invariant-closed-sets`. Bony proved in 1969 for a Lipschitz field on an open subset of $\mathbb{R}^n$ that an integral
curve which meets a relatively closed set $F$ stays in $F$ if the field is orthogonal to all exterior normals of $F$ (Définition 2.2 and
Théorème 2.1, p. 280 of {cite}`Bony1969`). For a closed subset $M$ of a Banach space and a bounded continuous field that is the sum of a
field with a one-sided Lipschitz condition and a field with a Lipschitz condition for the measure of non-compactness, a preprint of Herzog
and Volkmann of 2018 states that condition (b) implies the existence of solutions with values in $M$ (Theorem 1, p. 1 of
{cite}`HerzogVolkmann2018`).

Lang reduces fields of class $C^p$ that depend on the time to fields that do not, by adding time as a coordinate (p. 71 of
{cite}`Lang1999`). Lee does the same for smooth time-dependent fields on manifolds, where the evolution family has the composition rule of
{prf:ref}`thm-evolution-family`(1) on its domain (Theorem 9.48, pp. 236–238 of {cite}`Lee2013`).

% formalisation-note

The formalisation links on this page point to Tau Ceti (by the Tau Ceti contributors), and for the last assertion of
{prf:ref}`prop-comparison-with-integral-curves` to `Mathlib/Analysis/ODE/Gronwall.lean` (by Yury Kudryashov). The existence and the
uniqueness of solutions on an interval, with a Lipschitz rate that depends on the time, are in `NonlinearCaratheodory/Interval.lean` in the
directory `TauCeti/Analysis/ODE`, for the integral equation and for fields that are only integrable in the time. The evolution family is
defined there for fields that are $K$-Lipschitz in the space variable with a constant $K$, on the real line in `Nonautonomous.lean` in the
same directory. In the directory `TauCeti/Dynamics/Flow` the file `Interval.lean` treats families of maps $\varphi_t$ on $[a,b]$ whose
trajectories are integral curves of the field and for which $\varphi_a$ is the identity. Time as a coordinate and the return map are in
`TimeDependent.lean` and `Periodic/Basic.lean` in that directory, for fields that are Lipschitz in the time and the space variable together.
For closed convex sets in Hilbert spaces and in normed spaces of finite dimension the criterion of
{prf:ref}`thm-nagumo-invariant-closed-sets` is in `TauCeti/Analysis/ODE/ConvexInvariance.lean`, where the condition says that the field
takes its values in the tangent cones of the set. The criterion for arbitrary closed sets is not formalised there.
