---
description: "Convex polygons in the hyperbolic plane with vertices in the plane or at infinity: the Klein model, sides and boundary, the area, and intersections of half-planes."
---

(sec-hyperbolic-polygons)=
# Convex polygons in the hyperbolic plane

A convex polygon in the hyperbolic plane is a region bounded by finitely many segments, rays, or lines, and some of its
vertices may lie at infinity. Its area depends only on the number of its vertices and on its angles: a polygon with $n$
vertices and the angles $\alpha_1,\dots,\alpha_n$ has the area $(n-2)\pi-(\alpha_1+\dots+\alpha_n)$
({prf:ref}`thm-gauss-bonnet-polygons`). The angle at a vertex at infinity is $0$.

For example, the points $z=x+iy$ with $y>0$, $-1\le x\le1$, $|z-\tfrac12|\ge\tfrac12$, and $|z+\tfrac12|\ge\tfrac12$ form a
convex polygon with the four vertices $-1$, $0$, $1$, and $\infty$. All four lie at infinity. The polygon is not bounded, and
its area is $2\pi$.

This page contains:

- {prf:ref}`def-hyperbolic-ideal-points`: points at infinity, the end points of a line, and horodiscs;
- {prf:ref}`prop-hyperbolic-ideal-points`: the line through two points, one or both of which may lie at infinity;
- {prf:ref}`thm-klein-model`: the Klein model, in which lines become chords of a disc;
- {prf:ref}`def-hyperbolic-convex-polygon`: convex polygons, their sides, and their angles;
- {prf:ref}`thm-convex-polygon-sides`: the interior and the boundary of a convex polygon;
- {prf:ref}`prop-convex-polygon-truncation`: a polygon is compact after horodiscs at its vertices at infinity are removed;
- {prf:ref}`thm-convex-polygon-disc`: a polygon with its vertices at infinity is homeomorphic to a closed disc;
- {prf:ref}`thm-gauss-bonnet-polygons`: the area of a convex polygon;
- {prf:ref}`cor-ideal-polygons`: the sum of the angles, and polygons whose vertices all lie at infinity;
- {prf:ref}`thm-triangles-ideal-vertices`: triangles with given angles, some of which may be $0$;
- {prf:ref}`thm-half-plane-intersections`: which finite intersections of half-planes are polygons.

Throughout, $\mathbb{H}$ is the upper half-plane with the hyperbolic distance $d$ ({prf:ref}`def-hyperbolic-plane`), and
$\mu$ is the hyperbolic area ({prf:ref}`def-hyperbolic-area`). Lines, segments, half-planes, and convex sets are those of
[](#sec-geodesics-hyperbolic-plane). An isometry of $\mathbb{H}$ *preserves the orientation* if it is given by a matrix
of $\operatorname{SL}_2(\mathbb{R})$ ({prf:ref}`thm-isometry-group-hyperbolic-plane`). For vectors $u=(u_1,u_2)$ and
$v=(v_1,v_2)$ of $\mathbb{R}^2$ let $\det(u,v)=u_1v_2-u_2v_1$. A point $q$ lies *strictly on the left* of the line directed
from $p$ to $p'$ in $\mathbb{R}^2$ if $\det(p'-p,q-p)>0$. The indices of the vertices of a polygon with $n$ vertices are taken
modulo $n$.

## Points at infinity and the Klein model

:::{prf:definition} Points at infinity and horodiscs
:label: def-hyperbolic-ideal-points

1. The *points at infinity* or *ideal points* of the hyperbolic plane are the elements of
   $\partial\mathbb{H}=\mathbb{R}\cup\{\infty\}$. The set $\overline{\mathbb{H}}=\mathbb{H}\cup\partial\mathbb{H}$ has the topology
   of a subspace of the Riemann sphere $\mathbb{C}\cup\{\infty\}$, which is compact.
1. The *end points* of a line are the two points at infinity in its closure. They are $a$ and $\infty$ for the line
   $\{\operatorname{Re}z=a\}$, and $a-r$ and $a+r$ for the line $\{|z-a|=r\}$.
1. Let $L$ be a line, and let $a\ne b$ be two points of $\overline{\mathbb{H}}$ each of which is a point or an end point of $L$. Then
   $[a,b]$ is the set of the points of $L$ between $a$ and $b$, together with those of $a$ and $b$ that belong to $\mathbb{H}$. It
   is a segment if $a,b\in\mathbb{H}$, a *ray* if exactly one of $a$ and $b$ belongs to $\mathbb{H}$, and the line $L$ if
   $a,b\in\partial\mathbb{H}$. The order of $a$ and $b$ gives $L$ a direction. One of the two open half-planes bounded by $L$ lies *on the left* of
   $L$ directed from $a$ to $b$, the other one *on the right*. A point at infinity lies strictly on the left if it belongs to the closure of the left half-plane in
   $\overline{\mathbb{H}}$ and is not an end point of $L$.
1. The *horodiscs* at $\infty$ are the sets $\{z\in\mathbb{H}:\operatorname{Im}z>t\}$ with $t>0$. The horodiscs at $\xi\in\mathbb{R}$
   are the open Euclidean discs in $\mathbb{H}$ that touch the real axis at $\xi$.
:::

:::{prf:proposition} Lines and points at infinity
:label: prop-hyperbolic-ideal-points

1. For any two different points $a,b\in\overline{\mathbb{H}}$ there is exactly one line of which each of $a$ and $b$ is a point or an end
   point.
1. Every isometry $f$ of the hyperbolic plane extends to a homeomorphism of $\overline{\mathbb{H}}$, which is given by the same formula.
   It takes the end points of a line $L$ to the end points of $f(L)$, and the horodiscs at $\xi\in\partial\mathbb{H}$ to the horodiscs at
   $f(\xi)$. If $f$ preserves the orientation, it takes the half-plane on the left of the line directed from $a$ to $b$ to the one on the left of the line directed from $f(a)$ to
   $f(b)$; otherwise to the one on the right.
1. For any two different points $\xi,\eta\in\partial\mathbb{H}$ there is an isometry that preserves the orientation and takes $\xi$ to
   $\infty$ and $\eta$ to $0$.
:::

:::{prf:proof}
(1) If $a,b\in\mathbb{H}$, this is {prf:ref}`thm-line-through-two-points`. The lines with the end point $\infty$ are the sets
$\{\operatorname{Re}z=c\}$, and exactly one of them contains or ends at a given point of $\mathbb{H}\cup\mathbb{R}$. Let $a\in\mathbb{R}$
and $b\in\mathbb{H}\cup\mathbb{R}$. If $\operatorname{Re}b=a$, then $b\in\mathbb{H}$, the line $\{\operatorname{Re}z=a\}$ has the required property, and no
semicircle has it, because $|b-c|>|a-c|$ for every $c\in\mathbb{R}$. If $\operatorname{Re}b\ne a$, no line $\{\operatorname{Re}z=c\}$ has the property, and the
line $\{|z-c|=r\}$ has it if and only if $r=|a-c|=|b-c|$, that is, if and only if
$$
c=\frac{|b|^2-a^2}{2(\operatorname{Re}b-a)}\qquad\text{and}\qquad r=|a-c|.
$$
Here $r>0$, since $r=0$ would give $a=c=b$.

(2) By {prf:ref}`thm-isometry-group-hyperbolic-plane` the isometry $f$ is given by $z\mapsto(az+b)/(cz+d)$ with real numbers $a,b,c,d$ and
$ad-bc=1$, or by $z\mapsto(a\bar z+b)/(c\bar z+d)$ with $ad-bc=-1$. Both formulas define homeomorphisms of the Riemann sphere that take
$\mathbb{R}\cup\{\infty\}$ to itself. Since $f$ takes lines to lines and closures to closures, it takes end points to end points. The group of all
isometries is generated by the maps $z\mapsto z+b$, $z\mapsto az$, $z\mapsto-\bar z$, and $z\mapsto-1/z$ with $b\in\mathbb{R}$ and $a>0$. The first three take horodiscs to
horodiscs. The last one takes $\{\operatorname{Im}z>t\}$ to the set of all $z\in\mathbb{H}$ with $\operatorname{Im}z>t|z|^2$, that is, to the disc with centre
$i/(2t)$ and radius $1/(2t)$; and for $\xi\ne0$ it takes the discs in $\mathbb{H}$ that touch the real axis at $\xi$ to the discs in $\mathbb{H}$ that touch it at
$-1/\xi$, since it takes circles that avoid $0$ to circles and preserves tangency. The derivative of a holomorphic $f$ at a point is the multiplication by a
nonzero complex number, which keeps the left side of a direction on the left; if $\bar f$ is holomorphic, the two sides are exchanged.

(3) If $\xi=\infty$, take $z\mapsto z-\eta$. If $\eta=\infty$, take $z\mapsto-1/(z-\xi)$. Otherwise one of the maps
$z\mapsto\pm(z-\eta)/(z-\xi)$ has a positive determinant.
:::

The following map puts the hyperbolic plane into the unit disc in such a way that lines become straight. Its image with the distance
of $\mathbb{H}$ is the *Klein model* of the hyperbolic plane. Unlike the Poincaré disc ([](#sec-poincare-disc)), the Klein model does
not show the angles of the hyperbolic plane as Euclidean angles.

:::{prf:theorem} The Klein model
:label: thm-klein-model

Let $\mathbb{D}$ be the open unit disc in $\mathbb{R}^2$ and $\overline{\mathbb{D}}$ the closed unit disc. Let
$\kappa\colon\overline{\mathbb{H}}\to\overline{\mathbb{D}}$ be the map with $\kappa(\infty)=(0,1)$ and
$$
\kappa(z)=\Bigl(\frac{2\operatorname{Re}z}{|z|^2+1},\ \frac{|z|^2-1}{|z|^2+1}\Bigr)\qquad(z\in\mathbb{H}\cup\mathbb{R}).
$$

1. The map $\kappa$ is a homeomorphism from $\overline{\mathbb{H}}$ onto $\overline{\mathbb{D}}$. It takes $\mathbb{H}$ onto
   $\mathbb{D}$ and $\partial\mathbb{H}$ onto the unit circle.
1. If $a\ne b$ are points of $\overline{\mathbb{H}}$, then $\kappa([a,b])$ is the set of the points of $\mathbb{D}$ on the Euclidean segment
   between $\kappa(a)$ and $\kappa(b)$. In particular $\kappa$ takes the lines of $\mathbb{H}$ to the chords of the unit circle without their end points.
1. If $L$ is the line through $a$ and $b$, then $\kappa$ takes the open half-plane on the left of $L$, directed from $a$ to $b$, onto the set of the points of $\mathbb{D}$ strictly on the
   left of the Euclidean line directed from $\kappa(a)$ to $\kappa(b)$.
1. A subset of $\mathbb{H}$ is convex if and only if its image under $\kappa$ is convex.
:::

:::{prf:proof}
(1) Let $z=x+iy\in\mathbb{H}\cup\mathbb{R}$, $s=|z|^2$, and $\kappa(z)=(u,v)$. Then $v\ne1$, and
$$
\begin{aligned}
1-v&=\frac2{s+1},\qquad 1+v=\frac{2s}{s+1},\qquad u=\frac{2x}{s+1},\\
1-u^2-v^2&=\frac{4(s-x^2)}{(s+1)^2}=\frac{4y^2}{(s+1)^2}.
\end{aligned}
$$
So $\kappa(z)\in\overline{\mathbb{D}}$, and $\kappa(z)\in\mathbb{D}$ if and only if $z\in\mathbb{H}$. Moreover
$$
x=\frac u{1-v}\qquad\text{and}\qquad y=\frac{\sqrt{1-u^2-v^2}}{1-v}.
$$
These formulas define the inverse map from $\overline{\mathbb{D}}\setminus\{(0,1)\}$ to $\mathbb{H}\cup\mathbb{R}$. So $\kappa$ is bijective. It is continuous
on $\mathbb{H}\cup\mathbb{R}$, and it is continuous at $\infty$, since $\kappa(z)\to(0,1)$ as $|z|\to\infty$. A continuous bijection from a compact space onto a Hausdorff space is a
homeomorphism.

(2) and (3) Every affine function on $\mathbb{R}^2$ can be written in exactly one way as $\ell(u,v)=\alpha(1+v)+\beta u+\gamma(1-v)$ with
$\alpha,\beta,\gamma\in\mathbb{R}$, and by (1)
$$
\ell(\kappa(z))=\frac2{|z|^2+1}\bigl(\alpha|z|^2+\beta\operatorname{Re}z+\gamma\bigr)\qquad(z\in\mathbb{H}\cup\mathbb{R}).
$$
Let $\ell$ be such a function that is not constant. Its zero set is a Euclidean line whose distance from the origin is
$|\alpha+\gamma|/\sqrt{\beta^2+(\alpha-\gamma)^2}$. So it meets $\mathbb{D}$ if and only if $\beta^2>4\alpha\gamma$. This is also the condition for
$\{z\in\mathbb{H}:\alpha|z|^2+\beta\operatorname{Re}z+\gamma=0\}$ to be a line of $\mathbb{H}$: the line $\{\operatorname{Re}z=-\gamma/\beta\}$ if $\alpha=0$, and the line with the centre
$-\beta/(2\alpha)$ and the squared radius $(\beta^2-4\alpha\gamma)/(4\alpha^2)$ if $\alpha\ne0$. All lines have this form. So $\kappa$ takes the lines of $\mathbb{H}$ to the open
chords. It takes the two half-planes bounded by a line, which are given by the sign of $\alpha|z|^2+\beta\operatorname{Re}z+\gamma$
({prf:ref}`thm-hyperbolic-half-planes`(1)), to the two parts of $\mathbb{D}$ given by the sign of $\ell$. Since $\kappa$ is a homeomorphism from a line with its end points onto a chord with its end
points, it takes the part between $a$ and $b$ to the part between $\kappa(a)$ and $\kappa(b)$. This proves (2). On $\mathbb{H}$ the map $\kappa$ and its inverse are smooth, so the Jacobian determinant of $\kappa$ has no zero on
the connected set $\mathbb{H}$. At $z=i$ the partial derivatives of $\kappa$ with respect to $x$ and $y$ are $(1,0)$ and $(0,1)$. So the determinant is positive, and $\kappa$ takes the left side of a line to the left
side of its image.

(4) This follows from (2), since convexity means that the set contains the segments between its points.
:::

The points of the Klein model are related to those of the Poincaré disc in a simple way: if $w=(z-i)/(z+i)$ is the image of $z\in\mathbb{H}$ under the Cayley transform of [](#sec-poincare-disc) and $\kappa(z)=(u,v)$, then
$$
u+iv=\frac{2iw}{1+|w|^2}.
$$
So the rotations about the point $i$ of $\mathbb{H}$ correspond to the rotations of the Klein model about its centre.

## Convex polygons

:::{prf:definition} Convex polygons
:label: def-hyperbolic-convex-polygon

Let $n\ge3$, and let $v_0,\dots,v_{n-1}$ be points of $\overline{\mathbb{H}}$ such that $v_i\ne v_{i+1}$ for every $i$. Let $L_i$ be the line through
$v_i$ and $v_{i+1}$, directed from $v_i$ to $v_{i+1}$. Suppose that for every $i$ all the points $v_j$ with $j\ne i$ and $j\ne i+1$ lie strictly on the left of $L_i$.
Then the intersection
$$
P=H_0\cap\dots\cap H_{n-1}
$$
of the closed half-planes $H_i$ on the left of $L_i$ is a *convex polygon* with the *vertices* $v_0,\dots,v_{n-1}$ and the *sides*
$S_i=[v_i,v_{i+1}]$. A vertex in $\partial\mathbb{H}$ is an *ideal vertex*. The *angle* $\alpha_i$ of $P$ at $v_i$ is $0$ if $v_i$ is an ideal
vertex. If $v_i\in\mathbb{H}$, it is the angle at $v_i$ between a point of $S_{i-1}$ and a point of $S_i$, both different from $v_i$.
:::

The angle $\alpha_i$ does not depend on the choice of the two points, since all points of a ray other than its initial point lie in the same direction. If $v_i\in\mathbb{H}$, then $0<\alpha_i<\pi$, because the
two points and $v_i$ do not lie on one line. The vertices are listed anticlockwise. A polygon with three vertices in
$\mathbb{H}$ is a triangle in the sense of {prf:ref}`def-hyperbolic-triangle`, and all triangles arise in this way: if $A$, $B$, and $C$ do not lie on one line, then $C$ lies on the left of the line
directed from $A$ to $B$, or on the left of the line directed from $B$ to $A$. By {prf:ref}`prop-hyperbolic-ideal-points`(2), an isometry $f$ that preserves
the orientation takes the polygon with the vertices $v_0,\dots,v_{n-1}$ to the polygon with the vertices
$f(v_0),\dots,f(v_{n-1})$; other isometries take it to the polygon with the vertices $f(v_{n-1}),\dots,f(v_0)$.

:::{prf:theorem} Interior and boundary of a polygon
:label: thm-convex-polygon-sides

Let $P$ be a convex polygon with the vertices $v_0,\dots,v_{n-1}$. Let $L_i$, $H_i$, and $S_i$ be as in
{prf:ref}`def-hyperbolic-convex-polygon`.

1. The vertices are pairwise different. The set $P$ is closed in $\mathbb{H}$ and convex. Its interior is the intersection of the open half-planes on the left of the lines $L_0,\dots,L_{n-1}$.
   The interior is not empty, and $P$ is its closure in $\mathbb{H}$.
1. For every $i$ we have $P\cap L_i=S_i$. The boundary of $P$ in $\mathbb{H}$ is $S_0\cup\dots\cup S_{n-1}$.
1. The only possible common point of two different sides is a vertex $v_i\in\mathbb{H}$ that is an end point of both.
1. If a closed half-plane has all vertices of $P$ in its closure in $\overline{\mathbb{H}}$, it contains $P$. The closure of $P$ in $\overline{\mathbb{H}}$ is the union of
   $P$ and the set of the ideal vertices.
:::

:::{prf:proof}
Let $p_i=\kappa(v_i)$, with the map $\kappa$ of {prf:ref}`thm-klein-model`. Let $E_i$ be the closed Euclidean half-plane on the left of the line directed from $p_i$ to $p_{i+1}$, and
$Q=E_0\cap\dots\cap E_{n-1}$. By that theorem $\kappa(H_i)=E_i\cap\mathbb{D}$, so $\kappa(P)=Q\cap\mathbb{D}$, and for $j\ne i,i+1$ the point $p_j$ lies in the interior of $E_i$. In particular $Q$ is convex and contains the points $p_j$, and
these points are pairwise different.

*The part of $Q$ on the boundary of $E_i$.* It is the Euclidean segment $[p_i,p_{i+1}]$. Indeed, let $q\in Q$ be a point of the boundary line of $E_i$. The point $p_i$ lies on the boundary of
$E_{i-1}$, and $p_{i+1}$ lies in its interior. So $q\in E_{i-1}$ means that $q$ lies on the ray from $p_i$ through $p_{i+1}$. In the same way $q\in E_{i+1}$ means that $q$ lies on the ray from
$p_{i+1}$ through $p_i$.

*Interior and boundary of $Q$.* The interior of $Q$ is the intersection of the interiors of the $E_i$. It contains the point $(p_0+\dots+p_{n-1})/n$, since $n\ge3$. A closed convex set whose interior is not empty is the closure of its interior. The boundary of $Q$ is the set of the points of $Q$ that lie on the boundary of some $E_i$, that is, the union of
the segments $[p_i,p_{i+1}]$.

*Common points.* Let $i\ne j$. The points $p_i$ and $p_{i+1}$ belong to $E_j$, and they are not both among $p_j$ and $p_{j+1}$, because $n\ge3$. So at least one of them lies in the interior of $E_j$. Hence
the segment $[p_i,p_{i+1}]$ meets the boundary line of $E_j$ at most in its other end point, and if it does, this end point is $p_j$ or $p_{j+1}$.

*Convex hull.* The set $Q$ contains no ray. Indeed, if $q+te\in Q$ for all $t\ge0$, then $\det(p_{i+1}-p_i,e)\ge0$ for every $i$. The sum of these numbers is $\det(0,e)=0$, so all of them are $0$. Since
$p_1-p_0$ and $p_2-p_1$ are linearly independent, $e=0$. So every line through a point $q$ of $Q$ meets $Q$ in a segment whose end points belong to the boundary of $Q$. It follows that $Q$ is the convex hull of
$\{p_0,\dots,p_{n-1}\}$. In particular $Q\subseteq\overline{\mathbb{D}}$. A point of the unit circle that is a convex combination of points of $\overline{\mathbb{D}}$ is one of these points. So the points of $Q$ on the unit circle are the $p_i$ that lie on it.

*Conclusion.* The interior of $Q$ is contained in $\mathbb{D}$. Since $\kappa$ is a homeomorphism from $\mathbb{H}$ onto $\mathbb{D}$ that takes $S_i$ to $[p_i,p_{i+1}]\cap\mathbb{D}$, the statements (1), (2), and (3) follow
from those on $Q$. The closure of $Q\cap\mathbb{D}$ is $Q$, so the closure of $P$ in $\overline{\mathbb{H}}$ is $\kappa^{-1}(Q)$, which is the union of $P$ and the ideal vertices. If the closure in $\overline{\mathbb{H}}$ of
a closed half-plane $H$ contains all vertices, then $\kappa(H)=E\cap\mathbb{D}$ for a closed Euclidean half-plane $E$ that contains all $p_i$. So $E$ contains their convex hull $Q$, and $P\subseteq H$.
:::

:::{prf:proposition} Polygons without horodiscs
:label: prop-convex-polygon-truncation

Let $P$ be a convex polygon, and for each ideal vertex $v$ of $P$ let $O_v$ be a horodisc at $v$. Then the set $P\setminus\bigcup_vO_v$ is compact. In particular $P$ is
compact if and only if all its vertices belong to $\mathbb{H}$.
:::

:::{prf:proof}
Let $\overline P$ be the closure of $P$ in $\overline{\mathbb{H}}$. It is compact, and it is the union of $P$ and the ideal vertices
({prf:ref}`thm-convex-polygon-sides`(4)). So it is enough to show that no ideal vertex $v$ belongs to the closure of $P\setminus O_v$. By {prf:ref}`prop-hyperbolic-ideal-points`
we may assume that $v=\infty$. Then $O_v=\{\operatorname{Im}z>t\}$ for some $t>0$, and the two sides that end at $v$ lie on lines $\{\operatorname{Re}z=a\}$ and $\{\operatorname{Re}z=b\}$ with $a<b$. Since $P$ lies in the closed
half-planes bounded by these lines that contain it, $a\le\operatorname{Re}z\le b$ for all $z\in P$. So the set $P\setminus O_v$ is bounded in $\mathbb{C}$, and $\infty$ does not belong to its closure. If $P$ has an ideal vertex, $P$ is not closed in
$\overline{\mathbb{H}}$, so it is not compact.
:::

:::{prf:theorem} Polygons are discs
:label: thm-convex-polygon-disc

Let $P$ be a convex polygon, and let $\overline P\subseteq\overline{\mathbb{H}}$ be the union of $P$ and the set of its ideal vertices. There is a homeomorphism from $\overline P$ onto the closed
unit disc that takes the interior of $P$ onto the open unit disc, and the union of the sides and the ideal vertices onto the unit circle.
:::

:::{prf:proof}
By the proof of {prf:ref}`thm-convex-polygon-sides`, the homeomorphism $\kappa$ takes $\overline P$ to a compact convex set $Q\subseteq\mathbb{R}^2$, the interior of $P$ to the interior of $Q$, and the union of the sides and the ideal vertices to the
boundary of $Q$. Let $c$ be an interior point of $Q$. For $w\in\mathbb{R}^2$ let $g(w)$ be the smallest number $t\ge0$ with $w\in t(Q-c)$. The function $g$ is continuous, it satisfies $g(tw)=tg(w)$ for $t\ge0$, and $g(w)>0$ for $w\ne0$, because $Q$ is bounded.
The interior of $Q$ is given by $g(q-c)<1$, and its boundary by $g(q-c)=1$. So the map with $c\mapsto0$ and
$$
q\longmapsto\frac{g(q-c)}{|q-c|}\,(q-c)\qquad(q\ne c)
$$
is a homeomorphism from $Q$ onto the closed unit disc with the required properties.
:::

## Area

:::{prf:theorem} Gauss–Bonnet formula for polygons
:label: thm-gauss-bonnet-polygons

A convex polygon $P$ with $n$ vertices and the angles $\alpha_0,\dots,\alpha_{n-1}$ has the hyperbolic area
$$
\mu(P)=(n-2)\pi-(\alpha_0+\dots+\alpha_{n-1}).
$$
:::

:::{prf:proof}
We use induction on $n$.

*Triangles.* Let $n=3$. If all vertices belong to $\mathbb{H}$, the formula is {prf:ref}`thm-gauss-bonnet-triangles`. Otherwise we may assume that $v_2=\infty$, since isometries preserve areas and angles
({prf:ref}`prop-hyperbolic-area-invariance` and {prf:ref}`prop-hyperbolic-angles`(1)). Since $v_2$ is not an end point of the line $L_0$ through $v_0$ and $v_1$, this line is a semicircle. By applying a map $z\mapsto(z-m)/r$ we may assume that it is
$\{|z|=1\}$. The point $\infty$ lies on the left of $L_0$ directed from $v_0$ to $v_1$. So
$$
v_0=e^{i\theta_2}\quad\text{and}\quad v_1=e^{i\theta_1}\qquad\text{with }0\le\theta_1<\theta_2\le\pi,
$$
and $P$ is the set of all $z\in\mathbb{H}$ with $\cos\theta_2\le\operatorname{Re}z\le\cos\theta_1$ and $|z|\ge1$. By {prf:ref}`lem-area-above-arc` it has the area
$\theta_2-\theta_1$. If $\theta_1>0$, the direction from $v_1$ to $v_0$ along the circle is $ie^{i\theta_1}$, and the direction from $v_1$ to $\infty$ is $i$. So the angle at $v_1$ is $\theta_1$. This is also true if
$\theta_1=0$, because then $v_1=1$ is an ideal vertex. In the same way the angle at $v_0$ is $\pi-\theta_2$. So the area is $\pi-\alpha_0-\alpha_1$, and $\alpha_2=0$.

*Cutting off a triangle.* Let $n\ge4$, and suppose that the formula holds for polygons with fewer vertices. We claim that $v_1$ lies strictly on the right of the line $M$ through $v_0$ and $v_2$, directed from $v_0$ to $v_2$, and that
$v_3,\dots,v_{n-1}$ lie strictly on the left of $M$. We prove this for the points $p_i=\kappa(v_i)$ in the Klein model ({prf:ref}`thm-klein-model`). The point $p_2$ lies strictly on the left of the line directed from $p_0$ to $p_1$. So $p_1$ lies strictly on the right
of the line directed from $p_0$ to $p_2$. Suppose that $j\ge3$ and that $p_j$ does not lie strictly on the left of that line. Since $p_j$ lies strictly on the left of the lines directed from $p_0$ to $p_1$ and from $p_1$ to $p_2$, it belongs to the Euclidean triangle with the
corners $p_0$, $p_1$, and $p_2$. So $p_j$ is a convex combination of these three points. All three belong to the half-plane $E_j$ on the left of the line directed from $p_j$ to $p_{j+1}$, and $p_j$ lies on this line. So the corners that occur with a positive coefficient lie on
this line. Among $p_0,\dots,p_{n-1}$ only $p_j$ and $p_{j+1}$ lie on it, so $p_j=p_{j+1}$, a contradiction.

By the claim, $v_0,v_2,v_3,\dots,v_{n-1}$ are the vertices of a convex polygon $P'$, and $v_0,v_1,v_2$ are the vertices of a convex polygon $T$. Let $M^+$ and $M^-$ be the closed half-planes on the left and on the right of $M$. Then $P'=M^+\cap H_2\cap\dots\cap H_{n-1}$. The half-planes $H_0$ and
$H_1$ contain the vertices of $P'$ in their closures, so they contain $P'$ ({prf:ref}`thm-convex-polygon-sides`(4)). Hence $P\cap M^+=P'$, and in the same way $P\cap M^-=T$. So $P=P'\cup T$, and $P'\cap T\subseteq M$. Lines have the area $0$, so
$\mu(P)=\mu(P')+\mu(T)$.

*The angles.* At the vertices $v_1$ and $v_3,\dots,v_{n-1}$ the angles of $P$ are those of $T$ and of $P'$. We show that the angle of $P$ at $v_0$ is the sum of the angles of $T$ and $P'$ at $v_0$; the same argument applies to $v_2$. If $v_0$ is ideal, all three angles are $0$. Let $v_0\in\mathbb{H}$, and let $e_1$, $e_2$, and
$e_3$ be the unit vectors in $\mathbb{C}$ that give the directions at $v_0$ of the segments or rays from $v_0$ to $v_1$, $v_2$, and $v_{n-1}$. Two different lines through $v_0$ meet only at $v_0$. So a point $w\in\overline{\mathbb{H}}$ lies strictly on the left of the line that leaves $v_0$ in the direction $e$ if and only if the direction from $v_0$ to $w$ is
$e^{i\varphi}e$ with $0<\varphi<\pi$. Since $v_2$ and $v_{n-1}$ lie strictly on the left of the line directed from $v_0$ to $v_1$, and $v_{n-1}$ lies strictly on the left of the line directed from $v_0$ to $v_2$, there are $\varphi,\psi,\chi\in(0,\pi)$ with
$$
e_2=e^{i\varphi}e_1,\qquad e_3=e^{i\psi}e_1,\qquad e_3=e^{i\chi}e_2.
$$
So $\psi-\varphi-\chi$ is a multiple of $2\pi$ between $-2\pi$ and $\pi$, with both bounds excluded. It is $0$. The numbers $\psi$, $\varphi$, and $\chi$ are the angles of $P$, $T$, and $P'$ at $v_0$.

*Conclusion.* The sum of the angles of $P$ is the sum of the angles of $P'$ and $T$. By the induction hypothesis the area of $P$ is
$(n-3)\pi+\pi=(n-2)\pi$ minus this sum.
:::

:::{prf:corollary} Angle sums and ideal polygons
:label: cor-ideal-polygons

The sum of the angles of a convex polygon with $n$ vertices is less than $(n-2)\pi$, and the area of the polygon is at most $(n-2)\pi$. The area is $(n-2)\pi$ if and only if all vertices are ideal.
:::

:::{prf:proof}
The area is positive, since the interior of the polygon is not empty ({prf:ref}`thm-convex-polygon-sides`(1)). The angles at ideal vertices are $0$, and the other ones are positive. So all statements follow from {prf:ref}`thm-gauss-bonnet-polygons`.
:::

:::{prf:theorem} Triangles with ideal vertices
:label: thm-triangles-ideal-vertices

Let $\alpha,\beta,\gamma\in[0,\infty)$. There is a convex polygon with three vertices and the angles $\alpha$, $\beta$, and $\gamma$, in this order, if and only if $\alpha+\beta+\gamma<\pi$.
:::

:::{prf:proof}
The condition is necessary by {prf:ref}`cor-ideal-polygons`. Let $\alpha+\beta+\gamma<\pi$. If the three numbers are positive, there is a triangle with these angles ({prf:ref}`thm-triangle-with-given-angles`(3)). It or its image under a reflection has its vertices in the
required order. Otherwise we may renumber the vertices and assume that $\gamma=0$. Then $\beta<\pi-\alpha$, and the polygon with the vertices
$$
v_0=e^{i(\pi-\alpha)},\qquad v_1=e^{i\beta},\qquad v_2=\infty
$$
has the angles $\alpha$, $\beta$, and $0$, as the case $n=3$ of the proof of {prf:ref}`thm-gauss-bonnet-polygons` shows.
:::

## Intersections of half-planes

By definition a convex polygon is a finite intersection of closed half-planes. The strip
$\{z\in\mathbb{H}:0\le\operatorname{Re}z\le1\}$ is such an intersection and not a polygon, since its closure in $\overline{\mathbb{H}}$ contains the whole interval $[0,1]$ of points
at infinity. The following theorem says that this is the only obstruction. It is stated with horodiscs, because in this form it applies to the domains of
[](#sec-dirichlet-domains).

:::{prf:theorem} Finite intersections of half-planes
:label: thm-half-plane-intersections

Let $P$ be the intersection of finitely many closed half-planes, and suppose that the interior of $P$ is not empty.

1. The set $P$ is a convex polygon if and only if there are finitely many horodiscs $O_1,\dots,O_k$ such that $P\setminus(O_1\cup\dots\cup O_k)$ is bounded.
1. In this case every ideal vertex of $P$ is a point at which one of the horodiscs $O_1,\dots,O_k$ lies, and every side of $P$ is the intersection of $P$ with the line that bounds one of the given half-planes. If $P$ is bounded, all its vertices belong to $\mathbb{H}$.
:::

:::{prf:proof}
*Convex sets with finitely many extreme points.* Let $R\subseteq\overline{\mathbb{D}}$ be a compact convex set whose interior is not empty and that has only finitely many extreme points. We show that $R\cap\mathbb{D}=\kappa(P)$ for a convex polygon $P$ whose vertices are the points
$\kappa^{-1}(p)$, where $p$ runs over the extreme points of $R$ and $\kappa$ is the map of {prf:ref}`thm-klein-model`. By {prf:ref}`thm-krein-milman` the set $R$ is the closed convex hull of its extreme points. Let $c$ be an interior point of $R$. If $p$ and $p'$ were two extreme points on one ray from $c$, the one that is nearer to $c$ would be an interior point of $R$. So we can number
the extreme points $p_0,\dots,p_{n-1}$ anticlockwise, as they are seen from $c$. Since $c$ is an interior point of the convex hull, every open half-plane whose boundary contains $c$ contains some $p_i$. Hence $n\ge3$, and the angle at $c$ from $p_i$ to $p_{i+1}$, measured anticlockwise, lies between $0$ and $\pi$. So $c$ lies strictly on the left of the line $\Lambda$ directed
from $p_i$ to $p_{i+1}$.

Suppose that $p_j$ with $j\ne i,i+1$ does not lie strictly on the left of $\Lambda$. Then the segment from $c$ to $p_j$ meets $\Lambda$ at a point $q$ of $R$. By the numbering, the ray from $c$ through $p_j$ does not meet the segment from $p_i$ to $p_{i+1}$. So $q$ lies on $\Lambda$ outside this segment, and $p_i$ or
$p_{i+1}$ lies between $q$ and the other one of these two points. This contradicts the fact that $p_i$ and $p_{i+1}$ are extreme points. So the points $\kappa^{-1}(p_0),\dots,\kappa^{-1}(p_{n-1})$ are the vertices of a convex polygon $P$ ({prf:ref}`thm-klein-model`(3)). The
proof of {prf:ref}`thm-convex-polygon-sides` shows that $\kappa(P)=Q\cap\mathbb{D}$, where $Q$ is the convex hull of $p_0,\dots,p_{n-1}$. So $\kappa(P)=R\cap\mathbb{D}$.

(1) If $P$ is a convex polygon, take one horodisc at each ideal vertex ({prf:ref}`prop-convex-polygon-truncation`). Conversely, let $P=G_1\cap\dots\cap G_m$ with closed half-planes $G_j$, and let $O_1,\dots,O_k$ be horodiscs such that
$P\setminus(O_1\cup\dots\cup O_k)$ is bounded. By {prf:ref}`thm-klein-model`, $\kappa(G_j)=E_j\cap\mathbb{D}$ for a closed Euclidean half-plane $E_j$. Let $R=\overline{\mathbb{D}}\cap E_1\cap\dots\cap E_m$. This is a compact convex set with $R\cap\mathbb{D}=\kappa(P)$, and its interior is not empty.

The set of the points of $R$ on the unit circle is the intersection of the circle with finitely many half-planes, so it is a finite union of points and closed arcs. Suppose that it contains an arc with more than one point. Then $R$ contains the convex hull of this arc, and $P$ contains a half-plane $U$. The boundary of $U$ in $\overline{\mathbb{H}}$ contains an interval of real numbers. Let
$\xi$ be a number in the interior of this interval at which none of the horodiscs $O_1,\dots,O_k$ lies. The points $\xi+iy$ with small $y>0$ belong to $U$ and to none of these horodiscs. Since $d(\xi+iy,\xi+i)\to\infty$ for $y\to0$, the set $P\setminus(O_1\cup\dots\cup O_k)$ is not bounded, a contradiction. So $R$ has only finitely many points on the unit circle.

An extreme point of $R$ in $\mathbb{D}$ lies on the boundary lines of two of the half-planes $E_j$ that have different boundary lines, since otherwise it would be an interior point of $R$ or of a segment in $R$. So $R$ has only finitely many extreme points, and by the first step $P$ is a convex
polygon.

(2) Let $v$ be an ideal vertex of $P$, and let $S$ be a side that ends at $v$. If none of the horodiscs $O_1,\dots,O_k$ lies at $v$, then $v$ does not belong to their closures in $\overline{\mathbb{H}}$, and the points of $S$ near $v$ form an unbounded subset of $P\setminus(O_1\cup\dots\cup O_k)$. So one of them lies at $v$. Now let $S$ be any side of $P$. It is contained in the boundary of $P$, hence in the union of the lines that bound $G_1,\dots,G_m$. So one of these lines contains infinitely many points of $S$. It is the line that contains $S$ ({prf:ref}`thm-line-through-two-points`), and its intersection with $P$ is $S$ by {prf:ref}`thm-convex-polygon-sides`(2). If $P$ is bounded, the condition in (1) holds without any horodiscs, so $P$ has no
ideal vertices.
:::

% history

The disc in which the lines are chords is older than its name. In a memoir of 1868, which appeared in French translation in 1869, Beltrami found a metric of constant negative curvature on a ball of any dimension whose geodesics are given by linear equations between the coordinates
(p. 349 of {cite}`Beltrami1869`). The survey of Cannon, Floyd, Kenyon, and Parry treats this model together with four others, and obtains its lines from those of the half-space by two projections (Sections 7 and 9 of {cite}`CannonFloydKenyonParry1997`). In dimension $2$, the composition of the two projections that lead from the half-plane to the disc is the map of {prf:ref}`thm-klein-model` up to a quarter turn of the disc and a similarity $z\mapsto cz$ of the half-plane.

Polygons whose sides are arcs of circles with centre on the real axis, with vertices in the half-plane or on the axis, are the regions that Poincaré used in the memoir of 1882 to construct Fuchsian groups (Section IV of {cite}`Poincare1882`). The area of a polygon is obtained by cutting it into triangles, as in Voight's book
(Section 33.6.9 of {cite}`Voight2021`). For three positive angles whose sum is less than $\pi$, the existence of a triangle with these angles is in the survey of Cannon, Floyd, Kenyon, and Parry (Section 13, Fact 3 of {cite}`CannonFloydKenyonParry1997`).

% formalisation-note

The polygons of this page are formalised in Tau Ceti (the Tau Ceti contributors), in the folder
`TauCeti/Analysis/Complex/UpperHalfPlane/Polygon`. The definition is in `Convex.lean`, and the files in the folder `Convex` treat the sides, the
ideal vertices, the area, the homeomorphism onto a disc, and the triangles with given angles. The intersections of half-planes are in
`HalfPlaneIntersection.lean`. Instead of the Klein model, Lean uses the region above a parabola, which is related to it by a projective map.
