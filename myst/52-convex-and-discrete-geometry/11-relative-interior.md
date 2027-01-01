(sec-relative-interior)=
# Relative interior of a convex set

The relative interior of a convex set is its interior in the smallest affine subspace that contains it. For example, a segment in the plane has no interior points, but its relative interior consists of all its points except the two end points. In a space of finite dimension every nonempty convex set has a nonempty relative interior, and the set and its relative interior have the same closure. So many theorems on convex sets with interior points have versions for all nonempty convex sets of finite dimension.

For example, let $T$ be a triangle in the space $\mathbb{R}^3$. Every ball about a point of $T$ contains points outside the plane of $T$, so the interior of $T$ is empty. The relative interior of $T$ is the triangle without its three sides, the set of the points of the plane that have three positive barycentric coordinates.

This page contains

* the definition of the relative interior and of the relative boundary ({prf:ref}`def-relative-interior`), with their basic properties ({prf:ref}`prop-properties-of-the-relative-interior`) and the extension of segments beyond a relatively interior point ({prf:ref}`prop-extension-beyond-relative-interior-points`);
* the theorem that a segment from a relatively interior point to a point of the closure consists of relatively interior points, except perhaps for its end ({prf:ref}`thm-segments-into-the-relative-interior`);
* the theorem that nonempty convex sets of finite dimension have relatively interior points ({prf:ref}`thm-existence-of-relative-interior-points`), with its consequences for closures ({prf:ref}`cor-relative-interior-and-closure`) and a characterisation of the relatively interior points ({prf:ref}`cor-characterisation-of-relative-interior-points`);
* the relative interior of an intersection ({prf:ref}`thm-relative-interior-of-an-intersection`), and of images under affine maps and of sums ({prf:ref}`thm-relative-interior-of-an-affine-image`);
* convex subsets that meet the relative interior or avoid it ({prf:ref}`prop-convex-subsets-and-relative-interior`), the relative interior of a polyhedron ({prf:ref}`prop-relative-interior-of-a-polyhedron`), and the relative boundary of a compact convex set ({prf:ref}`prop-relative-boundary-of-a-compact-convex-set`);
* examples, among them a closed convex set without relatively interior points in a space of infinite dimension ({prf:ref}`ex-relative-interiors`).

Convex sets are defined on [](#sec-convex-sets), and affine spans on [](#sec-affine-spaces). For points $x$ and $y$ of a real vector space, $[x,y]=\{(1-t)x+ty:0\leq t\leq1\}$ is the segment between them.

(sec-relative-interior-definition)=
## Definition and basic properties

:::{prf:definition} Relative interior and relative boundary
:label: def-relative-interior

Let $E$ be a real topological vector space, let $C$ be a subset of $E$, and let the affine span $\operatorname{aff}(C)$ carry the subspace topology. The *relative interior* $\operatorname{ri}(C)$ of $C$ is the interior of $C$ in $\operatorname{aff}(C)$, and its points are the *relatively interior points* of $C$. The *relative boundary* $\operatorname{rbd}(C)$ of $C$ is the frontier of $C$ in $\operatorname{aff}(C)$. The set $C$ is *relatively open* if $\operatorname{ri}(C)=C$.
:::

So a point $x$ belongs to $\operatorname{ri}(C)$ if and only if $x\in\operatorname{aff}(C)$ and there is a neighbourhood $U$ of $x$ in $E$ with $U\cap\operatorname{aff}(C)\subseteq C$. The closure of $C$ in $\operatorname{aff}(C)$ is $\overline{C}\cap\operatorname{aff}(C)$, and therefore
$$
\operatorname{rbd}(C)=(\overline{C}\cap\operatorname{aff}(C))\setminus\operatorname{ri}(C).
$$
The relative interior is also called the intrinsic interior. The empty set, every set with one point, and every affine subspace are relatively open.

:::{prf:proposition} Properties of the relative interior
:label: prop-properties-of-the-relative-interior

Let $E$ and $F$ be real topological vector spaces, let $C$ and $D$ be subsets of $E$, and let $C'$ be a subset of $F$.

1. If $A$ is an affine subspace of $E$, and $U$ is a nonempty subset of $A$ that is open in $A$, then $\operatorname{aff}(U)=A$.
2. We have $\operatorname{int}(C)\subseteq\operatorname{ri}(C)\subseteq C$. If $\operatorname{int}(C)$ is not empty, then $\operatorname{aff}(C)=E$ and $\operatorname{ri}(C)=\operatorname{int}(C)$.
3. If $C\subseteq D$ and $\operatorname{aff}(C)=\operatorname{aff}(D)$, then $\operatorname{ri}(C)\subseteq\operatorname{ri}(D)$.
4. We have $\operatorname{ri}(C\times C')=\operatorname{ri}(C)\times\operatorname{ri}(C')$ in $E\times F$.
5. If $f\colon E\to F$ is an affine map that is a homeomorphism, then $\operatorname{ri}(f(C))=f(\operatorname{ri}(C))$ and $\operatorname{rbd}(f(C))=f(\operatorname{rbd}(C))$.
6. If $E$ is a normed space of finite dimension, then $\operatorname{aff}(C)$ and $\operatorname{rbd}(C)$ are closed in $E$, $\overline{C}\subseteq\operatorname{aff}(C)=\operatorname{aff}(\overline{C})$, and $\operatorname{rbd}(C)=\overline{C}\setminus\operatorname{ri}(C)$.
:::

:::{prf:proof}
(1) Let $x\in U$, and let $v$ belong to the direction of $A$. The map $t\mapsto x+tv$ from $\mathbb{R}$ to $A$ is continuous, so there is $t>0$ with $x+tv\in U$. Then $v=t^{-1}((x+tv)-x)$ belongs to the direction of $\operatorname{aff}(U)$. So $\operatorname{aff}(U)$ and $A$ have the same direction and the common point $x$, and they are equal by {prf:ref}`prop-affine-subspaces-and-directions` (2).

(2) An open subset of $E$ that is contained in $C$ is an open subset of $\operatorname{aff}(C)$. This proves the inclusions. If $\operatorname{int}(C)$ is not empty, then $E=\operatorname{aff}(\operatorname{int}(C))\subseteq\operatorname{aff}(C)$ by (1), and $\operatorname{ri}(C)$ is the interior of $C$ in $E$.

(3) Both relative interiors are formed in the same space $\operatorname{aff}(C)$.

(4) If $C$ or $C'$ is empty, both sides are empty. Otherwise let $c\in C$ and $c'\in C'$. The product $\operatorname{aff}(C)\times\operatorname{aff}(C')$ is an affine subspace that contains $C\times C'$. The direction of $\operatorname{aff}(C\times C')$ contains the vectors $(x-c,0)$ with $x\in C$ and $(0,x'-c')$ with $x'\in C'$, which generate the direction of $\operatorname{aff}(C)\times\operatorname{aff}(C')$ by {prf:ref}`prop-affine-span` (1). So the two affine subspaces are equal. The interior of $C\times C'$ in a product of two spaces is the product of the interiors by {prf:ref}`prop-product-topology` (2).

(5) We have $f(\operatorname{aff}(C))=\operatorname{aff}(f(C))$ by {prf:ref}`prop-images-of-affine-subspaces` (2). So $f$ restricts to a homeomorphism from $\operatorname{aff}(C)$ onto $\operatorname{aff}(f(C))$ that maps $C$ onto $f(C)$.

(6) The direction of $\operatorname{aff}(C)$ is closed by {prf:ref}`thm-finite-dimensional-norms`, and $\operatorname{aff}(C)$ is empty or a translate of it. So $\operatorname{aff}(C)$ is closed. It contains $\overline{C}$, and hence $\operatorname{aff}(\overline{C})=\operatorname{aff}(C)$. The set $\operatorname{rbd}(C)$ is closed in $\operatorname{aff}(C)$, and so it is closed in $E$. The last equation is the formula for $\operatorname{rbd}(C)$ after {prf:ref}`def-relative-interior`.
:::

The relative interior is not monotone. A side of a square is contained in the square, but no point of the side is a relatively interior point of the square.

:::{prf:proposition} Extension beyond a relatively interior point
:label: prop-extension-beyond-relative-interior-points

Let $E$ be a real topological vector space, let $C\subseteq E$, and let $x\in\operatorname{ri}(C)$.

1. For every $y\in\operatorname{aff}(C)$ there is $\varepsilon>0$ such that $x+s(x-y)\in C$ for all real numbers $s$ with $|s|\leq\varepsilon$.
2. Let $g\colon E\to\mathbb{R}$ be an affine map with $g(c)\geq0$ for all $c\in C$. If $g(x)=0$, then $g(c)=0$ for all $c\in C$.
:::

:::{prf:proof}
(1) The points $x+s(x-y)$ belong to $\operatorname{aff}(C)$, and the map $s\mapsto x+s(x-y)$ from $\mathbb{R}$ to $\operatorname{aff}(C)$ is continuous. So the set of all $s$ with $x+s(x-y)\in C$ is a neighbourhood of $0$ in $\mathbb{R}$, because $C$ is a neighbourhood of $x$ in $\operatorname{aff}(C)$.

(2) Let $c\in C$. By (1) there is $\varepsilon>0$ with $x+\varepsilon(x-c)\in C$. Since $g$ is affine and $g(x)=0$, we have $0\leq g(x+\varepsilon(x-c))=-\varepsilon g(c)$. So $g(c)\leq0$, and $g(c)=0$.
:::

By item (2) an affine function that attains its minimum on $C$ at a relatively interior point is constant on $C$.

(sec-relative-interior-existence)=
## Segments and the existence of relatively interior points

:::{prf:theorem} Segments into the relative interior
:label: thm-segments-into-the-relative-interior

Let $E$ be a real topological vector space, and let $C\subseteq E$ be a convex set. Let $x\in\operatorname{ri}(C)$ and $y\in\overline{C}\cap\operatorname{aff}(C)$. Then $(1-t)x+ty\in\operatorname{ri}(C)$ for all real numbers $t$ with $0\leq t<1$. In particular $\operatorname{ri}(C)$ is convex.
:::

:::{prf:proof}
Let $A=\operatorname{aff}(C)$ and $z=(1-t)x+ty$. We may assume that $t>0$. Let $U$ be an open subset of $A$ with $x\in U\subseteq C$. The map
$$
h\colon A\to A,\qquad h(w)=\frac{1}{1-t}(z-tw),
$$
is continuous, and $h(y)=x$. Its values belong to $A$, because $h(w)=x+\frac{t}{1-t}(y-w)$. So $h^{-1}(U)$ is a neighbourhood of $y$ in $A$. Since $y$ is in the closure of $C$ in $A$, there is $w\in C$ with $u=h(w)\in U$, and $z=(1-t)u+tw$. The set $V=\{(1-t)u'+tw:u'\in U\}$ is open in $A$, because $u'\mapsto(1-t)u'+tw$ is a homeomorphism from $A$ onto $A$. It is contained in $C$, because $C$ is convex, and it contains $z$. So $z\in\operatorname{ri}(C)$.

If $y\in\operatorname{ri}(C)$, then $y\in\overline{C}\cap\operatorname{aff}(C)$, and the points $(1-t)x+ty$ with $0\leq t\leq1$ belong to $\operatorname{ri}(C)$. So $\operatorname{ri}(C)$ is convex.
:::

:::{prf:theorem} Existence of relatively interior points
:label: thm-existence-of-relative-interior-points

Let $E$ be a real normed space of finite dimension, and let $C\subseteq E$ be a nonempty convex set. Then $\operatorname{ri}(C)$ is not empty. More precisely, let $k=\dim\operatorname{aff}(C)$. Then $C$ contains $k+1$ affinely independent points $p_0,\dots,p_k$, and for all such points every sum
$$
\sum_{i=0}^kw_ip_i\qquad\text{with }w_i>0\text{ for all }i\text{ and }\sum_{i=0}^kw_i=1
$$
belongs to $\operatorname{ri}(C)$. If $C$ is the convex hull of $p_0,\dots,p_k$, then $\operatorname{ri}(C)$ is the set of these sums.
:::

:::{prf:proof}
Let $A=\operatorname{aff}(C)$. By {prf:ref}`prop-affine-independence-and-dimension` (2) and (3), applied to the empty subset of $C$, there are affinely independent points $p_0,\dots,p_k\in C$ with the affine span $A$. Conversely let $p_0,\dots,p_k\in C$ be affinely independent. By {prf:ref}`prop-affine-independence-and-dimension` (3) they form an affine basis of $A$. Let $\lambda_0,\dots,\lambda_k\colon A\to\mathbb{R}$ be the coordinate functions, which are affine by {prf:ref}`thm-barycentric-coordinates` (2).

The functions $\lambda_i$ are continuous. For, a linear map $T$ from a real normed space $W$ of finite dimension to $\mathbb{R}$ is continuous, since the norm $\|v\|+|Tv|$ on $W$ is equivalent to $\|v\|$ by {prf:ref}`thm-finite-dimensional-norms`. So the set $U=\{x\in A:\lambda_i(x)>0\text{ for all }i\}$ is open in $A$. It is the set of the sums in the theorem, which are convex combinations of points of $C$, and so $U\subseteq C$. Hence $U\subseteq\operatorname{ri}(C)$. The set $U$ contains the point $m=\frac{1}{k+1}\sum_ip_i$, so $\operatorname{ri}(C)$ is not empty.

Let $C$ be the convex hull of $p_0,\dots,p_k$. By {prf:ref}`thm-convex-hull-combinations` we have $\lambda_i\geq0$ on $C$. Let $x\in\operatorname{ri}(C)$. By {prf:ref}`prop-extension-beyond-relative-interior-points` (1) there is $\varepsilon>0$ with $x+\varepsilon(x-m)\in C$. So $(1+\varepsilon)\lambda_i(x)-\frac{\varepsilon}{k+1}\geq0$, and $\lambda_i(x)>0$ for all $i$. Therefore $x\in U$.
:::

:::{prf:corollary} Relative interior and closure
:label: cor-relative-interior-and-closure

Let $E$ be a real normed space of finite dimension, and let $C$ and $D$ be convex subsets of $E$.

1. We have $\operatorname{aff}(\operatorname{ri}(C))=\operatorname{aff}(C)$, $\overline{\operatorname{ri}(C)}=\overline{C}$, $\operatorname{ri}(\overline{C})=\operatorname{ri}(C)$, and $\operatorname{ri}(\operatorname{ri}(C))=\operatorname{ri}(C)$.
2. The conditions $\overline{C}=\overline{D}$, $\operatorname{ri}(C)=\operatorname{ri}(D)$, and $\operatorname{ri}(C)\subseteq D\subseteq\overline{C}$ are equivalent.
:::

:::{prf:proof}
(1) We may assume that $C$ is not empty. Let $z\in\operatorname{ri}(C)$, which exists by {prf:ref}`thm-existence-of-relative-interior-points`. The set $\operatorname{ri}(C)$ is open in $\operatorname{aff}(C)$ and not empty, so its affine span is $\operatorname{aff}(C)$ by {prf:ref}`prop-properties-of-the-relative-interior` (1). Since it is open in its affine span, it is relatively open.

Let $y\in\overline{C}$. Then $y\in\operatorname{aff}(C)$ by {prf:ref}`prop-properties-of-the-relative-interior` (6), and the points $(1-t)z+ty$ with $0\leq t<1$ belong to $\operatorname{ri}(C)$ by {prf:ref}`thm-segments-into-the-relative-interior`. They converge to $y$ for $t\to1$. So $\overline{C}\subseteq\overline{\operatorname{ri}(C)}$, and the other inclusion is clear.

By {prf:ref}`prop-properties-of-the-relative-interior` (3) and (6) we have $\operatorname{ri}(C)\subseteq\operatorname{ri}(\overline{C})$. Let $x\in\operatorname{ri}(\overline{C})$. By {prf:ref}`prop-extension-beyond-relative-interior-points` (1), applied to the set $\overline{C}$, there is $\varepsilon>0$ such that $y=x+\varepsilon(x-z)$ belongs to $\overline{C}$. Then
$$
x=\frac{\varepsilon}{1+\varepsilon}z+\frac{1}{1+\varepsilon}y,
$$
and $x\in\operatorname{ri}(C)$ by {prf:ref}`thm-segments-into-the-relative-interior`.

(2) If $\overline{C}=\overline{D}$, then $\operatorname{ri}(C)=\operatorname{ri}(\overline{C})=\operatorname{ri}(\overline{D})=\operatorname{ri}(D)$ by (1). If $\operatorname{ri}(C)=\operatorname{ri}(D)$, then $\overline{C}=\overline{\operatorname{ri}(C)}=\overline{\operatorname{ri}(D)}=\overline{D}$, and so $\operatorname{ri}(C)=\operatorname{ri}(D)\subseteq D\subseteq\overline{D}=\overline{C}$. If $\operatorname{ri}(C)\subseteq D\subseteq\overline{C}$, then $\overline{C}=\overline{\operatorname{ri}(C)}\subseteq\overline{D}\subseteq\overline{C}$.
:::

:::{prf:corollary} Characterisation of relatively interior points
:label: cor-characterisation-of-relative-interior-points

Let $E$ be a real normed space of finite dimension, let $C\subseteq E$ be a convex set, and let $x\in C$. Then $x\in\operatorname{ri}(C)$ if and only if for every $y\in C$ there is $\varepsilon>0$ with $x+\varepsilon(x-y)\in C$.
:::

:::{prf:proof}
The condition is necessary by {prf:ref}`prop-extension-beyond-relative-interior-points` (1). Suppose that it holds. By {prf:ref}`thm-existence-of-relative-interior-points` there is $y\in\operatorname{ri}(C)$. Let $\varepsilon>0$ be such that $w=x+\varepsilon(x-y)$ belongs to $C$. Then $x=\frac{\varepsilon}{1+\varepsilon}y+\frac{1}{1+\varepsilon}w$, and $x\in\operatorname{ri}(C)$ by {prf:ref}`thm-segments-into-the-relative-interior`.
:::

The condition says that every segment in $C$ that ends at $x$ can be extended in $C$ beyond $x$. It does not mention the topology.

(sec-relative-interior-operations)=
## Intersections, images, and sums

:::{prf:theorem} Relative interior of an intersection
:label: thm-relative-interior-of-an-intersection

Let $E$ be a real topological vector space, and let $C$ and $D$ be convex subsets of $E$ for which $\operatorname{ri}(C)\cap\operatorname{ri}(D)$ is not empty.

1. We have $\operatorname{ri}(C\cap D)=\operatorname{ri}(C)\cap\operatorname{ri}(D)$.
2. If $E$ is a normed space of finite dimension, then $\overline{C\cap D}=\overline{C}\cap\overline{D}$.
:::

:::{prf:proof}
Let $z\in\operatorname{ri}(C)\cap\operatorname{ri}(D)$.

(1) Let $x\in\operatorname{ri}(C)\cap\operatorname{ri}(D)$. There are neighbourhoods $U$ and $V$ of $x$ in $E$ with $U\cap\operatorname{aff}(C)\subseteq C$ and $V\cap\operatorname{aff}(D)\subseteq D$. Since $\operatorname{aff}(C\cap D)\subseteq\operatorname{aff}(C)\cap\operatorname{aff}(D)$, the set $U\cap V\cap\operatorname{aff}(C\cap D)$ is contained in $C\cap D$. So $x\in\operatorname{ri}(C\cap D)$.

Conversely let $x\in\operatorname{ri}(C\cap D)$. Since $z\in C\cap D$, by {prf:ref}`prop-extension-beyond-relative-interior-points` (1) there is $\varepsilon>0$ such that $w=x+\varepsilon(x-z)$ belongs to $C\cap D$. Then $x=\frac{\varepsilon}{1+\varepsilon}z+\frac{1}{1+\varepsilon}w$ belongs to $\operatorname{ri}(C)$ and to $\operatorname{ri}(D)$ by {prf:ref}`thm-segments-into-the-relative-interior`.

(2) Let $y\in\overline{C}\cap\overline{D}$. By {prf:ref}`prop-properties-of-the-relative-interior` (6) and {prf:ref}`thm-segments-into-the-relative-interior` the points $(1-t)z+ty$ with $0\leq t<1$ belong to $\operatorname{ri}(C)\cap\operatorname{ri}(D)$, and so to $C\cap D$. They converge to $y$ for $t\to1$. The other inclusion is clear.
:::

The hypothesis cannot be left out. For $C=[0,1]$ and $D=[1,2]$ in $\mathbb{R}$ we have $\operatorname{ri}(C\cap D)=\{1\}$, but $\operatorname{ri}(C)\cap\operatorname{ri}(D)$ is empty. The open intervals between the same end points have an empty intersection, but their closures have the common point $1$.

:::{prf:theorem} Relative interior of an affine image and of a sum
:label: thm-relative-interior-of-an-affine-image

Let $E$ and $F$ be real normed spaces of finite dimension, and let $C$ and $D$ be convex subsets of $E$.

1. If $f\colon E\to F$ is an affine map, then $\operatorname{ri}(f(C))=f(\operatorname{ri}(C))$.
2. We have $\operatorname{ri}(C+D)=\operatorname{ri}(C)+\operatorname{ri}(D)$, and $\operatorname{ri}(rC)=r\operatorname{ri}(C)$ for every real number $r$.
:::

:::{prf:proof}
(1) The map $f$ is continuous. For, its linear part $T$ is continuous, since the norm $\|v\|+\|Tv\|$ on $E$ is equivalent to $\|v\|$ by {prf:ref}`thm-finite-dimensional-norms`. The images of convex sets under $f$ are convex.

Let $x\in\operatorname{ri}(C)$ and $w\in f(C)$, say $w=f(y)$ with $y\in C$. By {prf:ref}`prop-extension-beyond-relative-interior-points` (1) there is $\varepsilon>0$ with $x+\varepsilon(x-y)\in C$. So $f(x)+\varepsilon(f(x)-w)=f(x+\varepsilon(x-y))$ belongs to $f(C)$. By {prf:ref}`cor-characterisation-of-relative-interior-points` we have $f(x)\in\operatorname{ri}(f(C))$.

Conversely, the set $\operatorname{ri}(C)$ is convex by {prf:ref}`thm-segments-into-the-relative-interior`, and by {prf:ref}`cor-relative-interior-and-closure` (1) and the continuity of $f$ we have
$$
f(\operatorname{ri}(C))\subseteq f(C)\subseteq f\bigl(\overline{\operatorname{ri}(C)}\bigr)\subseteq\overline{f(\operatorname{ri}(C))}.
$$
So the convex sets $f(C)$ and $f(\operatorname{ri}(C))$ have the same closure, and by {prf:ref}`cor-relative-interior-and-closure` (2) they have the same relative interior. Hence $\operatorname{ri}(f(C))=\operatorname{ri}(f(\operatorname{ri}(C)))\subseteq f(\operatorname{ri}(C))$.

(2) The set $C+D$ is the image of the convex set $C\times D$ under the linear map $(x,y)\mapsto x+y$, and $\operatorname{ri}(C\times D)=\operatorname{ri}(C)\times\operatorname{ri}(D)$ by {prf:ref}`prop-properties-of-the-relative-interior` (4). So the first equation follows from (1). The second one is (1) for the linear map $x\mapsto rx$.
:::

(sec-relative-interior-subsets)=
## Convex subsets, polyhedra, and compact convex sets

:::{prf:proposition} Convex subsets and the relative interior
:label: prop-convex-subsets-and-relative-interior

Let $E$ be a real normed space of finite dimension, let $C\subseteq E$ be a convex set, and let $D$ be a nonempty convex subset of $C$.

1. If $D$ meets $\operatorname{ri}(C)$, then $\operatorname{ri}(D)\subseteq\operatorname{ri}(C)$.
2. If $D$ does not meet $\operatorname{ri}(C)$, then $\dim\operatorname{aff}(D)<\dim\operatorname{aff}(C)$.
:::

:::{prf:proof}
(1) Let $z\in D\cap\operatorname{ri}(C)$ and $x\in\operatorname{ri}(D)$. By {prf:ref}`prop-extension-beyond-relative-interior-points` (1) there is $\varepsilon>0$ such that $w=x+\varepsilon(x-z)$ belongs to $D$, and so to $C$. Then $x=\frac{\varepsilon}{1+\varepsilon}z+\frac{1}{1+\varepsilon}w$ belongs to $\operatorname{ri}(C)$ by {prf:ref}`thm-segments-into-the-relative-interior`.

(2) We have $\operatorname{aff}(D)\subseteq\operatorname{aff}(C)$. Suppose that the dimensions are equal. Then the two affine subspaces have the same direction and a common point, so they are equal by {prf:ref}`prop-affine-subspaces-and-directions` (2), and $\operatorname{ri}(D)\subseteq\operatorname{ri}(C)$ by {prf:ref}`prop-properties-of-the-relative-interior` (3). Since $\operatorname{ri}(D)$ is not empty by {prf:ref}`thm-existence-of-relative-interior-points`, the set $D$ meets $\operatorname{ri}(C)$.
:::

:::{prf:proposition} Relative interior of a polyhedron
:label: prop-relative-interior-of-a-polyhedron

Let $a_1,\dots,a_m\in\mathbb{R}^n$ and $b_1,\dots,b_m\in\mathbb{R}$ be such that the polyhedron
$$
P=\{x\in\mathbb{R}^n:\langle a_i,x\rangle\leq b_i\text{ for }i=1,\dots,m\}
$$
is not empty. Let $J$ be the set of the indices $i$ for which $\langle a_i,x\rangle<b_i$ for at least one point $x\in P$. Then
$$
\operatorname{ri}(P)=\{x\in P:\langle a_i,x\rangle<b_i\text{ for all }i\in J\}.
$$
:::

:::{prf:proof}
Let $x\in\operatorname{ri}(P)$ and $i\in J$. The affine function $y\mapsto b_i-\langle a_i,y\rangle$ is nonnegative on $P$ and not zero on all of $P$. By {prf:ref}`prop-extension-beyond-relative-interior-points` (2) it does not vanish at $x$. So $\langle a_i,x\rangle<b_i$.

Conversely let $x\in P$ satisfy $\langle a_i,x\rangle<b_i$ for all $i\in J$. These finitely many strict inequalities hold for all points $y$ of a neighbourhood $U$ of $x$. For $i\notin J$ the equation $\langle a_i,y\rangle=b_i$ holds for all $y\in P$. By {prf:ref}`prop-affine-combinations-and-affine-maps` (3) the points of $\operatorname{aff}(P)$ are affine combinations of points of $P$, so it also holds for all $y\in\operatorname{aff}(P)$. Therefore $U\cap\operatorname{aff}(P)\subseteq P$, and $x\in\operatorname{ri}(P)$.
:::

:::{prf:proposition} Relative boundary of a compact convex set
:label: prop-relative-boundary-of-a-compact-convex-set

Let $E$ be a real normed space, and let $C\subseteq E$ be a compact convex set with at least two points. Every point of $C$ belongs to a segment $[a,b]$ with $a,b\in\operatorname{rbd}(C)$ and $a\neq b$. In particular $C$ is the convex hull of $\operatorname{rbd}(C)$.
:::

:::{prf:proof}
Let $x\in C$, and let $p\in C$ be a point different from $x$. Let $T$ be the set of all real numbers $t$ with $x+t(p-x)\in C$. It contains $0$ and $1$. The set $C$ is closed by {prf:ref}`thm-compact-sets-hausdorff` (2) and bounded by {prf:ref}`prop-bounded-sets` (4). So $T$ is a closed, convex, and bounded subset of $\mathbb{R}$, and $T=[\alpha,\beta]$ with $\alpha\leq0$ and $\beta\geq1$. Let $a=x+\alpha(p-x)$ and $b=x+\beta(p-x)$. Then $a\neq b$ and $x\in[a,b]$.

Suppose that $a\in\operatorname{ri}(C)$. By {prf:ref}`prop-extension-beyond-relative-interior-points` (1) there is $\varepsilon>0$ with $a+\varepsilon(a-b)\in C$. This point is $x+t(p-x)$ with $t=\alpha-\varepsilon(\beta-\alpha)<\alpha$, a contradiction. So $a\in C\setminus\operatorname{ri}(C)$, and this set is $\operatorname{rbd}(C)$, because $C$ is closed. In the same way $b\in\operatorname{rbd}(C)$. Since $C$ is convex and contains $\operatorname{rbd}(C)$, it is the convex hull of $\operatorname{rbd}(C)$.
:::

:::{prf:example} Relative interiors
:label: ex-relative-interiors

1. Let $x$ and $y$ be different points of a real normed space of finite dimension. By {prf:ref}`thm-existence-of-relative-interior-points` the relative interior of $[x,y]$ is $[x,y]\setminus\{x,y\}$.
2. Let $\Omega_n$ be the set of the doubly stochastic matrices, the $n\times n$ matrices with nonnegative real entries in which every row and every column has the sum $1$. It is a polyhedron in the space of all real $n\times n$ matrices, given by the inequalities $x_{ij}\geq0$ and by the equations for the sums, each of which is a pair of inequalities. The matrix whose entries are all $\frac1n$ belongs to $\Omega_n$. So by {prf:ref}`prop-relative-interior-of-a-polyhedron` the relative interior of $\Omega_n$ consists of the doubly stochastic matrices without zero entries.
3. In a space of infinite dimension a nonempty closed convex set can have no relatively interior points. Let $\ell^2$ be the space of the square-summable real sequences with its usual norm, and let $C$ be the set of the sequences $x\in\ell^2$ with $x_n\geq0$ for all $n$. It is convex, and it is closed, because the coordinates are continuous functions on $\ell^2$. Every sequence in $\ell^2$ is the difference of two elements of $C$, and $0\in C$, so $\operatorname{aff}(C)=\ell^2$. Let $x\in C$ and $\delta>0$. There is an index $n$ with $x_n<\delta$. If we subtract $\delta$ from the $n$th term of $x$, we get a sequence that has the distance $\delta$ from $x$ and does not belong to $C$. So $x$ is not an interior point of $C$, and $\operatorname{ri}(C)$ is empty.
:::

% history

Fenchel's lectures at Princeton in 1951, of which notes appeared in 1953, contain the notion for subsets of $\mathbb{R}^n$: a point of a set is a relative interior point if it is an interior point in the topology of the flat that the set spans. He proves there that every convex set has relative interior points, by means of a simplex, that the points between a relative interior point and a point of the closure of the set are relative interior points, and that the relative interior is convex (Chapter II, Section 3 of {cite}`Fenchel1953`). We have not established who introduced the notion.

The calculus of relative interiors in $\mathbb{R}^n$ was presented by Rockafellar in his book of 1970 {cite:p}`Rockafellar1970`. According to Weis, Theorems 6.2, 6.4, 6.5, and 6.6 of that book contain the convexity of the relative interior and its affine span, {prf:ref}`cor-characterisation-of-relative-interior-points`, the formula for intersections, and the formula for affine images (Sections 3–5 of {cite}`Weis2025`). Weis works in real vector spaces without a topology. He defines the relative interior by means of the lines through a point in the affine span, and proves that this is equivalent to the condition in {prf:ref}`cor-characterisation-of-relative-interior-points`. For convex sets of any dimension he proves the formula for intersections if the two relative interiors have a common point, and the formula for images if the relative interior is not empty (Theorem 3.3, Corollary 5.6, and Theorem 5.7 of {cite}`Weis2025`). In spaces of finite dimension his definition agrees with the one of this page, by {prf:ref}`cor-characterisation-of-relative-interior-points`.

% formalisation-note

In Mathlib the relative interior is called the intrinsic interior. It is treated in the file `Mathlib/Analysis/Convex/Intrinsic.lean`, by Paul Reichert and Yaël Dillies, which contains the basic properties, the theorem on segments, and the existence of relatively interior points. The library Tau Ceti adds the theorem on intersections, the proposition on convex subsets, and the behaviour of affine functions in `TauCeti/Analysis/Convex/Intrinsic.lean`, the relative interior of a simplex in `TauCeti/Analysis/Convex/OpenSimplex.lean`, and the one of a polyhedron in `TauCeti/Analysis/Convex/Polyhedron/Boundary.lean`. The files treat images under affine isometries and affine isomorphisms only. The formulas for images under other affine maps and for sums, the closure of an intersection, {prf:ref}`cor-relative-interior-and-closure`, and the sufficiency of the condition in {prf:ref}`cor-characterisation-of-relative-interior-points` were not found in them.
