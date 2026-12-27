---
description: "The centroid, the orthocentre, and the circumcentre of a triangle, the Euler line, the nine-point circle, and the Monge point and the Feuerbach sphere of a simplex."
---

(sec-triangle-centres)=
# The centres of a triangle and the Euler line

The circumcentre, the centroid, and the orthocentre of a triangle are, respectively, the centre of
the circle through its vertices, the common point of its medians, and the common point of its
altitudes. These three points lie on one line. If the triangle is not equilateral, there is only
one such line, the Euler line of the triangle, and the centroid divides the segment from the
circumcentre to the orthocentre in the ratio $1:2$. The midpoint of the circumcentre and the
orthocentre is the centre of the nine-point circle, which passes through the midpoints of the
sides, the feet of the altitudes, and the midpoints between the orthocentre and the vertices.

These theorems are special cases of theorems on simplices of any dimension $n\ge2$, and a triangle
is the case $n=2$. A tetrahedron need not have an orthocentre, since its altitudes need not meet;
the point that plays this role is the Monge point, which for a triangle is the orthocentre. The
nine-point circle is the Feuerbach sphere of a triangle.

For example, the triangle with the vertices $(0,0)$, $(4,0)$, and $(1,3)$ has the circumcentre $(2,1)$ with the circumradius $\sqrt5$, the centroid $(\frac53,1)$, and the orthocentre $(1,1)$. Its Euler line is
the line $y=1$. Its nine-point circle has the centre $(\frac32,1)$ and the radius $\frac{\sqrt5}2$, and it passes, for instance, through the midpoint $(2,0)$ of the first two vertices and through the foot $(1,0)$ of an altitude.

This page contains:

- {prf:ref}`thm-centroid`: the centroid and the medians;
- {prf:ref}`thm-monge-point`: the Monge point of a simplex;
- {prf:ref}`thm-orthocentre`: the altitudes and the orthocentre of a triangle;
- {prf:ref}`thm-euler-line`: the Euler line;
- {prf:ref}`prop-orthocentric-systems`: orthocentric systems;
- {prf:ref}`prop-reflected-orthocentre`: the reflections of the orthocentre in the sides;
- {prf:ref}`thm-feuerbach-sphere`: the Feuerbach sphere of a simplex;
- {prf:ref}`cor-nine-point-circle`: the nine-point circle.

Throughout, $E$ is a Euclidean affine space ({prf:ref}`def-euclidean-space`), and $A_0,\dots,A_n$ are the vertices of an $n$-simplex in $E$ ({prf:ref}`def-euclidean-simplex`) with the affine span $L$. A triangle $ABC$ has the sides $a,b,c$ and the angles $\alpha,\beta,\gamma$ as in
{prf:ref}`def-euclidean-triangle`. The circumcentre is denoted by $O$ and the circumradius by $R$ ({prf:ref}`thm-circumsphere`).

## Medians and altitudes

:::{prf:theorem} Centroid
:label: thm-centroid

The *centroid* of the simplex is the point $G=\frac1{n+1}\sum_iA_i$. For each $i$ let $G_i=\frac1n\sum_{j\ne i}A_j$ be the centroid of the facet opposite $A_i$. The segment $[A_i,G_i]$ is called a *median* of the simplex.

1. The centroid $G$ lies on every median, and $d(A_i,G)=n\,d(G,G_i)$. If $n\ge2$, then $G$ is the only common point of the medians.
1. For all $P\in E$ we have $\sum_id(P,A_i)^2=(n+1)\,d(P,G)^2+\sum_id(G,A_i)^2$. So $G$ is the only point of $E$ at which the sum of the squares of the distances from the vertices is least.

:::

:::{prf:proof}
(1) We have $G=\frac1{n+1}A_i+\frac n{n+1}G_i$. Hence $G-A_i=\frac n{n+1}(G_i-A_i)$ and $G_i-G=\frac1{n+1}(G_i-A_i)$. For a point of the median $[A_i,G_i]$ the barycentric coordinates $w_j$ with $j\ne i$ are all equal. If $n\ge2$ and a point lies on all medians, then all its barycentric coordinates are equal, so it is $G$.

(2) This is {prf:ref}`prop-distance-affine-combinations`(1) with the weights $\frac1{n+1}$.
:::

So the three medians of a triangle, each from a vertex to the midpoint of the opposite side, meet in the centroid, which divides each of them in the ratio $2:1$, counted from the vertex.

The next theorem is about simplices of any dimension $n\ge2$. For a triangle, that is, for $n=2$, the point $G_{ij}$ of the theorem is the third vertex, and the theorem says that the three altitudes have exactly one common point. {prf:ref}`thm-orthocentre` proves this directly, so a reader who is interested only in triangles can go on there.

:::{prf:theorem} Monge point
:label: thm-monge-point

Let $n\ge2$. For $i\ne j$ let $G_{ij}=\frac1{n-1}\sum_{k\ne i,j}A_k$ be the centroid of the other $n-1$ vertices. There is exactly one point $M\in L$ with
$$
\langle M-G_{ij},A_i-A_j\rangle=0\qquad\text{for all }i\ne j.
$$
It is called the *Monge point* of the simplex. For the circumcentre $O$ and the centroid $G$,
$$
M=O+\frac1{n-1}\sum_{k=0}^n(A_k-O)=O+\frac{n+1}{n-1}(G-O).
$$
:::

:::{prf:proof}
Let $a_k=A_k-O$ and $s=\sum_ka_k$, and let $M=O+\frac1{n-1}s$. This point lies in $L$, and $M-G_{ij}=\frac1{n-1}\bigl(s-(s-a_i-a_j)\bigr)=\frac1{n-1}(a_i+a_j)$. Since $\|a_i\|=\|a_j\|$, we get
$$
\langle M-G_{ij},A_i-A_j\rangle=\frac1{n-1}\langle a_i+a_j,a_i-a_j\rangle=\frac1{n-1}\bigl(\|a_i\|^2-\|a_j\|^2\bigr)=0.
$$
If $M'\in L$ has the same property, then $M'-M$ lies in the direction of $L$ and is orthogonal to all vectors $A_i-A_j$, which span this direction. So $M'=M$ by {prf:ref}`prop-orthogonality`(2). The second formula for $M$ holds because $s=(n+1)(G-O)$.
:::

In other words, the hyperplanes of $L$ that are orthogonal to an edge and pass through the centroid of the other vertices have exactly one point in common.

:::{prf:theorem} Altitudes and orthocentre
:label: thm-orthocentre

An *altitude* of a triangle $ABC$ is a line in the plane of the triangle that passes through a vertex and is orthogonal to the line through the other two vertices. The three altitudes have exactly one common point $H$, which is called the *orthocentre* of the triangle. For the circumcentre $O$,
$$
H-O=(A-O)+(B-O)+(C-O),
$$
and $H-A=2(M_A-O)$, where $M_A$ is the midpoint of $B$ and $C$.
:::

:::{prf:proof}
Let $x=A-O$, $y=B-O$, and $z=C-O$. These vectors have the norm $R$. Let $H=O+x+y+z$, which is a point of the plane of the triangle. Then
$$
\langle H-A,B-C\rangle=\langle y+z,y-z\rangle=\|y\|^2-\|z\|^2=0,
$$
so $H$ lies on the altitude through $A$. In the same way it lies on the other two altitudes. If $H'$ is also a common point of the altitudes, then $H'-H$ lies in the direction of the plane and is orthogonal to $B-C$ and to $C-A$, which span this direction. So $H'=H$ by {prf:ref}`prop-orthogonality`(2). Finally $H-A=y+z=2(M_A-O)$.
:::

The formulas for $M$ and $H$ in the last two theorems agree for $n=2$, so the Monge point of a triangle is its orthocentre.

:::{prf:theorem} Euler line
:label: thm-euler-line

Let $ABC$ be a triangle with the circumcentre $O$, the circumradius $R$, the centroid $G$, and the orthocentre $H$.

1. We have $H-G=2(G-O)$. So $G$ lies between $O$ and $H$, and $d(G,H)=2\,d(O,G)$. If $O\ne H$, the line through these three points is called the *Euler line* of the triangle.
1. We have $d(O,H)^2=9R^2-(a^2+b^2+c^2)$.
1. Two of the points $O$, $G$, and $H$ coincide if and only if the triangle is equilateral, and then all three coincide.

:::

:::{prf:proof}
(1) {prf:ref}`thm-orthocentre` gives $H-O=3(G-O)$.

(2) By {prf:ref}`prop-distance-affine-combinations`(1) with the weights $\frac13$ we have $d(O,G)^2=R^2-\frac19(a^2+b^2+c^2)$, and $d(O,H)=3\,d(O,G)$ by (1).

(3) By (1), any two of the points coincide if and only if $O=G$. If $O=G$, then the vectors $x=A-O$, $y=B-O$, and $z=C-O$ have the norm $R$ and the sum $0$. So $R^2=\|z\|^2=\|x+y\|^2=2R^2+2\langle x,y\rangle$, and $c^2=\|x-y\|^2=2R^2-2\langle x,y\rangle=3R^2$. In the same way $a^2=b^2=3R^2$. Conversely, in an equilateral triangle
the centroid has the same distance from all vertices, because $G-A=\frac13\bigl((B-A)+(C-A)\bigr)$ has a norm that is determined by the sides ({prf:ref}`prop-polarization`(1) and {prf:ref}`prop-euclidean-distance`(2)). Hence $G=O$.
:::

By (2) the inequality $a^2+b^2+c^2\le9R^2$ holds for every triangle, with equality only for equilateral triangles.

:::{prf:proposition} Orthocentric systems
:label: prop-orthocentric-systems

Let $ABC$ be a triangle with the orthocentre $H$ and the circumradius $R$.

1. We have $H=C$ if and only if the angle at $C$ is right.
1. If the triangle has no right angle, then $A$, $B$, and $H$ are the vertices of a triangle with the orthocentre $C$ and the circumradius $R$.

So of the four points $A,B,C,H$ each one is then the orthocentre of the triangle of the other three, and the four triangles have the same circumradius.
:::

:::{prf:proof}
(1) The point $C$ lies on the altitude through $C$, and it lies on the altitude through $A$, as well as on the one through $B$, if and only if $\langle A-C,B-C\rangle=0$. This means that the angle at $C$ is right.

(2) Let $O$ be the circumcentre of $ABC$, let $x=A-O$, $y=B-O$, and $z=C-O$, and let $O'=O+x+y$. Since $H=O+x+y+z$, we have $A-O'=-y$, $B-O'=-x$, and $H-O'=z$. So $A$, $B$, and $H$ lie on the circle with the centre $O'$ and the radius $R$ in the plane of $ABC$. By (1), applied to the vertices $A$ and $B$, the three points are different, so
they are not collinear ({prf:ref}`prop-line-and-sphere`). Hence $O'$ is the circumcentre of the triangle $ABH$, and its orthocentre is $O'-y-x+z=C$ by {prf:ref}`thm-orthocentre`. The last claim follows, because the argument applies to each side.
:::

:::{prf:proposition} Reflections of the orthocentre
:label: prop-reflected-orthocentre

Let $ABC$ be a triangle with the circumcentre $O$ and the orthocentre $H$.

1. The reflection of $H$ in the line through $B$ and $C$ lies on the circumscribed circle.
1. The reflection of $H$ in the midpoint of $B$ and $C$ lies on the circumscribed circle, and $O$ is the midpoint of $A$ and this point.

:::

:::{prf:proof}
Let $M_A$ be the midpoint of $B$ and $C$. By {prf:ref}`thm-orthocentre` we have $H=A+2(M_A-O)$.

(1) Let $s$ be the reflection in the line through $B$ and $C$. The foot of the perpendicular from $O$ to this line is $M_A$ ({prf:ref}`prop-line-and-sphere`(1)), so $s(O)=O+2(M_A-O)$. Hence $H-s(O)=A-O$. By {prf:ref}`prop-euclidean-reflection` we get $d(s(H),O)=d(H,s(O))=d(A,O)=R$.

(2) The reflection of $H$ in $M_A$ is $M_A+(M_A-H)$, and $M_A-H=(M_A-A)-2(M_A-O)$. So the reflection of $H$ is $M_A+(M_A-A)-2(M_A-O)=O+(O-A)$, and this point has the distance $R$ from $O$.
:::

## The nine-point circle

:::{figure} ../../figures/euler-line.svg
:name: fig-euler-line
:figclass: enc-figure
:alt: A triangle with its circumscribed circle and its three altitudes, the Euler line through the circumcentre, the centroid, and the orthocentre, and the nine-point circle with its nine points
:width: 100%

A triangle $ABC$ with its circumscribed circle, its altitudes (grey), and its Euler line, which contains the circumcentre $O$, the centroid $G$, the centre $N$ of the nine-point circle, and the orthocentre $H$ ({prf:ref}`thm-euler-line`). The nine points of {prf:ref}`cor-nine-point-circle` are drawn in blue.
:::

:::{prf:theorem} Feuerbach sphere of a simplex
:label: thm-feuerbach-sphere

Let $n\ge2$, and let $O$, $R$, $G$, and $M$ be the circumcentre, the circumradius, the centroid, and the Monge point of the simplex. Let
$$
N=O+\frac1n\sum_{k=0}^n(A_k-O)=O+\frac{n+1}n(G-O)=O+\frac{n-1}n(M-O).
$$
The sphere of $L$ with the centre $N$ and the radius $\frac Rn$ is called the *Feuerbach sphere* of the simplex. For each $i$ it contains the following points:

1. the centroid $G_i$ of the facet opposite $A_i$;
1. the point $E_i=M+\frac1n(A_i-M)$, for which $[G_i,E_i]$ is a diameter of the sphere;
1. the foot $F_i$ of the perpendicular from $E_i$ to the affine span of the facet opposite $A_i$.

:::

:::{prf:proof}
Let $a_k=A_k-O$ and $s=\sum_ka_k$. So $N=O+\frac1ns$, $G=O+\frac1{n+1}s$, and $M=O+\frac1{n-1}s$, which gives the three formulas for $N$.

(1) We have $G_i=O+\frac1n(s-a_i)=N-\frac1na_i$, and $\|a_i\|=R$.

(2) We have $E_i-O=\frac{n-1}n(M-O)+\frac1na_i=\frac1ns+\frac1na_i$. So $E_i=N+\frac1na_i$, and $N$ is the midpoint of $E_i$ and $G_i$.

(3) If $F_i=G_i$ or $F_i=E_i$, the claim follows from (1) and (2). Otherwise $E_i-F_i$ is orthogonal to $G_i-F_i$, because $G_i$ lies in the affine span of the facet. So $\angle E_iF_iG_i=\frac\pi2$, and $F_i$ lies on the sphere by {prf:ref}`thm-thales`.
:::

:::{prf:corollary} Nine-point circle
:label: cor-nine-point-circle

Let $ABC$ be a triangle with the circumcentre $O$, the circumradius $R$, and the orthocentre $H$. The circle in the plane of the triangle with the radius $\frac R2$ whose centre is the midpoint of $O$ and $H$ is called the *nine-point circle* of the triangle. It contains the midpoints of the three sides, the feet of the perpendiculars from the vertices to the opposite sides, and the
midpoints of $H$ and each of the vertices.
:::

:::{prf:proof}
For $n=2$ the Monge point is $H$ by the formulas of {prf:ref}`thm-monge-point` and {prf:ref}`thm-orthocentre`. So the centre $N=O+\frac12(H-O)$ of the Feuerbach sphere is the midpoint of $O$ and $H$. The points $G_i$ are the midpoints of the sides, and the points $E_i$ are the midpoints of $H$ and the vertices. The point $E_i$ lies on the altitude through $A_i$, because $H$ and $A_i$ do. So the foot $F_i$ of the perpendicular from
$E_i$ to the opposite side is the same as the one of the perpendicular from $A_i$.
:::

If the triangle has a right angle at $C$, then $H=C$, and some of the nine points coincide: the feet of the perpendiculars from $A$ and $B$ and the midpoint of $H$ and $C$ are all equal to $C$. The midpoints of $H$ and $A$ and of $H$ and $B$ are then midpoints of sides. So at most five different points remain.

% history

Euler studied the orthocentre, the centroid, the incentre, and the circumcentre of a triangle in a
paper that was printed in 1767. He computed the squares of the six distances between these points
from the sides, and noted that the orthocentre, the centroid, and the circumcentre lie on one
line, at the distances that are given on this page; his formula for the distance between the
orthocentre and the circumcentre is the one of {prf:ref}`thm-euler-line`(2) in terms of the sides.
He used these relations to construct a triangle from the positions of the four points (Sections 1
to 4, 10 to 18, and 20 to 22 of {cite}`Euler1767`).

In a paper on equilateral hyperbolas, Brianchon and Poncelet proved that the circle through the
feet of the altitudes of a triangle passes through the midpoints of the sides, and also through
the midpoints between the orthocentre and the vertices (Theorem IX, pp. 215–216 of
{cite}`BrianchonPoncelet1821`). They derived it from similar right-angled triangles, the power of
a point, and a theorem on the common chords of three circles. Feuerbach's book of 1822 contains
the theorem that the circle through the feet of the altitudes touches the circle that is inscribed
in the triangle and the three circles that touch one side from the outside and the extensions of
the other two sides (Section 57, p. 38 of {cite}`Feuerbach1822`). This theorem is not proved on
this page.

Leopold and Martini describe the Monge point of a simplex in a Euclidean space of any dimension as
the common point of the hyperplanes that are orthogonal to an edge and pass through the centroid
of the opposite face, and they extend the theorems on the Euler line and on the Feuerbach sphere
to simplices with a circumcentre in finite-dimensional normed spaces (Definition 2.1 and Theorems
2.1 and 4.3 of {cite}`LeopoldMartini2016`).

The three theorems on perpendicular bisectors, altitudes, and medians of a triangle are together
in Petrunin's book, where the Euler line is an exercise (Theorems 8.1, 8.3, and 8.6, and Exercise
8.8 of {cite}`Petrunin2025`). A consequence of {prf:ref}`prop-reflected-orthocentre`(1) is an
exercise there: in an acute triangle, the points at which two of the altitudes meet the
circumscribed circle again form an isosceles triangle with the third vertex (Exercise 9.5 of
{cite}`Petrunin2025`). The history of the proposition is not treated on this page.

% formalisation-note

Most results of this page are formalised in Mathlib, for simplices in Euclidean affine spaces of any dimension. The formula for $d(O,H)^2$ and the characterisation of equilateral triangles in {prf:ref}`thm-euler-line` were not found there. Two theorems on vectors that imply the formula and one direction of the characterisation are in Tau Ceti, in the file
`TauCeti/Analysis/InnerProductSpace/Triangle.lean` (by the Tau Ceti contributors). The file `Mathlib/LinearAlgebra/AffineSpace/Simplex/Centroid.lean` and the file `Simplex.lean` of the folder `Mathlib/Geometry/Euclidean` (both by Joseph Myers and Chu Zheng) contain the centroid. The latter folder also contains
`MongePoint.lean` (Joseph Myers), with the Monge point, the orthocentre, and orthocentric systems, and `NinePointCircle.lean` (Weiyi Wang), with the Feuerbach sphere, which is there called the nine-point circle for simplices of all dimensions.
