(sec-convex-sets)=
# Convex sets and convex hulls

A subset of a module is convex when it contains the segment between any two of its points. The convex sets are closed under arbitrary intersections, and the convex hull of a set is the smallest convex set that contains it. Over an ordered field, that hull consists of the convex combinations of finitely many points of the set.

This page contains the definition of a convex set ({prf:ref}`def-convex-set`), the intersection of convex sets ({prf:ref}`prop-intersection-convex`) and the Minkowski sum of two convex sets ({prf:ref}`prop-sum-convex`), the convex hull ({prf:ref}`def-convex-hull`), centres of mass and convex combinations ({prf:ref}`def-convex-combination`), and the description of the convex hull by convex combinations ({prf:ref}`thm-convex-hull-combinations`).

The empty set and every singleton are convex, and so is the whole module. There is no pair of points in the empty set. If $a+b=1$, then $a\cdot c+b\cdot c=(a+b)\cdot c=c$. Every scalar multiple of a point of the module is again a point of the module.

:::{prf:definition} Convex set
:label: def-convex-set

Let $K$ be a semiring with a partial order, and let $E$ be a module over $K$. A subset $s$ of $E$ is *convex* when, for all $x,y\in s$ and all $a,b\in K$ with $a\geq 0$, $b\geq 0$, and $a+b=1$, the point $a\cdot x+b\cdot y$ lies in $s$.
:::

:::{prf:proposition} Intersections of convex sets
:label: prop-intersection-convex

Let $E$ be a module over a semiring $K$ with a partial order, and let $(s_i)_{i\in I}$ be any family of convex subsets of $E$. The intersection $\bigcap_{i\in I}s_i$ is convex. In particular $E$ itself is convex, as the intersection of the empty family.
:::

:::{prf:proof}
Let $x$ and $y$ lie in every $s_i$, and let $a,b\in K$ satisfy $a\geq 0$, $b\geq 0$, and $a+b=1$. Then $a\cdot x+b\cdot y$ lies in every $s_i$, because each $s_i$ is convex, and therefore lies in the intersection. If $I$ is empty, the intersection is $E$, and $a\cdot x+b\cdot y$ lies in $E$.
:::

:::{prf:proposition} Minkowski sum of convex sets
:label: prop-sum-convex

Let $E$ be a module over a semiring $K$ with a partial order, and let $s$ and $t$ be convex subsets of $E$. The Minkowski sum $s+t=\{u+v:u\in s,\ v\in t\}$ is convex.
:::

:::{prf:proof}
Let $x=u_1+v_1$ and $y=u_2+v_2$ with $u_1,u_2\in s$ and $v_1,v_2\in t$, and let $a,b\in K$ satisfy $a\geq 0$, $b\geq 0$, and $a+b=1$. The module axioms give
$$
a\cdot x+b\cdot y=(a\cdot u_1+b\cdot u_2)+(a\cdot v_1+b\cdot v_2).
$$
The first summand lies in $s$ and the second lies in $t$, so the point lies in $s+t$.
:::

:::{prf:definition} Convex hull
:label: def-convex-hull

Let $E$ be a module over a semiring $K$ with a partial order, and let $s$ be a subset of $E$. The *convex hull* $\operatorname{conv}_K(s)$ is the intersection of all convex subsets of $E$ that contain $s$. It is convex, it contains $s$, and it is contained in every convex subset of $E$ that contains $s$.
:::

:::{prf:definition} Centres of mass and convex combinations
:label: def-convex-combination

Let $K$ be an ordered field, let $E$ be a vector space over $K$, and let $t$ be a finite set. For a family of points $(z_i)_{i\in t}$ in $E$ and a family of scalars $(w_i)_{i\in t}$, the *centre of mass* is
$$
\Bigl(\sum_{i\in t}w_i\Bigr)^{-1}\cdot\sum_{i\in t}w_i\cdot z_i
$$
whenever $\sum_{i\in t}w_i\neq 0$. The scalars $(w_i)_{i\in t}$ are *convex weights* when $w_i\geq 0$ for every $i\in t$ and $\sum_{i\in t}w_i=1$. The point $\sum_{i\in t}w_i\cdot z_i$ is then a *convex combination* of the points $z_i$; it equals the centre of mass, and the sum of the weights is not zero.
:::

:::{prf:theorem} Convex hulls and convex combinations
:label: thm-convex-hull-combinations

Let $K$ be an ordered field, let $E$ be a vector space over $K$, and let $s$ be a subset of $E$. A point $x$ of $E$ lies in $\operatorname{conv}_K(s)$ if and only if there exist a finite set $t$, points $z_i\in s$, and convex weights $w_i$ such that $x=\sum_{i\in t}w_i\cdot z_i$.
:::

:::{prf:proof}
Write $C$ for the set of all such convex combinations of points of $s$. If $x\in s$, then $x=1\cdot x$, so $s\subseteq C$.

Let $F$ be a convex set containing $s$, and let $x=\sum_{i\in t}w_i\cdot z_i$ be a convex combination of points of $s$. Dropping the indices with weight zero does not change the sum, so one may assume that every weight is positive. Proceed by induction on the number $m$ of indices. The sum of the weights is $1$, so $m\geq 1$. If $m=1$, then $x$ equals the corresponding point of $s$, hence lies in $F$. If $m\geq 2$, every weight is strictly less than $1$, because the other weights are positive and the weights sum to $1$. Choose $i_0$, and set $\sigma=1-w_{i_0}>0$ and
$$
y=\sum_{i\neq i_0}(w_i/\sigma)\cdot z_i.
$$
The scalars $w_i/\sigma$ are convex weights on a family of $m-1$ points of $s$, so $y\in F$ by induction. Then $w_{i_0}+\sigma=1$ and $x=w_{i_0}\cdot z_{i_0}+\sigma\cdot y$, so $x\in F$. Thus $C$ is contained in every convex set that contains $s$, and $C\subseteq\operatorname{conv}_K(s)$.

It remains to show that $C$ is convex. Let $x=\sum_{i\in t}w_i\cdot z_i$ and $y=\sum_{j\in u}v_j\cdot y_j$ be points of $C$, and let $a,b\geq 0$ satisfy $a+b=1$. Form the disjoint union of the two index sets, keep the points $z_i$ and $y_j$, and give them the weights $aw_i$ and $bv_j$. These weights are nonnegative and sum to $a+b=1$, and
$$
a\cdot x+b\cdot y=\sum_{i\in t}(aw_i)\cdot z_i+\sum_{j\in u}(bv_j)\cdot y_j.
$$
So $a\cdot x+b\cdot y$ lies in $C$. The set $C$ is a convex set containing $s$, and therefore $\operatorname{conv}_K(s)\subseteq C$.
:::

% history

The convex hull is stated for a semiring and, from the combinations onward, for an ordered field. The convex combination is stated for an ordered field. The centre of mass is undefined when the weights sum to zero. No source for these statements was opened, so the page does not attribute them. Extreme points are not restated here and are on the page on [extreme points and dual spaces](#sec-extreme-points).

% formalisation-note

The formalisation note is written in a later pass.


