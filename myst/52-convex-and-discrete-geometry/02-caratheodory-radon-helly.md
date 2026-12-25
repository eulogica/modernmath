(sec-caratheodory-radon-helly)=
# Carathéodory's theorem, Radon's theorem, and Helly's theorem

Carathéodory's theorem writes a point of a convex hull as a point of the convex hull of an affinely independent finite set. Radon's theorem partitions an affinely dependent family into two sets whose convex hulls meet, and Helly's theorem turns a bound on the intersections of subfamilies into an intersection of the whole family. The bound of $d+1$ points uses finite dimension; the identification of the convex hull with affinely independent subsets does not.

This page contains affine independence ({prf:ref}`def-affine-independent`) and the bound on its cardinality ({prf:ref}`lem-affine-independent-card`), Carathéodory's theorem ({prf:ref}`thm-caratheodory`), Radon's theorem ({prf:ref}`thm-radon`), Helly's theorem for finite families ({prf:ref}`thm-helly-finite`), and Helly's theorem for compact sets ({prf:ref}`thm-helly-compact`).

:::{prf:definition} Affine independence
:label: def-affine-independent

Let $E$ be a vector space over a field $K$, and let $(p_i)_{i\in\iota}$ be a family of points of $E$. The family is *affinely independent* when, for every finite subset $s$ of $\iota$ and every family of scalars $(w_i)_{i\in s}$ with $\sum_{i\in s}w_i=0$ and $\sum_{i\in s}w_i\cdot p_i=0$, one has $w_i=0$ for every $i\in s$. Otherwise the family is *affinely dependent*. A finite set of points is affinely independent when the family given by listing its elements once each is affinely independent.
:::

:::{prf:lemma} Cardinality of an affinely independent set
:label: lem-affine-independent-card

Let $E$ be a vector space over a field $K$ with $\dim_K E=d$ finite. Every affinely independent family of points of $E$ has at most $d+1$ elements. In particular, every family of $d+2$ points is affinely dependent.
:::

:::{prf:proof}
It is enough to bound a finite affinely independent family, since an infinite affinely independent family would contain a finite one of any given size. Let $p_0,\dots,p_n$ be affinely independent. They are pairwise distinct: if $p_a=p_b$ with $a\neq b$, the weights $1$ at $a$, $-1$ at $b$, and $0$ elsewhere sum to $0$ and give the zero combination. The vectors $p_1-p_0,\dots,p_n-p_0$ are linearly independent. Indeed, if $\sum_{i=1}^n c_i\cdot(p_i-p_0)=0$, set $w_i=c_i$ for $i\geq 1$ and $w_0=-\sum_{i=1}^n c_i$. Then $\sum_{i=0}^n w_i=0$ and
$$
\sum_{i=0}^n w_i\cdot p_i=\sum_{i=1}^n c_i\cdot(p_i-p_0)=0,
$$
so every $w_i$ vanishes, and every $c_i$ vanishes. A linearly independent set in $E$ has at most $d$ elements ({prf:ref}`prop-dimension-of-subspaces`), so $n\leq d$ and the family has at most $d+1$ points.
:::

:::{prf:theorem} Carathéodory's theorem
:label: thm-caratheodory

Let $K$ be an ordered field, let $E$ be a vector space over $K$, and let $s$ be a subset of $E$. The convex hull $\operatorname{conv}_K(s)$ is the union of the sets $\operatorname{conv}_K(t)$ as $t$ runs through the affinely independent finite subsets of $s$. Equivalently, every point of $\operatorname{conv}_K(s)$ lies in $\operatorname{conv}_K(t)$ for some affinely independent finite subset $t$ of $s$. There is no finite-dimension hypothesis in this identification. If $\dim_K E=d$ is finite, the set $t$ may be taken with at most $d+1$ points.
:::

:::{prf:proof}
If $t\subseteq s$ is finite, then $\operatorname{conv}_K(t)\subseteq\operatorname{conv}_K(s)$, because $\operatorname{conv}_K(s)$ is a convex set containing $t$. Thus the union is contained in the convex hull.

Conversely, let $x\in\operatorname{conv}_K(s)$. By {prf:ref}`thm-convex-hull-combinations` the point $x$ is a convex combination of finitely many points of $s$, so the collection of finite subsets $t$ of $s$ with $x\in\operatorname{conv}_K(t)$ is nonempty. Choose such a $t$ with as few points as possible. The set $t$ is affinely independent. If it were not, there would be scalars $g(y)$, for $y\in t$, not all zero, with $\sum_{y\in t}g(y)=0$ and $\sum_{y\in t}g(y)\cdot y=0$. The weights $g(y)$ cannot all be nonnegative, nor all nonpositive, because a sum of nonnegative scalars is zero only when every summand is zero, and likewise for nonpositive scalars. So $g(y_1)>0$ for some $y_1$. By {prf:ref}`thm-convex-hull-combinations` again, $x=\sum_{y\in t}f(y)\cdot y$ for some convex weights $f(y)$. Among the points $y\in t$ with $g(y)>0$, choose $y_0$ at which the ratio $f(y)/g(y)$ is least, and set $\lambda=f(y_0)/g(y_0)$. The ratios exist in $K$, because each such $g(y)$ is positive. A finite nonempty subset of a totally ordered set has a least element: a singleton does, and the least element of a set of $m+1$ elements is the smaller of one element and the least element of the remaining $m$. The scalar $\lambda$ is nonnegative. Define $k(y)=f(y)-\lambda g(y)$. Then $k(y_0)=0$, $\sum_{y\in t}k(y)=1$, and $\sum_{y\in t}k(y)\cdot y=x$. If $g(y)>0$, then $f(y)/g(y)\geq\lambda$, so $k(y)\geq 0$. If $g(y)\leq 0$, then $-\lambda g(y)\geq 0$ and $f(y)\geq 0$, so again $k(y)\geq 0$. Dropping $y_0$ leaves convex weights of sum $1$, and $x$ is their combination. A relation of this kind uses both a positive and a negative weight, so $t$ has at least two points, and $t\setminus\{y_0\}$ is a strictly smaller finite subset of $s$ whose convex hull contains $x$. This contradicts the choice of $t$.

Thus $x$ lies in $\operatorname{conv}_K(t)$ for an affinely independent finite $t\subseteq s$. If $\dim_K E=d$ is finite, {prf:ref}`lem-affine-independent-card` gives $|t|\leq d+1$.
:::

:::{prf:theorem} Radon's theorem
:label: thm-radon

Let $K$ be an ordered field and let $E$ be a vector space over $K$. Let $(f_i)_{i\in\iota}$ be an affinely dependent family of points of $E$. Then there is a subset $I$ of $\iota$ such that
$$
\operatorname{conv}_K\{f_i:i\in I\}\cap\operatorname{conv}_K\{f_i:i\notin I\}
$$
is nonempty. No finite dimension is required for this partition. If $\dim_K E=d$ is finite and $\iota$ has $d+2$ elements, then every family indexed by $\iota$ is affinely dependent, so such a subset $I$ exists.
:::

:::{prf:proof}
Affine dependence gives a finite subset $s$ of $\iota$ and scalars $w_i$, not all zero, with $\sum_{i\in s}w_i=0$ and $\sum_{i\in s}w_i\cdot f_i=0$. Let $I=\{i\in s:w_i\geq 0\}$ and $J=\{i\in s:w_i<0\}$. Then $\sum_{i\in I}w_i=-\sum_{j\in J}w_j$. The sum over $I$ is positive. Suppose that it vanished. Every $w_i$ with $i\in I$ is nonnegative, and these weights sum to zero, so each of them is zero. The sum over $J$ is then zero as well. If some $j\in J$, then $w_j<0$ and every weight on $J$ is negative, so the sum over $J$ is at most $w_j$ and is therefore negative. This is impossible, and $J$ is empty. Every weight is then zero, which contradicts the choice of the weights. Let $W=\sum_{i\in I}w_i>0$, and set
$$
p=W^{-1}\cdot\sum_{i\in I}w_i\cdot f_i.
$$
The scalars $w_i/W$ are convex weights, so $p$ is a convex combination of the points $f_i$ for $i\in I$, and $p\in\operatorname{conv}_K\{f_i:i\in I\}$ by {prf:ref}`thm-convex-hull-combinations`. The same point is
$$
p=\Bigl(\sum_{j\in J}(-w_j)\Bigr)^{-1}\cdot\sum_{j\in J}(-w_j)\cdot f_j,
$$
because $\sum_{j\in J}w_j=-W$ and $\sum_{j\in J}w_j\cdot f_j=-\sum_{i\in I}w_i\cdot f_i$. The scalars $-w_j$ are positive and sum to $W$, so $p$ is a convex combination of the points $f_j$ for $j\in J$. The set $J$ is contained in the complement of $I$ in $\iota$. The convex hull of that complement is a convex set containing every point $f_j$ with $j\in J$, so it contains $p$. Thus $p$ lies in $\operatorname{conv}_K\{f_i:i\notin I\}$.

If $\dim_K E=d$ is finite and $\iota$ has $d+2$ elements, the family is affinely dependent by {prf:ref}`lem-affine-independent-card`.
:::

:::{prf:theorem} Helly's theorem
:label: thm-helly-finite

Let $K$ be an ordered field and let $E$ be a vector space over $K$ with $\dim_K E=d$ finite. Let $F_1,\dots,F_n$ be convex subsets of $E$, with $n\geq d+1$. If every subfamily of exactly $d+1$ of the sets has nonempty intersection, then $F_1\cap\cdots\cap F_n$ is nonempty.
:::

:::{prf:proof}
Proceed by induction on $n$. If $n=d+1$, the hypothesis is the claim. Suppose $n>d+1$, and that the theorem holds for families of $n-1$ convex sets. For each index $i$, the sets other than $F_i$ form a family of $n-1\geq d+1$ convex sets, and every $d+1$ of them still have nonempty intersection. By induction there is a point $a_i$ in $\bigcap_{j\neq i}F_j$.

The family $(a_i)_{1\leq i\leq n}$ has $n\geq d+2$ points, so it is affinely dependent by {prf:ref}`lem-affine-independent-card`. {prf:ref}`thm-radon` gives a subset $I$ of $\{1,\dots,n\}$ and a point $p$ that lies in both $\operatorname{conv}_K\{a_i:i\in I\}$ and $\operatorname{conv}_K\{a_i:i\notin I\}$.

Fix an index $k$. If $k\in I$, then $p$ lies in the second convex hull. For every $i\notin I$ one has $i\neq k$, so $a_i\in F_k$. The set $F_k$ is convex and contains $\{a_i:i\notin I\}$, so it contains the convex hull of that set, and $p\in F_k$. If $k\notin I$, the same argument with the first convex hull places $p$ in $F_k$. Thus $p$ lies in every $F_k$.
:::

:::{prf:theorem} Helly's theorem for compact sets
:label: thm-helly-compact

Let $K$ be an ordered field and let $E$ be a vector space over $K$ with $\dim_K E=d$ finite. Let the set $E$ also carry the structure of a Hausdorff topological space; the topology need not make the vector operations continuous. Let $(F_i)_{i\in\iota}$ be a family of compact convex subsets of $E$, indexed by a set $\iota$ with at least $d+1$ elements. If every subfamily of exactly $d+1$ of the sets has nonempty intersection, then $\bigcap_{i\in\iota}F_i$ is nonempty.
:::

:::{prf:proof}
First, every finite subfamily has nonempty intersection. Let $J\subseteq\iota$ be finite. If $|J|\leq d+1$, the hypothesis $|\iota|\geq d+1$ supplies a set $J'\subseteq\iota$ with $J\subseteq J'$ and $|J'|=d+1$. The intersection over $J'$ is nonempty, and it is contained in the intersection over $J$. If $|J|\geq d+1$, {prf:ref}`thm-helly-finite` applies to the sets indexed by $J$.

The index set is nonempty. Fix $i_0\in\iota$. Each $F_i$ is a compact subset of a Hausdorff space, so it is closed ({prf:ref}`thm-compact-sets-hausdorff`). The set $F_{i_0}$ is compact. Every finite subcollection of the closed sets $F_i$ meets $F_{i_0}$, by the finite case already proved. By the finite-intersection characterisation of compact sets ({prf:ref}`thm-compact-criteria`), the intersection of $F_{i_0}$ with all of the sets $F_i$ is nonempty. That intersection is $\bigcap_{i\in\iota}F_i$.
:::

% history

Carathéodory's theorem, Radon's theorem, and Helly's theorem are stated for an ordered field, from the combinations onward. No source for these statements was opened, so the page does not attribute them. Extreme points are not restated here and are on the page on [extreme points and dual spaces](#sec-extreme-points).

% formalisation-note

The formalisation note is written in a later pass.
