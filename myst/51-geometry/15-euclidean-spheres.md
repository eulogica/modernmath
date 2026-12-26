---
description: "Spheres and circles: the circumscribed sphere of a simplex, tangents, Thales' theorem, the power of a point, inscribed angles, and the angle between a tangent and a chord."
---

(sec-euclidean-spheres)=
# Spheres and circles in Euclidean geometry

A circle consists of the points of a plane at a fixed positive distance from one point, its
centre, and a sphere is defined in the same way in a Euclidean space of any dimension. This page
treats the lines that meet or touch a circle or a sphere, the circle through the vertices of a
triangle, or more generally the sphere through the vertices of a simplex, and the angles in a
circle. In the plane a sphere is a circle, and the theorems on spheres are theorems on circles.

The main result on angles is that a chord of a circle is seen under the same angle from all points
of the circle on one side of the chord ({prf:ref}`thm-inscribed-angles`). If this angle is not
obtuse, it is half the angle under which the chord is seen from the centre. If it is obtuse, twice
this angle and the angle at the centre add up to $2\pi$.

For example, the point $P=(13,0)$ has the distance $13$ from the centre of the circle $x^2+y^2=25$, whose radius is $5$. The tangents from $P$ to this circle have the length
$\sqrt{13^2-5^2}=12$ ({prf:ref}`thm-tangents-to-spheres`), and every line through $P$ that meets the circle in two points $A$ and $B$ satisfies $d(P,A)\,d(P,B)=144$
({prf:ref}`thm-power-of-a-point`). For the line through the centre these distances are $8$ and $18$.

This page contains:

- {prf:ref}`def-euclidean-sphere`: spheres and circles;
- {prf:ref}`prop-line-and-sphere`: the intersection of a line and a sphere;
- {prf:ref}`def-euclidean-simplex`: simplices;
- {prf:ref}`thm-circumsphere`: the circumscribed sphere of a simplex;
- {prf:ref}`def-tangent-to-sphere` and {prf:ref}`thm-tangents-to-spheres`: tangents;
- {prf:ref}`thm-thales`: Thales' theorem;
- {prf:ref}`def-power-of-a-point` and {prf:ref}`thm-power-of-a-point`: the power of a point;
- {prf:ref}`prop-radical-hyperplane`: the intersection of two spheres;
- {prf:ref}`lem-locus-of-equal-angles`: the points from which a segment is seen under a given angle;
- {prf:ref}`thm-inscribed-angles`: inscribed angles and angles at the centre;
- {prf:ref}`cor-circumradius`: the circumradius and the law of sines;
- {prf:ref}`thm-tangent-chord-angle`: the angle between a tangent and a chord.

Throughout, $E$ is a Euclidean affine space with the space of vectors $V$ and the distance $d$ ({prf:ref}`def-euclidean-space`). Lines, segments, and the sides of a line in a plane are those of
{prf:ref}`def-euclidean-lines`, and angles are those of {prf:ref}`def-euclidean-angle`.

## Spheres, lines, and simplices

:::{prf:definition} Spheres and circles
:label: def-euclidean-sphere

1. Let $O\in E$, and let $r>0$ be a real number. The *sphere* with the *centre* $O$ and the *radius* $r$ is $S=\{P\in E:d(O,P)=r\}$. A point $P\in E$ lies *inside* $S$ if $d(O,P)<r$, and *outside* $S$ if $d(O,P)>r$. A *circle* in $E$ is a sphere of a plane contained in $E$. In
   particular the spheres of a Euclidean plane are circles.
1. A *chord* of $S$ is a segment $[A,B]$ with two different points $A,B\in S$. It is a *diameter* if $O$ is its midpoint. Then $d(A,B)=2r$.
1. Points of $E$ are *concyclic* if there is a circle in $E$ that contains them.

:::

:::{prf:proposition} Lines and spheres
:label: prop-line-and-sphere

Let $S$ be a sphere with the centre $O$ and the radius $r$.

1. Let $F$ be the foot of the perpendicular from $O$ to a line $\ell$, and let $h=d(O,F)$. If $h<r$, then $\ell$ meets $S$ in exactly two points, and $F$ is their midpoint. If $h=r$, then $F$ is the only common point of $\ell$ and $S$. If $h>r$, there is no common point.
1. Let $P\in S$, and let $v\in V$ be nonzero. The points of $S$ on the line $P+\mathbb{R}v$ are $P$ and
   $$
   P-\frac{2\langle v,P-O\rangle}{\|v\|^2}\,v.
   $$
   They coincide if and only if $\langle v,P-O\rangle=0$.
1. Every point strictly between two points of $S$ lies inside $S$.

:::

:::{prf:proof}
(1) Let $e$ be a vector of norm $1$ in the direction of $\ell$. By {prf:ref}`prop-foot-of-perpendicular`(2) we have $d(O,F+te)^2=h^2+t^2$ for $t\in\mathbb{R}$. This is $r^2$ if and only if $t^2=r^2-h^2$.

(2) By {prf:ref}`prop-polarization`(1) we have $d(O,P+tv)^2=r^2+2t\langle v,P-O\rangle+t^2\|v\|^2$. This is $r^2$ if and only if $t=0$ or $t\|v\|^2=-2\langle v,P-O\rangle$.

(3) Let $\ell$ be the line through two different points of $S$. In the notation of the proof of (1) these points are $F\pm\sqrt{r^2-h^2}\,e$. The points strictly between them are $F+te$ with $t^2<r^2-h^2$.
:::

In particular a line contains at most two points of a sphere, so three different points of a sphere are never collinear.

:::{prf:definition} Simplices
:label: def-euclidean-simplex

Let $n\ge1$. An *$n$-simplex* in $E$ consists of $n+1$ affinely independent points $A_0,\dots,A_n$, its *vertices*. So a $2$-simplex is a triangle, and a $3$-simplex is called a *tetrahedron*. Two different vertices form an *edge* of the
simplex, and for each $i$ the vertices different from $A_i$ form the *facet* opposite $A_i$. The affine span of the vertices has the dimension $n$.
:::

:::{prf:theorem} Circumscribed sphere
:label: thm-circumsphere

Let $A_0,\dots,A_n$ be the vertices of an $n$-simplex in $E$ with $n\ge1$, and let $L$ be their affine span.

1. There is exactly one point $O\in L$ that has the same distance $R$ from all vertices. It is called the *circumcentre* of the simplex, and $R$ is its *circumradius*. The sphere of $L$ with the centre $O$ and the radius $R$ is the only sphere of $L$ that contains all vertices. It is the
   *circumscribed sphere*, and for a triangle it is called the *circumscribed circle*.
1. A point $P\in E$ has the same distance from all vertices if and only if $O$ is the foot of the perpendicular from $P$ to $L$.

:::

:::{prf:proof}
Let $a_i=A_i-A_0$ for $1\le i\le n$. These vectors form a basis of the direction $W$ of $L$. For $P=A_0+p$ with $p\in V$ we have $d(P,A_i)^2=\|p\|^2-2\langle p,a_i\rangle+\|a_i\|^2$. So $P$ has the same distance from all vertices if and only if
$$
\langle p,a_i\rangle=\tfrac12\|a_i\|^2\qquad\text{for }1\le i\le n.
$$

(1) The linear map $W\to\mathbb{R}^n$, $p\mapsto(\langle p,a_1\rangle,\dots,\langle p,a_n\rangle)$ is injective, because a vector of $W$ that is orthogonal to all $a_i$ is orthogonal to itself ({prf:ref}`prop-orthogonality`). Since $W$ has the dimension $n$, the map is bijective. So the equations have
exactly one solution $p\in W$.

(2) Let $F=A_0+q$ be the foot of the perpendicular from $P=A_0+p$ to $L$. Then $q\in W$ and $p-q\in W^\perp$, so $\langle p,a_i\rangle=\langle q,a_i\rangle$ for all $i$. Hence $p$ solves the equations if and only if $q$ does, and by (1) this means that $F=O$.
:::

In particular three points that are not collinear lie on exactly one circle of their plane. If $E$ has dimension $3$, then by (2) the points of $E$ that have the same distance from the three vertices of a triangle form the line through its circumcentre that is orthogonal to its plane.

## Tangents, and the power of a point

:::{prf:definition} Tangent
:label: def-tangent-to-sphere

Let $S$ be a sphere with the centre $O$, and let $P\in S$. A line $\ell$ through $P$ is a *tangent* of $S$ at $P$ if $\langle Q-P,P-O\rangle=0$ for all $Q\in\ell$. The point $P$ is called the *point of contact*.
:::

:::{prf:theorem} Tangents of a sphere
:label: thm-tangents-to-spheres

Let $S$ be a sphere with the centre $O$ and the radius $r$.

1. A line $\ell$ through a point $P\in S$ is a tangent of $S$ at $P$ if and only if $P$ is the only common point of $\ell$ and $S$.
1. Let $P\in S$, and let $Q\in E$ be different from $P$. The line through $P$ and $Q$ is a tangent of $S$ at $P$ if and only if $\angle OPQ=\frac\pi2$, and if and only if $d(Q,P)^2=d(Q,O)^2-r^2$. So if two tangents of $S$ with the points of contact $P_1$ and $P_2$ pass through $Q$, then
   $d(Q,P_1)=d(Q,P_2)$.
1. If $E$ is a Euclidean plane, and $Q$ lies outside $S$, then exactly two tangents of $S$ pass through $Q$.

:::

:::{prf:proof}
(1) This follows from {prf:ref}`prop-line-and-sphere`(2), applied to a nonzero vector $v$ in the direction of $\ell$.

(2) The line is a tangent if and only if $\langle Q-P,O-P\rangle=0$. This means that $\angle OPQ=\frac\pi2$ ({prf:ref}`prop-euclidean-angle-properties`(3)), and by {prf:ref}`thm-pythagoras` it is equivalent to $d(O,Q)^2=r^2+d(P,Q)^2$. If $P_1$ and $P_2$ are as in the last claim, then both $d(Q,P_1)^2$ and $d(Q,P_2)^2$ are equal to
$d(Q,O)^2-r^2$; this is also true if $Q$ is one of the points of contact.

(3) We use Cartesian coordinates such that $O=(0,0)$ and $Q=(q,0)$ with $q=d(O,Q)>r$. For a point $P=(x,y)$ of $S$ we have $\langle Q-P,P-O\rangle=qx-r^2$. So the line through $P$ and $Q$ is a tangent at $P$ if and only if $x=\frac{r^2}q$. Since $0<\frac{r^2}q<r$, there are exactly two such points of $S$. By (1) each tangent has only one point of contact, so there
are exactly two tangents through $Q$.
:::

:::{prf:theorem} Thales' theorem
:label: thm-thales

Let $[A,B]$ be a diameter of a sphere $S$ in $E$, and let $P\in E$ be different from $A$ and $B$. Then $P\in S$ if and only if $\angle APB=\frac\pi2$.
:::

:::{prf:proof}
Let $O$ be the centre and $r$ the radius of $S$. We have $B-O=-(A-O)$, and therefore
$$
\langle A-P,B-P\rangle=\langle(A-O)-(P-O),-(A-O)-(P-O)\rangle=d(P,O)^2-r^2.
$$
By {prf:ref}`prop-euclidean-angle-properties`(3) the angle is right if and only if this number is $0$.
:::

The same formula shows that $\angle APB$ is obtuse if $P$ lies inside $S$, and acute if $P$ lies outside $S$.

:::{prf:definition} Power of a point
:label: def-power-of-a-point

The *power* of a point $P\in E$ with respect to a sphere $S$ with the centre $O$ and the radius $r$ is the number $d(O,P)^2-r^2$. It is positive if $P$ lies outside $S$, zero if $P\in S$, and negative if $P$ lies inside $S$.
:::

:::{prf:theorem} Power of a point
:label: thm-power-of-a-point

Let $S$ be a sphere in $E$, and let $P\in E$ have the power $p$ with respect to $S$.

1. Let $\ell$ be a line through $P$ that meets $S$ in the points $A$ and $B$, where $A=B$ if $\ell$ is a tangent of $S$. Then $\langle A-P,B-P\rangle=p$ and $d(P,A)\,d(P,B)=|p|$.
1. Suppose that $P$ lies outside $S$ and that a line through $P$ meets $S$ in the points $A$ and $B$. For a point $T\in S$ the line through $P$ and $T$ is a tangent of $S$ at $T$ if and only if $d(P,T)^2=d(P,A)\,d(P,B)$.
1. Let $A,B,C,D$ be points different from $P$ with $A\ne B$ and $C\ne D$. Suppose that the line through $A$ and $B$ and the line through $C$ and $D$ are different, that both pass through $P$, and that $\langle A-P,B-P\rangle=\langle C-P,D-P\rangle$. Then $A,B,C,D$ are concyclic.

:::

:::{prf:proof}
(1) Let $O$ be the centre and $r$ the radius of $S$, let $F$ be the foot of the perpendicular from $O$ to $\ell$, and let $h=d(O,F)$. Let $e$ be a vector of norm $1$ in the direction of $\ell$. By {prf:ref}`prop-line-and-sphere`(1) we have $A=F+te$ and $B=F-te$ with $t^2=r^2-h^2$. Let $P=F+se$. Then
$$
\langle A-P,B-P\rangle=(t-s)(-t-s)=s^2-t^2=\bigl(d(O,P)^2-h^2\bigr)-(r^2-h^2)=p
$$
by {prf:ref}`prop-foot-of-perpendicular`(2). Since $A-P$ and $B-P$ are multiples of $e$, the absolute value of their inner product is $d(P,A)\,d(P,B)$.

(2) By (1) and $p>0$ we have $d(P,A)\,d(P,B)=p$. So the claim is {prf:ref}`thm-tangents-to-spheres`(2).

(3) The two lines have only the point $P$ in common, so $C$ does not lie on the line through $A$ and $B$. Let $K$ be the circumscribed circle of the triangle $ABC$ ({prf:ref}`thm-circumsphere`). The plane of $K$ contains $P$ and $D$. Let $D'$ be the second point of $K$ on the line through $C$ and $P$, or $D'=C$ if this line is a tangent of $K$.
By (1), applied in this plane, both $\langle C-P,D'-P\rangle$ and $\langle A-P,B-P\rangle$ are the power of $P$ with respect to $K$. So $\langle C-P,D'-P\rangle=\langle C-P,D-P\rangle$. Since $D$ and $D'$ lie on the line $P+\mathbb{R}(C-P)$ and $C\ne P$, we get $D=D'\in K$.
:::

The condition in (3) says that $d(P,A)\,d(P,B)=d(P,C)\,d(P,D)$, and that $P$ lies either both between $A$ and $B$ and between $C$ and $D$, or neither between $A$ and $B$ nor between $C$ and $D$. Panel (b) of {numref}`fig-inscribed-angles` shows (1) and (2) for a point outside a circle.

:::{prf:proposition} Two spheres
:label: prop-radical-hyperplane

Let $S_1$ and $S_2$ be spheres in $E$ with the centres $O_1$ and $O_2$.

1. If $O_1\ne O_2$, then the points that have the same power with respect to $S_1$ and $S_2$ form a hyperplane with the normal vector $O_2-O_1$, which is called the *radical hyperplane* of the two spheres. A point of $S_1$ lies on $S_2$ if and only if it lies in this hyperplane.
1. If $E$ is a Euclidean plane and $S_1\ne S_2$, then the circles $S_1$ and $S_2$ have at most two common points.

:::

:::{prf:proof}
(1) Let $r_1$ and $r_2$ be the radii, let $M$ be the midpoint of $O_1$ and $O_2$, and let $u=O_2-O_1$. As in the proof of {prf:ref}`prop-perpendicular-bisector`(1), $d(P,O_1)^2-d(P,O_2)^2=2\langle P-M,u\rangle$ for $P\in E$. So the two powers of $P$ are equal if and only if $2\langle P-M,u\rangle=r_1^2-r_2^2$. This is the
equation $\langle P-Q,u\rangle=0$ for $Q=M+\frac{r_1^2-r_2^2}{2\|u\|^2}u$. A point of $S_1$ has the power $0$ with respect to $S_1$, and it lies on $S_2$ if and only if its power with respect to $S_2$ is also $0$.

(2) If $O_1=O_2$, the radii are different, and there is no common point. If $O_1\ne O_2$, the common points lie on a line by (1), and {prf:ref}`prop-line-and-sphere`(1) applies.
:::

In a Euclidean plane the radical hyperplane is a line, the *radical axis* of the two circles.

## Angles in a circle

:::{figure} ../../figures/inscribed-angles.svg
:name: fig-inscribed-angles
:figclass: enc-figure
:alt: Left: a circle with a chord; the angles over the chord at two points of one arc are equal, the angle at the centre is twice as large, and the angle at a point of the other arc is supplementary. Right: a tangent and a line that meets the circle in two points, both from a point outside
:width: 100%

(a) The angles of {prf:ref}`thm-inscribed-angles` over the chord $[A,B]$, where $\theta=\angle APB<\frac\pi2$. The angles at $P$ and $P'$, two points on the same side of the chord, are equal. The angle at $Q$, a point on the other side, is $\pi-\theta$, and the angle at the centre $O$ is $2\theta$. (b) The tangent $PT$ and a line through $P$ that meets the circle in $A$ and $B$, as in {prf:ref}`thm-power-of-a-point`: here $d(P,T)^2=d(P,A)\,d(P,B)=d(O,P)^2-d(O,T)^2$.
:::

:::{prf:lemma} Points that see a segment under a given angle
:label: lem-locus-of-equal-angles

Let $a>0$ and $0<\theta<\pi$, and let $A=(-a,0)$, $B=(a,0)$, and $P=(x,y)$ be points of $\mathbb{R}^2$ with $y>0$. Then $\angle APB=\theta$ if and only if $P$ lies on the circle with the centre
$\bigl(0,a\,\frac{\cos\theta}{\sin\theta}\bigr)$ and the radius $\frac a{\sin\theta}$. This circle passes through $A$ and $B$.
:::

:::{prf:proof}
Let $\varphi=\angle APB$ and $k=d(P,A)\,d(P,B)>0$. We have $\langle A-P,B-P\rangle=x^2-a^2+y^2$, and this is $k\cos\varphi$. By {prf:ref}`prop-euclidean-angle-properties`(2),
$$
k^2\sin^2\varphi=\bigl((x+a)^2+y^2\bigr)\bigl((x-a)^2+y^2\bigr)-(x^2-a^2+y^2)^2=(2ay)^2,
$$
so $k\sin\varphi=2ay$. If $\varphi=\theta$, it follows that
$$
(x^2+y^2-a^2)\sin\theta=2ay\cos\theta.
$$
Conversely suppose that this equation holds. Then $\sin(\theta-\varphi)=\sin\theta\cos\varphi-\cos\theta\sin\varphi=0$ by {prf:ref}`lem-cosine-addition`. Since $0<\varphi<\pi$, this gives $\varphi=\theta$. After division by $\sin\theta$ the equation says that
$$
x^2+\Bigl(y-a\,\frac{\cos\theta}{\sin\theta}\Bigr)^2=a^2+a^2\,\frac{\cos^2\theta}{\sin^2\theta}=\frac{a^2}{\sin^2\theta},
$$
which is the equation of the circle. The points $(\pm a,0)$ satisfy it.
:::

:::{prf:theorem} Inscribed angles and angles at the centre
:label: thm-inscribed-angles

Let $E$ be a Euclidean plane, and let $K$ be a circle in $E$ with the centre $O$ and the radius $r$. Let $A$, $B$, and $P$ be three different points of $K$, and let $\ell$ be the line through $A$ and $B$.

1. We have $d(A,B)=2r\sin\angle APB$.
1. Let $Q\in E$ be a point outside $\ell$. If $Q$ and $P$ lie on the same side of $\ell$, then $Q\in K$ if and only if $\angle AQB=\angle APB$. If they lie on opposite sides of $\ell$, then $Q\in K$ if and only if $\angle AQB+\angle APB=\pi$.
1. If $\angle APB\le\frac\pi2$, then $\angle AOB=2\,\angle APB$. If $\angle APB\ge\frac\pi2$, then $\angle AOB=2\pi-2\,\angle APB$.

:::

:::{prf:proof}
Let $a=\frac12d(A,B)$. By {prf:ref}`prop-line-and-sphere` the point $P$ does not lie on $\ell$, and the foot of the perpendicular from $O$ to $\ell$ is the midpoint of $A$ and $B$. So by {prf:ref}`prop-cartesian-coordinates` there are Cartesian coordinates in which $A=(-a,0)$, $B=(a,0)$, and $O=(0,h)$, and in which the second coordinate of $P$ is positive. We have
$h^2+a^2=r^2$. Hence there is a number $\theta$ with $0<\theta<\pi$, $\cos\theta=\frac hr$, and $\sin\theta=\frac ar$. So $r=\frac a{\sin\theta}$ and $h=a\,\frac{\cos\theta}{\sin\theta}$, and $K$ is the circle of {prf:ref}`lem-locus-of-equal-angles`.

(1) and (2). By the lemma, a point $Q$ on the same side of $\ell$ as $P$ lies on $K$ if and only if $\angle AQB=\theta$. In particular $\angle APB=\theta$. This proves (1) and the first part of (2). Let $Q$ lie on the other side. The reflection in $\ell$ is an isometry that maps $Q=(x,y)$ to $Q'=(x,-y)$ and fixes $A$ and $B$, so $\angle AQB=\angle AQ'B$. It maps
$K$ to the circle with the radius $r=\frac a{\sin(\pi-\theta)}$ and the centre $(0,-h)$, where $-h=a\,\frac{\cos(\pi-\theta)}{\sin(\pi-\theta)}$. By the lemma for the angle $\pi-\theta$, the point $Q$ lies on $K$ if and only if $\angle AQ'B=\pi-\theta$.

(3) We have $\langle A-O,B-O\rangle=h^2-a^2$, so $\cos\angle AOB=\cos^2\theta-\sin^2\theta=\cos2\theta=\cos(2\pi-2\theta)$. One of the numbers $2\theta$ and $2\pi-2\theta$ lies in $[0,\pi]$, and it is the angle $\angle AOB$.
:::

So the chord $[A,B]$ is seen under the same angle from all points of the circle on one side of it.
If a quadrilateral $APBQ$ is inscribed in the circle, with $P$ and $Q$ on opposite sides of the
line through $A$ and $B$, then its opposite angles $\angle APB$ and $\angle AQB$ add up to $\pi$.

:::{prf:corollary} Circumradius and the law of sines
:label: cor-circumradius

Let $ABC$ be a triangle in $E$ with the sides $a,b,c$, the angles $\alpha,\beta,\gamma$, and the circumradius $R$. Then
$$
\frac a{\sin\alpha}=\frac b{\sin\beta}=\frac c{\sin\gamma}=2R.
$$
:::

:::{prf:proof}
We apply {prf:ref}`thm-inscribed-angles`(1) in the plane of the triangle, to its circumscribed circle and to each of the three sides.
:::

:::{prf:theorem} Angle between a tangent and a chord
:label: thm-tangent-chord-angle

Let $E$ be a Euclidean plane, and let $A$, $B$, and $P$ be three different points of a circle $K$ in $E$. Let $T\ne A$ be a point of the tangent of $K$ at $A$ such that $T$ and $P$ lie on opposite sides of the line through $A$ and $B$. Then $\angle TAB=\angle APB$.
:::

:::{prf:proof}
We use the coordinates and the number $\theta=\angle APB$ of the proof of {prf:ref}`thm-inscribed-angles`. Since $A-O=(-a,-h)$, the vector $(h,-a)$ is orthogonal to $A-O$. So the points of the tangent at $A$ are $A+t(h,-a)$ with $t\in\mathbb{R}$, and $t>0$ for the point $T$, because its second coordinate is negative. Since $B-A=(2a,0)$, we get
$\cos\angle TAB=\frac h{\sqrt{h^2+a^2}}=\frac hr=\cos\theta$. Hence $\angle TAB=\theta$.
:::

% history

Book III of Euclid's *Elements* is about circles. It contains the theorem that two circles have at
most two common points (Book III, Proposition 10, p. 80 of {cite}`EuclidFitzpatrick2008`), and the
theorems on tangents: the line that is perpendicular to a diameter at its end touches the circle,
from every point outside the circle a tangent can be drawn, and the radius to the point of contact
is perpendicular to the tangent (Book III, Propositions 16 to 18, pp. 86–89 of
{cite}`EuclidFitzpatrick2008`). They are followed by the theorems on angles. The angle at the
centre is double the angle at the circumference over the same arc, angles in the same segment are
equal, and opposite angles of a quadrilateral in a circle add up to two right angles (Book III,
Propositions 20 to 22, pp. 90–92 of {cite}`EuclidFitzpatrick2008`). The angle in a semicircle is
right, and the angle between a tangent and a chord is the angle in the opposite segment (Book III,
Propositions 31 and 32, pp. 98–100 of {cite}`EuclidFitzpatrick2008`).

The last three propositions of Book III are the theorem on the power of a point, for a point
inside and for a point outside the circle, and the converse on tangents. They are stated as
equations between areas of rectangles and squares (Book III, Propositions 35 to 37, pp. 104–106 of
{cite}`EuclidFitzpatrick2008`). The construction of the circumscribed circle of a triangle is in
Book IV (Book IV, Proposition 5, p. 114 of {cite}`EuclidFitzpatrick2008`).

If angles have a sign and are considered modulo $2\pi$, the cases of the theorem on inscribed
angles become one statement: if $X$ and $Y$ are two points of a circle with the centre $O$, then a
point $P$ outside $\{X,Y\}$ lies on this circle if and only if twice the angle at $P$ is the angle
at $O$. In this form the theorem is in Petrunin's book, together with the theorems on the
circumscribed circle and on tangents (Theorems 8.1, 9.1, and 9.2, and Lemma 5.22 of
{cite}`Petrunin2025`). The power of a point is an exercise there (Exercise 9.3 of
{cite}`Petrunin2025`), and the equivalence in Thales' theorem is a corollary (Corollary 9.8 of
{cite}`Petrunin2025`).

% formalisation-note

Spheres, tangents, and powers of points are formalised in Mathlib for Euclidean affine spaces of any dimension, in the files `Basic.lean`, `OrthRadius.lean`, `SecondInter.lean`, and `Tangent.lean` (Joseph Myers) and `Power.lean` (Manuel Candales, Benjamin Davidson, and Li Jiale) of the folder
`Mathlib/Geometry/Euclidean/Sphere`. Thales' theorem and the angles in a circle are in the file `Angle/Sphere.lean`, and the file `Circumcenter.lean` contains the circumscribed sphere. Both belong to the folder `Mathlib/Geometry/Euclidean` and are by Joseph Myers. The theorems on inscribed angles and on the angle between a tangent and a chord are formalised there with oriented angles, for which
one equation modulo $2\pi$ replaces the cases of this page. The comparison with the angle at the centre and the formula for the length of a chord are also there for angles without a sign. The radical hyperplane of two spheres was not found in Mathlib.
