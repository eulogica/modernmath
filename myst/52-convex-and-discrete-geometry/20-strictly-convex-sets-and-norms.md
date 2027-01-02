(sec-strictly-convex-sets-and-norms)=
# Strictly convex sets and norms

A closed convex set is strictly convex if its boundary contains no segment, and a normed space is strictly convex if its closed unit ball is. In such a space equality holds in the triangle inequality only for vectors that point in the same direction. For example, the plane with the Euclidean norm is strictly convex, while for the
maximum norm the unit ball is a square, whose sides are segments in the boundary.

Strict convexity makes many points of a normed space unique. A point between two others is determined by its distances from them, a convex set has at most one point that is nearest to a given point, and every map from a normed space to a strictly convex one that preserves distances is affine.

This page contains the following statements.

* {prf:ref}`def-strictly-convex-set` and {prf:ref}`prop-strictly-convex-sets`: strictly convex sets and the operations that preserve them.
* {prf:ref}`prop-strict-convexity-and-segments`: strict convexity and segments in the boundary.
* {prf:ref}`prop-extreme-points-of-strictly-convex-sets`: the extreme points of a strictly convex set.
* {prf:ref}`def-strictly-convex-space` and {prf:ref}`thm-characterisations-of-strictly-convex-spaces`: strictly convex normed spaces and their descriptions.
* {prf:ref}`prop-convex-combinations-in-strictly-convex-sets`: convex combinations of several points.
* {prf:ref}`prop-equality-in-the-triangle-inequality`: equality in the triangle inequality for several vectors.
* {prf:ref}`ex-strictly-convex-spaces`: inner product spaces, uniformly convex spaces, and a strictly convex norm on $c_0$.
* {prf:ref}`prop-betweenness-in-strictly-convex-spaces`: points between two points.
* {prf:ref}`prop-nearest-points-in-strictly-convex-spaces`: uniqueness of nearest points.
* {prf:ref}`thm-isometries-into-strictly-convex-spaces`: isometries into strictly convex spaces are affine.

Throughout, $E$ is a real topological vector space ({prf:ref}`def-topological-vector-space`), and $X$ and $Y$ are real normed spaces. A complex normed space is regarded as a real one. The interior of a set $S$ is $\operatorname{int}S$, and $[x,y]=\{(1-t)x+ty:0\le t\le1\}$ is the segment with the end points $x$ and $y$.
We write $B_X=\{x\in X:\|x\|\le1\}$ and $S_X=\{x\in X:\|x\|=1\}$. The dual space $X^*$ consists of the continuous real linear forms on $X$.

(sec-strictly-convex-sets)=
## Strictly convex sets

:::{prf:definition} Strictly convex sets
:label: def-strictly-convex-set

A subset $S$ of $E$ is *strictly convex* if $(1-t)x+ty\in\operatorname{int}S$ for all $x,y\in S$ with $x\ne y$ and all $t$ with $0<t<1$.
:::

A strictly convex set need not be closed or open. We shall use the following fact. If $S$ is convex, $w\in\operatorname{int}S$, $u\in S$, and $0\le t<1$, then $(1-t)w+tu\in\operatorname{int}S$, because $(1-t)\operatorname{int}S+tu$ is an open subset of $S$.

:::{prf:proposition} Operations on strictly convex sets
:label: prop-strictly-convex-sets

1. A strictly convex set is convex. An open convex set is strictly convex, and so is every set with at most one point.
1. The intersection of two strictly convex sets is strictly convex. The union of a family of strictly convex sets is strictly convex, if for any two members of the family there is a member that contains both.
1. If $S$ and $T$ are strictly convex subsets of $E$, $v\in E$, and $c\in\mathbb{R}$, then $v+cS$ and $S+T$ are strictly convex.
1. Let $f\colon E\to F$ be an injective continuous linear map to a real topological vector space $F$. If $S\subseteq F$ is strictly convex, then so is $f^{-1}(S)$.
1. A subset of $\mathbb{R}$ is strictly convex if and only if it is convex.
:::

:::{prf:proof}
Items (1) and (2) follow from the definition, since $\operatorname{int}S\cap\operatorname{int}T=\operatorname{int}(S\cap T)$, and $\operatorname{int}S\subseteq\operatorname{int}T$ if $S\subseteq T$.

(3) If $c\ne0$, then $x\mapsto v+cx$ is a homeomorphism that maps segments onto segments. If $c=0$, then $v+cS$ has at most one point. Let $x+y\ne x'+y'$ with $x,x'\in S$ and $y,y'\in T$, and let $0<t<1$. By symmetry we may suppose that $x\ne x'$. Then $(1-t)x+tx'\in\operatorname{int}S$ and $(1-t)y+ty'\in T$.
The set $\operatorname{int}S+T$ is a union of translates of $\operatorname{int}S$, so it is an open subset of $S+T$, and it contains the sum of the two points.

(4) Let $x,y\in f^{-1}(S)$ with $x\ne y$. Then $f(x)\ne f(y)$, so $f((1-t)x+ty)\in\operatorname{int}S$ for $0<t<1$, and $f^{-1}(\operatorname{int}S)$ is an open subset of $f^{-1}(S)$. (5) If $S\subseteq\mathbb{R}$ is convex and $x<y$ belong to $S$, then the open interval from $x$ to $y$ is contained in $\operatorname{int}S$.
:::

:::{prf:proposition} Strict convexity and segments
:label: prop-strict-convexity-and-segments

For a convex subset $S$ of $E$ the following are equivalent.

1. The set $S$ is strictly convex.
1. For all $x,y\in S\setminus\operatorname{int}S$ with $x\ne y$ the segment $[x,y]$ contains a point of $\operatorname{int}S$.
1. There are no $x,y\in S$ with $x\ne y$ and $[x,y]\cap\operatorname{int}S=\emptyset$.
:::

:::{prf:proof}
It is clear that (1) implies (2). Let (2) hold, and let $x,y\in S$ with $x\ne y$. If $x$ or $y$ belongs to $\operatorname{int}S$, then $[x,y]$ meets $\operatorname{int}S$, and otherwise it does so by (2). So (3) holds. Let (3) hold, and let $x,y\in S$ with $x\ne y$ and $z=(1-t)x+ty$ with $0<t<1$. By (3) there is
$w\in[x,y]\cap\operatorname{int}S$. The point $z$ lies between $w$ and one of the end points, that is, $z=(1-s)w+su$ with $u\in\{x,y\}$ and $0\le s<1$. Hence $z\in\operatorname{int}S$.
:::

:::{prf:proposition} Extreme points of a strictly convex set
:label: prop-extreme-points-of-strictly-convex-sets

Let $E\ne\{0\}$, and let $S$ be a convex subset of $E$. No interior point of $S$ is an extreme point of $S$. If $S$ is strictly convex, then the set of extreme points of $S$ is $S\setminus\operatorname{int}S$.
:::

:::{prf:proof}
Let $x\in\operatorname{int}S$ and let $v\ne0$ be a vector of $E$. Since $s\mapsto x+sv$ is continuous, there is $s>0$ with $x+sv,x-sv\in S$. These points are different, and $x$ is their midpoint. So $x$ is not an extreme point. Let $S$ be strictly convex and $x\in S\setminus\operatorname{int}S$. If $x=(1-t)y+tz$ with $y,z\in S$ and
$0<t<1$, then $y=z$, because otherwise $x\in\operatorname{int}S$. So $y=z=x$.
:::

(sec-strictly-convex-normed-spaces)=
## Strictly convex normed spaces

:::{prf:definition} Strictly convex normed spaces
:label: def-strictly-convex-space

The normed space $X$ and its norm are *strictly convex* if the closed unit ball $B_X$ is a strictly convex subset of $X$.
:::

By {prf:ref}`prop-strictly-convex-sets`(3) all closed balls of a strictly convex normed space are strictly convex. A linear subspace of a strictly convex normed space is strictly convex by part (4) of the same proposition.

:::{prf:theorem} Descriptions of strictly convex spaces
:label: thm-characterisations-of-strictly-convex-spaces

For a real normed space $X$ the following are equivalent.

1. The space $X$ is strictly convex.
1. If $x,y\in S_X$ and $x\ne y$, then $\|x+y\|<2$.
1. If $x,y\in X$ are not $0$ and $\|x+y\|=\|x\|+\|y\|$, then $y=cx$ for some $c>0$.
1. Every unit vector is an extreme point of $B_X$.
1. If $x,y\in X$ and $x\ne y$, then $[x,y]\not\subseteq S_X$.
1. For every $f\ne0$ in $X^*$ there is at most one $x\in B_X$ with $f(x)=\|f\|$.
:::

:::{prf:proof}
For $X=\{0\}$ all statements hold. Let $X\ne\{0\}$. Then $\operatorname{int}B_X=\{x:\|x\|<1\}$, since $(1+s)x\notin B_X$ for $x\in S_X$ and $s>0$. So $B_X\setminus\operatorname{int}B_X=S_X$.

(1)$\Rightarrow$(4) This is {prf:ref}`prop-extreme-points-of-strictly-convex-sets`. (4)$\Rightarrow$(5) The midpoint of a segment with different end points in $B_X$ is not an extreme point of $B_X$.

(5)$\Rightarrow$(2) Let $x,y\in S_X$ with $\|x+y\|=2$. For $0\le t\le1$ let $z_t=(1-t)x+ty$. Then $\|z_t\|\le1$ and $z_t+z_{1-t}=x+y$, so $2\le\|z_t\|+\|z_{1-t}\|$, and $\|z_t\|=1$. Hence $[x,y]\subseteq S_X$, and $x=y$ by (5).

(2)$\Rightarrow$(3) Let $x$ and $y$ be as in (3), and let $\|x\|\le\|y\|$, by symmetry. Let $x'=x/\|x\|$ and $y'=y/\|y\|$. Then

$$
x'+y'=\frac{x+y}{\|x\|}-\Bigl(\frac1{\|x\|}-\frac1{\|y\|}\Bigr)y,\qquad\|x'+y'\|\ge\frac{\|x\|+\|y\|}{\|x\|}-\Bigl(\frac1{\|x\|}-\frac1{\|y\|}\Bigr)\|y\|=2.
$$

By (2) we have $x'=y'$, so $y=cx$ with $c=\|y\|/\|x\|$.

(3)$\Rightarrow$(6) Let $f\ne0$ and let $x,y\in B_X$ with $f(x)=f(y)=\|f\|$. Then $\|x\|=\|y\|=1$, and $2\|f\|=f(x+y)\le\|f\|\,\|x+y\|$, so $\|x+y\|=2=\|x\|+\|y\|$. By (3) we have $y=cx$ with $c>0$, and $c=1$ since $x$ and $y$ are unit vectors.

(6)$\Rightarrow$(1) Suppose that $B_X$ is not strictly convex. By {prf:ref}`prop-strict-convexity-and-segments` there are $x\ne y$ with $[x,y]\subseteq S_X$. Let $m=\frac12(x+y)$. By {prf:ref}`cor-norming-functionals` there is $f\in X^*$ with $\|f\|=1$ and $f(m)=1$. As $f(x)\le1$, $f(y)\le1$, and $f(x)+f(y)=2$, we have
$f(x)=f(y)=1$, in contradiction to (6).
:::

:::{prf:proposition} Convex combinations in strictly convex sets
:label: prop-convex-combinations-in-strictly-convex-sets

Let $z_1,\dots,z_n$ be points of $E$, and let $w_1,\dots,w_n>0$ be numbers with $w_1+\dots+w_n=1$.

1. If the points $z_i$ belong to a strictly convex set $S$ and are not all equal, then $\sum_iw_iz_i\in\operatorname{int}S$.
1. Let $E=X$ be a strictly convex normed space, $p\in X$, and $r\ge0$ with $\|z_i-p\|\le r$ for all $i$. If the points $z_i$ are not all equal, then $\|\sum_iw_iz_i-p\|<r$. So every point $x$ of the convex hull of $\{z_1,\dots,z_n\}$ that is different from $z_1,\dots,z_n$ satisfies $\|x-p\|<r$.
:::

:::{prf:proof}
(1) Let $x=\sum_iw_iz_i$. Since the points are not all equal, there is $i$ with $z_i\ne x$, and $w_i<1$. The point $y=\frac1{1-w_i}\sum_{j\ne i}w_jz_j$ belongs to the convex set $S$, and $x=w_iz_i+(1-w_i)y$. If $y=z_i$, then $x=z_i$, which is not the case. So $x\in\operatorname{int}S$, because $S$ is strictly convex.

(2) Since the points are not all equal, $r>0$. The closed ball with centre $p$ and radius $r$ is strictly convex by {prf:ref}`prop-strictly-convex-sets`(3), and its interior is the open ball. So the first assertion follows from (1). By {prf:ref}`thm-convex-hull-combinations` a point $x$ of the convex hull is a convex combination of some of the points $z_i$
with positive weights. If these points are all equal, then $x$ is one of them. Otherwise the first assertion applies.
:::

For example, all points of a triangle in the Euclidean plane other than the vertices have a smaller distance from a given point $p$ than the vertex that is farthest from $p$.

:::{prf:proposition} Equality in the triangle inequality
:label: prop-equality-in-the-triangle-inequality

Let $X$ be strictly convex and let $x_1,\dots,x_n\in X$. Then $\|x_1+\dots+x_n\|=\|x_1\|+\dots+\|x_n\|$ if and only if there is $v\in X$ with $x_i=\|x_i\|v$ for all $i$.
:::

:::{prf:proof}
Vectors $x_i=0$ may be omitted on both sides, and if all $x_i$ are $0$, we can take $v=0$. So let $x_i\ne0$ for all $i$. If $x_i=\|x_i\|v$ for all $i$, then $\|v\|=1$, and the norm of $\sum_ix_i=\bigl(\sum_i\|x_i\|\bigr)v$ is $\sum_i\|x_i\|$. Conversely, suppose that equality holds, and let $i\ne j$. Then

$$
\sum_k\|x_k\|=\Bigl\|\sum_kx_k\Bigr\|\le\|x_i+x_j\|+\sum_{k\ne i,j}\|x_k\|,
$$

so $\|x_i+x_j\|=\|x_i\|+\|x_j\|$. By {prf:ref}`thm-characterisations-of-strictly-convex-spaces`(3) $x_j$ is a positive multiple of $x_i$. So the unit vectors $x_i/\|x_i\|$ are all equal, and we can take their common value for $v$.
:::

:::{prf:example} Strictly convex norms
:label: ex-strictly-convex-spaces

1. Every inner product space is strictly convex.
1. Every uniformly convex Banach space is strictly convex. In particular the spaces $L^p$ and $\ell^p$ are strictly convex for $1<p<\infty$.
1. The norms $|a|+|b|$ and $\max(|a|,|b|)$ on $\mathbb{R}^2$ are not strictly convex.
1. On the space $c_0$ of sequences $x=(x_n)_{n\ge1}$ that converge to $0$ let

   $$
   \|x\|'=\|x\|_\infty+\Bigl(\sum_{n=1}^\infty4^{-n}|x_n|^2\Bigr)^{1/2}.
   $$

   This is a strictly convex norm, and it is equivalent to the norm $\|x\|_\infty$, which is not strictly convex. So strict convexity is not preserved by passing to an equivalent norm. Moreover $c_0$ with the norm $\|x\|'$ is not uniformly convex.
:::

:::{prf:proof}
We use the conditions of {prf:ref}`thm-characterisations-of-strictly-convex-spaces`. (1) For unit vectors $x\ne y$ the parallelogram law ({prf:ref}`prop-parallelogram-law`) gives $\|x+y\|^2=4-\|x-y\|^2<4$, which is condition (2).

(2) Let $x\ne y$ be unit vectors. The definition of uniform convexity for $\varepsilon=\frac12\|x-y\|$ gives $\|\frac12(x+y)\|<1$, which is condition (2). The second assertion follows from {prf:ref}`ex-uniformly-convex-spaces`(2).

(3) For the first norm the unit vectors $(1,0)$ and $(0,1)$ have a sum of norm $2$, and for the second norm the unit vectors $(1,1)$ and $(1,-1)$.

(4) Let $h(x)$ be the second summand. It is the norm of an inner product on $c_0$, and $h(x)\le\|x\|_\infty$. So $\|x\|'$ is a norm with $\|x\|_\infty\le\|x\|'\le2\|x\|_\infty$. Let $x$ and $y$ be different from $0$ with $\|x+y\|'=\|x\|'+\|y\|'$. Since the triangle inequality holds for both summands, $h(x+y)=h(x)+h(y)$. By (1) and
condition (3) for the norm $h$ we have $y=cx$ with $c>0$. So $\|x\|'$ is strictly convex. The unit vectors $(1,1,0,0,\dots)$ and $(1,-1,0,0,\dots)$ show that $\|x\|_\infty$ is not. The space $c_0$ is complete for both norms. If it were uniformly convex with the norm $\|x\|'$, then it would be reflexive by {prf:ref}`thm-milman-pettis`. Reflexivity is preserved by
passing to an equivalent norm ({prf:ref}`prop-reflexive-permanence`), but $c_0$ with the norm $\|x\|_\infty$ is not reflexive ({prf:ref}`ex-reflexive-spaces`).
:::

(sec-distances-in-strictly-convex-spaces)=
## Distances and isometries

:::{prf:proposition} Points between two points
:label: prop-betweenness-in-strictly-convex-spaces

Let $X$ be strictly convex and let $x,y,p,q\in X$.

1. We have $\|x-p\|+\|p-y\|=\|x-y\|$ if and only if $p\in[x,y]$.
1. Let $0\le t\le1$. If $\|x-p\|=t\|x-y\|$ and $\|p-y\|=(1-t)\|x-y\|$, then $p=(1-t)x+ty$. In particular $\frac12(x+y)$ is the only point whose distances from $x$ and $y$ are both equal to $\frac12\|x-y\|$.
1. If $x\ne y$ and $p=(1-t)x+ty$ with $0<t<1$, then $\|p-q\|<\max(\|x-q\|,\|y-q\|)$.
:::

:::{prf:proof}
(1) If $p=(1-t)x+ty$ with $0\le t\le1$, then $\|x-p\|=t\|x-y\|$ and $\|p-y\|=(1-t)\|x-y\|$, and the equation holds. Conversely, suppose that it holds. If $p=x$ or $p=y$, then $p\in[x,y]$. Otherwise {prf:ref}`thm-characterisations-of-strictly-convex-spaces`(3), applied to $x-p$ and $p-y$, gives $p-y=c(x-p)$ with $c>0$, and
$p=\frac{c}{1+c}x+\frac1{1+c}y$.

(2) By (1) we have $p=(1-s)x+sy$ with $0\le s\le1$, and so $s\|x-y\|=\|x-p\|=t\|x-y\|$. If $x\ne y$, then $s=t$. If $x=y$, then $p=x$.

(3) Let $r$ be the maximum. Since $x\ne y$, we have $r>0$. The closed ball with centre $q$ and radius $r$ is strictly convex by {prf:ref}`prop-strictly-convex-sets`(3), and it contains $x$ and $y$. So $p$ is an interior point of this ball, that is, $\|p-q\|<r$.
:::

:::{prf:proposition} Uniqueness of nearest points
:label: prop-nearest-points-in-strictly-convex-spaces

The normed space $X$ is strictly convex if and only if for every convex set $A\subseteq X$ and every $q\in X$ there is at most one point $a\in A$ with $\|a-q\|\le\|b-q\|$ for all $b\in A$.
:::

:::{prf:proof}
Let $X$ be strictly convex, and let $a\ne a'$ be two such points. They have the same distance $r$ from $q$. Their midpoint belongs to $A$, and its distance from $q$ is less than $r$ by {prf:ref}`prop-betweenness-in-strictly-convex-spaces`(3), a contradiction. If $X$ is not strictly convex, then by
{prf:ref}`thm-characterisations-of-strictly-convex-spaces`(5) there are $x\ne y$ with $[x,y]\subseteq S_X$. All points of the convex set $A=[x,y]$ have the distance $1$ from $q=0$.
:::

:::{prf:theorem} Isometries into strictly convex spaces
:label: thm-isometries-into-strictly-convex-spaces

Let $X$ and $Y$ be real normed spaces, and let $f\colon X\to Y$ be a map with $\|f(x)-f(y)\|=\|x-y\|$ for all $x,y\in X$. If $Y$ is strictly convex, then the map $x\mapsto f(x)-f(0)$ is linear.

Conversely, if $Y$ is not strictly convex, then there is a map $f\colon\mathbb{R}\to Y$ with $f(0)=0$ and $\|f(s)-f(t)\|=|s-t|$ for all $s,t\in\mathbb{R}$ that is not linear.
:::

:::{prf:proof}
Let $Y$ be strictly convex, $x,y\in X$, and $m=\frac12(x+y)$. The distances of $f(m)$ from $f(x)$ and $f(y)$ are $\|m-x\|=\|m-y\|=\frac12\|x-y\|=\frac12\|f(x)-f(y)\|$. By {prf:ref}`prop-betweenness-in-strictly-convex-spaces`(2) we have $f(m)=\frac12(f(x)+f(y))$. So the map $T=f-f(0)$ satisfies
$T(\frac12(x+y))=\frac12(T(x)+T(y))$ and $T(0)=0$. For $y=0$ we obtain $T(\frac12x)=\frac12T(x)$ for all $x$, and hence $T(x+y)=2T(\frac12(x+y))=T(x)+T(y)$. So $T$ is additive, and therefore $T(ax)=aT(x)$ for all rational $a$. Since $T$ is continuous, this holds for all real $a$.

Let $Y$ be not strictly convex. By {prf:ref}`thm-characterisations-of-strictly-convex-spaces`(5) there are $x\ne y$ in $Y$ with $[x,y]\subseteq S_Y$. Let $f(t)=ty$ for $t\ge0$ and $f(t)=tx$ for $t<0$. If $s$ and $t$ have the same sign, then $\|f(s)-f(t)\|=|s-t|$. If $s<0\le t$, then $f(t)-f(s)=ty+|s|x$ is the product of $t+|s|=|s-t|$
and a point of $[x,y]$, so its norm is $|s-t|$. The map $f$ is not linear, because $f(-1)=-x\ne-y=-f(1)$.
:::

For example, for the maximum norm on $\mathbb{R}^2$ and the unit vectors $x=(1,-1)$ and $y=(1,1)$ we obtain the map $t\mapsto(t,|t|)$.

% history

Strictly convex normed spaces were introduced independently by Clarkson and by M. Krein. Clarkson studied uniformly convex spaces in 1936, and he called a space strictly convex if equality in the triangle inequality holds only for vectors in the same direction (p. 404 of {cite}`Clarkson1936`). In the same paper he showed that every separable Banach space has
an equivalent strictly convex norm, while several classical separable spaces have no equivalent uniformly convex norm (Theorems 9 and 10, p. 413 of {cite}`Clarkson1936`). Krein used the property in joint work with Akhiezer on the moment problem, and the word rotund is due to Day. These facts about Krein and Day are taken from the book of
Megginson, which treats the property in detail (pp. 426–427 of {cite}`Megginson1998`). Megginson also attributes the description of strict convexity by supporting hyperplanes, which is condition (6) of {prf:ref}`thm-characterisations-of-strictly-convex-spaces`, to a paper of Ruston of 1949, and the existence of nearest points in closed convex
subsets of reflexive strictly convex spaces to Day (Theorem 5.1.15, p. 434, and Corollary 5.1.19, p. 435 of {cite}`Megginson1998`).

Mazur and Ulam proved in 1932 that every surjective isometry between real normed spaces is affine; a short proof was given by Nica {cite:p}`Nica2013`. {prf:ref}`thm-isometries-into-strictly-convex-spaces`, in which surjectivity is replaced by a condition on the target, was proved by Baker in 1971, together with the converse. The example for the converse
follows a paper of Fischer and Muszély of 1967 (pp. 655–657 of {cite}`Baker1971`). Murasko and Szczepański follow the proof of Baker and extend it to other situations (pp. 1–2 and 6 of {cite}`MuraskoSzczepanski2026`).

% formalisation-note

The statements are formalised in Mathlib. Strictly convex sets are in `Mathlib/Analysis/Convex/Strict.lean` (by Yaël Dillies) and `Mathlib/Analysis/Convex/Topology.lean` (by Alexander Bentkamp and Yury Kudryashov), their extreme points in `Mathlib/Analysis/Convex/Strict/Extreme.lean` (by Monica Omar), strictly convex normed spaces in
`Mathlib/Analysis/Convex/StrictConvexSpace.lean` (by Yaël Dillies and Yury Kudryashov), convex combinations of several points in `Mathlib/Analysis/Convex/StrictCombination.lean` (by Joseph Myers), equality in the triangle inequality for several vectors in `Mathlib/Analysis/Convex/TriangleEquality.lean` (by Matteo Cipollina and Michail Karatarakis), and the results on betweenness and isometries in
`Mathlib/Analysis/Convex/StrictConvexBetween.lean` (by Joseph Myers).
