(sec-delone-sets)=
# Delone sets

A Delone set is a set of points in a metric space that are neither too close to each other nor too far apart: the distances between its points have a positive lower bound, and the distances of all points of the space from the set have an upper bound. The lattices in Euclidean spaces are examples. There are also Delone sets that have no periods, but contain only finitely many patterns of any given size. Such sets are models for the positions of the atoms in a solid.

For example, the set $\mathbb{Z}^2$ is a Delone set in the plane, since different points have at least the distance $1$, and every point of the plane has at most the distance $\frac{\sqrt2}{2}$ from $\mathbb{Z}^2$. The set $\mathbb{Z}\times\{0\}$ is not a Delone set in the plane, and neither is $\mathbb{Q}^2$.

This page contains

* the definition of uniformly discrete sets, relatively dense sets, and Delone sets ({prf:ref}`def-delone-set`), with their basic properties ({prf:ref}`prop-properties-of-delone-sets`), the existence of Delone sets ({prf:ref}`thm-existence-of-delone-sets`), and their images under bi-Lipschitz maps ({prf:ref}`prop-images-of-delone-sets`);
* lattices, and Delone sets that are invariant under a lattice ({prf:ref}`thm-periodic-delone-sets`);
* sets of finite local complexity ({prf:ref}`def-finite-local-complexity`), their characterisation by the differences of their points and by the patches of one radius ({prf:ref}`thm-finite-local-complexity`), and Meyer sets ({prf:ref}`def-meyer-set` and {prf:ref}`prop-meyer-sets`);
* Voronoi cells ({prf:ref}`def-voronoi-cell`), which for a Delone set are polytopes that cover the space ({prf:ref}`thm-voronoi-cells-of-a-delone-set`);
* examples, among them a Meyer set on the line without periods ({prf:ref}`ex-delone-sets`).

Nets and separated sets are defined on [](#sec-covering-numbers). For subsets $A$ and $B$ of an abelian group, $A+B$ and $A-B$ are the sets of the sums $a+b$ and of the differences $a-b$ with $a\in A$ and $b\in B$. A *Euclidean space* on this page is a real vector space of finite dimension with an inner product $\langle\cdot,\cdot\rangle$, with the norm $|x|=\sqrt{\langle x,x\rangle}$ and the distance $|x-y|$.

(sec-delone-sets-in-metric-spaces)=
## Delone sets in metric spaces

:::{prf:definition} Delone set
:label: def-delone-set

Let $X$ be a metric space, and let $D$ be a subset of $X$.

1. The set $D$ is *uniformly discrete* if it is $r$-separated for a real number $r>0$, that is, if $d(p,q)>r$ for all different points $p,q\in D$.
2. The set $D$ is *relatively dense* in $X$ if it is an $R$-net for $X$ for a real number $R>0$, that is, if for every $x\in X$ there is $p\in D$ with $d(x,p)\leq R$.
3. The set $D$ is a *Delone set* in $X$ if it is uniformly discrete and relatively dense in $X$.
:::

A Delone set in a nonempty space is not empty. The constants $r$ and $R$ are not part of the definition of a Delone set, and conventions for them differ. It is also usual to require that every open ball of radius $r$ contains at most one point of $D$. In a normed space this means that different points of $D$ have at least the distance $2r$.

:::{prf:proposition} Properties of Delone sets
:label: prop-properties-of-delone-sets

Let $X$ be a metric space, let $r>0$, and let $D\subseteq X$ be $r$-separated.

1. Every closed ball of radius $\frac r2$ in $X$ contains at most one point of $D$.
2. The set $D$ is closed in $X$, and its subspace topology is discrete.
3. If $X$ is a proper space, for example a Euclidean space, and $B\subseteq X$ is bounded, then $D\cap B$ is finite.
4. If $X$ is a real normed space, $X\neq0$, and $D$ is an $R$-net for $X$, then $r\leq2R$.
:::

:::{prf:proof}
(1) Two points of a closed ball of radius $\frac r2$ have at most the distance $r$.

(2) This is {prf:ref}`prop-uniformly-discrete`.

(3) A Euclidean space is proper. This is clear in dimension $0$, and in dimension $n\geq1$ an orthonormal basis identifies the space with $\mathbb{R}^n$, which is proper by {prf:ref}`thm-heine-borel` (3). The closure of $B$ is compact by {prf:ref}`thm-heine-borel` (1). So $B$ is contained in the union of finitely many open balls of radius $\frac r2$, and each of them contains at most one point of $D$ by (1).

(4) The set $D$ is not empty. Let $p\in D$, let $e\in X$ be a vector with $\|e\|=1$, and let $\delta>0$. There is $q\in D$ with $\|p+(R+\delta)e-q\|\leq R$. Since $\|p+(R+\delta)e-p\|=R+\delta>R$, we have $q\neq p$. So $r<\|p-q\|\leq2R+\delta$. This holds for all $\delta>0$, and therefore $r\leq2R$.
:::

:::{prf:theorem} Existence of Delone sets
:label: thm-existence-of-delone-sets

Let $X$ be a metric space, and let $\varepsilon>0$. Every $\varepsilon$-separated subset of $X$ is contained in a maximal $\varepsilon$-separated subset of $X$. Every maximal $\varepsilon$-separated subset of $X$ is a Delone set in $X$ and an $\varepsilon$-net for $X$. In particular every metric space contains a Delone set.
:::

:::{prf:proof}
Let $\mathcal{C}$ be a nonempty chain of $\varepsilon$-separated subsets of $X$. Two different points of $\bigcup\mathcal{C}$ belong to a common member of $\mathcal{C}$, so their distance is greater than $\varepsilon$, and $\bigcup\mathcal{C}$ is $\varepsilon$-separated. So the first statement follows from Zorn's lemma, {prf:ref}`thm-zorn-lemma` (2). A maximal $\varepsilon$-separated subset of $X$ is an $\varepsilon$-net for $X$ by {prf:ref}`prop-maximal-separated-sets`. For the last statement, start from the empty set.
:::

:::{prf:proposition} Images of Delone sets
:label: prop-images-of-delone-sets

Let $X$ and $Y$ be metric spaces, and let $f\colon X\to Y$ be a surjective map that is $K$-Lipschitz and $L$-antilipschitz with real numbers $K,L>0$. If $D\subseteq X$ is $r$-separated and an $R$-net for $X$ with $r,R>0$, then $f(D)$ is $\frac rL$-separated and a $KR$-net for $Y$. So the image of a Delone set under $f$ is a Delone set.
:::

:::{prf:proof}
This is {prf:ref}`prop-nets` (2), since $f(X)=Y$.
:::

In particular the images of Delone sets under surjective isometric maps, and under translations and dilations $x\mapsto cx$ with $c\neq0$ of a normed space, are Delone sets. If two norms on a real vector space are equivalent, then they have the same Delone sets. Any two norms on $\mathbb{R}^n$ are equivalent by {prf:ref}`thm-finite-dimensional-norms`, and so it does not depend on the norm whether a subset of $\mathbb{R}^n$ is a Delone set.

(sec-periodic-delone-sets)=
## Lattices and periodic sets

A *lattice* in a Euclidean space $E$ is a subgroup of $E$ that is generated by a basis of the vector space $E$ ({prf:ref}`def-dual-lattice`).

:::{prf:theorem} Lattices and periodic Delone sets
:label: thm-periodic-delone-sets

Let $E$ be a Euclidean space.

1. A subgroup of the additive group $E$ is a Delone set in $E$ if and only if it is a lattice in $E$.
2. Let $L$ be a lattice in $E$, and let $D$ be a nonempty subset of $E$ with $D+L\subseteq D$. Then $D$ is a Delone set in $E$ if and only if there is a finite set $F\subseteq E$ with $D=F+L$.
:::

:::{prf:proof}
(1) Let the subgroup $L$ be a Delone set. By {prf:ref}`prop-properties-of-delone-sets` (3) every ball contains only finitely many elements of $L$. Since $L$ is relatively dense, it is a lattice by {prf:ref}`lem-lattice-criteria`. Conversely let $L$ be a lattice. By {prf:ref}`lem-lattice-criteria` it is relatively dense, and it has only finitely many elements $l$ with $|l|\leq1$. So there is a real number $r$ with $0<r<1$ such that $|l|>r$ for all $l\in L\setminus\{0\}$. The difference of two different elements of $L$ belongs to $L\setminus\{0\}$, so $L$ is $r$-separated.

(2) Let $D$ be a Delone set. By (1) there is $R>0$ such that $L$ is an $R$-net for $E$. The set $F=\{p\in D:|p|\leq R\}$ is finite by {prf:ref}`prop-properties-of-delone-sets` (3), and $F+L\subseteq D$. Let $p\in D$, and let $l\in L$ satisfy $|p-l|\leq R$. Then $p-l\in D$, because $-l\in L$. So $p-l\in F$, and $p\in F+L$.

Conversely let $D=F+L$ with a finite set $F$, which is not empty, because $D$ is not empty. The set $D$ contains a translate of $L$, and so it is relatively dense. The differences of points of $D$ belong to the finite union of the sets $g+L$ with $g\in F-F$. If $|g+l|\leq1$ with $l\in L$, then $|l|\leq1+|g|$. So by {prf:ref}`lem-lattice-criteria` only finitely many elements $v\in(F-F)+L$ satisfy $|v|\leq1$, and there is a real number $r$ with $0<r<1$ such that $|v|>r$ for all those that are not zero. Hence $D$ is $r$-separated.
:::

A set $F+L$ with a lattice $L$ and a nonempty finite set $F$ is also called an ideal crystal.

(sec-finite-local-complexity)=
## Finite local complexity and Meyer sets

:::{prf:definition} Patches and finite local complexity
:label: def-finite-local-complexity

Let $D$ be a Delone set in a Euclidean space $E$. For $p\in D$ and a real number $T>0$, the *$T$-patch* of $D$ at $p$ is the set
$$
P_T(p)=\{q-p:q\in D,\ |q-p|\leq T\}.
$$
The set $D$ has *finite local complexity* if for every $T>0$ the set $\{P_T(p):p\in D\}$ of its $T$-patches is finite.
:::

So a Delone set has finite local complexity if, for every radius, only finitely many patterns occur in it up to translations. Delone sets with this property are also called Delone sets of finite type.

:::{prf:theorem} Characterisations of finite local complexity
:label: thm-finite-local-complexity

Let $D$ be a Delone set in a Euclidean space $E$, and let $R>0$ be such that $D$ is an $R$-net for $E$. The following conditions are equivalent:

* (a) $D$ has finite local complexity;
* (b) the intersection of $D-D$ with every bounded subset of $E$ is finite;
* (c) the set of the $2R$-patches of $D$ is finite.
:::

:::{prf:proof}
Condition (a) implies (c). Suppose that (b) holds, and let $T>0$. Every $T$-patch of $D$ is a subset of the finite set $\{v\in D-D:|v|\leq T\}$, which has only finitely many subsets. So (a) holds.

Suppose that (c) holds. By {prf:ref}`prop-properties-of-delone-sets` (3) every patch is finite. So the union $V$ of all $2R$-patches of $D$ is finite. Let $T>0$. We show that only finitely many elements $v\in D-D$ satisfy $|v|\leq T$.

Let $r>0$ be such that $D$ is $r$-separated. The ball $B[0,T+R]$ is compact by {prf:ref}`thm-heine-borel` (3) if $E\neq0$, and clearly if $E=0$. So it is contained in the union of finitely many balls of radius $\frac r2$, say of $N$ balls. By translation and {prf:ref}`prop-properties-of-delone-sets` (1), every closed ball of radius $T+R$ contains at most $N$ points of $D$.

Let $p,q\in D$ with $|q-p|\leq T$, and let $S$ be the segment between $p$ and $q$. Let $D_S$ be the set of all $x\in D$ for which $B[x,R]$ meets $S$. It contains $p$ and $q$. Every point of $S$ has at most the distance $T$ from $p$, so $D_S\subseteq B[p,T+R]$, and $D_S$ has at most $N$ elements. Since $D$ is an $R$-net, the balls $B[x,R]$ with $x\in D_S$ cover $S$.

Let $D'$ be the set of all $x\in D_S$ for which there is a finite sequence $p=x_0,x_1,\dots,x_m=x$ in $D_S$ with $|x_i-x_{i-1}|\leq2R$ for $i=1,\dots,m$. Let $A$ be the union of the balls $B[x,R]$ with $x\in D'$, and $A'$ the union of those with $x\in D_S\setminus D'$. These sets are closed, and they cover $S$. If they had a common point, then there would be $x\in D'$ and $y\in D_S\setminus D'$ with $|x-y|\leq2R$, and $y$ would belong to $D'$, a contradiction. So $A$ and $A'$ are disjoint. The segment $S$ is path-connected, and so it is connected by {prf:ref}`prop-path-connected-spaces` (1). It meets $A$ in $p$. By {prf:ref}`prop-connected-subsets` (2) we have $S\subseteq A$. Every ball $B[x,R]$ with $x\in D_S$ meets $S$, so $D_S\setminus D'$ is empty, and $q\in D'$.

So there is a sequence $p=x_0,\dots,x_m=q$ in $D_S$ with $|x_i-x_{i-1}|\leq2R$. If we choose it with the least possible $m$, its members are different, and $m<N$. The differences $x_i-x_{i-1}$ belong to $V$. Therefore $q-p$ is a sum of fewer than $N$ elements of $V$. There are only finitely many such sums.
:::

:::{prf:definition} Meyer set
:label: def-meyer-set

A *Meyer set* in a Euclidean space $E$ is a Delone set $D$ in $E$ for which the set $D-D$ is uniformly discrete.
:::

The set $D-D$ contains a translate of $D$, and so it is relatively dense. Therefore $D$ is a Meyer set if and only if $D$ and $D-D$ are Delone sets.

:::{prf:proposition} Meyer sets
:label: prop-meyer-sets

Let $E$ be a Euclidean space.

1. Every Meyer set in $E$ has finite local complexity.
2. Let $D$ be a Delone set in $E$. If there is a finite set $F\subseteq E$ with $D-D\subseteq D+F$, then $D$ is a Meyer set.
3. If $L$ is a lattice in $E$ and $F\subseteq E$ is finite and not empty, then $F+L$ is a Meyer set.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-properties-of-delone-sets` (3) the intersection of the uniformly discrete set $D-D$ with every bounded set is finite. So the statement follows from {prf:ref}`thm-finite-local-complexity`.

(2) Let $W=D-D$. Then
$$
W-W\subseteq(D+F)-(D+F)=(D-D)+(F-F)\subseteq D+G\qquad\text{with }G=F+(F-F),
$$
and $G$ is finite. The intersection of $D+G$ with a bounded set is finite, because this is true for $D$ by {prf:ref}`prop-properties-of-delone-sets` (3), and so for each of the finitely many translates $D+g$. Hence only finitely many elements $w\in W-W$ satisfy $|w|\leq1$, and there is a real number $r$ with $0<r<1$ such that $|w|>r$ for all those that are not zero. So $W$ is $r$-separated.

(3) The sets $F+L$ and $(F+L)-(F+L)=(F-F)+L$ are Delone sets by {prf:ref}`thm-periodic-delone-sets` (2). In particular the second one is uniformly discrete.
:::

(sec-voronoi-cells)=
## Voronoi cells

:::{prf:definition} Voronoi cell
:label: def-voronoi-cell

Let $X$ be a metric space, let $D\subseteq X$, and let $p\in D$. The *Voronoi cell* of $p$ with respect to $D$ is the set
$$
V(p)=\{x\in X:d(x,p)\leq d(x,q)\text{ for all }q\in D\}.
$$
:::

So the cell of $p$ consists of the points of $X$ for which no point of $D$ is nearer than $p$.

:::{prf:theorem} Voronoi cells of a Delone set
:label: thm-voronoi-cells-of-a-delone-set

Let $E$ be a Euclidean space, and let $D\subseteq E$ be $r$-separated and an $R$-net for $E$ with $r,R>0$. Let $V(p)$ be the Voronoi cell of $p\in D$ with respect to $D$.

1. We have $B[p,\frac r2]\subseteq V(p)\subseteq B[p,R]$ for all $p\in D$.
2. The cell $V(p)$ is determined by the points of $D$ near $p$:
   $$
   V(p)=\{x\in E:|x-p|\leq|x-q|\text{ for all }q\in D\text{ with }|q-p|\leq2R\}.
   $$
3. In the coordinates of an orthonormal basis of $E$ the cell $V(p)$ is a polytope, and $p$ is an interior point of it.
4. The cells $V(p)$ with $p\in D$ cover $E$, and $\operatorname{int}(V(p))\cap V(q)=\emptyset$ for all different points $p,q\in D$.
5. If $D$ has finite local complexity, then the set $\{V(p)-p:p\in D\}$ is finite.
:::

:::{prf:proof}
For $x\in E$ and $p,q\in D$ we have

$$
|x-q|^2-|x-p|^2=|q|^2-|p|^2-2\langle q-p,x\rangle.
$$ (eq-voronoi-half-space)

So the condition $|x-p|\leq|x-q|$ is a linear inequality for $x$, and it holds on a convex set.

(1) Let $|x-p|\leq\frac r2$, and let $q\in D$ be different from $p$. Then $|x-q|\geq|p-q|-|x-p|>r-\frac r2\geq|x-p|$. So $x\in V(p)$. Now let $x\in V(p)$. There is $q\in D$ with $|x-q|\leq R$, and $|x-p|\leq|x-q|\leq R$.

(2) Let $W$ be the set on the right side. It contains $V(p)$, and it is convex and contains $p$. We show first that $W\subseteq B[p,R]$. Suppose that there is $x\in W$ with $|x-p|>R$. The set of all $q\in D$ with $|q-p|\leq2R+1$ is finite by {prf:ref}`prop-properties-of-delone-sets` (3). So there is $\delta$ with $0<\delta\leq1$ such that every $q\in D$ with $|q-p|\leq2R+\delta$ satisfies $|q-p|\leq2R$, and we can take $\delta\leq|x-p|-R$. Let $y$ be the point of the segment between $p$ and $x$ with $|y-p|=R+\delta$. Then $y\in W$. There is $q\in D$ with $|y-q|\leq R$. Hence $|q-p|\leq2R+\delta$, and so $|q-p|\leq2R$. Since $y\in W$, we have $|y-p|\leq|y-q|\leq R$, a contradiction.

Let $x\in W$ and $q\in D$. If $|q-p|\leq2R$, then $|x-p|\leq|x-q|$ by the definition of $W$. Otherwise $|x-q|\geq|q-p|-|x-p|>2R-R\geq|x-p|$. So $x\in V(p)$.

(3) The set of all $q\in D$ with $|q-p|\leq2R$ is finite. So by (2) and {eq}`eq-voronoi-half-space` the cell $V(p)$ is a polyhedron, and it is bounded by (1). By {prf:ref}`cor-polytope-convex-hull-of-vertices` (1) it is a polytope. The point $p$ is an interior point by (1).

(4) Let $x\in E$. The set of all $q\in D$ with $|x-q|\leq R$ is finite and not empty. If $p$ is a point of this set with the least distance from $x$, then $x\in V(p)$. Let $p\neq q$ and $x\in V(p)\cap V(q)$. Then $|x-p|=|x-q|$. By {eq}`eq-voronoi-half-space` we have for every $s>0$
$$
|x+s(q-p)-q|^2-|x+s(q-p)-p|^2=-2s|q-p|^2<0.
$$
So $x+s(q-p)\notin V(p)$ for all $s>0$, and $x$ is not an interior point of $V(p)$.

(5) By (2) the set $V(p)-p$ is the set of all $x\in E$ with $|x|\leq|x-v|$ for all $v$ in the $2R$-patch $P_{2R}(p)$. So it depends only on this patch.
:::

For example, the Voronoi cell of a point $p$ of $\mathbb{Z}^n$ is the cube $p+[-\frac12,\frac12]^n$.

(sec-examples-of-delone-sets)=
## Examples

:::{prf:example} Delone sets on the line
:label: ex-delone-sets

1. The set $\mathbb{Z}$ is a lattice in $\mathbb{R}$, and a Meyer set.
2. Let $D$ be the set of the numbers $x_n=n+\frac{1}{|n|+2}$ with $n\in\mathbb{Z}$. For $n\geq0$ and $m\geq1$ we have
   $$
   x_{n+1}-x_n=1-\frac{1}{(n+2)(n+3)},\qquad x_{-m+1}-x_{-m}=1+\frac{1}{(m+1)(m+2)}.
   $$
   So the differences of consecutive points are between $\frac56$ and $\frac76$, and $D$ is a Delone set in $\mathbb{R}$. Infinitely many different numbers between $\frac56$ and $1$ belong to $D-D$. By {prf:ref}`thm-finite-local-complexity` the set $D$ does not have finite local complexity.
3. Let $\tau=\frac{1+\sqrt5}{2}$ and $\tau'=\frac{1-\sqrt5}{2}$. These are the solutions of $x^2=x+1$, so $\tau+\tau'=1$ and $\tau\tau'=-1$. Let $M=\{a+b\tau:a,b\in\mathbb{Z}\}$. Since $\sqrt5$ is irrational, the integers $a$ and $b$ are determined by the number $z=a+b\tau$, and we write $z'=a+b\tau'$. The map $z\mapsto z'$ is an injective homomorphism of groups from $M$ to $\mathbb{R}$. Let
   $$
   \Lambda=\{z\in M:0\leq z'<1\}.
   $$
   This set is a Meyer set in $\mathbb{R}$, and the only real number $t$ with $\Lambda+t\subseteq\Lambda$ is $t=0$.
:::

:::{prf:proof}
We prove item (3). For $z=a+b\tau\in M$ with $z\neq0$ the number
$$
zz'=a^2+ab(\tau+\tau')+b^2\tau\tau'=a^2+ab-b^2
$$
is an integer, and it is not zero, because $z\neq0$ and $z'\neq0$. So $|z|\cdot|z'|\geq1$ for all $z\in M\setminus\{0\}$.

Let $w$ be the difference of two different points of $\Lambda$. Then $|w'|<1$, and so $|w|>1$. Hence $\Lambda$ is $1$-separated.

We have $\tau'=-(\tau-1)$ and $(\tau^2)'=(1+\tau)'=1+\tau'=2-\tau$, and $(\tau-1)+(2-\tau)=1$, where $0<\tau-1<1$. Let $z\in\Lambda$. If $z'\geq\tau-1$, then $0\leq(z+\tau)'<1$ and $z+\tau\in\Lambda$. If $z'<\tau-1$, then $0\leq(z+\tau^2)'=z'+2-\tau<1$ and $z+\tau^2\in\Lambda$. In the same way $z-\tau\in\Lambda$ if $z'<2-\tau$, and $z-\tau^2\in\Lambda$ if $z'\geq2-\tau$. So, starting from the point $0$ of $\Lambda$, we find points of $\Lambda$ in both directions with steps $\tau$ or $\tau^2$. Every real number lies between two consecutive points of this sequence, or is one of them, and so its distance from $\Lambda$ is at most $\frac{\tau^2}{2}$. Therefore $\Lambda$ is a Delone set.

Let $u$ be the difference of two different elements of $\Lambda-\Lambda$. Then $u\in M$, $u\neq0$, and $|u'|<2$, so $|u|>\frac12$. Hence $\Lambda-\Lambda$ is uniformly discrete, and $\Lambda$ is a Meyer set.

Let $t$ be a real number with $\Lambda+t\subseteq\Lambda$. Since $0\in\Lambda$, we have $nt\in\Lambda$ for all integers $n\geq1$. So $t\in M$ and $0\leq nt'<1$ for all $n\geq1$. Therefore $t'=0$ and $t=0$.
:::

By {prf:ref}`prop-meyer-sets` (1) the set $\Lambda$ has finite local complexity. So up to translations only finitely many patterns of each size occur in $\Lambda$, although $\Lambda$ has no period.

% history

The sets are named after the mathematician Boris Delone, whose name is also written Delaunay. According to Dolbilin, Delone introduced them as sets with two positive numbers $r$ and $R$, and today they are called Delone sets. Dolbilin also describes Delone's method of the empty sphere, which was presented at the congress of Toronto in 1924: a ball without points of the set in its interior grows until there are points of the set on its boundary (pp. 7–8 of {cite}`Dolbilin2010`). In $\mathbb{R}^n$ the sets are often defined with an open ball of radius $r$ that contains at most one point of the set, and with a closed ball of radius $R$ that contains at least one, for every position of the centres (Definition 2.1 of {cite}`Dolbilin2018`).

Lagarias and Pleasants call a Delone set $X$ in $\mathbb{R}^n$ of finite type if $X-X$ has only finitely many points in every bounded set, and they state that these are exactly the sets with a finite number of patches of every radius (Section 1 of {cite}`LagariasPleasants2003`). Dolbilin states that the patches of the radius $2R$ are sufficient, where he counts patches up to isometries instead of translations (Statement 2.1 of {cite}`Dolbilin2018`). Lagarias and Pleasants also studied which bounds for the number of patches imply that a set has the form $F+L$ of {prf:ref}`thm-periodic-delone-sets`. They call such a set an ideal crystal {cite:p}`LagariasPleasants2002`.

Moody calls a Delone set $D$ a Meyer set if $D-D$ is uniformly discrete. He attributes to a book of Yves Meyer of 1972 the theorem that every Meyer set is contained in a model set (Section 3 of {cite}`Moody2000`). Model sets are made from a lattice in the product of $\mathbb{R}^n$ and a second group, by the condition that the second coordinate belongs to a given compact set that is the closure of its interior. The set $\Lambda$ of {prf:ref}`ex-delone-sets` is made in this way from the lattice of the points $(z,z')$ in the plane, but with the interval $[0,1)$, which is not compact. The interval $[0,1]$ gives the set $\Lambda\cup\{1\}$.

% formalisation-note

Mathlib defines Delone sets in metric spaces in the file `Mathlib/Analysis/AperiodicOrder/Delone/Basic.lean`, by Newell Jensen. There a Delone set is given together with a radius of separation and a covering radius, and the file treats the images of Delone sets under bi-Lipschitz bijections and isometries. The theorem on maximal separated sets is in `Mathlib/Topology/MetricSpace/Cover.lean`. Tau Ceti defines the strict Voronoi cells of a family of points in a metric space in `TauCeti/Geometry/Euclidean/StrictVoronoi.lean`, and proves that they are disjoint, and that they are convex in inner product spaces. No formalisation of finite local complexity, of Meyer sets, or of {prf:ref}`thm-voronoi-cells-of-a-delone-set` was found in Mathlib or in Tau Ceti.
