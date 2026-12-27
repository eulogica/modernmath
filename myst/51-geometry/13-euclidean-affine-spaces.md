---
description: "Points, vectors, and distances in Euclidean affine spaces: Cartesian and barycentric coordinates, isometries, perpendiculars, reflections, and the perpendicular bisector."
---

(sec-euclidean-affine-spaces)=
# Euclidean affine spaces

A Euclidean affine space is a set of points, such as the plane or the three-dimensional space of
elementary geometry, in which the difference of any two points is a vector, and their distance is
the length of this vector. The vectors form a real inner product space, which may have any
dimension. A reader who is interested only in the plane can take the dimension to be two
throughout; the hyperplanes are then the lines.

No point of a Euclidean affine space is distinguished. If the dimension is finite, however, the
choice of a point and of an orthonormal basis gives every point its Cartesian coordinates
({prf:ref}`prop-cartesian-coordinates`). Lines, midpoints, perpendiculars, and reflections are
defined by means of vectors, but they can often be recognised by distances alone.

For example, the points of the plane that have the same distance from $A=(0,0)$ and $B=(4,2)$ form the line
$2x+y=5$. This line passes through the midpoint $(2,1)$ of $A$ and $B$, and it is orthogonal to the
line through $A$ and $B$ ({prf:ref}`prop-perpendicular-bisector`).

This page contains:

- {prf:ref}`def-euclidean-space`: Euclidean affine spaces;
- {prf:ref}`prop-euclidean-distance`: the distance and the inner product;
- {prf:ref}`prop-cartesian-coordinates`: Cartesian coordinates;
- {prf:ref}`def-euclidean-lines`: affine subspaces, lines, and segments;
- {prf:ref}`prop-affine-combinations`: affine combinations and barycentric coordinates;
- {prf:ref}`prop-distance-affine-combinations`: the distances between affine combinations;
- {prf:ref}`cor-stewart`: Stewart's theorem, and the length of a median;
- {prf:ref}`prop-betweenness`: equality in the triangle inequality;
- {prf:ref}`thm-isometric-maps-affine`: maps that preserve distances are affine;
- {prf:ref}`thm-congruent-families`: congruent families of points;
- {prf:ref}`prop-foot-of-perpendicular`: the foot of a perpendicular;
- {prf:ref}`def-euclidean-reflection` and {prf:ref}`prop-euclidean-reflection`: projections and reflections;
- {prf:ref}`prop-perpendicular-bisector`: the perpendicular bisector of two points.

Throughout, vector spaces are real, and $V$ is an inner product space ({prf:ref}`def-hilbert-space`) with the inner product
$\langle\cdot,\cdot\rangle$ and the norm $\|\cdot\|$. No assumption is made on its dimension or its completeness unless it is stated.

## Points, vectors, and distances

:::{prf:definition} Euclidean affine space
:label: def-euclidean-space

A *Euclidean affine space* with the *space of vectors* $V$ is a nonempty set $E$, whose elements are called *points*,
with a map $E\times V\to E$, $(P,v)\mapsto P+v$, such that

1. $P+0=P$ and $(P+u)+v=P+(u+v)$ for all $P\in E$ and $u,v\in V$;
1. for all $P,Q\in E$ there is exactly one vector $v\in V$ with $P+v=Q$. This vector is denoted by $Q-P$.

The *distance* of $P$ and $Q$ is $d(P,Q)=\|Q-P\|$. The *dimension* of $E$ is the dimension of $V$, and a *Euclidean plane* is a
Euclidean affine space of dimension $2$.
:::

The space $V$ itself, with its addition, is a Euclidean affine space with the space of vectors $V$. In particular, $\mathbb{R}^n$ with the inner product
$\langle x,y\rangle=\sum_ix_iy_i$ is a Euclidean affine space of dimension $n$. For $P,Q,R\in E$ and $u,v\in V$ the definition gives the rules $(Q-P)+(R-Q)=R-P$ and
$P-Q=-(Q-P)$, and $(P+u)-(Q+v)=(P-Q)+u-v$.

:::{prf:proposition} Distance and inner product
:label: prop-euclidean-distance

Let $E$ be a Euclidean affine space with the space of vectors $V$.

1. The distance is a metric on $E$, and $d(P+v,Q+v)=d(P,Q)$ for all $P,Q\in E$ and $v\in V$.
1. For all $O,P,Q\in E$,
   $$
   \langle P-O,Q-O\rangle=\tfrac12\bigl(d(O,P)^2+d(O,Q)^2-d(P,Q)^2\bigr).
   $$

:::

:::{prf:proof}
(1) We have $d(P,Q)=0$ if and only if $Q-P=0$, that is, $Q=P$. The distance is symmetric because $P-Q=-(Q-P)$, and the triangle inequality follows from
$R-P=(Q-P)+(R-Q)$ and the triangle inequality of the norm ({prf:ref}`prop-inner-product-norm`(1)). Finally $(Q+v)-(P+v)=Q-P$.

(2) Since $P-Q=(P-O)-(Q-O)$, {prf:ref}`prop-polarization`(1) gives
$d(P,Q)^2=d(O,P)^2-2\langle P-O,Q-O\rangle+d(O,Q)^2$.
:::

:::{prf:proposition} Cartesian coordinates
:label: prop-cartesian-coordinates

Let $E$ be a Euclidean affine space of finite dimension $n$ with the space of vectors $V$. Let $e_1,\dots,e_n$ be an orthonormal basis of $V$, which exists by {prf:ref}`prop-finite-orthonormal-bases`(1), and let $O\in E$. Then the map
$$
\mathbb{R}^n\to E,\qquad x\mapsto O+\sum_{i=1}^nx_ie_i,
$$
is an isometry. The numbers $x_i=\langle P-O,e_i\rangle$ are the *Cartesian coordinates* of the point $P=O+\sum_ix_ie_i$.
:::

:::{prf:proof}
By {prf:ref}`prop-orthonormal-coordinates`(2) the map $\mathbb{R}^n\to V$, $x\mapsto\sum_ix_ie_i$, is a linear bijection that preserves the norm, and $x_i=\langle\sum_jx_je_j,e_i\rangle$. Moreover $v\mapsto O+v$ is a bijection $V\to E$, and $(O+w)-(O+v)=w-v$.
:::

## Lines and affine combinations

:::{prf:definition} Affine subspaces, lines, and segments
:label: def-euclidean-lines

Let $E$ be a Euclidean affine space with the space of vectors $V$.

1. An *affine subspace* of $E$ is a set $Q+W=\{Q+w:w\in W\}$ with $Q\in E$ and a linear subspace $W$ of $V$. The space $W$ is the set of all differences of points of $Q+W$ and
   is called its *direction*. An affine subspace with the direction $W$ is itself a Euclidean affine space with the space of vectors $W$. A *line* is an affine subspace of dimension $1$, and a *plane* is one of
   dimension $2$.
1. A *hyperplane* of $E$ is a set $\{P\in E:\langle P-Q,u\rangle=0\}$ with $Q\in E$ and a vector $u\ne0$ of $V$, which is called a *normal vector* of the hyperplane. Two points $P,P'$ outside this
   hyperplane lie on the *same side* of it if $\langle P-Q,u\rangle$ and $\langle P'-Q,u\rangle$ have the same sign, and on *opposite sides* otherwise. In a Euclidean plane the hyperplanes are the lines.
1. Let $A,B\in E$. The *segment* with the endpoints $A$ and $B$ is $[A,B]=\{A+t(B-A):0\le t\le1\}$, and the *midpoint* of $A$ and $B$ is $A+\frac12(B-A)$. A point $P$ lies
   *between* $A$ and $B$ if $P\in[A,B]$, and *strictly between* $A$ and $B$ if moreover $P\ne A$ and $P\ne B$. If $A\ne B$, then $\{A+t(B-A):t\in\mathbb{R}\}$ is the only line that contains $A$ and
   $B$, and $\{A+t(B-A):t\ge0\}$ is the *ray* from $A$ through $B$. Points are *collinear* if they lie in an affine subspace of dimension at most $1$.
1. Points $A_0,\dots,A_n$ of $E$ are *affinely independent* if the vectors $A_1-A_0,\dots,A_n-A_0$ are linearly independent.

:::

So two points are affinely independent if and only if they are distinct, and three points if and only if they are not collinear. In a vector space the notion is that of {prf:ref}`def-affine-independent`. Two points outside a hyperplane $H$ lie on
the same side of $H$ if and only if the segment between them does not meet $H$, because
$t\mapsto\langle P+t(P'-P)-Q,u\rangle$ is an affine function of $t$. In particular the sides do not depend on the choice of $Q$ and $u$.

:::{prf:proposition} Affine combinations and barycentric coordinates
:label: prop-affine-combinations

Let $A_0,\dots,A_n$ be points of a Euclidean affine space $E$.

1. Let $w_0,\dots,w_n$ be real numbers with $\sum_iw_i=1$. The point $P+\sum_iw_i(A_i-P)$ is the same for all $P\in E$. It is denoted by $\sum_iw_iA_i$ and called the *affine combination* of
   $A_0,\dots,A_n$ with the *weights* $w_0,\dots,w_n$.
1. The set of all affine combinations of $A_0,\dots,A_n$ is the smallest affine subspace of $E$ that contains these points. It is called their *affine span*.
1. The points $A_0,\dots,A_n$ are affinely independent if and only if every point of their affine span is $\sum_iw_iA_i$ for only one family of weights $w_i$ with $\sum_iw_i=1$. Then
   the weights are called the *barycentric coordinates* of the point.

:::

:::{prf:proof}
(1) Let $P'\in E$. Since $A_i-P'=(A_i-P)+(P-P')$ and $\sum_iw_i=1$, we have
$$
P'+\sum_iw_i(A_i-P')=P'+(P-P')+\sum_iw_i(A_i-P)=P+\sum_iw_i(A_i-P).
$$

(2) For $P=A_0$ the affine combinations are the points $A_0+\sum_{i=1}^nw_i(A_i-A_0)$, and here the numbers $w_1,\dots,w_n$ are arbitrary. So they form the affine subspace $A_0+W$, where $W$ is the linear span of
the vectors $A_i-A_0$. It contains all $A_i$. An affine subspace that contains all $A_i$ is of the form $A_0+W'$, and $W'$ contains the vectors $A_i-A_0$, so it contains $W$.

(3) By the same description, the weights are determined by the point if and only if the vectors $A_1-A_0,\dots,A_n-A_0$ are linearly independent.
:::

In particular the affine independence of points does not depend on their order. The midpoint of $A$ and $B$ is $\frac12A+\frac12B$, and the line through two distinct points $A$ and $B$ consists of the points
$(1-t)A+tB$ with $t\in\mathbb{R}$.

:::{prf:proposition} Distances between affine combinations
:label: prop-distance-affine-combinations

Let $A_0,\dots,A_n$ be points of a Euclidean affine space $E$, and let $P=\sum_iw_iA_i$ and $P'=\sum_iw'_iA_i$ with $\sum_iw_i=\sum_iw'_i=1$.

1. For every $Q\in E$,
   $$
   d(P,Q)^2=\sum_iw_i\,d(A_i,Q)^2-\sum_{i<j}w_iw_j\,d(A_i,A_j)^2,
   $$
   and the last sum is equal to $\sum_iw_i\,d(A_i,P)^2$.
1. We have
   $$
   d(P,P')^2=-\sum_{i<j}(w_i-w'_i)(w_j-w'_j)\,d(A_i,A_j)^2.
   $$

:::

:::{prf:proof}
Let $c_0,\dots,c_n$ be real numbers with the sum $c$, and let $Q\in E$. We expand the square of the norm of $\sum_ic_i(A_i-Q)$ and use
$2\langle A_i-Q,A_j-Q\rangle=d(A_i,Q)^2+d(A_j,Q)^2-d(A_i,A_j)^2$ ({prf:ref}`prop-euclidean-distance`(2)). This gives
$$
\Bigl\|\sum_ic_i(A_i-Q)\Bigr\|^2=c\sum_ic_i\,d(A_i,Q)^2-\sum_{i<j}c_ic_j\,d(A_i,A_j)^2.
$$
For $c_i=w_i$ the vector on the left is $P-Q$, and $c=1$. This is the equation of (1), and for $Q=P$ it gives the other claim of (1). For $c_i=w_i-w'_i$ the vector is $P-P'$, and $c=0$. This is (2).
:::

:::{prf:corollary} Stewart's theorem and the medians
:label: cor-stewart

Let $A,B,C$ be points of a Euclidean affine space.

1. If $D=(1-t)B+tC$ with $t\in\mathbb{R}$, then
   $$
   d(A,D)^2=(1-t)\,d(A,B)^2+t\,d(A,C)^2-t(1-t)\,d(B,C)^2.
   $$
1. If $D\in[B,C]$, then
   $$
   d(A,B)^2\,d(D,C)+d(A,C)^2\,d(B,D)=d(B,C)\bigl(d(A,D)^2+d(B,D)\,d(D,C)\bigr).
   $$
1. If $M$ is the midpoint of $B$ and $C$, then $d(A,B)^2+d(A,C)^2=2\bigl(d(A,M)^2+d(B,M)^2\bigr)$.

:::

:::{prf:proof}
(1) This is {prf:ref}`prop-distance-affine-combinations`(1) for the points $B$ and $C$ with the weights $1-t$ and $t$.

(2) Let $D=(1-t)B+tC$ with $0\le t\le1$, and let $a=d(B,C)$. Then $d(B,D)=ta$ and $d(D,C)=(1-t)a$. We multiply (1) by $a$ and add $a\cdot d(B,D)\,d(D,C)=t(1-t)a^3$.

(3) This is (1) for $t=\frac12$, because $d(B,C)=2d(B,M)$.
:::

:::{prf:proposition} Equality in the triangle inequality
:label: prop-betweenness

Let $A,B,P$ be points of a Euclidean affine space.

1. We have $d(A,P)+d(P,B)=d(A,B)$ if and only if $P$ lies between $A$ and $B$.
1. The point $P$ is the midpoint of $A$ and $B$ if and only if $d(A,P)=d(P,B)=\frac12d(A,B)$.

:::

:::{prf:proof}
(1) If $P=A+t(B-A)$ with $0\le t\le1$, then $d(A,P)=t\,d(A,B)$ and $d(P,B)=(1-t)\,d(A,B)$. Conversely suppose that the equation holds, and let $u=P-A$ and $v=B-P$. If $u=0$ or $v=0$, then $P=A$ or $P=B$. Let $u\ne0$ and $v\ne0$. From
$\|u+v\|=\|u\|+\|v\|$ and {prf:ref}`prop-polarization`(1) we get $\langle u,v\rangle=\|u\|\,\|v\|$. By {prf:ref}`prop-cauchy-schwarz` the vectors are linearly dependent, so $v=cu$ with $c\in\mathbb{R}$, and $c>0$ because
$c\|u\|^2=\langle u,v\rangle>0$. Hence $P=A+\frac1{1+c}(B-A)$.

(2) If the distances are as stated, then $P=A+t(B-A)$ with $0\le t\le1$ by (1), and $t\,d(A,B)=\frac12d(A,B)$. So $t=\frac12$ or $A=B$, and in both cases $P$ is the midpoint. The other implication is clear.
:::

## Maps that preserve distances

:::{prf:theorem} Isometric maps are affine
:label: thm-isometric-maps-affine

Let $E$ and $E'$ be Euclidean affine spaces with the spaces of vectors $V$ and $V'$, and let $f\colon E\to E'$ be an isometric map. Then there is exactly one linear map
$L\colon V\to V'$ with
$$
f(P+v)=f(P)+L(v)\qquad\text{for all }P\in E\text{ and }v\in V,
$$
and $\langle L(u),L(v)\rangle=\langle u,v\rangle$ for all $u,v\in V$. In particular $f\bigl(\sum_iw_iA_i\bigr)=\sum_iw_if(A_i)$ for points $A_0,\dots,A_n$ of $E$ and real numbers $w_i$ with $\sum_iw_i=1$.
:::

:::{prf:proof}
We choose $O\in E$ and put $L(v)=f(O+v)-f(O)$. Since $f$ preserves the distances between $O$, $O+u$, and $O+v$, {prf:ref}`prop-euclidean-distance`(2) gives $\langle L(u),L(v)\rangle=\langle u,v\rangle$ for all $u,v\in V$.
Let $u,v\in V$ and $s,t\in\mathbb{R}$. When $\|L(su+tv)-sL(u)-tL(v)\|^2$ is expanded, only inner products of the vectors $L(su+tv)$, $L(u)$, and $L(v)$ occur. They are the same as those of $su+tv$, $u$, and $v$, so
$$
\|L(su+tv)-sL(u)-tL(v)\|^2=\|(su+tv)-su-tv\|^2=0.
$$
Hence $L$ is linear. For $P=O+p$ we get $f(P+v)=f(O)+L(p+v)=f(O)+L(p)+L(v)=f(P)+L(v)$. The equation determines $L$, because $L(v)=f(P+v)-f(P)$. The last claim follows from
$f\bigl(P+\sum_iw_i(A_i-P)\bigr)=f(P)+\sum_iw_iL(A_i-P)=f(P)+\sum_iw_i(f(A_i)-f(P))$.
:::

So isometric maps preserve midpoints and segments, and they map lines onto lines.

:::{prf:theorem} Congruent families of points
:label: thm-congruent-families

Let $E$ be a Euclidean affine space of finite dimension, and let $(A_i)_{i\in I}$ and $(B_i)_{i\in I}$ be congruent families of points of $E$ with a nonempty index set $I$. Then there is an isometry $f\colon E\to E$ with $f(A_i)=B_i$ for all
$i\in I$.
:::

:::{prf:proof}
Let $V$ be the space of vectors of $E$. We fix $k\in I$ and put $a_i=A_i-A_k$ and $b_i=B_i-B_k$. By {prf:ref}`prop-euclidean-distance`(2) we have $\langle a_i,a_j\rangle=\langle b_i,b_j\rangle$ for all $i,j\in I$. So
$\|\sum_ic_ia_i\|=\|\sum_ic_ib_i\|$ for all families of real numbers $c_i$ of which only finitely many are nonzero. Let $U$ and $U'$ be the linear spans of the vectors $a_i$ and of the vectors $b_i$. It follows that there is a linear bijection $L_0\colon U\to U'$ that
preserves the norm, with $L_0(a_i)=b_i$ for all $i\in I$. By {prf:ref}`prop-extension-of-isometries`(1) there is a linear bijection $L\colon V\to V$ that preserves the norm and extends $L_0$. So $f(P)=B_k+L(P-A_k)$ is an isometry of $E$ with $f(A_i)=B_k+b_i=B_i$.
:::

For example, if two triangles in a plane have the same three side lengths, an isometry of the plane maps one to the other.

## Perpendiculars and reflections

:::{prf:proposition} Foot of a perpendicular
:label: prop-foot-of-perpendicular

Let $A$ be an affine subspace of a Euclidean affine space $E$. Suppose that its direction $W$ admits an orthogonal projection, for instance that $W$ has finite dimension. Let $P\in E$.

1. There is exactly one point $F\in A$ with $P-F\in W^\perp$. For every $Q\in A$ it is $F=Q+P_W(P-Q)$, where $P_W$ is the orthogonal projection onto $W$.
1. For all $Q\in A$ we have $d(P,Q)^2=d(P,F)^2+d(F,Q)^2$. So $F$ is the only point of $A$ with the least distance from $P$.

:::

:::{prf:proof}
If $W$ has finite dimension, it is complete by {prf:ref}`thm-finite-dimensional-norms`, and it admits an orthogonal projection by {prf:ref}`prop-orthogonal-complement`(1).

(1) Let $Q\in A$ and $v=P-Q$. The points of $A$ are the points $F=Q+w$ with $w\in W$, and $P-F=v-w$. This vector lies in $W^\perp$ if and only if $w=P_Wv$ ({prf:ref}`prop-orthogonal-projection`).

(2) The vector $P-Q$ is the sum of $P-F\in W^\perp$ and $F-Q\in W$, so the equation is {prf:ref}`prop-polarization`(1).
:::

:::{prf:definition} Projections and reflections
:label: def-euclidean-reflection

Let $A$ be an affine subspace of a Euclidean affine space $E$ whose direction admits an orthogonal projection, and let $P\in E$. The point $F\in A$ of {prf:ref}`prop-foot-of-perpendicular` is the *foot* of the perpendicular from $P$ to $A$, or the
*orthogonal projection* of $P$ onto $A$. The *reflection* in $A$ is the map $E\to E$ that maps $P$ to $F+(F-P)$.
:::

The direction of $A$ admits an orthogonal projection if $A$ has finite dimension, and also if $A$ is a hyperplane ({prf:ref}`prop-orthogonal-projection`(5)). If $A$ consists of one point $M$, the reflection in $A$ maps $P$ to the point $P'$ for which $M$ is the midpoint of $P$ and $P'$. In general, the foot $F$ is the midpoint of $P$ and its image.

:::{prf:proposition} Reflections
:label: prop-euclidean-reflection

Let $A$ be an affine subspace of a Euclidean affine space $E$ whose direction admits an orthogonal projection, and let $s$ be the reflection in $A$. Then $s$ is an isometry, $s(s(P))=P$ for all $P\in E$, and $s(P)=P$ if and only if $P\in A$.
:::

:::{prf:proof}
Let $W$ be the direction of $A$, let $R_W=2P_W-I$, and let $Q\in A$. For $P=Q+v$ the foot is $F=Q+P_Wv$, so $s(Q+v)=Q+P_Wv+(P_Wv-v)=Q+R_Wv$. By {prf:ref}`prop-reflection` the map $R_W$ is an isometric linear bijection with
$R_W^2=I$, and $R_Wv=v$ if and only if $v\in W$. This gives the claims.
:::

:::{prf:proposition} Perpendicular bisector
:label: prop-perpendicular-bisector

Let $A\ne B$ be points of a Euclidean affine space $E$, and let $M$ be their midpoint.

1. For $P\in E$ we have $d(P,A)=d(P,B)$ if and only if $\langle P-M,B-A\rangle=0$, and $d(P,A)<d(P,B)$ if and only if $\langle P-M,B-A\rangle<0$. So the points that have the same distance from $A$ and $B$ form a hyperplane through $M$ with the normal vector
   $B-A$. It is called the *perpendicular bisector* of $A$ and $B$.
1. If $d(P,A)=d(P,B)$ and $d(Q,A)=d(Q,B)$, then $\langle Q-P,B-A\rangle=0$.
1. The reflection in the perpendicular bisector exchanges $A$ and $B$. There is no other hyperplane with this property.

:::

:::{prf:proof}
Let $u=B-A$.

(1) We have $P-A=(P-M)+\frac12u$ and $P-B=(P-M)-\frac12u$. By {prf:ref}`prop-polarization`(1) this gives $d(P,A)^2-d(P,B)^2=2\langle P-M,u\rangle$.

(2) By (1) both $\langle P-M,u\rangle$ and $\langle Q-M,u\rangle$ are $0$, and $Q-P=(Q-M)-(P-M)$.

(3) The direction of a hyperplane with the normal vector $u'$ is the orthogonal complement of the line $\mathbb{R}u'$, so it admits an orthogonal projection by {prf:ref}`prop-orthogonal-projection`(5). Let $H$ be the perpendicular bisector. Since $M\in H$, and $A-M=-\frac12u$ is orthogonal to the
direction of $H$, the point $M$ is the foot of the perpendicular from $A$ to $H$. So the reflection maps $A$ to $M+(M-A)=B$, and it maps $B$ to $A$. Suppose that the reflection in a hyperplane $H'$ also exchanges $A$ and $B$. Then the foot of the perpendicular from $A$ to $H'$ is the midpoint $M$. So
$M\in H'$, and $A-M$ is orthogonal to the direction of $H'$ and not $0$. Hence $u$ is a normal vector of $H'$, and $H'=H$.
:::

By (2), the diagonals of a kite are orthogonal: in a quadrilateral $PAQB$ with $d(P,A)=d(P,B)$ and $d(Q,A)=d(Q,B)$, the line through $P$ and $Q$ is orthogonal to the line through $A$ and $B$.

% history

Euclid's *Elements* treat the plane without coordinates and without vectors. The theorem that two
sides of a triangle are together greater than the third is proved there from the propositions on
angles (Book I, Proposition 20, p. 23 of {cite}`EuclidFitzpatrick2008`). Petrunin's book treats
the plane axiomatically, with distances as the basic notion, and derives the case of equality in
the triangle inequality and the theorem on the perpendicular bisector from the congruence of
triangles (Corollary 4.5 and Theorem 5.2 of {cite}`Petrunin2025`).

Bridson and Haefliger treat Euclidean space of dimension $n$, the sphere, and hyperbolic space
together, as the model spaces of constant curvature. Their description of hyperplanes and
reflections is the one used on this page. They prove for all these spaces that congruent finite
families of points are related by an isometry, which can be chosen as a composition of reflections
in hyperplanes, and that an isometry between two subsets extends to the whole space (Chapter I.2,
Propositions 2.17 and 2.20 of {cite}`BridsonHaefliger1999`). They also determine the group of
isometries of Euclidean space: it is the semidirect product of the group of translations and the
orthogonal group (Chapter I.2, no. 2.23 and Theorem 2.24 of {cite}`BridsonHaefliger1999`).

On this page Stewart's theorem is a special case of
{prf:ref}`prop-distance-affine-combinations`(1). Its history is not treated here.

% formalisation-note

Euclidean affine spaces are formalised in Mathlib as torsors under the additive group of an inner product space of any dimension. Most results of this page are in the files `Basic.lean` and
`Projection.lean` (Joseph Myers and Manuel Candales) and `PerpBisector.lean` (Yury Kudryashov and Joseph Myers) of the folder `Mathlib/Geometry/Euclidean`, and in the folder `Mathlib/LinearAlgebra/AffineSpace`.
The fact that the norm of the difference of two points defines a metric is in the file `Mathlib/Analysis/Normed/Group/AddTorsor.lean` (Joseph Myers and Yury Kudryashov). The case of equality in the triangle inequality, and the theorem that isometric maps are affine, are in the file
`Mathlib/Analysis/Convex/StrictConvexBetween.lean` (Joseph Myers).
{prf:ref}`thm-congruent-families` was not found in Mathlib. Its linear form, for two families of vectors with the same inner products, is in Tau Ceti, in the file `Gram/Rigidity.lean` of the folder `TauCeti/Analysis/InnerProductSpace` (by the Tau Ceti contributors).
