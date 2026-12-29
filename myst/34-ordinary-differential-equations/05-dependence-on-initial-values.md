(sec-dependence-on-initial-values)=
# Dependence of solutions on initial values and parameters

The solutions of an ordinary differential equation with a locally Lipschitz right-hand side depend continuously on the initial values and
on the parameters of the equation, and they are continuously differentiable in them if the right-hand side is. For example, the solution
of $x'=x^2$ with the value $y$ at the time $0$ is $x(t)=y/(1-ty)$, and its derivative with respect to $y$ is $1/(1-ty)^2$.

This derivative is the solution of the linear equation $\xi'=2x(t)\xi$ with $\xi(0)=1$, which arises from $x'=x^2$ by differentiation. The
same holds in general: the derivative of the solution with respect to the initial value is the propagator of a linear equation. From this
fact follow the behaviour of volumes under the flow, coordinates in which a vector field is constant, and a formula for the solutions of a
perturbed equation.

This page contains the following statements.

- {prf:ref}`def-general-solution-ode`: the general solution as a function of the time, the initial point, and the parameters.
- {prf:ref}`lem-approximate-solutions-ode`: the distance between two approximate solutions.
- {prf:ref}`thm-continuity-of-the-general-solution` and {prf:ref}`cor-flow-of-an-autonomous-equation`: the general solution is continuous
  on an open set, and it is a flow for an autonomous equation whose solutions exist for all times.
- {prf:ref}`thm-differentiability-of-the-general-solution` and {prf:ref}`thm-higher-derivatives-of-the-general-solution`: derivatives of
  the general solution, and the variational equation.
- {prf:ref}`cor-sensitivity-equation`: the derivative with respect to a parameter.
- {prf:ref}`thm-liouville-formula-flow`: Liouville's formula for the change of volumes.
- {prf:ref}`thm-straightening-vector-fields` and {prf:ref}`cor-first-integrals-near-a-regular-point`: a vector field near a point where it
  does not vanish, and its first integrals.
- {prf:ref}`thm-nonlinear-variation-of-constants`: the Alekseev–Gröbner formula for a perturbed equation.
- {prf:ref}`ex-dependence-on-initial-values`: sharp bounds, and counterexamples for stronger claims.

**Conventions.** On this page $E$ is a Banach space over $\mathbb{R}$, for example $\mathbb{R}^n$ with any norm, and $B(E)$ is the Banach
algebra of the bounded linear operators on $E$, with the unit $1$. Intervals, solutions, and maximal solutions are those of
{prf:ref}`def-maximal-solution-ode`; the interval of the maximal solution of $x'=f(t,x)$ with the value $x$ at the time $s$ is $J(s,x)$,
and it is open by {prf:ref}`thm-maximal-solution-ode`. The closed ball of radius $r$ about $x$ is $\overline{B}(x,r)$, and
$G(\delta,K,\varepsilon,q)$ is the Grönwall bound of {prf:ref}`def-gronwall-bound`. If $f$ is a function of $t$, $x$, and $p$, then $D_xf$
and $D_pf$ are the partial derivatives with respect to $x$ and $p$ ({prf:ref}`thm-partial-derivatives`). Products of normed spaces carry
the sum of the norms.

## Continuity

:::{prf:definition} General solution
:label: def-general-solution-ode

Let $\Lambda$ be a topological space, whose points are called parameters, let $D\subseteq\mathbb{R}\times E\times\Lambda$ be open, and let
$f\colon D\to E$ be continuous. The field $f$ is *locally Lipschitz in the state* if every point of $D$ has a neighbourhood $V\subseteq D$
and a number $K\ge0$ with $\|f(t,x,p)-f(t,y,p)\|\le K\|x-y\|$ for all $(t,x,p),(t,y,p)\in V$.

In this case let $\Phi(\cdot,s,x,p)\colon J(s,x,p)\to E$ be the maximal solution of $x'=f(t,x,p)$ with the value $x$ at the time $s$, for
every $(s,x,p)\in D$. The map $\Phi\colon\Omega\to E$ on the set

$$
\Omega=\{(t,s,x,p):(s,x,p)\in D,\ t\in J(s,x,p)\}
$$

is the *general solution* of the equation. If the equation has no parameters, then $\Lambda$ consists of one point, and we write
$\Phi(t,s,x)$ and $\Omega\subseteq\mathbb{R}\times\mathbb{R}\times E$.
:::

For fixed $p$ this is the situation of {prf:ref}`thm-maximal-solution-ode`, for the open set $D_p=\{(t,x):(t,x,p)\in D\}$. The last claim
of that theorem says that

$$
J(r,\Phi(r,s,x,p),p)=J(s,x,p),\qquad\Phi(t,r,\Phi(r,s,x,p),p)=\Phi(t,s,x,p)
$$

for all $r,t\in J(s,x,p)$. We call this the *composition rule*.

:::{prf:lemma} Approximate solutions
:label: lem-approximate-solutions-ode

Let $D\subseteq\mathbb{R}\times E$, let $f\colon D\to E$ be a map, let $J$ be an interval, and let $K,\varepsilon_1,\varepsilon_2\ge0$.
Let $x,y\colon J\to E$ be differentiable maps with graphs in $D$ such that for all $t\in J$

$$
\begin{gathered}
\|x'(t)-f(t,x(t))\|\le\varepsilon_1,\qquad\|y'(t)-f(t,y(t))\|\le\varepsilon_2,\\
\|f(t,x(t))-f(t,y(t))\|\le K\|x(t)-y(t)\| .
\end{gathered}
$$

Then $\|x(t)-y(t)\|\le G\bigl(\|x(s)-y(s)\|,K,\varepsilon_1+\varepsilon_2,|t-s|\bigr)$ for all $s,t\in J$. For $K>0$ this says that

$$
\|x(t)-y(t)\|\le e^{K|t-s|}\|x(s)-y(s)\|+\frac{\varepsilon_1+\varepsilon_2}K\bigl(e^{K|t-s|}-1\bigr).
$$
:::

:::{prf:proof}
Let $u=x-y$ and $\varepsilon=\varepsilon_1+\varepsilon_2$. The triangle inequality gives $\|u'(t)\|\le K\|u(t)\|+\varepsilon$ for
$t\in J$. For $t>s$ the claim is {prf:ref}`thm-gronwall` on the interval $[s,t]$. For $t<s$ apply the same theorem to $q\mapsto u(-q)$ on
$[-s,-t]$. The derivative of this map at $q$ has the norm $\|u'(-q)\|$.
:::

If $x$ is a solution of $x'=f(t,x)$ and $y$ is a solution of $y'=g(t,y)$, the lemma applies with $\varepsilon_1=0$ and with a bound
$\varepsilon_2$ for $\|g(t,y(t))-f(t,y(t))\|$.

:::{prf:theorem} Continuity of the general solution
:label: thm-continuity-of-the-general-solution

Let $D\subseteq\mathbb{R}\times E\times\Lambda$ be open, let $f\colon D\to E$ be continuous and locally Lipschitz in the state, and let
$\Phi\colon\Omega\to E$ be the general solution of $x'=f(t,x,p)$.

1. Let $(s_0,x_0,p_0)$ be a point of $D$, let $I$ be a compact interval with $s_0\in I\subseteq J(s_0,x_0,p_0)$, and let
   $\bar x(t)=\Phi(t,s_0,x_0,p_0)$. For every $\eta>0$ there are $\delta>0$ and a neighbourhood $\Lambda_0$ of $p_0$ such that the
   following holds for all $s\in I$, $y\in\overline{B}(\bar x(s),\delta)$, and $p\in\Lambda_0$. The solution $\Phi(\cdot,s,y,p)$ is
   defined on $I$, and $\|\Phi(t,s,y,p)-\bar x(t)\|\le\eta$ for all $t\in I$.
1. The set $\Omega$ is open in $\mathbb{R}\times\mathbb{R}\times E\times\Lambda$, and $\Phi$ is continuous.
1. Let $\Lambda$ be a subset of a normed space, and suppose that every point of $D$ has a neighbourhood $V\subseteq D$ and a number
   $K\ge0$ with $\|f(t,x,p)-f(t,y,q)\|\le K(\|x-y\|+\|p-q\|)$ for all $(t,x,p),(t,y,q)\in V$. Then every point of $\Omega$ has a
   neighbourhood on which $\Phi$ is Lipschitz. In particular this holds if the equation has no parameters.
:::

:::{prf:proof}
(1) *A tube around $\bar x$.* Let $\tau\in I$. The point $(\tau,\bar x(\tau),p_0)$ has a neighbourhood in $D$ on which $f$ is bounded and
on which the Lipschitz condition holds. Since $\bar x$ is continuous, there are an open interval $I_\tau$ that contains $\tau$, a number
$r_\tau>0$, a neighbourhood $\Lambda_\tau$ of $p_0$, and numbers $K_\tau,L_\tau\ge0$ such that for all $t\in I_\tau\cap I$,
$p\in\Lambda_\tau$, and $x,y\in\overline{B}(\bar x(t),r_\tau)$

$$
(t,x,p)\in D,\quad\|f(t,x,p)\|\le L_\tau,\quad\|f(t,x,p)-f(t,y,p)\|\le K_\tau\|x-y\| .
$$

Finitely many of the intervals $I_\tau$ cover $I$. Let $r$ be the least of the numbers $r_\tau$ that belong to them, let $\Lambda_1$ be
the intersection of the sets $\Lambda_\tau$, and let $K$ and $L$ be the greatest of the numbers $K_\tau$ and $L_\tau$. Let $T$ be the set
of all $(t,x,p)$ with $t\in I$, $\|x-\bar x(t)\|\le r$, and $p\in\Lambda_1$. Then $T\subseteq D$, and on $T$ we have $\|f\|\le L$ and the
Lipschitz condition with the constant $K$.

*The choice of $\delta$ and $\Lambda_0$.* We can suppose that $\eta<r$. Let $\ell$ be the length of $I$. Choose $\delta,\varepsilon>0$
with $G(\delta,K,\varepsilon,\ell)\le\eta$. Then $\delta\le\eta$. Since $f$ is continuous and $I$ is compact, there is, by the same
argument with finitely many intervals, a neighbourhood $\Lambda_0\subseteq\Lambda_1$ of $p_0$ with
$\|f(t,\bar x(t),p)-f(t,\bar x(t),p_0)\|\le\varepsilon$ for all $t\in I$ and $p\in\Lambda_0$.

*The solutions stay in the tube.* Let $s\in I$, $y\in\overline{B}(\bar x(s),\delta)$, and $p\in\Lambda_0$. Let $z=\Phi(\cdot,s,y,p)$, and
let $\beta$ be the right end point of its interval. Let $b$ be the right end point of $I$, and let $s<b$. Let $t_1$ be the supremum of all
$t\in[s,b]$ such that $t<\beta$ and $\|z(\tau)-\bar x(\tau)\|\le r$ for all $\tau\in[s,t]$. Since $\delta<r$, we have $t_1>s$. On
$[s,t_1)$ the maps $z$ and $\bar x$ satisfy the conditions of {prf:ref}`lem-approximate-solutions-ode` for the field $f(\cdot,\cdot,p)$
with the errors $0$ and $\varepsilon$ and the constant $K$. The bound $G(\delta,K,\varepsilon,q)$ increases with $\delta$ and with
$q\ge0$. So for $t\in[s,t_1)$

$$
\|z(t)-\bar x(t)\|\le G(\delta,K,\varepsilon,\ell)\le\eta<r .
$$

Suppose that $t_1=\beta$. The map $f(t,z(t),p)$ is bounded by $L$ on $[s,\beta)$. By {prf:ref}`cor-bounded-solutions-ode`(1) the limit
$w=\lim_{t\to\beta}z(t)$ exists and $(\beta,w,p)\notin D$. But $\|w-\bar x(\beta)\|\le\eta$, so $(\beta,w,p)\in T\subseteq D$, a
contradiction. So $t_1<\beta$, and by continuity $\|z(t_1)-\bar x(t_1)\|\le\eta<r$. If $t_1<b$, the inequality $\|z-\bar x\|\le r$ would
hold on a longer interval. So $t_1=b$. This proves the claim for $t\in I$ with $t\ge s$. The claim for $t\le s$ follows by
{prf:ref}`prop-rules-for-solutions-ode`(3), applied to the field $-f(-t,x,p)$.

(2) Let $(t_0,s_0,x_0,p_0)\in\Omega$. Since $J(s_0,x_0,p_0)$ is open, it contains a compact interval $I$ with $s_0$ and $t_0$ in its
interior. Let $\eta>0$, and let $\delta$ and $\Lambda_0$ be as in (1). If $s$ is close to $s_0$, then $s\in I$ and
$\|\bar x(s)-x_0\|\le\delta/2$. If moreover $\|x-x_0\|\le\delta/2$ and $p\in\Lambda_0$, then $x\in\overline{B}(\bar x(s),\delta)$. By (1)
the point $(t,s,x,p)$ lies in $\Omega$ for all $t\in I$, and $\|\Phi(t,s,x,p)-\bar x(t)\|\le\eta$. So $\Omega$ is a neighbourhood of
$(t_0,s_0,x_0,p_0)$, and

$$
\|\Phi(t,s,x,p)-\Phi(t_0,s_0,x_0,p_0)\|\le\eta+\|\bar x(t)-\bar x(t_0)\|\le2\eta
$$

if moreover $t$ is close to $t_0$.

(3) Let $(t_0,s_0,x_0,p_0)$ and $I$ be as in (2). In the proof of (1) the numbers can be chosen such that moreover
$\|f(t,x,p)-f(t,x,q)\|\le K\|p-q\|$ for all $(t,x,p),(t,x,q)\in T$. Let $N$ be the neighbourhood of $(t_0,s_0,x_0,p_0)$ in the proof of
(2) for a number $\eta<r$. Let $(t,s,x,p)$ and $(t',s',x',p')$ be points of $N$, and let $z=\Phi(\cdot,s,x,p)$ and
$z'=\Phi(\cdot,s',x',p')$. Both maps are defined on $I$, and $(\tau,z(\tau),q),(\tau,z'(\tau),q)\in T$ for $\tau\in I$ and $q\in\{p,p'\}$.
Since $\|f\|\le L$ on $T$, the maps $z$ and $z'$ are Lipschitz on $I$ with the constant $L$. The map $z'$ satisfies

$$
\|(z')'(\tau)-f(\tau,z'(\tau),p)\|=\|f(\tau,z'(\tau),p')-f(\tau,z'(\tau),p)\|\le K\|p-p'\| .
$$

So {prf:ref}`lem-approximate-solutions-ode` for the field $f(\cdot,\cdot,p)$ gives, with $c=e^{K\ell}$,

$$
\|z(t')-z'(t')\|\le c\,\|z(s)-z'(s)\|+c\,\|p-p'\| ,
$$

because $G(\delta,K,K\|p-p'\|,q)=\delta e^{Kq}+\|p-p'\|(e^{Kq}-1)$, also for $K=0$. Here
$\|z(s)-z'(s)\|\le\|x-x'\|+\|z'(s')-z'(s)\|\le\|x-x'\|+L|s-s'|$. Together with $\|z(t)-z(t')\|\le L|t-t'|$ this shows that $\Phi$ is
Lipschitz on $N$.
:::

It follows from (2) that the right end point of $J(s,x,p)$ is a lower semicontinuous function of $(s,x,p)$, and that the left end point is
upper semicontinuous. They need not be continuous, as {prf:ref}`ex-dependence-on-initial-values`(2) shows. The number $\delta$ in (1)
depends on the length of the interval $I$. The theorem says nothing about the solutions on an unbounded interval of times; this is the
subject of [](#sec-stability-of-equilibria).

:::{prf:corollary} The flow of an autonomous equation
:label: cor-flow-of-an-autonomous-equation

Let $O\subseteq E$ be open and let $f\colon O\to E$ be locally Lipschitz. For $x\in O$ let $t\mapsto\varphi_t(x)$ be the maximal solution
of $x'=f(x)$ with the value $x$ at the time $0$, and let $J(x)$ be its interval.

1. The set of all $(t,x)$ with $x\in O$ and $t\in J(x)$ is open in $\mathbb{R}\times O$, and every point of it has a neighbourhood on
   which $(t,x)\mapsto\varphi_t(x)$ is Lipschitz. The general solution is $\Phi(t,s,x)=\varphi_{t-s}(x)$. If $r\in J(x)$, then
   $J(\varphi_r(x))=J(x)-r$, and $\varphi_t(\varphi_r(x))=\varphi_{t+r}(x)$ for all $t\in J(x)-r$.
1. If $J(x)=\mathbb{R}$ for all $x\in O$, then $\varphi$ is a flow of $\mathbb{R}$ on $O$. It is called the *flow* of the equation
   $x'=f(x)$.
1. Let $S\subseteq O$ be a set such that $[0,\infty)\subseteq J(x)$ and $\varphi_t(x)\in S$ for all $x\in S$ and $t\ge0$. Then
   $(t,x)\mapsto\varphi_t(x)$ is a semiflow on $S$.
1. Let $\psi$ be a flow of $\mathbb{R}$ on $O$ such that the limit $v(x)=\lim_{h\to0}\frac1h(\psi_h(x)-x)$ exists for all $x\in O$. If $v$
   is locally Lipschitz, then $\psi$ is the flow of $x'=v(x)$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-autonomous-solutions-ode`(1) the map $t\mapsto\varphi_{t-s}(x)$ is the maximal solution with the value $x$ at the
time $s$. So $\varphi_t(x)=\Phi(t,0,x)$, and the first claim follows from {prf:ref}`thm-continuity-of-the-general-solution` for the open
set $D=\mathbb{R}\times O$. The map $t\mapsto\varphi_{t+r}(x)$ is a maximal solution on $J(x)-r$, and it has the value $\varphi_r(x)$ at
$0$. So it is $t\mapsto\varphi_t(\varphi_r(x))$.

(2) and (3) The conditions of {prf:ref}`def-topological-flow` are part of (1).

(4) For $x\in O$ and $t\in\mathbb{R}$ we have $\frac1h(\psi_{t+h}(x)-\psi_t(x))=\frac1h(\psi_h(\psi_t(x))-\psi_t(x))\to v(\psi_t(x))$. So
$t\mapsto\psi_t(x)$ is a solution of $x'=v(x)$ on $\mathbb{R}$ with the value $x$ at $0$, and it is maximal.
:::

By {prf:ref}`cor-global-solutions-ode`(2) every Lipschitz map $f\colon E\to E$ has a flow. For smooth vector fields on manifolds the flows
are treated in {prf:ref}`cor-complete-vector-fields` and {prf:ref}`prop-smooth-global-flows`.

## Differentiability

:::{prf:theorem} Differentiability of the general solution
:label: thm-differentiability-of-the-general-solution

Let $D\subseteq\mathbb{R}\times E$ be open, and let $f\colon D\to E$ be continuous with a continuous partial derivative
$D_xf\colon D\to B(E)$. Let $\Phi\colon\Omega\to E$ be the general solution of $x'=f(t,x)$.

1. The map $\Phi$ is of class $C^1$.
1. Let $(s,x)\in D$. The derivatives $Y(t)=D_x\Phi(t,s,x)$ are the solution of the *variational equation*

   $$
   Y'(t)=D_xf(t,\Phi(t,s,x))\,Y(t)\quad\text{for }t\in J(s,x),\qquad Y(s)=1,
   $$

   in $B(E)$. So $D_x\Phi(t,s,x)=U(t,s)$, where $U$ is the propagator of the linear equation $\xi'=D_xf(t,\Phi(t,s,x))\,\xi$ on the
   interval $J(s,x)$. In particular $D_x\Phi(t,s,x)$ is invertible.
1. For all $(t,s,x)\in\Omega$

   $$
   \partial_t\Phi(t,s,x)=f(t,\Phi(t,s,x)),\qquad\partial_s\Phi(t,s,x)=-D_x\Phi(t,s,x)f(s,x).
   $$
:::

:::{prf:proof}
The field $f$ is locally Lipschitz in the state, as was shown after {prf:ref}`def-maximal-solution-ode`. Let $(s_0,x_0)\in D$, let
$\bar x(t)=\Phi(t,s_0,x_0)$, let $I$ be a compact interval with $s_0\in I\subseteq J(s_0,x_0)$, and let $\ell$ be its length. Let
$A(t)=D_xf(t,\bar x(t))$ for $t\in J(s_0,x_0)$, and let $U$ be the propagator of $\xi'=A(t)\xi$. Let $M$ and $c$ be bounds of $\|A(t)\|$
and $\|U(t,r)\|$ for $r,t\in I$. Let $0<\varepsilon\le1$. Since $D_xf$ is continuous and $I$ is compact, there is $\eta>0$ such that

$$
(t,y)\in D\quad\text{and}\quad\|D_xf(t,y)-A(t)\|\le\varepsilon\qquad\text{for all }t\in I\text{ and }y\in\overline{B}(\bar x(t),\eta).
$$

Let $\delta$ be the number of {prf:ref}`thm-continuity-of-the-general-solution`(1) for $\eta$.

(2) Let $h\in E$ with $\|h\|\le\delta$, and let $u(t)=\Phi(t,s_0,x_0+h)-\bar x(t)$ for $t\in I$. Then $\|u(t)\|\le\eta$ and

$$
u'(t)=f(t,\bar x(t)+u(t))-f(t,\bar x(t))=A(t)u(t)+g(t)
$$

with a continuous map $g$. {prf:ref}`thm-mean-value-inequality-normed`(3) on the segment from $\bar x(t)$ to $\bar x(t)+u(t)$, with
$T=A(t)$, gives $\|g(t)\|\le\varepsilon\|u(t)\|$. So $\|u'(t)\|\le(M+1)\|u(t)\|$, and {prf:ref}`thm-gronwall`, in both directions of time,
gives $\|u(t)\|\le e^{(M+1)\ell}\|h\|$ on $I$. By {prf:ref}`thm-variation-of-constants-linear`(1) we have
$u(t)=U(t,s_0)h+\int_{s_0}^tU(t,r)g(r)\,dr$, and so

$$
\|\Phi(t,s_0,x_0+h)-\Phi(t,s_0,x_0)-U(t,s_0)h\|\le\ell c\,\varepsilon\,e^{(M+1)\ell}\|h\|\qquad\text{for }\|h\|\le\delta.
$$

Since $\varepsilon$ was arbitrary and $M$, $c$, and $\ell$ do not depend on it, $\Phi(t,s_0,\cdot)$ is differentiable at $x_0$ with the
derivative $U(t,s_0)$. The other claims in (2) are {prf:ref}`prop-rules-propagator`(1) and (2).

(3) The first formula is the differential equation. Let $(t,s,x)\in\Omega$. For small $h\ne0$ the points $(s,s+h,x)$ and $(t,s+h,x)$ lie
in the open set $\Omega$, and the composition rule gives

$$
\begin{gathered}
\Phi(t,s+h,x)=\Phi(t,s,y_h),\quad\text{where}\\
y_h=\Phi(s,s+h,x)=x-\int_s^{s+h}f(r,\Phi(r,s+h,x))\,dr .
\end{gathered}
$$

Since $f$ and $\Phi$ are continuous, the integrand is close to $f(s,x)$ if $h$ is small, uniformly for $r$ between $s$ and $s+h$. So
$\frac1h(y_h-x)\to-f(s,x)$ as $h\to0$. By (2) and the chain rule $h\mapsto\Phi(t,s,y_h)$ has the derivative $-D_x\Phi(t,s,x)f(s,x)$ at
$h=0$.

(1) We show that $D_x\Phi$ is continuous on $\Omega$. Then the formulas in (3) show that all partial derivatives of $\Phi$ are continuous,
and $\Phi$ is of class $C^1$ by {prf:ref}`thm-partial-derivatives`(3). Let $(t_0,s_0,x_0)\in\Omega$, and let $I$ be chosen as above, with
$s_0$ and $t_0$ in its interior. Let $(s,x)$ be so close to $(s_0,x_0)$ that $s\in I$ and $\|x-\bar x(s)\|\le\delta$. Then
$\Phi(\cdot,s,x)$ is defined on $I$, and the coefficient $A_1(t)=D_xf(t,\Phi(t,s,x))$ satisfies $\|A_1(t)-A(t)\|\le\varepsilon$ for
$t\in I$. Let $U_1$ be the propagator of $\xi'=A_1(t)\xi$. Since $\|A_1(t)\|\le M+1$, {prf:ref}`thm-gronwall` for $t\mapsto U_1(t,s)$
gives $\|U_1(t,s)\|\le e^{(M+1)\ell}$ on $I$. By {prf:ref}`thm-variation-of-constants-linear`(2)

$$
\|U_1(t,s)-U(t,s)\|=\Bigl\|\int_s^tU(t,r)\bigl(A_1(r)-A(r)\bigr)U_1(r,s)\,dr\Bigr\|\le\ell c\,\varepsilon\,e^{(M+1)\ell}
$$

for all $t\in I$. The propagator $U$ is continuous in both variables by {prf:ref}`prop-rules-propagator`(2). So $D_x\Phi(t,s,x)=U_1(t,s)$
tends to $U(t_0,s_0)=D_x\Phi(t_0,s_0,x_0)$ as $(t,s,x)\to(t_0,s_0,x_0)$.
:::

If $x_0$ is an equilibrium of an autonomous equation $x'=f(x)$, that is, $f(x_0)=0$, then the variational equation along the constant
solution has the constant coefficient $A=Df(x_0)$. So $D\varphi_t(x_0)=e^{tA}$ for the maps $\varphi_t$ of
{prf:ref}`cor-flow-of-an-autonomous-equation`.

:::{prf:theorem} Higher derivatives
:label: thm-higher-derivatives-of-the-general-solution

Let $1\le k\le\infty$, let $D\subseteq\mathbb{R}\times E$ be open, and let $f\colon D\to E$ be of class $C^k$. Then the general solution
$\Phi\colon\Omega\to E$ of $x'=f(t,x)$ and its derivative $\partial_t\Phi$ are of class $C^k$.
:::

:::{prf:proof}
It suffices to consider $k<\infty$. The claim on $\partial_t\Phi$ follows from the first claim by {prf:ref}`prop-ck-maps`(4), because
$\partial_t\Phi(t,s,x)=f(t,\Phi(t,s,x))$. We show by induction on $k$ that $\Phi$ is of class $C^k$, for all Banach spaces $E$ and all
$f$. For $k=1$ this is {prf:ref}`thm-differentiability-of-the-general-solution`. Let $k\ge2$. Consider the equation

$$
x'=f(t,x),\qquad Y'=D_xf(t,x)\,Y
$$

in the Banach space $E\times B(E)$, for $(t,x)\in D$ and $Y\in B(E)$. Its right-hand side is of class $C^{k-1}$ by
{prf:ref}`prop-ck-maps`, because the product of operators is a bounded bilinear map. The second equation is linear in $Y$. So by
{prf:ref}`thm-linear-ode-global-solutions` and {prf:ref}`thm-differentiability-of-the-general-solution`(2) the maximal solution with the
value $(x,1)$ at the time $s$ is $t\mapsto(\Phi(t,s,x),D_x\Phi(t,s,x))$ on the interval $J(s,x)$. By the induction hypothesis the general
solution of the system is of class $C^{k-1}$. Hence $\Phi$ and $D_x\Phi$ are maps of class $C^{k-1}$ on $\Omega$. The formulas

$$
\partial_t\Phi=f(t,\Phi(t,s,x))\qquad\text{and}\qquad\partial_s\Phi=-D_x\Phi(t,s,x)f(s,x)
$$

show that $\partial_t\Phi$ and $\partial_s\Phi$ are of class $C^{k-1}$ too. The derivative $D\Phi$ is obtained from the three partial
derivatives by a bounded linear map. So it is of class $C^{k-1}$, and $\Phi$ is of class $C^k$.
:::

:::{prf:corollary} Derivative with respect to a parameter
:label: cor-sensitivity-equation

Let $P$ be a Banach space, let $D\subseteq\mathbb{R}\times E\times P$ be open, and let $f\colon D\to E$ be continuous with continuous
partial derivatives $D_xf\colon D\to B(E)$ and $D_pf\colon D\to B(P,E)$. Then the general solution $\Phi\colon\Omega\to E$ of
$x'=f(t,x,p)$ is of class $C^1$. Let $(s,x,p)\in D$, let $x(t)=\Phi(t,s,x,p)$ be the solution through this point, and let

$$
A(t)=D_xf(t,x(t),p),\qquad B(t)=D_pf(t,x(t),p)\qquad(t\in J(s,x,p)).
$$

Then $W(t)=D_p\Phi(t,s,x,p)\in B(P,E)$ is the solution of the *sensitivity equation*

$$
W'(t)=A(t)W(t)+B(t),\qquad W(s)=0,
$$

and $W(t)=\int_s^tU(t,r)B(r)\,dr$ with the propagator $U$ of $\xi'=A(t)\xi$. If $f$ is of class $C^k$ with $1\le k\le\infty$, then $\Phi$
is of class $C^k$.
:::

:::{prf:proof}
Consider the equation $(x,p)'=(f(t,x,p),0)$ on the open set $D$ of $\mathbb{R}\times(E\times P)$. In a solution the component $p$ has the
derivative $0$, so it is constant by {prf:ref}`cor-zero-derivative`. So the general solution of this equation is
$(t,s,(x,p))\mapsto(\Phi(t,s,x,p),p)$ on $\Omega$. By {prf:ref}`thm-partial-derivatives`(3), for fixed $t$, the right-hand side has the
derivative $(\xi,q)\mapsto(D_xf\,\xi+D_pf\,q,0)$ with respect to $(x,p)$, and it is continuous on $D$. So $\Phi$ is of class $C^1$ by
{prf:ref}`thm-differentiability-of-the-general-solution`, and of class $C^k$ by {prf:ref}`thm-higher-derivatives-of-the-general-solution`
if $f$ is of class $C^k$.

Let $q\in P$. By {prf:ref}`thm-differentiability-of-the-general-solution`(2) the map $t\mapsto(W(t)q,q)$ is the solution of the
variational equation with the value $(0,q)$ at $s$. So $\xi(t)=W(t)q$ satisfies $\xi'=A(t)\xi+B(t)q$ and $\xi(s)=0$. By
{prf:ref}`thm-variation-of-constants-linear`(1) $W(t)q=\int_s^tU(t,r)B(r)q\,dr$. The integral $\int_s^tU(t,r)B(r)\,dr$ exists in the
Banach space $B(P,E)$, and its value at $q$ is this vector. So

$$
W(t)=\int_s^tU(t,r)B(r)\,dr=U(t,s)\int_s^tU(s,r)B(r)\,dr ,
$$

and by the product rule $W$ is differentiable as a map to $B(P,E)$, with

$$
W'(t)=A(t)W(t)+U(t,s)U(s,t)B(t)=A(t)W(t)+B(t).
$$
:::

## Volumes and straight coordinates

:::{prf:theorem} Liouville's formula for the general solution
:label: thm-liouville-formula-flow

Let $D\subseteq\mathbb{R}\times\mathbb{R}^n$ be open with $n\ge1$, and let $f\colon D\to\mathbb{R}^n$ be continuous with a continuous
partial derivative $D_xf$. Let

$$
\operatorname{div}_xf(t,x)=\operatorname{tr}D_xf(t,x)=\sum_{i=1}^n\frac{\partial f_i}{\partial x_i}(t,x)
$$

be the *divergence* of $f$ in the state, let $\Phi$ be the general solution of $x'=f(t,x)$, and let $\lambda$ be the Lebesgue measure on
$\mathbb{R}^n$.

1. For all $(t,s,x)\in\Omega$

   $$
   \det D_x\Phi(t,s,x)=\exp\Bigl(\int_s^t\operatorname{div}_xf(r,\Phi(r,s,x))\,dr\Bigr).
   $$

1. For $s,t\in\mathbb{R}$ let $\Omega_{t,s}$ be the open set of all $x\in\mathbb{R}^n$ with $(t,s,x)\in\Omega$. The map $\Phi(t,s,\cdot)$
   is a homeomorphism of class $C^1$ from $\Omega_{t,s}$ onto $\Omega_{s,t}$ with the inverse map $\Phi(s,t,\cdot)$. For every Borel set
   $B\subseteq\Omega_{t,s}$

   $$
   \lambda(\Phi(t,s,B))=\int_B\exp\Bigl(\int_s^t\operatorname{div}_xf(r,\Phi(r,s,x))\,dr\Bigr)\,d\lambda(x).
   $$

   So the maps $\Phi(t,s,\cdot)$ preserve the measure $\lambda$ if $\operatorname{div}_xf=0$.
1. Let $C\subseteq\mathbb{R}^n$ be compact, and let $I$ be an open interval with $s\in I$ and $I\subseteq J(s,x)$ for all $x\in C$. The
   function $V(t)=\lambda(\Phi(t,s,C))$ is differentiable on $I$, and

   $$
   V'(t)=\int_{\Phi(t,s,C)}\operatorname{div}_xf(t,y)\,d\lambda(y).
   $$
:::

:::{prf:proof}
(1) This is {prf:ref}`thm-liouville-formula-linear` for the coefficient $A(r)=D_xf(r,\Phi(r,s,x))$ of the variational equation, by
{prf:ref}`thm-differentiability-of-the-general-solution`(2).

(2) By the composition rule the maps $\Phi(t,s,\cdot)$ and $\Phi(s,t,\cdot)$ are inverse to each other. They are of class $C^1$ by
{prf:ref}`thm-differentiability-of-the-general-solution`. The formula is {prf:ref}`cor-change-of-variables-for-diffeomorphisms` with the
determinant of (1), which is positive.

(3) Let $q(t,x)=\det D_x\Phi(t,s,x)$ for $t\in I$ and $x\in C$. Then $V(t)=\int_Cq(t,x)\,d\lambda(x)$ by (2), and (1) gives
$\partial_tq(t,x)=\operatorname{div}_xf(t,\Phi(t,s,x))\,q(t,x)$. This function is continuous, so it is bounded on $I'\times C$ for every
compact interval $I'\subseteq I$. By {prf:ref}`thm-integrals-with-parameter`(2) we can differentiate under the integral sign, and

$$
V'(t)=\int_C\operatorname{div}_xf(t,\Phi(t,s,x))\,q(t,x)\,d\lambda(x).
$$

By {prf:ref}`cor-change-of-variables-for-diffeomorphisms` this is the integral of $\operatorname{div}_xf(t,\cdot)$ over the compact set
$\Phi(t,s,C)$.
:::

:::{prf:theorem} Straightening theorem
:label: thm-straightening-vector-fields

Let $O\subseteq E$ be open, let $f\colon O\to E$ be of class $C^k$ with $1\le k\le\infty$, and let $x_0\in O$ with $f(x_0)\ne0$. Let
$\varphi_t$ be the maps of {prf:ref}`cor-flow-of-an-autonomous-equation`. There is a closed subspace $H$ of $E$ such that $E$ is the
direct sum of $\mathbb{R}f(x_0)$ and $H$. For every such $H$ there are $\varepsilon>0$ and an open neighbourhood $V$ of $0$ in $H$ such
that the map

$$
\psi\colon(-\varepsilon,\varepsilon)\times V\to O,\qquad\psi(\tau,y)=\varphi_\tau(x_0+y),
$$

is a homeomorphism of class $C^k$ onto an open neighbourhood $W$ of $x_0$, and its inverse map is of class $C^k$. We have
$D\psi(\tau,y)(1,0)=f(\psi(\tau,y))$. A map $x\colon J\to W$ on an interval $J$ is a solution of $x'=f(x)$ if and only if there are
$c\in\mathbb{R}$ and $y\in V$ with $x(t)=\psi(t+c,y)$ for all $t\in J$.
:::

:::{prf:proof}
By {prf:ref}`thm-hahn-banach` there is a continuous linear functional $g$ on $E$ with $g(f(x_0))=1$. Its kernel $H$ is closed, and
$v=g(v)f(x_0)+(v-g(v)f(x_0))$ for $v\in E$. So $E$ is the direct sum of $\mathbb{R}f(x_0)$ and $H$. Now let $H$ be any closed subspace
with this property, and let $g$ be the linear functional with the kernel $H$ and $g(f(x_0))=1$. Let $d>0$ be the distance from $f(x_0)$ to
$H$. If $g(v)\ne0$, then $f(x_0)-v/g(v)\in H$, so $\|v\|\ge d|g(v)|$. Hence $g$ is continuous.

The map $\psi$ is defined on an open neighbourhood of $(0,0)$ in $\mathbb{R}\times H$, and it is of class $C^k$ by
{prf:ref}`thm-higher-derivatives-of-the-general-solution`. We have $\partial_\tau\psi(\tau,y)=f(\psi(\tau,y))$. Since $\psi(0,y)=x_0+y$,
the derivative at $(0,0)$ is $D\psi(0,0)(a,h)=af(x_0)+h$. This is a bounded linear bijection from $\mathbb{R}\times H$ onto $E$ with the
bounded inverse $v\mapsto(g(v),v-g(v)f(x_0))$. By {prf:ref}`thm-inverse-function`(2) the map $\psi$ is a homeomorphism from an open
neighbourhood of $(0,0)$ onto an open neighbourhood of $x_0$, and the inverse map is of class $C^k$. We restrict $\psi$ to a product
$(-\varepsilon,\varepsilon)\times V$ in this neighbourhood, chosen such that $D\psi$ is invertible at all its points.

If $x(t)=\psi(t+c,y)$ for $t\in J$, then $x'(t)=f(x(t))$. Conversely, let $x\colon J\to W$ be a solution, and let
$(\tau(t),y(t))=\psi^{-1}(x(t))$. These functions are differentiable, and by the chain rule

$$
D\psi(\tau(t),y(t))(\tau'(t),y'(t))=x'(t)=f(x(t))=D\psi(\tau(t),y(t))(1,0).
$$

Since $D\psi(\tau(t),y(t))$ is injective, $\tau'=1$ and $y'=0$. So $y$ and $\tau(t)-t$ are constant by {prf:ref}`cor-zero-derivative`.
:::

In the coordinates $(\tau,y)$ the equation $x'=f(x)$ is $\tau'=1$, $y'=0$, and the field is constant.

:::{prf:corollary} First integrals near a regular point
:label: cor-first-integrals-near-a-regular-point

Let $O\subseteq E$ be open and let $f\colon O\to E$ be locally Lipschitz.

1. Let $W\subseteq O$ be open and let $g\colon W\to\mathbb{R}$ be of class $C^1$. The function $g$ is constant along every solution of
   $x'=f(x)$ with values in $W$ if and only if $Dg(x)f(x)=0$ for all $x\in W$. In this case $g$ is called a *first integral* of $f$ on
   $W$.
1. Let $E=\mathbb{R}^n$ with $n\ge2$, let $f$ be of class $C^k$ with $1\le k\le\infty$, and let $f(x_0)\ne0$. There are an open
   neighbourhood $W$ of $x_0$ and first integrals $g_1,\dots,g_{n-1}$ of $f$ on $W$ of class $C^k$ whose derivatives are linearly
   independent at every point of $W$, with the following property. The image $Q$ of $W$ under $q=(g_1,\dots,g_{n-1})$ is open in
   $\mathbb{R}^{n-1}$, and the first integrals of $f$ on $W$ are exactly the functions $F\circ q$ with a function $F\colon Q\to\mathbb{R}$
   of class $C^1$.
:::

:::{prf:proof}
(1) If $x$ is a solution with values in $W$, then $g\circ x$ has the derivative $Dg(x(t))f(x(t))$. So the condition implies that
$g\circ x$ is constant. Conversely, let $x\in W$. The maximal solution with the value $x$ at the time $0$ has values in $W$ on a
neighbourhood of $0$. If $g$ is constant along it, the derivative $Dg(x)f(x)$ at the time $0$ is $0$.

(2) Let $\psi\colon(-\varepsilon,\varepsilon)\times V\to W$ and $H$ be as in {prf:ref}`thm-straightening-vector-fields`. The space $H$ has
the dimension $n-1$. Let $c\colon H\to\mathbb{R}^{n-1}$ be a linear bijection, let $h\colon W\to V$ be the second component of
$\psi^{-1}$, and let $q=c\circ h$. The components $g_1,\dots,g_{n-1}$ of $q$ are of class $C^k$. By the theorem $h$ is constant along the
solutions with values in $W$, so the $g_i$ are first integrals. The derivative of $\psi^{-1}$ at a point of $W$ is a bijection from
$\mathbb{R}^n$ onto $\mathbb{R}\times H$. So $Dq(x)\colon\mathbb{R}^n\to\mathbb{R}^{n-1}$ is surjective, and this means that
$Dg_1(x),\dots,Dg_{n-1}(x)$ are linearly independent. The set $Q=c(V)$ is open.

For $F\colon Q\to\mathbb{R}$ of class $C^1$ the function $F\circ q$ is of class $C^1$ and constant along the solutions with values in $W$.
Conversely, let $g$ be a first integral of $f$ on $W$. Since $\tau\mapsto\psi(\tau,y)$ is a solution on $(-\varepsilon,\varepsilon)$ for
every $y\in V$, we have $g(\psi(\tau,y))=g(\psi(0,y))=g(x_0+y)$. So $g=F\circ q$ with $F(z)=g(x_0+c^{-1}(z))$.
:::

Near a point $x_0$ with $f(x_0)=0$ there may be only constant first integrals. For $f(x)=x$ on $\mathbb{R}^n$ all solutions $e^tx$ tend to
$0$ as $t\to-\infty$, so a first integral on a ball about $0$ is equal to its value at $0$.

## Perturbed equations

:::{prf:theorem} Alekseev–Gröbner formula
:label: thm-nonlinear-variation-of-constants

Let $D\subseteq\mathbb{R}\times E$ be open, let $f\colon D\to E$ be continuous with a continuous partial derivative $D_xf$, and let $\Phi$
be the general solution of $x'=f(t,x)$. Let $y\colon I\to E$ be a continuously differentiable map on an interval $I$ with graph in $D$,
and let

$$
g(t)=y'(t)-f(t,y(t))\qquad(t\in I).
$$

Let $s,t\in I$ be such that $t\in J(r,y(r))$ for all $r$ between $s$ and $t$. Then

$$
y(t)=\Phi(t,s,y(s))+\int_s^tD_x\Phi(t,r,y(r))\,g(r)\,dr .
$$
:::

:::{prf:proof}
For $r$ between $s$ and $t$ let $w(r)=\Phi(t,r,y(r))$. Since $\Phi$ is of class $C^1$, the chain rule and
{prf:ref}`thm-differentiability-of-the-general-solution`(3) give

$$
\begin{aligned}
w'(r)&=\partial_s\Phi(t,r,y(r))+D_x\Phi(t,r,y(r))y'(r)\\
&=D_x\Phi(t,r,y(r))\bigl(y'(r)-f(r,y(r))\bigr).
\end{aligned}
$$

So $w'(r)=D_x\Phi(t,r,y(r))g(r)$ is continuous. By {prf:ref}`lem-continuous-curves`(2) and {prf:ref}`cor-zero-derivative` we have
$w(t)-w(s)=\int_s^tw'(r)\,dr$. Here $w(t)=\Phi(t,t,y(t))=y(t)$ and $w(s)=\Phi(t,s,y(s))$.
:::

If $y$ is a solution of the perturbed equation $y'=f(t,y)+h(t,y)$, then $g(r)=h(r,y(r))$, and the formula is an integral equation for $y$.
If $f(t,x)=A(t)x$ is linear, then $D_x\Phi(t,r,x)=U(t,r)$ is the propagator, and the formula becomes that of
{prf:ref}`thm-variation-of-constants-linear`(1).

:::{prf:example} Sharp bounds and counterexamples
:label: ex-dependence-on-initial-values

1. Let $E=\mathbb{R}$, let $K>0$, and let $\delta,\varepsilon\ge0$. The solution $x(t)=0$ of $x'=Kx$ and the solution

   $$
   y(t)=\delta e^{Kt}+\frac\varepsilon K(e^{Kt}-1)
   $$

   of $y'=Ky+\varepsilon$ attain the bound of {prf:ref}`lem-approximate-solutions-ode` for $s=0$ and all $t\ge0$.
1. Let $O=\mathbb{R}^2\setminus\{(1,0)\}$ and $f(x)=(1,0)$ for $x\in O$. Then $J(x)=(-\infty,1)$ for $x=(0,0)$, but $J(x)=\mathbb{R}$ for
   $x=(0,\eta)$ with $\eta\ne0$. So the end points of the interval $J(x)$ are not continuous functions of $x$.
1. The flow of $x'=|x|$ on $\mathbb{R}$ is $\varphi_t(x)=e^tx$ for $x\ge0$ and $\varphi_t(x)=e^{-t}x$ for $x\le0$. For $t\ne0$ the map
   $\varphi_t$ is not differentiable at $0$, although $x\mapsto|x|$ is Lipschitz.
1. For the equation $x'=x(1-x)$ on $\mathbb{R}$ we have $\varphi_t(0)=0$ for all $t$, but $\varphi_t(x)\to1$ as $t\to\infty$ for every
   $x>0$. So the solutions on $[0,\infty)$ do not depend continuously on the initial value with respect to the uniform distance.
:::

:::{prf:proof}
(1) We have $y'=K\delta e^{Kt}+\varepsilon e^{Kt}=Ky+\varepsilon$ and $y(0)=\delta$. So the map $y$ satisfies the conditions of the lemma
for $f(t,x)=Kx$ with the errors $0$ and $\varepsilon$, and $|x(t)-y(t)|$ is the bound.

(2) The solution with the value $(a,b)$ at $0$ is $(a+t,b)$ as long as this is a point of $O$. For $(a,b)=(0,0)$ it tends to $(1,0)$ as
$t\to1$, so it has no extension.

(3) The given maps are solutions for a positive, a negative, and the zero initial value. The one-sided derivatives of $\varphi_t$ at $0$
are $e^t$ and $e^{-t}$.

(4) This is {prf:ref}`ex-blow-up-ode`(3) with $r=K=1$.
:::

% history

The estimate for two approximate solutions and the theorem on the continuity of the general solution are in the textbooks. Khalil compares
a solution with a solution of a perturbed equation, and he deduces that the solutions near a given one exist on the same compact interval
of times and depend continuously on the initial state and on parameters (Theorems 3.4 and 3.5 of {cite}`Khalil2002`). His proof uses a
tube around the given solution, and the proof of {prf:ref}`thm-continuity-of-the-general-solution` follows it, for Banach spaces and with
a variable initial time. Hirsch, Smale, and Devaney treat autonomous equations with a right-hand side of class $C^1$, and they prove that
the derivative of the flow in the state solves the variational equation (Sections 17.3, 17.4, and 17.6 of {cite}`HirschSmaleDevaney2004`).

Teschl writes the solution as a function of the time, the initial time, and the initial value (Section 2.4 of {cite}`Teschl2012`). He
obtains the derivatives of higher order by the induction that is used in {prf:ref}`thm-higher-derivatives-of-the-general-solution`, with the
equation for the solution and its derivative together (Theorems 2.8 to 2.11 of {cite}`Teschl2012`). Lang proves the theorem for local flows
in Banach spaces and extends it to the whole domain of the flow of an autonomous equation (Chapter IV, § 1 of {cite}`Lang1999`). The proof
of the straightening theorem is that of Teschl (Lemma 6.2 of {cite}`Teschl2012`). Hirsch, Smale, and Devaney use the same coordinates for
equations in the plane under the name flow box (Section 10.2 of {cite}`HirschSmaleDevaney2004`). Teschl calls a function whose derivative
along the field vanishes a constant of motion (Section 6.6 of {cite}`Teschl2012`). The description of all first integrals near a regular
point is derived here from the straightening theorem, and the examples at the end of the page are computed here.

Liouville considered in 1838 the determinant $u$ of the derivatives of the solutions of a system $x_i'=P_i$ with respect to the constants
on which they depend, and he found that $u'=u\sum_i\partial P_i/\partial x_i$ (pp. 347–349 of {cite}`Liouville1838`). This is the formula
of {prf:ref}`thm-liouville-formula-flow`(1). Hirsch, Smale, and Devaney call the formula for the derivative of the volume Liouville's
theorem and apply it to the Lorenz system (Section 14.2 of {cite}`HirschSmaleDevaney2004`).

Jentzen, Lindner, and Pušnik prove the Alekseev–Gröbner formula for equations in Banach spaces with an error that need only be integrable
in time {cite:p}`JentzenLindnerPusnik2019`. They describe it as a well-known tool of numerical analysis for the effect of a perturbation
on the solution, and they refer to works of Alekseev and Gröbner, which we have not seen. Their article is cited here in the version on
arXiv, and Teschl's book in the preliminary version that its author has posted.

% formalisation-note

The estimate for approximate solutions is formalised in Mathlib by Yury Kudryashov, in the file `Analysis/ODE/Gronwall.lean`. The other
linked results are in Tau Ceti, by the Tau Ceti contributors. Most of them are of two kinds. The first are for equations on a whole Banach
space with one Lipschitz constant, whose solutions exist for all times: the flow is in `Dynamics/Flow/OfLipschitz.lean`, the derivatives
with respect to the initial values are in the folder `Analysis/ODE`, and Liouville's formula is in `Dynamics/Flow/Volume.lean`. The second
are for the maximal integral curves of a continuously differentiable vector field on a manifold, for example on an open subset of a Banach
space: the domain of the flow and its differentiability are in `Geometry/Manifold/IntegralCurve/Flow.lean`, and the functions that are
constant along the curves are in `Geometry/Manifold/IntegralCurve/Monotone.lean`. The straightening theorem is formalised for spaces of
finite dimension. No formal version of the Alekseev–Gröbner formula was found.
