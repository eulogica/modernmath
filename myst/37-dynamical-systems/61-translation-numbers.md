(sec-translation-numbers)=
# Translation numbers

The translation number of a monotone map of the real line that commutes with the translation by $1$ is the average displacement along an
orbit of the map. If $F$ is the map, then it is the limit of the numbers $\frac1n(F^n(x)-x)$ for $n\to\infty$, which exists and does not
depend on the point $x$, even if $F$ is not continuous or not injective. For example, the translation $x\mapsto x+a$ has the translation
number $a$. If $F(0)=\frac12$ and $F(\frac12)=1$, then the translation number of $F$ is $\frac12$, whatever $F$ does with the other points,
because two steps move the point $0$ by exactly $1$.

A nondecreasing map $F\colon\mathbb{R}\to\mathbb{R}$ with $F(x+1)=F(x)+1$ for all $x$ is called a monotone map of degree one. If it is a
homeomorphism, then it is a lift of a homeomorphism of the circle that preserves the orientation, and the class of its translation number
modulo $1$ is the rotation number of this homeomorphism, which is the subject of [](#sec-rotation-numbers). The translation number tells
what the orbits look like. If it is rational, say $\frac pq$, and if $F$ is continuous, then the $q$th iterate of $F$ moves some point by
exactly $p$. If it is an irrational number $\alpha$, then $F$ becomes the translation by $\alpha$ after certain intervals, possibly none,
are shrunk to points.

This page contains, as its main results, the existence of the translation number ({prf:ref}`thm-existence-of-the-translation-number`); its
invariance under semiconjugacies ({prf:ref}`thm-semiconjugate-maps-have-equal-translation-numbers`); the theorem that a continuous monotone
map of degree one has the translation number $\frac pq$ if and only if its $q$th iterate moves some point by exactly $p$
({prf:ref}`thm-rational-translation-numbers`); the continuity of the translation number at continuous maps
({prf:ref}`thm-continuity-of-the-translation-number`); the semiconjugacy of every monotone map of degree one to the translation by its
translation number ({prf:ref}`thm-semiconjugacy-with-a-translation`); and a common semiconjugacy for two actions of a group by invertible
maps with equal translation numbers ({prf:ref}`thm-actions-with-equal-translation-numbers`).

It also contains the definition of the monotone maps of degree one, of their displacement, and of their semiconjugacies, and the rules for
them ({prf:ref}`def-monotone-degree-one-map` and {prf:ref}`prop-rules-for-degree-one-maps`); the comparison of their iterates with integral
translations ({prf:ref}`prop-iterates-and-integral-translations`); a characterisation of the continuous ones and of the invertible ones
({prf:ref}`prop-continuous-degree-one-maps` and {prf:ref}`prop-injective-continuous-maps-of-degree-one`); the definition of the translation
number and the rules for it ({prf:ref}`def-translation-number` and {prf:ref}`prop-orbits-at-bounded-distance` and
{prf:ref}`prop-rules-for-translation-numbers`); the comparison of the translation number with integers, its value if an iterate moves a
point by an integer, and the bound $1$ for the distance between $F^n(x)-x$ and $n$ times the translation number of $F$
({prf:ref}`prop-translation-number-and-integers`, {prf:ref}`cor-point-moved-by-an-integer`, and {prf:ref}`prop-displacement-bound`); the
existence of a point that a continuous map moves by its translation number, and the consequences for strict bounds and for integral values
({prf:ref}`thm-point-moved-by-the-translation-number` and {prf:ref}`cor-strict-bounds-for-the-displacement` and
{prf:ref}`cor-integral-translation-numbers`); the strict comparison of two maps, one of which has an irrational translation number, first
for continuous maps and then for all monotone maps of degree one ({prf:ref}`thm-strict-comparison-of-translation-numbers` and
{prf:ref}`prop-strict-comparison-without-continuity`); the translation numbers of the maps $x\mapsto F(x)+t$ for a continuous map $F$
({prf:ref}`thm-translation-numbers-of-translates`); the criterion that there is a semiconjugacy from $F$ to an invertible map $G$ if and
only if the two translation numbers are equal ({prf:ref}`prop-semiconjugacies-to-an-invertible-map`); and examples
({prf:ref}`ex-translation-numbers`).

**Conventions.** For $x\in\mathbb{R}$ let $\lfloor x\rfloor$ be the greatest integer $k\leq x$, and let $\lceil x\rceil$ be the least
integer $k\geq x$. We have $\mathbb{N}=\{0,1,2,\dots\}$, and $F^n$ is the $n$th iterate of a map $F$ of a set into itself, with $F^0$ the
identity. If $F$ is bijective, $F^{-n}$ is the $n$th iterate of $F^{-1}$. A map $F\colon\mathbb{R}\to\mathbb{R}$ is nondecreasing if
$x\leq y$ implies $F(x)\leq F(y)$. The notation for the circle $\mathbb{T}=\mathbb{R}/\mathbb{Z}$, which is used in some proofs, is that of
[](#sec-circle-group) and [](#sec-circle-rotations): $\pi\colon\mathbb{R}\to\mathbb{T}$ is the projection, and $R_u$ is the rotation of
$\mathbb{T}$ by $u$.

(sec-tn-maps)=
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
1. Let $F,G\in\mathcal{M}$. A *semiconjugacy* from $F$ to $G$ is a map $H\in\mathcal{M}$ with $H\circ F=G\circ H$.
:::

A map in $\mathcal{M}$ need not be continuous. For example, $x\mapsto\lfloor x\rfloor$ belongs to $\mathcal{M}$. The set $\mathcal{H}$ is
the group of {prf:ref}`ex-translation-number`. The word semiconjugacy has a wider meaning in (5) than in
{prf:ref}`def-semiconjugacy-of-flows`: there a semiconjugacy is continuous and surjective, and here it need be neither.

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

So a semiconjugacy from $F$ to $G$ is surjective as soon as it is continuous. If $F$ and $G$ are continuous as well, then it is a
semiconjugacy from $F$ to $G$ in the sense of {prf:ref}`def-semiconjugacy-of-flows`, for the flows of $\mathbb{N}$ that consist of the
iterates.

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

(sec-tn-translation-number)=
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

A semiconjugacy from $F$ to $G$ carries the orbits of $F$ to orbits of $G$. Since its displacement is bounded, it does not change the
averages along the orbits.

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

(sec-tn-continuous)=
## Continuous maps

If $F$ is continuous, then its translation number is not only an average of displacements, but the displacement of a point. This connects
the translation number with fixed points and, for the iterates of $F$, with points that an iterate moves by an integer.

:::{prf:theorem} A point moved by the translation number
:label: thm-point-moved-by-the-translation-number

Let $F\in\mathcal{M}$ be continuous. Then there is $x\in\mathbb{R}$ with $F(x)=x+\tau(F)$.
:::

:::{prf:proof}
By {prf:ref}`prop-rules-for-degree-one-maps`(1) the values of the displacement $\varphi_F$ are its values on $[0,1]$. So $\varphi_F$ has a
least value $a$ and a greatest value $b$ ({prf:ref}`thm-extreme-values`). By {prf:ref}`prop-rules-for-translation-numbers`(4) we have
$a\leq\tau(F)\leq b$. By the intermediate value theorem ({prf:ref}`thm-intermediate-value-order`(2)) the number $\tau(F)$ is a value of
$\varphi_F$.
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
integer $0$. The map $G$ of {prf:ref}`ex-translation-numbers`(3) has the translation number $0$ and no fixed point. So
{prf:ref}`thm-point-moved-by-the-translation-number`, its two corollaries, and {prf:ref}`thm-rational-translation-numbers` need the
hypothesis that $F$ is continuous.

(sec-tn-dependence)=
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
increasing: if $F(x)<G(x)$ for all $x$, and if both maps have fixed points, then $\tau(F)=\tau(G)=0$. The two numbers can be equal only if
they are rational. For continuous maps this follows from the fact that then $G-F$ has a positive lower bound.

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

The theorem holds for all maps in $\mathcal{M}$. The proof is different, because the lower bound of $G-F$ can be $0$, and it uses the
semiconjugacy with a translation; see {prf:ref}`prop-strict-comparison-without-continuity`.

The theorem compares the rotation numbers of two disjoint invariant graphs of a twist map
({prf:ref}`prop-rules-for-rotation-numbers-of-invariant-graphs`(4)). If the map preserves an area, then the inequality is strict without the
hypothesis on irrational numbers ({prf:ref}`thm-rotation-numbers-with-an-invariant-area`).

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

(sec-tn-semiconjugacy)=
## Semiconjugacies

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

The rigidity in {prf:ref}`thm-semiconjugacy-with-a-translation`(2) allows us to compare translation numbers without any continuity.

:::{prf:proposition} Strict comparison without continuity
:label: prop-strict-comparison-without-continuity

Let $F,G\in\mathcal{M}$ with $F(x)<G(x)$ for all $x\in\mathbb{R}$. If one of the numbers $\tau(F)$ and $\tau(G)$ is irrational, then
$\tau(F)<\tau(G)$. In particular, if $\alpha$ is irrational, then there is at most one $t\in\mathbb{R}$ with $\tau(T_t\circ F)=\alpha$.
:::

:::{prf:proof}
By {prf:ref}`prop-rules-for-translation-numbers`(4) we have $\tau(F)\leq\tau(G)$. Suppose that both numbers are equal to an irrational
number $\alpha$. By {prf:ref}`thm-semiconjugacy-with-a-translation` there is $H\in\mathcal{M}$ with $H\circ G=T_\alpha\circ H$ and
$|H(x)-x|\leq1$ for all $x$, and $H$ is continuous. For all $x\in\mathbb{R}$ we have

$$
H(F(x))\leq H(G(x))=H(x)+\alpha .
$$

So the sequence of the numbers $H(F^n(x))-n\alpha$ with $n\in\mathbb{N}$ is nonincreasing. By {prf:ref}`prop-displacement-bound`(2) these
numbers are at least $F^n(x)-1-n\alpha>x-2$. Let $H'(x)$ be their limit. Then $H'\in\mathcal{M}$, and $H'(F(x))=H'(x)+\alpha$ for all $x$.
By {prf:ref}`thm-semiconjugacy-with-a-translation`(2) the map $H'$ is continuous.

The function $H-H'$ is continuous and nonnegative, and it has the period $1$. Let $\delta$ be its least value
({prf:ref}`thm-extreme-values`), and let $M$ be the set of the points at which it has this value. Let $x\in M$. Then

$$
H(F(x))-H'(F(x))\leq H(x)+\alpha-H'(x)-\alpha=\delta .
$$

So equality holds, that is, $F(x)\in M$ and $H(F(x))=H(x)+\alpha=H(G(x))$. Since $F(x)<G(x)$, the map $H$ has the value $H(x)+\alpha$ at all
points of an interval of positive length. The intervals of this kind for different values of $H$ are disjoint, and each of them contains a
rational number. So there are only countably many such values, and the set $H(M)$ is countable.

The set $M$ is closed, and it is invariant under the translation by $1$. So $\pi(H'(M))=\pi(H'(M\cap[0,1]))$ is a compact subset of
$\mathbb{T}$, and it is not empty. If $x\in M$, then $F(x)\in M$, and the rotation by $\pi(\alpha)$ maps $\pi(H'(x))$ to $\pi(H'(F(x)))$. So
$\pi(H'(M))=\mathbb{T}$ by {prf:ref}`thm-closed-invariant-sets-of-irrational-rotations`, because $\pi(\alpha)$ has infinite order
({prf:ref}`prop-circle-torsion`(1)). This is impossible, because $H'(M)=\{y-\delta:y\in H(M)\}$ is countable.

For the last claim let $s<t$. Then $F(x)+s<F(x)+t$ for all $x$, and so $\tau(T_s\circ F)$ and $\tau(T_t\circ F)$ are not both equal to
$\alpha$.
:::

If $F$ is not continuous, then there need not be any $t$ with $\tau(T_t\circ F)=\alpha$; see {prf:ref}`ex-translation-numbers`(4).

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

For single maps it is enough that the second one is invertible. Its inverse takes the place of the inverse translation in the proof of
{prf:ref}`thm-semiconjugacy-with-a-translation`(1).

:::{prf:proposition} Semiconjugacies to an invertible map
:label: prop-semiconjugacies-to-an-invertible-map

Let $F\in\mathcal{M}$ and $G\in\mathcal{H}$. There is $H\in\mathcal{M}$ with $H\circ F=G\circ H$ if and only if $\tau(F)=\tau(G)$.
:::

:::{prf:proof}
If there is such a map $H$, then $\tau(F)=\tau(G)$ by {prf:ref}`thm-semiconjugate-maps-have-equal-translation-numbers`. Conversely let both
numbers be equal to $\alpha$, and let $x\in\mathbb{R}$ and $n\in\mathbb{N}$. By {prf:ref}`prop-displacement-bound`(2) the number
$F^n(x)-n\alpha$ lies between $x-1$ and $x+1$. The map $G^{-n}$ belongs to $\mathcal{M}$ and has the translation number $-n\alpha$
({prf:ref}`prop-continuous-degree-one-maps`(2) and {prf:ref}`prop-rules-for-translation-numbers`(3)). So $G^{-n}(F^n(x))$ differs by less
than $1$ from $F^n(x)-n\alpha$, and it lies between $x-2$ and $x+2$. Hence

$$
H(x)=\limsup_{n\to\infty}G^{-n}(F^n(x))
$$

is a real number, and $H\in\mathcal{M}$. The map $G$ is an increasing homeomorphism, and so it preserves suprema and infima of nonempty
bounded sets ({prf:ref}`prop-monotone-maps-suprema`), and with them the limits superior of bounded sequences. Since
$G(G^{-(n+1)}(F^{n+1}(x)))=G^{-n}(F^n(F(x)))$ for all $n\in\mathbb{N}$, this gives $G(H(x))=H(F(x))$.
:::

Here $G$ has to be invertible. For example, let $F$ be the identity, and let $G$ be the map of {prf:ref}`ex-translation-numbers`(3), which
has the translation number $0$ and no fixed point. If $H\circ F=G\circ H$, then all values of $H$ are fixed points of $G$. So there is no
semiconjugacy from $F$ to $G$.

(sec-tn-examples)=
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
   do not converge to $\tau(F)$. No number between $0$ and $\frac12$ is the translation number of a map $F+t$ with $t\in\mathbb{R}$.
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
for the point $t$ with $p=1$ and $q=2$. By {prf:ref}`prop-rules-for-translation-numbers`(4) we have $\tau(F+t)\leq0$ for $t\leq0$ and
$\tau(F+t)\geq\frac12$ for $t>0$.
:::

% history

Translation numbers arose in the study of the differential equations on a torus. In 1885 Poincaré considered such an equation without
singular points. A solution that starts at the angle $\omega_0$ on a meridian returns to the meridian at an angle $\omega_1=\psi(\omega_0)$,
where $\psi$ is continuous and increasing and $\psi(\omega_0+2\pi)=\psi(\omega_0)+2\pi$ (pp. 226–227 of {cite}`Poincare1885Courbes`).
Poincaré leaves aside the case of closed solutions and shows that the average length of the arcs between successive points of return has a
limit, which does not depend on the point of return with which one begins (pp. 230–234 of {cite}`Poincare1885Courbes`). The paper also
mentions that this number depends continuously on the coefficients of the equation (p. 242 of {cite}`Poincare1885Courbes`).

In 1911 Levi studied the equation $\frac{d\theta}{dt}=\Theta(\theta,t)$ for a continuous function $\Theta$ that is periodic in both
variables and satisfies a Lipschitz condition, and proved that every solution has the form $\omega t+\varepsilon(t)$ with a constant
$\omega$ and a bounded function $\varepsilon$ (p. 800 of {cite}`Levi1911`). If no solution grows by an integral number of periods of
$\theta$ during an integral number of periods of $t$, then the increase of every solution during $k$ periods of $t$ lies between $N_k$ and
$N_k+1$ periods of $\theta$, where the integer $N_k$ does not depend on the solution. The comparison of $N_k$ and $N_i$ with $N_{ki}$ gives
a number $p$ with $|p-\frac1kN_k|<\frac1k$ (pp. 801–802 of {cite}`Levi1911`). In 1916 Bohl gave another proof of Levi's theorem, which
compares the increase during $mn$ periods with the increases during $m$ and during $n$ periods, and remarked that the theorem follows from
the work of Poincaré (pp. 321 and 324 of {cite}`Bohl1916`). The proof of {prf:ref}`thm-existence-of-the-translation-number` makes the same
comparison.

Kneser treated the homeomorphisms of a closed curve onto itself in 1924, for the study of families of curves on the torus. If such a
homeomorphism preserves the orientation and has the lift $f$, then there is exactly one number $c$ with $m_n\leq nc\leq m_n+1$ for all
$n\geq1$, where $m_n$ is an integer with $m_n\leq f^n(0)\leq m_n+1$ (pp. 142–143 of {cite}`Kneser1924`). As a supremum along the orbit of
$0$ Kneser obtains a nondecreasing function $\chi$ with $\chi(s+1)=\chi(s)+1$ and $\chi(f(s))=\chi(s)+c$, for rational and for irrational
$c$ (p. 143 of {cite}`Kneser1924`). This is the semiconjugacy of {prf:ref}`thm-semiconjugacy-with-a-translation`(1) for homeomorphisms. In
Denjoy's paper of 1932 the number appears as the common limit of the least and the greatest value of the displacement of the $n$th return,
divided by $2\pi n$ (Section 6, p. 339 of {cite}`Denjoy1932`). Van Kampen's paper of 1935 has the existence of the limit of $\frac1nf^n(x)$
for homeomorphisms of a simple closed curve (p. 143 of {cite}`VanKampen1935Curve`). It says that it uses a proof of Nielsen (p. 142 of
{cite}`VanKampen1935Curve`), whose paper of 1928 {cite:p}`Nielsen1928` was not seen for this page.

Herman's memoir of 1979 contains a systematic account for the lifts of the homeomorphisms of the circle that preserve the orientation. It
has the bound $|F^n(x)-x-n\tau(F)|<1$, the invariance under a continuous semiconjugacy that need not be invertible, and the rule for
commuting maps (Chapter II, 2.3–2.6, 2.10, and 2.11, pp. 20–22 of {cite}`Herman1979`). Herman ascribes the continuity of the translation
number to Arnold, and also the fact that the function $t\mapsto\tau(F+t)$ takes every irrational value only once (pp. 19, 30, and 34 of
{cite}`Herman1979`). The description of the intervals on which this function has a given rational value is there as well (Chapter III, 2.7,
p. 32 of {cite}`Herman1979`), and so is {prf:ref}`thm-strict-comparison-of-translation-numbers` for the elements of $\mathcal{H}$, in the
form that $F\circ G^{-1}$ has a fixed point if $F$ and $G$ have the same irrational translation number (Chapter III, 4.1.5, p. 35 of
{cite}`Herman1979`). In 1983 Herman applied this to a diffeomorphism of an annulus that turns the vertical direction to one side, and to its
restrictions to two disjoint invariant curves that are graphs (Chapter I, 2.4.1–2.4.3, p. 10 of {cite}`Herman1983`). For the maps
$x\mapsto x+a+\varepsilon\sin(2\pi x)$ Ghys describes the function $a\mapsto\tau$ as an example of Arnold (p. 358 of {cite}`Ghys2001`).
Arnold's paper of 1961 {cite:p}`Arnold1961` was not seen for this page.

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
(pp. 349–350 of {cite}`Ghys2001`).

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. In Mathlib the file
`Mathlib/Dynamics/Circle/RotationNumber/TranslationNumber.lean` (by Yury Kudryashov) defines the monoid `CircleDeg1Lift` of the monotone
maps of degree one and their translation numbers. It contains the existence of the translation number, the rules for it, the comparison with
integers and with strict bounds, the point that is moved by the translation number, the criterion for rational translation numbers, and
{prf:ref}`thm-actions-with-equal-translation-numbers`, which it calls a version of a proposition of Ghys (Proposition 5-4, p. 95 of
{cite}`Ghys1987`). Tau Ceti adds, in the directory `TauCeti/Dynamics/Circle/RotationNumber`, the continuous injective maps and the extreme
values of the displacement (`Displacement.lean`, which also states the criteria for integral values as equivalences) and the strict
comparison at irrational values for continuous maps (`Comparison.lean`), all by the Tau Ceti contributors. The strict comparison without
continuity ({prf:ref}`prop-strict-comparison-without-continuity`), the continuity of the translation number
({prf:ref}`thm-continuity-of-the-translation-number`), and {prf:ref}`thm-translation-numbers-of-translates` are not formalised in these
libraries. The existence of a semiconjugacy in {prf:ref}`thm-semiconjugacy-with-a-translation`(1) and in
{prf:ref}`prop-semiconjugacies-to-an-invertible-map` is formalised only for two invertible maps, without a bound for its displacement.
