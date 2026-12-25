(sec-covering-maps)=
# Covering maps

A map $p\colon E\to X$ of topological spaces is a covering map if every point of $X$ has an open neighbourhood $U$ whose inverse image is a disjoint union of open sets, each of which $p$ maps homeomorphically onto $U$. Over $U$ the space $E$ then consists of copies of $U$ that lie above each other. The first example is the map $t\mapsto e^{2\pi it}$, which winds the real line around the circle.

Over a small open set a covering map is the projection of a product with a discrete space ({prf:ref}`prop-local-triviality`). Covering maps are local homeomorphisms, and different points of a fibre have disjoint neighbourhoods ({prf:ref}`prop-covering-map-properties`). {prf:ref}`prop-covering-map-constructions` treats restrictions, pullbacks, and finite products. A local homeomorphism need not be a covering map, but it is one if it is a closed map with finite fibres on a Hausdorff space ({prf:ref}`thm-closed-local-homeomorphisms`). So a polynomial is a covering map over the complement of its critical values ({prf:ref}`prop-polynomial-coverings`). {prf:ref}`ex-covering-maps` describes the coverings of the circle and of the punctured plane that are given by the exponential function and by powers, and it contains two surjective maps that are not covering maps. The lifts of paths and of other maps through covering maps are the subject of [](#sec-covering-lifts).

Covering maps are defined in {prf:ref}`def-covering-map`. They need not be surjective, and no space on this page is assumed to be connected or Hausdorff unless this is stated.

## Evenly covered sets

:::{prf:definition} Evenly covered set
:label: def-evenly-covered-set

Let $p\colon E\to X$ be a map of topological spaces. An open set $U\subseteq X$ is *evenly covered* by $p$ if $p^{-1}(U)$ is the union of a family, possibly empty, of pairwise disjoint open subsets of $E$, each of which $p$ maps homeomorphically onto $U$. The sets of such a family are called *sheets* over $U$.

Let $A\subseteq X$. The map $p$ is a *covering map over $A$* if every point of $A$ has an open neighbourhood in $X$ that is evenly covered by $p$. So the covering maps of {prf:ref}`def-covering-map` are the covering maps over $X$; a covering map over $X$ is continuous, because it is continuous on every sheet and the sheets are open and cover $E$. If $p$ is a covering map, $E$ is called a *covering space* of $X$. The *fibre* of $p$ over $x\in X$ is the subspace $p^{-1}(\{x\})$ of $E$, and its cardinality is the *number of sheets* of $p$ over $x$.
:::

:::{prf:proposition} Local triviality
:label: prop-local-triviality

Let $p\colon E\to X$ be a map of topological spaces and $U\subseteq X$ an open set.

1. The set $U$ is evenly covered by $p$ if and only if $p^{-1}(U)$ is open in $E$ and there are a discrete space $F$ and a homeomorphism $h\colon p^{-1}(U)\to U\times F$ whose first component is the restriction of $p$. In this case the second component of $h$ maps the fibre of $p$ over every point of $U$ homeomorphically onto $F$. So these fibres are discrete.
1. If $U$ is evenly covered by $p$, so is every open subset of $U$.
1. If $p$ is a covering map over a set $A\subseteq X$, the number of sheets of $p$ over $x$ is a locally constant function of $x\in A$. So it is constant if $A$ is connected.
1. If $U$ is evenly covered by $p$ and connected, then the sheets over $U$ are the connected components of $p^{-1}(U)$.

:::

:::{prf:proof}
(1) Let $U$ be evenly covered with the sheets $S_i$, $i\in I$. Then $p^{-1}(U)$ is open. Give $I$ the discrete topology, and let $h(e)=(p(e),i)$ for $e\in S_i$. The map $h$ restricts to a homeomorphism of the open set $S_i$ onto the open subset $U\times\{i\}$ of $U\times I$ for every $i$, since $u\mapsto(u,i)$ is a homeomorphism of $U$ onto $U\times\{i\}$ ({prf:ref}`prop-product-sections`(2)). So $h$ is bijective, and $h$ and $h^{-1}$ are continuous ({prf:ref}`prop-pasting`(1)).

Conversely let $F$ and $h$ be as in the assertion. The sets $h^{-1}(U\times\{i\})$ with $i\in F$ are pairwise disjoint and open in $p^{-1}(U)$, hence in $E$ ({prf:ref}`prop-subspaces`(3)). Their union is $p^{-1}(U)$, and $p$ maps each of them homeomorphically onto $U$. For $x\in U$ the homeomorphism $h$ maps the fibre over $x$ onto $\{x\}\times F$, and the projection of $\{x\}\times F$ onto $F$ is a homeomorphism.

(2) Let $V\subseteq U$ be open, and let $S$ be a sheet over $U$. Since $p$ is continuous on $S$, the set $S\cap p^{-1}(V)$ is open in $S$, hence in $E$, and $p$ maps it homeomorphically onto $V$. The set $p^{-1}(V)$ is the disjoint union of these sets.

(3) By (1) the fibres over the points of an evenly covered open set all have the same cardinality. So the number of sheets is constant on a neighbourhood in $A$ of every point of $A$, and {prf:ref}`prop-locally-constant-connected`(1) applies.

(4) The sheets over $U$ are homeomorphic to $U$, so they are connected and not empty. They form a partition of $p^{-1}(U)$ into open sets, and these sets are also closed in $p^{-1}(U)$. So they are the components of $p^{-1}(U)$ ({prf:ref}`prop-components-clopen-partitions`(1)).
:::

:::{prf:proposition} Properties of covering maps
:label: prop-covering-map-properties

Let $p\colon E\to X$ be a covering map over $X$.

1. The map $p$ is a local homeomorphism. In particular it is continuous and open. More generally a map $E\to X$ that is a covering map over a set $A\subseteq X$ is a local homeomorphism at every point of the inverse image of $A$.
1. The map $p$ is separated and locally injective.
1. The set $p(E)$ is open and closed in $X$. So $p$ is surjective if $X$ is connected and $E$ is not empty. If $p$ is surjective, it is an open quotient map.
1. If $X$ is a Hausdorff space, so is $E$. If $X$ is locally path-connected, so is $E$.
1. If $p$ is injective, it is an open embedding, and if $p$ is bijective, it is a homeomorphism.

:::

:::{prf:proof}
(1) Let $q\colon E\to X$ be a covering map over $A$ and let $q(e)\in A$. The point $q(e)$ has an open neighbourhood $U$ that is evenly covered by $q$. The point $e$ belongs to a sheet over $U$, which is an open set that $q$ maps homeomorphically onto the open set $U$. So $q$ is a local homeomorphism at $e$. The rest is {prf:ref}`prop-local-homeomorphisms`(2).

(2) A local homeomorphism is locally injective ({prf:ref}`prop-locally-injective-maps`(3)). Let $e\ne e'$ be points of $E$ with $p(e)=p(e')$, and let $U$ be an evenly covered open neighbourhood of $p(e)$. Since $p$ is injective on every sheet over $U$, the points $e$ and $e'$ belong to different sheets. These are disjoint open sets.

(3) By (1) the set $p(E)$ is open. Let $x\in X\setminus p(E)$, and let $U$ be an evenly covered open neighbourhood of $x$. Every sheet over $U$ contains a point of the fibre over $x$. So there are no sheets over $U$, and $U\cap p(E)$ is empty. Hence $p(E)$ is closed. If $X$ is connected and $E$ is not empty, then $p(E)=X$ ({prf:ref}`prop-connected-criteria`). The last assertion follows from (1).

(4) Let $X$ be a Hausdorff space and let $e\ne e'$ be points of $E$. If $p(e)=p(e')$, they have disjoint neighbourhoods by (2). Otherwise $p(e)$ and $p(e')$ have disjoint neighbourhoods, and the inverse images of these are disjoint neighbourhoods of $e$ and $e'$. Let $X$ be locally path-connected. By (1) every point of $E$ has an open neighbourhood that is homeomorphic to an open subspace of $X$. This is locally path-connected ({prf:ref}`prop-locally-path-connected-permanence`(1)), so $E$ is locally path-connected.

(5) This holds for every local homeomorphism ({prf:ref}`prop-local-homeomorphisms`(4)).
:::

:::{prf:proposition} Constructions of covering maps
:label: prop-covering-map-constructions

Let $p\colon E\to X$ be a map of topological spaces that is a covering map over a set $A\subseteq X$.

1. Every homeomorphism is a covering map, and so is the projection $Y\times F\to Y$ for every topological space $Y$ and every discrete space $F$. Every map between discrete spaces is a covering map.
1. If $g\colon E'\to E$ and $k\colon X\to X'$ are homeomorphisms, then $k\circ p\circ g$ is a covering map over $k(A)$.
1. Let $Y\subseteq X$. The map $p^{-1}(Y)\to Y$ of subspaces that agrees with $p$ is a covering map over $A\cap Y$. If $Y$ is open in $X$, $p^{-1}(Y)$ is open in $E$, and $p^{-1}(Y)\to Y$ is a covering map over a set $B\subseteq Y$, then $p$ is a covering map over $B$.
1. Let $f\colon Y\to X$ be a continuous map. The projection $(y,e)\mapsto y$ of the subspace $\{(y,e):f(y)=p(e)\}$ of $Y\times E$ to $Y$ is a covering map over $f^{-1}(A)$.
1. For $j=1,\dots,n$ let $p_j\colon E_j\to X_j$ be a map of topological spaces that is a covering map over $A_j\subseteq X_j$. The product map $\prod_jE_j\to\prod_jX_j$, $(e_j)\mapsto(p_j(e_j))$, is a covering map over $\prod_jA_j$.

:::

:::{prf:proof}
(1) For a homeomorphism $E\to X$ the set $X$ is evenly covered with the sheet $E$. For the projection $Y\times F\to Y$ the set $Y$ is evenly covered with the sheets $Y\times\{i\}$, $i\in F$ ({prf:ref}`prop-product-sections`(2)). If $E$ and $X$ are discrete, every set $\{x\}$ with $x\in X$ is evenly covered, and the sheets are the sets $\{e\}$ with $e$ in the fibre over $x$.

(2) If $U$ is evenly covered by $p$ with the sheets $S_i$, then $k(U)$ is evenly covered by $k\circ p\circ g$ with the sheets $g^{-1}(S_i)$.

(3) If $U$ is evenly covered by $p$ with the sheets $S_i$, then $U\cap Y$ is evenly covered by the map $p^{-1}(Y)\to Y$ with the sheets $S_i\cap p^{-1}(Y)$. Let $Y$ and $p^{-1}(Y)$ be open. If $U\subseteq Y$ is evenly covered by the map $p^{-1}(Y)\to Y$, then $U$ is open in $X$ and the sheets over $U$ are open in $E$ ({prf:ref}`prop-subspaces`(3)). So $U$ is evenly covered by $p$.

(4) Let $U$ be evenly covered by $p$ with the sheets $S_i$, and let $V=f^{-1}(U)$, an open set. The inverse image of $V$ under the projection is the union of the sets $T_i=\{(y,e):y\in V,\ e\in S_i,\ f(y)=p(e)\}$. These are pairwise disjoint and open in the subspace of $Y\times E$. Let $s_i\colon U\to S_i$ be the inverse of the homeomorphism $S_i\to U$ that agrees with $p$. The map $V\to T_i$, $y\mapsto(y,s_i(f(y)))$, is continuous ({prf:ref}`prop-product-continuity`(1)), and it is the inverse of the projection $T_i\to V$. So $V$ is evenly covered.

(5) For $j=1,\dots,n$ let $U_j$ be evenly covered by $p_j$ with the sheets $S_{j,i}$, $i\in I_j$. The set $\prod_jU_j$ is open ({prf:ref}`prop-product-topology`(1)), and it is evenly covered by the product map with the sheets $\prod_jS_{j,i_j}$ for $(i_1,\dots,i_n)\in\prod_jI_j$. The product of the homeomorphisms $S_{j,i_j}\to U_j$ is a homeomorphism by {prf:ref}`prop-product-continuity`(2).
:::

## Coverings with finite fibres

:::{prf:theorem} Closed maps and proper maps
:label: thm-closed-local-homeomorphisms

Let $E$ and $X$ be topological spaces and $p\colon E\to X$ a map.

1. Let $E$ be a Hausdorff space, let $p$ be closed, and let $A\subseteq X$ be a set such that the fibres of $p$ over the points of $A$ are finite and $p$ is a local homeomorphism at every point of $p^{-1}(A)$. Then $p$ is a covering map over $A$.
1. Let $E$ be a Hausdorff space, let $p$ be proper, and let $A\subseteq X$ be a set such that $p$ is a local homeomorphism at every point of $p^{-1}(A)$. Then the fibres of $p$ over the points of $A$ are finite, and $p$ is a covering map over $A$.
1. If $E$ is a compact Hausdorff space and $X$ is a Hausdorff space, a map $E\to X$ is a covering map if and only if it is a local homeomorphism.
1. A covering map is proper if and only if its fibres are finite.

:::

:::{prf:proof}
(1) Let $x\in A$, and let $e_1,\dots,e_n$ be the points of the fibre over $x$. By {prf:ref}`prop-hausdorff-finite-sets`(1) there are pairwise disjoint open sets $W_i\ni e_i$ of $E$. Since $p$ is a local homeomorphism at $e_i$, we may assume that $p$ maps $W_i$ homeomorphically onto an open subset of $X$. The set $B=E\setminus(W_1\cup\dots\cup W_n)$ is closed and contains no point of the fibre over $x$. So $p(B)$ is closed and $x\notin p(B)$, and
$$
U=(X\setminus p(B))\cap p(W_1)\cap\dots\cap p(W_n)
$$
is an open neighbourhood of $x$; for $n=0$ it is $X\setminus p(E)$. We have $p^{-1}(U)\subseteq W_1\cup\dots\cup W_n$. So $p^{-1}(U)$ is the union of the disjoint sets $S_i=W_i\cap p^{-1}(U)$. Since $p$ maps $W_i$ homeomorphically onto $p(W_i)$ and $U$ is an open subset of $p(W_i)$, the set $S_i$ is open and $p$ maps it homeomorphically onto $U$. So $U$ is evenly covered.

(2) By {prf:ref}`thm-proper-map-criteria` the map $p$ is closed and its fibres are compact. A fibre over a point of $A$ is a discrete subspace of $E$, because $p$ is injective on a neighbourhood of each of its points. So it is finite ({prf:ref}`prop-compact-sets`(6)), and (1) applies.

(3) A covering map is a local homeomorphism by {prf:ref}`prop-covering-map-properties`(1). A local homeomorphism $E\to X$ is continuous ({prf:ref}`prop-local-homeomorphisms`(2)), hence proper ({prf:ref}`prop-proper-map-examples`(3)), and (2) applies with $A=X$.

(4) The fibres of a covering map are discrete ({prf:ref}`prop-local-triviality`(1)). If the map is proper, they are compact, hence finite. Conversely let $p$ be a covering map with finite fibres. Finite sets are compact, so by {prf:ref}`thm-proper-map-criteria` it suffices that $p$ is closed. By {prf:ref}`prop-local-on-the-target`(2) it suffices that the map $p^{-1}(U)\to U$ that agrees with $p$ is closed for every nonempty evenly covered open set $U$. By {prf:ref}`prop-local-triviality`(1) this map is the composite of a homeomorphism $p^{-1}(U)\to U\times F$ and the projection $U\times F\to U$, where the discrete space $F$ is homeomorphic to the fibres over the points of $U$. So $F$ is finite, hence compact, and the projection is proper ({prf:ref}`prop-proper-map-examples`(4)). In particular it is closed.
:::

:::{prf:proposition} Polynomials and powers
:label: prop-polynomial-coverings

Let $K$ be a field with a nontrivial absolute value for which $K$ is locally compact, for example $\mathbb{R}$, $\mathbb{C}$, or the field $\mathbb{Q}_p$ of $p$-adic numbers ({prf:ref}`thm-locally-compact-fields`).

1. Let $f$ be a polynomial with coefficients in $K$ and with the derivative $f'$, and let $C=\{f(z):z\in K,\ f'(z)=0\}$ be the set of its critical values. The map $K\to K$, $z\mapsto f(z)$, is a covering map over $K\setminus C$. If $K=\mathbb{C}$ and $f$ is not constant, the number of sheets over every point of $\mathbb{C}\setminus C$ is the degree of $f$.
1. Let $K^\times=K\setminus\{0\}$, and let $n$ be an integer whose image in $K$ is not $0$. The map $K^\times\to K^\times$, $z\mapsto z^n$, is a covering map.

:::

:::{prf:proof}
(1) Let $f$ be constant. Then $K\setminus C$ is open and its inverse image is empty, so it is evenly covered. Suppose now that the degree $d$ of $f$ is at least $1$. We apply {prf:ref}`thm-closed-local-homeomorphisms`(1). The space $K$ is a Hausdorff space, and the fibres of $f$ have at most $d$ points.

We show that $f$ is closed. There is a compact ball $\{z\in K:|z|\le r\}$ with $r>0$, because $K$ is locally compact. Since the absolute value is nontrivial, there is a $c\in K$ with $|c|>1$. The map $z\mapsto c^mz$ sends this ball onto the ball of radius $|c|^mr$, so all these balls are compact ({prf:ref}`prop-compact-sets`(3)). Hence closed bounded subsets of $K$ are compact. Let $f(z)=b_dz^d+\dots+b_0$ with $b_d\ne0$. Then
$$
|f(z)|\ge|b_d|\,|z|^d-|b_{d-1}|\,|z|^{d-1}-\dots-|b_0|,
$$
and so $|f(z)|$ tends to infinity with $|z|$. Let $F\subseteq K$ be closed and let $c$ be a point of the closure of $f(F)$. There is a sequence $(z_k)$ in $F$ such that $f(z_k)$ converges to $c$. The sequence $(z_k)$ is bounded, so it has a subsequence that converges to a point $z\in F$, and $f(z)=c$. So $f(F)$ is closed.

Now let $z_0\in K$ and $a=f'(z_0)\ne0$. We show that $f$ is a local homeomorphism at $z_0$. There is a polynomial $q$ in two variables with
$$
f(z)-f(w)=(z-w)\,q(z,w)
$$
and $q(z,z)=f'(z)$. By continuity there is $r>0$ such that $|q(z,w)-a|\le\frac12|a|$ for all $z,w$ in the ball $B=\{z\in K:|z-z_0|\le r\}$. The ball $B$ is compact. Then $|q(z,w)|\ge\frac12|a|$, so
$$
|f(z)-f(w)|\ge\tfrac12|a|\,|z-w|\qquad(z,w\in B).
$$
Hence $f$ is injective on $B$, and the inverse map $f(B)\to B$ is continuous. Let $c\in K$ with $|c-f(z_0)|\le\frac12|a|r$, and let $g(z)=z-a^{-1}(f(z)-c)$. For $z,w\in B$ we have
$$
|g(z)-g(w)|=|z-w|\,\bigl|1-a^{-1}q(z,w)\bigr|\le\tfrac12|z-w|,
$$
and so $|g(z)-z_0|\le|g(z)-g(z_0)|+|a^{-1}(c-f(z_0))|\le r$. Thus $g$ maps $B$ to itself and is a contraction. The compact metric space $B$ is complete, so $g$ has a fixed point $z\in B$ ({prf:ref}`thm-banach-fixed-point`), and $f(z)=c$. So $f(B)$ is a neighbourhood of $f(z_0)$, and $f$ is a local homeomorphism at $z_0$ ({prf:ref}`def-local-homeomorphism`).

Therefore $f$ is a covering map over $K\setminus C$. If $K=\mathbb{C}$ and $c\in\mathbb{C}\setminus C$, then $f'(z)\ne0$ for every zero $z$ of the polynomial $f-c$. So all zeros of this polynomial are simple, and it has $d$ different zeros.

(2) Let $n\ge1$. The derivative of $z^n$ is $nz^{n-1}$, and it has no zero in $K^\times$. So $z\mapsto z^n$ is a covering map over $K^\times$ by (1), and the inverse image of $K^\times$ is $K^\times$. The assertion follows from {prf:ref}`prop-covering-map-constructions`(3). If $n<0$, the map $z\mapsto z^n$ is the composite of $z\mapsto z^{-n}$ and the homeomorphism $z\mapsto z^{-1}$ of $K^\times$ ({prf:ref}`prop-covering-map-constructions`(2)).
:::

## Examples

:::{prf:example} Coverings of the circle and of the punctured plane
:label: ex-covering-maps

Let $S^1=\{z\in\mathbb{C}:|z|=1\}$, let $\mathbb{C}^\times=\mathbb{C}\setminus\{0\}$, and let $e(t)=e^{2\pi it}$ for $t\in\mathbb{R}$.

(1) The map $e\colon\mathbb{R}\to S^1$ is a covering map. By {prf:ref}`thm-circle-isomorphism`(1) it is the composite of the projection $\pi_1\colon\mathbb{R}\to\mathbb{R}/\mathbb{Z}$ and a homeomorphism, and we have $e^{-1}(\{e(a)\})=a+\mathbb{Z}$ for $a\in\mathbb{R}$. By {prf:ref}`thm-circle-topology`(1) the map $e$ sends each interval $(a+n,a+n+1)$ with $n\in\mathbb{Z}$ homeomorphically onto the open set $S^1\setminus\{e(a)\}$. So this set is evenly covered, and these intervals are the sheets over it.

(2) Let $n\ne0$ be an integer. The map $z\mapsto z^n$ is a covering map $\mathbb{C}^\times\to\mathbb{C}^\times$ ({prf:ref}`prop-polynomial-coverings`(2)), and the inverse image of $S^1$ is $S^1$. So it is also a covering map $S^1\to S^1$ ({prf:ref}`prop-covering-map-constructions`(3)). In both cases there are $|n|$ sheets, since every number in $\mathbb{C}^\times$ has $|n|$ different $n$-th roots.

(3) The exponential function is a covering map $\exp\colon\mathbb{C}\to\mathbb{C}^\times$. The map $(r,z)\mapsto rz$ is a homeomorphism of $(0,\infty)\times S^1$ onto $\mathbb{C}^\times$; its inverse is $w\mapsto(|w|,w/|w|)$. If we identify $\mathbb{C}$ with $\mathbb{R}\times\mathbb{R}$ by $(s,t)\mapsto s+2\pi it$, then $\exp$ becomes the map $(s,t)\mapsto(e^s,e(t))$. This is the product of a homeomorphism $\mathbb{R}\to(0,\infty)$ and the covering map in (1), so it is a covering map ({prf:ref}`prop-covering-map-constructions`(5)).

(4) The restriction of $e$ to the interval $(0,3)$ is surjective, and it is a local homeomorphism, but it is not a covering map. The fibre over $1$ consists of the points $1$ and $2$. The fibre over $e(t)$ consists of the three points $t$, $t+1$, and $t+2$ if $0<t<1$. So the number of sheets is not constant in any neighbourhood of $1$, contrary to {prf:ref}`prop-local-triviality`(3).

(5) Infinite products of covering maps need not be covering maps. The map $(t_k)\mapsto(e(t_k))$ from $\mathbb{R}^{\mathbb{N}}$ to $(S^1)^{\mathbb{N}}$ is continuous, open, and surjective. Every nonempty open subset of $\mathbb{R}^{\mathbb{N}}$ contains two points that differ by $1$ in one coordinate and agree in all others, and these points have the same image. So the map is not locally injective, and it is not a covering map ({prf:ref}`prop-covering-map-properties`(2)).
:::

% history

Covering spaces come from the theory of functions of a complex variable. In 1883 Poincaré gave a
proof that a many-valued analytic function $y$ of $x$ can be made one-valued: there is a variable
$z$ of which both $x$ and $y$ are one-valued functions. For the proof he constructs a simply
connected Riemann surface with infinitely many sheets over the plane. The end points of a closed
contour lie in the same sheet if and only if the contour can be contracted to a point through
contours along which the given functions return to their initial values (pp. 112–114 of
{cite}`Poincare1883`).

Weyl gave general definitions in his book of 1913 on Riemann surfaces. A covering surface of a
surface is a second surface with a map to the first. It is unbranched if this map is a
homeomorphism near every point of the covering surface, and it is unbounded if every curve in the
first surface can be lifted from every point over its initial point. Weyl deduces that every point
of the surface has a neighbourhood over which an unbranched and unbounded covering surface
consists of homeomorphic copies (§9, pp. 47–49 of {cite}`Weyl1913`).

The term “evenly covered” is in Chevalley's book of 1946 on Lie groups. There a set is evenly
covered if its inverse image is not empty and each component of the inverse image is mapped
homeomorphically onto the set, and covering spaces are connected and locally connected. Chevalley
notes that a local homeomorphism need not be a covering map; his example is the map
$\mathbb{R}^2\to\mathbb{R}^2/\mathbb{Z}^2$ after one point of the plane has been removed (Chapter
II, § VI, pp. 40–41 of {cite}`Chevalley1946`).

The text follows the books of Hatcher (Section 1.3 of {cite}`Hatcher2002`), tom Dieck (Sections
3.1 and 12.5 of {cite}`tomDieck2008`), Spanier (Chapter 2, Section 1 of {cite}`Spanier1966`), and
Munkres (Section 53 of {cite}`Munkres2000`). In the books of tom Dieck, Spanier, and Munkres
covering maps are surjective. In Hatcher's book, as here, they need not be.

% formalisation-note

The statements are formalised in Mathlib. The general theory is in the file `Topology/Covering/Basic.lean`, by Thomas Browning, and the results on polynomials, powers, and the exponential function are in `Analysis/Complex/CoveringMap.lean`, by Junyan Xu. The coverings of the circle are in `Analysis/SpecialFunctions/Complex/Circle.lean`. In Mathlib a point $x$ is evenly covered by $p$ with a discrete space $F$ if it has an open neighbourhood $U$ with a homeomorphism as in {prf:ref}`prop-local-triviality`(1), and $p$ is a covering map if every $x$ is evenly covered with the fibre over $x$. The files do not contain {prf:ref}`prop-local-triviality`(3) and (4), {prf:ref}`prop-covering-map-properties`(4), the assertion that the image of a covering map is closed, the first assertion of {prf:ref}`prop-covering-map-constructions`(1), pullbacks and products ({prf:ref}`prop-covering-map-constructions`(4) and (5)), {prf:ref}`thm-closed-local-homeomorphisms`(4), the number of sheets in {prf:ref}`prop-polynomial-coverings`(1), or {prf:ref}`ex-covering-maps`(4) and (5). {prf:ref}`thm-closed-local-homeomorphisms`(2) is there for a compact Hausdorff space $E$ and a Hausdorff space $X$.
