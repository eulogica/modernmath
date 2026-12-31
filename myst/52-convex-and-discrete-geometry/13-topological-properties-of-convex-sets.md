(sec-topological-properties-of-convex-sets)=
# Topological properties of convex sets

In a real topological vector space, the interior and the closure of a convex set are convex, and each of them determines the other if the set has an interior point. The reason is that a segment from an interior point to a point of the closure consists of interior points, except perhaps for its end. In a normed space any two bounded convex sets with interior points differ topologically at most in their frontier points: a homeomorphism of the space carries the interior and the closure of the one onto the interior and the closure of the other. So a compact convex set of dimension $k$ in a space of finite dimension is homeomorphic to the closed ball of $\mathbb{R}^k$.

For example, let $Q=[-1,1]\times[-1,1]$ be a square in the plane, and let $D$ be the closed unit disc. The map that sends $0$ to $0$ and every other point $x=(x_1,x_2)$ to
$$
\frac{\max(|x_1|,|x_2|)}{\sqrt{x_1^2+x_2^2}}\,x
$$
moves the points along the rays from $0$. It is a homeomorphism of the plane onto itself, and it maps $Q$ onto $D$ and the four sides of $Q$ onto the unit circle. The numerator and the denominator are the Minkowski functionals of $Q$ and of $D$.

This page contains

* the theorem on segments from an interior point ({prf:ref}`thm-segments-into-the-interior`), with its consequences for interiors and closures ({prf:ref}`prop-interior-and-closure-of-convex-sets`) and for dilations ({prf:ref}`prop-dilations-about-an-interior-point`);
* convex hulls of open sets and closed convex hulls ({prf:ref}`prop-open-and-closed-convex-hulls`), convex hulls of finite sets and of finite unions of compact convex sets ({prf:ref}`prop-compact-hulls-of-finite-unions`), and the theorem that convex hulls of compact sets are compact in finite dimension ({prf:ref}`thm-hulls-of-compact-sets-in-finite-dimension`), with examples of convex hulls that are not closed ({prf:ref}`ex-convex-hulls-that-are-not-closed`);
* the proposition that convex sets are path-connected and locally path-connected ({prf:ref}`prop-convex-sets-locally-path-connected`);
* the theorem that bounded convex sets with interior points in a normed space are carried onto each other by homeomorphisms of the space ({prf:ref}`thm-homeomorphisms-of-bounded-convex-sets`), and the corollary that compact convex sets of finite dimension are homeomorphic to closed balls ({prf:ref}`cor-compact-convex-sets-are-balls`).

Convex sets and convex hulls are defined on [](#sec-convex-sets), and Minkowski functionals on [](#sec-locally-convex-spaces). All vector spaces on this page are real, and $\operatorname{conv}(S)$ is the convex hull of a set $S$ over $\mathbb{R}$. A convex set without interior points can still have points that are interior to it in its affine span. They are the subject of [](#sec-relative-interior). The extreme points of compact convex sets are treated on [](#sec-extreme-points). In finite dimension the frontier of a convex set is a null set by {prf:ref}`prop-boundaries-of-convex-sets`.

(sec-interior-and-closure-of-convex-sets)=
## Interior and closure

:::{prf:theorem} Segments into the interior
:label: thm-segments-into-the-interior

Let $E$ be a real topological vector space, and let $C\subseteq E$ be a convex set. Let $x\in\operatorname{int}(C)$ and $y\in\overline{C}$. Then $(1-t)x+ty\in\operatorname{int}(C)$ for all real numbers $t$ with $0\leq t<1$.
:::

:::{prf:proof}
The interior of $C$ is not empty, so $\operatorname{aff}(C)=E$ and $\operatorname{ri}(C)=\operatorname{int}(C)$ by {prf:ref}`prop-properties-of-the-relative-interior` (2). Therefore $x\in\operatorname{ri}(C)$ and $y\in\overline{C}\cap\operatorname{aff}(C)$, and the assertion is {prf:ref}`thm-segments-into-the-relative-interior`.
:::

:::{prf:proposition} Interior and closure of a convex set
:label: prop-interior-and-closure-of-convex-sets

Let $E$ be a real topological vector space, and let $C\subseteq E$ be a convex set.

1. The sets $\operatorname{int}(C)$ and $\overline{C}$ are convex.
2. If $\operatorname{int}(C)$ is not empty, then $\overline{\operatorname{int}(C)}=\overline{C}$ and $\operatorname{int}(\overline{C})=\operatorname{int}(C)$.
3. If $E$ is a normed space of finite dimension, then $\operatorname{int}(\overline{C})=\operatorname{int}(C)$, and $\overline{C}$ and $C$ have the same frontier, also if $\operatorname{int}(C)$ is empty.
:::

:::{prf:proof}
(1) Let $x,y\in\operatorname{int}(C)$. Since $y\in\overline{C}$, all points $(1-t)x+ty$ with $0\leq t<1$ belong to $\operatorname{int}(C)$ by {prf:ref}`thm-segments-into-the-interior`, and so does the point $y$. So $\operatorname{int}(C)$ is convex.

Let $x,y\in\overline{C}$, let $0\leq t\leq1$, and let $N$ be a neighbourhood of $z=(1-t)x+ty$. The map $(x',y')\mapsto(1-t)x'+ty'$ from $E\times E$ to $E$ is continuous. By {prf:ref}`prop-product-topology` (3) there are neighbourhoods $U$ of $x$ and $V$ of $y$ such that $(1-t)x'+ty'\in N$ for all $x'\in U$ and $y'\in V$. Choose $x'\in U\cap C$ and $y'\in V\cap C$. Then $(1-t)x'+ty'$ belongs to $N\cap C$. So $z\in\overline{C}$.

(2) Let $x\in\operatorname{int}(C)$. Let $y\in\overline{C}$. The points $(1-t)x+ty$ with $0\leq t<1$ belong to $\operatorname{int}(C)$ by {prf:ref}`thm-segments-into-the-interior`, and they converge to $y$ for $t\to1$. So $\overline{C}\subseteq\overline{\operatorname{int}(C)}$, and the other inclusion holds since $\operatorname{int}(C)\subseteq C$.

Let $y\in\operatorname{int}(\overline{C})$. The map $s\mapsto y+s(y-x)$ from $\mathbb{R}$ to $E$ is continuous, so there is $\varepsilon>0$ with $w=y+\varepsilon(y-x)\in\overline{C}$. Then
$$
y=\frac{\varepsilon}{1+\varepsilon}x+\frac{1}{1+\varepsilon}w,
$$
and $y\in\operatorname{int}(C)$ by {prf:ref}`thm-segments-into-the-interior`. So $\operatorname{int}(\overline{C})\subseteq\operatorname{int}(C)$, and the other inclusion holds since $C\subseteq\overline{C}$.

(3) By (2) and since $\overline{\emptyset}=\emptyset$, we may assume that $C$ is not empty and that $\operatorname{int}(C)$ is empty. Let $A=\operatorname{aff}(C)$. The set $\operatorname{ri}(C)$ is not empty by {prf:ref}`thm-existence-of-relative-interior-points`. If $A=E$, then $\operatorname{int}(C)=\operatorname{ri}(C)$ is not empty, a contradiction. So $A\neq E$. By {prf:ref}`prop-properties-of-the-relative-interior` (6) we have $\overline{C}\subseteq A$. If the open set $U=\operatorname{int}(\overline{C})$ were not empty, {prf:ref}`prop-properties-of-the-relative-interior` (1) would give $E=\operatorname{aff}(U)\subseteq A$, a contradiction. So $\operatorname{int}(\overline{C})$ is empty. This proves the first equation in all cases. The frontier of $\overline{C}$ is $\overline{C}\setminus\operatorname{int}(\overline{C})=\overline{C}\setminus\operatorname{int}(C)$, the frontier of $C$.
:::

In a space of infinite dimension the hypothesis in item (2) is necessary. Let $\ell^2$ be the space of the square-summable real sequences, and let $F$ be the linear subspace of the sequences with only finitely many terms different from $0$. The set $F$ is convex, and it is dense in $\ell^2$, because every element of $\ell^2$ is the limit of its truncations. By {prf:ref}`prop-properties-of-the-relative-interior` (1) a linear subspace different from the whole space has no interior points. So $\operatorname{int}(F)=\emptyset$ and $\operatorname{int}(\overline{F})=\ell^2$. Convexity is necessary also in finite dimension. For the set $\mathbb{R}\setminus\{0\}$ the interior of the closure is larger than the interior.

For a point $x$ and a real number $r>0$, the *dilation* about $x$ with the factor $r$ is the map $y\mapsto x+r(y-x)$ from $E$ to $E$.

:::{prf:proposition} Dilations about an interior point
:label: prop-dilations-about-an-interior-point

Let $E$ be a real topological vector space, let $C\subseteq E$ be a convex set, and let $x\in\operatorname{int}(C)$. For $r\geq0$ and $M\subseteq E$ let $x+r(M-x)=\{x+r(y-x):y\in M\}$.

1. If $0\leq s<1$, then $x+s(\overline{C}-x)\subseteq\operatorname{int}(C)$.
2. If $r>1$, then $\overline{C}$ is contained in the interior of $x+r(C-x)$.
3. We have
   $$
   \operatorname{int}(C)=\bigcup_{0\leq s<1}\bigl(x+s(C-x)\bigr)\qquad\text{and}\qquad\overline{C}=\bigcap_{r>1}\bigl(x+r(C-x)\bigr).
   $$
:::

:::{prf:proof}
(1) We have $x+s(y-x)=(1-s)x+sy$, so the assertion is {prf:ref}`thm-segments-into-the-interior`.

(2) Let $y\in\overline{C}$. By (1) the point $z=x+\frac1r(y-x)$ belongs to $\operatorname{int}(C)$, and $y=x+r(z-x)$. The dilation about $x$ with the factor $r$ is a homeomorphism, so it maps $\operatorname{int}(C)$ onto the interior of $x+r(C-x)$ by {prf:ref}`prop-homeomorphisms` (2).

(3) By (1) the union is contained in $\operatorname{int}(C)$. Let $y\in\operatorname{int}(C)$. As the map $\varepsilon\mapsto y+\varepsilon(y-x)$ is continuous, there is $\varepsilon>0$ with $w=y+\varepsilon(y-x)\in C$. Then $y=x+s(w-x)$ with $s=\frac1{1+\varepsilon}<1$.

By (2) the closure $\overline{C}$ is contained in the intersection. Let $y$ belong to the intersection. For every $r>1$ the point $x+\frac1r(y-x)$ belongs to $C$. These points converge to $y$ for $r\to1$, so $y\in\overline{C}$.
:::

(sec-topology-of-convex-hulls)=
## Convex hulls

:::{prf:proposition} Open convex hulls and closed convex hulls
:label: prop-open-and-closed-convex-hulls

Let $E$ be a real topological vector space, and let $S\subseteq E$.

1. If $S$ is open, then $\operatorname{conv}(S)$ is open.
2. The set $\overline{\operatorname{conv}(S)}$ is the least closed convex subset of $E$ that contains $S$. It is called the *closed convex hull* of $S$, and it is also the closed convex hull of $\overline{S}$.
:::

:::{prf:proof}
(1) The interior of $\operatorname{conv}(S)$ is convex by {prf:ref}`prop-interior-and-closure-of-convex-sets` (1), and it contains the open set $S$. So it contains $\operatorname{conv}(S)$.

(2) The set $\overline{\operatorname{conv}(S)}$ is closed and contains $S$, and it is convex by {prf:ref}`prop-interior-and-closure-of-convex-sets` (1). Let $D$ be a closed convex set that contains $S$. Then $\operatorname{conv}(S)\subseteq D$, because $D$ is convex, and $\overline{\operatorname{conv}(S)}\subseteq D$, because $D$ is closed. A closed set contains $S$ if and only if it contains $\overline{S}$, so $S$ and $\overline{S}$ have the same closed convex hull.
:::

:::{prf:proposition} Convex hulls of finite unions
:label: prop-compact-hulls-of-finite-unions

Let $E$ be a real topological vector space, let $n\geq0$, and let $C_1,\dots,C_n$ be convex subsets of $E$.

1. If $n\geq1$ and the sets $C_1,\dots,C_n$ are not empty, then $\operatorname{conv}(C_1\cup\dots\cup C_n)$ is the set of the sums $\sum_{j=1}^nt_jx_j$ with $x_j\in C_j$, $t_j\geq0$, and $\sum_{j=1}^nt_j=1$.
2. If the sets $C_1,\dots,C_n$ are compact, then $\operatorname{conv}(C_1\cup\dots\cup C_n)$ is compact.
3. The convex hull of a finite subset of $E$ is compact.

If $E$ is a Hausdorff space, the convex hulls in the last two items are also closed.
:::

:::{prf:proof}
(1) Every such sum is a convex combination of points of the union, so it belongs to the convex hull by {prf:ref}`thm-convex-hull-combinations`. Conversely let $x$ belong to the convex hull. By the same theorem $x=\sum_{i\in I}w_iz_i$ with a finite set $I$, convex weights $w_i$, and points $z_i$ of the union. Choose $j(i)$ with $z_i\in C_{j(i)}$ for every $i\in I$. For $1\leq j\leq n$ let $t_j$ be the sum of the weights $w_i$ with $j(i)=j$. If $t_j>0$, let $x_j$ be the sum of the vectors $\frac{w_i}{t_j}z_i$ with $j(i)=j$. It belongs to $C_j$ by {prf:ref}`thm-convex-hull-combinations`, because $C_j$ is convex. If $t_j=0$, let $x_j$ be any point of $C_j$. Then $x=\sum_{j=1}^nt_jx_j$, and $\sum_{j=1}^nt_j=1$.

(2) The empty sets among the $C_j$ do not change the union. If no other sets remain, the convex hull is empty, and so it is compact. Hence we may assume that $n\geq1$ and that all $C_j$ are not empty. The set $\Delta$ of the points $t\in\mathbb{R}^n$ with $t_j\geq0$ for all $j$ and $\sum_jt_j=1$ is closed and bounded, so it is compact by {prf:ref}`thm-heine-borel` (3). The product $\Delta\times C_1\times\dots\times C_n$ is compact by {prf:ref}`thm-tychonoff` (1). By (1) the convex hull is its image under the map
$$
\mathbb{R}^n\times E^n\to E,\qquad(t,x_1,\dots,x_n)\mapsto\sum_{j=1}^nt_jx_j,
$$
which is continuous. So it is compact by {prf:ref}`prop-compact-sets` (3).

(3) This is (2) for sets with one point.

If $E$ is a Hausdorff space, its compact subsets are closed by {prf:ref}`thm-compact-sets-hausdorff` (2).
:::

:::{prf:theorem} Convex hulls of compact sets in finite dimension
:label: thm-hulls-of-compact-sets-in-finite-dimension

Let $E$ be a real topological vector space of finite dimension, and let $S\subseteq E$.

1. If $S$ is compact, then $\operatorname{conv}(S)$ is compact.
2. If $E$ is a normed space and $S$ is bounded, then $\overline{\operatorname{conv}(S)}=\operatorname{conv}(\overline{S})$, and this set is compact.
:::

:::{prf:proof}
(1) We may assume that $S$ is not empty. Let $d$ be the dimension of $E$, and let $\Delta$ be the set of the points $t=(t_0,\dots,t_d)$ of $\mathbb{R}^{d+1}$ with $t_i\geq0$ for all $i$ and $\sum_it_i=1$. We show that $\operatorname{conv}(S)$ is the image of $\Delta\times S^{d+1}$ under the map
$$
\mathbb{R}^{d+1}\times E^{d+1}\to E,\qquad(t,x_0,\dots,x_d)\mapsto\sum_{i=0}^dt_ix_i.
$$
The image is contained in $\operatorname{conv}(S)$ by {prf:ref}`thm-convex-hull-combinations`. Let $x\in\operatorname{conv}(S)$. By {prf:ref}`thm-caratheodory` there is a subset of $S$ with at most $d+1$ points whose convex hull contains $x$. So by {prf:ref}`thm-convex-hull-combinations` the point $x$ is a convex combination of at most $d+1$ points of $S$, where equal points are taken together. We repeat one of these points with the weight $0$ until there are $d+1$ of them. So $x$ belongs to the image.

The map is continuous. The set $\Delta$ is closed and bounded, so it is compact by {prf:ref}`thm-heine-borel` (3), and $\Delta\times S^{d+1}$ is compact by {prf:ref}`thm-tychonoff` (1). So $\operatorname{conv}(S)$ is compact by {prf:ref}`prop-compact-sets` (3).

(2) The set $S$ is contained in a closed ball $B$ with the centre $0$. The ball $B$ is closed, and it is compact, because it is the image of the closed unit ball under a dilation, and that ball is compact by {prf:ref}`thm-riesz-compact-ball`. So $\overline{S}$ is a closed subset of $B$, and it is compact by {prf:ref}`prop-compact-sets` (2). By (1) the set $\operatorname{conv}(\overline{S})$ is compact, and so it is closed by {prf:ref}`thm-compact-sets-hausdorff` (2). It is a closed convex set that contains $S$, and it is contained in the closed convex hull of $\overline{S}$. By {prf:ref}`prop-open-and-closed-convex-hulls` (2) it is equal to $\overline{\operatorname{conv}(S)}$.
:::

:::{prf:example} Convex hulls that are not closed
:label: ex-convex-hulls-that-are-not-closed

1. In a space of infinite dimension the convex hull of a compact set need not be closed. Let $\ell^2$ be the space of the square-summable real sequences with its usual norm, and let $e_1,e_2,\dots$ be the unit vectors. The set
   $$
   K=\{0\}\cup\bigl\{\tfrac1ne_n:n\geq1\bigr\}
   $$
   is compact. For, an open set that contains $0$ contains all but finitely many points of $K$, because $\|\frac1ne_n\|=\frac1n$. Consider the point $u=\sum_{n=1}^\infty2^{-n}\cdot\frac1ne_n$ of $\ell^2$. For every $N\geq1$ the point
   $$
   u_N=\sum_{n=1}^N2^{-n}\cdot\tfrac1ne_n+2^{-N}\cdot0
   $$
   is a convex combination of points of $K$, and $u_N\to u$ for $N\to\infty$. So $u$ belongs to the closure of $\operatorname{conv}(K)$. By {prf:ref}`thm-convex-hull-combinations` every point of $\operatorname{conv}(K)$ is a convex combination of finitely many points of $K$, so only finitely many of its terms are different from $0$. All terms of $u$ are positive, so $u\notin\operatorname{conv}(K)$. Hence $\operatorname{conv}(K)$ is not closed, and by {prf:ref}`thm-compact-sets-hausdorff` (2) it is not compact. Its closure is compact by {prf:ref}`cor-closed-convex-hull-compact`.
2. In the plane the convex hull of an unbounded closed set need not be closed. Let $S=\{(x,0):x\in\mathbb{R}\}\cup\{(0,1)\}$, a line together with a point outside it. By {prf:ref}`thm-convex-hull-combinations` the convex hull of $S$ consists of the point $(0,1)$ and of all points $(x,t)$ with $x\in\mathbb{R}$ and $0\leq t<1$. Its closure is the strip $\mathbb{R}\times[0,1]$.
:::

(sec-paths-in-convex-sets)=
## Paths in convex sets

:::{prf:proposition} Local path-connectedness of convex sets
:label: prop-convex-sets-locally-path-connected

Let $E$ be a real topological vector space, and let $C\subseteq E$ be a convex set with the subspace topology.

1. If $C$ is not empty, then $C$ is path-connected.
2. The space $C$ is locally path-connected. More precisely, for every $x\in C$ every neighbourhood of $x$ in $C$ contains a neighbourhood of $x$ in $C$ that is path-connected and contractible. So $C$ is strongly locally contractible.
:::

:::{prf:proof}
(1) Let $x,y\in C$. The map $t\mapsto(1-t)x+ty$ from $[0,1]$ to $E$ is continuous, and its values belong to $C$. So it is a path from $x$ to $y$ in $C$.

(2) Let $x\in C$, and let $N$ be a neighbourhood of $x$ in $C$. By {prf:ref}`prop-subspaces` (1) and {prf:ref}`prop-balanced-neighbourhoods` there is a balanced neighbourhood $W$ of $0$ in $E$ with $C\cap(x+W)\subseteq N$. The set $V=C\cap(x+W)$ is a neighbourhood of $x$ in $C$. Let $y\in V$ and $0\leq t\leq1$. Then $(1-t)x+ty$ belongs to $C$, and it is equal to $x+t(y-x)$, which belongs to $x+W$, because $W$ is balanced. So the segment from $x$ to $y$ is contained in $V$. This means that $V$ is star-convex with the centre $x$, and $V$ is contractible by {prf:ref}`thm-star-convex-contractible` (3). Every point $y\in V$ is joined to $x$ in $V$ by the path $t\mapsto x+t(y-x)$, so any two points of $V$ are joined in $V$ through $x$.
:::

A nonempty convex set is moreover contractible, by {prf:ref}`thm-star-convex-contractible` (4). For locally convex spaces the last statement of the proposition is part of {prf:ref}`prop-locally-contractible-spaces` (4). The proposition does not need the space to be locally convex.

(sec-homeomorphisms-between-convex-sets)=
## Homeomorphisms between convex sets

Let $C$ be a convex neighbourhood of $0$ in a real topological vector space. The Minkowski functional $g_C(x)=\inf\{t>0:x\in tC\}$ measures the points on the rays from $0$. It is continuous, and by {prf:ref}`prop-minkowski-functional-continuity` the interior, the closure, and the frontier of $C$ are the sets on which $g_C<1$, $g_C\leq1$, and $g_C=1$. For a bounded set in a normed space it is comparable to the norm.

:::{prf:lemma} Minkowski functionals of bounded sets
:label: lem-minkowski-functionals-of-bounded-sets

Let $E$ be a real normed space, and let $C\subseteq E$ be a convex set that contains the open ball $B(0,r)$ and is contained in the closed ball $B[0,R]$, where $r$ and $R$ are positive real numbers. Then
$$
\frac1R\|x\|\leq g_C(x)\leq\frac1r\|x\|\qquad\text{for all }x\in E.
$$
In particular $g_C(x)>0$ for all $x\neq0$.
:::

:::{prf:proof}
The set $C$ is a neighbourhood of $0$, so it is absorbent by {prf:ref}`prop-balanced-sets` (4), and $g_C$ is defined. If $t>0$ and $x\in tC$, then $\|x\|\leq tR$. So $g_C(x)\geq\frac1R\|x\|$. If $t>\frac1r\|x\|$, then $t^{-1}x\in B(0,r)\subseteq C$ and $x\in tC$. So $g_C(x)\leq\frac1r\|x\|$.
:::

:::{prf:theorem} Homeomorphisms between bounded convex sets
:label: thm-homeomorphisms-of-bounded-convex-sets

Let $E$ be a real normed space, and let $C$ and $D$ be bounded convex subsets of $E$. Let $x_0\in\operatorname{int}(C)$ and $y_0\in\operatorname{int}(D)$. There is a homeomorphism $h$ of $E$ onto $E$ with $h(x_0)=y_0$ and
$$
h(\operatorname{int}(C))=\operatorname{int}(D),\qquad h(\overline{C})=\overline{D},\qquad h(\partial C)=\partial D.
$$
Moreover $h$ maps, for every vector $v\neq0$, the ray $\{x_0+sv:s\geq0\}$ onto the ray $\{y_0+sv:s\geq0\}$. If $C$ and $D$ are both open or both closed, then $h(C)=D$.
:::

:::{prf:proof}
Translations are homeomorphisms of $E$ that preserve convexity and boundedness and map interiors, closures, and frontiers to interiors, closures, and frontiers. So we may assume that $x_0=y_0=0$. Then $C$ and $D$ are bounded convex neighbourhoods of $0$. Let $p=g_C$ and $q=g_D$. These functions are continuous by {prf:ref}`prop-minkowski-functional-continuity`, and by {prf:ref}`lem-minkowski-functionals-of-bounded-sets` they are positive on $E\setminus\{0\}$, and there is $R>0$ with $\|x\|\leq Rp(x)$ and $\|x\|\leq Rq(x)$ for all $x\in E$. Moreover $p(0)=q(0)=0$. Let $h\colon E\to E$ and $k\colon E\to E$ be the maps with $h(0)=k(0)=0$ and
$$
h(x)=\frac{p(x)}{q(x)}\,x,\qquad k(x)=\frac{q(x)}{p(x)}\,x\qquad\text{for }x\neq0.
$$

By {prf:ref}`prop-minkowski-functionals` (1) we have $q(sx)=sq(x)$ and $p(sx)=sp(x)$ for all $s\geq0$. It follows that

$$
q(h(x))=p(x)\qquad\text{for all }x\in E.
$$ (eq-gauge-of-the-rescaled-point)

The map $h$ is a bijection with the inverse $k$. For, let $x\neq0$ and $\lambda=p(x)/q(x)$. Then $\lambda>0$, so $h(x)=\lambda x\neq0$, and
$$
k(h(x))=\frac{q(\lambda x)}{p(\lambda x)}\,\lambda x=\frac{q(x)}{p(x)}\,\lambda x=x.
$$
Also $k(h(0))=0$. If we exchange $C$ and $D$, we get $h(k(x))=x$ for all $x\in E$.

The map $h$ is continuous on the open set $E\setminus\{0\}$, because $p$ and $q$ are continuous and $q$ is positive there. By {eq}`eq-gauge-of-the-rescaled-point` we have $\|h(x)\|\leq Rq(h(x))=Rp(x)$ for all $x\in E$. Since $p$ is continuous and $p(0)=0$, the map $h$ is continuous at $0$. So $h$ is continuous, and by symmetry $k$ is continuous. Hence $h$ is a homeomorphism.

By {prf:ref}`prop-minkowski-functional-continuity` we have $\operatorname{int}(C)=\{x:p(x)<1\}$ and $\overline{C}=\{x:p(x)\leq1\}$, and $D$ and $q$ are related in the same way. By {eq}`eq-gauge-of-the-rescaled-point` a point $x$ belongs to $\operatorname{int}(C)$ if and only if $h(x)$ belongs to $\operatorname{int}(D)$, and the same holds for the closures. Since $h$ is bijective, $h(\operatorname{int}(C))=\operatorname{int}(D)$ and $h(\overline{C})=\overline{D}$, and the equation for the frontiers follows. If $C$ and $D$ are open, they are equal to their interiors, and if they are closed, they are equal to their closures.

Let $v\neq0$. The map $h$ sends $sv$ to $s\frac{p(v)}{q(v)}v$ for every $s\geq0$, because $p$ and $q$ are multiplied by the same factor $s$. So it maps the ray $\{sv:s\geq0\}$ onto itself.
:::

For $D$ we can take the open unit ball $B(0,1)$ or the closed unit ball $B[0,1]$, whose Minkowski functional is the norm. So the frontier of a bounded convex set with interior points in a normed space is homeomorphic to the unit sphere $S(0,1)$. For $C=D$ the theorem says that every interior point of $C$ is carried to every other one by a homeomorphism that maps $C$ onto itself, if $C$ is open or closed.

:::{prf:corollary} Compact convex sets of finite dimension
:label: cor-compact-convex-sets-are-balls

Let $E$ be a real normed space of finite dimension, let $C\subseteq E$ be a nonempty compact convex set, and let $k$ be the dimension of $\operatorname{aff}(C)$. There is a homeomorphism of $C$ onto the closed unit ball of $\mathbb{R}^k$ with the Euclidean norm that maps $\operatorname{ri}(C)$ onto the open unit ball and $\operatorname{rbd}(C)$ onto the unit sphere. In particular any two nonempty compact convex sets of the same finite dimension are homeomorphic.
:::

:::{prf:proof}
If $k=0$, then $C$ has one point, and the assertion is clear. Let $k\geq1$. Let $c\in\operatorname{ri}(C)$, which exists by {prf:ref}`thm-existence-of-relative-interior-points`. Let $W$ be the direction of $\operatorname{aff}(C)$, and let $T\colon\mathbb{R}^k\to W$ be a linear isomorphism. The norm $v\mapsto\|Tv\|$ on $\mathbb{R}^k$ is equivalent to the Euclidean norm by {prf:ref}`thm-finite-dimensional-norms`, so $T$ is a homeomorphism. Since $\operatorname{aff}(C)=c+W$ by {prf:ref}`prop-affine-subspaces-and-directions` (1), the map $f(v)=c+Tv$ is a homeomorphism of $\mathbb{R}^k$ onto $\operatorname{aff}(C)$.

Let $D=f^{-1}(C)$. This set is convex. It is compact by {prf:ref}`prop-compact-sets` (3), and so it is closed and bounded by {prf:ref}`thm-heine-borel` (3). The relative interior and the relative boundary of $C$ are its interior and its frontier in $\operatorname{aff}(C)$. So $\operatorname{int}(D)=f^{-1}(\operatorname{ri}(C))$ and $\partial D=f^{-1}(\operatorname{rbd}(C))$, and $0\in\operatorname{int}(D)$. By {prf:ref}`lem-minkowski-functionals-of-bounded-sets` with $r=R=1$ the Minkowski functional of the closed unit ball $B$ of $\mathbb{R}^k$ is the norm. So by {prf:ref}`prop-minkowski-functional-continuity` the interior of $B$ is the open unit ball, and its frontier is the unit sphere. By {prf:ref}`thm-homeomorphisms-of-bounded-convex-sets` there is a homeomorphism $h$ of $\mathbb{R}^k$ with $h(D)=B$, $h(\operatorname{int}(D))=\operatorname{int}(B)$, and $h(\partial D)=\partial B$. The map $x\mapsto h(f^{-1}(x))$ from $C$ to $B$ has the required properties.
:::

For $k=0$ the set $C$ has one point, the closed and the open unit ball of $\mathbb{R}^0$ are $\{0\}$, and the unit sphere is empty.

% history

The functionals that this page uses for its homeomorphisms go back to the distance functions on the space of $n$ dimensions in Minkowski's book of 1896 (Sections 1 and 7, pp. 1–2 and 9 of {cite}`Minkowski1896`). We have not established who first stated the results of this page on interiors, closures, and convex hulls. They are part of the textbook theory. The page follows, for topological vector spaces, the lecture notes of Border on convex hulls (Lemma 2.1.6, Corollary 2.1.7, and Corollary 2.4.4 of {cite}`Border2019Hulls`) and on topological properties of convex sets (Section 5.1 and Proposition 5.3.1 of {cite}`Border2019Topological`). Border states the lemma on segments for points $y$ of $C$, and his proof treats the points of the closure. Gallier's notes contain the lemma for closures and its corollary on interiors and closures in affine spaces of finite dimension, and they credit the proof of the lemma to Valentine (Lemma 3.1 and Corollary 3.2 of {cite}`Gallier2008Convex`).

The topological classification of convex sets was carried further to infinite dimension. In a paper of 1955 Klee reports that Keller proved that all compact convex subsets of infinite dimension in the Hilbert space are homeomorphic to each other. Keller's paper appeared in 1931 {cite:p}`Keller1931`. Klee proves that every compact convex subset of infinite dimension in a normed space is homeomorphic to the Hilbert cube, and he describes the locally compact closed convex sets up to homeomorphism ((1.3) and (5.8) of {cite}`Klee1955Topological`). So {prf:ref}`cor-compact-convex-sets-are-balls` has a counterpart for compact convex sets of infinite dimension in normed spaces.

% formalisation-note

The statements on interiors, closures, hulls of open and of finite sets, closed convex hulls, and dilations are formalised in Mathlib, in the file `Mathlib/Analysis/Convex/Topology.lean`, by Alexander Bentkamp and Yury Kudryashov. The homeomorphism of {prf:ref}`thm-homeomorphisms-of-bounded-convex-sets` is constructed in `Mathlib/Analysis/Convex/GaugeRescale.lean`, by Yury Kudryashov, for sets in a real topological vector space, and paths in convex sets are in `Mathlib/Analysis/Convex/PathConnected.lean`, by Patrick Massot and Yury Kudryashov. The library Tau Ceti adds in the folder `TauCeti/Analysis/Convex` the interior of the closure in finite dimension and the hulls of finite unions of compact convex sets (`Topology.lean`), the hulls of compact sets in finite dimension (`Caratheodory.lean`), local path-connectedness (`PathConnected.lean`), the homeomorphism with a prescribed value at an interior point (`Gauge/Rescale.lean`), and the homeomorphism of a closed bounded convex set with the closed unit ball of the direction of its affine span (`Intrinsic.lean`). {prf:ref}`ex-convex-hulls-that-are-not-closed` and the unions and intersections of dilates in {prf:ref}`prop-dilations-about-an-interior-point` (3) were not found in these files.
