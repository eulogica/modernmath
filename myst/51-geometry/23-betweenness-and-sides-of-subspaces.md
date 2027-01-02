(sec-betweenness-and-sides)=
# Betweenness, sides of affine subspaces, and polygons

A point of an affine space over an ordered field lies between two other points if it lies on the segment that joins them. Many facts that one sees in a drawing are statements on this relation. For example, a line divides the rest of a plane into two sides, and two points outside the line are on different sides if and only if the line has a point between them. In an axiomatic treatment of geometry some of these statements are axioms. Here they are derived from the order of the field.

Let, for example, $S$ be the line $\{x\in\mathbb{R}^3:x_1=x_2=0\}$. The points $(1,0,0)$ and $(2,0,5)$ are on the same side of $S$, and $(1,0,0)$ and $(-1,0,0)$ are on opposite sides. The points $(1,0,0)$ and $(0,1,0)$ are neither on the same side nor on opposite sides. Two points outside $S$ are on the same side of $S$ if and only if their projections to the plane with the coordinates $x_1$ and $x_2$ are on the same ray. A hyperplane is the only kind of subspace that has just two sides.

This page contains the following statements.

* {prf:ref}`def-betweenness`, {prf:ref}`prop-rules-for-betweenness`, and {prf:ref}`prop-collinear-points-and-betweenness`: betweenness, its rules, and collinear points.
* {prf:ref}`def-points-in-order` and {prf:ref}`thm-points-in-order-on-a-line`: finitely many points in order on a line.
* {prf:ref}`prop-crossing-segments-in-a-triangle`: segments from two vertices of a triangle to the opposite sides meet.
* {prf:ref}`def-sides-of-an-affine-subspace` and {prf:ref}`prop-description-of-sides`: points on the same side and on opposite sides of an affine subspace, and a description by the quotient by its direction.
* {prf:ref}`thm-sides-of-an-affine-subspace`: being on the same side is an equivalence relation, and a hyperplane has two sides.
* {prf:ref}`prop-opposite-sides-and-betweenness` and {prf:ref}`cor-pasch-axiom`: sides and betweenness, and Pasch's axiom.
* {prf:ref}`prop-sides-of-the-faces-of-a-simplex`: sides of the faces of a simplex and signs of barycentric coordinates.
* {prf:ref}`def-polygon` and {prf:ref}`prop-nondegenerate-polygons`: polygons.

Throughout, $K$ is an ordered field, and $P$ is an affine space over a vector space $V$ over $K$ ({prf:ref}`def-affine-space`). The letters $p$, $q$, $x$, $y$, and $z$ stand for points of $P$. Affine combinations of points are those of {prf:ref}`def-affine-combination`, and $\operatorname{aff}(X)$ is the affine span of a set $X\subseteq P$ ({prf:ref}`prop-affine-span`). Two vectors $u$ and $v$ are on the same ray if $u=0$, or $v=0$, or $v=cu$ for some $c\in K$ with $c>0$ ({prf:ref}`def-ray`).

(sec-betweenness)=
## Betweenness

:::{prf:definition} Betweenness
:label: def-betweenness

The *segment* with the end points $p$ and $q$ is the set

$$
[p,q]=\{p+t(q-p):t\in K,\ 0\le t\le1\}.
$$

A point $x$ is *weakly between* $p$ and $q$ if $x\in[p,q]$. It is *strictly between* $p$ and $q$ if moreover $x\ne p$ and $x\ne q$.
:::

For Euclidean affine spaces this is the notion of {prf:ref}`def-euclidean-lines`, where the word *between* alone means *weakly between*. If $P=V$, then a subset of $P$ is convex ({prf:ref}`def-convex-set`) if and only if it contains every point that is weakly between two of its points.

:::{prf:proposition} Rules for betweenness
:label: prop-rules-for-betweenness

1. Let $P=K$. Then $x$ is weakly between $p$ and $q$ if and only if $p\le x\le q$ or $q\le x\le p$.
1. Let $f$ be an affine map from $P$ to an affine space over $K$. If $x$ is weakly between $p$ and $q$, then $f(x)$ is weakly between $f(p)$ and $f(q)$. If $f$ is injective, the converse holds, and $x$ is strictly between $p$ and $q$ if and only if $f(x)$ is strictly between $f(p)$ and $f(q)$.
1. The point $x$ is weakly between $p$ and $q$ if and only if it is weakly between $q$ and $p$. It is strictly between $p$ and $q$ if and only if $p\ne q$ and $x=p+t(q-p)$ with $0<t<1$.
1. If $x$ is weakly between $p$ and $y$, and $y$ is weakly between $p$ and $x$, then $x=y$.
1. If $y$ is weakly between $p$ and $q$, and $x$ is weakly between $p$ and $y$, then $x$ is weakly between $p$ and $q$, and $y$ is weakly between $x$ and $q$. If moreover $x$ is strictly between $p$ and $y$, then $x$ is strictly between $p$ and $q$.
1. Let $x\ne y$. If $x$ is weakly between $p$ and $y$, and $y$ is weakly between $x$ and $q$, then $x$ and $y$ are weakly between $p$ and $q$. If moreover $x\ne p$, then $x$ is strictly between $p$ and $q$.
1. The midpoint $p+\frac12(q-p)$ is weakly between $p$ and $q$, and it is strictly between them if and only if $p\ne q$. The point $x$ is weakly between $p$ and the reflected point $x+(x-p)$.
:::

:::{prf:proof}
(1) The points of $[p,q]$ are the elements $(1-t)p+tq$ with $0\le t\le1$. If $p\le q$, then $p\le(1-t)p+tq\le q$. Conversely, if $p<q$ and $p\le x\le q$, then $x=p+t(q-p)$ for $t=(x-p)/(q-p)$, and $0\le t\le1$. For $p=q$ the assertion is clear, and for $q\le p$ we use that $(1-t)p+tq=q+(1-t)(p-q)$.

(2) We have $f(p+t(q-p))=f(p)+t(f(q)-f(p))$. If $f$ is injective and this point is equal to $f(x)$, then $x=p+t(q-p)$.

(3) This follows from $p+t(q-p)=q+(1-t)(p-q)$. If $p\ne q$, then $p+t(q-p)$ is equal to $p$ only for $t=0$, and it is equal to $q$ only for $t=1$. If $p=q$, then $[p,q]=\{p\}$ and no point is strictly between $p$ and $q$.

(4)–(6) In (4), if $x=p$ or $y=p$, then $x=y=p$. In (5) all points are equal to $p$ if $p=q$. In all other cases there are two distinct points among the given ones such that all the points lie on the line $L$ through these two: the points $p$ and $y$ in (4), $p$ and $q$ in (5), and $x$ and $y$ in (6), since $y\ne p$ and $x\ne q$ there. In (6) we use that $y=p$ would give $x=p=y$, and that $x=q$ would give $y=x$, so that $p=x+c(y-x)$ and $q=x+d(y-x)$ for some $c,d\in K$. If $a$ and $b$ are two distinct points of $L$, then $r\mapsto a+r(b-a)$ is an injective affine map from $K$ onto $L$ ({prf:ref}`prop-affine-independence-and-dimension`(4)). By (2) it is enough to prove the assertions for $P=K$. The map $r\mapsto-r$ is affine, too. So we may suppose that $p\le x$ in (4), $p\le q$ in (5), and $x<y$ in (6).

In (4) we have $p<x$ and $y\ne p$. Since $y$ is weakly between $p$ and $x$, this gives $p<y\le x$. Since $x$ is weakly between $p$ and $y$, we also have $x\le y$, and so $x=y$. In (5) we have $p\le y\le q$ and $p\le x\le y$, so that $x\le q$ and $x\le y\le q$. If $p<x<y$, then $p<x<q$. In (6) the conditions give $p\le x<y$ and $x<y\le q$. So $p\le x<y\le q$, and if $x\ne p$, then $p<x<q$.

(7) The first assertion is the case $t=\frac12$ of (3). For the second one, $x=p+\frac12(q-p)$ for $q=x+(x-p)$.
:::

:::{prf:proposition} Collinear points
:label: prop-collinear-points-and-betweenness

1. Three points are collinear if and only if at least one of them is weakly between the other two. So if $(p,q,x)$ is affinely independent, then none of the three points is weakly between the other two.
1. The point $x$ is weakly between $p$ and $q$ if and only if the vectors $x-p$ and $q-x$ are on the same ray.
1. If $x-p$ and $y-p$ are on the same ray, then $x$ is weakly between $p$ and $y$, or $y$ is weakly between $p$ and $x$.
:::

:::{prf:proof}
(1) If $x\in[p,q]$, then $x\in\operatorname{aff}(\{p,q\})$, and the points are collinear. Conversely, let $p$, $q$, and $x$ be collinear. If $p=q$, then $p$ is weakly between $q$ and $x$. If $p\ne q$, then $x=p+r(q-p)$ for some $r\in K$. By {prf:ref}`prop-rules-for-betweenness`(2) we may replace $p$, $q$, and $x$ by the elements $0$, $1$, and $r$ of $K$. One of these three elements is neither the least one nor the greatest one, or two of them are equal. The assertion follows from item (1) of the same proposition.

(2) If $x=p+t(q-p)$ with $0\le t\le1$, then $x-p=t(q-p)$ and $q-x=(1-t)(q-p)$. These vectors are on the same ray, because $t\ge0$ and $1-t\ge0$. Conversely, if $x=p$ or $x=q$, then $x\in[p,q]$. Otherwise let $q-x=c(x-p)$ with $c>0$. Then $q-p=(1+c)(x-p)$ and $x=p+(1+c)^{-1}(q-p)$.

(3) If $x=p$, then $x\in[p,y]$, and if $y=p$, then $y\in[p,x]$. Otherwise let $y-p=c(x-p)$ with $c>0$. If $c\le1$, then $y\in[p,x]$. If $c\ge1$, then $x=p+c^{-1}(y-p)\in[p,y]$.
:::

:::{prf:definition} Points in order
:label: def-points-in-order

Let $n\ge1$. Points $p_1,\dots,p_n$ are *weakly in order* if $p_j$ is weakly between $p_i$ and $p_k$ whenever $1\le i<j<k\le n$. They are *strictly in order* if they are moreover distinct.
:::

One and two points are always weakly in order. If $p_1,\dots,p_n$ are strictly in order, then $p_j$ is strictly between $p_i$ and $p_k$ for $i<j<k$, and for $n\ge3$ this condition implies that the points are distinct.

:::{prf:theorem} Points in order on a line
:label: thm-points-in-order-on-a-line

Let $n\ge1$ and $p_1,\dots,p_n\in P$.

1. The points $p_1,\dots,p_n$ are weakly in order if and only if there are points $p,q\in P$ and elements $t_1\le\dots\le t_n$ of $K$ with $p_i=p+t_i(q-p)$ for all $i$. In this case one can take $p=p_1$, $q=p_n$, and $0\le t_i\le1$ for all $i$.
1. Let $n\ge2$. The points $p_1,\dots,p_n$ are strictly in order if and only if there are points $p\ne q$ and elements $t_1<\dots<t_n$ with the same property, and again one can take $p=p_1$ and $q=p_n$.
1. Let $n\ge2$. Every set of $n$ distinct points on a line can be numbered in exactly two ways such that the points are strictly in order. If $p_1,\dots,p_n$ is one of them, then $p_n,\dots,p_1$ is the other one.
:::

:::{prf:proof}
(1) Let $p$, $q$, and $t_1\le\dots\le t_n$ be given. By {prf:ref}`prop-rules-for-betweenness`(1) the elements $t_i$ of $K$ are weakly in order, and the affine map $r\mapsto p+r(q-p)$ preserves this by item (2) of that proposition. Conversely, let $p_1,\dots,p_n$ be weakly in order. If $p_1=p_n$, then all points are equal to $p_1$, and we take $t_i=0$. Let $p_1\ne p_n$. Since $p_i\in[p_1,p_n]$, there is exactly one $t_i\in K$ with $p_i=p_1+t_i(p_n-p_1)$, and $0\le t_i\le1$, $t_1=0$, and $t_n=1$. Let $1<i<j\le n$. Then $p_i$ is weakly between $p_1$ and $p_j$. The map $r\mapsto p_1+r(p_n-p_1)$ is injective, so $t_i$ is weakly between $0$ and $t_j$, and hence $t_i\le t_j$.

(2) If $p\ne q$, then $r\mapsto p+r(q-p)$ is injective. So the points $p_i$ are distinct if and only if the elements $t_i$ are distinct. If $p_1,\dots,p_n$ are distinct, then $p_1\ne p_n$ since $n\ge2$. The assertion follows from (1).

(3) Let $X$ be a set of $n$ points on a line $L$, and let $a$ and $b$ be two distinct points of $L$. Every $x\in L$ has a unique representation $x=a+r(x)(b-a)$ with $r(x)\in K$. By (2) the points of $X$ are strictly in order if they are numbered such that $r(x)$ increases, and also if they are numbered such that $r(x)$ decreases. These two numberings are different, because $n\ge2$. Let $p_1,\dots,p_n$ be any numbering of $X$ for which the points are strictly in order, and let $p_i=p_1+t_i(p_n-p_1)$ with $t_1<\dots<t_n$ as in (2). Then $r(p_i)=r(p_1)+t_i(r(p_n)-r(p_1))$, and $r(p_n)\ne r(p_1)$. So the sequence $r(p_1),\dots,r(p_n)$ is increasing or decreasing.
:::

:::{prf:proposition} Crossing segments in a triangle
:label: prop-crossing-segments-in-a-triangle

Let $(a,b,c)$ be a triangle in $P$, that is, a $2$-simplex. Let $x$ be strictly between $b$ and $c$, and let $y$ be strictly between $a$ and $c$. The lines $\operatorname{aff}(\{a,x\})$ and $\operatorname{aff}(\{b,y\})$ have exactly one common point $z$. It is strictly between $a$ and $x$ and strictly between $b$ and $y$.
:::

:::{prf:proof}
Let $x=(1-s)b+sc$ and $y=(1-t)a+tc$ with $0<s,t<1$. The points of the two lines are

$$
\begin{aligned}
(1-u)a+ux&=(1-u)a+u(1-s)b+usc,\\
(1-v)b+vy&=v(1-t)a+(1-v)b+vtc
\end{aligned}
$$

with $u,v\in K$. Since $(a,b,c)$ is affinely independent, two such points are equal if and only if the coefficients agree ({prf:ref}`prop-criteria-for-affine-independence`(2)), that is,

$$
1-u=v(1-t),\qquad us=vt.
$$

The equation for the coefficients of $b$ follows from these two, because the sum of the coefficients is $1$. The first equation gives $u=1-v(1-t)$, and then the second one becomes $s=v(t+s(1-t))$. So the only solution is $v=s/d$ and $u=t/d$ with $d=s+t-st$. We have $d-s=t(1-s)>0$ and $d-t=s(1-t)>0$. So $0<u<1$ and $0<v<1$. We have $a\ne x$ and $b\ne y$, because $(a,b,c)$ is affinely independent, and the assertion follows from {prf:ref}`prop-rules-for-betweenness`(3).
:::

(sec-sides-of-an-affine-subspace)=
## Sides of an affine subspace

:::{prf:definition} Sides of an affine subspace
:label: def-sides-of-an-affine-subspace

Let $S$ be an affine subspace of $P$. The points $x$ and $y$ are *weakly on the same side* of $S$ if there are $p,q\in S$ such that the vectors $x-p$ and $y-q$ are on the same ray. They are *weakly on opposite sides* of $S$ if there are $p,q\in S$ such that $x-p$ and $q-y$ are on the same ray.

If moreover $x\notin S$ and $y\notin S$, then $x$ and $y$ are *on the same side* or *on opposite sides* of $S$, respectively.
:::

If $S$ is empty, then no two points are on the same side or on opposite sides of $S$, not even weakly. If $x\in S$, then $x$ and every point $y$ are weakly on the same side and weakly on opposite sides of $S$. The relations are symmetric in $x$ and $y$.

:::{prf:proposition} Description of sides
:label: prop-description-of-sides

Let $S$ be a nonempty affine subspace of $P$ with the direction $W$, and let $\pi\colon V\to V/W$ be the canonical map. For $x\in P$ let $\bar x=\pi(x-o)$ with $o\in S$.

1. The vector $\bar x\in V/W$ does not depend on the choice of $o\in S$, and $\bar x=0$ if and only if $x\in S$.
1. The points $x$ and $y$ are weakly on the same side of $S$ if and only if $\bar x$ and $\bar y$ are on the same ray, and they are weakly on opposite sides if and only if $\bar x$ and $-\bar y$ are on the same ray.
1. Let $x\notin S$ and $p\in S$. The point $y$ is weakly on the same side of $S$ as $x$ if and only if $y=q+t(x-p)$ for some $q\in S$ and $t\ge0$. The points $x$ and $y$ are on the same side if and only if this holds with $t>0$. They are weakly on opposite sides, or on opposite sides, if and only if it holds with $t\le0$, or with $t<0$.
1. The points $x$ and $y$ are both weakly on the same side and weakly on opposite sides of $S$ if and only if $x\in S$ or $y\in S$. So they are never both on the same side and on opposite sides.
1. Let $f$ be an injective affine map from $P$ to an affine space over $K$. Then $x$ and $y$ are on the same side of $S$ if and only if $f(x)$ and $f(y)$ are on the same side of $f(S)$. The same holds for opposite sides and for the two weak relations.
1. Let $P=V$ and $x\notin S$. The set of all points $y$ such that $x$ and $y$ are on the same side of $S$ is convex, and so are the corresponding sets for the other three relations. If $K=\mathbb{R}$ and $V$ is a topological vector space, these four sets are connected.
:::

:::{prf:proof}
(1) For $o,o'\in S$ we have $(x-o)-(x-o')=o'-o\in W$. Moreover $x\in S=o+W$ if and only if $x-o\in W$.

(2) If $x-p$ and $y-q$ are on the same ray, then so are their images $\bar x$ and $\bar y$. Conversely, let $\bar x$ and $\bar y$ be on the same ray. If $\bar x=0$, then $x\in S$, and we take $p=x$ and any $q\in S$. The case $\bar y=0$ is similar. Otherwise let $\bar y=c\bar x$ with $c>0$, and let $p\in S$. The vector $w=(y-p)-c(x-p)$ belongs to $W$. So $q=p+w$ belongs to $S$, and $y-q=c(x-p)$. The second assertion is proved in the same way, with $\bar y=-c\bar x$ and $q-y=c(x-p)$.

(3) Let $y=q+t(x-p)$ with $q\in S$. Then $\bar y=t\bar x$ and $\bar x\ne0$. So $y\notin S$ if and only if $t\ne0$, and by (2) the relations hold as stated. Conversely, if $x$ and $y$ are weakly on the same side, then $\bar y=t\bar x$ for some $t\ge0$ by (2), and $q=y+(-t)(x-p)$ belongs to $S$ since $\bar q=\bar y-t\bar x=0$. If they are weakly on opposite sides, the same argument gives $t\le0$.

(4) If $x\in S$ or $y\in S$, then one of the vectors $\bar x$ and $\bar y$ is $0$, and both relations hold. If $x\notin S$ and both relations hold, then $\bar y=t\bar x$ with $t\ge0$ and $\bar y=t'\bar x$ with $t'\le0$ by (3). Since $\bar x\ne0$, we get $t=t'=0$ and $y\in S$.

(5) The linear part of $f$ is injective and maps $W$ onto the direction of $f(S)$. So vectors $u,v\in V$ are on the same ray if and only if $\vec f(u)$ and $\vec f(v)$ are, and the assertion follows from the definition, because every point of $f(S)$ is $f(p)$ for exactly one $p\in S$.

(6) Let $T$ be one of the sets of all $t\in K$ with $t\ge0$, $t>0$, $t\le0$, or $t<0$. By (3) the set in question is $\{q+t(x-p):q\in S,\ t\in T\}$. It is convex, because $S$ and $T$ are convex and $(q,t)\mapsto q+t(x-p)$ is linear. It is not empty. In a real topological vector space a nonempty convex set is path-connected, and so it is connected ({prf:ref}`prop-path-connected-spaces`(1)).
:::

:::{prf:theorem} Sides of an affine subspace
:label: thm-sides-of-an-affine-subspace

Let $S$ be a nonempty affine subspace of $P$ with the direction $W$.

1. Being on the same side of $S$ is an equivalence relation on $P\setminus S$. Its classes are the *sides* of $S$. They correspond to the rays of $V/W$.
1. Let $x$, $y$, and $z$ be points of $P\setminus S$. If $x$ and $y$ are on opposite sides of $S$, and $y$ and $z$ are on opposite sides, then $x$ and $z$ are on the same side. If $x$ and $y$ are on the same side, and $y$ and $z$ are on opposite sides, then $x$ and $z$ are on opposite sides.
1. Let $\dim V/W=1$, so that $S$ is a hyperplane. Then $S$ has exactly two sides, and two points of $P\setminus S$ are on opposite sides if and only if they are not on the same side. If $\varphi$ is a linear form on $V$ with the kernel $W$ and $o\in S$, then the two sides are $\{x:\varphi(x-o)>0\}$ and $\{x:\varphi(x-o)<0\}$.
1. If $\dim V/W\ge2$, then $S$ has infinitely many sides.
:::

:::{prf:proof}
We use the vectors $\bar x\in V/W$ of {prf:ref}`prop-description-of-sides`. For $x,y\in P\setminus S$ they are different from $0$. By items (1) and (2) of that proposition, $x$ and $y$ are on the same side if and only if $\bar y=c\bar x$ for some $c>0$, and on opposite sides if and only if $\bar y=c\bar x$ for some $c<0$. This implies (1) and (2), because products of positive elements are positive, the product of two negative elements is positive, and the product of a positive and a negative element is negative. Every vector of $V/W$ is $\bar x$ for some $x\in P$, and so every ray belongs to a side.

(3) The linear form $\varphi$ gives an isomorphism from $V/W$ to $K$, which maps $\bar x$ to $\varphi(x-o)$. So for $x,y\notin S$ we have $\bar y=c\bar x$ with $c=\varphi(y-o)/\varphi(x-o)$, and $c>0$ if and only if the two values have the same sign. Both signs occur, because $\varphi$ is surjective.

(4) Let $u$ and $v$ be linearly independent vectors of $V/W$. The vectors $u+cv$ with $c\in K$ lie on pairwise different rays, and $K$ is infinite.
:::

:::{prf:proposition} Sides and betweenness
:label: prop-opposite-sides-and-betweenness

Let $S$ be an affine subspace of $P$.

1. The points $x$ and $y$ are weakly on opposite sides of $S$ if and only if there is a point $p\in S$ that is weakly between $x$ and $y$.
1. Let $x\notin S$ and $y\notin S$. They are on opposite sides of $S$ if and only if there is a point $p\in S$ that is strictly between $x$ and $y$. There is at most one such point.
1. Let $x\notin S$, and let $p\in S$ be strictly between $x$ and $y$. Then $y\notin S$, and $x$ and $y$ are on opposite sides of $S$.
1. Let $p\in S$ and $x\notin S$. The point $p+t(x-p)$ is on the same side of $S$ as $x$ if $t>0$, and on the opposite side if $t<0$.
:::

:::{prf:proof}
(1) If $p\in S$ is weakly between $x$ and $y$, then $x-p$ and $p-y$ are on the same ray by {prf:ref}`prop-collinear-points-and-betweenness`(2). So $x$ and $y$ are weakly on opposite sides. Conversely, suppose that they are weakly on opposite sides. If $x\in S$ or $y\in S$, we take $p=x$ or $p=y$. Otherwise $S$ is not empty, and $\bar y=-c\bar x$ for some $c>0$ in the notation of {prf:ref}`prop-description-of-sides`. Let $p=x+(1+c)^{-1}(y-x)$. Then $p$ is weakly between $x$ and $y$, and $(1+c)\bar p=c\bar x+\bar y=0$, so that $p\in S$.

(2) The first assertion follows from (1), because the points of $S$ are different from $x$ and $y$. If $p$ and $q$ were two points of $S$ on the line through $x$ and $y$, then $x$ would belong to $\operatorname{aff}(\{p,q\})\subseteq S$.

(3) If $y\in S$, then the line through $p$ and $y$ is contained in $S$, and it contains $x$. This is impossible. So the assertion follows from (2).

(4) This is the case $q=p$ of {prf:ref}`prop-description-of-sides`(3).
:::

:::{prf:corollary} Pasch's axiom
:label: cor-pasch-axiom

Let $S$ be a hyperplane of $P$, that is, a nonempty affine subspace whose direction has codimension $1$ in $V$, and let $a,b,c\in P\setminus S$. The hyperplane $S$ either has a common point with exactly two of the segments $[a,b]$, $[b,c]$, and $[c,a]$, or with none of them.
:::

:::{prf:proof}
By {prf:ref}`prop-opposite-sides-and-betweenness`(1) the hyperplane $S$ meets a segment whose end points are not in $S$ if and only if the end points are on opposite sides of $S$. By {prf:ref}`thm-sides-of-an-affine-subspace`(3) there are two sides. If $a$, $b$, and $c$ are on one side, then $S$ meets none of the segments. Otherwise two of the points are on one side and the third one is on the other side, and $S$ meets exactly the two segments that end in the third point.
:::

In the plane this says that a line that enters a triangle through one of the edges, and that does not contain a vertex, leaves the triangle through exactly one of the other two edges.

:::{prf:proposition} Sides of the faces of a simplex
:label: prop-sides-of-the-faces-of-a-simplex

Let $n\ge1$, and let $(p_0,\dots,p_n)$ be an $n$-simplex in $P$. For $0\le i\le n$ let $S_i$ be the affine span of the vertices $p_j$ with $j\ne i$. Let $x=\sum_jw_jp_j$ and $y=\sum_jw_j'p_j$ with $\sum_jw_j=\sum_jw_j'=1$.

1. The points $x$ and $y$ are on the same side of $S_i$ if and only if $w_iw_i'>0$, and they are on opposite sides if and only if $w_iw_i'<0$. They are weakly on the same side if and only if $w_iw_i'\ge0$, and weakly on opposite sides if and only if $w_iw_i'\le0$. We have $x\in S_i$ if and only if $w_i=0$.
1. The point $x$ belongs to the closed simplex $[p_0,\dots,p_n]$ if and only if, for every $i$, it is weakly on the same side of $S_i$ as $p_i$. It belongs to the open simplex if and only if, for every $i$, it is on the same side of $S_i$ as $p_i$.
1. If $n=1$, then the closed simplex $[p_0,p_1]$ is the set of the points that are weakly between $p_0$ and $p_1$, and the open simplex is the set of the points that are strictly between them.
:::

:::{prf:proof}
(1) Let $W_i$ be the direction of $S_i$, and let $o$ be a vertex different from $p_i$. Then $x-o=\sum_jw_j(p_j-o)$, and $p_j-o\in W_i$ for $j\ne i$. So $\bar x=w_i\bar p_i$ in $V/W_i$, and in the same way $\bar y=w_i'\bar p_i$. The point $p_i$ is not in $S_i$, because the simplex is affinely independent ({prf:ref}`prop-criteria-for-affine-independence`). So $\bar p_i\ne0$, and the assertions follow from items (1) and (2) of {prf:ref}`prop-description-of-sides`.

(2) For $y=p_i$ we have $w_i'=1$. By (1) the condition for $i$ says that $w_i\ge0$, or that $w_i>0$.

(3) We have $w_0p_0+w_1p_1=p_0+w_1(p_1-p_0)$ for $w_0+w_1=1$. So the assertion follows from the definitions and from {prf:ref}`prop-rules-for-betweenness`(3).
:::

(sec-polygons-in-affine-spaces)=
## Polygons

:::{prf:definition} Polygons
:label: def-polygon

Let $n\ge1$. A *polygon* with $n$ vertices, or an *$n$-gon*, in $P$ is a family $(p_i)_{i\in\mathbb{Z}/n\mathbb{Z}}$ of points of $P$, its *vertices*. The segments $[p_i,p_{i+1}]$ are its *edges*, and the union of the edges is its *boundary*. The polygon has *nondegenerate edges* if $p_i\ne p_{i+1}$ for all $i$. It has *nondegenerate vertices* if $(p_i,p_{i+1},p_{i+2})$ is affinely independent for all $i$.
:::

So the vertices of a polygon are numbered, and they need not lie in a plane. Two edges may intersect, and vertices may coincide. Nondegenerate vertices exclude that the polygon goes straight on at a vertex or turns back.

:::{prf:proposition} Nondegenerate polygons
:label: prop-nondegenerate-polygons

Let $(p_i)_{i\in\mathbb{Z}/n\mathbb{Z}}$ be a polygon in $P$.

1. If the polygon has nondegenerate edges, then $n\ge2$.
1. If the polygon has nondegenerate vertices, then it has nondegenerate edges, and $n\ge3$.
1. Let $n=3$. The polygon has nondegenerate vertices if and only if $(p_0,p_1,p_2)$ is a triangle. In this case its boundary is the set of the points of the closed simplex $[p_0,p_1,p_2]$ that do not belong to the open simplex.
1. Let $K=\mathbb{R}$, let $P=V$, and let $V$ be a topological vector space. The boundary of the polygon is compact and path-connected.
:::

:::{prf:proof}
(1) If $n=1$, then $p_0=p_{0+1}$.

(2) The members of an affinely independent family are distinct. So $p_i\ne p_{i+1}$ and $p_i\ne p_{i+2}$ for all $i$. For $n\le2$ we have $i+2=i$ in $\mathbb{Z}/n\mathbb{Z}$. So $n\ge3$.

(3) Affine independence does not depend on the order of the points. So the first assertion is clear. By {prf:ref}`prop-sides-of-the-faces-of-a-simplex`(3) the edges are the closed simplices of the three faces with two vertices, and by {prf:ref}`prop-closed-and-open-simplices`(1) their union is the set in question.

(4) The map $\gamma\colon[0,n]\to V$ with $\gamma(i+t)=p_i+t(p_{i+1}-p_i)$ for integers $0\le i<n$ and $0\le t\le1$ is well defined and continuous, and its image is the boundary. So the boundary is compact as a continuous image of a compact space, and it is path-connected by {prf:ref}`prop-path-connected-spaces`(2).
:::

% history

According to Hilbert, Pasch was the first to study the axioms on the order of points in detail, in lectures that appeared in 1882 (p. 4 of {cite}`Hilbert1903`). Pasch's book begins with axioms on the points inside of a segment, and derives from them that among finitely many points of a line there are two between which all the others lie (§1, pp. 4–7 and Theorem 17, pp. 11–12 of {cite}`Pasch1882`). The axiom that bears the name of Pasch is the fourth axiom on planes. It says that if a segment in the plane of a triangle passes through an inner point of one side, then the segment or an extension of it meets one of the other two sides (§2, p. 21 of {cite}`Pasch1882`). From it Pasch derives that the points of a plane outside a line lie on two sides of the line (§3, p. 27 of {cite}`Pasch1882`).

Hilbert's axioms of order in the *Grundlagen der Geometrie* use the relation between three points of a line, and the last of them is the axiom of Pasch, to whom Hilbert refers. Hilbert states without proof the theorems on the order of finitely many points of a line and on the two sides of a line in a plane and of a plane in space (pp. 5–7 of {cite}`Hilbert1903`). The second edition remarks that the statement on four points of a line, which had been an axiom in the first edition, was recognised as a consequence of the other axioms by E. H. Moore (§§3–4, pp. 4–7 of {cite}`Hilbert1903`). In the book of Schwabhäuser, Szmielew, and Tarski betweenness is one of the two primitive relations, and a whole chapter treats the sides of lines and planes (Chapter 9, pp. 67–87 of {cite}`SchwabhaeuserSzmielewTarski1983`). The existence of the common point in {prf:ref}`prop-crossing-segments-in-a-triangle`, with weak betweenness, is one of the axioms there (Axiom A7, p. 12 of {cite}`SchwabhaeuserSzmielewTarski1983`).

% formalisation-note

The statements are formalised in Mathlib: betweenness in `Mathlib/Analysis/Convex/Between.lean`, points in order in `Mathlib/Analysis/Convex/BetweenList.lean`, and the sides of affine subspaces in `Mathlib/Analysis/Convex/Side.lean` (all by Joseph Myers), and polygons in `Mathlib/Geometry/Polygon/Basic.lean` (by A. M. Berns).
