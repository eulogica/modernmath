(sec-algebraic-varieties)=
# Algebraic varieties

An algebraic variety is a space with functions that is covered by finitely many affine varieties and whose diagonal is closed. The second condition
replaces the Hausdorff property. For example, two copies of the affine line can be glued along the complement of the origin in two ways. If the point $t$ of
the first line is identified with the point $1/t$ of the second one, the result is the projective line, which is a variety. If $t$ is identified with $t$,
the result is an affine line with two origins, which is covered by two affine lines but is not a variety. Affine, projective, and quasi-projective
varieties are varieties in this sense.

This page contains prevarieties ({prf:ref}`def-prevariety`) and their first properties ({prf:ref}`prop-properties-of-prevarieties`); the
gluing of spaces with functions ({prf:ref}`prop-gluing-spaces-with-functions`); products ({prf:ref}`thm-products-of-prevarieties`); varieties
({prf:ref}`def-algebraic-variety`), criteria for them ({prf:ref}`thm-criteria-for-varieties`), and their properties
({prf:ref}`prop-permanence-of-varieties`), with examples ({prf:ref}`ex-prevarieties`); algebraic groups ({prf:ref}`def-algebraic-group`), their
identity components ({prf:ref}`thm-identity-component-of-an-algebraic-group`), and examples ({prf:ref}`ex-algebraic-groups`); vector bundles
({prf:ref}`def-algebraic-vector-bundle`), their transition functions
({prf:ref}`prop-transition-functions-of-algebraic-vector-bundles`), and the line bundles $\mathcal{O}(m)$ on projective spaces
({prf:ref}`thm-line-bundles-on-projective-space`).

**Conventions.** On this page $k$ is an algebraically closed field. Spaces with functions, their morphisms, the functions that are induced on a
subset, and affine varieties are those of [](#sec-affine-varieties), and quasi-projective varieties are those of
[](#sec-projective-varieties). Every subset of a space with functions carries the subspace topology and the induced functions. We write
$k[U]=\mathcal{O}(U)$ for the algebra of the regular functions on an affine open subset $U$. Varieties are not assumed to be irreducible or connected.

(sec-prevarieties-and-gluing)=
## Prevarieties and gluing

:::{prf:definition} Prevariety
:label: def-prevariety

A *prevariety* over $k$ is a space with functions $X$ that is the union of finitely many affine open subsets. A *subvariety* of a prevariety $X$ is a
locally closed subset of $X$ with the induced functions. We speak of *open* and *closed* subvarieties if the subset is open or closed.
:::

:::{prf:proposition} First properties of prevarieties
:label: prop-properties-of-prevarieties

Let $X$ be a prevariety.

1. $X$ is a Noetherian space with finitely many irreducible components, and its affine open subsets form a base of its topology.
1. Every subvariety of $X$ is a prevariety.
1. Let $X$ be irreducible. For every nonempty open subset $U$ of $X$ the restriction of functions gives an isomorphism $k(X)\cong k(U)$. If $U$ is affine, then $k(X)$ is the
   field of fractions of $k[U]$.

:::

:::{prf:proof}
Let $X=X_1\cup\dots\cup X_r$ with affine open subsets $X_i$.

(1) The subspaces $X_i$ are Noetherian by {prf:ref}`prop-closed-subsets-and-ideals`(4). So $X$ is Noetherian by
{prf:ref}`prop-noetherian-permanence`(4), and it has finitely many irreducible components by {prf:ref}`thm-noetherian-decomposition`(3). The affine
open subsets of $X_i$ form a base of the topology of $X_i$ by {prf:ref}`prop-subvarieties-of-affine-varieties`(3).

(2) Let $Z$ be locally closed in $X$. Then $Z\cap X_i$ is an open subset of a closed subset of $X_i$, which is an affine variety by
{prf:ref}`prop-subvarieties-of-affine-varieties`(1). So $Z\cap X_i$ is a union of affine open subsets. As $Z$ is a Noetherian space, it is compact
({prf:ref}`thm-noetherian-criteria`), and finitely many of these subsets cover it.

(3) Every nonempty open subset $V$ of $X$ meets $U$. So every class in $k(X)$ contains a pair $(V,f)$ with $V\subseteq U$, and two such pairs are in the
same class for $X$ if and only if they are in the same class for $U$. The space $U$ is irreducible by {prf:ref}`prop-irreducible-closure`(2). The last statement is
{prf:ref}`prop-local-rings-of-affine-varieties`(2).
:::

Prevarieties are often constructed from affine pieces.

:::{prf:proposition} Gluing of spaces with functions
:label: prop-gluing-spaces-with-functions

1. Let $X$ be a set that is the union of subsets $X_i$ for $i\in I$, and let every $X_i$ be a space with functions. Suppose that for all $i,j\in I$ the set
   $X_i\cap X_j$ is open in $X_i$ and in $X_j$, and that $X_i$ and $X_j$ induce the same topology and the same functions on it. Then there is exactly one
   structure of a space with functions on $X$ for which every $X_i$ is an open subset of $X$ and has the induced topology and the induced functions.
1. If in (1) the set $I$ is finite and all $X_i$ are prevarieties, then $X$ is a prevariety.
1. Let $(X_i)_{i\in I}$, $(X_{ij})$, $(h_{ij})$ be gluing data, where the $X_i$ are spaces with functions and the maps $h_{ij}\colon X_{ij}\to X_{ji}$ are
   morphisms. The space $X$ that is obtained by gluing, with the maps $\varphi_i\colon X_i\to X$ of {prf:ref}`thm-gluing`, has exactly one structure of a space with
   functions for which every $\varphi_i$ is an isomorphism from $X_i$ to an open subset of $X$.

:::

:::{prf:proof}
(1) Suppose that $X$ has such a structure. A subset $W$ of $X$ is open if and only if $W\cap X_i$ is open in $X_i$ for all $i$, and by the conditions (i) and
(ii) of {prf:ref}`def-space-with-functions` a function $f$ on an open set $W$ is regular if and only if its restrictions to the sets $W\cap X_i$ are regular
on $X_i$. So there is at most one structure. We use these two rules as definitions. The open sets form a topology on $X$. The set $X_j$ is open, because
$X_j\cap X_i$ is open in $X_i$ for all $i$. If $W$ is open in $X_j$, then $W\cap X_i$ is open in $X_i\cap X_j$, hence in $X_i$, and so $W$ is open in $X$. So
$X$ induces on $X_j$ the given topology. The regular functions satisfy (i), (ii), and (iii), since the functions on every $X_i$ do. If $f$ is regular on
an open set $W\subseteq X_j$ for the structure of $X_j$, then its restriction to $W\cap X_i\subseteq X_i\cap X_j$ is regular for the structure of $X_i$, for all
$i$. So $X$ induces on $X_j$ the given functions.

(2) This follows from the definition.

(3) The condition (ii) of {prf:ref}`def-gluing-data` for $k=i$ shows that $h_{ji}$ is the inverse map of $h_{ij}$. So $h_{ij}$ is an isomorphism. By
{prf:ref}`thm-gluing` the maps $\varphi_i$ are homeomorphisms onto open subsets $X_i'$ of $X$, with $X_i'\cap X_j'=\varphi_i(X_{ij})$ and
$\varphi_jh_{ij}=\varphi_i$ on $X_{ij}$. We transport the structure of $X_i$ to $X_i'$ by $\varphi_i$. The structures of $X_i'$ and $X_j'$ induce the same structure on
$X_i'\cap X_j'$, because $h_{ij}$ is an isomorphism. So the statement follows from (1), and the topology of (1) is that of $X$ by
{prf:ref}`thm-gluing`(1).
:::

:::{prf:theorem} Products of prevarieties
:label: thm-products-of-prevarieties

Let $X$ and $Y$ be prevarieties.

1. There is exactly one structure of a space with functions on the set $X\times Y$ with the following property: for every space with functions $T$, a
   map $(\varphi,\psi)\colon T\to X\times Y$ is a morphism if and only if $\varphi\colon T\to X$ and $\psi\colon T\to Y$ are morphisms. With this structure
   $X\times Y$ is a prevariety. It is called the *product* of $X$ and $Y$. If $X$ and $Y$ are affine, then so is $X\times Y$.
1. Let $X'\subseteq X$ and $Y'\subseteq Y$ be subvarieties. Then $X'\times Y'$ is a subvariety of $X\times Y$, and its structure is that of the product
   of $X'$ and $Y'$. If $X'$ and $Y'$ are open, or closed, then so is $X'\times Y'$.
1. The projections from $X\times Y$ to $X$ and to $Y$ are open morphisms. If $X$ and $Y$ are irreducible, then so is $X\times Y$.
1. For $x\in X$ the map $y\mapsto(x,y)$ is an isomorphism from $Y$ to the closed subvariety $\{x\}\times Y$ of $X\times Y$.

:::

:::{prf:proof}
We say that a structure of a space with functions on a set $A\times B$, for spaces with functions $A$ and $B$, is a *product structure* if it has the
property in (1). There is at most one product structure. Indeed, if $P$ and $P'$ are the set $A\times B$ with two product structures, then the identity map $P\to P$ is a
morphism, so the projections from $P$ to $A$ and $B$ are morphisms, and hence the identity map $P\to P'$ is a morphism. By symmetry it is an isomorphism.

If $A\times B$ has a product structure and $A'\subseteq A$ and $B'\subseteq B$ are arbitrary subsets, then the structure that $A\times B$ induces on
$A'\times B'$ is a product structure. Indeed, by {prf:ref}`prop-induced-functions`(2) a map $(\varphi,\psi)\colon T\to A'\times B'$ is a morphism if and only
if it is a morphism to $A\times B$, that is, if and only if $\varphi$ and $\psi$ are morphisms to $A$ and $B$, or equivalently to $A'$ and $B'$.

(1) Let $X=\bigcup_iX_i$ and $Y=\bigcup_jY_j$ be finite covers by affine open subsets. By {prf:ref}`thm-products-of-affine-varieties`(1) every $X_i\times Y_j$
has a product structure, with which it is an affine variety. The set $(X_i\times Y_j)\cap(X_{i'}\times Y_{j'})=(X_i\cap X_{i'})\times(Y_j\cap Y_{j'})$ is open
in $X_i\times Y_j$ and in $X_{i'}\times Y_{j'}$, because the projections of these affine varieties are continuous. Both induce on it a product structure, and so
they induce the same structure. By {prf:ref}`prop-gluing-spaces-with-functions` there is a structure of a prevariety on $X\times Y$ for which the
$X_i\times Y_j$ are open subsets with their product structures. The projections of $X\times Y$ are morphisms, since their restrictions to the sets
$X_i\times Y_j$ are. So, if $(\varphi,\psi)\colon T\to X\times Y$ is a morphism, then so are $\varphi$ and $\psi$. Conversely let $\varphi$ and $\psi$ be
morphisms. The open sets $\varphi^{-1}(X_i)\cap\psi^{-1}(Y_j)$ cover $T$, and $(\varphi,\psi)$ restricts to a morphism from each of them to $X_i\times Y_j$. By
{prf:ref}`prop-induced-functions`(3) $(\varphi,\psi)$ is a morphism.

(2) The set $X'\times Y'$ is the intersection of the preimages of $X'$ and $Y'$ under the projections, so it is locally closed, and it is open or closed if both
subsets are. The induced structure is a product structure, as shown above.

(3) By {prf:ref}`thm-products-of-affine-varieties`(3) the restrictions of the projections to the open sets $X_i\times Y_j$ are open maps. By (4) the fibres of the
projection to $X$ are isomorphic to $Y$. So the second statement follows from {prf:ref}`prop-irreducible-images`(3).

(4) The points of $X$ are closed, because the points of the affine varieties $X_i$ are closed. So $\{x\}\times Y$ is closed. The map $y\mapsto(x,y)$ is a morphism by (1), and the
projection to $Y$ is the inverse morphism.
:::

In general the topology of $X\times Y$ has more open sets than the product topology. For example, the diagonal of $\mathbb{A}^1\times\mathbb{A}^1=\mathbb{A}^2$ is
closed, but it is not closed in the product topology ({prf:ref}`ex-affine-varieties`(5)). By induction there are products of finitely many
prevarieties, with the corresponding property.

(sec-separated-prevarieties)=
## Varieties

A topological space $X$ is a Hausdorff space if and only if the diagonal is closed in $X\times X$ with the product topology. An infinite irreducible space is
never a Hausdorff space, but for prevarieties the same condition with the topology of the product prevariety is useful.

:::{prf:definition} Algebraic variety
:label: def-algebraic-variety

An *algebraic variety* over $k$, or *variety*, is a prevariety $X$ for which the *diagonal* $\Delta_X=\{(x,x):x\in X\}$ is a closed subset of the
product $X\times X$.
:::

Prevarieties with this property are also called *separated*.

:::{prf:theorem} Criteria for varieties
:label: thm-criteria-for-varieties

Let $X$ be a prevariety, and let $X=X_1\cup\dots\cup X_r$ be a cover by affine open subsets. The following are equivalent:

- (a) $X$ is a variety;
- (b) for every space with functions $T$ and all morphisms $\varphi,\psi\colon T\to X$ the set $\{t\in T:\varphi(t)=\psi(t)\}$ is closed in $T$;
- (c) for all $i$ and $j$ the open subset $X_i\cap X_j$ is affine, and the algebra $k[X_i\cap X_j]$ is generated by the restrictions of the elements of
  $k[X_i]$ and of $k[X_j]$.

These conditions hold if any two points of $X$ are contained in a common affine open subset.
:::

:::{prf:proof}
(a)$\Rightarrow$(b): The set is the preimage of $\Delta_X$ under the morphism $(\varphi,\psi)\colon T\to X\times X$.

(b)$\Rightarrow$(a): $\Delta_X$ is the set on which the two projections $X\times X\to X$ agree.

(a)$\Leftrightarrow$(c): The sets $X_i\times X_j$ form an open cover of $X\times X$. So $\Delta_X$ is closed if and only if $\Delta_X\cap(X_i\times X_j)$ is
closed in $X_i\times X_j$ for all $i,j$. This set is the image of the morphism $\delta\colon X_i\cap X_j\to X_i\times X_j$, $x\mapsto(x,x)$, and $\delta$ is an
isomorphism from $X_i\cap X_j$ to its image, since a projection gives the inverse morphism. By {prf:ref}`thm-products-of-affine-varieties`(2)
$k[X_i\times X_j]$ is generated by the functions $(x,y)\mapsto f(x)$ with $f\in k[X_i]$ and $(x,y)\mapsto g(y)$ with $g\in k[X_j]$. So the image of
$\delta^*\colon k[X_i\times X_j]\to\mathcal{O}_X(X_i\cap X_j)$ is the subalgebra that is generated by the restrictions of the elements of $k[X_i]$ and $k[X_j]$.

If the image of $\delta$ is closed, then it is an affine variety, and so is $X_i\cap X_j$. Then $\delta$ is a closed embedding, and $\delta^*$ is surjective by
{prf:ref}`prop-dominant-morphisms-and-closed-embeddings`(3). Conversely, if $X_i\cap X_j$ is affine and $\delta^*$ is surjective, then the image of
$\delta$ is closed by the same proposition.

Now suppose that any two points are contained in a common affine open subset. Let $(x,y)$ be a point of $X\times X$ with $x\neq y$, and let $U$ be an affine open subset with
$x,y\in U$. The prevariety $U$ satisfies (c) for the cover by the one set $U$. So $\Delta_U=\Delta_X\cap(U\times U)$ is closed in $U\times U$, and
$(U\times U)\setminus\Delta_U$ is an open neighbourhood of $(x,y)$ in $X\times X$ that does not meet $\Delta_X$.
:::

:::{prf:proposition} Properties of varieties
:label: prop-permanence-of-varieties

1. Affine varieties and quasi-projective varieties are varieties.
1. Subvarieties of varieties are varieties. The product of two varieties is a variety.
1. Let $X$ be a variety, $T$ a prevariety, and $\varphi\colon T\to X$ a morphism. The *graph* $\Gamma_\varphi=\{(t,\varphi(t)):t\in T\}$ is closed in $T\times X$, and
   $t\mapsto(t,\varphi(t))$ is an isomorphism from $T$ to the closed subvariety $\Gamma_\varphi$.
1. Two morphisms from a space with functions $T$ to a variety that agree on a dense subset of $T$ are equal.
1. If $U$ and $V$ are affine open subsets of a variety, then $U\cap V$ is affine, and the algebra $k[U\cap V]$ is generated by the restrictions of the elements of
   $k[U]$ and $k[V]$.

:::

:::{prf:proof}
(1) An affine variety satisfies the condition (c) of {prf:ref}`thm-criteria-for-varieties` for the cover by one set. A quasi-projective variety is a Noetherian space
by {prf:ref}`cor-projective-nullstellensatz-correspondence`(3), hence compact, and it has a base of affine open subsets by
{prf:ref}`prop-affine-charts`(3). So it is a prevariety. Any two of its points are contained in an affine open subset
({prf:ref}`prop-affine-open-subsets-of-quasi-projective-varieties`).

(2) Let $Z$ be a subvariety of a variety $X$. By {prf:ref}`thm-products-of-prevarieties`(2) $Z\times Z$ has the topology that is induced by $X\times X$, and
$\Delta_Z=\Delta_X\cap(Z\times Z)$. Let $X$ and $Y$ be varieties. The set on which two morphisms $T\to X\times Y$ agree is the intersection of the sets on which their
components agree. So it is closed, and $X\times Y$ is a variety by {prf:ref}`thm-criteria-for-varieties`(b).

(3) The graph is the set of the points $(t,x)$ of $T\times X$ with $\varphi(t)=x$, on which two morphisms $T\times X\to X$ agree. The map
$t\mapsto(t,\varphi(t))$ is a morphism, and the projection to $T$ gives the inverse morphism.

(4) The set on which they agree is closed and dense.

(5) A finite cover by affine open subsets exists that contains $U$ and $V$. So this is the condition (c).
:::

:::{prf:example} Gluing two affine lines or planes
:label: ex-prevarieties

Let $X_1$ and $X_2$ be two copies of $\mathbb{A}^1$, and let $X_{12}\subseteq X_1$ and $X_{21}\subseteq X_2$ be the complements of the origin.

1. Gluing with $h_{12}\colon X_{12}\to X_{21}$, $t\mapsto1/t$, gives the projective line $\mathbb{P}^1$.
1. Gluing with $h_{12}\colon X_{12}\to X_{21}$, $t\mapsto t$, gives the affine line with two origins. It is an irreducible prevariety, but it is not a variety. Its regular
   functions are the polynomials.
1. If two copies of $\mathbb{A}^2$ are glued along the complements of the origin by the identity map, then the result is a prevariety with two affine open subsets
   whose intersection is not affine.

:::

:::{prf:proof}
(1) The isomorphisms $t\mapsto[1,t]$ from $X_1$ to $U_0$ and $t\mapsto[t,1]$ from $X_2$ to $U_1$ of {prf:ref}`prop-affine-charts` are compatible with
$h_{12}$, because $[1,t]=[1/t,1]$ for $t\neq0$. So they define a bijective map from the glued space to $\mathbb{P}^1$, and it is an isomorphism by
{prf:ref}`prop-induced-functions`(4).

(2) Let $X$ be the glued space. It is a prevariety by {prf:ref}`prop-gluing-spaces-with-functions`(2), and it is irreducible as the union of two irreducible open subsets with a common point
({prf:ref}`prop-irreducible-open-cover`). The restrictions of the elements of $k[X_1]$ and $k[X_2]$ to $X_1\cap X_2$ are the polynomials in $t$. They do
not generate $k[X_1\cap X_2]=k[T,T^{-1}]$. So $X$ is not a variety, by {prf:ref}`thm-criteria-for-varieties`. A regular function on $X$ is given by two polynomials
that agree on $\mathbb{A}^1\setminus\{0\}$, and so they are equal.

(3) The intersection is isomorphic to $\mathbb{A}^2\setminus\{0\}$, which is not affine by {prf:ref}`ex-affine-varieties`(3).
:::

In (2) the inclusions of $X_1$ and $X_2$ are two morphisms $\mathbb{A}^1\to X$ that agree on $\mathbb{A}^1\setminus\{0\}$ and are different. By
{prf:ref}`prop-permanence-of-varieties`(4) this does not happen for a variety.

(sec-algebraic-groups-as-varieties)=
## Algebraic groups

:::{prf:definition} Algebraic group
:label: def-algebraic-group

An *algebraic group* over $k$ is a variety $G$ with a group structure such that the multiplication $G\times G\to G$, $(g,h)\mapsto gh$, and the inversion
$G\to G$, $g\mapsto g^{-1}$, are morphisms of varieties. A *homomorphism* of algebraic groups is a homomorphism of groups that is a morphism of varieties.
:::

For $g\in G$ the translations $h\mapsto gh$ and $h\mapsto hg$ are isomorphisms of varieties, with the inverse maps given by $g^{-1}$. A closed subgroup of an algebraic group
is an algebraic group with the induced functions, by {prf:ref}`thm-products-of-prevarieties`(2) and {prf:ref}`prop-permanence-of-varieties`(2).

:::{prf:theorem} Identity component
:label: thm-identity-component-of-an-algebraic-group

Let $G$ be an algebraic group with the neutral element $e$. Exactly one irreducible component $G^\circ$ of $G$ contains $e$. It is a closed normal subgroup of
finite index. Its cosets are the irreducible components of $G$, and they are also the connected components of $G$. In particular $G$ is connected if and only if it
is irreducible.
:::

:::{prf:proof}
Let $X_1,\dots,X_m$ be the irreducible components of $G$ that contain $e$. The product $X_1\times\dots\times X_m$ is irreducible by
{prf:ref}`thm-products-of-prevarieties`(3), and so is its image $X_1X_2\cdots X_m$ under the multiplication. Hence this image is contained in an irreducible
component $Y$ of $G$. As $e$ is in every $X_i$, the image contains every $X_i$, and so $X_i\subseteq Y$, that is, $X_i=Y$. Therefore $m=1$. Put $G^\circ=X_1$.

A homeomorphism of $G$ permutes the irreducible components. For $g\in G^\circ$ the set $g^{-1}G^\circ$ is an irreducible component that contains $e$, so
$g^{-1}G^\circ=G^\circ$. This shows that $G^\circ$ is a subgroup. For $g\in G$ the set $gG^\circ g^{-1}$ is an irreducible component that contains $e$, so it is
$G^\circ$, and $G^\circ$ is normal. If $Z$ is an irreducible component and $g\in Z$, then $g^{-1}Z$ is an irreducible component that contains $e$, and so
$Z=gG^\circ$. Conversely all cosets are irreducible components. By {prf:ref}`prop-properties-of-prevarieties`(1) there are only finitely many of them.
They are closed and disjoint, so they are also open. An irreducible set is connected. Hence the cosets are the connected components.
:::

:::{prf:example} Algebraic groups
:label: ex-algebraic-groups

1. The *additive group* $\mathbb{G}_a$ is $\mathbb{A}^1$ with the addition, and the *multiplicative group* $\mathbb{G}_m$ is $\mathbb{A}^1\setminus\{0\}$ with
   the multiplication. The homomorphisms $\mathbb{G}_m\to\mathbb{G}_m$ are the maps $t\mapsto t^m$ with $m\in\mathbb{Z}$.
1. Let $n\geq1$. The group $\operatorname{GL}_n(k)$ ({prf:ref}`def-general-and-special-linear-group`) is the affine open subset of $\mathbb{A}^{n^2}$ where the determinant is not $0$, and it is a connected algebraic group. Its regular functions are
   the polynomials in the entries and in $\det^{-1}$. The subgroup $\operatorname{SL}_n(k)$, the group of the upper triangular matrices in $\operatorname{GL}_n(k)$, and the
   group of the invertible diagonal matrices are closed subgroups.
1. Let $n\geq1$ and $\operatorname{char}k\neq2$. The orthogonal group $\operatorname{O}_n(k)=\{g:g^{\mathsf{T}}g=1\}$ is an algebraic group that is not connected.
1. Let $\operatorname{char}k=p>0$. The map $t\mapsto t^p$ is a bijective homomorphism $\mathbb{G}_a\to\mathbb{G}_a$ of algebraic groups that is not an
   isomorphism.

:::

:::{prf:proof}
(1) The maps $(s,t)\mapsto s+t$, $(s,t)\mapsto st$, and $t\mapsto t^{-1}$ are given by regular functions. A morphism from $\mathbb{G}_m$ to $\mathbb{G}_m$ is a unit of the ring
$k[T,T^{-1}]$ of Laurent polynomials, and the units are the elements $cT^m$ with $c\neq0$ and $m\in\mathbb{Z}$. It is a homomorphism if and only if $c=1$.

(2) By {prf:ref}`prop-subvarieties-of-affine-varieties`(2) $\operatorname{GL}_n(k)$ is affine, and its algebra is the localisation of the polynomial ring at
$\det$. The entries of $gh$ are polynomials in the entries of $g$ and $h$, and the entries of $g^{-1}$ are polynomials in the entries of $g$ and $\det(g)^{-1}$, by the formula for the inverse
matrix. As a nonempty open subset of the irreducible space $\mathbb{A}^{n^2}$ the group is irreducible. The subgroups are given by polynomial equations.

(3) It is a closed subgroup of $\operatorname{GL}_n(k)$. The determinant takes the values $1$ and $-1$ on it, both of them on diagonal matrices, and
$1\neq-1$. The sets where it is $1$ and $-1$ are closed.

(4) This is a homomorphism of groups by the rule $(s+t)^p=s^p+t^p$. The rest is {prf:ref}`ex-affine-varieties`(1).
:::

(sec-algebraic-vector-bundles)=
## Vector bundles

The following definition corresponds to that of topological vector bundles ({prf:ref}`def-vector-bundle`), with morphisms in place of continuous maps. We regard $k^r$ as the variety
$\mathbb{A}^r$.

:::{prf:definition} Algebraic vector bundle
:label: def-algebraic-vector-bundle

Let $X$ be a prevariety. A *vector bundle* of rank $r$ over $X$ is a prevariety $E$ with a morphism $p\colon E\to X$ and with a structure of a vector space over $k$ on
every fibre $E_x=p^{-1}(\{x\})$, such that $X$ has a cover by open subsets $U$ with isomorphisms
$$
h\colon p^{-1}(U)\to U\times k^r
$$
for which the first component of $h$ is $p$ and the maps $E_x\to k^r$ for $x\in U$ are linear isomorphisms. The maps $h$ are called *trivialisations*. A
*line bundle* is a vector bundle of rank $1$.

A *homomorphism* of vector bundles $E\to E'$ over $X$ is a morphism that maps $E_x$ to $E'_x$ by a linear map for every $x\in X$. A *section* of $E$ over an open
subset $U$ of $X$ is a morphism $s\colon U\to E$ with $s(x)\in E_x$ for all $x\in U$. The sections over $U$ form a module $\Gamma(U,E)$ over $\mathcal{O}_X(U)$.
:::

An example is $X\times k^r$ with the first projection. The bundles that are isomorphic to it are called *trivial*. The sections of $X\times k^r$ over $U$ are the
maps $x\mapsto(x,f_1(x),\dots,f_r(x))$ with $f_1,\dots,f_r\in\mathcal{O}_X(U)$. With a trivialisation one sees that the sum of two sections and the product
of a section with a regular function are sections.

:::{prf:proposition} Transition functions
:label: prop-transition-functions-of-algebraic-vector-bundles

Let $X$ be a prevariety with a finite cover by open subsets $U_1,\dots,U_m$. We write $U_{ij}=U_i\cap U_j$. A *cocycle* of rank $r$ for this cover is a family of
matrices $g_{ij}\in\operatorname{GL}_r(\mathcal{O}_X(U_{ij}))$ with $g_{ij}g_{jl}=g_{il}$ on $U_i\cap U_j\cap U_l$ for all $i,j,l$.

1. Let $E$ be a vector bundle of rank $r$ over $X$ with trivialisations $h_i\colon p^{-1}(U_i)\to U_i\times k^r$. There is exactly one cocycle $(g_{ij})$ with
   $h_i(h_j^{-1}(x,v))=(x,g_{ij}(x)v)$ for all $i,j$, $x\in U_{ij}$, and $v\in k^r$.
1. Every cocycle of rank $r$ belongs to a vector bundle with trivialisations over $U_1,\dots,U_m$ as in (1).
1. Let $E$ and $E'$ be vector bundles with trivialisations over $U_1,\dots,U_m$ and with the cocycles $(g_{ij})$ and $(g'_{ij})$. They are isomorphic if and only if there are matrices
   $b_i\in\operatorname{GL}_r(\mathcal{O}_X(U_i))$ with $g'_{ij}=b_ig_{ij}b_j^{-1}$ on $U_{ij}$ for all $i,j$.
1. In the situation of (1) the sections of $E$ over $X$ correspond to the families of $s_i\in\mathcal{O}_X(U_i)^r$ with $s_i=g_{ij}s_j$ on $U_{ij}$ for all $i,j$, by the rule
   $h_i(s(x))=(x,s_i(x))$ for $x\in U_i$.
1. If $X$ is a variety, then so is every vector bundle over $X$.

:::

:::{prf:proof}
Let $U$ be an open subset of $X$. The maps $(x,v)\mapsto(x,b(x)v)$ with a matrix $b$ over $\mathcal{O}_X(U)$ are homomorphisms $U\times k^r\to U\times k^r$. Conversely
every homomorphism is of this form, and the columns of $b$ are regular because they are the second components of the morphisms $x\mapsto(x,e_a)$ to
$U\times k^r$ followed by the homomorphism, where $e_a$ are the standard basis vectors. So the homomorphism is an isomorphism if and only if $b\in\operatorname{GL}_r(\mathcal{O}_X(U))$.

(1) This follows from the preceding remark for $U=U_{ij}$, and $h_ih_l^{-1}=(h_ih_j^{-1})(h_jh_l^{-1})$ over $U_i\cap U_j\cap U_l$.

(2) From $g_{ii}g_{ii}=g_{ii}$ we get $g_{ii}=1$. Let $E_i=U_i\times k^r$ and $E_{ij}=U_{ij}\times k^r\subseteq E_i$, and let $h_{ij}\colon E_{ij}\to E_{ji}$ be the
isomorphism $(x,v)\mapsto(x,g_{ji}(x)v)$. For $x\in U_i\cap U_j\cap U_l$ we have $g_{lj}(x)g_{ji}(x)=g_{li}(x)$. So these are gluing data, and
{prf:ref}`prop-gluing-spaces-with-functions` gives a prevariety $E$ with isomorphisms $\varphi_i$ from $E_i$ to open subsets of $E$. The projections $E_i\to U_i$ give a morphism
$p\colon E\to X$ with $p^{-1}(U_i)=\varphi_i(E_i)$. Since the maps $v\mapsto g_{ji}(x)v$ are linear isomorphisms, the maps $\varphi_i$ for the indices $i$ with $x\in U_i$ give the same
structure of a vector space on $E_x$. The maps $h_i=\varphi_i^{-1}$ are trivialisations, and $h_ih_j^{-1}$ is the map $h_{ji}$, which is $(x,v)\mapsto(x,g_{ij}(x)v)$.

(3) Let $f\colon E\to E'$ be an isomorphism. By the remark above, $h'_ifh_i^{-1}$ is given by a matrix $b_i\in\operatorname{GL}_r(\mathcal{O}_X(U_i))$, and over $U_{ij}$ we have
$h'_ih_j'^{-1}=(h'_ifh_i^{-1})(h_ih_j^{-1})(h'_jfh_j^{-1})^{-1}$. This is the stated equation. Conversely, if matrices $b_i$ satisfy the equations, let $f_i\colon p^{-1}(U_i)\to E'$ be the
morphism $h_i'^{-1}b_ih_i$, where $b_i$ denotes also the corresponding isomorphism of $U_i\times k^r$. Over $U_{ij}$ we have
$h'_ih_j'^{-1}b_j=g'_{ij}b_j=b_ig_{ij}=b_ih_ih_j^{-1}$, that is, $f_j=f_i$. So the $f_i$ define a homomorphism $f$, and the matrices $b_i^{-1}$ define the inverse homomorphism.

(4) A map $s\colon X\to E$ with $s(x)\in E_x$ is given by the maps $s_i\colon U_i\to k^r$ with the stated rule. It is a morphism if and only if all $s_i$ are, and the maps $s_i$
come from one map $s$ if and only if $s_i=g_{ij}s_j$ on $U_{ij}$.

(5) Let $\varphi,\psi\colon T\to E$ be morphisms from a space with functions. The set $T'=\{t:p(\varphi(t))=p(\psi(t))\}$ is closed in $T$, since $X$ is a variety. The open
subsets $T_i=\{t\in T':p(\varphi(t))\in U_i\}$ cover $T'$. For $t\in T_i$ we have $\varphi(t)=\psi(t)$ if and only if the second components of $h_i(\varphi(t))$ and $h_i(\psi(t))$ agree, and so
the set of these $t$ is closed in $T_i$. Hence the set on which $\varphi$ and $\psi$ agree is closed in $T'$ and in $T$. By {prf:ref}`thm-criteria-for-varieties` $E$ is
a variety.
:::

As a prevariety is a compact space, every vector bundle has trivialisations over the sets of a finite open cover. For line bundles a cocycle consists of
invertible regular functions $g_{ij}$ on the sets $U_{ij}$.

:::{prf:theorem} Line bundles on projective spaces
:label: thm-line-bundles-on-projective-space

Let $n\geq1$ and $S=k[T_0,\dots,T_n]$, and let $U_i=D_+(T_i)\subseteq\mathbb{P}^n$ for $i=0,\dots,n$. For $m\in\mathbb{Z}$ let $\mathcal{O}(m)$ be the line bundle on $\mathbb{P}^n$ with
the cocycle $g_{ij}=(T_j/T_i)^m$ for the cover $U_0,\dots,U_n$.

1. The vector space $\Gamma(\mathbb{P}^n,\mathcal{O}(m))$ is isomorphic to the space $S_m$ of the homogeneous polynomials of degree $m$. The section that belongs to
   $F\in S_m$ is given by the functions $F/T_i^m$ on $U_i$. So $\Gamma(\mathbb{P}^n,\mathcal{O}(m))$ has dimension $\binom{n+m}{n}$ for $m\geq0$, and it is $0$ for $m<0$.
1. If $m\neq m'$, then $\mathcal{O}(m)$ and $\mathcal{O}(m')$ are not isomorphic.
1. The set $L=\{(x,v)\in\mathbb{P}^n\times k^{n+1}:v\in x\}$, where the points of $\mathbb{P}^n$ are lines in $k^{n+1}$, is a closed subvariety of $\mathbb{P}^n\times k^{n+1}$. With the first projection it is a line
   bundle over $\mathbb{P}^n$ that is isomorphic to $\mathcal{O}(-1)$.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-transition-functions-of-algebraic-vector-bundles`(4) and {prf:ref}`thm-principal-open-subsets-of-projective-varieties` a section is a family of elements
$s_i\in S_{(T_i)}$ with $s_i=(T_j/T_i)^ms_j$, that is, $T_i^ms_i=T_j^ms_j$ in the field of fractions of $S$. So a section corresponds to an element $F$ of this field with
$F\in S_{T_i}$ and $F/T_i^m\in S_{(T_i)}$ for all $i$. The first condition for $i=0$ and $i=1$ means that $F$ is a fraction with a power of $T_0$ as denominator and also one with a power of $T_1$ as
denominator. As $T_0$ and $T_1$ are prime elements of the unique factorisation domain $S$ and are not associated, $F\in S$, and the second condition means that $F$ is
homogeneous of degree $m$. Conversely every $F\in S_m$ gives a section. The number of the monomials of degree $m\geq0$ in $n+1$ variables is $\binom{n+m}{n}$.

(2) Suppose that they are isomorphic. By {prf:ref}`prop-transition-functions-of-algebraic-vector-bundles`(3) there are invertible regular functions $b_i$ on $U_i$ with
$(T_1/T_0)^{m'}=b_0(T_1/T_0)^mb_1^{-1}$ on $U_0\cap U_1$. Since $\mathcal{O}(U_i)$ is isomorphic to a polynomial ring, $b_0$ and $b_1$ are constants. So $(T_1/T_0)^{m'-m}$ is constant, and
$m'=m$.

(3) A pair $([x],v)$ with $x_i\neq0$ is in $L$ if and only if $v_j=(x_j/x_i)v_i$ for all $j$. So $L\cap(U_i\times k^{n+1})$ is closed in $U_i\times k^{n+1}$ for all $i$, and $L$ is closed. The map
$(x,v)\mapsto(x,v_i)$ from $L\cap(U_i\times k^{n+1})$ to $U_i\times k$ is a trivialisation, with the inverse map
$$
([x],c)\mapsto\Bigl([x],\frac{cx_0}{x_i},\dots,\frac{cx_n}{x_i}\Bigr).
$$
So $h_i(h_j^{-1}([x],c))=([x],cx_i/x_j)$, and the cocycle is $T_i/T_j=(T_j/T_i)^{-1}$.
:::

By (1) and (2) the bundle $\mathcal{O}(m)$ is trivial only for $m=0$. The bundle $L$ in (3) is called the *tautological line bundle*. The homogeneous polynomials of degree $m$ are not functions on
$\mathbb{P}^n$, but they are the sections of $\mathcal{O}(m)$.

% history

The definition of an algebraic variety on this page, by a finite affine cover and the closed
diagonal, is the one of Serre's paper of 1955 (no. 34, pp. 226–228 of {cite}`Serre1955`). There a
prevariety is called a *variété préalgébrique*, varieties may be reducible, and the axiom on the
diagonal is compared with the condition of separation in the definition of topological,
differentiable, and analytic manifolds. Weil had defined abstract
varieties in 1946 as systems of affine varieties that are connected by birational correspondences
with certain conditions (Chapter VII, §1 of {cite}`Weil1946`). The gluing in
{prf:ref}`prop-gluing-spaces-with-functions`(1) and the construction of products from it are
Proposition 8 and its corollary in Serre's paper (no. 34, p. 227 of {cite}`Serre1955`), and the
statements on graphs and on the intersection of affine open subsets are there too (nos. 35 and 42
of {cite}`Serre1955`).

The presentation of the criteria follows Mumford's lectures (Chapter I, Sections 5 and 6, pp.
25–39 of {cite}`Mumford1999`), where varieties are irreducible. There a prevariety $X$ is called a
variety if the set on which two morphisms to $X$ agree is always closed, and the two ways to glue
two affine lines are Examples Q and R. The condition on the algebras $k[X_i\cap X_j]$ is a problem
in these lectures. In the language of schemes the corresponding results are in the books of
Shafarevich (Chapter 5, Section 4.3 of {cite}`Shafarevich2013Two`) and of Görtz and Wedhorn
(Definition and Proposition 9.7, p. 233, and Proposition 9.15, pp. 235–236 of
{cite}`GortzWedhorn2020`).

The theorem on the identity component is in Section 1.2 of Borel's book on linear algebraic groups
(pp. 46–47 of {cite}`Borel1991`), whose prevarieties and products are in Sections AG.5 and AG.6 of
{cite}`Borel1991`, and the matrix groups are among the examples of Section 1.6, pp. 49–50 of
{cite}`Borel1991`. The additive and the multiplicative groups are also in an exercise of
Hartshorne's book (Exercise I.3.21 of {cite}`Hartshorne1977`).

Serre identified the locally free sheaves on a variety with the vector bundles (no. 41, p. 233 of
{cite}`Serre1955`), and he defined the sheaves $\mathcal{O}(m)$ on projective spaces by the
transition functions $(T_j/T_i)^m$ and computed their sections (no. 54, pp. 246–247 of
{cite}`Serre1955`). The description of vector bundles by transition matrices and the example of
the tautological line bundle are in Shafarevich's book (Chapter 6, Sections 1.2–1.4 of
{cite}`Shafarevich2013Two`).

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti, and nearly all of them are to the corresponding notions for schemes. In Mathlib the gluing of schemes is in
`Mathlib/AlgebraicGeometry/Gluing.lean` and fibre products are in `Mathlib/AlgebraicGeometry/Pullbacks.lean` (both by Andrew Yang), and
separated morphisms are in `Mathlib/AlgebraicGeometry/Morphisms/Separated.lean` (by Christian Merten and Andrew Yang). Affine group schemes are in
`Mathlib/AlgebraicGeometry/Group/Affine.lean` (by Yaël Dillies, Christian Merten, Michał Mrugała, and Andrew Yang).

In Tau Ceti the theory of affine algebraic groups is in the directory `TauCeti/Algebra/AlgebraicGroup`, with the identity component in its subdirectory
`Connected`. The orthogonal group over a topological ring, which is not connected, is in `TauCeti/Topology/Algebra/OrthogonalGroup.lean` (by the Tau Ceti contributors). The twisting sheaves are in `TauCeti/AlgebraicGeometry/ProjectiveSpectrum/TwistingSheaf`, and it is proved in
`TauCeti/AlgebraicGeometry/ProjectiveSpectrum/Picard.lean` that they are all line bundles on a projective space of positive dimension. Geometric vector bundles over a
scheme, and their equivalence with the finite locally free sheaves, are in `TauCeti/AlgebraicGeometry/VectorBundle/Geometric/Basic.lean` (by the Tau Ceti contributors). Prevarieties and
varieties as spaces of points, and the line with two origins as a scheme, were not found in either library.
