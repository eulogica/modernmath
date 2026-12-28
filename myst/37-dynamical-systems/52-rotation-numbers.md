(sec-rotation-numbers)=
# Rotation numbers

The rotation number of a homeomorphism of the circle that preserves the orientation is the average angle by which the homeomorphism turns
the points of the circle. The average is taken along an orbit, and it is the same for all orbits. For example, the rotation by a third of
the full turn has the rotation number $\frac13$. A homeomorphism that moves some points by more than this and other points by less may have
the rotation number $\frac13$ as well, and then it has an orbit with three points, as the rotation has. If the rotation number is
irrational, then no point is periodic, and the homeomorphism becomes the rotation by this angle after certain arcs, possibly none, are
shrunk to points.

To count full turns, one lifts the homeomorphism to a homeomorphism $F$ of the real line with $F(x+1)=F(x)+1$ for all $x$. The average
displacement of $F$ along an orbit is a real number, the translation number of $F$ ([](#sec-translation-numbers)), and the rotation number
is its class modulo $1$.

This page contains, as its main results, the theorem that a homeomorphism that preserves the orientation has a periodic point if and only if
its rotation number is rational ({prf:ref}`thm-periodic-points-and-rotation-numbers`); Poincaré's classification of the homeomorphisms that
preserve the orientation and have an irrational rotation number ({prf:ref}`thm-poincare-classification`), with the minimal set, which is the
whole circle or a Cantor set ({prf:ref}`prop-minimal-set-of-a-circle-homeomorphism`), and the unique invariant probability measure
({prf:ref}`thm-invariant-measure-of-a-circle-homeomorphism`); the translation number as an integral with respect to an invariant measure
({prf:ref}`thm-mean-displacement`); and a characterisation of the homeomorphisms that are conjugate to rotations
({prf:ref}`thm-homeomorphisms-conjugate-to-rotations`).

It also contains the maps of the circle that are induced by monotone maps of degree one ({prf:ref}`prop-maps-induced-on-the-circle`); the
lifts of the homeomorphisms of the circle, the homeomorphisms that preserve the orientation, and the two fixed points of those that reverse
it ({prf:ref}`thm-lifts-of-circle-homeomorphisms`, {prf:ref}`def-orientation-preserving-circle-homeomorphism`, and
{prf:ref}`prop-fixed-points-of-orientation-reversing-homeomorphisms`); the definition of the rotation number and the rules for it
({prf:ref}`def-rotation-number` and {prf:ref}`prop-rules-for-rotation-numbers`); the uniqueness of the map that carries a homeomorphism to
an irrational rotation ({prf:ref}`cor-uniqueness-of-the-map-to-a-rotation`); homeomorphisms with an irrational rotation number and without
dense orbits ({prf:ref}`prop-homeomorphisms-without-dense-orbits`); the invariant measures of the homeomorphisms with a rational rotation
number ({prf:ref}`prop-invariant-measures-for-rational-rotation-numbers`), and the corresponding statement for measures of full support on
the line ({prf:ref}`thm-rational-translation-number-and-invariant-measure`); and an example with two fixed points
({prf:ref}`ex-circle-homeomorphism-with-two-fixed-points`).

**Conventions.** The notation is that of [](#sec-circle-group), [](#sec-circle-rotations), and [](#sec-translation-numbers). In particular
$\mathbb{T}=\mathbb{R}/\mathbb{Z}$ is the circle, $\pi\colon\mathbb{R}\to\mathbb{T}$ is the projection, $d$ is the invariant metric of
$\mathbb{T}$ ({prf:ref}`prop-circle-metric`), and $R_u$ is the rotation of $\mathbb{T}$ by $u$. The set $\mathcal{M}$ consists of the
monotone maps of degree one, that is, of the nondecreasing maps $F\colon\mathbb{R}\to\mathbb{R}$ with $F(x+1)=F(x)+1$ for all $x$, and
$\mathcal{H}$ is the group of the homeomorphisms of $\mathbb{R}$ onto itself that belong to $\mathcal{M}$
({prf:ref}`def-monotone-degree-one-map`). The translation $x\mapsto x+a$ of the line is $T_a$, and $\tau(F)$ is the translation number of
$F\in\mathcal{M}$ ({prf:ref}`def-translation-number`). We have $\mathbb{N}=\{0,1,2,\dots\}$, and $f^n$ is the $n$th iterate of a map $f$ of
a set into itself, with $f^0$ the identity. If $f$ is bijective, $f^{-n}$ is the $n$th iterate of $f^{-1}$. For a map
$f\colon\mathbb{T}\to\mathbb{T}$ and $v\in\mathbb{T}$ the limit set $\omega(v)$ is the intersection of the closures of the sets
$\{f^n(v):n\geq m\}$ with $m\in\mathbb{N}$ ({prf:ref}`def-limit-set`). Measures on $\mathbb{T}$ and on $\mathbb{R}$ are defined on the Borel
sets.

(sec-rn-lifts)=
## Homeomorphisms of the circle and their lifts

Every map $F\in\mathcal{M}$ describes a map of the circle, because $\pi(F(x))$ depends only on $\pi(x)$.

:::{prf:proposition} Maps induced on the circle
:label: prop-maps-induced-on-the-circle

1. For every $F\in\mathcal{M}$ there is exactly one map $f\colon\mathbb{T}\to\mathbb{T}$ with $f\circ\pi=\pi\circ F$. We say that $F$
   *induces* $f$. If $F$ is continuous, then so is $f$. If $F\in\mathcal{H}$, then $f$ is a homeomorphism. If $G\in\mathcal{M}$ induces $g$,
   then $F\circ G$ induces $f\circ g$.
1. If $F,G\colon\mathbb{R}\to\mathbb{R}$ are continuous maps with $\pi\circ F=\pi\circ G$, then $F-G$ is constant, and its value is an
   integer.
:::

:::{prf:proof}
(1) The map $\pi\circ F$ has the period $1$, because $\pi(F(x)+1)=\pi(F(x))$. So the first two claims follow from
{prf:ref}`prop-periodic-maps`(1). If $G$ induces $g$, then $f\circ g\circ\pi=f\circ\pi\circ G=\pi\circ F\circ G$. If $F\in\mathcal{H}$, then
$F^{-1}\in\mathcal{H}$ by {prf:ref}`prop-continuous-degree-one-maps`(2), and the map that it induces is the inverse of $f$.

(2) The map $F-G$ is continuous and has integral values, and $\mathbb{R}$ is connected ({prf:ref}`thm-connected-subsets-line`). So $F-G$ is
constant by {prf:ref}`thm-connected-image`.
:::

Conversely every homeomorphism of the circle comes from a homeomorphism of the line.

:::{prf:theorem} Lifts of homeomorphisms of the circle
:label: thm-lifts-of-circle-homeomorphisms

Let $f$ be a homeomorphism of $\mathbb{T}$ onto itself. There is a homeomorphism $F$ of $\mathbb{R}$ onto itself with
$f\circ\pi=\pi\circ F$, and either $F$ or the map $x\mapsto-F(x)$ belongs to $\mathcal{H}$.
:::

:::{prf:proof}
The projection $\pi$ is a covering map ({prf:ref}`ex-quotient-covering-maps`(1) and {prf:ref}`prop-quotient-covering-maps`). The line is
contractible, by the homotopy $(x,t)\mapsto(1-t)x$, and so it is simply connected ({prf:ref}`thm-contractible-characterisations` and
{prf:ref}`prop-simply-connected-permanence`(2)). By {prf:ref}`thm-lifting-criterion`(2) there is a continuous map
$F\colon\mathbb{R}\to\mathbb{R}$ with $\pi\circ F=f\circ\pi$, and then there is a continuous map $E\colon\mathbb{R}\to\mathbb{R}$ with
$\pi\circ E=f^{-1}\circ\pi$ and $E(F(0))=0$. We have $\pi\circ E\circ F=f^{-1}\circ f\circ\pi=\pi$. By
{prf:ref}`prop-maps-induced-on-the-circle`(2) the difference of $E\circ F$ and the identity is constant, and it is $0$ at the point $0$. So
$E\circ F$ is the identity, and $F$ is injective.

By the same proposition there are integers $k$ and $l$ with $F(x+1)=F(x)+k$ and $E(x+1)=E(x)+l$ for all $x\in\mathbb{R}$. Then
$E(y+k)=E(y)+kl$ for all $y\in\mathbb{R}$, and for $y=F(x)$ this gives $x+1=E(F(x+1))=E(F(x)+k)=x+kl$. So $kl=1$, and $k=1$ or $k=-1$. By
{prf:ref}`prop-injective-continuous-maps-of-degree-one` we have $F\in\mathcal{H}$ in the first case and $-F\in\mathcal{H}$ in the second
case. In both cases $F$ is a homeomorphism of $\mathbb{R}$ onto itself.
:::

:::{prf:definition} Homeomorphisms that preserve the orientation
:label: def-orientation-preserving-circle-homeomorphism

A homeomorphism $f$ of $\mathbb{T}$ onto itself *preserves the orientation* if it is induced by an element of $\mathcal{H}$, and it
*reverses the orientation* otherwise. The elements of $\mathcal{H}$ that induce $f$ are called the *lifts* of $f$.
:::

By {prf:ref}`prop-maps-induced-on-the-circle`, if $F$ is a lift of $f$, then the lifts of $f$ are the maps $T_m\circ F$ with
$m\in\mathbb{Z}$, and the homeomorphisms that preserve the orientation form a group. The rotation by $\pi(a)$ preserves the orientation, and
its lifts are the translations $T_{a+m}$. The reflection $u\mapsto-u$ reverses the orientation. By
{prf:ref}`thm-lifts-of-circle-homeomorphisms` the composition of two homeomorphisms that reverse the orientation preserves it.

The reflection has the two fixed points $0$ and $\pi(\frac12)$. All homeomorphisms that reverse the orientation are alike in this respect.

:::{prf:proposition} Homeomorphisms that reverse the orientation
:label: prop-fixed-points-of-orientation-reversing-homeomorphisms

A homeomorphism of $\mathbb{T}$ onto itself that reverses the orientation has exactly two fixed points.
:::

:::{prf:proof}
Let $f$ be such a homeomorphism. By {prf:ref}`thm-lifts-of-circle-homeomorphisms` there is a homeomorphism $F$ of $\mathbb{R}$ onto itself
with $f\circ\pi=\pi\circ F$ such that $-F\in\mathcal{H}$. So $F$ is strictly decreasing, and $F(x+1)=F(x)-1$. The continuous function
$x\mapsto F(x)-x$ is strictly decreasing, and it is smaller by $2$ at $1$ than at $0$. By the intermediate value theorem
({prf:ref}`thm-intermediate-value-order`(2)) it maps $[0,1)$ bijectively onto the interval $(F(0)-2,F(0)]$, which contains exactly two
integers. The points $\pi(x)$ with $x\in[0,1)$ are different, and $\pi(x)$ is a fixed point of $f$ if and only if $F(x)-x$ is an integer.
:::

(sec-rn-rotation)=
## The rotation number

Let $f$ be a homeomorphism of the circle that preserves the orientation. The translation numbers of its lifts differ by integers, because
$\tau(T_m\circ F)=\tau(F)+m$. So they define one point of the circle.

:::{prf:definition} Rotation number
:label: def-rotation-number

Let $f$ be a homeomorphism of $\mathbb{T}$ onto itself that preserves the orientation. The *rotation number* of $f$ is the element
$\rho(f)=\pi(\tau(F))$ of $\mathbb{T}$, where $F\in\mathcal{H}$ is a lift of $f$. It is called *rational* if it has finite order in
$\mathbb{T}$, that is, if $\tau(F)$ is a rational number, and *irrational* otherwise.
:::

The translation number of a lift of $f$ is also called the rotation number of the lift. An invariant curve of a twist map of an annulus has
a rotation number as well, if it is a graph ({prf:ref}`def-rotation-number-of-an-invariant-graph`).

:::{prf:proposition} Rules for rotation numbers
:label: prop-rules-for-rotation-numbers

Let $f$ and $g$ be homeomorphisms of $\mathbb{T}$ onto itself that preserve the orientation.

1. We have $\rho(R_u)=u$ for every $u\in\mathbb{T}$, and $\rho(f^n)=n\,\rho(f)$ for every $n\in\mathbb{Z}$.
1. If $f\circ g=g\circ f$, then every lift of $f$ commutes with every lift of $g$, and $\rho(f\circ g)=\rho(f)+\rho(g)$.
1. Let $h$ be a homeomorphism of $\mathbb{T}$ onto itself. Then $h\circ f\circ h^{-1}$ preserves the orientation. We have
   $\rho(h\circ f\circ h^{-1})=\rho(f)$ if $h$ preserves the orientation, and $\rho(h\circ f\circ h^{-1})=-\rho(f)$ if $h$ reverses it.
1. Let $f_1,f_2,\dots$ be homeomorphisms of $\mathbb{T}$ onto itself that preserve the orientation, and suppose that
   $\sup_vd(f_k(v),f(v))\to0$ as $k\to\infty$. Then $\rho(f_k)\to\rho(f)$.
1. We have $\rho(f)=0$ if and only if $f$ has a fixed point.
:::

:::{prf:proof}
Let $F$ and $G$ be lifts of $f$ and $g$.

(1) The translation $T_a$ is a lift of $R_{\pi(a)}$, and $F^n$ is a lift of $f^n$. So the claims follow from
{prf:ref}`prop-rules-for-translation-numbers`(1) and (3).

(2) The maps $F\circ G$ and $G\circ F$ are lifts of the same homeomorphism. So there is $m\in\mathbb{Z}$ with $F\circ G=T_m\circ G\circ F$
({prf:ref}`prop-maps-induced-on-the-circle`(2)), and $\tau(F\circ G)=\tau(G\circ F)+m$. Since $F\circ G=F\circ(G\circ F)\circ F^{-1}$, the
two translation numbers are equal by {prf:ref}`thm-semiconjugate-maps-have-equal-translation-numbers`. So $m=0$, and the claim follows from
{prf:ref}`prop-rules-for-translation-numbers`(2).

(3) If $h$ preserves the orientation and has the lift $H$, then $H\circ F\circ H^{-1}$ is a lift of $h\circ f\circ h^{-1}$, and
{prf:ref}`thm-semiconjugate-maps-have-equal-translation-numbers` gives the claim. Let $s(v)=-v$. The map $F^*(x)=-F(-x)$ belongs to
$\mathcal{H}$, and it is a lift of $s\circ f\circ s^{-1}$. By induction $(F^*)^n(x)=-F^n(-x)$, and so $\tau(F^*)=-\tau(F)$. This is the
claim for $h=s$. If $h$ reverses the orientation, then $h=s\circ h'$, where $h'=s\circ h$ preserves the orientation by
{prf:ref}`thm-lifts-of-circle-homeomorphisms`. So the claim follows from the two cases.

(4) For large $k$ we have $d(f_k(v),f(v))<\frac14$ for all $v\in\mathbb{T}$. Let $F_k$ be the lift of $f_k$ with $|F_k(0)-F(0)|<\frac14$. By
the choice of $k$ the continuous function $F_k-F$ has its values in the union of the intervals $(m-\frac14,m+\frac14)$ with
$m\in\mathbb{Z}$. Since $\mathbb{R}$ is connected, all values lie in the interval with $m=0$, and $|F_k(x)-F(x)|=d(f_k(\pi(x)),f(\pi(x)))$
for all $x$. So $F_k(x)\to F(x)$ for all $x$, and $\tau(F_k)\to\tau(F)$ by {prf:ref}`thm-continuity-of-the-translation-number`. The
projection $\pi$ is continuous.

(5) We have $\rho(f)=0$ if and only if $\tau(F)$ is an integer. By {prf:ref}`cor-integral-translation-numbers`(1) this holds if and only if
there is $x\in\mathbb{R}$ such that $F(x)-x$ is an integer, that is, $f(\pi(x))=\pi(x)$.
:::

By {prf:ref}`prop-rules-for-rotation-numbers`(1) and (3), if $h\circ R_u=R_v\circ h$ for a homeomorphism $h$ of $\mathbb{T}$ onto itself,
then $v=u$ if $h$ preserves the orientation, and $v=-u$ if $h$ reverses it. This gives another proof of
{prf:ref}`thm-conjugate-circle-rotations` for the circle $\mathbb{T}$.

The periodic points of $f$ are the fixed points of its iterates. So {prf:ref}`thm-rational-translation-numbers` tells which homeomorphisms
have periodic points. It turns out that all periodic points of a homeomorphism that preserves the orientation have the same minimal period,
and that every orbit approaches a periodic one if there is any.

:::{prf:theorem} Rational rotation numbers and periodic points
:label: thm-periodic-points-and-rotation-numbers

Let $f$ be a homeomorphism of $\mathbb{T}$ onto itself that preserves the orientation.

1. The map $f$ has a periodic point of some period $n\geq1$ if and only if $\rho(f)$ is rational.
1. Let $\rho(f)$ have the finite order $q$ in $\mathbb{T}$. Then every periodic point of $f$ has the minimal period $q$, and for every
   $v\in\mathbb{T}$ the sequence $(f^{nq}(v))_{n\in\mathbb{N}}$ converges to a periodic point of $f$.
:::

:::{prf:proof}
Let $F$ be a lift of $f$. If $v=\pi(x)$ and $k\geq1$, then $f^k(v)=v$ if and only if $F^k(x)=x+m$ for some $m\in\mathbb{Z}$, and in this
case $\tau(F)=\frac mk$ by {prf:ref}`cor-point-moved-by-an-integer`.

(1) If $f$ has a periodic point, then $\tau(F)$ is rational. Conversely, if $\tau(F)=\frac pq$, then there is $x$ with $F^q(x)=x+p$ by
{prf:ref}`thm-rational-translation-numbers`, and $f^q(\pi(x))=\pi(x)$.

(2) By {prf:ref}`prop-circle-torsion`(1) we have $\tau(F)=\frac pq$ with an integer $p$ that is coprime to $q$. Let
$G=T_{-p}\circ F^q\in\mathcal{H}$. Let $v=\pi(x)$ be a periodic point with the minimal period $k$. Then $F^k(x)=x+m$ with
$\frac mk=\frac pq$, and so there is $c\geq1$ with $k=cq$ and $m=cp$. We have $G^c(x)=F^{cq}(x)-cp=x$, and so $G(x)=x$ by
{prf:ref}`prop-iterates-and-integral-translations`. This means that $f^q(v)=v$. Since $k$ is the least period and $k=cq$, we get $k=q$.

By (1) and what was just shown, $G$ has a fixed point $z$. Let $v\in\mathbb{T}$, and choose $x\in[z,z+1)$ with $\pi(x)=v$. Since
$G(z+1)=z+1$ and $G$ is nondecreasing, all numbers $G^n(x)$ lie in $[z,z+1]$. The sequence $(G^n(x))$ is nondecreasing if $G(x)\geq x$, and
nonincreasing otherwise. So it converges to a number $y$, and $G(y)=y$ because $G$ is continuous. Since $f^{nq}(v)=\pi(G^n(x))$, the
sequence $(f^{nq}(v))$ converges to $\pi(y)$, and $f^q(\pi(y))=\pi(y)$.
:::

If $f$ reverses the orientation, then $f\circ f$ preserves it and has a fixed point
({prf:ref}`prop-fixed-points-of-orientation-reversing-homeomorphisms`). So $\rho(f\circ f)=0$, and by
{prf:ref}`thm-periodic-points-and-rotation-numbers`(2) every periodic point of $f$ has the minimal period $1$ or $2$.

(sec-rn-irrational)=
## Irrational rotation numbers

A homeomorphism with an irrational rotation number has no periodic points. In this case the semiconjugacy with a translation
({prf:ref}`thm-semiconjugacy-with-a-translation`) is continuous, and it induces a map of the circle onto itself that carries $f$ to a
rotation. The question is whether this map is injective.

:::{prf:theorem} Poincaré's classification theorem
:label: thm-poincare-classification

Let $f$ be a homeomorphism of $\mathbb{T}$ onto itself that preserves the orientation, and suppose that $u=\rho(f)$ is irrational.

1. There is a continuous surjective map $h\colon\mathbb{T}\to\mathbb{T}$ that is induced by a continuous element of $\mathcal{M}$ and
   satisfies $h\circ f=R_u\circ h$.
1. Let $h$ be as in (1). The following are equivalent:
   - (a) $h$ is a homeomorphism;
   - (b) there is a homeomorphism $g$ of $\mathbb{T}$ onto itself that preserves the orientation and satisfies $g\circ f=R_u\circ g$;
   - (c) the forward orbit $\{f^n(v):n\in\mathbb{N}\}$ is dense in $\mathbb{T}$ for every $v\in\mathbb{T}$;
   - (d) the forward orbit $\{f^n(v):n\in\mathbb{N}\}$ is dense in $\mathbb{T}$ for some $v\in\mathbb{T}$.
1. If the conditions in (2) are not satisfied, then there is a nonempty open set $J\subseteq\mathbb{T}$ such that the sets $f^n(J)$ with
   $n\in\mathbb{Z}$ are pairwise disjoint.
:::

:::{prf:proof}
Let $F$ be a lift of $f$, and let $\alpha=\tau(F)$, so that $u=\pi(\alpha)$ and $\alpha$ is irrational.

(1) By {prf:ref}`thm-semiconjugacy-with-a-translation` there is a continuous surjective map $H\in\mathcal{M}$ with
$H\circ F=T_\alpha\circ H$. It induces a continuous surjective map $h$, and $h\circ f=R_u\circ h$ by
{prf:ref}`prop-maps-induced-on-the-circle`(1).

(2) and (3) Let $h$ be as in (1), induced by the continuous map $H\in\mathcal{M}$.

If $H$ is injective, then $H\in\mathcal{H}$ by {prf:ref}`prop-injective-continuous-maps-of-degree-one`. So $h$ is a homeomorphism that
preserves the orientation, and (a) and (b) hold.

If (b) holds, then $f^n(v)=g^{-1}(R_u^n(g(v)))$ for all $v\in\mathbb{T}$ and $n\in\mathbb{N}$. The forward orbits of $R_u$ are dense by
{prf:ref}`thm-dense-or-finite-orbits`, and so are their images under the homeomorphism $g^{-1}$. So (b) implies (c), and (c) implies (d).

Suppose now that $H$ is not injective. Then there are $a<b$ with $H(a)=H(b)$. Since $H$ is nondecreasing, it is constant on $[a,b]$, and so
$h$ is constant on the nonempty open set $J=\pi((a,b))$. In particular $h$ is not injective, and (a) does not hold. If $v\in J$ and
$f^n(v)\in J$ for some $n\geq1$, then $h(v)=h(f^n(v))=h(v)+nu$, which is impossible, because $u$ has infinite order. So
$J\cap f^{-n}(J)=\varnothing$ for all $n\geq1$, and the sets $f^n(J)$ with $n\in\mathbb{Z}$ are pairwise disjoint, because $f$ is bijective.
A forward orbit $\{f^n(v):n\in\mathbb{N}\}$ has at most one point in $J$: if $f^m(v)$ and $f^n(v)$ with $m<n$ are in $J$, then $f^m(v)$ is
in $J\cap f^{-(n-m)}(J)$. But $J$ minus one point is a nonempty open set. So the forward orbit is not dense, and (d) does not hold.

This shows that each of the conditions (a), (b), (c), and (d) is equivalent to the injectivity of $H$, and it proves (3).
:::

The map $h$ is unique up to a rotation, and it is compatible with the lifts of $f$.

:::{prf:corollary} Uniqueness of the map to a rotation
:label: cor-uniqueness-of-the-map-to-a-rotation

Let $f$ be a homeomorphism of $\mathbb{T}$ onto itself that preserves the orientation, suppose that $u=\rho(f)$ is irrational, and let $F$
be a lift of $f$. Let $H$ and $H'$ be continuous elements of $\mathcal{M}$ that induce maps $h$ and $h'$ with $h\circ f=R_u\circ h$ and
$h'\circ f=R_u\circ h'$. Then $H\circ F=T_{\tau(F)}\circ H$, and $H'-H$ is constant. So $h'=R_w\circ h$ for some $w\in\mathbb{T}$.
:::

:::{prf:proof}
Let $\alpha=\tau(F)$, so that $u=\pi(\alpha)$. The continuous maps $H\circ F$ and $T_\alpha\circ H$ induce the same map
$h\circ f=R_u\circ h$. By {prf:ref}`prop-maps-induced-on-the-circle`(2) there is $m\in\mathbb{Z}$ with $H\circ F=T_{\alpha+m}\circ H$. So
$\alpha=\tau(T_{\alpha+m})=\alpha+m$ by {prf:ref}`thm-semiconjugate-maps-have-equal-translation-numbers`, and $m=0$. The same holds for
$H'$, and $H'-H$ is constant by {prf:ref}`thm-semiconjugacy-with-a-translation`(2).
:::

If $h$ is not injective, then it is constant on certain arcs. The points near which it is not constant form a set that every orbit
approaches.

:::{prf:proposition} The minimal set
:label: prop-minimal-set-of-a-circle-homeomorphism

Let $f$ be a homeomorphism of $\mathbb{T}$ onto itself that preserves the orientation, suppose that $\rho(f)$ is irrational, and let $h$ be
as in {prf:ref}`thm-poincare-classification`(1). Let $K$ be the set of the points $v\in\mathbb{T}$ such that $h$ is not constant on any
neighbourhood of $v$.

1. The set $K$ is nonempty and perfect, and $f(K)=K$.
1. Every nonempty closed set $M\subseteq\mathbb{T}$ with $f(M)\subseteq M$ contains $K$. We have $\omega(v)=K$ for every $v\in\mathbb{T}$.
1. If $f$ has a dense forward orbit, then $K=\mathbb{T}$. Otherwise $K$ has no interior point, and $K$ is homeomorphic to the Cantor set.
:::

:::{prf:proof}
Let $u=\rho(f)$, and let $h$ be induced by the continuous map $H\in\mathcal{M}$. The set $K$ is closed, because its complement is open by
the definition. Let $W\subseteq\mathbb{T}$. Since $h\circ f=R_u\circ h$, the map $h$ is constant on $f(W)$ if and only if it is constant on
$W$. So $f(K)=K$.

(2) Let $M$ be a nonempty closed set with $f(M)\subseteq M$. The set $h(M)$ is compact, hence closed, and $R_u(h(M))=h(f(M))\subseteq h(M)$.
So $h(M)=\mathbb{T}$ by {prf:ref}`thm-closed-invariant-sets-of-irrational-rotations`. Let $v\in K$, and let $W$ be a neighbourhood of $v$.
There are $a<b$ such that $\pi((a,b))$ is a neighbourhood of $v$ that is contained in $W$. Since $h$ is not constant on this set, $H$ is not
constant on $(a,b)$, and so there are $a'<b'$ in $(a,b)$ and a number $y$ with $H(a')<y<H(b')$. If $h(\pi(z))=\pi(y)$, then $H(z)=y+m$ with
$m\in\mathbb{Z}$, so $H(z-m)=y$, and $a'<z-m<b'$. This shows that all points at which $h$ has the value $\pi(y)$ belong to $W$. Since
$h(M)=\mathbb{T}$, one of them belongs to $M$. So every neighbourhood of $v$ meets the closed set $M$, and $v\in M$. Hence $K\subseteq M$.

Let $v\in\mathbb{T}$. The set $\omega(v)$ is closed and not empty ({prf:ref}`thm-limit-sets-and-compactness`), and
$f(\omega(v))\subseteq\omega(v)$ by {prf:ref}`lem-limit-sets-and-maps`, because $f$ is continuous and $f(f^n(v))=f^{n+1}(v)$. So
$K\subseteq\omega(v)$. Let $w\notin K$. Then $h$ is constant on a neighbourhood $W$ of $w$. The points $h(f^n(v))=h(v)+nu$ with
$n\in\mathbb{N}$ are different from each other, because $u$ has infinite order. So $f^n(v)\in W$ for at most one $n$, and $w\notin\omega(v)$
({prf:ref}`prop-points-of-a-limit-set`). Hence $\omega(v)=K$.

(1) By (2) the set $K=\omega(0)$ is not empty. Suppose that $v$ is an isolated point of $K$, and let $W$ be a neighbourhood of $v$ with
$W\cap K=\{v\}$. Since $v\in K=\omega(v)$, there is $n\geq1$ with $f^n(v)\in W$. Then $f^n(v)\in W\cap K$, and so $f^n(v)=v$. This is
impossible, because $h(f^n(v))=h(v)+nu\neq h(v)$. So $K$ is perfect.

(3) Let $f$ have a dense forward orbit. Then $h$ is injective by {prf:ref}`thm-poincare-classification`(2), and so it is not constant on any
neighbourhood of a point, because no point of $\mathbb{T}$ is isolated. So $K=\mathbb{T}$.

Suppose now that $f$ has no dense forward orbit. For $v\in\mathbb{T}$ the set $\omega(v)$ is contained in the closure of the forward orbit
of $v$. So $K=\omega(v)\neq\mathbb{T}$. Let $B$ be the set of the points of $K$ that are not interior points of $K$. It is closed. It is not
empty, because $\mathbb{T}$ is connected and $K$ is neither empty nor equal to $\mathbb{T}$. Since $f$ is a homeomorphism with $f(K)=K$, we
have $f(B)=B$. So $K\subseteq B$ by (2), and $K$ has no interior point.

Choose $a\in\mathbb{R}$ with $\pi(a)\notin K$, and let $A=\{x\in[a,a+1]:\pi(x)\in K\}$. This is a compact subset of $(a,a+1)$, and $\pi$
maps it homeomorphically onto $K$ ({prf:ref}`thm-circle-topology`(1)). So $A$ is a nonempty compact set of real numbers without isolated
points and without interior points. A set $A$ of this kind has more than one point. There is a number $t\notin A$ in the middle third of the
interval from $\min A$ to $\max A$, and $A$ is the disjoint union of the sets $\{x\in A:x<t\}$ and $\{x\in A:x>t\}$. These sets are again
nonempty and compact, without isolated points and without interior points, and the distance of their greatest and their least element is at
most $\frac23(\max A-\min A)$. We repeat this step and obtain sets $A_s$ for all finite sequences $s$ of zeros and ones, with
$A_\varnothing=A$, such that $A_s$ is the disjoint union of $A_{s0}$ and $A_{s1}$, and such that the diameters of the sets $A_s$ for the
sequences $s$ of length $n$ converge to $0$ as $n\to\infty$. For $x\in\{0,1\}^{\mathbb{N}}$ let $\kappa(x)$ be the only point that belongs
to $A_s$ for every initial part $s$ of $x$; it exists, because the sets are compact. The map $\kappa\colon\{0,1\}^{\mathbb{N}}\to A$ is
bijective and continuous, and so it is a homeomorphism ({prf:ref}`thm-compact-to-hausdorff`(2)). The space $\{0,1\}^{\mathbb{N}}$ is
homeomorphic to the Cantor set by {prf:ref}`thm-cantor-set-homeomorphic`.
:::

So $K$ does not depend on the choice of $h$. It is the only minimal set of $f$, that is, the only nonempty closed set $M$ with
$f(M)\subseteq M$ that contains no smaller set with these properties.

In the proof of {prf:ref}`thm-poincare-classification`(3) the set $J$ is an open arc that is disjoint from all its images under the powers
$f^n$ with $n\neq0$. Homeomorphisms with such arcs exist for every irrational rotation number. To construct them, one replaces every point
of one orbit of a rotation by an arc.

:::{prf:proposition} Irrational rotation numbers without dense orbits
:label: prop-homeomorphisms-without-dense-orbits

For every irrational number $\alpha$ there is a homeomorphism $f$ of $\mathbb{T}$ onto itself that preserves the orientation and has the
rotation number $\pi(\alpha)$, but for which no set $\{f^n(v):n\in\mathbb{Z}\}$ with $v\in\mathbb{T}$ is dense in $\mathbb{T}$.
:::

:::{prf:proof}
Let $w_n=\frac13\,2^{-|n|}$ for $n\in\mathbb{Z}$, so that $\sum_nw_n=1$. For $y<y'$ and $n\in\mathbb{Z}$ let $N_n(y,y')$ be the number of
the integers $m$ with $y\leq n\alpha+m<y'$. This is at most $y'-y+1$, and it is $1$ if $y'=y+1$. Let $K\colon\mathbb{R}\to\mathbb{R}$ be the
function with $K(0)=0$ and

$$
K(y')-K(y)=\sum_{n\in\mathbb{Z}}w_n\,N_n(y,y')\qquad\text{for }y<y' .
$$

It exists, because the series converges and $N_n(y,y'')=N_n(y,y')+N_n(y',y'')$ for $y<y'<y''$. We have $K(y+1)=K(y)+1$. The function $K$ is
strictly increasing, because the numbers $n\alpha+m$ with $n,m\in\mathbb{Z}$ are dense in $\mathbb{R}$ by
{prf:ref}`thm-circle-dense-subgroups`(2). For $y'-y<1$ all numbers $N_n(y,y')$ are at most $1$. So the series converges uniformly, and one
can take limits term by term. If $y$ increases to $y'$, then $N_n(y,y')$ becomes $0$ for every $n$, and so $K$ is left-continuous. If $y'$
decreases to $y$, then $N_n(y,y')$ becomes the number of the integers $m$ with $n\alpha+m=y$. So the limit $K(y+)$ of $K$ from the right at
$y$ is $K(y)+w_n$ if $y=n\alpha+m$ with integers $n$ and $m$, which are then unique, and it is $K(y)$ if $y$ is not of this form.

For $y\in\mathbb{R}$ let $I_y=[K(y),K(y+)]$. If $y<y'$, then $K(y+)<K(y')$, because $K$ is strictly increasing. So the intervals $I_y$ are
disjoint, and they lie on the line in the order of their indices. Every $x\in\mathbb{R}$ belongs to one of them. Indeed, let $y$ be the
supremum of the numbers $s$ with $K(s)\leq x$. Then $K(y)\leq x$, because $K$ is left-continuous, and $x\leq K(y+)$. Moreover
$I_{y+1}=I_y+1$. The interval $I_y$ has more than one point if and only if $y$ has the form $n\alpha+m$, and then $y+\alpha=(n+1)\alpha+m$
has this form as well. So there is a map $F\colon\mathbb{R}\to\mathbb{R}$ that maps $I_y$ onto $I_{y+\alpha}$ for every $y$, and that is
affine and increasing on every $I_y$ with more than one point. This map is bijective and strictly increasing, and $F(x+1)=F(x)+1$. So
$F\in\mathcal{H}$ by {prf:ref}`prop-continuous-degree-one-maps`(2). Let $H(x)=y$ for $x\in I_y$. Then $H\in\mathcal{M}$ and
$H\circ F=T_\alpha\circ H$. By {prf:ref}`thm-semiconjugate-maps-have-equal-translation-numbers` we have $\tau(F)=\tau(T_\alpha)=\alpha$.

Let $f$ be the homeomorphism of $\mathbb{T}$ that $F$ induces, and let $J$ be the image of the open interval between $K(0)$ and $K(0+)$
under $\pi$. This is a nonempty open set, and $f^n(J)$ is the image of the interior of $I_{n\alpha}$ under $\pi$. For $n\neq n'$ and
$m\in\mathbb{Z}$ the intervals $I_{n\alpha}$ and $I_{n'\alpha+m}=I_{n'\alpha}+m$ are disjoint. So the sets $f^n(J)$ with $n\in\mathbb{Z}$
are pairwise disjoint, and every set $\{f^n(v):n\in\mathbb{Z}\}$ has at most one point in $J$. Since $J$ minus one point is a nonempty open
set, this set is not dense.
:::

(sec-rn-measures)=
## Invariant measures

The translation number is an average along orbits. It is also an average over the circle, for every probability measure that is invariant
under the map.

:::{prf:theorem} The translation number as a mean displacement
:label: thm-mean-displacement

Let $F\in\mathcal{M}$, let $f\colon\mathbb{T}\to\mathbb{T}$ be the map that $F$ induces, and let $\psi\colon\mathbb{T}\to\mathbb{R}$ be the
function with $\psi(\pi(x))=F(x)-x$. Then $f$ and $\psi$ are Borel maps, and $\psi$ is bounded. If $\mu$ is a probability measure on
$\mathbb{T}$ that is invariant under $f$, then

$$
\int_{\mathbb{T}}\psi\,d\mu=\tau(F) .
$$

If $\mu$ is also invariant under the map that $G\in\mathcal{M}$ induces, then $\tau(F\circ G)=\tau(F)+\tau(G)$, even if $F$ and $G$ do not
commute.
:::

:::{prf:proof}
The function $\psi$ is well defined, because $\varphi_F$ has the period $1$, and it is bounded by
{prf:ref}`prop-rules-for-degree-one-maps`(2). Let $s\colon\mathbb{T}\to[0,1)$ be the inverse of the bijection $[0,1)\to\mathbb{T}$,
$x\mapsto\pi(x)$. It is continuous except at one point ({prf:ref}`thm-circle-topology`(3)), and so it is a Borel map. The preimages of the
intervals $(-\infty,c)$ under the nondecreasing map $F$ are intervals, and so $F$ is a Borel map. Hence $f=\pi\circ F\circ s$ and
$\psi=\varphi_F\circ s$ are Borel maps.

By induction $F^n(x)-x=\sum_{k=0}^{n-1}\psi(f^k(\pi(x)))$ for $n\geq1$. By {prf:ref}`prop-displacement-bound`(2) this gives

$$
\Bigl|\sum_{k=0}^{n-1}\psi(f^k(v))-n\,\tau(F)\Bigr|<1\qquad\text{for all }v\in\mathbb{T}.
$$

The maps $f^k$ preserve $\mu$ ({prf:ref}`prop-rules-for-measure-preserving-maps`(1)), and so $\int\psi\circ f^k\,d\mu=\int\psi\,d\mu$ by
{prf:ref}`prop-integrable-for-derived-measures`(1). If we integrate over $\mathbb{T}$ and divide by $n$, we obtain
$|\int\psi\,d\mu-\tau(F)|\leq\frac1n$. This holds for every $n\geq1$, and so $\int\psi\,d\mu=\tau(F)$.

Let $g$ be the map that $G$ induces, and let $\chi$ be the function with $\chi(\pi(x))=G(x)-x$. Suppose that $g$ preserves $\mu$. The map
$F\circ G$ induces $f\circ g$ ({prf:ref}`prop-maps-induced-on-the-circle`(1)), which preserves $\mu$ as well. Its displacement is
$F(G(x))-x=\psi(g(\pi(x)))+\chi(\pi(x))$. So
$\tau(F\circ G)=\int\psi\circ g\,d\mu+\int\chi\,d\mu=\int\psi\,d\mu+\int\chi\,d\mu=\tau(F)+\tau(G)$.
:::

So the integral has the same value for all invariant probability measures. If the rotation number is irrational, then there is only one such
measure. The semiconjugacy $H$ with a translation is its distribution function.

:::{prf:theorem} The invariant probability measure
:label: thm-invariant-measure-of-a-circle-homeomorphism

Let $f$ be a homeomorphism of $\mathbb{T}$ onto itself that preserves the orientation, and suppose that $\rho(f)$ is irrational. There is
exactly one probability measure $\mu$ on $\mathbb{T}$ that is invariant under $f$. If $h$ is as in
{prf:ref}`thm-poincare-classification`(1), and if $H$ is a continuous element of $\mathcal{M}$ that induces $h$, then

$$
\mu\bigl(\pi((a,b])\bigr)=H(b)-H(a)\qquad\text{for all real numbers }a\leq b\leq a+1 .
$$

The support of $\mu$ is the set $K$ of {prf:ref}`prop-minimal-set-of-a-circle-homeomorphism`.
:::

:::{prf:proof}
Let $F$ be a lift of $f$, let $\alpha=\tau(F)$, and let $H$ be as in the theorem; such maps $h$ and $H$ exist by
{prf:ref}`thm-poincare-classification`(1). By {prf:ref}`cor-uniqueness-of-the-map-to-a-rotation` we have $H\circ F=T_\alpha\circ H$. Let
$\mathcal{C}$ be the family of the sets $\pi((0,x])$ with $0\leq x\leq1$. It is closed under intersections, and it generates the
$\sigma$-algebra of the Borel sets of $\mathbb{T}$: the restriction of $\pi$ to $(0,1)$ is an open embedding whose image is the complement
of the point $0$ ({prf:ref}`thm-circle-topology`(1)), and every open subset of $(0,1)$ is a countable union of intervals $(x,y]$.

For a probability measure $\mu$ on $\mathbb{T}$ let $D_\mu\colon\mathbb{R}\to\mathbb{R}$ be the function with $D_\mu(x+m)=\mu(\pi((0,x]))+m$
for $0\leq x<1$ and $m\in\mathbb{Z}$. Then $D_\mu\in\mathcal{M}$, and

$$
\mu\bigl(\pi((a,b])\bigr)=D_\mu(b)-D_\mu(a)\qquad\text{for all real numbers }a\leq b\leq a+1 .
$$

We call this the formula for arcs. For $0\leq a\leq b\leq1$ it is clear, and then it is clear for all $a$ and $b$ that lie in one of the
intervals $[m,m+1]$ with $m\in\mathbb{Z}$. If $a<m<b$, then $\pi((a,b])$ is the disjoint union of $\pi((a,m])$ and $\pi((m,b])$.

Uniqueness. Let $\mu$ be a probability measure that is invariant under $f$, and let $x\leq y\leq x+1$. Then $F(x)\leq F(y)\leq F(x)+1$. The
preimage of $\pi((F(x),F(y)])$ under $f$ is $\pi((x,y])$, and so $D_\mu(F(y))-D_\mu(F(x))=D_\mu(y)-D_\mu(x)$ by the formula for arcs. Hence
the function $D_\mu\circ F-D_\mu$ is constant. If $c$ is its value, then $D_\mu\circ F=T_c\circ D_\mu$, and so $c=\alpha$ by
{prf:ref}`thm-semiconjugate-maps-have-equal-translation-numbers`. By {prf:ref}`thm-semiconjugacy-with-a-translation`(2) the function
$D_\mu-H$ is constant. So the formula for arcs gives the formula of the theorem. This determines $\mu$ on $\mathcal{C}$, and so it
determines $\mu$ ({prf:ref}`thm-uniqueness-of-measures`(2)).

Existence. By {prf:ref}`thm-lebesgue-stieltjes` there is a measure $\nu$ on $\mathbb{R}$ with $\nu((a,b])=H(b)-H(a)$ for all $a\leq b$. For
a Borel set $A\subseteq\mathbb{T}$ let $\mu(A)=\nu(\pi^{-1}(A)\cap(0,1])$. This is a probability measure, and $D_\mu=H-H(0)$. Let
$0\leq b\leq1$. The numbers $x=F^{-1}(0)$ and $y=F^{-1}(b)$ satisfy $x\leq y\leq x+1$, and the preimage of $\pi((0,b])$ under $f$ is
$\pi((x,y])$. By the formula for arcs its measure is

$$
H(y)-H(x)=H(F(y))-H(F(x))=H(b)-H(0)=\mu\bigl(\pi((0,b])\bigr) .
$$

So $f$ preserves $\mu$ by {prf:ref}`prop-measure-preserving-on-generators`.

Support. Let $a<b<a+1$. Since $H$ is continuous, the formula of the theorem gives $\mu(\pi((a,b)))=H(b)-H(a)$. This number is $0$ if and
only if $H$ is constant on $(a,b)$, that is, if and only if $h$ is constant on $\pi((a,b))$: if $h$ is constant on this set, then the values
of $H$ on $(a,b)$ differ by integers, and $H$ is continuous. The sets $\pi((a,b))$ with $a<x<b$ form a fundamental system of neighbourhoods
of $\pi(x)$. So the support of $\mu$ is $K$.
:::

In particular $\mu(\{v\})=0$ for every $v\in\mathbb{T}$. By {prf:ref}`prop-minimal-set-of-a-circle-homeomorphism`(3) the measure $\mu$ is
strictly positive if $f$ has a dense forward orbit. Otherwise its support is homeomorphic to the Cantor set, and the arcs outside of the
support are null sets. So $f$ is uniquely ergodic ({prf:ref}`def-uniquely-ergodic-map`), and the averages of every continuous function along
the orbits of $f$ converge uniformly to its integral with respect to $\mu$ ({prf:ref}`thm-unique-ergodicity-and-uniform-convergence`). The
map $f$ is strictly ergodic if and only if it has a dense forward orbit.

If the rotation number is rational, then there can be many invariant probability measures, and all of them are concentrated on the periodic
points.

:::{prf:proposition} Invariant measures for rational rotation numbers
:label: prop-invariant-measures-for-rational-rotation-numbers

Let $f$ be a homeomorphism of $\mathbb{T}$ onto itself that preserves the orientation, and suppose that $\rho(f)$ has the finite order $q$
in $\mathbb{T}$. If $\mu$ is a probability measure on $\mathbb{T}$ that is invariant under $f$, then $f^q(v)=v$ for almost every
$v\in\mathbb{T}$ and for every $v$ in the support of $\mu$. In particular, if $\mu$ is strictly positive, then $f^q$ is the identity.
:::

:::{prf:proof}
Let $\psi(v)=d(v,f^q(v))$. This is a continuous function, and $0\leq\psi\leq\frac12$ ({prf:ref}`prop-circle-metric`(3)). For every
$n\in\mathbb{N}$ the map $f^{nq}$ preserves $\mu$, and so the integral of $\psi$ is equal to the integral of
$\psi(f^{nq}(v))=d(f^{nq}(v),f^{(n+1)q}(v))$. By {prf:ref}`thm-periodic-points-and-rotation-numbers`(2) the sequence $(f^{nq}(v))$ converges
for every $v$, and so $\psi(f^{nq}(v))\to0$. By the dominated convergence theorem ({prf:ref}`thm-dominated-convergence`) the integral of
$\psi$ is $0$. So $\psi(v)=0$ for almost every $v$ ({prf:ref}`prop-rules-for-integrable-functions`(3)). The set of the points $v$ with
$\psi(v)>0$ is an open null set. So it contains no point of the support, and it is empty if $\mu$ is strictly positive.
:::

The next theorem is the corresponding statement on the line, for measures that are invariant under the translation by $1$.

:::{prf:theorem} Rational translation numbers and measures of full support
:label: thm-rational-translation-number-and-invariant-measure

Let $F\in\mathcal{H}$ with $\tau(F)=\frac pq$, where $p\in\mathbb{Z}$ and $q\geq1$ are integers. Suppose that there is a locally finite and
strictly positive measure on $\mathbb{R}$ that is invariant under $F$ and under the translation $T_1$. Then $F^q(x)=x+p$ for all
$x\in\mathbb{R}$.
:::

:::{prf:proof}
Let $\mu$ be such a measure, and let $G=T_{-p}\circ F^q$. By {prf:ref}`prop-rules-for-measure-preserving-maps`(1) and (4) the maps $F^q$ and
$T_{-p}=(T_1)^{-p}$ preserve $\mu$, and so does $G$. The map $G$ is strictly increasing. By {prf:ref}`thm-rational-translation-numbers`
there is $z\in\mathbb{R}$ with $G(z)=z$, and then $G(z+m)=z+m$ for all $m\in\mathbb{Z}$. Every $x\in\mathbb{R}$ lies between two of these
fixed points. So $G(x)=x$ by {prf:ref}`thm-monotone-measure-preserving-maps`(2).
:::

A rotation preserves the Haar measure of the circle, which is positive on every nonempty open set. Among the homeomorphisms that preserve
the orientation, those that become rotations after a change of the coordinate are characterised by an invariant measure of this kind.

:::{prf:theorem} Homeomorphisms that are conjugate to rotations
:label: thm-homeomorphisms-conjugate-to-rotations

Let $f$ be a homeomorphism of $\mathbb{T}$ onto itself that preserves the orientation, and let $u=\rho(f)$. The following are equivalent:

- (a) there is a homeomorphism $g$ of $\mathbb{T}$ onto itself that preserves the orientation and satisfies $g\circ f=R_u\circ g$;
- (b) $f$ preserves a finite and strictly positive measure on $\mathbb{T}$;
- (c) $f$ has a dense forward orbit, or $f^q$ is the identity for some $q\geq1$.
:::

:::{prf:proof}
(a) implies (b). Let $\lambda$ be the Haar measure on $\mathbb{T}$ with $\lambda(\mathbb{T})=1$. It is strictly positive
({prf:ref}`prop-haar-measure-properties`(1)), and it is preserved by $R_u$ ({prf:ref}`ex-measure-preserving-maps`(1)). We have
$g^{-1}\circ R_u=f\circ g^{-1}$. So $f$ preserves the image $\mu$ of $\lambda$ under $g^{-1}$, by
{prf:ref}`prop-images-of-invariant-measures`. The measure $\mu$ is finite, and it is strictly positive, because $g$ maps nonempty open sets
to nonempty open sets.

(b) implies (c). Let $\mu$ be a finite and strictly positive measure that is invariant under $f$. We may assume that $\mu(\mathbb{T})=1$. If
$u$ is rational, then $f^q$ is the identity for the order $q$ of $u$, by {prf:ref}`prop-invariant-measures-for-rational-rotation-numbers`.
Let $u$ be irrational, and suppose that $f$ has no dense forward orbit. Let $J$ be as in {prf:ref}`thm-poincare-classification`(3). Since
$f$ is bijective, $\mu(f^n(J))=\mu(J)>0$ for all $n\in\mathbb{N}$, and the sets $f^n(J)$ are pairwise disjoint. This is impossible, because
$\mu$ is finite.

(c) implies (a). Suppose first that $f$ has a dense forward orbit $\{f^n(v):n\in\mathbb{N}\}$. Then $u$ is irrational. Otherwise let $q$ be
the order of $u$. By {prf:ref}`thm-periodic-points-and-rotation-numbers`(2) the $q$ sequences $(f^{nq+j}(v))_{n\in\mathbb{N}}$ with
$0\leq j<q$ converge. So the forward orbit and the $q$ limits form a closed set, which is countable and therefore different from
$\mathbb{T}$, in contradiction to the density. So (a) holds by {prf:ref}`thm-poincare-classification`(2).

Suppose now that $f^q$ is the identity for some $q\geq1$. Let $F$ be a lift of $f$. By {prf:ref}`prop-maps-induced-on-the-circle`(2) there
is $p\in\mathbb{Z}$ with $F^q=T_p$, and $\tau(F)=\frac pq$ by {prf:ref}`cor-point-moved-by-an-integer`. Let

$$
G(x)=\frac1q\sum_{i=0}^{q-1}\Bigl(F^i(x)-\frac{ip}q\Bigr) .
$$

The map $G$ is continuous and strictly increasing, and $G(x+1)=G(x)+1$. So $G\in\mathcal{H}$ by
{prf:ref}`prop-injective-continuous-maps-of-degree-one`. Since $F^q(x)-p=x$, we have

$$
G(F(x))=\frac1q\sum_{i=1}^q\Bigl(F^i(x)-\frac{ip}q\Bigr)+\frac pq=G(x)+\frac pq .
$$

So the homeomorphism $g$ that $G$ induces satisfies $g\circ f=R_u\circ g$, because $u=\pi(\frac pq)$.
:::

The proof that (a) implies (b) applies to every homeomorphism $g$ of $\mathbb{T}$ onto itself and to every rotation. So if
$g\circ f=R_w\circ g$ for some $w\in\mathbb{T}$, where $g$ may reverse the orientation, then the three conditions hold.

The following homeomorphism has the same rotation number as the identity, and it is not conjugate to a rotation.

:::{prf:example} A homeomorphism with two fixed points
:label: ex-circle-homeomorphism-with-two-fixed-points

Let $0<k\leq1$, let $F(x)=x+\frac k{2\pi}\sin(2\pi x)$ for $x\in\mathbb{R}$, and let $f$ be the homeomorphism of $\mathbb{T}$ with the lift
$F$. It has the fixed points $0$ and $\pi(\frac12)$ and no other periodic points, and $\rho(f)=0$. For every $v\neq0$ the sequence
$(f^n(v))$ converges to $\pi(\frac12)$. The invariant probability measures of $f$ are the measures $s\,\delta_0+(1-s)\,\delta_{\pi(1/2)}$
with $0\leq s\leq1$. There is no homeomorphism $g$ of $\mathbb{T}$ onto itself with $g\circ f=R_w\circ g$ for some $w\in\mathbb{T}$.
:::

:::{prf:proof}
We have $F\in\mathcal{H}$ by {prf:ref}`ex-translation-numbers`(1). Since $|F(x)-x|<1$, the point $\pi(x)$ is a fixed point of $f$ if and
only if $\sin(2\pi x)=0$. So $\rho(f)=0$ by {prf:ref}`prop-rules-for-rotation-numbers`(5). By
{prf:ref}`thm-periodic-points-and-rotation-numbers`(2) with $q=1$ all periodic points are fixed points, and every sequence $(f^n(v))$
converges to a fixed point. If $0<x<\frac12$, then $x<F(x)<F(\frac12)=\frac12$, and if $\frac12<x<1$, then $\frac12<F(x)<x$. So the
sequences $(F^n(x))$ stay away from $0$ and $1$, and they converge to $\frac12$. By
{prf:ref}`prop-invariant-measures-for-rational-rotation-numbers` an invariant probability measure is concentrated on the two fixed points,
and conversely all these measures are invariant. If $g\circ f=R_w\circ g$, then $R_w$ has the fixed point $g(0)$. So $w=0$, and $f$ is the
identity, which is not the case.
:::

% history

Poincaré came to the rotation number in 1885 in the study of the curves that are defined by a differential equation on a torus without
singular points (Chapter XV of {cite}`Poincare1885Courbes`). The points at which a solution returns to a meridian are the orbit of a point
under a homeomorphism of the meridian that preserves the orientation (pp. 226–227 of {cite}`Poincare1885Courbes`). Poincaré leaves aside the
case of closed solutions and shows that the average length of the arcs between successive points of return has a limit, which is
incommensurable with the circumference (pp. 230–234 of {cite}`Poincare1885Courbes`). The points of return lie on the circle in the same
order as the numbers $\mu i-\lfloor\mu i\rfloor$ for an irrational number $\mu$ (p. 235 of {cite}`Poincare1885Courbes`). Either every
solution comes close to every point of the meridian, or the limit points of the points of return form a perfect set that contains no arc and
is the same for all solutions (pp. 236–240 of {cite}`Poincare1885Courbes`). This is the set $K$ of
{prf:ref}`prop-minimal-set-of-a-circle-homeomorphism`. If a point with the angle $\omega_0$ returns at the angle $\omega_1$, then in both
cases there is a continuous function $\theta$ with the period $2\pi$ such that
$\omega_1+\theta(\omega_1)=\omega_0+\theta(\omega_0)+2\pi\mu$, and in the second case $\omega+\theta(\omega)$ is constant on the arcs
outside the perfect set (pp. 238 and 240–241 of {cite}`Poincare1885Courbes`). This is the semiconjugacy in
{prf:ref}`thm-poincare-classification`. Poincaré states that the second case is compatible with the continuity and the monotonicity of the
map $\omega_0\mapsto\omega_1$, and leaves open whether it is possible for analytic maps, with the opinion that it is (p. 241 of
{cite}`Poincare1885Courbes`).

Bohl returned to the question in 1916 for the equation $\frac{ds}{dt}=\varphi(s,t)$ with a function $\varphi$ that has the period $1$ in
both variables. If the average growth $\mu$ of the solutions is irrational, then all solutions have the form $s=\mu t+c+f(t,\mu t+c)$ with a
continuous function $f$ that is periodic in both variables if and only if one of them is dense on the torus; the continuity of $\varphi$ and
a Lipschitz condition are not sufficient for this, which is said without an example (pp. 321–322 of {cite}`Bohl1916`). Herman ascribes
examples of homeomorphisms with an irrational rotation number that are not conjugate to a rotation to Denjoy and to Bohl, without naming a
work of Bohl (p. 25 of {cite}`Herman1979`).

Kneser treated the homeomorphisms of a closed curve onto itself in 1924. One that reverses the orientation has two fixed points (p. 142 of
{cite}`Kneser1924`). For one that preserves the orientation, a rational value of the number $c$ that is attached to a lift means that there
is a periodic point, and for irrational $c$ the homeomorphism becomes a rotation if at most countably many intervals are regarded as points
(pp. 143–144 of {cite}`Kneser1924`).

Denjoy took up the question of Poincaré in a paper of 1932. The rotation number is rational if and only if there is a closed solution, all
other solutions then approach closed ones, and for irrational values there are only the two cases of Poincaré (Sections 7–9, pp. 339–344 of
{cite}`Denjoy1932`). For every perfect set without arcs on the circle Denjoy constructs a return map for which it is the set of the limit
points (Section 15, pp. 348–349 of {cite}`Denjoy1932`), and also return maps of this kind with a continuous derivative (Section 18, p. 352
of {cite}`Denjoy1932`). The main theorem of the paper is that the second case is impossible for an equation
$\frac{d\theta}{d\varphi}=A(\varphi,\theta)$ if the total variation of $\frac{\partial A}{\partial\theta}$ in $\theta$ is bounded uniformly
in $\varphi$, in particular if $A$ is analytic (p. 335 of {cite}`Denjoy1932`).

In the same year Carleman proved, for a homeomorphism of the circle that preserves the orientation, that the averages of a continuous
function $G$ along every orbit converge (pp. 478–480 of {cite}`Carleman1932`). A note of Denjoy treats the case without periodic points. The
limit then does not depend on the orbit, and it is equal to $\frac1{2\pi}\int_0^{2\pi}G(\varphi(\omega))\,d\omega$ with an increasing
function $\varphi$ that carries the rotation to the homeomorphism (pp. 934–935 of {cite}`Denjoy1932Caracteristiques`). This is the integral
for the invariant measure of {prf:ref}`thm-invariant-measure-of-a-circle-homeomorphism`. In 1961 Furstenberg proved the theorem in the
language of invariant measures: a homeomorphism of the circle for which no power has a fixed point has exactly one invariant probability
measure (Theorem 1.3, pp. 576–577 of {cite}`Furstenberg1961`). The proof carries the homeomorphism to an irrational rotation by means of the
distribution function of an invariant measure, and the paper remarks that the result follows from known facts on the transformations of the
circle (p. 576 of {cite}`Furstenberg1961`). Herman ascribes the theorem to Carleman, Denjoy, and Furstenberg (pp. 19 and 28 of
{cite}`Herman1979`). In the book of Walters it is stated together with the semiconjugacy (Theorem 6.18, pp. 159–160 of {cite}`Walters1982`).

In 1935 van Kampen gave a simplified account that is restricted to the homeomorphisms of a simple closed curve, without the curves on the
torus. A homeomorphism that reverses the orientation has exactly two fixed points and is then left aside (p. 142 of
{cite}`VanKampen1935Curve`). For the others van Kampen proves that the rotation number is irrational if and only if no power of the
homeomorphism has a fixed point, and, for irrational values, the two cases of Poincaré together with the transformation into a rotation,
which in the second case is preceded by the contraction of countably many segments to points (pp. 143–146 of {cite}`VanKampen1935Curve`).

Herman's memoir of 1979 contains a systematic account. It starts from an invariant probability measure and obtains the existence of the
translation number together with the formula of {prf:ref}`thm-mean-displacement` for homeomorphisms (Chapter II, 2.3–2.6, pp. 20–21 of
{cite}`Herman1979`). It has the criterion that a homeomorphism with the translation number $\frac pq$ is conjugate to a translation if and
only if its $q$th iterate is $T_p$, with the mean that is used in the proof of {prf:ref}`thm-homeomorphisms-conjugate-to-rotations` (Chapter
II, 6, p. 25 of {cite}`Herman1979`). For irrational translation numbers the semiconjugacy with the translation is constructed as the
distribution function of an invariant probability measure, it is a homeomorphism if and only if the support of the measure is the whole
circle, and otherwise the support is a Cantor set and the only minimal set (Chapter II, 7.1–7.2.3, pp. 25–26 of {cite}`Herman1979`). For one
homeomorphism with an irrational rotation number, a supremum over all powers gives the semiconjugacy with a rotation in Ghys's survey of
2001 (pp. 353–354 of {cite}`Ghys2001`) and in the book of Navas (pp. 34–35 of {cite}`Navas2011`). The invariant probability measures of a
homeomorphism that preserves the orientation are described by Ghys (pp. 384–385 of {cite}`Ghys2001`) and by Navas (Section 2.2.2, pp. 37–38
of {cite}`Navas2011`). Both show that the rotation number is a homomorphism on the group of those homeomorphisms that preserve the
orientation and a given probability measure.

% formalisation-note

The formalisation links on this page point to Tau Ceti. The file `TauCeti/Topology/Instances/AddCircle/Lift.lean` treats the lifts of the
maps of the circle. It contains the main part of {prf:ref}`thm-lifts-of-circle-homeomorphisms`, to which
{prf:ref}`prop-injective-continuous-maps-of-degree-one` adds that the lift is invertible, and parts of
{prf:ref}`prop-maps-induced-on-the-circle`. The degree of a homeomorphism of the unit circle in the complex plane, which tells whether it
preserves the orientation, is defined in a separate file. {prf:ref}`thm-rational-translation-number-and-invariant-measure` is in
`TauCeti/Dynamics/Circle/RotationNumber/InvariantMeasure.lean`. All these files are by the Tau Ceti contributors. In Mathlib and in Tau Ceti
the rotation number of a homeomorphism of the circle is not defined in general; Tau Ceti has a rotation number for the invariant graphs of
convex billiards, as the translation number of a lift. So the results that need the rotation number, among them Poincaré's classification
theorem, the minimal set, and the uniqueness of the invariant measure, are not formalised there, and neither is the formula for the mean
displacement ({prf:ref}`thm-mean-displacement`).
