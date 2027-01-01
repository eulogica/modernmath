(sec-topological-transitivity-dense-orbits)=
# Topological transitivity and dense orbits

A map of a topological space into itself is topologically transitive if for every two nonempty open sets some iterate of the map carries a
point of the first set into the second one. So the space does not contain two regions such that no orbit leads from the first to the second.
For example, the rotation of a circle by an irrational multiple of a full turn is topologically transitive, because every orbit of it is
dense, and the rotation by a rational multiple is not. In general not every orbit of a transitive map is dense. But for a continuous and
transitive map of a nonempty complete separable metric space the points with a dense orbit form a set whose complement is small in the sense
of Baire category, and in particular there is a dense orbit.

This page contains, as its main results, the theorem that, for a topologically transitive action of a monoid by continuous maps on a second
countable space, the points with a dense orbit form a comeagre $G_\delta$ set ({prf:ref}`thm-points-with-dense-orbits`); the equivalence of
transitivity and the existence of a dense orbit for actions of groups by continuous maps on nonempty second countable Baire spaces
({prf:ref}`thm-dense-orbits-of-group-actions`), and its versions with forward orbits for continuous maps
({prf:ref}`thm-dense-forward-orbits-of-maps`) and for flows of $\mathbb{Z}$ and of $\mathbb{R}$
({prf:ref}`thm-dense-forward-orbits-of-flows`); and the theorem that a homeomorphism of a Hausdorff space without isolated points is
topologically transitive if any two nonempty open sets are joined by one of its positive or negative powers
({prf:ref}`thm-two-sided-and-forward-transitivity`), and the same statement for $T_1$ spaces that are second countable Baire spaces
({prf:ref}`thm-two-sided-transitivity-in-baire-spaces`).

It also contains the definition of topologically transitive maps and flows ({prf:ref}`def-topologically-transitive-map`); the behaviour
under semiconjugacies, inverses, and iterates ({prf:ref}`prop-rules-for-transitive-maps`); flows with a topologically transitive time map
({prf:ref}`prop-flows-with-transitive-time-maps`); visits at late times for flows of groups ({prf:ref}`prop-late-visits-of-flows`) and for
continuous maps with a dense image ({prf:ref}`prop-late-visits-of-maps`); three lemmas for these results, on disjoint open subsets
({prf:ref}`lem-disjoint-open-subsets`), on the image of a transitive map ({prf:ref}`lem-image-of-a-transitive-map`), and on transitivity by
positive and negative powers ({prf:ref}`lem-transitivity-by-two-sided-powers`); transitive maps of spaces with isolated points
({prf:ref}`prop-isolated-points-of-transitive-maps`); flows of $\mathbb{R}$ with a dense orbit that is meagre
({prf:ref}`thm-transitive-flows-with-meagre-orbits`); points with a dense forward orbit and a dense backward orbit under a homeomorphism
({prf:ref}`cor-dense-forward-and-backward-orbits`); a finite set of times that suffices for all transitions on a compact space up to a given
error ({prf:ref}`prop-finitely-many-transition-times`); minimal maps of compact spaces ({prf:ref}`prop-minimal-maps-of-compact-spaces`); and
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
transitive. It is topologically transitive under the weaker condition that for all nonempty open sets $U$ and $V$ there is $n\in\mathbb{Z}$
with $f^n(U)\cap V\neq\emptyset$. We have $n\in N_f(U,V)$ if and only if $U\cap f^{-n}(V)\neq\emptyset$. The number $0$ is allowed as a
transition time, and $0\in N_f(U,V)$ if and only if $U$ meets $V$.

By {prf:ref}`prop-topologically-transitive`(2) a continuous map $f$ is topologically transitive if and only if every nonempty open set $U$
with $f^{-1}(U)\subseteq U$ is dense. In terms of the complements this says that every closed set $S\neq X$ with $f(S)\subseteq S$ has an
empty interior.

For an arbitrary monoid the points with a dense orbit are described by countably many open conditions if the space is second countable.
Transitivity says that each of these conditions holds on a dense set.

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

In a Baire space the comeagre sets are dense ({prf:ref}`prop-baire-space-equivalences`). So in the case (3) the points with a dense orbit
are dense in $X$. The hypothesis that $X$ is a Baire space cannot be omitted there, even for the iterates of a homeomorphism of a countable
metrizable space ({prf:ref}`ex-topologically-transitive-maps`(9)).

For groups a single dense orbit conversely implies transitivity, and this holds on every topological space.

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

{prf:ref}`lem-dense-orbits-gdelta` treats the points with a dense orbit for a continuous action of a Polish group on a Polish space. For
monoids a dense orbit does not imply transitivity ({prf:ref}`ex-topologically-transitive-maps`(5)). The question when a dense forward orbit
of a map implies transitivity is treated in [](#sec-dense-forward-orbits).

:::{prf:proposition} Rules for topologically transitive maps
:label: prop-rules-for-transitive-maps

Let $X$ and $Y$ be topological spaces, and let $f\colon X\to X$ and $g\colon Y\to Y$ be maps.

1. Let $\pi\colon X\to Y$ be a continuous map with $\pi\circ f=g\circ\pi$ such that $\pi(X)$ is dense in $Y$. If $f$ is topologically
   transitive, then so is $g$.
1. If $f$ is bijective, then $f$ is topologically transitive if and only if $f^{-1}$ is.
1. If $f^k$ is topologically transitive for some $k\geq1$, then so is $f$.
:::

:::{prf:proof}
(1) Let $U,V\subseteq Y$ be nonempty open sets. The sets $\pi^{-1}(U)$ and $\pi^{-1}(V)$ are open, and they are not empty, because $\pi(X)$
is dense. If $x\in\pi^{-1}(U)$ and $f^n(x)\in\pi^{-1}(V)$, then $\pi(x)\in U$ and $g^n(\pi(x))=\pi(f^n(x))\in V$. So
$N_f(\pi^{-1}(U),\pi^{-1}(V))\subseteq N_g(U,V)$.

(2) The bijection $f^{-n}$ maps $f^n(U)\cap V$ onto $U\cap f^{-n}(V)$. So $N_f(U,V)=N_{f^{-1}}(V,U)$ for all $U,V\subseteq X$.

(3) If $n\in N_{f^k}(U,V)$, then $kn\in N_f(U,V)$.
:::

The converse of (3) is false ({prf:ref}`ex-topologically-transitive-maps`(1)). The iterates of a time map of a flow are time maps of this
flow as well, and so there is a statement like (3) for flows.

:::{prf:proposition} Flows with a transitive time map
:label: prop-flows-with-transitive-time-maps

Let $\varphi$ be a flow of a topological monoid $T$ on a topological space $X$, and let $t\in T$. If the time map $\varphi_t$ is
topologically transitive, then $\varphi$ is topologically transitive.
:::

:::{prf:proof}
Let $U,V\subseteq X$ be nonempty open sets. There is $n\in\mathbb{N}$ such that $(\varphi_t)^n(U)$ meets $V$. By
{prf:ref}`prop-time-maps`(1) we have $(\varphi_t)^n=\varphi_{nt}$, where $nt\in T$ is the sum of $n$ terms $t$.
:::

The converse is false, even for a flow of $\mathbb{R}$ on the circle ({prf:ref}`ex-topologically-transitive-maps`(3)).

(sec-dense-forward-orbits)=
## Dense forward orbits

If the times of a flow form a group and every nonempty open set can be reached from every nonempty open set in forward time, then it can
also be reached at arbitrarily late times.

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

For a map that is not invertible this argument fails, because the preimage of a nonempty open set can be empty. This does not happen if the
image of the map is dense. The image of a topologically transitive map is dense in every Hausdorff space, and also in many $T_1$ spaces. To
show this we separate points by open sets.

:::{prf:lemma} Disjoint open subsets
:label: lem-disjoint-open-subsets

Let $X$ be a Hausdorff space, or a $T_1$ space that is a second countable Baire space. Then every open set $W\subseteq X$ with at least two
points contains two disjoint nonempty open sets.
:::

:::{prf:proof}
The claim is clear if $X$ is a Hausdorff space. Let $X$ be a $T_1$ space that is a second countable Baire space, and suppose that every two
nonempty open subsets of $W$ meet. The open subspace $W$ is a Baire space ({prf:ref}`prop-baire-subspaces`(1)). It has a countable base
$\mathcal{B}$ of nonempty sets ({prf:ref}`prop-second-countable`(1) and (3)), and by assumption every $B\in\mathcal{B}$ is dense in $W$. So
the intersection of the sets of $\mathcal{B}$ is comeagre in $W$ ({prf:ref}`prop-comeagre`(1)), and hence it contains a point $x$
({prf:ref}`prop-baire-comeagre`(2)). Let $y\in W$ be a point different from $x$. Since $X$ is a $T_1$ space, $W\setminus\{x\}$ is an open
set that contains $y$. So there is $B\in\mathcal{B}$ with $y\in B\subseteq W\setminus\{x\}$, in contradiction to $x\in B$.
:::

:::{prf:lemma} The image of a transitive map
:label: lem-image-of-a-transitive-map

Let $f\colon X\to X$ be a topologically transitive map of a topological space $X$.

1. If $f(X)$ is not dense in $X$, then every two nonempty open subsets of $X$ have a common point.
1. If $X$ is a Hausdorff space, or a $T_1$ space that is a second countable Baire space, then $f(X)$ is dense in $X$.
:::

:::{prf:proof}
(1) The set $V_0=X\setminus\overline{f(X)}$ is open and not empty, and $f^n(X)$ does not meet it for $n\geq1$. So for all nonempty open sets
$U\subseteq X$ and $V'\subseteq V_0$ we have $N_f(U,V')=\{0\}$, and hence $U$ meets $V'$. Let $U$ and $V$ be nonempty open sets. Then $V$
meets $V_0$, and so $V'=V\cap V_0$ is open and not empty. Therefore $U$ meets $V'\subseteq V$.

(2) If $f(X)$ is not dense, then $X$ has at most one point by (1) and {prf:ref}`lem-disjoint-open-subsets`. But then $f(X)=X$, a
contradiction.
:::

:::{prf:proposition} Late visits for maps
:label: prop-late-visits-of-maps

Let $f\colon X\to X$ be a continuous and topologically transitive map of a topological space $X$ such that $f(X)$ is dense in $X$, for
instance a continuous and topologically transitive map of a Hausdorff space ({prf:ref}`lem-image-of-a-transitive-map`(2)). Then the set
$N_f(U,V)$ is infinite for all nonempty open sets $U,V\subseteq X$, and every point of $X$ is non-wandering for $f$.
:::

:::{prf:proof}
Let $V$ be a nonempty open set. It meets $f(X)$, and so $f^{-1}(V)$ is not empty. This set is open, because $f$ is continuous. By induction
$f^{-m}(V)$ is open and not empty for every $m\in\mathbb{N}$. Let $U$ be a further nonempty open set, and let $n\in N_f(U,f^{-m}(V))$. Then
there is $x\in U$ with $f^{n+m}(x)\in V$, and so $N_f(U,V)$ contains the number $n+m\geq m$. Since $m$ was arbitrary, $N_f(U,V)$ is
infinite. For $U=V$ we get an integer $n\geq1$ with $f^n(U)\cap U\neq\emptyset$. So all points of $X$ are non-wandering.
:::

The density of $f(X)$ is also necessary for the first claim, because $f(X)$ meets $V$ if $N_f(X,V)$ contains a positive number. In
{prf:ref}`ex-topologically-transitive-maps`(7) it is not satisfied.

A forward orbit can be dense although the map is not topologically transitive. The orbit then visits some nonempty open set only finitely
often. The right condition is that the orbit comes near every point at arbitrarily late times, that is, that its omega-limit set is the
whole space.

:::{prf:theorem} Transitive maps and dense forward orbits
:label: thm-dense-forward-orbits-of-maps

Let $X$ be a nonempty second countable Baire space, and let $f\colon X\to X$ be a continuous map. The following are equivalent:

- (a) $f$ is topologically transitive, and $f(X)$ is dense in $X$;
- (b) there is a point $x\in X$ with $\omega(x)=X$;
- (c) the set of the points $x\in X$ with $\omega(x)=X$ is comeagre.

If $X$ is a $T_1$ space, for instance a nonempty Polish space, then (a) holds if and only if $f$ is topologically transitive. If $X$ is a
$T_1$ space without isolated points, then these conditions are also equivalent to the following one:

- (d) some point of $X$ has a dense forward orbit.
:::

:::{prf:proof}
By {prf:ref}`prop-points-of-a-limit-set`(1) we have $\omega(x)=X$ if and only if for every nonempty open set $V$ and every $m\in\mathbb{N}$
there is $n\geq m$ with $f^n(x)\in V$. It suffices to consider the sets $V$ of a base.

Let (a) hold, and let $\mathcal{B}$ be a countable base of $X$ that consists of nonempty sets. For $B\in\mathcal{B}$ and $m\in\mathbb{N}$
let $W_{B,m}$ be the union of the sets $f^{-n}(B)$ with $n\geq m$. This set is open. It is dense, because $N_f(U,B)$ is infinite for every
nonempty open set $U$ ({prf:ref}`prop-late-visits-of-maps`). So the intersection of the countably many sets $W_{B,m}$ is comeagre
({prf:ref}`prop-comeagre`(1)). It is the set of the points $x$ with $\omega(x)=X$, and (c) holds. By {prf:ref}`prop-baire-comeagre`(2) a
comeagre subset of the nonempty Baire space $X$ is not empty. Hence (c) implies (b).

Let $\omega(x)=X$, and let $U$ and $V$ be nonempty open sets. There are $m\in\mathbb{N}$ with $f^m(x)\in U$ and $n\geq m+1$ with
$f^n(x)\in V$. Then $n-m\in N_f(U,V)$, and $V$ meets $f(X)$. So (b) implies (a).

If $X$ is a $T_1$ space and $f$ is topologically transitive, then $f(X)$ is dense in $X$ by {prf:ref}`lem-image-of-a-transitive-map`(2). A
Polish space is metrizable, and so it is a Hausdorff space and a $T_1$ space ({prf:ref}`prop-metrizable-spaces`(1) and
{prf:ref}`prop-hausdorff-hierarchy`). It is a Baire space by {prf:ref}`thm-baire-category` and second countable by
{prf:ref}`thm-separable-metric-spaces`.

If $\omega(x)=X$, then the forward orbit of $x$ is dense, since its closure contains $\omega(x)$ ({prf:ref}`prop-rules-for-limit-sets`(1)).
Conversely let $X$ be a $T_1$ space without isolated points, let the forward orbit of $x$ be dense, let $V$ be a nonempty open set, and let
$m\in\mathbb{N}$. By {prf:ref}`prop-t1-spaces`(2) the forward orbit of $x$ remains dense if the points $x,f(x),\dots,f^m(x)$ are removed
from it. So there is $n>m$ with $f^n(x)\in V$. Hence $\omega(x)=X$, and (b) and (d) are equivalent.
:::

In (a) the density of $f(X)$ cannot be omitted if $X$ is not a $T_1$ space ({prf:ref}`ex-topologically-transitive-maps`(7)). If $X$ has
isolated points, then (d) does not imply the other conditions ({prf:ref}`ex-topologically-transitive-maps`(5)). Isolated points play a
special role, because a dense orbit has to pass through each of them.

:::{prf:proposition} Isolated points
:label: prop-isolated-points-of-transitive-maps

Let $X$ be a $T_1$ space with an isolated point, and let $f\colon X\to X$ be a continuous map. Then $f$ is topologically transitive if and
only if $X$ is finite and consists of the points of one periodic orbit.
:::

:::{prf:proof}
If $X$ consists of the points $x,f(x),\dots,f^{k-1}(x)$ with $f^k(x)=x$ and $k\geq1$, then every point is carried to every point by some
iterate of $f$, and $f$ is topologically transitive.

Conversely let $f$ be topologically transitive, and let $p\in X$ be isolated. For every nonempty open set $V$ there is $n$ with
$f^n(p)\in V$, because $N_f(\{p\},V)\neq\emptyset$. So the forward orbit of $p$ is dense. If $X=\{p\}$, there is nothing else to show.
Otherwise $X\setminus\{p\}$ is open and not empty, and there is $n\in N_f(X\setminus\{p\},\{p\})$. Here $n\geq1$. The set $f^{-n}(\{p\})$ is
open and not empty, and so it contains $f^m(p)$ for some $m\in\mathbb{N}$. Hence $f^{m+n}(p)=p$ with $m+n\geq1$, and $p$ is periodic. Its
forward orbit is finite, and so it is closed in the $T_1$ space $X$. Since it is dense, it is equal to $X$.
:::

Without the hypothesis that $X$ is a $T_1$ space this is false. In {prf:ref}`ex-topologically-transitive-maps`(7) the point $a$ is isolated
and the map is topologically transitive, but the space is not a periodic orbit.

For flows of the integers and of the real line neither isolated points nor the separation of points matter.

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
$n\in\mathbb{N}$. The translation $n\mapsto n+1$ of the discrete space $\mathbb{Z}$ shows that this makes a difference, and so does the
shift of the two-sided topological Markov shift in {prf:ref}`ex-markov-shifts`(2), which is a compact metrizable space. But in Hausdorff
spaces only isolated points are responsible for it.

:::{prf:lemma} Transitivity by positive and negative powers
:label: lem-transitivity-by-two-sided-powers

Let $X$ be a topological space in which every nonempty open set contains two disjoint nonempty open sets. Let $f\colon X\to X$ be a
homeomorphism such that for all nonempty open sets $U,V\subseteq X$ there is $n\in\mathbb{Z}$ with $f^n(U)\cap V\neq\emptyset$. Then $f$ is
topologically transitive.
:::

:::{prf:proof}
We first show that $\Omega(f)=X$. Let $W$ be a nonempty open set, and let $A,B\subseteq W$ be disjoint nonempty open sets. There are
$n\in\mathbb{Z}$ and $a\in A$ with $b=f^n(a)\in B$, and $n\neq0$. If $n\geq1$, then $a\in W$ and $f^n(a)\in W$. If $n\leq-1$, then $b\in W$
and $f^{-n}(b)=a\in W$. In both cases $W$ meets its image under an iterate $f^k$ with $k\geq1$.

Let $U$ and $V$ be nonempty open sets. There is $n\in\mathbb{Z}$ such that the open set $O=\{x\in U:f^n(x)\in V\}$ is not empty. By
{prf:ref}`lem-repeated-returns` there are $z\in O$ and $s\geq|n|$ with $f^s(z)\in O$. Then $z\in U$ and $f^{s+n}(z)\in V$ with $s+n\geq0$.
So $f$ is topologically transitive.
:::

:::{prf:theorem} Two-sided transitivity in Hausdorff spaces
:label: thm-two-sided-and-forward-transitivity

Let $X$ be a Hausdorff space without isolated points, and let $f\colon X\to X$ be a homeomorphism such that for all nonempty open sets
$U,V\subseteq X$ there is $n\in\mathbb{Z}$ with $f^n(U)\cap V\neq\emptyset$. Then $f$ is topologically transitive.
:::

:::{prf:proof}
Since no point is isolated, every nonempty open set has at least two points. So the claim follows from {prf:ref}`lem-disjoint-open-subsets`
and {prf:ref}`lem-transitivity-by-two-sided-powers`.
:::

:::{prf:theorem} Two-sided transitivity in Baire spaces
:label: thm-two-sided-transitivity-in-baire-spaces

Let $X$ be a $T_1$ space without isolated points that is a second countable Baire space, and let $f\colon X\to X$ be a homeomorphism such
that for all nonempty open sets $U,V\subseteq X$ there is $n\in\mathbb{Z}$ with $f^n(U)\cap V\neq\emptyset$. Then $f$ is topologically
transitive.
:::

:::{prf:proof}
Every nonempty open set has at least two points. So this follows from {prf:ref}`lem-disjoint-open-subsets` and
{prf:ref}`lem-transitivity-by-two-sided-powers` as well.
:::

For $T_1$ spaces in general the statement is false, and neither the second axiom of countability nor the Baire property suffices alone
({prf:ref}`ex-topologically-transitive-maps`(8)).

For flows of the real line the corresponding statement is false, even on a compact metrizable space without isolated points
({prf:ref}`ex-topologically-transitive-maps`(4)). For a flow the argument with two disjoint open sets in the proof of
{prf:ref}`lem-transitivity-by-two-sided-powers` gives a return after some positive time, but this time can be short, and the later steps
need returns after arbitrarily long times. In the example the dense orbit is open. If a dense orbit is meagre, then there are such late
returns.

:::{prf:theorem} Flows with a meagre dense orbit
:label: thm-transitive-flows-with-meagre-orbits

Let $X$ be a Hausdorff space that is a Baire space, and let $\varphi$ be a flow of $\mathbb{R}$ on $X$ with a dense orbit that is meagre in
$X$. Then $\varphi$ is forward transitive. In particular this holds if $X$ is second countable and not empty, $\varphi$ is topologically
transitive, and every orbit is meagre in $X$.
:::

:::{prf:proof}
Let $\Gamma$ be a dense orbit that is meagre in $X$. Let $W$ be a nonempty open set, and let $s>0$. We show that there is $t\geq s$ with
$\varphi_t(W)\cap W\neq\emptyset$. Suppose that there is no such $t$. Since $\varphi_t(W)\cap W=\varphi_t(W\cap\varphi_{-t}(W))$, this set
is empty for $t\leq-s$ as well. Since $\Gamma$ is dense, $W$ contains a point $x$ of $\Gamma$, and $\Gamma$ is the orbit of $x$. If
$\varphi_t(x)\in W$, then $|t|<s$. So $W\cap\Gamma$ is contained in the set $K=\{\varphi_t(x):-s\leq t\leq s\}$. This set is compact as a
continuous image of a compact interval, and so it is closed ({prf:ref}`thm-compact-sets-hausdorff`(2)). Since $\Gamma$ is dense and $W$ is
open, $W$ is contained in the closure of $W\cap\Gamma$, and hence in $K$. So $W$ is meagre, as a subset of $\Gamma$. But a nonempty open
subset of a Baire space is not meagre ({prf:ref}`prop-baire-space-equivalences`).

Now let $U$ and $V$ be nonempty open sets. By {prf:ref}`thm-dense-orbits-of-group-actions`(1) the flow is topologically transitive. So there
is $t\in\mathbb{R}$ such that the open set $O=U\cap\varphi_t^{-1}(V)$ is not empty. By the first part, applied to $W=O$, there are $z\in O$
and $r\geq|t|+1$ with $\varphi_r(z)\in O$. Then $z\in U$ and $\varphi_{t+r}(z)=\varphi_t(\varphi_r(z))\in V$ with $t+r\geq0$. So $\varphi$
is forward transitive.

Under the hypotheses of the last claim there is a dense orbit by {prf:ref}`thm-dense-orbits-of-group-actions`(2), and it is meagre.
:::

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
$f^{-1}$. So (1) holds, because the intersection of two $G_\delta$ sets is a $G_\delta$ set ({prf:ref}`prop-gdelta-operations`(2)).

In (2) the map $f$ is topologically transitive by {prf:ref}`thm-two-sided-transitivity-in-baire-spaces`, and so is $f^{-1}$ by
{prf:ref}`prop-rules-for-transitive-maps`(2). By {prf:ref}`thm-points-with-dense-orbits`(2) the set $D$ is the intersection of two comeagre
sets, and so it is comeagre ({prf:ref}`prop-comeagre`(2)).

In (3) suppose first that the condition holds. Then $D$ is comeagre by (2), and it is not empty by {prf:ref}`prop-baire-comeagre`(2).
Conversely, if there is a point in $D$, then its orbit under the group of the powers of $f$ is dense, and the condition holds by
{prf:ref}`thm-dense-orbits-of-group-actions`(1).
:::

(sec-transitivity-on-compact-spaces)=
## Compact spaces

On a compact space finitely many times suffice to pass from any point to any other point up to a given error. The error is measured by an
entourage of a uniformity or by a pseudometric.

:::{prf:proposition} Finitely many transition times
:label: prop-finitely-many-transition-times

Let $X$ be a compact uniform space, and let $W$ be an entourage of $X$.

1. Let a monoid $M$ act topologically transitively on $X$. Then there is a finite set $F\subseteq M$ such that for all $x,z\in X$ there are
   $m\in F$ and $y\in X$ with $(y,x)\in W$ and $(my,z)\in W$.
1. Let $f$ be a topologically transitive map of $X$ into itself. Then there is $N\in\mathbb{N}$ such that for all $x,z\in X$ there are
   $n\leq N$ and $y\in X$ with $(y,x)\in W$ and $(f^n(y),z)\in W$.

If the uniformity of $X$ is given by a pseudometric $d$ and $\varepsilon>0$, then the conditions can be replaced by $d(y,x)<\varepsilon$ and
$d(my,z)<\varepsilon$ in (1), and by $d(y,x)<\varepsilon$ and $d(f^n(y),z)<\varepsilon$ in (2).
:::

:::{prf:proof}
(1) There is a symmetric entourage $V$ with $V\circ V\subseteq W$. For $x\in X$ let $V(x)=\{y\in X:(x,y)\in V\}$. This set is a
neighbourhood of $x$. Since $X$ is compact, there are points $x_1,\dots,x_k$ such that the interiors $U_i$ of the sets $V(x_i)$ cover $X$.
They are not empty, because $x_i\in U_i$. For $1\leq i,j\leq k$ there is $m_{ij}\in M$ such that $m_{ij}U_i$ meets $U_j$. Let $F$ be the set
of these elements. For $x,z\in X$ there are $i$ and $j$ with $x\in U_i$ and $z\in U_j$, and there is $y\in U_i$ with $m_{ij}y\in U_j$. The
pairs $(x_i,x)$ and $(x_i,y)$ belong to the symmetric set $V$, and so $(y,x)\in V\circ V\subseteq W$. In the same way $(m_{ij}y,z)\in W$.

(2) We apply (1) to the action of $\mathbb{N}$ by the iterates of $f$, and we take for $N$ the greatest element of $F\cup\{0\}$. If the
uniformity is given by the pseudometric $d$, then the set of the pairs $(x,y)$ with $d(x,y)<\varepsilon$ is an entourage, and we take this
set for $W$.
:::

A continuous map $f\colon X\to X$ is called minimal if the action of $\mathbb{N}$ by its iterates is minimal in the sense of
{prf:ref}`def-minimal-action`, that is, if every forward orbit of $f$ is dense in $X$. Minimal maps are topologically transitive by
{prf:ref}`prop-topologically-transitive`(3). A continuous map of a compact space is minimal if and only if, for every nonempty open set, the
gaps between the visits of the forward orbits to this set are bounded by a common number.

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

For a topological Markov shift over a nonempty discrete alphabet, topological transitivity is a property of the transition matrix. If every
letter has a successor and a predecessor, then the shift of the one-sided sequences and the shift of the two-sided sequences are
topologically transitive if and only if the matrix is irreducible ({prf:ref}`thm-transitive-markov-shifts`). The following examples show the
role of the hypotheses on this page.

:::{prf:example} Topologically transitive maps and flows
:label: ex-topologically-transitive-maps

1. Let $f$ be a continuous map of a Hausdorff space $X$ with $f^k=\mathrm{id}$ for some $k\geq1$. If $X$ has more than $k$ points, then $f$
   is not topologically transitive. In particular the identity of a Hausdorff space with at least two points is not topologically
   transitive. The map that exchanges the two points of a discrete space is topologically transitive, but its square is not.
1. A rotation of the circle $\mathbb{T}=\mathbb{R}/\mathbb{Z}$ ({prf:ref}`def-circle-rotation`) is topologically transitive if and only if
   it is irrational, and then it is minimal.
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
1. Let $C$ be an infinite set with the topology whose closed sets are $C$ and the finite subsets of $C$, and let $X=\mathbb{Z}\times C$,
   where $\mathbb{Z}$ is discrete. Then $X$ is a $T_1$ space without isolated points, and $f(n,c)=(n+1,c)$ is a homeomorphism of $X$ onto
   itself. For all nonempty open sets $U,V\subseteq X$ there is $n\in\mathbb{Z}$ with $f^n(U)\cap V\neq\emptyset$, but $f$ is not
   topologically transitive. If $C$ is countable, then $X$ is second countable, but not a Baire space. If $C$ is uncountable, then $X$ is a
   Baire space, but not second countable.
1. The shift $\sigma$ of the countable metrizable space $E$ in {prf:ref}`ex-non-wandering-points`(6) is topologically transitive, but no
   point of $E$ has a dense orbit $\{\sigma^n(x):n\in\mathbb{Z}\}$.
:::

:::{prf:proof}
(1) Let $x\in X$. There is a point $z\in X$ that is different from $x,f(x),\dots,f^{k-1}(x)$. Since $X$ is a Hausdorff space, there are an
open neighbourhood $V$ of $z$ and open neighbourhoods $W_j$ of $f^j(x)$ for $0\leq j<k$ that do not meet $V$. The set $U$ of the points $u$
with $f^j(u)\in W_j$ for $0\leq j<k$ is an open neighbourhood of $x$. For $n\in\mathbb{N}$ we have $f^n=f^j$, where $j$ is the remainder of
$n$ modulo $k$, and so $f^n(U)\subseteq W_j$ does not meet $V$. The map that exchanges two points carries every point to every point by one
of its iterates, and its square is the identity.

(2) If the rotation is irrational, then all its forward orbits are dense by {prf:ref}`thm-dense-or-finite-orbits`. So it is minimal, and
minimal actions are topologically transitive by {prf:ref}`prop-topologically-transitive`(3). If the rotation is rational, then one of its
iterates $f^k$ with $k\geq1$ is the identity ({prf:ref}`thm-orbits-of-rational-rotations`(1)), and we apply (1) to the infinite Hausdorff
space $\mathbb{T}$.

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

(8) A set $W\subseteq X$ is open if and only if for every $n\in\mathbb{Z}$ the set $W_n=\{c\in C:(n,c)\in W\}$ is empty or has a finite
complement in $C$. So points are closed, no point is isolated, and $f$ is a homeomorphism. Let $U$ and $V$ be nonempty open sets, and let
$i,j\in\mathbb{Z}$ with $U_i\neq\emptyset$ and $V_j\neq\emptyset$. The sets $U_i$ and $V_j$ have a common element $c$, because $C$ is
infinite, and $f^{j-i}$ carries the point $(i,c)$ of $U$ to the point $(j,c)$ of $V$. For $n\geq0$ the set $f^n(\{1\}\times C)$ does not
meet $\{0\}\times C$, and so $f$ is not topologically transitive. If $C$ is countable, then $C$ has only countably many finite subsets, and
so $X$ is second countable. The space $X$ is then a countable union of sets with one point, which are closed and have an empty interior. So
$X$ is meagre in itself, and it is not a Baire space ({prf:ref}`prop-baire-space-equivalences`). Let $C$ be uncountable, let
$(D_k)_{k\in\mathbb{N}}$ be a sequence of dense open subsets of $X$, and let $U$ be a nonempty open set with $U_i\neq\emptyset$. Each $D_k$
meets the open set $\{i\}\times C$, and so the complements in $C$ of the sets $(D_k)_i$ and of $U_i$ are finite. The union of these
complements is countable, and so there is $c\in C$ with $(i,c)\in U\cap\bigcap_{k\in\mathbb{N}}D_k$. Hence $X$ is a Baire space. It is not
second countable by {prf:ref}`thm-two-sided-transitivity-in-baire-spaces`.

(9) By {prf:ref}`ex-non-wandering-points`(6) the set $N_\sigma(U,V)$ is not empty for all nonempty open sets $U,V\subseteq E$. Let $x\in E$,
and let $k$ be the number of the integers $i$ with $x_i=1$. All sequences $\sigma^n(x)$ have the value $1$ at exactly $k$ places. So none of
them belongs to the nonempty open set $\{y\in E:y_i=1\text{ for }0\leq i\leq k\}$.
:::

% history

In his memoir of 1920 on the transformations of surfaces Birkhoff considers one-to-one analytic transformations $T$ of a closed analytic
surface that preserve the orientation. He calls $T$ transitive if for any two points $P$ and $Q$ of the surface there are points $P'$ near
$P$ and $Q'$ near $Q$ such that an iterate of $T$ or of its inverse takes $P'$ to $Q'$ (Section 54, p. 100, Section 61, p. 111, and Section
63, p. 113 of {cite}`Birkhoff1920`). By {prf:ref}`lem-transitivity-by-two-sided-powers` this is the property of
{prf:ref}`def-topologically-transitive-map` for these maps. In the transitive case the memoir covers the points that do not have all points
of the surface as limit points of their iterates by countably many closed sets that are nowhere dense, and concludes that the other points
are dense (Section 62, pp. 112–113 of {cite}`Birkhoff1920`). The notes in the book of Gottschalk and Hedlund refer to the memoir (9.39, p.
80 of {cite}`GottschalkHedlund1955`). A footnote in Birkhoff's book of 1927 says that the seventh chapter, from its fifth section on, is
closely related to two of his earlier papers. One of them is this memoir, of which it names Sections 54 to 57 (p. 189 of
{cite}`Birkhoff1927`). The chapter considers the flow of a system of differential equations with analytic right-hand sides on a closed
manifold. A connected part of the set of its central motions is called transitive if every small neighbourhood in it sweeps out a dense
subset of this part as the time increases. The book shows that this fails if and only if there is an invariant closed region that is only a
part of it. In the transitive case it constructs a motion that comes arbitrarily near to all points in both directions of time, and says
that the alpha-limit set and the omega-limit set of this motion consist of all points (Chapter VII, § 11, pp. 205–207 of
{cite}`Birkhoff1927`). This is condition (c) of {prf:ref}`thm-dense-forward-orbits-of-flows`, for both directions. The construction chooses
smaller and smaller neighbourhoods, whereas the proof of {prf:ref}`thm-points-with-dense-orbits` uses comeagre sets, as the memoir of 1920
does in substance.

Hedlund's survey of 1939 on geodesic flows distinguishes several kinds of transitivity for flows with an invariant measure on complete
separable metric spaces. It uses the term regional transitivity for the condition on open sets, and says, with reference to Birkhoff's book,
that it is equivalent to the existence of a dense orbit (p. 243 of {cite}`Hedlund1939`). The book of Gottschalk and Hedlund of 1955 treats
topological groups $T$ that act on a topological space $X$. If there is a point with a dense orbit, then the action is transitive (9.19(1),
p. 76 of {cite}`GottschalkHedlund1955`). If $X$ is second countable, then the points with a dense orbit form a $G_\delta$ set, which is
residual if the action is transitive (9.19(4) and (5), p. 77 of {cite}`GottschalkHedlund1955`). For complete separable metric spaces the
book deduces the equivalence of transitivity and the existence of a dense orbit (9.20, p. 77 of {cite}`GottschalkHedlund1955`). It also
compares transitivity with a condition on late times, for commutative groups that are generated by a compact neighbourhood of the neutral
element. The condition requires transitions between any two nonempty open sets at times in every subsemigroup of $T$ that contains a
translate of each compact set. On a complete separable metric space it holds if and only if the action is transitive and all points are
non-wandering (9.17 and 9.22, pp. 76–77 of {cite}`GottschalkHedlund1955`). For homeomorphisms and flows of the real line on such a space
transitivity alone suffices if all orbits are of the first category (9.23, p. 77 of {cite}`GottschalkHedlund1955`). In a metric space
without isolated points every orbit of a homeomorphism is of the first category, because it is countable. So for complete separable metric
spaces this result of 1955 contains {prf:ref}`thm-two-sided-and-forward-transitivity` and the last claim of
{prf:ref}`thm-transitive-flows-with-meagre-orbits`. The proofs on this page also pass through the absence of wandering points. For a flow of
$\mathbb{R}^n$ on a second countable space that satisfies the condition on late times, the vectors $t$ for which the powers of the map
$\varphi_t$ satisfy it as well form a residual set (9.24, pp. 77–78 of {cite}`GottschalkHedlund1955`). In 1967 Furstenberg considered
continuous maps of compact metric spaces and called the topologically transitive ones ergodic, by analogy with measure-preserving maps (Part
II, Section 3, p. 26 of {cite}`Furstenberg1967`).

The definitions of topological transitivity in the literature are not all equivalent, because of isolated points, of the direction of time,
and of the number $0$ as a transition time. Akin and Carlson compared seven conditions in 2012, for continuous maps. For Hausdorff spaces
without isolated points, and without a condition of countability, they prove that two-sided transitivity implies that every set $N_f(U,V)$
of transition times between nonempty open sets is infinite (Proposition 4.2 of {cite}`AkinCarlson2012`), and that the image of the map is
dense (Corollary 4.4 of {cite}`AkinCarlson2012`). A Hausdorff space with an isolated point and a topologically transitive map is a single
periodic orbit (Theorem 5.1(a) of {cite}`AkinCarlson2012`). For Hausdorff spaces without isolated points that are second countable and not
of the first category all seven conditions are equivalent, among them topological transitivity, the existence of a dense forward orbit, and
the existence of a point $x$ with $\omega(x)=X$ (Theorem 1.4 of {cite}`AkinCarlson2012`). They also show that on a $T_1$ space without
isolated points a map is topologically transitive if there is a dense orbit that is infinite in both directions or begins at a point without
preimages (Proposition 9.1(a) of {cite}`AkinCarlson2012`). {prf:ref}`thm-two-sided-transitivity-in-baire-spaces` can be deduced from this,
because in a nonempty second countable Baire space the residual set in (9.19(5), p. 77 of {cite}`GottschalkHedlund1955`) is not empty, so
that there is a point with a dense two-sided orbit. We cite the article of Akin and Carlson in the version on arXiv.

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. The definition of topologically transitive actions of monoids is in
`Mathlib/Dynamics/Transitive.lean` (by Daniel Figueroa). A map is topologically transitive in the sense of this page if the action of the
monoid `IterateMulAct f` of its iterates is. The other files are in Tau Ceti and, with one exception, by the Tau Ceti contributors. In the
folder `TauCeti/Dynamics` the file `Transitive.lean` contains the theorem on points with dense orbits, the statement on dense orbits of
groups, and the statements on homeomorphisms. The finite sets of transition times are in `Transitions.lean` and `Flow/Transitions.lean`, and
transitive and forward transitive flows are in `Flow/Transitive.lean`. Some of the examples are in `TopologicalMixing.lean` (by Claude) and
in the folder `TauCeti/Examples/Dynamics/Flow`. Of {prf:ref}`thm-dense-forward-orbits-of-maps` and
{prf:ref}`thm-dense-forward-orbits-of-flows` only parts are there: transitivity in forward time gives a comeagre set of points with a dense
forward orbit, and a homeomorphism is topologically transitive if some orbit visits every nonempty open set at arbitrarily late times. The
two theorems on two-sided transitivity have links, but not the three lemmas. {prf:ref}`prop-isolated-points-of-transitive-maps`,
{prf:ref}`prop-late-visits-of-maps`, {prf:ref}`thm-transitive-flows-with-meagre-orbits`, and {prf:ref}`prop-minimal-maps-of-compact-spaces`
have no links.
