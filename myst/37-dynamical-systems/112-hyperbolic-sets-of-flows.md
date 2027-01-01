(sec-hyperbolic-sets-of-flows)=
# Hyperbolic sets of flows

A hyperbolic set of a flow is a compact invariant set without rest points over which the tangent bundle splits into three invariant parts:
the direction of the flow, a part contracted exponentially in the future, and a part contracted exponentially in the past, with common
constants at all points. For example, the maps $\varphi_t(u,y,z)=(u+t,e^{-t}y,e^tz)$ form a flow on the product of the circle
$\mathbb{R}/\mathbb{Z}$ and the plane. The circle $y=z=0$ is an orbit of this flow. At its points the derivative of $\varphi_t$ fixes the
direction of the circle, multiplies the vectors in the direction of $y$ by $e^{-t}$, and multiplies those in the direction of $z$ by $e^t$.
So this circle is a hyperbolic set.

The direction of the flow is a part of its own for the following reason. The derivative of the time map $\varphi_t$ carries the velocity of
the flow at a point to the velocity at the image of the point, and on a compact invariant set without rest points the norms of the
velocities lie between two positive numbers. So the derivatives neither contract nor expand this direction exponentially. Apart from this
direction the picture is that of a hyperbolic set of a diffeomorphism ([](#sec-hyperbolic-sets)).

This page contains, as its main results, the characterisation of the stable and the unstable subspaces by the growth of tangent vectors
({prf:ref}`thm-stable-and-unstable-vectors-of-a-flow`), from which it follows that they are uniquely determined
({prf:ref}`cor-uniqueness-of-the-splitting-of-a-flow`); the theorem that a $C^1$ diffeomorphism that conjugates one flow to another carries
hyperbolic sets to hyperbolic sets ({prf:ref}`thm-conjugacy-of-hyperbolic-sets-of-flows`); the criterion for a closed orbit to be a
hyperbolic set, by the eigenvalues of the derivative along the orbit ({prf:ref}`lem-derivative-at-a-periodic-point-of-a-flow` and
{prf:ref}`thm-hyperbolic-closed-orbits`); the continuity of the splitting ({prf:ref}`thm-continuity-of-the-splitting-of-a-flow`); and the
theorem that a hyperbolic set remains hyperbolic if the generator is multiplied by a bounded positive function of class $C^1$
({prf:ref}`thm-hyperbolic-sets-and-time-changes`).

It also contains $C^1$ flows and their generators ({prf:ref}`def-continuously-differentiable-flow`), with rules for the derivatives of the
time maps ({prf:ref}`prop-derivatives-of-the-time-maps`), for the generator along the orbits and at the rest points
({prf:ref}`prop-generator-along-the-orbits` and {prf:ref}`cor-rest-points-and-the-generator`), and for the generators of rescaled and
transported flows ({prf:ref}`prop-generators-of-rescaled-and-transported-flows`); hyperbolic splittings
({prf:ref}`def-hyperbolic-splitting-of-a-flow`) and hyperbolic sets ({prf:ref}`def-hyperbolic-set-of-a-flow`); bounds for the generator
({prf:ref}`lem-bounds-for-the-generator`) and lower bounds for the derivatives ({prf:ref}`prop-lower-bounds-for-hyperbolic-flows`); reversed
and rescaled flows ({prf:ref}`prop-hyperbolic-sets-of-rescaled-flows`); tangent vectors with bounded orbits
({prf:ref}`cor-bounded-tangent-orbits-of-a-flow`) and points at which no tangent vector is contracted
({prf:ref}`cor-points-without-contraction`); closed invariant subsets ({prf:ref}`prop-closed-subsets-of-hyperbolic-sets-of-flows`) and
finite unions ({prf:ref}`prop-finite-unions-of-hyperbolic-sets-of-flows`); the independence of the metric
({prf:ref}`cor-hyperbolic-sets-of-flows-and-the-metric`); bounds for the projections onto the three parts
({prf:ref}`thm-bounded-projections-of-a-flow`); the stable and the unstable bundle ({prf:ref}`def-stable-and-unstable-bundles-of-a-flow`),
their closedness ({prf:ref}`thm-closed-bundles-of-a-flow`), and the dimensions of their fibres
({prf:ref}`cor-dimensions-of-the-splitting-of-a-flow`); time changes of a flow by a positive function
({prf:ref}`prop-time-change-of-a-flow`); and examples ({prf:ref}`ex-hyperbolic-sets-of-flows`). Flows for which a whole compact manifold is
a hyperbolic set are the subject of [](#sec-anosov-flows).

**Conventions.** Smooth manifolds, $C^1$ diffeomorphisms, continuous Riemannian metrics, and eigenvalues are those of
[](#sec-hyperbolic-sets), and hyperbolic linear maps are those of {prf:ref}`def-hyperbolic-linear-map`. Flows are flows of the real line in
the sense of {prf:ref}`def-topological-flow`, with the time maps $\varphi_t$. Invariant sets are those of {prf:ref}`def-flow-invariant-set`,
and an invariant set $\Lambda$ satisfies $\varphi_t(\Lambda)=\Lambda$ for every $t\in\mathbb{R}$ ({prf:ref}`prop-flow-invariant-sets`(2)).
Orbits and rest points are those of {prf:ref}`def-flow-orbit`. For a vector $w$ of a real vector space let
$\mathbb{R}w=\{cw:c\in\mathbb{R}\}$. If a vector space is a direct sum of several subspaces, then the *projection* onto one of them is taken
along the sum of the others. For a set $\Lambda\subseteq M$ the vector bundle $TM|_\Lambda\to\Lambda$ is the restriction of the tangent
bundle of $M$ to $\Lambda$, as on [](#sec-splitting-of-a-hyperbolic-set).

(sec-hf-flows)=
## Continuously differentiable flows

A flow on a manifold has a velocity at every point if its trajectories are differentiable. The derivatives of the time maps carry these
velocities along the orbits.

:::{prf:definition} Continuously differentiable flow, generator
:label: def-continuously-differentiable-flow

Let $M$ be a smooth manifold. A *$C^1$ flow* on $M$ is a flow $\varphi$ of $\mathbb{R}$ on $M$ for which the map $\mathbb{R}\times M\to M$,
$(t,x)\mapsto\varphi_t(x)$, is continuously differentiable. The *generator* of $\varphi$ is the family $X$ of the tangent vectors
$X(x)\in T_xM$ for $x\in M$, where $X(x)$ is the velocity of the curve $t\mapsto\varphi_t(x)$ at $t=0$.
:::

Every smooth action of $\mathbb{R}$ on $M$ is a $C^1$ flow, and its generator is a vector field ({prf:ref}`prop-smooth-global-flows`). Every
vector field on a compact smooth manifold is the generator of a smooth action ({prf:ref}`thm-complete-fields-and-smooth-flows` and
{prf:ref}`cor-complete-vector-fields`(2)).

:::{prf:proposition} Derivatives of the time maps
:label: prop-derivatives-of-the-time-maps

Let $\varphi$ be a $C^1$ flow on a smooth manifold $M$.

1. Every time map $\varphi_t$ is a $C^1$ diffeomorphism with the inverse $\varphi_{-t}$, and

   $$
   D\varphi_{s+t}(x)=D\varphi_s(\varphi_t(x))\,D\varphi_t(x)\qquad(s,t\in\mathbb{R},\ x\in M).
   $$

   In particular $D\varphi_{-t}(\varphi_t(x))$ is the inverse of $D\varphi_t(x)\colon T_xM\to T_{\varphi_t(x)}M$.
1. The map $\mathbb{R}\times TM\to TM$, $(t,(x,v))\mapsto(\varphi_t(x),D\varphi_t(x)v)$, is continuous.
:::

:::{prf:proof}
Let $\Phi\colon\mathbb{R}\times M\to M$ be the map $(t,x)\mapsto\varphi_t(x)$.

(1) The map $\varphi_t$ is the composite of the smooth map $x\mapsto(t,x)$ and $\Phi$. So it is continuously differentiable. Its inverse is
$\varphi_{-t}$ ({prf:ref}`prop-time-maps`(3)). The formula is the chain rule for $\varphi_{s+t}=\varphi_s\circ\varphi_t$, and $s=-t$ gives
the last claim.

(2) We identify $T_{(t,x)}(\mathbb{R}\times M)$ with $\mathbb{R}\times T_xM$ ({prf:ref}`prop-tangent-space-identifications`(3)). With this
identification the map $(t,(x,v))\mapsto((t,x),(0,v))$ from $\mathbb{R}\times TM$ to $T(\mathbb{R}\times M)$ is continuous
({prf:ref}`prop-tangent-map-smooth`(3) and {prf:ref}`thm-tangent-bundle-manifold`(3)). We compose it with the tangent map of $\Phi$, which
is continuous ({prf:ref}`lem-continuity-of-the-tangent-map`). By the chain rule $D\Phi(t,x)(0,v)=D\varphi_t(x)v$. So the composite is the
map in (2).
:::

The generator depends continuously on the point, and the derivatives of the time maps carry it along the orbits.

:::{prf:proposition} The generator along the orbits
:label: prop-generator-along-the-orbits

Let $\varphi$ be a $C^1$ flow on a smooth manifold $M$ with the generator $X$.

1. The map $M\to TM$, $x\mapsto(x,X(x))$, is continuous.
1. For $t\in\mathbb{R}$ and $x\in M$ the velocity of the curve $s\mapsto\varphi_s(x)$ at $s=t$ is $X(\varphi_t(x))=D\varphi_t(x)X(x)$.
:::

:::{prf:proof}
(1) Let $\Phi\colon\mathbb{R}\times M\to M$ be the map $(t,x)\mapsto\varphi_t(x)$. We identify $T_{(t,x)}(\mathbb{R}\times M)$ with
$\mathbb{R}\times T_xM$ ({prf:ref}`prop-tangent-space-identifications`(3)). With this identification the map $x\mapsto((0,x),(1,0))$ from
$M$ to $T(\mathbb{R}\times M)$ is continuous ({prf:ref}`prop-tangent-map-smooth`(3) and {prf:ref}`thm-tangent-bundle-manifold`(3)), and so
is the tangent map of $\Phi$ ({prf:ref}`lem-continuity-of-the-tangent-map`). By the chain rule $D\Phi(0,x)(1,0)=X(x)$. So the composite is
the map $x\mapsto(x,X(x))$.

(2) We have $\varphi_{t+s}(x)=\varphi_s(\varphi_t(x))=\varphi_t(\varphi_s(x))$ for $s\in\mathbb{R}$. As functions of $s$ these are three
expressions for one curve. Its velocity at $s=0$ is the velocity of $s\mapsto\varphi_s(x)$ at $s=t$ by the first expression,
$X(\varphi_t(x))$ by the second, and $D\varphi_t(x)X(x)$ by the third.
:::

:::{prf:corollary} Rest points
:label: cor-rest-points-and-the-generator

Let $\varphi$ be a $C^1$ flow on a smooth manifold $M$ with the generator $X$. A point $x\in M$ is a rest point of $\varphi$ if and only if
$X(x)=0$.
:::

:::{prf:proof}
If $x$ is a rest point, then the curve $t\mapsto\varphi_t(x)$ is constant, and $X(x)=0$. Conversely let $X(x)=0$. By
{prf:ref}`prop-generator-along-the-orbits`(2) the velocity of this curve is $0$ at all times. In a chart this says that its derivative is
$0$, and so the curve is locally constant ({prf:ref}`cor-zero-derivative`(2)). It is constant, because $\mathbb{R}$ is connected
({prf:ref}`thm-connected-subsets-line` and {prf:ref}`prop-locally-constant-connected`(1)).
:::

The operations on flows in {prf:ref}`def-operations-on-flows` lead from $C^1$ flows to $C^1$ flows.

:::{prf:proposition} Generators of rescaled and transported flows
:label: prop-generators-of-rescaled-and-transported-flows

Let $\varphi$ be a $C^1$ flow on a smooth manifold $M$ with the generator $X$.

1. For every $c\in\mathbb{R}$ the flow $t\mapsto\varphi_{ct}$ is a $C^1$ flow with the generator $cX$. In particular the reversed flow
   $\varphi^-$, with $\varphi^-_t=\varphi_{-t}$, is a $C^1$ flow with the generator $-X$.
1. Let $h\colon M\to N$ be a $C^1$ diffeomorphism onto a smooth manifold $N$, and let $\psi$ be a flow on $N$ with
   $h\circ\varphi_t=\psi_t\circ h$ for all $t\in\mathbb{R}$. Then $\psi$ is a $C^1$ flow, and its generator $Y$ satisfies
   $Y(h(x))=Dh(x)X(x)$ for all $x\in M$.
:::

:::{prf:proof}
(1) The map $(t,x)\mapsto\varphi_{ct}(x)$ is the composite of $(t,x)\mapsto(ct,x)$ and $(t,x)\mapsto\varphi_t(x)$, and the chain rule gives
the velocity at $t=0$. (2) We have $\psi_t(y)=h(\varphi_t(h^{-1}(y)))$, and so $\psi$ is a $C^1$ flow. The velocity of the curve
$t\mapsto\psi_t(h(x))=h(\varphi_t(x))$ at $t=0$ is $Dh(x)X(x)$ by the chain rule.
:::

(sec-hf-definitions)=
## Hyperbolic splittings and hyperbolic sets

For a diffeomorphism the estimates of a hyperbolic splitting have the form $C\lambda^n$ with $0<\lambda<1$. For a flow the time is a real
number, and we write $Ce^{-\kappa t}$ with $\kappa>0$. So the number $\lambda$ corresponds to $e^{-\kappa}$.

:::{prf:definition} Hyperbolic splitting of a flow
:label: def-hyperbolic-splitting-of-a-flow

Let $M$ be a smooth manifold with a continuous Riemannian metric, let $\varphi$ be a $C^1$ flow on $M$ with the generator $X$, and let
$\Lambda\subseteq M$ be an invariant set. A *hyperbolic splitting* of $\varphi$ over $\Lambda$ consists of linear subspaces $E^s_x$ and
$E^u_x$ of $T_xM$ for every $x\in\Lambda$ for which there are numbers $C>0$ and $\kappa>0$ such that the following holds for every
$x\in\Lambda$.

- (i) $T_xM=E^s_x\oplus\mathbb{R}X(x)\oplus E^u_x$.
- (ii) $D\varphi_t(x)E^s_x=E^s_{\varphi_t(x)}$ and $D\varphi_t(x)E^u_x=E^u_{\varphi_t(x)}$ for every $t\in\mathbb{R}$.
- (iii) For every $t\geq0$

  $$
  \begin{aligned}
  \|D\varphi_t(x)v\|&\leq Ce^{-\kappa t}\|v\|&&\text{for }v\in E^s_x,\\
  \|D\varphi_{-t}(x)v\|&\leq Ce^{-\kappa t}\|v\|&&\text{for }v\in E^u_x.
  \end{aligned}
  $$

We say then that the splitting has the *constant* $C$ and the *rate* $\kappa$. The space $E^s_x$ is the *stable subspace* at $x$, $E^u_x$ is
the *unstable subspace* at $x$, and $\mathbb{R}X(x)$ is the *direction of the flow* at $x$.
:::

The numbers $C$ and $\kappa$ are the same for all points of $\Lambda$, and nothing is required about the way in which the subspaces depend
on the point. The direction of the flow is invariant as well, because $D\varphi_t(x)X(x)=X(\varphi_t(x))$. At a rest point $x$ it is $0$.
Then the conditions for the integers $t\geq0$ are those of {prf:ref}`thm-hyperbolic-linear-maps`(b) for the linear map $D\varphi_1(x)$ of
$T_xM$ with $\lambda=e^{-\kappa}$, and so this map is hyperbolic with the stable subspace $E^s_x$ and the unstable subspace $E^u_x$. Such
points are excluded from the hyperbolic sets of a flow.

:::{prf:definition} Hyperbolic set of a flow
:label: def-hyperbolic-set-of-a-flow

Let $\varphi$ be a $C^1$ flow on a smooth manifold $M$ with a continuous Riemannian metric. A *hyperbolic set* of $\varphi$ is a compact
invariant set $\Lambda\subseteq M$ that contains no rest point of $\varphi$ and over which $\varphi$ has a hyperbolic splitting.
:::

The empty set is a hyperbolic set. Whether a set is hyperbolic does not depend on the metric
({prf:ref}`cor-hyperbolic-sets-of-flows-and-the-metric`), there is only one hyperbolic splitting over it
({prf:ref}`cor-uniqueness-of-the-splitting-of-a-flow`), and the subspaces depend continuously on the point
({prf:ref}`thm-continuity-of-the-splitting-of-a-flow`). The last property is often a part of the definition. It can fail if rest points are
admitted. By {prf:ref}`ex-hyperbolic-sets-of-flows`(3) there is a flow on the circle with two rest points that has a hyperbolic splitting
over the whole circle, but the dimensions of the subspaces are not locally constant. In some definitions a hyperbolic set may consist of a
set as in {prf:ref}`def-hyperbolic-set-of-a-flow` and finitely many rest points at which $D\varphi_1$ is a hyperbolic linear map.

On a compact set without rest points the generator has the following bounds. They are the reason why the direction of the flow is neither
stable nor unstable.

:::{prf:lemma} Bounds for the generator
:label: lem-bounds-for-the-generator

Let $\varphi$ be a $C^1$ flow on a smooth manifold $M$ with a continuous Riemannian metric, let $X$ be its generator, and let
$\Lambda\subseteq M$ be a compact set that contains no rest point of $\varphi$. There are $a,b>0$ with $a\leq\|X(x)\|\leq b$ for all
$x\in\Lambda$. If $\Lambda$ is moreover invariant, then

$$
\frac ab\,\|w\|\leq\|D\varphi_t(x)w\|\leq\frac ba\,\|w\|\qquad(x\in\Lambda,\ t\in\mathbb{R},\ w\in\mathbb{R}X(x)).
$$
:::

:::{prf:proof}
If $\Lambda=\varnothing$, we take $a=b=1$. Let $\Lambda\neq\varnothing$. The function $x\mapsto\|X(x)\|$ is continuous
({prf:ref}`prop-generator-along-the-orbits`(1) and {prf:ref}`prop-riemannian-metric-continuity`(2)), and it has no zero on $\Lambda$
({prf:ref}`cor-rest-points-and-the-generator`). So it has a positive minimum $a$ and a maximum $b$ on $\Lambda$
({prf:ref}`thm-extreme-values`). For $w=cX(x)$ we have $D\varphi_t(x)w=cX(\varphi_t(x))$ ({prf:ref}`prop-generator-along-the-orbits`(2)). If
$\Lambda$ is invariant, then the norm of this vector lies between $|c|a$ and $|c|b$, and so does the norm of $w$.
:::

For times of the other sign, condition (iii) of {prf:ref}`def-hyperbolic-splitting-of-a-flow` gives lower bounds, by which the vectors grow
exponentially.

:::{prf:proposition} Lower bounds for the derivatives
:label: prop-lower-bounds-for-hyperbolic-flows

Let $\varphi$ be a $C^1$ flow on a smooth manifold with a continuous Riemannian metric, and let $E^s_x$ and $E^u_x$ be a hyperbolic
splitting of $\varphi$ over an invariant set $\Lambda$, with the constant $C$ and the rate $\kappa$. For all $x\in\Lambda$ and $t\geq0$ we
have

$$
\begin{aligned}
\|D\varphi_t(x)v\|&\geq C^{-1}e^{\kappa t}\|v\|&&\text{for }v\in E^u_x,\\
\|D\varphi_{-t}(x)v\|&\geq C^{-1}e^{\kappa t}\|v\|&&\text{for }v\in E^s_x.
\end{aligned}
$$
:::

:::{prf:proof}
Let $v\in E^u_x$ and $w=D\varphi_t(x)v$. This is a vector in $E^u_{\varphi_t(x)}$, and $v=D\varphi_{-t}(\varphi_t(x))w$
({prf:ref}`prop-derivatives-of-the-time-maps`(1)). So $\|v\|\leq Ce^{-\kappa t}\|w\|$ by condition (iii). The second inequality is proved in
the same way.
:::

If the direction of time is reversed, then the stable and the unstable subspaces change places, and another unit of time changes the rate.

:::{prf:proposition} Reversed and rescaled flows
:label: prop-hyperbolic-sets-of-rescaled-flows

Let $\varphi$ be a $C^1$ flow on a smooth manifold with a continuous Riemannian metric, and let $E^s_x$ and $E^u_x$ be a hyperbolic
splitting of $\varphi$ over an invariant set $\Lambda$, with the constant $C$ and the rate $\kappa$.

1. The spaces $E^u_x$ as stable and $E^s_x$ as unstable subspaces form a hyperbolic splitting of the reversed flow $\varphi^-$ over
   $\Lambda$, with the constant $C$ and the rate $\kappa$.
1. For every $c>0$ the spaces $E^s_x$ and $E^u_x$ form a hyperbolic splitting of the flow $t\mapsto\varphi_{ct}$ over $\Lambda$, with the
   constant $C$ and the rate $c\kappa$.

So a hyperbolic set of $\varphi$ is a hyperbolic set of $\varphi^-$ and of the flow $t\mapsto\varphi_{ct}$ for every $c>0$.
:::

:::{prf:proof}
The generators of the two flows are $-X$ and $cX$, where $X$ is the generator of $\varphi$
({prf:ref}`prop-generators-of-rescaled-and-transported-flows`(1)). So the directions of the flows are the same as for $\varphi$. The three
flows have the same invariant sets and the same rest points ({prf:ref}`prop-invariance-and-change-of-time`). The other conditions are those
for $\varphi$ at the times $-t$ and $ct$. In (1) the two inequalities of condition (iii) change their places.
:::

Time changes by a function that is not constant are the subject of {prf:ref}`thm-hyperbolic-sets-and-time-changes`. They can change the
stable and the unstable subspaces ({prf:ref}`ex-hyperbolic-sets-of-flows`(1)).

(sec-hf-growth)=
## Growth of tangent vectors and uniqueness

At the points of a hyperbolic set of a diffeomorphism a tangent vector is stable if its images under the forward iterates are bounded, and
then they tend to $0$ ({prf:ref}`thm-stable-and-unstable-vectors`). For a flow the two conditions are different, because the images of
$X(x)$ are bounded but do not tend to $0$.

:::{prf:theorem} Stable and unstable vectors of a flow
:label: thm-stable-and-unstable-vectors-of-a-flow

Let $\Lambda$ be a hyperbolic set of a $C^1$ flow $\varphi$ on a smooth manifold $M$ with a continuous Riemannian metric, let $X$ be the
generator of $\varphi$, and let $E^s_x$ and $E^u_x$ be a hyperbolic splitting of $\varphi$ over $\Lambda$. Let $x\in\Lambda$ and
$v\in T_xM$.

1. We have $v\in E^s_x$ if and only if $\|D\varphi_t(x)v\|\to0$ as $t\to\infty$.
1. We have $v\in E^s_x\oplus\mathbb{R}X(x)$ if and only if the numbers $\|D\varphi_t(x)v\|$ for $t\geq0$ are bounded.
1. We have $v\in E^u_x$ if and only if $\|D\varphi_{-t}(x)v\|\to0$ as $t\to\infty$.
1. We have $v\in E^u_x\oplus\mathbb{R}X(x)$ if and only if the numbers $\|D\varphi_{-t}(x)v\|$ for $t\geq0$ are bounded.
:::

:::{prf:proof}
Let $C$ be the constant and $\kappa$ the rate of the splitting, and let $a$ and $b$ be as in {prf:ref}`lem-bounds-for-the-generator`. Let
$v=s+w+u$ with $s\in E^s_x$, $w\in\mathbb{R}X(x)$, and $u\in E^u_x$. For $t\geq0$ we have $\|D\varphi_t(x)s\|\leq C\|s\|$ and
$\|D\varphi_t(x)w\|\leq\frac ba\|w\|$.

We show first that $u=0$ if there are $B$ and $t_0\geq0$ with $\|D\varphi_t(x)v\|\leq B$ for all $t\geq t_0$. By
{prf:ref}`prop-lower-bounds-for-hyperbolic-flows`

$$
\|u\|\leq Ce^{-\kappa t}\|D\varphi_t(x)u\|\leq Ce^{-\kappa t}\Bigl(B+C\|s\|+\frac ba\|w\|\Bigr)\qquad(t\geq t_0),
$$

and the right side tends to $0$ as $t\to\infty$. So $u=0$.

(2) If $u=0$, then the numbers $\|D\varphi_t(x)v\|$ for $t\geq0$ are bounded by $C\|s\|+\frac ba\|w\|$. Conversely, if they are bounded,
then $u=0$ by the first step with $t_0=0$, and $v\in E^s_x\oplus\mathbb{R}X(x)$.

(1) If $v\in E^s_x$, then $\|D\varphi_t(x)v\|\leq Ce^{-\kappa t}\|v\|$ tends to $0$. Conversely let $\|D\varphi_t(x)v\|\to0$ as
$t\to\infty$. Then these numbers are at most $1$ for all sufficiently large $t$, and $u=0$ by the first step. By
{prf:ref}`lem-bounds-for-the-generator`

$$
\frac ab\,\|w\|\leq\|D\varphi_t(x)w\|\leq\|D\varphi_t(x)v\|+\|D\varphi_t(x)s\|\qquad(t\geq0).
$$

The right side tends to $0$, and so $w=0$ and $v\in E^s_x$.

(3) and (4) are (1) and (2) for the reversed flow and its splitting in {prf:ref}`prop-hyperbolic-sets-of-rescaled-flows`(1).
:::

The conditions on the numbers $\|D\varphi_t(x)v\|$ in this theorem do not mention the splitting, and so there is only one splitting.

:::{prf:corollary} Uniqueness of the hyperbolic splitting of a flow
:label: cor-uniqueness-of-the-splitting-of-a-flow

Let $\Lambda$ and $\Lambda'$ be hyperbolic sets of a $C^1$ flow $\varphi$ on a smooth manifold with a continuous Riemannian metric. Let
$E^s_x$ and $E^u_x$ be a hyperbolic splitting of $\varphi$ over $\Lambda$, and let $F^s_x$ and $F^u_x$ be a hyperbolic splitting of
$\varphi$ over $\Lambda'$. Then $E^s_x=F^s_x$ and $E^u_x=F^u_x$ for every $x\in\Lambda\cap\Lambda'$. In particular there is exactly one
hyperbolic splitting of $\varphi$ over $\Lambda$.
:::

:::{prf:proof}
By {prf:ref}`thm-stable-and-unstable-vectors-of-a-flow`(1) both $E^s_x$ and $F^s_x$ consist of the vectors $v\in T_xM$ with
$\|D\varphi_t(x)v\|\to0$ as $t\to\infty$. The unstable subspaces are described in the same way by
{prf:ref}`thm-stable-and-unstable-vectors-of-a-flow`(3).
:::

So we may speak of the stable and the unstable subspaces of a hyperbolic set of a flow. Unlike for diffeomorphisms
({prf:ref}`cor-uniqueness-of-the-hyperbolic-splitting`), the splitting over an invariant set that is not compact need not be unique, even if
the set contains no rest point. For the flow $\varphi_t(z)=e^{-t}z$ on $\mathbb{R}^2\setminus\{0\}$ with the usual metric and the ray
$\Lambda=\{(x,0):x>0\}$, every line $\ell\neq\mathbb{R}(1,0)$ through $0$ gives the hyperbolic splitting $E^s_z=\ell$, $E^u_z=0$ over
$\Lambda$, with the constant $1$ and the rate $1$.

:::{prf:corollary} Tangent vectors with bounded orbits
:label: cor-bounded-tangent-orbits-of-a-flow

Let $\Lambda$ be a hyperbolic set of a $C^1$ flow $\varphi$ on a smooth manifold $M$ with a continuous Riemannian metric, let $X$ be the
generator of $\varphi$, and let $x\in\Lambda$ and $v\in T_xM$. The numbers $\|D\varphi_t(x)v\|$ for $t\in\mathbb{R}$ are bounded if and only
if $v\in\mathbb{R}X(x)$.
:::

:::{prf:proof}
By {prf:ref}`thm-stable-and-unstable-vectors-of-a-flow`(2) and (4) the numbers are bounded if and only if $v$ belongs to the intersection of
$E^s_x\oplus\mathbb{R}X(x)$ and $E^u_x\oplus\mathbb{R}X(x)$. Since the sum of the three subspaces is direct, this intersection is
$\mathbb{R}X(x)$.
:::

:::{prf:corollary} Points without contraction
:label: cor-points-without-contraction

Let $\varphi$ be a $C^1$ flow on a smooth manifold $M$ with a continuous Riemannian metric, let $X$ be its generator, and let $x\in M$ be a
point with $\|D\varphi_t(x)v\|\geq\|v\|$ for all $t\in\mathbb{R}$ and $v\in T_xM$.

1. If $x$ belongs to a hyperbolic set of $\varphi$, then $T_xM=\mathbb{R}X(x)$.
1. If the dimension of $M$ is not $1$, then $x$ belongs to no hyperbolic set of $\varphi$.
:::

:::{prf:proof}
Let $x$ belong to a hyperbolic set of $\varphi$. There is no vector $v\neq0$ in $T_xM$ for which $\|D\varphi_t(x)v\|$ tends to $0$ as
$t\to\infty$ or as $t\to-\infty$. So $E^s_x=E^u_x=0$ by {prf:ref}`thm-stable-and-unstable-vectors-of-a-flow`(1) and (3), and
$T_xM=\mathbb{R}X(x)$. This is (1). Moreover $X(x)\neq0$, because $x$ is not a rest point ({prf:ref}`cor-rest-points-and-the-generator`). So
the dimension of $M$ is $1$, and this proves (2).
:::

The proof uses the hypothesis only to see that no tangent vector other than $0$ is contracted. So $T_xM=\mathbb{R}X(x)$ holds at every point
$x$ of a hyperbolic set at which no vector $v\neq0$ in $T_xM$ satisfies $\|D\varphi_t(x)v\|\to0$ as $t\to\infty$ or as $t\to-\infty$.

By {prf:ref}`cor-points-without-contraction`(2) a flow of isometries on a manifold of dimension at least $2$ has no hyperbolic set other
than the empty set (see {prf:ref}`ex-hyperbolic-sets-of-flows`(2)).

A closed invariant subset of a hyperbolic set inherits the splitting. For a union of hyperbolic sets the uniqueness of the splitting shows
that the splittings of the parts fit together.

:::{prf:proposition} Closed invariant subsets
:label: prop-closed-subsets-of-hyperbolic-sets-of-flows

Let $\varphi$ be a $C^1$ flow on a smooth manifold with a continuous Riemannian metric. Every closed invariant subset of a hyperbolic set of
$\varphi$ is a hyperbolic set of $\varphi$.
:::

:::{prf:proof}
A closed subset of a compact set is compact ({prf:ref}`prop-compact-sets`(2)), and we restrict the splitting to the points of the subset.
:::

:::{prf:proposition} Finite unions
:label: prop-finite-unions-of-hyperbolic-sets-of-flows

Let $\varphi$ be a $C^1$ flow on a smooth manifold with a continuous Riemannian metric. The union of finitely many hyperbolic sets of
$\varphi$ is a hyperbolic set of $\varphi$.
:::

:::{prf:proof}
The empty set is a hyperbolic set. So it is enough to consider two hyperbolic sets $\Lambda_1$ and $\Lambda_2$, with splittings that have
the constants $C_1$ and $C_2$ and the rates $\kappa_1$ and $\kappa_2$. Their union is compact ({prf:ref}`prop-compact-sets`(1)), invariant
({prf:ref}`prop-flow-invariant-sets`(1)), and without rest points. By {prf:ref}`cor-uniqueness-of-the-splitting-of-a-flow` the two
splittings agree at the points of $\Lambda_1\cap\Lambda_2$. So together they define subspaces at all points of the union. Condition (ii) of
{prf:ref}`def-hyperbolic-splitting-of-a-flow` holds, because $\Lambda_1$ and $\Lambda_2$ are invariant, and condition (iii) holds with the
constant $\max(C_1,C_2)$ and the rate $\min(\kappa_1,\kappa_2)$.
:::

(sec-hf-conjugacy)=
## Conjugacy and change of the metric

A $C^1$ diffeomorphism that conjugates one flow to another carries the tangent vectors along an orbit of the first flow to tangent vectors
along an orbit of the second one. On a compact set it changes their norms by bounded factors only, and such factors do not matter for
exponential estimates.

:::{prf:theorem} Conjugacy
:label: thm-conjugacy-of-hyperbolic-sets-of-flows

Let $M$ and $N$ be smooth manifolds with continuous Riemannian metrics, let $\varphi$ be a $C^1$ flow on $M$, and let $\psi$ be a flow on
$N$. Let $h\colon M\to N$ be a $C^1$ diffeomorphism with $h\circ\varphi_t=\psi_t\circ h$ for all $t\in\mathbb{R}$. Then $\psi$ is a $C^1$
flow. If $\Lambda$ is a hyperbolic set of $\varphi$ with the stable subspaces $E^s_x$ and the unstable subspaces $E^u_x$, then $h(\Lambda)$
is a hyperbolic set of $\psi$, and its stable and unstable subspaces at $h(x)$ are $Dh(x)E^s_x$ and $Dh(x)E^u_x$ for every $x\in\Lambda$.
Every rate of the splitting over $\Lambda$ is also a rate of the splitting over $h(\Lambda)$.
:::

:::{prf:proof}
By {prf:ref}`prop-generators-of-rescaled-and-transported-flows`(2) the flow $\psi$ is a $C^1$ flow with the generator $Y$ that satisfies
$Y(h(x))=Dh(x)X(x)$, where $X$ is the generator of $\varphi$. The set $h(\Lambda)$ is compact ({prf:ref}`prop-compact-sets`(3)), and it is
invariant under $\psi$ ({prf:ref}`prop-orbits-under-semiconjugacies`(2)). It contains no rest point
({prf:ref}`cor-rest-points-and-the-generator`), because $Dh(x)$ is injective and $X(x)\neq0$ for $x\in\Lambda$. The chain rule gives

$$
D\psi_t(h(x))\,Dh(x)=Dh(\varphi_t(x))\,D\varphi_t(x)\qquad(x\in\Lambda,\ t\in\mathbb{R}).
$$

Let $F^s_{h(x)}=Dh(x)E^s_x$ and $F^u_{h(x)}=Dh(x)E^u_x$ for $x\in\Lambda$. Since $Dh(x)$ is bijective, $T_{h(x)}N$ is the direct sum of
$F^s_{h(x)}$, $\mathbb{R}Y(h(x))$, and $F^u_{h(x)}$. By the displayed equation
$D\psi_t(h(x))F^s_{h(x)}=Dh(\varphi_t(x))E^s_{\varphi_t(x)}=F^s_{\psi_t(h(x))}$, and the same holds for the unstable subspaces. Let $C$ be
the constant and $\kappa$ a rate of the splitting over $\Lambda$. By {prf:ref}`lem-bounded-derivatives-on-compact-sets`, for $h$ on
$\Lambda$ and for $h^{-1}$ on $h(\Lambda)$, there are $A,B>0$ with $\|Dh(x)v\|\leq A\|v\|$ and $\|v\|\leq B\|Dh(x)v\|$ for all $x\in\Lambda$
and $v\in T_xM$. For $v\in E^s_x$, $w=Dh(x)v$, and $t\geq0$ we get

$$
\|D\psi_t(h(x))w\|\leq A\|D\varphi_t(x)v\|\leq ACe^{-\kappa t}\|v\|\leq ABCe^{-\kappa t}\|w\| .
$$

The same computation with $-t$ in place of $t$ applies to $v\in E^u_x$.
:::

For the identity of a manifold with two metrics this gives the independence of the metric.

:::{prf:corollary} Independence of the metric
:label: cor-hyperbolic-sets-of-flows-and-the-metric

Let $\varphi$ be a $C^1$ flow on a smooth manifold $M$, and let two continuous Riemannian metrics on $M$ be given. A set
$\Lambda\subseteq M$ is a hyperbolic set of $\varphi$ for the first metric if and only if it is one for the second metric, and then its
stable and unstable subspaces and its rates are the same for both.
:::

:::{prf:proof}
We apply {prf:ref}`thm-conjugacy-of-hyperbolic-sets-of-flows` to $N=M$ with the second metric, $\psi=\varphi$, and $h=\mathrm{id}_M$. This
gives one implication, with the same subspaces and with every rate for the first metric as a rate for the second one. The converse follows
if the two metrics are exchanged.
:::

(sec-hf-closed-orbits)=
## Closed orbits

Let $\varphi$ be a $C^1$ flow with the generator $X$, let $p$ be a point that is not a rest point, and let $\varphi_T(p)=p$ for some $T>0$.
The number $T$ is a period of $p$. The orbit of $p$ is the compact set $\{\varphi_t(p):0\leq t\leq T\}$, and it is called a periodic orbit
or a closed orbit. Periodic orbits and their periods are the subject of [](#sec-periodic-orbits-of-flows), where a closed orbit is a
periodic orbit together with one of its positive periods ({prf:ref}`def-closed-orbit-of-a-flow`). Here it is the orbit alone, because by
{prf:ref}`thm-hyperbolic-closed-orbits` the choice of the period does not matter for the question whether the orbit is a hyperbolic set.

The derivative of $\varphi_T$ maps the tangent space at $p$ to itself and fixes the velocity $X(p)$. So $1$ is always one of its
eigenvalues. The orbit is a hyperbolic set if this eigenvalue is simple and no other complex eigenvalue has absolute value $1$, and only
then.

:::{prf:lemma} The derivative at a periodic point
:label: lem-derivative-at-a-periodic-point-of-a-flow

Let $\varphi$ be a $C^1$ flow on a smooth manifold $M$ with the generator $X$, let $p\in M$ be a point with $X(p)\neq0$, that is, a point
that is not a rest point ({prf:ref}`cor-rest-points-and-the-generator`), and let $T\in\mathbb{R}$ be a number with $\varphi_T(p)=p$. Let
$V=T_pM$ and $L=D\varphi_T(p)\colon V\to V$. Then $LX(p)=X(p)$, and the characteristic polynomials in $\mathbb{R}[t]$ satisfy

$$
\chi_L=(t-1)\,\chi_{\bar L}
$$

for the linear map $\bar L$ of $V/\mathbb{R}X(p)$ with $\bar L(v+\mathbb{R}X(p))=Lv+\mathbb{R}X(p)$.
:::

:::{prf:proof}
By {prf:ref}`prop-generator-along-the-orbits`(2) we have $LX(p)=X(\varphi_T(p))=X(p)$. Since $X(p)\neq0$, there is a basis of $V$ that
begins with $X(p)$. The first column of the matrix of $L$ is $(1,0,\dots,0)$, and if we delete the first row and the first column, we get a
matrix of $\bar L$. The expansion of the determinant by the first column ({prf:ref}`thm-laplace-expansion`) gives the equation.
:::

:::{prf:theorem} Hyperbolic closed orbits
:label: thm-hyperbolic-closed-orbits

Let $\varphi$ be a $C^1$ flow on a smooth manifold $M$ with a continuous Riemannian metric, and let $X$ be its generator. Let $p\in M$ be a
point that is not a rest point, let $T>0$ be a number with $\varphi_T(p)=p$, and let $\gamma=\{\varphi_t(p):t\in\mathbb{R}\}$. Let $V=T_pM$
and $L=D\varphi_T(p)\colon V\to V$, and let $\bar L$ be the linear map of $V/\mathbb{R}X(p)$ in
{prf:ref}`lem-derivative-at-a-periodic-point-of-a-flow`. The following conditions are equivalent.

- (a) The orbit $\gamma$ is a hyperbolic set of $\varphi$.
- (b) The number $1$ is a simple zero of the characteristic polynomial of $L$, and no other complex zero of this polynomial has absolute
  value $1$.
- (c) The linear map $\bar L$ is hyperbolic.

In this case

$$
\begin{aligned}
E^s_p&=\{v\in V:L^nv\to0\text{ as }n\to\infty\},\\
E^u_p&=\{v\in V:L^{-n}v\to0\text{ as }n\to\infty\}.
\end{aligned}
$$
:::

:::{prf:proof}
We have $X(p)\neq0$ ({prf:ref}`cor-rest-points-and-the-generator`), and $LX(p)=X(p)$ by
{prf:ref}`lem-derivative-at-a-periodic-point-of-a-flow`. The map $L$ is bijective, and so is $\bar L$. For $n\in\mathbb{Z}$ we have
$\varphi_{nT}(p)=p$ and $L^n=D\varphi_{nT}(p)$.

*(b) and (c) are equivalent.* We have $\chi_L=(t-1)\chi_{\bar L}$ by {prf:ref}`lem-derivative-at-a-periodic-point-of-a-flow`. So (b) says
that $\chi_{\bar L}$ has no complex zero of absolute value $1$, and this is (c).

*(a) implies (c).* Let $C$ be the constant and $\kappa$ the rate of the splitting over $\gamma$. The map $L$ sends $E^s_p$ and $E^u_p$ onto
themselves. So it restricts to a linear bijection $L_0$ of $V_0=E^s_p\oplus E^u_p$, which satisfies condition (b) of
{prf:ref}`thm-hyperbolic-linear-maps` with $S=E^s_p$, $U=E^u_p$, and $\lambda=e^{-\kappa T}$, and which is therefore hyperbolic. The map
$V_0\to V/\mathbb{R}X(p)$, $v\mapsto v+\mathbb{R}X(p)$, is bijective and carries $L_0$ to $\bar L$. So $\bar L$ is hyperbolic.

*(c) implies (a).* Let $W=(L-1)(V)$. This subspace is mapped into itself by $L$. If $(L-1)v\in\mathbb{R}X(p)$ for some $v\in V$, then
$\bar L$ fixes $v+\mathbb{R}X(p)$, and since $1$ is not an eigenvalue of $\bar L$, we have $v\in\mathbb{R}X(p)$ and $(L-1)v=0$. This shows
that $\ker(L-1)=\mathbb{R}X(p)$ and that $W\cap\mathbb{R}X(p)=0$. So $\dim W=\dim V-1$, and $V=\mathbb{R}X(p)\oplus W$. The map
$W\to V/\mathbb{R}X(p)$, $v\mapsto v+\mathbb{R}X(p)$, is bijective and carries $L|_W$ to $\bar L$. So $L|_W$ is a hyperbolic linear
bijection of $W$. Let $S$ and $U$ be its stable and its unstable subspace, with $C_0>0$ and $0<\lambda<1$ as in
{prf:ref}`thm-hyperbolic-linear-maps`(b), so that $V=S\oplus\mathbb{R}X(p)\oplus U$. For $v=cX(p)+w$ with $w\in W$ we have $L^nv=cX(p)+L^nw$
for all $n\in\mathbb{Z}$. So by {prf:ref}`thm-hyperbolic-linear-maps`

$$
S=\{v\in V:L^nv\to0\text{ as }n\to\infty\},\qquad U=\{v\in V:L^{-n}v\to0\text{ as }n\to\infty\}.
$$

If $\varphi_r(p)=p$ for some $r\in\mathbb{R}$, then $D\varphi_r(p)$ commutes with $L$, because $\varphi_r$ commutes with $\varphi_T$. So
$D\varphi_r(p)S=S$ and $D\varphi_r(p)U=U$. Hence for $q=\varphi_t(p)\in\gamma$ the subspaces

$$
E^s_q=D\varphi_t(p)S\qquad\text{and}\qquad E^u_q=D\varphi_t(p)U
$$

of $T_qM$ depend only on $q$ and not on the choice of $t$. We show that they form a hyperbolic splitting over $\gamma$. Conditions (i) and
(ii) of {prf:ref}`def-hyperbolic-splitting-of-a-flow` follow from {prf:ref}`prop-derivatives-of-the-time-maps`(1) and
{prf:ref}`prop-generator-along-the-orbits`(2). For (iii) we use that there is $A\geq1$ with

$$
A^{-1}\|w\|\leq\|D\varphi_r(p)w\|\leq A\|w\|\qquad(0\leq r\leq T,\ w\in V).
$$

It exists, because the pairs $(r,w)$ with $0\leq r\leq T$ and $\|w\|=1$ form a compact set ({prf:ref}`thm-finite-dimensional-norms` and
{prf:ref}`thm-heine-borel`(3)), and $(r,w)\mapsto\|D\varphi_r(p)w\|$ is a continuous function without zeros on this set
({prf:ref}`prop-derivatives-of-the-time-maps`(2) and {prf:ref}`prop-riemannian-metric-continuity`(2), and {prf:ref}`thm-extreme-values`).
Let $q\in\gamma$. We have $q=\varphi_r(p)$ with $0\leq r<T$. Let $v\in E^s_q$, so that $v=D\varphi_r(p)w$ with $w\in S$, and let $t\geq0$.
We write $r+t=nT+r'$ with an integer $n\geq0$ and $0\leq r'<T$. Then $n>\frac tT-1$, and

$$
\|D\varphi_t(q)v\|=\|D\varphi_{r'}(p)L^nw\|\leq AC_0\lambda^n\|w\|\leq A^2C_0\lambda^n\|v\|\leq A^2C_0\lambda^{-1}\lambda^{t/T}\|v\| .
$$

This is the first estimate, with the rate $\kappa=-\frac1T\log\lambda$. For $v=D\varphi_r(p)w$ with $w\in U$ we write $r-t=-nT+r'$ with an
integer $n\geq0$ and $0\leq r'<T$. Again $n>\frac tT-1$, and $D\varphi_{-t}(q)v=D\varphi_{r'}(p)L^{-n}w$ gives the second estimate. The set
$\gamma$ is invariant ({prf:ref}`prop-flow-orbits`(1)). It is the image of $[0,T]$ under the continuous map $t\mapsto\varphi_t(p)$, and so
it is compact ({prf:ref}`prop-compact-sets`(3)). It contains no rest point ({prf:ref}`cor-rest-points-and-the-generator`), because
$X(\varphi_t(p))=D\varphi_t(p)X(p)\neq0$ for all $t\in\mathbb{R}$. So (a) holds.

By {prf:ref}`cor-uniqueness-of-the-splitting-of-a-flow` the splitting that we have constructed is the only one, and its subspaces at $p$ are
$S$ and $U$. This is the last claim.
:::

A closed orbit with these properties is called a *hyperbolic closed orbit*. The number $T$ in the theorem can be any positive period of $p$
and not only the smallest one. The point $p$ is a fixed point of the diffeomorphism $\varphi_T$, but never a hyperbolic one, because $1$ is
an eigenvalue of $L$.

(sec-hf-continuity)=
## Continuity of the splitting

At the points of a hyperbolic set the norms of the three components of a tangent vector are bounded by a constant multiple of the norm of
the vector, with the same constant at all points. So the angles between the three parts do not become arbitrarily small. This follows from
the exponential estimates, before anything is known about the continuity of the splitting.

:::{prf:theorem} Bounded projections
:label: thm-bounded-projections-of-a-flow

Let $\Lambda$ be a hyperbolic set of a $C^1$ flow $\varphi$ on a smooth manifold $M$ with a continuous Riemannian metric, and let $X$ be the
generator of $\varphi$. There is a number $D>0$ such that for all $x\in\Lambda$, $s\in E^s_x$, $w\in\mathbb{R}X(x)$, and $u\in E^u_x$ the
vector $v=s+w+u$ satisfies

$$
\|s\|\leq D\|v\|,\qquad\|w\|\leq D\|v\|,\qquad\text{and}\qquad\|u\|\leq D\|v\| .
$$
:::

:::{prf:proof}
Let $C$ be the constant and $\kappa$ the rate of the splitting, let $a$ and $b$ be as in {prf:ref}`lem-bounds-for-the-generator`, and let
$\beta=\frac ba$. We choose $t>0$ with $C^{-1}e^{\kappa t}\geq C+2\beta+1$. The maps $\varphi_t$ and $\varphi_{-t}$ are continuously
differentiable ({prf:ref}`prop-derivatives-of-the-time-maps`(1)). So by {prf:ref}`lem-bounded-derivatives-on-compact-sets` there is $A>0$
with $\|D\varphi_t(x)v\|\leq A\|v\|$ and $\|D\varphi_{-t}(x)v\|\leq A\|v\|$ for all $x\in\Lambda$ and $v\in T_xM$. Let $v=s+w+u$ be as in
the theorem. Then

$$
\|D\varphi_{\pm t}(x)w\|\leq\beta\|w\|\leq\beta\bigl(\|v\|+\|s\|+\|u\|\bigr).
$$

With {prf:ref}`prop-lower-bounds-for-hyperbolic-flows` we get

$$
\begin{aligned}
C^{-1}e^{\kappa t}\|u\|&\leq\|D\varphi_t(x)(v-s-w)\|\leq A\|v\|+C\|s\|+\beta\bigl(\|v\|+\|s\|+\|u\|\bigr),\\
C^{-1}e^{\kappa t}\|s\|&\leq\|D\varphi_{-t}(x)(v-u-w)\|\leq A\|v\|+C\|u\|+\beta\bigl(\|v\|+\|s\|+\|u\|\bigr).
\end{aligned}
$$

The sum of the two inequalities is

$$
C^{-1}e^{\kappa t}\bigl(\|s\|+\|u\|\bigr)\leq2(A+\beta)\|v\|+(C+2\beta)\bigl(\|s\|+\|u\|\bigr),
$$

and by the choice of $t$ it follows that $\|s\|+\|u\|\leq2(A+\beta)\|v\|$. So $\|w\|\leq(1+2(A+\beta))\|v\|$, and the claim holds with
$D=1+2(A+\beta)$.
:::

The stable vectors at all points of $\Lambda$ form a subset of the tangent bundle, and so do the unstable vectors. The continuity of the
splitting is a property of these sets and of the corresponding sets that include the direction of the flow.

:::{prf:definition} Stable, unstable, and weak bundles
:label: def-stable-and-unstable-bundles-of-a-flow

Let $\varphi$ be a $C^1$ flow on a smooth manifold $M$ with a continuous Riemannian metric, let $X$ be its generator, and let $E^s_x$ and
$E^u_x$ be a hyperbolic splitting of $\varphi$ over an invariant set $\Lambda$. The sets

$$
\begin{aligned}
E^s_\Lambda&=\{(x,v)\in TM:x\in\Lambda,\ v\in E^s_x\},\\
E^u_\Lambda&=\{(x,v)\in TM:x\in\Lambda,\ v\in E^u_x\}
\end{aligned}
$$

are the *stable bundle* and the *unstable bundle* of the splitting. The spaces $E^{0s}_x=E^s_x\oplus\mathbb{R}X(x)$ and
$E^{0u}_x=E^u_x\oplus\mathbb{R}X(x)$ are the *weak stable subspace* and the *weak unstable subspace* at $x$. The *weak stable bundle*
$E^{0s}_\Lambda$ and the *weak unstable bundle* $E^{0u}_\Lambda$ are defined with them in the same way.
:::

To distinguish them from the weak ones, $E^s_x$ and $E^u_x$ are also called the *strong* stable and unstable subspaces. If $\Lambda$ is a
hyperbolic set, then by {prf:ref}`thm-stable-and-unstable-vectors-of-a-flow`(2) the vectors in $E^{0s}_x$ are the tangent vectors at $x$
whose images in the future are bounded.

The following theorem describes the stable vectors of a hyperbolic set by inequalities between continuous functions, with constants that are
the same for all vectors and all points. Such inequalities are preserved under limits.

:::{prf:theorem} The stable and the unstable bundle are closed
:label: thm-closed-bundles-of-a-flow

Let $\Lambda$ be a hyperbolic set of a $C^1$ flow $\varphi$ on a smooth manifold $M$ with a continuous Riemannian metric, and let its
splitting have the constant $C$ and the rate $\kappa$.

1. For every $x\in\Lambda$

   $$
   E^s_x=\{v\in T_xM:\|D\varphi_t(x)v\|\leq Ce^{-\kappa t}\|v\|\text{ for every }t\geq0\}.
   $$

1. The sets $E^s_\Lambda$ and $E^u_\Lambda$ are closed in $TM$.
:::

:::{prf:proof}
(1) The vectors in $E^s_x$ satisfy the inequalities by {prf:ref}`def-hyperbolic-splitting-of-a-flow`. If $v$ satisfies them, then
$\|D\varphi_t(x)v\|\to0$ as $t\to\infty$, and $v\in E^s_x$ by {prf:ref}`thm-stable-and-unstable-vectors-of-a-flow`(1).

(2) The set $\Lambda$ is compact, and so it is closed in the Hausdorff space $M$ ({prf:ref}`thm-compact-sets-hausdorff`(2)). By (1) the set
$E^s_\Lambda$ is the intersection of the inverse image of $\Lambda$ under the continuous projection $TM\to M$ with the sets
$\{(x,v)\in TM:\|D\varphi_t(x)v\|\leq Ce^{-\kappa t}\|v\|\}$ for $t\geq0$. These are closed, because $(x,v)\mapsto D\varphi_t(x)v$ and the
norm on $TM$ are continuous ({prf:ref}`prop-derivatives-of-the-time-maps`(2) and {prf:ref}`prop-riemannian-metric-continuity`(2)). By
{prf:ref}`prop-hyperbolic-sets-of-rescaled-flows`(1) the set $E^u_\Lambda$ is the stable bundle of the splitting for the reversed flow, and
so it is closed as well.
:::

For the continuity of the splitting we use that two complementary families of subspaces of the fibres of a vector bundle depend continuously
on the point if each of them forms a closed set ({prf:ref}`thm-complementary-families-of-subspaces`). The families are $E^s_x$ and
$E^{0u}_x$, and also $E^u_x$ and $E^{0s}_x$.

:::{prf:theorem} Continuity of the splitting of a flow
:label: thm-continuity-of-the-splitting-of-a-flow

Let $\Lambda$ be a hyperbolic set of a $C^1$ flow $\varphi$ on a smooth manifold $M$ with a continuous Riemannian metric, and let $X$ be the
generator of $\varphi$.

1. The weak bundles $E^{0s}_\Lambda$ and $E^{0u}_\Lambda$ are closed in $TM$.
1. For $x\in\Lambda$ let $P^s_x$, $P^0_x$, and $P^u_x$ be the projections of $T_xM$ onto $E^s_x$, $\mathbb{R}X(x)$, and $E^u_x$. The maps
   $P^s,P^0,P^u\colon TM|_\Lambda\to TM|_\Lambda$ that agree with these projections at the points $x\in\Lambda$ are homomorphisms of vector
   bundles. In particular they are continuous.
:::

:::{prf:proof}
Let $C$ be the constant of the splitting, let $a$ and $b$ be as in {prf:ref}`lem-bounds-for-the-generator`, let $D$ be as in
{prf:ref}`thm-bounded-projections-of-a-flow`, and let $B=\bigl(C+\frac ba\bigr)D$.

(1) Let $x\in\Lambda$. If $v=s+w$ with $s\in E^s_x$ and $w\in\mathbb{R}X(x)$, then $\|D\varphi_t(x)v\|\leq C\|s\|+\frac ba\|w\|\leq B\|v\|$
for every $t\geq0$. Together with {prf:ref}`thm-stable-and-unstable-vectors-of-a-flow`(2) this shows that

$$
E^{0s}_x=\{v\in T_xM:\|D\varphi_t(x)v\|\leq B\|v\|\text{ for every }t\geq0\}.
$$

The set $\Lambda$ is closed in $M$ ({prf:ref}`thm-compact-sets-hausdorff`(2)), and the functions $(x,v)\mapsto\|D\varphi_t(x)v\|$ are
continuous on $TM$ ({prf:ref}`prop-derivatives-of-the-time-maps`(2) and {prf:ref}`prop-riemannian-metric-continuity`(2)). So
$E^{0s}_\Lambda$ is an intersection of closed sets. The set $E^{0u}_\Lambda$ is the weak stable bundle for the reversed flow
({prf:ref}`prop-hyperbolic-sets-of-rescaled-flows`(1)), and so it is closed as well.

(2) The sets $E^s_\Lambda$ and $E^u_\Lambda$ are closed in $TM$ by {prf:ref}`thm-closed-bundles-of-a-flow`(2). All four sets are contained
in $TM|_\Lambda$, and hence closed in it. We have $T_xM=E^s_x\oplus E^{0u}_x$ and $T_xM=E^u_x\oplus E^{0s}_x$ for every $x\in\Lambda$. So
{prf:ref}`thm-complementary-families-of-subspaces`, applied to the vector bundle $TM|_\Lambda\to\Lambda$, says that $P^s$ and $P^u$ are
homomorphisms of vector bundles. Then so is $P^0$, because $P^0_xv=v-P^s_xv-P^u_xv$ ({prf:ref}`prop-vector-bundle-homomorphisms`(3)).
Homomorphisms of vector bundles are continuous ({prf:ref}`prop-vector-bundle-homomorphisms`(2)).
:::

:::{prf:corollary} Dimensions of the subspaces
:label: cor-dimensions-of-the-splitting-of-a-flow

Let $\Lambda$ be a hyperbolic set of a $C^1$ flow $\varphi$ on a smooth manifold $M$ with a continuous Riemannian metric. For every
$x\in\Lambda$ we have $\dim E^s_x+\dim E^u_x=\dim M-1$. The functions $x\mapsto\dim E^s_x$ and $x\mapsto\dim E^u_x$ are locally constant on
$\Lambda$. In particular they are constant if $\Lambda$ is connected.
:::

:::{prf:proof}
The first claim holds because $X(x)\neq0$ for the generator $X$ ({prf:ref}`cor-rest-points-and-the-generator`). By
{prf:ref}`thm-closed-bundles-of-a-flow`(2) and {prf:ref}`thm-continuity-of-the-splitting-of-a-flow`(1) we may apply
{prf:ref}`cor-dimensions-of-complementary-families` to the vector bundle $TM|_\Lambda\to\Lambda$ with the subspaces $E^s_x$ and $E^{0u}_x$.
So $\dim E^s_x$ is locally constant, and so is $\dim E^u_x$. The last claim is {prf:ref}`prop-locally-constant-connected`(1).
:::

The dimensions are also constant along every orbit, because the time maps carry the subspaces at a point to those at the image of the point.

(sec-hf-time-changes)=
## Time changes

If the generator of a flow is multiplied by a positive function $f$, then the new flow has the same orbits, but its points move along them
with another speed. The time that the new flow needs for a piece of an orbit is the integral of $\frac1f$ over the times of the old flow.

:::{prf:proposition} Time change of a flow
:label: prop-time-change-of-a-flow

Let $\varphi$ be a $C^1$ flow on a smooth manifold $M$ with the generator $X$, let $f\colon M\to(0,\infty)$ be a bounded and continuously
differentiable function, and let $g=\frac1f$. For $x\in M$ and $s\in\mathbb{R}$ let

$$
\sigma(s,x)=\int_0^sg(\varphi_r(x))\,dr .
$$

1. For every $x\in M$ the function $s\mapsto\sigma(s,x)$ is an increasing bijection of $\mathbb{R}$ onto $\mathbb{R}$. Let
   $t\mapsto\tau(t,x)$ be its inverse. The maps $\psi_t(x)=\varphi_{\tau(t,x)}(x)$ form a $C^1$ flow $\psi$ on $M$ with the generator $fX$.
   It is called the *time change* of $\varphi$ with the speed $f$. The two flows have the same orbits, the same rest points, and the same
   invariant sets.
1. For $t\in\mathbb{R}$, $x\in M$, $v\in T_xM$, and $s=\tau(t,x)$ we have

   $$
   D\psi_t(x)v=D\varphi_s(x)v-\Bigl(\int_0^sDg(\varphi_r(x))D\varphi_r(x)v\,dr\Bigr)\,f(\psi_t(x))\,X(\psi_t(x)) .
   $$
:::

:::{prf:proof}
*The function $\sigma$.* Let $x\in M$. The function $s\mapsto\sigma(s,x)$ has the derivative $g(\varphi_s(x))\geq1/\sup f>0$
({prf:ref}`thm-first-fundamental-theorem-of-calculus`). So it is increasing, and it tends to $\pm\infty$ as $s\to\pm\infty$. Hence it is a
bijection of $\mathbb{R}$ onto $\mathbb{R}$, with $\sigma(0,x)=0$. Let $\vartheta\colon W\to\vartheta(W)\subseteq\mathbb{R}^m$ be a chart of
$M$. The function $k(r,z)=g(\varphi_r(\vartheta^{-1}(z)))$ is continuously differentiable on $\mathbb{R}\times\vartheta(W)$, and so it is of
class $C^{0,1}$ ({prf:ref}`def-class-c0k`). By {prf:ref}`lem-rules-for-class-c0k`(4) and (5) the function
$(s,z)\mapsto\sigma(s,\vartheta^{-1}(z))=\int_0^sk(r,z)\,dr$ is continuously differentiable, and its derivative with respect to $z$ is
$\int_0^sD_zk(r,z)\,dr$. So $\sigma$ is continuously differentiable on $\mathbb{R}\times M$, and the derivative of $x\mapsto\sigma(s,x)$ in
the direction of $v\in T_xM$ is

$$
D_x\sigma(s,x)v=\int_0^sDg(\varphi_r(x))D\varphi_r(x)v\,dr .
$$

*The function $\tau$.* The map $H(s,z)=(\sigma(s,\vartheta^{-1}(z)),z)$ of $\mathbb{R}\times\vartheta(W)$ into itself is bijective and
continuously differentiable. Its derivative at every point is invertible, because the derivative of $\sigma$ with respect to $s$ is
positive. By {prf:ref}`cor-diffeomorphisms`(2) the inverse $(t,z)\mapsto(\tau(t,\vartheta^{-1}(z)),z)$ is continuously differentiable. So
$\tau$ is continuously differentiable on $\mathbb{R}\times M$. We differentiate the equation $\sigma(\tau(t,x),x)=t$ with respect to $t$ and
with respect to $x$. With $s=\tau(t,x)$ and $g(\varphi_s(x))=1/f(\psi_t(x))$ this gives

$$
\partial_t\tau(t,x)=f(\psi_t(x))\qquad\text{and}\qquad D_x\tau(t,x)v=-f(\psi_t(x))\,D_x\sigma(s,x)v .
$$

*The flow $\psi$.* The map $(t,x)\mapsto\psi_t(x)$ is the composite of $(t,x)\mapsto(\tau(t,x),x)$ and $(s,x)\mapsto\varphi_s(x)$. So it is
continuously differentiable. We have $\tau(0,x)=0$ and $\psi_0(x)=x$. Let $t,t'\in\mathbb{R}$, $s=\tau(t,x)$, and
$s'=\tau(t',\varphi_s(x))$. From $\varphi_{r+s}(x)=\varphi_r(\varphi_s(x))$ we get

$$
\sigma(s+s',x)=\sigma(s,x)+\sigma(s',\varphi_s(x))=t+t',
$$

and so $\tau(t+t',x)=s+s'$ and $\psi_{t+t'}(x)=\varphi_{s'}(\varphi_s(x))=\psi_{t'}(\psi_t(x))$. Hence $\psi$ is a $C^1$ flow. The velocity
of $t\mapsto\varphi_{\tau(t,x)}(x)$ at $t=0$ is $\partial_t\tau(0,x)X(x)=f(x)X(x)$. Since $\tau(\cdot,x)$ is a bijection of $\mathbb{R}$,
the orbit of $x$ is the same for both flows, and $x$ is a rest point of both or of none. A set is invariant under a flow if and only if it
contains the orbit of each of its points ({prf:ref}`prop-flow-orbits`(1)). So the invariant sets are the same as well.

(2) By the chain rule and {prf:ref}`prop-generator-along-the-orbits`(2) we have
$D\psi_t(x)v=D\varphi_s(x)v+(D_x\tau(t,x)v)\,X(\varphi_s(x))$, and we insert the formula for $D_x\tau$.
:::

If $f$ is a constant $c$, then $\tau(t,x)=ct$ and $\psi_t=\varphi_{ct}$. On a compact manifold every continuous function is bounded. The
boundedness of $f$ is used for the existence of $\psi_t$ for all times: for the flow $\varphi_t(x)=x+t$ on $\mathbb{R}$ and $f(x)=1+x^2$ the
solutions $x(t)=\tan(t+c)$ of $x'=f(x)$ exist only on bounded intervals.

A time change can move the stable subspaces of a hyperbolic set, but only in the direction of the flow. Let $\sigma$ be the function in
{prf:ref}`prop-time-change-of-a-flow`. The number $\sigma(s,x)$ with $s\geq0$ is the time that $\psi$ needs for the piece of the orbit that
$\varphi$ runs through, from $x$ on, in the time $s$. Let $v$ be a stable vector of $\varphi$ at $x$, and let $D_x\sigma(s,x)v$ be the
derivative of $\sigma(s,\cdot)$ at $x$ in the direction of $v$. It has a limit as $s\to\infty$, because the images of $v$ tend to $0$
exponentially. This limit is the number $\ell^s_x(v)$ in the following theorem, and the vector $v$ has to be corrected by
$\ell^s_x(v)f(x)X(x)$ to be stable for $\psi$.

:::{prf:theorem} Hyperbolic sets and time changes
:label: thm-hyperbolic-sets-and-time-changes

Let $\Lambda$ be a hyperbolic set of a $C^1$ flow $\varphi$ on a smooth manifold $M$ with a continuous Riemannian metric, and let $X$ be the
generator of $\varphi$. Let $f\colon M\to(0,\infty)$ be a bounded and continuously differentiable function, let $g=\frac1f$, and let $\psi$
be the time change of $\varphi$ with the speed $f$.

1. The set $\Lambda$ is a hyperbolic set of $\psi$. If $\kappa$ is a rate of the splitting of $\varphi$ and $f\geq\mu>0$ on $\Lambda$, then
   $\mu\kappa$ is a rate of the splitting of $\psi$.
1. For $x\in\Lambda$ the integrals

   $$
   \begin{aligned}
   \ell^s_x(v)&=\int_0^\infty Dg(\varphi_r(x))D\varphi_r(x)v\,dr&&\text{for }v\in E^s_x,\\
   \ell^u_x(v)&=-\int_{-\infty}^0Dg(\varphi_r(x))D\varphi_r(x)v\,dr&&\text{for }v\in E^u_x
   \end{aligned}
   $$

   converge absolutely, and the stable and the unstable subspace of $\psi$ at $x$ are

   $$
   \begin{aligned}
   F^s_x&=\{v+\ell^s_x(v)f(x)X(x):v\in E^s_x\},\\
   F^u_x&=\{v+\ell^u_x(v)f(x)X(x):v\in E^u_x\}.
   \end{aligned}
   $$

   In particular $\varphi$ and $\psi$ have the same weak stable and the same weak unstable subspaces.
1. We have $F^s_x=E^s_x$ for all $x\in\Lambda$ if and only if $Df(x)v=0$ for all $x\in\Lambda$ and $v\in E^s_x$. The same holds for the
   unstable subspaces.
:::

:::{prf:proof}
Let $C$ be the constant and $\kappa$ a rate of the splitting of $\varphi$, and let $Y=fX$, which is the generator of $\psi$. By
{prf:ref}`prop-time-change-of-a-flow`(1) the compact set $\Lambda$ is invariant under $\psi$ and contains no rest point of $\psi$. By
{prf:ref}`lem-bounded-derivatives-on-compact-sets`, applied to $g\colon M\to\mathbb{R}$, there is $K>0$ with $|Dg(y)w|\leq K\|w\|$ for all
$y\in\Lambda$ and $w\in T_yM$. For $x\in\Lambda$ and $v\in T_xM$ the function $r\mapsto Dg(\varphi_r(x))D\varphi_r(x)v$ is continuous on
$\mathbb{R}$ ({prf:ref}`prop-derivatives-of-the-time-maps`(2) and {prf:ref}`lem-continuity-of-the-tangent-map`). For $v\in E^s_x$ and
$r\geq0$ its absolute value is at most $KCe^{-\kappa r}\|v\|$. So the integral $\ell^s_x(v)$ converges absolutely, $\ell^s_x$ is a linear
function on $E^s_x$, and

$$
|\ell^s_x(v)|\leq\frac{KC}\kappa\,\|v\|\qquad(x\in\Lambda,\ v\in E^s_x).
$$

The same holds for $\ell^u_x$. Let $j^s_x\colon E^s_x\to T_xM$ be the linear map $v\mapsto v+\ell^s_x(v)Y(x)$, with the image $F^s_x$, and
let $j^u_x$ be defined in the same way with the image $F^u_x$.

*The direct sum.* We have $\mathbb{R}Y(x)=\mathbb{R}X(x)$. Let $J$ be the linear map of $T_xM$ into itself that agrees with $j^s_x$ on
$E^s_x$, with $j^u_x$ on $E^u_x$, and with the identity on $\mathbb{R}X(x)$. Its image contains $\mathbb{R}X(x)$, and therefore also $E^s_x$
and $E^u_x$. So $J$ is surjective, and hence bijective, and it follows that $T_xM=F^s_x\oplus\mathbb{R}Y(x)\oplus F^u_x$. It also follows
that $F^s_x\oplus\mathbb{R}Y(x)=E^s_x\oplus\mathbb{R}X(x)$, and the same for the unstable subspaces.

*The invariance.* Let $x\in\Lambda$, $v\in E^s_x$, $t\in\mathbb{R}$, $s=\tau(t,x)$, and $w=D\varphi_s(x)v$, so that $w\in E^s_{\psi_t(x)}$.
By {prf:ref}`prop-generator-along-the-orbits`(2) for $\psi$ we have $D\psi_t(x)Y(x)=Y(\psi_t(x))$. With
{prf:ref}`prop-time-change-of-a-flow`(2) we get

$$
D\psi_t(x)\bigl(v+\ell^s_x(v)Y(x)\bigr)=w+\Bigl(\ell^s_x(v)-\int_0^sDg(\varphi_r(x))D\varphi_r(x)v\,dr\Bigr)Y(\psi_t(x)) .
$$

Since $D\varphi_r(\varphi_s(x))w=D\varphi_{r+s}(x)v$, the bracket is

$$
\begin{aligned}
\int_s^\infty Dg(\varphi_r(x))D\varphi_r(x)v\,dr&=\int_0^\infty Dg(\varphi_r(\varphi_s(x)))D\varphi_r(\varphi_s(x))w\,dr\\
&=\ell^s_{\psi_t(x)}(w).
\end{aligned}
$$

So $D\psi_t(x)j^s_x(v)=j^s_{\psi_t(x)}(D\varphi_s(x)v)$, and hence $D\psi_t(x)F^s_x=F^s_{\psi_t(x)}$. For $v\in E^u_x$ the corresponding
bracket is $-\int_{-\infty}^sDg(\varphi_r(x))D\varphi_r(x)v\,dr=\ell^u_{\psi_t(x)}(D\varphi_s(x)v)$, and the same conclusions hold.

*The estimates.* Let $f\geq\mu>0$ on $\Lambda$. Such a number $\mu$ exists, because $f$ is continuous and positive and $\Lambda$ is compact
({prf:ref}`thm-extreme-values`). For $x\in\Lambda$ we have $g(\varphi_r(x))\leq\frac1\mu$ for all $r\in\mathbb{R}$. So
$|\sigma(s,x)|\leq\frac{|s|}\mu$ for all $s\in\mathbb{R}$, and $|\tau(t,x)|\geq\mu|t|$ for all $t\in\mathbb{R}$, where $\tau(t,x)$ has the
sign of $t$. Let $b>0$ be an upper bound of $\|Y\|$ on $\Lambda$ ({prf:ref}`lem-bounds-for-the-generator`, applied to $\psi$), let
$Q=1+\frac{KCb}\kappa$, and let $D$ be the number in {prf:ref}`thm-bounded-projections-of-a-flow` for $\varphi$ and $\Lambda$. For
$z=j^s_x(v)$ with $v\in E^s_x$ and $t\geq0$ we have $\|v\|\leq D\|z\|$, because $v$ is the component of $z$ in $E^s_x$, and

$$
\begin{aligned}
\|D\psi_t(x)z\|&=\|j^s_{\psi_t(x)}(D\varphi_s(x)v)\|\leq Q\|D\varphi_s(x)v\|\\
&\leq QCe^{-\kappa s}\|v\|\leq QCD\,e^{-\mu\kappa t}\|z\| ,
\end{aligned}
$$

where $s=\tau(t,x)\geq\mu t$. For $z=j^u_x(v)$ with $v\in E^u_x$ the same computation with $-t$ in place of $t$ gives
$\|D\psi_{-t}(x)z\|\leq QCD\,e^{-\mu\kappa t}\|z\|$. So the spaces $F^s_x$ and $F^u_x$ form a hyperbolic splitting of $\psi$ over $\Lambda$
with the rate $\mu\kappa$. By {prf:ref}`cor-uniqueness-of-the-splitting-of-a-flow` it is the only one. This proves (1) and (2).

(3) Since $Dg(x)v=-f(x)^{-2}Df(x)v$, the condition says that $Dg(x)v=0$ for all $x\in\Lambda$ and $v\in E^s_x$. If this holds, then
$\ell^s_x=0$ and $F^s_x=E^s_x$ for all $x\in\Lambda$. Conversely let $F^s_x=E^s_x$ for all $x\in\Lambda$. For $v\in E^s_x$ we have
$\ell^s_x(v)Y(x)\in E^s_x\cap\mathbb{R}X(x)=0$, and so $\ell^s_x=0$ for all $x\in\Lambda$. By the computation of the bracket above,
$\int_0^sDg(\varphi_r(x))D\varphi_r(x)v\,dr=\ell^s_x(v)-\ell^s_{\varphi_s(x)}(D\varphi_s(x)v)=0$ for all $s\in\mathbb{R}$. The integrand is
continuous, and so the derivative at $s=0$ gives $Dg(x)v=0$ ({prf:ref}`thm-first-fundamental-theorem-of-calculus`). The same argument
applies to the unstable subspaces.
:::

(sec-hf-examples)=
## Examples

:::{prf:example} A closed orbit, isometries, and a flow with rest points
:label: ex-hyperbolic-sets-of-flows

1. Let $\mathbb{T}=\mathbb{R}/\mathbb{Z}$, and let $\varphi_t(u,y,z)=(u+t+\mathbb{Z},e^{-t}y,e^tz)$ on $\mathbb{T}\times\mathbb{R}^2$, with
   the product of the usual metrics. The generator is $X(u,y,z)=(1,-y,z)$. The empty set and the circle $\gamma=\mathbb{T}\times\{(0,0)\}$
   are the only hyperbolic sets of $\varphi$. Indeed an orbit that is contained in a compact set satisfies $y=0$ and $z=0$, because
   $e^{-t}y$ is not bounded as $t\to-\infty$ if $y\neq0$, and $e^tz$ is not bounded as $t\to\infty$ if $z\neq0$. The points of $\gamma$ form
   one orbit, and there $D\varphi_t(u,0,0)$ is the diagonal matrix with the entries $1$, $e^{-t}$, and $e^t$. So $\gamma$ is a hyperbolic
   set. Its stable subspaces are spanned by $(0,1,0)$ and its unstable subspaces by $(0,0,1)$, and the splitting has the constant $1$ and
   the rate $1$. In terms of {prf:ref}`thm-hyperbolic-closed-orbits`, with $T=1$, the matrix has the eigenvalues $1$, $e^{-1}$, and $e$.

   Let $\psi$ be the time change of $\varphi$ with the speed $f(u,y,z)=1+\frac y{1+y^2}$, for which $\frac12\leq f\leq\frac32$
   ({prf:ref}`prop-time-change-of-a-flow`). At the points of $\gamma$ we have $f=1$ and $X=(1,0,0)$, and the derivative of $\frac1f$ in the
   direction of $(0,1,0)$ is $-1$. So the number $\ell^s_x(0,1,0)$ in {prf:ref}`thm-hyperbolic-sets-and-time-changes` is
   $-\int_0^\infty e^{-r}\,dr=-1$ for $x\in\gamma$, and the stable subspaces of $\psi$ on $\gamma$ are spanned by $(-1,1,0)$. The unstable
   subspaces are those of $\varphi$, because the derivative of $f$ in the direction of $(0,0,1)$ is $0$.
1. Let $M$ be a smooth manifold of dimension at least $2$ with a continuous Riemannian metric, and let $\varphi$ be a $C^1$ flow on $M$ with
   $\|D\varphi_t(x)v\|=\|v\|$ for all $t\in\mathbb{R}$, $x\in M$, and $v\in T_xM$. By {prf:ref}`cor-points-without-contraction` the empty
   set is the only hyperbolic set of $\varphi$. In particular a closed orbit of such a flow is not a hyperbolic set. This applies to the
   rotations $\varphi_t(z)=e^{it}z$ of the plane $\mathbb{C}$, and to the flows $\varphi_t(x)=x+t\omega$ on the torus
   $\mathbb{R}^d/\mathbb{Z}^d$ with $\omega\in\mathbb{R}^d$ and $d\geq2$.
1. Let $\varphi$ be the smooth flow on the circle $\mathbb{R}/2\pi\mathbb{Z}$ whose generator is $X(x)=\sin x$. It exists, because the
   circle is compact ({prf:ref}`thm-complete-fields-and-smooth-flows` and {prf:ref}`cor-complete-vector-fields`(2)), and it is induced by
   the flow of the field $x\mapsto\sin x$ on $\mathbb{R}$. It has the two rest points $0$ and $\pi$, with $D\varphi_t(0)=e^t$ and
   $D\varphi_t(\pi)=e^{-t}$ ({prf:ref}`prop-linearisation-at-a-rest-point`(1)). Let $E^u_0$ be the tangent space at $0$, let $E^s_\pi$ be
   the tangent space at $\pi$, and let all other spaces $E^s_x$ and $E^u_x$ be $0$. At the points $x\neq0,\pi$ the tangent space is
   $\mathbb{R}X(x)$. So these subspaces form a hyperbolic splitting over the whole circle, with the constant $1$ and the rate $1$. The
   circle is compact and invariant, but it is not a hyperbolic set, because it contains rest points. The function $x\mapsto\dim E^s_x$ is
   not continuous at $\pi$, although the circle is connected. So {prf:ref}`cor-dimensions-of-the-splitting-of-a-flow` fails if rest points
   are admitted. {prf:ref}`thm-stable-and-unstable-vectors-of-a-flow`(1) fails as well: at $x\neq0,\pi$ the vector $X(x)$ is not in
   $E^s_x=0$, but $D\varphi_t(x)X(x)=X(\varphi_t(x))$ tends to $0$ as $t\to\infty$, because $\varphi_t(x)$ tends to $\pi$.
:::

% history

The first volume of Poincaré's book on celestial mechanics, of 1892, attaches to a periodic solution of a system of differential equations
its characteristic exponents, by means of the variational equations along the solution. If $T$ is the period, then the numbers
$e^{\alpha T}$ for the exponents $\alpha$ are the eigenvalues of the matrix of the partial derivatives of the solutions at the time $T$ with
respect to their initial values (nos. 59 and 60, pp. 176–179 of {cite}`Poincare1892`). If the time does not occur in the equations, then at
least one exponent is $0$, because the velocity of the periodic solution satisfies the variational equations (no. 61, pp. 179–180 of
{cite}`Poincare1892`). This is the eigenvalue $1$ in {prf:ref}`thm-hyperbolic-closed-orbits`.

In a paper of 1963 on stable manifolds Smale calls a closed orbit of a vector field elementary if one of its points is an elementary fixed
point of the local diffeomorphism that the flow induces on a transversal submanifold of codimension one (Section 8, p. 112 of
{cite}`Smale1963`), that is, if the derivative of this diffeomorphism at the point has no eigenvalue of absolute value $1$ (Section 4, p.
105 of {cite}`Smale1963`). The choice of the point and of the submanifold does not matter (Lemma 2.7, p. 101 of {cite}`Smale1963`). Smale's
survey of 1967 calls such orbits hyperbolic (Section II.2, p. 798 of {cite}`Smale1967`). Let $p$ be the point, $X$ the generator of the flow
on the manifold $M$, and $T$ the smallest positive period of $p$. The projection onto $T_pM/\mathbb{R}X(p)$ maps the tangent space of the
submanifold at $p$ bijectively and carries the derivative of the local diffeomorphism to the map $\bar L$ of
{prf:ref}`thm-hyperbolic-closed-orbits`, because this derivative and $D\varphi_T(p)$ differ by multiples of $X(p)$. So the two definitions
agree. The survey defines Anosov flows by a splitting of the tangent bundle into three invariant subbundles, one of which has the direction
of the flow (Section II.3, p. 800 of {cite}`Smale1967`), and it requires the same property over the closure of the set of the closed orbits
in Axiom A$'$ for flows on compact manifolds (Section II.5, p. 803 of {cite}`Smale1967`).

The book of Arnold and Avez of 1968 treats, under the name of $C$-flows, the flows of class $C^2$ on compact connected manifolds for which
the whole manifold is a hyperbolic set. The definition excludes rest points, has inequalities for positive and for negative times with
common constants, and requires that the stable and the unstable subspaces are not $0$, but not that they depend continuously on the point
(pp. 55–56 of {cite}`ArnoldAvez1968`). For diffeomorphisms the book notes that the condition does not depend on the Riemannian metric (p. 55
of {cite}`ArnoldAvez1968`), and for diffeomorphisms and flows it calls it easy to show that the subspaces are uniquely determined and depend
continuously on the point (Remark 13.4, p. 56 of {cite}`ArnoldAvez1968`). A survey by Pesin, of which the English edition appeared in 1989,
treats diffeomorphisms and flows of compact manifolds together. It states that for Anosov systems of class $C^1$ the stable and the unstable
subspaces, and for flows also their sums with the direction of the flow, depend continuously on the point, and refers for this to two works
of 1967 (Theorem 2.1, pp. 113–114 of {cite}`Pesin1989`), the monograph of Anosov on geodesic flows {cite:p}`Anosov1967` and a paper of
Anosov and Sinai {cite:p}`AnosovSinai1967`. We have not seen these two works. The survey says that the continuity holds in the same way over
hyperbolic sets (Section 2.2, p. 115 of {cite}`Pesin1989`). It requires in the definition that the angle between the stable and the unstable
subspaces is bounded from below by a positive number (Definition 1.1, pp. 109–110, and p. 111 of {cite}`Pesin1989`). By
{prf:ref}`thm-bounded-projections-of-a-flow` this follows from the other conditions.

For flows on compact manifolds, hyperbolic sets are defined in a paper of Bowen of 1973 as closed invariant sets without rest points over
which the tangent bundle is the sum of three invariant subbundles with the estimates of {prf:ref}`def-hyperbolic-splitting-of-a-flow`
(Section 1, p. 431 of {cite}`Bowen1973`). A paper of Bowen and Ruelle of 1975 has the same definition and says that the subbundles are
continuous (Section 1, p. 181 of {cite}`BowenRuelle1975`). The lecture notes of Fisher and Hasselblatt of 2018 on flows of class $C^1$ on
connected manifolds give the splitting at every point, without continuity, and admit finitely many hyperbolic fixed points in a hyperbolic
set (pp. 17–18, and Definition 5.1.1, p. 224 of {cite}`FisherHasselblatt2018`). They prove that the subspaces depend continuously on the
point, that their dimensions are locally constant, and that the angles between the three parts are bounded from below by a positive number
(Proposition 5.1.4, p. 225 of {cite}`FisherHasselblatt2018`). The proof describes the subspaces by inequalities with common constants, which
define closed sets. This is also the argument in {prf:ref}`thm-closed-bundles-of-a-flow` and
{prf:ref}`thm-continuity-of-the-splitting-of-a-flow`.

That a hyperbolic flow remains hyperbolic after a change of its speed is proved in the book of Parry and Pollicott of 1990 for basic sets of
flows on compact manifolds, that is, for hyperbolic sets with a dense orbit and a dense set of periodic points that contain all orbits in
one of their neighbourhoods and are not single closed orbits (Proposition 11.4, pp. 183–184, and p. 140 of {cite}`ParryPollicott1990`). The
proof defines the new subspaces by integrals along the orbits. The book ascribes the result for Anosov flows to Anosov and Sinai
{cite:p}`AnosovSinai1967`, and the modifications for the general case to the appendix of a paper of Parry of 1986 {cite:p}`Parry1986` (p.
188 of {cite}`ParryPollicott1990`). We have seen neither of these two works. The lecture notes of Fisher and Hasselblatt prove the theorem
for all their hyperbolic sets, first by families of cones (Theorem 5.1.16, pp. 231–232 of {cite}`FisherHasselblatt2018`) and then by the
stable manifolds of the flow (pp. 294–295 of {cite}`FisherHasselblatt2018`).

% formalisation-note

The definitions and many of the results on hyperbolic sets of flows are formalised in Tau Ceti (by the Tau Ceti contributors), in the folder
`TauCeti/Dynamics/HyperbolicSet/Flow`. There a manifold may be modelled on a normed space of any dimension, it may have a boundary, and it
need not be a Hausdorff space. A hyperbolic splitting is a structure that contains its constant and its rate. The file `Basic.lean` has the
definitions, closed invariant subsets, the bounds for the generator, and the points without contraction, `Uniqueness.lean` has the
characterisation by the growth of tangent vectors and the uniqueness, `TimeChange.lean` the reversed flow and the changes of the unit of
time, `Conjugacy.lean` the images under conjugacies, and `Closed.lean` the stable and the unstable bundle and their closedness. The
independence of the metric is in the file `MetricChange.lean` of the folder `TauCeti/Dynamics/HyperbolicSet`. The generator of a flow on a
manifold and its rules are in `TauCeti/Dynamics/Flow/Generator.lean`, and the time maps as diffeomorphisms and the regularity of a conjugate
flow are in `TauCeti/Dynamics/Flow/Diffeomorph.lean`. The characteristic polynomial of the derivative along a closed orbit is treated in
`TauCeti/Geometry/Manifold/Flow/Monodromy.lean`, for the flows of vector fields of class $C^1$ and without hyperbolic sets. The file
`TauCeti/Geometry/Manifold/IntegralCurve/Reparam.lean` has the change of time along a single trajectory by a positive function. The lower
bounds for the derivatives as a statement of their own, finite unions of hyperbolic sets of a flow, the criterion for a closed orbit to be a
hyperbolic set, the bounds for the projections, the weak bundles, the continuity of the splitting, the dimensions of the subspaces for a
flow, and the hyperbolic sets of a time change by a function that is not constant were not found in Tau Ceti.
