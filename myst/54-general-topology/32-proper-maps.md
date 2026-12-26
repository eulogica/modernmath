(sec-proper-maps)=
# Proper maps

A continuous map $f\colon X\to Y$ is proper if all its products $f\times\mathrm{id}_Z$ with
identity maps are closed ({prf:ref}`def-proper-map`). This holds if
and only if $f$ is closed and its fibres are compact, and also if and only if the limits of
ultrafilters can be lifted along $f$ ({prf:ref}`thm-proper-map-criteria`). A space is compact
if and only if its map to a point is proper, and every continuous map from a compact space to a
Hausdorff space is proper ({prf:ref}`prop-proper-map-examples`). The inverse image of a
compact set under a proper map is compact ({prf:ref}`prop-proper-map-compact`).

The closed continuous maps with compact fibres that are defined on Hausdorff spaces, that is,
the proper maps defined on Hausdorff spaces, are also called perfect maps. Compact spaces are
those of [](#sec-compact-spaces), and proper actions of topological groups are in
[](#sec-properly-discontinuous-actions).

:::{prf:definition} Proper map
:label: def-proper-map

Let $X$ and $Y$ be topological spaces. A map $f\colon X\to Y$ is *proper* if it is continuous
and the map $f\times\mathrm{id}_Z\colon X\times Z\to Y\times Z$, $(x,z)\mapsto(f(x),z)$, is closed for
every topological space $Z$.
:::

:::{prf:theorem} Characterisations of proper maps
:label: thm-proper-map-criteria

Let $X$ and $Y$ be topological spaces and $f\colon X\to Y$ a continuous map. The following are
equivalent:

- (a) $f$ is proper;
- (b) $f$ is closed, and $f^{-1}(\{y\})$ is compact for every $y\in Y$;
- (c) for every filter $\mathcal{F}$ on $X$ and every cluster point $y$ of $f_*(\mathcal{F})$
   there is a cluster point $x$ of $\mathcal{F}$ with $f(x)=y$;
- (d) for every ultrafilter $\mathcal{U}$ on $X$ and every limit $y$ of $f_*(\mathcal{U})$ there
   is a limit $x$ of $\mathcal{U}$ with $f(x)=y$.

If $Y$ is a Hausdorff space, $f$ is
proper if and only if every ultrafilter $\mathcal{U}$ on $X$ for which $f_*(\mathcal{U})$ converges is
itself convergent.
:::

:::{prf:proof}
(a) implies (b): if $Z$ is a space with one point, $f\times\mathrm{id}_Z$ is $f$ up to
homeomorphisms, so $f$ is closed. Let $y\in Y$ and $K=f^{-1}(\{y\})$. For every space $Z$, the map
$K\times Z\to\{y\}\times Z$ that agrees with $f\times\mathrm{id}_Z$ on the inverse image of
$\{y\}\times Z$ is closed ({prf:ref}`prop-open-closed-maps`). Since $\{y\}\times Z$ is
homeomorphic to $Z$ by the projection ({prf:ref}`prop-product-sections`), the projection
$K\times Z\to Z$ is closed. So $K$ is compact by {prf:ref}`thm-closed-projection`.

(b) implies (c): let $y$ be a cluster point of $f_*(\mathcal{F})$ and $M\in\mathcal{F}$. Then
$f(M)\in f_*(\mathcal{F})$, so $y\in\overline{f(M)}\subseteq f(\overline{M})$, because
$f(\overline{M})$ is closed. So $f^{-1}(\{y\})\cap\overline{M}\neq\emptyset$. For
$M_1,\dots,M_n\in\mathcal{F}$ the set $M=M_1\cap\dots\cap M_n$ belongs to $\mathcal{F}$ and
$\overline{M}\subseteq\overline{M_1}\cap\dots\cap\overline{M_n}$. Since $f^{-1}(\{y\})$ is compact,
{prf:ref}`thm-compact-criteria` gives a point $x\in f^{-1}(\{y\})$ that belongs to $\overline{M}$
for every $M\in\mathcal{F}$, that is, a cluster point of $\mathcal{F}$ with $f(x)=y$.

(c) implies (d), because the limits of an ultrafilter are its cluster points
({prf:ref}`prop-cluster-points`) and $f_*(\mathcal{U})$ is an ultrafilter
({prf:ref}`prop-ultrafilter-images`).

(d) implies (a): let $Z$ be a topological space, $F\subseteq X\times Z$ a closed set, and $(y,z)$ a
point of the closure of $(f\times\mathrm{id}_Z)(F)$. By {prf:ref}`prop-closure-filters` there is
an ultrafilter $\mathcal{V}$ on $Y\times Z$ that contains $(f\times\mathrm{id}_Z)(F)$ and converges to
$(y,z)$, and by {prf:ref}`prop-ultrafilter-images` there is an ultrafilter $\mathcal{W}$ on
$X\times Z$ with $F\in\mathcal{W}$ and $(f\times\mathrm{id}_Z)_*(\mathcal{W})=\mathcal{V}$. Let
$\mathcal{U}$ be the image of $\mathcal{W}$ under the projection to $X$. Then $f_*(\mathcal{U})$ is the
image of $\mathcal{V}$ under the projection to $Y$, so it converges to $y$, and by (d) there is a limit
$x$ of $\mathcal{U}$ with $f(x)=y$. The images of $\mathcal{W}$ and of $\mathcal{V}$ under the
projections to $Z$ are equal, so they converge to $z$. Hence $\mathcal{W}$ contains $U\times V$ for all
neighbourhoods $U$ of $x$ and $V$ of $z$, that is, it converges to $(x,z)$
({prf:ref}`prop-product-topology`). Since $F$ is closed, $(x,z)\in F$
({prf:ref}`prop-closure-filters`), and $(y,z)=(f\times\mathrm{id}_Z)(x,z)$. So the image of $F$
is closed.

Let $Y$ be a Hausdorff space. If $\mathcal{U}$ converges to $x$ and $f_*(\mathcal{U})$ to $y$, then
$f_*(\mathcal{U})$ also converges to $f(x)$, so $f(x)=y$ ({prf:ref}`prop-unique-limits`). So (d)
is equivalent to the condition in the last assertion.
:::

:::{prf:proposition} Composites of proper maps
:label: prop-proper-map-composition

Let $f\colon X\to Y$ and $g\colon Y\to Z$ be continuous maps of topological spaces.

1. If $f$ and $g$ are proper, then $g\circ f$ is proper.
1. If $g\circ f$ is proper and $f$ is surjective, then $g$ is proper.
1. If $g\circ f$ is proper and $g$ is injective, then $f$ is proper.
1. If $g\circ f$ is proper and $Y$ is a Hausdorff space, then $f$ is proper.
:::

:::{prf:proof}
Let $T$ be a topological space. Then
$(g\circ f)\times\mathrm{id}_T=(g\times\mathrm{id}_T)\circ(f\times\mathrm{id}_T)$, and
$f\times\mathrm{id}_T$ is continuous, and surjective if $f$ is. So (1) and (2) follow from
{prf:ref}`prop-open-closed-maps`.

(3) and (4) Let $\mathcal{U}$ be an ultrafilter on $X$ and $y$ a limit of $f_*(\mathcal{U})$. Then
$(g\circ f)_*(\mathcal{U})$ converges to $g(y)$, so by {prf:ref}`thm-proper-map-criteria` there is a
limit $x$ of $\mathcal{U}$ with $g(f(x))=g(y)$. If $g$ is injective, then $f(x)=y$. If $Y$ is a Hausdorff
space, then $f(x)=y$ as well, because $f(x)$ and $y$ are limits of $f_*(\mathcal{U})$
({prf:ref}`prop-unique-limits`). So $f$ is proper by {prf:ref}`thm-proper-map-criteria`.
:::

:::{prf:proposition} Examples of proper maps
:label: prop-proper-map-examples

Let $X$ and $Y$ be topological spaces.

1. A continuous injective map $f\colon X\to Y$ is proper if and only if it is closed, that is, if and
   only if it is a closed embedding. In
   particular homeomorphisms and the inclusions of closed subspaces are proper.
1. If $f\colon X\to Y$ is proper and $A\subseteq X$ is closed, then the restriction
   $f|_A\colon A\to Y$ is proper, and $f(X)$ is closed in $Y$.
1. If $X$ is a compact space and $Y$ is a Hausdorff space, every continuous map $X\to Y$ is proper.
1. If $X$ is a compact space, the projection $X\times Y\to Y$ is proper.
1. Let $Y$ be a $T_1$ space and $y\in Y$. The constant map $X\to Y$ with value $y$ is proper if and
   only if $X$ is a compact space. In particular $X$ is a compact space if and only if the map from $X$
   to a space with one point is proper.

:::

:::{prf:proof}
(1) The fibres of an injective map have at most one point, so they are compact. By
{prf:ref}`thm-proper-map-criteria`, $f$ is proper if and only if it is closed, and by
{prf:ref}`prop-open-closed-embeddings` this means that $f$ is a closed embedding.

(2) The restriction is the composite of the inclusion of $A$, which is proper by (1), and $f$, so it is
proper by {prf:ref}`prop-proper-map-composition`. The image of a closed map is closed.

(3) A continuous map from a compact space to a Hausdorff space is closed, and the inverse images of
points are compact ({prf:ref}`thm-compact-to-hausdorff`).

(4) The projection is closed by {prf:ref}`thm-closed-projection`, and its fibres $X\times\{y\}$ are
homeomorphic to $X$ ({prf:ref}`prop-product-sections`).

(5) The image of every subset of $X$ is $\emptyset$ or $\{y\}$, which are closed in $Y$, so the constant
map is closed and continuous. Its fibres are $\emptyset$ and $X$, and
{prf:ref}`thm-proper-map-criteria` applies.
:::

:::{prf:proposition} Products of proper maps
:label: prop-proper-map-products

Let $(f_i\colon X_i\to Y_i)_{i\in I}$ be a family of proper maps. Then the product map
$(x_i)_{i\in I}\mapsto(f_i(x_i))_{i\in I}$ from $\prod_{i\in I}X_i$ to $\prod_{i\in I}Y_i$ is proper. In particular, if $f\colon X\to Y$
and $g\colon Z\to W$ are proper, so is the map $(x,z)\mapsto(f(x),g(z))$ from $X\times Z$ to $Y\times W$.
:::

:::{prf:proof}
The product map $f$ is continuous ({prf:ref}`prop-product-continuity`). Let $\mathcal{U}$ be an
ultrafilter on $\prod_{i\in I}X_i$ and let $y=(y_i)_{i\in I}$ be a limit of $f_*(\mathcal{U})$. For every
$i$ the image $\mathcal{U}_i$ of $\mathcal{U}$ under $\mathrm{pr}_i$ is an ultrafilter on $X_i$, and
$(f_i)_*(\mathcal{U}_i)=(\mathrm{pr}_i)_*(f_*(\mathcal{U}))$ converges to $y_i$. By
{prf:ref}`thm-proper-map-criteria` there is a limit $x_i$ of $\mathcal{U}_i$ with $f_i(x_i)=y_i$; choose
one for every $i$. Then $\mathcal{U}$ converges to $x=(x_i)_{i\in I}$, because every neighbourhood of $x$
contains the intersection of finitely many sets $\mathrm{pr}_i^{-1}(V_i)$ with $V_i$ a neighbourhood of
$x_i$ ({prf:ref}`prop-product-topology`), and $f(x)=y$. So $f$ is proper by
{prf:ref}`thm-proper-map-criteria`.
:::

For the maps from compact spaces to a point this is Tychonoff's theorem
({prf:ref}`thm-tychonoff`).

:::{prf:proposition} Inverse images of compact sets
:label: prop-proper-map-compact

Let $f\colon X\to Y$ be a proper map and $K\subseteq Y$ a compact set. Then $f^{-1}(K)$ is compact. In particular, if $Y$ is a compact space, so
is $X$.
:::

:::{prf:proof}
Let $\mathcal{U}$ be an ultrafilter on $X$ that contains $f^{-1}(K)$. The ultrafilter $f_*(\mathcal{U})$
contains $K$, so it converges to a point $y\in K$ ({prf:ref}`thm-compact-criteria`). By
{prf:ref}`thm-proper-map-criteria`, $\mathcal{U}$ converges to a point $x$ with $f(x)=y$, and
$x\in f^{-1}(K)$. So $f^{-1}(K)$ is compact by {prf:ref}`thm-compact-criteria`.
:::

% history

Proper maps were introduced several times. According to Engelking, Vaĭnšteĭn was the first, in
1947, for metric spaces. Independently, Leray, in the paper of 1950 on the spectral sequence of
a continuous map {cite:p}`Leray1950`, and Bourbaki, in 1951, studied these maps between locally
compact spaces, and defined them by the condition that the inverse images of compact sets are
compact (notes to Section 3.7 of {cite}`Engelking1989`); compare
{prf:ref}`prop-proper-map-compact`.

{prf:ref}`def-proper-map`, by the products with identity maps, and the equivalence of the
conditions of {prf:ref}`thm-proper-map-criteria` date from the third edition of Bourbaki's first
chapter, of 1961 {cite:p}`Bourbaki1961`. That products of proper maps are proper was proved by
Frolík in 1960 {cite:p}`Frolik1960` and by Bourbaki in 1961 (notes to Section 3.7 of
{cite}`Engelking1989`). For the maps to a point this is Tychonoff's theorem, and the proof in
the text, by ultrafilters, is an extension of the proof of that theorem.

The text follows Bourbaki (Chapter I, §10 of {cite}`Bourbaki1989`), where no separation axiom is
assumed. Engelking treats these maps under the name of perfect maps, and defines them as the
closed continuous maps with compact fibres on Hausdorff spaces (Section 3.7 of
{cite}`Engelking1989`).

% formalisation-note

The statements are formalised in Mathlib, in the files `Topology/Maps/Proper/Basic.lean` and
`Topology/Maps/Proper/UniversallyClosed.lean`, by Anatole Dedecker and Etienne Marion.
