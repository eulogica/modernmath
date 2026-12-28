(sec-periodic-orbits-of-flows)=
# Periodic orbits of flows

A point is periodic under a flow of the real line if the flow brings it back to its place after some positive time. The times at which the
point is at its place are its periods. On a $T_1$ space the periods of a periodic point that is not a rest point are the integral multiples
of a least positive one, the minimal period, and the orbit of the point is homeomorphic to a circle. For example, let a flow turn the plane
about the origin by the angle $t$ in the time $t$. Then every point other than the origin has the minimal period $2\pi$, and its orbit is a
circle about the origin. For the flow $\varphi_t(z,w)=(e^{it}z,e^{i\alpha t}w)$ of $\mathbb{C}^2$ with a real number $\alpha$, a point with
$z\neq0$ and $w\neq0$ is periodic if and only if $\alpha$ is rational.

On a $T_1$ space the trajectory of a periodic point that is not a rest point runs through the orbit again and again. In the course of a
given positive period it runs through the orbit once or several times. This leads to the notion of a closed orbit, which is a periodic orbit
together with one of its positive periods. The number of times that the orbit is run through is the multiplicity of the closed orbit. It is
the quotient of the given period and the minimal period.

This page contains, as its main results, the theorem that on a $T_1$ space the periods of a point that is not a rest point are the integral
multiples of its minimal period ({prf:ref}`thm-minimal-period-of-a-flow`); the theorem that periodic orbits in $T_1$ spaces are circles
({prf:ref}`thm-periodic-orbits-are-circles`); the theorem that in Hausdorff spaces the periodic points are the points with a compact orbit
({prf:ref}`thm-compact-orbits-are-periodic`); the description of closed orbits as iterates of primitive ones
({prf:ref}`thm-primitive-closed-orbits`) and by maps of circles ({prf:ref}`thm-circle-parametrisation-of-closed-orbits`); and the theorem on
the periods of a map on the plane that tends to a constant at one end ({prf:ref}`thm-periods-of-maps-with-a-constant-end`).

It also contains the definition of periods and minimal periods ({prf:ref}`def-periods-of-a-flow`); the group of the periods of a point
({prf:ref}`prop-group-of-periods`); the facts that in every space the minimal period of a point is one of its periods
({prf:ref}`prop-minimal-period-is-a-period`), and that all periods are multiples of it if it is positive
({prf:ref}`cor-positive-minimal-periods`); the three kinds of orbits ({prf:ref}`cor-three-kinds-of-orbits`); the map of a circle that
belongs to a point with a positive minimal period ({prf:ref}`prop-circle-map-of-a-periodic-point`); the periods of images under equivariant
maps, after a change of time, and in products ({prf:ref}`prop-periods-under-maps-and-changes-of-time`); the time maps on a periodic orbit
({prf:ref}`prop-time-maps-on-a-periodic-orbit`); the definition of closed orbits, multiplicities, and iterates
({prf:ref}`def-closed-orbit-of-a-flow`) and the rules for them ({prf:ref}`prop-multiplicities-of-iterates`); the definition of the periods
of a map on a vector space ({prf:ref}`def-period-of-a-map`), translation flows on spaces of maps ({prf:ref}`prop-translation-flows`), the
periods of a continuous map ({prf:ref}`cor-periods-of-continuous-maps`), and the least period of a continuous function on the real line
({prf:ref}`cor-least-period-of-a-continuous-function`); and examples ({prf:ref}`ex-periodic-orbits-of-flows`). Limits of periodic orbits and
lower bounds for periods are the subject of [](#sec-limits-of-periodic-orbits). For vector fields that depend on the time and are periodic
in it see {prf:ref}`thm-return-map-of-a-periodic-field`.

**Conventions.** Flows, their time maps $\varphi_t$, and rest points are those of {prf:ref}`def-topological-flow` and
{prf:ref}`def-flow-orbit`, and $O_\varphi(x)$ is the orbit of $x$. For $p>0$ let $\pi_p\colon\mathbb{R}\to\mathbb{T}_p$ be the projection
onto the circle $\mathbb{T}_p=\mathbb{R}/p\mathbb{Z}$ of {prf:ref}`def-circle-group`. For a real number $p\geq0$ let
$p\mathbb{Z}=\{pn:n\in\mathbb{Z}\}$. Compact spaces need not be Hausdorff spaces, and $\mathbb{N}=\{0,1,2,\dots\}$. A rest point of a flow
of $\mathbb{R}$ counts as a periodic point, and its minimal period is $0$. For maps the convention is different: on [](#sec-periodic-points)
a fixed point has the minimal period $1$.

(sec-pf-periods)=
## Periods and minimal periods

:::{prf:definition} Periods, periodic point, minimal period
:label: def-periods-of-a-flow

Let $\varphi$ be a flow of a topological group $T$, written additively, on a topological space $X$, and let $x\in X$. A *period* of $x$ is a
time $t\in T$ with $\varphi_t(x)=x$. The set of the periods of $x$ is denoted by $P_\varphi(x)$.

Let $T=\mathbb{R}$. The point $x$ is *periodic* if it has a period $t>0$. The *minimal period* $p_\varphi(x)$ of $x$ is the infimum of the
positive periods of $x$ if $x$ is periodic, and it is $0$ if $x$ is not periodic. The orbit of a periodic point that is not a rest point is
a *periodic orbit*.
:::

So $p_\varphi(x)=0$ if $x$ is a rest point, and also if $x$ is not periodic. The periods of a point form a group. For flows of the real line
on $T_1$ spaces this group is closed, and the closed subgroups of $\mathbb{R}$ then show which sets of periods are possible.

:::{prf:proposition} The group of the periods
:label: prop-group-of-periods

Let $\varphi$ be a flow of a topological group $T$ on a topological space $X$, and let $x\in X$.

1. The set $P_\varphi(x)$ is a subgroup of $T$.
1. If $X$ is a $T_1$ space, then $P_\varphi(x)$ is closed in $T$.
1. If $T$ is commutative, then all points of the orbit of $x$ have the same periods. In particular they have the same minimal period if
   $T=\mathbb{R}$.
:::

:::{prf:proof}
(1) We have $\varphi_0(x)=x$. If $\varphi_s(x)=x$ and $\varphi_t(x)=x$, then $\varphi_{s+t}(x)=\varphi_s(\varphi_t(x))=x$ and
$\varphi_{-t}(x)=\varphi_{-t}(\varphi_t(x))=x$.

(2) The set $P_\varphi(x)$ is the inverse image of the closed set $\{x\}$ under the trajectory $t\mapsto\varphi_t(x)$, which is continuous
({prf:ref}`prop-time-maps`(1)).

(3) Let $s,t\in T$. Then $\varphi_t(\varphi_s(x))=\varphi_s(\varphi_t(x))$, and $\varphi_s$ is injective ({prf:ref}`prop-time-maps`(3)). So
$\varphi_t(\varphi_s(x))=\varphi_s(x)$ if and only if $\varphi_t(x)=x$.
:::

The minimal period is defined as an infimum. It is itself a period, also if the space satisfies no separation axiom.

:::{prf:proposition} The minimal period is a period
:label: prop-minimal-period-is-a-period

Let $\varphi$ be a flow of $\mathbb{R}$ on a topological space $X$, and let $x\in X$. Then the minimal period $p_\varphi(x)$ is a period of
$x$.
:::

:::{prf:proof}
The group $P_\varphi(x)$ ({prf:ref}`prop-group-of-periods`(1)) is dense in $\mathbb{R}$ or cyclic ({prf:ref}`thm-archimedean-subgroups`(1)).
If it is dense, then $x$ has arbitrarily small positive periods, and so $p_\varphi(x)=0$, which is a period. If it is cyclic, then
$P_\varphi(x)=c\mathbb{Z}$ with a number $c\geq0$. For $c>0$ the least positive period of $x$ is $c$. For $c=0$ there is no positive period.
So $p_\varphi(x)=c$ in both cases.
:::

:::{prf:corollary} Positive minimal periods
:label: cor-positive-minimal-periods

Let $\varphi$ be a flow of $\mathbb{R}$ on a topological space $X$, and let $x\in X$ be a point with a minimal period $p>0$. Then
$P_\varphi(x)=p\mathbb{Z}$. So $p$ is the least positive period of $x$, and $\varphi_s(x)=\varphi_t(x)$ if and only if $s-t\in p\mathbb{Z}$.
:::

:::{prf:proof}
By {prf:ref}`prop-minimal-period-is-a-period` the number $p$ is a period of $x$, and so $p\mathbb{Z}\subseteq P_\varphi(x)$
({prf:ref}`prop-group-of-periods`(1)). Let $t\in P_\varphi(x)$, and let $n$ be the greatest integer with $np\leq t$. Then $t-np$ is a period
of $x$ with $0\leq t-np<p$. Since $p$ is the infimum of the positive periods, $t=np$. We have $\varphi_s(x)=\varphi_t(x)$ if and only if
$\varphi_{s-t}(x)=x$, that is, $s-t\in P_\varphi(x)$.
:::

A periodic point that is not a rest point can have the minimal period $0$ ({prf:ref}`ex-periodic-orbits-of-flows`(4)). In $T_1$ spaces this
does not happen.

:::{prf:theorem} Minimal period
:label: thm-minimal-period-of-a-flow

Let $\varphi$ be a flow of $\mathbb{R}$ on a $T_1$ space $X$, and let $x\in X$.

1. If $x$ is not a rest point, then $P_\varphi(x)=p_\varphi(x)\mathbb{Z}$.
1. We have $p_\varphi(x)>0$ if and only if $x$ is periodic and not a rest point.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-group-of-periods` the set $P=P_\varphi(x)$ is a closed subgroup of $\mathbb{R}$, and $P\neq\mathbb{R}$, since $x$ is
not a rest point. So $P$ is not dense. Hence it is cyclic ({prf:ref}`thm-archimedean-subgroups`(1)), that is, $P=c\mathbb{Z}$ with a number
$c\geq0$. If $c=0$, then $x$ has no positive period, and $p_\varphi(x)=0$. If $c>0$, then the positive periods of $x$ are the numbers $nc$
with $n\geq1$, and $p_\varphi(x)=c$.

(2) If $x$ is a rest point, then every positive number is a period of $x$, and $p_\varphi(x)=0$. If $x$ is not periodic, then
$p_\varphi(x)=0$ by definition. If $x$ is periodic and not a rest point, then the set $p_\varphi(x)\mathbb{Z}$ contains a positive number by
(1), and so $p_\varphi(x)>0$.
:::

So the minimal period of a periodic point that is not a rest point is the least positive period of the point. The theorem also holds in
every $T_0$ space, because the proof uses the $T_1$ axiom only for the fact that $P_\varphi(x)$ is closed, and this is true in $T_0$ spaces
as well. Indeed, let $t$ be a point of the closure of $P_\varphi(x)$. Then $\varphi_t(x)$ belongs to the closure of $\{x\}$, because the
trajectory of $x$ is continuous. Since $P_\varphi(x)$ is a group, $-t$ also belongs to its closure, and so $\varphi_{-t}(x)$ belongs to the
closure of $\{x\}$. The homeomorphism $\varphi_t$ takes $\varphi_{-t}(x)$ to $x$ and $x$ to $\varphi_t(x)$. So $x$ belongs to the closure of
$\{\varphi_t(x)\}$. Hence $\varphi_t(x)=x$, since $X$ is a $T_0$ space.

:::{prf:corollary} The three kinds of orbits
:label: cor-three-kinds-of-orbits

Let $\varphi$ be a flow of $\mathbb{R}$ on a $T_1$ space $X$. For every point $x\in X$ exactly one of the following statements holds.

- (a) The point $x$ is a rest point, $P_\varphi(x)=\mathbb{R}$, and $p_\varphi(x)=0$.
- (b) The orbit of $x$ is a periodic orbit, $p_\varphi(x)>0$, and $\varphi_s(x)=\varphi_t(x)$ if and only if $s-t$ is an integral multiple
  of $p_\varphi(x)$.
- (c) The point $x$ is not periodic, $p_\varphi(x)=0$, and the trajectory $t\mapsto\varphi_t(x)$ is injective.
:::

:::{prf:proof}
We have $\varphi_s(x)=\varphi_t(x)$ if and only if $\varphi_{s-t}(x)=x$, that is, $s-t\in P_\varphi(x)$. If $x$ is not a rest point, then
$P_\varphi(x)=p_\varphi(x)\mathbb{Z}$, and $p_\varphi(x)>0$ if and only if $x$ is periodic ({prf:ref}`thm-minimal-period-of-a-flow`). This
gives (b) for the periodic points that are not rest points, and (c) for the points that are not periodic. The statement (a) for rest points
is clear, and the three cases exclude each other.
:::

An equivariant map takes a point with the period $t$ to a point with the period $t$, but the minimal period of the image of a periodic point
can be smaller than that of the point. If the minimal period of the image is positive, then it is the quotient of the minimal period of the
point by a positive integer.

:::{prf:proposition} Periods, equivariant maps, changes of time, and products
:label: prop-periods-under-maps-and-changes-of-time

Let $\varphi$ and $\psi$ be flows of $\mathbb{R}$ on topological spaces $X$ and $Y$, and let $x\in X$ and $y\in Y$.

1. Let $h\colon X\to Y$ be an equivariant map from $\varphi$ to $\psi$. Then $P_\varphi(x)\subseteq P_\psi(h(x))$, and equality holds if $h$
   is injective on $O_\varphi(x)$. So a conjugacy preserves periods and minimal periods.
1. Let $h$ be as in (1), let $x$ be periodic, and let $p_\psi(h(x))>0$. Then there is an integer $k\geq1$ with
   $p_\varphi(x)=k\,p_\psi(h(x))$, and every point of $O_\psi(h(x))$ is the image of exactly $k$ points of $O_\varphi(x)$.
1. Let $c\neq0$ be a real number, and let $\chi$ be the flow with $\chi_t=\varphi_{ct}$. Then $P_\chi(x)=\frac1cP_\varphi(x)$ and
   $p_\chi(x)=\frac1{|c|}p_\varphi(x)$.
1. We have $P_{\varphi\times\psi}(x,y)=P_\varphi(x)\cap P_\psi(y)$. Let $x$ and $y$ have the minimal periods $p>0$ and $q>0$. Then $(x,y)$
   is periodic if and only if $\frac pq$ is rational. If $\frac pq=\frac ab$ with coprime integers $a,b\geq1$, then $(x,y)$ has the minimal
   period $bp=aq$.
:::

:::{prf:proof}
(1) If $\varphi_t(x)=x$, then $\psi_t(h(x))=h(\varphi_t(x))=h(x)$. If $h$ is injective on $O_\varphi(x)$, then $h(\varphi_t(x))=h(x)$
implies $\varphi_t(x)=x$.

(2) Let $q=p_\psi(h(x))$. Then $P_\psi(h(x))=q\mathbb{Z}$ ({prf:ref}`cor-positive-minimal-periods`). By (1) and
{prf:ref}`prop-group-of-periods`(1) the set $P_\varphi(x)$ is a subgroup of $q\mathbb{Z}$, and it contains a positive number, since $x$ is
periodic. So it is cyclic ({prf:ref}`thm-archimedean-subgroups`(1)), and $P_\varphi(x)=kq\mathbb{Z}$ with an integer $k\geq1$, and
$p_\varphi(x)=kq$. Let $s\in\mathbb{R}$. We have $h(\varphi_t(x))=\psi_s(h(x))$ if and only if $t\in s+q\mathbb{Z}$, and two such times $t$
and $t'$ give the same point of $O_\varphi(x)$ if and only if $t-t'\in kq\mathbb{Z}$. So the points of $O_\varphi(x)$ with the image
$\psi_s(h(x))$ are the $k$ points $\varphi_{s+jq}(x)$ with $0\leq j<k$.

(3) We have $\chi_t(x)=x$ if and only if $ct\in P_\varphi(x)$, and $P_\varphi(x)=-P_\varphi(x)$.

(4) The first claim is clear. By {prf:ref}`cor-positive-minimal-periods` we have $P_\varphi(x)=p\mathbb{Z}$ and $P_\psi(y)=q\mathbb{Z}$. If
the two groups have a common element $mp=nq\neq0$ with $m,n\in\mathbb{Z}$, then $\frac pq=\frac nm$ is rational. Let $\frac pq=\frac ab$ as
stated. Then $mp=nq$ holds if and only if $ma=nb$, and since $a$ and $b$ are coprime, this means that $m=jb$ and $n=ja$ with
$j\in\mathbb{Z}$. So the intersection is $bp\mathbb{Z}$.
:::

(sec-pf-circles)=
## Periodic orbits as circles

If a point $x$ has a minimal period $p>0$, then $\varphi_t(x)$ depends only on the class of $t$ modulo $p$. So the trajectory of $x$ gives a
map from the circle $\mathbb{T}_p$ onto the orbit.

:::{prf:proposition} Circle map of a periodic point
:label: prop-circle-map-of-a-periodic-point

Let $\varphi$ be a flow of $\mathbb{R}$ on a topological space $X$, and let $x\in X$ be a point with a minimal period $p>0$. Then there is
exactly one map $c_0\colon\mathbb{T}_p\to X$ with $c_0(\pi_p(t))=\varphi_t(x)$ for all $t\in\mathbb{R}$. It is continuous, its image is the
orbit $O_\varphi(x)$, and $\varphi_t(c_0(\theta))=c_0(\theta+\pi_p(t))$ for all $\theta\in\mathbb{T}_p$ and $t\in\mathbb{R}$.
:::

:::{prf:proof}
The trajectory of $x$ is continuous ({prf:ref}`prop-time-maps`(1)), and $\varphi_{t+p}(x)=\varphi_t(\varphi_p(x))=\varphi_t(x)$ for all
$t\in\mathbb{R}$, because $p$ is a period of $x$ ({prf:ref}`prop-minimal-period-is-a-period`). So $c_0$ exists, is unique, and is continuous
({prf:ref}`prop-periodic-maps`(1)). Its image is $O_\varphi(x)$. For $\theta=\pi_p(s)$ with $s\in\mathbb{R}$ both sides of the last equation
are equal to $\varphi_{s+t}(x)$.
:::

Different points of the circle give different points of the orbit. The next theorem says this, and that in a $T_1$ space the orbit also has
the topology of the circle.

:::{prf:theorem} Periodic orbits are circles
:label: thm-periodic-orbits-are-circles

Let $\varphi$ be a flow of $\mathbb{R}$ on a topological space $X$, let $x\in X$ be a point with a minimal period $p>0$, and let
$c_0\colon\mathbb{T}_p\to X$ be the map of {prf:ref}`prop-circle-map-of-a-periodic-point`.

1. The map $c_0$ is a bijection from $\mathbb{T}_p$ onto the orbit $O_\varphi(x)$.
1. If $X$ is a $T_1$ space, then $O_\varphi(x)$ is a closed subset of $X$, and $c_0$ is a homeomorphism of $\mathbb{T}_p$ onto
   $O_\varphi(x)$. So $c_0$ is then a conjugacy from the flow $\rho$ of the rotations of $\mathbb{T}_p$, which is given by
   $\rho_t(\theta)=\theta+\pi_p(t)$, to the restriction of $\varphi$ to $O_\varphi(x)$.
:::

:::{prf:proof}
By {prf:ref}`prop-circle-map-of-a-periodic-point` the map $c_0$ is continuous, its image is $O_\varphi(x)$, and

$$
\varphi_t(c_0(\theta))=c_0(\theta+\pi_p(t))\qquad\text{for all }\theta\in\mathbb{T}_p\text{ and }t\in\mathbb{R}.
$$

(1) If $c_0(\pi_p(s))=c_0(\pi_p(t))$, then $\varphi_s(x)=\varphi_t(x)$, and so $s-t\in p\mathbb{Z}$
({prf:ref}`cor-positive-minimal-periods`), that is, $\pi_p(s)=\pi_p(t)$.

(2) We show that $c_0(A)$ is closed in $X$ for every closed set $A\subseteq\mathbb{T}_p$. Let $y\in X\setminus c_0(A)$. For $\theta\in A$
the set $\{(t,u)\in\mathbb{R}\times X:\varphi_t(u)=c_0(\theta)\}$ is closed, because $\varphi$ is continuous and points are closed in $X$,
and it does not contain $(0,y)$. So there are a number $\varepsilon_\theta>0$ and an open neighbourhood $V_\theta$ of $y$ with
$\varphi_t(u)\neq c_0(\theta)$ for $|t|<\varepsilon_\theta$ and $u\in V_\theta$. The arcs
$\theta+\pi_p((-\varepsilon_\theta,\varepsilon_\theta))$ with $\theta\in A$ are open sets that cover $A$
({prf:ref}`thm-circle-topology`(1)), and $A$ is compact. So finitely many of them, for the points $\theta$ of a finite set $F\subseteq A$,
cover $A$. Let $V$ be the intersection of the sets $V_\theta$ with $\theta\in F$, and $V=X$ if $F$ is empty. Suppose that $c_0(\eta)\in V$
for some $\eta\in A$. Then $\eta=\theta+\pi_p(t)$ with $\theta\in F$ and $|t|<\varepsilon_\theta$, and
$\varphi_{-t}(c_0(\eta))=c_0(\theta)$, although $c_0(\eta)\in V_\theta$. This is a contradiction. So $V$ is a neighbourhood of $y$ that does
not meet $c_0(A)$.

Hence $O_\varphi(x)=c_0(\mathbb{T}_p)$ is closed in $X$, and by (1) the map $c_0$ is a closed continuous bijection onto $O_\varphi(x)$, that
is, a homeomorphism ({prf:ref}`prop-homeomorphism-criteria`). The orbit is invariant ({prf:ref}`prop-flow-orbits`(1)), and the displayed
equation says that $c_0$ is equivariant from $\rho$ to the restriction of $\varphi$ to it.
:::

In (2) the $T_1$ axiom is needed for the orbit to be closed. For example, add a point $y$ to the circle $\mathbb{T}_1$, let the open sets be
the open subsets of $\mathbb{T}_1$ and the whole space, and let the rotations of the circle leave $y$ fixed. This is a flow on a $T_0$
space, and the closure of the periodic orbit $\mathbb{T}_1$ is the whole space.

But $c_0$ is a homeomorphism onto the orbit in every $T_0$ space $X$. By (2) for the restriction of $\varphi$ to $O_\varphi(x)$ it is enough
that $O_\varphi(x)$ is a $T_1$ space. Let $S$ be the set of the $\theta\in\mathbb{T}_p$ for which $c_0(\theta)$ belongs to the closure of
$\{x\}$. This set is closed. If $\theta=\pi_p(t)$ and $\eta$ belong to $S$, then $c_0(\theta+\eta)=\varphi_t(c_0(\eta))$ belongs to the
closure of $\{\varphi_t(x)\}=\{c_0(\theta)\}$, and so to the closure of $\{x\}$. So $S$ contains the multiples $n\theta$ with $n\geq1$ of
each of its elements $\theta$, and also $-\theta$. Indeed, $-\theta$ is one of these multiples if $\theta$ has finite order, and otherwise
they are dense in $\mathbb{T}_p$ ({prf:ref}`thm-circle-dense-subgroups`(2)). Since $c_0(-\theta)$ belongs to the closure of $\{x\}$, the
point $x=\varphi_t(c_0(-\theta))$ belongs to the closure of $\{\varphi_t(x)\}=\{c_0(\theta)\}$. Hence $c_0(\theta)=x$, because $X$ is a
$T_0$ space. So $x$ is the only point of $O_\varphi(x)$ in the closure of $\{x\}$. The homeomorphisms $\varphi_t$ give the same for the
other points of the orbit, and so $O_\varphi(x)$ is a $T_1$ space.

In a Hausdorff space the compact orbits are exactly the periodic orbits and the rest points.

:::{prf:theorem} Compact orbits are periodic
:label: thm-compact-orbits-are-periodic

Let $\varphi$ be a flow of $\mathbb{R}$ on a Hausdorff space $X$, and let $x\in X$. The orbit of $x$ is compact if and only if $x$ is
periodic.
:::

:::{prf:proof}
If $x$ has a period $T>0$, then the orbit of $x$ is the image of $[0,T]$ under the trajectory of $x$, and so it is compact.

Conversely, let the orbit $O=O_\varphi(x)$ be compact. It is a nonempty compact Hausdorff space, and hence a Baire space
({prf:ref}`thm-baire-locally-compact`). For $n\in\mathbb{Z}$ let $F_n=\{\varphi_t(x):n\leq t\leq n+1\}$. These sets are compact, and so they
are closed in $O$ ({prf:ref}`thm-compact-to-hausdorff`(1)), and they cover $O$. By {prf:ref}`thm-baire-closed-cover` one of them, say $F_n$,
contains a nonempty open subset $U$ of $O$. The orbit is invariant, and so the time maps $\varphi_s$ restrict to homeomorphisms of $O$ onto
itself ({prf:ref}`prop-flow-orbits`(1) and {prf:ref}`prop-flow-invariant-sets`(2)). Every point of $O$ is moved into $U$ by some time map.
So the sets $\varphi_s(U)$ with $s\in\mathbb{R}$ form an open cover of $O$, and finitely many of them cover $O$. Hence there is $c>0$ with
$O=\{\varphi_t(x):|t|\leq c\}$. In particular $\varphi_{c+1}(x)=\varphi_t(x)$ for some $t$ with $|t|\leq c$. Then $c+1-t$ is a positive
period of $x$.
:::

The orbit of a periodic point is compact in every space, and only the converse needs the Hausdorff axiom. It cannot be weakened to the $T_1$
axiom. Let $X$ be the set $\mathbb{R}$ with the topology whose closed sets are $X$ and the compact subsets of the real line. This is a $T_1$
space. It is compact, because the complement of a nonempty open set of $X$ is a compact subset of the real line, and every open set of $X$
is open in the real line. The translations $\varphi_t(r)=r+t$ form a flow of $\mathbb{R}$ on $X$. To see that $(t,r)\mapsto r+t$ is
continuous, let $K$ be a compact subset of the real line, and let $r_0+t_0\notin K$. There is $\varepsilon>0$ for which $r_0$ does not
belong to the compact set $K'=\{k-t:k\in K,\ |t-t_0|\leq\varepsilon\}$. If $r\notin K'$ and $|t-t_0|<\varepsilon$, then $r+t\notin K$. The
only orbit of this flow is $X$, which is compact, and no point is periodic.

A time map moves the points of a periodic orbit like a rotation of the circle.

:::{prf:proposition} Time maps on a periodic orbit
:label: prop-time-maps-on-a-periodic-orbit

Let $\varphi$ be a flow of $\mathbb{R}$ on a topological space $X$, let $x\in X$ be a point with a minimal period $p>0$, and let
$\tau\in\mathbb{R}$.

1. If $\frac\tau p=\frac ab$ with coprime integers $a$ and $b\geq1$, then $x$ is a periodic point of the map $\varphi_\tau$ with the minimal
   period $b$.
1. If $\frac\tau p$ is irrational, then the points $\varphi_{n\tau}(x)$ with $n\geq1$ are dense in the orbit of $x$, and $x$ is not a
   periodic point of $\varphi_\tau$.
:::

:::{prf:proof}
We have $(\varphi_\tau)^n=\varphi_{n\tau}$ for $n\in\mathbb{N}$ ({prf:ref}`prop-time-maps`(1)). So $x$ is a fixed point of
$(\varphi_\tau)^n$ if and only if $n\tau\in p\mathbb{Z}$ ({prf:ref}`cor-positive-minimal-periods`).

(1) We have $n\frac ab\in\mathbb{Z}$ if and only if $b$ divides $n$.

(2) We have $n\tau\in p\mathbb{Z}$ only for $n=0$. The multiples $n\pi_p(\tau)$ with $n\geq1$ are dense in $\mathbb{T}_p$ by
{prf:ref}`thm-circle-dense-subgroups`(2). The map $c_0$ of {prf:ref}`prop-circle-map-of-a-periodic-point` is continuous with the image
$O_\varphi(x)$. So it takes these multiples to a dense subset of the orbit, and this set consists of the points $\varphi_{n\tau}(x)$ with
$n\geq1$.
:::

(sec-pf-closed-orbits)=
## Closed orbits and their multiplicities

A point that runs through a periodic orbit for one of its positive periods $T$ returns to its starting point, but it may have been there
before the time $T$. A closed orbit records the orbit together with $T$.

:::{prf:definition} Closed orbit, multiplicity, iterate
:label: def-closed-orbit-of-a-flow

Let $\varphi$ be a flow of $\mathbb{R}$ on a $T_1$ space $X$. All points of a periodic orbit $C$ of $\varphi$ have the same periods
({prf:ref}`prop-group-of-periods`(3)). They are called the *periods* of $C$, and the common minimal period of the points of $C$ is the
*minimal period* of $C$.

A *closed orbit* of $\varphi$ is a pair $\gamma=(C,T)$ of a periodic orbit $C$ of $\varphi$ and a period $T>0$ of $C$. The set $C$ is the
*support* of $\gamma$, and $T$ is the *period* of $\gamma$. Let $p$ be the minimal period of $C$. By {prf:ref}`thm-minimal-period-of-a-flow`
the quotient $m(\gamma)=\frac Tp$ is a positive integer, the *multiplicity* of $\gamma$. The closed orbit $\gamma$ is *primitive* if
$m(\gamma)=1$. For an integer $k\geq1$ the *$k$-fold iterate* of $\gamma$ is the closed orbit $\gamma^k=(C,kT)$.
:::

A point $x\in C$ and the period $T$ determine the trajectory $t\mapsto\varphi_t(x)$ for $0\leq t\leq T$, which begins and ends at $x$. The
pairs $(x,T)$ and $(y,T)$ give the same closed orbit if and only if $y=\varphi_s(x)$ for some $s$. So a closed orbit is a closed trajectory
up to the choice of its starting point. Often the set $C$ alone is called a closed orbit. For flows of class $C^1$ on manifolds,
{prf:ref}`thm-hyperbolic-closed-orbits` says when the set $C$ is a hyperbolic set.

:::{prf:proposition} Multiplicities of iterates
:label: prop-multiplicities-of-iterates

Let $\gamma=(C,T)$ be a closed orbit of a flow of $\mathbb{R}$ on a $T_1$ space, let $m$ be its multiplicity, and let $k,l\geq1$ be
integers.

1. The minimal period of $C$ is $\frac Tm$, and the periods of $C$ are the integral multiples of $\frac Tm$.
1. We have $m(\gamma^k)=k\,m(\gamma)$ and $(\gamma^k)^l=\gamma^{kl}$.
:::

:::{prf:proof}
(1) The first claim is the definition of $m$, and the second one follows from {prf:ref}`thm-minimal-period-of-a-flow`(1).

(2) The closed orbits $\gamma$ and $\gamma^k$ have the same support, and so the same minimal period $p$. Hence
$m(\gamma^k)=\frac{kT}p=k\,m(\gamma)$. Both $(\gamma^k)^l$ and $\gamma^{kl}$ are the pair $(C,klT)$.
:::

By (1) the number $\frac Tk$ is a period of $C$ if and only if $k$ divides $m$. For $k=2$ this says that the points of $C$ return after half
of the period $T$ if and only if the multiplicity is even.

Every closed orbit is an iterate of exactly one primitive closed orbit, in exactly one way.

:::{prf:theorem} Primitive closed orbits
:label: thm-primitive-closed-orbits

Let $\varphi$ be a flow of $\mathbb{R}$ on a $T_1$ space.

1. For every closed orbit $\gamma$ of $\varphi$ there is exactly one primitive closed orbit $\gamma_0$ with the same support as $\gamma$,
   and $\gamma=\gamma_0^{m(\gamma)}$.
1. The map $(\beta,k)\mapsto\beta^k$ is a bijection from the set of the pairs of a primitive closed orbit $\beta$ and an integer $k\geq1$
   onto the set of the closed orbits of $\varphi$. Its inverse is $\gamma\mapsto(\gamma_0,m(\gamma))$.
:::

:::{prf:proof}
(1) Let $\gamma=(C,T)$, and let $p$ be the minimal period of $C$. The only primitive closed orbit with the support $C$ is $\gamma_0=(C,p)$,
and $\gamma_0^{m(\gamma)}=(C,m(\gamma)p)=\gamma$.

(2) Let $\beta$ be primitive, and let $k\geq1$. Then $\beta^k$ has the same support as $\beta$, and so $(\beta^k)_0=\beta$ by (1). By
{prf:ref}`prop-multiplicities-of-iterates`(2) we have $m(\beta^k)=k$. Together with (1) this shows that the two maps are inverse to each
other.
:::

The multiplicity counts how many times the circle $\mathbb{T}_T$ is wrapped around the orbit.

:::{prf:theorem} Closed orbits as maps of circles
:label: thm-circle-parametrisation-of-closed-orbits

Let $\gamma=(C,T)$ be a closed orbit of a flow $\varphi$ of $\mathbb{R}$ on a $T_1$ space $X$. Let $m$ be its multiplicity, let
$p=\frac Tm$, and let $x\in C$. Let $c\colon\mathbb{T}_T\to X$ and $c_0\colon\mathbb{T}_p\to X$ be the maps with $c(\pi_T(t))=\varphi_t(x)$
and $c_0(\pi_p(t))=\varphi_t(x)$ for $t\in\mathbb{R}$, and let $G$ be the subgroup of $\mathbb{T}_T$ that is generated by $\pi_T(p)$.

1. The map $c$ is continuous, its image is $C$, and $c=c_0\circ r$, where $r\colon\mathbb{T}_T\to\mathbb{T}_p$ is the continuous
   homomorphism with $r(\pi_T(t))=\pi_p(t)$ for $t\in\mathbb{R}$.
1. The group $G$ is the kernel of $r$. It is cyclic of order $m$, and it consists of the elements $\eta$ of $\mathbb{T}_T$ with $m\eta=0$.
1. For $\theta,\theta'\in\mathbb{T}_T$ we have $c(\theta)=c(\theta')$ if and only if $\theta-\theta'\in G$. An element $\eta\in\mathbb{T}_T$
   belongs to $G$ if and only if $c(\theta+\eta)=c(\theta)$ for all $\theta\in\mathbb{T}_T$.
1. Every point of $C$ is the image under $c$ of exactly $m$ points of $\mathbb{T}_T$. The map $c$ is injective if and only if $\gamma$ is
   primitive.
:::

:::{prf:proof}
(1) The trajectory of $x$ is continuous with the image $C$, and it has the periods $T$ and $p$. So $c$ and $c_0$ exist and are continuous
({prf:ref}`prop-periodic-maps`(1)). Since $T=mp$, the class of $t$ modulo $p$ depends only on the class of $t$ modulo $T$. So $r$ exists,
and it is a continuous homomorphism. The equation $c=c_0\circ r$ is clear.

(2) We have $r(\pi_T(t))=0$ if and only if $t\in p\mathbb{Z}$. So the kernel of $r$ is $\pi_T(p\mathbb{Z})=G$. By
{prf:ref}`prop-circle-torsion`(2) the element $\pi_T(\frac Tm)$ generates the group of the elements $\eta$ with $m\eta=0$, and this group is
cyclic of order $m$.

(3) By {prf:ref}`thm-periodic-orbits-are-circles`(1) the map $c_0$ is injective. So $c(\theta)=c(\theta')$ if and only if
$r(\theta)=r(\theta')$, that is, $\theta-\theta'\in G$. If $\eta\in G$, then $c(\theta+\eta)=c(\theta)$ for all $\theta$. Conversely
$c(\eta)=c(0)$ implies $\eta\in G$.

(4) By (3) the inverse image of a point of $C$ is a coset of $G$. It has $m$ elements by (2). So $c$ is injective if and only if $m=1$.
:::

The map $c_0$ is a homeomorphism of $\mathbb{T}_p$ onto $C$ by {prf:ref}`thm-periodic-orbits-are-circles`(2). The homomorphism $r$ is a
covering map by {prf:ref}`prop-discrete-kernel-covering`(2), because it is a quotient map ({prf:ref}`thm-compact-to-hausdorff`(2)) with a
finite kernel. So $c$ is a covering map of $\mathbb{T}_T$ onto $C$ with $m$ sheets. For an integer $k\geq1$ the map $\mathbb{T}_{kT}\to X$
that belongs in the same way to the iterate $\gamma^k$ and the point $x$ is the composite of $c$ with the homomorphism
$\mathbb{T}_{kT}\to\mathbb{T}_T$ that takes $\pi_{kT}(t)$ to $\pi_T(t)$ for all $t\in\mathbb{R}$, because both maps take $\pi_{kT}(t)$ to
$\varphi_t(x)$.

(sec-pf-translations)=
## Translation flows and the periods of maps

The periods of a function on the real line are the periods of a point of a flow: the flow translates the argument, and the point is the
function. The same holds for maps on a vector space.

:::{prf:definition} Period of a map
:label: def-period-of-a-map

Let $E$ be a real vector space, let $X$ be a set, and let $u\colon E\to X$ be a map. A *period* of $u$ is a vector $w\in E$ with
$u(z+w)=u(z)$ for all $z\in E$.
:::

For $E=\mathbb{R}$ and $p>0$ the maps with the period $p$ are the $p$-periodic maps of {prf:ref}`prop-periodic-maps`. For topological spaces
$E$ and $X$ let $C(E,X)$ be the set of the continuous maps $E\to X$, and let $C_c(E,X)$ be this set with the compact-open topology
({prf:ref}`def-compact-open-topology`).

:::{prf:proposition} Translation flows
:label: prop-translation-flows

Let $E$ be a real topological vector space, and let $X$ be a topological space. For $v\in E$, $t\in\mathbb{R}$, and $u\in C(E,X)$ let
$\tau^v_t(u)$ be the map $z\mapsto u(z+tv)$.

1. The maps $\tau^v_t$ form a flow $\tau^v$ of $\mathbb{R}$ on $C_c(E,X)$, the *translation flow* along $v$.
1. A time $t\in\mathbb{R}$ is a period of $u$ under $\tau^v$ if and only if the vector $tv$ is a period of the map $u$.
1. We have $\tau^v_s\circ\tau^w_t=\tau^w_t\circ\tau^v_s$ for all $v,w\in E$ and $s,t\in\mathbb{R}$.
:::

:::{prf:proof}
(2) and (3) follow from the definitions, since $(\tau^v_s(\tau^w_t(u)))(z)=u(z+sv+tw)$.

(1) The maps $\tau^v_t(u)$ are continuous, $\tau^v_0(u)=u$, and $\tau^v_s(\tau^v_t(u))=\tau^v_{s+t}(u)$. We show that
$(t,u)\mapsto\tau^v_t(u)$ is continuous at a point $(t_0,u_0)$. Let $K\subseteq E$ be compact and $U\subseteq X$ open with
$u_0(z+t_0v)\in U$ for all $z\in K$. The set $W=\{(t,z)\in\mathbb{R}\times E:u_0(z+tv)\in U\}$ is open and contains $\{t_0\}\times K$. By
{prf:ref}`thm-tube-lemma` there is $\varepsilon>0$ with $[t_0-\varepsilon,t_0+\varepsilon]\times K\subseteq W$. The set
$K'=\{z+tv:z\in K,\ |t-t_0|\leq\varepsilon\}$ is compact, as the image of a product of two compact sets under a continuous map, and
$u_0(K')\subseteq U$. If $|t-t_0|<\varepsilon$ and $u(K')\subseteq U$, then $u(z+tv)\in U$ for all $z\in K$. Since the sets
$\{u:u(K)\subseteq U\}$ generate the topology of $C_c(E,X)$, this proves the continuity.
:::

:::{prf:corollary} Periods of a continuous map
:label: cor-periods-of-continuous-maps

Let $E$ be a real topological vector space, let $X$ be a $T_1$ space, let $u\colon E\to X$ be continuous, and let $v\in E$. Let $P$ be the
set of the numbers $t\in\mathbb{R}$ for which $tv$ is a period of $u$. If $P\neq\mathbb{R}$, then $P=p\mathbb{Z}$ for exactly one number
$p\geq0$, and every positive number $T\in P$ has the form $T=mp$ with an integer $m\geq1$.
:::

:::{prf:proof}
The space $C_c(E,X)$ is a $T_1$ space ({prf:ref}`prop-compact-open-separation`(4)). By {prf:ref}`prop-translation-flows` the set $P$ is the
group of the periods of $u$ under the flow $\tau^v$. If $P\neq\mathbb{R}$, then $u$ is not a rest point of $\tau^v$, and the claim is
{prf:ref}`thm-minimal-period-of-a-flow`(1). The number $p$ is determined by $p\mathbb{Z}$.
:::

So a map $u$ with $P\neq\mathbb{R}$ and a positive number $T\in P$ give a closed orbit of the translation flow, the pair of the orbit of $u$
and the period $T$, and the integer $m$ with $T=mp$ is its multiplicity.

For the real line this is the theorem on the least period of a continuous periodic function.

:::{prf:corollary} Least period of a continuous function
:label: cor-least-period-of-a-continuous-function

Let $X$ be a $T_1$ space, and let $u\colon\mathbb{R}\to X$ be a continuous map that is not constant and has a period $T>0$. Then $u$ has a
least positive period $p$, and the periods of $u$ are the integral multiples of $p$.
:::

:::{prf:proof}
In {prf:ref}`cor-periods-of-continuous-maps` let $E=\mathbb{R}$ and $v=1$. Then $P$ is the set of the periods of $u$, and $P\neq\mathbb{R}$,
since $u$ is not constant. So $P=p\mathbb{Z}$ with $p\geq0$. Since $T\in P$, we have $p>0$, and $p$ is the least positive element of
$p\mathbb{Z}$.
:::

For maps that are not continuous the corollary fails. The periods of the indicator function of $\mathbb{Q}$ on $\mathbb{R}$ are the rational
numbers, and there is no least positive one among them.

The next theorem is about maps on the plane. A map with a period in the second variable can be regarded as a map on a cylinder. If such a
map to a Hausdorff space tends to a constant at one end of the cylinder, uniformly in the second variable, then no translation that moves
the points along the cylinder leaves it unchanged, unless the map is constant.

:::{prf:theorem} Periods of a map with a constant end
:label: thm-periods-of-maps-with-a-constant-end

Let $X$ be a Hausdorff space, let $u\colon\mathbb{R}\times\mathbb{R}\to X$ be a map, and let $x_0\in X$. Suppose that for every
neighbourhood $V$ of $x_0$ there is $s_0\in\mathbb{R}$ with $u(s,t)\in V$ for all $s\leq s_0$ and all $t\in\mathbb{R}$.

1. If $u$ has a period $(a,b)$ with $a\neq0$, then $u$ is constant with the value $x_0$.
1. Let $u$ be continuous, let $(0,1)$ be a period of $u$, and let there be $\theta\in\mathbb{R}$ for which $(0,\theta)$ is not a period of
   $u$. Then there is an integer $n\geq1$ such that the periods of $u$ are the pairs $(0,\frac kn)$ with $k\in\mathbb{Z}$.
:::

:::{prf:proof}
(1) Since $(-a,-b)$ is also a period, we may assume that $a<0$. Let $(s,t)\in\mathbb{R}\times\mathbb{R}$. For every $n\in\mathbb{N}$ we have
$u(s,t)=u(s+na,t+nb)$, and $s+na\to-\infty$ as $n\to\infty$. So the constant sequence with the value $u(s,t)$ converges to $x_0$, and
$u(s,t)=x_0$ by {prf:ref}`prop-unique-limits`(1).

(2) The map $u$ is not constant. So every period of $u$ has the form $(0,b)$ by (1). We apply {prf:ref}`cor-periods-of-continuous-maps` to
$u$ and $v=(0,1)$. The numbers $b$ for which $(0,b)$ is a period form a set $P\neq\mathbb{R}$ that contains $1$. So $P=p\mathbb{Z}$ and
$1=np$ with an integer $n\geq1$.
:::

The theorem also holds for $T_1$ spaces $X$, with the same proof, since a constant sequence in a $T_1$ space converges only to its value.

(sec-pf-examples)=
## Examples

:::{prf:example} Periodic orbits of flows
:label: ex-periodic-orbits-of-flows

1. Let $\varphi_t(z)=e^{it}z$ for $z\in\mathbb{C}$. The origin is a rest point, and every other point has the minimal period $2\pi$. The
   closed orbits with the support $\{|z|=1\}$ are the pairs $(\{|z|=1\},2\pi m)$ with an integer $m\geq1$, and the multiplicity of this pair
   is $m$.
1. Let $\psi_t(z)=e^{2it}z$ for $z\in\mathbb{C}$. The map $h(z)=z^2$ is equivariant from the flow $\varphi$ of (1) to $\psi$. A point
   $z\neq0$ has the minimal period $2\pi$ for $\varphi$, and $h(z)$ has the minimal period $\pi$ for $\psi$. So the integer $k$ in
   {prf:ref}`prop-periods-under-maps-and-changes-of-time`(2) is $2$.
1. Let $\alpha\neq0$ be a real number, and let $\varphi_t(z,w)=(e^{it}z,e^{i\alpha t}w)$ on $\mathbb{C}^2$. The points $(z,0)$ with $z\neq0$
   have the minimal period $2\pi$, and the points $(0,w)$ with $w\neq0$ have the minimal period $\frac{2\pi}{|\alpha|}$. Let $z\neq0$ and
   $w\neq0$. If $|\alpha|=\frac ab$ with coprime integers $a,b\geq1$, then $(z,w)$ has the minimal period $2\pi b$. If $\alpha$ is
   irrational, then $(z,w)$ is not periodic.
1. Let $X=\mathbb{R}/\mathbb{Q}$ be the set of the cosets of $\mathbb{Q}$ in $\mathbb{R}$ with the indiscrete topology, and let
   $\varphi_t(r+\mathbb{Q})=r+t+\mathbb{Q}$. This is a flow of $\mathbb{R}$ on $X$, and $P_\varphi(x)=\mathbb{Q}$ for every $x\in X$. So
   every point is periodic and has the minimal period $0$, but there are no rest points, and no point has a least positive period.
:::

:::{prf:proof}
(1) For $z\neq0$ we have $e^{it}z=z$ if and only if $t\in2\pi\mathbb{Z}$.

(2) We have $h(e^{it}z)=e^{2it}h(z)$, and $e^{2it}w=w$ for $w\neq0$ if and only if $t\in\pi\mathbb{Z}$.

(3) For $z\neq0$ and $w\neq0$ the periods of $z$ are the multiples of $p=2\pi$, and those of $w$ are the multiples of
$q=\frac{2\pi}{|\alpha|}$. Here $\frac pq=|\alpha|$, and the claim is {prf:ref}`prop-periods-under-maps-and-changes-of-time`(4).

(4) Every map to an indiscrete space is continuous, and the two equations of a flow are clear. We have $r+t+\mathbb{Q}=r+\mathbb{Q}$ if and
only if $t\in\mathbb{Q}$.
:::

% history

Poincaré studied closed trajectories in his memoir on the curves defined by a differential equation. The second part, of 1882, considers the
trajectories of a differential equation in two variables, and an algebraic arc that is without contact with them. If a trajectory that
leaves the arc at a point meets it again, before it has passed through a singular point, then it is closed if it returns to the same point,
and Poincaré calls it a cycle. Otherwise it is a spiral (pp. 252–254, Théorème XI of {cite}`Poincare1882Courbes`). The next chapter is the
theory of the limit cycles. It begins with a division of the trajectories into four classes, and the first class is that of the cycles
(Chapitre VI, p. 261 of {cite}`Poincare1882Courbes`).

Gottschalk and Hedlund treat periodic points in their book of 1955 for an arbitrary topological group $T$ that acts continuously on a space.
The period of a point $x$ is there the group of all $t$ that leave $x$ fixed. It is closed if the space is a $T_0$ space, and the points of
one orbit have conjugate periods (3.02 and 3.03, p. 20 of {cite}`GottschalkHedlund1955`). The point $x$ is called periodic if its period is
syndetic, that is, if $T$ is the product of the period and a compact set (2.02, p. 12, and 3.06, p. 20 of {cite}`GottschalkHedlund1955`).
For $T=\mathbb{R}$ this means that $x$ has a positive period. For a separable locally compact group and a Hausdorff space the book proves
that the orbit of $x$ is compact if and only if $x$ is periodic (3.09, p. 21 of {cite}`GottschalkHedlund1955`).
{prf:ref}`thm-compact-orbits-are-periodic` is the case of the real line. The proof above follows the same idea, which is to show with
Baire's theorem that the image of some compact set of times under the trajectory has interior points in the orbit. For a separable locally
compact group and an orbit that is a Hausdorff space of the second category, the book obtains from this a homeomorphism of the space of the
cosets of the period onto the orbit (3.08, p. 21 of {cite}`GottschalkHedlund1955`). For a locally compact group and a uniform space the
translations of the argument on the space of the continuous maps from the group to the space, with the topology of uniform convergence on
compact sets, form a transformation group there (1.63, p. 10 of {cite}`GottschalkHedlund1955`).

The definition of the minimal period as an infimum, with the value $0$ for rest points, and the division of the orbits into fixed orbits,
periodic orbits, and orbits that are not closed are found in the textbook of Teschl, for the flow of a vector field (p. 192 of
{cite}`Teschl2012`).

Closed orbits are counted together with their iterates in zeta functions. In the book of Parry and Pollicott of 1990 the zeta function of a
suspension flow over a shift of finite type is the exponential of a sum over all closed orbits and all integers $k\geq1$, in which the $k$th
multiple of the least period of the closed orbit appears (pp. 99–100 of {cite}`ParryPollicott1990`). For the shift itself they call the
iterates multiple closed orbits, that is, closed orbits that are counted with a multiple of their least period (pp. 101–102 of
{cite}`ParryPollicott1990`). A paper of Hutchings and Lee of 1999 is about the gradient of a Morse function with values in the circle. A
closed orbit is there a nonconstant map of the circle whose velocity is a positive multiple of the negative gradient, up to
reparametrisation. The greatest integer $p$ for which it factors through a covering of the circle with $p$ sheets is called its period, and
the zeta function gives a closed orbit the weight $\frac1p$ up to a sign (p. 371 of {cite}`HutchingsLee1999`). This integer is the
multiplicity in {prf:ref}`def-closed-orbit-of-a-flow`.

The proposition that the minimal period is a period in every space, the definitions of closed orbits, multiplicities, and iterates on this
page, and the statements on maps with a constant end follow Tau Ceti, a library for the proof assistant Lean.

% formalisation-note

The formalisation links on this page point to Tau Ceti (by the Tau Ceti contributors) and, for general facts on compact spaces and on group
actions, to Mathlib. In Tau Ceti periods, minimal periods, and closed orbits are in the file `ClosedOrbit.lean` in the directory
`TauCeti/Dynamics/Flow`, translation flows and the periods of maps on the plane are in `Translation.lean` there, and the homomorphisms
between circles are in `TauCeti/Topology/Instances/AddCircle/Cover.lean`. Periods of maps are defined in
`Mathlib/Algebra/Ring/Periodic.lean` (by Benjamin Davidson). That the minimal period of a point is one of its periods is proved in Tau Ceti
for every topological space, and that all periods are multiples of a positive minimal period, for $T_1$ spaces. A periodic trajectory is
defined there as a point that is not a rest point together with a positive period, and a closed orbit as a class of periodic trajectories up
to a change of the starting point. It is proved there that a closed orbit is determined by its support and its period, as in
{prf:ref}`def-closed-orbit-of-a-flow`. The translation flows are defined there for locally compact topological vector spaces. Of
{prf:ref}`thm-compact-orbits-are-periodic` Tau Ceti has the case of a compact space that is the orbit of a point whose trajectory is an open
map. The open mapping theorem for group actions, which is proved with Baire's theorem and applies to a compact orbit in a Hausdorff space,
is in `Mathlib/Topology/Algebra/Group/OpenMapping.lean` (by Sébastien Gouëzel), and the compactness of the image of a continuous periodic
function is in `Mathlib/Topology/Instances/Real/Lemmas.lean` (by Johannes Hölzl and Mario Carneiro). Of
{prf:ref}`thm-periodic-orbits-are-circles` Tau Ceti has the first part for $T_1$ spaces. For Hausdorff spaces the map $c_0$ is a
homeomorphism onto a closed set by a theorem in `Mathlib/Topology/Separation/Hausdorff.lean` (by Johannes Hölzl and Mario Carneiro). For
$T_1$ spaces the second part is not formalised there. The periods of images, after a change of time, and in products, and the time maps on a
periodic orbit are not formalised there either.
