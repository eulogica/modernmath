---
description: "Hyperbolic area, the laws of cosines and sines, the Gauss–Bonnet formula for the area of a hyperbolic triangle, and triangles with given angles."
---

(sec-hyperbolic-triangles)=
# Hyperbolic triangles and area

In the hyperbolic plane the angles of a triangle add up to less than two right angles, and the
difference is the area of the triangle: a triangle with angles $\alpha$, $\beta$, and $\gamma$ has
the area $\pi-\alpha-\beta-\gamma$ ({prf:ref}`thm-gauss-bonnet-triangles`). The angles even determine
the triangle up to an isometry, so there are no similar triangles of different sizes
({prf:ref}`thm-triangle-with-given-angles`).

For example, there is a triangle with three angles of $\pi/4$. Its area is $\pi/4$, and the law of cosines
for angles shows that all its sides have the length $c$ with $\cosh c=1+\sqrt2$. No triangle has an area
of $\pi$ or more, however long its sides are.

This page contains:

- {prf:ref}`def-hyperbolic-area`: the hyperbolic area;
- {prf:ref}`prop-hyperbolic-area-invariance`: its invariance under isometries;
- {prf:ref}`prop-area-hyperbolic-disc`: the area of a disc;
- {prf:ref}`def-hyperbolic-triangle`: angles and triangles;
- {prf:ref}`prop-hyperbolic-angles`: invariance of angles, and a normal form for three points;
- {prf:ref}`thm-hyperbolic-law-of-cosines`: the law of cosines;
- {prf:ref}`cor-hyperbolic-pythagoras`: right-angled triangles;
- {prf:ref}`thm-hyperbolic-law-of-sines`: the law of sines and the law of cosines for angles;
- {prf:ref}`lem-area-above-arc`: the area of a region with an ideal vertex;
- {prf:ref}`thm-gauss-bonnet-triangles`: the area of a triangle;
- {prf:ref}`prop-triangles-compact-convex`: triangles are compact and convex;
- {prf:ref}`thm-triangle-with-given-angles`: triangles with given sides and with given angles.

Throughout, $\mathbb{H}$ is the upper half-plane with the hyperbolic distance $d$
({prf:ref}`def-hyperbolic-plane`). Lines, segments, and half-planes are those of
[](#sec-geodesics-hyperbolic-plane), and isometries are the transformations given by invertible
real matrices ({prf:ref}`thm-isometry-group-hyperbolic-plane`). The matrices
$$
k_\varphi=\begin{pmatrix}\cos\varphi&\sin\varphi\\-\sin\varphi&\cos\varphi\end{pmatrix}
$$
with $\varphi\in\mathbb{R}$ give the rotations about $i$ ({prf:ref}`ex-moebius-half-plane`).

## Area

:::{prf:definition} Hyperbolic area
:label: def-hyperbolic-area

The *hyperbolic area* of a Borel set $E\subseteq\mathbb{H}$ is
$$
\mu(E)=\iint_E\frac{dx\,dy}{y^2}\in[0,\infty],
$$
where $x$ and $y$ are the real and the imaginary part and the integral is taken with respect to Lebesgue
measure on $\mathbb{R}^2$.
:::

:::{prf:proposition} Invariance of the area
:label: prop-hyperbolic-area-invariance

If $f$ is an isometry of the hyperbolic plane and $E\subseteq\mathbb{H}$ is a Borel set, then
$\mu(f(E))=\mu(E)$ for the hyperbolic area $\mu$.
:::

:::{prf:proof}
By {prf:ref}`thm-isometry-group-hyperbolic-plane` the isometry $f$ is given by a matrix
$\begin{pmatrix}a&b\\c&d\end{pmatrix}$ of determinant $D\ne0$. The function
$z\mapsto(az+b)/(cz+d)$ is holomorphic with derivative $D/(cz+d)^2$. The map $f$ is this function or its conjugate, so
the absolute value of its Jacobian determinant at $z$ is
$$
\frac{D^2}{|cz+d|^4}=\Bigl(\frac{\operatorname{Im}f(z)}{\operatorname{Im}z}\Bigr)^2
$$
by {prf:ref}`prop-moebius-action`(1). By the change of variables formula
({prf:ref}`cor-change-of-variables-for-diffeomorphisms`),
$$
\mu(f(E))=\iint_E\frac1{(\operatorname{Im}f(z))^2}\Bigl(\frac{\operatorname{Im}f(z)}{\operatorname{Im}z}\Bigr)^2dx\,dy=\mu(E).
$$
:::

:::{prf:proposition} Area of a disc
:label: prop-area-hyperbolic-disc

Every disc of radius $r>0$ in the hyperbolic plane has the hyperbolic area
$$
2\pi(\cosh r-1)=4\pi\sinh^2\frac r2.
$$
:::

:::{prf:proof}
By {prf:ref}`prop-hyperbolic-area-invariance` and
{prf:ref}`prop-half-plane-transitivity`(1) we may assume that the centre is $i$. Let $C=\cosh r$ and
$S=\sinh r$. By {prf:ref}`thm-hyperbolic-discs` the disc is the Euclidean disc with centre $iC$ and radius
$S$. Its horizontal section at the height $y=C+S\sin\theta$, where $-\pi/2<\theta<\pi/2$, has the length
$2S\cos\theta$. So the area is
$$
\begin{aligned}
\int_{-\pi/2}^{\pi/2}\frac{2S^2\cos^2\theta}{(C+S\sin\theta)^2}\,d\theta
&=-2\int_{-\pi/2}^{\pi/2}\frac{S\sin\theta}{C+S\sin\theta}\,d\theta\\
&=-2\pi+2C\int_{-\pi/2}^{\pi/2}\frac{d\theta}{C+S\sin\theta},
\end{aligned}
$$
where the first equation is integration by parts. The last integral is half the integral over a full period,
which is $2\pi/\sqrt{C^2-S^2}=2\pi$. So the area is $2\pi C-2\pi$.
:::

For small $r$ this is close to the Euclidean area $\pi r^2$, but for large $r$ it grows like $\pi e^r$.

## Angles and trigonometry

For distinct points $A,B\in\mathbb{H}$ let $\gamma_{AB}\colon\mathbb{R}\to\mathbb{H}$ be the map that
preserves distances with $\gamma_{AB}(0)=A$ and $\gamma_{AB}(d(A,B))=B$
({prf:ref}`thm-hyperbolic-geodesic-lines`). It is of the form $t\mapsto g(ie^t)$ with
$g\in\operatorname{SL}_2(\mathbb{R})$, so it is differentiable, and its derivative is nowhere zero.

:::{prf:definition} Angles and triangles
:label: def-hyperbolic-triangle

Let $A,B,C\in\mathbb{H}$.

1. If $B\ne A$ and $C\ne A$, the *angle* at $A$ between $B$ and $C$ is the number in $[0,\pi]$ that is
   the Euclidean angle ({prf:ref}`def-euclidean-angle`(1)) between the vectors $\gamma_{AB}'(0)$ and $\gamma_{AC}'(0)$ of the plane, where $\gamma_{AB}$ is the
   map $\mathbb{R}\to\mathbb{H}$ that preserves distances with $\gamma_{AB}(0)=A$ and $\gamma_{AB}(d(A,B))=B$.
1. If $A$, $B$, and $C$ do not lie on one line, the *triangle* $ABC$ is the intersection of three closed
   half-planes: the one that is bounded by the line through $A$ and $B$ and contains $C$, the one that is bounded by the line
   through $B$ and $C$ and contains $A$, and the one that is bounded by the line through $C$ and $A$ and contains $B$.
   Its *sides* are the segments $[B,C]$, $[C,A]$, and $[A,B]$, with the lengths
   $a=d(B,C)$, $b=d(C,A)$, and $c=d(A,B)$. Its *angles* are the angles $\alpha$ at $A$ between $B$ and $C$, $\beta$ at
   $B$ between $C$ and $A$, and $\gamma$ at $C$ between $A$ and $B$.
:::

:::{prf:proposition} Angles and isometries
:label: prop-hyperbolic-angles

Let $A,B,C\in\mathbb{H}$ with $A\ne C$ and $B\ne C$, and let $\gamma$ be the angle at $C$ between $A$ and $B$.

1. If $f$ is an isometry of the hyperbolic plane, the angle at $f(C)$ between $f(A)$ and $f(B)$ is $\gamma$. If $A$, $B$,
   and $C$ do not lie on one line, $f$ takes the triangle $ABC$ to the triangle $f(A)f(B)f(C)$.
1. There is an isometry that takes $C$ to $i$, $A$ to $ie^b$ with $b=d(A,C)$, and $B$ to
   $k_\varphi(ie^a)$ with $a=d(B,C)$ and $\varphi=\gamma/2$.
1. The points $A$, $B$, and $C$ lie on one line if and only if $\gamma=0$ or $\gamma=\pi$.
:::

:::{prf:proof}
(1) The derivative of $f$ at a point, as a linear map of the plane, is multiplication by a nonzero complex number, or such a
multiplication followed by the conjugation ({prf:ref}`thm-isometry-group-hyperbolic-plane`). So it preserves the angles
between vectors. Since $f\circ\gamma_{CA}=\gamma_{f(C)f(A)}$, the first claim follows. The second one holds since $f$ is a
homeomorphism that takes lines to lines, and hence half-planes to half-planes.

(2) By {prf:ref}`prop-half-plane-transitivity`(2) and (1) we may assume that $C=i$ and $A=ie^b$. By the same
proposition there is $g\in\operatorname{SL}_2(\mathbb{R})$ with $gi=i$ and $g(ie^a)=B$, and by part (1) of that
proposition $g=k_\varphi$ for some $\varphi\in\mathbb{R}$. Then $\gamma_{CA}(t)=ie^t$ and
$\gamma_{CB}(t)=k_\varphi(ie^t)$, with the derivatives $i$ and $ie^{2i\varphi}$ at $0$
({prf:ref}`ex-moebius-half-plane`(3)). So $\cos\gamma=\cos2\varphi$, and $2\varphi$ differs from $\gamma$ or from
$-\gamma$ by a multiple of $2\pi$. In the first case we may take $\varphi=\gamma/2$, since $k_{\varphi+\pi}=-k_\varphi$ gives the
same transformation. In the second case we apply $z\mapsto-\bar z$, which fixes $C$ and $A$ and takes $k_\varphi(ie^a)$ to
$k_{-\varphi}(ie^a)$.

(3) We may assume that the points are as in (2). The line through $C$ and $A$ is the imaginary half-line. It contains
$B=k_\varphi(ie^a)$ if and only if $k_\varphi$ takes this line to itself, by the uniqueness of the line through $i$ and $B$. If
this is so, the tangent direction $ie^{2i\varphi}$ is $i$ or $-i$, so $\gamma$ is $0$ or $\pi$. Conversely $k_0$ is the identity, and
$k_{\pi/2}$ is $z\mapsto-1/z$, which preserves the imaginary half-line.
:::

:::{prf:theorem} Hyperbolic law of cosines
:label: thm-hyperbolic-law-of-cosines

Let $A,B,C\in\mathbb{H}$ with $A\ne C$ and $B\ne C$, let $a=d(B,C)$, $b=d(C,A)$, and $c=d(A,B)$, and let
$\gamma$ be the angle at $C$ between $A$ and $B$. Then
$$
\cosh c=\cosh a\cosh b-\sinh a\sinh b\cos\gamma.
$$
:::

:::{prf:proof}
By {prf:ref}`prop-hyperbolic-angles` we may assume that $C=i$, $A=ie^b$, and $B=w=k_\varphi(ie^a)$ with
$2\varphi=\gamma$. Let $p=e^a$. Since
$$
w=\frac{ip\cos\varphi+\sin\varphi}{-ip\sin\varphi+\cos\varphi},
$$
we have
$$
|w|^2=\frac{p^2\cos^2\varphi+\sin^2\varphi}{p^2\sin^2\varphi+\cos^2\varphi},\qquad
\operatorname{Im}w=\frac p{p^2\sin^2\varphi+\cos^2\varphi},
$$
and therefore
$$
\begin{aligned}
\frac{|w|^2+1}{2\operatorname{Im}w}&=\frac{p^2+1}{2p}=\cosh a,\\
\frac{|w|^2-1}{2\operatorname{Im}w}&=\frac{(p^2-1)(\cos^2\varphi-\sin^2\varphi)}{2p}=\sinh a\cos\gamma.
\end{aligned}
$$
By {prf:ref}`prop-hyperbolic-distance-formulas`(2),
$$
\cosh d(ie^b,w)=\frac{|w|^2+e^{2b}}{2e^b\operatorname{Im}w}
=\frac{e^{-b}|w|^2+e^b}{2\operatorname{Im}w}
=\cosh b\,\frac{|w|^2+1}{2\operatorname{Im}w}-\sinh b\,\frac{|w|^2-1}{2\operatorname{Im}w},
$$
and the claim follows.
:::

:::{prf:corollary} Right-angled triangles
:label: cor-hyperbolic-pythagoras

A hyperbolic triangle with sides of lengths $a$, $b$, and $c$ has a right angle opposite to the side of length $c$ if and
only if
$$
\cosh c=\cosh a\cosh b.
$$
:::

:::{prf:proof}
Since $\sinh a\sinh b>0$, this follows from {prf:ref}`thm-hyperbolic-law-of-cosines`.
:::

For small $a$, $b$, and $c$ the terms of second order in this equation give $c^2=a^2+b^2$, the Pythagorean theorem of
the Euclidean plane ({prf:ref}`thm-pythagoras`(1)).

:::{prf:theorem} Hyperbolic law of sines and law of cosines for angles
:label: thm-hyperbolic-law-of-sines

For every hyperbolic triangle with sides of lengths $a$, $b$, and $c$ and opposite angles $\alpha$, $\beta$, and $\gamma$,
$$
\frac{\sinh a}{\sin\alpha}=\frac{\sinh b}{\sin\beta}=\frac{\sinh c}{\sin\gamma}
\qquad\text{and}\qquad
\cosh c=\frac{\cos\alpha\cos\beta+\cos\gamma}{\sin\alpha\sin\beta}.
$$
:::

:::{prf:proof}
The angles lie strictly between $0$ and $\pi$ by {prf:ref}`prop-hyperbolic-angles`(3), so their sines are positive.
Let $x=\cosh a$, $y=\cosh b$, and $z=\cosh c$, and let
$$
\Delta=1-x^2-y^2-z^2+2xyz.
$$
By {prf:ref}`thm-hyperbolic-law-of-cosines`,
$$
\sinh^2a\sinh^2b\sin^2\gamma=(x^2-1)(y^2-1)-(xy-z)^2=\Delta.
$$
So $\Delta>0$ and $\sin\gamma=\sqrt\Delta/(\sinh a\sinh b)$. Hence
$$
\frac{\sinh c}{\sin\gamma}=\frac{\sinh a\sinh b\sinh c}{\sqrt\Delta}.
$$
This does not change when the sides are permuted, and
the law of sines follows. For the second formula, {prf:ref}`thm-hyperbolic-law-of-cosines` gives
$$
\cos\alpha\cos\beta+\cos\gamma=\frac{(yz-x)(xz-y)+(xy-z)(z^2-1)}{\sinh a\sinh b\sinh^2c}
=\frac{z\Delta}{\sinh a\sinh b\sinh^2c},
$$
as one sees by multiplying out. Moreover,
$$
\sin\alpha\sin\beta=\frac{\Delta}{\sinh a\sinh b\sinh^2c},
$$
and the quotient is $z=\cosh c$.
:::

## The area of a triangle

:::{prf:lemma} Area above an arc
:label: lem-area-above-arc

Let $m,r\in\mathbb{R}$ with $r>0$, and let $0\le\theta_1\le\theta_2\le\pi$. The set of all $z\in\mathbb{H}$ with
$$
m+r\cos\theta_2\le\operatorname{Re}z\le m+r\cos\theta_1\qquad\text{and}\qquad|z-m|\ge r
$$
has the hyperbolic area $\theta_2-\theta_1$.
:::

:::{prf:proof}
Let $z=x+iy$ and $x=m+r\cos\theta$ with $\theta\in[\theta_1,\theta_2]$. The second condition says that
$y\ge r\sin\theta$, and $\int_{r\sin\theta}^\infty dy/y^2=1/(r\sin\theta)$ for $0<\theta<\pi$. So the area is
$$
\int_{m+r\cos\theta_2}^{m+r\cos\theta_1}\frac{dx}{\sqrt{r^2-(x-m)^2}}
=\int_{\theta_1}^{\theta_2}\frac{r\sin\theta}{r\sin\theta}\,d\theta=\theta_2-\theta_1.
$$
:::

For $\theta_1=0$ and $\theta_2=\pi$ the set is bounded by the lines with the endpoints $m-r$ and $\infty$, $m+r$ and $\infty$,
and $m-r$ and $m+r$. It is an *ideal triangle*: its three vertices are ideal points. Its area is $\pi$, although it is
not bounded.

:::{prf:theorem} Gauss–Bonnet formula for triangles
:label: thm-gauss-bonnet-triangles

A hyperbolic triangle with angles $\alpha$, $\beta$, and $\gamma$ has the hyperbolic area
$$
\pi-\alpha-\beta-\gamma.
$$
In particular $\alpha+\beta+\gamma<\pi$.
:::

:::{prf:proof}
Let $ABC$ be the triangle. Isometries preserve areas and angles
({prf:ref}`prop-hyperbolic-area-invariance` and {prf:ref}`prop-hyperbolic-angles`(1)). By
{prf:ref}`prop-half-plane-transitivity`(2) we may therefore assume that $A=ip$ and $B=iq$ with $0<p<q$, and by
applying $z\mapsto-\bar z$ that $u=\operatorname{Re}C>0$. Let
$$
m=\frac{|C|^2-p^2}{2u},\qquad n=\frac{|C|^2-q^2}{2u},
$$
and for $z\in\mathbb{H}$ let
$$
f(z)=|z|^2-2m\operatorname{Re}z-p^2,\qquad h(z)=|z|^2-2n\operatorname{Re}z-q^2.
$$

*The triangle lies between two arcs.* The semicircle given by $f(z)=0$ has the centre $m$ and contains $A$ and $C$, and the one given
by $h(z)=0$ has the centre $n$ and contains $B$ and $C$. So these are the lines through these pairs of points
({prf:ref}`thm-line-through-two-points`). Since $f(B)=q^2-p^2>0$ and $h(A)=p^2-q^2<0$, the three closed half-planes whose
intersection is the triangle are given by $\operatorname{Re}z\ge0$, by $f(z)\ge0$, and by $h(z)\le0$
({prf:ref}`thm-hyperbolic-half-planes`(1)). Since $2u(m-n)=q^2-p^2$,
$$
f(z)-h(z)=(q^2-p^2)\Bigl(1-\frac{\operatorname{Re}z}u\Bigr).
$$
This is at least $0$ for the points of the triangle, so they satisfy $\operatorname{Re}z\le u$. Hence the triangle consists of the
points $z\in\mathbb{H}$ with $0\le\operatorname{Re}z\le u$ and $f(z)\ge0\ge h(z)$. Moreover, if $0\le\operatorname{Re}z\le u$ and
$h(z)\ge0$, then $f(z)\ge0$.

*The area.* Let $r=|C-m|$ and $s=|C-n|$ be the radii of the two semicircles. There are numbers in $(0,\pi)$ with
$$
A=m+re^{i\theta_A},\qquad C=m+re^{i\theta_C},\qquad B=n+se^{i\eta_B},\qquad C=n+se^{i\eta_C}.
$$
Let $S_1$ and $S_2$ be the sets of all $z\in\mathbb{H}$ with $0\le\operatorname{Re}z\le u$ and with $f(z)\ge0$ and $h(z)\ge0$, respectively. By
the first step $S_2\subseteq S_1$, and the triangle is the union of $S_1\setminus S_2$ and a part of the semicircle $h(z)=0$, which has
area $0$. {prf:ref}`lem-area-above-arc` gives the areas of $S_1$ and $S_2$, which are finite, and the area of the triangle is
$$
(\theta_A-\theta_C)-(\eta_B-\eta_C).
$$

*The angles.* On the semicircle with centre $m$ the side from $A$ to $C$ starts at $A$ in the direction of
$-ie^{i\theta_A}$, and the side from $C$ to $A$ starts at $C$ in the direction of $ie^{i\theta_C}$. On the other semicircle, the side
from $B$ to $C$ starts in the direction of $-ie^{i\eta_B}$, and the side from $C$ to $B$ in the direction of $ie^{i\eta_C}$. The side
from $A$ to $B$ starts in the direction of $i$, and the one from $B$ to $A$ in the direction of $-i$. So
$$
\alpha=\pi-\theta_A,\qquad \beta=\eta_B,\qquad \gamma=|\theta_C-\eta_C|.
$$
Since $m>n$, the real part of $C-m$ is less than that of $C-n$, while their imaginary parts are equal and positive. So
$\theta_C>\eta_C$ and $\gamma=\theta_C-\eta_C$. Hence the area is
$\theta_A-\eta_B-\gamma=\pi-\alpha-\beta-\gamma$.

The inequalities $f(z)>0>h(z)$ hold for $z=i(p+q)/2$, and so they hold for all points close to it, some of which have positive real
part. So the triangle has a nonempty interior and a positive area, and $\alpha+\beta+\gamma<\pi$.
:::

:::{prf:proposition} Triangles are compact and convex
:label: prop-triangles-compact-convex

Every hyperbolic triangle is compact, and with any two points it contains the segment between them. In particular it contains its
sides.
:::

:::{prf:proof}
Closed half-planes are closed and convex ({prf:ref}`thm-hyperbolic-half-planes`), so triangles are closed and convex. A triangle
contains its vertices, and hence its sides. By the first step of the proof of {prf:ref}`thm-gauss-bonnet-triangles` we may assume that
the triangle has the vertices $ip$, $iq$, and $C$ with $0<p<q$ and $u=\operatorname{Re}C>0$, and that its points $z=x+iy$ satisfy
$$
0\le x\le u,\qquad |z|^2\ge2mx+p^2,\qquad |z|^2\le2nx+q^2
$$
for two real numbers $m$ and $n$ with $|C|^2=2mu+p^2$. So the triangle is bounded in $\mathbb{C}$. Moreover, $y^2\ge p^2+2mx-x^2$. The right-hand side is a
concave function of $x\in[0,u]$ with the positive values $p^2$ at $0$ and $(\operatorname{Im}C)^2$ at $u$, so on this interval it is at least the
smaller one of them. Hence the triangle is a closed and bounded subset of $\mathbb{C}$, and it is compact
({prf:ref}`prop-hyperbolic-topology`(1)).
:::

:::{prf:theorem} Triangles with given angles
:label: thm-triangle-with-given-angles

1. Let $ABC$ and $A'B'C'$ be two hyperbolic triangles whose corresponding sides have the same length:
   $d(A,B)=d(A',B')$, $d(B,C)=d(B',C')$, and $d(C,A)=d(C',A')$. Then there is an isometry of the hyperbolic plane that takes $A$ to $A'$, $B$ to $B'$, and $C$ to $C'$.
1. Two hyperbolic triangles $ABC$ and $A'B'C'$ with the same angles at $A$ and $A'$, at $B$ and $B'$, and at $C$ and $C'$
   satisfy the conditions of (1).
1. Let $\alpha$, $\beta$, and $\gamma$ be positive real numbers. There is a hyperbolic triangle with these angles if and only if
   $\alpha+\beta+\gamma<\pi$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-half-plane-transitivity`(2) we may assume that $A=A'=i$ and $B=B'=iq$ with $q>1$. By
{prf:ref}`prop-hyperbolic-distance-formulas`(2),
$$
\frac{|C|^2+1}{\operatorname{Im}C}=\frac{|C'|^2+1}{\operatorname{Im}C'},\qquad
\frac{|C|^2+q^2}{\operatorname{Im}C}=\frac{|C'|^2+q^2}{\operatorname{Im}C'}.
$$
Subtracting, we get $\operatorname{Im}C=\operatorname{Im}C'$, and then $|C|=|C'|$. So $C'$ is $C$ or $-\bar C$, and the identity or
$z\mapsto-\bar z$ has the required property.

(2) By the law of cosines for angles ({prf:ref}`thm-hyperbolic-law-of-sines`) the angles determine the lengths of the sides.

(3) The condition is necessary by {prf:ref}`thm-gauss-bonnet-triangles`. Conversely let $\alpha+\beta+\gamma<\pi$. Then
$\cos\gamma>\cos(\pi-\alpha-\beta)=\sin\alpha\sin\beta-\cos\alpha\cos\beta$. So the first of the numbers
$$
z=\frac{\cos\alpha\cos\beta+\cos\gamma}{\sin\alpha\sin\beta},\qquad
x=\frac{\cos\beta\cos\gamma+\cos\alpha}{\sin\beta\sin\gamma},\qquad
y=\frac{\cos\gamma\cos\alpha+\cos\beta}{\sin\gamma\sin\alpha}
$$
is greater than $1$, and so are the others by symmetry. Let $a,b,c>0$ with $\cosh a=x$, $\cosh b=y$, and $\cosh c=z$. With
$$
E=\cos^2\alpha+\cos^2\beta+\cos^2\gamma+2\cos\alpha\cos\beta\cos\gamma-1
$$
we have $(x^2-1)\sin^2\beta\sin^2\gamma=E$, as one sees by multiplying out. So $E>0$, and since $E$ is symmetric,
$$
\sinh a=\frac{\sqrt E}{\sin\beta\sin\gamma},\qquad
\sinh b=\frac{\sqrt E}{\sin\gamma\sin\alpha},\qquad
\sinh c=\frac{\sqrt E}{\sin\alpha\sin\beta}.
$$
Again by multiplying out,
$$
xy-\sinh a\sinh b\cos\gamma
=\frac{(\cos\beta\cos\gamma+\cos\alpha)(\cos\gamma\cos\alpha+\cos\beta)-E\cos\gamma}{\sin\alpha\sin\beta\sin^2\gamma}=z,
$$
since the numerator is $\sin^2\gamma\,(\cos\alpha\cos\beta+\cos\gamma)$. By symmetry the corresponding equations hold for $x$ and
$\alpha$ and for $y$ and $\beta$.

Let $C=i$, $A=ie^b$, and $B=k_{\gamma/2}(ie^a)$. Then $d(C,A)=b$ and $d(C,B)=a$, and the angle at $C$ between $A$ and $B$ is
$\gamma$. The three points do not lie on one line ({prf:ref}`prop-hyperbolic-angles`(3)). By
{prf:ref}`thm-hyperbolic-law-of-cosines` and the last equation $\cosh d(A,B)=z$, so $d(A,B)=c$. If $\alpha'$ is the angle at $A$, then
by the same theorem $x=yz-\sinh b\sinh c\cos\alpha'$. Since this equation holds also with $\alpha$ in place of $\alpha'$, we have
$\alpha'=\alpha$. In the same way the angle at $B$ is $\beta$.
:::

So in the hyperbolic plane there is no notion of similarity beyond congruence, and there is an absolute unit of
length: for example the side of the triangle with three angles of $\pi/4$.

% history

The first theorems on triangles in this geometry were found in the search for a contradiction in the denial of the parallel
postulate. Wallis had based a proof of the postulate on the assumption that every triangle has similar triangles of every size, and
Saccheri and Lambert drew consequences from its denial in the eighteenth century
(Section 2 of {cite}`CannonFloydKenyonParry1997`). In a text that appeared in 1786, after his death, Lambert found that under this denial the
difference between $\pi$ and the sum of the angles of a triangle is proportional to the area of the triangle. He compared this with the
triangles on a sphere, and was almost led to the conclusion that this denial holds on an imaginary sphere
(Sections 81 and 82, pp. 201–203 of {cite}`Lambert1786`). The geometry was worked out by Gauss, János Bolyai, and Lobachevsky, and,
outside the profession, by Schweikart and Taurinus (Section 2 of {cite}`CannonFloydKenyonParry1997`).

In 1840 Lobachevsky proved the law of sines and the two laws of cosines for arbitrary triangles, as equations between the angles of
the triangle and the angles of parallelism of its sides. He remarked that they become the equations of spherical trigonometry if the
sides are multiplied by $\sqrt{-1}$ (no. 37 of {cite}`Lobachevsky1840`).

In 1868 Beltrami derived the law of cosines for the geodesic triangles of the spaces of constant negative curvature. He noted that it differs from the
law of cosines of spherical trigonometry only by the change of the radius from $R$ to $R\sqrt{-1}$, and that it had been stated for surfaces of
constant negative curvature by Minding and proved by Codazzi (p. 367 of {cite}`Beltrami1869`). The area $\iint dx\,dy/y^2$ of the half-plane and its
invariance are in Poincaré's memoir of 1882 on Fuchsian groups (Section II of {cite}`Poincare1882`).

The proof of the formula for the area of a triangle, by two regions with a common ideal vertex, and the three laws of
trigonometry are those of Katok's lecture notes, where triangles may also have ideal vertices
(Theorems 5.4 and 6.1 of {cite}`Katok2010`); there the law of cosines is proved in the disc model. The area of a disc is in the survey of
Cannon, Floyd, Kenyon, and Parry, together with the fact that for any three positive angles with a sum less than $\pi$ there is a triangle, unique up to congruence
(Section 13 of {cite}`CannonFloydKenyonParry1997`).

% formalisation-note

The hyperbolic area is formalised in Mathlib, in the file
`Measure.lean` (David Loeffler) of the folder `Mathlib/Analysis/Complex/UpperHalfPlane`, where its invariance under
$\operatorname{GL}_2(\mathbb{R})$ is an unnamed instance. Angles, triangles, and the formula for the area of a triangle are formalised in Tau Ceti,
in the folder `TauCeti/Analysis/Complex/UpperHalfPlane` (the Tau Ceti contributors), which also treats triangles with ideal vertices
and polygons. The laws of cosines and sines have no formalisation that ModernMath links to.
