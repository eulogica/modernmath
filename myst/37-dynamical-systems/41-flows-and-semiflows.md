(sec-flows-and-semiflows)=
# Flows and semiflows

A flow on a topological space is a continuous action of time on the space: every time gives a map of the space into itself, the time zero
gives the identity, and the sum of two times gives the composite of their maps. If the times are the real numbers, then a flow is a
one-parameter group of homeomorphisms. If only the times $t\geq0$ are allowed, it is called a semiflow, and for the natural numbers it
consists of the iterates of one continuous map. For example, the maps $\varphi_t(x)=e^{-t}x$ of $\mathbb{R}^n$ form a flow. The origin is
its only rest point, and every other point moves on a ray towards the origin without reaching it. For $x\neq0$ the number $-\log\|x\|$ grows
by $t$ in the time $t$. So it serves as a clock, and on the complement of the origin the flow is conjugate to a translation flow on the
product of the real line and the unit sphere ({prf:ref}`thm-time-coordinates`).

This page contains, as its main results, the description, by means of time coordinates, of the flows of the real line that are conjugate to
a translation ({prf:ref}`thm-time-coordinates` and {prf:ref}`cor-parallelisable-flows`); the theorem that the time maps of a flow of the
real line are homotopic to the identity ({prf:ref}`cor-time-maps-homotopic-to-the-identity`); the behaviour of invariant sets and orbits
({prf:ref}`prop-flow-invariant-sets` and {prf:ref}`prop-flow-orbits`); and the description of the finite forward orbits of a map
({prf:ref}`prop-finite-forward-orbits`).

It also contains the definitions of flows ({prf:ref}`def-topological-flow`), of invariant sets ({prf:ref}`def-flow-invariant-set`), of
operations on flows, such as restriction and reversal ({prf:ref}`def-operations-on-flows`), of orbits and rest points
({prf:ref}`def-flow-orbit`), of semiconjugacies and factors ({prf:ref}`def-semiconjugacy-of-flows`), and of parallelisable flows
({prf:ref}`def-parallelisable-flow`); the properties of the time maps ({prf:ref}`prop-time-maps`) and their uniform convergence on compact
spaces ({prf:ref}`prop-uniform-convergence-of-time-maps`); the flows of $\mathbb{N}$ and $\mathbb{Z}$ ({prf:ref}`prop-discrete-time-flows`)
and of connected monoids ({prf:ref}`prop-flows-of-connected-monoids`); examples ({prf:ref}`ex-topological-flows`); the invariant sets and
the orbits after a change of time ({prf:ref}`prop-invariance-and-change-of-time`); the rules for semiconjugacies
({prf:ref}`prop-semiconjugacies-of-flows`) and their effect on orbits and on convergence ({prf:ref}`prop-orbits-under-semiconjugacies` and
{prf:ref}`prop-convergence-of-trajectories-under-inducing-maps`); consequences of compactness for the times at which points and open sets
are reached ({prf:ref}`lem-points-joined-by-compact-times`, {prf:ref}`prop-divergence-of-times`, and {prf:ref}`prop-uniform-hitting-time`);
homotopies along trajectories ({prf:ref}`prop-homotopy-along-trajectories` and
{prf:ref}`cor-homotopy-equivalence-of-forward-invariant-sets`); the properness of flows with a time coordinate
({prf:ref}`prop-flows-with-a-time-coordinate-are-proper`); the time skew map ({prf:ref}`prop-time-skew-map`); and integrals and time
averages along orbits ({prf:ref}`prop-phase-shift-of-orbit-integrals` and {prf:ref}`cor-time-averages-along-an-orbit`). Limit sets are the
subject of [](#sec-omega-limit-sets).

**Conventions.** $\mathbb{N}=\{0,1,2,\dots\}$. A topological monoid ({prf:ref}`def-unit-topology`) whose elements are regarded as times is
written additively, with the neutral element $0$, also if its addition is not commutative. The monoids $\mathbb{N}$ and $\mathbb{Z}$ carry
the discrete topology, $[0,\infty)$ and $\mathbb{R}$ carry the usual topology, and all four carry the usual order. Unlike on other pages of
this area, compact spaces and topological groups need not be Hausdorff spaces.

(sec-flow-time-maps)=
## Flows and their time maps

The times of a flow form a topological monoid. So one definition covers the flows of the real line, the semiflows, and the iteration of a
map.

:::{prf:definition} Flow, semiflow
:label: def-topological-flow

Let $T$ be a topological monoid, written additively, whose elements are called *times*, and let $X$ be a topological space. A *flow* of $T$
on $X$ is a continuous map $\varphi\colon T\times X\to X$, $(t,x)\mapsto\varphi_t(x)$, with

$$
\varphi_0(x)=x\qquad\text{and}\qquad\varphi_{s+t}(x)=\varphi_s(\varphi_t(x))\qquad\text{for all }s,t\in T\text{ and }x\in X .
$$

The map $\varphi_t\colon X\to X$ is the *time map* of $\varphi$ for the time $t$, or its time-$t$ map, and the map $t\mapsto\varphi_t(x)$
from $T$ to $X$ is the *trajectory* of the point $x$. A *semiflow* is a flow of $[0,\infty)$.

An *ordered topological monoid* is a topological monoid $T$ with a preorder $\leq$ such that $s\leq t$ implies $r+s\leq r+t$ for all
$r,s,t\in T$. In this case $T_+=\{t\in T:t\geq0\}$ is a submonoid of $T$, because $s+t\geq s+0=s\geq0$ for $s,t\geq0$.
:::

The conditions say that $T$ acts on $X$ and that the action is continuous. A flow in the narrower sense of {prf:ref}`def-flow` is a flow as
here whose times form a Hausdorff topological group and whose space is a nonempty compact Hausdorff space. The word flow without further
qualification often means a flow of $\mathbb{R}$. Local flows, in which a trajectory is defined only for a part of the times, are not
treated here.

:::{prf:proposition} Time maps
:label: prop-time-maps

Let $\varphi$ be a flow of a topological monoid $T$ on a topological space $X$.

1. The time maps $\varphi_t\colon X\to X$ and the trajectories $t\mapsto\varphi_t(x)$ are continuous. For $t\in T$ and $n\in\mathbb{N}$ let
   $nt$ be the sum of $n$ terms $t$. Then $\varphi_{nt}=(\varphi_t)^n$.
1. If $T$ is commutative, then $\varphi_s\circ\varphi_t=\varphi_t\circ\varphi_s$ for all $s,t\in T$.
1. If $T$ is a group, then $\varphi_t$ is a homeomorphism of $X$ onto itself with the inverse $\varphi_{-t}$ for every $t\in T$.
:::

:::{prf:proof}
(1) The time maps and the trajectories are partial maps of a continuous map ({prf:ref}`prop-product-sections`(3)). The formula follows from
$\varphi_{(n+1)t}=\varphi_t\circ\varphi_{nt}$ by induction.

(2) Both sides are equal to $\varphi_{s+t}$.

(3) We have $\varphi_t\circ\varphi_{-t}=\varphi_{-t}\circ\varphi_t=\varphi_0=\mathrm{id}$, and both maps are continuous by (1).
:::

For the discrete monoids $\mathbb{N}$ and $\mathbb{Z}$ a flow is determined by its time map for the time $1$.

:::{prf:proposition} Flows of the natural numbers and of the integers
:label: prop-discrete-time-flows

Let $X$ be a topological space.

1. If $f\colon X\to X$ is a continuous map, then $\varphi_n=f^n$ defines a flow $\varphi$ of $\mathbb{N}$ on $X$. Every flow of $\mathbb{N}$
   on $X$ is of this form for exactly one continuous map $f$, namely $f=\varphi_1$.
1. If $f$ is a homeomorphism of $X$ onto itself, then $\varphi_n=f^n$ defines a flow $\varphi$ of $\mathbb{Z}$ on $X$. Every flow of
   $\mathbb{Z}$ on $X$ is of this form for exactly one homeomorphism $f$, namely $f=\varphi_1$.
:::

:::{prf:proof}
Let $T$ be $\mathbb{N}$ or $\mathbb{Z}$, and let $\varphi\colon T\times X\to X$ be a map. The sets $\{n\}\times X$ are open and cover
$T\times X$. So $\varphi$ is continuous if and only if its restriction to each of them is continuous ({prf:ref}`prop-pasting`(1)), that is,
if and only if every map $\varphi_n$ is continuous ({prf:ref}`prop-product-sections`(2)). The iterates of a continuous map are continuous,
and so are all powers of a homeomorphism. Together with $f^0=\mathrm{id}$ and $f^{m+n}=f^m\circ f^n$ this gives the first claims of (1) and
(2).

Conversely let $\varphi$ be a flow of $T$, and let $f=\varphi_1$. By {prf:ref}`prop-time-maps`(1) the map $f$ is continuous, and
$\varphi_n=f^n$ for $n\in\mathbb{N}$. If $T=\mathbb{Z}$, then $f$ is a homeomorphism, and $\varphi_{-n}$ is the inverse of $\varphi_n=f^n$
for $n\in\mathbb{N}$, by {prf:ref}`prop-time-maps`(3). So $\varphi_{-n}=f^{-n}$. The map $f$ is determined by $\varphi$, since
$f=\varphi_1$.
:::

If the times form a connected space, then every point stays in its connected component. In particular a flow of $\mathbb{R}$ on a discrete
space moves no point.

:::{prf:proposition} Flows of connected monoids
:label: prop-flows-of-connected-monoids

Let $\varphi$ be a flow of a connected topological monoid $T$ on a topological space $X$, for instance a semiflow or a flow of $\mathbb{R}$.

1. For every $x\in X$ the set $\{\varphi_t(x):t\in T\}$ is connected. So every time map sends every connected component of $X$ into itself.
1. If $X$ is totally disconnected, for instance discrete, then $\varphi_t(x)=x$ for all $t\in T$ and $x\in X$.
:::

:::{prf:proof}
The monoids $[0,\infty)$ and $\mathbb{R}$ are connected by {prf:ref}`thm-connected-subsets-line`.

(1) The set is the image of the connected space $T$ under the trajectory of $x$, and so it is connected ({prf:ref}`thm-connected-image`). It
contains $\varphi_0(x)=x$. Hence it is contained in the connected component of $x$ ({prf:ref}`prop-connected-components`(1)).

(2) By (1) and the definition of a totally disconnected space the set consists of the point $x$ alone. Discrete spaces are totally
disconnected by {prf:ref}`prop-totally-separated-spaces`.
:::

On a compact space the time maps depend continuously on the time, uniformly in the point.

:::{prf:proposition} Uniform convergence of the time maps
:label: prop-uniform-convergence-of-time-maps

Let $\varphi$ be a flow of a topological monoid $T$ on a compact uniform space $X$, and let $s\in T$. Then $\varphi_r$ converges uniformly
to $\varphi_s$ as $r\to s$: for every entourage $V$ of $X$ there is a neighbourhood $U$ of $s$ in $T$ with
$(\varphi_s(x),\varphi_r(x))\in V$ for all $r\in U$ and $x\in X$.
:::

:::{prf:proof}
The map $(r,x)\mapsto(\varphi_s(x),\varphi_r(x))$ from $T\times X$ to $X\times X$ is continuous, and it sends the points $(s,x)$ into the
diagonal. The entourage $V$ is a neighbourhood of the diagonal ({prf:ref}`prop-uniform-topology`(3)). So the set of the pairs $(r,x)$ with
$(\varphi_s(x),\varphi_r(x))\in V$ is a neighbourhood of $\{s\}\times X$. By the tube lemma ({prf:ref}`thm-tube-lemma`) it contains
$U\times X$ for a neighbourhood $U$ of $s$.
:::

:::{prf:example} Flows and semiflows
:label: ex-topological-flows

1. For every topological monoid $T$ and every topological space $X$ the identity maps $\varphi_t=\mathrm{id}_X$ form a flow.
1. The *translation flow* of $\mathbb{R}$ on itself is given by $\varphi_t(x)=t+x$.
1. Let $E$ be a real normed space. The maps $\varphi_t(x)=e^{-t}x$ form a flow of $\mathbb{R}$ on $E$.
1. The maps $\varphi_t(z)=e^{it}z$ form a flow of $\mathbb{R}$ on the circle $\{z\in\mathbb{C}:|z|=1\}$.
1. The maps $\varphi_t(x)=\max(x-t,0)$ form a semiflow on $[0,\infty)$. For $t>0$ the map $\varphi_t$ is not injective, and so this semiflow
   does not consist of the time maps with $t\geq0$ of a flow of $\mathbb{R}$.
1. Let $\theta\colon\mathbb{R}\times M\to M$ be a smooth action of $\mathbb{R}$ on a smooth manifold $M$ as in
   {prf:ref}`prop-smooth-global-flows`. Then $\varphi_t(p)=\theta(t,p)$ is a flow of $\mathbb{R}$ on $M$, and its trajectories are the
   maximal integral curves of a complete vector field.
1. Let $S$ be a strongly continuous semigroup on a Banach space $X$. Then $\varphi_t(x)=S(t)x$ is a semiflow on $X$.
:::

:::{prf:proof}
In the items (1) to (4) the map $(t,x)\mapsto\varphi_t(x)$ is continuous, and the two equations are clear.

(5) The map is continuous. For $s,t,x\geq0$ we have $\max(\max(x-t,0)-s,0)=\max(x-t-s,-s,0)=\max(x-(s+t),0)$. For $t>0$ the points $0$ and
$t$ have the same image under $\varphi_t$, whereas the time maps of a flow of $\mathbb{R}$ are bijective ({prf:ref}`prop-time-maps`(3)).

(6) A smooth map is continuous, and the equations are assumed. The statement on the trajectories is {prf:ref}`prop-smooth-global-flows`.

(7) The equations are part of the definition of a strongly continuous semigroup, and $(t,x)\mapsto S(t)x$ is continuous by
{prf:ref}`prop-semigroup-orbits-continuous`(2).
:::

(sec-flow-invariance)=
## Invariant sets and orbits

A set is invariant if no trajectory that starts in the set leaves it.

:::{prf:definition} Invariant set, forward invariant set, maximal invariant subset
:label: def-flow-invariant-set

Let $\varphi$ be a flow of a topological monoid $T$ on a topological space $X$. A set $A\subseteq X$ is *invariant* under $\varphi$ if
$\varphi_t(A)\subseteq A$ for all $t\in T$. If $T$ is an ordered topological monoid, then $A$ is *forward invariant* if
$\varphi_t(A)\subseteq A$ for all $t\in T$ with $t\geq0$. For a set $P\subseteq X$ the set

$$
\operatorname{Inv}_\varphi(P)=\{x\in X:\varphi_t(x)\in P\text{ for all }t\in T\}
$$

is the *maximal invariant subset* of $P$.
:::

This is the notion of invariance for actions of monoids in {prf:ref}`def-minimal-action`. Every invariant set is forward invariant, and the
two notions agree if $t\geq0$ for all $t\in T$, as in $\mathbb{N}$ and in $[0,\infty)$. The word invariant is also used for the stronger
condition that $\varphi_t(A)=A$ for all $t\in T$. For groups the two conditions are equivalent by {prf:ref}`prop-flow-invariant-sets`(2),
but not for semiflows: in {prf:ref}`ex-topological-flows`(5) the set $[0,1]$ is invariant, and $\varphi_t([0,1])=\{0\}$ for $t\geq1$. The
name of $\operatorname{Inv}_\varphi(P)$ is justified by {prf:ref}`prop-flow-invariant-sets`(4).

:::{prf:proposition} Invariant sets
:label: prop-flow-invariant-sets

Let $\varphi$ be a flow of a topological monoid $T$ on a topological space $X$.

1. The union and the intersection of a family of invariant sets are invariant, and the closure of an invariant set is invariant. The same
   holds for forward invariant sets if $T$ is an ordered topological monoid.
1. Let $T$ be a group. For a set $A\subseteq X$ the following are equivalent:
   - (a) $A$ is invariant;
   - (b) $\varphi_t(A)=A$ for all $t\in T$;
   - (c) for all $t\in T$ and $x\in X$ we have $\varphi_t(x)\in A$ if and only if $x\in A$.
1. If $T$ is a group and $A$ is invariant, then $X\setminus A$, the interior of $A$, and the frontier of $A$ are invariant.
1. Let $P\subseteq X$. The set $\operatorname{Inv}_\varphi(P)$ is invariant and contained in $P$, and it contains every invariant subset of
   $P$. If $P$ is closed, then $\operatorname{Inv}_\varphi(P)$ is closed.
:::

:::{prf:proof}
(1) The statements on unions and intersections are clear. Let $\varphi_t(A)\subseteq A$. Since $\varphi_t$ is continuous, we have
$\varphi_t(\overline{A})\subseteq\overline{\varphi_t(A)}\subseteq\overline{A}$ ({prf:ref}`thm-continuity-criteria`).

(2) Suppose that $A$ is invariant. If $x\in A$, then $\varphi_t(x)\in A$. If $\varphi_t(x)\in A$, then $x=\varphi_{-t}(\varphi_t(x))\in A$.
So (c) holds. If (c) holds, then $\varphi_t(A)\subseteq A$ for every $t$, and also $A=\varphi_t(\varphi_{-t}(A))\subseteq\varphi_t(A)$. So
(b) holds, and (b) implies (a).

(3) The condition (c) in (2) for $A$ is the same as this condition for $X\setminus A$. By (b) the homeomorphism $\varphi_t$ maps $A$ onto
itself, and so it maps the interior and the frontier of $A$ onto themselves ({prf:ref}`prop-homeomorphisms`(2)).

(4) Let $x\in\operatorname{Inv}_\varphi(P)$ and $t\in T$. For $s\in T$ we have $\varphi_s(\varphi_t(x))=\varphi_{s+t}(x)\in P$. So
$\varphi_t(x)\in\operatorname{Inv}_\varphi(P)$. With $t=0$ we get $x\in P$. If $A\subseteq P$ is invariant and $x\in A$, then
$\varphi_t(x)\in A\subseteq P$ for all $t\in T$. Finally $\operatorname{Inv}_\varphi(P)$ is the intersection of the sets $\varphi_t^{-1}(P)$
with $t\in T$, which are closed if $P$ is closed.
:::

New flows arise from a given flow by a change of the times, by restriction to an invariant set, by products, and by transport to another
space.

:::{prf:definition} Operations on flows
:label: def-operations-on-flows

Let $\varphi$ be a flow of a topological monoid $T$ on a topological space $X$.

1. Let $h\colon S\to T$ be a continuous homomorphism of topological monoids. The *change of time* of $\varphi$ along $h$ is the flow
   $h^*\varphi$ of $S$ on $X$ with $(h^*\varphi)_s=\varphi_{h(s)}$. For a submonoid $S$ of $T$ and the inclusion $h$ it is the *restriction*
   of $\varphi$ to $S$. For $T=\mathbb{R}$ and $h(t)=ct$ with $c\in\mathbb{R}$ it is the flow $t\mapsto\varphi_{ct}$.
1. Let $T$ be a commutative topological group. The *reversed flow* $\varphi^-$ is the change of time along $t\mapsto-t$, so that
   $\varphi^-_t=\varphi_{-t}$.
1. Let $A\subseteq X$ be invariant. The *restriction* of $\varphi$ to $A$ is the flow $\varphi|_A$ of $T$ on the subspace $A$ with
   $(\varphi|_A)_t(x)=\varphi_t(x)$ for $x\in A$.
1. Let $\psi$ be a flow of $T$ on a topological space $Y$. The *product* of $\varphi$ and $\psi$ is the flow $\varphi\times\psi$ of $T$ on
   $X\times Y$ with $(\varphi\times\psi)_t(x,y)=(\varphi_t(x),\psi_t(y))$.
1. Let $k\colon X\to Y$ be a homeomorphism onto a topological space $Y$. The flow *transported* by $k$ is the flow $k_*\varphi$ of $T$ on
   $Y$ with $(k_*\varphi)_t=k\circ\varphi_t\circ k^{-1}$.

In each case the map is continuous, as a composite of continuous maps, and the two equations in {prf:ref}`def-topological-flow` follow from
those for $\varphi$ and $\psi$, since $h(0)=0$ and $h(s+s')=h(s)+h(s')$ in (1). The map $t\mapsto-t$ is a homomorphism because $T$ is
commutative.
:::

The orbit of a point is the set through which its trajectory runs.

:::{prf:definition} Orbit, forward orbit, rest point
:label: def-flow-orbit

Let $\varphi$ be a flow of a topological monoid $T$ on a topological space $X$, and let $x\in X$. The *orbit* of $x$ is the set
$O_\varphi(x)=\{\varphi_t(x):t\in T\}$. If $T$ is an ordered topological monoid, then the *forward orbit* of $x$ is the set
$O^+_\varphi(x)=\{\varphi_t(x):t\in T,\ t\geq0\}$. The point $x$ is a *rest point* of $\varphi$ if $\varphi_t(x)=x$ for all $t\in T$.

For a map $f\colon X\to X$ of a set $X$ the *forward orbit* of $x$ under $f$ is the set $O^+_f(x)=\{f^n(x):n\in\mathbb{N}\}$. If $X$ is a
topological space and $f$ is continuous, then this is the orbit, and also the forward orbit, of $x$ for the flow of $\mathbb{N}$ that
consists of the iterates of $f$.
:::

For a group $T$ the orbits are those of {prf:ref}`def-orbits`, and the forward orbit of $x$ is the orbit of $x$ for the restriction of
$\varphi$ to $T_+$. Rest points are also called fixed points, stationary points, or equilibria.

:::{prf:proposition} Orbits
:label: prop-flow-orbits

Let $\varphi$ be a flow of a topological monoid $T$ on a topological space $X$, and let $x,y\in X$.

1. The orbit $O_\varphi(x)$ is the smallest invariant set that contains $x$. If $T$ is an ordered topological monoid, then $O^+_\varphi(x)$
   is the smallest forward invariant set that contains $x$, and $O^+_\varphi(x)\subseteq O_\varphi(x)$.
1. If $T$ is a group, then $y\in O_\varphi(x)$ if and only if $O_\varphi(y)=O_\varphi(x)$. So the orbits form a partition of $X$.
1. Let $T$ be an ordered topological monoid that is a group, and let its preorder be a linear order. If $\varphi_t(x)=x$ for all $t>0$, then
   $x$ is a rest point.
1. If $X$ is a Hausdorff space, then the set of the rest points is closed.
:::

:::{prf:proof}
(1) For $s,t\in T$ we have $\varphi_s(\varphi_t(x))=\varphi_{s+t}(x)$. So $O_\varphi(x)$ is invariant, and it contains $\varphi_0(x)=x$. An
invariant set that contains $x$ contains $\varphi_t(x)$ for every $t\in T$. The same argument with times $s,t\geq0$, whose sum is $\geq0$,
proves the statement on the forward orbit. The inclusion is clear.

(2) If $O_\varphi(y)=O_\varphi(x)$, then $y\in O_\varphi(x)$. Conversely let $y=\varphi_t(x)$. Then $x=\varphi_{-t}(y)$. By (1) we have
$O_\varphi(y)\subseteq O_\varphi(x)$ and $O_\varphi(x)\subseteq O_\varphi(y)$. Every point lies in its own orbit, and so the orbits form a
partition.

(3) Let $t<0$. Adding $-t$ on the left we get $0\leq-t$, and $-t\neq0$. So $\varphi_{-t}(x)=x$, and
$\varphi_t(x)=\varphi_t(\varphi_{-t}(x))=\varphi_0(x)=x$. The case $t=0$ is clear.

(4) The set of the rest points is the intersection of the sets $\{x\in X:\varphi_t(x)=x\}$ with $t\in T$, which are closed by
{prf:ref}`prop-coincidence-set`(1).
:::

The invariant sets, the orbits, and the rest points of a flow depend only on the set of its time maps, and not on the way in which the times
label these maps. So they remain the same if the time is reversed.

:::{prf:proposition} Invariance, orbits, and changes of time
:label: prop-invariance-and-change-of-time

Let $\varphi$ be a flow of a topological monoid $T$ on a topological space $X$.

1. Let $h\colon S\to T$ be a continuous homomorphism of topological monoids. Every invariant set of $\varphi$ is invariant under
   $h^*\varphi$, and every rest point of $\varphi$ is a rest point of $h^*\varphi$. If $h$ is surjective, then $\varphi$ and $h^*\varphi$
   have the same invariant sets, the same orbits, and the same rest points.
1. If $T$ is a commutative topological group, then $\varphi$ and the reversed flow $\varphi^-$ have the same invariant sets, the same
   orbits, and the same rest points, and $(\varphi^-)^-=\varphi$.
1. If $A\subseteq X$ is invariant and $x\in A$, then the orbits of $x$ under $\varphi|_A$ and under $\varphi$ are equal.
:::

:::{prf:proof}
(1) The time maps of $h^*\varphi$ are the maps $\varphi_{h(s)}$ with $s\in S$. They are among the time maps of $\varphi$, and they are all
of them if $h$ is surjective. The three notions depend only on the set of the time maps.

(2) The homomorphism $t\mapsto-t$ is surjective, and $-(-t)=t$.

(3) Both orbits are the set of the points $\varphi_t(x)$ with $t\in T$.
:::

(sec-forward-orbits-of-a-map)=
## Forward orbits of a map

The next proposition is about maps of sets and needs no topology. A forward orbit is finite if and only if the iterates reach a periodic
point, and then the points of the orbit are the first iterates.

:::{prf:proposition} Finite forward orbits
:label: prop-finite-forward-orbits

Let $f\colon X\to X$ be a map of a set $X$, and let $x\in X$.

1. $O^+_f(f(x))=f(O^+_f(x))$ and $O^+_f(x)=\{x\}\cup O^+_f(f(x))$.
1. The following are equivalent:
   - (a) the forward orbit $O^+_f(x)$ is finite;
   - (b) there are integers $0\leq m<n$ with $f^m(x)=f^n(x)$;
   - (c) $f^m(x)$ is a periodic point of $f$ for some $m\in\mathbb{N}$.
1. If $O^+_f(x)$ is finite and $N$ is the number of its points, then the points $x,f(x),\dots,f^{N-1}(x)$ are distinct, and
   $O^+_f(x)=\{x,f(x),\dots,f^{N-1}(x)\}$.
1. Let $y\in X$ be a point with $y\in O^+_f(z)$ for all $z\in X$, and let $d(z)$ be the least $n\in\mathbb{N}$ with $f^n(z)=y$. Then
   $d(f(z))=d(z)-1$ for all $z\in X$ with $z\neq y$.
:::

:::{prf:proof}
(1) Both sides of the first equation are $\{f^{n+1}(x):n\in\mathbb{N}\}$, and $O^+_f(x)$ is the union of this set and $\{f^0(x)\}=\{x\}$.

(2) If (a) holds, then the points $f^n(x)$ with $n\in\mathbb{N}$ cannot be distinct, and (b) follows. If (b) holds, then
$f^{n-m}(f^m(x))=f^n(x)=f^m(x)$, and so $f^m(x)$ is periodic. If (c) holds, then there is $p\geq1$ with $f^{m+p}(x)=f^m(x)$. For $k\geq m+p$
we get $f^k(x)=f^{k-m-p}(f^{m+p}(x))=f^{k-p}(x)$. By induction every point of the forward orbit is one of the points $f^k(x)$ with $k<m+p$.

(3) Since the orbit is finite, there is a greatest integer $n\geq1$ such that the points $f^k(x)$ with $0\leq k<n$ are distinct. Then
$f^n(x)=f^m(x)$ for some $m<n$. By the argument in (2), with $p=n-m$, every point of the forward orbit is one of the points $f^k(x)$ with
$k<n$. So the forward orbit has exactly $n$ points, and $n=N$.

(4) We have $d(z)\geq1$, since $z\neq y$. The equation $f^{d(z)-1}(f(z))=y$ gives $d(f(z))\leq d(z)-1$, and the equation
$f^{d(f(z))+1}(z)=f^{d(f(z))}(f(z))=y$ gives $d(z)\leq d(f(z))+1$.
:::

A point with a finite forward orbit is also called *preperiodic*, or eventually periodic. By (3) every point of a finite forward orbit with
$N$ points is reached after fewer than $N$ steps.

(sec-flow-semiconjugacies)=
## Semiconjugacies

Flows on different spaces with the same times are compared by maps that carry trajectories to trajectories.

:::{prf:definition} Semiconjugacy, conjugacy, factor
:label: def-semiconjugacy-of-flows

Let $\varphi$ and $\psi$ be flows of a topological monoid $T$ on topological spaces $X$ and $Y$. A map $\pi\colon X\to Y$ is *equivariant*
from $\varphi$ to $\psi$ if $\pi(\varphi_t(x))=\psi_t(\pi(x))$ for all $t\in T$ and $x\in X$. A *semiconjugacy* from $\varphi$ to $\psi$ is
a continuous, surjective, and equivariant map $X\to Y$. If there is one, then $\psi$ is a *factor* of $\varphi$. A *conjugacy* from
$\varphi$ to $\psi$ is an equivariant homeomorphism $X\to Y$. If there is one, then $\varphi$ and $\psi$ are *conjugate*.
:::

A map is equivariant if and only if it semiconjugates $\varphi_t$ to $\psi_t$ for every $t\in T$, in the sense of Page
{prf:ref}`sec-periodic-points`. For the flows of {prf:ref}`def-flow` the continuous equivariant maps are the $G$-maps, and the factors are
the same as there.

:::{prf:proposition} Rules for semiconjugacies
:label: prop-semiconjugacies-of-flows

Let $\varphi$, $\psi$, and $\chi$ be flows of a topological monoid $T$ on topological spaces $X$, $Y$, and $Z$.

1. If $\pi$ is a semiconjugacy from $\varphi$ to $\psi$ and $\varrho$ is a semiconjugacy from $\psi$ to $\chi$, then $\varrho\circ\pi$ is a
   semiconjugacy from $\varphi$ to $\chi$. So every flow is a factor of itself, and a factor of a factor of $\varphi$ is a factor of
   $\varphi$.
1. Let $\varphi'$ be a flow of $T$ on $X$. The identity map of $X$ is a semiconjugacy from $\varphi$ to $\varphi'$ if and only if
   $\varphi=\varphi'$.
1. If $k$ is a conjugacy from $\varphi$ to $\psi$, then $k^{-1}$ is a conjugacy from $\psi$ to $\varphi$.
1. If $k\colon X\to Y$ is a homeomorphism, then the transported flow $k_*\varphi$ is the only flow of $T$ on $Y$ for which $k$ is a
   conjugacy from $\varphi$.
:::

:::{prf:proof}
(1) The composite is continuous and surjective, and $\varrho(\pi(\varphi_t(x)))=\varrho(\psi_t(\pi(x)))=\chi_t(\varrho(\pi(x)))$. The
identity map is a semiconjugacy from $\varphi$ to $\varphi$.

(2) The identity map is continuous and surjective, and it is equivariant if and only if $\varphi_t(x)=\varphi'_t(x)$ for all $t$ and $x$.

(3) For $y=k(x)$ we have $k^{-1}(\psi_t(y))=k^{-1}(k(\varphi_t(x)))=\varphi_t(k^{-1}(y))$.

(4) The map $k$ is equivariant from $\varphi$ to a flow $\psi'$ on $Y$ if and only if $k\circ\varphi_t=\psi'_t\circ k$ for all $t\in T$,
that is, if and only if $\psi'_t=k\circ\varphi_t\circ k^{-1}$ for all $t\in T$.
:::

:::{prf:proposition} Orbits and invariant sets under equivariant maps
:label: prop-orbits-under-semiconjugacies

Let $\pi\colon X\to Y$ be an equivariant map from a flow $\varphi$ of a topological monoid $T$ on $X$ to a flow $\psi$ of $T$ on $Y$.

1. For every $x\in X$ we have $\pi(O_\varphi(x))=O_\psi(\pi(x))$, and $\pi(O^+_\varphi(x))=O^+_\psi(\pi(x))$ if $T$ is an ordered
   topological monoid. If $x$ is a rest point of $\varphi$, then $\pi(x)$ is a rest point of $\psi$.
1. If $A\subseteq X$ is invariant under $\varphi$, then $\pi(A)$ is invariant under $\psi$. If $B\subseteq Y$ is invariant under $\psi$,
   then $\pi^{-1}(B)$ is invariant under $\varphi$. The same holds for forward invariant sets if $T$ is an ordered topological monoid.
1. If $T$ is commutative, then every time map $\varphi_s$ is equivariant from $\varphi$ to $\varphi$. So
   $\varphi_s(O_\varphi(x))=O_\varphi(\varphi_s(x))$ for every $x\in X$, and $\varphi_s$ maps invariant sets onto invariant sets.
:::

:::{prf:proof}
(1) The image of the point $\varphi_t(x)$ is $\psi_t(\pi(x))$. If $\varphi_t(x)=x$, then $\psi_t(\pi(x))=\pi(\varphi_t(x))=\pi(x)$.

(2) If $\varphi_t(A)\subseteq A$, then $\psi_t(\pi(A))=\pi(\varphi_t(A))\subseteq\pi(A)$. If $\psi_t(B)\subseteq B$ and $\pi(x)\in B$, then
$\pi(\varphi_t(x))=\psi_t(\pi(x))\in B$.

(3) This is {prf:ref}`prop-time-maps`(2), together with (1) and (2).
:::

:::{prf:proposition} Convergence of trajectories under inducing maps
:label: prop-convergence-of-trajectories-under-inducing-maps

Let $\pi\colon X\to Y$ be an inducing map that is equivariant from a flow $\varphi$ of a topological monoid $T$ on $X$ to a flow $\psi$ of
$T$ on $Y$, for instance a conjugacy or the inclusion of an invariant subspace. Let $\mathcal{F}$ be a filter on $T$, and let $x,y\in X$.
Then $\varphi_t(y)$ tends to $x$ as $t$ tends along $\mathcal{F}$ if and only if $\psi_t(\pi(y))$ tends to $\pi(x)$ as $t$ tends along
$\mathcal{F}$.
:::

:::{prf:proof}
By {prf:ref}`prop-embeddings`(1) the sets $\pi^{-1}(W)$, where $W$ runs through the neighbourhoods of $\pi(x)$, are neighbourhoods of $x$,
and every neighbourhood of $x$ contains one of them. The set of the times $t$ with $\varphi_t(y)\in\pi^{-1}(W)$ is the set of the times $t$
with $\psi_t(\pi(y))\in W$. So all these sets belong to $\mathcal{F}$ if and only if $\varphi_t(y)$ tends to $x$, and if and only if
$\psi_t(\pi(y))$ tends to $\pi(x)$. Homeomorphisms and inclusions of subspaces are inducing by {prf:ref}`prop-embeddings`(3).
:::

(sec-flow-compactness)=
## Times and compactness

The statements of this section use compactness to control the times at which a point or a set is reached.

:::{prf:lemma} Points joined by times in a compact set
:label: lem-points-joined-by-compact-times

Let $\varphi$ be a flow of a topological monoid $T$ on a Hausdorff space $X$, and let $K\subseteq T$ be compact. Then the set
$\{(x,\varphi_t(x)):x\in X,\ t\in K\}$ is closed in $X\times X$.
:::

:::{prf:proof}
The maps $(t,(x,y))\mapsto\varphi_t(x)$ and $(t,(x,y))\mapsto y$ from $K\times(X\times X)$ to $X$ are continuous. So the set
$\{(t,(x,y)):\varphi_t(x)=y\}$ is closed in $K\times(X\times X)$ ({prf:ref}`prop-coincidence-set`(1)). The set in question is its image
under the projection to $X\times X$, and this projection is a closed map, because $K$ is a compact space ({prf:ref}`thm-closed-projection`).
:::

So a limit of points $(y_i,\varphi_{t_i}(y_i))$ with bounded times $t_i$ consists again of a point and of a point of its orbit. If the limit
is not of this kind, then the times are unbounded.

:::{prf:proposition} Times between points that no time joins
:label: prop-divergence-of-times

Let $\varphi$ be a flow of $\mathbb{R}$ on a Hausdorff space $X$, let $\mathcal{F}$ be a filter on a set $I$, and let $y_i\in X$ and
$t_i\in\mathbb{R}$ for $i\in I$. Suppose that $y_i$ tends to $y\in X$ and $\varphi_{t_i}(y_i)$ tends to $z\in X$ as $i$ tends along
$\mathcal{F}$. If $z$ does not belong to the orbit of $y$, then $|t_i|$ tends to infinity: for every $c\geq0$ the set of the $i\in I$ with
$|t_i|>c$ belongs to $\mathcal{F}$.
:::

:::{prf:proof}
The interval $[-c,c]$ is compact. By {prf:ref}`lem-points-joined-by-compact-times` the set $R$ of the pairs $(x,\varphi_t(x))$ with $x\in X$
and $|t|\leq c$ is closed in $X\times X$, and it does not contain $(y,z)$. So there are neighbourhoods $U$ of $y$ and $V$ of $z$ such that
$U\times V$ does not meet $R$. The set of the $i\in I$ with $y_i\in U$ and $\varphi_{t_i}(y_i)\in V$ belongs to $\mathcal{F}$, and for these
$i$ we have $|t_i|>c$.
:::

:::{prf:proposition} A common bound for the times of the first visits
:label: prop-uniform-hitting-time

Let $T$ be a topological monoid with a preorder such that for all $s,t\in T$ there is $u\in T$ with $s<u$ and $t<u$, for instance
$\mathbb{N}$, $\mathbb{Z}$, $[0,\infty)$, or $\mathbb{R}$. Let $\varphi$ be a flow of $T$ on a topological space $X$, let $C\subseteq X$ be
compact, and let $W\subseteq X$ be open. Suppose that for every $x\in C$ there is $t>0$ with $\varphi_t(x)\in W$. Then there is $u\in T$
such that for every $x\in C$ there is $t\in T$ with $0<t<u$ and $\varphi_t(x)\in W$.
:::

:::{prf:proof}
For $u\in T$ let $W_u$ be the set of the points $x\in X$ with $\varphi_t(x)\in W$ for some $t$ with $0<t<u$. It is the union of the open
sets $\varphi_t^{-1}(W)$ with $0<t<u$, and so it is open. If $s<u$ and $t<u$, then $W_s\cup W_t\subseteq W_u$. If $x\in C$ and
$\varphi_t(x)\in W$ with $t>0$, then there is $u$ with $t<u$, and $x\in W_u$. So the sets $W_u$ cover $C$, and by
{prf:ref}`prop-compact-intersections`(3) one of them contains $C$.
:::

(sec-flow-homotopies)=
## Homotopies along trajectories

A flow of the real line passes continuously from the identity to each of its time maps. More generally, the times may depend on the point.

:::{prf:proposition} Homotopies along trajectories
:label: prop-homotopy-along-trajectories

Let $\varphi$ be a flow of $\mathbb{R}$ on a topological space $X$, let $Z$ be a subspace of $X$, and let $Y$ be a topological space. Let
$p\colon Y\to X$ and $\tau_0,\tau_1\colon Y\to\mathbb{R}$ be continuous maps such that

$$
\varphi_{(1-u)\tau_0(y)+u\tau_1(y)}(p(y))\in Z\qquad\text{for all }y\in Y\text{ and }u\in[0,1].
$$

Then the maps $y\mapsto\varphi_{\tau_0(y)}(p(y))$ and $y\mapsto\varphi_{\tau_1(y)}(p(y))$ from $Y$ to $Z$ are continuous and homotopic.
:::

:::{prf:proof}
The map $h(y,u)=\varphi_{(1-u)\tau_0(y)+u\tau_1(y)}(p(y))$ from $Y\times[0,1]$ to $X$ is continuous, because $\varphi$ is continuous, and
its values belong to $Z$. So it is continuous as a map to $Z$ ({prf:ref}`prop-subspace-maps`(1)). The two maps are its restrictions
$h(\cdot,0)$ and $h(\cdot,1)$.
:::

:::{prf:corollary} Time maps are homotopic to the identity
:label: cor-time-maps-homotopic-to-the-identity

Let $\varphi$ be a flow of $\mathbb{R}$ on a topological space $X$.

1. For every $t\in\mathbb{R}$ the time-$t$ map $\varphi_t\colon X\to X$ is homotopic to the identity map of $X$.
1. If $A\subseteq X$ is forward invariant and $t\geq0$, then the map $A\to A$, $x\mapsto\varphi_t(x)$, is homotopic to the identity map of
   $A$.
:::

:::{prf:proof}
(1) We apply {prf:ref}`prop-homotopy-along-trajectories` with $Y=Z=X$, $p=\mathrm{id}$, $\tau_0=0$, and $\tau_1=t$.

(2) We apply it with $Y=Z=A$, with the inclusion $p\colon A\to X$, and with $\tau_0=0$ and $\tau_1=t$. For $u\in[0,1]$ we have $ut\geq0$,
and so $\varphi_{ut}(x)\in A$ for $x\in A$.
:::

:::{prf:corollary} Homotopy equivalence of forward invariant sets
:label: cor-homotopy-equivalence-of-forward-invariant-sets

Let $\varphi$ be a flow of $\mathbb{R}$ on a topological space $X$, and let $B\subseteq A$ be forward invariant subsets of $X$. If there is
$t\geq0$ with $\varphi_t(A)\subseteq B$, then the inclusion $B\to A$ is a homotopy equivalence, and the map $A\to B$,
$x\mapsto\varphi_t(x)$, is a homotopy inverse of it.
:::

:::{prf:proof}
The two composites are the maps $A\to A$ and $B\to B$ that are given by $\varphi_t$. By
{prf:ref}`cor-time-maps-homotopic-to-the-identity`(2) both are homotopic to the identity.
:::

For semiflows {prf:ref}`prop-homotopy-along-trajectories` holds with the same proof if $\tau_0$ and $\tau_1$ have values in $[0,\infty)$. So
{prf:ref}`cor-time-maps-homotopic-to-the-identity` for times $t\geq0$ and {prf:ref}`cor-homotopy-equivalence-of-forward-invariant-sets` hold
for semiflows as well.

(sec-flow-time-coordinates)=
## Time coordinates and parallelisable flows

The simplest flows without rest points move every point of a product $\mathbb{R}\times S$ along the first factor. The flows that are
conjugate to such a translation are those for which a continuous function measures the time.

:::{prf:definition} Time coordinate, parallelisable flow
:label: def-parallelisable-flow

Let $T$ be a topological group, written additively. For a topological space $S$ the *translation flow* on $T\times S$ is the flow of $T$
with the time maps $(s,y)\mapsto(t+s,y)$. A flow $\varphi$ of $T$ on a topological space $X$ is *parallelisable* if it is conjugate to the
translation flow on $T\times S$ for some topological space $S$. A *time coordinate* of $\varphi$ is a continuous map $c\colon X\to T$ with
$c(\varphi_t(x))=t+c(x)$ for all $t\in T$ and $x\in X$.
:::

:::{prf:theorem} Flows with a time coordinate
:label: thm-time-coordinates

Let $\varphi$ be a flow of $\mathbb{R}$ on a topological space $X$, let $c\colon X\to\mathbb{R}$ be a time coordinate of $\varphi$, and let
$S=\{x\in X:c(x)=0\}$.

1. Every orbit of $\varphi$ meets $S$ in exactly one point.
1. The map $\Phi\colon X\to\mathbb{R}\times S$ with $\Phi(x)=\big(c(x),\varphi_{-c(x)}(x)\big)$ is a conjugacy from $\varphi$ to the
   translation flow on $\mathbb{R}\times S$. Its inverse is $(s,y)\mapsto\varphi_s(y)$.
:::

:::{prf:proof}
(1) For $x\in X$ and $t\in\mathbb{R}$ we have $c(\varphi_t(x))=t+c(x)$. This is $0$ if and only if $t=-c(x)$. So the orbit of $x$ meets $S$
in the point $\varphi_{-c(x)}(x)$ and in no other point.

(2) By (1) the second component of $\Phi(x)$ belongs to $S$. The maps $\Phi$ and $\Psi(s,y)=\varphi_s(y)$ are continuous, because $c$ and
$\varphi$ are. For $x\in X$ we have $\Psi(\Phi(x))=\varphi_{c(x)}(\varphi_{-c(x)}(x))=x$. For $s\in\mathbb{R}$ and $y\in S$ we have
$c(\varphi_s(y))=s+c(y)=s$, and so $\Phi(\Psi(s,y))=(s,\varphi_{-s}(\varphi_s(y)))=(s,y)$. Hence $\Phi$ is a homeomorphism with the inverse
$\Psi$. Since $\Psi(t+s,y)=\varphi_t(\Psi(s,y))$, the map $\Psi$ is equivariant from the translation flow to $\varphi$. So $\Phi$ is a
conjugacy.
:::

:::{prf:corollary} Parallelisable flows
:label: cor-parallelisable-flows

A flow of $\mathbb{R}$ on a topological space is parallelisable if and only if it has a time coordinate.
:::

:::{prf:proof}
If there is a time coordinate, then the flow is parallelisable by {prf:ref}`thm-time-coordinates`. Conversely let $k$ be a conjugacy from
$\varphi$ to the translation flow on $\mathbb{R}\times S$. The composite $c$ of $k$ and the projection $\mathbb{R}\times S\to\mathbb{R}$ is
continuous, and $c(\varphi_t(x))$ is the first component of the image of $k(x)$ under $(s,y)\mapsto(t+s,y)$, which is $t+c(x)$.
:::

:::{prf:proposition} Flows with a time coordinate are proper
:label: prop-flows-with-a-time-coordinate-are-proper

Let $\varphi$ be a flow of $\mathbb{R}$ on a Hausdorff space $X$ that has a time coordinate. Then the map

$$
\mathbb{R}\times X\to X\times X,\qquad(t,x)\mapsto(\varphi_t(x),x),
$$

is proper.
:::

:::{prf:proof}
Let $c$ be a time coordinate. The map $(y,x)\mapsto(c(y)-c(x),x)$ from $X\times X$ to $\mathbb{R}\times X$ is continuous, and it sends
$(\varphi_t(x),x)$ to $(t,x)$. So the map in question has a continuous left inverse. It is continuous, and $X\times X$ is a Hausdorff space.
By {prf:ref}`prop-coincidence-set`(4) it is a closed embedding, and closed embeddings are proper ({prf:ref}`prop-proper-map-examples`(1)).
:::

The proof shows that this map is a closed embedding.

The proofs of {prf:ref}`thm-time-coordinates`, {prf:ref}`cor-parallelisable-flows`, and
{prf:ref}`prop-flows-with-a-time-coordinate-are-proper` use only that $\mathbb{R}$ is a topological group. So these statements hold for the
flows of every topological group $T$, with $T$ in the place of $\mathbb{R}$, where $c(y)-c(x)$ stands for $c(y)+(-c(x))$. For the
translation flow in {prf:ref}`ex-topological-flows`(2) the identity map is a time coordinate. The flow $\varphi_t(x)=e^{-t}x$ on
$E\setminus\{0\}$, where $E$ is a real normed space, has the time coordinate $c(x)=-\log\|x\|$, and $S$ is the unit sphere. So
$E\setminus\{0\}$ is homeomorphic to the product of $\mathbb{R}$ and the unit sphere. The flow on the circle in
{prf:ref}`ex-topological-flows`(4) has no time coordinate, since $\varphi_{2\pi}(z)=z$, whereas $2\pi+c(z)\neq c(z)$.

The product of the translation flow of a group on itself and an arbitrary flow is always parallelisable. The conjugacy is explicit.

:::{prf:proposition} Time skew map
:label: prop-time-skew-map

Let $\varphi$ be a flow of a topological group $T$, written additively, on a topological space $X$, and let
$\Theta\colon T\times X\to T\times X$ be the map $\Theta(s,x)=(s,\varphi_s(x))$.

1. The map $\Theta$ is a homeomorphism with the inverse $(s,x)\mapsto(s,\varphi_{-s}(x))$. It is a conjugacy from the translation flow on
   $T\times X$, with the time maps $(s,x)\mapsto(t+s,x)$, to the flow with the time maps $(s,x)\mapsto(t+s,\varphi_t(x))$.
1. If $T$ is commutative, then $\Theta(s,\varphi_t(x))=(s,\varphi_t(\varphi_s(x)))$ for all $s,t\in T$ and $x\in X$. So $\Theta$ commutes
   with the maps $(s,x)\mapsto(s,\varphi_t(x))$.
1. If $T$ is second countable, then $\Theta$ and $\Theta^{-1}$ are measurable for the product of the $\sigma$-algebras of the Borel sets of
   $T$ and of $X$.
:::

:::{prf:proof}
(1) Both maps are continuous, and they are inverse to each other. The second flow is the product of the translation flow of $T$ on itself
and $\varphi$. The equation $\Theta(t+s,x)=(t+s,\varphi_t(\varphi_s(x)))$ says that $\Theta$ is equivariant.

(2) We have $\varphi_s\circ\varphi_t=\varphi_t\circ\varphi_s$ by {prf:ref}`prop-time-maps`(2).

(3) Let $\mathcal{B}(T)$, $\mathcal{B}(X)$, and $\mathcal{B}(T\times X)$ be the $\sigma$-algebras of the Borel sets. We show that
$\mathcal{B}(T)\otimes\mathcal{B}(X)=\mathcal{B}(T\times X)$. The inclusion $\subseteq$ is {prf:ref}`prop-borel-sets-of-products`(1). Let
$B_1,B_2,\dots$ be a base of the topology of $T$, and let $W\subseteq T\times X$ be open. For every $n$ let $V_n$ be the union of the open
sets $V\subseteq X$ with $B_n\times V\subseteq W$. For every point $(s,x)\in W$ there are $n$ and an open set $V$ with
$(s,x)\in B_n\times V\subseteq W$. So $W=\bigcup_nB_n\times V_n$ belongs to $\mathcal{B}(T)\otimes\mathcal{B}(X)$, and the inclusion
$\supseteq$ follows. A homeomorphism of $T\times X$ and its inverse are measurable for $\mathcal{B}(T\times X)$, because the preimages of
open sets are open ({prf:ref}`prop-induced-sigma-algebras`).
:::

(sec-flow-orbit-integrals)=
## Integrals along orbits

A trajectory that starts at another point of the same orbit is the same trajectory with a shift of the time. So the integral of a bounded
function over a long time interval changes only by a bounded amount.

:::{prf:proposition} Integrals along an orbit and the choice of its starting point
:label: prop-phase-shift-of-orbit-integrals

Let $\varphi$ be a flow of $\mathbb{R}$ on a topological space $X$, let $F\colon X\to\mathbb{R}$ be a continuous function, and let $M$ be a
real number with $|F(x)|\leq M$ for all $x\in X$. For all $x\in X$ and $b,v\in\mathbb{R}$ we have

$$
\Big|\int_0^bF(\varphi_t(\varphi_v(x)))\,dt-\int_0^bF(\varphi_t(x))\,dt\Big|\leq2M\,|v| .
$$
:::

:::{prf:proof}
The function $f(t)=F(\varphi_t(x))$ is continuous, and $F(\varphi_t(\varphi_v(x)))=f(t+v)$. By the substitution $t\mapsto t+v$
({prf:ref}`thm-substitution-rule-for-integrals`, for $b<0$ after exchanging the limits) the first integral is $\int_v^{b+v}f(t)\,dt$. By
{prf:ref}`prop-rules-for-integrals-between-two-points`(2) the difference of the two integrals is

$$
\int_v^{b+v}f(t)\,dt-\int_0^bf(t)\,dt=\int_b^{b+v}f(t)\,dt-\int_0^vf(t)\,dt .
$$

Both integrals on the right have an absolute value of at most $M|v|$ ({prf:ref}`prop-rules-for-integrals-between-two-points`(3)).
:::

:::{prf:corollary} Time averages along an orbit
:label: cor-time-averages-along-an-orbit

Let $\varphi$ be a flow of $\mathbb{R}$ on a topological space $X$, let $F\colon X\to\mathbb{R}$ be a bounded continuous function, and let
$x\in X$ and $a\in\mathbb{R}$. If $\frac1b\int_0^bF(\varphi_t(x))\,dt\to a$ as $b\to\infty$, then $\frac1b\int_0^bF(\varphi_t(y))\,dt\to a$
as $b\to\infty$ for every point $y$ of the orbit of $x$.
:::

:::{prf:proof}
Let $y=\varphi_v(x)$, and let $|F|\leq M$. By {prf:ref}`prop-phase-shift-of-orbit-integrals` the two averages differ by at most
$\frac{2M|v|}b$ for $b>0$.
:::

% history

For Birkhoff in 1912 a dynamical system is given by a system of ordinary differential equations of the first order with analytic right-hand
sides (p. 306 of {cite}`Birkhoff1912`). Nemytskii's survey of 1949 discusses how the abstract notion arose, and says that its introduction
cannot be ascribed to one person (p. 102 of {cite}`Nemytskii1949`). It quotes Birkhoff's recollection of lectures of 1920 in which it was
pointed out that the theory extends to abstract spaces, and it reports that Markov spoke on abstract dynamical systems in Moscow in 1930,
that a note of Markov of 1931 on minimal sets contains the first published definition, and that at about the same time two notes of Whitney
of 1932 on regular families of curves list all the conditions of a dynamical system (p. 102 of {cite}`Nemytskii1949`). We have not seen the
notes of Markov and Whitney. In the survey itself a dynamical system is a one-parameter group of transformations of a complete separable
metric space, continuous in the time and the point together. It defines trajectories and half-trajectories (Chapter I, § 1, p. 92 of
{cite}`Nemytskii1949`), and it calls a set invariant if every map of the group maps it onto itself (Definition 3, p. 93 of
{cite}`Nemytskii1949`).

The book of Gottschalk and Hedlund of 1955 treats continuous actions of an arbitrary topological group on a topological space (1.01, p. 1 of
{cite}`GottschalkHedlund1955`), and keeps the word flow for the groups $\mathbb{Z}^n$ and $\mathbb{R}^n$ (1.30, p. 6 of
{cite}`GottschalkHedlund1955`). A set $A$ is invariant there under a subset $S$ of the group if the elements of $S$ map $A$ into itself
(1.22, p. 5 of {cite}`GottschalkHedlund1955`). For these actions the book states, and leaves to the reader, {prf:ref}`prop-time-maps`(3),
the description of the flows of $\mathbb{Z}$ in {prf:ref}`prop-discrete-time-flows`, the statements of {prf:ref}`prop-flow-invariant-sets`
on complements, interiors, closures, unions, and intersections, and {prf:ref}`prop-flow-orbits`(2) (1.10, 1.23, 1.28, and 1.31, pp. 2–6 of
{cite}`GottschalkHedlund1955`). It also has the changes of time along homomorphisms, the restrictions, and the products of
{prf:ref}`def-operations-on-flows` for groups (1.32, p. 6, and 1.49, p. 8 of {cite}`GottschalkHedlund1955`). Gottschalk's survey of 1958
speaks of a discrete flow for the group $\mathbb{Z}$ and of a continuous flow for the group $\mathbb{R}$ (p. 337 of {cite}`Gottschalk1958`).
The passage from one-parameter groups to topological groups is also told on [](#sec-flows).

In Teschl's textbook a dynamical system is an action of a semigroup with an identity element on a set (Section 6.1 of {cite}`Teschl2012`).
Its main example is the flow of a vector field on an open subset of $\mathbb{R}^n$, whose trajectories need not be defined for all times.
For these flows it proves the statements of {prf:ref}`prop-flow-invariant-sets`(1) (Lemma 6.4 of {cite}`Teschl2012`). Kalies, Mischaikow,
and Vandervorst use the word dynamical system for the flows of $\mathbb{N}$ and of $[0,\infty)$, study them on compact metric spaces, and
require $\varphi_t(A)=A$ for an invariant set (Section 1 of {cite}`KaliesMischaikowVandervorst2014`). Teschl's book is cited in the
preliminary version that its author has posted, and the article in the version on arXiv.

The sets $S$ of {prf:ref}`thm-time-coordinates` are global versions of local sections. Nemytskii's survey ascribes the notion of a local
section, and the statement that there is one through every point that is not a rest point, to Whitney, and the proof of the statement to
Bebutov (pp. 99–100 and 102–103 of {cite}`Nemytskii1949`). According to the survey a dynamical system on a locally compact space with a
countable base can be mapped homeomorphically to a system of parallel straight lines in a Hilbert space if and only if any two points $p$
and $q$ have neighbourhoods $U$ and $V$ such that $\varphi_t(U)$ does not meet $V$ for all $t$ with sufficiently large $|t|$ (pp. 121–122 of
{cite}`Nemytskii1949`). Nemytskii had proved such theorems for the $n$-dimensional space in papers of the years 1934 to 1936, and Bebutov
extended them to locally compact spaces in 1939, as the survey reports (p. 125 of {cite}`Nemytskii1949`).

For flows of the plane without fixed points Leśniak calls in 2007 an invariant region parallelisable if the flow on it is conjugate to the
translation flow on $\mathbb{R}\times\mathbb{R}$. With a reference to the book of Bhatia and Szegő of 1970 the article states that this
holds if and only if the region has a closed subset that is homeomorphic to a line and meets every orbit in the region in exactly one point
(p. 2 of {cite}`Lesniak2007`). In a preprint of 2010 Akin and Auslander define parallelisable flows as in {prf:ref}`def-parallelisable-flow`
for $T=\mathbb{R}$ and for locally compact, $\sigma$-compact Hausdorff spaces, and describe results of a paper of Antosiewicz and Dugundji
of 1961, with a reference also to one of Markus of 1969 (Section 6, pp. 94–96 of {cite}`AkinAuslander2010`). The condition on the
neighbourhoods $U$ and $V$ for large times characterises the parallelisable flows on these spaces as well (Theorem 6.3(b) of
{cite}`AkinAuslander2010`). The preprint has not been refereed. We have not seen the works of Bebutov, Antosiewicz and Dugundji, Markus, and
Bhatia and Szegő, nor the papers of Nemytskii of the 1930s.

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. Flows, invariant sets, orbits, restriction, reversal,
semiconjugacies, and factors are in `Mathlib/Dynamics/Flow.lean` (by Jean Lo). In the definition of a flow there the times form a set with a
topology, an addition, and an element $0$, and the addition need not be associative or continuous. Orbits and semiconjugacies are defined
for monoids of times. The files of Tau Ceti (by the Tau Ceti contributors) are in `TauCeti/Dynamics/Flow`: the rules for time maps, the
statements on compact sets and on homotopies, products, and changes of time in `Basic.lean`, transported flows and the convergence under
inducing maps in `Conjugacy.lean`, time coordinates in `TimeSlice.lean`, the time skew map in `TimeSkew.lean`, maximal invariant subsets in
`OmegaLimit.lean`, integrals along orbits in `OrbitIntegral.lean`, and the translation flow in `ConstantVelocity.lean`. The forward orbits
of a map of a set are in `TauCeti/Dynamics/ForwardOrbit.lean`, and the criterion for a finite forward orbit is in
`TauCeti/Dynamics/PeriodicPts/Preperiodic.lean`. Time coordinates and parallelisable flows have no names there: a time coordinate is given
by its two properties. {prf:ref}`def-parallelisable-flow`, {prf:ref}`lem-points-joined-by-compact-times`,
{prf:ref}`cor-homotopy-equivalence-of-forward-invariant-sets`, and {prf:ref}`cor-time-averages-along-an-orbit` have no links.
