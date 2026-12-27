(sec-gluing)=
# Coherent topologies, open covers, and gluing

The topology of a space is often determined by subspaces. It is coherent with a set
$\mathcal{S}$ of subsets if a set is open as soon as its trace on every member of $\mathcal{S}$
is open in that member; this holds for the open covers, and many properties of a map can be
tested on the members of an open cover of its target
({prf:ref}`prop-local-on-the-target`). Conversely, spaces $X_i$ can be glued along open
subsets $X_{ij}\subseteq X_i$ by means of homeomorphisms $X_{ij}\to X_{ji}$ that satisfy a
cocycle condition, and the $X_i$ are then open subspaces of the resulting space
({prf:ref}`thm-gluing`).

An open cover of a space $X$ is a family of open subsets of $X$ whose union is $X$.

:::{prf:definition} Coherent topology
:label: def-coherent-topology

Let $X$ be a topological space and $\mathcal{S}$ a set of subsets of $X$. The topology of $X$ is
*coherent with* $\mathcal{S}$ if every set $U\subseteq X$ such that $U\cap S$ is open in the
subspace $S$ for every $S\in\mathcal{S}$ is open in $X$. Since $U\cap S$ is open in $S$ for every
open set $U$, this says that $U$ is open in $X$ if and only if $U\cap S$ is open in $S$ for every
$S\in\mathcal{S}$.
:::

:::{prf:proposition} Characterisations of coherent topologies
:label: prop-coherent-criteria

Let $X$ be a topological space and $\mathcal{S}$ a set of subsets of $X$. The following are
equivalent:

- (a) the topology of $X$ is coherent with $\mathcal{S}$;
- (b) a set $F\subseteq X$ is closed in $X$ if and only if $F\cap S$ is closed in the subspace $S$
   for every $S\in\mathcal{S}$;
- (c) for every topological space $Y$, a map $f\colon X\to Y$ is continuous if and only if it is
   continuous on every $S\in\mathcal{S}$.

:::

:::{prf:proof}
(a) and (b) are equivalent, since $S\setminus(F\cap S)=(X\setminus F)\cap S$: one passes from one to
the other by taking complements.

(a) implies (c): continuous maps are continuous on every subset
({prf:ref}`prop-relative-continuity`). Let $f\colon X\to Y$ be continuous on every
$S\in\mathcal{S}$ and $W\subseteq Y$ open. The restriction $f|_S$ is continuous
({prf:ref}`prop-subspace-maps`), so $f^{-1}(W)\cap S=(f|_S)^{-1}(W)$ is open in $S$ for every
$S$, and $f^{-1}(W)$ is open. So $f$ is continuous ({prf:ref}`thm-continuity-criteria`).

(c) implies (a): let $U\subseteq X$ be a set such that $U\cap S$ is open in $S$ for every
$S\in\mathcal{S}$. Let $Y=\{0,1\}$ with the topology $\{\emptyset,\{1\},Y\}$ and let $f\colon X\to Y$
take the value $1$ on $U$ and $0$ on $X\setminus U$. For $S\in\mathcal{S}$ the sets
$(f|_S)^{-1}(\emptyset)=\emptyset$, $(f|_S)^{-1}(\{1\})=U\cap S$, and $(f|_S)^{-1}(Y)=S$ are open in
$S$, so $f$ is continuous on $S$. By (c), $f$ is continuous, and $U=f^{-1}(\{1\})$ is open.
:::

:::{prf:proposition} Sufficient conditions for coherence
:label: prop-coherent-examples

Let $X$ be a topological space and $\mathcal{S}$ and $\mathcal{T}$ sets of subsets of $X$.

1. If every point of $X$ has a neighbourhood that belongs to $\mathcal{S}$, the topology of $X$ is
   coherent with $\mathcal{S}$. In particular, it is coherent with $\mathcal{S}$ if the sets of
   $\mathcal{S}$ are open and their union is $X$.
1. If the topology of $X$ is coherent with $\mathcal{S}$ and every set of $\mathcal{S}$ is contained
   in a set of $\mathcal{T}$, then it is coherent with $\mathcal{T}$. In particular this holds if
   $\mathcal{S}\subseteq\mathcal{T}$.
1. If $X$ is a sequential space and the set $\{x\}\cup\{x_n:n\in\mathbb{N}\}$ belongs to
   $\mathcal{S}$ for every sequence $(x_n)$ in $X$ that converges to a point $x\in X$, then the
   topology of $X$ is coherent with $\mathcal{S}$.

:::

:::{prf:proof}
(1) Let $U\subseteq X$ be such that $U\cap S$ is open in $S$ for every $S\in\mathcal{S}$. Let $x\in U$
and let $S\in\mathcal{S}$ be a neighbourhood of $x$. There is an open set $V$ of $X$ with
$U\cap S=V\cap S$, and $V\cap S$ is a neighbourhood of $x$ contained in $U$. So $U$ is a neighbourhood
of each of its points, and it is open ({prf:ref}`prop-neighbourhoods`).

(2) Let $U\cap T$ be open in $T$ for every $T\in\mathcal{T}$, and let $S\in\mathcal{S}$. If
$T\in\mathcal{T}$ contains $S$, then $U\cap S=(U\cap T)\cap S$ is open in $S$, because $S$ is a
subspace of $T$ ({prf:ref}`prop-subspaces`). So $U$ is open in $X$.

(3) By {prf:ref}`prop-coherent-criteria` it is enough to show that a set $F\subseteq X$ is closed
if $F\cap S$ is closed in $S$ for every $S\in\mathcal{S}$. Let $(x_n)$ be a sequence of points of $F$
that converges to $x\in X$, and let $S=\{x\}\cup\{x_n:n\in\mathbb{N}\}$. If $x\notin F$, then
$S\setminus F=\{x\}$ is open in $S$, so there is a neighbourhood $V$ of $x$ in $X$ with
$V\cap S=\{x\}$. But $x_n\in V$ for some $n$, and $x_n\neq x$ because $x_n\in F$, a contradiction. So
$x\in F$. Thus $F$ is sequentially closed, and it is closed because $X$ is a sequential space.
:::

:::{prf:proposition} Properties local on the target
:label: prop-local-on-the-target

Let $X$ and $Y$ be topological spaces, $f\colon X\to Y$ a map, and $(V_i)_{i\in I}$ a family of open
subsets of $Y$ whose union is $Y$. For $i\in I$ let $f_i\colon f^{-1}(V_i)\to V_i$ be the map of
subspaces that agrees with $f$.

1. A set $B\subseteq Y$ is open, or closed, or locally closed in $Y$ if and only if $B\cap V_i$ is
   open, or closed, or locally closed in the subspace $V_i$ for every $i\in I$.
1. The map $f$ is open, or closed, if and only if $f_i$ is for every $i\in I$, and $f(X)$ is dense
   in $Y$ if and only if
   the image of $f_i$ is dense in $V_i$ for every $i\in I$.
1. If $f$ is continuous, then $f$ is an inducing map, an embedding, an open embedding, a closed
   embedding, or a homeomorphism if and only if $f_i$ is one for every $i\in I$.

:::

:::{prf:proof}
(1) The topology of $Y$ is coherent with $\{V_i:i\in I\}$ by {prf:ref}`prop-coherent-examples`,
which gives the assertion on open sets, and {prf:ref}`prop-coherent-criteria` gives that on
closed sets. If $B$ is locally closed in $Y$, then $B\cap V_i$ is the inverse image of $B$ under the
inclusion of $V_i$, so it is locally closed in $V_i$ ({prf:ref}`prop-locally-closed`).
Conversely, let every $B\cap V_i$ be locally closed in $V_i$, and let $y\in B$ and $i\in I$ with
$y\in V_i$. By {prf:ref}`prop-locally-closed` there is a neighbourhood $V$ of $y$ in $V_i$ such
that $V\cap B$ is closed in $V$. As $V$ is a neighbourhood of $y$ in $Y$, $B$ is locally closed at
$y$. So $B$ is locally closed.

(2) If $f$ is open, or closed, so are the $f_i$ by {prf:ref}`prop-open-closed-maps`. Conversely,
for $C\subseteq X$ one has $f(C)\cap V_i=f_i(C\cap f^{-1}(V_i))$. If $C$ is open, or closed, and the
$f_i$ are open, or closed, these sets are open, or closed, in $V_i$, and so is $f(C)$ in $Y$ by (1).
The image of $f_i$ is $f(X)\cap V_i$. If $f(X)$ is dense and $W\subseteq V_i$ is open and nonempty, then
$W$ is open in $Y$, so it meets $f(X)\cap V_i$. Conversely, let every $f(X)\cap V_i$ be dense in $V_i$,
and let $W\subseteq Y$ be open and nonempty. Then $W\cap V_i\neq\emptyset$ for some $i$, and
$W\cap V_i$ meets $f(X)$. So $f(X)$ is dense ({prf:ref}`prop-dense`).

(3) Let $f$ be inducing. The open sets of $f^{-1}(V_i)$ are the sets
$f^{-1}(W)\cap f^{-1}(V_i)=f_i^{-1}(W\cap V_i)$ with $W\subseteq Y$ open, so $f_i$ is inducing.
Conversely, let $f$ be continuous, let every $f_i$ be inducing, and let $U\subseteq X$ be open. For
every $i$ there is an open set $W_i$ of $V_i$ with $U\cap f^{-1}(V_i)=f_i^{-1}(W_i)=f^{-1}(W_i)$. The
set $W=\bigcup_iW_i$ is open in $Y$, and $U=f^{-1}(W)$. So $f$ is inducing.

The map $f$ is injective, or surjective, if and only if every $f_i$ is, because every point of $Y$
belongs to some $V_i$ and the fibre of $f$ over a point of $V_i$ is that of $f_i$. So the assertion
holds for embeddings. Open and closed embeddings are the embeddings that are open or closed maps
({prf:ref}`prop-open-closed-embeddings`), and (2) applies. Homeomorphisms are the surjective
embeddings ({prf:ref}`prop-homeomorphism-criteria`).
:::

:::{prf:proposition} Open covers of the source
:label: prop-local-on-the-source

Let $X$ and $Y$ be topological spaces and $(U_i)_{i\in I}$ a family of open subsets of $X$ whose union
is $X$.

1. A map $f\colon X\to Y$ is open if and only if its restriction $f|_{U_i}\colon U_i\to Y$ is open
   for every $i\in I$.
1. If $\mathcal{B}_i$ is a base of the topology of the subspace $U_i$ for every $i\in I$, then
   $\bigcup_{i\in I}\mathcal{B}_i$ is a base of the topology of $X$.

:::

:::{prf:proof}
By {prf:ref}`prop-subspaces`, the open sets of $U_i$ are the open sets of $X$ contained in
$U_i$. (1) If $f$ is open, so is $f|_{U_i}$. Conversely, for $W\subseteq X$ open,
$f(W)=\bigcup_if|_{U_i}(W\cap U_i)$ is open if every $f|_{U_i}$ is. (2) The sets of
$\bigcup_i\mathcal{B}_i$ are open in $X$. Let $W\subseteq X$ be open and $x\in W$, and choose $i$ with
$x\in U_i$. There is $B\in\mathcal{B}_i$ with $x\in B\subseteq W\cap U_i$, and
{prf:ref}`prop-topological-basis` applies.
:::

:::{prf:definition} Gluing data
:label: def-gluing-data

*Gluing data* consist of a family $(X_i)_{i\in I}$ of topological spaces and, for all $i,j\in I$,
of an open subset $X_{ij}$ of $X_i$ and a continuous map $h_{ij}\colon X_{ij}\to X_{ji}$ of subspaces
such that

- (i) $X_{ii}=X_i$ and $h_{ii}$ is the identity of $X_i$, for every $i\in I$;
- (ii) for all $i,j,k\in I$ and every $x\in X_{ij}\cap X_{ik}$, one has $h_{ij}(x)\in X_{jk}$ and
   $h_{jk}(h_{ij}(x))=h_{ik}(x)$.

The equality in (ii) is called the *cocycle
condition*.
:::

:::{prf:lemma} The gluing relation
:label: lem-gluing-relation

Let $(X_i)$, $(X_{ij})$, $(h_{ij})$ be gluing data with index set $I$.

1. For all $i,j\in I$, $h_{ij}$ is a homeomorphism of $X_{ij}$ onto $X_{ji}$ with inverse $h_{ji}$.
1. For $x\in X_i$ and $y\in X_j$, considered as elements of the disjoint union
   $\bigsqcup_{i\in I}X_i$, let $x\sim y$ if $x\in X_{ij}$ and $h_{ij}(x)=y$. This is an equivalence
   relation on $\bigsqcup_{i\in I}X_i$.

:::

:::{prf:proof}
(1) Let $x\in X_{ij}$. By (i), $x\in X_{ii}$, so (ii) for the indices $i,j,i$ gives
$h_{ji}(h_{ij}(x))=h_{ii}(x)=x$. So $h_{ji}\circ h_{ij}$ is the identity of $X_{ij}$, and by symmetry
$h_{ij}\circ h_{ji}$ is that of $X_{ji}$. Both maps are continuous.

(2) The relation is reflexive by (i) and symmetric by (1). Let $x\in X_i$, $y\in X_j$, and $z\in X_k$
with $x\sim y$ and $y\sim z$. Then $y\in X_{ji}\cap X_{jk}$ and $h_{ji}(y)=x$, so by (ii) for the
indices $j,i,k$, $x\in X_{ik}$ and $h_{ik}(x)=h_{jk}(y)=z$. So $x\sim z$.
:::

:::{prf:definition} Glued space
:label: def-glued-space

Let $(X_i)$, $(X_{ij})$, $(h_{ij})$ be gluing data with index set $I$. The space *obtained by
gluing* the spaces $X_i$ along the $X_{ij}$ by means of the $h_{ij}$ is the quotient space $X$ of the
sum $\bigsqcup_{i\in I}X_i$ by the equivalence relation $\sim$ of {prf:ref}`lem-gluing-relation`. The
composite of the injection of $X_i$ in the sum and the canonical map onto $X$ is written
$\varphi_i\colon X_i\to X$.
:::

:::{prf:theorem} Gluing along open sets
:label: thm-gluing

Let $(X_i)$, $(X_{ij})$, $(h_{ij})$ be gluing data with index set $I$, and let $X$ be the space
obtained by gluing, with the maps $\varphi_i\colon X_i\to X$.

1. A set $U\subseteq X$ is open if and only if $\varphi_i^{-1}(U)$ is open in $X_i$ for every
   $i\in I$.
1. The space $X$ is the union of the sets $\varphi_i(X_i)$. For $x\in X_i$ and $y\in X_j$ one has
   $\varphi_i(x)=\varphi_j(y)$ if and only if $x\in X_{ij}$ and $h_{ij}(x)=y$. In particular
   $\varphi_i(X_i)\cap\varphi_j(X_j)=\varphi_i(X_{ij})$.
1. Every $\varphi_i$ is an open embedding.

:::

:::{prf:proof}
(1) By the definition of the quotient topology, $U$ is open if and only if its inverse image in the
sum is open, and {prf:ref}`prop-sum-topology` applies.

(2) The first two assertions hold by the definition of $X$ and of the relation $\sim$. If
$x\in X_i$ and $\varphi_i(x)=\varphi_j(y)$ with $y\in X_j$, then $x\in X_{ij}$; conversely
$\varphi_i(x)=\varphi_j(h_{ij}(x))$ for $x\in X_{ij}$.

(3) The map $\varphi_i$ is continuous by (1), and it is injective by (2), since $h_{ii}$ is the
identity. Let $U\subseteq X_i$ be open. By (2), $\varphi_j^{-1}(\varphi_i(U))=h_{ij}(U\cap X_{ij})$ for
every $j\in I$. This set is open in $X_{ji}$, because $h_{ij}$ is a homeomorphism of $X_{ij}$ onto
$X_{ji}$ ({prf:ref}`lem-gluing-relation`), hence open in $X_j$. So $\varphi_i(U)$ is open by (1). The
continuous, injective, and open map $\varphi_i$ is an open embedding
({prf:ref}`prop-open-closed-embeddings`).
:::

:::{prf:proposition} Maps on a glued space
:label: prop-maps-on-glued-space

Let $(X_i)$, $(X_{ij})$, $(h_{ij})$ be gluing data with index set $I$, and let $X$ be the space
obtained by gluing, with the maps $\varphi_i\colon X_i\to X$. Let $Z$ be a topological space and
$f_i\colon X_i\to Z$ continuous maps with $f_j(h_{ij}(x))=f_i(x)$ for all $i,j\in I$ and $x\in X_{ij}$.
There is a unique map $f\colon X\to Z$ with $f\circ\varphi_i=f_i$ for every $i\in I$, and it is
continuous.
:::

:::{prf:proof}
The map $\bigsqcup_iX_i\to Z$ that agrees with $f_i$ on $X_i$ is continuous
({prf:ref}`prop-sum-topology`) and constant on the classes of the relation $\sim$. So it
induces a continuous map $f\colon X\to Z$ ({prf:ref}`prop-quotient-universal`). It is unique,
because $X$ is the union of the sets $\varphi_i(X_i)$ ({prf:ref}`thm-gluing`).
:::

:::{prf:proposition} Gluing the sets of an open cover
:label: prop-gluing-open-cover

Let $Y$ be a topological space and $(U_i)_{i\in I}$ a family of open subsets of $Y$. The subspaces
$U_i$, the sets $U_{ij}=U_i\cap U_j$, and the identity maps $h_{ij}\colon U_i\cap U_j\to U_j\cap U_i$
are gluing data. Let $X$ be the space obtained by gluing. The map $f\colon X\to Y$ with
$f(\varphi_i(x))=x$ for $i\in I$ and $x\in U_i$ is an open embedding with image $\bigcup_iU_i$. In
particular, if $\bigcup_iU_i=Y$, it is a homeomorphism of $X$ onto $Y$.
:::

:::{prf:proof}
The conditions on gluing data are clear. By {prf:ref}`prop-maps-on-glued-space`, applied to the
inclusions $U_i\to Y$, the map $f$ exists and is continuous. If $x\in U_i$ and $y\in U_j$ have
$f(\varphi_i(x))=f(\varphi_j(y))$, then $x=y\in U_i\cap U_j$, so $\varphi_i(x)=\varphi_j(y)$ by
{prf:ref}`thm-gluing`. So $f$ is injective. If $W\subseteq X$ is open, then $\varphi_i^{-1}(W)$ is
open in $U_i$, hence in $Y$, and $f(W)=\bigcup_i\varphi_i^{-1}(W)$ is open. So $f$ is continuous,
injective, and open, hence an open embedding ({prf:ref}`prop-open-closed-embeddings`). Its image
is $\bigcup_iU_i$. A surjective embedding is a homeomorphism
({prf:ref}`prop-homeomorphism-criteria`).
:::

% history

In topology, spaces are glued together in several ways. In 1935 Borsuk attached a compact metric
space to another one by a continuous map from a closed subset, as a decomposition space of their
union {cite:p}`Borsuk1935`. Gluing along open sets is the way in which a manifold is built from
its charts, and Weil followed this model in the book of 1946, which defines abstract varieties
by gluing affine ones {cite:p}`Weil1946`. Steenrod's book of 1951 constructs fibre bundles from
coordinate transformations that satisfy a cocycle condition {cite:p}`Steenrod1951`.
{prf:ref}`thm-gluing` is the topological part of these constructions, in the form given by
Bourbaki (Chapter I, §2, no. 5, Proposition 9 of {cite}`Bourbaki1989`).

The coherent topologies were known at first as weak topologies. J. H. C. Whitehead required the
topology of a CW complex to be coherent with the closed cells in 1949 {cite:p}`Whitehead1949`.
In 1950 Gale studied the spaces whose topology is coherent with the compact subsets, an idea
ascribed there to Hurewicz (p. 303 of {cite}`Gale1950`; notes to Section 3.3 of
{cite}`Engelking1989`). Morita {cite:p}`Morita1953` considered spaces with the weak topology
with respect to a closed covering, and Cohen {cite:p}`Cohen1954` the topologies determined by a
given family of subspaces.

The text takes coherent topologies from a problem in Willard's book, which contains the
criterion (b) of {prf:ref}`prop-coherent-criteria` (Problem 9M of {cite}`Willard1970`), and the
gluing of spaces from Bourbaki (Chapter I, §2, no. 5 of {cite}`Bourbaki1989`), where the data
are considered for arbitrary subsets $X_{ij}$ and maps $h_{ij}$ before they are restricted to
open sets. Parts of {prf:ref}`prop-local-on-the-target` are also in Bourbaki: for open and
closed sets (Chapter I, §3, no. 1, Proposition 3 of {cite}`Bourbaki1989`), and for
homeomorphisms (Chapter I, §5, no. 1, Corollary of Proposition 2 of {cite}`Bourbaki1989`).

% formalisation-note

The statements are formalised in Mathlib, in the files `Topology/Coherent.lean`, by Yury
Kudryashov, `Topology/LocalAtTarget.lean` and `Topology/Gluing.lean`, by Andrew
Yang, and `Topology/Sets/OpenCover.lean`, by David Loeffler.
