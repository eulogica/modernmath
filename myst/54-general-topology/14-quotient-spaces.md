(sec-quotient-spaces)=
# Quotient spaces and quotient maps

The quotient of a topological space by an equivalence relation carries the finest
topology for which the canonical map is continuous ({prf:ref}`def-quotient-space`).
A quotient map is a surjection for which the topology of its codomain is the topology
coinduced by it ({prf:ref}`def-quotient-map`); the quotient maps are, up to
homeomorphism, the canonical maps onto quotient spaces
({prf:ref}`prop-quotient-maps`). Maps from a quotient are continuous if and only
if their composites with the quotient map are ({prf:ref}`prop-quotient-universal`),
quotient maps compose, and the injective quotient maps are the homeomorphisms
({prf:ref}`prop-quotient-map-composition`). Continuous open or closed
surjections, and continuous surjections with a continuous section, are quotient maps
({prf:ref}`prop-quotient-criteria`). Finally, the open quotient maps, the
continuous open surjections, are stable under products
({prf:ref}`def-open-quotient-map` and {prf:ref}`prop-open-quotient-maps`).

For an equivalence relation $R$ on a set $X$, $X/R$ is the set of its classes and
$\pi\colon X\to X/R$ the canonical map; a set $A\subseteq X$ is *saturated* if it is
a union of classes. For a map $f\colon X\to Y$, $E(f)$ is the equivalence relation
$f(x)=f(x')$ on $X$. Homeomorphisms, products, and open and closed maps are those of
{prf:ref}`def-homeomorphism`, {prf:ref}`def-product-topology`,
and {prf:ref}`def-open-closed-map`.

:::{prf:definition} Quotient space
:label: def-quotient-space

Let $X$ be a topological space and $R$ an equivalence relation on $X$. The
*quotient topology* on $X/R$ is the finest topology on $X/R$ for which the
canonical map $\pi\colon X\to X/R$ is continuous, the topology coinduced by $\pi$: its
open sets are the sets $A\subseteq X/R$ such that $\pi^{-1}(A)$ is open in $X$. The set
$X/R$ with this topology is the *quotient space* of $X$ by $R$.
:::

:::{prf:definition} Coinducing map, quotient map
:label: def-quotient-map

Let $X$ and $Y$ be topological spaces and $f\colon X\to Y$ a map. The map $f$ is
*coinducing* if the topology of $Y$ is the topology coinduced by $f$, that is, if
a set $V\subseteq Y$ is open exactly when $f^{-1}(V)$ is open in $X$. It is a
*quotient map* if it is coinducing and surjective. Equivalently, a quotient
map is a continuous surjection that is the composite of the canonical map onto a
quotient space and a homeomorphism (see also {prf:ref}`prop-quotient-maps`).
:::

:::{prf:proposition} Quotient maps
:label: prop-quotient-maps

Let $X$ and $Y$ be topological spaces and $f\colon X\to Y$ a surjection, and let
$\bar f\colon X/E(f)\to Y$ be the bijection with $f=\bar f\circ\pi$. The following are
equivalent:

- (a) $f$ is a quotient map;
- (b) a set $F\subseteq Y$ is closed if and only if $f^{-1}(F)$ is closed in $X$;
- (c) $\bar f$ is a homeomorphism of the quotient space $X/E(f)$ onto $Y$.

Moreover, a quotient map is continuous, every
homeomorphism is a quotient map, and for every equivalence relation $R$ on $X$ the
canonical map $\pi\colon X\to X/R$ is a quotient map.
:::

:::{prf:proof}
Since $f^{-1}(Y\setminus F)=X\setminus f^{-1}(F)$, (a) and (b) are equivalent. The
canonical map $\pi$ is surjective and coinducing by {prf:ref}`def-quotient-space`.
The sets $f^{-1}(V)$, $V\subseteq Y$, are the saturated sets for $E(f)$, and
$f^{-1}(V)=\pi^{-1}(\bar f^{-1}(V))$; so $f^{-1}(V)$ is open in $X$ if and only if
$\bar f^{-1}(V)$ is open in $X/E(f)$. Hence $f$ is coinducing if and only if the open
sets of $Y$ are the sets $V$ with $\bar f^{-1}(V)$ open, that is, if and only if the
bijection $\bar f$ maps the open sets of $X/E(f)$ onto the open sets of $Y$, which is
(c) ({prf:ref}`def-homeomorphism`).
A coinducing map is continuous, since the coinduced topology makes it continuous
({prf:ref}`prop-final-topologies`); a homeomorphism $h$ is surjective and its
inverse images of open sets are open exactly for open sets
({prf:ref}`prop-homeomorphisms`).
:::

:::{prf:proposition} Maps from a quotient
:label: prop-quotient-universal

Let $X$, $Y$, and $Z$ be topological spaces.

1. If $f\colon X\to Y$ is a quotient map, a map $g\colon Y\to Z$ is continuous if and
   only if $g\circ f$ is continuous.
1. Let $R$ be an equivalence relation on $X$. If $g\colon X\to Z$ is continuous and
   constant on the classes of $R$, the map $\bar g\colon X/R\to Z$ with
   $g=\bar g\circ\pi$ is continuous. So $\bar g\mapsto\bar g\circ\pi$ is a bijection from
   the continuous maps $X/R\to Z$ onto the continuous maps $X\to Z$ that are constant on
   the classes of $R$.
1. Let $R$ and $S$ be equivalence relations on $X$ and $Y$ and $f\colon X\to Y$ a
   continuous map such that $f(x)$ and $f(x')$ are equivalent for $S$ whenever $x$ and
   $x'$ are equivalent for $R$. Then the map $X/R\to Y/S$ induced by $f$ is continuous.

:::

:::{prf:proof}
The first part is the case of one map of {prf:ref}`prop-final-topologies`, since
the topology of $Y$ is coinduced by $f$. The second is the first for the quotient map
$\pi$ ({prf:ref}`prop-quotient-maps`), and every map $X/R\to Z$ composed with $\pi$
is constant on the classes. In the third, the induced map $h$ satisfies
$h\circ\pi_R=\pi_S\circ f$, which is continuous ({prf:ref}`prop-continuous-composition`),
so $h$ is continuous by the first part.
:::

:::{prf:proposition} Composites of quotient maps
:label: prop-quotient-map-composition

Let $X$, $Y$, and $Z$ be topological spaces and $f\colon X\to Y$ and $g\colon Y\to Z$
maps.

1. If $f$ and $g$ are quotient maps, so is $g\circ f$.
1. If $f$ and $g$ are continuous and $g\circ f$ is a quotient map, then $g$ is a
   quotient map.
1. The map $f$ is a homeomorphism if and only if it is an injective quotient map.

:::

:::{prf:proof}
In the first part $g\circ f$ is surjective, and for $W\subseteq Z$ the set
$(g\circ f)^{-1}(W)=f^{-1}(g^{-1}(W))$ is open if and only if $g^{-1}(W)$ is open, that
is, if and only if $W$ is open. In the second, $g$ is surjective because $g\circ f$ is;
if $g^{-1}(W)$ is open, so is $f^{-1}(g^{-1}(W))$, hence $W$ is open, and conversely
$g^{-1}(W)$ is open for open $W$ as $g$ is continuous. In the third, a homeomorphism is an
injective quotient map ({prf:ref}`prop-quotient-maps`); conversely, an injective
quotient map is a bijection whose inverse images of open sets are open exactly for the
open sets, which is a bijection mapping the open sets onto the open sets
({prf:ref}`def-homeomorphism`).
:::

:::{prf:proposition} Sufficient conditions for quotient maps
:label: prop-quotient-criteria

Let $X$ and $Y$ be topological spaces and $f\colon X\to Y$ a continuous surjection.

1. If $f$ is open or closed, it is a quotient map.
1. If there is a continuous map $s\colon Y\to X$ with $f\circ s=\mathrm{id}_Y$, then
   the bijection $X/E(f)\to Y$ associated with $f$ is a homeomorphism; so $f$ is a quotient
   map.
1. If $f$ is a quotient map and $U\subseteq Y$ is open, the map from the subspace
   $f^{-1}(U)$ onto the subspace $U$ that agrees with $f$ is a quotient map.

:::

:::{prf:proof}
In the first part, let $V\subseteq Y$ with $f^{-1}(V)$ open, or closed; then
$V=f(f^{-1}(V))$, as $f$ is surjective, is open if $f$ is open, and closed if $f$ is
closed; so $f$ is a quotient map by {prf:ref}`prop-quotient-maps`. In the second, if $f^{-1}(V)$ is open,
then $V=s^{-1}(f^{-1}(V))$ is open, as $s$ is continuous
({prf:ref}`thm-continuity-criteria`); so $f$ is a quotient map, and the bijection
$X/E(f)\to Y$ is a homeomorphism by {prf:ref}`prop-quotient-maps`. In the third, let $V\subseteq U$ with
$f^{-1}(V)$ open in the subspace $f^{-1}(U)$. As $f^{-1}(U)$ is open in $X$, the set
$f^{-1}(V)$ is open in $X$ ({prf:ref}`prop-subspaces`), so $V$ is open in $Y$,
hence in $U$; the map is surjective because $f$ is, and continuous.
:::

:::{prf:definition} Open quotient map, open equivalence relation
:label: def-open-quotient-map

Let $X$ and $Y$ be topological spaces. A map $f\colon X\to Y$ is an
*open quotient map* if it is surjective, continuous, and open. An equivalence relation $R$ on $X$ is
*open* if the canonical map $\pi\colon X\to X/R$ is open, that is, if $\pi$ is an
open quotient map.
:::

:::{prf:proposition} Open quotient maps
:label: prop-open-quotient-maps

Let $X$, $Y$, and $Z$ be topological spaces.

1. Every open quotient map is a quotient map, and if $f\colon X\to Y$ and
   $g\colon Y\to Z$ are open quotient maps, so is $g\circ f$.
1. If $(f_i\colon X_i\to Y_i)_{i\in I}$ is a family of open quotient maps of
   topological spaces, the product map $(x_i)_{i\in I}\mapsto(f_i(x_i))_{i\in I}$ from
   $\prod_iX_i$ to $\prod_iY_i$ is an open quotient map; so is
   $(x,z)\mapsto(f(x),h(z))$ for open quotient maps $f\colon X\to Y$ and
   $h\colon Z\to W$ of topological spaces.

:::

:::{prf:proof}
An open quotient map is a quotient map by {prf:ref}`prop-quotient-criteria`, and
composites of surjective, continuous, and open maps are surjective, continuous, and open
({prf:ref}`prop-continuous-composition` and {prf:ref}`prop-open-closed-maps`). In the
second part the product map is surjective and continuous
({prf:ref}`prop-product-continuity`). The image of an elementary set
$\prod_iU_i$ is $\prod_if_i(U_i)$, an elementary set, since every $f_i(U_i)$ is open and
$f_i(X_i)=Y_i$; the image of a union is the union of the images, so the product map is
open ({prf:ref}`prop-product-topology`). Consequently, if
every $R_i$ is an open equivalence relation on $X_i$ and $R$ is the relation on
$\prod_iX_i$ under which $x$ and $y$ are equivalent when $x_i$ and $y_i$ are for every
$i$, the canonical bijection of $(\prod_iX_i)/R$ onto $\prod_i(X_i/R_i)$ is a
homeomorphism ({prf:ref}`prop-quotient-maps`).
:::

% history

Quotient spaces were first formed from decompositions of a space into closed sets. In 1925 R. L.
Moore studied the decompositions of the plane into continua {cite:p}`MooreRL1925`, and
Alexandroff those of a general space; Alexandroff's paper appeared in full in 1927
{cite:p}`Alexandroff1927`. A neighbourhood of a point of the decomposition space is there given
by an open set of the original space, and consists of the classes that this set contains. Both
authors assumed that the decomposition is upper semicontinuous, which in Alexandroff's terms
means that the map onto the decomposition space is continuous. Alexandroff showed that a map
that is continuous and closed identifies its image with the decomposition space of its fibres,
and that every continuous map from a compact Hausdorff space to a Hausdorff space is of this
kind; compare {prf:ref}`prop-quotient-criteria`.

Baer and Levi defined quotient spaces and quotient maps in general in 1932: when the topology of
the image is the finest possible, a continuous map is determined by its fibres, up to a
homeomorphism {cite:p}`BaerLevi1932`. The first systematic accounts are those of Bourbaki, in
the editions of 1940 {cite:p}`Bourbaki1940` and 1951 (notes to Section 2.4 of
{cite}`Engelking1989`). {prf:ref}`prop-open-quotient-maps` has no counterpart for all quotient
maps, since the product of two quotient maps need not be a quotient map. In 1948 J. H. C.
Whitehead proved that the product of a quotient map with the identity of a locally compact
Hausdorff space is a quotient map {cite:p}`Whitehead1948`, and in 1968 Michael showed that among
Hausdorff spaces only the locally compact ones have this property for all quotient maps
{cite:p}`Michael1968`.

The text follows Bourbaki (Chapter I, §2, no. 4, §3, no. 4–6, and §5, no. 2–3 of
{cite}`Bourbaki1989`) and Engelking (Section 2.4 of {cite}`Engelking1989`). Engelking defines a
quotient map as the composite of the canonical map onto a quotient space and a homeomorphism,
and proves the equivalence with {prf:ref}`def-quotient-map` (Proposition 2.4.3 of
{cite}`Engelking1989`).

% formalisation-note

The statements on this page are formalised in Mathlib. In the folder
`Mathlib/Topology` they are in the files `Defs/Basic.lean` and
`Defs/Induced.lean` (by Johannes Hölzl, Mario Carneiro, and Jeremy Avigad),
`Constructions.lean`, `Constructions/SumProd.lean`, and
`Maps/Basic.lean` (by Johannes Hölzl, Mario Carneiro, and Patrick Massot),
`Homeomorph/Defs.lean` and `Homeomorph/Lemmas.lean` (by Johannes Hölzl,
Patrick Massot, Sébastien Gouëzel, Zhouhang Zhou, and Reid Barton),
`ContinuousMap/Basic.lean` (by Nicolò Cavalleri), and
`Maps/OpenQuotient.lean` (by Yury Kudryashov).
Mathlib describes an equivalence relation on a type as a *setoid*, and the
canonical map onto the quotient as `Quotient.mk'`; the relation $E(f)$ is the
kernel `Setoid.ker f` of $f$. It calls coinducing and quotient maps as here.
