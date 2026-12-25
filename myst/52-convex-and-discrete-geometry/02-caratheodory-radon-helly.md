(sec-caratheodory-radon-helly)=
# Carathéodory's theorem, Radon's theorem, and Helly's theorem

Three theorems describe how convex sets depend on the dimension of the space. In a space of dimension $d$, every point of the convex hull of a set is a convex combination of at most $d+1$ points of the set. Every $d+2$ points can be divided into two parts whose convex hulls have a common point. If every $d+1$ sets of a finite family of at least $d+1$ convex sets have a common point, all sets of the family have a common point. The theorems hold in vector spaces over an ordered field.

For example, let $d=2$. Every point of the convex hull of a subset of the plane lies in a triangle, possibly degenerate, whose vertices belong to the set. Of four points in the plane, either one lies in the triangle formed by the other three, or the points are the endpoints of two segments that meet. For $d=1$, a finite family of intervals of the line has a common point if every two of the intervals meet. The intervals $[n,\infty)$ with $n\in\mathbb{N}$ show that this fails for infinite families, unless the sets are compact.

This page contains

* the definition of affinely independent families of points ({prf:ref}`def-affine-independent`), and the bound $d+1$ for the number of their members in a space of dimension $d$ ({prf:ref}`lem-affine-independent-card`);
* Carathéodory's theorem, by which every point of a convex hull lies in the convex hull of an affinely independent finite subset ({prf:ref}`thm-caratheodory`);
* Radon's theorem, by which every affinely dependent family has two complementary parts whose convex hulls meet ({prf:ref}`thm-radon`);
* Helly's theorem on common points of convex sets, for finite families ({prf:ref}`thm-helly-finite`) and for arbitrary families of compact sets ({prf:ref}`thm-helly-compact`).

:::{prf:definition} Affine independence
:label: def-affine-independent

Let $E$ be a vector space over a field $K$, and let $(p_i)_{i\in I}$ be a family of points of $E$. The family is *affinely independent* if, for every finite subset $s$ of $I$ and every family of scalars $(w_i)_{i\in s}$ with $\sum_{i\in s}w_i=0$ and $\sum_{i\in s}w_i\cdot p_i=0$, one has $w_i=0$ for every $i\in s$. Otherwise the family is *affinely dependent*. A set of points is affinely independent if the family of its elements, indexed by the set itself, is affinely independent.
:::

The members of an affinely independent family are distinct. If $p_i=p_j$ with $i\neq j$, the weights $1$ at $i$ and $-1$ at $j$ contradict the definition.

:::{prf:lemma} Cardinality of an affinely independent family
:label: lem-affine-independent-card

Let $E$ be a vector space over a field $K$ of finite dimension $d$. Every affinely independent family of points of $E$ has at most $d+1$ members. In particular every family of $d+2$ points of $E$ is affinely dependent.
:::

:::{prf:proof}
Every subfamily of an affinely independent family is affinely independent, so it is enough to consider a finite family $p_0,\dots,p_n$. The vectors $p_1-p_0,\dots,p_n-p_0$ are linearly independent. To see this, let $\sum_{i=1}^n c_i\cdot(p_i-p_0)=0$, and let $w_i=c_i$ for $i\geq 1$ and $w_0=-\sum_{i=1}^n c_i$. Then $\sum_{i=0}^n w_i=0$ and
$$
\sum_{i=0}^n w_i\cdot p_i=\sum_{i=1}^n c_i\cdot(p_i-p_0)=0,
$$
so every $w_i$ is $0$, and hence every $c_i$ is $0$. A linearly independent set in $E$ has at most $d$ elements ({prf:ref}`prop-dimension-of-subspaces`). So $n\leq d$, and the family has at most $d+1$ members.
:::

:::{prf:theorem} Carathéodory's theorem
:label: thm-caratheodory

Let $K$ be an ordered field, let $E$ be a vector space over $K$, and let $s$ be a subset of $E$. Every point of $\operatorname{conv}_K(s)$ lies in $\operatorname{conv}_K(t)$ for some affinely independent finite subset $t$ of $s$. So $\operatorname{conv}_K(s)$ is the union of the sets $\operatorname{conv}_K(t)$, where $t$ runs through the affinely independent finite subsets of $s$. If $E$ has finite dimension $d$, these sets $t$ have at most $d+1$ points.
:::

:::{prf:proof}
Let $x\in\operatorname{conv}_K(s)$. By {prf:ref}`thm-convex-hull-combinations` the point $x$ is a convex combination of finitely many points of $s$. So there are finite subsets $t$ of $s$ with $x\in\operatorname{conv}_K(t)$. Choose such a set $t$ with the least possible number of points. We show that $t$ is affinely independent.

Suppose that it is not. Then there are scalars $g(y)$, for $y\in t$, that are not all $0$, with $\sum_{y\in t}g(y)=0$ and $\sum_{y\in t}g(y)\cdot y=0$. The definition gives them for the points of a subset of $t$, and we let $g(y)=0$ for the other points. Since the sum of the scalars $g(y)$ is $0$ and they are not all $0$, some of them are positive. By {prf:ref}`thm-convex-hull-combinations` there are convex weights $f(y)$, for $y\in t$, with $x=\sum_{y\in t}f(y)\cdot y$. To get them, add the weights of equal points, and give the weight $0$ to the points of $t$ that do not occur. Among the points $y\in t$ with $g(y)>0$ let $y_0$ be one for which the quotient $f(y)/g(y)$ is least, and let $\lambda=f(y_0)/g(y_0)$. Then $\lambda\geq 0$. Let $k(y)=f(y)-\lambda g(y)$ for $y\in t$. Then $\sum_{y\in t}k(y)=1$, $\sum_{y\in t}k(y)\cdot y=x$, and $k(y_0)=0$. If $g(y)>0$, then $f(y)/g(y)\geq\lambda$, so $k(y)\geq 0$. If $g(y)\leq 0$, then $k(y)\geq f(y)\geq 0$. So the scalars $k(y)$ with $y\neq y_0$ are convex weights, and $x$ is a convex combination of the points of $t\setminus\{y_0\}$. By {prf:ref}`thm-convex-hull-combinations` the point $x$ lies in $\operatorname{conv}_K(t\setminus\{y_0\})$, against the choice of $t$.

Conversely, if $t\subseteq s$, then $\operatorname{conv}_K(s)$ is a convex set that contains $t$, so $\operatorname{conv}_K(t)\subseteq\operatorname{conv}_K(s)$. This proves the description of $\operatorname{conv}_K(s)$ as a union. If $E$ has finite dimension $d$, {prf:ref}`lem-affine-independent-card` shows that an affinely independent set has at most $d+1$ points.
:::

:::{prf:theorem} Radon's theorem
:label: thm-radon

Let $K$ be an ordered field, let $E$ be a vector space over $K$, and let $(p_i)_{i\in I}$ be an affinely dependent family of points of $E$. Then there is a subset $J$ of $I$ such that the sets
$$
\operatorname{conv}_K\{p_i:i\in J\}\quad\text{and}\quad\operatorname{conv}_K\{p_i:i\in I\setminus J\}
$$
have a common point. In particular, if $E$ has finite dimension $d$, there is such a set $J$ for every family of $d+2$ points of $E$.
:::

:::{prf:proof}
There are a finite subset $s$ of $I$ and scalars $w_i$, for $i\in s$, that are not all $0$, with $\sum_{i\in s}w_i=0$ and $\sum_{i\in s}w_i\cdot p_i=0$. Let $J=\{i\in s:w_i>0\}$ and $J'=\{i\in s:w_i\leq 0\}$, and let $W=\sum_{i\in J}w_i$. Since the scalars $w_i$ are not all $0$ and their sum is $0$, the set $J$ is not empty. So $W>0$. Moreover $\sum_{i\in J'}(-w_i)=W$ and $\sum_{i\in J'}(-w_i)\cdot p_i=\sum_{i\in J}w_i\cdot p_i$. So
$$
\sum_{i\in J}(w_i/W)\cdot p_i=\sum_{i\in J'}(-w_i/W)\cdot p_i.
$$
Both sides are convex combinations. By {prf:ref}`thm-convex-hull-combinations` this point lies in $\operatorname{conv}_K\{p_i:i\in J\}$ and in $\operatorname{conv}_K\{p_i:i\in J'\}$. The second set is contained in $\operatorname{conv}_K\{p_i:i\in I\setminus J\}$, because $J'\subseteq I\setminus J$.

If $E$ has finite dimension $d$, every family of $d+2$ points is affinely dependent by {prf:ref}`lem-affine-independent-card`.
:::

:::{prf:theorem} Helly's theorem
:label: thm-helly-finite

Let $K$ be an ordered field, and let $E$ be a vector space over $K$ of finite dimension $d$. Let $F_1,\dots,F_n$ be convex subsets of $E$, where $n\geq d+1$. If every $d+1$ of these sets have a common point, then $F_1\cap\dots\cap F_n$ is not empty.
:::

:::{prf:proof}
We use induction on $n$. If $n=d+1$, there is nothing to prove. Let $n\geq d+2$, and suppose that the theorem holds for $n-1$ sets. By the inductive hypothesis there is, for every $i\in\{1,\dots,n\}$, a point $a_i$ that lies in $F_k$ for every $k\neq i$.

The family $(a_i)_{1\leq i\leq n}$ has at least $d+2$ members. By {prf:ref}`thm-radon`, applied to $d+2$ of them, there are disjoint subsets $J$ and $J'$ of $\{1,\dots,n\}$ and a point $p$ that lies in $\operatorname{conv}_K\{a_i:i\in J\}$ and in $\operatorname{conv}_K\{a_i:i\in J'\}$. Let $k\in\{1,\dots,n\}$. Then $k\notin J$ or $k\notin J'$. If $k\notin J$, then $a_i\in F_k$ for every $i\in J$. Since $F_k$ is convex, it contains $\operatorname{conv}_K\{a_i:i\in J\}$, and so $p\in F_k$. If $k\notin J'$, the same argument with $J'$ shows that $p\in F_k$. So $p$ lies in all the sets $F_k$.
:::

:::{prf:theorem} Helly's theorem for compact sets
:label: thm-helly-compact

Let $K$ be an ordered field, let $E$ be a vector space over $K$ of finite dimension $d$, and let $E$ carry a Hausdorff topology. Let $(F_i)_{i\in I}$ be a family of compact convex subsets of $E$, where $I$ has at least $d+1$ elements. If every $d+1$ of these sets have a common point, then $\bigcap_{i\in I}F_i$ is not empty.
:::

The topology need not be compatible with the vector space structure of $E$.

:::{prf:proof}
Every finite subfamily has a common point. For a subfamily with at least $d+1$ members this is {prf:ref}`thm-helly-finite`. A subfamily with fewer members is contained in one with $d+1$ members, which has a common point by assumption.

Fix $i_0\in I$. The sets $F_i$ are compact, so they are closed ({prf:ref}`thm-compact-sets-hausdorff`). For every finite subset $J$ of $I$ the set $F_{i_0}\cap\bigcap_{i\in J}F_i$ is not empty. Since $F_{i_0}$ is compact, {prf:ref}`thm-compact-criteria`(b) shows that $F_{i_0}\cap\bigcap_{i\in I}F_i=\bigcap_{i\in I}F_i$ is not empty.
:::

% history

In 1907 Carathéodory studied the power series with constant term $1$ whose real part is positive in the unit disc. The points of $\mathbb{R}^{2n}$ whose coordinates are the real and the imaginary parts of the first $n$ coefficients form, together with their limits, the smallest convex body that contains a certain closed curve. He proved that every point of this body is a convex combination of at most $n+1$ points of the curve (Section 5, pp. 109–110 of {cite}`Caratheodory1907b`). The theorem on the convex hull of an arbitrary subset of a space of finite dimension bears his name (Section 1 of {cite}`BaranyKalai2022`).

Helly found his theorem before the First World War, and he used it without proof in a lecture to the mathematical society of Vienna (p. 175 of {cite}`Helly1923`). He told Radon of it, who published a proof in 1921 {cite:p}`Radon1921`. Radon notes that convexity is enough for finitely many sets. For infinitely many sets he assumes that they are closed and that one of them is bounded, and he passes from countable families to arbitrary ones with the distance between convex bodies. The division of the points into two parts whose convex hulls meet is a step of his proof for finite families (p. 114 of {cite}`Radon1921`). Helly's own proof appeared in 1923. It uses induction on the dimension and a hyperplane that separates two disjoint convex bodies, and Helly mentions that D. König had published nearly the same proof for finite families in the meantime {cite:p}`Helly1923`.

The proof of {prf:ref}`thm-helly-finite` is Radon's. Krantz gives it for $\mathbb{R}^d$, with proofs of {prf:ref}`thm-caratheodory` and {prf:ref}`thm-radon` that the page follows (Section 1.1 of {cite}`Krantz2015`). These proofs use only the operations and the order of the scalars, so they are valid over every ordered field. The survey of Bárány and Kalai describes later theorems of this kind {cite:p}`BaranyKalai2022`.

% formalisation-note

The statements are formalised in Mathlib, in the files `Caratheodory.lean` (Johan Commelin and Kim Morrison) and `Radon.lean` (Vasily Nesterov) of the folder `Analysis/Convex`, and in the files `Independent.lean` and `FiniteDimensional.lean` (Joseph Myers) of the folder `LinearAlgebra/AffineSpace`, which contain affine independence and the bound of {prf:ref}`lem-affine-independent-card`.
