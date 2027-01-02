(sec-convexly-independent-points)=
# Convexly independent points

A set of points is convexly independent if none of the points belongs to the convex hull of the others. For a finite set of at least three points in the plane this means that they are the vertices of a convex polygon. For example, the four vertices of a square are convexly independent, although they are affinely dependent. If the centre of the square is added, the five points
are no longer convexly independent.

The extreme points of a convex set are always convexly independent, and every convexly independent set arises in this way. To test a set in a space of dimension $d$ it is enough to test its subsets with at most $d+2$ points. In the plane, every sufficiently large set of points, no three of which are on a line, contains $n$ convexly independent points.

This page contains the following statements.

* {prf:ref}`def-convexly-independent` and {prf:ref}`prop-convexly-independent-families`: convexly independent families and sets.
* {prf:ref}`prop-criteria-for-convex-independence`: criteria with finite subfamilies and with $d+2$ points.
* {prf:ref}`prop-affine-and-convex-independence`: affinely independent points are convexly independent.
* {prf:ref}`thm-extreme-points-and-convex-independence` and {prf:ref}`cor-vertices-and-convex-independence`: extreme points, and the vertices of a polytope.
* {prf:ref}`ex-convexly-independent-sets`: points on a parabola and on a sphere, and a simplex with its centre.
* {prf:ref}`prop-five-points-in-the-plane`: five points in the plane.
* {prf:ref}`def-cups-and-caps`, {prf:ref}`lem-cups-and-caps-are-convexly-independent`, and {prf:ref}`thm-cups-and-caps`: cups and caps.
* {prf:ref}`thm-erdos-szekeres-convex-polygons` and {prf:ref}`thm-sets-without-large-convex-polygons`: the Erdős–Szekeres theorem, and large sets without $n$ convexly independent points.
* {prf:ref}`cor-infinite-convexly-independent-subsets`: infinite sets of points.

Throughout, $K$ is an ordered field ({prf:ref}`def-ordered-field`), $E$ is a vector space over $K$, and $\operatorname{conv}=\operatorname{conv}_K$ is the convex hull ({prf:ref}`def-convex-hull`). For a family $p=(p_i)_{i\in I}$ of points and a set $J\subseteq I$ we write $p(J)=\{p_j:j\in J\}$.

(sec-convex-independence)=
## Convex independence

:::{prf:definition} Convexly independent points
:label: def-convexly-independent

A family $(p_i)_{i\in I}$ of points of $E$ is *convexly independent* if for every $J\subseteq I$ and every $i\in I$ with $p_i\in\operatorname{conv}(p(J))$ we have $i\in J$. A subset $S$ of $E$ is *convexly independent* if the family of its elements, indexed by $S$ itself, is convexly independent.
:::

:::{prf:proposition} Convexly independent families and sets
:label: prop-convexly-independent-families

1. A family with at most one member is convexly independent. Every subfamily of a convexly independent family is convexly independent, and so is every subset of a convexly independent set.
1. A family is convexly independent if and only if its members are pairwise different and the set of its members is convexly independent.
1. A set $S\subseteq E$ is convexly independent if and only if $S\cap\operatorname{conv}T=T$ for every $T\subseteq S$. So different subsets of a convexly independent set have different convex hulls.
1. Let $f\colon E\to F$ be an affine map to a vector space $F$ over $K$. If $(f(p_i))_{i\in I}$ is convexly independent, then so is $(p_i)_{i\in I}$. The converse holds if $f$ is injective.
:::

:::{prf:proof}
(1) If $I$ has at most one element and $p_i\in\operatorname{conv}(p(J))$, then $J\ne\emptyset$, because the convex hull of the empty set is empty. So $J=I$. The assertions about subfamilies and subsets are clear.

(2) Let the family be convexly independent. If $p_i=p_j$, then $p_i\in\operatorname{conv}(p(\{j\}))$, and so $i=j$. If the members are pairwise different, then $i\mapsto p_i$ is a bijection from $I$ onto the set of the members, and the two conditions of independence are the same.

(3) By definition $S$ is convexly independent if and only if $s\in\operatorname{conv}T$ implies $s\in T$ for all $T\subseteq S$ and $s\in S$. Since $T\subseteq S\cap\operatorname{conv}T$ always holds, this is the condition. It determines $T$ by $\operatorname{conv}T$.

(4) An affine map takes convex combinations to convex combinations with the same weights. So $f(\operatorname{conv}A)=\operatorname{conv}f(A)$ for every $A\subseteq E$ by {prf:ref}`thm-convex-hull-combinations`. If $p_i\in\operatorname{conv}(p(J))$, then $f(p_i)\in\operatorname{conv}\{f(p_j):j\in J\}$, and so $i\in J$ if the second family
is convexly independent. If $f$ is injective, then $f(p_i)\in f(\operatorname{conv}(p(J)))$ implies $p_i\in\operatorname{conv}(p(J))$.
:::

:::{prf:proposition} Criteria for convex independence
:label: prop-criteria-for-convex-independence

For a family $(p_i)_{i\in I}$ of points of $E$ the following are equivalent.

1. [(a)] The family is convexly independent.
1. [(b)] For every $i\in I$ the point $p_i$ does not belong to $\operatorname{conv}(p(I\setminus\{i\}))$.
1. [(c)] Every finite subfamily is convexly independent.

If $E$ has finite dimension $d$, these conditions are also equivalent to the following one.

1. [(d)] Every subfamily with at most $d+2$ members is convexly independent.
:::

:::{prf:proof}
By {prf:ref}`prop-convexly-independent-families`(1), condition (a) implies (c) and (d). Condition (a) also implies (b), with $J=I\setminus\{i\}$. Conversely, let (b) hold, and let $p_i\in\operatorname{conv}(p(J))$. If $i\notin J$, then $J\subseteq I\setminus\{i\}$, which contradicts (b). So (a) holds.

Suppose that (b) does not hold, so that $p_i\in\operatorname{conv}(p(I\setminus\{i\}))$ for some $i$. By {prf:ref}`thm-caratheodory` there is a finite set $J\subseteq I\setminus\{i\}$ with $p_i\in\operatorname{conv}(p(J))$, and $J$ can be chosen with at most $d+1$ elements if $E$ has dimension $d$. Then the subfamily indexed by
$J\cup\{i\}$ is not convexly independent. So (c) does not hold, and (d) does not hold if $E$ has dimension $d$.
:::

So points in the plane are convexly independent if and only if this holds for any four of them, when there are at least four. {prf:ref}`ex-convexly-independent-sets`(3) shows that $d+2$ cannot be replaced by $d+1$.

:::{prf:proposition} Affine and convex independence
:label: prop-affine-and-convex-independence

Every affinely independent family of points of $E$ is convexly independent.
:::

:::{prf:proof}
Let $(p_i)_{i\in I}$ be affinely independent, and let $p_i\in\operatorname{conv}(p(J))$ with $i\notin J$. By {prf:ref}`thm-convex-hull-combinations` there are a finite set $t\subseteq J$ and numbers $w_j\ge0$ for $j\in t$ with $\sum_{j\in t}w_j=1$ and $p_i=\sum_{j\in t}w_jp_j$. Then the coefficients $1$ of $p_i$ and $-w_j$ of $p_j$ have the sum
$0$ and give the combination $0$. By affine independence all of them are $0$, which is not the case.
:::

The extreme points of a convex subset $C$ of $E$ are defined as in {prf:ref}`def-extreme-point`, with scalars in $K$: a point $x\in C$ is an extreme point of $C$ if $x=(1-t)y+tz$ with $y,z\in C$ and $0<t<1$ is possible only for $y=z=x$.

:::{prf:theorem} Extreme points and convex independence
:label: thm-extreme-points-and-convex-independence

1. The set of extreme points of a convex subset of $E$ is convexly independent.
1. Let $S$ be a subset of $E$. Every extreme point of $\operatorname{conv}S$ belongs to $S$, and $S$ is convexly independent if and only if $S$ is the set of extreme points of $\operatorname{conv}S$.
:::

:::{prf:proof}
Let $C$ be a convex set, $T\subseteq C$, and let $x\in\operatorname{conv}T$ be an extreme point of $C$. We show that $x\in T$. By {prf:ref}`thm-convex-hull-combinations` we have $x=\sum_{i=1}^nw_iz_i$ with $z_i\in T$, $w_i>0$, and $\sum_iw_i=1$. If $n=1$, then $x=z_1\in T$. If $n\ge2$, then $0<w_1<1$ and $x=w_1z_1+(1-w_1)y$, where
$y=\sum_{i\ge2}\frac{w_i}{1-w_1}z_i$ belongs to $C$. So $x=z_1\in T$.

If $T$ is a set of extreme points of $C$, this is the condition of convex independence, and (1) follows. For $T=S$ and $C=\operatorname{conv}S$ it is the first assertion of (2). If $S$ is the set of extreme points of $\operatorname{conv}S$, then $S$ is convexly independent by (1).

Conversely, let $S$ be convexly independent, let $s\in S$, and let $s=(1-t)x+ty$ with $x,y\in\operatorname{conv}S$ and $0<t<1$. We write $x=\sum_ia_is_i$ and $y=\sum_ib_is_i$ with the same pairwise different points $s_1,\dots,s_n\in S$, where $s_1=s$, and with convex weights $a_i$ and $b_i$, some of which may be $0$. Then $s=\sum_ic_is_i$ with the convex weights
$c_i=(1-t)a_i+tb_i$. If $c_1<1$, then $s=\sum_{i\ge2}\frac{c_i}{1-c_1}s_i$ belongs to $\operatorname{conv}(S\setminus\{s\})$, which contradicts condition (b) of {prf:ref}`prop-criteria-for-convex-independence`. So $c_1=1$. Since $a_1\le1$ and $b_1\le1$, this implies $a_1=b_1=1$, and hence $x=y=s$. So $s$ is an extreme point of
$\operatorname{conv}S$.
:::

:::{prf:corollary} Vertices of polytopes
:label: cor-vertices-and-convex-independence

A finite set $S\subseteq\mathbb{R}^n$ is convexly independent if and only if $S$ is the set of vertices of the polytope $\operatorname{conv}S$.
:::

:::{prf:proof}
The polytope $\operatorname{conv}S$ is a polyhedron by {prf:ref}`cor-polytope-convex-hull-of-vertices`(1). So its vertices are its extreme points ({prf:ref}`thm-vertices-of-a-polyhedron`), and the assertion is {prf:ref}`thm-extreme-points-and-convex-independence`(2).
:::

:::{prf:example} Convexly independent sets
:label: ex-convexly-independent-sets

1. The parabola $\{(t,t^2):t\in K\}$ in $K^2$ is an infinite convexly independent set. An affinely independent set in $K^2$ has at most three points.
1. If $X$ is a strictly convex normed space, for example a Euclidean space, then the unit sphere $\{x\in X:\|x\|=1\}$ and all its subsets are convexly independent.
1. Let $p_0,\dots,p_d$ be affinely independent points of a vector space of dimension $d\ge1$, and let $q=\frac1{d+1}(p_0+\dots+p_d)$. The $d+2$ points $p_0,\dots,p_d,q$ are not convexly independent, but every subfamily with $d+1$ members is affinely independent, and so it is convexly independent.
:::

:::{prf:proof}
(1) Let $s\in K$. The affine function $f(x,y)=y-2sx+s^2$ has the value $(t-s)^2$ at $(t,t^2)$. So $f$ is positive at all points of the parabola other than $(s,s^2)$, and then also on their convex hull, while $f(s,s^2)=0$. So condition (b) of {prf:ref}`prop-criteria-for-convex-independence` holds. The last assertion is
{prf:ref}`lem-affine-independent-card`.

(2) The points of the unit sphere are extreme points of the closed unit ball by {prf:ref}`thm-characterisations-of-strictly-convex-spaces`. So the assertion follows from {prf:ref}`thm-extreme-points-and-convex-independence`(1) and {prf:ref}`prop-convexly-independent-families`(1).

(3) The point $q$ is a convex combination of the others. A subfamily with $d+1$ members is $(p_j)_j$, or it consists of $q$ and the points $p_j$ with $j\ne i$ for some $i$. In the second case let $uq+\sum_{j\ne i}w_jp_j=0$ with $u+\sum_{j\ne i}w_j=0$. This is a combination of $p_0,\dots,p_d$ with the coefficient $\frac u{d+1}$ of $p_i$ and the
coefficients $w_j+\frac u{d+1}$ of $p_j$ for $j\ne i$, whose sum is $0$. Since $p_0,\dots,p_d$ are affinely independent, all coefficients are $0$. So $u=0$ and $w_j=0$ for all $j$. The rest is {prf:ref}`prop-affine-and-convex-independence`.
:::

(sec-convexly-independent-points-in-the-plane)=
## Points in the plane

In this subsection $K=\mathbb{R}$ and $E=\mathbb{R}^2$. We say that no three points of a set are on a line if no line contains three different points of the set. Then any three different points of the set are affinely independent.

:::{prf:proposition} Five points in the plane
:label: prop-five-points-in-the-plane

Every set of five points in $\mathbb{R}^2$, no three of which are on a line, contains four convexly independent points.
:::

:::{prf:proof}
Let $S$ be the set, and let $V$ be the set of vertices of the polytope $\operatorname{conv}S$. Then $V\subseteq S$ and $\operatorname{conv}V=\operatorname{conv}S$ by {prf:ref}`cor-polytope-convex-hull-of-vertices`(2), and $V$ is convexly independent by {prf:ref}`cor-vertices-and-convex-independence`. If $V$ has at least four points, we
are done. Otherwise $V$ has exactly three points, because the points of $S$ are not on a line. Let $d$ and $e$ be the other two points of $S$. The line through $d$ and $e$ contains no point of $V$. So two points $a$ and $b$ of $V$ are strictly on the same side of this line, and there is an affine function $f$ on $\mathbb{R}^2$ with
$f(d)=f(e)=0$, $f(a)>0$, and $f(b)>0$.

We show that $a,b,d,e$ are convexly independent by means of {prf:ref}`prop-criteria-for-convex-independence`(b). Suppose that $d=\alpha a+\beta b+\gamma e$ with convex weights $\alpha,\beta,\gamma$. Then $0=f(d)=\alpha f(a)+\beta f(b)$, so $\alpha=\beta=0$ and $d=e$, which is not the case. In the same way $e\notin\operatorname{conv}\{a,b,d\}$.
Suppose that $a\in\operatorname{conv}\{b,d,e\}$. Then $\operatorname{conv}S$ is the convex hull of $S\setminus\{a\}$, and every vertex of it belongs to $S\setminus\{a\}$ by {prf:ref}`cor-polytope-convex-hull-of-vertices`(2). This contradicts $a\in V$. The same argument holds for $b$.
:::

:::{prf:definition} Cups and caps
:label: def-cups-and-caps

Let $k\ge1$, and let $p_i=(x_i,y_i)$ for $1\le i\le k$ be points of $\mathbb{R}^2$ with $x_1<\dots<x_k$. Let $s_i=\frac{y_{i+1}-y_i}{x_{i+1}-x_i}$ for $1\le i<k$ be the slopes of the segments between consecutive points. The set $\{p_1,\dots,p_k\}$ is a *$k$-cup* if $s_1<\dots<s_{k-1}$, and it is a *$k$-cap* if $s_1>\dots>s_{k-1}$.
The points $p_1$ and $p_k$ are its *first* and its *last* point.
:::

A set of two points with different first coordinates is both a $2$-cup and a $2$-cap. The reflection $(x,y)\mapsto(x,-y)$ exchanges cups and caps.

:::{prf:lemma} Cups, caps, and convex independence
:label: lem-cups-and-caps-are-convexly-independent

1. Every cup and every cap is convexly independent.
1. Let $P$ be a finite convexly independent set of at least two points with pairwise different first coordinates. Let $a$ and $b$ be its points with the smallest and the largest first coordinate, and let $L$ be the line through $a$ and $b$. Then $P\cap L=\{a,b\}$. The set $P^+$ of all points of $P$ that lie on or above $L$ is a cap, and the set $P^-$ of all points of $P$
   that lie on or below $L$ is a cup.
:::

:::{prf:proof}
(1) By the reflection and {prf:ref}`prop-convexly-independent-families`(4) it is enough to treat a $k$-cup $\{p_1,\dots,p_k\}$ with the slopes $s_1<\dots<s_{k-1}$. Let $1\le i\le k$. We choose a real number $m$ with $m>s_{i-1}$ if $i>1$, and with $m<s_i$ if $i<k$. Let $f(x,y)=y-y_i-m(x-x_i)$. For $j>i$ we have

$$
y_j-y_i=\sum_{r=i}^{j-1}s_r(x_{r+1}-x_r)\ge s_i(x_j-x_i)>m(x_j-x_i),
$$

and for $j<i$ we have $y_i-y_j=\sum_{r=j}^{i-1}s_r(x_{r+1}-x_r)\le s_{i-1}(x_i-x_j)<m(x_i-x_j)$. So $f(p_j)>0$ for all $j\ne i$, and $f>0$ on the convex hull of these points, while $f(p_i)=0$. By {prf:ref}`prop-criteria-for-convex-independence` the cup is convexly independent.

(2) A point of $P\cap L$ belongs to $\operatorname{conv}\{a,b\}$, and so it is $a$ or $b$. By the reflection it is enough to show that $P^+$ is a cap. Suppose that it is not. Then there are consecutive points $p,q,r$ of $P^+$, in the order of their first coordinates, such that the slope of the segment from $p$ to $q$ is not larger than the slope of the segment from $q$ to $r$. So $q$
lies on or below the segment from $p$ to $r$. Since $q$ is neither the first nor the last point, it lies above $L$. Hence $q$ belongs to the vertical segment between a point of $\operatorname{conv}\{a,b\}$ and a point of $\operatorname{conv}\{p,r\}$. So $q\in\operatorname{conv}\{a,b,p,r\}$, which contradicts the convex independence of $P$.
:::

:::{prf:theorem} Cups and caps
:label: thm-cups-and-caps

Let $k,l\ge2$ and $N=\binom{k+l-4}{k-2}$.

1. Let $S$ be a set of at least $N+1$ points in $\mathbb{R}^2$ with pairwise different first coordinates, no three of which are on a line. Then $S$ contains a $k$-cup or an $l$-cap.
1. There is a set of $N$ points in $\mathbb{R}^2$ with pairwise different first coordinates, no three of which are on a line, that contains no $k$-cup and no $l$-cap.
:::

:::{prf:proof}
We use induction on $k+l$. If $k=2$ or $l=2$, then $N=1$. A set of two points with different first coordinates is a $2$-cup and a $2$-cap, and a set with one point contains neither. So both assertions hold. Let now $k,l\ge3$, and let $N'=\binom{k+l-5}{k-3}$ and $N''=\binom{k+l-5}{k-2}$. These are the numbers for the pairs $(k-1,l)$ and $(k,l-1)$, and
$N=N'+N''$.

(1) We may suppose that $S$ is finite and contains no $l$-cap. Let $T$ be the set of all points of $S$ that are the last point of a $(k-1)$-cup in $S$. Then $S\setminus T$ contains no $(k-1)$-cup and no $l$-cap, so it has at most $N'$ points by induction. Hence $T$ has at least $N''+1$ points, and by induction it contains a $k$-cup or an $(l-1)$-cap. In the
first case we are done. In the second case let $q_1,\dots,q_{l-1}$ be the points of the cap in the order of their first coordinates, and let $p_1,\dots,p_{k-1}$ with $p_{k-1}=q_1$ be the points of a $(k-1)$-cup in $S$. Let $s$ be the slope of the segment from $p_{k-2}$ to $q_1$, and $t$ the slope of the segment from $q_1$ to $q_2$. Since no three points of
$S$ are on a line, $s\ne t$. If $s>t$, then $p_{k-2},q_1,\dots,q_{l-1}$ form an $l$-cap, which was excluded. So $s<t$, and $p_1,\dots,p_{k-1},q_2$ form a $k$-cup.

(2) By induction there is a set $A$ of $N'$ points for the pair $(k-1,l)$ and a set $B$ of $N''$ points for the pair $(k,l-1)$. We replace $B$ by a translate $B+(u,v)$. First we choose $u$ so large that all points of $B+(u,v)$ have larger first coordinates than all points of $A$. Then we choose $v$ so large that the slope of every segment from a point of $A$
to a point of $B+(u,v)$ is larger than the slopes of all segments between two points of $A$ and between two points of $B$. Let $C$ be the union of $A$ and the new set $B$. It has $N$ points with different first coordinates. No line contains three of them, because a line through points of $A$ and of $B$ has a larger slope than every line through two points of $A$ or two points
of $B$.

Let $D\subseteq C$ be a cup that contains points of both $A$ and $B$. If it contained two points of $B$, then the segment from its last point in $A$ to its first point in $B$ would have a larger slope than the next segment, which is impossible for a cup. So $D$ has only one point in $B$. Its points in $A$ form a cup, and so there are at most $k-2$ of them. Hence
$D$ has at most $k-1$ points. Cups in $A$ have at most $k-2$ points, and cups in $B$ have at most $k-1$ points. So $C$ contains no $k$-cup. In the same way a cap $D\subseteq C$ with points in both sets has only one point in $A$, because otherwise the segment before the one from $A$ to $B$ would have a smaller slope. Its points in $B$ form a cap with at most $l-2$
points. So $C$ contains no $l$-cap.
:::

:::{prf:theorem} Erdős–Szekeres theorem on convex polygons
:label: thm-erdos-szekeres-convex-polygons

Let $n\ge2$. Every set of at least $\binom{2n-4}{n-2}+1$ points in $\mathbb{R}^2$, no three of which are on a line, contains $n$ convexly independent points.
:::

:::{prf:proof}
We may suppose that the set $S$ is finite. Then only finitely many directions are those of a line through two points of $S$. So there is a rotation $f$ of the plane such that the points of $f(S)$ have pairwise different first coordinates. By {prf:ref}`thm-cups-and-caps`(1) with $k=l=n$ the set $f(S)$ contains an $n$-cup or an $n$-cap. This set is convexly
independent by {prf:ref}`lem-cups-and-caps-are-convexly-independent`, and so is its inverse image under $f$ by {prf:ref}`prop-convexly-independent-families`(4).
:::

For $n=4$ the theorem requires $7$ points, while by {prf:ref}`prop-five-points-in-the-plane` five points are enough. So the bound is not the best one. The next theorem shows that at least $2^{n-2}+1$ points are necessary, which is $5$ for $n=4$.

:::{prf:theorem} Large sets without large convex polygons
:label: thm-sets-without-large-convex-polygons

Let $n\ge2$. There is a set of $2^{n-2}$ points in $\mathbb{R}^2$, no three of which are on a line, that does not contain $n$ convexly independent points.
:::

:::{prf:proof}
For $1\le i\le n-1$ let $A_i$ be a set as in {prf:ref}`thm-cups-and-caps`(2) for the numbers $k=n-i+1$ and $l=i+1$. It has $\binom{n-2}{i-1}$ points, and its cups have at most $n-i$ points and its caps at most $i$ points. For $\varepsilon>0$ let

$$
A_i'=\{(i+\varepsilon x,\,-i^2+\varepsilon^2y):(x,y)\in A_i\},\qquad S=A_1'\cup\dots\cup A_{n-1}'.
$$

The map from $A_i$ to $A_i'$ multiplies all slopes by $\varepsilon$, so it preserves cups and caps. For $\varepsilon\to0$ the points of $A_i'$ converge to $q_i=(i,-i^2)$. The slope of the line through $q_i$ and $q_j$ is $-(i+j)$, and for $i<m<j$ the point $q_m$ lies above the line through $q_i$ and $q_j$. So the following holds if $\varepsilon$ is small enough, and we fix such an $\varepsilon$.

1. [(a)] For $i<j$ the points of $A_i'$ have smaller first coordinates than the points of $A_j'$.
1. [(b)] The slope of a segment between points of two different sets $A_i'$ and $A_j'$ is smaller than the slope of every segment between two points of the same set $A_m'$.
1. [(c)] For $i<m<j$ the points of $A_m'$ lie above every line through a point of $A_i'$ and a point of $A_j'$.

The set $S$ has $\sum_{i=1}^{n-1}\binom{n-2}{i-1}=2^{n-2}$ points. No three of them are on a line: for three points of the same set $A_m'$ this holds by the choice of $A_m$, and otherwise it follows from (b) and (c).

Let $P\subseteq S$ be convexly independent and not empty. Let $g$ be the smallest and $h$ the largest index $i$ with $P\cap A_i'\ne\emptyset$. We show that $P$ has at most $n-1$ points. If $g=h$, then $P\subseteq A_g'$. If $P$ has more than one point, then {prf:ref}`lem-cups-and-caps-are-convexly-independent`(2) gives a cap with at most $g$ points and a cup with at most $n-g$
points whose union is $P$ and that have two points in common. So $P$ has at most $n-2$ points.

Let $g<h$, and let $z\in P\cap A_g'$ and $w\in P\cap A_h'$. In the following, $a$, $b$, and $c$ are points of $P$ in the order of their first coordinates.

The set $P\cap A_g'$ is a cap. Otherwise it contains points $a,b,c$ such that $b$ lies on or below the segment from $a$ to $c$. By (b) the slope of the segment from $a$ to $w$ is smaller than the slope of the segment from $a$ to $b$, and so $b$ lies above the segment from $a$ to $w$. Hence $b\in\operatorname{conv}\{a,c,w\}$, which is a contradiction. So
$P\cap A_g'$ has at most $g$ points.

The set $P\cap A_h'$ is a cup. Otherwise it contains points $a,b,c$ such that $b$ lies on or above the segment from $a$ to $c$. By (b) the slope of the segment from $z$ to $c$ is smaller than the slope of the segment from $b$ to $c$, and so $b$ lies below the segment from $z$ to $c$. Hence $b\in\operatorname{conv}\{a,c,z\}$, which is a contradiction. So
$P\cap A_h'$ has at most $n-h$ points.

For $g<m<h$ the set $P\cap A_m'$ has at most one point. Otherwise it contains points $b$ and $c$. As before $b$ lies below the segment from $z$ to $c$, and by (c) it lies above the segment from $z$ to $w$. Hence $b\in\operatorname{conv}\{z,c,w\}$, which is a contradiction.

Altogether $P$ has at most $g+(h-g-1)+(n-h)=n-1$ points.
:::

:::{prf:corollary} Infinite sets of points
:label: cor-infinite-convexly-independent-subsets

Every infinite subset of $\mathbb{R}^2$, no three points of which are on a line, contains an infinite convexly independent set.
:::

:::{prf:proof}
We colour the subsets with four elements of the infinite set $S$ by two colours, according to whether they are convexly independent or not. By {prf:ref}`thm-ramsey-infinite` there is an infinite set $T\subseteq S$ such that all subsets of $T$ with four elements have the same colour. Any five points of $T$ contain four convexly independent points
({prf:ref}`prop-five-points-in-the-plane`). So all subsets of $T$ with four elements are convexly independent, and then so are all subsets with fewer elements. By {prf:ref}`prop-criteria-for-convex-independence`(d) with $d=2$ the set $T$ is convexly independent.
:::

% history

Klein observed that five points in the plane, no three of which are on a line, contain the vertices of a convex quadrilateral. She asked whether for every $n$ every sufficiently large set of points contains the vertices of a convex polygon with $n$ vertices. Erdős and Szekeres published her proof together with two positive answers in 1935
(p. 463 of {cite}`ErdosSzekeres1935`). Their first proof uses Ramsey's theorem for sets of four points, and the remark that $n$ points are the vertices of a convex polygon if and only if this holds for any four of them; they say that this is easily proved by induction (p. 464 of {cite}`ErdosSzekeres1935`). The second proof is the one with cups and caps that is given
above. They also say, without proof, that the number in {prf:ref}`thm-cups-and-caps` cannot be made smaller, and that every infinite set of points contains an infinite convex one (p. 470 of {cite}`ErdosSzekeres1935`).

In the same paper they suggest that the least number of points that is sufficient for a convex polygon with $n$ vertices is $2^{n-2}+1$ (p. 464 of {cite}`ErdosSzekeres1935`). In 1960 they proved that no smaller number is sufficient, by means of sets like those in the proofs of {prf:ref}`thm-cups-and-caps`(2) and {prf:ref}`thm-sets-without-large-convex-polygons`. They wrote that they could neither prove nor disprove the
conjecture, which Makai and Turán had proved for $n=5$ (pp. 53–57 of {cite}`ErdosSzekeres1960`). Suk proved in 2016 that $2^{n+6n^{2/3}\log_2n}$ points are sufficient for all large $n$ (p. 1 and Theorem 1.1 of {cite}`Suk2016`).

The notion of a convexly independent family in a vector space over an ordered field, and the criteria in {prf:ref}`prop-convexly-independent-families` and {prf:ref}`prop-criteria-for-convex-independence`, follow Mathlib.

% formalisation-note

Convexly independent families are formalised in Mathlib, in `Mathlib/Analysis/Convex/Independent.lean` (by Yaël Dillies and Bhavik Mehta), with the convex independence of extreme points and with several of the criteria of this page. Some of them are stated over ordered semirings, and others over ordered fields. That file names the convex independence of affinely independent families as an open task. The results on points in
the plane are not in Mathlib.
