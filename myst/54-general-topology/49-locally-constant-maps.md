(sec-locally-constant-maps)=
# Locally constant maps and discrete quotients

A map on a topological space is locally constant if every point has a neighbourhood on which the map is constant
({prf:ref}`def-locally-constant`). Locally constant maps are the continuous maps to discrete spaces
({prf:ref}`prop-locally-constant-criteria`), and they are constant on connected sets ({prf:ref}`prop-locally-constant-connected`). Up to a
bijection of the values, the surjective ones are the canonical maps to the discrete quotients of the space ({prf:ref}`def-discrete-quotient`). The finite discrete
quotients of a compact Hausdorff space that is totally disconnected determine it ({prf:ref}`thm-discrete-quotients-compact`). The last statements treat the
clopen subsets of a product with a compact factor ({prf:ref}`thm-clopen-boxes`) and the spaces with countably many clopen subsets
({prf:ref}`prop-countably-many-clopen-sets`).

Partitions of compact spaces into clopen sets are in [](#sec-zero-dimensional-spaces), with the approximation of continuous maps by locally
constant ones.

:::{prf:definition} Locally constant map
:label: def-locally-constant

A map $f\colon X\to S$ from a topological space $X$ to a set $S$ is *locally constant* if every point of $X$ has a neighbourhood on which $f$ is constant.
:::

:::{prf:proposition} Criteria for locally constant maps
:label: prop-locally-constant-criteria

For a map $f\colon X\to S$ from a topological space $X$ to a set $S$ the following conditions are equivalent.

- (a) $f$ is locally constant.
- (b) The set $f^{-1}(T)$ is open for every $T\subseteq S$.
- (c) The set $f^{-1}(\{s\})$ is open for every $s\in S$.
- (d) $f$ is continuous when $S$ has the discrete topology.

If they are satisfied, $f^{-1}(T)$ is clopen for every $T\subseteq S$, and $f$ is continuous for every topology on $S$.
:::

:::{prf:proof}
If $f$ is locally constant and $f(x)\in T$, then $f^{-1}(T)$ contains a neighbourhood of $x$. So $f^{-1}(T)$ is a neighbourhood of each of its points, and it is open
({prf:ref}`prop-neighbourhoods`). The condition (d) means the same as (b), and clearly (b) implies (c). If (c) is satisfied, $f^{-1}(\{f(x)\})$ is a neighbourhood
of $x$ on which $f$ is constant, for every $x\in X$. The last assertions follow from (b), because $X\setminus f^{-1}(T)=f^{-1}(S\setminus T)$.
:::

:::{prf:proposition} Operations on locally constant maps
:label: prop-locally-constant-maps

Let $X$ and $Y$ be topological spaces, $S$ and $T$ sets, and $f\colon X\to S$ a map.

1. Constant maps are locally constant, and so are all maps on a discrete space.
1. If $f$ is locally constant, $g\circ f$ is locally constant for every map $g\colon S\to T$. If $g\circ f$ is locally constant for some injective map
   $g\colon S\to T$, then $f$ is locally constant.
1. If $f\colon X\to S$ and $h\colon X\to T$ are locally constant, the map $x\mapsto(f(x),h(x))$ from $X$ to $S\times T$ is locally constant.
1. If $f$ is locally constant and $u\colon Y\to X$ is continuous, $f\circ u$ is locally constant.
1. The map that sends $f$ to $f^{-1}(\{0\})$ is a bijection from the set of the locally constant maps $X\to\{0,1\}$ to the set of the clopen subsets of $X$.

:::

:::{prf:proof}
(1), (2), and (3) follow from the definition; if $f$ and $h$ are constant on the neighbourhoods $U$ and $V$ of $x$, the map of (3) is constant on $U\cap V$.

(4) This follows from condition (b) of {prf:ref}`prop-locally-constant-criteria`, because $(f\circ u)^{-1}(T)=u^{-1}(f^{-1}(T))$ for $T\subseteq S$.

(5) A map $f\colon X\to\{0,1\}$ is determined by the set $f^{-1}(\{0\})$, and it is locally constant if and only if this set and its complement are open
({prf:ref}`prop-locally-constant-criteria`).
:::

:::{prf:proposition} Locally constant maps and connected sets
:label: prop-locally-constant-connected

Let $X$ be a topological space, $S$ a set, and $f\colon X\to S$ a map.

1. If $f$ is locally constant, it is constant on every preconnected subset of $X$. So if $X$ is preconnected, $f$ is locally constant if and only if it is
   constant.
1. If $X$ is locally connected, $f$ is locally constant if and only if it is constant on every connected component of $X$.
1. If $X$ is compact and $f$ is locally constant, the set $f(X)$ is finite.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-locally-constant-criteria` $f$ is continuous for the discrete topology on $S$, so it is constant on preconnected sets
({prf:ref}`prop-connected-criteria`).

(2) If $f$ is locally constant, it is constant on the components, which are connected ({prf:ref}`prop-connected-components`). If $X$ is locally connected, the component of
a point is a neighbourhood of the point ({prf:ref}`prop-locally-connected-components`), and this gives the converse.

(3) The set $f(X)$ is a compact subset of the discrete space $S$ ({prf:ref}`prop-compact-sets`). Its subsets with one point form an open cover, so it is finite.
:::

:::{prf:definition} Discrete quotient
:label: def-discrete-quotient

A *discrete quotient* of a topological space $X$ is an equivalence relation $E$ on $X$ whose classes are open subsets of $X$. We write $X/E$ for the quotient space and
$\pi_E\colon X\to X/E$ for the canonical map. For discrete quotients $E$ and $F$ of $X$, $E$ is *finer* than $F$ if $E\subseteq F$ as subsets of $X\times X$, that is, if
every class of $E$ is contained in a class of $F$.
:::

:::{prf:proposition} Discrete quotients
:label: prop-discrete-quotients

Let $X$ be a topological space.

1. If $E$ is a discrete quotient of $X$, its classes are clopen, the space $X/E$ is discrete, and $\pi_E$ is a quotient map and locally constant.
1. If $f\colon X\to S$ is a locally constant map to a set $S$, the relation $E(f)$ with $x\mathrel{E(f)}x'$ if and only if $f(x)=f(x')$ is a discrete quotient of $X$, and
   $f=\bar f\circ\pi_{E(f)}$ for exactly one map $\bar f\colon X/E(f)\to S$.
1. If $D$ is a clopen subset of $X$, the relation whose classes are the nonempty ones of the sets $D$ and $X\setminus D$ is a discrete quotient of $X$.
1. If $E$ and $F$ are discrete quotients of $X$, so is $E\cap F$. If $E$ is finer than $F$, there is exactly one map $\pi_{E,F}\colon X/E\to X/F$ with
   $\pi_{E,F}\circ\pi_E=\pi_F$. If $F$ is finer than a discrete quotient $G$, then $\pi_{F,G}\circ\pi_{E,F}=\pi_{E,G}$.
1. If $u\colon Y\to X$ is a continuous map and $E$ is a discrete quotient of $X$, the relation $u(y)\mathrel{E}u(y')$ on $Y$ is a discrete quotient of $Y$.
1. If $X$ is locally connected, the relation whose classes are the connected components of $X$ is a discrete quotient, and it is finer than every discrete quotient of $X$.
1. If $X$ is compact, $X/E$ is finite for every discrete quotient $E$ of $X$.

:::

:::{prf:proof}
(1) The complement of a class is the union of the other classes, so it is open. The inverse images of the subsets of $X/E$ are unions of classes, so they are open, and $X/E$ is
discrete. The map $\pi_E$ is a quotient map ({prf:ref}`prop-quotient-maps`), and it is locally constant by {prf:ref}`prop-locally-constant-criteria`.

(2) The classes of $E(f)$ are the nonempty sets $f^{-1}(\{s\})$, which are open ({prf:ref}`prop-locally-constant-criteria`). The map $\bar f$ sends the class of $x$ to
$f(x)$.

(3) This is clear.

(4) The classes of $E\cap F$ are the nonempty intersections of a class of $E$ and a class of $F$. If $E$ is finer than $F$, the map $\pi_{E,F}$ sends a class of $E$ to the
class of $F$ that contains it. The last assertion follows from the uniqueness of $\pi_{E,G}$.

(5) The relation is $E(\pi_E\circ u)$, and $\pi_E\circ u$ is locally constant ({prf:ref}`prop-locally-constant-maps`(4)).

(6) The components are open ({prf:ref}`prop-locally-connected-components`). If $E$ is a discrete quotient of $X$, the map $\pi_E$ is constant on the components
({prf:ref}`prop-locally-constant-connected`(1)), so every component is contained in a class of $E$.

(7) The set $X/E$ is the image of $X$ under the locally constant map $\pi_E$ ({prf:ref}`prop-locally-constant-connected`(3)).
:::

:::{prf:theorem} Compact spaces and their discrete quotients
:label: thm-discrete-quotients-compact

Let $X$ be a compact space, and let $\mathcal{D}$ be the set of its discrete quotients. Let $L$ be the subspace of the product of the finite discrete spaces $X/E$ with
$E\in\mathcal{D}$ that consists of the families $(y_E)_{E\in\mathcal{D}}$ with $\pi_{E,F}(y_E)=y_F$ for all $E,F\in\mathcal{D}$ such that $E$ is finer than $F$.

1. The map $x\mapsto(\pi_E(x))_{E\in\mathcal{D}}$ from $X$ to $L$ is continuous and surjective.
1. If $X$ is a totally disconnected Hausdorff space, this map is a homeomorphism.

:::

:::{prf:proof}
(1) The map has its values in $L$, and it is continuous ({prf:ref}`prop-product-continuity` and {prf:ref}`prop-subspace-maps`). Let $(y_E)_{E\in\mathcal{D}}$ belong to $L$. The sets
$K_E=\pi_E^{-1}(\{y_E\})$ are clopen and not empty ({prf:ref}`prop-discrete-quotients`(1)), so they are compact ({prf:ref}`prop-compact-sets`). For
$E,F\in\mathcal{D}$ the relation $G=E\cap F$ belongs to $\mathcal{D}$ and is finer than $E$ and $F$, so $K_G\subseteq K_E\cap K_F$, because $\pi_{G,E}(y_G)=y_E$ and
$\pi_{G,F}(y_G)=y_F$. So there is a point $x$ that belongs to all the $K_E$ ({prf:ref}`prop-compact-intersections`), and its image is $(y_E)_{E\in\mathcal{D}}$.

(2) Compact Hausdorff spaces are locally compact ({prf:ref}`prop-locally-compact-r1`), so $X$ is totally separated ({prf:ref}`thm-locally-compact-totally-disconnected`). If $x\neq x'$, there is a
clopen set $D$ with $x\in D$ and $x'\notin D$, and $\pi_E(x)\neq\pi_E(x')$ for the discrete quotient $E$ with the classes $D$ and $X\setminus D$
({prf:ref}`prop-discrete-quotients`(3)). So the map is bijective by (1). The space $L$ is a Hausdorff space ({prf:ref}`prop-hausdorff-permanence`), so the continuous bijection $X\to L$ is a
homeomorphism ({prf:ref}`thm-compact-to-hausdorff`).
:::

:::{prf:theorem} Clopen subsets of products
:label: thm-clopen-boxes

Let $X$ be a topological space, $Y$ a compact space, and $W$ a clopen subset of $X\times Y$.

1. For every $(a,b)\in W$ there are clopen sets $U\subseteq X$ and $V\subseteq Y$ with $(a,b)\in U\times V\subseteq W$.
1. If $X$ is also compact, there are clopen sets $U_1,\dots,U_n\subseteq X$ and $V_1,\dots,V_n\subseteq Y$ with
   $W=(U_1\times V_1)\cup\dots\cup(U_n\times V_n)$.
1. If $X$ is also compact, and $X$ and $Y$ have only countably many clopen subsets, then $X\times Y$ has only countably many clopen subsets. The same is true with
   “finitely many” in the place of “countably many”.

:::

:::{prf:proof}
(1) Let $V=\{y\in Y:(a,y)\in W\}$ and $U=\{x\in X:\{x\}\times V\subseteq W\}$. Then $(a,b)\in U\times V\subseteq W$. The set $V$ is the inverse image of $W$ under a continuous map
({prf:ref}`prop-product-continuity`), so it is clopen, and it is compact ({prf:ref}`prop-compact-sets`). By the tube lemma ({prf:ref}`thm-tube-lemma`) every $x\in U$ has a
neighbourhood $N$ with $N\times V\subseteq W$, so $U$ is open. If $x\in X\setminus U$, there is $y\in V$ with $(x,y)\notin W$, and the set of the $x'\in X$ with $(x',y)\notin W$ is an open set that
contains $x$ and does not meet $U$. So $U$ is closed.

(2) The product $X\times Y$ is compact ({prf:ref}`thm-tychonoff`), and so is the closed set $W$ ({prf:ref}`prop-compact-sets`). By (1) $W$ is a union of sets $U\times V$ with clopen $U$ and $V$, and
finitely many of them cover $W$.

(3) By (2) every clopen subset of $X\times Y$ is determined by a finite set of pairs $(U,V)$ of clopen sets $U\subseteq X$ and $V\subseteq Y$. The set of these pairs is countable or finite, and so is
the set of its finite subsets ({prf:ref}`prop-countable-sets`).
:::

Without a compact factor (1) is not true: there are a locally compact subspace $X$ of
$\mathbb{R}^2$, a countable subspace $Z$ of $\mathbb{R}$, and a clopen subset of $X\times Z$ that
is not a union of products of clopen sets. This is given here without proof.

:::{prf:proposition} Spaces with countably many clopen subsets
:label: prop-countably-many-clopen-sets

A compact Hausdorff space that is totally disconnected is second countable if and only if it has only countably many clopen subsets.
:::

:::{prf:proof}
Let $X$ be such a space. It is locally compact ({prf:ref}`prop-locally-compact-r1`), so it is zero-dimensional ({prf:ref}`thm-locally-compact-totally-disconnected`), that is, its clopen subsets form a base
({prf:ref}`def-zero-dimensional-space`). So $X$ is second countable if there are only countably many of them. Conversely let $\mathcal{B}$ be a countable base. A clopen subset of $X$ is compact
({prf:ref}`prop-compact-sets`), and it is a union of sets of $\mathcal{B}$ ({prf:ref}`prop-topological-basis`), so it is the union of finitely many of them. The set of the finite subsets of
$\mathcal{B}$ is countable ({prf:ref}`prop-countable-sets`).
:::

% history

The representation of a compact space by discrete spaces belongs to the history of inverse
limits. Alexandroff represented compact metric spaces by sequences of simpler ones in 1929
{cite:p}`Alexandroff1929`, and Lefschetz defined the limit of a sequence of spaces and maps in
its present form in 1931 {cite:p}`Lefschetz1931` and the limit of a system over any directed set
in the book of 1942 {cite:p}`Lefschetz1942`; this account of the origins is Engelking's (notes
to Section 2.5 of {cite}`Engelking1989`). That every totally disconnected compact Hausdorff
space is the inverse limit of a system of finite discrete spaces, as in
{prf:ref}`thm-discrete-quotients-compact`, is an exercise in Bourbaki (Chapter II, §4, Exercise
22 of {cite}`Bourbaki1989`), which suggests the partitions into open sets. These spaces and
their clopen subsets had been matched with the Boolean rings with unit by M. H. Stone in 1937
(Theorems 1 and 4 of {cite}`Stone1937`).

The analogue for groups is older. Krull made the Galois group of an infinite algebraic extension
into a topological group in 1928 {cite:p}`Krull1928`, and this group is determined by the finite
Galois groups in the same way. The proof of {prf:ref}`thm-discrete-quotients-compact` follows
Wilson's book on profinite groups (Proposition 1.1.7 of {cite}`Wilson1998`); see also the Stacks
Project (Tag 08ZY of {cite}`StacksProject`).

The theorem on clopen subsets of a product with a compact factor ({prf:ref}`thm-clopen-boxes`)
is from a paper of Buzyakova of 2001 (Theorem 2 of {cite}`Buzyakova2001`). According to that
paper, the question whether every clopen subset of a product is a union of products of clopen
sets was asked by Bauer and by Shostak. Buzyakova answered it in the negative, also for
separable metrizable factors; the example mentioned after the theorem is Example 1 of
{cite}`Buzyakova2001`.

% formalisation-note

The statements are formalised in Mathlib, in the files `Topology/LocallyConstant/Basic.lean`, by Johan Commelin,
`Topology/DiscreteQuotient.lean`, by Calle Sönne and Adam Topaz, `Topology/ClopenBox.lean`, by Dagur Asgeirsson, and
`Topology/Category/Profinite/AsLimit.lean`, by Calle Sönne and Adam Topaz.
