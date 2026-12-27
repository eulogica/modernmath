---
description: "The inversion in a sphere: its effect on distances, spheres, hyperplanes, and angles, and the proof of Ptolemy's inequality and of Ptolemy's theorem by an inversion."
---

(sec-sphere-inversion-ptolemy-theorem)=
# Inversion in a sphere and Ptolemy's theorem

The inversion in a circle with the centre $O$ and the radius $r$ moves every point $P\ne O$ of the
plane along the ray from $O$ through $P$ to the point at the distance $r^2/d(O,P)$ from $O$. The
inversion in a sphere is defined in the same way in a Euclidean space of any dimension. An
inversion exchanges the points outside the circle or sphere and the points inside that are
different from $O$. If $O$ is disregarded, it maps circles and lines of the plane to circles and
lines, and in general spheres and hyperplanes to spheres and hyperplanes, and it preserves the
angles between curves.

Although an inversion does not preserve distances, it changes them in a simple way. The triangle
inequality for the images of three points therefore becomes an inequality for the six distances
between four points, namely these three points and the centre $O$. This is Ptolemy's inequality.
Equality holds for a convex quadrilateral with its vertices on a circle: the product of its
diagonals is the sum of the products of its opposite sides. This is Ptolemy's theorem.

For example, the inversion in the circle $x^2+y^2=1$ maps the point $(x,y)\ne(0,0)$ to $\bigl(\frac x{x^2+y^2},\frac y{x^2+y^2}\bigr)$. It maps the line $x=1$ to the circle with the diameter from $(0,0)$ to $(1,0)$, without the point $(0,0)$.

This page contains:

- {prf:ref}`def-sphere-inversion`: the inversion in a sphere;
- {prf:ref}`prop-sphere-inversion-distances`: inversions are involutions, and how they change distances;
- {prf:ref}`thm-inversion-of-spheres`: the images of hyperplanes and spheres;
- {prf:ref}`thm-inversion-preserves-angles`: the derivative of an inversion, and angles between curves;
- {prf:ref}`thm-ptolemy`: Ptolemy's inequality and Ptolemy's theorem;
- {prf:ref}`ex-ptolemy-polygons`: rectangles, equilateral triangles, and regular pentagons.

Throughout, $E$ is a Euclidean affine space with the space of vectors $V$ and the distance $d$ ({prf:ref}`def-euclidean-space`). Spheres and circles are those of {prf:ref}`def-euclidean-sphere`, and hyperplanes are those of {prf:ref}`def-euclidean-lines`.

## Inversions

:::{prf:definition} Inversion in a sphere
:label: def-sphere-inversion

Let $O\in E$ and $r>0$. The *inversion* in the sphere with the centre $O$ and the radius $r$ is the map
$$
\iota\colon E\setminus\{O\}\to E\setminus\{O\},\qquad\iota(P)=O+\frac{r^2}{d(O,P)^2}\,(P-O).
$$
So $\iota(P)$ is the point on the ray from $O$ through $P$ with $d(O,P)\,d(O,\iota(P))=r^2$.
:::

:::{prf:proposition} Inversion and distances
:label: prop-sphere-inversion-distances

Let $\iota$ be the inversion in the sphere $S$ with the centre $O$ and the radius $r$, and let $P,Q\in E$ be different from $O$.

1. We have $\iota(\iota(P))=P$, and $\iota(P)=P$ if and only if $P\in S$.
1. We have
   $$
   d(\iota(P),\iota(Q))=\frac{r^2\,d(P,Q)}{d(O,P)\,d(O,Q)}.
   $$

:::

:::{prf:proof}
(1) By the definition $\iota(P)$ lies on the ray from $O$ through $P$ at the distance $r^2/d(O,P)$ from $O$. So $\iota(\iota(P))$ lies on the same ray at the distance $d(O,P)$. The second claim holds because $r^2/d(O,P)=d(O,P)$ if and only if $d(O,P)=r$.

(2) Let $x=P-O$ and $y=Q-O$. By {prf:ref}`prop-polarization`(1),
$$
\Bigl\|\frac x{\|x\|^2}-\frac y{\|y\|^2}\Bigr\|^2=\frac1{\|x\|^2}-\frac{2\langle x,y\rangle}{\|x\|^2\|y\|^2}+\frac1{\|y\|^2}=\frac{\|x-y\|^2}{\|x\|^2\|y\|^2}.
$$
We take square roots and multiply by $r^2$.
:::

:::{figure} ../../figures/sphere-inversion.svg
:name: fig-sphere-inversion
:figclass: enc-figure
:alt: The inversion in a circle: a line outside the circle is mapped to a smaller circle that passes through the centre
:width: 100%

The inversion in a circle with the centre $O$ maps the line $H$ to the circle $T$ without $O$, as in {prf:ref}`thm-inversion-of-spheres`(2), where $F$ is the foot of the perpendicular from $O$ to $H$. The point $\iota(P)$ lies on the segment $[O,P]$, and the angle at $\iota(P)$ between $O$ and $\iota(F)$ is right.
:::

:::{prf:theorem} Images of hyperplanes and spheres
:label: thm-inversion-of-spheres

Let $\iota$ be the inversion in the sphere with the centre $O$ and the radius $r$.

1. If $A$ is an affine subspace of $E$ with $O\in A$, then $\iota(A\setminus\{O\})=A\setminus\{O\}$.
1. Let $H$ be a hyperplane with $O\notin H$, let $F$ be the foot of the perpendicular from $O$ to $H$, and let $T$ be the sphere with the diameter $[O,\iota(F)]$. Then $\iota(H)=T\setminus\{O\}$ and $\iota(T\setminus\{O\})=H$. Every sphere $T$ through $O$ arises in this way from exactly one hyperplane $H$.
1. Let $T$ be a sphere with the centre $C$ and the radius $\rho$ such that $O\notin T$, and let $p=d(O,C)^2-\rho^2$ be the power of $O$ with respect to $T$. Then $\iota(T)$ is the sphere with the centre $O+\frac{r^2}p(C-O)$ and the radius $\frac{r^2\rho}{|p|}$.

:::

:::{prf:proof}
Since $\iota$ is its own inverse, a point $Q\ne O$ lies in the image of a set if and only if $\iota(Q)$ lies in the set. Let $x=Q-O$. Then $\iota(Q)=O+\frac{r^2}{\|x\|^2}x$.

(1) If $x$ lies in the direction of $A$, then so does $\frac{r^2}{\|x\|^2}x$, and conversely.

(2) Let $u$ be a normal vector of $H$. Since $O\notin H$, there is a number $q\ne0$ such that $H$ consists of the points $P$ with $\langle P-O,u\rangle=q$. The point $O+\frac q{\|u\|^2}u$ lies in $H$, and its difference from $O$ is orthogonal to the direction of $H$, so this point is $F$. Let $f=F-O$. Then $f=\frac q{\|u\|^2}u\ne0$, and
$H$ consists of the points $P$ with $\langle P-O,f\rangle=\|f\|^2$. Hence $\iota(Q)\in H$ if and only if $r^2\langle x,f\rangle=\|f\|^2\|x\|^2$. Let $D=\iota(F)=O+\frac{r^2}{\|f\|^2}f$. The condition says that
$$
\langle Q-O,Q-D\rangle=\|x\|^2-\frac{r^2}{\|f\|^2}\langle x,f\rangle=0.
$$
For $Q=D$ it holds, and for $Q\ne D$ it says that $\angle OQD=\frac\pi2$ ({prf:ref}`prop-euclidean-angle-properties`(3)). By {prf:ref}`thm-thales` it is equivalent to $Q\in T$. This proves the first equation, and the second one follows because $\iota$ is its own inverse. If a sphere through $O$ has the diameter $[O,D]$, then it arises from the hyperplane through $F=\iota(D)$ with the normal vector $F-O$, and from no other one, because $H=\iota(T\setminus\{O\})$.

(3) Let $c=C-O$. A point $P=O+u$ lies on $T$ if and only if $\|u\|^2-2\langle u,c\rangle+p=0$. For $P=\iota(Q)$ we have $\|u\|^2=\frac{r^4}{\|x\|^2}$ and $\langle u,c\rangle=\frac{r^2}{\|x\|^2}\langle x,c\rangle$. We multiply the equation by $\frac{\|x\|^2}p$ and see that $\iota(Q)\in T$ if and only if
$$
\|x\|^2-\frac{2r^2}p\langle x,c\rangle+\frac{r^4}p=0,\qquad\text{that is,}\qquad\Bigl\|x-\frac{r^2}pc\Bigr\|^2=\frac{r^4\bigl(\|c\|^2-p\bigr)}{p^2}=\frac{r^4\rho^2}{p^2}.
$$
The vector $x=0$ does not satisfy the first equation, so $O$ does not lie on this sphere.
:::

So the family of all circles and lines of a plane is preserved by every inversion, if the point $O$ is disregarded. The centre of a sphere is not mapped to the centre of the image: for $C\ne O$ the point $\iota(C)=O+\frac{r^2}{\|C-O\|^2}(C-O)$ is different from the centre in (3).

:::{prf:theorem} The derivative of an inversion
:label: thm-inversion-preserves-angles

Let $r>0$, and let $j\colon V\setminus\{0\}\to V\setminus\{0\}$, $j(x)=\frac{r^2}{\|x\|^2}x$, be the inversion in the sphere of $V$ with the centre $0$ and the radius $r$.

1. The map $j$ is differentiable at every $x\ne0$, and with $e=\frac x{\|x\|}$ its derivative is
   $$
   Dj(x)v=\frac{r^2}{\|x\|^2}\bigl(v-2\langle v,e\rangle e\bigr)\qquad\text{for }v\in V.
   $$
   So $Dj(x)$ is the reflection in the hyperplane of the vectors orthogonal to $x$, multiplied by $\frac{r^2}{\|x\|^2}$.
1. Let $\gamma_1$ and $\gamma_2$ be maps from an open interval that contains $0$ to $V\setminus\{0\}$, with $\gamma_1(0)=\gamma_2(0)$, that are differentiable at $0$ with nonzero derivatives. Then
   $$
   \angle\bigl((j\circ\gamma_1)'(0),(j\circ\gamma_2)'(0)\bigr)=\angle\bigl(\gamma_1'(0),\gamma_2'(0)\bigr).
   $$

:::

:::{prf:proof}
(1) Let $x\ne0$, and let $v\in V$ with $\|v\|<\|x\|$. By {prf:ref}`prop-polarization`(1),
$$
\frac{x+v}{\|x+v\|^2}-\frac x{\|x\|^2}=\frac{\|x\|^2(x+v)-\|x+v\|^2x}{\|x+v\|^2\|x\|^2}=\frac{\|x\|^2v-2\langle x,v\rangle x-\|v\|^2x}{\|x+v\|^2\|x\|^2}.
$$
The map $Lv=\|x\|^2v-2\langle x,v\rangle x$ is linear with $\|Lv\|\le3\|x\|^2\|v\|$. So the difference between the last fraction and $\frac{Lv}{\|x\|^4}$ has at most the norm
$$
3\|x\|^2\|v\|\,\Bigl|\frac1{\|x+v\|^2\|x\|^2}-\frac1{\|x\|^4}\Bigr|+\frac{\|v\|^2}{\|x+v\|^2\|x\|},
$$
and this number divided by $\|v\|$ tends to $0$ as $v\to0$. Hence $j$ is differentiable at $x$ with the derivative $v\mapsto\frac{r^2}{\|x\|^4}Lv$, which is the stated map. The orthogonal projection onto the line $\mathbb{R}e$ is $v\mapsto\langle v,e\rangle e$. So the one onto its orthogonal complement is
$v\mapsto v-\langle v,e\rangle e$ ({prf:ref}`prop-orthogonal-projection`(5)), and the reflection in this complement is $v\mapsto v-2\langle v,e\rangle e$.

(2) By {prf:ref}`thm-chain-rule-normed` we have $(j\circ\gamma_i)'(0)=Dj(\gamma_i(0))\gamma_i'(0)$. By (1) the linear map $Dj(\gamma_i(0))$ is a positive multiple of a reflection, and it is the same for $i=1,2$. A reflection preserves the inner product ({prf:ref}`prop-reflection`(1) and {prf:ref}`prop-polarization`(3)), so it preserves angles, and by
{prf:ref}`prop-euclidean-angle-properties`(1) so does a positive multiple of it.
:::

After the choice of the centre $O$ as the origin, every inversion has the form of the map $j$.

## Ptolemy's theorem

:::{prf:theorem} Ptolemy's inequality and Ptolemy's theorem
:label: thm-ptolemy

Let $A,B,C,D$ be points of $E$.

1. We have $d(A,C)\,d(B,D)\le d(A,B)\,d(C,D)+d(B,C)\,d(A,D)$.
1. Suppose that the four points are different and not collinear. Then
   $$
   d(A,C)\,d(B,D)=d(A,B)\,d(C,D)+d(B,C)\,d(A,D)
   $$
   if and only if the four points are concyclic and the segments $[A,C]$ and $[B,D]$ have a common point.

:::

:::{prf:proof}
(1) If $A=C$, the left side is $0$. If $A=B$ or $A=D$, both sides are equal. Suppose that $A$ is different from the other points, and let $B'$, $C'$, and $D'$ be the images of $B$, $C$, and $D$ under the inversion in the sphere with the centre $A$ and the radius $1$. By {prf:ref}`prop-sphere-inversion-distances`(2), the triangle inequality
$d(B',D')\le d(B',C')+d(C',D')$ says that
$$
\frac{d(B,D)}{d(A,B)\,d(A,D)}\le\frac{d(B,C)}{d(A,B)\,d(A,C)}+\frac{d(C,D)}{d(A,C)\,d(A,D)}.
$$
We multiply by $d(A,B)\,d(A,C)\,d(A,D)$.

(2) By the proof of (1) and by {prf:ref}`prop-betweenness`(1), equality holds if and only if $C'\in[B',D']$. Let $b=B-A$, $c=C-A$, and $D-A=u$, and let $b'=\frac b{\|b\|^2}$, $c'=\frac c{\|c\|^2}$, and $u'=\frac u{\|u\|^2}$. So $B'=A+b'$, $C'=A+c'$, and $D'=A+u'$. Let $\ell$ be the line through $B'$ and $D'$.

*Equality implies the condition.* Let $C'=(1-t)B'+tD'$ with $0\le t\le1$. If $A$ were a point of $\ell$, then $B$, $C$, and $D$ would also lie on $\ell$ by {prf:ref}`thm-inversion-of-spheres`(1), but the four points are not collinear. So $A\notin\ell$. In the plane that contains $A$ and $\ell$, the images of the points of $\ell$ lie on a circle through $A$ by
{prf:ref}`thm-inversion-of-spheres`(2). Hence $A,B,C,D$ are concyclic. Moreover $c=\|c\|^2c'=\lambda b+\mu u$ with the numbers $\lambda=(1-t)\|c\|^2\|b'\|^2\ge0$ and $\mu=t\|c\|^2\|u'\|^2\ge0$, because $b'=\|b'\|^2b$ and $u'=\|u'\|^2u$. We have
$$
\lambda+\mu=\|c\|^2\bigl((1-t)\|b'\|^2+t\|u'\|^2\bigr)\ge\|c\|^2\|c'\|^2=1.
$$
Here the inequality is {prf:ref}`prop-distance-affine-combinations`(1) for the point $C'$ and its distance from $A$. So the point $A+\frac1{\lambda+\mu}c$ lies in $[A,C]$. It is also the point $A+\frac1{\lambda+\mu}(\lambda b+\mu u)$ of $[B,D]$.

*The condition implies equality.* Let $K$ be a circle that contains the four points, and let $X$ be a common point of $[A,C]$ and $[B,D]$. A line contains at most two points of $K$ ({prf:ref}`prop-line-and-sphere`(1)), so $X$ is different from the four points. Hence $X=A+sc=A+(1-\sigma)b+\sigma u$ with $0<s<1$ and $0<\sigma<1$, and
$c'$ is a combination $\lambda'b'+\mu'u'$ with $\lambda',\mu'>0$. By {prf:ref}`thm-inversion-of-spheres`(2), applied in the plane of $K$, the points $B'$, $C'$, and $D'$ lie on a line that does not contain $A$. So $b'$ and $u'$ are linearly independent, and $c'=b'+\tau(u'-b')$ with $\tau\in\mathbb{R}$. Therefore $\lambda'=1-\tau$ and
$\mu'=\tau$, so $0<\tau<1$ and $C'\in[B',D']$.
:::

For four points on a circle, the condition in (2) says that $A$, $B$, $C$, and $D$ are the vertices of a convex quadrilateral in this order. Then $[A,C]$ and $[B,D]$ are its diagonals.

For four different points of a line, equality holds in (1) if and only if exactly one of the points $B$ and $D$ lies between $A$ and $C$. By the proof of (1) and by {prf:ref}`prop-betweenness`(1), equality holds if and only if $C'\in[B',D']$. We choose a Cartesian coordinate on the line such that $A$ has the coordinate $0$, and $B$, $C$, and $D$ have the coordinates $b$, $c$, and $u$ with $c>0$. Then
$B'$, $C'$, and $D'$ have the coordinates $\frac1b$, $\frac1c$, and $\frac1u$. We have $\frac1b>\frac1c$ if and only if $0<b<c$, that is, if and only if $B$ lies between $A$ and $C$, and likewise for $D$. So $\frac1c$ lies between $\frac1b$ and $\frac1u$ if and only if exactly one of $B$ and $D$ lies between $A$ and $C$. For example, let $A$, $B$, $C$, and $D$ have the coordinates $0$, $1$, $3$, and $2$. Then the left side of the
inequality is $3$, and the right side is $5$.

:::{prf:example} Rectangles, equilateral triangles, and regular pentagons
:label: ex-ptolemy-polygons

1. The vertices of a rectangle lie on a circle, whose centre is the midpoint of both diagonals. If the sides have the lengths $a$ and $b$ and the diagonals have the length $c$, Ptolemy's theorem says that $c^2=a^2+b^2$. So it contains the theorem of Pythagoras.
1. Let $ABC$ be an equilateral triangle in a plane, and let $P$ be a point of its circumscribed circle such that $A$ and $P$ lie on opposite sides of the line through $B$ and $C$. Then $[A,P]$ meets this line in a point inside the circle, which lies on $[B,C]$. After division by the length of the sides, Ptolemy's theorem says that $d(P,A)=d(P,B)+d(P,C)$.
1. The points $P_k=\bigl(\cos\frac{2\pi k}5,\sin\frac{2\pi k}5\bigr)$ with $0\le k\le4$ are the vertices of a regular pentagon. Let $s$ be the length of its sides, and let $q$ be the length of its diagonals. For the quadrilateral $P_0P_1P_2P_3$ Ptolemy's theorem says that $q^2=s^2+sq$. So $\frac qs=\frac{1+\sqrt5}2$.

:::

% history

Ptolemy proves the theorem on the quadrilateral in a circle in the first Book of the *Almagest*,
in the chapter on the chords of a circle, which is Chapter IX in Halma's edition and is followed
by a table of chords. The proof divides one of the diagonals by a point such that two pairs of
similar triangles arise, and each of the two products of opposite sides is the product of the
other diagonal and one of the two parts (Book I, Chapter IX, pp. 29–30 of {cite}`Ptolemy1813`).
With the same construction one proves Ptolemy's inequality for four points of the plane (no. 6.12
of {cite}`Petrunin2025`).

Petrunin's book proves the equation for four points on a circle by an inversion: it preserves the
cross-ratios of the distances, and it maps the circle to a line, for which the equation is a
simple identity. There the plane is completed by one point, which is exchanged with the centre by
the inversion, and the images of circles and lines are derived from the fact that an inversion
preserves the sum of two opposite signed angles of a quadrilateral up to the sign (Theorems 10.6
and 10.7, and no. 10.12 of {cite}`Petrunin2025`). The properties of the inversion in a sphere of
three-dimensional space are stated in Theorem 16.5 of {cite}`Petrunin2025`.

% formalisation-note

Inversions of Euclidean affine spaces of any dimension are formalised in Mathlib, in the files `Basic.lean`, `ImageHyperplane.lean`, and `Calculus.lean` (Yury Kudryashov) of the folder `Mathlib/Geometry/Euclidean/Inversion`. There the inversion maps the centre to itself. Ptolemy's inequality is also in the first of these files, and is proved by an inversion.
The equation of Ptolemy's theorem is in `Mathlib/Geometry/Euclidean/Sphere/Ptolemy.lean` (Manuel Candales and Benjamin Davidson). Its converse, and the images of the spheres that do not contain the centre of the inversion, were not found in Mathlib. That the derivative of an inversion
multiplies inner products by a constant, so that it preserves angles, is in Tau Ceti, in the file `TauCeti/Geometry/Euclidean/Inversion.lean` (by the Tau Ceti contributors).
