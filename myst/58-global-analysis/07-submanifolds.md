(sec-submanifolds)=
# Submanifolds

A submanifold of a smooth manifold is a subset that is itself a smooth manifold, in such a way that the inclusion is an immersion. For
example, the unit sphere is a submanifold of Euclidean space, and so is every open set. An embedded submanifold looks in suitable charts
like a linear subspace, and near each of its points it is the set of solutions of equations whose derivatives are linearly independent.
This page proves these descriptions. It shows that the smooth structure of an embedded submanifold is unique, that level sets of regular
values and preimages under transverse maps are submanifolds, and that smooth functions and vector fields on a submanifold extend to a
neighbourhood. The examples are groups of matrices, and curves in the plane and on the torus that are not embedded submanifolds.

This page contains the following statements.

* {prf:ref}`def-submanifold`: embedded and immersed submanifolds, and their tangent spaces.
* {prf:ref}`def-adapted-chart`: charts that are adapted to a subset.
* {prf:ref}`thm-adapted-charts`: adapted charts and local equations.
* {prf:ref}`prop-embedded-submanifolds-basic`: open sets, images of embeddings, graphs, and products.
* {prf:ref}`thm-maps-into-submanifolds`: smooth maps to and from submanifolds, and the uniqueness of the structure.
* {prf:ref}`thm-regular-level-sets`: level sets of maps of constant rank and of regular values.
* {prf:ref}`prop-tangent-space-submanifold`: the tangent space in terms of curves, functions, and equations.
* {prf:ref}`prop-extension-from-submanifold`: extension of functions and vector fields.
* {prf:ref}`def-transversality`: transverse maps and submanifolds.
* {prf:ref}`thm-transversal-preimages`: preimages, intersections, and fibre products.
* {prf:ref}`ex-matrix-groups-submanifolds`: orthonormal frames, matrix groups, and matrices of fixed rank.
* {prf:ref}`ex-not-submanifolds`: a figure eight, a cusp, a dense line on the torus, and crossing lines.

Smooth manifolds are those of {prf:ref}`def-smooth-manifold`, so they are Hausdorff spaces with a countable base. Subspaces inherit both properties. The countable base is used for the uniqueness in {prf:ref}`thm-maps-into-submanifolds`(3), for the extension in {prf:ref}`prop-extension-from-submanifold`, and in {prf:ref}`ex-not-submanifolds`(2). For $k\le m$ we regard $\mathbb{R}^k$ as the subspace $\mathbb{R}^k\times\{0\}$ of $\mathbb{R}^m$. The empty set is a smooth manifold of every dimension, and we also regard it as a submanifold of every codimension.

(sec-embedded-and-immersed-submanifolds)=
## Embedded and immersed submanifolds

:::{prf:definition} Submanifolds
:label: def-submanifold

Let $M$ be a smooth manifold of dimension $m$, let $S\subseteq M$, and let $\iota\colon S\to M$ be the inclusion.

1. The set $S$ is an *immersed submanifold* of $M$ if it carries a topology and a smooth structure, with which it is a smooth manifold, such that $\iota$ is an immersion. It is an *embedded submanifold* of $M$ if moreover this topology is the topology of $S$ as a subspace of $M$, that is, if $\iota$ is a smooth embedding.
1. If $S$ has the dimension $k$ as a smooth manifold, then the number $m-k$ is the *codimension* of $S$ in $M$. A submanifold of codimension $1$ is a *hypersurface*.
1. For $p\in S$ the injective linear map $d\iota_p\colon T_pS\to T_pM$ is used to identify the tangent space $T_pS$ with a subspace of $T_pM$ of dimension $k$.

:::

If $f\colon N\to M$ is an injective immersion, then the set $f(N)$ is an immersed submanifold of $M$ with the topology and the smooth
structure for which $f\colon N\to f(N)$ is a diffeomorphism ({prf:ref}`prop-diffeomorphisms-charts`(3)): the inclusion is the
composite of the inverse of this diffeomorphism and $f$. The topology of an immersed submanifold contains all open sets of the subspace
topology, because $\iota$ is continuous, but it can be larger.

:::{prf:definition} Adapted charts
:label: def-adapted-chart

Let $M$ be a smooth manifold of dimension $m$, let $S\subseteq M$, and let $0\le k\le m$. A chart $\varphi\colon U\to\varphi(U)$ of $M$ is *adapted* to $S$, in dimension $k$, if

$$
\varphi(S\cap U)=\varphi(U)\cap(\mathbb{R}^k\times\{0\}).
$$

It then defines the bijection

$$
\varphi_S\colon S\cap U\to\{x\in\mathbb{R}^k:(x,0)\in\varphi(U)\},\qquad\varphi(q)=(\varphi_S(q),0).
$$

:::

The restriction of an adapted chart to a smaller open set is adapted.

:::{prf:theorem} Adapted charts and local equations
:label: thm-adapted-charts

Let $M$ be a smooth manifold of dimension $m$, let $S\subseteq M$, and let $0\le k\le m$. The following are equivalent.

- (a) The subspace $S$ of $M$ has a smooth structure of dimension $k$ with which it is an embedded submanifold of $M$.
- (b) Every point of $S$ lies in the domain of a chart of $M$ that is adapted to $S$ in dimension $k$.
- (c) Every point of $S$ has an open neighbourhood $U$ in $M$ with a submersion $g\colon U\to\mathbb{R}^{m-k}$ such that $S\cap U=g^{-1}(0)$.

In this case the maps $\varphi_S$, for all charts $\varphi$ of $M$ that are adapted to $S$ in dimension $k$, form a smooth atlas of $S$, and with the smooth structure defined by it $S$ is an embedded submanifold of $M$.
:::

:::{prf:proof}
*(a) implies (b).* Let $p\in S$. By {prf:ref}`prop-immersion-local-form`(1) for the immersion $\iota\colon S\to M$ there are a chart $\alpha\colon A\to\alpha(A)$ of $S$ at $p$ and a chart $\beta\colon B\to\beta(B)$ of $M$ at $p$ with $A\subseteq B$ and $\beta(q)=(\alpha(q),0)$ for all $q\in A$. Since $S$ is a subspace of $M$, there is an open set $B'\subseteq M$ with $A=S\cap B'$. The set

$$
U=\{x\in B\cap B':\beta(x)\in\alpha(A)\times\mathbb{R}^{m-k}\}
$$

is an open neighbourhood of $p$. We show that $\varphi=\beta|_U$ is adapted to $S$. If $q\in S\cap U$, then $q\in S\cap B'=A$, and so $\beta(q)=(\alpha(q),0)$. Conversely let $x\in U$ with $\beta(x)=(y,0)$ for some $y\in\mathbb{R}^k$. Then $y=\alpha(q)$ for a point $q\in A$, and $\beta(q)=(y,0)=\beta(x)$. So $x=q\in S$.

*(b) implies (c).* Let $\varphi\colon U\to\varphi(U)$ be a chart that is adapted to $S$ in dimension $k$, and let $g(x)$ consist of the last $m-k$ coordinates of $\varphi(x)$. Then $g$ is a submersion, and $g^{-1}(0)=\varphi^{-1}(\mathbb{R}^k\times\{0\})=S\cap U$.

*(c) implies (b).* Let $p\in S$, and let $g\colon U\to\mathbb{R}^{m-k}$ be as in (c), so that $g(p)=0$. By {prf:ref}`cor-local-form-submersion`, with the identity as the chart of $\mathbb{R}^{m-k}$, there is a chart $\varphi\colon U'\to\varphi(U')$ of $M$ at $p$ with $U'\subseteq U$ such that $g(x)$ consists of the first $m-k$ coordinates of $\varphi(x)$. After a permutation of the coordinates these are the last $m-k$ coordinates. Then $x\in U'$ belongs to $S$ if and only if $\varphi(x)\in\mathbb{R}^k\times\{0\}$.

*(b) implies (a), and the last claim.* For an adapted chart $\varphi$ the map $\varphi_S$ is a homeomorphism of the open subset $S\cap U$ of $S$ onto an open subset of $\mathbb{R}^k$. If $\varphi$ and $\psi$ are two adapted charts, then $\psi_S(\varphi_S^{-1}(x))$ consists of the first $k$ coordinates of $\psi(\varphi^{-1}(x,0))$, and this is a smooth function of $x$. By (b) the domains of the maps $\varphi_S$ cover $S$. So these maps form a smooth atlas of $S$. As a subspace of $M$, $S$ is a Hausdorff space with a countable base. So $S$ is a smooth manifold of dimension $k$. In the charts $\varphi_S$ and $\varphi$ the inclusion $S\to M$ is the map $x\mapsto(x,0)$. So it is an immersion, and $S$ is an embedded submanifold.
:::

:::{prf:proposition} Basic properties and first examples
:label: prop-embedded-submanifolds-basic

Let $M$ and $N$ be smooth manifolds.

1. The embedded submanifolds of codimension $0$ of $M$ are the open subsets of $M$.
1. Every embedded submanifold $S$ of $M$ is locally closed. So there is an open set $W\subseteq M$ in which $S$ is a closed subset.
1. If $f\colon N\to M$ is a smooth embedding, then $f(N)$ is an embedded submanifold of $M$, and $f\colon N\to f(N)$ is a diffeomorphism.
1. Let $S\subseteq M$ and $k\ge0$. If every point of $S$ has an open neighbourhood $U$ in $M$ such that $S\cap U$ is an embedded submanifold of dimension $k$ of $U$, then $S$ is an embedded submanifold of dimension $k$ of $M$.
1. If $f\colon M\to N$ is a smooth map, its graph $\{(x,f(x)):x\in M\}$ is a closed embedded submanifold of $M\times N$, and its tangent space at $(x,f(x))$ is the graph of $df_x$. In particular the diagonal $\Delta=\{(x,x):x\in M\}$ is a closed embedded submanifold of $M\times M$, with $T_{(x,x)}\Delta=\{(v,v):v\in T_xM\}$.
1. If $S\subseteq M$ and $S'\subseteq N$ are embedded submanifolds, then so is $S\times S'\subseteq M\times N$.

:::

:::{prf:proof}
(1) If $S$ is an embedded submanifold of dimension $m=\dim M$, then for an adapted chart $\varphi\colon U\to\varphi(U)$ we have $\varphi(S\cap U)=\varphi(U)$, so $U\subseteq S$. By {prf:ref}`thm-adapted-charts` the set $S$ is a union of such sets $U$, and it is open. Conversely the inclusion of an open submanifold is a smooth embedding.

(2) Let $\varphi\colon U\to\varphi(U)$ be a chart that is adapted to $S$. The set $S\cap U=\varphi^{-1}(\mathbb{R}^k\times\{0\})$ is closed in $U$. So $S$ is locally closed at each of its points, and the claim follows from {prf:ref}`prop-locally-closed`.

(3) Let $f(N)$ have the smooth structure for which the homeomorphism $f\colon N\to f(N)$ is a diffeomorphism. The inclusion of $f(N)$ is the composite of $f^{-1}\colon f(N)\to N$ and $f$, so it is an immersion.

(4) A chart of $U$ that is adapted to $S\cap U$ is a chart of $M$ that is adapted to $S$. So the claim follows from {prf:ref}`thm-adapted-charts`.

(5) The map $\gamma\colon M\to M\times N$, $\gamma(x)=(x,f(x))$, is smooth. The restriction of the projection $M\times N\to M$ to the image is a continuous inverse of it, and $d\gamma_x(v)=(v,df_x(v))$, so $d\gamma_x$ is injective. Hence $\gamma$ is a smooth embedding, and (3) applies. The tangent space of the graph at $\gamma(x)$ is the image of $d\gamma_x$. To see that the graph is closed let $y\ne f(x)$, and let $V$ and $V'$ be disjoint open sets in $N$ with $f(x)\in V$ and $y\in V'$. Then $f^{-1}(V)\times V'$ is a neighbourhood of $(x,y)$ that does not meet the graph. The diagonal is the graph of the identity.

(6) The product of the two inclusions is an immersion, and the topology of the product $S\times S'$ is that of a subspace of $M\times N$.
:::

(sec-maps-and-submanifolds)=
## Smooth maps and uniqueness

:::{prf:theorem} Smooth maps to and from submanifolds
:label: thm-maps-into-submanifolds

Let $S$ be an immersed submanifold of a smooth manifold $M$, and let $N$ be a smooth manifold.

1. If $f\colon M\to N$ is smooth, then so is $f|_S\colon S\to N$, and $d(f|_S)_p$ is the restriction of $df_p$ to $T_pS$ for every $p\in S$.
1. Let $g\colon N\to M$ be a smooth map with $g(N)\subseteq S$. If $g$ is continuous as a map to $S$, then it is smooth as a map to $S$. If $S$ is an embedded submanifold, this holds for every smooth map $g\colon N\to M$ with $g(N)\subseteq S$.
1. If $S$ is an embedded submanifold, then the subspace topology and the given smooth structure are the only topology and the only smooth structure with which the set $S$ is an immersed submanifold of $M$, if $S\ne\emptyset$. In particular the dimension of $S$ is determined by the set $S$.
1. If $S$ is an immersed submanifold and not empty, its smooth structure is determined by the set $S$ and its topology.

:::

:::{prf:proof}
Let $\iota\colon S\to M$ be the inclusion.

(1) We have $f|_S=f\circ\iota$ and $d(f|_S)_p=df_p\circ d\iota_p$.

(2) The first claim is {prf:ref}`prop-immersion-local-form`(3) for the immersion $\iota$. If $S$ has the subspace topology, then every continuous map to $M$ with values in $S$ is continuous as a map to $S$ ({prf:ref}`prop-subspace-maps`).

(3) Let $S'$ be the set $S$ with a topology and a smooth structure with which it is an immersed submanifold of $M$. By (2) the inclusion $S'\to M$ is smooth as a map $j\colon S'\to S$. The composite of $j$ and $\iota$ is an immersion, so all derivatives of $j$ are injective. Hence $j$ is a bijective map of constant rank $\dim S'$, and it is a diffeomorphism by {prf:ref}`thm-global-rank`(3). As a map of sets it is the identity. So $S'$ and $S$ have the same open sets and the same charts ({prf:ref}`prop-diffeomorphisms-charts`).

(4) Let $S_1$ and $S_2$ be two smooth manifolds with the same underlying topological space $S$ whose inclusions in $M$ are immersions. The identity $S_1\to S_2$ is continuous, so it is smooth by (2), and in the same way its inverse is smooth. So it is a diffeomorphism, and the claim follows as in (3).
:::

So it is a property of a nonempty subset $S$ of $M$ to be an embedded submanifold, of a certain dimension, and no structure has to be specified.
The sphere $S^n$ with the smooth structure of {prf:ref}`prop-sphere-smooth-structure` is an embedded submanifold of
$\mathbb{R}^{n+1}$ by {prf:ref}`ex-immersions-embeddings`(1). For an immersed submanifold the topology can be necessary, as
{prf:ref}`ex-not-submanifolds`(1) shows.

(sec-regular-level-sets)=
## Level sets and tangent spaces

:::{prf:theorem} Level sets
:label: thm-regular-level-sets

Let $f\colon M\to N$ be a smooth map between smooth manifolds, let $q\in N$, and let $S=f^{-1}(q)$.

1. If $f$ has the same rank $r$ at all points of an open set that contains $S$, then $S$ is a closed embedded submanifold of $M$ of codimension $r$, and $T_pS=\ker df_p$ for all $p\in S$.
1. If $q$ is a regular value of $f$, then $S$ is a closed embedded submanifold of $M$ of codimension $\dim N$, and $T_pS=\ker df_p$ for all $p\in S$. In particular this holds for all fibres of a submersion.

:::

:::{prf:proof}
(1) The set $S$ is closed, because $f$ is continuous and $\{q\}$ is closed in $N$. Let $p\in S$, and let $\varphi\colon U\to\varphi(U)$ and $\psi\colon V\to\psi(V)$ be charts as in {prf:ref}`thm-constant-rank`, so that $\psi(q)=0$. A point $x\in U$ belongs to $S$ if and only if $\psi(f(x))=0$, that is, if and only if the first $r$ coordinates of $\varphi(x)$ are $0$. After a permutation of the coordinates $\varphi$ is adapted to $S$ in dimension $\dim M-r$. So $S$ is an embedded submanifold of this dimension by {prf:ref}`thm-adapted-charts`. For the inclusion $\iota\colon S\to M$ the map $f\circ\iota$ is constant, so $df_p$ is $0$ on $T_pS$. Both $T_pS$ and $\ker df_p$ have the dimension $\dim M-r$, so they are equal.

(2) By {prf:ref}`prop-rank-semicontinuous`(2) the regular points of $f$ form an open set. It contains $S$, and $f$ has the rank $\dim N$ at all of its points. So (1) applies.
:::

If $\dim M<\dim N$, then $q$ is a regular value of $f$ only if $S$ is empty. By {prf:ref}`thm-adapted-charts` every embedded submanifold is locally the
level set of a regular value. The converse of (2) is false: a level set can be a submanifold although the value is critical
({prf:ref}`ex-not-submanifolds`(4)).

:::{prf:proposition} Tangent spaces of a submanifold
:label: prop-tangent-space-submanifold

Let $S$ be an embedded submanifold of dimension $k$ of a smooth manifold $M$ of dimension $m$, and let $p\in S$. Let $g\colon U\to\mathbb{R}^{m-k}$ be a submersion on an open neighbourhood $U$ of $p$ with $S\cap U=g^{-1}(0)$. For $v\in T_pM$ the following are equivalent.

- (a) The vector $v$ belongs to $T_pS$.
- (b) There is a smooth map $c\colon(-\varepsilon,\varepsilon)\to M$ with values in $S$ such that $c(0)=p$ and $c'(0)=v$.
- (c) We have $df_p(v)=0$ for every smooth function $f\colon M\to\mathbb{R}$ that is $0$ on $S$.
- (d) We have $dg_p(v)=0$.

:::

:::{prf:proof}
If $v\in T_pS$, then by {prf:ref}`prop-velocity-curves`(2) there is a smooth map $c\colon(-\varepsilon,\varepsilon)\to S$ with $c(0)=p$ and velocity $v$ at $0$. Its composite with the inclusion has the properties in (b). If $c$ is as in (b) and $f$ is as in (c), then $df_p(v)=(f\circ c)'(0)=0$. So (b) implies (c).

Suppose (c), and let $g=(g_1,\dots,g_{m-k})$. By {prf:ref}`prop-smooth-bump-functions` there is a smooth function $\rho\colon M\to\mathbb{R}$ with support in $U$ that is $1$ on a neighbourhood of $p$, and the function $f_i$ that is $\rho g_i$ on $U$ and $0$ on $M\setminus U$ is smooth. It is $0$ on $S$, and it is equal to $g_i$ near $p$. So $d(g_i)_p(v)=d(f_i)_p(v)=0$ for all $i$, and this is (d).

By {prf:ref}`thm-regular-level-sets`(2) for the map $g$ the kernel of $dg_p$ is the tangent space at $p$ of the submanifold $S\cap U$ of $U$. This is $T_pS$. So (d) implies (a).
:::

(sec-extension-from-submanifolds)=
## Extension to a neighbourhood

:::{prf:proposition} Extension of functions and vector fields
:label: prop-extension-from-submanifold

Let $S$ be an embedded submanifold of a smooth manifold $M$.

1. Let $E$ be a finite-dimensional real vector space and $f\colon S\to E$ a smooth map. There are an open set $W\subseteq M$ with $S\subseteq W$ and a smooth map $F\colon W\to E$ with $F|_S=f$.
1. Let $X$ be a vector field on $S$. There are an open set $W\subseteq M$ with $S\subseteq W$ and a vector field $Y$ on $W$ with $Y_p=X_p$ for all $p\in S$.
1. If $S$ is a closed subset of $M$, then one can take $W=M$ in (1) and (2). If $S$ is not closed in $M$, there is a smooth function $S\to\mathbb{R}$ that is not the restriction of a continuous function $M\to\mathbb{R}$.

:::

:::{prf:proof}
By {prf:ref}`prop-embedded-submanifolds-basic`(2) there is an open set $W\subseteq M$ in which $S$ is closed, and if $S$ is closed in $M$, we take $W=M$. We prove (1) and (2) for this $W$. Let $k=\dim S$. For $p\in S$ let $\varphi\colon U\to\varphi(U)$ be a chart of $M$ at $p$ that is adapted to $S$. We choose it with $U\subseteq W$ and with an image of the form $\varphi(U)=Q'\times Q''$, where $Q'\subseteq\mathbb{R}^k$ and $Q''\subseteq\mathbb{R}^{m-k}$ are open cubes. The image contains $\varphi(p)\in\mathbb{R}^k\times\{0\}$, so $0\in Q''$. Let
$r\colon U\to S\cap U$ be the map $r(\varphi^{-1}(x,y))=\varphi^{-1}(x,0)$. It is smooth, and $r(q)=q$ for $q\in S\cap U$.

(1) The map $f\circ r\colon U\to E$ is smooth, and it agrees with $f$ on $S\cap U$. Such maps exist near every point of the closed subset $S$ of $W$. So the claim follows from {prf:ref}`cor-smooth-separation-extension`(2) for the manifold $W$.

(2) Let $Y^{(p)}$ be the vector field on $U=U_p$ whose component with respect to $\varphi$ at the point $q$ is $((X_{r(q)})_{\varphi_S},0)\in\mathbb{R}^k\times\mathbb{R}^{m-k}$. In the charts $\varphi_S$ and $\varphi$ the inclusion of $S$ is $x\mapsto(x,0)$. So $Y^{(p)}_q=X_q$ for $q\in S\cap U_p$. By {prf:ref}`thm-smooth-partition-of-unity` there is a partition of unity $(\chi_p)_{p\in S}$ on $S$ in $W$ that consists of smooth functions and is subordinate to $(U_p)_{p\in S}$. Let $Y=\sum_{p\in S}\chi_pY^{(p)}$, where $\chi_pY^{(p)}$ is $0$ outside $U_p$. This is a vector field on $W$, because near every point only finitely many summands are different from $0$. For $q\in S$ we have $Y_q=\sum_p\chi_p(q)X_q=X_q$.

(3) The first claim has been proved. Let $S$ not be closed, let $q\in\overline S\setminus S$, let $\varphi\colon U\to\varphi(U)$ be a chart of $M$ with $\varphi(q)=0$, and let $\rho$ be a smooth function on $M$ with support in $U$ that is $1$ on a neighbourhood of $q$. The function $h$ on $M\setminus\{q\}$ that is $\rho/|\varphi|^2$ on $U\setminus\{q\}$ and $0$ elsewhere is smooth, and so is $h|_S$. A continuous function on $M$ is bounded on a neighbourhood of $q$, but $h|_S$ is not bounded on any neighbourhood of $q$ in $S\cup\{q\}$. So $h|_S$ is not the restriction of a continuous function on $M$.
:::

For example, the function $f(x)=\frac1x$ on the open submanifold $S=(0,1)$ of $\mathbb{R}$ is not the restriction of a continuous function on $\mathbb{R}$.

(sec-transverse-maps-and-submanifolds)=
## Transversality

:::{prf:definition} Transversality
:label: def-transversality

Let $N$ be a smooth manifold and $S$ an embedded submanifold of $N$.

1. A smooth map $f\colon M\to N$ is *transverse* to $S$ if

   $$
   T_{f(p)}N=df_p(T_pM)+T_{f(p)}S\qquad\text{for all }p\in f^{-1}(S).
   $$

1. Two embedded submanifolds $S$ and $S'$ of $N$ are *transverse* if $T_pN=T_pS+T_pS'$ for all $p\in S\cap S'$. This means that the inclusion $S'\to N$ is transverse to $S$.

:::

A submersion is transverse to every embedded submanifold. A smooth map is transverse to a set $\{q\}$ of one point if and only if $q$ is a
regular value. If $f(M)\cap S=\emptyset$, then $f$ is transverse to $S$, and for $\dim M+\dim S<\dim N$ this is the only case in which it is.

:::{prf:theorem} Preimages, intersections, and fibre products
:label: thm-transversal-preimages

Let $M$, $N$, and $P$ be smooth manifolds.

1. Let $f\colon M\to N$ be a smooth map that is transverse to an embedded submanifold $S$ of $N$ of codimension $c$. Then $f^{-1}(S)$ is an embedded submanifold of $M$ of codimension $c$, and $T_p(f^{-1}(S))=(df_p)^{-1}(T_{f(p)}S)$ for all $p\in f^{-1}(S)$.
1. Let $S$ and $S'$ be transverse embedded submanifolds of $N$. Then $S\cap S'$ is an embedded submanifold of $N$ whose codimension is the sum of the codimensions of $S$ and $S'$, and $T_p(S\cap S')=T_pS\cap T_pS'$ for all $p\in S\cap S'$.
1. Let $f\colon M\to N$ and $g\colon P\to N$ be smooth maps such that $T_{f(x)}N=df_x(T_xM)+dg_y(T_yP)$ for all $x\in M$ and $y\in P$ with $f(x)=g(y)$. For example, let one of them be a submersion. The *fibre product*

   $$
   M\times_NP=\{(x,y)\in M\times P:f(x)=g(y)\}
   $$

   is a closed embedded submanifold of $M\times P$ of codimension $\dim N$, and its tangent space at $(x,y)$ is $\{(v,w)\in T_xM\times T_yP:df_x(v)=dg_y(w)\}$. If $f$ is a submersion, then so is the projection $M\times_NP\to P$.

:::

:::{prf:proof}
(1) Let $p\in f^{-1}(S)$. By {prf:ref}`thm-adapted-charts` there are an open neighbourhood $V$ of $f(p)$ in $N$ and a submersion $g\colon V\to\mathbb{R}^c$ with $S\cap V=g^{-1}(0)$, and $T_{q}S=\ker dg_{q}$ for $q\in S\cap V$. For $x\in f^{-1}(S\cap V)$ we have

$$
\mathbb{R}^c=dg_{f(x)}(T_{f(x)}N)=dg_{f(x)}\bigl(df_x(T_xM)+T_{f(x)}S\bigr)=d(g\circ f)_x(T_xM).
$$

So all points of $f^{-1}(S\cap V)$ are regular points of the map $g\circ f\colon f^{-1}(V)\to\mathbb{R}^c$. Its regular points form an open set $U$, and the restriction of $g\circ f$ to $U$ is a submersion for which the preimage of $0$ is $f^{-1}(S)\cap U$. If $c>\dim M$, there are no regular points, so that $f^{-1}(S)$ is empty. Otherwise $f^{-1}(S)$ is an embedded submanifold of $M$ of codimension $c$ by {prf:ref}`thm-adapted-charts`, and by {prf:ref}`prop-tangent-space-submanifold` its tangent space at $p$ is the kernel of $dg_{f(p)}\circ df_p$. This is the set of all $v$ with $df_p(v)\in T_{f(p)}S$.

(2) By (1) for the inclusion $\iota'\colon S'\to N$ the set $S\cap S'$ is an embedded submanifold of $S'$, its codimension in $S'$ is that of $S$ in $N$, and its tangent space at $p$ consists of the vectors in $T_pS'$ that lie in $T_pS$. The inclusion $S\cap S'\to N$ is the composite of two smooth embeddings, so it is a smooth embedding.

(3) The map $f\times g\colon M\times P\to N\times N$ is transverse to the diagonal $\Delta$: let $f(x)=g(y)=q$ and $(a,b)\in T_qN\times T_qN$. By the assumption there are $v\in T_xM$ and $w\in T_yP$ with $a-b=df_x(v)-dg_y(w)$. For $u=a-df_x(v)=b-dg_y(w)$ we have $(a,b)=(df_x(v),dg_y(w))+(u,u)$, and $(u,u)\in T_{(q,q)}\Delta$. So the claims on $M\times_NP=(f\times g)^{-1}(\Delta)$ follow from (1) and {prf:ref}`prop-embedded-submanifolds-basic`(5). The set is closed, because $\Delta$ is closed. Let $f$ be a submersion, and let $(x,y)\in M\times_NP$ and $w\in T_yP$. There is $v\in T_xM$ with $df_x(v)=dg_y(w)$. So $w$ is the image of the tangent vector $(v,w)$ of $M\times_NP$ under the derivative of the projection to $P$.
:::

(sec-submanifold-examples)=
## Examples

:::{prf:example} Orthonormal frames, matrix groups, and matrices of fixed rank
:label: ex-matrix-groups-submanifolds

Let $\mathbb{R}^{m\times n}$ be the vector space of the real matrices with $m$ rows and $n$ columns.

1. Let $1\le k\le n$. The set $V_k(\mathbb{R}^n)=\{A\in\mathbb{R}^{n\times k}:A^TA=1_k\}$ of the $k$-tuples of orthonormal vectors in $\mathbb{R}^n$ is called a *Stiefel manifold*. Let $\operatorname{Sym}_k$ be the space of the symmetric $k\times k$ matrices, which has the dimension $\frac{k(k+1)}2$, and let $f\colon\mathbb{R}^{n\times k}\to\operatorname{Sym}_k$, $f(A)=A^TA$. Then $df_A(B)=A^TB+B^TA$. If $A^TA=1_k$ and
   $C\in\operatorname{Sym}_k$, then $df_A(\frac12AC)=\frac12(C+C^T)=C$. So $1_k$ is a regular value of $f$. Hence $V_k(\mathbb{R}^n)$ is a closed embedded submanifold of $\mathbb{R}^{n\times k}$ of dimension $nk-\frac{k(k+1)}2$, and its tangent space at $A$ consists of the matrices $B$ with $A^TB+B^TA=0$. It is compact, because the columns of its elements are unit vectors.
1. For $k=1$ this is the sphere $S^{n-1}$. For $k=n$ it is the orthogonal group $O_n(\mathbb{R})$, which is a compact submanifold of $\mathbb{R}^{n\times n}$ of dimension $\frac{n(n-1)}2$. Its tangent space at $1_n$ consists of the matrices $B$ with $B^T=-B$. The subgroup $SO_n(\mathbb{R})$ is the set of the elements with positive determinant, so it is open in $O_n(\mathbb{R})$ and a submanifold of the same dimension.
1. Let $n\ge1$. The determinant is a polynomial function $\det\colon\mathbb{R}^{n\times n}\to\mathbb{R}$, and $\det((1+t)A)=(1+t)^n\det A$. So the derivative of $\det$ at $A$ takes the value $n\det A$ at $A$, and all real numbers $c\ne0$ are regular values of $\det$. In particular $SL_n(\mathbb{R})=\{A:\det A=1\}$ is a closed embedded hypersurface of $\mathbb{R}^{n\times n}$. The coefficient of $t$ in the polynomial $\det(1_n+tB)$ is the trace of $B$, because in the
   Leibniz formula only the product of the diagonal entries contributes to it. So the tangent space of $SL_n(\mathbb{R})$ at $1_n$ consists of the matrices of trace $0$.
1. Let $0\le r\le\min(m,n)$. The set $S_r$ of the matrices of rank $r$ in $\mathbb{R}^{m\times n}$ is an embedded submanifold of dimension $r(m+n-r)$. To see this let $A_0\in S_r$. Permutations of the rows and of the columns are linear automorphisms of $\mathbb{R}^{m\times n}$ that preserve the rank. So by {prf:ref}`prop-rank-and-minors` we may assume that the first $r$ rows and the first $r$ columns of $A_0$ have an invertible common part. Let $U$ be the open set of the block matrices

   $$
     A=\begin{pmatrix}B&C\\D&E\end{pmatrix}\qquad\text{with }B\in GL_r(\mathbb{R}),
   $$

   and let $g\colon U\to\mathbb{R}^{(m-r)\times(n-r)}$, $g(A)=E-DB^{-1}C$. By {prf:ref}`prop-rank-and-schur-complements` the rank of $A\in U$ is $r+\operatorname{rank}g(A)$. So $S_r\cap U=g^{-1}(0)$. The map $g$ is a submersion, because its restriction to the matrices with fixed $B$, $C$, and $D$ is a translation. So $S_r$ has the codimension $(m-r)(n-r)$ by {prf:ref}`thm-adapted-charts`, and $mn-(m-r)(n-r)=r(m+n-r)$. For $r=\min(m,n)$ it is an open set.

:::

:::{prf:example} Subsets that are not embedded submanifolds
:label: ex-not-submanifolds

1. Let $c\colon\mathbb{R}\to\mathbb{R}^2$, $c(t)=(\sin2t,\sin t)$. This map has the period $2\pi$, its velocity has no zero, and its restriction to $(-\pi,\pi)$ is injective ({prf:ref}`ex-immersions-embeddings`(3)). So the figure eight $E=c(\mathbb{R})$ is an immersed submanifold of $\mathbb{R}^2$ with the structure for which $c\colon(-\pi,\pi)\to E$ is a diffeomorphism. Since $c(\pi)=c(0)$, also the restriction of $c$ to $(0,2\pi)$ is injective, with the same image $E$, and it
   defines another structure of an immersed submanifold on $E$. The topologies are different. The set $c((-1,1))$ is open in the first one. It is not open in the second one, because its preimage in $(0,2\pi)$ is the set $(0,1)\cup\{\pi\}\cup(2\pi-1,2\pi)$.
   
   The set $E$ is not an embedded submanifold. Otherwise $T_{(0,0)}E$ contains the velocities $(2,1)$ and $(2,-1)$ of $c$ at $0$ and at $\pi$ ({prf:ref}`prop-tangent-space-submanifold`). So $E$ has the dimension $2$, and it is open in $\mathbb{R}^2$. But $E=c([0,2\pi])$ is compact and not empty, so it is not open.
1. The cusp $C=\{(x,y)\in\mathbb{R}^2:x^3=y^2\}$ is the image of the injective smooth map $t\mapsto(t^2,t^3)$, which is not an immersion at $0$. There are no topology and no smooth structure with which $C$ is an immersed submanifold of $\mathbb{R}^2$. If its dimension is $2$, then the inclusion is a local diffeomorphism and $C$ is open in $\mathbb{R}^2$, but $(-\varepsilon,0)\notin C$ for $\varepsilon>0$. If its dimension is $0$, then $C$ is discrete with a countable base, but it is not countable. If its dimension
   is $1$, there is a smooth map $\gamma=(a,b)\colon(-\varepsilon,\varepsilon)\to\mathbb{R}^2$ with values in $C$, $\gamma(0)=(0,0)$, and $\gamma'(0)\ne0$. From $a^3=b^2\ge0$ we see that $a$ has a minimum at $0$, so $a'(0)=0$. Hence there is a constant $K>0$ with $0\le a(s)\le Ks^2$ for all $s$ near $0$. So $|b(s)|=a(s)^{3/2}\le K^{3/2}|s|^3$, and $b'(0)=0$. This contradicts $\gamma'(0)\ne0$.
1. Let $\alpha$ be an irrational number, let $T=S^1\times S^1$, and let $\gamma\colon\mathbb{R}\to T$, $\gamma(t)=(e^{2\pi it},e^{2\pi i\alpha t})$. This map is an immersion. It is injective: if $\gamma(t)=\gamma(s)$, then $t-s$ and $\alpha(t-s)$ are integers, so $t=s$. So $L=\gamma(\mathbb{R})$ is an immersed submanifold of dimension $1$. It is dense in $T$, because $\gamma(s+m)=(e^{2\pi is},e^{2\pi i\alpha s}e^{2\pi i\alpha m})$ for $m\in\mathbb{Z}$, and the numbers
   $e^{2\pi i\alpha m}$ are dense in $S^1$ by {prf:ref}`thm-circle-dense-subgroups`(2). If $L$ were an embedded submanifold, its dimension would be $1$ by {prf:ref}`thm-maps-into-submanifolds`(3). But $L$ would also be locally closed, that is, open in its closure $T$, and its dimension would be $2$ by {prf:ref}`prop-embedded-submanifolds-basic`(1). So $L$ is not embedded.
1. Let $X=\{(x,y)\in\mathbb{R}^2:xy=0\}$ be the union of the two axes. The curves $t\mapsto(t,0)$ and $t\mapsto(0,t)$ show, as in (1), that $X$ is not an embedded submanifold: its dimension would be $2$, but it is not open. The value $0$ of the function $xy$ is critical. The value $0$ of the function $x^2$ is critical as well, but the level set $\{x^2=0\}$ is a line.
1. In $\mathbb{R}^3$ the plane $S=\{z=0\}$ and the graph $S'=\{z=xy\}$ are closed embedded submanifolds of dimension $2$. Their intersection is $X\times\{0\}$ with the set $X$ of (4). By the argument in (4) it is not an embedded submanifold: its dimension would be at least $2$, and as an embedded submanifold of the plane $S$ it would be open in $S$. The two surfaces are not transverse, because both have the tangent space $\mathbb{R}^2\times\{0\}$ at the origin.

:::

% history

In his paper of 1895 on analysis situs, Poincaré first defines a manifold of dimension $n-p$ as a
subset of $\mathbb{R}^n$ that is given by $p$ equations $F_i=0$ and by strict inequalities. The
functions have continuous derivatives, and the minors of order $p$ of the matrix of the
derivatives $\partial F_i/\partial x_j$ are never all zero (§1 of {cite}`Poincare1895`; used here
in the English translation by J. Stillwell, §1 of {cite}`Poincare2010`). So these manifolds are
level sets as in {prf:ref}`thm-regular-level-sets`(2), for maps of class $C^1$ on open subsets of
$\mathbb{R}^n$. In a paper of 1954 Thom proves that the preimage of a regular value is a
submanifold, and that the derivative identifies its normal spaces with the tangent space of the
target (Chapter I, no. 2, pp. 18–19 of {cite}`Thom1954`). He calls a map $f\colon M\to N$
*$t$-regular* on a submanifold $S$ of $N$ if for every $p\in f^{-1}(S)$ the composite of $df_p$
with the projection $T_{f(p)}N\to T_{f(p)}N/T_{f(p)}S$ is surjective, and he proves that
$f^{-1}(S)$ is then a submanifold whose codimension is that of $S$ (Chapter I,
pp. 22–23 of {cite}`Thom1954`). This is the condition of {prf:ref}`def-transversality`(1) and a
part of {prf:ref}`thm-transversal-preimages`(1).

The definitions and most of the theorems of this page follow the fifth chapter of the book of Lee
{cite:p}`Lee2013`, where adapted charts are called slice charts, and a submanifold that is a
closed subset is called properly embedded. For manifolds modelled on Banach spaces Lang takes the
existence of adapted charts as the definition of a submanifold (Chapter II, §2 of
{cite}`Lang1999`). He also defines transversality by a local condition: a map is transversal over
a submanifold $W$ if its composite with the last coordinates of an adapted chart of $W$ is a
submersion near the points that are mapped to $W$. His Proposition 2.4 translates this to tangent
spaces. The definition by tangent spaces is as in the textbooks of tom Dieck (Section 15.9 of
{cite}`tomDieck2008`) and Prasolov (Section 5.3 of {cite}`Prasolov2006`), and the reduction of
{prf:ref}`thm-transversal-preimages`(1) to regular values is as in the book of tom Dieck. The use
of the diagonal for fibre products is in the books of Lang and tom Dieck.

That the matrices of rank $r$, the orthogonal group, and the sets $V_k(\mathbb{R}^n)$ are
submanifolds is stated in problems of the book of tom Dieck (Section 15.2, Problems 5, 7, and 9 of
{cite}`tomDieck2008`). The two curves in {prf:ref}`ex-not-submanifolds`(1) and (3) are standard
examples, which Lee uses to explain the difference between immersed and embedded submanifolds
(Examples 4.19, 4.20, 5.19, and 5.28 of {cite}`Lee2013`).

% formalisation-note

In Mathlib the file `Mathlib/Geometry/Manifold/SmoothEmbedding.lean` by Michael Rothgang defines smooth embeddings. A submanifold as a subset with a structure was not found there at this commit. In Tau Ceti a predicate for subsets, in the folder `AnalyticSubmanifold`, describes analytic submanifolds. Smooth submanifolds appear there as images of smooth embeddings. By the Tau Ceti contributors are also the results on level sets of regular values and of maps of constant rank, in the folders `RegularValue/Level` and `ConstantRank`, the extension
of functions and of sections of vector bundles, in `SmoothEmbedding/Extension`, and the theorem on fibre products, in `FiberProduct`, all in the folder `TauCeti/Geometry/Manifold`. Most of them hold for maps of class $C^n$ and need no countable base. The line on the torus is in `TauCeti/Geometry/Lie/Subgroup/Immersed/IrrationalLine.lean` by the same contributors.
