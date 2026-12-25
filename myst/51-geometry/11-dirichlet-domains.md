---
description: "Fuchsian groups and their Dirichlet domains: fundamental domains, faces and vertices, generators, compact quotients, and Siegel's theorem on groups of finite coarea."
---

(sec-dirichlet-domains)=
# Dirichlet domains of Fuchsian groups

The Dirichlet domain of a discrete group of isometries of the hyperbolic plane, with a centre $p$, consists of the points that are at least as near to $p$ as to every other
point of the orbit of $p$. Its images under the group cover the plane and overlap only along their boundaries. If the quotient of the plane by the group has finite area, the Dirichlet domain is a
convex polygon ({prf:ref}`thm-siegel-polygon`).

For example, let the group consist of the maps $z\mapsto(az+b)/(cz+d)$ with integers $a,b,c,d$ and $ad-bc=1$, and let $p=2i$. The Dirichlet domain is
$$
\{z\in\mathbb{H}:-\tfrac12\le\operatorname{Re}z\le\tfrac12,\ |z|\ge1\}.
$$
It has two vertices in $\mathbb{H}$ and one at infinity, and its area is $\pi/3$ ({prf:ref}`ex-modular-group-domain`).

This page contains:

- {prf:ref}`def-fuchsian-group`: Fuchsian groups;
- {prf:ref}`prop-fuchsian-groups-action`: they are the groups that act properly discontinuously, and their stabilisers are finite and cyclic;
- {prf:ref}`prop-fuchsian-trivial-stabiliser`: all but countably many points have a trivial stabiliser;
- {prf:ref}`def-dirichlet-domain`: Dirichlet domains;
- {prf:ref}`thm-dirichlet-domain-half-planes`: a Dirichlet domain is an intersection of half-planes, only finitely many of which matter in a bounded region;
- {prf:ref}`def-hyperbolic-fundamental-domain`: fundamental domains;
- {prf:ref}`thm-dirichlet-fundamental-domain`: a Dirichlet domain whose centre has a trivial stabiliser is a locally finite fundamental domain;
- {prf:ref}`prop-coarea`: all fundamental domains have the same area, the coarea of the group;
- {prf:ref}`def-dirichlet-faces`: the faces, the sides, and the vertices of a Dirichlet domain;
- {prf:ref}`prop-dirichlet-faces`: they form the boundary of the domain;
- {prf:ref}`thm-dirichlet-generators`: the elements that belong to the sides generate the group;
- {prf:ref}`prop-dirichlet-angle-sums`: the angles at the points of one orbit add up to $2\pi$ divided by the order of a stabiliser;
- {prf:ref}`thm-dirichlet-compact`: compact Dirichlet domains;
- {prf:ref}`thm-siegel-polygon`: the coarea is finite if and only if the Dirichlet domains are convex polygons;
- {prf:ref}`thm-dirichlet-ideal-vertices`: the ideal vertices are fixed points of parabolic elements;
- {prf:ref}`cor-cocompact-no-parabolic`: the quotient is compact if and only if the coarea is finite and there are no parabolic elements;
- {prf:ref}`ex-modular-group-domain`: the modular group.

Throughout, $\mathbb{H}$ is the upper half-plane with the hyperbolic distance $d$ and the hyperbolic area $\mu$ ({prf:ref}`def-hyperbolic-plane` and {prf:ref}`def-hyperbolic-area`), and
$B(z,r)=\{w\in\mathbb{H}:d(z,w)<r\}$. Points at infinity, the closure in $\overline{\mathbb{H}}$, and convex polygons are those of [](#sec-hyperbolic-polygons). The group $\operatorname{PSL}_2(\mathbb{R})$ has the
quotient topology of $\operatorname{SL}_2(\mathbb{R})$. It acts on $\mathbb{H}$ by Möbius transformations, and its elements are identified with the isometries of $\mathbb{H}$ that preserve the orientation
({prf:ref}`thm-isometry-group-hyperbolic-plane`). For a group $\Gamma$ that acts on $\mathbb{H}$ and $z\in\mathbb{H}$, the group $\Gamma_z=\{g\in\Gamma:gz=z\}$ is the stabiliser of $z$. Its order is $|\Gamma_z|$.

## Fuchsian groups

:::{prf:definition} Fuchsian groups
:label: def-fuchsian-group

A *Fuchsian group* is a discrete subgroup of $\operatorname{PSL}_2(\mathbb{R})$.
:::

An element of $\operatorname{PSL}_2(\mathbb{R})$ other than $1$ is elliptic, parabolic, or hyperbolic according to the two matrices that represent it ({prf:ref}`def-elliptic-parabolic-hyperbolic`). The elliptic
elements are those that have a fixed point in $\mathbb{H}$, and this fixed point is unique ({prf:ref}`thm-classification-half-plane-isometries`).

:::{prf:proposition} Fuchsian groups act properly discontinuously
:label: prop-fuchsian-groups-action

1. A subgroup $\Gamma$ of $\operatorname{PSL}_2(\mathbb{R})$ is a Fuchsian group if and only if it acts properly discontinuously on $\mathbb{H}$.
1. Let $\Gamma$ be a Fuchsian group. For all $z,w\in\mathbb{H}$ and $r>0$ there are only finitely many $g\in\Gamma$ with $d(z,gw)\le r$. The stabiliser of every point $z\in\mathbb{H}$ is a finite cyclic group. If its order is $m$, it consists of the rotations about $z$ by the
   multiples of $2\pi/m$.
:::

:::{prf:proof}
(1) The group $G=\operatorname{PSL}_2(\mathbb{R})$ is locally compact, and it acts transitively on $\mathbb{H}$. The stabiliser $K$ of $i$ is the image of $\operatorname{SO}(2)$, which is compact ({prf:ref}`prop-half-plane-transitivity`). The map $gK\mapsto gi$ from $G/K$ to $\mathbb{H}$ is a continuous
bijection that commutes with the action of $G$. Its inverse is continuous, because $x+iy$ is the image of $i$ under the class of the matrix $y^{-1/2}\begin{pmatrix}y&x\\0&1\end{pmatrix}$, which depends continuously on $x+iy$. So the statement is a case of {prf:ref}`thm-discrete-subgroups-homogeneous`.

(2) The closed ball $K$ with centre $z$ and radius $r$ is compact ({prf:ref}`prop-hyperbolic-topology`). If $d(z,gw)\le r$, then $g\{w\}$ meets $K$. This happens for only finitely many $g$. In particular $\Gamma_z$ is finite. An element $g$ of $\Gamma_z$ is a holomorphic map with the fixed point $z$, and $g\mapsto g'(z)$ is a
homomorphism from $\Gamma_z$ to the multiplicative group of the complex numbers. It is injective: by {prf:ref}`thm-classification-half-plane-isometries`(1) an element $g\ne1$ of $\Gamma_z$ is conjugate to $k_\varphi$ with $\sin\varphi\ne0$, and the derivative of the transformation given by $k_\varphi$ at its fixed point $i$ is
$(\cos\varphi-i\sin\varphi)^{-2}=e^{2i\varphi}\ne1$. The image is a finite group of complex numbers. If its order is $m$, all its elements are $m$-th roots of unity, so it is the group of all $m$-th roots of unity. An isometry $g$ that fixes $z$ and is holomorphic turns the directions at $z$ by the argument of $g'(z)$. So it is the rotation by this angle.
:::

:::{prf:proposition} Points with a trivial stabiliser
:label: prop-fuchsian-trivial-stabiliser

A Fuchsian group $\Gamma$ is countable, and the set of the points of $\mathbb{H}$ whose stabiliser in $\Gamma$ is not trivial is countable. In particular, there are points with a trivial stabiliser in every nonempty open subset of $\mathbb{H}$.
:::

:::{prf:proof}
The group $\Gamma$ is the union over $n\in\mathbb{N}$ of the finite sets $\{g\in\Gamma:d(i,gi)\le n\}$ ({prf:ref}`prop-fuchsian-groups-action`(2)). An element $g\ne1$ has at most one fixed point in $\mathbb{H}$ ({prf:ref}`thm-classification-half-plane-isometries`(1)). A nonempty open set is not countable.
:::

## Dirichlet domains

:::{prf:definition} Dirichlet domain
:label: def-dirichlet-domain

Let $\Gamma$ be a Fuchsian group and $p\in\mathbb{H}$. The *Dirichlet domain* of $\Gamma$ with the *centre* $p$ is the set
$$
D(p)=\{z\in\mathbb{H}:d(z,p)\le d(z,gp)\text{ for all }g\in\Gamma\}.
$$
:::

:::{prf:theorem} Dirichlet domains and half-planes
:label: thm-dirichlet-domain-half-planes

Let $\Gamma$ be a Fuchsian group and $p\in\mathbb{H}$. For $g\in\Gamma$ with $gp\ne p$ let $B_g$ be the perpendicular bisector of $p$ and $gp$, and let
$$
H_g=\{z\in\mathbb{H}:d(z,p)\le d(z,gp)\}
$$
be the closed half-plane that is bounded by $B_g$ and contains $p$.

1. The Dirichlet domain $D(p)$ is the intersection of the half-planes $H_g$. It is closed and convex, and $p$ is an interior point of $D(p)$.
1. If $K$ is a bounded subset of $\mathbb{H}$, then $K$ is contained in the interior of $H_g$ for all $g\in\Gamma$ with $gp\ne p$ except finitely many.
1. We have $gD(p)=D(gp)$ for every $g\in\Gamma$.
:::

:::{prf:proof}
The set $H_g$ is a closed half-plane with the boundary $B_g$ by {prf:ref}`thm-hyperbolic-reflections`(2), and half-planes are convex ({prf:ref}`thm-hyperbolic-half-planes`). The condition in the definition of $D(p)$ holds for all $z$ if $gp=p$. So $D(p)$ is the intersection of the sets $H_g$, and it is closed and convex.

(2) Let $R$ be a number with $d(z,p)\le R$ for all $z\in K$. If $z\in K$ is not an interior point of $H_g$, then $d(z,gp)\le d(z,p)\le R$, so $d(p,gp)\le2R$. This holds for only finitely many $g$ by {prf:ref}`prop-fuchsian-groups-action`(2).

By (2), applied to $K=B(p,1)$, the point $p$ is an interior point of $D(p)$, because it is an interior point of each of the finitely many remaining half-planes.

(3) A point $z$ belongs to $gD(p)$ if and only if $d(g^{-1}z,p)\le d(g^{-1}z,hp)$ for all $h\in\Gamma$. This means that $d(z,gp)\le d(z,ghp)=d(z,(ghg^{-1})gp)$ for all $h\in\Gamma$, that is, $z\in D(gp)$.
:::

:::{prf:definition} Fundamental domains
:label: def-hyperbolic-fundamental-domain

A *fundamental domain* of a Fuchsian group $\Gamma$ is a closed subset $F$ of $\mathbb{H}$ with the following properties:

1. the images $gF$ with $g\in\Gamma$ cover $\mathbb{H}$;
1. the interiors of $F$ and $gF$ are disjoint for every $g\in\Gamma$ with $g\ne1$;
1. the boundary of $F$ has the area $0$.

It is *locally finite* if every compact subset of $\mathbb{H}$ meets $gF$ for only finitely many $g\in\Gamma$.
:::

:::{prf:theorem} Dirichlet domains are fundamental domains
:label: thm-dirichlet-fundamental-domain

Let $\Gamma$ be a Fuchsian group and $p\in\mathbb{H}$.

1. The images $gD(p)$ with $g\in\Gamma$ cover $\mathbb{H}$, and every compact subset of $\mathbb{H}$ meets $gD(p)$ for only finitely many $g\in\Gamma$.
1. The interior of $D(p)$ is the set of the points $z\in\mathbb{H}$ with $d(z,p)<d(z,gp)$ for all $g\in\Gamma$ with $gp\ne p$. The boundary of $D(p)$ has the area $0$.
1. Let $g\in\Gamma$. If $gp=p$, then $gD(p)=D(p)$. If $gp\ne p$, the interiors of $D(p)$ and $gD(p)$ are disjoint.

In particular, if the stabiliser of $p$ is trivial, $D(p)$ is a locally finite fundamental domain of $\Gamma$. Every Fuchsian group has a locally finite fundamental domain.
:::

:::{prf:proof}
(1) Let $z\in\mathbb{H}$. By {prf:ref}`prop-fuchsian-groups-action`(2) there is $g\in\Gamma$ for which $d(z,gp)$ is as small as possible. Then $z\in D(gp)=gD(p)$ ({prf:ref}`thm-dirichlet-domain-half-planes`(3)). Let $K$ be a compact set, and let $d(z,p)\le R$ for all $z\in K$. If $z\in K\cap gD(p)$, then
$d(z,gp)\le d(z,p)\le R$, so $d(p,gp)\le2R$. This holds for only finitely many $g$.

(2) Let $z\in D(p)$. If $d(z,p)<d(z,gp)$ for all $g$ with $gp\ne p$, then $z$ is an interior point of all half-planes $H_g$. By {prf:ref}`thm-dirichlet-domain-half-planes`(2) all but finitely many of them contain $B(z,1)$, so $z$ is an interior point of $D(p)$. If $d(z,p)=d(z,gp)$ and $gp\ne p$, then $z$ lies on the line $B_g$, and
there are points outside $H_g$ in every neighbourhood of $z$. So $z$ is not an interior point. Hence the boundary of $D(p)$ is contained in the union of the lines $B_g$. There are countably many of them, and each has the area $0$.

(3) If $gp=p$, then $gD(p)=D(gp)=D(p)$. Let $gp\ne p$, and suppose that $z$ belongs to both interiors. By (2), $d(z,p)<d(z,gp)$. Since $gD(p)=D(gp)$ and $g^{-1}(gp)=p\ne gp$, (2) applied to the centre $gp$ gives $d(z,gp)<d(z,p)$, a contradiction.

The last two statements follow from (1), (2), (3), and {prf:ref}`prop-fuchsian-trivial-stabiliser`.
:::

:::{prf:proposition} Coarea
:label: prop-coarea

Let $\Gamma$ be a Fuchsian group.

1. All fundamental domains of $\Gamma$ have the same area. This number in $(0,\infty]$ is the *coarea* of $\Gamma$.
1. For every $p\in\mathbb{H}$ the area of $D(p)$ is the product of $|\Gamma_p|$ and the coarea of $\Gamma$.
1. If $\Delta$ is a subgroup of $\Gamma$ of index $n<\infty$, the coarea of $\Delta$ is the product of $n$ and the coarea of $\Gamma$.
:::

:::{prf:proof}
Let $F$ be a fundamental domain of $\Gamma$. Let $k$ be a natural number, and let $E\subseteq\mathbb{H}$ be a closed set such that almost every point of $\mathbb{H}$ belongs to $gE$ for exactly $k$ elements $g\in\Gamma$. We show that $\mu(E)=k\mu(F)$. Let $U$ be the interior of $F$. The sets $gU$ with $g\in\Gamma$ are
pairwise disjoint. Since $\Gamma$ is countable and the boundary of $F$ has the area $0$, their union contains almost every point of $\mathbb{H}$. The area is invariant ({prf:ref}`prop-hyperbolic-area-invariance`). So
$$
\begin{aligned}
\mu(E)&=\sum_{g\in\Gamma}\mu(E\cap gU)=\sum_{g\in\Gamma}\mu(g^{-1}E\cap U)\\
&=\int_U\bigl|\{g\in\Gamma:z\in g^{-1}E\}\bigr|\,d\mu(z)=k\mu(U)=k\mu(F).
\end{aligned}
$$

(1) If $E$ is a fundamental domain of $\Gamma$, almost every point belongs to $gE$ for exactly one $g\in\Gamma$, by the same argument as for $F$. So $k=1$. By {prf:ref}`thm-dirichlet-fundamental-domain` there is a fundamental domain, and its area is not $0$, since countably many images of it cover $\mathbb{H}$.

(2) Let $E=D(p)$. A point that lies on the boundary of none of the sets $gD(p)$ belongs to the interior of $gD(p)$ for at least one $g$, and $h\in\Gamma$ has the same property if and only if $hp=gp$ ({prf:ref}`thm-dirichlet-fundamental-domain`(3)), that is, $h\in g\Gamma_p$. So $k=|\Gamma_p|$.

(3) Let $E$ be a fundamental domain of $\Delta$, and let $\Gamma=g_1\Delta\cup\dots\cup g_n\Delta$ be the decomposition into cosets. For each $j$, almost every point $z$ belongs to $g_j\delta E$ for exactly one $\delta\in\Delta$, since almost every point $g_j^{-1}z$ belongs to $\delta E$ for exactly one $\delta$. So $k=n$.
:::

## Faces, sides, and vertices

:::{prf:definition} Faces, sides, and vertices of a Dirichlet domain
:label: def-dirichlet-faces

Let $\Gamma$ be a Fuchsian group, $p\in\mathbb{H}$, and $D=D(p)$. For $g\in\Gamma$ with $gp\ne p$ the *face* of $g$ is the set $F_g=D\cap gD$.
A face with more than one point is a *side* of $D$. A point of $\mathbb{H}$ that belongs to two different sides is a *vertex* of $D$.
:::

:::{prf:proposition} The boundary of a Dirichlet domain
:label: prop-dirichlet-faces

Let $\Gamma$ be a Fuchsian group, $p\in\mathbb{H}$, and $D=D(p)$.

1. We have $F_g=D\cap B_g$, where $B_g$ is the perpendicular bisector of $p$ and $gp$. This is a closed convex subset of a line. Moreover $g^{-1}F_g=F_{g^{-1}}$.
1. The boundary of $D$ is the union of the faces. A bounded set meets only finitely many of the sets $F_g$ with $g\in\Gamma$.
1. If $gp\ne hp$, then $F_g\cap F_h$ has at most one point.
1. Let $z$ be a point of the boundary of $D$. If $z$ is not a vertex, there is a neighbourhood of $z$ in which $D$ agrees with one closed half-plane whose boundary contains $z$. If $z$ is a vertex, there is a neighbourhood of $z$ in which $D$ agrees with the intersection of two closed half-planes that are bounded by two different lines through $z$.
1. If $D$ is a convex polygon, its sides and its vertices in $\mathbb{H}$ are the same as those of {prf:ref}`def-hyperbolic-convex-polygon`.
:::

:::{prf:proof}
(1) Let $z\in D$. Since $gD=D(gp)$, the point $z$ belongs to $gD$ if and only if $d(z,gp)$ is the smallest distance of $z$ from a point of $\Gamma p$. Since $d(z,p)$ is this smallest distance, this means that $d(z,gp)=d(z,p)$. So $F_g=D\cap B_g$. Moreover $g^{-1}(D\cap gD)=g^{-1}D\cap D$, and $g^{-1}p\ne p$.

(2) This follows from {prf:ref}`thm-dirichlet-fundamental-domain`(2) and {prf:ref}`thm-dirichlet-domain-half-planes`(2).

(3) The reflection in $B_g$ takes $p$ to $gp$ ({prf:ref}`thm-hyperbolic-reflections`(2)). So $B_g\ne B_h$ if $gp\ne hp$, and two different lines have at most one common point ({prf:ref}`thm-line-through-two-points`).

(4) By {prf:ref}`thm-dirichlet-domain-half-planes`(2) there is $r>0$ such that $D\cap B(z,r)$ is the intersection of $B(z,r)$ with finitely many of the half-planes $H_g$. We make $r$ smaller and omit those with $z\notin B_g$. By (2) the remaining family is not empty. It bounds a sector at $z$, whose interior is not empty, since $z$ belongs to the closure of the interior of the convex set $D$. If all
lines in the family are the same line $B_g$, the sector is a half-disc. Since the points of $B_g\cap B(z,r)$ belong to $D$, the set $F_g$ is a side. If $z$ belonged to another side $F_h$, then $B_h$ would be one of the lines through $z$. So $z$ is not a vertex. If there are at least two different lines in the family, the sector is bounded by two rays from $z$ on two
different lines $B_g$ and $B_h$, and it is the intersection of the disc with $H_g\cap H_h$. The points of the two rays in $B(z,r)$ belong to $D$, so $F_g$ and $F_h$ are sides, and $z$ is a vertex.

(5) Let $D$ be a convex polygon with the sides $S_i$ on the lines $L_i$. Its boundary is the union of the $S_i$ ({prf:ref}`thm-convex-polygon-sides`(2)). A side $F_g$ contains infinitely many points, so it has two points in common with some $S_i$. Hence $B_g=L_i$ and $F_g=D\cap L_i=S_i$. Conversely, a segment in $S_i$ with more than one point is covered by finitely many faces by (2). So
one of them has more than one point in common with $S_i$, and it is equal to $S_i$ by the same argument. By {prf:ref}`thm-convex-polygon-sides`(3) the points of $\mathbb{H}$ on two different sides are the vertices of the polygon in $\mathbb{H}$.
:::

If $z$ is a point of $D(p)$, the *angle* of $D(p)$ at $z$ is $2\pi$ if $z$ is an interior point, and $\pi$ if $z$ belongs to the boundary and is not a vertex. If $z$ is a vertex, it is the angle at $z$ between two points different from $z$ on the two sides that contain $z$. This number lies between $0$ and $\pi$. By
{prf:ref}`prop-dirichlet-faces`(4), $D(p)$ agrees near $z$ with a sector that has this angle.

:::{prf:theorem} Generators from the sides
:label: thm-dirichlet-generators

Let $\Gamma$ be a Fuchsian group, and let $p\in\mathbb{H}$ be a point with a trivial stabiliser. Then $\Gamma$ is generated by the elements $g\in\Gamma$ for which $F_g=D(p)\cap gD(p)$ is a side of $D(p)$.
:::

:::{prf:proof}
Let $D=D(p)$, and let $\Delta$ be the subgroup generated by these elements. Let
$$
A=\bigcup_{g\in\Delta}gD\qquad\text{and}\qquad B=\bigcup_{g\in\Gamma\setminus\Delta}gD.
$$
Then $A\cup B=\mathbb{H}$, and both sets are closed, because every compact set meets only finitely many of the closed sets $gD$ ({prf:ref}`thm-dirichlet-fundamental-domain`(1)). Let $z\in A\cap B$. There are $g\in\Delta$ and $h\in\Gamma\setminus\Delta$ with $z\in gD\cap hD$. So $g^{-1}z\in F_{g^{-1}h}$. Since $g^{-1}h\notin\Delta$, this
face is not a side, so $g^{-1}z$ is its only point. Hence $A\cap B$ is contained in the set $E$ of all points $gw$ with $g\in\Gamma$ such that $\{w\}$ is a face of $D$. The set $E$ is countable, because $\Gamma$ is countable.

The set $\mathbb{H}\setminus E$ is connected: for two of its points there are uncountably many polygonal paths in $\mathbb{H}$ that consist of two Euclidean segments, join the two points, and have no other common points, and at most countably many of them meet $E$. The sets $A\setminus E$ and $B\setminus E$ are closed in $\mathbb{H}\setminus E$, disjoint, and cover it. The first one is not
empty, since the interior of $D$ is not countable. So $B\setminus E$ is empty. If there were an element $h\in\Gamma\setminus\Delta$, then $hD\subseteq B\subseteq E$ would be countable, a contradiction. So $\Delta=\Gamma$.
:::

:::{prf:proposition} Angles at the points of an orbit
:label: prop-dirichlet-angle-sums

Let $\Gamma$ be a Fuchsian group, $p,v\in\mathbb{H}$, and $D=D(p)$. The orbit $\Gamma v$ meets $D$ in finitely many points $v_1,\dots,v_k$. Let $\omega_j$ be the angle of $D$ at $v_j$. Then
$$
\omega_1+\dots+\omega_k=\frac{2\pi\,|\Gamma_p|}{|\Gamma_v|}.
$$
If one of the points $v_1,\dots,v_k$ is a vertex of $D$, then none of them is an interior point of $D$, and $k\,|\Gamma_v|\ge3\,|\Gamma_p|$.
:::

:::{prf:proof}
Let $m=|\Gamma_v|$ and $q=|\Gamma_p|$. By {prf:ref}`thm-dirichlet-fundamental-domain`(1) the set $M=\{g\in\Gamma:v\in gD\}$ is finite. It consists of the $g$ with $g^{-1}v\in\{v_1,\dots,v_k\}$, and for each $j$ there are $m$ elements $g$ with $g^{-1}v=v_j$. So $k$ is finite, and $M$ has $km$ elements. If $g\in M$ and $g^{-1}v=v_j$, the set $gD$ agrees near $v$ with a sector
at $v$ that has the angle $\omega_j$. For $g,h\in M$ the sets $gD$ and $hD$ are equal if $h\in g\Gamma_p$, and otherwise their interiors are disjoint ({prf:ref}`thm-dirichlet-fundamental-domain`(3)). So there are $km/q$ different sets among them. By {prf:ref}`thm-dirichlet-fundamental-domain`(1) they cover a neighbourhood of $v$. Hence the sum of their angles is $2\pi$, and
$$
2\pi q=\sum_{g\in M}(\text{angle of }gD\text{ at }v)=m(\omega_1+\dots+\omega_k).
$$
If some $v_j$ is a vertex, there is a sector with an angle less than $\pi$ among the $km/q$ different sectors. So there are at least two of them, and none has the angle $2\pi$. All angles are at most $\pi$, and one of them is less than $\pi$. Since the sum is $2\pi$, there are at least three sectors.
:::

## Compact quotients and finite coarea

:::{prf:theorem} Compact Dirichlet domains
:label: thm-dirichlet-compact

Let $\Gamma$ be a Fuchsian group and $p\in\mathbb{H}$. The quotient space $\Gamma\backslash\mathbb{H}$ is compact if and only if the Dirichlet domain $D(p)$ is compact. In this case $D(p)$ is a convex polygon, and all its vertices belong to $\mathbb{H}$.
:::

:::{prf:proof}
The image of $D(p)$ in $\Gamma\backslash\mathbb{H}$ is the whole space. So $\Gamma\backslash\mathbb{H}$ is compact if $D(p)$ is compact. Conversely, let $\delta(z)=\min_{g\in\Gamma}d(z,gp)$. This function on $\mathbb{H}$ is continuous, since $|\delta(z)-\delta(w)|\le d(z,w)$, and it is constant on the orbits of $\Gamma$. So it is given by a continuous
function on $\Gamma\backslash\mathbb{H}$. If this space is compact, there is $R$ with $\delta(z)<R$ for all $z\in\mathbb{H}$. For $z\in D(p)$ we have $d(z,p)=\delta(z)<R$. So $D(p)$ is closed and bounded, hence compact ({prf:ref}`prop-hyperbolic-topology`).

In this case let $K$ be the closed ball with centre $p$ and radius $R$. By {prf:ref}`thm-dirichlet-domain-half-planes`(2) there is a finite intersection $D'$ of half-planes $H_g$ with $D(p)\subseteq D'$ and $D'\cap K=D(p)\cap K=D(p)$. The set $D'$ is convex. If it contained a point $z\notin K$, it would contain the segment from $p$ to $z$ and
hence a point of distance $R$ from $p$. This point would belong to $D'\cap K=D(p)$, a contradiction. So $D(p)=D'$. By {prf:ref}`thm-half-plane-intersections` this set is a convex polygon without ideal vertices.
:::

:::{prf:theorem} Siegel's theorem on groups of finite coarea
:label: thm-siegel-polygon

Let $\Gamma$ be a Fuchsian group and $p\in\mathbb{H}$. The coarea of $\Gamma$ is finite if and only if the Dirichlet domain $D(p)$ is a convex polygon.
:::

:::{prf:proof}
Let $D=D(p)$. By {prf:ref}`prop-coarea`(2) the coarea is finite if and only if $\mu(D)<\infty$. If $D$ is a convex polygon, its area is finite ({prf:ref}`cor-ideal-polygons`). Now suppose that $\mu(D)<\infty$.

*An estimate.* Let $W$ be a finite set of vertices of $D$, let $N$ be a finite set of points at infinity in the closure of $D$ in $\overline{\mathbb{H}}$, and let $\omega_w$ be the angle of $D$ at $w$. We show that
$$
\pi|N|+\sum_{w\in W}(\pi-\omega_w)\le2\pi+\mu(D).
$$
This is true if $W=\varnothing$ and $|N|\le2$. Otherwise choose for each $w\in W$ two points of $D$ different from $w$ on the two sides that contain $w$, and let $M$ be the finite set that consists of $W$, $N$, and these points. Let $\kappa$ be the map of {prf:ref}`thm-klein-model`, and let $R$ be the Euclidean convex hull of $\kappa(M)$. The interior of $R$ is
not empty, since $\kappa(M)$ contains three points that do not lie on one line. The extreme points of $R$ belong to $\kappa(M)$. So the first step of the proof of {prf:ref}`thm-half-plane-intersections` gives a convex polygon $P$ with $\kappa(P)=R\cap\mathbb{D}$, whose vertices correspond to the extreme points of $R$. The closure $C$ of $\kappa(D)$ is convex
and contains $\kappa(M)$. So $R\subseteq C$, and $P\subseteq D$, because $D$ is closed in $\mathbb{H}$.

The points of $N$ are ideal vertices of $P$, since the points of the unit circle in $R$ are extreme points of $R$. Let $w\in W$. Near $w$ the set $D$ agrees with a sector whose angle is less than $\pi$ ({prf:ref}`prop-dirichlet-faces`(4)). So $\kappa(w)$ is an extreme point of $C$, hence of $R$, and $w$ is a vertex of $P$. Since $P\subseteq D$, and $P$
contains points of both sides of $D$ that contain $w$, the angle of $P$ at $w$ is $\omega_w$. Let $\alpha_1,\dots,\alpha_n$ be the angles of $P$. By {prf:ref}`thm-gauss-bonnet-polygons`
$$
\sum_{j=1}^n(\pi-\alpha_j)=2\pi+\mu(P)\le2\pi+\mu(D).
$$
All terms on the left are positive, and those that belong to the points of $N$ and $W$ are $\pi$ and $\pi-\omega_w$. This proves the estimate.

*Finitely many ideal points and vertices.* By the estimate, the closure of $D$ in $\overline{\mathbb{H}}$ contains at most $2+\mu(D)/\pi$ points at infinity. Let $v$ be a vertex of $D$, let $v_1,\dots,v_k$ be the points of $\Gamma v\cap D$, and let $\omega_j$ be the angle of $D$ at $v_j$. By {prf:ref}`prop-dirichlet-angle-sums`
$$
\sum_{j=1}^k(\pi-\omega_j)=k\pi-\frac{2\pi|\Gamma_p|}{|\Gamma_v|}\ge k\pi-\frac{2k\pi}3=\frac{k\pi}3.
$$
The points $v_j$ that are not vertices contribute $0$ to the sum on the left. So the sum of the numbers $\pi-\omega_w$ over the vertices $w$ of $D$ in the orbit $\Gamma v$ is at least $\pi/3$ times the number of these vertices. If $D$ had more than $6+3\mu(D)/\pi$ vertices, there would be a finite set $W$ of vertices with more elements than that which contains with each vertex all vertices in the same orbit. This contradicts the estimate for $W$ and $N=\varnothing$.

*Conclusion.* The set $C$ is compact and convex, it contains an open set, and $C\cap\mathbb{D}=\kappa(D)$. An extreme point of $C$ in $\mathbb{D}$ is $\kappa(w)$ for a point $w$ of the boundary of $D$. By {prf:ref}`prop-dirichlet-faces`(4) the point $w$ is a vertex, since otherwise it would be an interior point of a segment in $D$. So $C$ has only
finitely many extreme points. By the first step of the proof of {prf:ref}`thm-half-plane-intersections`, $D$ is a convex polygon.
:::

:::{prf:theorem} Ideal vertices
:label: thm-dirichlet-ideal-vertices

Let $\Gamma$ be a Fuchsian group of finite coarea, and let $v$ be an ideal vertex of the convex polygon $D(p)$. The elements of $\Gamma$ that fix $v$ form an infinite cyclic group, and all of them except $1$ are parabolic.
:::

:::{prf:proof}
By {prf:ref}`prop-hyperbolic-ideal-points`(3) we may replace $\Gamma$ by a conjugate group and assume that $v=\infty$. Let $\Gamma_\infty$ be the group of the elements that fix $\infty$. They have the form $z\mapsto\lambda z+b$ with $\lambda>0$ and $b\in\mathbb{R}$.

*There is an element $h\ne1$ in $\Gamma_\infty$.* Let $D_0=D(p)$. The two sides of $D_0$ that end at $\infty$ lie on two lines $\{\operatorname{Re}z=a_0\}$ and $\{\operatorname{Re}z=a_1\}$ with $a_0<a_1$, and $a_0\le\operatorname{Re}z\le a_1$ for all $z\in D_0$. The side on the second line is the face $D_0\cap gD_0$ of some $g\in\Gamma$ ({prf:ref}`prop-dirichlet-faces`(5)). Then
$D_1=gD_0=D(gp)$ is also a convex polygon. The face is a side of it, so $\infty$ is an ideal vertex of $D_1$ ({prf:ref}`thm-convex-polygon-sides`(4)). Since the interiors of $D_0$ and $D_1$ are disjoint, $D_1$ lies in $\{\operatorname{Re}z\ge a_1\}$, and there is $a_2>a_1$ such that $\{\operatorname{Re}z=a_2\}$ contains the other side of $D_1$ that ends at $\infty$. In this way we get numbers $a_0<a_1<a_2<\cdots$ and
polygons $D_n=g_nD_0$ with $g_n\in\Gamma$ such that $\infty$ is an ideal vertex of $D_n$ and $D_n\subseteq\{a_n\le\operatorname{Re}z\le a_{n+1}\}$. The point $g_n^{-1}\infty$ is an ideal vertex of $D_0$. Since $D_0$ has only finitely many vertices, there are $j<n$ with $g_j^{-1}\infty=g_n^{-1}\infty$. So $h=g_ng_j^{-1}$ fixes $\infty$, and $h\ne1$, because $D_n\ne D_j$.

*All elements of $\Gamma_\infty$ are translations.* Let $h\in\Gamma_\infty$ with $h(z)=\lambda z+b$. Let $z=x+iy$ be a point of $D_0$ with large $y$ and $w\in\mathbb{H}$. {prf:ref}`prop-hyperbolic-distance-formulas` gives
$$
\frac{2\cosh d(z,w)}y=\frac2y+\frac{|z-w|^2}{y^2\operatorname{Im}w}\longrightarrow\frac1{\operatorname{Im}w}\qquad(y\to\infty),
$$
where $x$ is fixed. Since $z\in D(p)$, we have $d(z,p)\le d(z,hp)$ and $d(z,p)\le d(z,h^{-1}p)$. In the limit this gives $\operatorname{Im}(hp)\le\operatorname{Im}p$ and $\operatorname{Im}(h^{-1}p)\le\operatorname{Im}p$, that is, $\lambda\le1$ and $\lambda^{-1}\le1$. So $\lambda=1$.

Hence $\Gamma_\infty$ consists of the maps $z\mapsto z+b$ with $b$ in a subgroup $\Lambda$ of $\mathbb{R}$. This subgroup is discrete, since $\Gamma$ is discrete, and it is not $0$ by the first step. So $\Lambda=b_0\mathbb{Z}$ for some $b_0>0$, and the maps $z\mapsto z+b$ with $b\ne0$ are parabolic.
:::

:::{prf:corollary} Compact quotients and parabolic elements
:label: cor-cocompact-no-parabolic

Let $\Gamma$ be a Fuchsian group. The quotient space $\Gamma\backslash\mathbb{H}$ is compact if and only if the coarea of $\Gamma$ is finite and $\Gamma$ contains no parabolic elements.
:::

:::{prf:proof}
Let $D=D(p)$ for some $p\in\mathbb{H}$. If the coarea is finite, $D$ is a convex polygon ({prf:ref}`thm-siegel-polygon`). If $\Gamma$ contains no parabolic elements, all vertices of $D$ belong to $\mathbb{H}$ ({prf:ref}`thm-dirichlet-ideal-vertices`). So $D$ is compact ({prf:ref}`prop-convex-polygon-truncation`), and $\Gamma\backslash\mathbb{H}$ is compact.

Conversely, let $\Gamma\backslash\mathbb{H}$ be compact. Then $D$ is compact by {prf:ref}`thm-dirichlet-compact`, and the coarea is finite, since it is at most $\mu(D)$. There are only finitely many $g\in\Gamma$ with $d(z,gz)\le1$ for some $z\in D$, because $d(p,gp)\le1+2\max_{z\in D}d(p,z)$ for such $g$ ({prf:ref}`prop-fuchsian-groups-action`(2)). If $g$ has no fixed point in $\mathbb{H}$, the continuous function
$z\mapsto d(z,gz)$ has a positive minimum on the compact set $D$. So there is $\varepsilon>0$ with $d(z,gz)\ge\varepsilon$ for all $z\in D$ and all $g\in\Gamma$ without fixed points in $\mathbb{H}$. This holds for all $z\in\mathbb{H}$: if $z=hw$ with $h\in\Gamma$ and $w\in D$, then $d(z,gz)=d(w,h^{-1}ghw)$, and $h^{-1}gh$ has no fixed points either. But a parabolic isometry is conjugate to
$z\mapsto z+1$ or $z\mapsto z-1$ ({prf:ref}`thm-classification-half-plane-isometries`(2)), and $d(iy,iy\pm1)\to0$ as $y\to\infty$. So $\Gamma$ contains no parabolic elements.
:::

:::{prf:example} The modular group
:label: ex-modular-group-domain

Let $\Gamma=\operatorname{PSL}_2(\mathbb{Z})$ be the *modular group*, the image of $\operatorname{SL}_2(\mathbb{Z})$ in $\operatorname{PSL}_2(\mathbb{R})$, and let $p=ti$ with $t>1$. The stabiliser of $p$ in $\Gamma$ is trivial, and
$$
D(p)=\{z\in\mathbb{H}:|\operatorname{Re}z|\le\tfrac12,\ |z|\ge1\}.
$$
Indeed, let $E$ be the set on the right. The maps $z\mapsto z\pm1$ and $z\mapsto-1/z$ belong to $\Gamma$, and they take $p$ to $p\pm1$ and to $i/t$. The points that are at least as near to $p$ as to $p\pm1$ are given by $\pm\operatorname{Re}z\le\tfrac12$. The reflection $z\mapsto1/\bar z$ exchanges $p$ and $i/t$. So the points that are at least as near
to $p$ as to $i/t$ are given by $|z|\ge1$. Hence $D(p)\subseteq E$.

Let $z$ be an interior point of $E$, and let $g\in\Gamma$ be given by a matrix with the rows $(a,b)$ and $(c,d)$ and $g\ne1$. We show that $gz\notin E$. If $c=0$, then $gz=z+k$ with an integer $k\ne0$, and $|\operatorname{Re}gz|>\tfrac12$. If $c\ne0$, let $u\in E$. Then
$$
|cu+d|^2=c^2|u|^2+2cd\operatorname{Re}u+d^2\ge c^2-|cd|+d^2\ge1,
$$
and the first inequality is strict for $u=z$. So $\operatorname{Im}gz=\operatorname{Im}z/|cz+d|^2<\operatorname{Im}z$. The inverse of $g$ has the lower left entry $-c\ne0$. If $u=gz$ belonged to $E$, the same estimate for $g^{-1}$ and $u$ would give $\operatorname{Im}z=\operatorname{Im}g^{-1}u\le\operatorname{Im}u=\operatorname{Im}gz$, a contradiction.

In particular the stabiliser of $p$ is trivial. Every interior point $z$ of $E$ belongs to $gD(p)$ for some $g\in\Gamma$, and $g^{-1}z\in D(p)\subseteq E$ implies that $g=1$. So $D(p)$ contains the interior of $E$, and $D(p)=E$.

The set $D(p)$ is the convex polygon with the vertices $e^{2\pi i/3}$, $e^{\pi i/3}$, and $\infty$. Its angles are $\pi/3$, $\pi/3$, and $0$. So the coarea of the modular group is $\pi/3$. By {prf:ref}`prop-coarea`(3) a subgroup of index $n$ has the coarea $n\pi/3$.
:::

% history

Poincaré introduced Fuchsian groups in a note of February 1881, as the discontinuous groups of linear fractional substitutions that preserve a circle {cite:p}`Poincare1881a`, and he treated them at length in the memoir of 1882. A group of real linear fractional substitutions is called discontinuous there if it contains no infinitely small substitutions, and the name *Fuchsian group* is given to the discontinuous ones (Section III of {cite}`Poincare1882`). The plane is divided there into regions that the group permutes, and the group is studied through the
polygon that bounds one of them.

The domains of this page are defined by the distance from the points of an orbit. They are also called Voronoi domains (Remark 37.4.22 of {cite}`Voight2021`). The page follows the lecture notes of Katok, who proves that these regions are fundamental regions, that they are locally finite, and that the elements that take one side to another generate the group (Theorems 10.3, 11.2, and 11.8 of {cite}`Katok2010`). The sum of the
angles over a cycle of vertices is there as well (Theorem 11.7 of {cite}`Katok2010`). Voight's book treats Dirichlet domains for discrete groups of isometries of more general metric spaces, and shows that the hypothesis on the stabiliser of the centre is a mild one (Sections 37.4 and 37.5 of {cite}`Voight2021`).

Both books name Siegel as the author of the theorem that a Dirichlet domain of finite area has finitely many sides (Theorem 13.1 of {cite}`Katok2010`) (Theorem 37.7.2 of {cite}`Voight2021`). The proof given here is a variant of the one in Katok's notes, which cuts the domain into triangles with a vertex at the centre. The description of the ideal vertices and the criterion for a compact quotient are also from these notes
(Theorem 14.6 and Corollary 14.8 of {cite}`Katok2010`).

% formalisation-note

Dirichlet domains are formalised in Tau Ceti (the Tau Ceti contributors) in three steps: for a group that acts on a metric space, in the folder
`TauCeti/MeasureTheory/Group/DirichletDomain`; for groups of isometries of the hyperbolic plane, in the folder
`UpperHalfPlane/DirichletDomain` of `TauCeti/Analysis/Complex`; and for Fuchsian groups, in the folder `Fuchsian` next to it, where Siegel's theorem is in the file
`DirichletDomain/Cofinite.lean`. Mathlib treats fundamental domains with respect to a measure, and the area of a quotient, in the file
`FundamentalDomain.lean` of the folder `Mathlib/MeasureTheory/Group` (Yury Kudryashov, Alex Kontorovich, and Heather Macbeth), and the fundamental domain of the modular group in
`Mathlib/NumberTheory/Modular.lean` (Alex Kontorovich, Heather Macbeth, and Marc Masdeu).
