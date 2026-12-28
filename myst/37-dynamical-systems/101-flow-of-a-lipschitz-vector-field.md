(sec-flow-of-a-lipschitz-vector-field)=
# The flow of a Lipschitz vector field

A Lipschitz vector field on a Banach space generates exactly one flow: every point moves along the integral curve that starts there, for all
positive and negative times, and its velocity is the value of the field at its place. For example, a bounded linear operator $A$, regarded
as the field $v(x)=Ax$, generates the flow $\varphi_t(x)=\exp(tA)x$. In particular the field $v(x,y)=(-y,x)$ on the plane generates the
rotations about the origin, where the time map $\varphi_t$ is the rotation by the angle $t$. The field $v(x)=|x|$ on the real line, which is
Lipschitz but not differentiable at $0$, generates the flow with $\varphi_t(x)=e^tx$ for $x\geq0$ and $\varphi_t(x)=e^{-t}x$ for $x<0$.

That a Lipschitz field on a Banach space has exactly one integral curve through every point, that this curve exists for all times, and that
the distance between two integral curves of a $K$-Lipschitz field grows or shrinks in the time $t$ at most by the factor $e^{K|t|}$ is
proved on [](#sec-time-dependent-vector-fields), for fields that may also depend on the time. For a field that does not depend on the time
these curves form a flow.

This page contains the notion of the generator of a flow ({prf:ref}`def-generator-of-a-flow`), the fact that derivatives along orbits at the
time $0$ give those at all times ({prf:ref}`lem-derivatives-along-orbits-at-other-times`), and the theorem that every Lipschitz vector field
is the generator of exactly one flow ({prf:ref}`thm-flow-of-a-lipschitz-field`). It gives bounds for the displacement and for the Lipschitz
constants of the time maps ({prf:ref}`prop-estimates-for-lipschitz-flows`), describes the rest points and compares the flows of two fields
that agree along an orbit ({prf:ref}`prop-rest-points-and-agreeing-fields`), and computes derivatives of functions along orbits
({prf:ref}`prop-derivative-along-orbits`). A differentiable map carries the flow of one Lipschitz field to the flow of another if and only
if its derivative carries the one field to the other ({prf:ref}`prop-semiconjugacy-of-lipschitz-flows`).
{prf:ref}`ex-flows-of-lipschitz-fields` contains the flows named above, and shows that the constants are the best possible and that the time
maps need not be differentiable.

**Conventions.** Throughout, $E$ and $F$ are real Banach spaces. A vector field on $E$ is a map $v\colon E\to E$. It is $K$-Lipschitz if
$\|v(x)-v(y)\|\leq K\|x-y\|$ for all $x,y\in E$, where $K\geq0$, and Lipschitz if this holds for some $K$. Flows are flows of $\mathbb{R}$
as in {prf:ref}`def-topological-flow`, with the time maps $\varphi_t$, and the general notions for flows, such as invariant sets and orbits,
are those of [](#sec-flows-and-semiflows). Integrals between two points are those of {prf:ref}`def-integral-between-two-points`.
Differentiability and the derivative $Df(x)$ are those of {prf:ref}`def-differentiability-normed-spaces`. That the flow of a Lipschitz field
of class $C^k$ with $k\geq1$ is of class $C^k$ is {prf:ref}`thm-derivative-of-a-flow`. For smooth fields on manifolds see
{prf:ref}`thm-complete-fields-and-smooth-flows`.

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

The generator is also called the infinitesimal generator, or the velocity field, of the flow. Because of the equation
$\varphi_{s+t}=\varphi_s\circ\varphi_t$ a derivative along the orbits has to be computed only at the time $0$.

:::{prf:lemma} Derivatives along orbits at other times
:label: lem-derivatives-along-orbits-at-other-times

Let $\varphi$ be a flow of $\mathbb{R}$ on a topological space $Z$, let $f\colon Z\to F$ be a map, and let $x\in Z$, $t\in\mathbb{R}$, and
$y\in F$. The curve $s\mapsto f(\varphi_s(x))$ has the derivative $y$ at $t$ if and only if the curve $s\mapsto f(\varphi_s(\varphi_t(x)))$
has the derivative $y$ at $0$.
:::

:::{prf:proof}
We have $f(\varphi_s(\varphi_t(x)))=f(\varphi_{s+t}(x))$, so the difference quotients of the two curves are equal:

$$
\tfrac1h\bigl(f(\varphi_{t+h}(x))-f(\varphi_t(x))\bigr)=\tfrac1h\bigl(f(\varphi_h(\varphi_t(x)))-f(\varphi_0(\varphi_t(x)))\bigr) .
$$
:::

For $Z=E$ and the identity map $f$ the lemma says that every trajectory of a flow with the generator $v$ is differentiable, with
$\frac{d}{dt}\varphi_t(x)=v(\varphi_t(x))$ for all $t\in\mathbb{R}$. In other words, the trajectories are integral curves of $v$.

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
differential equation says that $v$ is its generator. Let $\psi$ be any flow with the generator $v$, and let $x\in E$ and $t\in\mathbb{R}$.
The curve $s\mapsto\psi_s(\psi_t(x))$ has the derivative $v(\psi_t(x))$ at $0$. By {prf:ref}`lem-derivatives-along-orbits-at-other-times`
for the identity map of $E$ the trajectory of $x$ has this derivative at $t$. Hence $\psi=\varphi$ by the uniqueness of the family.
:::

The closed sets that are forward invariant under the flow can be recognised by the field. By {prf:ref}`thm-nagumo-invariant-closed-sets`,
applied to $X(t,s)=\varphi_{t-s}$, a nonempty closed set $A\subseteq E$ is forward invariant under the flow of $v$ if and only if
$\liminf_{h\downarrow0}\frac1hd(p+hv(p),A)=0$ for every $p\in A$.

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

The flow along an orbit depends only on the values of the field on this orbit. In particular the rest points are the zeros of the field, and
an orbit with more than one point contains no zero of the field.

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
For $t=0$ there is nothing to prove in (2) and (3). Let $t\neq0$ in these items, and let $I$ be the closed interval with the end points $0$
and $t$. By {prf:ref}`thm-integral-curves-of-time-dependent-fields` an integral curve on $I$ or on $\mathbb{R}$ of a Lipschitz field is
determined by its value at one point.

(1) If $x$ is a rest point, then $v(x)=\frac{d}{dt}|_{t=0}\varphi_t(x)=0$. If $v(y)=0$, the constant curve with the value $y$ is an integral
curve of $v$, so $\varphi_r(y)=y$ for all $r\in\mathbb{R}$. If this holds for $y=\varphi_s(x)$, then $x=\varphi_{-s}(y)=y$, and $x$ is a
rest point.

(2) The curve $s\mapsto\varphi_s(x)$ on $I$ is an integral curve of $w$ with the value $x$ at $0$, and so is $s\mapsto\psi_s(x)$.

(3) The curve $s\mapsto x+su$ on $I$ has the derivative $u=v(x+su)$, so it is an integral curve of $v$ with the value $x$ at $0$.
:::

If the field is Lipschitz with the constant $K>0$, then the minimal period of a periodic orbit is at least $\frac6K$, and at least
$\frac{2\pi}K$ if $E$ is a Hilbert space ({prf:ref}`cor-periods-of-lipschitz-flows`).

(sec-lf-derivatives-along-orbits)=
## Derivatives along orbits

The derivative of a differentiable function along the orbits of a Lipschitz field is its derivative in the direction of the field.

:::{prf:proposition} Derivative along orbits
:label: prop-derivative-along-orbits

Let $v$ be a Lipschitz vector field on $E$ with the flow $\varphi$, and let $f\colon E\to F$ be differentiable. Then

$$
\frac{d}{dt}f(\varphi_t(x))=Df(\varphi_t(x))\,v(\varphi_t(x))\qquad\text{for all }x\in E\text{ and }t\in\mathbb{R} .
$$

We have $f\circ\varphi_t=f$ for all $t\in\mathbb{R}$ if and only if $Df(x)v(x)=0$ for all $x\in E$.
:::

:::{prf:proof}
The formula is the chain rule ({prf:ref}`thm-chain-rule-normed`). If $Df(x)v(x)=0$ for all $x$, then $t\mapsto f(\varphi_t(x))$ has the
derivative $0$, and it is constant by {prf:ref}`cor-zero-derivative`(2). Conversely, if $f\circ\varphi_t=f$ for all $t$, then the formula
for $t=0$ gives $Df(x)v(x)=0$.
:::

A function $f$ with $f\circ\varphi_t=f$ for all $t$ is constant on every orbit, and it is called a *first integral* of the field. For the
rotations of the plane the function $f(x,y)=x^2+y^2$ is a first integral, because $Df(x,y)(-y,x)=-2xy+2yx=0$.

Whether a differentiable map is equivariant for two flows ({prf:ref}`def-semiconjugacy-of-flows`) can also be read off from the fields.

:::{prf:proposition} Maps between flows of Lipschitz fields
:label: prop-semiconjugacy-of-lipschitz-flows

Let $v$ and $w$ be Lipschitz vector fields on $E$ and $F$ with the flows $\varphi$ and $\psi$.

1. Let $g\colon E\to F$ be differentiable. We have $g\circ\varphi_t=\psi_t\circ g$ for all $t\in\mathbb{R}$ if and only if
   $Dg(x)v(x)=w(g(x))$ for all $x\in E$.
1. For $c\in\mathbb{R}$ the flow of the field $cv$ is $t\mapsto\varphi_{ct}$. In particular $-v$ generates the reversed flow of $\varphi$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-derivative-along-orbits` the curve $t\mapsto g(\varphi_t(x))$ has the derivative $Dg(\varphi_t(x))v(\varphi_t(x))$. If
the condition on the fields holds, this is $w(g(\varphi_t(x)))$. So the curve is an integral curve of $w$ with the value $g(x)$ at $0$, and
it is equal to $t\mapsto\psi_t(g(x))$. Conversely, if $g(\varphi_t(x))=\psi_t(g(x))$ for all $t$, then the derivatives at $t=0$ are equal,
which are $Dg(x)v(x)$ and $w(g(x))$.

(2) The field $cv$ is Lipschitz, and $\frac{d}{dt}\varphi_{ct}(x)=c\,v(\varphi_{ct}(x))$.
:::

Let two Lipschitz fields on $E$ be given, one of class $C^1$ and the other differentiable. Their flows commute if and only if the Lie
bracket of the fields is zero ({prf:ref}`thm-commuting-flows`).

:::{prf:example} Sharp constants, and fields that are not Lipschitz
:label: ex-flows-of-lipschitz-fields

1. Let $A\in B(E)$. The field $v(x)=Ax$ is $\|A\|$-Lipschitz. For $x\in E$ the curve $t\mapsto\exp(tA)x$ has the value $x$ at $0$ and the
   derivative $A\exp(tA)x$ ({prf:ref}`thm-exponential-derivative`(1)), so the flow is $\varphi_t(x)=\exp(tA)x$. For $E=\mathbb{R}^2$ and
   $A(x,y)=(-y,x)$ we obtain the rotations $\varphi_t(x,y)=(x\cos t-y\sin t,\,x\sin t+y\cos t)$. For $A=K\,\mathrm{id}_E$ with $K\geq0$ and
   $E\neq0$ the flow is $\varphi_t(x)=e^{Kt}x$. In this case the upper bounds in {prf:ref}`prop-estimates-for-lipschitz-flows`(1), (3), and
   (4) are attained for $t\geq0$, and the lower bound in (1) is attained for $t\leq0$.
1. The field $v(x)=|x|$ on $\mathbb{R}$ is $1$-Lipschitz. Its flow is given by $\varphi_t(x)=e^tx$ for $x\geq0$ and $\varphi_t(x)=e^{-t}x$
   for $x<0$. For $t\neq0$ the map $\varphi_t$ has different one-sided derivatives at $0$, so it is not differentiable there.
1. The maps $\varphi_t(x)=(\sqrt[3]x+t)^3$ form a flow of $\mathbb{R}$ on $\mathbb{R}$ with the generator $v(x)=3(\sqrt[3]x)^2$. This field
   is not Lipschitz near $0$. We have $v(0)=0$, but $0$ is not a rest point. The constant curve with the value $0$ and the trajectory
   $t\mapsto t^3$ are two integral curves of $v$ with the value $0$ at $0$.
:::

% history

Lie and Engel study in their book of 1888 the groups of transformations of $n$ variables that depend analytically on one parameter. They
show that such a group, if it contains the identity, arises from the integration of a system $\frac{dx_i}{dt}=\xi_i(x_1,\dots,x_n)$, and
they write its transformations as power series in $t$ (§12, pp. 51–52 of {cite}`LieEngel1888`). The functions $\xi_i$ are the components of
an infinitesimal transformation. Every group with one parameter that contains the identity is generated by exactly one infinitesimal
transformation, and every infinitesimal transformation generates exactly one such group (Chapter 3, Sätze 1 and 2, p. 55 of
{cite}`LieEngel1888`). This is the relation between flows and their generators, for analytic fields.

The differential equation and the estimates on this page are special cases of the statements on [](#sec-time-dependent-vector-fields), and
the history of the theorems on existence and uniqueness is on [](#sec-picard-lindelof). Lang treats the flow of a vector field on an open
subset of a Banach space. For a field of class $C^p$ with $p\geq1$, where the integral curves need not exist for all times, the domain of
the flow is open and the flow is of class $C^p$ there (Theorem 1.16, pp. 87–88 of {cite}`Lang1999`). Lee calls the field of the velocities
of a smooth flow on a manifold its infinitesimal generator (p. 210 of {cite}`Lee2013`), and proves that a smooth map which relates one
smooth vector field to another also carries the flow of the first to the flow of the second (Proposition 9.13, p. 215 of {cite}`Lee2013`).
This is one direction of {prf:ref}`prop-semiconjugacy-of-lipschitz-flows`(1), for smooth fields.

% formalisation-note

The formalisation links on this page point to Tau Ceti (by the Tau Ceti contributors). The flow of a Lipschitz field, the estimates, and the
statements on rest points are in `OfLipschitz.lean` in the directory `TauCeti/Dynamics/Flow`, the derivative along an orbit is in
`Deriv.lean`, and the generator of a flow on a manifold is in `Generator.lean` there. {prf:ref}`prop-semiconjugacy-of-lipschitz-flows`(1) is
stated there only for flows on manifolds. The direction from the flows to the fields is in `Generator.lean`, for flows that are
differentiable in the time and the point together, and the direction from the fields to the flows is in
`TauCeti/Geometry/Manifold/Flow/Related.lean`, if the second field is of class $C^1$.
