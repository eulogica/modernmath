(sec-orientations-and-fundamental-classes)=
# Orientations and fundamental classes

An orientation of a manifold is a consistent choice of generators of its local homology groups, and a closed connected oriented manifold of dimension $n$ has a fundamental class, a generator of its $n$-th homology group that induces these local generators. The degree of a continuous map between two such manifolds of the same dimension tells to which multiple of the fundamental class the fundamental class is mapped. For example, the map $z\mapsto z^k$ of the unit circle has the degree $k$.

This page contains

- the local homology groups of manifolds and the definition of orientations ({prf:ref}`prop-local-homology-manifolds` and {prf:ref}`def-orientation-manifold`);
- the existence and uniqueness of the fundamental class ({prf:ref}`thm-fundamental-class`), and the orientability of simply connected manifolds ({prf:ref}`prop-orientations-coverings`);
- the degree of a map, its computation at the points of a fibre, and the degree of a covering map ({prf:ref}`prop-degree-manifolds`);
- criteria that recognise cycles in the fundamental class ({prf:ref}`prop-recognise-fundamental-cycles`), and the fundamental class of a product ({prf:ref}`prop-fundamental-class-product`);
- connected sums, with their fundamental classes and fundamental groups ({prf:ref}`prop-connected-sum`).

Throughout, $n\ge1$ and $k$ is $\mathbb{Z}$ or $\mathbb{R}$. For a subset $A$ of a space $M$ we write $H_i(M|A;k)=H_i(M,M\setminus A;k)$, and $H_i(M|x;k)$ if $A=\{x\}$. For $A'\subseteq A$ there is a map $H_i(M|A;k)\to H_i(M|A';k)$ that is induced by the identity map of $M$. Without coefficients, homology is taken with coefficients in $\mathbb{Z}$. The closed unit ball in $\mathbb{R}^n$ is $D^n$.

## Local homology and orientations

:::{prf:definition} Topological manifolds
:label: def-topological-manifold

A *topological manifold* of dimension $n$, or an *$n$-manifold*, is a Hausdorff space $M$ with a countable base such that every point of $M$ has an open neighbourhood that is homeomorphic to $\mathbb{R}^n$. It is *closed* if it is compact. A *coordinate ball* in $M$ is a set $B=\varphi(D^n)$, where $\varphi$ is a homeomorphism from $\mathbb{R}^n$ onto an open subset of $M$. Its *interior* is the image of the open unit ball.
:::

The sphere $S^n$ and the torus $\mathbb{R}^n/\mathbb{Z}^n$ are closed $n$-manifolds. The manifolds of this page have no boundary. By the next proposition the dimension of a manifold that is not empty is determined by its local homology groups.

:::{prf:proposition} Local homology of manifolds
:label: prop-local-homology-manifolds

Let $M$ be an $n$-manifold.

1. For $x\in M$ we have $H_n(M|x;k)\cong k$, and $H_i(M|x;k)=0$ for $i\ne n$. The map $H_n(M|x;\mathbb{Z})\to H_n(M|x;\mathbb{R})$ sends a generator to a basis of the vector space $H_n(M|x;\mathbb{R})$.
1. If $B$ is a coordinate ball and $x\in B$, the map $H_i(M|B;k)\to H_i(M|x;k)$ is an isomorphism for every $i$.
1. The class of the identity map $\iota_n$ of $\Delta^n$ generates $H_n(\Delta^n,\partial\Delta^n)\cong\mathbb{Z}$. Let $\sigma\colon\Delta^n\to M$ be a singular simplex and $t$ a point in the interior of $\Delta^n$ such that $\sigma^{-1}(\sigma(t))=\{t\}$ and such that $\sigma$ maps a neighbourhood of $t$ homeomorphically onto a neighbourhood of $\sigma(t)$. Then the class of $\sigma$ generates $H_n(M|\sigma(t))$.

:::

:::{prf:proof}
Let $A\subseteq\mathbb{R}^n$ be a compact convex set, let $x\in A$, and let $S$ be a sphere with the centre $x$ whose interior contains $A$. For $y\in\mathbb{R}^n\setminus\{x\}$ let $s(y)$ be the point of $S$ on the ray from $x$ through $y$. If $y\notin A$, the segment from $y$ to $s(y)$ does not meet $A$: this is clear if $y$ is not inside $S$, and otherwise a point of $A$ on this segment and the point $x$ would have $y$ between them. So the inclusions $S\to\mathbb{R}^n\setminus A\to\mathbb{R}^n\setminus\{x\}$ are homotopy equivalences. By the exact sequences of pairs and the five lemma, $H_i(\mathbb{R}^n|A;k)\to H_i(\mathbb{R}^n|x;k)$ is an isomorphism for every $i$. Since $\mathbb{R}^n$ is contractible, the exact sequence of the pair and {prf:ref}`prop-homology-spheres` show that $H_i(\mathbb{R}^n|x;k)$ is $k$ for $i=n$ and zero for $i\ne n$, compatibly with the map from $\mathbb{Z}$ to $\mathbb{R}$.

(1) and (2): Let $B=\varphi(D^n)$ with $U=\varphi(\mathbb{R}^n)$. For $A=B$ and for $A=\{x\}$ the closed set $M\setminus U$ is contained in the open set $M\setminus A$. By excision $H_i(U|A;k)\to H_i(M|A;k)$ is an isomorphism. So both assertions follow from the case $M=\mathbb{R}^n$.

(3) For $n=0$ the first assertion is clear. For $n\ge1$ let $\Lambda$ be the union of the faces of $\Delta^n$ that contain the vertex $e_0$. It is contractible, as is $\Delta^n$, so $H_i(\Delta^n,\Lambda)=0$ for all $i$. By the exact sequence of the complexes $C(\partial\Delta^n,\Lambda)$, $C(\Delta^n,\Lambda)$, and $C(\Delta^n,\partial\Delta^n)$ the boundary map $H_n(\Delta^n,\partial\Delta^n)\to H_{n-1}(\partial\Delta^n,\Lambda)$ is an isomorphism. It maps the class of $\iota_n$ to the class of the face $\delta_0$. By excision, after an enlargement of $\Lambda$ to a neighbourhood that it is a deformation retract of, $\delta_0$ induces an isomorphism $H_{n-1}(\Delta^{n-1},\partial\Delta^{n-1})\to H_{n-1}(\partial\Delta^n,\Lambda)$ that maps the class of $\iota_{n-1}$ to the class of $\delta_0$. So the assertion follows by induction. Now let $\sigma$ and $t$ be as in the second assertion, and let $x=\sigma(t)$. The map $H_n(\Delta^n,\partial\Delta^n)\to H_n(\Delta^n|t)$ is an isomorphism, since $\partial\Delta^n$ is a deformation retract of $\Delta^n\setminus\{t\}$. By excision to a neighbourhood of $t$ on which $\sigma$ is a homeomorphism onto a neighbourhood of $x$, the map $\sigma_*\colon H_n(\Delta^n|t)\to H_n(M|x)$ is an isomorphism, too. It maps the class of $\iota_n$ to the class of $\sigma$.
:::

:::{prf:definition} Orientations
:label: def-orientation-manifold

Let $M$ be an $n$-manifold. An *orientation* of $M$ is a family $\mu=(\mu_x)_{x\in M}$ of generators $\mu_x$ of the groups $H_n(M|x)$ such that every point of $M$ belongs to the interior of a coordinate ball $B$ for which there is a generator $\mu_B$ of $H_n(M|B)$ that is mapped to $\mu_x$ for every $x\in B$. The manifold $M$ is *orientable* if it has an orientation, and an *oriented* manifold is a manifold with an orientation. The *opposite* orientation is $-\mu=(-\mu_x)_{x\in M}$.
:::

The image of $\mu_x$ in $H_n(M|x;\mathbb{R})$ is also written $\mu_x$. By {prf:ref}`prop-local-homology-manifolds` it is a basis of this vector space.

## The fundamental class

:::{prf:lemma} Homology relative to the complement of a compact set
:label: lem-homology-compact-subset-manifold

Let $M$ be an $n$-manifold and $A\subseteq M$ a compact set.

1. We have $H_i(M|A;k)=0$ for $i>n$.
1. An element of $H_n(M|A;k)$ is zero if its image in $H_n(M|x;k)$ is zero for every $x\in A$.
1. If $\mu$ is an orientation of $M$, there is exactly one element $\mu_A$ of $H_n(M|A;k)$ whose image in $H_n(M|x;k)$ is $\mu_x$ for every $x\in A$.

:::

:::{prf:proof}
We omit $k$ from the notation. The uniqueness in (3) follows from (2).

*Step 1. If the lemma holds for the compact sets $A$, $B$, and $A\cap B$, then it holds for $A\cup B$.* Let $U=M\setminus A$ and $V=M\setminus B$. The sequence

$$
\begin{aligned}
0\to C(M)/C(U\cap V)&\to C(M)/C(U)\oplus C(M)/C(V)\\
&\to C(M)/(C(U)+C(V))\to0
\end{aligned}
$$

with the maps $c\mapsto(c,-c)$ and $(a,b)\mapsto a+b$ is exact. By {prf:ref}`thm-small-chains` the inclusion $C(U)+C(V)\to C(U\cup V)$ induces isomorphisms in homology. So there is a long exact sequence

$$
\begin{aligned}
H_{i+1}(M|A\cap B)&\to H_i(M|A\cup B)\\
&\to H_i(M|A)\oplus H_i(M|B)\to H_i(M|A\cap B).
\end{aligned}
$$

This gives (1) for $A\cup B$. For $i=n$ the first group is zero. So an element of $H_n(M|A\cup B)$ is determined by its images in $H_n(M|A)$ and $H_n(M|B)$, and (2) follows. For (3), the images of $\mu_A$ and $\mu_B$ in $H_n(M|A\cap B)$ are equal by the uniqueness for $A\cap B$. So $(\mu_A,-\mu_B)$ is the image of an element $\mu_{A\cup B}$, which has the required property.

*Step 2. Reduction to $M=\mathbb{R}^n$.* Every compact set $A$ is the union of finitely many compact sets $A_1,\dots,A_m$ such that $A_j$ is contained in an open set $U_j$ homeomorphic to $\mathbb{R}^n$. The intersection of $A_1\cup\dots\cup A_{m-1}$ with $A_m$ is the union of the $m-1$ sets $A_j\cap A_m$, which have the same property. By Step 1 and induction on $m$ it is enough to prove the lemma for $m=1$. By excision we can replace $M$ by $U_1$, with the restriction of the orientation.

*Step 3. Finite unions of compact convex sets in $\mathbb{R}^n$.* As in Step 2, by induction on the number of the sets we can assume that $A$ is compact and convex, and not empty. In the proof of {prf:ref}`prop-local-homology-manifolds` it was shown that $H_i(\mathbb{R}^n|A)\to H_i(\mathbb{R}^n|x)$ is an isomorphism for every $x\in A$. This gives (1) and (2). For (3) let $\mu_A$ be the element that is mapped to $\mu_x$ for one point $x\in A$. The set of the points $y\in A$ for which $\mu_A$ is mapped to $\mu_y$ is open and closed in $A$. Indeed, let $B$ be a coordinate ball as in the definition of an orientation. In $\mathbb{R}^n$ we can choose a Euclidean ball $B'\subseteq B$ around a given point of $A$. The images of $\mu_A$ and of $\mu_B$ in $H_n(\mathbb{R}^n|A\cap B')$ agree if and only if they agree at one point of the convex set $A\cap B'$, and then they agree at all of its points. Since $A$ is connected, $\mu_A$ has the required property.

*Step 4. Compact sets in $\mathbb{R}^n$.* Let $\alpha\in H_i(\mathbb{R}^n|A)$, and let $z$ be a chain that represents it. The union $C$ of the images of the simplices in the boundary of $z$ is a compact set that is disjoint from $A$. So $A$ is contained in a union $K$ of finitely many closed balls that meet $A$ and are disjoint from $C$. The chain $z$ also represents an element $\alpha_K$ of $H_i(\mathbb{R}^n|K)$ whose image is $\alpha$. If $i>n$, then $\alpha_K=0$ by Step 3, and so $\alpha=0$. Let $i=n$, and suppose that the image of $\alpha$ in $H_n(\mathbb{R}^n|x)$ is zero for every $x\in A$. Every ball $B$ of $K$ contains a point of $A$, and $H_n(\mathbb{R}^n|B)\to H_n(\mathbb{R}^n|x)$ is an isomorphism for every $x\in B$. So the image of $\alpha_K$ in $H_n(\mathbb{R}^n|x)$ is zero for every $x\in K$. By Step 3 $\alpha_K=0$, and so $\alpha=0$. For (3), let $\mu_A$ be the image of $\mu_K$ for a closed ball $K$ that contains $A$.
:::

:::{prf:theorem} Fundamental class
:label: thm-fundamental-class

Let $M$ be a closed connected $n$-manifold.

1. If $\mu$ is an orientation of $M$, there is exactly one element $[M]$ of $H_n(M;k)$ whose image in $H_n(M|x;k)$ is $\mu_x$ for every $x\in M$. The $k$-module $H_n(M;k)$ is free with the basis $[M]$, and the class that belongs to $-\mu$ is $-[M]$.
1. If $M$ is not orientable, then $H_n(M;k)=0$.
1. We have $H_i(M;k)=0$ for $i>n$.

:::

The class $[M]$ is the *fundamental class* of the oriented manifold $M$. For $k=\mathbb{R}$ it is the image of the fundamental class for $k=\mathbb{Z}$. It is then called the *real fundamental class* and written $[M]_{\mathbb{R}}$. A cycle in this class is a *fundamental cycle*.

:::{prf:proof}
We apply {prf:ref}`lem-homology-compact-subset-manifold` to $A=M$, where $H_i(M|M;k)=H_i(M;k)$. This gives (3) and the first assertion of (1). Let $\alpha\in H_n(M;k)$, and let $\alpha_x$ be its image in $H_n(M|x;k)$. For a coordinate ball $B$ all $\alpha_x$ with $x\in B$ are images of one element of $H_n(M|B;k)$. If $M$ is oriented, then $\alpha_x=a(x)\mu_x$ with $a(x)\in k$, and the function $a$ is constant on the balls of the definition of an orientation. Since $M$ is connected, $a$ is constant, and $\alpha=a[M]$ by part (2) of the lemma. Let $\alpha\ne0$. By part (2) of the lemma there is an $x$ with $\alpha_x\ne0$. The set of these $x$ is open and closed, so $\alpha_x\ne0$ for all $x\in M$. Let $\mu_x$ be the generator of $H_n(M|x)$ for which $\alpha_x$ is a positive multiple of $\mu_x$. For a coordinate ball $B$ the image of $\alpha$ in $H_n(M|B;k)$ is a positive multiple of a generator $\mu_B$, and $\mu_B$ is mapped to $\mu_x$ for all $x\in B$. So $(\mu_x)$ is an orientation. This proves (2).
:::

:::{prf:proposition} Orientations, local homeomorphisms, and coverings
:label: prop-orientations-coverings

Let $M$ be a connected $n$-manifold.

1. Two orientations of $M$ that agree at one point are equal. So $M$ has either no orientation or exactly two, which are opposite to each other.
1. Let $\mu$ be an orientation of $M$, and let $p\colon N\to M$ be a local homeomorphism from an $n$-manifold $N$. There is exactly one orientation $p^*\mu$ of $N$ such that $p_*\colon H_n(V|y)\to H_n(M|p(y))$ maps the generator that belongs to $p^*\mu$ to $\mu_{p(y)}$ for every $y\in N$ and every open neighbourhood $V$ of $y$ on which $p$ is injective.
1. If $M$ is simply connected, it is orientable.

:::

:::{prf:proof}
(1) The set of the points at which two orientations agree is open and closed, because both are given by generators on coordinate balls, and $H_n(M|B)\to H_n(M|x)$ is an isomorphism.

(2) By excision $H_n(V|y)\to H_n(N|y)$ and $p_*\colon H_n(V|y)\to H_n(M|p(y))$ are isomorphisms. So the generators are determined, and they do not depend on $V$. If $V$ is mapped homeomorphically onto an open set that contains a coordinate ball $B$ for $\mu$, the inverse image of $B$ in $V$ is a coordinate ball for $p^*\mu$.

(3) Let $\hat M$ be the set of all pairs $(x,\nu)$ where $x\in M$ and $\nu$ is a generator of $H_n(M|x)$. For a coordinate ball $B$ with the interior $B^\circ$ and a generator $\nu_B$ of $H_n(M|B)$ let $U(\nu_B)$ be the set of the pairs $(x,\nu)$ where $x\in B^\circ$ and $\nu$ is the image of $\nu_B$. If $(x,\nu)$ belongs to $U(\nu_B)$ and to $U(\nu_{B'})$, then so do all pairs that are given by $\nu_B$ on a small coordinate ball around $x$ in $B\cap B'$. So these sets form a base of a topology on $\hat M$. The inverse image of $B^\circ$ under the projection $\hat M\to M$ is the disjoint union of $U(\nu_B)$ and $U(-\nu_B)$, which are mapped homeomorphically onto $B^\circ$. So the projection is a covering map. If $M$ is simply connected, the identity map of $M$ has a lift $s\colon M\to\hat M$ by {prf:ref}`thm-lifting-criterion`, since manifolds are locally path-connected. Let $s(x)=(x,\mu_x)$. The continuity of $s$ means that $(\mu_x)$ is an orientation.
:::

## The degree of a map

:::{prf:definition} Degree
:label: def-degree-manifolds

Let $M$ and $N$ be closed connected oriented $n$-manifolds. The *degree* of a continuous map $f\colon M\to N$ is the integer $\deg(f)$ with

$$
f_*[M]=\deg(f)\,[N]
$$

in $H_n(N;\mathbb{Z})$.
:::

The same equation holds for the real fundamental classes. If one of the two orientations is replaced by its opposite, the degree changes its sign. If $M=N$, the degree is defined with the same orientation on both sides, and it does not depend on it. The fixed-point index of a map of a finite-dimensional vector space is a local form of the degree ({prf:ref}`def-fixed-point-index`).

:::{prf:proposition} Properties of the degree
:label: prop-degree-manifolds

Let $L$, $M$, and $N$ be closed connected oriented $n$-manifolds, and let $f\colon M\to N$ and $g\colon L\to M$ be continuous.

1. We have $\deg(\mathrm{id}_M)=1$ and $\deg(f\circ g)=\deg(f)\deg(g)$. Homotopic maps have the same degree. The degree of a homotopy equivalence is $1$ or $-1$.
1. Let $y\in N$ be a point whose inverse image is a finite set $\{x_1,\dots,x_r\}$, and suppose that $f$ maps a neighbourhood of each $x_j$ homeomorphically onto a neighbourhood of $y$. Let $\varepsilon_j=1$ if this local homeomorphism maps the local orientation of $M$ at $x_j$ to that of $N$ at $y$, and $\varepsilon_j=-1$ otherwise. Then

   $$
   \deg(f)=\sum_{j=1}^r\varepsilon_j.
   $$

   In particular $\deg(f)=0$ if $f$ is not surjective.
1. If $f$ is a covering map with $d$ sheets, then $\deg(f)=d$ or $\deg(f)=-d$. The first case occurs if $M$ has the orientation that comes from $N$ ({prf:ref}`prop-orientations-coverings`).

:::

:::{prf:proof}
(1) This follows from the functoriality and the homotopy invariance of homology, and since $1$ and $-1$ are the only integers with an integral inverse.

(2) Let $F=\{x_1,\dots,x_r\}$, and let $V_1,\dots,V_r$ be disjoint open neighbourhoods of these points that $f$ maps homeomorphically onto open neighbourhoods of $y$. By excision $\bigoplus_jH_n(V_j|x_j)\to H_n(M|F)$ is an isomorphism. The image of $[M]$ in $H_n(M|F)$ corresponds to the family of the local orientations $\mu_{x_j}$. The map $f$ induces a map $H_n(M|F)\to H_n(N|y)$, because $f(M\setminus F)\subseteq N\setminus\{y\}$, and it maps $\mu_{x_j}$ to $\varepsilon_j\nu_y$, where $\nu$ is the orientation of $N$. So the image of $f_*[M]$ in $H_n(N|y)$ is $\sum_j\varepsilon_j\nu_y$. It is also $\deg(f)\nu_y$. If $y$ is not in the image of $f$, then $r=0$.

(3) Every point $y$ has the property in (2) with $r=d$. If $M$ has the orientation that comes from $N$, all signs are $1$. Otherwise $M$ has the opposite orientation by {prf:ref}`prop-orientations-coverings`(1).
:::

:::{prf:example} Maps of spheres and tori
:label: ex-degree-spheres-tori

1. Let $n\ge1$. The sphere $S^n$ is orientable, since $H_n(S^n)\cong\mathbb{Z}$. We regard it as the unit sphere of $\mathbb{R}^{n-1}\times\mathbb{C}$. For $m\ge1$ the map $f_m\colon S^n\to S^n$ with

   $$
   f_m(v,z)=(v,|z|^{1-m}z^m)\quad(z\ne0),\qquad f_m(v,0)=(v,0),
   $$

   is continuous. A point $(v,w)$ with $w\ne0$ has $m$ inverse images. The map $f_m$ is a local homeomorphism at each of them, and they are permuted by rotations $\rho$ of the second factor with $f_m\circ\rho=f_m$. These rotations are homotopic to the identity map, so they preserve the orientation. Hence $\deg(f_m)=m$ or $\deg(f_m)=-m$. A constant map has the degree $0$. So $S^n$ has maps to itself whose degree has any given absolute value.
1. Let $T^n=\mathbb{R}^n/\mathbb{Z}^n$ and $m\ge1$. The map $x\mapsto mx$ of $T^n$ is a covering map with $m^n$ sheets. The translations of $\mathbb{R}^n$ preserve the standard orientation of $\mathbb{R}^n$, and so does the map $x\mapsto mx$. So $T^n$ is orientable, and the degree of this map is $m^n$.

:::

## Fundamental cycles and products

:::{prf:proposition} Recognition of fundamental cycles
:label: prop-recognise-fundamental-cycles

Let $M$ be a closed connected oriented $n$-manifold, and let $z=\sum_ja_j\sigma_j$ be a cycle in $C_n(M;k)$ with different singular simplices $\sigma_1,\dots,\sigma_r$. Let $x\in M$ be a point that belongs to the image of $\sigma_1$, but not to the image of any other $\sigma_j$. Suppose that $\sigma_1^{-1}(x)$ consists of one point in the interior of $\Delta^n$ and that $\sigma_1$ maps a neighbourhood of this point homeomorphically onto a neighbourhood of $x$. Then the class of $z$ is $a_1[M]$ or $-a_1[M]$.
:::

:::{prf:proof}
The class of $z$ is $a[M]$ with $a\in k$. In $C_n(M,M\setminus\{x\};k)$ the chain $z$ is equal to $a_1\sigma_1$. By {prf:ref}`prop-local-homology-manifolds`(3) the class of $\sigma_1$ in $H_n(M|x;k)$ is $\mu_x$ or $-\mu_x$. So $a\mu_x=\pm a_1\mu_x$.
:::

:::{prf:proposition} Fundamental class of a product
:label: prop-fundamental-class-product

Let $X$ and $Y$ be topological spaces and $m,n\ge0$. A *shuffle* is a pair of monotone surjective maps $\alpha\colon\{0,\dots,m+n\}\to\{0,\dots,m\}$ and $\beta\colon\{0,\dots,m+n\}\to\{0,\dots,n\}$ with $\alpha(q)+\beta(q)=q$ for all $q$. There are $\binom{m+n}m$ shuffles. The sign $\varepsilon(\alpha,\beta)$ is $(-1)^s$, where $s$ is the number of the pairs $1\le q<q'$ such that $\beta(q)>\beta(q-1)$ and $\alpha(q')>\alpha(q'-1)$. For singular simplices $\sigma\colon\Delta^m\to X$ and $\tau\colon\Delta^n\to Y$ let

$$
\sigma\times\tau=\sum_{(\alpha,\beta)}\varepsilon(\alpha,\beta)\,(\sigma\circ\alpha_*,\tau\circ\beta_*)\in C_{m+n}(X\times Y;k),
$$

where $\alpha_*\colon\Delta^{m+n}\to\Delta^m$ is the affine map with $\alpha_*(e_q)=e_{\alpha(q)}$, and $\beta_*$ is defined in the same way.

1. The bilinear extension of this product satisfies $d(a\times b)=d(a)\times b+(-1)^ma\times d(b)$ for $a\in C_m(X;k)$ and $b\in C_n(Y;k)$. So it induces bilinear maps $H_m(X;k)\times H_n(Y;k)\to H_{m+n}(X\times Y;k)$.
1. Let $M$ and $N$ be closed connected oriented manifolds of the dimensions $m,n\ge1$. Then $M\times N$ is a closed connected orientable $(m+n)$-manifold, and $[M]\times[N]$ is its fundamental class for one of its two orientations.

:::

:::{prf:proof}
(1) We regard a shuffle as a path in the grid $\{0,\dots,m\}\times\{0,\dots,n\}$ from $(0,0)$ to $(m,n)$ that consists of $m$ horizontal and $n$ vertical steps of length $1$. The $q$-th face of the simplex that belongs to a path is given by the path without its $q$-th vertex. If the path turns at this vertex, there is exactly one other path that agrees with it at all other vertices, and it has the opposite sign. So these faces cancel. The faces at the other vertices, where two horizontal steps or two vertical steps meet, and the first and the last faces belong to the paths in the grids of $\sigma\circ\delta_i$ and $\tau$, or of $\sigma$ and $\tau\circ\delta_j$. The face that omits the $q$-th vertex $(i,j)$ of a path, where the neighbouring steps are horizontal, has the sign $(-1)^q=(-1)^{i+j}$, and the omission of one horizontal step changes the sign of the path by $(-1)^j$, since $j$ vertical steps come before it. This gives the sign $(-1)^i$. In the same way, for vertical steps the omission changes the sign by $(-1)^{m-i}$, and we obtain $(-1)^{i+j}(-1)^{m-i}=(-1)^{m+j}$.

(2) The space $M\times N$ is a closed connected manifold. Let $x\in M$ and $y\in N$. By {prf:ref}`prop-local-homology-manifolds`(3) there are singular simplices $\sigma$ and $\tau$ that are homeomorphisms onto neighbourhoods of $x$ and $y$ in coordinate balls, such that $x$ and $y$ are the images of interior points and such that $\sigma$ and $\tau$ represent $\mu_x$ or $-\mu_x$ and $\nu_y$ or $-\nu_y$, where $\mu$ and $\nu$ are the orientations of $M$ and $N$. Let $a$ be a cycle in the class $[M]$ and $b$ a cycle in the class $[N]$. By {prf:ref}`prop-local-homology-manifolds`(2) the chains $a$ and $\pm\sigma$ are homologous cycles in $C(M,M\setminus B)$ for a small coordinate ball $B$ around $x$, and $b$ and $\pm\tau$ are homologous cycles in $C(N,N\setminus B')$ for a small coordinate ball $B'$ around $y$. By (1) $a\times b$ and $\sigma\times\tau$ represent, up to the sign, the same element of $H_{m+n}(M\times N|(x',y');k)$ for all $(x',y')\in B\times B'$.

Let $s\in\Delta^m$ and $t\in\Delta^n$ be interior points with $\sigma(s)=x'\in B$ and $\tau(t)=y'\in B'$. The numbers $s_0+\dots+s_{i-1}$ for $1\le i\le m$ and $t_0+\dots+t_{j-1}$ for $1\le j\le n$ belong to the open interval $(0,1)$. We choose $x'$ and $y'$ such that these $m+n$ numbers are different. A point $u\in\Delta^{m+n}$ is mapped to $(s,t)$ by $(\alpha_*,\beta_*)$ if and only if these numbers are the partial sums $u_0+\dots+u_{q-1}$ for the numbers $q$ at which $\alpha(q)>\alpha(q-1)$ and at which $\beta(q)>\beta(q-1)$, respectively. So $(s,t)$ is in the image of $(\alpha_*,\beta_*)$ for exactly one shuffle, the one that belongs to the order of the $m+n$ numbers, and $u$ is an interior point. The map $(\alpha_*,\beta_*)$ is affine and injective for this shuffle. By {prf:ref}`prop-local-homology-manifolds`(3) the class of $\sigma\times\tau$ generates $H_{m+n}(M\times N|(x',y'))$. So the class $[a\times b]$ in $H_{m+n}(M\times N;\mathbb{Z})$ is mapped to a generator of this group. By {prf:ref}`thm-fundamental-class` the manifold $M\times N$ is orientable, and $[a\times b]$ is the fundamental class for one of the orientations. The case $k=\mathbb{R}$ follows.
:::

## Connected sums

:::{prf:proposition} Gluing along spheres
:label: prop-gluing-along-spheres

Let $n\ge2$, and let $M_1$ and $M_2$ be closed connected oriented $n$-manifolds. For $i=1,2$ let $\varphi_i$ be a homeomorphism from $\mathbb{R}^n$ onto an open subset of $M_i$, let $B_i=\varphi_i(D^n)$, and let $M_i^\circ$ be the complement of the interior of $B_i$ in $M_i$. Let $r\colon S^{n-1}\to S^{n-1}$ be the identity map or the reflection $(x_1,x_2,\dots,x_n)\mapsto(-x_1,x_2,\dots,x_n)$. Let $M$ be the space that is obtained from the disjoint union of $M_1^\circ$ and $M_2^\circ$ by the identification of $\varphi_1(s)$ with $\varphi_2(r(s))$ for all $s\in S^{n-1}$. Then $M$ is a closed connected $n$-manifold. For exactly one of the two choices of $r$ it has an orientation that agrees with those of $M_1$ and $M_2$ on the open subsets $M_1\setminus B_1$ and $M_2\setminus B_2$, and this orientation is unique.
:::

:::{prf:proof}
The sets $M_i\setminus B_i$ are open in $M$. Let $\psi\colon S^{n-1}\times(\frac12,2)\to M$ be the map with $\psi(s,t)=\varphi_1(ts)$ for $t\ge1$ and $\psi(s,t)=\varphi_2(t^{-1}r(s))$ for $t\le1$. It is a homeomorphism onto an open neighbourhood of the common sphere $S$. So $M$ is a compact manifold. The sets $M_i^\circ$ are path-connected: a path in $M_i$ between two points outside $B_i$ can be replaced between its first and its last point in $B_i$ by a path in the boundary of $B_i$, which is path-connected since $n\ge2$. So $M$ is connected. The manifold $S^{n-1}\times(\frac12,2)$ is connected and orientable, since it is homeomorphic to an open subset of $\mathbb{R}^n$. Let $\mu$ be the orientation of its image $V$ that agrees with the orientation of $M_1$ on the connected set $V\cap(M_1\setminus B_1)$. On the connected set $V\cap(M_2\setminus B_2)$ it agrees with the orientation of $M_2$ or with the opposite one ({prf:ref}`prop-orientations-coverings`(1)). If we replace $r$ by its composition with the reflection, $\psi$ changes for $t\le1$ by the composition with a reflection of $\mathbb{R}^n$, which reverses the orientation. So for exactly one choice of $r$ the orientations of $M_1\setminus B_1$, $M_2\setminus B_2$, and $V$ fit together. The orientation is unique by {prf:ref}`prop-orientations-coverings`(1).
:::

:::{prf:definition} Connected sum
:label: def-connected-sum

In the situation of {prf:ref}`prop-gluing-along-spheres`, for the choice of $r$ for which the orientation exists, the oriented manifold $M$ is a *connected sum* of $M_1$ and $M_2$, and it is written $M_1\#M_2$.
:::

The notation does not mention the choice of $\varphi_1$ and $\varphi_2$. The statements below hold for every choice. We write $M_1\vee M_2$ for the space that is obtained from the disjoint union of $M_1$ and $M_2$ by the identification of $\varphi_1(0)$ with $\varphi_2(0)$, and we regard $M_1$ and $M_2$ as subspaces of it.

:::{prf:proposition} Fundamental class and fundamental group of a connected sum
:label: prop-connected-sum

Let $M_1$ and $M_2$ be closed connected oriented $n$-manifolds, where $n\ge2$. We use the notation of {prf:ref}`prop-gluing-along-spheres`.

1. Let $q_i\colon M_i^\circ\to M_i$ be the map with $q_i(\varphi_i(ts))=\varphi_i(2(t-1)s)$ for $s\in S^{n-1}$ and $1\le t\le2$ and $q_i(x)=x$ for all other $x$. The maps $q_1$ and $q_2$ define a continuous map $p\colon M_1\#M_2\to M_1\vee M_2$, and

   $$
   p_*[M_1\#M_2]=[M_1]+[M_2]\in H_n(M_1\vee M_2;k).
   $$
1. If $n\ge3$, then $p$ induces an isomorphism of the fundamental groups, and $\pi_1(M_1\#M_2)$ is isomorphic to the free product of $\pi_1(M_1)$ and $\pi_1(M_2)$.
1. The inclusions $M_i\to M_1\vee M_2$ induce an isomorphism from the free product of $\pi_1(M_1)$ and $\pi_1(M_2)$ onto $\pi_1(M_1\vee M_2)$, where the common point is the base point.

:::

:::{prf:proof}
(1) The map $q_i$ is continuous, and it maps the boundary of $B_i$ to $\varphi_i(0)$. So $p$ is well defined and continuous. Let $W=M_1\vee M_2$, and let $W_1$ and $W_2$ be the unions of $M_1$ with $\varphi_2(D^n)$ and of $M_2$ with $\varphi_1(D^n)$. Their interiors cover $W$, the inclusions $M_i\to W_i$ are homotopy equivalences, and $W_1\cap W_2$ is contractible. By the Mayer–Vietoris sequence, and since $n\ge2$, the inclusions give an isomorphism $H_n(M_1;k)\oplus H_n(M_2;k)\to H_n(W;k)$. Its inverse is induced by the maps $r_i\colon W\to M_i$ that are the identity on $M_i$ and constant on the other manifold. So we have to show that $r_i\circ p\colon M_1\#M_2\to M_i$ has degree $1$. The map $q_i$ is a homeomorphism from $M_i\setminus B_i$ onto $M_i\setminus\{\varphi_i(0)\}$. So the point $y=\varphi_i(s)$ with $s\in S^{n-1}$ has exactly one inverse image under $r_i\circ p$, the point $\varphi_i(\frac32s)$. Near this point $q_i$ has the form $\varphi_i(ts)\mapsto\varphi_i(2(t-1)s)$. It preserves the orientation, since the maps $ts\mapsto((1-\lambda)t+2\lambda(t-1))s$ with $0\le\lambda\le1$ are injective local homeomorphisms that connect it with the identity map. So the degree is $1$ by {prf:ref}`prop-degree-manifolds`(2).

(2) and (3) We use the van Kampen theorem: if a space is the union of two path-connected open sets with a simply connected intersection, its fundamental group is the free product of their fundamental groups, for a base point in the intersection, and the isomorphism is induced by the inclusions. The space $W=M_1\vee M_2$ is the union of open sets that have $M_1$ and $M_2$ as deformation retracts and whose intersection is contractible. This proves (3). Let $n\ge3$ and $s\in S$. The manifold $M_1\#M_2$ is the union of open neighbourhoods $U_1$ and $U_2$ of $M_1^\circ$ and $M_2^\circ$ that have these sets as deformation retracts and whose intersection is homeomorphic to $S^{n-1}\times(\frac12,2)$. This intersection is simply connected ({prf:ref}`thm-spheres-connected`). So $\pi_1(M_1\#M_2,s)$ is the free product of $\pi_1(M_1^\circ,s)$ and $\pi_1(M_2^\circ,s)$. The manifold $M_i$ is the union of the open sets $M_i\setminus\{\varphi_i(0)\}$ and $\varphi_i(\mathbb{R}^n)$. The second set and the intersection are simply connected, and $M_i^\circ$ is a deformation retract of the first set. So the inclusion induces an isomorphism $\pi_1(M_i^\circ,s)\to\pi_1(M_i,s)$. The map $q_i$ is homotopic to the inclusion, so it also induces an isomorphism of the fundamental groups. Since $p$ maps $s$ to the common point of $M_1$ and $M_2$ and restricts to $q_1$ and $q_2$, it induces an isomorphism by (3).
:::

% history

Poincaré treated manifolds and their homology in his paper of 1895 {cite:p}`Poincare1895`. Brouwer defined the degree of a continuous map between manifolds of the same dimension in 1911, by means of approximations by simplicial maps, and he showed that it does not change when the map is deformed continuously (p. 105 of {cite}`Brouwer1911`).

The definition of an orientation by local homology groups and the proof of the theorem on the fundamental class follow the book of Hatcher (Section 3.3 of {cite}`Hatcher2002`), where the theorem is stated for coefficients in an arbitrary commutative ring. The covering space in the proof of {prf:ref}`prop-orientations-coverings` is the orientation covering of this book. The product of singular chains in {prf:ref}`prop-fundamental-class-product` is described there, too (Section 3.B of {cite}`Hatcher2002`). The computation of fundamental groups in {prf:ref}`prop-connected-sum` uses the van Kampen theorem in the form of (Theorem 1.20 of {cite}`Hatcher2002`).

% formalisation-note

Orientations of topological manifolds by local homology, fundamental classes, degrees, and the fundamental class of a product are formalised in Tau Ceti, in the folder `TauCeti/AlgebraicTopology/Singular`.
