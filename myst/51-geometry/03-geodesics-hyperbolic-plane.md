---
description: "The lines of the hyperbolic plane are vertical half-lines and semicircles: the line through two points, failure of the parallel postulate, half-planes, reflections."
---

(sec-geodesics-hyperbolic-plane)=
# Lines in the hyperbolic plane

A line of the hyperbolic plane is a subset that is isometric to the real line. In the
upper half-plane the lines are the vertical half-lines and the semicircles with centre on
the real axis ({prf:ref}`thm-shape-hyperbolic-lines`). They are also called
*geodesics*.

For example, the imaginary half-line $L$ and the semicircle $\{z\in\mathbb{H}:|z|=1\}$ are
lines that meet at $i$. The semicircles with centre $p>1$ and radius $p-1$ pairwise have no
common point in $\mathbb{H}$, and none of them meets $L$. Through the point $1+i$ there are
infinitely many lines that do not meet $L$, for instance all semicircles with centre $p>1$ on
the real axis that contain it.

This page contains:

- {prf:ref}`def-hyperbolic-line`: lines and segments;
- {prf:ref}`thm-hyperbolic-geodesic-lines`: the isometric maps of the real line
  to the hyperbolic plane, and equality in the triangle inequality;
- {prf:ref}`thm-shape-hyperbolic-lines`: the lines are the vertical half-lines and
  the semicircles;
- {prf:ref}`thm-line-through-two-points`: the line through two points;
- {prf:ref}`thm-hyperbolic-parallels`: infinitely many lines through a point that do
  not meet a given line;
- {prf:ref}`thm-hyperbolic-half-planes`: the two half-planes bounded by a line, and
  their convexity;
- {prf:ref}`thm-hyperbolic-reflections`: reflections and perpendicular bisectors;
- {prf:ref}`cor-three-reflections`: every isometry is a product of at most three
  reflections.

So several properties of the lines of the Euclidean plane hold in the hyperbolic plane as well:
through two distinct points there is exactly one line, a line divides the plane into two convex
half-planes, and there is a reflection in every line. {prf:ref}`thm-hyperbolic-parallels`
shows that Euclid's parallel postulate does not follow from these properties.

Throughout, $\mathbb{H}$ is the upper half-plane with the hyperbolic distance $d$
({prf:ref}`def-hyperbolic-plane`), and $gz$ is the image of $z\in\mathbb{H}$ under the
isometry given by a matrix $g$ ({prf:ref}`def-moebius-half-plane`). The set
$\{z\in\mathbb{H}:\operatorname{Re}z=0\}$ is called the *imaginary half-line*.

:::{prf:definition} Lines and segments of the hyperbolic plane
:label: def-hyperbolic-line

A *line* of the hyperbolic plane is the image $\gamma(\mathbb{R})$ of a map
$\gamma\colon\mathbb{R}\to\mathbb{H}$ with $d(\gamma(s),\gamma(t))=|s-t|$ for all
$s,t\in\mathbb{R}$. For $z,w\in\mathbb{H}$ the *segment* from $z$ to $w$ is the set
$$
[z,w]=\{u\in\mathbb{H}:d(z,u)+d(u,w)=d(z,w)\}.
$$
:::

:::{prf:theorem} Geodesic lines
:label: thm-hyperbolic-geodesic-lines

1. For $g\in\operatorname{SL}_2(\mathbb{R})$ let $\gamma_g(t)=g(ie^t)$ for
   $t\in\mathbb{R}$. The map $\gamma_g\colon\mathbb{R}\to\mathbb{H}$ preserves distances. Every map
   $\gamma\colon\mathbb{R}\to\mathbb{H}$ that preserves distances is $\gamma_g$ for some
   $g\in\operatorname{SL}_2(\mathbb{R})$, and $g$ is unique up to its sign.
1. Let $z,w\in\mathbb{H}$ with $z\ne w$, and let $l=d(z,w)$. There is exactly one map
   $\gamma\colon\mathbb{R}\to\mathbb{H}$ that preserves distances and satisfies $\gamma(0)=z$ and
   $\gamma(l)=w$. The segment $[z,w]$ is $\gamma([0,l])$. So for every $t\in[0,l]$ there is
   exactly one point $u\in\mathbb{H}$ with $d(z,u)=t$ and $d(u,w)=l-t$.
:::

:::{prf:proof}
The map $t\mapsto ie^t$ preserves distances by
{prf:ref}`prop-hyperbolic-vertical-distance`(1), and so does $\gamma_g$ by
{prf:ref}`thm-moebius-isometries`. We first show that the segments of the imaginary half-line are as expected:
if $s\le t$ and $u\in[ie^s,ie^t]$, then
$$
u=ie^{s+d(ie^s,u)}.
$$
Let $p=\log\operatorname{Im}u$. By {prf:ref}`prop-hyperbolic-vertical-distance`(2),
$|p-s|\le d(ie^s,u)$ and $|t-p|\le d(u,ie^t)$. The sum of the right-hand sides is
$d(ie^s,ie^t)=t-s$, which is at most the sum of the left-hand sides. So equality holds in both
cases. By {prf:ref}`prop-hyperbolic-distance-formulas`(2),
$$
\cosh d(ie^s,u)=\frac{(\operatorname{Re}u)^2}{2e^s\operatorname{Im}u}+\cosh(p-s),
$$
so $\operatorname{Re}u=0$. Moreover, $|p-s|+|t-p|=t-s$ means that
$s\le p\le t$. Hence $u=ie^p$ and $p=s+d(ie^s,u)$.

(1) Let $\gamma\colon\mathbb{R}\to\mathbb{H}$ preserve distances. By
{prf:ref}`prop-half-plane-transitivity`(2) there is
$g\in\operatorname{SL}_2(\mathbb{R})$, unique up to its sign, with $gi=\gamma(0)$ and
$g(ie)=\gamma(1)$. It remains to show that the map $\delta(t)=g^{-1}\gamma(t)$, which preserves
distances and satisfies $\delta(0)=i$ and $\delta(1)=ie$, is $t\mapsto ie^t$. For
$t\in[0,1]$ the point $\delta(t)$ lies in $[i,ie]$, and the claim follows from what has been shown. Let $t>1$.
By {prf:ref}`prop-half-plane-transitivity`(2) there is
$h\in\operatorname{SL}_2(\mathbb{R})$ with $hi=i$ and $h\delta(t)=ie^t$. Since $ie=\delta(1)$ lies in
$[\delta(0),\delta(t)]$, the point $h(ie)$ lies in $[i,ie^t]$ and has distance $1$ from $i$, so
$h(ie)=ie$, again by what has been shown. By the uniqueness in
{prf:ref}`prop-half-plane-transitivity`(2), $h$ is $1$ or $-1$, and $\delta(t)=ie^t$. Let
$t<0$. Similarly there is $h\in\operatorname{SL}_2(\mathbb{R})$ with $h\delta(t)=ie^t$ and
$h(ie)=ie$. The point $i=\delta(0)$ lies in $[\delta(t),\delta(1)]$, so $hi$ lies in $[ie^t,ie]$ and
has distance $-t$ from $ie^t$. Hence $hi=i$ for the same reason, and $\delta(t)=ie^t$.

(2) By {prf:ref}`prop-half-plane-transitivity`(2) there is
$g\in\operatorname{SL}_2(\mathbb{R})$, unique up to its sign, with $gi=z$ and $g(ie^l)=w$. By (1) the
map $\gamma=\gamma_g$ is the only one with the required property. By the first step the segment
$[i,ie^l]$ is $\{ie^t:0\le t\le l\}$, and $g$ takes it to $[z,w]$. The last claim follows.
:::

:::{prf:theorem} The lines of the upper half-plane
:label: thm-shape-hyperbolic-lines

The lines of the hyperbolic plane are the sets
$$
\{z\in\mathbb{H}:\operatorname{Re}z=a\}\qquad\text{and}\qquad\{z\in\mathbb{H}:|z-a|=r\}
$$
with $a,r\in\mathbb{R}$ and $r>0$.
:::

:::{prf:proof}
By {prf:ref}`thm-hyperbolic-geodesic-lines`(1) the lines are the images $gL_0$ of the
imaginary half-line $L_0$ under the matrices
$g=\begin{pmatrix}a&b\\c&d\end{pmatrix}\in\operatorname{SL}_2(\mathbb{R})$. A point
$z\in\mathbb{H}$ lies in $gL_0$ if and only if the real part of
$$
g^{-1}z=\frac{dz-b}{-cz+a}
$$
is zero, that is, if and only if the real part of $(dz-b)(-c\bar z+a)$ is zero. This is the
equation
$$
cd|z|^2-(ad+bc)\operatorname{Re}z+ab=0.
$$
If $c=0$ or $d=0$, then $ad+bc$ is $1$ or $-1$, and $gL_0$ is a set of the first kind. If
$cd\ne0$, the equation says that $|z-m|^2=r^2$ with
$$
m=\frac{ad+bc}{2cd},\qquad
r^2=m^2-\frac{ab}{cd}=\frac{(ad+bc)^2-4abcd}{4c^2d^2}=\frac{(ad-bc)^2}{4c^2d^2}=\frac1{4c^2d^2},
$$
and $gL_0$ is a set of the second kind.

Conversely let $a,r\in\mathbb{R}$ with $r>0$. The set $\{z\in\mathbb{H}:\operatorname{Re}z=a\}$ is the image
of $L_0$ under $z\mapsto z+a$. The matrix
$$
g=\frac1{\sqrt{2r}}\begin{pmatrix}a+r&a-r\\1&1\end{pmatrix}
$$
has determinant $1$, and by the calculation above $gL_0$ is the semicircle with centre $a$ and
radius $r$.
:::

The points of $\mathbb{R}\cup\{\infty\}$ are the *ideal points* of the hyperbolic plane. They
do not belong to it. The *endpoints* of the line $\{\operatorname{Re}z=a\}$ are $a$ and $\infty$,
and those of the line $\{|z-a|=r\}$ are $a-r$ and $a+r$. So every line has two endpoints, and for any two
distinct ideal points there is exactly one line with these endpoints.

:::{prf:theorem} The line through two points
:label: thm-line-through-two-points

Let $z$ and $w$ be distinct points of the hyperbolic plane. There is exactly one line that contains
$z$ and $w$. It contains the segment $[z,w]$. If
$\operatorname{Re}z=\operatorname{Re}w$, it is $\{u\in\mathbb{H}:\operatorname{Re}u=\operatorname{Re}z\}$; otherwise it is
$\{u\in\mathbb{H}:|u-a|=|z-a|\}$ with
$$
a=\frac{|z|^2-|w|^2}{2(\operatorname{Re}z-\operatorname{Re}w)}.
$$
In particular two distinct lines have at most one common point.
:::

:::{prf:proof}
Let $l=d(z,w)$. If $L=\gamma(\mathbb{R})$ is a line that contains $z=\gamma(s)$ and $w=\gamma(t)$, where
$\gamma$ preserves distances, then $|s-t|=l$. We may replace $\gamma$ by the map
$x\mapsto\gamma(s+x)$ or $x\mapsto\gamma(s-x)$, which also preserves distances and has the image $L$, and assume
that $\gamma(0)=z$ and $\gamma(l)=w$. So existence, uniqueness, and the claim on the segment follow from
{prf:ref}`thm-hyperbolic-geodesic-lines`(2).

The set $\{\operatorname{Re}u=\operatorname{Re}z\}$ is a line by {prf:ref}`thm-shape-hyperbolic-lines`, and it
contains $w$ if $\operatorname{Re}w=\operatorname{Re}z$. Otherwise the equation $|z-a|=|w-a|$ for a real number
$a$ says that $|z|^2-2a\operatorname{Re}z=|w|^2-2a\operatorname{Re}w$. Its solution is the given number, so the
semicircle with centre $a$ and radius $|z-a|$ contains both points.
:::

:::{prf:theorem} Failure of the parallel postulate
:label: thm-hyperbolic-parallels

Let $L$ be a line of the hyperbolic plane and $z\in\mathbb{H}$ a point that does not lie on $L$.
Then there are infinitely many lines that contain $z$ and do not meet $L$.
:::

:::{prf:proof}
Isometries take lines to lines. By {prf:ref}`thm-hyperbolic-geodesic-lines`(1) we may therefore assume that $L$
is the imaginary half-line, and by applying $u\mapsto-\bar u$ that $\operatorname{Re}z>0$. Let $p$ be a real
number with $p>|z|^2/(2\operatorname{Re}z)$, and let $r=|z-p|>0$. The semicircle with centre $p$ and radius $r$
is a line that contains $z$ ({prf:ref}`thm-shape-hyperbolic-lines`). Since
$$
r^2=|z|^2-2p\operatorname{Re}z+p^2<p^2,
$$
all its points have real part at least $p-r>0$, so it does not meet $L$. Different numbers $p$ give different
lines.
:::

:::{prf:theorem} Half-planes
:label: thm-hyperbolic-half-planes

Let $L$ be a line of the hyperbolic plane.

1. The complement $\mathbb{H}\setminus L$ is the union of two disjoint nonempty connected open sets $U$ and
   $V$, which are uniquely determined up to their order. They are the *open half-planes* bounded by
   $L$. The closures of $U$ and $V$ in $\mathbb{H}$ are the *closed half-planes* $U\cup L$ and $V\cup L$. If
   $L$ is $\{\operatorname{Re}z=a\}$, the open half-planes are given by $\operatorname{Re}z<a$ and
   $\operatorname{Re}z>a$; if $L$ is $\{|z-a|=r\}$, they are given by $|z-a|<r$ and $|z-a|>r$.
1. Open and closed half-planes are *convex*: if they contain two points $z$ and $w$, they contain the segment
   $[z,w]$.
:::

:::{prf:proof}
By {prf:ref}`thm-shape-hyperbolic-lines` the line $L$ has one of the two forms in (1). In both cases the two
sets given there are open and disjoint, their union is $\mathbb{H}\setminus L$, and the closure of each in
$\mathbb{H}$ is its union with $L$. By {prf:ref}`thm-hyperbolic-geodesic-lines`(1) there is an isometry $g$ of
$\mathbb{H}$ that takes the imaginary half-line $L_0$ to $L$, and isometries are homeomorphisms. The complement of
$L_0$ is the union of the sets given by $\operatorname{Re}z<0$ and $\operatorname{Re}z>0$, which are
connected. So $\mathbb{H}\setminus L$ is the union of two disjoint nonempty connected open sets, which are its connected
components. The components are unique, and since the two sets in (1) are open, disjoint, and nonempty with the
union $\mathbb{H}\setminus L$, they are these components.

(2) By applying $g^{-1}$ we may assume that $L=L_0$. Let $z$ and $w$ be distinct points of a half-plane bounded by
$L_0$. If $\operatorname{Re}z=\operatorname{Re}w$, the function $\operatorname{Re}$ is constant on $[z,w]$. Otherwise $z$ and
$w$ lie on a semicircle $\{|u-a|=r\}$, on which $\operatorname{Re}$ is injective. Let $\gamma\colon[0,l]\to[z,w]$ be the
parametrisation of {prf:ref}`thm-hyperbolic-geodesic-lines`(2). The function
$t\mapsto\operatorname{Re}\gamma(t)$ is continuous and injective, hence strictly monotone. So in both cases the real parts of
the points of $[z,w]$ lie between $\operatorname{Re}z$ and $\operatorname{Re}w$, and $[z,w]$ is contained in the
half-plane.
:::

:::{prf:theorem} Reflections and bisectors
:label: thm-hyperbolic-reflections

1. For every line $L$ of the hyperbolic plane there is exactly one isometry $\rho_L$ of $\mathbb{H}$ other than the
   identity that fixes every point of $L$. It is the *reflection* in $L$. It satisfies
   $\rho_L\circ\rho_L=\operatorname{id}$, its fixed points are the points of $L$, and it exchanges the two open half-planes
   bounded by $L$.
1. Let $z$ and $w$ be distinct points of $\mathbb{H}$. The set
   $$
   L=\{u\in\mathbb{H}:d(u,z)=d(u,w)\}
   $$
   is a line, the *perpendicular bisector* of $z$ and $w$. The open half-planes bounded by it are given by
   $d(u,z)<d(u,w)$ and $d(u,z)>d(u,w)$, and the reflection in $L$ exchanges $z$ and $w$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-hyperbolic-geodesic-lines`(1) we may assume that $L$ is the imaginary half-line. The map
$\rho(z)=-\bar z$ has all the properties. Let $f$ be an isometry that fixes every point of $L$. By
{prf:ref}`thm-isometry-group-hyperbolic-plane` the map $f$ or the map $\rho\circ f$ is given by a matrix
$g\in\operatorname{SL}_2(\mathbb{R})$. Since $g$ fixes $i$ and $2i$, it is $1$ or $-1$
({prf:ref}`prop-half-plane-transitivity`(2)). So $f$ is the identity or $\rho$.

(2) Let $2t=d(z,w)>0$. By {prf:ref}`prop-half-plane-transitivity`(2) we may assume that $z=ie^{-t}$ and
$w=ie^t$. By {prf:ref}`prop-hyperbolic-distance-formulas`(2),
$$
\cosh d(u,ie^s)=\frac{|u|^2+e^{2s}}{2e^s\operatorname{Im}u}=\frac{e^{-s}|u|^2+e^s}{2\operatorname{Im}u}
$$
for $u\in\mathbb{H}$ and $s\in\mathbb{R}$. So $d(u,z)<d(u,w)$ if and only if
$e^t|u|^2+e^{-t}<e^{-t}|u|^2+e^t$, that is, if and only if $|u|<1$. The same holds with $=$ and with $>$ in place of
$<$. Hence $L$ is the line $\{u\in\mathbb{H}:|u|=1\}$, and the half-planes are as claimed. The map
$u\mapsto1/\bar u$, given by the matrix $\begin{pmatrix}0&1\\1&0\end{pmatrix}$, is an isometry that fixes the points of
$L$ and exchanges $z$ and $w$, so it is the reflection in $L$.
:::

:::{prf:corollary} Products of reflections
:label: cor-three-reflections

Let $A$, $B$, and $C$ be three points of the hyperbolic plane that do not lie on one line. An isometry of the hyperbolic
plane that fixes $A$, $B$, and $C$ is the identity. Every isometry of the hyperbolic plane is a product of at most three
reflections, where the product of no reflections is the identity.
:::

:::{prf:proof}
Let $f$ be an isometry. If $f$ fixes a point $P$ and $f(Q)\ne Q$, then $d(P,Q)=d(P,f(Q))$, so $P$ lies on the
perpendicular bisector of $Q$ and $f(Q)$, which is a line ({prf:ref}`thm-hyperbolic-reflections`(2)). So if $f$ fixes
$A$, $B$, and $C$, there is no point $Q$ with $f(Q)\ne Q$, and $f$ is the identity.

Now let $f$ be any isometry. If $f(A)\ne A$, let $\rho_1$ be the reflection that exchanges $A$ and $f(A)$; otherwise let
$\rho_1$ be the identity. The isometry $f_1=\rho_1f$ fixes $A$. If $f_1(B)\ne B$, let $\rho_2$ be the reflection in the
perpendicular bisector of $B$ and $f_1(B)$; it exchanges these points, and it fixes $A$, since $A$ lies on the bisector.
Otherwise let $\rho_2$ be the identity. The isometry $f_2=\rho_2f_1$ fixes $A$ and $B$. In the same way there is $\rho_3$,
a reflection or the identity, such that $\rho_3f_2$ fixes $A$, $B$, and $C$. So $\rho_3\rho_2\rho_1f$ is the identity, and
$f=\rho_1\rho_2\rho_3$.
:::

% history

That more than one line through a point may fail to meet a given line is the starting point of the geometry that Gauss,
János Bolyai, and Lobachevsky developed in the first third of the nineteenth century; Lobachevsky was the first to
publish it, in 1829 (Section 2 of {cite}`CannonFloydKenyonParry1997`). In 1868 Beltrami found this geometry on the surfaces, and in the
spaces, of constant negative curvature. He proved that two points determine a geodesic, and that through a point outside a
geodesic there are two distinct geodesics parallel to it, which make equal angles with the perpendicular from the point to the geodesic
(pp. 365–369 of {cite}`Beltrami1869`).

In the half-plane the lines are circles with centre on the real axis. Poincaré used them in his memoir of 1882 on Fuchsian groups, where he
gave the length of an arc of such a circle as the logarithm of a cross-ratio, and remarked that the theorems of
Lobachevsky's geometry hold if the words line, length, distance, and area are understood in this sense
(Section II of {cite}`Poincare1882`).

The statements on lines and reflections are in Katok's lecture notes (Sections 3 and 4 of {cite}`Katok2010`), where a line is a curve of
least length; the proof that every isometry is a product of at most three reflections is given there with isometric circles
(Theorem 4.4 of {cite}`Katok2010`). The proof given here is the usual one of Euclidean geometry. The upper half-plane is
treated as a space with unique geodesics in Voight's book (Section 33.5 of {cite}`Voight2021`).

% formalisation-note

The geodesic lines of the upper half-plane are formalised in Tau Ceti, in the folders
`TauCeti/Analysis/Complex/UpperHalfPlane/Geodesic` and
`TauCeti/Analysis/Complex/UpperHalfPlane/Bisector` (the Tau Ceti contributors): the isometric
parametrisations $t\mapsto g(ie^t)$, the equations of their images, the line through two points, half-planes and
their convexity, reflections, and perpendicular bisectors. {prf:ref}`thm-hyperbolic-parallels` and
{prf:ref}`cor-three-reflections` have no formalisation that ModernMath links to.
