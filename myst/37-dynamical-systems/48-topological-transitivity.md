(sec-topological-transitivity-dense-orbits)=
# Topological transitivity and dense orbits

A map of a topological space into itself is topologically transitive if for every two nonempty open sets some iterate of the map carries a
point of the first set into the second one. So the space cannot be split into two parts with interior points that the map keeps apart. For
example the rotation of a circle by an irrational multiple of a full turn is topologically transitive, because every orbit of it is dense,
and the rotation by a rational multiple is not. In general a transitive map need not have only dense orbits. But on a complete separable
metric space the points with a dense orbit form a set whose complement is small in the sense of Baire category, and in particular there is a
dense orbit.

This page contains, as its main results, the theorem on the points with a dense orbit for topologically transitive actions of monoids on
second countable spaces ({prf:ref}`thm-points-with-dense-orbits`); the equivalence of transitivity and the existence of a dense orbit for
actions of groups on second countable Baire spaces ({prf:ref}`thm-dense-orbits-of-group-actions`), and its versions with dense forward
orbits for maps ({prf:ref}`thm-dense-forward-orbits-of-maps`) and for flows ({prf:ref}`thm-dense-forward-orbits-of-flows`); and the theorem
that a homeomorphism of a Hausdorff space without isolated points is topologically transitive if open sets can be joined by its positive and
negative powers ({prf:ref}`thm-two-sided-and-forward-transitivity`).

It also contains the definition of topologically transitive maps and flows ({prf:ref}`def-topologically-transitive-map`); the behaviour
under semiconjugacies, inverses, and iterates ({prf:ref}`prop-rules-for-transitive-maps`); transitive maps of spaces with isolated points
({prf:ref}`prop-isolated-points-of-transitive-maps`); visits at late times for flows ({prf:ref}`prop-late-visits-of-flows`) and for maps
({prf:ref}`prop-late-visits-of-maps`); points with a dense forward orbit and a dense backward orbit
({prf:ref}`cor-dense-forward-and-backward-orbits`); a finite set of times that suffices on a compact space up to a given error
({prf:ref}`prop-finitely-many-transition-times`); minimal maps of compact spaces ({prf:ref}`prop-minimal-maps-of-compact-spaces`); and
examples ({prf:ref}`ex-topologically-transitive-maps`).

**Conventions.** $\mathbb{N}=\{0,1,2,\dots\}$. For a map $f\colon X\to X$ the map $f^n$ is the $n$th iterate, and $f^{-n}(A)$ is the
preimage of $A$ under $f^n$. If $f$ is bijective, then $f^{-n}$ is also the $n$th iterate of the inverse map. A map is assumed to be
continuous only where this is said, and compact spaces need not be Hausdorff spaces. Flows, their orbits, and ordered topological monoids
are as on [](#sec-flows-and-semiflows), and minimal and topologically transitive actions of monoids are as in {prf:ref}`def-minimal-action`.
A point $x$ of a space is isolated if $\{x\}$ is open.

(sec-transitive-maps-and-flows)=
## Transitive maps, flows, and actions

:::{prf:definition} Topologically transitive maps and flows
:label: def-topologically-transitive-map

Let $X$ be a topological space, and let $f\colon X\to X$ be a map. For sets $U,V\subseteq X$ let

$$
N_f(U,V)=\{n\in\mathbb{N}:f^n(U)\cap V\neq\emptyset\}
$$

be the set of the *transition times* from $U$ to $V$. The map $f$ is *topologically transitive* if $N_f(U,V)\neq\emptyset$ for all nonempty
open sets $U,V\subseteq X$.

A flow $\varphi$ of a topological monoid $T$ on $X$ is *topologically transitive* if for all nonempty open sets $U,V\subseteq X$ there is
$t\in T$ with $\varphi_t(U)\cap V\neq\emptyset$. If $T$ is an ordered topological monoid, then $\varphi$ is *forward transitive* if there is
always such a $t$ with $t\geq0$.
:::

So $f$ is topologically transitive if and only if the action of the monoid $\mathbb{N}$ by the iterates of $f$ is. A flow is topologically
transitive if and only if the action of $T$ is, and it is forward transitive if and only if the action of the monoid $T_+$ of the times
$t\geq0$ is. For a homeomorphism $f$ the flow of $\mathbb{Z}$ with $\varphi_n=f^n$ is forward transitive if and only if $f$ is topologically
transitive. It is topologically transitive under the weaker condition that open sets can be joined by a power $f^n$ with $n\in\mathbb{Z}$.
We have $n\in N_f(U,V)$ if and only if $U\cap f^{-n}(V)\neq\emptyset$. The number $0$ is allowed as a transition time, and $0\in N_f(U,V)$
if and only if $U$ meets $V$.

By {prf:ref}`prop-topologically-transitive`(2) a continuous map $f$ is topologically transitive if and only if every nonempty open set $U$
with $f^{-1}(U)\subseteq U$ is dense. In terms of the complements this says that every closed set $S\neq X$ with $f(S)\subseteq S$ has an
empty interior.

:::{prf:theorem} Points with dense orbits
:label: thm-points-with-dense-orbits

Let a monoid $M$ act on a second countable space $X$ such that the map $x\mapsto mx$ is continuous for every $m\in M$. Let $D$ be the set of
the points $x\in X$ whose orbit $Mx$ is dense in $X$.

1. The set $D$ is a $G_\delta$ set.
1. If the action is topologically transitive, then $D$ is comeagre.
1. If the action is topologically transitive and $X$ is a nonempty Baire space, then there is a dense orbit.
:::

:::{prf:proof}
Let $\mathcal{B}$ be a countable base of $X$ that consists of nonempty sets. A set is dense if and only if it meets every set of
$\mathcal{B}$ ({prf:ref}`prop-topological-basis`(2)). The orbit of $x$ meets $B\in\mathcal{B}$ if and only if $x$ lies in
$W_B=\bigcup_{m\in M}m^{-1}(B)$, where $m^{-1}(B)=\{x\in X:mx\in B\}$. So $D=\bigcap_{B\in\mathcal{B}}W_B$. The sets $W_B$ are open, because
the maps $x\mapsto mx$ are continuous. This proves (1). If the action is topologically transitive, then every $W_B$ is dense by
{prf:ref}`prop-topologically-transitive`(1), and $D$ is comeagre by {prf:ref}`prop-comeagre`(1). This proves (2), and (3) follows, because
comeagre subsets of a nonempty Baire space are not empty ({prf:ref}`prop-baire-comeagre`(2)).
:::

In a Baire space the comeagre sets are dense ({prf:ref}`prop-baire-space-equivalences`). So the points with a dense orbit are dense in $X$
in the case (3). For groups a single dense orbit implies transitivity, on every topological space.

:::{prf:theorem} Dense orbits of group actions
:label: thm-dense-orbits-of-group-actions

Let a group $G$ act on a topological space $X$.

1. If some orbit is dense in $X$, then the action is topologically transitive.
1. Let $X$ be a nonempty second countable Baire space, and let the map $x\mapsto gx$ be continuous for every $g\in G$. Then the action is
   topologically transitive if and only if some orbit is dense. In this case the set of the points with a dense orbit is comeagre. In
   particular this holds for the flows of a topological group on $X$.
:::

:::{prf:proof}
(1) Let the orbit of $x$ be dense, and let $U$ and $V$ be nonempty open sets. There are $g,h\in G$ with $gx\in U$ and $hx\in V$. The element
$hg^{-1}$ carries the point $gx$ of $U$ to the point $hx$ of $V$.

(2) This follows from (1) and {prf:ref}`thm-points-with-dense-orbits`. The time maps of a flow are continuous by
{prf:ref}`prop-time-maps`(1).
:::

For the continuous action of a Polish group on a Polish space with a dense orbit the points with a dense orbit are considered in
{prf:ref}`lem-dense-orbits-gdelta`. For monoids a dense orbit does not imply transitivity ({prf:ref}`ex-topologically-transitive-maps`(5)).
This is the subject of [](#sec-dense-forward-orbits).

:::{prf:proposition} Rules for topologically transitive maps
:label: prop-rules-for-transitive-maps

Let $X$ and $Y$ be topological spaces, and let $f\colon X\to X$ and $g\colon Y\to Y$ be maps.

1. Let $\pi\colon X\to Y$ be a continuous map with $\pi\circ f=g\circ\pi$ such that $\pi(X)$ is dense in $Y$. If $f$ is topologically
   transitive, then so is $g$.
1. If $f$ is bijective, then $f$ is topologically transitive if and only if $f^{-1}$ is.
1. If $f^k$ is topologically transitive for some $k\geq1$, then so is $f$. If $\varphi$ is a flow of a topological monoid $T$ on $X$ and the
   time map $\varphi_t$ is topologically transitive for some $t\in T$, then $\varphi$ is topologically transitive.
:::

:::{prf:proof}
(1) Let $U,V\subseteq Y$ be nonempty open sets. The sets $\pi^{-1}(U)$ and $\pi^{-1}(V)$ are open, and they are not empty, because $\pi(X)$
is dense. If $x\in\pi^{-1}(U)$ and $f^n(x)\in\pi^{-1}(V)$, then $\pi(x)\in U$ and $g^n(\pi(x))=\pi(f^n(x))\in V$. So
$N_f(\pi^{-1}(U),\pi^{-1}(V))\subseteq N_g(U,V)$.

(2) The bijection $f^{-n}$ maps $f^n(U)\cap V$ onto $U\cap f^{-n}(V)$. So $N_f(U,V)=N_{f^{-1}}(V,U)$ for all $U,V\subseteq X$.

(3) If $n\in N_{f^k}(U,V)$, then $kn\in N_f(U,V)$. The second claim follows in the same way, because $(\varphi_t)^n=\varphi_{nt}$
({prf:ref}`prop-time-maps`(1)).
:::

The converse of (3) is false for maps and for flows ({prf:ref}`ex-topologically-transitive-maps`(1) and (3)).

(sec-dense-forward-orbits)=
## Dense forward orbits

Isolated points play a special role, because an orbit has to pass through them.

:::{prf:proposition} Isolated points
:label: prop-isolated-points-of-transitive-maps

Let $X$ be a $T_1$ space with an isolated point, and let $f\colon X\to X$ be a continuous map. Then $f$ is topologically transitive if and
only if $X$ is finite and consists of the points of one periodic orbit.
:::

:::{prf:proof}
If $X$ consists of the points $x,f(x),\dots,f^{p-1}(x)$ with $f^p(x)=x$ and $p\geq1$, then every point is carried to every other point by
some iterate of $f$, and $f$ is topologically transitive.

Conversely let $f$ be topologically transitive, and let $p\in X$ be isolated. For every nonempty open set $V$ there is $n$ with
$f^n(p)\in V$, because $N_f(\{p\},V)\neq\emptyset$. So the forward orbit of $p$ is dense. If $X=\{p\}$, there is nothing else to show.
Otherwise $X\setminus\{p\}$ is open and not empty, and there is $n\in N_f(X\setminus\{p\},\{p\})$. Here $n\geq1$. The set $f^{-n}(\{p\})$ is
open and not empty, and so it contains $f^m(p)$ for some $m\in\mathbb{N}$. Hence $f^{m+n}(p)=p$ with $m+n\geq1$, and $p$ is periodic. Its
forward orbit is finite, and so it is closed in the $T_1$ space $X$. Since it is dense, it is equal to $X$.
:::

For flows of groups an open set can be reached arbitrarily late if it can be reached at all in forward time.

:::{prf:proposition} Late visits for flows of groups
:label: prop-late-visits-of-flows

Let $T$ be an ordered topological monoid that is a group, let $\varphi$ be a flow of $T$ on a topological space $X$, and let $s\in T$.

1. If $\varphi$ is forward transitive, then for all nonempty open sets $U,V\subseteq X$ there is $t\geq s$ with
   $\varphi_t(U)\cap V\neq\emptyset$.
1. If $x\in X$ is a point with a dense forward orbit, then for every nonempty open set $V\subseteq X$ there is $t\geq s$ with
   $\varphi_t(x)\in V$.
:::

:::{prf:proof}
The time map $\varphi_s$ is a homeomorphism ({prf:ref}`prop-time-maps`(3)). So $V'=\varphi_s^{-1}(V)$ is open and not empty. In (1) there
are $r\geq0$ and $y\in U$ with $\varphi_r(y)\in V'$, and in (2) there is $r\geq0$ with $\varphi_r(x)\in V'$. Then $\varphi_{s+r}(y)\in V$
and $\varphi_{s+r}(x)\in V$, respectively, and $s+r\geq s$.
:::

Maps that are not invertible need a condition on the space.

:::{prf:proposition} Late visits for maps
:label: prop-late-visits-of-maps

Let $f\colon X\to X$ be a continuous and topologically transitive map of a Hausdorff space $X$. Then every point of $X$ is non-wandering for
$f$, and the set $N_f(U,V)$ is infinite for all nonempty open sets $U,V\subseteq X$.
:::

:::{prf:proof}
A Hausdorff space is a $T_1$ space. If $X$ has an isolated point, then $X$ is one periodic orbit by
{prf:ref}`prop-isolated-points-of-transitive-maps`. Let $p\geq1$ be a period of its points. Then all points are non-wandering, and
$n\in N_f(U,V)$ implies $n+p\in N_f(U,V)$.

Suppose that $X$ has no isolated point, and let $W\subseteq X$ be a nonempty open set. It contains two different points, and since $X$ is a
Hausdorff space, $W$ contains two disjoint nonempty open sets $A$ and $B$. There is $n\in N_f(A,B)$, and $n\geq1$, because $A$ and $B$ are
disjoint. So $f^n(W)\cap W\neq\emptyset$. Hence $\Omega(f)=X$. Now let $U$ and $V$ be nonempty open sets, let $n\in N_f(U,V)$, and let
$m\in\mathbb{N}$. The set $O=U\cap f^{-n}(V)$ is open and not empty. By {prf:ref}`lem-repeated-returns` there are $z\in O$ and $s\geq m$
with $f^s(z)\in O$. Then $z\in U$ and $f^{n+s}(z)\in V$. So $N_f(U,V)$ contains the number $n+s\geq m$.
:::

A forward orbit can be dense although the map is not topologically transitive. The orbit then visits some nonempty open set only finitely
often. The right condition is that the orbit comes near every point at arbitrarily late times, that is, that its omega-limit set is the
whole space.

:::{prf:theorem} Transitive maps and dense forward orbits
:label: thm-dense-forward-orbits-of-maps

Let $X$ be a nonempty $T_1$ space that is a second countable Baire space, for instance a nonempty Polish space, and let $f\colon X\to X$ be
a continuous map. The following are equivalent:

- (a) $f$ is topologically transitive;
- (b) there is a point $x\in X$ with $\omega(x)=X$;
- (c) the set of the points $x\in X$ with $\omega(x)=X$ is comeagre.

If $X$ has no isolated points, then these conditions are also equivalent to the following one:

- (d) some point of $X$ has a dense forward orbit.
:::

:::{prf:proof}
A Polish space is a metrizable space, and so it is a Hausdorff space and a $T_1$ space. It is a Baire space by {prf:ref}`thm-baire-category`
and second countable by {prf:ref}`thm-separable-metric-spaces`. By {prf:ref}`prop-points-of-a-limit-set`(1) we have $\omega(x)=X$ if and
only if for every nonempty open set $V$ and every $m\in\mathbb{N}$ there is $n\geq m$ with $f^n(x)\in V$.

Let $\omega(x)=X$, and let $U$ and $V$ be nonempty open sets. There are $m\in\mathbb{N}$ with $f^m(x)\in U$ and $n\geq m$ with
$f^n(x)\in V$. Then $n-m\in N_f(U,V)$. So (b) implies (a).

Suppose first that $X$ has an isolated point, and let (a) hold. By {prf:ref}`prop-isolated-points-of-transitive-maps` the space $X$ consists
of the points of a periodic orbit. So $\omega(x)=X$ for every $x\in X$, and (c) holds.

Now suppose that $X$ has no isolated points. If the forward orbit of $x$ is dense, then $\omega(x)=X$. Indeed let $V$ be a nonempty open set
and $m\in\mathbb{N}$. By {prf:ref}`prop-t1-spaces`(2) the forward orbit of $x$ remains dense if the points $x,f(x),\dots,f^m(x)$ are removed
from it. So there is $n>m$ with $f^n(x)\in V$. Conversely, if $\omega(x)=X$, then the forward orbit of $x$ is dense, since its closure
contains $\omega(x)$ ({prf:ref}`prop-rules-for-limit-sets`(1)). In particular (b) and (d) are equivalent. If (a) holds, then the points with
a dense forward orbit form a comeagre set by {prf:ref}`thm-points-with-dense-orbits`(2), applied to the action of $\mathbb{N}$ by the
iterates of $f$. So (c) holds.

By {prf:ref}`prop-baire-comeagre`(2) a comeagre subset of the nonempty Baire space $X$ is not empty. Hence (c) implies (b).
:::

The condition (d) does not imply the others if $X$ has isolated points ({prf:ref}`ex-topologically-transitive-maps`(5)), and the hypothesis
that $X$ is a $T_1$ space cannot be omitted ({prf:ref}`ex-topologically-transitive-maps`(7)). For flows of the integers and of the real line
neither isolated points nor the separation of points matter.

:::{prf:theorem} Forward transitive flows and dense forward orbits
:label: thm-dense-forward-orbits-of-flows

Let $X$ be a nonempty second countable Baire space, and let $\varphi$ be a flow of $\mathbb{Z}$ or of $\mathbb{R}$ on $X$. The following are
equivalent:

- (a) $\varphi$ is forward transitive;
- (b) some point of $X$ has a dense forward orbit;
- (c) there is a point $x\in X$ with $\omega(x)=X$;
- (d) the set of the points $x\in X$ with $\omega(x)=X$ is comeagre.
:::

:::{prf:proof}
A point $x$ has a dense forward orbit if and only if $\omega(x)=X$. If the forward orbit is dense, then $x$ visits every nonempty open set
at arbitrarily late times by {prf:ref}`prop-late-visits-of-flows`(2), and $\omega(x)=X$ by {prf:ref}`prop-points-of-a-limit-set`(1).
Conversely the closure of the forward orbit contains $\omega(x)$ ({prf:ref}`prop-rules-for-limit-sets`(1)). So (b) and (c) are equivalent,
and (d) says that the points with a dense forward orbit form a comeagre set. If (a) holds, then this is true by
{prf:ref}`thm-points-with-dense-orbits`(2), applied to the action of the monoid of the times $t\geq0$. By {prf:ref}`prop-baire-comeagre`(2)
the condition (d) implies (c). Finally let $\omega(x)=X$, and let $U$ and $V$ be nonempty open sets. There are times $s$ with
$\varphi_s(x)\in U$ and $t\geq s$ with $\varphi_t(x)\in V$. Then $\varphi_{t-s}$ carries the point $\varphi_s(x)$ of $U$ into $V$, and
$t-s\geq0$. So (a) holds.
:::

(sec-two-sided-and-forward-transitivity)=
## Two-sided and forward transitivity

For a homeomorphism $f$ one can ask whether open sets can be joined by the powers $f^n$ with $n\in\mathbb{Z}$, or already by those with
$n\in\mathbb{N}$. The translation $n\mapsto n+1$ of the discrete space $\mathbb{Z}$ shows that this makes a difference. But only isolated
points are responsible for it.

:::{prf:theorem} Two-sided transitivity implies forward transitivity
:label: thm-two-sided-and-forward-transitivity

Let $X$ be a topological space without isolated points that is a Hausdorff space, or a $T_1$ space that is a second countable Baire space.
Let $f\colon X\to X$ be a homeomorphism such that for all nonempty open sets $U,V\subseteq X$ there is $n\in\mathbb{Z}$ with
$f^n(U)\cap V\neq\emptyset$. Then $f$ is topologically transitive.
:::

:::{prf:proof}
We first show that every nonempty open set $W\subseteq X$ contains two disjoint nonempty open sets. Since no point is isolated, $W$ contains
two different points, and the claim is clear if $X$ is a Hausdorff space. Let $X$ be a $T_1$ space that is a second countable Baire space,
and suppose that every two nonempty open subsets of $W$ meet. The open subspace $W$ is a Baire space ({prf:ref}`prop-baire-subspaces`(1)).
It has a countable base $\mathcal{B}$ of nonempty sets, and by assumption every $B\in\mathcal{B}$ is dense in $W$. So the intersection of
the sets of $\mathcal{B}$ is comeagre in $W$ ({prf:ref}`prop-comeagre`(1)), and hence it contains a point $x$
({prf:ref}`prop-baire-comeagre`(2)). Let $y\in W$ be a point different from $x$. Since $X$ is a $T_1$ space, $W\setminus\{x\}$ is an open
set that contains $y$. So there is $B\in\mathcal{B}$ with $y\in B\subseteq W\setminus\{x\}$, in contradiction to $x\in B$.

Next we show that $\Omega(f)=X$. Let $W$ be a nonempty open set, and let $A,B\subseteq W$ be disjoint nonempty open sets. There are
$n\in\mathbb{Z}$ and $a\in A$ with $b=f^n(a)\in B$, and $n\neq0$. If $n\geq1$, then $a\in W$ and $f^n(a)\in W$. If $n\leq-1$, then $b\in W$
and $f^{-n}(b)=a\in W$. In both cases $W$ meets its image under an iterate $f^k$ with $k\geq1$.

Let $U$ and $V$ be nonempty open sets. There is $n\in\mathbb{Z}$ such that the open set $O=\{x\in U:f^n(x)\in V\}$ is not empty. By
{prf:ref}`lem-repeated-returns` there are $z\in O$ and $s\geq|n|$ with $f^s(z)\in O$. Then $z\in U$ and $f^{s+n}(z)\in V$ with $s+n\geq0$.
So $f$ is topologically transitive.
:::

For flows of the real line the corresponding statement is false, also on a compact metrizable space without isolated points
({prf:ref}`ex-topologically-transitive-maps`(4)). The proof fails, because after a positive time a point can still be near its starting
point, so that the disjoint sets $A$ and $B$ give no late return.

:::{prf:corollary} Dense forward and backward orbits
:label: cor-dense-forward-and-backward-orbits

Let $X$ be a second countable space, let $f\colon X\to X$ be a homeomorphism, and let $D$ be the set of the points $x\in X$ for which both
the forward orbit $\{f^n(x):n\in\mathbb{N}\}$ and the backward orbit $\{f^{-n}(x):n\in\mathbb{N}\}$ are dense in $X$.

1. The set $D$ is a $G_\delta$ set.
1. Let $X$ be a $T_1$ space and a Baire space without isolated points. If for all nonempty open sets $U,V\subseteq X$ there is
   $n\in\mathbb{Z}$ with $f^n(U)\cap V\neq\emptyset$, then $D$ is comeagre.
1. Let $X$ be as in (2) and not empty. Then the condition on open sets in (2) holds if and only if $D$ is not empty.
:::

:::{prf:proof}
The set $D$ is the intersection of the set of the points with a dense forward orbit for $f$ and the same set for $f^{-1}$. Both are
$G_\delta$ sets by {prf:ref}`thm-points-with-dense-orbits`(1), applied to the actions of $\mathbb{N}$ by the iterates of $f$ and of
$f^{-1}$. So (1) holds, because the intersection of two $G_\delta$ sets is a $G_\delta$ set ({prf:ref}`prop-gdelta-operations`(2)). In (2)
the map $f$ is topologically transitive by {prf:ref}`thm-two-sided-and-forward-transitivity`, and so is $f^{-1}$ by
{prf:ref}`prop-rules-for-transitive-maps`(2). By {prf:ref}`thm-points-with-dense-orbits`(2) the set $D$ is the intersection of two comeagre
sets. So it is comeagre ({prf:ref}`prop-comeagre`(2)). In (3) the set $D$ is not empty by (2) and {prf:ref}`prop-baire-comeagre`(2), if the
condition holds. Conversely, if there is a point in $D$, then its orbit under the group of the powers of $f$ is dense, and the condition
holds by {prf:ref}`thm-dense-orbits-of-group-actions`(1).
:::

(sec-transitivity-on-compact-spaces)=
## Compact spaces

On a compact space finitely many times suffice to pass from any point to any other point up to a given error. The error is measured by an
entourage of a uniformity or by a pseudometric.

:::{prf:proposition} Finitely many transition times
:label: prop-finitely-many-transition-times

Let a monoid $M$ act topologically transitively on a compact uniform space $X$, and let $W$ be an entourage of $X$. Then there is a finite
set $F\subseteq M$ such that for all $x,z\in X$ there are $m\in F$ and $y\in X$ with $(y,x)\in W$ and $(my,z)\in W$. In particular let $f$
be a topologically transitive map of $X$ into itself. Then there is $N\in\mathbb{N}$ such that for all $x,z\in X$ there are $n\leq N$ and
$y\in X$ with $(y,x)\in W$ and $(f^n(y),z)\in W$. If the uniformity of $X$ is given by a pseudometric $d$ and $\varepsilon>0$, then the
conditions can be replaced by $d(y,x)<\varepsilon$ and $d(my,z)<\varepsilon$, or $d(f^n(y),z)<\varepsilon$.
:::

:::{prf:proof}
There is a symmetric entourage $V$ with $V\circ V\subseteq W$. For $x\in X$ let $V(x)=\{y\in X:(x,y)\in V\}$. This set is a neighbourhood of
$x$. Since $X$ is compact, there are points $x_1,\dots,x_k$ such that the interiors $U_i$ of the sets $V(x_i)$ cover $X$. They are not
empty, because $x_i\in U_i$. For $1\leq i,j\leq k$ there is $m_{ij}\in M$ such that $m_{ij}U_i$ meets $U_j$. Let $F$ be the set of these
elements. For $x,z\in X$ there are $i$ and $j$ with $x\in U_i$ and $z\in U_j$, and there is $y\in U_i$ with $m_{ij}y\in U_j$. The pairs
$(x_i,x)$ and $(x_i,y)$ belong to the symmetric set $V$, and so $(y,x)\in V\circ V\subseteq W$. In the same way $(m_{ij}y,z)\in W$. For the
iterates of $f$ let $N$ be the greatest element of $F\cup\{0\}$. If the uniformity is given by the pseudometric $d$, then the set of the
pairs $(x,y)$ with $d(x,y)<\varepsilon$ is an entourage.
:::

A continuous map $f\colon X\to X$ is called *minimal* if every forward orbit of $f$ is dense in $X$, that is, if the action of $\mathbb{N}$
by the iterates of $f$ is minimal. Minimal maps are topologically transitive by {prf:ref}`prop-topologically-transitive`(3). On compact
spaces they are the maps for which the times of the visits to an open set have bounded gaps.

:::{prf:proposition} Minimal maps of compact spaces
:label: prop-minimal-maps-of-compact-spaces

Let $f\colon X\to X$ be a continuous map of a compact space $X$.

1. All forward orbits of $f$ are dense in $X$ if and only if for every nonempty open set $U\subseteq X$ there is $N\in\mathbb{N}$ such that
   for every $x\in X$ one of the points $x,f(x),\dots,f^N(x)$ lies in $U$.
1. Let $f$ be a homeomorphism. If for every $x\in X$ the orbit $\{f^n(x):n\in\mathbb{Z}\}$ is dense in $X$, then all forward orbits of $f$
   are dense in $X$.
:::

:::{prf:proof}
(1) If all forward orbits are dense and $U$ is open and not empty, then the open sets $f^{-n}(U)$ with $n\in\mathbb{N}$ cover $X$
({prf:ref}`prop-minimal-action`(2)). Finitely many of them cover $X$, and we take for $N$ the greatest exponent. Conversely the condition
says that every forward orbit meets every nonempty open set.

(2) Let $x\in X$, and let $\omega(x)$ be its omega-limit set for the flow of $\mathbb{Z}$ with the time maps $f^n$. The sequence
$(f^n(x))_{n\in\mathbb{N}}$ has a cluster point, since $X$ is compact ({prf:ref}`prop-compact-cluster-points`(1)), and so $\omega(x)$ is not
empty ({prf:ref}`prop-points-of-a-limit-set`(2)). By {prf:ref}`thm-invariance-of-limit-sets` and
{prf:ref}`lem-translation-invariant-filters`(2) this set is closed, and $f^n(\omega(x))\subseteq\omega(x)$ for all $n\in\mathbb{Z}$. So it
contains a dense orbit, and it is equal to $X$. The closure of the forward orbit of $x$ contains $\omega(x)$ by
{prf:ref}`prop-rules-for-limit-sets`(1). Hence the forward orbit is dense.
:::

(sec-transitivity-examples)=
## Examples

:::{prf:example} Topologically transitive maps and flows
:label: ex-topologically-transitive-maps

1. Let $f$ be a continuous map of a Hausdorff space $X$ with $f^k=\mathrm{id}$ for some $k\geq1$. If $X$ has more than $k$ points, then $f$
   is not topologically transitive. In particular the identity of a Hausdorff space with at least two points is not topologically
   transitive. The map that exchanges the two points of a discrete space is topologically transitive, but its square is not.
1. For $\theta\in\mathbb{R}$ the rotation $u\mapsto u+\pi_1(\theta)$ of the circle $\mathbb{T}=\mathbb{R}/\mathbb{Z}$ is topologically
   transitive if and only if $\theta$ is irrational, and then it is minimal.
1. The flow $\varphi_t(z)=e^{it}z$ of $\mathbb{R}$ on the circle $\{z\in\mathbb{C}:|z|=1\}$ is topologically transitive. Its time map
   $\varphi_{2\pi}$ is the identity, and so it is not topologically transitive.
1. The maps $\varphi_t(x)=x+t$ for $x\in\mathbb{R}$ and $\varphi_t(\pm\infty)=\pm\infty$ form a flow of $\mathbb{R}$ on $[-\infty,\infty]$,
   which is a compact metrizable space without isolated points. The flow is topologically transitive, but it is not forward transitive, and
   no forward orbit is dense.
1. Let $X=\{0\}\cup\{\frac1n:n\geq1\}\subseteq\mathbb{R}$, and let $f(0)=0$ and $f(\frac1n)=\frac1{n+1}$. Then $f$ is a continuous map of a
   compact metrizable space, and the forward orbit of the point $1$ is dense, but $f$ is not topologically transitive.
1. The flow $\varphi_n(m)=m+n$ of $\mathbb{Z}$ on the discrete space $\mathbb{Z}$ is topologically transitive, but not forward transitive.
1. Let $X=\{a,b\}$ be the space with the open sets $\emptyset$, $\{a\}$, and $X$, and let $f$ be the constant map with the value $b$. Then
   $X$ is a second countable Baire space, and $f$ is continuous and topologically transitive, but $\omega(x)=\{b\}$ for every $x\in X$.
:::

:::{prf:proof}
(1) Let $x\in X$. There is a point $z\in X$ that is different from $x,f(x),\dots,f^{k-1}(x)$. Since $X$ is a Hausdorff space, there are an
open neighbourhood $V$ of $z$ and open neighbourhoods $W_j$ of $f^j(x)$ for $0\leq j<k$ that do not meet $V$. The set $U$ of the points $u$
with $f^j(u)\in W_j$ for $0\leq j<k$ is an open neighbourhood of $x$. For $n\in\mathbb{N}$ we have $f^n=f^j$, where $j$ is the remainder of
$n$ modulo $k$, and so $f^n(U)\subseteq W_j$ does not meet $V$. The map that exchanges two points carries every point to every point by one
of its iterates, and its square is the identity.

(2) If $\theta$ is irrational, then the action of $\mathbb{N}$ by the iterates of the rotation is minimal
({prf:ref}`thm-circle-dense-subgroups`(2)), and minimal actions are topologically transitive by {prf:ref}`prop-topologically-transitive`(3).
If $\theta=\frac mk$ with integers $m$ and $k\geq1$, then the $k$th iterate of the rotation is the identity, and we apply (1) to the
infinite Hausdorff space $\mathbb{T}$.

(3) Every orbit of the flow is the whole circle.

(4) The map $(t,x)\mapsto\varphi_t(x)$ is continuous at the points $(t,\pm\infty)$, since $x+t'\to\pm\infty$ as $x\to\pm\infty$ and
$t'\to t$. The space $[-\infty,\infty]$ is homeomorphic to $[0,1]$. The orbit of $0$ is $\mathbb{R}$, which is dense, and so the flow is
topologically transitive by {prf:ref}`thm-dense-orbits-of-group-actions`(1). For $t\geq0$ the image of $(0,1)$ under $\varphi_t$ is
contained in $(0,\infty)$ and does not meet $(-1,0)$. The forward orbit of a point $x>-\infty$ is contained in the closed set
$[x,\infty]\neq[-\infty,\infty]$, and the point $-\infty$ is a rest point.

(5) The map $f$ is continuous at $0$, because $f(\frac1n)\to0=f(0)$. The forward orbit of $1$ is $X\setminus\{0\}$. The sets $U=\{\frac12\}$
and $V=\{1\}$ are open, and $f^n(\frac12)=\frac1{n+2}\neq1$ for all $n\in\mathbb{N}$.

(6) The orbit of $0$ is $\mathbb{Z}$. For $n\geq0$ the point $1+n$ is not $0$, and so no time $n\geq0$ carries $\{1\}$ to $\{0\}$.

(7) Finite spaces are second countable ({prf:ref}`prop-second-countable`(2)) and Baire spaces ({prf:ref}`lem-finite-dense-open`(2)).
Constant maps are continuous. Every nonempty open set contains $a$, and so $0\in N_f(U,V)$ for all nonempty open sets $U$ and $V$. We have
$f^n(x)=b$ for all $n\geq1$, and $\{b\}$ is closed.
:::

% history

The word transitive was used for the property of {prf:ref}`def-topologically-transitive-map` by Birkhoff in 1920, as the notes in the book
of Gottschalk and Hedlund say (9.39, p. 80 of {cite}`GottschalkHedlund1955`). The relevant work is Birkhoff's memoir on transformations of
surfaces {cite:p}`Birkhoff1920`. In his book of 1927 Birkhoff considers the flow of a system of differential equations with analytic
right-hand sides on a closed manifold. A connected part of the set of its central motions is called transitive if every small neighbourhood
in it sweeps out a dense subset of this part as the time increases. The book shows that this fails if and only if there is an invariant
closed region that is only a part of it. In the transitive case it constructs a motion that comes arbitrarily near to all points in both
directions of time (Chapter VII, § 11, pp. 205–207 of {cite}`Birkhoff1927`). The construction chooses smaller and smaller neighbourhoods,
whereas the proof of {prf:ref}`thm-points-with-dense-orbits` uses residual sets.

Hedlund's survey of 1939 on geodesic flows distinguishes several kinds of transitivity. It uses the term regional transitivity for the
condition on open sets, and says, with reference to Birkhoff, that it is equivalent to the existence of a dense orbit for the flows that it
considers, on complete separable metric spaces with an invariant measure (p. 243 of {cite}`Hedlund1939`). The book of Gottschalk and Hedlund
of 1955 treats topological groups $T$ that act on a topological space $X$. If $X$ is second countable, then the points with a dense orbit
form a $G_\delta$ set, which is residual if the action is transitive (9.19, pp. 76–77 of {cite}`GottschalkHedlund1955`). For complete
separable metric spaces the book deduces the equivalence of transitivity and the existence of a dense orbit (9.20, p. 77 of
{cite}`GottschalkHedlund1955`). It also compares transitivity with a condition on late times, for commutative groups that are generated by a
compact neighbourhood of the neutral element. On a complete separable metric space there are transitions between any two nonempty open sets
in every direction of time if and only if the action is transitive and all points are non-wandering (9.22, p. 77 of
{cite}`GottschalkHedlund1955`). For homeomorphisms and flows of the real line on such a space transitivity alone suffices if all orbits are
of the first category (9.23, p. 77 of {cite}`GottschalkHedlund1955`). The proof of {prf:ref}`thm-two-sided-and-forward-transitivity` follows
the same idea. The book also shows that for a flow of $\mathbb{R}^n$ on a second countable space that has transitions in every direction of
time the vectors $t$ for which the map $\varphi_t$ has the same property form a residual set (9.24, pp. 77–78 of
{cite}`GottschalkHedlund1955`). In 1967 Furstenberg considered continuous maps of compact metric spaces and called the topologically
transitive ones ergodic, by analogy with measure-preserving maps (Part II, Section 3, p. 26 of {cite}`Furstenberg1967`).

The definitions of topological transitivity in the literature are not all equivalent, because of isolated points, of the direction of time,
and of the number $0$ as a transition time. Akin and Carlson compared them in 2012 for continuous maps. For Hausdorff spaces without
isolated points they prove that two-sided transitivity implies that every set $N_f(U,V)$ is infinite (Proposition 4.2 of
{cite}`AkinCarlson2012`). A Hausdorff space with an isolated point and a topologically transitive map is a periodic orbit (Theorem 5.1 of
{cite}`AkinCarlson2012`). For Hausdorff spaces without isolated points that are second countable and not of the first category all seven
conditions that they consider are equivalent (Theorem 1.4 of {cite}`AkinCarlson2012`). They also show that on a $T_1$ space without isolated
points a map with a dense two-sided orbit is topologically transitive (Proposition 9.1 of {cite}`AkinCarlson2012`). We cite their article in
the version on arXiv.

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. The definition of topologically transitive actions of monoids is in
`Mathlib/Dynamics/Transitive.lean` (by Daniel Figueroa). A map is topologically transitive in the sense of this page if the action of the
monoid `IterateMulAct f` of its iterates is. The other files are by the Tau Ceti contributors. In the folder `TauCeti/Dynamics` the file
`Transitive.lean` contains the theorem on points with dense orbits, the statement on dense orbits of groups, and the statements on
homeomorphisms. The finite sets of transition times are in `Transitions.lean` and `Flow/Transitions.lean`, and transitive and forward
transitive flows are in `Flow/Transitive.lean`. Some of the examples are in `TopologicalMixing.lean` and in the folder
`TauCeti/Examples/Dynamics/Flow`. {prf:ref}`prop-isolated-points-of-transitive-maps`, {prf:ref}`prop-late-visits-of-maps`,
{prf:ref}`thm-dense-forward-orbits-of-maps`, and {prf:ref}`prop-minimal-maps-of-compact-spaces` have no links.
