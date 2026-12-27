(sec-smooth-maps-diffeomorphisms)=
# Smooth maps and diffeomorphisms

A map between smooth manifolds is smooth if it is infinitely differentiable when it is written in
charts, and a diffeomorphism is a bijective smooth map whose inverse is smooth. Two manifolds
between which there is a diffeomorphism have the same properties as smooth manifolds. For example,
$x\mapsto x/\sqrt{1-|x|^2}$ is a diffeomorphism of the open unit ball of $\mathbb{R}^n$ onto
$\mathbb{R}^n$. The bijection $t\mapsto t^3$ of $\mathbb{R}$ is smooth, but it is not a
diffeomorphism, because its inverse is not differentiable at $0$. This page shows that the
smoothness of a continuous map can be tested in any charts whose domains cover the two manifolds,
and it gives rules by which smooth maps can be recognised without charts.

This page contains the following statements.

* {prf:ref}`def-smooth-map-manifolds`: smooth maps between smooth manifolds.
* {prf:ref}`prop-smooth-map-charts`: smoothness in charts.
* {prf:ref}`prop-smooth-maps-operations`: composites, restrictions, gluing, and maps to products.
* {prf:ref}`prop-smooth-functions-algebra`: the algebra of the smooth functions on a manifold, and smooth maps in terms of smooth functions.
* {prf:ref}`prop-smooth-maps-sphere`: smooth maps to spheres and to projective spaces.
* {prf:ref}`def-diffeomorphism-manifolds`: diffeomorphisms and local diffeomorphisms.
* {prf:ref}`prop-diffeomorphisms-charts`: charts are diffeomorphisms, and transport of smooth structures.
* {prf:ref}`prop-local-diffeomorphisms`: local diffeomorphisms.
* {prf:ref}`ex-smooth-maps`: balls, the smooth structures of the line, the circle, projective spaces, and general linear groups.

Smooth manifolds, their charts, open submanifolds, and products are those of [](#sec-smooth-manifolds). An open subset of a smooth manifold is always regarded as an open submanifold, and an open subset of a finite-dimensional real vector space is regarded as an open submanifold of this space
({prf:ref}`prop-smooth-manifold-constructions`). The definitions and proofs of this page do not use that manifolds are Hausdorff spaces with a countable base, except to know that the spaces that are constructed are smooth manifolds.

(sec-smooth-maps)=
## Smooth maps

:::{prf:definition} Smooth map between manifolds
:label: def-smooth-map-manifolds

Let $M$ and $N$ be smooth manifolds and $f\colon M\to N$ a map. For a chart $\varphi\colon U\to\varphi(U)$ of $M$ and a chart $\psi\colon V\to\psi(V)$ of $N$ the map

$$
\psi\circ f\circ\varphi^{-1}\colon\varphi(U\cap f^{-1}(V))\to\psi(V)
$$

is the *coordinate expression* of $f$ in the charts $\varphi$ and $\psi$.

The map $f$ is *smooth at* $p\in M$ if there are a chart $\varphi\colon U\to\varphi(U)$ of $M$ at $p$ and a chart $\psi\colon V\to\psi(V)$ of $N$ at $f(p)$ such that $f(U)\subseteq V$ and the coordinate expression $\psi\circ f\circ\varphi^{-1}\colon\varphi(U)\to\psi(V)$ is smooth. The map $f$ is *smooth* if it is smooth at every point of $M$.

The set of all smooth maps from $M$ to a finite-dimensional real vector space $E$ is denoted by $C^\infty(M,E)$. The elements of $C^\infty(M)=C^\infty(M,\mathbb{R})$ are the *smooth functions* on $M$.
:::

:::{prf:proposition} Smoothness in charts
:label: prop-smooth-map-charts

Let $M$ and $N$ be smooth manifolds and $f\colon M\to N$ a map.

1. If $f$ is smooth, then it is continuous, and its coordinate expression in every chart $\varphi$ of $M$ and every chart $\psi$ of $N$ is a smooth map on an open set.
1. Let $\mathcal{A}$ be a set of charts of $M$ whose domains cover $M$ and $\mathcal{B}$ a set of charts of $N$ whose domains cover $N$. If $f$ is continuous and its coordinate expression in all charts $\varphi\in\mathcal{A}$ and $\psi\in\mathcal{B}$ is smooth, then $f$ is smooth.
1. Let $E$ be a finite-dimensional real vector space and $\mathcal{A}$ a set of charts of $M$ whose domains cover $M$. A map $g\colon M\to E$ is smooth if and only if $g\circ\varphi^{-1}\colon\varphi(U)\to E$ is of class $C^\infty$ for every chart $\varphi\colon U\to\varphi(U)$ in $\mathcal{A}$. In particular a map between open subsets of finite-dimensional real vector
   spaces is smooth as a map between manifolds if and only if it is of class $C^\infty$.

:::

:::{prf:proof}
Composites of smooth maps between open subsets of the spaces $\mathbb{R}^k$ are smooth by {prf:ref}`prop-ck-maps`(4).

(1) Let $p\in M$, and let $\varphi_0\colon U_0\to\varphi_0(U_0)$ and $\psi_0\colon V_0\to\psi_0(V_0)$ be charts at $p$ and $f(p)$ as in {prf:ref}`def-smooth-map-manifolds`. On the open set $U_0$ the map $f$ is equal to $\psi_0^{-1}\circ(\psi_0\circ f\circ\varphi_0^{-1})\circ\varphi_0$, so it is continuous there. Hence $f$ is continuous. Let
$\varphi\colon U\to\varphi(U)$ and $\psi\colon V\to\psi(V)$ be charts of $M$ and $N$. The set $\varphi(U\cap f^{-1}(V))$ is open, because $f$ is continuous. If $p\in U\cap f^{-1}(V)$, then near $\varphi(p)$ we have

$$
\psi\circ f\circ\varphi^{-1}=(\psi\circ\psi_0^{-1})\circ(\psi_0\circ f\circ\varphi_0^{-1})\circ(\varphi_0\circ\varphi^{-1}).
$$

This is a composite of smooth maps. So the coordinate expression is smooth near every point.

(2) Let $p\in M$, and choose $\varphi\colon U\to\varphi(U)$ in $\mathcal{A}$ with $p\in U$ and $\psi\colon V\to\psi(V)$ in $\mathcal{B}$ with $f(p)\in V$. The set $U'=U\cap f^{-1}(V)$ is open, because $f$ is continuous. So $\varphi|_{U'}$ is a chart of $M$ at $p$ ({prf:ref}`prop-maximal-smooth-atlas`(3)). Since $f(U')\subseteq V$ and
$\psi\circ f\circ(\varphi|_{U'})^{-1}$ is smooth, $f$ is smooth at $p$.

(3) Let $T\colon E\to\mathbb{R}^k$ be a linear bijection, which is a chart of $E$. By {prf:ref}`prop-ck-maps`(3) the map $g\circ\varphi^{-1}$ is of class $C^\infty$ if and only if $T\circ g\circ\varphi^{-1}$ is. If this holds for all $\varphi\in\mathcal{A}$, then $g$ is continuous, because the domains of the charts in $\mathcal{A}$ are open and cover $M$, and $g$ is
smooth by (2) with $\mathcal{B}=\{T\}$. The converse follows from (1). Now let $W$ be an open subset of a finite-dimensional real vector space $D$ and $S\colon D\to\mathbb{R}^l$ a linear bijection. The restriction $S|_W$ is a chart of $W$. So a map $g\colon W\to E$ is smooth if and only if $g\circ S^{-1}$ is of class $C^\infty$ on $S(W)$, and this holds if
and only if $g$ is of class $C^\infty$. The restriction of a linear bijection $E\to\mathbb{R}^k$ to an open subset $W'$ of $E$ is a chart of $W'$, so the same is true for maps $W\to W'$.
:::

The hypothesis in (2) that $f$ is continuous cannot be omitted. Let $f\colon\mathbb{R}\to\mathbb{R}$ be the function with $f(t)=0$ for $t\le0$ and $f(t)=1$ for $t>0$, and let $\mathcal{B}$ consist of the identities of the open intervals $V$ that do not contain both $0$ and $1$. These are charts whose domains cover $\mathbb{R}$, and for each of them $f$ is constant
on the set $f^{-1}(V)$. But this set need not be open, and $f$ is not continuous.

:::{prf:proposition} Composites, restrictions, gluing, and products
:label: prop-smooth-maps-operations

Let $M$, $N$, and $P$ be smooth manifolds.

1. The identity $M\to M$ and all constant maps $M\to N$ are smooth. If $f\colon M\to N$ and $g\colon N\to P$ are smooth, so is $g\circ f$.
1. Let $W\subseteq M$ be open. The inclusion $W\to M$ is smooth. A map $g\colon P\to W$ is smooth if and only if it is smooth as a map to $M$.
1. Let $(W_i)_{i\in I}$ be an open cover of $M$. A map $f\colon M\to N$ is smooth if and only if all restrictions $f|_{W_i}\colon W_i\to N$ are smooth. If $f_i\colon W_i\to N$ are smooth maps such that $f_i$ and $f_j$ agree on $W_i\cap W_j$ for all $i,j\in I$, there is exactly one smooth map $f\colon M\to N$ with $f|_{W_i}=f_i$ for all $i\in I$.
1. The projections of $M\times N$ to $M$ and to $N$ are smooth. A map $(f,g)\colon P\to M\times N$ is smooth if and only if $f\colon P\to M$ and $g\colon P\to N$ are smooth. If $f\colon M\to M'$ and $g\colon N\to N'$ are smooth maps, then so is $f\times g\colon M\times N\to M'\times N'$, $(p,q)\mapsto(f(p),g(q))$.

:::

:::{prf:proof}
By {prf:ref}`prop-maximal-smooth-atlas`(4) every neighbourhood of a point of a manifold contains the domain of a chart at this point.

(1) The coordinate expression of the identity in a chart $\varphi$ and the same chart $\varphi$ is the identity of $\varphi(U)$, and coordinate expressions of constant maps are constant. Let $f$ and $g$ be smooth and $p\in M$. By {prf:ref}`prop-smooth-map-charts`(1) they are continuous. So there are a chart $\psi\colon V\to\psi(V)$ of $P$ at $g(f(p))$, a chart
$\chi\colon W\to\chi(W)$ of $N$ at $f(p)$ with $g(W)\subseteq V$, and a chart $\varphi\colon U\to\varphi(U)$ of $M$ at $p$ with $f(U)\subseteq W$. Then

$$
\psi\circ(g\circ f)\circ\varphi^{-1}=(\psi\circ g\circ\chi^{-1})\circ(\chi\circ f\circ\varphi^{-1}),
$$

and both factors are smooth by {prf:ref}`prop-smooth-map-charts`(1). So $g\circ f$ is smooth at $p$.

(2) The charts of $W$ are the charts of $M$ whose domains are contained in $W$. So the inclusion has the identity of $\varphi(U)$ as its coordinate expression in a chart $\varphi$ of $W$. If $g\colon P\to W$ is smooth, then it is smooth as a map to $M$ by (1). Conversely let $g$ be smooth as a map to $M$, and let $p\in P$. There is a chart $\psi\colon V\to\psi(V)$ of $M$ at $g(p)$ with
$V\subseteq W$, and since $g$ is continuous, there is a chart $\varphi\colon U\to\varphi(U)$ of $P$ at $p$ with $g(U)\subseteq V$. The coordinate expression of $g$ in $\varphi$ and $\psi$ is smooth by {prf:ref}`prop-smooth-map-charts`(1), and $\psi$ is a chart of $W$.

(3) If $f$ is smooth, then $f|_{W_i}$ is the composite of $f$ with the inclusion of $W_i$. Conversely let all $f|_{W_i}$ be smooth and $p\in W_i$. The charts of $W_i$ and $N$ that show that $f|_{W_i}$ is smooth at $p$ also show that $f$ is smooth at $p$. If maps $f_i$ are given as in the second claim, there is exactly one map $f$ with these restrictions, and it is smooth.

(4) In the charts $\varphi\times\psi$ of $M\times N$ and $\varphi$ of $M$ the projection to $M$ is the linear map $(x,y)\mapsto x$. So the projections are smooth, and if $(f,g)$ is smooth, then so are $f$ and $g$ by (1). Let $f$ and $g$ be smooth and $p\in P$. Let $\varphi\colon U\to\varphi(U)$ and $\psi\colon V\to\psi(V)$ be charts of $M$ and $N$ at $f(p)$ and $g(p)$, and let $\chi$ be a chart
of $P$ at $p$ whose domain is contained in $f^{-1}(U)\cap g^{-1}(V)$. Then

$$
(\varphi\times\psi)\circ(f,g)\circ\chi^{-1}=(\varphi\circ f\circ\chi^{-1},\psi\circ g\circ\chi^{-1})
$$

is smooth by {prf:ref}`prop-ck-maps`(3). So $(f,g)$ is smooth at $p$. The components of $f\times g$ are the composites of $f$ and $g$ with the projections, so $f\times g$ is smooth.
:::

:::{prf:proposition} Smooth functions
:label: prop-smooth-functions-algebra

Let $M$ be a smooth manifold and $E$ a finite-dimensional real vector space.

1. Let $f_1,\dots,f_k\in C^\infty(M)$, let $O\subseteq\mathbb{R}^k$ be an open set with $(f_1(p),\dots,f_k(p))\in O$ for all $p\in M$, and let $F\colon O\to E$ be a smooth map. Then $p\mapsto F(f_1(p),\dots,f_k(p))$ belongs to $C^\infty(M,E)$.
1. With the pointwise operations $C^\infty(M)$ is a commutative ring that contains the constant functions, so it is a commutative algebra over $\mathbb{R}$. If $f\in C^\infty(M)$ has no zero, then $\frac1f\in C^\infty(M)$. If $f\in C^\infty(M)$ and $g,h\in C^\infty(M,E)$, then $g+h$ and $fg$ belong to $C^\infty(M,E)$.
1. Let $N$ be a smooth manifold. A continuous map $f\colon M\to N$ is smooth if and only if for every open set $V\subseteq N$ and every $h\in C^\infty(V)$ the function $h\circ f$ on $f^{-1}(V)$ is smooth.

:::

:::{prf:proof}
(1) The map $(f_1,\dots,f_k)\colon M\to\mathbb{R}^k$ is smooth by {prf:ref}`prop-smooth-maps-operations`(4), because the product manifold of $k$ copies of $\mathbb{R}$ is $\mathbb{R}^k$. So it is smooth as a map to $O$, and its composite with $F$ is smooth ({prf:ref}`prop-smooth-maps-operations`(1) and (2)).

(2) Addition $E\times E\to E$ is linear and the multiplication $\mathbb{R}\times E\to E$ is bilinear, so both are smooth by {prf:ref}`prop-ck-maps`(2). The maps $(g,h)$ and $(f,g)$ are smooth by {prf:ref}`prop-smooth-maps-operations`(4). So $g+h$ and $fg$ are smooth. The function $t\mapsto t^{-1}$ on $\mathbb{R}\setminus\{0\}$ is smooth by
{prf:ref}`prop-inversion-differentiable`, and (1) applies to it.

(3) If $f$ is smooth, then so is $h\circ f$ on $f^{-1}(V)$ by {prf:ref}`prop-smooth-maps-operations`. Conversely let the condition hold, and let $\psi\colon V\to\psi(V)$ be a chart of $N$. Its components belong to $C^\infty(V)$. So the components of $\psi\circ f$ on $f^{-1}(V)$ are smooth, and therefore $\psi\circ f\colon f^{-1}(V)\to\mathbb{R}^n$ is smooth. Hence the
coordinate expressions of $f$ are smooth, and $f$ is smooth by {prf:ref}`prop-smooth-map-charts`(2).
:::

:::{prf:proposition} Smooth maps to spheres and projective spaces
:label: prop-smooth-maps-sphere

Let $n\ge0$, let $E$ be a real inner product space of dimension $n+1$, and let $S=\{x\in E:|x|=1\}$, with the smooth structure of {prf:ref}`prop-sphere-smooth-structure`.

1. The inclusion $\iota\colon S\to E$ is smooth. A map $f$ of a smooth manifold $M$ to $S$ is smooth if and only if $\iota\circ f\colon M\to E$ is smooth.
1. If $O\subseteq E$ is an open set that contains $S$ and $F$ is a smooth map of $O$ to a smooth manifold, then $F|_S$ is smooth.
1. The maps $E\setminus\{0\}\to\mathbb{P}(E)$ and $S\to\mathbb{P}(E)$ that take $x$ to the line $\mathbb{R}x$ are smooth.

:::

:::{prf:proof}
(1) For $v\in S$ let $\sigma_v\colon S\setminus\{v\}\to v^\perp$ be the stereographic projection. The formula in {prf:ref}`prop-sphere-smooth-structure`(1) shows that $\iota\circ\sigma_v^{-1}\colon v^\perp\to E$ is smooth, because its denominator has no zero. So $\iota$ is smooth by {prf:ref}`prop-smooth-map-charts`(3). If $f$ is smooth, then so is $\iota\circ f$.

Conversely let $g=\iota\circ f$ be smooth, and let $p\in M$ and $v=-f(p)$. The set $W=\{q\in M:\langle g(q),v\rangle\ne1\}$ is an open neighbourhood of $p$, and $f(q)\ne v$ for $q\in W$. Let $P\colon E\to v^\perp$ be the linear map $x\mapsto x-\langle x,v\rangle v$. By {prf:ref}`prop-smooth-functions-algebra` the map

$$
\sigma_v\circ f|_W=\frac{P\circ g}{1-\langle g,v\rangle}\colon W\to v^\perp
$$

is smooth. Since $f|_W$ is the composite of this map with the smooth map $\sigma_v^{-1}\colon v^\perp\to S$, it is smooth. So $f$ is smooth by {prf:ref}`prop-smooth-maps-operations`(3).

(2) The inclusion $S\to O$ is smooth by (1) and {prf:ref}`prop-smooth-maps-operations`(2), and $F|_S$ is the composite of $F$ with it.

(3) Let $\lambda\ne0$ be a linear functional on $E$ and $W=\{x\in E:\lambda(x)\ne0\}$. In the notation of {prf:ref}`prop-projective-space-smooth-structure` we have $\kappa_\lambda(\mathbb{R}x)=x/\lambda(x)$ for $x\in W$. This depends smoothly on $x$. The sets $W$ cover $E\setminus\{0\}$, and the map $x\mapsto\mathbb{R}x$ is continuous
({prf:ref}`prop-projective-space-smooth-structure`(2)). So it is smooth by {prf:ref}`prop-smooth-map-charts`(2). Its restriction to $S$ is smooth by (2).
:::

(sec-diffeomorphisms)=
## Diffeomorphisms

:::{prf:definition} Diffeomorphism, local diffeomorphism
:label: def-diffeomorphism-manifolds

Let $M$ and $N$ be smooth manifolds. A *diffeomorphism* of $M$ onto $N$ is a bijection $f\colon M\to N$ such that $f$ and $f^{-1}$ are smooth. The manifolds $M$ and $N$ are *diffeomorphic* if there is a diffeomorphism of $M$ onto $N$.

A map $f\colon M\to N$ is a *local diffeomorphism* if every point of $M$ has an open neighbourhood $U$ such that $f(U)$ is open in $N$ and $f|_U\colon U\to f(U)$ is a diffeomorphism.
:::

:::{prf:proposition} Charts are diffeomorphisms; transport of structure
:label: prop-diffeomorphisms-charts

1. Diffeomorphisms are homeomorphisms. Identities, inverses, and composites of diffeomorphisms are diffeomorphisms, and so is $f\times g$ for diffeomorphisms $f$ and $g$. If $f\colon M\to N$ is a diffeomorphism and $W\subseteq M$ is open, then $f|_W\colon W\to f(W)$ is a diffeomorphism.
1. Let $M$ be a smooth manifold of dimension $n$. The charts of $M$ are the diffeomorphisms of open subsets of $M$ onto open subsets of $\mathbb{R}^n$.
1. Let $M$ be a topological space, $N$ a smooth manifold of dimension $n$, and $f\colon M\to N$ a homeomorphism. The maps $\psi\circ f\colon f^{-1}(V)\to\psi(V)$, for all charts $\psi\colon V\to\psi(V)$ of $N$, form a smooth structure on $M$. It is the only smooth structure of dimension $n$ on $M$ for which $f$ is a diffeomorphism.

:::

:::{prf:proof}
(1) Smooth maps are continuous ({prf:ref}`prop-smooth-map-charts`(1)), so diffeomorphisms are homeomorphisms. The other claims follow from {prf:ref}`prop-smooth-maps-operations`.

(2) Let $\varphi\colon U\to\varphi(U)$ be a chart of $M$. In the charts $\varphi$ of $U$ and $\mathrm{id}$ of $\varphi(U)$ the maps $\varphi$ and $\varphi^{-1}$ have the coordinate expression $\mathrm{id}$. So $\varphi$ is a diffeomorphism. Conversely let $\varphi$ be a diffeomorphism of an open set $U\subseteq M$ onto an open set $\varphi(U)\subseteq\mathbb{R}^n$. It is a
homeomorphism, and hence an $n$-dimensional chart of the topological space $M$. For every chart $\psi$ of the smooth manifold $M$ the transition maps $\psi\circ\varphi^{-1}$ and $\varphi\circ\psi^{-1}$ are composites of diffeomorphisms between open submanifolds, so they are of class $C^\infty$ by {prf:ref}`prop-smooth-map-charts`(3). Hence $\varphi$ is compatible with all
charts of $M$, and since the smooth structure is a maximal atlas, it contains $\varphi$.

(3) The space $M$ is a Hausdorff space with a countable base, because $N$ is one. The transition map from $\psi\circ f$ to $\psi'\circ f$ is $\psi'\circ\psi^{-1}$. So the maps $\psi\circ f$ form a smooth atlas $\mathcal{A}$ of $M$. If a chart $\chi$ of the space $M$ is compatible with all of them, then $\chi\circ f^{-1}$ is compatible with all charts $\psi$ of $N$. Hence
$\chi\circ f^{-1}$ is a chart $\psi$ of $N$, and $\chi=\psi\circ f$. So $\mathcal{A}$ is maximal. In the charts $\psi\circ f$ and $\psi$ the maps $f$ and $f^{-1}$ have the coordinate expression $\mathrm{id}$, so $f$ is a diffeomorphism for this structure. If $f$ is a diffeomorphism for a smooth structure $\mathcal{A}'$ of dimension $n$, then all maps $\psi\circ f$ belong to
$\mathcal{A}'$ by (1) and (2). So $\mathcal{A}\subseteq\mathcal{A}'$, and $\mathcal{A}=\mathcal{A}'$ because $\mathcal{A}$ is maximal.
:::

:::{prf:proposition} Local diffeomorphisms
:label: prop-local-diffeomorphisms

Let $M$, $N$, and $P$ be smooth manifolds and $f\colon M\to N$ a local diffeomorphism.

1. The map $f$ is smooth, open, and a local homeomorphism.
1. If $f$ is injective, it is a diffeomorphism of $M$ onto the open submanifold $f(M)$ of $N$. In particular a bijective local diffeomorphism is a diffeomorphism.
1. A continuous map $g\colon P\to M$ is smooth if and only if $f\circ g$ is smooth.
1. If $f$ is surjective, a map $h\colon N\to P$ is smooth if and only if $h\circ f$ is smooth.

:::

:::{prf:proof}
(1) Let $U$ be an open set as in {prf:ref}`def-diffeomorphism-manifolds`. Then $f|_U$ is smooth, and it is a homeomorphism onto the open set $f(U)$. So $f$ is smooth by {prf:ref}`prop-smooth-maps-operations`(3), and it is a local homeomorphism. Local homeomorphisms are open by {prf:ref}`prop-local-homeomorphisms`(2).

(2) By (1) the set $f(M)$ is open. If $f$ is injective and $U$ is as in {prf:ref}`def-diffeomorphism-manifolds`, the inverse of $f\colon M\to f(M)$ is equal to the smooth map $(f|_U)^{-1}$ on $f(U)$. These sets form an open cover of $f(M)$, so the inverse is smooth.

(3) If $g$ is smooth, so is $f\circ g$. Conversely let $f\circ g$ be smooth and $q\in P$. Let $U$ be an open neighbourhood of $g(q)$ as in {prf:ref}`def-diffeomorphism-manifolds`. Since $g$ is continuous, $g^{-1}(U)$ is an open neighbourhood of $q$, and on it $g=(f|_U)^{-1}\circ(f\circ g)$. So $g$ is smooth.

(4) If $h$ is smooth, so is $h\circ f$. Conversely let $h\circ f$ be smooth. For $U$ as in {prf:ref}`def-diffeomorphism-manifolds` we have $h=(h\circ f)\circ(f|_U)^{-1}$ on the open set $f(U)$. These sets cover $N$ if $f$ is surjective, and so $h$ is smooth.
:::

:::{prf:example} Examples of smooth maps
:label: ex-smooth-maps

1. Let $B=\{x\in\mathbb{R}^n:|x|<1\}$. The maps

   $$
   B\to\mathbb{R}^n,\quad x\mapsto\frac x{\sqrt{1-|x|^2}},\qquad\text{and}\qquad\mathbb{R}^n\to B,\quad y\mapsto\frac y{\sqrt{1+|y|^2}},
   $$

   are inverse to each other, and both are smooth, because the function $t\mapsto t^{-1/2}$ on $(0,\infty)$ is smooth. So $B$ and $\mathbb{R}^n$ are diffeomorphic. By {prf:ref}`prop-maximal-smooth-atlas`(4) and {prf:ref}`prop-diffeomorphisms-charts`(2) every point of a manifold of dimension $n$ has an open neighbourhood that is diffeomorphic to $\mathbb{R}^n$.
1. Let $R$ be the manifold with the underlying space $\mathbb{R}$ and the smooth structure defined by the chart $\psi(t)=t^3$ ({prf:ref}`ex-smooth-manifolds`(4)). By {prf:ref}`prop-diffeomorphisms-charts`(2) the map $\psi\colon R\to\mathbb{R}$ is a diffeomorphism. So $R$ and $\mathbb{R}$ are diffeomorphic, although their smooth structures are
   different. The identity $\mathbb{R}\to R$ has the coordinate expression $t\mapsto t^3$. It is a smooth homeomorphism, but it is not a diffeomorphism.
1. Let $S^1=\{z\in\mathbb{C}:|z|=1\}$. The map $e\colon\mathbb{R}\to S^1$, $e(t)=\exp(it)$, is smooth by {prf:ref}`prop-smooth-maps-sphere`(1), and it is a surjective local diffeomorphism. To see this, let $I=(-\frac\pi2,\frac\pi2)$ and $H=\{z\in S^1:\operatorname{Re}z>0\}$. The function $\sin$ has a positive derivative on $I$, and it maps $I$ bijectively onto
   $(-1,1)$. So its inverse function $\alpha\colon(-1,1)\to I$ is smooth by {prf:ref}`cor-diffeomorphisms`. We have $e(I)=H$, and the inverse of $e|_I$ is $z\mapsto\alpha(\operatorname{Im}z)$, which is smooth on $H$. So $e|_I$ is a diffeomorphism onto the open set $H$. For $s\in\mathbb{R}$ we have $e(s+t)=e(s)e(t)$, and $z\mapsto e(s)z$ is a diffeomorphism of $S^1$
   by {prf:ref}`prop-smooth-maps-sphere`. So $e$ maps $s+I$ diffeomorphically onto the open set $e(s)H$.
1. Let $E$ and $S$ be as in {prf:ref}`prop-smooth-maps-sphere`. The *antipodal map* $x\mapsto-x$ is a diffeomorphism of $S$. The projection $\pi\colon S\to\mathbb{P}(E)$, $x\mapsto\mathbb{R}x$, is a surjective local diffeomorphism. Indeed let $v\in S$, $\lambda(x)=\langle x,v\rangle$, and $H=\{x\in S:\lambda(x)>0\}$. The map $\pi$ is a bijection of $H$ onto the
   open set $U_\lambda$ of the lines on which $\lambda$ does not vanish. Its inverse takes $L$ to $x/|x|$, where $x=\kappa_\lambda(L)$ is the point of $L$ with $\lambda(x)=1$, and this map is smooth.
1. Let $E$ be a finite-dimensional real vector space. The multiplication $\mathrm{GL}(E)\times\mathrm{GL}(E)\to\mathrm{GL}(E)$ is a restriction of a bilinear map, so it is smooth, and the inversion is smooth by {prf:ref}`prop-inversion-differentiable`. For $A\in\mathrm{GL}(E)$ the maps $B\mapsto AB$ and $B\mapsto BA$ are diffeomorphisms of $\mathrm{GL}(E)$.

:::

% history

In his book of 1913 on Riemann surfaces, Weyl used functions in place of charts: a Riemann surface
is a surface for which it is given which functions are regular at a point, and its charts are
obtained from this (§7 of {cite}`Weyl1913`). {prf:ref}`prop-smooth-functions-algebra`(3) is a
statement of this kind for smooth manifolds.

Lee describes what is known about the smooth structures on a topological manifold up to
diffeomorphism. According to him, Milnor showed in 1956 that there are smooth structures on the
sphere $S^7$ that are not diffeomorphic to the usual one, and Donaldson and Freedman proved in
1984 that the same is true for $\mathbb{R}^4$ (p. 40 of {cite}`Lee2013`).

The definitions and most of the statements of this page are taken from the textbook of Lee, where
they are stated also for manifolds with boundary (Chapter 2 and pp. 79–81 of {cite}`Lee2013`).

% formalisation-note

In Mathlib the smooth maps between manifolds are the maps with the property `ContMDiff`, which is defined in `Mathlib/Geometry/Manifold/ContMDiff/Defs.lean` by Sébastien Gouëzel and Floris van Doorn. It includes maps of class $C^k$ and analytic maps between manifolds with corners, and the definition contains the continuity of the map. Diffeomorphisms are treated in
`Diffeomorph.lean` by Nicolò Cavalleri and Yury Kudryashov and local diffeomorphisms in `LocalDiffeomorph.lean` by Michael Rothgang. Two further results are formalised in Tau Ceti, in the folder `TauCeti/Geometry/Manifold`: the smoothness of composites with a local diffeomorphism as in
{prf:ref}`prop-local-diffeomorphisms`(3) and (4), in `LocalDiffeomorph/Composition.lean` by the Tau Ceti contributors, and the projection of a sphere onto the real projective space as a local diffeomorphism, in `Projectivization/RealSphereCover.lean` by Axel Delaval, Zhiyuan Zhang, and Leheng Chen.
