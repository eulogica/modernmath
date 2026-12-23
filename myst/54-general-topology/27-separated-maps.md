(sec-separated-maps)=
# Separated maps and locally injective maps

A map $f\colon X\to Y$ is separated if distinct points of $X$ with the same image have disjoint
neighbourhoods, and it is locally injective if every point of $X$ has a neighbourhood on which
$f$ is injective. These are the relative forms of the Hausdorff property and of discreteness:
$X$ is a Hausdorff space, or a discrete space, if and only if a constant map on $X$ is
separated, or locally injective. The two properties say that the diagonal is closed, or open, in
the space of the pairs of points with the same image ({prf:ref}`thm-separated-map-criteria`
and {prf:ref}`thm-locally-injective-criteria`). It follows that the set on which two lifts of the
same map coincide is closed, or open ({prf:ref}`prop-coincidence-of-lifts`).

The topology of $Y$ plays no part in these notions, so $Y$ is only a set in this section. For
topological spaces $X$ and $Z$ and maps $f\colon X\to Y$ and $g\colon Z\to Y$, the subspace
$\{(x,z):f(x)=g(z)\}$ of $X\times Z$ is written $X\times_YZ$.

:::{prf:definition} Separated map
:label: def-separated-map

Let $X$ be a topological space and $Y$ a set. A map $f\colon X\to Y$ is *separated* if every
two distinct points $x,x'\in X$ with $f(x)=f(x')$ have disjoint neighbourhoods in $X$. Elsewhere a
continuous map between topological spaces is called separated if the diagonal map
$x\mapsto(x,x)$ from $X$ to the subspace $\{(x,x'):f(x)=f(x')\}$ of $X\times X$ is closed, which is equivalent (see also {prf:ref}`thm-separated-map-criteria`).
:::

:::{prf:theorem} Characterisations of separated maps
:label: thm-separated-map-criteria

Let $X$ be a topological space, $Y$ a set, and $f\colon X\to Y$ a map. Let
$X\times_YX=\{(x,x')\in X\times X:f(x)=f(x')\}$, a subspace of $X\times X$, and let
$\delta\colon X\to X\times_YX$ be the map $x\mapsto(x,x)$. Then $\delta$ is an embedding, and the
following are equivalent:

- (a) $f$ is separated;
- (b) $\delta(X)$ is closed in $X\times_YX$;
- (c) $\delta$ is a closed map;
- (d) $\delta$ is a closed embedding.

:::

:::{prf:proof}
The map $\delta$ is injective, and it is continuous by
{prf:ref}`prop-product-continuity` and {prf:ref}`prop-subspace-maps`. If $U\subseteq X$ is
open, then $U=\delta^{-1}((U\times X)\cap(X\times_YX))$. So the open sets of $X$ are the inverse
images under $\delta$ of the open sets of $X\times_YX$, and $\delta$ is an embedding.

(a) and (b) are equivalent: the set $\delta(X)$ is closed if and only if every
$(x,x')\in X\times_YX$ with $x\neq x'$ has a neighbourhood in $X\times_YX$ that does not meet
$\delta(X)$ ({prf:ref}`prop-neighbourhoods`). By {prf:ref}`prop-product-topology`
this neighbourhood can be taken of the form $(U\times U')\cap(X\times_YX)$ with neighbourhoods $U$
of $x$ and $U'$ of $x'$, and such a set does not meet $\delta(X)$ if and only if
$U\cap U'=\emptyset$, since $(z,z)\in X\times_YX$ for every $z\in X$.

Since $\delta$ is an embedding, (b) and (d) are equivalent by
{prf:ref}`def-open-closed-embedding`, and (c) and (d) by
{prf:ref}`prop-open-closed-embeddings`.
:::

:::{prf:proposition} Separated maps
:label: prop-separated-maps

Let $X$ and $A$ be topological spaces, $Y$ and $Z$ sets, and $f\colon X\to Y$ a map.

1. If $X$ is a Hausdorff space, or if $f$ is injective, then $f$ is separated. A constant map on
   $X$ is separated if and only if $X$ is a Hausdorff space.
1. If $f$ is separated and $g\colon Y\to Z$ is injective, then $g\circ f$ is separated. If $f$ is
   separated and $h\colon A\to X$ is continuous and injective, then $f\circ h$ is separated.
1. If $f$ is separated and $g\colon A\to Y$ is a map, then the projection $(x,a)\mapsto a$ from the
   subspace $\{(x,a):f(x)=g(a)\}$ of $X\times A$ to $A$ is separated.

:::

:::{prf:proof}
(1) and the first assertion of (2) are clear from the definitions; if $g$ is injective,
$g(f(x))=g(f(x'))$ implies $f(x)=f(x')$. For the second assertion of (2), let $a\neq a'$ be points of
$A$ with $f(h(a))=f(h(a'))$. Then $h(a)\neq h(a')$ have disjoint neighbourhoods $V$ and $V'$, and
$h^{-1}(V)$ and $h^{-1}(V')$ are disjoint neighbourhoods of $a$ and $a'$.

(3) Let $(x,a)$ and $(x',a)$ be distinct points of the subspace with the same image $a$. Then
$x\neq x'$ and $f(x)=g(a)=f(x')$, so $x$ and $x'$ have disjoint neighbourhoods. Their inverse images
under the projection $(x,a)\mapsto x$, which is continuous, are disjoint neighbourhoods of the two
points.
:::

:::{prf:definition} Locally injective map
:label: def-locally-injective-map

Let $X$ be a topological space and $Y$ a set. A map $f\colon X\to Y$ is *locally injective* if
every $x\in X$ has a neighbourhood $U$ such that the restriction of $f$ to $U$ is injective. The
neighbourhood can then be taken open, since $f$ is injective on every subset of $U$.
:::

:::{prf:theorem} Characterisations of locally injective maps
:label: thm-locally-injective-criteria

Let $X$ be a topological space, $Y$ a set, and $f\colon X\to Y$ a map. Let
$X\times_YX=\{(x,x')\in X\times X:f(x)=f(x')\}$, a subspace of $X\times X$, and let
$\delta\colon X\to X\times_YX$ be the map $x\mapsto(x,x)$. The following are equivalent:

- (a) $f$ is locally injective;
- (b) $\delta(X)$ is open in $X\times_YX$;
- (c) $\delta$ is an open map;
- (d) $\delta$ is an open embedding.

:::

:::{prf:proof}
Let $f$ be locally injective, let $x\in X$, and let $U$ be a neighbourhood of $x$ on which $f$ is
injective. Then $(U\times U)\cap(X\times_YX)$ is a neighbourhood of $(x,x)$ in $X\times_YX$, and it is
contained in $\delta(X)$. So $\delta(X)$ is open ({prf:ref}`prop-neighbourhoods`).
Conversely, let $\delta(X)$ be open and $x\in X$. By {prf:ref}`prop-product-topology` there are
neighbourhoods $V$ and $V'$ of $x$ with $(V\times V')\cap(X\times_YX)\subseteq\delta(X)$. If
$z,z'\in V\cap V'$ and $f(z)=f(z')$, then $(z,z')\in\delta(X)$, so $z=z'$. Hence $f$ is injective on
the neighbourhood $V\cap V'$ of $x$. So (a) and (b) are equivalent.

The map $\delta$ is an embedding by {prf:ref}`thm-separated-map-criteria`. So (b) and (d) are
equivalent by {prf:ref}`def-open-closed-embedding`, and (c) and (d) by
{prf:ref}`prop-open-closed-embeddings`.
:::

:::{prf:proposition} Locally injective maps
:label: prop-locally-injective-maps

Let $X$ and $A$ be topological spaces, $Y$ and $Z$ sets, and $f\colon X\to Y$ a map.

1. If $f$ is injective, it is locally injective. A constant map on $X$ is locally injective if and
   only if $X$ is discrete.
1. If $f$ is locally injective and $g\colon Y\to Z$ is injective, then $g\circ f$ is locally
   injective. If $f$ is locally injective and $h\colon A\to X$ is continuous and injective, then
   $f\circ h$ is locally injective.
1. Every local homeomorphism from $X$ to a topological space is locally injective.

:::

:::{prf:proof}
(1) A constant map is injective on a neighbourhood $U$ of $x$ if and only if $U=\{x\}$. So it is
locally injective if and only if $\{x\}$ is a neighbourhood of $x$ for every $x\in X$, that is, if and
only if $X$ is discrete ({prf:ref}`prop-discrete-indiscrete`).

(2) If $f$ is injective on $U$, so is $g\circ f$. If $a\in A$ and $f$ is injective on the neighbourhood
$U$ of $h(a)$, then $f\circ h$ is injective on the neighbourhood $h^{-1}(U)$ of $a$.

(3) A local homeomorphism is injective on an open set containing any given point, by definition.
:::

:::{prf:proposition} Coincidence of lifts
:label: prop-coincidence-of-lifts

Let $X$ and $A$ be topological spaces, $Y$ a set, $f\colon X\to Y$ a map, and $g,h\colon A\to X$
continuous maps with $f\circ g=f\circ h$. Let $C=\{a\in A:g(a)=h(a)\}$.

1. If $f$ is separated, $C$ is closed in $A$.
1. If $f$ is locally injective, $C$ is open in $A$.

In particular, if $f$ is separated and locally injective, $C$ is open and closed in $A$.
:::

:::{prf:proof}
Since $f\circ g=f\circ h$, the map $a\mapsto(g(a),h(a))$ takes its values in the subspace
$X\times_YX=\{(x,x'):f(x)=f(x')\}$ of $X\times X$, and it is continuous
({prf:ref}`prop-product-continuity` and {prf:ref}`prop-subspace-maps`). The set $C$ is the
inverse image of the diagonal of $X$, which is closed in $X\times_YX$ if $f$ is separated
({prf:ref}`thm-separated-map-criteria`) and open if $f$ is locally injective
({prf:ref}`thm-locally-injective-criteria`).
:::

% history

The relative form of the Hausdorff property comes from two directions. In algebraic geometry,
where the Zariski topology is rarely Hausdorff, a morphism of schemes is separated if its
diagonal is a closed immersion, as Grothendieck defined it in 1960 (Definition 5.4.1 of
{cite}`EGAI`). In general topology the separated maps are credited to Ul'yanov, who used them in
1975, with the condition of {prf:ref}`def-separated-map`, to study compactifications
{cite:p}`Ulyanov1975`. Pasynkov then extended the separation axioms and other properties of
spaces to maps systematically, in a paper of 1984 {cite:p}`Pasynkov1984`, and James did so in
the language of spaces over a base in a book of 1989 {cite:p}`James1989`. There the separated
maps are called Hausdorff maps, or fibrewise Hausdorff spaces.

The locally injective maps correspond in the same way to the unramified morphisms, whose
diagonal is an open immersion; for morphisms locally of finite type this property characterises
them (Tag 02GE of {cite}`StacksProject`).

The text follows Mathlib in treating the two notions side by side. For continuous maps between
topological spaces, the equivalence of the conditions (a), (b), and (c) of
{prf:ref}`thm-separated-map-criteria`, and the parts of {prf:ref}`prop-separated-maps` on
Hausdorff spaces and on base change, are in the Stacks Project, which defines separated maps by
the condition that the diagonal map is closed (Tag 0CY0 of {cite}`StacksProject`).

% formalisation-note

The statements are formalised in Mathlib, in the file `Topology/SeparatedMap.lean`, by
Junyan Xu; that on local homeomorphisms is in `Topology/IsLocalHomeomorph.lean`, by
Thomas Browning.
