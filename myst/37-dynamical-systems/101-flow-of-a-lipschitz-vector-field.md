(sec-flow-of-a-lipschitz-vector-field)=
# The flow of a Lipschitz vector field

A Lipschitz vector field on a Banach space generates exactly one flow: every point moves along the integral curve that starts there, for all
positive and negative times, and its velocity is the value of the field at its place. For example, the field $v(x,y)=(-y,x)$ on the plane
generates the rotations about the origin, where the time map $\varphi_t$ is the rotation by the angle $t$, and the field $v(x)=|x|$ on the
real line generates the flow with $\varphi_t(x)=e^tx$ for $x\geq0$ and $\varphi_t(x)=e^{-t}x$ for $x<0$.

This page contains the notion of the generator of a flow ({prf:ref}`def-generator-of-a-flow`) and the theorem that every Lipschitz vector
field is the generator of exactly one flow ({prf:ref}`thm-flow-of-a-lipschitz-field`). It gives bounds for the displacement and for the
Lipschitz constants of the time maps ({prf:ref}`prop-estimates-for-lipschitz-flows`), describes the rest points and compares the flows of
two fields that agree along an orbit ({prf:ref}`prop-rest-points-and-agreeing-fields`), and computes derivatives of functions along orbits
({prf:ref}`prop-derivative-along-orbits`). A differentiable map carries one flow to another if and only if its derivative carries the one
field to the other ({prf:ref}`prop-semiconjugacy-of-lipschitz-flows`). {prf:ref}`ex-flows-of-lipschitz-fields` shows that the constants are
the best possible and that the time maps need not be differentiable.

**Conventions.** Throughout, $E$ and $F$ are real Banach spaces. Flows are flows of $\mathbb{R}$ as in {prf:ref}`def-topological-flow`, with
the time maps $\varphi_t$. A vector field on $E$ is a map $v\colon E\to E$. It is $K$-Lipschitz if $\|v(x)-v(y)\|\leq K\|x-y\|$ for all
$x,y\in E$, where $K\geq0$, and Lipschitz if this holds for some $K$. Integrals between two points are those of
{prf:ref}`def-integral-between-two-points`. Differentiability and the derivative $Df(x)$ are those of
{prf:ref}`def-differentiability-normed-spaces`. That the flow of a field of class $C^k$ is of class $C^k$ is
{prf:ref}`thm-derivative-of-a-flow`. For smooth fields on manifolds see {prf:ref}`thm-complete-fields-and-smooth-flows`.

(sec-lf-generators)=
## Generators

:::{prf:definition} Generator of a flow
:label: def-generator-of-a-flow

Let $\varphi$ be a flow of $\mathbb{R}$ on $E$ such that the trajectory $t\mapsto\varphi_t(x)$ is differentiable at $0$ for every $x\in E$.
The vector field

$$
v(x)=\frac{d}{dt}\Big|_{t=0}\varphi_t(x)
$$

is the *generator* of $\varphi$. We also say that $v$ *generates* $\varphi$.
:::

The derivative at one time determines the derivatives at all times. Indeed, $\varphi_{t+h}(x)=\varphi_h(\varphi_t(x))$, so that every
trajectory of a flow with the generator $v$ is differentiable, with $\frac{d}{dt}\varphi_t(x)=v(\varphi_t(x))$ for all $t\in\mathbb{R}$. In
other words, the trajectories are integral curves of $v$.

:::{prf:theorem} Flow of a Lipschitz vector field
:label: thm-flow-of-a-lipschitz-field

Let $v$ be a Lipschitz vector field on a real Banach space $E$. There is exactly one family of maps $\varphi_t\colon E\to E$,
$t\in\mathbb{R}$, such that for every $x\in E$

$$
\varphi_0(x)=x\qquad\text{and}\qquad\frac{d}{dt}\varphi_t(x)=v(\varphi_t(x))\quad\text{for all }t\in\mathbb{R} .
$$

The map $(t,x)\mapsto\varphi_t(x)$ is a flow of $\mathbb{R}$ on $E$, the *flow of $v$*, and it is the only flow with the generator $v$.
:::

:::{prf:proof}
The map $(t,x)\mapsto v(x)$ is a time-dependent Lipschitz vector field over $\mathbb{R}$. By
{prf:ref}`thm-integral-curves-of-time-dependent-fields` exactly one integral curve on $\mathbb{R}$ has the value $x$ at $0$, so the family
exists and is unique, and $\varphi_t=X(t,0)$, where $X$ is the evolution family. By {prf:ref}`prop-suspension-of-a-time-dependent-field`(2)
we have $X(t,s)=\varphi_{t-s}$. So $\varphi_{s+t}=X(s+t,t)\circ X(t,0)=\varphi_s\circ\varphi_t$ by {prf:ref}`thm-evolution-family`(1). The
map $(t,x)\mapsto X(t,0)x$ is continuous by {prf:ref}`thm-evolution-maps-bi-lipschitz`(2). Hence $\varphi$ is a flow, and for $t=0$ the
differential equation says that $v$ is its generator. The trajectories of any flow with the generator $v$ are integral curves of $v$ on
$\mathbb{R}$, as we have seen after {prf:ref}`def-generator-of-a-flow`. So this flow is $\varphi$.
:::

By {prf:ref}`thm-nagumo-invariant-closed-sets`, applied to $X(t,s)=\varphi_{t-s}$, a nonempty closed set $A\subseteq E$ is forward invariant
under the flow of $v$ if and only if $\liminf_{h\downarrow0}\frac1hd(p+hv(p),A)=0$ for every $p\in A$.

:::{prf:proposition} Estimates for the time maps
:label: prop-estimates-for-lipschitz-flows

Let $v$ be a $K$-Lipschitz vector field on $E$ with the flow $\varphi$, and let $t\in\mathbb{R}$ and $x,y\in E$.

1. We have $e^{-K|t|}\,\|x-y\|\leq\|\varphi_t(x)-\varphi_t(y)\|\leq e^{K|t|}\,\|x-y\|$.
1. We have $\varphi_t(x)=x+\int_0^tv(\varphi_s(x))\,ds$. If $\|v(\varphi_s(x))\|\leq M$ for all $s$ between $0$ and $t$, then
   $\|\varphi_t(x)-x\|\leq M|t|$.
1. The map $\varphi_t-\mathrm{id}_E$ is Lipschitz with the constant $e^{K|t|}-1$.
1. If $\varphi_t$ is differentiable at $x$, then $\|D\varphi_t(x)\|\leq e^{K|t|}$ and $\|D\varphi_t(x)-\mathrm{id}_E\|\leq e^{K|t|}-1$.
:::

:::{prf:proof}
Since $\varphi_t=X(t,0)$ for the evolution family $X$ of $v$, item (1) is {prf:ref}`thm-evolution-maps-bi-lipschitz`(1), and the equation in
(2) is {prf:ref}`thm-evolution-family`(2). The bound in (2) is {prf:ref}`prop-rules-for-integrals-between-two-points`(3). By (2) and (1),

$$
\begin{aligned}
\|(\varphi_t(x)-x)-(\varphi_t(y)-y)\|&=\Bigl\|\int_0^t\bigl(v(\varphi_s(x))-v(\varphi_s(y))\bigr)\,ds\Bigr\|\\
&\leq\Bigl|\int_0^tKe^{K|s|}\,ds\Bigr|\,\|x-y\|=(e^{K|t|}-1)\,\|x-y\| .
\end{aligned}
$$

This is (3). If a map $f\colon E\to E$ is $L$-Lipschitz and differentiable at $x$, then
$\|Df(x)u\|=\lim_{h\to0}\|\frac1h(f(x+hu)-f(x))\|\leq L\|u\|$ for $u\in E$. With $f=\varphi_t$ and $f=\varphi_t-\mathrm{id}_E$ this gives
(4).
:::

:::{prf:proposition} Rest points, and fields that agree along an orbit
:label: prop-rest-points-and-agreeing-fields

Let $v$ be a Lipschitz vector field on $E$ with the flow $\varphi$, and let $x\in E$ and $t\in\mathbb{R}$.

1. The point $x$ is a rest point of $\varphi$ if and only if $v(x)=0$. If $v(\varphi_s(x))=0$ for some $s\in\mathbb{R}$, then $x$ is a rest
   point.
1. Let $w$ be a second Lipschitz vector field on $E$, with the flow $\psi$. If $v(\varphi_s(x))=w(\varphi_s(x))$ for all $s$ between $0$ and
   $t$, then $\varphi_t(x)=\psi_t(x)$.
1. Let $u\in E$. If $v(x+su)=u$ for all $s$ between $0$ and $t$, then $\varphi_t(x)=x+tu$.
:::

:::{prf:proof}
Let $I$ be the closed interval with the end points $0$ and $t$. By {prf:ref}`thm-integral-curves-of-time-dependent-fields` an integral curve
on $I$ or on $\mathbb{R}$ of a Lipschitz field is determined by its value at one point.

(1) If $x$ is a rest point, then $v(x)=\frac{d}{dt}|_{t=0}\varphi_t(x)=0$. If $v(y)=0$, the constant curve with the value $y$ is an integral
curve of $v$, so $\varphi_r(y)=y$ for all $r\in\mathbb{R}$. If this holds for $y=\varphi_s(x)$, then $x=\varphi_{-s}(y)=y$, and $x$ is a
rest point.

(2) The curve $s\mapsto\varphi_s(x)$ on $I$ is an integral curve of $w$ with the value $x$ at $0$, and so is $s\mapsto\psi_s(x)$.

(3) The curve $s\mapsto x+su$ on $I$ has the derivative $u=v(x+su)$, so it is an integral curve of $v$ with the value $x$ at $0$.
:::

(sec-lf-derivatives-along-orbits)=
## Derivatives along orbits

:::{prf:proposition} Derivative along orbits
:label: prop-derivative-along-orbits

1. Let $\varphi$ be a flow of $\mathbb{R}$ on a topological space $Z$, let $f\colon Z\to F$ be a map, and let $x\in Z$, $t\in\mathbb{R}$,
   and $y\in F$. The curve $s\mapsto f(\varphi_s(x))$ has the derivative $y$ at $t$ if and only if the curve
   $s\mapsto f(\varphi_s(\varphi_t(x)))$ has the derivative $y$ at $0$.
1. Let $v$ be a Lipschitz vector field on $E$ with the flow $\varphi$, and let $f\colon E\to F$ be differentiable. Then

   $$
   \frac{d}{dt}f(\varphi_t(x))=Df(\varphi_t(x))\,v(\varphi_t(x))\qquad\text{for all }x\in E\text{ and }t\in\mathbb{R} .
   $$

   We have $f\circ\varphi_t=f$ for all $t\in\mathbb{R}$ if and only if $Df(x)v(x)=0$ for all $x\in E$.
:::

:::{prf:proof}
(1) We have $f(\varphi_s(\varphi_t(x)))=f(\varphi_{s+t}(x))$, so the difference quotients of the two curves are equal:

$$
\tfrac1h\bigl(f(\varphi_{t+h}(x))-f(\varphi_t(x))\bigr)=\tfrac1h\bigl(f(\varphi_h(\varphi_t(x)))-f(\varphi_0(\varphi_t(x)))\bigr) .
$$

(2) The formula is the chain rule ({prf:ref}`thm-chain-rule-normed`). If $Df(x)v(x)=0$ for all $x$, then $t\mapsto f(\varphi_t(x))$ has the
derivative $0$, and it is constant by {prf:ref}`cor-zero-derivative`(2). Conversely, if $f\circ\varphi_t=f$ for all $t$, then the formula
for $t=0$ gives $Df(x)v(x)=0$.
:::

A function $f$ with $f\circ\varphi_t=f$ for all $t$ is constant on every orbit. For the rotations of the plane the function $f(x,y)=x^2+y^2$
has this property.

:::{prf:proposition} Maps between flows of Lipschitz fields
:label: prop-semiconjugacy-of-lipschitz-flows

Let $v$ and $w$ be Lipschitz vector fields on $E$ and $F$ with the flows $\varphi$ and $\psi$.

1. Let $g\colon E\to F$ be differentiable. We have $g\circ\varphi_t=\psi_t\circ g$ for all $t\in\mathbb{R}$ if and only if
   $Dg(x)v(x)=w(g(x))$ for all $x\in E$.
1. For $c\in\mathbb{R}$ the flow of the field $cv$ is $t\mapsto\varphi_{ct}$. In particular $-v$ generates the reversed flow of $\varphi$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-derivative-along-orbits`(2) the curve $t\mapsto g(\varphi_t(x))$ has the derivative $Dg(\varphi_t(x))v(\varphi_t(x))$.
If the condition on the fields holds, this is $w(g(\varphi_t(x)))$. So the curve is an integral curve of $w$ with the value $g(x)$ at $0$,
and it is equal to $t\mapsto\psi_t(g(x))$. Conversely, if $g(\varphi_t(x))=\psi_t(g(x))$ for all $t$, then the derivatives at $t=0$ are
equal, which are $Dg(x)v(x)$ and $w(g(x))$.

(2) The field $cv$ is Lipschitz, and $\frac{d}{dt}\varphi_{ct}(x)=c\,v(\varphi_{ct}(x))$.
:::

:::{prf:example} Sharp constants, and fields that are not Lipschitz
:label: ex-flows-of-lipschitz-fields

1. Let $K\geq0$ and $v(x)=Kx$ on $E\neq0$. The flow is $\varphi_t(x)=e^{Kt}x$. For $t\geq0$ the upper bounds in
   {prf:ref}`prop-estimates-for-lipschitz-flows`(1), (3), and (4) are attained, and for $t\leq0$ the lower bound in (1) is.
1. The field $v(x)=|x|$ on $\mathbb{R}$ is $1$-Lipschitz. Its flow is given by $\varphi_t(x)=e^tx$ for $x\geq0$ and $\varphi_t(x)=e^{-t}x$
   for $x<0$. For $t\neq0$ the map $\varphi_t$ has different one-sided derivatives at $0$, so it is not differentiable there.
1. The maps $\varphi_t(x)=(\sqrt[3]x+t)^3$ form a flow of $\mathbb{R}$ on $\mathbb{R}$ with the generator $v(x)=3(\sqrt[3]x)^2$. This field
   is not Lipschitz near $0$. We have $v(0)=0$, but $0$ is not a rest point. The constant curve with the value $0$ and the trajectory
   $t\mapsto t^3$ are two integral curves of $v$ with the value $0$ at $0$.
:::

% history

The differential equation and the estimates are special cases of the statements on [](#sec-time-dependent-vector-fields), and the history of
the theorems on existence and uniqueness is on [](#sec-picard-lindelof). Lang treats the flow of a vector field on an open subset of a
Banach space. For a field of class $C^p$ with $p\geq1$, where the integral curves need not exist for all times, the domain of the flow is
open and the flow is of class $C^p$ there (Theorem 1.16, p. 87 of {cite}`Lang1999`). Lee calls the field of the velocities of a smooth flow
on a manifold its infinitesimal generator, and characterises the maps between two manifolds that carry one flow to another by their
derivatives (p. 210 and Proposition 9.13, p. 215 of {cite}`Lee2013`).

% formalisation-note

The formalisation links on this page point to Tau Ceti (by the Tau Ceti contributors). The flow of a Lipschitz field and the estimates are
in `TauCeti/Dynamics/Flow/OfLipschitz.lean`, the derivative along an orbit is in `Deriv.lean` in the same directory, and the generator of a
smooth flow on a manifold is in `Generator.lean` there. The statement on differentiable maps between the flows of two Lipschitz fields is
there only for smooth flows on manifolds.
