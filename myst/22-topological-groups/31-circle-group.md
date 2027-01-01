(sec-circle-group)=
# The group of real numbers modulo a period

Let $p>0$ be a real number. The quotient $\mathbb{T}_p=\mathbb{R}/p\mathbb{Z}$ is a compact group. As a topological space it is an interval of length $p$ with identified end points ({prf:ref}`thm-circle-topology`), and as a topological group it is isomorphic to the circle group $\mathbb{S}=\{z\in\mathbb{C}:|z|=1\}$ ({prf:ref}`thm-circle-isomorphism`). Continuous maps on $\mathbb{T}_p$ correspond to continuous $p$-periodic maps on $\mathbb{R}$ ({prf:ref}`prop-periodic-maps`).

The elements of finite order are the classes of the rational multiples of $p$ ({prf:ref}`prop-circle-torsion`). A subgroup of $\mathbb{T}_p$ is finite and cyclic, or it is dense ({prf:ref}`thm-circle-dense-subgroups`). In particular the multiples $a,2a,3a,\dots$ of a real number $a$ are dense modulo $p$ if and only if $\frac ap$ is irrational. That it suffices to take positive multiples follows from a general fact on powers in compact groups ({prf:ref}`prop-powers-compact-groups`).

The subgroups of $\mathbb{R}$ are treated on [](#sec-topology-of-the-line), quotients of topological groups on [](#sec-subgroups-quotients-products), and minimal actions on [](#sec-minimal). For $x\in\mathbb{R}$ let $\lfloor x\rfloor$ be the greatest integer $k\le x$. Compact spaces need not be Hausdorff.

:::{prf:definition} Real numbers modulo $p$
:label: def-circle-group

Let $p>0$ be a real number. The *group of real numbers modulo $p$* is the topological group $\mathbb{T}_p=\mathbb{R}/p\mathbb{Z}$ with the quotient topology. We write $\pi_p\colon\mathbb{R}\to\mathbb{T}_p$ for the canonical projection, and $\mathbb{T}$ for $\mathbb{T}_1=\mathbb{R}/\mathbb{Z}$.
:::

:::{prf:theorem} Topology of $\mathbb{T}_p$
:label: thm-circle-topology

Let $p>0$ and $a$ be real numbers.

1. The projection $\pi_p$ is an open quotient map and a local homeomorphism. Its restriction to $(a,a+p)$ is an open embedding with image $\mathbb{T}_p\setminus\{\pi_p(a)\}$.
1. The space $\mathbb{T}_p$ is compact, Hausdorff, and path-connected.
1. The restriction of $\pi_p$ to $[a,a+p)$ is a continuous bijection onto $\mathbb{T}_p$. Its inverse maps $\pi_p(x)$ to $x-\lfloor\frac{x-a}p\rfloor p$. The inverse is continuous at every point except $\pi_p(a)$, and it is not continuous at $\pi_p(a)$.
1. The restriction of $\pi_p$ to $[a,a+p]$ is a quotient map onto $\mathbb{T}_p$ that identifies the points $a$ and $a+p$ and no other points. So $\mathbb{T}_p$ is homeomorphic to the quotient space of $[a,a+p]$ in which the two end points are identified.

:::

:::{prf:proof}
For $x\in\mathbb{R}$ the number $x-\lfloor\frac{x-a}p\rfloor p$ belongs to $[a,a+p)$ and to the class of $x$. Two elements of $[a,a+p]$ with the same class differ by a multiple of $p$ of absolute value at most $p$, so they are equal or they are $a$ and $a+p$.

(1) The projection is continuous, open, and surjective by {prf:ref}`prop-quotient-groups`. It is injective on the open interval $(a,a+p)$, so its restriction to this interval is an open embedding. The image is $\mathbb{T}_p\setminus\{\pi_p(a)\}$ by the preceding remarks. Every real number belongs to such an interval, so $\pi_p$ is a local homeomorphism by {prf:ref}`prop-local-homeomorphisms`(1).

(2) The group $p\mathbb{Z}$ is closed in $\mathbb{R}$, because it is the image of the closed set $\mathbb{Z}$ under the homeomorphism $x\mapsto px$ ({prf:ref}`prop-integers-in-line`(1)). So $\mathbb{T}_p$ is a Hausdorff space by {prf:ref}`prop-quotient-groups`. It is the image of the compact and path-connected interval $[a,a+p]$ under a continuous map.

(3) The map is a bijection with the given inverse. The inverse is continuous at the points different from $\pi_p(a)$ by (1). The points $\pi_p(a+p-\frac1n)$ converge to $\pi_p(a+p)=\pi_p(a)$. For large $n$ the inverse maps them to $a+p-\frac1n$, and these numbers do not converge to $a$.

(4) A continuous surjection of a compact space onto a Hausdorff space is a quotient map by {prf:ref}`thm-compact-to-hausdorff`(2).
:::

:::{prf:proposition} Invariant metric
:label: prop-circle-metric

Let $p>0$. For $x,y\in\mathbb{R}$ put
$$
d_p(\pi_p(x),\pi_p(y))=\min_{k\in\mathbb{Z}}|x-y-kp|.
$$

1. This defines a metric $d_p$ on $\mathbb{T}_p$ that induces the topology of $\mathbb{T}_p$. It is invariant under translations, that is, $d_p(u+w,v+w)=d_p(u,v)$ for all $u,v,w\in\mathbb{T}_p$.
1. We have $d_p(\pi_p(x),\pi_p(y))\le|x-y|$ for all $x,y\in\mathbb{R}$, and equality holds if and only if $|x-y|\le\frac p2$.
1. We have $d_p(u,v)\le\frac p2$ for all $u,v\in\mathbb{T}_p$, and $d_p(\pi_p(0),\pi_p(\frac p2))=\frac p2$. So the diameter of $\mathbb{T}_p$ is $\frac p2$, and $B[u,\frac p2]=\mathbb{T}_p$ for every $u\in\mathbb{T}_p$.

:::

:::{prf:proof}
(1) For $x\in\mathbb{R}$ let $\|x\|=\min_{k\in\mathbb{Z}}|x-kp|$. The minimum exists, because only finitely many numbers $kp$ lie in a bounded interval. It depends only on the class of $x$, and it is $0$ if and only if $x\in p\mathbb{Z}$. Moreover $\|-x\|=\|x\|$. If $\|x\|=|x-kp|$ and $\|y\|=|y-lp|$, then $\|x+y\|\le|x+y-(k+l)p|\le\|x\|+\|y\|$. So $d_p$ is an invariant metric. The ball $B(\pi_p(x),r)$ is the set $\pi_p((x-r,x+r))$. Since $\pi_p$ is continuous and open by {prf:ref}`thm-circle-topology`(1), these sets with $r>0$ form a fundamental system of neighbourhoods of $\pi_p(x)$ in $\mathbb{T}_p$.

(2) The inequality is clear. Let $t=|x-y|$. If $t\le\frac p2$, then $|t-kp|\ge|k|p-t\ge p-\frac p2\ge t$ for $k\ne0$. If $t>\frac p2$, then $|t-p|<t$.

(3) For $x\in\mathbb{R}$ there is an integer $k$ with $|\frac xp-k|\le\frac12$, so $\|x\|\le\frac p2$. The second claim is a case of (2).
:::

So $\mathbb{T}_p$ is a compact metrizable group.

:::{prf:proposition} Periodic maps
:label: prop-periodic-maps

Let $p>0$, and let $Y$ be a topological space. A map $g\colon\mathbb{R}\to Y$ is called *$p$-periodic* if $g(x+p)=g(x)$ for all $x\in\mathbb{R}$.

1. The assignment $f\mapsto f\circ\pi_p$ is a bijection from the set of the maps $\mathbb{T}_p\to Y$ onto the set of the $p$-periodic maps $\mathbb{R}\to Y$. The map $f$ is continuous if and only if $f\circ\pi_p$ is continuous.
1. Let $a\in\mathbb{R}$. Every continuous map $h\colon[a,a+p]\to Y$ with $h(a)=h(a+p)$ is the restriction of exactly one $p$-periodic map $\mathbb{R}\to Y$, and this map is continuous.
1. Let $g\colon\mathbb{R}\to Y$ be continuous and $p$-periodic. Then $g(\mathbb{R})$ is compact. If $Y$ is a metric space, then $g$ is bounded and uniformly continuous.

:::

:::{prf:proof}
(1) A $p$-periodic map is constant on the classes modulo $p\mathbb{Z}$. The second claim holds because $\pi_p$ is a quotient map ({prf:ref}`prop-quotient-maps`).

(2) By {prf:ref}`thm-circle-topology`(4) there is exactly one map $f\colon\mathbb{T}_p\to Y$ with $f(\pi_p(x))=h(x)$ for $x\in[a,a+p]$, and it is continuous. Now apply (1).

(3) Let $g=f\circ\pi_p$ with a continuous map $f$. The set $g(\mathbb{R})=f(\mathbb{T}_p)$ is compact, because $\mathbb{T}_p$ is compact. Let $Y$ be a metric space. Compact sets are bounded. The map $f$ is uniformly continuous for the metric $d_p$ by {prf:ref}`thm-heine-cantor`(1), and $\pi_p$ is uniformly continuous by {prf:ref}`prop-circle-metric`(2). So $g$ is uniformly continuous.
:::

A continuous map of the real line to a $T_1$ space that is periodic and not constant has a least positive period
({prf:ref}`cor-least-period-of-a-continuous-function`).

:::{prf:theorem} Isomorphism with the circle group
:label: thm-circle-isomorphism

Let $p>0$ and $q>0$ be real numbers.

1. The map $\mathbb{T}_p\to\mathbb{S}$, $\pi_p(x)\mapsto e^{2\pi ix/p}$ is an isomorphism of topological groups.
1. The map $\mathbb{T}_p\to\mathbb{T}_q$, $\pi_p(x)\mapsto\pi_q(\frac qp x)$ is an isomorphism of topological groups.

:::

:::{prf:proof}
(1) The map $x\mapsto e^{2\pi ix/p}$ from $\mathbb{R}$ to $\mathbb{S}$ is a continuous surjective homomorphism with kernel $p\mathbb{Z}$. So it induces a bijective homomorphism $\mathbb{T}_p\to\mathbb{S}$, which is continuous by {prf:ref}`prop-periodic-maps`(1). Since $\mathbb{T}_p$ is compact and $\mathbb{S}$ is a Hausdorff space, it is a homeomorphism by {prf:ref}`thm-compact-to-hausdorff`(2).

(2) This is the composite of the isomorphism $\mathbb{T}_p\to\mathbb{S}$ of (1) and the inverse of the isomorphism $\mathbb{T}_q\to\mathbb{S}$.
:::

:::{prf:proposition} Elements of finite order
:label: prop-circle-torsion

Let $p>0$ and $x$ be real numbers, and let $n\ge1$ be an integer.

1. The element $\pi_p(x)$ has finite order if and only if $\frac xp$ is rational. If $\frac xp=\frac mn$ with coprime integers $m$ and $n\ge1$, the order is $n$.
1. The elements $u\in\mathbb{T}_p$ with $nu=0$ are the $n$ elements $\pi_p(\frac{kp}n)$ with $0\le k<n$. They form a cyclic group, generated by $\pi_p(\frac pn)$. The map $k+n\mathbb{Z}\mapsto\pi_p(\frac{kp}n)$ is an isomorphism of $\mathbb{Z}/n\mathbb{Z}$ onto this group. The number of elements of order $n$ in $\mathbb{T}_p$ is the number $\varphi(n)$ of the integers $k$ with $0\le k<n$ that are coprime to $n$.
1. If $u\in\mathbb{T}_p$ has finite order $n\ge2$, then $d_p(u,0)=\frac{kp}n$ for an integer $k$ that is coprime to $n$ and satisfies $1\le k\le\frac n2$. In particular $d_p(u,0)\ge\frac pn$.

:::

:::{prf:proof}
(1) We have $n\pi_p(x)=0$ if and only if $nx=mp$ for some $m\in\mathbb{Z}$, that is, if and only if $\frac xp\in\frac1n\mathbb{Z}$. This proves the first claim. If $\frac xp=\frac mn$ with coprime $m$ and $n$, then $l\frac mn$ is an integer if and only if $n$ divides $l$.

(2) By the proof of (1) the elements with $nu=0$ are the classes of the numbers $\frac{kp}n$ with $k\in\mathbb{Z}$. Two such numbers with $k$ and $l$ have the same class if and only if $n$ divides $k-l$. The last claim follows from (1), because $\frac kn$ has the denominator $n$ in lowest terms if and only if $k$ is coprime to $n$.

(3) By (1) and (2) we have $u=\pi_p(\frac{lp}n)$ with an integer $l$ coprime to $n$. So $d_p(u,0)=\min_{j\in\mathbb{Z}}|l-jn|\frac pn$. The number $k=\min_j|l-jn|$ is coprime to $n$, and $k\le\frac n2$ by {prf:ref}`prop-circle-metric`(3). Since $n\ge2$, the number $l$ is not divisible by $n$, so $k\ge1$.
:::

:::{prf:proposition} Powers in compact groups
:label: prop-powers-compact-groups

Let $G$ be a compact topological group.

1. Let $g\in G$. The cluster points of the sequence $(g^n)_{n\in\mathbb{N}}$ are the elements of the closure of the subgroup $\{g^m:m\in\mathbb{Z}\}$. So for every $h$ in this closure, every neighbourhood $U$ of $h$, and every $N\in\mathbb{N}$ there is $n\ge N$ with $g^n\in U$. In particular $\{g^n:n\ge1\}$ is dense in $G$ if and only if $\{g^m:m\in\mathbb{Z}\}$ is dense in $G$.
1. Let $S\subseteq G$ be a set. The subgroup generated by $S$ and the set of all finite products of elements of $S$, including the empty product $e$, have the same closure. So the closure of every nonempty subset of $G$ that is closed under multiplication is a subgroup.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-compact-cluster-points`(1) the sequence has a cluster point $y\in G$. Let $m\in\mathbb{Z}$, let $U$ be a neighbourhood of $g^m$, and let $N\in\mathbb{N}$. The map $(b,c)\mapsto g^mbc^{-1}$ from $G\times G$ to $G$ is continuous and maps $(y,y)$ to $g^m$. So there is a neighbourhood $V$ of $y$ with $g^mbc^{-1}\in U$ for all $b,c\in V$. Choose $k\in\mathbb{N}$ with $g^k\in V$, and then $l\ge k+N+|m|$ with $g^l\in V$. For $n=m+l-k$ we have $n\ge N$ and $g^n=g^mg^lg^{-k}\in U$. So $g^m$ is a cluster point of the sequence. The set of the cluster points is closed by {prf:ref}`prop-cluster-points`(5), so it contains the closure of $\{g^m:m\in\mathbb{Z}\}$. The converse inclusion is clear, and the other claims follow.

(2) Let $M$ be the set of these finite products. Since multiplication is continuous, $\overline{M}$ is closed under multiplication. For $g\in S$ we have $g^{-1}\in\overline{M}$ by (1). So $\overline{M}$ contains the subgroup $H$ generated by $S$, and $\overline{M}=\overline{H}$. Let $S$ be nonempty and closed under multiplication. Then $M=S\cup\{e\}$, and $e\in\overline{S}$ by (1). So $\overline{S}=\overline{M}=\overline{H}$ is a subgroup by {prf:ref}`prop-closures-in-groups`.
:::

:::{prf:theorem} Subgroups and dense orbits
:label: thm-circle-dense-subgroups

Let $p>0$ and $a$ be real numbers, and let $u=\pi_p(a)$.

1. A subgroup of $\mathbb{T}_p$ is dense if and only if it is infinite. The finite subgroups are cyclic, and for every $n\ge1$ the only subgroup with $n$ elements is the one generated by $\pi_p(\frac pn)$. So every closed subgroup of $\mathbb{T}_p$ other than $\mathbb{T}_p$ is finite and cyclic.
1. The following are equivalent:
   - (a) $\frac ap$ is irrational;
   - (b) $u$ has infinite order;
   - (c) $\{mu:m\in\mathbb{Z}\}$ is dense in $\mathbb{T}_p$;
   - (d) $\{nu:n\ge1\}$ is dense in $\mathbb{T}_p$;
   - (e) the action of the additive monoid $\mathbb{N}$ on $\mathbb{T}_p$ with $n\cdot v=v+nu$ is minimal.
1. If $\frac ap$ is irrational, $v\in\mathbb{T}_p$, and $W\subseteq\mathbb{T}_p$ is a nonempty open set, then $v+nu\in W$ for infinitely many $n\ge1$.

:::

:::{prf:proof}
(1) Let $H$ be a subgroup of $\mathbb{T}_p$ and $H'=\pi_p^{-1}(H)$. This is a subgroup of $\mathbb{R}$ that contains $p$. By {prf:ref}`thm-archimedean-subgroups`(1) it is dense or cyclic. If $H'$ is dense in $\mathbb{R}$, then $H=\pi_p(H')$ is dense in $\mathbb{T}_p$, because $\pi_p$ is continuous and surjective. A dense subgroup is infinite, because finite subsets of the infinite Hausdorff space $\mathbb{T}_p$ are closed. If $H'$ is cyclic, then $H'=c\mathbb{Z}$ with $c>0$, and $p=nc$ for an integer $n\ge1$. So $H$ is generated by $\pi_p(\frac pn)$, and it has $n$ elements by {prf:ref}`prop-circle-torsion`(1). This proves all claims.

(2) By {prf:ref}`prop-circle-torsion`(1) the conditions (a) and (b) are equivalent. By (1) the conditions (b) and (c) are equivalent. By {prf:ref}`prop-powers-compact-groups`(1) the conditions (c) and (d) are equivalent. The orbit of $v$ in (e) is $v+\{nu:n\ge0\}$. Translations are homeomorphisms, so (d) implies (e). If (e) holds, then $\{nu:n\ge0\}$ is dense, and this implies (c).

(3) The set $W-v$ is open and not empty. By (2) and {prf:ref}`prop-powers-compact-groups`(1) every element of $\mathbb{T}_p$ is a cluster point of the sequence $(nu)_{n\in\mathbb{N}}$, so $nu\in W-v$ for infinitely many $n$.
:::

:::{prf:proposition} Removal of points
:label: prop-circle-cut-points

Let $p>0$, and let $u$ and $v$ be different points of $\mathbb{T}_p$.

1. The subspace $\mathbb{T}_p\setminus\{u\}$ is homeomorphic to $\mathbb{R}$. So it is path-connected.
1. The subspace $\mathbb{T}_p\setminus\{u,v\}$ is not connected. It is the union of two disjoint open subsets that are homeomorphic to $\mathbb{R}$.
1. The space $\mathbb{T}_p$ is not homeomorphic to a subspace of $\mathbb{R}$.

:::

:::{prf:proof}
Let $u=\pi_p(a)$. By {prf:ref}`thm-circle-topology` there is $b\in(a,a+p)$ with $v=\pi_p(b)$, and $\pi_p$ restricts to a homeomorphism of $(a,a+p)$ onto the open set $\mathbb{T}_p\setminus\{u\}$. Every nonempty open interval is homeomorphic to $\mathbb{R}$. This proves (1), and (2) follows, because $(a,a+p)\setminus\{b\}$ is the union of $(a,b)$ and $(b,a+p)$.

(3) Suppose that $\mathbb{T}_p$ is homeomorphic to a set $S\subseteq\mathbb{R}$. Then $S$ is compact, connected, and infinite, so $S=[c,d]$ with $c<d$ by {prf:ref}`thm-connected-subsets-line`. The set $S\setminus\{c,d\}=(c,d)$ is connected, in contradiction to (2).
:::

:::{prf:example}
:label: ex-circle-group

1. The map $\mathbb{T}\to[0,1)$ that assigns to the class of $x$ the fractional part $x-\lfloor x\rfloor$ is continuous at every point except the class of the integers ({prf:ref}`thm-circle-topology`(3)).
1. If $\theta$ is irrational, the numbers $\cos(2\pi n\theta)$ with $n\ge1$ are dense in $[-1,1]$. The numbers $e^{2\pi in\theta}$ with $n\ge1$ are dense in $\mathbb{S}$ by {prf:ref}`thm-circle-dense-subgroups`(2) and {prf:ref}`thm-circle-isomorphism`(1), and the real part is a continuous map of $\mathbb{S}$ onto $[-1,1]$.
1. For every integer $N\ge1$ there are infinitely many $n\ge1$ such that the decimal expansion of $2^n$ begins with the digits of $N$. The number $\theta=\log_{10}2$ is irrational, because $10^k=2^l$ with integers $k,l\ge1$ is impossible: $5$ does not divide $2^l$. The image $W$ of the interval $(\log_{10}N,\log_{10}(N+1))$ in $\mathbb{T}$ is open and not empty. By {prf:ref}`thm-circle-dense-subgroups`(3) there are infinitely many $n$ such that the class of $n\theta$ is in $W$. For such $n$ there is $k\in\mathbb{Z}$ with $N\cdot10^k<2^n<(N+1)\cdot10^k$. If $2^n>N+1$, then $k\ge1$, so the first digits of $2^n$ are those of $N$.
1. The elements of finite order form a dense subgroup of $\mathbb{T}_p$ by {prf:ref}`prop-circle-torsion`(2) and {prf:ref}`thm-circle-dense-subgroups`(1). The only continuous homomorphism $\mathbb{T}_p\to\mathbb{R}$ is $0$, because its image is a bounded subgroup of $\mathbb{R}$.

:::

% history

The group of real numbers modulo $a$ is defined in Chapter V, §1, no. 2, Definition 1 of
{cite}`Bourbaki1989b`, where $\mathbb{R}/\mathbb{Z}$ is called the one-dimensional torus. The
isomorphism of the groups for different $a$ is Chapter V, §1, no. 2, Proposition 3 of
{cite}`Bourbaki1989b`, and the description by an interval with identified end points, together
with the discontinuity of the inverse map on the half-open interval, is Chapter V, §1, no. 2,
Proposition 4 and Remark of {cite}`Bourbaki1989b`. The isomorphism with the group of the complex
numbers of absolute value $1$ is Chapter VIII, §2, no. 1, Theorem 1 of {cite}`Bourbaki1989b`. It
is derived there from a topological characterisation of $\mathbb{R}/\mathbb{Z}$, before the
exponential function is available.

For two real numbers $a$ and $a'$ with irrational ratio, it is shown in §1 of
{cite}`Kronecker1884` that the numbers $aw+a'w'$ with integers $w$ and $w'$ come arbitrarily close
to every real number. With $a'=p$ this is the density of the multiples of $a$ modulo $p$ in
{prf:ref}`thm-circle-dense-subgroups`(2). The closed subgroups of $\mathbb{R}/\mathbb{Z}$ are
determined in Chapter VII, §1, no. 5, Corollary to Proposition 11 of {cite}`Bourbaki1989b`, as a
special case of a result on the groups $(\mathbb{R}/\mathbb{Z})^n$.

Numakura proved in 1952 that a compact Hausdorff semigroup with cancellation is a group, and that
in every compact Hausdorff semigroup the limits of the powers of one element form a commutative
closed group (Theorem 1 and Lemma 3, pp. 102–103 of {cite}`Numakura1952`).
{prf:ref}`prop-powers-compact-groups` is the case of subsemigroups of compact groups.

% formalisation-note

In Mathlib the group $\mathbb{R}/p\mathbb{Z}$ is `AddCircle p`. It is defined for every abelian group in place of $\mathbb{R}$, and many results are stated for Archimedean ordered fields. The files are `Topology/Instances/AddCircle/Defs.lean`, `Real.lean`, and `DenseSubgroup.lean` in the same folder, and `Analysis/Normed/Group/AddCircle.lean` for the metric. The circle group $\mathbb{S}$ is `Circle`, and the isomorphism is in `Analysis/SpecialFunctions/Complex/Circle.lean`. Powers in compact groups are treated in `Topology/Algebra/Group/SubmonoidClosure.lean`.
