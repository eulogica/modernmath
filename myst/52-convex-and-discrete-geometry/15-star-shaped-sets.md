(sec-star-shaped-sets)=
# Star-shaped sets and visibility

A set in a real vector space is star-shaped if it contains a point from which every point of the set can be seen, that is, a point whose segments to all points of the set lie in the set. The points with this property form the kernel of the set, which is always convex. A set is convex if and only if it is equal to its kernel, so the kernel measures how far a star-shaped set is from being convex. In a space of dimension $d$ a theorem of Helly type decides whether a nonempty compact set is star-shaped: it is enough to look at $d+1$ points at a time.

For example, let $S$ be the union of the rectangles $[-3,3]\times[-1,1]$ and $[-1,1]\times[-3,3]$ in the plane, a cross with thick arms. The set $S$ is not convex, because the midpoint of $(3,1)$ and $(1,3)$ does not belong to it. Every point of the square $[-1,1]\times[-1,1]$ belongs to both rectangles, so all its segments to points of $S$ lie in $S$. The kernel of $S$ is this square, as {prf:ref}`ex-star-shaped-sets` (1) shows.

This page contains

* the definitions of star-shaped sets ({prf:ref}`def-star-shaped-set`) and of visibility within a set and the kernel ({prf:ref}`def-visibility-within-a-set`), with operations on star-shaped sets ({prf:ref}`prop-operations-on-star-shaped-sets`);
* the convexity of the kernel ({prf:ref}`thm-convexity-of-the-kernel`), closures and interiors of star-shaped sets ({prf:ref}`prop-closure-and-interior-of-star-shaped-sets`), and examples of kernels ({prf:ref}`ex-star-shaped-sets`);
* visibility past a set ({prf:ref}`def-visibility-past-a-set`), the theorem that the visible points of a convex hull are convex combinations of visible points of the set ({prf:ref}`thm-visible-points-of-a-convex-hull`), and a lower bound for the number of visible points ({prf:ref}`thm-number-of-visible-points`);
* the kernel of a closed set in $\mathbb{R}^d$ as an intersection of closed convex hulls ({prf:ref}`thm-kernel-as-intersection-of-hulls`), Krasnosel'skii's theorem ({prf:ref}`thm-krasnoselskii`), and examples that show that the number $d+1$ and the compactness are needed ({prf:ref}`ex-number-in-krasnoselskiis-theorem` and {prf:ref}`ex-closed-set-without-kernel`).

Convex sets are defined on [](#sec-convex-sets), and Helly's theorem is on [](#sec-caratheodory-radon-helly). For points $x$ and $y$ of a vector space over an ordered field $K$ let $[x,y]=\{(1-t)x+ty:t\in K,\ 0\leq t\leq1\}$ be the segment between them.

(sec-star-shaped-sets-kernel)=
## Star-shaped sets and the kernel

:::{prf:definition} Star-shaped set
:label: def-star-shaped-set

Let $K$ be an ordered field, let $E$ be a vector space over $K$, let $S\subseteq E$, and let $c\in E$. The set $S$ is *star-shaped about* $c$ if $(1-t)c+tx\in S$ for all $x\in S$ and all $t\in K$ with $0\leq t\leq1$. The set $S$ is *star-shaped* if it is star-shaped about some point of $S$.
:::

A nonempty set that is star-shaped about $c$ contains $c$, as the choice $t=0$ shows. The empty set is star-shaped about every point, but it is not star-shaped. Star-shaped sets are also called star-convex sets, and the point $c$ is called a centre.

:::{prf:definition} Visibility within a set, kernel
:label: def-visibility-within-a-set

Let $K$ be an ordered field, let $E$ be a vector space over $K$, and let $S\subseteq E$. For $x,y\in E$ let $[x,y]=\{(1-t)x+ty:t\in K,\ 0\leq t\leq1\}$ be the segment between $x$ and $y$. A point $y$ is *visible from* $x$ *within* $S$ if $[x,y]\subseteq S$. For $x\in S$ let
$$
S_x=\{y\in E:[x,y]\subseteq S\}
$$
be the set of the points that are visible from $x$ within $S$. The *kernel* $\ker(S)$ of $S$ is the set of all points $c\in S$ about which $S$ is star-shaped.
:::

The endpoints of a segment belong to it, so points that are visible from each other within $S$ belong to $S$. Since $[x,y]=[y,x]$, the relation is symmetric. A point $c\in S$ belongs to $\ker(S)$ if and only if every point of $S$ is visible from $c$ within $S$, and therefore

$$
\ker(S)=\bigcap_{x\in S}S_x\qquad\text{if }S\text{ is not empty}.
$$ (eq-kernel-as-intersection-of-stars)

:::{prf:proposition} Operations on star-shaped sets
:label: prop-operations-on-star-shaped-sets

Let $K$ be an ordered field, let $E$ and $F$ be vector spaces over $K$, and let $c\in E$ and $d\in F$.

1. If $(S_i)_{i\in I}$ is a nonempty family of subsets of $E$ that are star-shaped about $c$, then $\bigcap_{i\in I}S_i$ and $\bigcup_{i\in I}S_i$ are star-shaped about $c$.
2. Let $f\colon E\to F$ be an affine map. If $S\subseteq E$ is star-shaped about $c$, then $f(S)$ is star-shaped about $f(c)$. If $T\subseteq F$ is star-shaped about $f(c)$, then $f^{-1}(T)$ is star-shaped about $c$.
3. If $S\subseteq E$ is star-shaped about $c$ and $T\subseteq F$ is star-shaped about $d$, then $S\times T$ is star-shaped about $(c,d)$.
4. If $S\subseteq E$ is star-shaped about $c$ and $S'\subseteq E$ is star-shaped about $c'\in E$, then $S+S'=\{x+x':x\in S,\ x'\in S'\}$ is star-shaped about $c+c'$, and $rS=\{rx:x\in S\}$ is star-shaped about $rc$ for every $r\in K$.
5. If $S\subseteq E$ is star-shaped about $0$ and $r,s\in K$ satisfy $0\leq r\leq s$, then $rS\subseteq sS$.
:::

:::{prf:proof}
Let $t\in K$ with $0\leq t\leq1$.

(1) If $x$ belongs to all sets $S_i$, or to one of them, then so does $(1-t)c+tx$.

(2) An affine map satisfies $f((1-t)c+tx)=(1-t)f(c)+tf(x)$ for all $x\in E$. If $x\in S$, then the left side belongs to $f(S)$. If $x\in f^{-1}(T)$, then the right side belongs to $T$, and so $(1-t)c+tx\in f^{-1}(T)$.

(3) For $x\in S$ and $y\in T$ we have $(1-t)(c,d)+t(x,y)=((1-t)c+tx,(1-t)d+ty)\in S\times T$.

(4) The set $S+S'$ is the image of $S\times S'$ under the linear map $(x,x')\mapsto x+x'$, and $rS$ is the image of $S$ under the linear map $x\mapsto rx$. So the statements follow from (2) and (3).

(5) If $s=0$, then $r=0$, and the two sets are equal. Let $s>0$ and $x\in S$. Then $0\leq r/s\leq1$, so $(r/s)x\in S$, and $rx=s((r/s)x)\in sS$.
:::

The common centre in item (1) is needed. In the plane the union of the segments $[(0,0),(1,1)]$ and $[(1,1),(2,0)]$ is star-shaped about $(1,1)$, and the segment $[(0,0),(2,0)]$ is convex. The intersection of these two sets consists of the two points $(0,0)$ and $(2,0)$, and it is not star-shaped.

:::{prf:theorem} Convexity of the kernel
:label: thm-convexity-of-the-kernel

Let $K$ be an ordered field, let $E$ be a vector space over $K$, and let $S\subseteq E$.

1. The set $S$ is convex if and only if it is star-shaped about each of its points, that is, if and only if $\ker(S)=S$.
2. The kernel $\ker(S)$ is convex.
3. If $K=\mathbb{R}$, $E$ is a real topological vector space, and $S$ is closed, then $\ker(S)$ is closed, and $S_x$ is closed for every $x\in S$.
:::

:::{prf:proof}
(1) The scalars $a,b\geq0$ with $a+b=1$ are the pairs $(1-t,t)$ with $0\leq t\leq1$. So $S$ is convex if and only if $(1-t)c+tx\in S$ for all $c,x\in S$ and all such $t$, and this says that $S$ is star-shaped about each point $c\in S$.

(2) Let $c,c'\in\ker(S)$, let $0\leq s\leq1$, and let $q=(1-s)c+sc'$. Then $q\in S$, because $S$ is star-shaped about $c$ and $c'\in S$. Let $x\in S$ and $0\leq t\leq1$. We have to show that the point
$$
p=(1-t)q+tx=(1-t)(1-s)c+(1-t)sc'+tx
$$
belongs to $S$. Let $\beta=(1-t)s+t$. Then $0\leq\beta\leq1$ and $1-\beta=(1-t)(1-s)$. If $\beta=0$, then $t=0$ and $s=0$, and $p=c\in S$. Let $\beta>0$. The point
$$
w=\frac{(1-t)s}{\beta}c'+\frac{t}{\beta}x
$$
belongs to $S$, because $S$ is star-shaped about $c'$ and the two coefficients are nonnegative and have the sum $1$. Now $p=(1-\beta)c+\beta w$ belongs to $S$, because $S$ is star-shaped about $c$. So $q\in\ker(S)$.

(3) Let $x\in S$. For every $t\in[0,1]$ the map $y\mapsto(1-t)x+ty$ from $E$ to $E$ is continuous, so the set of all $y$ with $(1-t)x+ty\in S$ is closed. The set $S_x$ is the intersection of these sets, so it is closed. If $S$ is empty, then $\ker(S)$ is empty. Otherwise $\ker(S)$ is the intersection of the sets $S_x$ with $x\in S$ by {eq}`eq-kernel-as-intersection-of-stars`, and it is closed.
:::

:::{prf:proposition} Closure and interior of star-shaped sets
:label: prop-closure-and-interior-of-star-shaped-sets

Let $E$ be a real topological vector space, let $S\subseteq E$, and let $c\in\ker(S)$.

1. The closure $\overline{S}$ is star-shaped about $c$.
2. If $x\in\operatorname{int}(S)$ and $0<t\leq1$, then $(1-t)c+tx\in\operatorname{int}(S)$. So the set $\{c\}\cup\operatorname{int}(S)$ is star-shaped about $c$, and if $c\in\operatorname{int}(S)$, then $\operatorname{int}(S)$ is star-shaped about $c$.
3. If $c\in\operatorname{int}(\ker(S))$, then $(1-t)c+ty\in\operatorname{int}(S)$ for all $y\in\overline{S}$ and $0\leq t<1$, and $\overline{\operatorname{int}(S)}=\overline{S}$.
:::

:::{prf:proof}
(1) Let $0\leq t\leq1$. The map $g(y)=(1-t)c+ty$ from $E$ to $E$ is continuous and maps $S$ into $S$. So it maps $\overline{S}$ into $\overline{S}$.

(2) Since $t\neq0$, the map $g$ from the proof of (1) is a homeomorphism from $E$ onto $E$. So $g(\operatorname{int}(S))$ is an open subset of $E$. It is contained in $S$, because $S$ is star-shaped about $c$. Hence $g(\operatorname{int}(S))\subseteq\operatorname{int}(S)$. The other statements follow, because the point for $t=0$ is $c$, and $(1-t)c+tc=c$.

(3) If $t=0$, the point is $c\in\operatorname{int}(\ker(S))\subseteq\operatorname{int}(S)$. Let $0<t<1$ and $z=(1-t)c+ty$, and let $U$ be an open set with $c\in U\subseteq\ker(S)$. The map
$$
h\colon E\to E,\qquad h(w)=\frac{1}{1-t}(z-tw),
$$
is continuous, and $h(y)=c$. So $h^{-1}(U)$ is a neighbourhood of $y$, and there is $w\in S$ with $u=h(w)\in U$. Then $z=(1-t)u+tw$ belongs to the set $V=\{(1-t)u'+tw:u'\in U\}$. The set $V$ is open, and it is contained in $S$, because $S$ is star-shaped about every point of $U$. So $z\in\operatorname{int}(S)$. The points $(1-t)c+ty$ converge to $y$ for $t\to1$, and so $\overline{S}\subseteq\overline{\operatorname{int}(S)}$. The other inclusion is clear.
:::

The interior of a star-shaped set need not contain the centre, and it need not be star-shaped, as {prf:ref}`ex-star-shaped-sets` (2) shows. A star-shaped set in a real topological vector space is contractible by {prf:ref}`thm-star-convex-contractible` (3).

:::{prf:example} Star-shaped sets and their kernels
:label: ex-star-shaped-sets

1. Let $S\subseteq\mathbb{R}^2$ be the union of $R=[-3,3]\times[-1,1]$ and $R'=[-1,1]\times[-3,3]$. Then $\ker(S)$ is the square $Q=R\cap R'=[-1,1]\times[-1,1]$. For, a point of $Q$ belongs to the convex sets $R$ and $R'$, so its segments to the points of $R$ and of $R'$ lie in $S$. Conversely let $c=(a,b)\in S\setminus Q$. By the symmetries of $S$ we may assume that $a>1$, and then $|b|\leq1$. The points $(1-t)c+t(1,3)$ with $0\leq t<1$ have a first coordinate greater than $1$, and for $t$ near $1$ their second coordinate is greater than $1$. So they do not belong to $S$ for $t$ near $1$, and $c\notin\ker(S)$. The set $S$ is not convex, because $\ker(S)\neq S$.
2. Let $S=\{(x,y)\in\mathbb{R}^2:|y|\leq|x|\}$. If $(x,y)\in S$ and $r\in\mathbb{R}$, then $(rx,ry)\in S$, so $0\in\ker(S)$. Moreover $\ker(S)=\{0\}$. For, let $c=(a,b)\in S$ with $c\neq0$. Then $a\neq0$, and there is a number $b'\neq-b$ with $|b'|\leq|a|$. The point $(-a,b')$ belongs to $S$, but the midpoint of the segment from it to $c$ is $(0,\frac{1}{2}(b+b'))$, and it does not belong to $S$.

   The interior of $S$ is $\{(x,y):|y|<|x|\}$, and it does not contain $0$. It is not star-shaped. For, it contains no point with the first coordinate $0$. So every point $(a,b)$ of it has $a\neq0$, and the segment from $(a,b)$ to the point $(-a,0)$ of the interior contains a point with the first coordinate $0$.
:::

(sec-visibility-past-a-set)=
## Points that are visible past a set

The second notion of visibility is in a sense opposite to the first one. A set now blocks the view, and a point is visible if no point of the set is in front of it.

:::{prf:definition} Visibility past a set
:label: def-visibility-past-a-set

Let $K$ be an ordered field, let $E$ be a vector space over $K$, let $A\subseteq E$, and let $x,y\in E$. The point $y$ is *visible from* $x$ *past* $A$ if no point of $A$ lies strictly between $x$ and $y$, that is, if no point $(1-t)x+ty$ with $t\in K$ and $0<t<1$ that is different from $x$ and $y$ belongs to $A$.
:::

This relation is symmetric in $x$ and $y$, and the points $x$ and $y$ may belong to $A$. If $y$ is visible from $x$ past $A$, then it is visible from $x$ past every subset of $A$.

:::{prf:theorem} Visible points of a convex hull
:label: thm-visible-points-of-a-convex-hull

Let $K$ be an ordered field, let $E$ be a vector space over $K$, let $S\subseteq E$, and let $x\in E$ be a point with $x\notin C=\operatorname{conv}_K(S)$. Let $V$ be the set of the points of $S$ that are visible from $x$ past $C$. Let $y\in C$ be visible from $x$ past $C$.

1. If $y=\sum_{i\in I}w_ia_i$ with a finite set $I$, points $a_i\in S$, and convex weights $w_i$, then $a_i\in V$ for every $i\in I$ with $w_i>0$.
2. We have $y\in\operatorname{conv}_K(V)$.
:::

:::{prf:proof}
(1) Let $w=w_i>0$ and $a=a_i$. If $w=1$, then the other weights are $0$, and $a=y\in V$. Let $w<1$. Then $y=wa+(1-w)b$, where
$$
b=\sum_{j\neq i}\frac{w_j}{1-w}a_j
$$
belongs to $C$ by {prf:ref}`thm-convex-hull-combinations`. Suppose that $a$ is not visible from $x$ past $C$. Then there is a scalar $s$ with $0<s<1$ such that $z=(1-s)x+sa$ belongs to $C$. Substitute $a=\frac{1}{s}(z-(1-s)x)$ in the formula for $y$. With $\lambda=\frac{w(1-s)}{s}>0$ this gives
$$
y+\lambda x=\frac{w}{s}z+(1-w)b.
$$
The coefficients on the right are positive and have the sum $\frac{w}{s}+1-w=1+\lambda$. So the point
$$
p=\frac{1}{1+\lambda}y+\frac{\lambda}{1+\lambda}x
$$
is a convex combination of $z$ and $b$, and it belongs to the convex set $C$. Since $y\in C$ and $x\notin C$, we have $x\neq y$. So $p\in[x,y]$ is different from $x$ and from $y$, because $\lambda>0$. This contradicts the hypothesis that $y$ is visible from $x$ past $C$.

(2) By {prf:ref}`thm-convex-hull-combinations` the point $y$ is a convex combination of points $a_i\in S$ with weights $w_i$. We may leave out the points with the weight $0$. The remaining points belong to $V$ by (1).
:::

A convex combination of visible points need not be visible. Let $S$ consist of the points $(1,0)$, $(2,1)$, and $(2,-1)$ of the plane, and let $x=(0,0)$. The hull $C$ is the triangle of the points $(u,v)$ with $1\leq u\leq2$ and $|v|\leq u-1$. The three points of $S$ are visible from $x$ past $C$. The midpoint $(2,0)$ of the last two points is not visible, because $(1,0)$ is in front of it.

:::{prf:theorem} Number of visible points
:label: thm-number-of-visible-points

Let $E$ be a real topological vector space, let $S\subseteq E$, and suppose that $C=\operatorname{conv}_{\mathbb{R}}(S)$ is closed. Let $x\in E\setminus C$, and let $V$ be the set of the points of $S$ that are visible from $x$ past $C$. Then the vectors $v-x$ with $v\in V$ and the vectors $a-x$ with $a\in S$ span the same linear subspace $W$ of $E$. So the cardinality of $V$ is at least $\dim W$.
:::

:::{prf:proof}
Let $W'\subseteq W$ be the span of the vectors $v-x$ with $v\in V$, and let $a\in S$. The map $q(t)=(1-t)x+ta$ from $[0,1]$ to $E$ is continuous. So the set of all $t\in[0,1]$ with $q(t)\in C$ is closed. It contains $1$ and does not contain $0$, so it has a least element $t_0>0$. The point $y=q(t_0)$ belongs to $C$, and it is visible from $x$ past $C$, because the points strictly between $x$ and $y$ are the points $q(t)$ with $0<t<t_0$. By {prf:ref}`thm-visible-points-of-a-convex-hull` (2) and {prf:ref}`thm-convex-hull-combinations` the point $y$ is a convex combination $\sum_iw_iv_i$ of points $v_i\in V$. So
$$
a-x=\frac{1}{t_0}(y-x)=\frac{1}{t_0}\sum_iw_i(v_i-x)
$$
belongs to $W'$. Hence $W'=W$. By {prf:ref}`thm-existence-of-bases` the set $\{v-x:v\in V\}$ contains a basis of $W$, which has $\dim W$ elements.
:::

The set $W$ is the linear subspace with $x+W=\operatorname{aff}(S\cup\{x\})$. For example, a point outside a triangle in the plane sees at least two of the three vertices past the triangle. The hypothesis that $C$ is closed cannot be left out. If $S$ is an open disc in the plane, then every point of $S$ has points of $S$ in front of it, and no point of $S$ is visible from a point outside $S$.

(sec-krasnoselskii-theorem)=
## Krasnosel'skii's theorem

In this section $\mathbb{R}^d$ carries the inner product $\langle x,y\rangle=\sum_ix_iy_i$ and the Euclidean norm $|x|$. The *closed convex hull* of a set is the closure of its convex hull. The kernel of a nonempty set $S$ is the intersection of the sets $S_x$ with $x\in S$. For a closed set in $\mathbb{R}^d$ these sets, which need not be convex, can be replaced by their closed convex hulls.

:::{prf:theorem} Kernel and closed convex hulls
:label: thm-kernel-as-intersection-of-hulls

Let $d\geq0$, and let $S$ be a nonempty closed subset of $\mathbb{R}^d$. Then
$$
\ker(S)=\bigcap_{x\in S}\overline{\operatorname{conv}_{\mathbb{R}}(S_x)}.
$$
:::

:::{prf:proof}
By {eq}`eq-kernel-as-intersection-of-stars` the kernel is contained in the right side. Let $y$ be a point of the right side. We show that $[x,y]\subseteq S$ for every $x\in S$. Since $S$ is not empty, this implies that $y\in S$, and then that $y\in\ker(S)$.

Suppose that $x\in S$ and that $u$ is a point of $[x,y]$ with $u\notin S$. We first choose a point $v$ near $S$. For $0\leq t\leq1$ let $q(t)=(1-t)u+tx$. The set of all $t\in[0,1]$ with $q(t)\in S$ is closed, contains $1$, and does not contain $0$. Let $t_1>0$ be its least element. Let $\delta(z)$ be the distance of a point $z$ to $S$, which is a continuous function of $z$ and vanishes only on $S$ by {prf:ref}`prop-distance-to-set`. So $\delta(u)>0$, and there is $t'$ with $0<t'<t_1$ and $|q(t')-q(t_1)|<\delta(u)$. The segment $L=\{q(t):0\leq t\leq t'\}$ from $u$ to $q(t')$ is compact and does not meet $S$. By {prf:ref}`thm-extreme-values` the function $\delta$ has a least value on $L$, say at the point $v\in L$. We have $\delta(v)>0$, and
$$
\delta(v)\leq\delta(q(t'))\leq|q(t')-q(t_1)|<\delta(u),
$$
because $q(t_1)\in S$. So $v\neq u$.

There is a point $x_0\in S$ with $|v-x_0|=\delta(v)$. For, we have $d\geq1$, since $\mathbb{R}^d$ contains the different points $u$ and $v$. The set of the points of $S$ whose distance from $v$ is at most $\delta(u)$ is not empty, and it is closed and bounded, so it is compact by {prf:ref}`thm-heine-borel` (3). By {prf:ref}`prop-distance-to-compact` (1) it contains a point nearest to $v$, and this is a point of $S$ nearest to $v$. Let $e=v-x_0$. Then $|e|=\delta(v)>0$.

We claim that $\langle z-x_0,e\rangle\leq0$ for every $z\in S_{x_0}$. For $0\leq s\leq1$ the point $x_0+s(z-x_0)$ belongs to $S$, and hence
$$
|e|^2\leq|v-x_0-s(z-x_0)|^2=|e|^2-2s\langle z-x_0,e\rangle+s^2|z-x_0|^2.
$$
So $2\langle z-x_0,e\rangle\leq s|z-x_0|^2$ for $0<s\leq1$, and the claim follows for $s\to0$. The points $z\in\mathbb{R}^d$ with $\langle z-x_0,e\rangle\leq0$ form a closed convex set. It contains $S_{x_0}$, so it contains the closed convex hull of $S_{x_0}$, and in particular

$$
\langle y-x_0,e\rangle\leq0.
$$ (eq-point-in-half-space)

On the other hand, for $0\leq s\leq1$ the point $v+s(u-v)$ belongs to $L$. Its distance to $x_0$ is at least $\delta(v+s(u-v))\geq\delta(v)=|e|$. Hence
$$
|e|^2\leq|e+s(u-v)|^2=|e|^2+2s\langle u-v,e\rangle+s^2|u-v|^2,
$$
and as before we obtain $\langle u-v,e\rangle\geq0$. The points $y$, $u$, $v$, and $x$ lie on a line in this order. Precisely, $u=(1-\sigma)y+\sigma x$ with $0\leq\sigma<1$, because $u\neq x$, and $v=u+\tau(x-u)$ with $\tau>0$, because $v\neq u$. So
$$
y-u=-\frac{\sigma}{1-\sigma}(x-u)=\frac{\sigma}{(1-\sigma)\tau}(u-v),
$$
and $y-v=\kappa(u-v)$ with $\kappa=1+\frac{\sigma}{(1-\sigma)\tau}\geq1$. Therefore
$$
\langle y-x_0,e\rangle=\langle y-v,e\rangle+\langle v-x_0,e\rangle=\kappa\langle u-v,e\rangle+|e|^2\geq|e|^2>0.
$$
This contradicts {eq}`eq-point-in-half-space`. So $[x,y]\subseteq S$ for every $x\in S$.
:::

:::{prf:theorem} Krasnosel'skii's theorem
:label: thm-krasnoselskii

Let $d\geq0$, and let $S$ be a nonempty compact subset of $\mathbb{R}^d$. Then $S$ is star-shaped if and only if for any $d+1$ points $x_0,\dots,x_d$ of $S$, not necessarily different, there is a point $y\in S$ such that $x_0,\dots,x_d$ are visible from $y$ within $S$.
:::

:::{prf:proof}
If $S$ is star-shaped, then every point $y\in\ker(S)$ has the required property for all $x_0,\dots,x_d$.

Conversely, suppose that the condition holds. For $x\in S$ let $C_x$ be the closed convex hull of $S_x$. It is convex, because the closure of a convex set is convex by {prf:ref}`prop-interior-and-closure-of-convex-sets` (1). The set $S$ is bounded by {prf:ref}`prop-bounded-sets` (4), so there is $r\geq0$ such that $S$ is contained in the closed ball $B$ with the centre $0$ and the radius $r$. The ball $B$ is compact by {prf:ref}`thm-heine-borel` (3) if $d\geq1$, and it is a single point if $d=0$. It is convex and closed, and $S_x\subseteq S\subseteq B$. So $C_x\subseteq B$, and $C_x$ is compact as a closed subset of $B$.

Let $I=S\times\{0,\dots,d\}$, and for $i=(x,j)\in I$ let $F_i=C_x$. The set $I$ has at least $d+1$ elements, because $S$ is not empty. Any $d+1$ of the sets $F_i$ are the sets $C_{x_0},\dots,C_{x_d}$ for some points $x_0,\dots,x_d\in S$, not necessarily different. By hypothesis there is $y\in S$ from which these points are visible within $S$. Then $y\in S_{x_k}\subseteq C_{x_k}$ for all $k$. So every $d+1$ of the compact convex sets $F_i$ have a common point. By {prf:ref}`thm-helly-compact` the intersection of all sets $C_x$ is not empty. The set $S$ is closed by {prf:ref}`thm-compact-sets-hausdorff` (2), so this intersection is $\ker(S)$ by {prf:ref}`thm-kernel-as-intersection-of-hulls`. A point of $\ker(S)$ is a point of $S$ about which $S$ is star-shaped.
:::

The next two examples show that the number $d+1$ cannot be replaced by $d$ for $d\geq1$, and that compact sets cannot be replaced by closed sets, not even if any finite number of points are visible from a common point.

:::{prf:example} Boundary of a simplex
:label: ex-number-in-krasnoselskiis-theorem

Let $d\geq1$, let $p_0,\dots,p_d$ be affinely independent points of $\mathbb{R}^d$, and let $T$ be their convex hull. The points $p_0,\dots,p_d$ form an affine basis of $\mathbb{R}^d$ by {prf:ref}`prop-affine-independence-and-dimension` (3). Let $\lambda_0,\dots,\lambda_d$ be the barycentric coordinates, so that $T$ is the set of the points $x$ with $\lambda_i(x)\geq0$ for all $i$. For $0\leq i\leq d$ let $F_i=\{x\in T:\lambda_i(x)=0\}$, and let $S=F_0\cup\dots\cup F_d$. For $d=2$ this is the union of the three sides of a triangle.

The set $F_i$ is the convex hull of the points $p_j$ with $j\neq i$. It is the image of the compact set of convex weights under a continuous map, so $S$ is compact.

Any $d$ points $x_1,\dots,x_d$ of $S$ are visible from a common point of $S$ within $S$. For, let $x_k\in F_{i_k}$. There is an index $j$ that is different from $i_1,\dots,i_d$. The point $p_j$ belongs to all the convex sets $F_{i_k}$, and so $[p_j,x_k]\subseteq F_{i_k}\subseteq S$ for all $k$.

But $S$ is not star-shaped. For, let $c\in S$, and let $Z$ be the set of the indices $i$ with $\lambda_i(c)=0$. The set $Z$ is not empty, and it does not contain all indices, because $\sum_i\lambda_i(c)=1$. Let $x$ be the convex combination of the points $p_i$ with $i\in Z$ with equal weights. Then $\lambda_i(x)=0$ for $i\notin Z$, so $x\in S$. All barycentric coordinates of the midpoint of $c$ and $x$ are positive, so this midpoint does not belong to $S$. Hence $c\notin\ker(S)$.
:::

:::{prf:example} A closed set with an empty kernel
:label: ex-closed-set-without-kernel

For every integer $n\geq0$ let
$$
A_n=\{(x,y)\in\mathbb{R}^2:0\leq x-n\leq y+1\},\qquad T_n=\{(x,y)\in A_n:y\leq0\}.
$$
The set $A_n$ is convex, and $T_n$ is the triangle with the vertices $p_n=(n,-1)$, $(n,0)$, and $(n+1,0)$. Let $H=\{(x,y):y\geq0\}$, and let $S$ be the union of $H$ and all triangles $T_n$, a half-plane with infinitely many pits. The set $S$ is closed, because every bounded set meets only finitely many of the triangles. It contains all sets $A_n$.

For any finite number of points of $S$ there is a point of $S$ from which they are visible within $S$. For, let $N\geq0$ be an integer such that each of the points belongs to $H$ or to a triangle $T_n$ with $n\leq N$. The point $(N,N)$ belongs to $H$ and to $A_n$ for all $n\leq N$. The sets $H$ and $A_n$ are convex and contained in $S$, so the given points are visible from $(N,N)$ within $S$.

But $\ker(S)$ is empty. For, let $c=(a,b)\in S$, and let $n\geq0$ be an integer with $n>a$. The point $(1-t)p_n+tc$ has the coordinates $x=n-t(n-a)$ and $y=-1+t(b+1)$. For small $t>0$ we have $y<0$, $x<n$, and $x>n+y$, since the last inequality says that $t(n-a)+t(b+1)<1$. A point of $T_m$ with $m\geq n$ satisfies $x\geq n$, and a point of $T_m$ with $m\leq n-1$ satisfies $x\leq m+y+1\leq n+y$. So for small $t>0$ the point does not belong to $S$, and $p_n$ is not visible from $c$ within $S$.
:::

% history

A survey of star-shaped sets by Hansen, Herburt, Martini, and Moszyńska appeared in 2020. According to it the kernel was defined by Brunn, and it states the convexity of the kernel without a proof (Section 4, p. 1005 of {cite}`HansenHerburtMartiniMoszynska2020`). It treats sets in $\mathbb{R}^d$. The definitions of star-shaped sets, of visibility within a set, and of the kernel on this page extend those of the survey to vector spaces over ordered fields.

{prf:ref}`thm-krasnoselskii` is due to Krasnosel'skii, in a paper of 1946 (p. 35 and the references of {cite}`Borwein1977`). The hypothesis there is that any $d+1$ points of the frontier of a bounded closed set are visible from a common point of the set, and the conclusion is that all points of the frontier are visible from a common point (Theorem 2 of {cite}`Krasnoselskii1946`). The survey states it in the form given here, and says that its proof relies on Helly's theorem and that the compactness cannot be dropped (Section 6, pp. 1013–1014 of {cite}`HansenHerburtMartiniMoszynska2020`). For theorems of this type it mentions that the sets whose intersection is the kernel need not be convex, and that this difficulty is usually overcome by representing the kernel as the intersection of their closed convex hulls (Section 6, p. 1013 of {cite}`HansenHerburtMartiniMoszynska2020`). {prf:ref}`thm-kernel-as-intersection-of-hulls` is a representation of this kind. Borwein proved in 1977 that the theorems of Helly and Krasnosel'skii are equivalent {cite:p}`Borwein1977`.

We have not established where {prf:ref}`thm-visible-points-of-a-convex-hull`, {prf:ref}`thm-number-of-visible-points`, and {prf:ref}`thm-kernel-as-intersection-of-hulls` were first stated.

% formalisation-note

In Mathlib star-shaped sets are called star-convex. They are treated in the file `Mathlib/Analysis/Convex/Star.lean`, by Yaël Dillies, and in `Mathlib/Geometry/Convex/Star.lean` for abstract convex spaces. Visibility past a set is the predicate `IsVisible` of the file `Mathlib/Analysis/Convex/Visible.lean`, by Yaël Dillies, which contains the two theorems on visible points. The library Tau Ceti adds the convexity of the kernel and the inclusion of dilates in `TauCeti/Analysis/Convex/Star.lean`, and for seminormed spaces the first statement of {prf:ref}`prop-closure-and-interior-of-star-shaped-sets` (3) in `TauCeti/Analysis/Normed/Module/Convex.lean`. The other statements of this proposition, {prf:ref}`thm-kernel-as-intersection-of-hulls`, and {prf:ref}`thm-krasnoselskii` were not found in the two libraries.
