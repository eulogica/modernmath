(sec-circle-rotations)=
# Rotations of the circle

A rotation of the circle moves every point by the same angle. If the angle is a rational multiple of the full turn, every point returns to
its place after a fixed number of steps, and its orbit is finite. If the angle is an irrational multiple of the full turn, no point ever
returns, and every orbit is dense in the circle. For example, the rotation by two fifths of the full turn brings every point back after five
steps, which add up to two full turns. After $n$ steps of the rotation by $\alpha$ full turns a point is close to its first place if and
only if $n\alpha$ is close to an integer. So statements on the orbits of rotations are statements on the approximation of real numbers by
fractions.

This page contains, as its main results, the description of the orbits of rational rotations ({prf:ref}`thm-orbits-of-rational-rotations`);
the theorem that every orbit of a rotation is dense or finite ({prf:ref}`thm-dense-or-finite-orbits`); the theorem that an irrational
rotation maps no closed set into itself except the empty set and the whole circle
({prf:ref}`thm-closed-invariant-sets-of-irrational-rotations`); and the theorem that two rotations are topologically conjugate only if they
are equal or inverse to each other ({prf:ref}`thm-conjugate-circle-rotations`).

It also contains the definition of a rotation ({prf:ref}`def-circle-rotation`); the rules for powers and distances
({prf:ref}`prop-rules-for-circle-rotations`); the description of all isometries of the circle ({prf:ref}`prop-isometries-of-the-circle`);
the description of the sets that a rational rotation maps into themselves ({prf:ref}`prop-invariant-sets-of-rational-rotations`); a bound
for the time that an orbit of an irrational rotation needs to come close to a given point
({prf:ref}`prop-uniform-returns-of-irrational-rotations`); Dirichlet's approximation theorem, which bounds the time that an orbit of any
rotation needs to come close to its first point ({prf:ref}`prop-dirichlet-returns-of-rotations`); the approximation of irrational numbers by
fractions from one side ({prf:ref}`cor-approximation-from-below`); and examples, among them the sequence of perfect fifths in music
({prf:ref}`ex-circle-rotations`).

The lengths of the arcs into which the first $N$ points of an orbit divide the circle are the subject of [](#sec-three-gap-theorem).

**Conventions.** The notation is that of [](#sec-circle-group). For a real number $p>0$ the circle of length $p$ is the compact group
$\mathbb{T}_p=\mathbb{R}/p\mathbb{Z}$, written additively, with the projection $\pi_p\colon\mathbb{R}\to\mathbb{T}_p$ and the invariant
metric $d_p$ of {prf:ref}`prop-circle-metric`. For $p=1$ we write $\mathbb{T}=\mathbb{T}_1$, $\pi=\pi_1$, and $d=d_1$. Further,
$\mathbb{N}=\{0,1,2,\dots\}$, and $f^n$ is the $n$th iterate of a map $f$ of a set into itself; if $f$ is bijective, $f^{-n}$ is the $n$th
iterate of $f^{-1}$.

(sec-cr-rotations)=
## Rotations and isometries

:::{prf:definition} Rotation of the circle
:label: def-circle-rotation

Let $p>0$, and let $u\in\mathbb{T}_p$.

1. The *rotation* of $\mathbb{T}_p$ by $u$ is the map $R_u\colon\mathbb{T}_p\to\mathbb{T}_p$ with $R_u(v)=v+u$.
1. The *forward orbit* of a point $v\in\mathbb{T}_p$ under $R_u$ is the set $\{R_u^n(v):n\in\mathbb{N}\}$.
1. Let $u=\pi_p(a)$ with $a\in\mathbb{R}$. The rotation $R_u$ is *rational* if $\frac ap$ is a rational number, and *irrational* otherwise.
   This does not depend on the choice of $a$, and $R_u$ is rational if and only if $u$ has finite order in $\mathbb{T}_p$
   ({prf:ref}`prop-circle-torsion`(1)).
:::

:::{prf:proposition} Rules for rotations
:label: prop-rules-for-circle-rotations

Let $p>0$, and let $u,v\in\mathbb{T}_p$.

1. We have $R_u\circ R_v=R_{u+v}=R_v\circ R_u$. In particular $R_0$ is the identity, $R_u$ is bijective with the inverse $R_{-u}$, and
   $R_u^n=R_{nu}$ for every $n\in\mathbb{Z}$.
1. We have $d_p(R_u(w),R_v(w))=d_p(u,v)$ for every $w\in\mathbb{T}_p$. Every rotation is an isometry of $\mathbb{T}_p$ onto itself for the
   metric $d_p$, and the map $u\mapsto R_u$ is an injective homomorphism from $\mathbb{T}_p$ to the group of these isometries.
1. If $u\neq0$, then $R_u$ has no fixed point.
1. Let $e\colon\mathbb{T}_p\to\mathbb{S}$, $e(\pi_p(x))=e^{2\pi ix/p}$, be the isomorphism onto the group $\mathbb{S}$ of the complex
   numbers of absolute value $1$. Then $e(R_u(w))=e(u)e(w)$ for every $w\in\mathbb{T}_p$. For $u=\pi_p(a)$ the map $R_u$ therefore
   corresponds to the rotation of the unit circle by the angle $2\pi\frac ap$.
:::

:::{prf:proof}
(1) The three maps send $w$ to $w+u+v$. The other claims follow from this.

(2) The metric $d_p$ is invariant under translations ({prf:ref}`prop-circle-metric`(1)). So $d_p(w+u,w+v)=d_p(u,v)$, and
$d_p(w+u,w'+u)=d_p(w,w')$ for all $w,w'\in\mathbb{T}_p$. The map $u\mapsto R_u$ is a homomorphism by (1), and it is injective because
$R_u(0)=u$.

(3) If $w+u=w$, then $u=0$.

(4) The map $e$ is a homomorphism ({prf:ref}`thm-circle-isomorphism`(1)).
:::

Besides the rotations, the only isometries of the circle are the reflections.

:::{prf:proposition} Isometries of the circle
:label: prop-isometries-of-the-circle

Let $p>0$, and let $f\colon\mathbb{T}_p\to\mathbb{T}_p$ be an isometric map for the metric $d_p$. Then there is $v\in\mathbb{T}_p$ such that
$f=R_v$, that is, $f(w)=w+v$ for all $w\in\mathbb{T}_p$, or $f(w)=v-w$ for all $w\in\mathbb{T}_p$.
:::

:::{prf:proof}
Let $v=f(0)$. The map $g$ with $g(w)=f(w)-v$ is isometric, and $g(0)=0$. We show that $g(w)=w$ for all $w$, or $g(w)=-w$ for all $w$. Let
$w=\pi_p(x)$ with $|x|\leq\frac p2$. By {prf:ref}`prop-circle-metric`(2) the points at the distance $|x|$ from $0$ are $w$ and $-w$. Since
$d_p(g(w),0)=d_p(w,0)=|x|$, we have $g(w)=w$ or $g(w)=-w$.

Let $c=\pi_p(\frac p4)$. Replacing $g$ by $-g$ if necessary, we may assume that $g(c)=c$, and we have to show that $g(w)=w$ for all $w$. If
$w=-w$, this is clear. Otherwise $w=\pi_p(x)$ with $0<|x|<\frac p2$. If $x>0$, then $d_p(w,c)=|x-\frac p4|<\frac p4$, whereas $d_p(-w,c)$ is
the smaller of the numbers $x+\frac p4$ and $\frac{3p}4-x$, and both are greater than $\frac p4$. If $x<0$, then in the same way
$d_p(w,c)>\frac p4>d_p(-w,c)$. So $d_p(w,c)\neq d_p(-w,c)$. Since $d_p(g(w),c)=d_p(g(w),g(c))=d_p(w,c)$, it follows that $g(w)=w$.
:::

A map $w\mapsto v-w$ is called a reflection. It is its own inverse, and it has two fixed points: if $v=\pi_p(b)$, they are $\pi_p(\frac b2)$
and $\pi_p(\frac{b+p}2)$.

(sec-cr-orbits)=
## Orbits

Since $R_u^n(v)=v+nu$, all orbits of $R_u$ are translates of the orbit of $0$, which consists of the multiples of $u$. So the number of
points of the orbits, and whether they are dense, depend only on the order of $u$.

:::{prf:theorem} Orbits of rational rotations
:label: thm-orbits-of-rational-rotations

Let $p>0$, and let $u=\pi_p(a)$ with $\frac ap=\frac mn$, where $m$ and $n\geq1$ are coprime integers.

1. The map $R_u^n$ is the identity, and every point of $\mathbb{T}_p$ is a periodic point of $R_u$ with the minimal period $n$.
1. The forward orbit of a point $v\in\mathbb{T}_p$ consists of the $n$ points $v+\pi_p(\frac{kp}n)$ with $0\leq k<n$.
:::

:::{prf:proof}
By {prf:ref}`prop-circle-torsion`(1) the element $u$ has the order $n$.

(1) For $k\in\mathbb{N}$ and $v\in\mathbb{T}_p$ we have $R_u^k(v)=v+ku$ by {prf:ref}`prop-rules-for-circle-rotations`(1). This is equal to
$v$ if and only if $ku=0$, that is, if and only if $n$ divides $k$.

(2) The elements $ku$ with $0\leq k<n$ are $n$ different elements $w$ with $nw=0$. By {prf:ref}`prop-circle-torsion`(2) there are only $n$
such elements, the elements $\pi_p(\frac{kp}n)$ with $0\leq k<n$. So $\{ku:k\in\mathbb{N}\}$ is the set of these elements, and the forward
orbit of $v$ is obtained by adding $v$.
:::

A rational rotation maps many closed sets into themselves, for example each of its forward orbits. All of them are obtained from the map
that multiplies every point by the order of $u$.

:::{prf:proposition} Invariant sets of rational rotations
:label: prop-invariant-sets-of-rational-rotations

Let $p>0$, let $u\in\mathbb{T}_p$ have the finite order $n$, and let $\nu\colon\mathbb{T}_p\to\mathbb{T}_p$ be the map with $\nu(w)=nw$.

1. If a set $A\subseteq\mathbb{T}_p$ satisfies $R_u(A)\subseteq A$, then $R_u(A)=A$, and $A$ is a union of forward orbits of $R_u$.
1. The map $\nu$ is surjective, and the forward orbits of $R_u$ are the preimages of the points of $\mathbb{T}_p$ under $\nu$.
1. The closed sets $F\subseteq\mathbb{T}_p$ with $R_u(F)\subseteq F$ are the preimages of the closed subsets of $\mathbb{T}_p$ under $\nu$.
:::

:::{prf:proof}
(1) If $R_u(A)\subseteq A$, then $A$ contains the forward orbit of each of its points, and so it is the union of these orbits. Since $nu=0$,
the map $R_u^n$ is the identity ({prf:ref}`prop-rules-for-circle-rotations`(1)), and $A=R_u^n(A)\subseteq R_u(A)$.

(2) The map $\nu$ is surjective, because $n\pi_p(\frac xn)=\pi_p(x)$ for every $x\in\mathbb{R}$. The elements $ku$ with $0\leq k<n$ are $n$
different elements $c$ with $nc=0$, and by {prf:ref}`prop-circle-torsion`(2) there are no others. For $w,w'\in\mathbb{T}_p$ we have
$\nu(w)=\nu(w')$ if and only if $n(w'-w)=0$. So this holds if and only if $w'=w+ku$ with $0\leq k<n$, that is, if and only if $w'$ is in the
forward orbit of $w$.

(3) Let $F$ be closed with $R_u(F)\subseteq F$. By (1) and (2) it is a union of preimages of points under $\nu$, and so it is the preimage
of its image $\nu(F)$. The set $F$ is compact, because $\mathbb{T}_p$ is compact, and $\nu$ is continuous. So $\nu(F)$ is compact, and hence
closed, because $\mathbb{T}_p$ is a Hausdorff space. Conversely, the preimage of a closed set under $\nu$ is closed, and $R_u$ maps it into
itself, because $\nu(w+u)=nw+nu=\nu(w)$.
:::

The orbits of irrational rotations are of the opposite kind: they are dense. This is known from [](#sec-circle-group). The second claim of
the next theorem is the equivalence of the conditions (b), (d), and (e) in {prf:ref}`thm-circle-dense-subgroups`(2), in the language of
rotations. The first claim adds that there is nothing between the finite and the dense orbits.

:::{prf:theorem} Orbits are dense or finite
:label: thm-dense-or-finite-orbits

Let $p>0$, and let $u\in\mathbb{T}_p$. The forward orbit $\{nu:n\in\mathbb{N}\}$ of $0$ under $R_u$ is dense in $\mathbb{T}_p$ or finite,
and never both. For every $v\in\mathbb{T}_p$ the forward orbit $\{v+nu:n\in\mathbb{N}\}$ of $v$ is dense if and only if $u$ has infinite
order, that is, if and only if the rotation $R_u$ is irrational.
:::

:::{prf:proof}
By {prf:ref}`prop-rules-for-circle-rotations`(1) we have $R_u^n(v)=v+nu$. If $u$ has infinite order, then $\{nu:n\geq1\}$ is dense by
{prf:ref}`thm-circle-dense-subgroups`(2). Its image under the homeomorphism $R_v$ is contained in the forward orbit of $v$, which is
therefore dense. If $u$ has finite order, then the rotation is rational, and the forward orbit of $v$ is finite by
{prf:ref}`thm-orbits-of-rational-rotations`(2). A finite set is compact, and hence closed in the Hausdorff space $\mathbb{T}_p$. So no
finite set is dense, because $\mathbb{T}_p$ is not finite. This proves the second claim. Moreover the forward orbit of $0$ is dense if $u$
has infinite order and finite if $u$ has finite order, and it is never both, which is the first claim.
:::

The forward orbit of $v$ is the translate of the forward orbit of $0$ by $v$. So every forward orbit of a rotation is dense or finite, and
never both. In contrast to {prf:ref}`prop-invariant-sets-of-rational-rotations`, the only closed sets that an irrational rotation maps into
themselves are the empty set and the whole circle. This is a case of a general fact. By {prf:ref}`thm-circle-dense-subgroups`(2) the powers
of an irrational rotation $R_u$ form a minimal action of the monoid $\mathbb{N}$ on $\mathbb{T}_p$ ({prf:ref}`def-minimal-action`), and a
minimal action has no other closed invariant sets ({prf:ref}`prop-minimal-action`(2)). The next theorem states this for rotations and gives
the short proof.

:::{prf:theorem} Closed invariant sets of irrational rotations
:label: thm-closed-invariant-sets-of-irrational-rotations

Let $p>0$, and let $u\in\mathbb{T}_p$ have infinite order. If $F\subseteq\mathbb{T}_p$ is a nonempty closed set with $R_u(F)\subseteq F$,
then $F=\mathbb{T}_p$.
:::

:::{prf:proof}
Let $v\in F$. Then $F$ contains the forward orbit of $v$, which is dense by {prf:ref}`thm-dense-or-finite-orbits`. Since $F$ is closed,
$F=\mathbb{T}_p$.
:::

(sec-cr-returns)=
## Times of return

Every orbit of an irrational rotation comes close to every point of the circle. The time that this takes is bounded, and the bound depends
neither on the orbit nor on the point.

:::{prf:proposition} Uniform returns of irrational rotations
:label: prop-uniform-returns-of-irrational-rotations

Let $p>0$, let $u\in\mathbb{T}_p$ have infinite order, and let $\varepsilon>0$. Then there is an integer $N\geq1$ such that for all
$v,w\in\mathbb{T}_p$ and every $k\in\mathbb{N}$ there is an integer $n$ with $k\leq n<k+N$ and $d_p(R_u^n(v),w)<\varepsilon$.
:::

:::{prf:proof}
The forward orbit $\{nu:n\in\mathbb{N}\}$ of $0$ is dense by {prf:ref}`thm-dense-or-finite-orbits`. So the open balls with the radius
$\varepsilon$ around its points cover $\mathbb{T}_p$. Since $\mathbb{T}_p$ is compact, there is $N\geq1$ such that the balls around the
points $nu$ with $0\leq n<N$ cover $\mathbb{T}_p$. Let $v$, $w$, and $k$ be given. There is $j$ with $0\leq j<N$ and
$d_p(ju,w-v-ku)<\varepsilon$. For $n=k+j$ we obtain $d_p(R_u^n(v),w)=d_p(v+ku+ju,w)<\varepsilon$, because the metric is invariant under
translations.
:::

For the return of an orbit to its first point there is an explicit bound, which holds for all rotations.

:::{prf:proposition} Dirichlet's approximation theorem
:label: prop-dirichlet-returns-of-rotations

Let $p>0$, let $u\in\mathbb{T}_p$, and let $N\geq1$ be an integer. Then there is an integer $n$ with $1\leq n\leq N$ and

$$
d_p(nu,0)\leq\frac p{N+1}.
$$

So $d_p(R_u^n(v),v)\leq\frac p{N+1}$ for every $v\in\mathbb{T}_p$. In particular, for every real number $\alpha$ there are integers $m$ and
$n$ with $1\leq n\leq N$ and $|n\alpha-m|\leq\frac1{N+1}$.
:::

:::{prf:proof}
For $0\leq k\leq N$ let $x_k\in[0,p)$ be the number with $\pi_p(x_k)=ku$. Then $x_0=0$. Let $y_0\leq y_1\leq\dots\leq y_N$ be the numbers
$x_0,\dots,x_N$ in increasing order, beginning with $y_0=x_0$, and let $y_{N+1}=p$. The $N+1$ differences $y_{i+1}-y_i$ are nonnegative, and
their sum is $p$. So one of them is at most $\frac p{N+1}$. Since $\pi_p(p)=0=\pi_p(x_0)$, this difference is the difference of
representatives of $ju$ and $ku$ for two different indices $j<k$ between $0$ and $N$. By {prf:ref}`prop-circle-metric` we have
$d_p((k-j)u,0)=d_p(ku,ju)\leq\frac p{N+1}$, and $n=k-j$ has the required property.

The second claim follows from $R_u^n(v)=v+nu$ and the invariance of the metric. The last claim is the case $p=1$ and $u=\pi(\alpha)$, since
$d(\pi(n\alpha),0)$ is the minimum of the numbers $|n\alpha-m|$ with $m\in\mathbb{Z}$.
:::

Dirichlet's theorem does not tell on which side of its first point the orbit returns. For an irrational rotation both sides occur.

:::{prf:corollary} Approximation from below
:label: cor-approximation-from-below

Let $\alpha$ be an irrational number, and let $\varepsilon>0$. Then there are integers $m$ and $n$ with $n\geq1$ and
$0<m-n\alpha<\varepsilon$.
:::

:::{prf:proof}
The set $W=\pi((-\varepsilon,0))$ is open and not empty. By {prf:ref}`thm-circle-dense-subgroups`(3) there is $n\geq1$ with
$\pi(n\alpha)\in W$. So there is an integer $m$ with $-\varepsilon<n\alpha-m<0$.
:::

Applied to the irrational number $-\alpha$, the corollary gives also integers $m$ and $n\geq1$ with $0<n\alpha-m<\varepsilon$.

(sec-cr-conjugacy)=
## Conjugate rotations

Two maps $f$ and $f'$ of a topological space into itself are called topologically conjugate if there is a homeomorphism $h$ of the space
onto itself with $h\circ f=f'\circ h$. Such a homeomorphism carries the orbits of $f$ to the orbits of $f'$. The size and the density of the
orbits do not distinguish all rotations: all orbits of irrational rotations are dense, and the orbits of rational rotations with the same
denominator have the same number of points. The next theorem shows that rotations by different angles are nevertheless not conjugate, unless
they are inverse to each other.

:::{prf:theorem} Conjugate rotations
:label: thm-conjugate-circle-rotations

Let $p>0$, and let $u,v\in\mathbb{T}_p$. There is a homeomorphism $h$ of $\mathbb{T}_p$ onto itself with $h\circ R_u=R_v\circ h$ if and only
if $v=u$ or $v=-u$.
:::

:::{prf:proof}
If $v=u$, let $h$ be the identity. If $v=-u$, let $h(w)=-w$; then $h(w+u)=h(w)+v$.

Conversely let $h$ be such a homeomorphism. Since rotations commute, $R_{-h(0)}\circ h$ has the same property, and so we may assume that
$h(0)=0$. By {prf:ref}`thm-circle-topology`(1) the projection $\pi_p$ restricts to a homeomorphism of the interval $(0,p)$ onto
$\mathbb{T}_p\setminus\{0\}$. So there is a homeomorphism $g$ of $(0,p)$ onto itself with $h(\pi_p(x))=\pi_p(g(x))$ for $0<x<p$. By
{prf:ref}`thm-injective-continuous-order` it is strictly increasing or strictly decreasing. If it is strictly decreasing, we replace $h$ by
$w\mapsto-h(w)$ and $v$ by $-v$; then $g(x)$ is replaced by $p-g(x)$. So we may assume that $g$ is strictly increasing, and we show that
$v=u$.

For $n\geq1$ let $C_n=\{w\in\mathbb{T}_p:nw=0\}$. By {prf:ref}`prop-circle-torsion`(2) this group consists of $0$ and the points
$\pi_p(\frac{kp}n)$ with $1\leq k<n$. If $h(C_n)=C_n$, then $g$ maps the finite set $\{\frac{kp}n:1\leq k<n\}$ onto itself. Since $g$ is
strictly increasing, it fixes every element of this set, and so $h(w)=w$ for all $w\in C_n$.

For $k\in\mathbb{Z}$ and $w\in\mathbb{T}_p$ we have $h(w+ku)=h(w)+kv$, because $h\circ R_u^k=R_v^k\circ h$. In particular $h(ku)=kv$, and
hence

$$
h(w+ku)=h(w)+h(ku).
$$

Suppose first that $u$ has finite order $n$. Then $nv=h(nu)=0$. So $C_n$ contains $u$ and $v$. The $n$ elements $ku$ with $0\leq k<n$ are
different, and so are their images $kv$. Both families therefore consist of all elements of $C_n$, and $h(C_n)=C_n$. It follows that
$v=h(u)=u$.

Suppose now that $u$ has infinite order. For fixed $w$ the continuous maps $w'\mapsto h(w+w')$ and $w'\mapsto h(w)+h(w')$ agree on the set
$\{ku:k\in\mathbb{Z}\}$, which is dense by {prf:ref}`thm-dense-or-finite-orbits`. So they are equal ({prf:ref}`prop-coincidence-set`(2)),
and $h$ is a homomorphism. Hence $h(C_n)\subseteq C_n$ for every $n\geq1$. Since $h$ is injective and $C_n$ is finite, $h(C_n)=C_n$, and so
$h(w)=w$ for all $w\in C_n$. The union of the groups $C_n$ is an infinite subgroup of $\mathbb{T}_p$, which is dense by
{prf:ref}`thm-circle-dense-subgroups`(1). So $h$ is the identity, again by {prf:ref}`prop-coincidence-set`(2), and $v=h(u)=u$.
:::

For example, the rotations of $\mathbb{T}$ by $\pi(\frac15)$ and by $\pi(\frac25)$ are not topologically conjugate, although all forward
orbits of both maps have five points. For the circle $\mathbb{T}$ the theorem also follows from the rules for rotation numbers
({prf:ref}`prop-rules-for-rotation-numbers`(1) and (3)).

:::{prf:example}
:label: ex-circle-rotations

1. Let $u=\pi(\frac25)$. The points $0,u,2u,3u,4u$ of $\mathbb{T}$ have the representatives $0,\frac25,\frac45,\frac15,\frac35$, and $5u=0$.
   The map $R_u$ runs through the five points $\pi(\frac k5)$ of its forward orbit in this order.
1. Musical tones whose frequencies have a power of $2$ as their quotient are heard as the same note in different octaves. If the frequency
   is measured in multiples of the frequency of a fixed tone, then the note of a tone of frequency $f$ is described by the point
   $\pi(\log_2f)$ of $\mathbb{T}$. A perfect fifth multiplies the frequency by $\frac32$. So passing from a note to its fifth is the
   rotation by $\pi(\theta)$ with $\theta=\log_2\frac32$. The number $\theta$ is irrational: if $n\theta=m$ with integers $n\geq1$ and $m$,
   then $3^n=2^{m+n}$, which is impossible, because $3^n$ is odd and greater than $1$. So a sequence of perfect fifths never returns to its
   first note, but by {prf:ref}`thm-dense-or-finite-orbits` it comes arbitrarily close to every note. After twelve fifths it is close to the
   first note, because $\bigl(\tfrac32\bigr)^{12}\approx129.7$ and $2^7=128$. In twelve-tone equal temperament the factor $\frac32$ is
   replaced by $2^{7/12}$. This gives the rotation by $\pi(\frac7{12})$, whose forward orbits have twelve points.
:::

% history

The return of an orbit to its first point is the older subject. In a note of 1842 Dirichlet recalls, as known for a long time from the
theory of continued fractions, that for an irrational number $\alpha$ there are infinitely many pairs of integers $x$ and $y$ for which
$x-\alpha y$ is smaller than $\frac1y$ in absolute value (p. 93 of {cite}`Dirichlet1842`). The note extends this to linear forms
$x_0+\alpha_1x_1+\dots+\alpha_mx_m$ that vanish for no integers except $x_0=\dots=x_m=0$: there are infinitely many systems of integers with
$x_1,\dots,x_m$ not all zero for which the form is smaller in absolute value than $s^{-m}$, where $s$ is the greatest of the numbers
$|x_1|,\dots,|x_m|$. The proof divides the interval from $0$ to $1$ into $(2n)^m$ equal parts and considers $(2n+1)^m$ values of the form
modulo $1$, two of which must lie in the same part (p. 94 of {cite}`Dirichlet1842`). For $m=1$ this is the idea of
{prf:ref}`prop-dirichlet-returns-of-rotations`. Hardy and Wright present it for one number. They add that it does not tell on which side of
an integer the multiple lies, and that continued fractions give both sides, as in {prf:ref}`cor-approximation-from-below` (Section 11.3 of
{cite}`HardyWright2008`). The bound of the proposition is proved in the same book by Farey series (Theorem 36 of {cite}`HardyWright2008`).

That the orbit of an irrational rotation comes close to every point follows from a theorem that Chebyshev published in 1866. For an
irrational number $a$ and a given number $b$ there are infinitely many pairs of integers $x$ and $y$ for which $y-ax$ differs from $b$ by
less than $\frac2x$; for some of these pairs $y-ax$ is greater than $b$, and for others it is smaller (p. 679 of {cite}`Tchebychef1866`).
Chebyshev restates this for the terms $ax+b$ of an arithmetic progression with irrational difference: the fractional part of $ax+b$ is less
than $\frac2x$ for infinitely many positive integers $x$ (p. 680 of {cite}`Tchebychef1866`). In 1884 Kronecker studied the approximate
solution of systems of linear equations in integers. The paper begins with the simplest cases, which, as its introduction says, Jacobi had
treated half a century before, in a paper dated 14 February 1834. The first of them is that, for two real numbers $a$ and $a'$ with
irrational ratio, the numbers $aw+a'w'$ with integers $w$ and $w'$ of either sign come arbitrarily close to every real number. Kronecker
adds that certain approximate solutions had been given by Chebyshev and after that by Hermite (introduction and §1 of
{cite}`Kronecker1884`). The density of the fractional parts of the multiples $n\vartheta$ with $n\geq1$ of an irrational number $\vartheta$
is called Kronecker's theorem in one dimension by Hardy and Wright, who give several proofs (Theorem 439 and Section 23.2 of
{cite}`HardyWright2008`). One of them takes place on the circle: a longest open arc without points of the orbit would be carried by the
rotations by $-u$, $-2u$, $-3u$, and so on to infinitely many arcs of the same length, no two of which overlap.

The history of minimal sets is told on [](#sec-minimal). Walters proves that the rotation of a compact metric group by an element $a$ is
minimal if and only if the powers of $a$ are dense (Theorem 5.4 of {cite}`Walters1982`). The same book contains the theorem that two minimal
homeomorphisms of compact metric spaces, both with topological discrete spectrum, are topologically conjugate if and only if they have the
same eigenvalues (Theorem 5.19 of {cite}`Walters1982`). The eigenvalues of a minimal rotation of a compact abelian metric group by $a$ are
the values at $a$ of the characters of the group (p. 136 of {cite}`Walters1982`). For an irrational rotation of the circle they form an
infinite cyclic group, which determines $u$ up to the sign. So {prf:ref}`thm-conjugate-circle-rotations` for irrational rotations is a case
of that theorem.

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. In Mathlib the circle of length $p$ is the group `AddCircle` with the
parameter $p$. The orders of its elements are in `Mathlib/Topology/Instances/AddCircle/Defs.lean` (by Oliver Nash), and the density of the
integer multiples of an element of infinite order is in `Mathlib/Topology/Instances/AddCircle/DenseSubgroup.lean` (by Yury Kudryashov). The
file `Mathlib/NumberTheory/WellApproximable.lean` (by Oliver Nash) contains Dirichlet's approximation theorem for the circle, and
`Mathlib/NumberTheory/DiophantineApproximation/Basic.lean` (by Michael Geißer and Michael Stoll) contains it for real numbers. Forward
orbits of irrational rotations, the alternative between dense and finite orbits, closed invariant sets, and the approximation from below are
in `TauCeti/Dynamics/Rotation/Orbit.lean`, and the points of the orbit of $0$ under a rational rotation are in
`TauCeti/Algebra/AddCircle.lean` (both by the Tau Ceti contributors). The invariant sets of rational rotations
({prf:ref}`prop-invariant-sets-of-rational-rotations`), the description of the isometries of the circle
({prf:ref}`prop-isometries-of-the-circle`), the uniform bound for the times of return
({prf:ref}`prop-uniform-returns-of-irrational-rotations`), and the classification of the rotations up to conjugacy
({prf:ref}`thm-conjugate-circle-rotations`) are not formalised in these libraries.
