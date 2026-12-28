(sec-convex-sets)=
# Convex sets and convex hulls

A subset of a real vector space is convex if it contains the segment between any two of its points. Intersections of convex sets are convex, so every set is contained in a least convex set, its convex hull. The convex hull of a set consists of the convex combinations of its points, that is, of the weighted means of finitely many of them. The definitions of convex sets and of convex hulls need only scalars with an order, and they are stated here for semimodules over a semiring.

For example, the closed unit disc in the plane is convex. The circle that bounds the disc is not convex, because the midpoint of two opposite points of the circle is the centre. The convex hull of the circle is the disc, since every point of the disc lies on a chord of the circle.

This page contains

* the definition of a convex subset of a semimodule ({prf:ref}`def-convex-set`), and the proofs that intersections of convex sets are convex ({prf:ref}`prop-intersection-convex`) and that the sum of two convex sets is convex ({prf:ref}`prop-sum-convex`);
* the definition of the convex hull of a set ({prf:ref}`def-convex-hull`);
* the definitions of centres of mass and of convex combinations in a vector space over an ordered field ({prf:ref}`def-convex-combination`), and the theorem that the convex hull of a set is the set of the convex combinations of its points ({prf:ref}`thm-convex-hull-combinations`).

[](#sec-caratheodory-radon-helly) bounds the number of points that a convex combination needs, and [](#sec-convex-functions) is about convex functions. The extreme points of compact convex sets are on [](#sec-extreme-points). [](#sec-convex-spaces) is about sets with convex combinations that need not be subsets of a vector space.

:::{prf:definition} Convex set
:label: def-convex-set

Let $K$ be a semiring with a partial order, and let $E$ be a semimodule over $K$. A subset $s$ of $E$ is *convex* if $a\cdot x+b\cdot y\in s$ for all $x,y\in s$ and all $a,b\in K$ with $a\geq 0$, $b\geq 0$, and $a+b=1$.
:::

The empty set is convex, and so is every set $\{c\}$ with one point, because $a\cdot c+b\cdot c=(a+b)\cdot c=c$ if $a+b=1$. The order of $K$ need not be compatible with the operations of $K$. If $K$ is an ordered field, then $E$ is a vector space, and the points $a\cdot x+b\cdot y$ form the *segment* between $x$ and $y$. Over the semiring $\mathbb{N}$ of the natural numbers with the usual order every set is convex, because $a+b=1$ holds in $\mathbb{N}$ only if one of $a$ and $b$ is $0$ and the other one is $1$.

:::{prf:proposition} Intersections of convex sets
:label: prop-intersection-convex

Let $E$ be a semimodule over a semiring $K$ with a partial order, and let $(s_i)_{i\in I}$ be a family of convex subsets of $E$. The intersection $\bigcap_{i\in I}s_i$ is convex. In particular $E$ itself is convex, as the intersection of the empty family.
:::

:::{prf:proof}
Let $x$ and $y$ lie in every $s_i$, and let $a,b\in K$ satisfy $a\geq 0$, $b\geq 0$, and $a+b=1$. Each $s_i$ is convex, so $a\cdot x+b\cdot y$ lies in every $s_i$, and therefore in the intersection. If $I$ is empty, the intersection is $E$, which contains $a\cdot x+b\cdot y$.
:::

:::{prf:proposition} Minkowski sum of convex sets
:label: prop-sum-convex

Let $E$ be a semimodule over a semiring $K$ with a partial order, and let $s$ and $t$ be convex subsets of $E$. The *Minkowski sum* $s+t=\{u+v:u\in s,\ v\in t\}$ is convex.
:::

:::{prf:proof}
Let $x=u_1+v_1$ and $y=u_2+v_2$ with $u_1,u_2\in s$ and $v_1,v_2\in t$, and let $a,b\in K$ satisfy $a\geq 0$, $b\geq 0$, and $a+b=1$. Then
$$
a\cdot x+b\cdot y=(a\cdot u_1+b\cdot u_2)+(a\cdot v_1+b\cdot v_2).
$$
The first summand lies in $s$, and the second one lies in $t$. So $a\cdot x+b\cdot y$ lies in $s+t$.
:::

:::{prf:definition} Convex hull
:label: def-convex-hull

Let $E$ be a semimodule over a semiring $K$ with a partial order, and let $s$ be a subset of $E$. The *convex hull* $\operatorname{conv}_K(s)$ of $s$ is the intersection of all convex subsets of $E$ that contain $s$. It is convex by {prf:ref}`prop-intersection-convex`, so it is the least convex subset of $E$ that contains $s$.
:::

:::{prf:definition} Centres of mass and convex combinations
:label: def-convex-combination

Let $K$ be an ordered field, let $E$ be a vector space over $K$, and let $t$ be a finite set. Let $(z_i)_{i\in t}$ be a family of points of $E$, and let $(w_i)_{i\in t}$ be a family of scalars with $\sum_{i\in t}w_i\neq 0$. The *centre of mass* of the points $z_i$ with the weights $w_i$ is
$$
\Bigl(\sum_{i\in t}w_i\Bigr)^{-1}\cdot\sum_{i\in t}w_i\cdot z_i.
$$
The scalars $w_i$ are *convex weights* if $w_i\geq 0$ for every $i\in t$ and $\sum_{i\in t}w_i=1$. In this case the centre of mass is $\sum_{i\in t}w_i\cdot z_i$, and it is called a *convex combination* of the points $z_i$.
:::

:::{prf:theorem} Convex hulls and convex combinations
:label: thm-convex-hull-combinations

Let $K$ be an ordered field, let $E$ be a vector space over $K$, and let $s$ be a subset of $E$. A point $x$ of $E$ lies in $\operatorname{conv}_K(s)$ if and only if there are a finite set $t$, points $z_i\in s$, and convex weights $w_i$, for $i\in t$, such that $x=\sum_{i\in t}w_i\cdot z_i$.
:::

:::{prf:proof}
Let $C$ be the set of the convex combinations of points of $s$. If $x\in s$, then $x=1\cdot x$. So $s\subseteq C$.

Let $F$ be a convex set that contains $s$, and let $x=\sum_{i\in t}w_i\cdot z_i$ be a convex combination of points of $s$. We show by induction on the number $m$ of the elements of $t$ that $x\in F$. The indices with weight $0$ do not change the sum, so every weight may be assumed to be positive. The sum of the weights is $1$, so $m\geq 1$. If $m=1$, then $x$ is a point of $s$ and lies in $F$. Let $m\geq 2$. Every weight is smaller than $1$, because the other weights are positive and the sum is $1$. Choose $j\in t$, and let $\sigma=1-w_j>0$ and
$$
y=\sum_{i\neq j}(w_i/\sigma)\cdot z_i.
$$
The scalars $w_i/\sigma$ with $i\neq j$ are convex weights, so $y\in F$ by the inductive hypothesis. Since $w_j+\sigma=1$ and $x=w_j\cdot z_j+\sigma\cdot y$, the point $x$ lies in $F$. So $C$ is contained in every convex set that contains $s$, and $C\subseteq\operatorname{conv}_K(s)$.

It remains to show that $C$ is convex, because then $\operatorname{conv}_K(s)\subseteq C$. Let $x=\sum_{i\in t}w_i\cdot z_i$ and $x'=\sum_{j\in t'}w'_j\cdot z'_j$ be points of $C$, where $t$ and $t'$ may be assumed to be disjoint, and let $a,b\geq 0$ satisfy $a+b=1$. Then
$$
a\cdot x+b\cdot x'=\sum_{i\in t}(aw_i)\cdot z_i+\sum_{j\in t'}(bw'_j)\cdot z'_j.
$$
The weights $aw_i$ and $bw'_j$ are nonnegative, and their sum is $a+b=1$. So $a\cdot x+b\cdot x'$ lies in $C$.
:::

% history

In 1896 Minkowski studied convex bodies in his book on the geometry of numbers. He calls them nowhere concave bodies. They are the sets of points of the space of $n$ dimensions that meet every line in the empty set, in a point, or in a segment, and that contain $n+1$ points which do not lie in a hyperplane. He shows that a set has the first property if and only if it is closed and bounded and contains with any two of its points the segment between them (Section 52, pp. 200–201 of {cite}`Minkowski1896`). Krantz calls this the first specific definition of convexity (Preface of {cite}`Krantz2015`). Carathéodory took over Minkowski's definition in 1907, with the word convex, and he determined the smallest convex body that contains a certain curve (pp. 99 and 110 of {cite}`Caratheodory1907b`).

The page follows Zălinescu (pp. 1–2 of {cite}`Zalinescu2002`) and Krantz (Section 1.1 of {cite}`Krantz2015`), who define convex sets and convex hulls in real vector spaces. Zălinescu states {prf:ref}`prop-intersection-convex` and {prf:ref}`thm-convex-hull-combinations` as exercises. The definitions for semimodules over a semiring with a partial order are those of the library Mathlib.

% formalisation-note

The statements are formalised in Mathlib, in the files `Basic.lean` (Alexander Bentkamp, Yury Kudryashov, and Yaël Dillies), `Hull.lean` (Yury Kudryashov and Yaël Dillies), and `Combination.lean` (Yury Kudryashov) of the folder `Analysis/Convex`.
