(sec-rotation-numbers)=
# Rotation numbers

The rotation number of a homeomorphism of the circle that preserves the orientation is the average angle by which the homeomorphism turns
the points of the circle. The average is taken along an orbit, and it is the same for all orbits. For example, the rotation by a third of
the full turn has the rotation number $\frac13$. A homeomorphism that moves some points by more than this and other points by less may have
the rotation number $\frac13$ as well, and then it has an orbit with three points, as the rotation has. If the rotation number is
irrational, then no point is periodic, and the homeomorphism becomes the rotation by this angle after certain arcs, possibly none, are
shrunk to points.

To count full turns, one lifts the homeomorphism to a map $F$ of the real line with $F(x+1)=F(x)+1$. The average displacement of $F$ is a
real number, the translation number of $F$, and the rotation number is its class modulo $1$. A monotone map of degree one is a nondecreasing
map $F\colon\mathbb{R}\to\mathbb{R}$ with $F(x+1)=F(x)+1$ for all $x$. Every such map has a translation number, also if it is not continuous
or not injective.

This page contains, as its main results, the existence of the translation number of a monotone map of degree one
({prf:ref}`thm-existence-of-the-translation-number`); its invariance under semiconjugacies
({prf:ref}`thm-semiconjugate-maps-have-equal-translation-numbers`); the theorem that a continuous monotone map of degree one has the
translation number $\frac pq$ if and only if its $q$th iterate moves some point by exactly $p$
({prf:ref}`thm-rational-translation-numbers`); the continuity of the translation number at continuous maps
({prf:ref}`thm-continuity-of-the-translation-number`); the semiconjugacy of every monotone map of degree one to the translation by its
translation number ({prf:ref}`thm-semiconjugacy-with-a-translation`); and Poincaré's classification of the homeomorphisms of the circle that
preserve the orientation and have an irrational rotation number ({prf:ref}`thm-poincare-classification`).

It also contains the definition of the monotone maps of degree one and the rules for them ({prf:ref}`def-monotone-degree-one-map` and
{prf:ref}`prop-rules-for-degree-one-maps`); the comparison of their iterates with integral translations
({prf:ref}`prop-iterates-and-integral-translations`); a characterisation of the continuous ones and of the invertible ones
({prf:ref}`prop-continuous-degree-one-maps` and {prf:ref}`prop-injective-continuous-maps-of-degree-one`); the maps of the circle that they
induce ({prf:ref}`prop-maps-induced-on-the-circle`); the lifts of the homeomorphisms of the circle, and the homeomorphisms that preserve the
orientation ({prf:ref}`thm-lifts-of-circle-homeomorphisms` and {prf:ref}`def-orientation-preserving-circle-homeomorphism`); the definition
of the translation number and the rules for it ({prf:ref}`def-translation-number` and {prf:ref}`prop-orbits-at-bounded-distance` and
{prf:ref}`prop-rules-for-translation-numbers`); the comparison of the translation number with integers, its value if an iterate moves a
point by an integer, and the bound $1$ for the distance between $F^n(x)-x$ and $n$ times the translation number of $F$
({prf:ref}`prop-translation-number-and-integers`, {prf:ref}`cor-point-moved-by-an-integer`, and {prf:ref}`prop-displacement-bound`); the
extreme values of the displacement of a continuous map, the existence of a point that the map moves by its translation number, and the
consequences for strict bounds and for integral values ({prf:ref}`prop-extreme-values-of-the-displacement`,
{prf:ref}`thm-point-moved-by-the-translation-number`, and Corollaries {prf:ref}`cor-strict-bounds-for-the-displacement` and
{prf:ref}`cor-integral-translation-numbers`); the strict comparison of two continuous maps, one of which has an irrational translation
number ({prf:ref}`thm-strict-comparison-of-translation-numbers`); the translation numbers of the maps $x\mapsto F(x)+t$ for a continuous map
$F$ ({prf:ref}`thm-translation-numbers-of-translates`); a common semiconjugacy for two actions of a group with equal translation numbers
({prf:ref}`thm-actions-with-equal-translation-numbers`); the definition of the rotation number and the rules for it
({prf:ref}`def-rotation-number` and {prf:ref}`prop-rules-for-rotation-numbers`); its relation to periodic points
({prf:ref}`thm-periodic-points-and-rotation-numbers`); homeomorphisms with an irrational rotation number and without dense orbits
({prf:ref}`prop-homeomorphisms-without-dense-orbits`); the translation number as an integral with respect to an invariant measure
({prf:ref}`thm-mean-displacement`); the maps with a rational translation number and an invariant measure of full support
({prf:ref}`thm-rational-translation-number-and-invariant-measure`); a characterisation of the homeomorphisms that are conjugate to rotations
({prf:ref}`thm-homeomorphisms-conjugate-to-rotations`); and examples ({prf:ref}`ex-translation-numbers`).

**Conventions.** The notation is that of [](#sec-circle-group) and [](#sec-circle-rotations). In particular
$\mathbb{T}=\mathbb{R}/\mathbb{Z}$ is the circle, $\pi\colon\mathbb{R}\to\mathbb{T}$ is the projection, $d$ is the invariant metric of
$\mathbb{T}$ ({prf:ref}`prop-circle-metric`), and $R_u$ is the rotation of $\mathbb{T}$ by $u$. For $x\in\mathbb{R}$ let $\lfloor x\rfloor$
be the greatest integer $k\leq x$, and let $\lceil x\rceil$ be the least integer $k\geq x$. We have $\mathbb{N}=\{0,1,2,\dots\}$, and $f^n$
is the $n$th iterate of a map $f$ of a set into itself, with $f^0$ the identity. If $f$ is bijective, $f^{-n}$ is the $n$th iterate of
$f^{-1}$. A map $F\colon\mathbb{R}\to\mathbb{R}$ is nondecreasing if $x\leq y$ implies $F(x)\leq F(y)$.

(sec-rn-maps)=
## Monotone maps of degree one

A homeomorphism of the circle that preserves the orientation comes from an increasing map of the line that commutes with the translation by
$1$. It is useful to study all nondecreasing maps with this property at once, because limits and suprema of such maps have it as well, even
if they are no longer continuous or injective.

:::{prf:definition} Monotone maps of degree one
:label: def-monotone-degree-one-map

1. A *monotone map of degree one* is a nondecreasing map $F\colon\mathbb{R}\to\mathbb{R}$ with $F(x+1)=F(x)+1$ for all $x\in\mathbb{R}$. The
   set of these maps is denoted by $\mathcal{M}$, and the set of the homeomorphisms of $\mathbb{R}$ onto itself that belong to $\mathcal{M}$
   is denoted by $\mathcal{H}$.
1. The *displacement* of $F\in\mathcal{M}$ is the function $\varphi_F\colon\mathbb{R}\to\mathbb{R}$ with $\varphi_F(x)=F(x)-x$.
1. For $a\in\mathbb{R}$ the *translation* by $a$ is the map $T_a\in\mathcal{H}$ with $T_a(x)=x+a$.
1. For $F,G\in\mathcal{M}$ we write $F\leq G$ if $F(x)\leq G(x)$ for all $x\in\mathbb{R}$.
:::

A map in $\mathcal{M}$ need not be continuous. For example, $x\mapsto\lfloor x\rfloor$ belongs to $\mathcal{M}$. The set $\mathcal{H}$ is
the group of {prf:ref}`ex-translation-number`.

The displacement of a map in $\mathcal{M}$ is constant up to an error that is less than $1$, and under composition displacements add up with
an error that is less than $1$ as well. These two estimates, items (2) and (3) of the next proposition, are the reason why the average
displacement exists.

:::{prf:proposition} Rules for monotone maps of degree one
:label: prop-rules-for-degree-one-maps

Let $F,G\in\mathcal{M}$.

1. The composition $F\circ G$ belongs to $\mathcal{M}$, and so does the iterate $F^n$ for every $n\in\mathbb{N}$. We have $F(x+m)=F(x)+m$
   for all $x\in\mathbb{R}$ and $m\in\mathbb{Z}$, and the displacement $\varphi_F$ has the period $1$.
1. We have $|\varphi_F(x)-\varphi_F(y)|<1$ for all $x,y\in\mathbb{R}$.
1. We have $|\varphi_{F\circ G}(x)-\varphi_F(x)-\varphi_G(x)|<1$ for all $x\in\mathbb{R}$.
1. Let $\varepsilon\geq0$, and let $F(x)+\varepsilon\leq G(x)$ for all $x\in\mathbb{R}$. Then $F^n(x)+\varepsilon\leq G^n(x)$ for all
   $x\in\mathbb{R}$ and $n\geq1$. In particular $F\leq G$ implies $F^n\leq G^n$.
:::

:::{prf:proof}
(1) The first claim is clear. The second one follows by induction for $m\geq0$, and for $m<0$ from the case of $-m$ and the point $x+m$. So
$\varphi_F(x+1)=\varphi_F(x)$.

(2) By (1) we may assume that $x\leq y<x+1$. Then $F(x)\leq F(y)\leq F(x)+1$, and so $\varphi_F(y)-\varphi_F(x)=F(y)-F(x)-(y-x)$ lies
between $-(y-x)$ and $1-(y-x)$. The first number is greater than $-1$, and the second one is less than $1$ if $y>x$. For $y=x$ the
difference is $0$.

(3) We have $\varphi_{F\circ G}(x)=\varphi_F(G(x))+\varphi_G(x)$, and so the claim follows from (2).

(4) For $n=1$ this is the hypothesis. If it holds for $n$, then $F^{n+1}(x)+\varepsilon\leq G(F^n(x))\leq G(G^n(x))=G^{n+1}(x)$.
:::

Let $F(x)\leq x+m$ with an integer $m$. Then $F^{n+1}(x)\leq F^n(x+m)=F^n(x)+m$, and so every later step on the orbit of $x$ is at most $m$
as well. In this way the comparison of a map with an integral translation at one point passes to the iterates. This can fail for numbers $m$
that are not integers; see {prf:ref}`ex-translation-numbers`(2).

:::{prf:proposition} Iterates and integral translations
:label: prop-iterates-and-integral-translations

Let $F\in\mathcal{M}$, $x\in\mathbb{R}$, $m\in\mathbb{Z}$, and $n\geq1$. Then $F^n(x)<x+nm$ if and only if $F(x)<x+m$. The same holds with
$\leq$, $=$, $\geq$, or $>$ in place of $<$ in both inequalities.
:::

:::{prf:proof}
Let $F(x)<x+m$. If $F^n(x)<x+nm$, then $F^{n+1}(x)\leq F(x+nm)=F(x)+nm<x+(n+1)m$ by {prf:ref}`prop-rules-for-degree-one-maps`(1). So
$F^n(x)<x+nm$ for all $n\geq1$ by induction. In the same way $F(x)>x+m$ implies $F^n(x)>x+nm$, and $F(x)=x+m$ implies $F^n(x)=x+nm$. Exactly
one of these three cases occurs, and so all the equivalences follow.
:::

A nondecreasing map of the line is discontinuous only where it jumps over some values. So the values of a map in $\mathcal{M}$ tell whether
it is continuous.

:::{prf:proposition} Continuous and invertible maps
:label: prop-continuous-degree-one-maps

Let $F\in\mathcal{M}$.

1. The map $F$ is continuous if and only if it is surjective.
1. The following are equivalent: $F$ is bijective; $F\in\mathcal{H}$; there is $G\in\mathcal{M}$ such that $F\circ G$ and $G\circ F$ are the
   identity. So $\mathcal{H}$ is a group under composition.
:::

:::{prf:proof}
(1) We have $F(m)=F(0)+m$ for $m\in\mathbb{Z}$, so $F$ has arbitrarily small and arbitrarily large values. If $F$ is continuous, it is
surjective by the intermediate value theorem ({prf:ref}`thm-intermediate-value-order`(2)). If $F$ is surjective, it is continuous by
{prf:ref}`prop-monotone-dense-image`(1).

(2) If $F$ is bijective, then it is strictly increasing, and it is a homeomorphism by {prf:ref}`prop-monotone-dense-image`(2). If
$F\in\mathcal{H}$, then $F$ is strictly increasing, and so is $G=F^{-1}$. From $F(G(y)+1)=y+1$ we get $G(y+1)=G(y)+1$, so $G\in\mathcal{M}$.
A map with an inverse is bijective.
:::

For continuous maps it is enough to know that they are injective, and the monotonicity follows.

:::{prf:proposition} Injective continuous maps
:label: prop-injective-continuous-maps-of-degree-one

Let $E\colon\mathbb{R}\to\mathbb{R}$ be an injective continuous map with $E(x+1)=E(x)+1$ for all $x\in\mathbb{R}$. Then $E\in\mathcal{H}$.
:::

:::{prf:proof}
By {prf:ref}`thm-injective-continuous-order` the map $E$ is strictly increasing or strictly decreasing, and it is not decreasing, because
$E(1)=E(0)+1$. So $E\in\mathcal{M}$, and $E$ is surjective by {prf:ref}`prop-continuous-degree-one-maps`(1). Hence $E\in\mathcal{H}$ by
{prf:ref}`prop-continuous-degree-one-maps`(2).
:::

The elements of $\mathcal{M}$ describe maps of the circle: if $F\in\mathcal{M}$, then $\pi(F(x))$ depends only on $\pi(x)$.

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

(sec-rn-translation)=
## The translation number

The displacement of a map in $\mathcal{M}$ depends in general on the point. Its average along an orbit does not.

:::{prf:theorem} Existence of the translation number
:label: thm-existence-of-the-translation-number

Let $F\in\mathcal{M}$. There is a real number $\tau$ such that

$$
\lim_{n\to\infty}\frac{F^n(x)-x}n=\tau\qquad\text{for every }x\in\mathbb{R}.
$$
:::

:::{prf:proof}
Let $x\in\mathbb{R}$, and let $a_n=F^n(x)-x$. This is the displacement of $F^n$ at $x$. By {prf:ref}`prop-rules-for-degree-one-maps`(3),
applied to $F^m$ and $F^n$, we have $|a_{m+n}-a_m-a_n|<1$ for all $m,n\geq1$. By induction on $m$ this gives $|a_{mn}-ma_n|<m$. We divide by
$mn$, and then we exchange $m$ and $n$, and obtain

$$
\Bigl|\frac{a_{mn}}{mn}-\frac{a_n}n\Bigr|<\frac1n\qquad\text{and}\qquad\Bigl|\frac{a_{mn}}{mn}-\frac{a_m}m\Bigr|<\frac1m .
$$

So the numbers $\frac{a_m}m$ and $\frac{a_n}n$ differ by less than $\frac1m+\frac1n$. Hence the sequence $(\frac{a_n}n)$ is a Cauchy
sequence, and it converges. For another point $y$ the displacements of $F^n$ at $x$ and at $y$ differ by less than $1$, by
{prf:ref}`prop-rules-for-degree-one-maps`(2). So the limit is the same for $y$.
:::

:::{prf:definition} Translation number
:label: def-translation-number

The *translation number* of $F\in\mathcal{M}$ is the number $\tau(F)=\lim_{n\to\infty}\frac1n(F^n(x)-x)$, where $x$ is any real number.
:::

For $x=0$ the definition gives $\tau(F)=\lim_{n\to\infty}\frac1nF^n(0)$. So for $F\in\mathcal{H}$ this is the translation number of
{prf:ref}`ex-translation-number`. A bounded change of the numbers $F^n(0)$ does not matter for this limit.

:::{prf:proposition} Orbits at a bounded distance
:label: prop-orbits-at-bounded-distance

Let $F,G\in\mathcal{M}$. If the sequence $(F^n(0)-G^n(0))_{n\in\mathbb{N}}$ is bounded, then $\tau(F)=\tau(G)$.
:::

:::{prf:proof}
The numbers $\frac1n(F^n(0)-G^n(0))$ converge to $\tau(F)-\tau(G)$ by the definition, and they converge to $0$ if the sequence is bounded.
:::

:::{prf:proposition} Rules for translation numbers
:label: prop-rules-for-translation-numbers

Let $F,G\in\mathcal{M}$.

1. We have $\tau(T_a)=a$ for every $a\in\mathbb{R}$. In particular the identity has the translation number $0$.
1. If $F\circ G=G\circ F$, then $\tau(F\circ G)=\tau(F)+\tau(G)$. In particular $\tau(T_m\circ F)=\tau(F)+m$ for every $m\in\mathbb{Z}$.
1. We have $\tau(F^n)=n\,\tau(F)$ for every $n\in\mathbb{N}$. If $F\in\mathcal{H}$, this holds for every $n\in\mathbb{Z}$.
1. If $F\leq G$, then $\tau(F)\leq\tau(G)$. In particular, if $a\leq F(x)-x\leq b$ for all $x\in\mathbb{R}$, then $a\leq\tau(F)\leq b$.
:::

:::{prf:proof}
(1) We have $(T_a)^n(x)-x=na$.

(2) If $F$ and $G$ commute, then $(F\circ G)^n=F^n\circ G^n$. By {prf:ref}`prop-rules-for-degree-one-maps`(3) the displacement of this map
at $x$ differs by less than $1$ from the sum of the displacements of $F^n$ and $G^n$ at $x$. We divide by $n$ and let $n$ tend to infinity.
The map $T_m$ commutes with $F$ by {prf:ref}`prop-rules-for-degree-one-maps`(1), and $\tau(T_m)=m$ by (1).

(3) For $n\in\mathbb{N}$ this follows from (1) and (2) by induction. If $F\in\mathcal{H}$, then $F$ and $F^{-1}$ commute, and so
$\tau(F)+\tau(F^{-1})=0$. The claim for $n<0$ follows from the claim for $-n$ and $F^{-1}$.

(4) By {prf:ref}`prop-rules-for-degree-one-maps`(4) we have $F^n(0)\leq G^n(0)$ for $n\geq1$. In the second claim $T_a\leq F\leq T_b$.
:::

The formula in {prf:ref}`prop-rules-for-translation-numbers`(2) can fail for maps that do not commute. In
{prf:ref}`ex-translation-number`(3) two maps with the translation number $0$ have a composition with the translation number $1$.

:::{prf:proposition} The translation number and integers
:label: prop-translation-number-and-integers

Let $F\in\mathcal{M}$ and $m\in\mathbb{Z}$.

1. If $F(x)\leq x+m$ for some $x\in\mathbb{R}$, then $\tau(F)\leq m$. If $F(x)\geq x+m$ for some $x\in\mathbb{R}$, then $\tau(F)\geq m$. In
   particular, if $F(x)=x+m$ for some $x\in\mathbb{R}$, then $\tau(F)=m$.
1. If $\tau(F)<m$, then $F(x)<x+m$ for all $x\in\mathbb{R}$. If $\tau(F)>m$, then $F(x)>x+m$ for all $x\in\mathbb{R}$.
:::

:::{prf:proof}
(1) If $F(x)\leq x+m$, then $F^n(x)-x\leq nm$ for all $n\geq1$ by {prf:ref}`prop-iterates-and-integral-translations`. We divide by $n$ and
let $n$ tend to infinity. The second claim follows in the same way.

(2) This is the contraposition of (1).
:::

:::{prf:corollary} A point that an iterate moves by an integer
:label: cor-point-moved-by-an-integer

Let $F\in\mathcal{M}$, and let $p\in\mathbb{Z}$ and $q\geq1$ be integers. If $F^q(x)=x+p$ for some $x\in\mathbb{R}$, then
$\tau(F)=\frac pq$.
:::

:::{prf:proof}
We have $\tau(F^q)=p$ by {prf:ref}`prop-translation-number-and-integers`(1), and $\tau(F^q)=q\,\tau(F)$ by
{prf:ref}`prop-rules-for-translation-numbers`(3).
:::

By {prf:ref}`prop-translation-number-and-integers` one value of the displacement gives a bound for the translation number, and the
translation number gives bounds for all values of the displacement. If item (2) is applied to the iterates, it becomes a sharper form of
{prf:ref}`thm-existence-of-the-translation-number`.

:::{prf:proposition} Bounds for the displacement
:label: prop-displacement-bound

Let $F\in\mathcal{M}$.

1. For every $x\in\mathbb{R}$ we have $\lceil\tau(F)\rceil-1<F(x)-x<\lfloor\tau(F)\rfloor+1$.
1. For all $x\in\mathbb{R}$ and $n\in\mathbb{N}$ we have $|F^n(x)-x-n\,\tau(F)|<1$. In particular the convergence in
   {prf:ref}`thm-existence-of-the-translation-number` is uniform in $x$.
:::

:::{prf:proof}
(1) The integers $\lfloor\tau(F)\rfloor+1$ and $\lceil\tau(F)\rceil-1$ are greater and less than $\tau(F)$. So the claim follows from
{prf:ref}`prop-translation-number-and-integers`(2).

(2) By (1) the displacement of $F$ differs from $\tau(F)$ by less than $1$ at every point. We apply this to $F^n$, which has the translation
number $n\,\tau(F)$ by {prf:ref}`prop-rules-for-translation-numbers`(3).
:::

Let $F,G\in\mathcal{M}$ with $\tau(F)=\tau(G)$. By {prf:ref}`prop-displacement-bound`(2) the numbers $F^n(x)$ and $G^n(x)$ differ by less
than $2$ for all $x\in\mathbb{R}$ and $n\in\mathbb{N}$. So the converse of {prf:ref}`prop-orbits-at-bounded-distance` holds as well. For the
translations $G=T_t$ this says that $\tau(F)$ is the only number $t$ for which the sequence $(F^n(0)-nt)_{n\in\mathbb{N}}$ is bounded.

Let $F,G\in\mathcal{M}$. A *semiconjugacy* from $F$ to $G$ is a map $H\in\mathcal{M}$ with $H\circ F=G\circ H$. It carries the orbits of $F$
to orbits of $G$, and it need be neither continuous nor injective. Since its displacement is bounded, it does not change the averages along
the orbits.

:::{prf:theorem} Invariance under semiconjugacies
:label: thm-semiconjugate-maps-have-equal-translation-numbers

Let $F,G,H\in\mathcal{M}$ with $H\circ F=G\circ H$. Then $\tau(F)=\tau(G)$. In particular $\tau(H\circ F\circ H^{-1})=\tau(F)$ for all
$F\in\mathcal{M}$ and $H\in\mathcal{H}$.
:::

:::{prf:proof}
By induction $H\circ F^n=G^n\circ H$ for all $n\in\mathbb{N}$, and so

$$
F^n(0)+\varphi_H(F^n(0))=H(F^n(0))=G^n(H(0)) .
$$

By {prf:ref}`prop-rules-for-degree-one-maps`(2) the function $\varphi_H$ is bounded, and the displacements of $G^n$ at the points $H(0)$ and
$0$ differ by less than $1$, so that $|G^n(H(0))-G^n(0)|<|H(0)|+1$. Hence the sequence $(F^n(0)-G^n(0))$ is bounded, and the first claim
follows from {prf:ref}`prop-orbits-at-bounded-distance`. In the second claim $G=H\circ F\circ H^{-1}$.
:::

(sec-rn-continuous)=
## Continuous maps

If $F$ is continuous, then its translation number is not only an average of displacements, but the displacement of a point. This connects
the translation number with fixed points and, for the iterates of $F$, with periodic points.

:::{prf:proposition} Extreme values of the displacement
:label: prop-extreme-values-of-the-displacement

Let $F\in\mathcal{M}$ be continuous. Then the displacement $\varphi_F$ has a least and a greatest value on $\mathbb{R}$.
:::

:::{prf:proof}
By {prf:ref}`prop-rules-for-degree-one-maps`(1) the values of $\varphi_F$ are its values on $[0,1]$. So the claim follows from
{prf:ref}`thm-extreme-values`.
:::

:::{prf:theorem} A point moved by the translation number
:label: thm-point-moved-by-the-translation-number

Let $F\in\mathcal{M}$ be continuous. Then there is $x\in\mathbb{R}$ with $F(x)=x+\tau(F)$.
:::

:::{prf:proof}
By {prf:ref}`prop-extreme-values-of-the-displacement` the displacement $\varphi_F$ has a least value $a$ and a greatest value $b$, and
$a\leq\tau(F)\leq b$ by {prf:ref}`prop-rules-for-translation-numbers`(4). By the intermediate value theorem
({prf:ref}`thm-intermediate-value-order`(2)) the number $\tau(F)$ is a value of $\varphi_F$.
:::

If $F(x)\leq x+z$ for all $x$, then $\tau(F)\leq z$ by {prf:ref}`prop-rules-for-translation-numbers`(4). For continuous maps strict
inequalities are preserved as well.

:::{prf:corollary} Strict bounds for the displacement
:label: cor-strict-bounds-for-the-displacement

Let $F\in\mathcal{M}$ be continuous, and let $z\in\mathbb{R}$. If $F(x)<x+z$ for all $x\in\mathbb{R}$, then $\tau(F)<z$. If $F(x)>x+z$ for
all $x\in\mathbb{R}$, then $\tau(F)>z$.
:::

:::{prf:proof}
Let $x_0$ be a point with $F(x_0)=x_0+\tau(F)$ ({prf:ref}`thm-point-moved-by-the-translation-number`). In the first case
$x_0+\tau(F)<x_0+z$, and in the second case $x_0+\tau(F)>x_0+z$.
:::

:::{prf:corollary} Integral translation numbers
:label: cor-integral-translation-numbers

Let $F\in\mathcal{M}$ be continuous, and let $m\in\mathbb{Z}$.

1. We have $\tau(F)=m$ if and only if $F(x)=x+m$ for some $x\in\mathbb{R}$.
1. We have $\tau(F)<m$ if and only if $F(x)<x+m$ for all $x\in\mathbb{R}$, and $\tau(F)>m$ if and only if $F(x)>x+m$ for all
   $x\in\mathbb{R}$.

In particular $\tau(F)=0$ if and only if $F$ has a fixed point.
:::

:::{prf:proof}
(1) If $\tau(F)=m$, then $F(x)=x+m$ for the point $x$ in {prf:ref}`thm-point-moved-by-the-translation-number`. The converse is part of
{prf:ref}`prop-translation-number-and-integers`(1).

(2) The implications from the right to the left are {prf:ref}`cor-strict-bounds-for-the-displacement`, and those from the left to the right
are {prf:ref}`prop-translation-number-and-integers`(2).
:::

The converse of {prf:ref}`cor-strict-bounds-for-the-displacement` holds for integers $z$, but it can fail for other numbers; see
{prf:ref}`ex-translation-numbers`(2). For a fraction with the denominator $q$ one passes to the $q$th iterate.

:::{prf:theorem} Rational translation numbers
:label: thm-rational-translation-numbers

Let $F\in\mathcal{M}$ be continuous, and let $p\in\mathbb{Z}$ and $q\geq1$ be integers. We have $\tau(F)=\frac pq$ if and only if
$F^q(x)=x+p$ for some $x\in\mathbb{R}$.
:::

:::{prf:proof}
If $F^q(x)=x+p$ for some $x$, then $\tau(F)=\frac pq$ by {prf:ref}`cor-point-moved-by-an-integer`. Conversely let $\tau(F)=\frac pq$. The
map $F^q\in\mathcal{M}$ is continuous, and $\tau(F^q)=q\,\tau(F)=p$ by {prf:ref}`prop-rules-for-translation-numbers`(3). So $F^q(x)=x+p$ for
some $x$ by {prf:ref}`thm-point-moved-by-the-translation-number`.
:::

The integers $p$ and $q$ need not be coprime. If $p=cp'$ and $q=cq'$ with an integer $c\geq1$, and if $F^q(x)=x+p$, then already
$F^{q'}(x)=x+p'$, by {prf:ref}`prop-iterates-and-integral-translations` for the map $T_{-p'}\circ F^{q'}$, its $c$th iterate, and the
integer $0$.

(sec-rn-dependence)=
## Dependence on the map

The iterates of two maps that are close to each other can move far apart. The bound in {prf:ref}`prop-displacement-bound`(2), which is the
same for all maps, shows that the translation number is continuous nevertheless.

:::{prf:theorem} Continuity of the translation number
:label: thm-continuity-of-the-translation-number

Let $F\in\mathcal{M}$ be continuous, and let $F_1,F_2,\dots$ be elements of $\mathcal{M}$ with $F_k(x)\to F(x)$ for every $x\in\mathbb{R}$.
Then $\tau(F_k)\to\tau(F)$.
:::

:::{prf:proof}
We show by induction that $F_k^n(0)\to F^n(0)$ as $k\to\infty$ for every $n\in\mathbb{N}$. This is clear for $n=0$. Suppose that
$y_k=F_k^n(0)$ converges to $y=F^n(0)$, and let $\varepsilon>0$. Since $F$ is continuous, there is $\delta>0$ with
$F(y)-\varepsilon<F(y-\delta)$ and $F(y+\delta)<F(y)+\varepsilon$. If $k$ is large, then $y-\delta\leq y_k\leq y+\delta$, and therefore

$$
F_k(y-\delta)\leq F_k(y_k)\leq F_k(y+\delta) .
$$

The outer terms converge to $F(y-\delta)$ and $F(y+\delta)$. So $|F_k(y_k)-F(y)|<\varepsilon$ for all large $k$, which proves the claim for
$n+1$.

Let $n\geq1$. For all large $k$ we have $|F_k^n(0)-F^n(0)|<1$. The numbers $F_k^n(0)$ and $F^n(0)$ differ by less than $1$ from
$n\,\tau(F_k)$ and $n\,\tau(F)$, by {prf:ref}`prop-displacement-bound`(2). So $|\tau(F_k)-\tau(F)|<\frac3n$ for all large $k$. Since $n$ is
arbitrary, the theorem follows.
:::

In particular $\tau$ is a continuous function on the set of the continuous elements of $\mathcal{M}$ with the metric $\sup_x|F(x)-G(x)|$.
The maps $F_k$ in the theorem need not be continuous. If the limit $F$ is not continuous, the conclusion can fail, even for uniform
convergence; see {prf:ref}`ex-translation-numbers`(4).

By {prf:ref}`prop-rules-for-translation-numbers`(4) the translation number is a nondecreasing function of the map. It is not strictly
increasing: if $F(x)<G(x)$ for all $x$, and if both maps have fixed points, then $\tau(F)=\tau(G)=0$. For continuous maps the two numbers
can be equal only if they are rational.

:::{prf:theorem} Strict comparison at irrational values
:label: thm-strict-comparison-of-translation-numbers

Let $F,G\in\mathcal{M}$ be continuous maps with $F(x)<G(x)$ for all $x\in\mathbb{R}$. If one of the numbers $\tau(F)$ and $\tau(G)$ is
irrational, then $\tau(F)<\tau(G)$.
:::

:::{prf:proof}
The function $G-F$ is continuous and positive, and it has the period $1$. So it has a least value $\varepsilon>0$
({prf:ref}`thm-extreme-values`). By {prf:ref}`prop-rules-for-degree-one-maps`(4) we have $F^q(x)+\varepsilon\leq G^q(x)$ for all
$x\in\mathbb{R}$ and $q\geq1$.

Let $\alpha=\tau(F)$ be irrational. By {prf:ref}`cor-approximation-from-below` there are integers $p$ and $q\geq1$ with
$0<p-q\alpha<\varepsilon$. By {prf:ref}`thm-point-moved-by-the-translation-number`, applied to $F^q$, there is $x$ with $F^q(x)=x+q\alpha$.
Then $G^q(x)\geq x+q\alpha+\varepsilon>x+p$, and so $q\,\tau(G)=\tau(G^q)\geq p>q\alpha$ by
{prf:ref}`prop-translation-number-and-integers`(1).

Let $\beta=\tau(G)$ be irrational. By the same corollary, applied to $-\beta$, there are integers $p$ and $q\geq1$ with
$0<q\beta-p<\varepsilon$. There is $x$ with $G^q(x)=x+q\beta$. Then $F^q(x)\leq x+q\beta-\varepsilon<x+p$, and so $q\,\tau(F)\leq p<q\beta$.
:::

Suppose that a constant $t$ is added to a continuous map $F$, and that $t$ grows. Then the translation number grows from $-\infty$ to
$\infty$ without jumps. It passes through every irrational value without a stop, but it can stop for a while at a rational value.

:::{prf:theorem} Translation numbers of the maps $F+t$
:label: thm-translation-numbers-of-translates

Let $F\in\mathcal{M}$ be continuous. For $t\in\mathbb{R}$ let $F_t=T_t\circ F$, so that $F_t(x)=F(x)+t$, and let $r(t)=\tau(F_t)$.

1. The function $r\colon\mathbb{R}\to\mathbb{R}$ is continuous and nondecreasing, and $r(t+1)=r(t)+1$ for all $t\in\mathbb{R}$. In
   particular $r$ has every real number as a value.
1. If $\alpha$ is irrational, then there is exactly one $t\in\mathbb{R}$ with $r(t)=\alpha$.
1. Let $p\in\mathbb{Z}$ and $q\geq1$ be integers. The set of all $t\in\mathbb{R}$ with $r(t)=\frac pq$ is a compact interval $[a,b]$ with
   $a\leq b$. It consists of one point if and only if there is $t\in\mathbb{R}$ with $(F_t)^q(x)=x+p$ for all $x\in\mathbb{R}$.
:::

:::{prf:proof}
(1) If $s\leq t$, then $F_s\leq F_t$, and so $r(s)\leq r(t)$. We have $F_{t+1}=T_1\circ F_t$, and so $r(t+1)=r(t)+1$. The function $r$ is
continuous by {prf:ref}`thm-continuity-of-the-translation-number`. So $r$ is a continuous element of $\mathcal{M}$, and it is surjective by
{prf:ref}`prop-continuous-degree-one-maps`(1).

(2) There is at least one such $t$ by (1). If $s<t$, then $F_s(x)<F_t(x)$ for all $x$, and so $r(s)$ and $r(t)$ are not both equal to
$\alpha$ by {prf:ref}`thm-strict-comparison-of-translation-numbers`.

(3) By (1) this set is not empty, it is closed and bounded, and it contains with two points all points between them. So it is a compact
interval $[a,b]$. Suppose that $(F_t)^q=T_p$ for some $t$. Then $r(t)=\frac pq$ by {prf:ref}`cor-point-moved-by-an-integer`. For $s>t$ we
have $F_t(x)+(s-t)=F_s(x)$ for all $x$, and so $(F_s)^q(x)\geq x+p+(s-t)$ for all $x$ by {prf:ref}`prop-rules-for-degree-one-maps`(4). By
{prf:ref}`prop-rules-for-translation-numbers` this gives $q\,r(s)\geq p+(s-t)>p$. In the same way $q\,r(s)\leq p-(t-s)<p$ for $s<t$. So
$a=b=t$.

Conversely let $a=b$, and let $t=a$. Suppose that $(F_t)^q(y)\neq y+p$ for some $y$. The number $(F_s)^q(y)$ depends continuously on $s$,
because $(s,x)\mapsto F(x)+s$ is continuous. If $(F_t)^q(y)>y+p$, then there is $s<t$ with $(F_s)^q(y)>y+p$, and
{prf:ref}`prop-translation-number-and-integers`(1) gives $r(s)\geq\frac pq=r(t)$. Since $r$ is nondecreasing, $r(s)=\frac pq$, in
contradiction to $s<a$. If $(F_t)^q(y)<y+p$, then in the same way there is $s>t$ with $r(s)=\frac pq$, in contradiction to $s>b$.
:::

If $r$ is constant on an interval with more than one point, then its value there is rational by
{prf:ref}`thm-translation-numbers-of-translates`(2). For the maps $F(x)=x+\frac k{2\pi}\sin(2\pi x)$ with $0<k\leq1$ this occurs at the
value $0$; see {prf:ref}`ex-translation-numbers`(1).

(sec-rn-semiconjugacy)=
## Semiconjugacy with a translation

By {prf:ref}`thm-semiconjugate-maps-have-equal-translation-numbers` there can be a semiconjugacy from $F\in\mathcal{M}$ to a translation
$T_\alpha$ only for $\alpha=\tau(F)$. For this $\alpha$ there is one.

:::{prf:theorem} Semiconjugacy with a translation
:label: thm-semiconjugacy-with-a-translation

Let $F\in\mathcal{M}$, and let $\alpha=\tau(F)$.

1. There is $H\in\mathcal{M}$ with $H(F(x))=H(x)+\alpha$ and $|H(x)-x|\leq1$ for all $x\in\mathbb{R}$.
1. Let $\alpha$ be irrational, and let $H\in\mathcal{M}$ satisfy $H\circ F=T_\alpha\circ H$. Then $H$ is continuous and surjective. If
   $H'\in\mathcal{M}$ also satisfies $H'\circ F=T_\alpha\circ H'$, then $H'-H$ is constant.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-displacement-bound`(2) the numbers $F^n(x)-n\alpha$ with $n\in\mathbb{N}$ lie between $x-1$ and $x+1$. So

$$
H(x)=\limsup_{n\to\infty}\bigl(F^n(x)-n\alpha\bigr)
$$

is a real number with $|H(x)-x|\leq1$. The maps $F^n$ belong to $\mathcal{M}$, and so does $H$. We have
$F^n(F(x))-n\alpha=\bigl(F^{n+1}(x)-(n+1)\alpha\bigr)+\alpha$, and so $H(F(x))=H(x)+\alpha$.

(2) Let $S=\pi(H(\mathbb{R}))$ and $u=\pi(\alpha)$. Since $H(x)+\alpha=H(F(x))$, we have $R_u(S)\subseteq S$. So $S$ contains the forward
orbit of each of its points, which is dense by {prf:ref}`thm-dense-or-finite-orbits`, because $u$ has infinite order
({prf:ref}`prop-circle-torsion`(1)). The set $H(\mathbb{R})$ contains with a number $y$ also all numbers $y+m$ with $m\in\mathbb{Z}$. So
$H(\mathbb{R})=\pi^{-1}(S)$, and this set is dense in $\mathbb{R}$, because $\pi$ is open ({prf:ref}`thm-circle-topology`(1)). By
{prf:ref}`prop-monotone-dense-image`(1) the map $H$ is continuous, and by {prf:ref}`prop-continuous-degree-one-maps`(1) it is surjective.

Let $H'$ be as in the last claim. Then $H'$ is continuous as well. The function $K=H'-H$ is continuous and has the period $1$, and
$K\circ F=K$. Fix $x\in\mathbb{R}$, and let $y\in\mathbb{R}$. We show that $K(y)=K(x)$. The set of the points at which $H$ has the value
$H(y)$ is a compact interval $[y_1,y_2]$ that contains $y$. The set $C$ of the numbers $H(x)+n\alpha-m$ with $n\in\mathbb{N}$ and
$m\in\mathbb{Z}$ is dense in $\mathbb{R}$, because it is the preimage under $\pi$ of a forward orbit of $R_u$. So there is a strictly
increasing sequence of numbers $c_k=H(x)+n_k\alpha-m_k$ in $C$ that converges to $H(y)$. Let $x_k=F^{n_k}(x)-m_k$. Then $H(x_k)=c_k$ and
$K(x_k)=K(x)$. Since $c_k<c_{k+1}<H(y_1)$ and $H$ is nondecreasing, we have $x_k<x_{k+1}<y_1$. So the sequence $(x_k)$ converges to a point
$z\leq y_1$, and $H(z)=H(y)$ by the continuity of $H$. Hence $z=y_1$, and $K(y_1)=K(x)$ by the continuity of $K$. With a strictly decreasing
sequence in $C$ we obtain $K(y_2)=K(x)$ in the same way. So $H'(y_1)=H(y)+K(x)=H'(y_2)$. Since $H'$ is nondecreasing, it is constant on
$[y_1,y_2]$, and $H'(y)=H(y)+K(x)$, that is, $K(y)=K(x)$.
:::

If $\alpha$ is rational, then it can happen that no continuous map $H$ has the property in (1). For example, let $F\in\mathcal{H}$ be a map
whose fixed points are the integers. Then $\tau(F)=0$, and a map $H\in\mathcal{M}$ with $H\circ F=H$ satisfies $H(F^n(x))=H(x)$ for all
$n\in\mathbb{Z}$. For $0<x<1$ one of the sequences $(F^n(x))$ and $(F^{-n}(x))$ converges to $0$ for $n\to\infty$, and the other one
converges to $1$. If $H$ were continuous at the integers, then $H(0)=H(x)=H(1)=H(0)+1$, which is impossible.

If two actions of a group by invertible maps have equal translation numbers, then one semiconjugacy serves for all elements of the group.
The limit superior over the iterates of one map is replaced by a supremum over the group.

:::{prf:theorem} Actions with equal translation numbers
:label: thm-actions-with-equal-translation-numbers

Let $\Gamma$ be a group, and let $\Phi$ and $\Psi$ be homomorphisms from $\Gamma$ to the group $\mathcal{H}$ with
$\tau(\Phi(g))=\tau(\Psi(g))$ for all $g\in\Gamma$. Then there is $H\in\mathcal{M}$ with $H\circ\Phi(g)=\Psi(g)\circ H$ for all
$g\in\Gamma$. In particular, if $F,G\in\mathcal{H}$ have the same translation number, then there is $H\in\mathcal{M}$ with
$H\circ F=G\circ H$.
:::

:::{prf:proof}
Let $x\in\mathbb{R}$, let $g\in\Gamma$, and let $\alpha=\tau(\Phi(g))$. By {prf:ref}`prop-displacement-bound` we have
$\Phi(g)(x)<x+\alpha+1$. The map $\Psi(g)^{-1}$ has the translation number $-\alpha$ by {prf:ref}`prop-rules-for-translation-numbers`(3). So

$$
\Psi(g)^{-1}(\Phi(g)(x))\leq\Psi(g)^{-1}(x+\alpha)+1<(x+\alpha)-\alpha+1+1=x+2 .
$$

Hence $H(x)=\sup_{g\in\Gamma}\Psi(g)^{-1}(\Phi(g)(x))$ is a real number. The map $H$ belongs to $\mathcal{M}$, because all maps
$\Psi(g)^{-1}\circ\Phi(g)$ do. Let $k\in\Gamma$. The map $\Psi(k)^{-1}$ is an increasing homeomorphism, and so it preserves suprema
({prf:ref}`prop-monotone-maps-suprema`). Therefore

$$
\begin{aligned}
\Psi(k)^{-1}\bigl(H(\Phi(k)(x))\bigr)&=\sup_{g\in\Gamma}\Psi(k)^{-1}\Psi(g)^{-1}\Phi(g)\Phi(k)(x)\\
&=\sup_{g\in\Gamma}\Psi(gk)^{-1}\Phi(gk)(x)=H(x) ,
\end{aligned}
$$

because $gk$ runs through $\Gamma$ with $g$. This is the claim for $k$. For the last claim let $\Gamma=\mathbb{Z}$, $\Phi(n)=F^n$, and
$\Psi(n)=G^n$. By {prf:ref}`prop-rules-for-translation-numbers`(3) the hypothesis is satisfied.
:::

(sec-rn-rotation)=
## Rotation numbers

Let $f$ be a homeomorphism of the circle that preserves the orientation. The translation numbers of its lifts differ by integers, because
$\tau(T_m\circ F)=\tau(F)+m$. So they define one point of the circle.

:::{prf:definition} Rotation number
:label: def-rotation-number

Let $f$ be a homeomorphism of $\mathbb{T}$ onto itself that preserves the orientation. The *rotation number* of $f$ is the element
$\rho(f)=\pi(\tau(F))$ of $\mathbb{T}$, where $F\in\mathcal{H}$ is a lift of $f$. It is called *rational* if it has finite order in
$\mathbb{T}$, that is, if $\tau(F)$ is a rational number, and *irrational* otherwise.
:::

The translation number of a lift of $f$ is also called the rotation number of the lift.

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

The map $h$ is unique up to a rotation. Indeed, let $H'$ be a continuous element of $\mathcal{M}$ that induces a map as in (1). Then
$H'\circ F-H'-\alpha$ is a continuous function with integral values, hence a constant $m$. So $H'$ is a semiconjugacy from $F$ to
$T_{\alpha+m}$, and $\alpha=\alpha+m$ by {prf:ref}`thm-semiconjugate-maps-have-equal-translation-numbers`. Hence $m=0$, and $H'$ differs
from the map $H$ of the proof by a constant ({prf:ref}`thm-semiconjugacy-with-a-translation`(2)).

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
under the map. Measures on $\mathbb{T}$ and on $\mathbb{R}$ are defined on the Borel sets in this subsection.

:::{prf:theorem} The translation number as a mean displacement
:label: thm-mean-displacement

Let $F\in\mathcal{M}$, let $f\colon\mathbb{T}\to\mathbb{T}$ be the map that $F$ induces, and let $\psi\colon\mathbb{T}\to\mathbb{R}$ be the
function with $\psi(\pi(x))=F(x)-x$. Then $f$ and $\psi$ are Borel maps, and $\psi$ is bounded. If $\mu$ is a probability measure on
$\mathbb{T}$ that is invariant under $f$, then

$$
\int_{\mathbb{T}}\psi\,d\mu=\tau(F) .
$$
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
$|\int\psi\,d\mu-\tau(F)|\leq\frac1n$. This holds for every $n\geq1$.
:::

So the integral has the same value for all invariant probability measures. If $F$ and $G$ in $\mathcal{M}$ induce maps that preserve the
same probability measure $\mu$, then $\tau(F\circ G)=\tau(F)+\tau(G)$, also if the maps do not commute. For the displacement of $F\circ G$
is $\varphi_F\circ G+\varphi_G$, and the map that $G$ induces preserves $\mu$.

Let $f$ be a homeomorphism of $\mathbb{T}$ that preserves the orientation, and suppose that $\rho(f)$ has the finite order $q$. If $f$
preserves a probability measure $\mu$, then almost every point is periodic. Indeed, for every $n\in\mathbb{N}$ the integral of $d(v,f^q(v))$
with respect to $\mu$ is equal to the integral of $d(f^{nq}(v),f^{(n+1)q}(v))$, and by
{prf:ref}`thm-periodic-points-and-rotation-numbers`(2) this tends to $0$ for $n\to\infty$. So $f^q(v)=v$ for almost every $v$. If $\mu$ is
positive on every nonempty open set, then all points are periodic, because the fixed points of $f^q$ form a closed set. The next theorem is
the corresponding statement on the line, for measures that are invariant under the translation by $1$.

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
(a) implies (b). Let $\lambda$ be the Haar measure on $\mathbb{T}$ with $\lambda(\mathbb{T})=1$. It is strictly positive, and it is
preserved by $R_u$ ({prf:ref}`ex-measure-preserving-maps`(1)). We have $g^{-1}\circ R_u=f\circ g^{-1}$. So $f$ preserves the image $\mu$ of
$\lambda$ under $g^{-1}$, by {prf:ref}`prop-images-of-invariant-measures`. The measure $\mu$ is finite, and it is strictly positive, because
$g$ maps nonempty open sets to nonempty open sets.

(b) implies (c). Let $\mu$ be a finite and strictly positive measure that is invariant under $f$. Suppose first that $u$ is irrational and
that $f$ has no dense forward orbit. Let $J$ be as in {prf:ref}`thm-poincare-classification`(3). Since $f$ is bijective,
$\mu(f^n(J))=\mu(J)>0$ for all $n\in\mathbb{N}$, and the sets $f^n(J)$ are pairwise disjoint. This is impossible, because $\mu$ is finite.

Suppose now that $u$ is rational, and let $F$ be a lift of $f$. Then $\tau(F)=\frac pq$ with integers $p$ and $q\geq1$. For a Borel set
$A\subseteq\mathbb{R}$ let

$$
\tilde\mu(A)=\sum_{m\in\mathbb{Z}}\mu\bigl(\pi(A\cap[m,m+1))\bigr) .
$$

This is a measure on $\mathbb{R}$, because $\pi$ restricts to a Borel isomorphism of $[m,m+1)$ onto $\mathbb{T}$
({prf:ref}`thm-circle-topology`(3)). It is invariant under $T_1$. If $\pi$ is injective on $A$, then the sets $\pi(A\cap[m,m+1))$ are
disjoint, and so $\tilde\mu(A)=\mu(\pi(A))$. In particular $\tilde\mu$ is locally finite and strictly positive. We show that $\tilde\mu$ is
invariant under $F$. It is enough to consider Borel sets $A\subseteq[m,m+1)$ with $m\in\mathbb{Z}$. The set $F^{-1}(A)$ is contained in
$F^{-1}([m,m+1))$, which is an interval of the form $[y,y+1)$. So $\pi$ is injective on $A$ and on $F^{-1}(A)$. Moreover
$\pi(F^{-1}(A))=f^{-1}(\pi(A))$: if $f(\pi(x))\in\pi(A)$, then $F(x)-k\in A$ for some $k\in\mathbb{Z}$, and so $x-k\in F^{-1}(A)$; the other
inclusion is clear. Therefore

$$
\tilde\mu(F^{-1}(A))=\mu(f^{-1}(\pi(A)))=\mu(\pi(A))=\tilde\mu(A) .
$$

By {prf:ref}`thm-rational-translation-number-and-invariant-measure` we have $F^q=T_p$, and so $f^q$ is the identity.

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

(sec-rn-examples)=
## Examples

:::{prf:example} Plateaus and discontinuous maps
:label: ex-translation-numbers

1. Let $0\leq k\leq1$, and for $t\in\mathbb{R}$ let $F_t(x)=x+t+\frac k{2\pi}\sin(2\pi x)$. These maps belong to $\mathcal{H}$. We have
   $\tau(F_t)=0$ if and only if $|t|\leq\frac k{2\pi}$. So for $k>0$ the function $t\mapsto\tau(F_t)$ is constant on an interval of the
   length $\frac k\pi$, although $F_s(x)<F_t(x)$ for all $x$ and $s<t$. For $k=0$ we have $\tau(F_t)=t$.
1. For $k>0$ and $t=\frac12$ in (1) we have $F_t(0)=\frac12$ and $F_t(\frac12)=1$. So $(F_t)^2(0)=1$, and $\tau(F_t)=\frac12$. But
   $F_t(\frac34)-\frac34=\frac12-\frac k{2\pi}$. If $\frac12-\frac k{2\pi}<z<\frac12$, then $\tau(F_t)>z$, although $F_t(x)<x+z$ for
   $x=\frac34$. So the converse of {prf:ref}`cor-strict-bounds-for-the-displacement` does not hold for all real numbers $z$.
   {prf:ref}`prop-iterates-and-integral-translations` does not hold for all real numbers $m$ either: since
   $\frac1n((F_t)^n(\frac34)-\frac34)$ converges to $\frac12$, we have $(F_t)^n(\frac34)>\frac34+nz$ for large $n$, although
   $F_t(\frac34)<\frac34+z$.
1. Let $G\in\mathcal{M}$ be the map with $G(x)=\frac{x+1}2$ for $0\leq x<1$. It is not continuous at the integers. We have $G(x)>x$ for all
   $x\in\mathbb{R}$. But $G^n(0)=1-2^{-n}$ for all $n\in\mathbb{N}$, and so $\tau(G)=0$. So
   {prf:ref}`thm-point-moved-by-the-translation-number` and {prf:ref}`cor-strict-bounds-for-the-displacement` do not hold for all maps in
   $\mathcal{M}$.
1. Let $F\in\mathcal{M}$ be the map with $F(x)=\frac34$ for $0<x\leq\frac12$ and $F(x)=1$ for $\frac12<x\leq1$. We have $F(0)=F(1)-1=0$, and
   so $\tau(F)=0$. For $0<t\leq\frac14$ the map $F+t$ sends $0$ to $t$, then $t$ to $\frac34+t$, and $\frac34+t$ to $1+t$. So its square
   moves the point $t$ by $1$, and $\tau(F+t)=\frac12$. The maps $F+t$ converge uniformly to $F$ as $t\to0$, but their translation numbers
   do not converge to $\tau(F)$.
:::

:::{prf:proof}
(1) The derivative $1+k\cos(2\pi x)$ of $F_t$ is nonnegative, and it is $0$ at most at a discrete set of points. So $F_t$ is strictly
increasing, and it is continuous. By {prf:ref}`cor-integral-translation-numbers`(1) we have $\tau(F_t)=0$ if and only if
$t=-\frac k{2\pi}\sin(2\pi x)$ for some $x$.

(2) The value of $\tau(F_t)$ follows from {prf:ref}`cor-point-moved-by-an-integer` with $p=1$ and $q=2$.

(3) The map $G$ is nondecreasing on $[0,1)$ with values in $[\frac12,1)$, and $G(1)=\frac32$. For $x=\lfloor x\rfloor+y$ we have
$G(x)-x=\frac{1-y}2>0$.

(4) The map $F$ is nondecreasing on $(0,1]$ with values in $[\frac34,1]$, and $F(x)\geq\frac74$ for $x>1$. The value of $\tau(F)$ is given
by {prf:ref}`prop-translation-number-and-integers`(1) for the point $0$, and that of $\tau(F+t)$ by {prf:ref}`cor-point-moved-by-an-integer`
for the point $t$ with $p=1$ and $q=2$.
:::

% history

Poincaré came to the rotation number in 1885 in the study of the curves that are defined by a differential equation on a torus without
singular points (Chapter XV of {cite}`Poincare1885Courbes`). A solution that starts at the angle $\omega_0$ on a meridian returns to the
meridian at an angle $\omega_1=\psi(\omega_0)$, where $\psi$ is continuous and increasing and $\psi(\omega_0+2\pi)=\psi(\omega_0)+2\pi$ (pp.
226–227 of {cite}`Poincare1885Courbes`). Poincaré leaves aside the case of closed solutions and shows that the average length of the arcs
between successive points of return has a limit, which does not depend on the point of return with which one begins and is incommensurable
with the circumference (pp. 230–234 of {cite}`Poincare1885Courbes`). The points of return lie on the circle in the same order as the numbers
$\mu i-\lfloor\mu i\rfloor$ for an irrational number $\mu$ (p. 235 of {cite}`Poincare1885Courbes`). Either every solution comes close to
every point of the meridian, or the limit points of the points of return form a perfect set that contains no arc and is the same for all
solutions (pp. 236–240 of {cite}`Poincare1885Courbes`). In both cases there is a continuous function $\theta$ with the period $2\pi$ such
that $\omega_1+\theta(\omega_1)=\omega_0+\theta(\omega_0)+2\pi\mu$, and in the second case $\omega+\theta(\omega)$ is constant on the arcs
outside the perfect set (pp. 238 and 240–241 of {cite}`Poincare1885Courbes`). This is the semiconjugacy in
{prf:ref}`thm-poincare-classification`. Poincaré states that the second case is compatible with the continuity and the monotonicity of
$\psi$, leaves open whether it is possible for analytic $\psi$, with the opinion that it is (p. 241 of {cite}`Poincare1885Courbes`), and
mentions that $\mu$ depends continuously on the coefficients of the equation (p. 242 of {cite}`Poincare1885Courbes`).

Kneser studied families of curves on the torus in 1924 and treated for this purpose the homeomorphisms of a closed curve onto itself. If
such a homeomorphism preserves the orientation and has the lift $f$, then there is exactly one number $c$ with $m_n\leq nc\leq m_n+1$ for
all $n\geq1$, where $m_n$ is an integer with $m_n\leq f^n(0)\leq m_n+1$ (pp. 142–143 of {cite}`Kneser1924`). As a supremum along the orbit
of $0$ Kneser obtains a nondecreasing function $\chi$ with $\chi(s+1)=\chi(s)+1$ and $\chi(f(s))=\chi(s)+c$, for rational and for irrational
$c$ (p. 143 of {cite}`Kneser1924`). This is the semiconjugacy of {prf:ref}`thm-semiconjugacy-with-a-translation`(1) for homeomorphisms. For
rational $c$ there is a periodic point, and for irrational $c$ the homeomorphism becomes a rotation if at most countably many intervals are
regarded as points (pp. 143–144 of {cite}`Kneser1924`).

Denjoy took up the question of Poincaré in 1932. The number $\alpha$ appears there as the common limit of the least and the greatest value
of the displacement of the $n$th return, divided by $2\pi n$ (Section 6, p. 339 of {cite}`Denjoy1932`). Denjoy shows that $\alpha$ is
rational if and only if there is a closed solution, that all other solutions then approach closed ones, and that for irrational $\alpha$
there are only the two cases of Poincaré (Sections 7–9, pp. 339–344 of {cite}`Denjoy1932`). For every perfect set without arcs on the circle
Denjoy constructs a return map for which it is the set of the limit points (Section 15, pp. 348–349 of {cite}`Denjoy1932`), and also return
maps of this kind with a continuous derivative (Section 18, p. 352 of {cite}`Denjoy1932`). The main theorem of the paper is that the second
case is impossible for an equation $\frac{d\theta}{d\varphi}=A(\varphi,\theta)$ if the total variation of
$\frac{\partial A}{\partial\theta}$ in $\theta$ is bounded uniformly in $\varphi$, in particular if $A$ is analytic (p. 335 of
{cite}`Denjoy1932`).

In 1935 van Kampen gave a simplified account that is restricted to the homeomorphisms of a simple closed curve, without the curves on the
torus, and that leaves aside the homeomorphisms that reverse the orientation (p. 142 of {cite}`VanKampen1935Curve`). It contains the
existence of the limit of $\frac1nf^n(x)$, the theorem that this number is irrational if and only if no power of the homeomorphism has a
fixed point, and, for irrational values, the two cases of Poincaré together with the transformation into a rotation, which in the second
case is preceded by the contraction of countably many segments to points (pp. 143–146 of {cite}`VanKampen1935Curve`). Its proof of the
existence compares $\frac1{mn}f^{mn}(0)$ with $\frac1nf^n(0)$ and with $\frac1mf^m(0)$, as the proof of
{prf:ref}`thm-existence-of-the-translation-number` does. Van Kampen says that it uses a proof of Nielsen, whose paper of 1928
{cite:p}`Nielsen1928` was not seen for this page (p. 142 of {cite}`VanKampen1935Curve`).

Furstenberg showed in 1961 that a homeomorphism of the circle for which no power has a fixed point has exactly one invariant probability
measure (Theorem 1.3, pp. 576–577 of {cite}`Furstenberg1961`). The proof carries the homeomorphism to an irrational rotation by means of the
distribution function of an invariant measure. Furstenberg remarks that the result follows from known facts on the transformations of the
circle (p. 576 of {cite}`Furstenberg1961`). In the book of Walters the theorem is stated together with this semiconjugacy (Theorem 6.18, pp.
159–160 of {cite}`Walters1982`). For homeomorphisms that preserve the orientation the uniqueness can also be read off from
{prf:ref}`thm-semiconjugacy-with-a-translation`(2): an invariant probability measure has a distribution function on the line that belongs to
$\mathcal{M}$ and is a semiconjugacy from a lift to a translation, and two such semiconjugacies differ only by a constant.

Herman's memoir of 1979 contains a systematic account for the lifts of the homeomorphisms of the circle that preserve the orientation. It
starts from an invariant probability measure and obtains the existence of the limit together with the formula of
{prf:ref}`thm-mean-displacement` and the bound $|F^n(x)-x-n\tau(F)|<1$ (Chapter II, 2.3–2.6, pp. 20–21 of {cite}`Herman1979`). It also has
the invariance under a continuous semiconjugacy that need not be invertible, the rule for commuting maps, and the criterion that a
homeomorphism with the translation number $\frac pq$ is conjugate to a translation if and only if its $q$th iterate is $T_p$, with the mean
that is used in the proof of {prf:ref}`thm-homeomorphisms-conjugate-to-rotations` (Chapter II, 2.10, 2.11, and 6, pp. 21–25 of
{cite}`Herman1979`). For irrational translation numbers the semiconjugacy with the translation is constructed as the distribution function
of an invariant probability measure, and it is a homeomorphism if and only if the support of the measure is the whole circle (Chapter II,
7.1 and 7.2.1, pp. 25–26 of {cite}`Herman1979`). Herman ascribes the continuity of the rotation number to Arnold, and also the fact that the
function $t\mapsto\tau(F+t)$ takes every irrational value only once; the description of the intervals on which it is rational is given as
well (pp. 19, 30, 32, and 34 of {cite}`Herman1979`). For the maps $x\mapsto x+a+\varepsilon\sin(2\pi x)$ Ghys describes this function as an
example of Arnold (p. 358 of {cite}`Ghys2001`). Arnold's paper of 1961 {cite:p}`Arnold1961` was not seen for this page.

In 1987 Ghys extended the notion of a semiconjugacy to the actions of a group on the circle by homeomorphisms that preserve the orientation.
The maps are those that are induced by monotone maps of degree one, which need not be continuous. Ghys proves that two actions are
semiconjugate if and only if they have the same class in the second bounded cohomology of the group with integral coefficients, and that for
the group $\mathbb{Z}$ this class is the rotation number (pp. 81–83 of {cite}`Ghys1987`). The semiconjugacy is a supremum over a central
extension of the group (Proposition 5-4, pp. 95–97 of {cite}`Ghys1987`), and the proof of
{prf:ref}`thm-actions-with-equal-translation-numbers` follows the same way. In 2016 Bucher, Frigerio, and Hartnick compared the definitions
of semiconjugacy in use, among them that of 1987, which needs a correction for actions with a common fixed point (pp. 319–320 of
{cite}`BucherFrigerioHartnick2016`). They deduce that two homeomorphisms that preserve the orientation are semiconjugate in both directions
if and only if they have the same rotation number (Corollary 5.2, p. 344 of {cite}`BucherFrigerioHartnick2016`). In the survey of 2001 Ghys
treats the translation number as a quasimorphism on the group $\mathcal{H}$ and distinguishes it from the rotation number of a homeomorphism
(pp. 349–350 of {cite}`Ghys2001`). For one homeomorphism with an irrational rotation number, a supremum over all powers gives the
semiconjugacy with a rotation there (pp. 353–354 of {cite}`Ghys2001`) and in the book of Navas (pp. 34–35 of {cite}`Navas2011`). The
invariant probability measures of a homeomorphism that preserves the orientation are described by Ghys (pp. 384–385 of {cite}`Ghys2001`) and
by Navas (Section 2.2.2, pp. 37–38 of {cite}`Navas2011`). Both show that the rotation number is a homomorphism on the group of those
homeomorphisms that preserve the orientation and a given probability measure.

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. In Mathlib the file
`Mathlib/Dynamics/Circle/RotationNumber/TranslationNumber.lean` (by Yury Kudryashov) defines the monoid `CircleDeg1Lift` of the monotone
maps of degree one and their translation numbers. It contains the existence of the translation number, the rules for it, the comparison with
integers and with strict bounds, the point that is moved by the translation number, the criterion for rational translation numbers, and
{prf:ref}`thm-actions-with-equal-translation-numbers`, which it calls a version of a proposition of Ghys (Proposition 5-4, p. 95 of
{cite}`Ghys1987`). Tau Ceti adds, in the directory `TauCeti/Dynamics/Circle/RotationNumber`, the continuous injective maps and the extreme
values of the displacement (`Displacement.lean`, which also states the criteria for integral values as equivalences), the strict comparison
at irrational values (`Comparison.lean`), and {prf:ref}`thm-rational-translation-number-and-invariant-measure` (`InvariantMeasure.lean`).
Its file `TauCeti/Topology/Instances/AddCircle/Lift.lean` treats the lifts of the maps of the circle. It contains the main part of
{prf:ref}`thm-lifts-of-circle-homeomorphisms`, to which {prf:ref}`prop-injective-continuous-maps-of-degree-one` adds that the lift is
invertible, and parts of {prf:ref}`prop-maps-induced-on-the-circle`. All these files of Tau Ceti are by the Tau Ceti contributors. The
rotation number of a homeomorphism of the circle is not defined in these libraries. So the results that need it, among them Poincaré's
classification theorem, are not formalised there. The same holds for the continuity of the translation number
({prf:ref}`thm-continuity-of-the-translation-number`), for {prf:ref}`thm-translation-numbers-of-translates`, and for the formula for the
mean displacement ({prf:ref}`thm-mean-displacement`). Of {prf:ref}`thm-semiconjugacy-with-a-translation` only the existence of the
semiconjugacy for an invertible map is formalised, without the bound for its displacement.
