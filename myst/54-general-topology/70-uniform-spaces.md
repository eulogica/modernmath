(sec-uniform-spaces)=
# Uniform spaces

A uniformity on a set $X$ ({prf:ref}`def-uniform-structure`) says when two points of $X$ are close to each
other, in a way that can be compared at different points of $X$. It defines a topology, and uniform continuity,
completeness, and total boundedness are defined for it. This page describes uniformities by fundamental systems of
entourages ({prf:ref}`prop-entourage-bases`), the topology of a uniformity
({prf:ref}`prop-uniform-topology` and {prf:ref}`prop-uniform-separation`), the initial uniformities, which include
the uniformities of subspaces and products ({prf:ref}`prop-initial-uniformity`), and the uniform embeddings
({prf:ref}`prop-uniform-embeddings`).

A uniform space is a set with a uniformity, and it carries the topology of the uniformity. This topology need not be a
Hausdorff topology. Filters are defined in {prf:ref}`def-ultrafilter`. Pseudometric spaces carry the uniformity
of {prf:ref}`prop-metric-balls`(5), and topological groups carry the uniformities of
{prf:ref}`def-group-uniformities`. Subspaces and products of uniform spaces carry the uniformities of
{prf:ref}`def-initial-uniformity`.

:::{prf:definition} Relations, fundamental system of entourages
:label: def-entourage-base

Let $X$ be a set. For $A,B\subseteq X\times X$ put $A^{-1}=\{(y,x):(x,y)\in A\}$ and
$$
A\circ B=\{(x,z)\in X\times X:\text{there is }y\in X\text{ with }(x,y)\in B\text{ and }(y,z)\in A\},
$$
and put $A^1=A$ and $A^{n+1}=A\circ A^n$ for $n\ge1$. The set $A$ is *symmetric* if $A^{-1}=A$. For $x\in X$ and
$M\subseteq X$ put $A(x)=\{y\in X:(x,y)\in A\}$ and $A(M)=\bigcup_{x\in M}A(x)$. So $(A\circ B)(M)=A(B(M))$.

Let $\mathcal{U}$ be a uniformity on $X$. A *fundamental system of entourages* of $\mathcal{U}$ is a set
$\mathcal{B}\subseteq\mathcal{U}$ such that every entourage contains a set of $\mathcal{B}$.
:::

:::{prf:proposition} Fundamental systems of entourages
:label: prop-entourage-bases

1. Let $X$ be a set and $\mathcal{B}$ a nonempty set of subsets of $X\times X$. There is a uniformity on $X$ with
   the fundamental system of entourages $\mathcal{B}$ if and only if every set of $\mathcal{B}$ contains the diagonal and
   for all $V,V'\in\mathcal{B}$ there are $W_1,W_2,W_3\in\mathcal{B}$ with $W_1\subseteq V\cap V'$, $W_2\subseteq V^{-1}$,
   and $W_3\circ W_3\subseteq V$. This uniformity is then unique, and its entourages are the subsets of $X\times X$ that
   contain a set of $\mathcal{B}$.
1. Let $V$ be an entourage of a uniformity $\mathcal{U}$ and $n\ge1$. There is a symmetric entourage $W$ with
   $W^n\subseteq V$. In particular the symmetric entourages form a fundamental system of entourages. If $\mathcal{B}$ is
   a fundamental system of entourages, so is $\{W^n:W\in\mathcal{B}\}$.
1. Let $X$ and $Y$ be uniform spaces with fundamental systems of entourages $\mathcal{B}$ and $\mathcal{C}$. A map
   $f\colon X\to Y$ is uniformly continuous if and only if for every $V'\in\mathcal{C}$ there is $V\in\mathcal{B}$ with
   $(f(x),f(y))\in V'$ for all $(x,y)\in V$.

:::

:::{prf:proof}
(1) Let $\mathcal{B}$ be a fundamental system of entourages of a uniformity, and $V,V'\in\mathcal{B}$. Then $V\cap V'$
and $V^{-1}$ are entourages, and there is an entourage $W$ with $W\circ W\subseteq V$. Each of the three entourages
$V\cap V'$, $V^{-1}$, and $W$ contains a set of $\mathcal{B}$, and if $W_3\subseteq W$, then
$W_3\circ W_3\subseteq W\circ W\subseteq V$. Conversely, let $\mathcal{B}$ have the stated properties, and let
$\mathcal{U}$ be the set of the subsets of $X\times X$ that contain a set of $\mathcal{B}$. It is a filter, since
$\mathcal{B}$ is nonempty and the intersection of two sets of $\mathcal{B}$ contains a third one. The other properties
of a uniformity follow from the ones of $\mathcal{B}$. By definition, a uniformity with the fundamental system
$\mathcal{B}$ consists of the sets that contain a set of $\mathcal{B}$, so it is unique.

(2) There are entourages $V=V_0,V_1,V_2,\dots$ with $V_{k+1}\circ V_{k+1}\subseteq V_k$ for all $k$. For sets $A$ and
$B$ that contain the diagonal, $A\circ B$ contains $A$ and $B$, so $A^m\subseteq A^n$ for $m\le n$. By induction on
$j$ we have $V_k^{2^j}\subseteq V_{k-j}$ for $j\le k$, so $V_k^{2^k}\subseteq V$. Choose $k$ with $2^k\ge n$. Then
$W=V_k\cap V_k^{-1}$ is a symmetric entourage and $W^n\subseteq V_k^{2^k}\subseteq V$. The case $n=1$ shows that the
symmetric entourages form a fundamental system. If $\mathcal{B}$ is a fundamental system, there is $W'\in\mathcal{B}$
with $W'\subseteq W$, so $W'^n\subseteq V$, and $W'^n$ is an entourage because it contains $W'$.

(3) Let $f$ be uniformly continuous and $V'\in\mathcal{C}$. There is an entourage $V$ of $X$ such that
$(f(x),f(y))\in V'$ for all $(x,y)\in V$, and $V$ contains a set of $\mathcal{B}$. The converse holds since every
entourage of $Y$ contains a set of $\mathcal{C}$.
:::

:::{prf:proposition} Topology of a uniform space
:label: prop-uniform-topology

Let $X$ be a uniform space, $\mathcal{B}$ a fundamental system of entourages of $X$, and $A\subseteq X$.

1. For $x\in X$ the sets $V(x)$ with $V\in\mathcal{B}$ form a fundamental system of neighbourhoods of $x$. The
   interior of $A$ is the set of the points $x\in X$ with $V(x)\subseteq A$ for some $V\in\mathcal{B}$, and $A$ is open
   if and only if every point of $A$ has this property.
1. The closure of $A$ in $X$ is $\bigcap_{V\in\mathcal{B}}V(A)$. In particular, if $A$ is dense, then $V(A)=X$ for
   every entourage $V$. If the sets of $\mathcal{B}$ are symmetric, the closure of a set $M\subseteq X\times X$ in the
   product space $X\times X$ is $\bigcap_{V\in\mathcal{B}}V\circ M\circ V$.
1. Every entourage is a neighbourhood of the diagonal in $X\times X$. The entourages that are open and symmetric
   form a fundamental system of entourages, and so do the entourages that are closed and symmetric. The closures of the
   sets of $\mathcal{B}$ also form a fundamental system of entourages.

:::

:::{prf:proof}
(1) By definition of the topology the neighbourhoods of $x$ are the sets $V(x)$ for entourages $V$. If $W\subseteq V$,
then $W(x)\subseteq V(x)$. This gives the first claim. A point $x$ belongs to the interior of $A$ if and only if $A$
is a neighbourhood of $x$, and $A$ is open if and only if it is a neighbourhood of each of its points
({prf:ref}`prop-neighbourhoods`).

(2) By (1) and {prf:ref}`prop-closure`, a point $x$ belongs to $\overline{A}$ if and only if $V(x)$ meets $A$
for every entourage $V$, that is, if $x\in V^{-1}(A)$ for every entourage $V$. With $V$ also $V^{-1}$ runs through all
entourages, so $\overline{A}$ is the intersection of the sets $V(A)$ for all entourages $V$. As $W(A)\subseteq V(A)$
for $W\subseteq V$, it is enough to take the sets $V\in\mathcal{B}$. If $A$ is dense, all these sets are equal to $X$.

Let the sets of $\mathcal{B}$ be symmetric and $(x,y)\in X\times X$. For $V,V'\in\mathcal{B}$ there is
$W\in\mathcal{B}$ with $W\subseteq V\cap V'$, so the sets $V(x)\times V(y)$ with $V\in\mathcal{B}$ form a fundamental
system of neighbourhoods of $(x,y)$ ({prf:ref}`prop-product-topology`). Such a set meets $M$ if and only if
there is $(p,q)\in M$ with $(x,p)\in V$ and $(q,y)\in V$, that is, if $(x,y)\in V\circ M\circ V$.

(3) Let $V$ be an entourage and $W$ a symmetric entourage with $W^3\subseteq V$
({prf:ref}`prop-entourage-bases`). If $(x,y)\in W$, $p\in W(x)$, and $q\in W(y)$, then $(p,x)$, $(x,y)$, and
$(y,q)$ belong to $W$, so $(p,q)\in W^3$. So $W(x)\times W(y)\subseteq V$, and $W$ is contained in the interior of
$V$. Hence the interior $V_0$ of $V$ is an entourage. It contains the diagonal, so $V$ is a neighbourhood of the
diagonal. As the map $(x,y)\mapsto(y,x)$ is a homeomorphism of $X\times X$, the set $V_0\cap V_0^{-1}$ is an open
symmetric entourage, and it is contained in $V$. By (2), applied to the symmetric entourages, the closure of $W$ is
contained in $W\circ W\circ W\subseteq V$. It is a closed symmetric entourage. If $W'\in\mathcal{B}$ is contained in
$W$, the closure of $W'$ is contained in $V$.
:::

:::{prf:proposition} Separation in uniform spaces
:label: prop-uniform-separation

Let $X$ be a uniform space and let $N\subseteq X\times X$ be the intersection of all entourages.

1. Two points $x,y\in X$ are inseparable if and only if $(x,y)\in N$. For every $x\in X$ the closure of $\{x\}$ is
   $N(x)$.
1. The space $X$ is regular. It is a $T_0$ space if and only if it is a Hausdorff space, and if and only if $N$ is
   the diagonal of $X\times X$.
1. Let $X$ be a Hausdorff space, $V$ an entourage, and $S\subseteq X$ a set with $(x,y)\notin V$ for all $x,y\in S$
   with $x\ne y$. Then $S$ is closed in $X$.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-uniform-topology`(2), the closure of $\{x\}$ is the intersection of the sets $V(x)$,
which is $N(x)$. The set $N$ is symmetric, because $V^{-1}$ is an entourage for every entourage $V$. By
{prf:ref}`prop-inseparable-points`, $x$ and $y$ are inseparable if and only if $x\in N(y)$ and $y\in N(x)$,
that is, if $(x,y)\in N$.

(2) Let $x\in X$. By {prf:ref}`prop-uniform-topology` the sets $V(x)$ for closed entourages $V$ form a
fundamental system of neighbourhoods of $x$. Each of them is closed, as the inverse image of $V$ under the continuous
map $y\mapsto(x,y)$. So $X$ is regular ({prf:ref}`thm-regular-criteria`), and it is a $T_0$ space if and only if it
is a Hausdorff space ({prf:ref}`prop-regular-hierarchy`). It is a $T_0$ space if and only if inseparable points
are equal, that is, by (1), if $N$ is the diagonal.

(3) Let $x\in\overline{S}$, and let $W$ be a symmetric entourage with $W\circ W\subseteq V$. If $s,t\in W(x)\cap S$,
then $(s,t)\in W\circ W\subseteq V$, so $s=t$. As $x\in\overline{S}$, the set $W(x)\cap S$ has exactly one element
$s$. For every entourage $W'\subseteq W$ the set $W'(x)\cap S$ is nonempty and contained in $W(x)\cap S$, so
$s\in W'(x)$. Hence $(x,s)\in N$, and $x=s\in S$ by (2).
:::

:::{prf:definition} Finer uniformities, initial uniformity
:label: def-initial-uniformity

Let $X$ be a set. A uniformity $\mathcal{U}$ on $X$ is *finer* than a uniformity $\mathcal{U}'$ on $X$, and
$\mathcal{U}'$ is *coarser* than $\mathcal{U}$, if $\mathcal{U}'\subseteq\mathcal{U}$, that is, if the identity
map from $X$ with $\mathcal{U}$ to $X$ with $\mathcal{U}'$ is uniformly continuous.

Let $(f_i\colon X\to Y_i)_{i\in I}$ be a family of maps into uniform spaces. The *initial uniformity* on $X$ for
this family is the uniformity with the fundamental system of entourages that consists of the finite intersections of
the sets
$$
(f_i\times f_i)^{-1}(V)=\{(x,y)\in X\times X:(f_i(x),f_i(y))\in V\}\qquad\text{with }i\in I\text{ and }V\text{ an
entourage of }Y_i,
$$
where the intersection of no sets is $X\times X$. In particular:

1. For one map $f\colon X\to Y$ it is the *inverse image* under $f$ of the uniformity of $Y$. Its entourages
   are the sets that contain $(f\times f)^{-1}(V)$ for some entourage $V$ of $Y$.
1. For the inclusion of a subset $A$ of a uniform space $Y$ it is the uniformity *induced* on $A$. Its
   entourages are the sets $V\cap(A\times A)$ for entourages $V$ of $Y$.
1. For the projections of a product $X=\prod_{i\in I}Y_i$ of uniform spaces it is the *product uniformity*.
   For two factors it is the one of {prf:ref}`def-uniform-structure`.
1. If $(\mathcal{U}_i)_{i\in I}$ is a family of uniformities on $X$ and $f_i$ is the identity map to $X$ with
   $\mathcal{U}_i$, it is the *least upper bound* of the $\mathcal{U}_i$, that is, the coarsest uniformity that is
   finer than every $\mathcal{U}_i$.

:::

That these intersections form a fundamental system of entourages of a uniformity is part of
{prf:ref}`prop-initial-uniformity`(1).

:::{prf:proposition} Initial uniformities
:label: prop-initial-uniformity

Let $X$ be a set and $(f_i\colon X\to Y_i)_{i\in I}$ a family of maps into uniform spaces.

1. The initial uniformity on $X$ is a uniformity, and it is the coarsest one for which all maps $f_i$ are uniformly
   continuous. A map $g\colon Z\to X$ from a uniform space $Z$ is uniformly continuous for it if and only if $f_i\circ g$
   is uniformly continuous for every $i\in I$. In particular, a map into a product of uniform spaces is uniformly
   continuous if and only if all its components are.
1. The topology of the initial uniformity is the initial topology for the maps $f_i$ into the topological spaces
   $Y_i$. In particular, the topology of the uniformity induced on a subset is the subspace topology, and the topology of
   the product uniformity is the product topology.
1. For every $i\in I$ let $(g_{ij}\colon Y_i\to Z_{ij})_{j\in J_i}$ be a family of maps into uniform spaces such
   that $Y_i$ carries the initial uniformity for this family. Then the initial uniformity on $X$ for the maps $f_i$ is
   the initial uniformity for the maps $g_{ij}\circ f_i$ with $i\in I$ and $j\in J_i$.
1. If a uniformity $\mathcal{U}$ on $X$ is finer than a uniformity $\mathcal{U}'$, the topology of $\mathcal{U}$ is
   finer than the topology of $\mathcal{U}'$.

:::

:::{prf:proof}
(1) Write $f_i^{(2)}=f_i\times f_i$, and let $\mathcal{B}$ be the set of the finite intersections of the sets
$(f_i^{(2)})^{-1}(V)$. It contains $X\times X$, it is closed under finite intersections, and its sets contain the
diagonal. We have $((f_i^{(2)})^{-1}(V))^{-1}=(f_i^{(2)})^{-1}(V^{-1})$, so $B^{-1}\in\mathcal{B}$ for every
$B\in\mathcal{B}$. If $B=\bigcap_{k=1}^n(f_{i_k}^{(2)})^{-1}(V_k)$, choose entourages $W_k$ of $Y_{i_k}$ with
$W_k\circ W_k\subseteq V_k$. For $C=\bigcap_{k=1}^n(f_{i_k}^{(2)})^{-1}(W_k)$ we have $C\circ C\subseteq B$. So
$\mathcal{B}$ is a fundamental system of entourages of a uniformity ({prf:ref}`prop-entourage-bases`). A
uniformity on $X$ makes all maps $f_i$ uniformly continuous if and only if it contains all sets $(f_i^{(2)})^{-1}(V)$,
that is, if it contains $\mathcal{B}$. So the initial uniformity is the coarsest one with this property. The map $g$
is uniformly continuous if and only if $(g\times g)^{-1}(B)$ is an entourage of $Z$ for every $B\in\mathcal{B}$. As
the entourages of $Z$ form a filter, this holds if and only if $((f_i\circ g)\times(f_i\circ g))^{-1}(V)$ is an
entourage of $Z$ for every $i\in I$ and every entourage $V$ of $Y_i$.

(2) Let $x\in X$. For $B=\bigcap_{k=1}^n(f_{i_k}^{(2)})^{-1}(V_k)$ we have
$B(x)=\bigcap_{k=1}^nf_{i_k}^{-1}(V_k(f_{i_k}(x)))$, and the sets $V_k(f_{i_k}(x))$ are the neighbourhoods of
$f_{i_k}(x)$. So the neighbourhoods of $x$ for the initial uniformity are the sets that contain a finite intersection
of sets $f_i^{-1}(O)$ with $O$ an open neighbourhood of $f_i(x)$. These are the neighbourhoods of $x$ for the topology
generated by the sets $f_i^{-1}(O)$ with $O$ open in $Y_i$ ({prf:ref}`prop-generated-topology`), which is the
initial topology.

(3) By (1), a map $g$ from a uniform space to $X$ is uniformly continuous for the first uniformity if and only if
$g_{ij}\circ f_i\circ g$ is uniformly continuous for all $i$ and $j$, and this holds if and only if $g$ is uniformly
continuous for the second uniformity. Applied to the identity maps of $X$, this shows that each of the two
uniformities is finer than the other.

(4) The identity map from $X$ with $\mathcal{U}$ to $X$ with $\mathcal{U}'$ is uniformly continuous, so it is
continuous ({prf:ref}`def-uniform-structure`).
:::

:::{prf:definition} Uniform isomorphism, uniform embedding
:label: def-uniform-embedding

Let $X$ and $Y$ be uniform spaces and $f\colon X\to Y$ a map.

1. The map $f$ is a *uniform isomorphism* if it is bijective and $f$ and $f^{-1}$ are uniformly continuous.
1. The map $f$ is *uniformly inducing* if the uniformity of $X$ is the inverse image under $f$ of the
   uniformity of $Y$, that is, if the entourages of $X$ are the sets that contain $(f\times f)^{-1}(V)$ for some
   entourage $V$ of $Y$.
1. The map $f$ is a *uniform embedding* if it is uniformly inducing and injective.

:::

For example, a map $f$ of pseudometric spaces with $d(f(x),f(y))=d(x,y)$ for all $x$ and $y$ is uniformly inducing,
and the inclusion of a subspace of a uniform space is a uniform embedding.

:::{prf:proposition} Uniform embeddings
:label: prop-uniform-embeddings

Let $f\colon X\to Y$ and $g\colon Y\to Z$ be maps of uniform spaces.

1. A uniformly inducing map is uniformly continuous, and it is an inducing map of topological spaces. A uniform
   embedding is an embedding, and a uniform isomorphism is a homeomorphism. If $f$ is uniformly inducing and $X$ is a
   $T_0$ space, then $f$ is a uniform embedding.
1. If $g$ is uniformly inducing, then $f$ is uniformly continuous if and only if $g\circ f$ is uniformly
   continuous, and $f$ is uniformly inducing if and only if $g\circ f$ is uniformly inducing. If $f$ and $g$ are
   uniformly continuous and $g\circ f$ is uniformly inducing, then $f$ is uniformly inducing.
1. The map $f$ is a uniform embedding if and only if it defines a uniform isomorphism from $X$ onto the subspace
   $f(X)$ of $Y$. In particular, the uniform isomorphisms are the surjective uniform embeddings.
1. If $(f_i\colon X_i\to Y_i)_{i\in I}$ is a family of uniformly inducing maps, the map
   $\prod_{i\in I}X_i\to\prod_{i\in I}Y_i$, $(x_i)_i\mapsto(f_i(x_i))_i$, is uniformly inducing.

:::

:::{prf:proof}
(1) If $f$ is uniformly inducing, it is uniformly continuous and inducing by
{prf:ref}`prop-initial-uniformity`. Uniformly continuous maps are continuous, so uniform isomorphisms are
homeomorphisms. Let $f$ be uniformly inducing, $X$ a $T_0$ space, and $f(x)=f(y)$. Then $(x,y)\in(f\times f)^{-1}(V)$
for every entourage $V$ of $Y$, so $(x,y)$ belongs to all entourages of $X$, and $x=y$ by
{prf:ref}`prop-uniform-separation`(2).

(2) Let $g$ be uniformly inducing. The first equivalence is {prf:ref}`prop-initial-uniformity`(1). If $f$ is
uniformly inducing, so is $g\circ f$ by {prf:ref}`prop-initial-uniformity`(3). If $g\circ f$ is uniformly
inducing, it is uniformly continuous, so $f$ is uniformly continuous, and $f$ is uniformly inducing by the last claim.
To prove the last claim, let $V$ be an entourage of $X$. It contains $(f\times f)^{-1}((g\times g)^{-1}(W))$ for some
entourage $W$ of $Z$, and $(g\times g)^{-1}(W)$ is an entourage of $Y$ because $g$ is uniformly continuous.
Conversely, $(f\times f)^{-1}(V')$ is an entourage of $X$ for every entourage $V'$ of $Y$.

(3) The inclusion $\iota\colon f(X)\to Y$ is uniformly inducing. Let $f_0\colon X\to f(X)$ be the map with
$\iota\circ f_0=f$. By (2), $f$ is a uniform embedding if and only if $f_0$ is one. So we show that a bijective map
$h\colon X\to Y$ is uniformly inducing if and only if it is a uniform isomorphism. The map $h^{-1}$ is uniformly
continuous if and only if for every entourage $V$ of $X$ the set $(h\times h)(V)$ is an entourage of $Y$, that is, if
$V=(h\times h)^{-1}(V')$ for an entourage $V'$ of $Y$. Together with the uniform continuity of $h$ this says that the
entourages of $X$ are the sets $(h\times h)^{-1}(V')$. As $h$ is bijective, a set that contains such a set is again of
this form.

(4) Let $f$ be the product map. By {prf:ref}`prop-initial-uniformity`(3), the uniformity of $\prod_iX_i$ is the
initial uniformity for the maps $f_i\circ\mathrm{pr}_i$, and the inverse image under $f$ of the uniformity of
$\prod_iY_i$ is the initial uniformity for the maps $\mathrm{pr}_i\circ f=f_i\circ\mathrm{pr}_i$.
:::

:::{prf:example}
:label: ex-uniformities

Let $X$ be a set.

1. The set of all subsets of $X\times X$ that contain the diagonal is a uniformity, the *discrete uniformity*.
   It is the finest uniformity on $X$, its topology is the discrete topology, and every map from $X$ with the discrete
   uniformity to a uniform space is uniformly continuous. A uniformity is discrete if and only if the diagonal is an
   entourage.
1. The uniformity $\{X\times X\}$ is the coarsest uniformity on $X$. Its topology is the indiscrete topology, and
   every map from a uniform space to $X$ is uniformly continuous for it.
1. For a partition $\varpi=\{A_1,\dots,A_n\}$ of $X$ into finitely many sets let
   $V_\varpi=\bigcup_{k=1}^nA_k\times A_k$. The sets $V_\varpi$ form a fundamental system of entourages of a uniformity
   on $X$, because $V_\varpi\circ V_\varpi=V_\varpi=V_\varpi^{-1}$ and since the nonempty intersections of the sets of
   two partitions form a partition. Its topology is the discrete topology: for the partition of $X$ into $\{x\}$ and
   $X\setminus\{x\}$ we have $V_\varpi(x)=\{x\}$. If $X$ is infinite, no $V_\varpi$ is the diagonal, so this uniformity
   is strictly coarser than the discrete uniformity. Hence different uniformities can have the same topology.
1. Let $K$ be an ordered field and $d\colon X\times X\to K$ a map with $d(x,x)=0$, $d(x,y)=d(y,x)$, and
   $d(x,z)\le d(x,y)+d(y,z)$ for all $x,y,z\in X$. The sets $\{(x,y):d(x,y)<\varepsilon\}$ with $\varepsilon\in K$ and
   $\varepsilon>0$ form a fundamental system of entourages of a uniformity on $X$, since $d(x,z)<\varepsilon$ if
   $d(x,y)<\frac\varepsilon2$ and $d(y,z)<\frac\varepsilon2$. For $K=\mathbb{R}$ this is the uniformity of the
   pseudometric $d$. If $R$ is a commutative ring with an absolute value $|\cdot|\colon R\to K$, then $d(x,y)=|x-y|$ is
   such a map.
1. The map $x\mapsto x^3$ is a homeomorphism from $\mathbb{R}$ onto $\mathbb{R}$ that is not uniformly continuous
   for the uniformity of the metric $|x-y|$: for $x>0$ and $y=x+\frac1x$ we have $y^3-x^3>3x$.

:::

% history

Weil introduced uniform spaces. A note of 1936 announced the main results, for uniformities that
were described by systems of coverings (pp. 1003–1004 of {cite}`Weil1936`), and a memoir of 1937
developed the theory in another, equivalent form (notes to Section 8.1 of {cite}`Engelking1989`;
notes to Section 35, p. 316 of {cite}`Willard1970`). The memoir contains the topology of a
uniformity, the uniformly continuous maps and the uniform isomorphisms, and the subspaces and
products of uniform spaces (notes to Sections 8.1 and 8.2 of {cite}`Engelking1989`). Until then
the notions and results on uniformity were available only for metric spaces (Historical Note to
Chapter II, p. 217 of {cite}`Bourbaki1989`). L. W. Cohen, Graves, and Kurepa also studied notions
of uniformity in 1936 and 1937 (notes to Section 8.1 of {cite}`Engelking1989`).

Bourbaki gave the first systematic exposition of the theory in 1940 {cite:p}`Bourbaki1940`. In the
same year Tukey published an account in terms of coverings, with axioms that are easier to use
than those of Weil's note (Chapter VI, §2, p. 55 of {cite}`Tukey1940`; notes to Section 8.1 of
{cite}`Engelking1989`). Tukey used open coverings, where Weil's memoir has neighbourhoods of the
diagonal, and credited the majority of the results to Weil (Chapter VI, §10, pp. 69–70 of
{cite}`Tukey1940`). In 1948 Bourbaki described uniformities by families of pseudometrics ({cite}`Bourbaki1948`; notes to
Section 8.1 of {cite}`Engelking1989`).

The text follows Bourbaki (Chapter II, §§1–2 of {cite}`Bourbaki1989`), where a uniformity is a
filter of entourages, as in {prf:ref}`def-uniform-structure`, with Kelley (Chapter 6 of
{cite}`Kelley1975`) and Engelking (Sections 8.1 and 8.2 of {cite}`Engelking1989`). In Engelking's
book the entourages are symmetric and their intersection is the diagonal, so all uniform spaces
there are Hausdorff spaces.

% formalisation-note

Most of the statements are formalised in Mathlib, in the folder `Topology/UniformSpace`: in the files
`Defs.lean` and `Basic.lean` (by Johannes Hölzl, Mario Carneiro, and Patrick Massot),
`Separation.lean` (by Johannes Hölzl, Patrick Massot, and Yury Kudryashov), `Pi.lean` (by Patrick Massot),
`UniformEmbedding.lean` (by Johannes Hölzl, Sébastien Gouëzel, and Patrick Massot), `Equiv.lean` (by Johannes
Hölzl, Patrick Massot, Sébastien Gouëzel, Zhouhang Zhou, Reid Barton, and Anatole Dedecker), `DiscreteUniformity.lean` (by Johannes
Hölzl, Mario Carneiro, Antoine Chambert-Loir, and María Inés de Frutos Fernández), `OfFun.lean` (by Yury Kudryashov),
and `AbsoluteValue.lean` (by Patrick Massot).
