(sec-fundamental-group)=
# The fundamental group and simply connected spaces

The fundamental group $\pi_1(X,x)$ consists of the homotopy classes of the loops at a point $x$ of a space $X$. This page describes how it depends on the point $x$ and on the space $X$, and it studies the spaces in which every loop can be contracted to a point.

A path from $x$ to $y$ gives an isomorphism from $\pi_1(X,x)$ onto $\pi_1(X,y)$, and different paths may give different isomorphisms ({prf:ref}`prop-change-of-base-point`). Homotopic maps induce the same homomorphism up to such an isomorphism, and homotopy equivalences induce isomorphisms ({prf:ref}`thm-fundamental-group-homotopy`). The fundamental group of a product is the product of the fundamental groups ({prf:ref}`prop-fundamental-group-products`). A nonempty space is simply connected if and only if any two of its points are joined by exactly one path up to homotopy ({prf:ref}`thm-simply-connected-characterisations`). Contractible spaces are simply connected, and spaces of the homotopy type of a simply connected space are simply connected ({prf:ref}`prop-simply-connected-permanence`). Subsets of a space that are simply connected are treated in {prf:ref}`def-simply-connected-set` and {prf:ref}`prop-simply-connected-sets`.

The fundamental group is defined in {prf:ref}`def-homotopy-groups`, for $n=1$. Its elements are the classes $[\alpha]$ of the loops $\alpha$ at $x$, its product is $[\alpha][\beta]=[\alpha\cdot\beta]$, where $\alpha$ is traversed first, its identity element is the class of the constant path $c_x$, and the inverse of $[\alpha]$ is the class $[\overline{\alpha}]$ of the reversed loop ({prf:ref}`prop-path-homotopy-laws`). A continuous map $f\colon X\to Y$ induces the homomorphism $f_*\colon\pi_1(X,x)\to\pi_1(Y,f(x))$ with $f_*([\alpha])=[f\circ\alpha]$. A space is simply connected if it is path-connected and its fundamental groups are trivial ({prf:ref}`def-n-connected-space`). In particular a simply connected space is not empty.

## Base points and continuous maps

:::{prf:proposition} Change of the base point
:label: prop-change-of-base-point

Let $X$ be a topological space, $x,y\in X$, and $\gamma$ a path from $x$ to $y$.

1. The map
   $$
   \gamma_\#\colon\pi_1(X,x)\to\pi_1(X,y),\qquad[\alpha]\mapsto[(\overline{\gamma}\cdot\alpha)\cdot\gamma],
   $$
   is an isomorphism of groups that depends only on the homotopy class of $\gamma$. If $\delta$ is a path from $y$ to a point $z$, then $(\gamma\cdot\delta)_\#=\delta_\#\circ\gamma_\#$, and $\overline{\gamma}_\#$ is the inverse of $\gamma_\#$. If $\gamma$ is a loop, $\gamma_\#$ is the inner automorphism $g\mapsto[\gamma]^{-1}g[\gamma]$.
1. If $X$ is path-connected, the groups $\pi_1(X,x)$ with $x\in X$ are isomorphic.
1. All paths from $x$ to $y$ give the same isomorphism $\pi_1(X,x)\to\pi_1(X,y)$ if and only if $\pi_1(X,x)$ is abelian.
1. If $f\colon X\to Y$ is a continuous map, then $f_*(\gamma_\#(g))=(f\circ\gamma)_\#(f_*(g))$ for every $g\in\pi_1(X,x)$.

:::

:::{prf:proof}
We write $[\gamma][\delta]=[\gamma\cdot\delta]$ for the classes of all paths $\gamma$ and $\delta$ that can be concatenated. This is well defined by {prf:ref}`prop-path-homotopy-operations`(2). By {prf:ref}`prop-path-homotopy-laws` the product is associative, the classes of the constant paths are identities, and $[\overline{\gamma}]=[\gamma]^{-1}$ is inverse to $[\gamma]$.

(1) We have $\gamma_\#(g)=[\gamma]^{-1}g[\gamma]$. So $\gamma_\#$ depends only on $[\gamma]$, and $\gamma_\#(g)\gamma_\#(g')=[\gamma]^{-1}g[\gamma][\gamma]^{-1}g'[\gamma]=\gamma_\#(gg')$. Also $\delta_\#(\gamma_\#(g))=([\gamma][\delta])^{-1}g[\gamma][\delta]$. With $\delta=\overline{\gamma}$ it follows that $\overline{\gamma}_\#\circ\gamma_\#$ is the identity map, and in the same way $\gamma_\#\circ\overline{\gamma}_\#$ is the identity map. The last assertion is clear.

(2) follows from (1).

(3) Let $\gamma$ and $\delta$ be paths from $x$ to $y$. By (1) the automorphism $\delta_\#^{-1}\circ\gamma_\#=(\gamma\cdot\overline{\delta})_\#$ of $\pi_1(X,x)$ is conjugation by the element $[\gamma\cdot\overline{\delta}]$. If the group is abelian, it is the identity map, and $\gamma_\#=\delta_\#$. Conversely let $\gamma_\#=\delta_\#$ for all $\gamma$ and $\delta$. For a loop $\alpha$ at $x$ take $\gamma=\alpha\cdot\delta$. Then $\gamma\cdot\overline{\delta}$ is homotopic to $\alpha$, so conjugation by $[\alpha]$ is the identity map. Hence $\pi_1(X,x)$ is abelian.

(4) The path $f\circ((\overline{\gamma}\cdot\alpha)\cdot\gamma)$ is $(\overline{f\circ\gamma}\cdot(f\circ\alpha))\cdot(f\circ\gamma)$.
:::

:::{prf:theorem} Homotopy invariance of the fundamental group
:label: thm-fundamental-group-homotopy

Let $X$ and $Y$ be topological spaces and $x\in X$.

1. Let $h$ be a homotopy from $f\colon X\to Y$ to $g\colon X\to Y$, and let $\gamma$ be the path $t\mapsto h(x,t)$ from $f(x)$ to $g(x)$. Then
   $$
   g_*=\gamma_\#\circ f_*\colon\pi_1(X,x)\to\pi_1(Y,g(x)).
   $$
   So $f_*$ is injective, surjective, or trivial if and only if $g_*$ has the same property. If $f$ and $g$ are homotopic relative to $\{x\}$, then $f_*=g_*$.
1. If $f\colon X\to Y$ is a homotopy equivalence, $f_*\colon\pi_1(X,x)\to\pi_1(Y,f(x))$ is an isomorphism.

:::

:::{prf:proof}
(1) Let $\alpha$ be a loop at $x$. By {prf:ref}`thm-fundamental-groupoid-functor`(2) the paths $(f\circ\alpha)\cdot\gamma$ and $\gamma\cdot(g\circ\alpha)$ are homotopic. So $g\circ\alpha$ is homotopic to $\overline{\gamma}\cdot((f\circ\alpha)\cdot\gamma)$ ({prf:ref}`prop-path-homotopy-laws` and {prf:ref}`prop-path-homotopy-operations`(2)), whose class is $\gamma_\#(f_*([\alpha]))$. Since $\gamma_\#$ is an isomorphism, the second assertion follows. If the homotopy is relative to $\{x\}$, the path $\gamma$ is constant, and $\gamma_\#$ is the identity map.

(2) The homomorphism $f_*$ is bijective by {prf:ref}`thm-fundamental-groupoid-functor`(3).
:::

:::{prf:proposition} Fundamental group of a product
:label: prop-fundamental-group-products

Let $(X_i)_{i\in I}$ be topological spaces, $X=\prod_{i\in I}X_i$, and $x=(x_i)_{i\in I}\in X$. The homomorphisms induced by the projections $\mathrm{pr}_i\colon X\to X_i$ give an isomorphism
$$
\pi_1(X,x)\to\prod_{i\in I}\pi_1(X_i,x_i),\qquad[\alpha]\mapsto([\mathrm{pr}_i\circ\alpha])_{i\in I}.
$$
:::

:::{prf:proof}
The map is a homomorphism, and it is the bijection that the isomorphism of {prf:ref}`prop-fundamental-groupoid-products` gives on the morphisms from $x$ to $x$.
:::

## Simply connected spaces

:::{prf:theorem} Characterisations of simply connected spaces
:label: thm-simply-connected-characterisations

For a topological space $X$ the following conditions are equivalent.

- (a) $X$ is simply connected.
- (b) $X$ is path-connected, and the group $\pi_1(X,x)$ is trivial for some $x\in X$.
- (c) $X$ is path-connected, and every loop in $X$ is homotopic to a constant path.
- (d) $X$ is path-connected, and any two paths in $X$ with the same end points are homotopic.
- (e) $X$ is not empty, and for all $x,y\in X$ there is exactly one homotopy class of paths from $x$ to $y$.
- (f) The fundamental groupoid $\Pi(X)$ is equivalent to the category with one object and one morphism.

:::

:::{prf:proof}
(a) implies (b), since path-connected spaces are not empty. (b) implies (c), because the groups $\pi_1(X,y)$ with $y\in X$ are isomorphic to each other ({prf:ref}`prop-change-of-base-point`(2)).

(c) implies (d). Let $\gamma$ and $\delta$ be paths from $x$ to $y$. The loop $\gamma\cdot\overline{\delta}$ is homotopic to $c_x$. So $\gamma$, which is homotopic to $(\gamma\cdot\overline{\delta})\cdot\delta$, is homotopic to $c_x\cdot\delta$ and to $\delta$ ({prf:ref}`prop-path-homotopy-operations`(2) and {prf:ref}`prop-path-homotopy-laws`).

(d) implies (e) by the definition of a path-connected space.

(e) implies (f). The functor from $\Pi(X)$ to the category with one object and one morphism is bijective on the set of the morphisms between any two objects, and it is essentially surjective because $X$ is not empty. So it is part of an equivalence ({prf:ref}`thm-equivalence-criterion`). Its quasi-inverses are the functors that send the object to a point $x$.

(f) implies (a). Equivalences are fully faithful ({prf:ref}`thm-equivalence-criterion`). So for all $x,y\in X$ there is exactly one morphism from $x$ to $y$ in $\Pi(X)$. Hence any two points of $X$ are joined by a path, and $\pi_1(X,x)$ has only one element. A category that is equivalent to a category with an object has an object, so $X$ is not empty.
:::

:::{prf:proposition} Permanence of simple connectedness
:label: prop-simply-connected-permanence

Let $X$ and $Y$ be topological spaces.

1. If $X$ and $Y$ have the same homotopy type, in particular if they are homeomorphic, then $X$ is simply connected if and only if $Y$ is simply connected.
1. Contractible spaces are simply connected.
1. A product of nonempty topological spaces is simply connected if and only if every factor is simply connected.
1. If $X$ is simply connected and there are continuous maps $s\colon Y\to X$ and $r\colon X\to Y$ with $r\circ s=\mathrm{id}_Y$, then $Y$ is simply connected. In particular retracts of simply connected spaces are simply connected.

:::

:::{prf:proof}
(1) This follows from {prf:ref}`prop-homotopy-equivalences`(5) and {prf:ref}`thm-fundamental-group-homotopy`(2).

(2) A one-point space is simply connected. So the assertion follows from (1) and {prf:ref}`thm-contractible-characterisations`(b).

(3) A product of nonempty spaces is path-connected if and only if every factor is path-connected ({prf:ref}`prop-path-connected-spaces`(4)), and its fundamental groups are the products of those of the factors ({prf:ref}`prop-fundamental-group-products`).

(4) The space $Y=r(X)$ is path-connected ({prf:ref}`prop-path-connected-spaces`(2)). For $y\in Y$ the identity map of $\pi_1(Y,y)$ is the composite of $s_*\colon\pi_1(Y,y)\to\pi_1(X,s(y))$ and $r_*\colon\pi_1(X,s(y))\to\pi_1(Y,y)$. So $\pi_1(Y,y)$ is trivial.
:::

:::{prf:example} Euclidean space without a point
:label: ex-punctured-euclidean-space

Let $n\ge1$. The inclusion $i\colon S^{n-1}\to\mathbb{R}^n\setminus\{0\}$ is a homotopy equivalence with homotopy inverse $r(x)=x/\|x\|$. Indeed $r\circ i$ is the identity map, and for $x\ne0$ the segment from $x$ to $x/\|x\|$ does not contain $0$, so $(x,t)\mapsto(1-t)x+tx/\|x\|$ is a homotopy from the identity map to $i\circ r$ in $\mathbb{R}^n\setminus\{0\}$. For $n\ge3$ the sphere $S^{n-1}$ is simply connected ({prf:ref}`thm-spheres-connected`), so $\mathbb{R}^n\setminus\{0\}$ is simply connected ({prf:ref}`prop-simply-connected-permanence`(1)). The space $\mathbb{R}^n$ is contractible for every $n$ ({prf:ref}`thm-star-convex-contractible`(4)), and so it is simply connected.
:::

:::{prf:definition} Simply connected set
:label: def-simply-connected-set

A subset of a topological space is *simply connected* if it is a simply connected space for the subspace topology.
:::

:::{prf:proposition} Simply connected sets
:label: prop-simply-connected-sets

Let $X$ be a topological space and $S\subseteq X$.

1. The set $S$ is simply connected if and only if it is path-connected and for every $x\in S$ and every loop $\alpha$ at $x$ with $\alpha([0,1])\subseteq S$ there is a homotopy $h\colon[0,1]\times[0,1]\to X$ relative to $\{0,1\}$ from $\alpha$ to the constant path $c_x$ whose values lie in $S$.
1. Let $f\colon X\to Y$ be an embedding in a topological space $Y$. The set $f(S)$ is simply connected if and only if $S$ is simply connected. In particular, if $f\colon X\to Y$ is a homeomorphism and $T\subseteq Y$, then $f^{-1}(T)$ is simply connected if and only if $T$ is simply connected.
1. Let $E$ be a topological vector space, $S\subseteq E$, $a\in E$, and $c\ne0$ a scalar. The set $a+cS$ is simply connected if and only if $S$ is simply connected. Let $G$ be a topological group, $S\subseteq G$, and $g\in G$. The set $gS$ is simply connected if and only if $S$ is simply connected.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-subspace-maps`(1) the paths in the space $S$ are the paths in $X$ whose values lie in $S$, and the same holds for homotopies. So the assertion is the equivalence of (a) and (c) in {prf:ref}`thm-simply-connected-characterisations`. A loop at $x$ that is homotopic to a constant path is homotopic to $c_x$, because homotopic paths have the same end points.

(2) The map $S\to f(S)$ that agrees with $f$ is a homeomorphism ({prf:ref}`prop-embeddings`), so {prf:ref}`prop-simply-connected-permanence`(1) applies. For the second assertion let $S=f^{-1}(T)$, so that $f(S)=T$.

(3) The map $x\mapsto a+cx$ of $E$ onto $E$ is a homeomorphism, because addition and scalar multiplication are continuous, and so is the map $x\mapsto gx$ of $G$ onto $G$ ({prf:ref}`prop-translations`). So (2) applies.
:::

% history

Poincaré introduced the fundamental group of a manifold in 1895. He first considers functions on
the manifold that are continued along paths, and the group $g$ of the substitutions that the
closed paths from a fixed point induce on the values of these functions. Then he forms the group
$G$ of the closed paths up to equivalence, in which the path that passes first through $C$ and
then through $C'$ corresponds to the product. He calls $G$ the fundamental group, and notes that
$g$ is a homomorphic image of $G$ (§12 of {cite}`Poincare1895`).

In his notes of 1935 and 1936 Hurewicz calls the fundamental group the path group (Wegegruppe). He
defines it in spaces of maps, where it depends only on the component of the map that is chosen as
base point, and obtains from it the higher homotopy groups (Sections 1 and 2 of
{cite}`Hurewicz1935`). For compact spaces he states that spaces of the same homotopy type have
isomorphic homotopy groups (Section 7 of {cite}`Hurewicz1936`).

The text follows Section 1.1 of Hatcher's book {cite:p}`Hatcher2002` and Section 2.5 of tom
Dieck's {cite:p}`tomDieck2008`. The proof of the homotopy invariance with the boundary of a square
is in the books of Spanier (Chapter 1, Section 8 of {cite}`Spanier1966`) and tom Dieck. That the
change of the base point does not depend on the path if and only if the group is abelian is stated
for groupoids in Brown's book (Section 6.3, no. 6.3.2 of {cite}`Brown2006`). Brown calls a space
simply connected if any two paths with the same end points are homotopic, also if the space is not
path-connected.

% formalisation-note

The statements are formalised in Mathlib, in the files `AlgebraicTopology/FundamentalGroupoid/FundamentalGroup.lean`, by Mark Lavrentyev, and `AlgebraicTopology/FundamentalGroupoid/SimplyConnected.lean`, by Praneeth Kolichala. In Mathlib the fundamental group is the isotropy group of the fundamental groupoid, so its product is that of the opposite group. A space is defined to be simply connected by condition (f) of {prf:ref}`thm-simply-connected-characterisations`. The files do not contain {prf:ref}`prop-change-of-base-point`(3) and (4), {prf:ref}`thm-fundamental-group-homotopy`, {prf:ref}`prop-fundamental-group-products`, {prf:ref}`prop-simply-connected-permanence`(3) and (4), or {prf:ref}`ex-punctured-euclidean-space`. The files do not contain {prf:ref}`prop-change-of-base-point`(3) and (4), {prf:ref}`thm-fundamental-group-homotopy`, {prf:ref}`prop-fundamental-group-products`, {prf:ref}`prop-simply-connected-permanence`(3) and (4), or {prf:ref}`ex-punctured-euclidean-space`.
