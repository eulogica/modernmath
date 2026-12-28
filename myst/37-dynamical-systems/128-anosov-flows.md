(sec-anosov-flows)=
# Anosov flows

An Anosov flow is a flow without rest points on a compact manifold whose tangent bundle splits into three invariant parts: the direction of
the flow, a part contracted exponentially in the future, and a part contracted exponentially in the past, with common constants at all
points. For example, let $T$ be the cat map, the automorphism of the two-dimensional torus that is given by the matrix with the rows $(2,1)$
and $(1,1)$. We take the product of the torus and the interval $[0,1]$, glue every point $(x,1)$ to the point $(T(x),0)$, and let all points
move along the interval with speed $1$. A point that starts at $(x,0)$ is at $(T(x),0)$ after the time $1$. So in the time $1$ this flow
contracts and expands the tangent vectors of the torus as the cat map does, and it is an Anosov flow on a compact manifold of dimension $3$.

In other words, a flow on a compact manifold is an Anosov flow if the whole manifold is a hyperbolic set of the flow in the sense of
[](#sec-hyperbolic-sets-of-flows). The results of that page, among them the uniqueness and the continuity of the splitting, apply to Anosov
flows.

This page contains, as its main results, the theorem that an Anosov flow on a compact manifold of dimension at least $2$ has stable and
unstable vectors other than $0$ at every point, so that the dimension is at least $3$ if the manifold is not empty
({prf:ref}`thm-stable-and-unstable-directions-of-anosov-flows`); and the theorem that the suspension of a smooth diffeomorphism of a compact
manifold is an Anosov flow if and only if the diffeomorphism is an Anosov diffeomorphism, together with the description of the hyperbolic
sets of the suspension of any smooth diffeomorphism by those of the diffeomorphism ({prf:ref}`thm-hyperbolic-sets-of-suspensions`).

It also contains the definition of Anosov flows ({prf:ref}`def-anosov-flow`); the invariance of the notion under $C^1$ conjugacies, changes
of the metric, and the reversal of time ({prf:ref}`prop-operations-on-anosov-flows`), and under time changes
({prf:ref}`cor-time-changes-of-anosov-flows`); the fact that the hyperbolic sets of a time map of a $C^1$ flow are finite sets of rest
points of the flow ({prf:ref}`prop-hyperbolic-sets-of-time-maps`), so that no time map of an Anosov flow on a nonempty manifold is an Anosov
diffeomorphism ({prf:ref}`cor-time-maps-of-anosov-flows`); the construction of the mapping torus and the suspension of a diffeomorphism
({prf:ref}`prop-mapping-torus-of-a-diffeomorphism` and {prf:ref}`prop-suspension-of-a-diffeomorphism`), and the invariant sets of the
suspension ({prf:ref}`prop-invariant-sets-of-a-suspension`); the suspensions of toral automorphisms
({prf:ref}`cor-suspensions-of-toral-automorphisms`); and examples ({prf:ref}`ex-anosov-flows`).

**Conventions.** The conventions are those of [](#sec-hyperbolic-sets-of-flows). In particular $C^1$ flows and their generators are those of
{prf:ref}`def-continuously-differentiable-flow`. A *diffeomorphism* without further qualification is smooth, as in
{prf:ref}`def-diffeomorphism-manifolds`.

(sec-af-definition)=
## Definition and first properties

:::{prf:definition} Anosov flow
:label: def-anosov-flow

A $C^1$ flow on a compact smooth manifold $M$ with a continuous Riemannian metric is an *Anosov flow* if $M$ is a hyperbolic set of the
flow.
:::

So an Anosov flow has no rest points. The name is also used for flows on complete Riemannian manifolds that are not compact, and it is often
required that the stable and the unstable subspaces are not $0$. By {prf:ref}`thm-stable-and-unstable-directions-of-anosov-flows` this holds
on every compact manifold of dimension at least $2$.

:::{prf:proposition} Conjugacy, metric, and reversal of time
:label: prop-operations-on-anosov-flows

Let $\varphi$ be an Anosov flow on a compact smooth manifold $M$ with a continuous Riemannian metric.

1. The flow $\varphi$ is an Anosov flow for every continuous Riemannian metric on $M$.
1. The reversed flow $\varphi^-$ and the flow $t\mapsto\varphi_{ct}$ for every $c>0$ are Anosov flows.
1. Let $N$ be a smooth manifold with a continuous Riemannian metric, let $h\colon M\to N$ be a $C^1$ diffeomorphism, and let $\psi$ be a
   flow on $N$ with $h\circ\varphi_t=\psi_t\circ h$ for all $t\in\mathbb{R}$. Then $\psi$ is an Anosov flow.
:::

:::{prf:proof}
These are {prf:ref}`cor-hyperbolic-sets-of-flows-and-the-metric`, {prf:ref}`prop-hyperbolic-sets-of-rescaled-flows`, and
{prf:ref}`thm-conjugacy-of-hyperbolic-sets-of-flows` for the hyperbolic set $\Lambda=M$. In (3) the manifold $N=h(M)$ is compact
({prf:ref}`prop-compact-sets`(3)).
:::

:::{prf:corollary} Time changes of Anosov flows
:label: cor-time-changes-of-anosov-flows

Let $\varphi$ be an Anosov flow on a compact smooth manifold $M$ with a continuous Riemannian metric, and let $f\colon M\to(0,\infty)$ be a
continuously differentiable function. The time change of $\varphi$ with the speed $f$ is an Anosov flow.
:::

:::{prf:proof}
The function $f$ is bounded, because $M$ is compact ({prf:ref}`thm-extreme-values`). So this is
{prf:ref}`thm-hyperbolic-sets-and-time-changes`(1) for $\Lambda=M$.
:::

(sec-af-directions)=
## Stable and unstable directions

On a hyperbolic closed orbit one of the two subspaces can be $0$ at all points. For an Anosov flow in dimension at least $2$ this is not
possible. The reason is that the time maps, which map the compact manifold onto itself, cannot contract it in all directions other than that
of the flow.

:::{prf:theorem} Stable and unstable directions of Anosov flows
:label: thm-stable-and-unstable-directions-of-anosov-flows

Let $\varphi$ be an Anosov flow on a compact smooth manifold $M$ of dimension at least $2$ with a continuous Riemannian metric. Then
$E^s_x\neq0$ and $E^u_x\neq0$ for every $x\in M$. In particular the dimension of $M$ is at least $3$ if $M$ is not empty.
:::

:::{prf:proof}
Suppose that $E^u_x=0$ for some $x\in M$. Let $M_1$ be the connected component of $M$ that contains $x$. It is open and closed in $M$
({prf:ref}`prop-smooth-manifold-topology`(1) and {prf:ref}`prop-connected-components`(2)), and so it is a compact connected manifold. We
have $\varphi_t(M_1)=M_1$ for all $t\in\mathbb{R}$ ({prf:ref}`prop-flows-of-connected-monoids`(1)). The function $y\mapsto\dim E^u_y$ is
locally constant ({prf:ref}`cor-dimensions-of-the-splitting-of-a-flow`), and so $E^u_y=0$ for all $y\in M_1$
({prf:ref}`prop-locally-constant-connected`(1)). Hence $T_yM=E^s_y\oplus\mathbb{R}X(y)$ for all $y\in M_1$, where $X$ is the generator of
$\varphi$, and $E^s_x\neq0$, because the dimension of $M$ is at least $2$.

*The metric.* By {prf:ref}`thm-compact-manifold-embedding` there are a number $k$ and a smooth embedding $\eta\colon M\to\mathbb{R}^k$. Its
derivatives $D\eta(y)$ are injective, and so the inner products $\langle D\eta(y)v,D\eta(y)w\rangle$ form a smooth Riemannian metric on $M$.
By {prf:ref}`prop-operations-on-anosov-flows`(1) the flow is an Anosov flow for this metric, and the subspaces are the same
({prf:ref}`cor-hyperbolic-sets-of-flows-and-the-metric`). Let $|v|=|D\eta(y)v|$ be its norms, let $C$ and $\kappa$ be a constant and a rate
of the splitting for them, and let $d$ be the Riemannian distance of $M_1$, which gives the topology of $M_1$
({prf:ref}`thm-riemannian-manifold-distance`). A curve in $M_1$ from $y$ to $z$ and its image under $\eta$ have the same length. So
$|\eta(y)-\eta(z)|\leq d(y,z)$ for all $y,z\in M_1$.

*The time maps for $t\geq0$.* Let $a$ and $b$ be as in {prf:ref}`lem-bounds-for-the-generator` and $D$ as in
{prf:ref}`thm-bounded-projections-of-a-flow`, for $\Lambda=M$ and this metric, and let $B=\bigl(C+\frac ba\bigr)D$. For $y\in M_1$, $v=s+w$
with $s\in E^s_y$ and $w\in\mathbb{R}X(y)$, and $t\geq0$ we have

$$
|D\varphi_t(y)v|\leq C|s|+\tfrac ba|w|\leq B|v| .
$$

The map $\varphi_t$ is a $C^1$ diffeomorphism ({prf:ref}`prop-derivatives-of-the-time-maps`(1)). So it multiplies the lengths of curves in
$M_1$ at most by $B$, and

$$
d(\varphi_t(y),\varphi_t(z))\leq B\,d(y,z)\qquad(y,z\in M_1,\ t\geq0).
$$

*Times at which the flow is close to the identity.* The maps $\varphi_n\colon M_1\to M_1$ for $n\in\mathbb{N}$ are equicontinuous. By
{prf:ref}`cor-arzela-ascoli-sequences`(1) there are integers $n_1<n_2<\cdots$ for which $\varphi_{n_j}$ converges uniformly on $M_1$ as
$j\to\infty$. Let $\varepsilon>0$. If $j<k$ and $j$ is large enough, then $d(\varphi_{n_k}(y),\varphi_{n_j}(y))\leq\varepsilon$ for all
$y\in M_1$, and with $y=\varphi_{-n_j}(z)$ this says that $d(\varphi_{n_k-n_j}(z),z)\leq\varepsilon$ for all $z\in M_1$. So for every
$\varepsilon>0$ there are arbitrarily large integers $n$ with $d(\varphi_n(z),z)\leq\varepsilon$ for all $z\in M_1$.

*The time maps for negative times.* Let $m\in\mathbb{N}$, $y,z\in M_1$, and $\varepsilon>0$. We choose $n\geq m$ with
$d(\varphi_n(p),p)\leq\varepsilon$ for all $p\in M_1$. For $p=\varphi_{-n}(y)$ and $p=\varphi_{-n}(z)$ this gives
$d(y,\varphi_{-n}(y))\leq\varepsilon$ and $d(z,\varphi_{-n}(z))\leq\varepsilon$. Since $\varphi_{-m}=\varphi_{n-m}\circ\varphi_{-n}$ and
$n-m\geq0$,

$$
d(\varphi_{-m}(y),\varphi_{-m}(z))\leq B\,d(\varphi_{-n}(y),\varphi_{-n}(z))\leq B\bigl(d(y,z)+2\varepsilon\bigr).
$$

As $\varepsilon>0$ was arbitrary, $d(\varphi_{-m}(y),\varphi_{-m}(z))\leq B\,d(y,z)$.

*The contradiction.* Let $v\in E^s_x$ with $v\neq0$, and let $\gamma\colon[0,r_0]\to M_1$ with $r_0>0$ be a continuously differentiable
curve with $\gamma(0)=x$ and $\gamma'(0)=v$. For $0<r\leq r_0$ and $m\in\mathbb{N}$ we get

$$
\bigl|\eta(\varphi_{-m}(\gamma(r)))-\eta(\varphi_{-m}(x))\bigr|\leq B\,d(\gamma(r),x)\leq B\int_0^r|\gamma'(q)|\,dq .
$$

We divide by $r$ and let $r$ tend to $0$. The result is $|D\varphi_{-m}(x)v|\leq B|v|$. But $|D\varphi_{-m}(x)v|\geq C^{-1}e^{\kappa m}|v|$
by {prf:ref}`prop-lower-bounds-for-hyperbolic-flows`, and this is a contradiction if $m$ is large enough. So $E^u_x\neq0$ for every
$x\in M$.

The reversed flow is an Anosov flow whose unstable subspaces are the spaces $E^s_x$ ({prf:ref}`prop-hyperbolic-sets-of-rescaled-flows`(1)).
So $E^s_x\neq0$ as well, and $\dim M=\dim E^s_x+1+\dim E^u_x\geq3$ if there is a point $x\in M$.
:::

In particular there is no Anosov flow on a nonempty compact manifold of dimension $2$. On a compact manifold of dimension $1$ every $C^1$
flow without rest points is an Anosov flow, with the subspaces $E^s_x=E^u_x=0$, because $T_xM=\mathbb{R}X(x)$ at every point.

(sec-af-time-maps)=
## Time maps

On the stable and the unstable subspaces the derivatives of the time maps $\varphi_t$ with $t>0$ of an Anosov flow act like those of an
Anosov diffeomorphism. But on a manifold that is not empty the time maps are not Anosov diffeomorphisms. The direction of the flow excludes
this, and on manifolds of positive dimension the same is true of every $C^1$ flow.

:::{prf:proposition} Hyperbolic sets of time maps
:label: prop-hyperbolic-sets-of-time-maps

Let $\varphi$ be a $C^1$ flow on a smooth manifold $M$ with a continuous Riemannian metric, let $t\in\mathbb{R}$, and let $\Lambda$ be a
hyperbolic set of the $C^1$ diffeomorphism $\varphi_t$. Then $\Lambda$ is a finite set of rest points of $\varphi$.
:::

:::{prf:proof}
Let $X$ be the generator of $\varphi$, and let $x\in\Lambda$. For $n\in\mathbb{Z}$ we have $(\varphi_t)^n=\varphi_{nt}$
({prf:ref}`prop-time-maps`(1) and (3)) and $D\varphi_{nt}(x)X(x)=X(\varphi_{nt}(x))$ ({prf:ref}`prop-generator-along-the-orbits`(2)), and
the points $\varphi_{nt}(x)$ belong to the compact set $\Lambda$. The function $y\mapsto\|X(y)\|$ is continuous
({prf:ref}`prop-generator-along-the-orbits`(1) and {prf:ref}`prop-riemannian-metric-continuity`(2)), and so it is bounded on $\Lambda$
({prf:ref}`thm-extreme-values`). By {prf:ref}`cor-tangent-vectors-with-bounded-orbits` it follows that $X(x)=0$, and $x$ is a rest point of
$\varphi$ ({prf:ref}`cor-rest-points-and-the-generator`).

Every point $p\in\Lambda$ is a fixed point of $\varphi_t$. The set $\{p\}$ is a hyperbolic set of $\varphi_t$
({prf:ref}`prop-subsets-and-unions-of-hyperbolic-sets`(1)), and so $D\varphi_t(p)$ is a hyperbolic linear map
({prf:ref}`thm-hyperbolic-periodic-orbits`). In particular $1$ is not one of its eigenvalues. Let $\vartheta$ be a chart of $M$ at $p$. The
map $z\mapsto\vartheta(\varphi_t(\vartheta^{-1}(z)))-z$ is continuously differentiable on a neighbourhood of $\vartheta(p)$, and its
derivative at $\vartheta(p)$ is invertible. By the inverse function theorem ({prf:ref}`thm-inverse-function`(1)) it is injective on a
neighbourhood of $\vartheta(p)$. So $p$ has a neighbourhood in $M$ that contains no other fixed point of $\varphi_t$, and hence no other
point of $\Lambda$. The compact set $\Lambda$ is therefore discrete, and it is finite ({prf:ref}`prop-compact-sets`(6)).
:::

:::{prf:corollary} Time maps of Anosov flows
:label: cor-time-maps-of-anosov-flows

Let $\varphi$ be an Anosov flow on a nonempty compact smooth manifold $M$ with a continuous Riemannian metric. For every $t\in\mathbb{R}$
the $C^1$ diffeomorphism $\varphi_t$ is not an Anosov diffeomorphism.
:::

:::{prf:proof}
The flow has no rest points, because $M$ is a hyperbolic set of $\varphi$ ({prf:ref}`def-hyperbolic-set-of-a-flow`). So by
{prf:ref}`prop-hyperbolic-sets-of-time-maps` the empty set is the only hyperbolic set of $\varphi_t$, and $M$ is not empty.
:::

The same holds for every $C^1$ flow on a nonempty compact manifold of positive dimension. Such a manifold has infinitely many points
({prf:ref}`prop-maximal-smooth-atlas`(4)), and so by {prf:ref}`prop-hyperbolic-sets-of-time-maps` it is not a hyperbolic set of a time map.

(sec-af-suspensions)=
## Suspensions

A diffeomorphism of a manifold $N$ gives a flow on a manifold with one more dimension, for which the map from a copy of $N$ to itself after
the time $1$ is the diffeomorphism. The manifold is obtained from $N\times[0,1]$ if the points $(x,1)$ are glued to the points $(f(x),0)$.
It is more convenient to describe it as a quotient of $N\times\mathbb{R}$.

:::{prf:proposition} Mapping torus of a diffeomorphism
:label: prop-mapping-torus-of-a-diffeomorphism

Let $N$ be a smooth manifold, and let $f\colon N\to N$ be a diffeomorphism. The diffeomorphisms $F^n(x,r)=(f^n(x),r-n)$ of
$N\times\mathbb{R}$, $n\in\mathbb{Z}$, form a group. Let $N_f$ be the space of its orbits, with the quotient topology, and let
$\pi\colon N\times\mathbb{R}\to N_f$ be the projection. The space $N_f$ is called the *mapping torus* of $f$.

1. There is a structure of a smooth manifold of dimension $\dim N+1$ on $N_f$ for which $\pi$ is a local diffeomorphism.
1. We have $N_f=\pi(N\times[0,1])$. In particular $N_f$ is compact if $N$ is compact.
:::

:::{prf:proof}
We have $F^m\circ F^n=F^{m+n}$ for $m,n\in\mathbb{Z}$, and so the maps $F^n$ form a group.

(1) *The topology.* Let $W\subseteq N\times\mathbb{R}$ be open. The inverse image of $\pi(W)$ under $\pi$ is the union of the sets $F^n(W)$
and hence open. So $\pi(W)$ is open, and $\pi$ is an open map. For $a\in\mathbb{R}$ let $W_a=N\times(a,a+1)$. Since $F^n$ changes the second
coordinate by $-n$, the map $\pi$ is injective on $W_a$. So it maps $W_a$ homeomorphically onto an open set
({prf:ref}`prop-partial-homeomorphism-embeddings`(2)). Two points of $N_f$ can be written as $\pi(x,r)$ and $\pi(x',r')$ with
$|r-r'|\leq\frac12$. Then $r$ and $r'$ lie in an interval $(a,a+1)$, and both points belong to the open set $\pi(W_a)$, which is a Hausdorff
space. So $N_f$ is a Hausdorff space. The images of the sets of a countable base of $N\times\mathbb{R}$ form a countable base of $N_f$,
because $\pi$ is continuous, open, and surjective.

*The charts.* Let $\mathcal{C}$ be the set of the charts $\vartheta\colon U\to\vartheta(U)$ of $N\times\mathbb{R}$ with $U\subseteq W_a$ for
some $a\in\mathbb{R}$. Their domains cover $N\times\mathbb{R}$. For $\vartheta\in\mathcal{C}$ the map
$\hat\vartheta=\vartheta\circ(\pi|_U)^{-1}\colon\pi(U)\to\vartheta(U)$ is a chart of $N_f$. Let $\vartheta\colon U\to\vartheta(U)$ and
$\eta\colon V\to\eta(V)$ belong to $\mathcal{C}$. If $p\in U$ and $\pi(p)\in\pi(V)$, then there is an integer $n$ with $F^n(p)\in V$, and on
the open set $U\cap F^{-n}(V)$ the map $(\pi|_V)^{-1}\circ\pi$ agrees with $F^n$. So on the open set $\vartheta(U\cap F^{-n}(V))$ the
transition map from $\hat\vartheta$ to $\hat\eta$ is $\eta\circ F^n\circ\vartheta^{-1}$, which is smooth. Hence the charts $\hat\vartheta$
with $\vartheta\in\mathcal{C}$ form a smooth atlas of $N_f$ of dimension $\dim N+1$. For the smooth structure defined by this atlas the maps
$\pi|_U\colon U\to\pi(U)$ are diffeomorphisms, because their coordinate expressions in the charts $\vartheta$ and $\hat\vartheta$ are
identities. So $\pi$ is a local diffeomorphism.

(2) For $(x,r)\in N\times\mathbb{R}$ let $n$ be the integer with $n\leq r<n+1$. Then $\pi(x,r)=\pi(f^n(x),r-n)$, and so
$N_f=\pi(N\times[0,1])$. If $N$ is compact, so is this set ({prf:ref}`prop-compact-sets`(3)).
:::

There is only one structure of a smooth manifold of dimension $\dim N+1$ on $N_f$ for which $\pi$ is a local diffeomorphism. Indeed, for two
such structures the identity of $N_f$ is smooth from each of them to the other, because its composite with $\pi$ is smooth
({prf:ref}`prop-local-diffeomorphisms`(4)). So it is a diffeomorphism, and the two structures have the same charts
({prf:ref}`prop-diffeomorphisms-charts`(2)). In what follows the mapping torus is the smooth manifold with this structure.

The translations of the second coordinate of $N\times\mathbb{R}$ give a flow on the mapping torus.

:::{prf:proposition} Suspension of a diffeomorphism
:label: prop-suspension-of-a-diffeomorphism

Let $f\colon N\to N$ be a diffeomorphism of a smooth manifold, and let $\pi\colon N\times\mathbb{R}\to N_f$ be the projection onto its
mapping torus, with the structure of a smooth manifold of dimension $\dim N+1$ for which $\pi$ is a local diffeomorphism
({prf:ref}`prop-mapping-torus-of-a-diffeomorphism`(1)). There is exactly one flow $\varphi$ on $N_f$ with

$$
\varphi_t(\pi(x,r))=\pi(x,r+t)\qquad(x\in N,\ r,t\in\mathbb{R}).
$$

It is a smooth action of $\mathbb{R}$. Its generator has the value $D\pi(x,r)(0,1)$ at the point $\pi(x,r)$, it has no rest points, and
$\varphi_1(\pi(x,r))=\pi(f(x),r)$ for all $x\in N$ and $r\in\mathbb{R}$. It is called the *suspension* of $f$, or its suspension flow.
:::

:::{prf:proof}
Let $F(x,r)=(f(x),r-1)$. The translations $(x,r)\mapsto(x,r+t)$ commute with $F$. So the maps $\varphi_t$ are well defined, and since $\pi$
is surjective, they are the only maps with this equation. We see that $\varphi_0$ is the identity and that
$\varphi_{s+t}=\varphi_s\circ\varphi_t$. The composite of $(t,z)\mapsto\varphi_t(z)$ and the surjective local diffeomorphism
$(t,(x,r))\mapsto(t,\pi(x,r))$ is the smooth map $(t,(x,r))\mapsto\pi(x,r+t)$. So $(t,z)\mapsto\varphi_t(z)$ is smooth
({prf:ref}`prop-local-diffeomorphisms`(4)). The velocity of $t\mapsto\pi(x,r+t)$ at $t=0$ is $D\pi(x,r)(0,1)$. It is not $0$, because
$D\pi(x,r)$ is bijective ($\pi$ is a local diffeomorphism by {prf:ref}`prop-mapping-torus-of-a-diffeomorphism`(1)), and so there are no rest
points ({prf:ref}`cor-rest-points-and-the-generator`). Finally $\varphi_1(\pi(x,r))=\pi(x,r+1)=\pi(F(x,r+1))=\pi(f(x),r)$.
:::

If $(x,r)$ is identified with $(f(x),r+1)$ instead of $(f(x),r-1)$, the result is the mapping torus of $f^{-1}$, because the maps
$(x,r)\mapsto(f(x),r+1)$ and $(x,r)\mapsto(f^{-1}(x),r-1)$ are inverse to each other. The translations then give the suspension of $f^{-1}$.

The invariant sets of the suspension correspond to those of the diffeomorphism.

:::{prf:proposition} Invariant sets of a suspension
:label: prop-invariant-sets-of-a-suspension

Let $f\colon N\to N$ be a diffeomorphism of a smooth manifold, let $\varphi$ be its suspension, and let $\pi\colon N\times\mathbb{R}\to N_f$
be the projection onto its mapping torus. The invariant sets of $\varphi$ are the sets $\pi(\Lambda\times\mathbb{R})$ for the sets
$\Lambda\subseteq N$ with $f(\Lambda)=\Lambda$. The set $\pi(\Lambda\times\mathbb{R})$ is compact if and only if $\Lambda$ is compact, and
it is closed if and only if $\Lambda$ is closed.
:::

:::{prf:proof}
Let $F(x,r)=(f(x),r-1)$, so that $\pi\circ F=\pi$ ({prf:ref}`prop-mapping-torus-of-a-diffeomorphism`). Let $f(\Lambda)=\Lambda$. The set
$\Lambda\times\mathbb{R}$ is mapped onto itself by $F$ and by all translations. So $\pi(\Lambda\times\mathbb{R})$ is invariant, and a point
$\pi(x,r)$ belongs to it if and only if $x\in\Lambda$. We have $\pi(x,r)=\pi(f^n(x),r-n)$ for $n\in\mathbb{Z}$, and $f^n(x)\in\Lambda$ for
$x\in\Lambda$. So the set $\pi(\Lambda\times\mathbb{R})$ is equal to $\pi(\Lambda\times[0,1])$, which is compact if $\Lambda$ is
({prf:ref}`prop-compact-sets`(3)). If $\Lambda$ is closed, then the complement $\pi((N\setminus\Lambda)\times\mathbb{R})$ of
$\pi(\Lambda\times\mathbb{R})$ is open, because $\pi$ is an open map ({prf:ref}`prop-local-diffeomorphisms`(1)). Conversely, let
$B\subseteq N_f$ be invariant, and let $\Lambda=\{x\in N:\pi(x,0)\in B\}$. Since $\varphi_1(\pi(x,0))=\pi(f(x),0)$, we have $x\in\Lambda$ if
and only if $f(x)\in\Lambda$ ({prf:ref}`prop-flow-invariant-sets`(2)). So $f(\Lambda)=\Lambda$. Since $\pi(x,r)=\varphi_r(\pi(x,0))$, we
have $\pi(x,r)\in B$ if and only if $x\in\Lambda$. Hence $B=\pi(\Lambda\times\mathbb{R})$.

It remains to pass from $\pi(\Lambda\times\mathbb{R})$ to $\Lambda$. The map $j\colon N\to N_f$, $x\mapsto\pi(x,0)$, is a closed embedding.
Indeed $\pi$ is injective on $N\times(-\frac12,\frac12)$, because $F^n$ changes the second coordinate by $-n$. So it maps this set
homeomorphically onto an open set ({prf:ref}`prop-local-diffeomorphisms`(1) and (2)), and $j$ is an embedding. Since $F$ maps
$N\times\mathbb{Z}$ onto itself, the image $j(N)=\pi(N\times\mathbb{Z})$ has the complement $\pi(N\times(\mathbb{R}\setminus\mathbb{Z}))$,
which is open. We have $\Lambda=j^{-1}(\pi(\Lambda\times\mathbb{R}))$. So $\Lambda$ is closed if $\pi(\Lambda\times\mathbb{R})$ is closed,
and compact if $\pi(\Lambda\times\mathbb{R})$ is compact ({prf:ref}`prop-compact-sets`(5)).
:::

The set $\pi(N\times\{0\})$ meets every orbit of the suspension, and a point $\pi(x,0)$ returns to this set for the first time at the time
$1$, at the point $\pi(f(x),0)$. The tangent vectors of $N\times\{0\}$ are transformed in the time $1$ by the derivative of $f$. This
relates the hyperbolic sets of $f$ and of its suspension.

:::{prf:theorem} Hyperbolic sets of suspensions
:label: thm-hyperbolic-sets-of-suspensions

Let $N$ be a smooth manifold, let $f\colon N\to N$ be a diffeomorphism, and let $\varphi$ be its suspension on $N_f$, where $N$ and $N_f$
have continuous Riemannian metrics. Let $\Lambda\subseteq N$ be a compact set with $f(\Lambda)=\Lambda$. The set
$\pi(\Lambda\times\mathbb{R})$ is a hyperbolic set of $\varphi$ if and only if $\Lambda$ is a hyperbolic set of $f$. In this case the stable
and the unstable subspace of $\varphi$ at the point $\pi(x,r)$ with $x\in\Lambda$ and $r\in\mathbb{R}$ are $D\pi(x,r)(E^s_x\times\{0\})$ and
$D\pi(x,r)(E^u_x\times\{0\})$, where $E^s_x$ and $E^u_x$ are those of $f$ at $x$. So the hyperbolic sets of $\varphi$ are the sets
$\pi(\Lambda\times\mathbb{R})$ for the hyperbolic sets $\Lambda$ of $f$.

In particular, if $N$ is compact, then $\varphi$ is an Anosov flow if and only if $f$ is an Anosov diffeomorphism.
:::

:::{prf:proof}
Let $X$ be the generator of $\varphi$. We identify $T_{(x,r)}(N\times\mathbb{R})$ with $T_xN\times\mathbb{R}$
({prf:ref}`prop-tangent-space-identifications`(3)). The equations $\varphi_t(\pi(x,r))=\pi(x,r+t)$ and $\pi=\pi\circ F^n$ give for $x\in N$,
$r,t\in\mathbb{R}$, $n\in\mathbb{Z}$, $v\in T_xN$, and $\rho\in\mathbb{R}$

$$
\begin{aligned}
D\varphi_t(\pi(x,r))\,D\pi(x,r)(v,\rho)&=D\pi(x,r+t)(v,\rho),\\
D\pi(x,r)(v,\rho)&=D\pi(f^n(x),r-n)(Df^n(x)v,\rho).
\end{aligned}
$$

If $r+t=n+r'$, the two equations together give

$$
D\varphi_t(\pi(x,r))\,D\pi(x,r)(v,\rho)=D\pi(f^n(x),r')(Df^n(x)v,\rho).
$$ (eq-derivative-of-the-suspension)

On $N\times\mathbb{R}$ there are two continuous Riemannian metrics, the product metric with the norms $(\|v\|^2+\rho^2)^{1/2}$ and the one
with the norms $\|D\pi(x,r)(v,\rho)\|$. The second one is continuous by {prf:ref}`lem-continuity-of-the-tangent-map` and
{prf:ref}`prop-riemannian-metric-continuity`. We apply {prf:ref}`lem-bounded-derivatives-on-compact-sets` to the identity of
$N\times\mathbb{R}$, from each of the metrics to the other, and to the compact set $\Lambda\times[0,1]$. So there is $A\geq1$ with

$$
A^{-1}(\|v\|^2+\rho^2)^{1/2}\leq\|D\pi(x,r)(v,\rho)\|\leq A(\|v\|^2+\rho^2)^{1/2}
$$ (eq-norms-on-the-suspension)

for $x\in\Lambda$, $0\leq r\leq1$, $v\in T_xN$, and $\rho\in\mathbb{R}$. By {prf:ref}`prop-suspension-of-a-diffeomorphism` and
{prf:ref}`prop-invariant-sets-of-a-suspension` the set $\Lambda_f=\pi(\Lambda\times\mathbb{R})$ is compact, invariant, and without rest
points.

*Let $\Lambda$ be a hyperbolic set of $f$*, with a splitting that has the constant $C$ and the rate $\lambda$. For $z=\pi(x,r)$ with
$x\in\Lambda$ and $r\in\mathbb{R}$ let $G^s_z=D\pi(x,r)(E^s_x\times\{0\})$ and $G^u_z=D\pi(x,r)(E^u_x\times\{0\})$. These spaces depend only
on $z$, because $D\pi(x,r)(E^s_x\times\{0\})=D\pi(f^n(x),r-n)(E^s_{f^n(x)}\times\{0\})$ for $n\in\mathbb{Z}$, and the same holds for $E^u_x$
({prf:ref}`prop-powers-of-the-derivative-on-a-hyperbolic-splitting`). We have
$T_xN\times\mathbb{R}=(E^s_x\times\{0\})\oplus(\{0\}\times\mathbb{R})\oplus(E^u_x\times\{0\})$ and $X(z)=D\pi(x,r)(0,1)$. So $T_zN_f$ is the
direct sum of $G^s_z$, $\mathbb{R}X(z)$, and $G^u_z$. The equation for $D\varphi_t(\pi(x,r))$ shows that
$D\varphi_t(z)G^s_z=G^s_{\varphi_t(z)}$ and $D\varphi_t(z)G^u_z=G^u_{\varphi_t(z)}$. For the estimates we may assume that $0\leq r<1$. Let
$t\geq0$ and $v\in E^s_x$. We write $r+t=n+r'$ with an integer $n\geq0$ and $0\leq r'<1$, so that $n>t-1$. By
{eq}`eq-derivative-of-the-suspension` and {eq}`eq-norms-on-the-suspension`

$$
\begin{aligned}
\|D\varphi_t(z)D\pi(x,r)(v,0)\|&\leq A\|Df^n(x)v\|\leq AC\lambda^n\|v\|\\
&\leq A^2C\lambda^{-1}\lambda^t\|D\pi(x,r)(v,0)\| .
\end{aligned}
$$

For $v\in E^u_x$ we write $r-t=-n+r'$ with an integer $n\geq0$ and $0\leq r'<1$. Again $n>t-1$, and the same computation with $-t$ and $-n$
applies. So these spaces form a hyperbolic splitting of $\varphi$ over $\Lambda_f$ with the rate $-\log\lambda$, and $\Lambda_f$ is a
hyperbolic set. By {prf:ref}`cor-uniqueness-of-the-splitting-of-a-flow` its stable and unstable subspaces are $G^s_z$ and $G^u_z$.

*Let $\Lambda_f$ be a hyperbolic set of $\varphi$*, with a splitting that has the constant $C$ and the rate $\kappa$ and the subspaces
$G^s_z$ and $G^u_z$. Let $x\in\Lambda$ and $z=\pi(x,0)$. If $D\pi(x,0)(v,\rho)\in G^s_z$, then by {eq}`eq-derivative-of-the-suspension` and
{eq}`eq-norms-on-the-suspension`

$$
A^{-1}|\rho|\leq\|D\pi(f^n(x),0)(Df^n(x)v,\rho)\|=\|D\varphi_n(z)D\pi(x,0)(v,\rho)\|\qquad(n\geq0).
$$

The right side tends to $0$ as $n\to\infty$, and so $\rho=0$. In the same way $\rho=0$ if $D\pi(x,0)(v,\rho)\in G^u_z$. Hence there are
subspaces $E^s_x$ and $E^u_x$ of $T_xN$ with $G^s_z=D\pi(x,0)(E^s_x\times\{0\})$ and $G^u_z=D\pi(x,0)(E^u_x\times\{0\})$. Since $T_zN_f$ is
the direct sum of $G^s_z$, $\mathbb{R}X(z)=D\pi(x,0)(\{0\}\times\mathbb{R})$, and $G^u_z$, we get $T_xN=E^s_x\oplus E^u_x$. For $t=1$ and
$r=0$ equation {eq}`eq-derivative-of-the-suspension` says that $D\varphi_1(z)D\pi(x,0)(v,0)=D\pi(f(x),0)(Df(x)v,0)$. Since $D\varphi_1(z)$
maps $G^s_z$ onto $G^s_{\varphi_1(z)}$ and $\varphi_1(z)=\pi(f(x),0)$, it follows that $Df(x)E^s_x=E^s_{f(x)}$, and the same holds for
$E^u_x$. For $n\geq0$ and $v\in E^s_x$

$$
\begin{aligned}
\|Df^n(x)v\|&\leq A\|D\varphi_n(z)D\pi(x,0)(v,0)\|\\
&\leq ACe^{-\kappa n}\|D\pi(x,0)(v,0)\|\leq A^2Ce^{-\kappa n}\|v\| ,
\end{aligned}
$$

and in the same way $\|Df^{-n}(x)v\|\leq A^2Ce^{-\kappa n}\|v\|$ for $v\in E^u_x$. So $\Lambda$ is a hyperbolic set of $f$.

A hyperbolic set of $\varphi$ is compact and invariant. So by {prf:ref}`prop-invariant-sets-of-a-suspension` it is the set
$\pi(\Lambda\times\mathbb{R})$ for a compact set $\Lambda\subseteq N$ with $f(\Lambda)=\Lambda$, and $\Lambda$ is a hyperbolic set of $f$ by
what we have shown. This gives the description of all hyperbolic sets of $\varphi$. If $N$ is compact, then the last claim is the case
$\Lambda=N$, because $\pi(N\times\mathbb{R})=N_f$.
:::

:::{prf:corollary} Suspensions of toral automorphisms
:label: cor-suspensions-of-toral-automorphisms

Let $d\geq1$, let $A\in M_d(\mathbb{Z})$ with $\det A=1$ or $\det A=-1$, and let $T_A$ be the toral automorphism of $A$. The suspension of
$T_A$ is a flow on a compact manifold of dimension $d+1$. It is an Anosov flow if and only if no complex eigenvalue of $A$ has absolute
value $1$.
:::

:::{prf:proof}
The projection $\mathbb{R}^d\to\mathbb{T}^d$ is a surjective local diffeomorphism that carries $x\mapsto Ax$ to $T_A$
({prf:ref}`thm-hyperbolic-toral-automorphisms-are-anosov`, {prf:ref}`prop-local-isometry-properties`(1), and
{prf:ref}`prop-rules-for-toral-endomorphisms`(1)). So $T_A$ is smooth ({prf:ref}`prop-local-diffeomorphisms`(4)), and so is its inverse,
which is the toral automorphism of $A^{-1}$ ({prf:ref}`prop-toral-automorphisms`). The torus is compact
({prf:ref}`prop-properties-of-the-torus`(1)). The claim follows from {prf:ref}`thm-hyperbolic-sets-of-suspensions` and
{prf:ref}`thm-hyperbolic-toral-automorphisms-are-anosov`.
:::

(sec-af-examples)=
## Examples

:::{prf:example} The cat map, translations of tori, and a circle map
:label: ex-anosov-flows

1. Let $A$ be the matrix with the rows $(2,1)$ and $(1,1)$, let $\lambda=\frac{3-\sqrt5}2$, and let $e_-=(1-\sqrt5,2)$ and
   $e_+=(1+\sqrt5,2)$. Then $Ae_-=\lambda e_-$ and $Ae_+=\lambda^{-1}e_+$. The suspension $\varphi$ of the cat map $T_A$ is an Anosov flow
   on a compact manifold $M$ of dimension $3$ ({prf:ref}`cor-suspensions-of-toral-automorphisms`). There is a Riemannian metric on $M$ for
   which its splitting has the constant $1$ and the rate $\log\frac{3+\sqrt5}2$. To see this we give the vector
   $(\alpha e_-+\beta e_+,\rho)$ at the point $(x,r)$ of $\mathbb{T}^2\times\mathbb{R}$ the norm

   $$
   \bigl(\lambda^{2r}\alpha^2+\lambda^{-2r}\beta^2+\rho^2\bigr)^{1/2}.
   $$

   These are the norms of a smooth Riemannian metric. The map $F(x,r)=(T_A(x),r-1)$ preserves it, because its derivative replaces $\alpha$
   by $\lambda\alpha$ and $\beta$ by $\lambda^{-1}\beta$, and $\lambda^{2(r-1)}(\lambda\alpha)^2=\lambda^{2r}\alpha^2$ and
   $\lambda^{-2(r-1)}(\lambda^{-1}\beta)^2=\lambda^{-2r}\beta^2$. So there is a smooth Riemannian metric on $M$ for which the projection
   $\pi\colon\mathbb{T}^2\times\mathbb{R}\to M$ is a local isometry: the local diffeomorphism $\pi$ carries the inner products to $M$, and
   since $\pi=\pi\circ F^n$ for $n\in\mathbb{Z}$, the result does not depend on the choice of the point in $\mathbb{T}^2\times\mathbb{R}$.
   The derivative of $\varphi_t$ carries the image of $(\alpha e_-+\beta e_+,\rho)$ at $\pi(x,r)$ to the image of the same vector at
   $\pi(x,r+t)$. So it multiplies the norms of the stable vectors, those with $\beta=\rho=0$, by $\lambda^t$, and the norms of the unstable
   vectors, those with $\alpha=\rho=0$, by $\lambda^{-t}$. By {prf:ref}`cor-time-changes-of-anosov-flows` all time changes of $\varphi$ by
   positive functions of class $C^1$ are Anosov flows as well.
1. Let $d\geq2$ and $\omega\in\mathbb{R}^d$. The flow $\varphi_t(x)=x+t\omega$ on the torus $\mathbb{R}^d/\mathbb{Z}^d$ is not an Anosov
   flow, because its only hyperbolic set is the empty set ({prf:ref}`ex-hyperbolic-sets-of-flows`(2)). The same holds for the suspension of
   the identity of $\mathbb{T}^{d-1}$, by {prf:ref}`cor-suspensions-of-toral-automorphisms`.
1. Let $f$ be the diffeomorphism of the circle $\mathbb{R}/\mathbb{Z}$ that is induced by $x\mapsto x+\frac1{4\pi}\sin(2\pi x)$. Its
   hyperbolic sets are the four subsets of $\{0+\mathbb{Z},\frac12+\mathbb{Z}\}$ ({prf:ref}`ex-hyperbolic-sets`(3)). So the suspension of
   $f$, a flow on a compact manifold of dimension $2$, has exactly four hyperbolic sets by {prf:ref}`prop-invariant-sets-of-a-suspension`
   and {prf:ref}`thm-hyperbolic-sets-of-suspensions`: the empty set, two closed orbits, and their union. At the points of one closed orbit
   the stable subspace is $0$, and at those of the other one the unstable subspace is $0$. The whole manifold is not a hyperbolic set, in
   accordance with {prf:ref}`thm-stable-and-unstable-directions-of-anosov-flows`.
:::

% history

The notion comes from the study of geodesic flows. The book of Arnold and Avez of 1968 states, with a proof in an appendix, that the
geodesic flow on the unit tangent bundle of a compact connected Riemannian manifold of negative curvature is what is called an Anosov flow
here. It ascribes this theorem to Lobachevsky for surfaces of constant negative curvature, and says that Hadamard extended it to surfaces of
arbitrary negative curvature (Theorem 14.3 with footnote 7, p. 60 of {cite}`ArnoldAvez1968`). According to the book of Parry and Pollicott,
Anosov introduced the flows that now have his name as generalisations of the geodesic flows of compact surfaces of negative curvature, and
studied them in his thesis (p. 244 of {cite}`ParryPollicott1990`). According to the lecture notes of Fisher and Hasselblatt of 2018 the
definition turned into an axiom the instability by which Hopf had proved the ergodicity of such geodesic flows (p. 11 and p. 233 of
{cite}`FisherHasselblatt2018`). The monograph of Anosov of 1967 {cite:p}`Anosov1967`, which we have not seen, is the work that Smale's
survey of the same year cites for the theorem that Anosov flows on compact manifolds are structurally stable (Theorem 3.2, p. 800 of
{cite}`Smale1967`).

The name Anosov flow is used in Smale's survey, for flows on complete Riemannian manifolds, whether compact or not, whose tangent flow is
contracting on one invariant subbundle and expanding on a second one, while a third one has the direction of the flow (Section II.3, p. 800
of {cite}`Smale1967`). Arnold and Avez call the flows on compact connected manifolds $C$-flows, with a letter that they trace to the
terminology of Anosov (p. 53 and pp. 55–56 of {cite}`ArnoldAvez1968`). Their definition requires that the stable and the unstable subspaces
are not $0$. By {prf:ref}`thm-stable-and-unstable-directions-of-anosov-flows` this is automatic in dimension at least $2$.

A paper of Smale of 1963 on stable manifolds constructs from a diffeomorphism of a manifold a flow on a quotient of the product of the
manifold and the real line, and it shows that every flow with a cross-section is of this kind up to a diffeomorphism that carries orbits to
orbits (Section 2, pp. 99–100 of {cite}`Smale1963`). Smale's survey of 1967 calls this flow the suspension of the diffeomorphism (Section
II.1, p. 797 of {cite}`Smale1967`), and it states without a proof that the suspension of an Anosov diffeomorphism of a compact manifold is
an Anosov flow (Proposition 3.1, p. 800 of {cite}`Smale1967`). Both papers identify $(x,r)$ with $(f(x),r+1)$. In the convention of this
page the flow is then the suspension of $f^{-1}$, which is an Anosov diffeomorphism if and only if $f$ is one
({prf:ref}`prop-hyperbolic-sets-of-inverses-and-powers`(1)). The book of Arnold and Avez treats the suspension of the cat map in detail,
with the metric of {prf:ref}`ex-anosov-flows`(1), under the name of Smale, and it remarks that the construction applies to every Anosov
diffeomorphism (Example 13.5, pp. 56–59, and Remark 13.10, p. 59 of {cite}`ArnoldAvez1968`). In the other direction, a survey by Pesin says,
with a reference to Anosov, that a homeomorphism of a compact space is an Anosov diffeomorphism of a compact manifold if a topologically
transitive Anosov flow can be represented as a special flow over it, that is, as a suspension in which the time until the return is given by
a positive function instead of the constant $1$ (p. 119 of {cite}`Pesin1989`). The suspensions are the special flows for the constant
function $1$. The time changes of Anosov flows are discussed in the History of [](#sec-hyperbolic-sets-of-flows).

The time maps $\varphi_t$ with $t\neq0$ of an Anosov flow belong to a larger class of diffeomorphisms, the partially hyperbolic ones, for
which the tangent bundle has a third invariant part that is contracted and expanded less than the other two. Pesin's survey notes this for
the time maps of hyperbolic flows (p. 111 of {cite}`Pesin1989`), and the lecture notes of Fisher and Hasselblatt note it for the map
$\varphi_1$ (Example 5.5.4, p. 285 of {cite}`FisherHasselblatt2018`).

% formalisation-note

The definition of Anosov flows and the results of {prf:ref}`prop-operations-on-anosov-flows` are formalised in Tau Ceti (by the Tau Ceti
contributors), in the files `Basic.lean`, `Conjugacy.lean`, and `TimeChange.lean` of the folder `TauCeti/Dynamics/HyperbolicSet/Flow` and in
`TauCeti/Dynamics/HyperbolicSet/MetricChange.lean`. The file `TimeChange.lean` also contains the theorem that a time map of an Anosov flow
on a nonempty manifold is not an Anosov diffeomorphism. The mapping torus of a diffeomorphism and its suspension are in the folder
`TauCeti/Geometry/Manifold`, for diffeomorphisms of class $C^n$ of locally compact Hausdorff manifolds. The file
`Instances/MappingTorus.lean` has the manifold and the flow, `VectorField/MappingTorus.lean` has the generator, and
`VectorField/MappingTorus/Linearization.lean` has the derivatives of the time maps. That the stable and the unstable subspaces of an Anosov
flow are not $0$, the invariant sets and the hyperbolic sets of a suspension, and time changes of Anosov flows by functions that are not
constant were not found in Tau Ceti.
