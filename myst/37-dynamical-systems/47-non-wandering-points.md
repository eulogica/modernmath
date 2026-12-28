(sec-non-wandering-points)=
# Non-wandering points and the Birkhoff centre

A point of a topological space is non-wandering for a map of the space into itself if every neighbourhood of the point contains a point that
comes back to this neighbourhood under the iterates of the map. The other points are called wandering. For example, let $f(x)=x^2$ on the
interval $[0,1]$. The points $0$ and $1$ are fixed, and so they are non-wandering. Every point $x$ with $0<x<1$ is wandering, because every
iterate $f^n$ with $n\geq1$ carries a small interval around $x$ to the left of itself. The periodic points, the recurrent points, and all
limit points of forward orbits are non-wandering. In a compact space every forward orbit is outside a given neighbourhood of the set of the
non-wandering points only a bounded number of times, and the bound is the same for all orbits. So every orbit is near this set at all but
boundedly many times.

This page contains, as its main results, the theorem that, on a Baire space that is second countable or metrizable, all points are
non-wandering for a continuous map if and only if the recurrent points form a comeagre set ({prf:ref}`thm-recurrent-points-are-comeagre`); a
bound for the number of visits of a forward orbit to a compact set of wandering points
({prf:ref}`thm-visits-far-from-the-non-wandering-set`); and the description of the Birkhoff centre of a continuous map of a completely
metrizable space as the closure of the set of the recurrent points ({prf:ref}`thm-birkhoff-centre`).

It also contains the definition of non-wandering points for maps ({prf:ref}`def-non-wandering-point`) and for flows
({prf:ref}`def-non-wandering-point-of-a-flow`); the first properties of the set that they form ({prf:ref}`prop-non-wandering-set`); the fact
that recurrent points and limit points are non-wandering ({prf:ref}`prop-limit-points-are-non-wandering`); the behaviour under
semiconjugacies ({prf:ref}`prop-non-wandering-points-under-semiconjugacies`) and under the map itself
({prf:ref}`prop-invariance-of-the-non-wandering-set`); repeated returns to an open set ({prf:ref}`lem-repeated-returns`); the iterates of a
continuous map without wandering points ({prf:ref}`thm-iterates-of-maps-without-wandering-points`); conservative maps for a strictly
positive measure ({prf:ref}`prop-non-wandering-points-and-invariant-measures`); the definition of the Birkhoff centre
({prf:ref}`def-birkhoff-centre`); the non-wandering points of a flow ({prf:ref}`prop-non-wandering-points-of-a-flow`) and of its time maps
({prf:ref}`prop-non-wandering-points-of-time-maps`); and examples ({prf:ref}`ex-non-wandering-points`).

**Conventions.** $\mathbb{N}=\{0,1,2,\dots\}$. For a map $f\colon X\to X$ and $n\in\mathbb{N}$ the map $f^n$ is the $n$th iterate of $f$, so
that $f^0$ is the identity, and $f^{-n}(A)$ is the preimage of a set $A\subseteq X$ under $f^n$. A map is assumed to be continuous only
where this is said. Compact spaces need not be Hausdorff spaces, and flows are as in {prf:ref}`def-topological-flow`.

(sec-non-wandering-points-of-a-map)=
## Non-wandering points of a map

:::{prf:definition} Wandering and non-wandering points
:label: def-non-wandering-point

Let $X$ be a topological space, and let $f\colon X\to X$ be a map. A point $x\in X$ is *non-wandering* for $f$ if for every neighbourhood
$U$ of $x$ there is an integer $n\geq1$ with $f^n(U)\cap U\neq\emptyset$. Otherwise $x$ is *wandering*. The set of the non-wandering points
of $f$ is the *non-wandering set* $\Omega(f)$ of $f$.
:::

We have $f^n(U)\cap U\neq\emptyset$ if and only if there is a point $y\in U$ with $f^n(y)\in U$, that is, if and only if
$U\cap f^{-n}(U)\neq\emptyset$. If $n\geq1$, then we say that such a point $y$ *returns* to $U$, as in {prf:ref}`def-conservative-map`(3).
So $x$ is wandering if and only if it has an open neighbourhood $U$ to which no point of $U$ returns. Equivalently, the sets
$U,f^{-1}(U),f^{-2}(U),\dots$ are pairwise disjoint. Indeed a point $z\in f^{-i}(U)\cap f^{-j}(U)$ with $i<j$ gives the point $f^i(z)\in U$,
which returns to $U$ after $j-i$ steps, and a point of $U$ that returns to $U$ after $n$ steps lies in $U\cap f^{-n}(U)$.

A stronger condition is also used as a definition: for every neighbourhood $U$ of $x$ there are infinitely many integers $n$ with
$f^n(U)\cap U\neq\emptyset$. For continuous maps of Hausdorff spaces the two definitions agree
({prf:ref}`prop-non-wandering-points-of-a-flow`(4)), but not for continuous maps of arbitrary spaces
({prf:ref}`ex-non-wandering-points`(5)).

:::{prf:proposition} The non-wandering set
:label: prop-non-wandering-set

Let $X$ be a topological space, and let $f\colon X\to X$ be a map.

1. The set $\Omega(f)$ is closed.
1. Every periodic point of $f$ is non-wandering.
1. If $\Omega(f)$ contains a dense subset of $X$, for instance if the periodic points of $f$ are dense in $X$, then $\Omega(f)=X$.
:::

:::{prf:proof}
(1) Let $x$ be a wandering point. It has an open neighbourhood $U$ with $f^n(U)\cap U=\emptyset$ for all $n\geq1$. Since $U$ is a
neighbourhood of each of its points, all points of $U$ are wandering. So $X\setminus\Omega(f)$ is open.

(2) If $f^n(x)=x$ with $n\geq1$, then $x\in f^n(U)\cap U$ for every neighbourhood $U$ of $x$.

(3) This follows from (1) and (2), because the closure of a dense set is $X$.
:::

For twist maps of an open annulus for which every point is non-wandering, the invariant curves that go around the annulus are graphs
({prf:ref}`thm-birkhoff-invariant-curve-theorem`).

:::{prf:proposition} Recurrent points and limit points are non-wandering
:label: prop-limit-points-are-non-wandering

Let $X$ be a topological space, let $f\colon X\to X$ be a map, and let $x\in X$.

1. If $x$ is recurrent for $f$, then $x\in\Omega(f)$.
1. $\omega(x)\subseteq\Omega(f)$, where $\omega(x)$ is the omega-limit set of $x$ for the iterates of $f$.
1. If $f$ is bijective, then $\alpha(x)\subseteq\Omega(f)$, where $\alpha(x)$ is the alpha-limit set of $x$ for the family
   $(f^n)_{n\in\mathbb{Z}}$.
:::

:::{prf:proof}
Let $y$ be the point $x$ in (1), a point of $\omega(x)$ in (2), and a point of $\alpha(x)$ in (3), and let $U$ be a neighbourhood of $y$.
The set of the integers $n$ with $f^n(x)\in U$ is infinite. This is the definition of a recurrent point in (1), and in (2) and (3) it
follows from {prf:ref}`prop-points-of-a-limit-set`(1). Let $m<n$ be two integers of this kind. The point $z=f^m(x)$ lies in $U$, and
$f^{n-m}(z)=f^n(x)\in U$. So $f^{n-m}(U)\cap U\neq\emptyset$.
:::

Non-wandering points are carried to non-wandering points by every continuous map that respects the dynamics.

:::{prf:proposition} Non-wandering points and semiconjugacies
:label: prop-non-wandering-points-under-semiconjugacies

Let $X$ and $Y$ be topological spaces, let $f\colon X\to X$ and $g\colon Y\to Y$ be maps, and let $\pi\colon X\to Y$ be a continuous map
with $\pi\circ f=g\circ\pi$.

1. $\pi(\Omega(f))\subseteq\Omega(g)$.
1. If $\Omega(f)=X$ and $\pi(X)$ is dense in $Y$, then $\Omega(g)=Y$.
1. If $\pi$ is a homeomorphism, then $\pi(\Omega(f))=\Omega(g)$.
:::

:::{prf:proof}
(1) Let $x\in\Omega(f)$, and let $U$ be a neighbourhood of $\pi(x)$. Then $\pi^{-1}(U)$ is a neighbourhood of $x$, and so there are
$y\in\pi^{-1}(U)$ and $n\geq1$ with $f^n(y)\in\pi^{-1}(U)$. The point $\pi(y)$ lies in $U$, and $g^n(\pi(y))=\pi(f^n(y))\in U$.

(2) By (1) the set $\Omega(g)$ contains the dense set $\pi(X)$. So the claim is {prf:ref}`prop-non-wandering-set`(3).

(3) We apply (1) also to $\pi^{-1}$, for which $\pi^{-1}\circ g=f\circ\pi^{-1}$.
:::

The inclusion in (1) can be strict even if $X$ and $Y$ are compact metrizable spaces and $\pi$ is surjective
({prf:ref}`ex-non-wandering-points`(3)). The case $\pi=f=g$ gives the first statement of the next proposition.

:::{prf:proposition} Invariance of the non-wandering set
:label: prop-invariance-of-the-non-wandering-set

Let $X$ be a topological space, and let $f\colon X\to X$ be a map.

1. If $f$ is continuous, then $f(\Omega(f))\subseteq\Omega(f)$.
1. If $f$ is bijective, then $\Omega(f^{-1})=\Omega(f)$.
1. If $f$ is a homeomorphism, then $f(\Omega(f))=\Omega(f)=f^{-1}(\Omega(f))$.
:::

:::{prf:proof}
(1) This is {prf:ref}`prop-non-wandering-points-under-semiconjugacies`(1) with $Y=X$ and $\pi=g=f$.

(2) Let $U\subseteq X$ and $n\geq1$. The bijection $f^{-n}$ maps $f^n(U)\cap U$ onto $U\cap f^{-n}(U)$. So one of the two sets is empty if
and only if the other one is.

(3) {prf:ref}`prop-non-wandering-points-under-semiconjugacies`(3) with $Y=X$ and $\pi=g=f$ gives $f(\Omega(f))=\Omega(f)$, and the other
equation follows, because $f$ is bijective.
:::

For a continuous map that is not injective the inclusion in (1) can be strict, even on a compact metrizable space
({prf:ref}`ex-non-wandering-points`(4)).

(sec-maps-without-wandering-points)=
## Maps without wandering points

If all points are non-wandering for a continuous map, then every nonempty open set contains points that return to it any given number of
times.

:::{prf:lemma} Repeated returns
:label: lem-repeated-returns

Let $X$ be a topological space, let $f\colon X\to X$ be a continuous map with $\Omega(f)=X$, let $U\subseteq X$ be a nonempty open set, and
let $r\in\mathbb{N}$. Then there are integers $0=s_0<s_1<\dots<s_r$ and a nonempty open set $V\subseteq U$ with $f^{s_i}(V)\subseteq U$ for
$0\leq i\leq r$. In particular for every $m\in\mathbb{N}$ there are a point $z\in U$ and an integer $s\geq m$ with $f^s(z)\in U$.
:::

:::{prf:proof}
For $r=0$ we take $V=U$. Let integers $s_0,\dots,s_r$ and a set $V$ be given as in the claim for $r$. Since the points of $V$ are
non-wandering and $V$ is a neighbourhood of them, there is $n\geq1$ such that $V'=V\cap f^{-n}(V)$ is not empty. This set is open, because
$f^n$ is continuous. For $z\in V'$ we have $z\in U$, and $f^n(z)\in V$ gives $f^{n+s_i}(z)\in U$ for $0\leq i\leq r$. So the integers
$0<n+s_0<n+s_1<\dots<n+s_r$ and the set $V'$ satisfy the claim for $r+1$. For the last statement we take $r=m$, a point $z\in V$, and
$s=s_m$, which is at least $m$.
:::

Recurrent points are non-wandering, and so a dense set of recurrent points leaves no room for wandering points. On a Baire space that is
second countable or metrizable the converse holds in a strong form. It is the counterpart, for Baire category, of the theorem that almost
every point is recurrent for a conservative map of a second countable space ({prf:ref}`thm-almost-every-point-is-recurrent`).

:::{prf:theorem} Recurrence in the absence of wandering points
:label: thm-recurrent-points-are-comeagre

Let $X$ be a Baire space that is second countable or metrizable, for instance a completely metrizable space, and let $f\colon X\to X$ be a
continuous map. The following are equivalent:

- (a) $\Omega(f)=X$;
- (b) the recurrent points of $f$ are dense in $X$;
- (c) the recurrent points of $f$ form a comeagre subset of $X$.
:::

:::{prf:proof}
Completely metrizable spaces are Baire spaces by {prf:ref}`thm-baire-category`.

Suppose that (a) holds. First let $X$ be second countable, and let $(U_i)_{i\in I}$ be a countable base of $X$. For $i\in I$ and
$m\in\mathbb{N}$ let

$$
W_{i,m}=(X\setminus\overline{U_i})\cup\bigcup_{s\geq m}\big(U_i\cap f^{-s}(U_i)\big) .
$$

This set is open, because the maps $f^s$ are continuous. We show that it is dense. Let $V\subseteq X$ be a nonempty open set. If $V$ meets
$X\setminus\overline{U_i}$, then it meets $W_{i,m}$. Otherwise $V\subseteq\overline{U_i}$, and so $V\cap U_i$ is a nonempty open set. By
{prf:ref}`lem-repeated-returns` there are $z\in V\cap U_i$ and $s\geq m$ with $f^s(z)\in V\cap U_i$. Then $z\in V\cap W_{i,m}$. By
{prf:ref}`prop-comeagre`(1) the intersection of the countably many sets $W_{i,m}$ is comeagre. Let $x$ be a point of this intersection, and
let $U$ be a neighbourhood of $x$. There is $i\in I$ with $x\in U_i\subseteq U$. For every $m$ we have $x\in W_{i,m}$, and so there is
$s\geq m$ with $f^s(x)\in U_i\subseteq U$. So $x$ is recurrent, and (c) follows.

Now let $X$ be metrizable, and let $d$ be a compatible metric. For integers $k\geq1$ and $m\geq0$ let

$$
W'_{k,m}=\bigcup_{s\geq m}\big\{x\in X:d(x,f^s(x))<\tfrac1k\big\} .
$$

This set is open, because the functions $x\mapsto d(x,f^s(x))$ are continuous. It is dense. Indeed every nonempty open set contains a
nonempty open set $V$ whose points have distances less than $\frac1k$ from each other, and by {prf:ref}`lem-repeated-returns` there are
$z\in V$ and $s\geq m$ with $f^s(z)\in V$, so that $z\in V\cap W'_{k,m}$. By {prf:ref}`prop-comeagre`(1) the intersection of the sets
$W'_{k,m}$ is comeagre. Let $x$ be a point of this intersection, and let $U$ be a neighbourhood of $x$. There is $k\geq1$ such that $U$
contains the ball $B(x,\frac1k)$, and for every $m$ there is $s\geq m$ with $f^s(x)\in B(x,\frac1k)\subseteq U$. So $x$ is recurrent, and
(c) follows.

By {prf:ref}`prop-baire-space-equivalences` comeagre subsets of a Baire space are dense. So (c) implies (b). If (b) holds, then $\Omega(f)$
contains a dense set by {prf:ref}`prop-limit-points-are-non-wandering`(1), and (a) follows from {prf:ref}`prop-non-wandering-set`(3).
:::

The hypothesis that $X$ is a Baire space cannot be omitted. The countable metrizable space in {prf:ref}`ex-non-wandering-points`(6) has a
homeomorphism without wandering points for which only one point is recurrent.

Let $k\geq1$ be an integer. Since $(f^k)^n=f^{kn}$, every point that is non-wandering for $f^k$ is non-wandering for $f$. If $f$ is
continuous and has no wandering points, then the converse holds as well.

:::{prf:theorem} Iterates of maps without wandering points
:label: thm-iterates-of-maps-without-wandering-points

Let $X$ be a topological space, let $f\colon X\to X$ be a continuous map with $\Omega(f)=X$, and let $k\geq1$ be an integer. Then
$\Omega(f^k)=X$.
:::

:::{prf:proof}
Let $U\subseteq X$ be a nonempty open set. We take integers $0=s_0<s_1<\dots<s_k$ and a set $V$ as in {prf:ref}`lem-repeated-returns` with
$r=k$. Two of these $k+1$ integers, say $s_i<s_j$, are congruent modulo $k$. For $z\in V$ the point $w=f^{s_i}(z)$ lies in $U$, and
$f^{s_j-s_i}(w)=f^{s_j}(z)\in U$. Here $s_j-s_i$ is a positive multiple of $k$. Since $U$ was arbitrary, every point of $X$ is non-wandering
for $f^k$.
:::

Without the hypothesis $\Omega(f)=X$ the sets $\Omega(f^2)$ and $\Omega(f)$ can be different, even for a homeomorphism of a compact
metrizable space ({prf:ref}`ex-non-wandering-points`(3)).

A measure can also exclude wandering points.

:::{prf:proposition} Strictly positive invariant measures
:label: prop-non-wandering-points-and-invariant-measures

Let $X$ be a topological space, let $\mu$ be a strictly positive measure on a $\sigma$-algebra that contains the open subsets of $X$, and
let $f\colon X\to X$ be conservative for $\mu$. Then $\Omega(f)=X$. In particular this holds if $f$ preserves $\mu$ and $\mu$ is finite.
:::

:::{prf:proof}
Let $x\in X$, and let $U$ be an open neighbourhood of $x$. Then $\mu(U)>0$. By the definition of a conservative map there are $y\in U$ and
$n\geq1$ with $f^n(y)\in U$. So $x\in\Omega(f)$. A map that preserves a finite measure is conservative for it by
{prf:ref}`thm-finite-invariant-measures-are-conservative`(2).
:::

If $X$ is second countable as well, then even the recurrent points are dense in $X$
({prf:ref}`cor-recurrence-under-strictly-positive-measures`(2)).

(sec-orbits-near-the-non-wandering-set)=
## Orbits near the non-wandering set

A compact set of wandering points is covered by finitely many open sets to which none of their points returns. An orbit visits each of these
sets at most once, and so it cannot visit the compact set often.

:::{prf:theorem} Visits to compact sets of wandering points
:label: thm-visits-far-from-the-non-wandering-set

Let $X$ be a topological space, and let $f\colon X\to X$ be a map.

1. Let $K\subseteq X$ be a compact set with $K\cap\Omega(f)=\emptyset$. Then there is $N\in\mathbb{N}$ such that for every $x\in X$ at most
   $N$ of the numbers $n\in\mathbb{N}$ satisfy $f^n(x)\in K$.
1. Let $X$ be compact and not empty. Then $\Omega(f)$ is not empty. For every neighbourhood $U$ of $\Omega(f)$ there is $N\in\mathbb{N}$
   such that for every $x\in X$ at most $N$ of the numbers $n\in\mathbb{N}$ satisfy $f^n(x)\notin U$. In particular $f^n(x)\in U$ for all
   large $n$.
:::

:::{prf:proof}
(1) Every point of $K$ has an open neighbourhood to which none of its points returns. Finitely many of these sets, say $U_1,\dots,U_N$,
cover $K$. Let $x\in X$. If $f^m(x)\in U_i$ and $f^n(x)\in U_i$ with $m<n$, then the point $f^m(x)$ of $U_i$ returns to $U_i$, which is
impossible. So for every $i$ there is at most one $n$ with $f^n(x)\in U_i$, and there are at most $N$ numbers $n$ with $f^n(x)\in K$.

(2) Let $U$ be a neighbourhood of $\Omega(f)$, and let $U'\subseteq U$ be an open set that contains $\Omega(f)$. The set $K=X\setminus U'$
is closed, and so it is compact, and it does not meet $\Omega(f)$. Now (1) gives the number $N$. If $\Omega(f)$ were empty, then we could
take $U=\emptyset$, and for a point $x\in X$ all numbers $n\in\mathbb{N}$ would satisfy $f^n(x)\notin U$, a contradiction.
:::

The number of the visits is bounded, but the times at which they take place are not bounded in general. For $f(x)=x^2$ on $[0,1]$ the orbit
of every point $x$ with $\frac12<x<1$ visits the compact interval $[\frac14,\frac12]$ of wandering points, and the time of the first visit
tends to infinity as $x\to1$.

A non-wandering point of a continuous map $f$ need not be non-wandering for the restriction of $f$ to $\Omega(f)$, because the points that
return to its neighbourhoods may themselves be wandering ({prf:ref}`ex-non-wandering-points`(3)). If we pass to the non-wandering set of the
restriction again and again, we arrive at the Birkhoff centre.

:::{prf:definition} Birkhoff centre
:label: def-birkhoff-centre

Let $X$ be a topological space, and let $f\colon X\to X$ be a continuous map. For every ordinal $\alpha$ a closed set
$\Omega_\alpha(f)\subseteq X$ with $f(\Omega_\alpha(f))\subseteq\Omega_\alpha(f)$ is defined by transfinite recursion:

$$
\Omega_0(f)=X,\qquad\Omega_{\alpha+1}(f)=\Omega\big(f|_{\Omega_\alpha(f)}\big),\qquad\Omega_\lambda(f)=\bigcap_{\alpha<\lambda}\Omega_\alpha(f)
$$

for every ordinal $\alpha$ and every limit ordinal $\lambda$. Here $f|_A\colon A\to A$ is the restriction of $f$ to a subspace $A$ with
$f(A)\subseteq A$. By {prf:ref}`prop-non-wandering-set`(1) and {prf:ref}`prop-invariance-of-the-non-wandering-set`(1), applied to
$f|_{\Omega_\alpha(f)}$, the set $\Omega_{\alpha+1}(f)$ is closed in $\Omega_\alpha(f)$, and hence in $X$, and $f$ maps it into itself.
These two properties pass to intersections.

The sets decrease. Since there is no injective map of the class of all ordinals into the set of the subsets of $X$, there is an ordinal
$\alpha$ with $\Omega_{\alpha+1}(f)=\Omega_\alpha(f)$, and then $\Omega_\beta(f)=\Omega_\alpha(f)$ for all $\beta\geq\alpha$. The set
$C(f)=\Omega_\alpha(f)$ is the *Birkhoff centre* of $f$, and the least ordinal $\alpha$ with this property is the *depth* of the centre.
:::

:::{prf:theorem} The Birkhoff centre
:label: thm-birkhoff-centre

Let $X$ be a topological space, and let $f\colon X\to X$ be a continuous map.

1. The set $C=C(f)$ satisfies $\Omega(f|_C)=C$, and it contains every set $A\subseteq X$ with $f(A)\subseteq A$ and $\Omega(f|_A)=A$.
1. Every recurrent point of $f$ belongs to $C(f)$.
1. If $X$ is second countable, then the depth of the centre is a countable ordinal.
1. If $X$ is second countable or metrizable, and if every closed subspace of $X$ is a Baire space, then $C(f)$ is the closure of the set of
   the recurrent points of $f$. In particular this holds if $X$ is completely metrizable.
1. If $X$ is compact and not empty, then $C(f)$ is not empty.
:::

:::{prf:proof}
We write $\Omega_\alpha$ for $\Omega_\alpha(f)$.

(1) The first claim is the equation $\Omega_{\alpha+1}=\Omega_\alpha$ for the depth $\alpha$. Let $A$ be a set as in the second claim. We
show by induction that $A\subseteq\Omega_\alpha$ for every ordinal $\alpha$. This is clear for $\alpha=0$, and for a limit ordinal it
follows from the induction hypothesis. If $A\subseteq\Omega_\alpha$, then the inclusion $\pi\colon A\to\Omega_\alpha$ is continuous, and
$\pi\circ f|_A=f|_{\Omega_\alpha}\circ\pi$. By {prf:ref}`prop-non-wandering-points-under-semiconjugacies`(1) we get
$A=\Omega(f|_A)\subseteq\Omega(f|_{\Omega_\alpha})=\Omega_{\alpha+1}$.

(2) Let $x$ be recurrent, and let $A=\{f^k(x):k\in\mathbb{N}\}$. Then $f(A)\subseteq A$. Let $k\in\mathbb{N}$, and let $U$ be a
neighbourhood of $f^k(x)$ in $X$. Then $f^{-k}(U)$ is a neighbourhood of $x$, and so $f^n(x)\in f^{-k}(U)$ for infinitely many $n$. For
these $n$ we have $f^n(f^k(x))=f^k(f^n(x))\in U$. So every point of $A$ is recurrent for $f|_A$, and hence $\Omega(f|_A)=A$ by
{prf:ref}`prop-limit-points-are-non-wandering`(1). Now (1) gives $x\in A\subseteq C(f)$.

(3) Let $(U_n)_{n\in\mathbb{N}}$ be a sequence of open sets that form a base of $X$, and let $\rho$ be the depth. For $\alpha<\rho$ there is
a point in $\Omega_\alpha\setminus\Omega_{\alpha+1}$. Since $\Omega_{\alpha+1}$ is closed, there is $n(\alpha)\in\mathbb{N}$ such that
$U_{n(\alpha)}$ meets $\Omega_\alpha$ but not $\Omega_{\alpha+1}$. For $\alpha<\beta<\rho$ we have $\Omega_\beta\subseteq\Omega_{\alpha+1}$,
and so $U_{n(\beta)}$ meets $\Omega_{\alpha+1}$, whereas $U_{n(\alpha)}$ does not. So the map $\alpha\mapsto n(\alpha)$ is injective, and
$\rho$ is countable.

(4) A completely metrizable space satisfies the hypothesis, because its closed subspaces are completely metrizable
({prf:ref}`prop-completely-metrizable-permanence`(1)) and hence Baire spaces ({prf:ref}`thm-baire-category`). In general the closed subspace
$C=C(f)$ is a Baire space by hypothesis, and it is second countable or metrizable, because $X$ is ({prf:ref}`prop-second-countable`(3) and
{prf:ref}`prop-metrizable-permanence`(1)). By (1) and {prf:ref}`thm-recurrent-points-are-comeagre` the recurrent points of $f|_C$ are dense
in $C$. The neighbourhoods in $C$ of a point of $C$ are the intersections of its neighbourhoods in $X$ with $C$, and so these points are
recurrent for $f$. Therefore $C$ is contained in the closure of the set of the recurrent points of $f$. The other inclusion follows from
(2), because $C$ is closed.

(5) We show by induction that no $\Omega_\alpha$ is empty. For $\alpha=0$ this is the hypothesis. The set $\Omega_\alpha$ is closed in $X$,
and so it is compact. If it is not empty, then $\Omega_{\alpha+1}$ is not empty either, by
{prf:ref}`thm-visits-far-from-the-non-wandering-set`(2). For a limit ordinal the claim follows from
{prf:ref}`prop-compact-intersections`(1).
:::

In (4) the hypothesis on the closed subspaces cannot be omitted. In {prf:ref}`ex-non-wandering-points`(6) the Birkhoff centre is the whole
space, but only one point is recurrent.

(sec-non-wandering-points-of-a-flow)=
## Non-wandering points of a flow

For a flow of the real line it would be useless to ask only for a return after some positive time, because after a short time every point is
still near its starting point. So the definition asks for returns after arbitrarily long times.

:::{prf:definition} Non-wandering points of a flow
:label: def-non-wandering-point-of-a-flow

Let $T$ be one of the monoids $\mathbb{N}$, $\mathbb{Z}$, $[0,\infty)$, and $\mathbb{R}$, and let $\varphi$ be a flow of $T$ on a
topological space $X$. A point $x\in X$ is *non-wandering* for $\varphi$ if for every neighbourhood $U$ of $x$ and every $s\in T$ there is
$t\in T$ with $t\geq s$ and $\varphi_t(U)\cap U\neq\emptyset$. The set of these points is the *non-wandering set* $\Omega(\varphi)$ of
$\varphi$.
:::

:::{prf:proposition} The non-wandering set of a flow
:label: prop-non-wandering-points-of-a-flow

Let $T$ be one of the monoids $\mathbb{N}$, $\mathbb{Z}$, $[0,\infty)$, and $\mathbb{R}$, and let $\varphi$ be a flow of $T$ on a
topological space $X$.

1. The set $\Omega(\varphi)$ is closed, and $\varphi_r(\Omega(\varphi))\subseteq\Omega(\varphi)$ for all $r\in T$.
1. If $x\in X$ and $\varphi_p(x)=x$ for some $p>0$, then $x\in\Omega(\varphi)$.
1. $\omega(x)\subseteq\Omega(\varphi)$ for every $x\in X$. If $T$ is $\mathbb{Z}$ or $\mathbb{R}$, then also
   $\alpha(x)\subseteq\Omega(\varphi)$, and the reversed flow has the same non-wandering set as $\varphi$.
1. Let $X$ be a Hausdorff space. Then $x\in\Omega(\varphi)$ if and only if for every neighbourhood $U$ of $x$ there is $t\geq1$ with
   $\varphi_t(U)\cap U\neq\emptyset$. So for $T=\mathbb{N}$ and for $T=\mathbb{Z}$ the set $\Omega(\varphi)$ is the non-wandering set
   $\Omega(\varphi_1)$ of the map $\varphi_1$.
1. Let $X$ be compact and not empty. Then $\Omega(\varphi)$ is not empty. For every neighbourhood $U$ of $\Omega(\varphi)$ and every
   $x\in X$ there is $s\in T$ with $\varphi_t(x)\in U$ for all $t\geq s$.
:::

:::{prf:proof}
(1) Let $x\notin\Omega(\varphi)$. There are an open neighbourhood $U$ of $x$ and $s\in T$ with $\varphi_t(U)\cap U=\emptyset$ for all
$t\geq s$. No point of $U$ belongs to $\Omega(\varphi)$, and so $\Omega(\varphi)$ is closed. Let $x\in\Omega(\varphi)$ and $r,s\in T$, and
let $U$ be a neighbourhood of $\varphi_r(x)$. Then $\varphi_r^{-1}(U)$ is a neighbourhood of $x$, and there are $t\geq s$ and
$y\in\varphi_r^{-1}(U)$ with $\varphi_t(y)\in\varphi_r^{-1}(U)$. The point $\varphi_r(y)$ lies in $U$, and
$\varphi_t(\varphi_r(y))=\varphi_r(\varphi_t(y))\in U$.

(2) We have $\varphi_{np}(x)=x$ for all $n\in\mathbb{N}$, and $np\geq s$ for large $n$.

(3) Let $y\in\omega(x)$, let $U$ be a neighbourhood of $y$, and let $s\in T$. We can assume that $s\geq0$. By
{prf:ref}`prop-points-of-a-limit-set`(1) there is $t_1\geq0$ with $\varphi_{t_1}(x)\in U$, and then there is $t_2\geq t_1+s$ with
$\varphi_{t_2}(x)\in U$. The point $z=\varphi_{t_1}(x)$ lies in $U$, and $\varphi_{t_2-t_1}(z)=\varphi_{t_2}(x)\in U$ with $t_2-t_1\geq s$.
If $T$ is $\mathbb{Z}$ or $\mathbb{R}$ and $y\in\alpha(x)$, then we choose first $t_2\leq0$ with $\varphi_{t_2}(x)\in U$ and then
$t_1\leq t_2-s$ with $\varphi_{t_1}(x)\in U$, and we conclude in the same way. In this case $\varphi_{-t}$ maps $\varphi_t(U)\cap U$ onto
$U\cap\varphi_{-t}(U)$, and so both sets are empty or neither is. Therefore $\varphi$ and the reversed flow have the same non-wandering
points.

(4) If $x\in\Omega(\varphi)$, then the condition holds. Conversely suppose that it holds. Let $U$ be a neighbourhood of $x$, and let
$s\in T$. We can assume that $s\geq1$. If $\varphi_t(x)=x$ for some $t\geq1$, then $x\in\Omega(\varphi)$ by (2). Otherwise the pair $(x,x)$
does not belong to the set $\{(y,\varphi_t(y)):y\in X,\ t\in T,\ 1\leq t\leq s\}$. This set is closed by
{prf:ref}`lem-points-joined-by-compact-times`, because the set of these times is compact. So there is a neighbourhood $V\subseteq U$ of $x$
such that $V\times V$ does not meet it, that is, $\varphi_t(V)\cap V=\emptyset$ for $1\leq t\leq s$. By the condition there is $t\geq1$ with
$\varphi_t(V)\cap V\neq\emptyset$. Then $t>s$, and $\varphi_t(U)\cap U\neq\emptyset$. The last claim follows, because
$\varphi_n=(\varphi_1)^n$ for $n\in\mathbb{N}$ ({prf:ref}`prop-time-maps`(1)).

(5) Let $x\in X$. By {prf:ref}`thm-limit-sets-and-compactness`(2) and (3), for the compact set $X$ and the filter of sections of $T$, the
set $\omega(x)$ is not empty, and for every neighbourhood $U$ of $\omega(x)$ there is $s\in T$ with $\varphi_t(x)\in U$ for all $t\geq s$.
By (3) we have $\omega(x)\subseteq\Omega(\varphi)$, and so every neighbourhood of $\Omega(\varphi)$ is a neighbourhood of $\omega(x)$.
:::

In (4) the hypothesis that $X$ is a Hausdorff space cannot be omitted ({prf:ref}`ex-non-wandering-points`(5)).

The iterates of a time map are themselves time maps. So in a Hausdorff space the non-wandering points of a time map are non-wandering for
the flow. If the flow has no wandering points at all, then its time maps have none either.

:::{prf:proposition} Non-wandering points of the time maps
:label: prop-non-wandering-points-of-time-maps

Let $\varphi$ be a flow of $\mathbb{R}$ or of $[0,\infty)$ on a topological space $X$, and let $t>0$.

1. If $X$ is a Hausdorff space, then $\Omega(\varphi_t)\subseteq\Omega(\varphi)$.
1. If $\Omega(\varphi)=X$, then $\Omega(\varphi_t)=X$.
:::

:::{prf:proof}
(1) The iterates of $\varphi_t$ form a flow of $\mathbb{N}$ with the time maps $\varphi_{nt}$. By
{prf:ref}`prop-non-wandering-points-of-a-flow`(4) for this flow, for every $x\in\Omega(\varphi_t)$, every neighbourhood $U$ of $x$, and
every $m\in\mathbb{N}$ there is $n\geq m$ with $\varphi_{nt}(U)\cap U\neq\emptyset$. So $x\in\Omega(\varphi)$.

(2) Let $U\subseteq X$ be a nonempty open set, and let $v\in U$. Since $\varphi$ is continuous at the point $(0,v)$, there are
$\varepsilon>0$ and an open neighbourhood $V\subseteq U$ of $v$ with $\varphi_r(V)\subseteq U$ for $0\leq r\leq\varepsilon$. Let $q\geq1$ be
an integer with $\frac tq\leq\varepsilon$.

We show by induction on $r\in\mathbb{N}$ that there are times $0=s_0<\dots<s_r$ with $s_{i+1}-s_i\geq t$ for $i<r$ and a nonempty open set
$V_r\subseteq V$ with $\varphi_{s_i}(V_r)\subseteq V$ for $i\leq r$. For $r=0$ we take $V_0=V$. If the times $s_i$ and the set $V_r$ are
given, then there is $u\geq t$ such that $V_{r+1}=V_r\cap\varphi_u^{-1}(V_r)$ is not empty, since the points of $V_r$ are non-wandering for
$\varphi$. The times $0<u+s_0<u+s_1<\dots<u+s_r$ and the set $V_{r+1}$ have the required properties for $r+1$. We take the times for $r=q$
and a point $z\in V_q$.

The interval $[0,1)$ is the union of the $q$ intervals $[\frac{k-1}q,\frac kq)$ with $1\leq k\leq q$. So there are $i<j$ such that the
fractional parts of $\frac{s_i}t$ and $\frac{s_j}t$ lie in the same interval. Hence $s_j-s_i=nt+\delta$ with $n\in\mathbb{Z}$ and
$|\delta|<\frac tq\leq\varepsilon$. From $s_j-s_i\geq t$ and $|\delta|<t$ we get $n\geq1$. The point $w=\varphi_{s_i}(z)$ lies in $V$, and
so does $\varphi_{nt+\delta}(w)=\varphi_{s_j}(z)$. If $\delta\geq0$, then $w'=\varphi_\delta(w)$ lies in $U$, and
$\varphi_{nt}(w')=\varphi_{nt+\delta}(w)\in V\subseteq U$. If $\delta<0$, then $w\in U$, and
$\varphi_{nt}(w)=\varphi_{-\delta}(\varphi_{nt+\delta}(w))\in\varphi_{-\delta}(V)\subseteq U$. In both cases a point of $U$ returns to $U$
under $\varphi_{nt}=(\varphi_t)^n$. Since $U$ was arbitrary, $\Omega(\varphi_t)=X$.
:::

In (1) the hypothesis that $X$ is a Hausdorff space cannot be omitted ({prf:ref}`ex-non-wandering-points`(7)).

(sec-non-wandering-points-examples)=
## Examples

:::{prf:example} Non-wandering sets
:label: ex-non-wandering-points

1. The translation $x\mapsto x+1$ of $\mathbb{R}$ has no non-wandering point.
1. Let $Y$ be a topological space. The map $f(u,y)=(u,y^2)$ of $Y\times[0,1]$ into itself has the non-wandering set
   $\Omega(f)=Y\times\{0,1\}$. For a circle $Y$ the space is a closed cylinder, and $\Omega(f)$ consists of its two boundary circles.
1. For a set $D$ of positive integers let $X_D$ be the set of the sequences $x\in\{0,1\}^{\mathbb{Z}}$ such that $x_i=1$ for at most two
   integers $i$ and such that $j-i\in D$ if $i<j$ are two integers with $x_i=x_j=1$. This set is a two-sided subshift
   ({prf:ref}`def-subshift-over-monoid`). It is a compact metrizable space, and the shift $\sigma$, for which $\sigma(x)_i=x_{i+1}$, is a
   homeomorphism of $X_D$ onto itself. Let $o\in X_D$ be the sequence with $o_i=0$ for all $i$, and let $e\in X_D$ be the sequence with
   $e_0=1$ and $e_i=0$ for $i\neq0$. Let $k\geq1$. If $D$ contains infinitely many multiples of $k$, then
   $\Omega(\sigma^k)=\{o\}\cup\{\sigma^n(e):n\in\mathbb{Z}\}$. Otherwise $\Omega(\sigma^k)=\{o\}$. If $D$ is the set of the odd positive
   integers, then $\Omega(\sigma^2)=\{o\}\neq\Omega(\sigma)$. If $D$ is the set of all positive integers, then the restriction of $\sigma$
   to $\Omega(\sigma)$ has the non-wandering set $\{o\}$. So $\{o\}$ is the Birkhoff centre of $\sigma$, and its depth is $2$. For this set
   $D$ there are also a compact metrizable space $Y$, a homeomorphism $g$ of $Y$ onto itself, and a continuous surjective map
   $\pi\colon Y\to X_D$ with $\pi\circ g=\sigma\circ\pi$ and $\pi(\Omega(g))=\{o\}\neq\Omega(\sigma)$.
1. Let $Z$ be the set of the sequences $z\in\{0,1\}^{\mathbb{N}}$ such that $z_i=1$ for at most two $i\in\mathbb{N}$ and such that $z_0=1$
   if there are two. This set is a one-sided subshift. It is a compact metrizable space, and the shift, for which $\tau(z)_i=z_{i+1}$, is a
   continuous map $\tau$ of $Z$ into itself. The sequence $(1,0,0,\dots)$ is a non-wandering point of $\tau$, but it is not the image of a
   non-wandering point.
1. Let $X=\{x,y,p\}$ be the space with the open sets $\emptyset$, $\{y\}$, $\{x,y\}$, and $X$, and let $f(y)=x$ and $f(x)=f(p)=p$. The map
   $f$ is continuous, and $x$ is a non-wandering point of $f$, but not a non-wandering point of the flow of $\mathbb{N}$ that consists of
   the iterates of $f$.
1. Let $E$ be the subspace of $\{0,1\}^{\mathbb{Z}}$ that consists of the sequences $x$ with $x_i=1$ for only finitely many
   $i\in\mathbb{Z}$. This is a countable metrizable space, and the shift $\sigma$ is a homeomorphism of $E$ onto itself. For all nonempty
   open sets $U,V\subseteq E$ we have $\sigma^n(U)\cap V\neq\emptyset$ for all large $n\in\mathbb{N}$. So all points of $E$ are
   non-wandering for $\sigma$, and $E$ is the Birkhoff centre. But the constant sequence $0$ is the only recurrent point.
1. Let $X=\{0,1\}\times\mathbb{R}$. A set $W\subseteq X$ is open if $\{s\in\mathbb{R}:(0,s)\in W\}$ is open in $\mathbb{R}$ and if for every
   $(1,s)\in W$ there is $\varepsilon>0$ such that $W$ contains the points $(1,s')$, $(0,s')$, and $(0,s'+1)$ for all $s'\in\mathbb{R}$ with
   $|s'-s|<\varepsilon$. This defines a topology on $X$, and $\varphi_t(i,s)=(i,s+t)$ is a flow $\varphi$ of $\mathbb{R}$ on $X$. The point
   $(1,0)$ is non-wandering for the time map $\varphi_1$, but not for the flow $\varphi$.
:::

:::{prf:proof}
(1) If $U$ is an open interval of length $1$, then $U+n$ does not meet $U$ for $n\geq1$.

(2) The points of $Y\times\{0,1\}$ are fixed. Let $u\in Y$ and $0<y<1$. Since $y^2<y$, there is $b$ with $y<b\leq1$ and $b^2<y$, and then
there is $a$ with $b^2<a<y$. Let $U=Y\times(a,b)$. The $n$th iterate of $f$ maps a point $(u',y')\in U$ to $(u',y'^{2^n})$, and
$y'^{2^n}\leq y'^2<b^2<a$ for $n\geq1$. So no point of $U$ returns to $U$, and $(u,y)$ is wandering.

(3) The set $X_D$ consists of the sequences in which no pattern of the following two kinds occurs: the patterns with a support $\{0,n\}$ and
the constant value $1$, where $n\geq1$ and $n\notin D$, and the patterns with a support $\{0,m,n\}$ and the constant value $1$, where
$1\leq m<n$. So it is a subshift by {prf:ref}`prop-forbidden-patterns-define-subshifts`. It is compact and metrizable by
{prf:ref}`prop-topology-of-subshifts`, because the discrete space $\{0,1\}$ is compact and Polish. The shift maps $\sigma=\sigma_1$ and
$\sigma_{-1}$ are continuous and inverse to each other ({prf:ref}`prop-shift-maps`(2) and {prf:ref}`prop-powers-of-shift-maps`(2)), and they
map $X_D$ into itself. Hence $\sigma$ is a homeomorphism of $X_D$ onto itself.

The point $o$ is fixed. Let $x\in X_D$ be a sequence with $x_i=x_j=1$ for two integers $i<j$. The set $\{x'\in X_D:x'_i=x'_j=1\}$ is open,
and $x$ is its only point. For $n\geq1$ the sequence $\sigma^n(x)$ has the value $1$ at $i-n$ and $j-n$, and so $\sigma^n(x)\neq x$. Hence
$x$ is wandering for all maps $\sigma^k$. For $m\in\mathbb{N}$ let $U_m$ be the set of the $x\in X_D$ with $x_i=e_i$ for $|i|\leq m$. These
sets form a fundamental system of neighbourhoods of $e$. Let $n\geq1$. If $x\in U_m$ and $\sigma^n(x)\in U_m$, then $x_0=x_n=1$, and so
$n>m$ and $n\in D$. Conversely let $n\in D$ with $n>m$. The sequence $x$ with $x_0=x_n=1$ and $x_i=0$ for all other $i$ belongs to $U_m$,
and $\sigma^n(x)$ has the value $1$ exactly at $-n$ and $0$ and belongs to $U_m$ as well. So $e\in\Omega(\sigma^k)$ if and only if for every
$m$ there is a multiple of $k$ in $D$ that is greater than $m$. By {prf:ref}`prop-non-wandering-points-under-semiconjugacies`(3), applied to
the homeomorphism $\pi=\sigma^n$, which commutes with $\sigma^k$, the same condition decides whether $\sigma^n(e)\in\Omega(\sigma^k)$. This
determines $\Omega(\sigma^k)$.

If $D$ is the set of the odd numbers, then it contains no multiple of $2$. Let $D=\{1,2,\dots\}$. In the subspace $\Omega(\sigma)$ the set
$\{\sigma^n(e)\}$ is open for every $n\in\mathbb{Z}$, since $\sigma^n(e)$ is the only point of $\Omega(\sigma)$ with the value $1$ at $-n$.
Its images under the iterates $\sigma^m$ with $m\geq1$ are different from it. So these points are wandering for the restriction of $\sigma$
to $\Omega(\sigma)$, and $o$ is a fixed point. Let $Y$ be the set of the sequences $y\in\{0,1,2\}^{\mathbb{Z}}$ that have the value $1$ at
most once and the value $2$ at most once, let $g$ be the shift of $Y$, and let $\pi(y)$ be the sequence that arises from $y$ if the value
$2$ is replaced by $1$. As before $Y$ is a subshift, because it is given by the forbidden patterns with a support $\{0,n\}$, $n\geq1$, and
the constant value $1$ or $2$. So it is compact and metrizable, and $g$ is a homeomorphism. The map $\pi$ is continuous
({prf:ref}`prop-product-continuity`) and surjective, and it commutes with the shifts. If $y\in Y$ is not the constant sequence $0$, then
$y_i=a\neq0$ for some $i$. For $y'\in Y$ with $y'_i=a$ and $n\geq1$ we have $g^n(y')_i=y'_{i+n}\neq a$. So $y$ is wandering, and $\Omega(g)$
consists of the constant sequence $0$, which is fixed and has the image $o$ under $\pi$.

(4) If a sequence violates one of the conditions, then so does every sequence that has the same values at a suitable finite set of places.
So $Z$ is closed. If $z\in Z$ has the value $1$ twice, then one of the two places is $0$, and so $\tau(z)$ has the value $1$ only once.
Hence $\tau(Z)\subseteq Z$, and $Z$ is a subshift by {prf:ref}`prop-invariant-sets-of-configurations`(2). As in (3) it is compact and
metrizable, and $\tau$ is continuous. Let $e=(1,0,0,\dots)$ and $m\in\mathbb{N}$. For $n>m$ the sequence $z$ with the value $1$ at the
places $0$ and $n$ agrees with $e$ at the places $0,\dots,m$, and $\tau^n(z)=e$. So $e\in\Omega(\tau)$. Let $\tau(z)=e$. Then $z_1=1$ and
$z_i=0$ for $i\geq2$. The set of the $z'\in Z$ with $z'_0=z_0$ and $z'_1=1$ is open. If $z_0=1$, then its elements have the value $1$ at the
places $0$ and $1$ and nowhere else. If $z_0=0$, then they have this value at most once, and so only at the place $1$. In both cases $z$ is
the only element of this set. Moreover $\tau^n(z)\neq z$ for $n\geq1$, since $\tau^n(z)_1=z_{n+1}=0$. So $z$ is wandering.

(5) The preimages of $\{y\}$ and of $\{x,y\}$ are $\emptyset$ and $\{y\}$, and so $f$ is continuous. Every neighbourhood of $x$ contains
$U=\{x,y\}$. We have $f(U)=\{x,p\}$ and $f^n(U)=\{p\}$ for $n\geq2$. So $f^n(U)$ meets $U$ for $n=1$, but not for $n\geq2$.

(6) The space $E$ is metrizable by {prf:ref}`prop-metrizable-permanence`(1) and (2). As in (3) the shift is a homeomorphism of
$\{0,1\}^{\mathbb{Z}}$ onto itself, and it maps $E$ onto $E$. Let $U$ and $V$ be nonempty open subsets of $E$, and let $u\in U$ and
$v\in V$. There is $l\in\mathbb{N}$ such that $U$ contains all points of $E$ that agree with $u$ at the places $i$ with $|i|\leq l$ and $V$
contains all points of $E$ that agree with $v$ at these places. Let $n>2l$. The sequence $x$ with $x_i=u_i$ and $x_{n+i}=v_i$ for
$|i|\leq l$ and with the value $0$ at all other places belongs to $E$. So $x\in U$ and $\sigma^n(x)\in V$. For $U=V$ this shows that all
points of $E$ are non-wandering, and so $\Omega_\alpha(\sigma)=E$ for all ordinals $\alpha$. Let $x\in E$ with $x_i=1$ for some $i$. For all
large $n$ we have $\sigma^n(x)_i=x_{i+n}=0$, and so $\sigma^n(x)$ does not belong to the neighbourhood $\{y\in E:y_i=1\}$ of $x$. Hence $x$
is not recurrent.

(7) Unions and finite intersections of open sets are open. For $s\in\mathbb{R}$ and $\varepsilon>0$ let $W_{s,\varepsilon}$ be the set of
the points $(1,s')$, $(0,s')$, and $(0,s'+1)$ with $|s'-s|<\varepsilon$. These sets are open, and they form a fundamental system of
neighbourhoods of $(1,s)$. If $|t'-t|<\frac\varepsilon2$, then $\varphi_{t'}(W_{s,\varepsilon/2})\subseteq W_{s+t,\varepsilon}$. So the map
$(t,x)\mapsto\varphi_t(x)$ is continuous at the points $(t,(1,s))$. It is continuous at the points $(t,(0,s))$, because
$\{0\}\times\mathbb{R}$ is an open subspace with the usual topology of $\mathbb{R}$. Every neighbourhood of $(1,0)$ contains the points
$(0,0)$ and $(0,1)=\varphi_1(0,0)$, and so $(1,0)$ is non-wandering for $\varphi_1$. Let $U=W_{0,\varepsilon}$ with $\varepsilon>0$, and let
$t>1+2\varepsilon$. The second coordinates of the points of $U$ lie between $-\varepsilon$ and $1+\varepsilon$, and so those of the points
of $\varphi_t(U)$ are greater than $1+\varepsilon$. Hence $\varphi_t(U)\cap U=\emptyset$, and so $(1,0)$ is not a non-wandering point of
$\varphi$.
:::

% history

Wandering and non-wandering points are defined in a paper of Birkhoff of 1926, for the flow of a system of differential equations with
analytic right-hand sides on a closed manifold. The paper first recalls that, if the system has an invariant integral with a finite total
value, then every small region overlaps its first position again, by the argument of Poincaré's recurrence theorem (p. 82 of
{cite}`Birkhoff1926`). For an arbitrary system it calls a point that is not a rest point wandering if a small neighbourhood never overlaps
its first position again, once it has left it (Section 2, pp. 82–83 of {cite}`Birkhoff1926`). The paper shows that the wandering points form
an open set (p. 83 of {cite}`Birkhoff1926`) and that every wandering point tends to the set of the non-wandering points in both directions
of time. The proof covers the complement of a neighbourhood of this set by finitely many sets that never return, as in
{prf:ref}`thm-visits-far-from-the-non-wandering-set` (p. 84 of {cite}`Birkhoff1926`). It follows that the total time that a wandering point
spends outside the neighbourhood is bounded by a number that does not depend on the point (Section 3, p. 85 of {cite}`Birkhoff1926`). The
paper then repeats the passage to the non-wandering points along the ordinals. This process ends after countably many steps with a set of
motions that it calls central (Section 4, pp. 86–88 of {cite}`Birkhoff1926`). The first four sections of the seventh chapter of Birkhoff's
book of 1927 are taken from this paper, as a footnote there says (Chapter VII, §§ 1–4, pp. 189–197 of {cite}`Birkhoff1927`).

In 1928 Birkhoff and Smith transferred the theory to homeomorphisms of a closed orientable surface that preserve the orientation (p. 346 of
{cite}`BirkhoffSmith1928`). They show that the limit points of all orbits are non-wandering, and that at most $k$ points of a two-sided
orbit of wandering points lie outside a given neighbourhood of the non-wandering set, where $k$ depends only on the neighbourhood (§ 2 and
Theorem 1, p. 351 of {cite}`BirkhoffSmith1928`). The centre is the largest closed invariant set all of whose points are non-wandering for
the restriction of the map to this set (§ 2, p. 353 of {cite}`BirkhoffSmith1928`). They prove that it is the closure of the set of the
points that return infinitely often to each of their neighbourhoods in both directions of time (Theorem 2, pp. 353–355 of
{cite}`BirkhoffSmith1928`). This is the statement of {prf:ref}`thm-birkhoff-centre`(4) for these maps, with recurrence in both directions.

In 1939 Hilmy considered flows of the real line on a complete separable metric space with a measure that is positive on nonempty open sets
(p. 149 of {cite}`Hilmy1939`). If every nonempty open set meets its images at arbitrarily late times, then all points outside a set of the
first category return arbitrarily near to their initial position at arbitrarily late times, in both directions of time (Theorem IV, p. 158
of {cite}`Hilmy1939`). This is a part of {prf:ref}`thm-recurrent-points-are-comeagre` for these flows. Hilmy presents it as a sharper form
of a theorem of Birkhoff, in which the recurrent points are dense, and as the dual of Poincaré's recurrence theorem, with sets of the first
category in the place of sets of measure zero (pp. 149, 157, and 158 of {cite}`Hilmy1939`).

In 1945 Erdős and Stone proved that a point of a topological space that is recurrent for a continuous map $f$ is recurrent for every iterate
$f^k$ with $k\geq1$ (Theorem I, p. 126 of {cite}`ErdosStone1945`). The proof adds $k$ return times that are congruent to each other modulo
$k$. Gottschalk's note of 1946 has the corresponding result for non-wandering points, which is
{prf:ref}`thm-iterates-of-maps-without-wandering-points` under a separation axiom for the space. A point is called non-wandering there if
every neighbourhood $U$ of it meets the images $f^n(U)$ for infinitely many $n$ (Theorem 1, p. 488 of {cite}`Gottschalk1946`). The book of
Gottschalk and Hedlund of 1955 treats these notions for actions of commutative topological groups that are generated by a compact
neighbourhood of the neutral element. A non-wandering point is called regionally recurrent there, and these points form a closed invariant
set (7.13, p. 66 of {cite}`GottschalkHedlund1955`). A recurrent point returns there in every direction of time, so for homeomorphisms and
flows of the real line both in the past and in the future (7.02, p. 64, and 7.25, p. 68 of {cite}`GottschalkHedlund1955`). If all points are
regionally recurrent and the space is metrizable, then the points that are recurrent in this sense form a residual $G_\delta$ set (7.15, p.
66 of {cite}`GottschalkHedlund1955`). The book deduces for complete metric spaces that all points are regionally recurrent if and only if
these recurrent points are dense, and that the centre is their closure (7.16 and 7.20, pp. 66–67 of {cite}`GottschalkHedlund1955`). It
credits the transfinite construction of the centre to Birkhoff, calls the statement on residual sets the topological analogue of Poincaré's
recurrence theorem, and refers for it to Hilmy (7.25, p. 68 of {cite}`GottschalkHedlund1955`). It also proves that all points are regionally
recurrent for the group $T$ if and only if they are so for a given closed subgroup $S$ with $T=SK$ for a compact set $K$ (7.21, p. 67 of
{cite}`GottschalkHedlund1955`). For homeomorphisms this gives {prf:ref}`thm-iterates-of-maps-without-wandering-points`, and for flows of the
real line it gives {prf:ref}`prop-non-wandering-points-of-time-maps`(2).

In 1967 Smale proposed to compare diffeomorphisms of a manifold up to topological conjugacy on their non-wandering sets, and credited the
non-wandering points to Birkhoff. The notation $\Omega(f)$ is used there (Section 1.1, p. 749 of {cite}`Smale1967`). For continuous maps of
a compact metric space Furstenberg's book of 1981 shows that the recurrent points contain a residual set if no nonempty open set is
wandering (Theorem 1.27 and its proof, p. 38 of {cite}`Furstenberg1981`). In the same year Coven and Nitecki proved that
$\Omega(f^n)=\Omega(f)$ for every odd $n\geq1$ if $f$ is a continuous map of a compact interval into itself. They recall that the two sets
can differ even for diffeomorphisms of surfaces (Main Theorem, p. 9 of {cite}`CovenNitecki1981`), and they give a differentiable map $f$ of
the interval with $\Omega(f^2)\neq\Omega(f)$ (Proposition 1.1, pp. 10–11 of {cite}`CovenNitecki1981`).

% formalisation-note

The formalisation links on this page point to Tau Ceti. The definition of the non-wandering set of a map, its closedness and invariance, the
periodic points, the behaviour under semiconjugacies, and the statement on strictly positive measures are in
`TauCeti/Dynamics/NonwanderingSet.lean`. The translation of the real line and the map of the cylinder in {prf:ref}`ex-non-wandering-points`
are in `TauCeti/Examples/Dynamics/NonwanderingSet.lean`. Both files are by the Tau Ceti contributors. The other statements of this page have
no links: neither Mathlib nor Tau Ceti has the statements on recurrent points and limit points, the iterates of a map, the bound for the
number of visits, the Birkhoff centre, or the non-wandering points of a flow.
