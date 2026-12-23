(sec-cliques-and-independent-sets)=
# Cliques, independent sets, and vertex covers

A clique of a graph is a set of vertices any two of which are adjacent, and an independent set is a set of
vertices no two of which are adjacent. If the vertices are people and the edges join people who know each other,
a clique is a group in which everybody knows everybody else, and an independent set is a group of strangers. A
vertex cover is a set of vertices that contains an end of every edge. This page treats the largest cliques, the
largest independent sets, and the smallest vertex covers of a graph, and shows how they are related.

This page contains the following statements.

* {prf:ref}`def-graph-clique`: cliques, independent sets, and triangles.
* {prf:ref}`prop-clique-complement`: cliques and the complement of a graph.
* {prf:ref}`prop-clique-complete-subgraph`: cliques and complete subgraphs.
* {prf:ref}`prop-clique-number`: bounds for the clique number.
* {prf:ref}`prop-triangle-free-neighbourhoods`: neighbours in a graph without triangles.
* {prf:ref}`def-vertex-cover`: vertex covers.
* {prf:ref}`prop-vertex-cover-complement`: vertex covers and independent sets.
* {prf:ref}`prop-vertex-cover-number`: bounds for the vertex cover number.

Graphs, their complements, and complete and edgeless graphs are defined in {prf:ref}`def-graph`, and
subgraphs in {prf:ref}`def-subgraph`. Graphs may be infinite unless we say that they are finite.

:::{prf:definition} Clique, independent set
:label: def-graph-clique

Let $G$ be a graph. A *clique* of $G$ is a set of vertices any two different elements of which are
adjacent. An *independent set* of $G$ is a set of vertices no two elements of which are adjacent. A
*triangle* is a clique with three elements.

Let $G$ be finite. The *clique number* $\omega(G)$ is the largest number of elements of a clique of $G$,
and the *independence number* $\alpha(G)$ is the largest number of elements of an independent set of $G$.
:::

The empty set and the sets with one element are cliques and independent sets. Every subset of a clique is a
clique, and every subset of an independent set is an independent set. A clique with $\omega(G)$ elements is not
contained in a larger clique, but a clique that is not contained in a larger one can have fewer than $\omega(G)$
elements. An example is the clique $\{c,d\}$ in the graph with the vertices $a$, $b$, $c$, and $d$ and the edges
$ab$, $ac$, $bc$, and $cd$.

:::{prf:proposition} Cliques of the complement
:label: prop-clique-complement

Let $G$ be a graph. The cliques of $G$ are the independent sets of $\overline{G}$, and the independent sets of
$G$ are the cliques of $\overline{G}$. So $\omega(G)=\alpha(\overline{G})$ and $\alpha(G)=\omega(\overline{G})$
if $G$ is finite.
:::

:::{prf:proof}
Two different vertices are adjacent in $\overline{G}$ if and only if they are not adjacent in $G$.
:::

:::{prf:proposition} Cliques and complete subgraphs
:label: prop-clique-complete-subgraph

Let $G$ be a graph and let $n\in\mathbb{N}$.

1. A set $U$ of vertices is a clique of $G$ if and only if the induced subgraph $G[U]$ is complete.
1. There is a clique of $G$ with $n$ elements if and only if $G$ has a subgraph that is a complete graph with
   $n$ vertices.
1. An injective homomorphism from $G$ to a graph $H$ sends cliques of $G$ to cliques of $H$. So if such a
   homomorphism exists and $G$ and $H$ are finite, then $\omega(G)\leq\omega(H)$.
1. The graph $G$ has a triangle if and only if it has a cycle of length $3$.
:::

:::{prf:proof}
(1) This is clear from the definitions.

(2) If $U$ is a clique with $n$ elements, $G[U]$ is a complete graph with $n$ vertices. Conversely, the vertices
of a complete subgraph of $G$ form a clique of $G$, because the edges of the subgraph are edges of $G$.

(3) A homomorphism sends adjacent vertices to adjacent vertices. If it is injective, the image of a clique has
as many elements as the clique.

(4) If $\{u,v,w\}$ is a triangle, $(u,v,w,u)$ is a cycle. Conversely, if $(u,v,w,u)$ is a cycle, then $u$, $v$,
and $w$ are pairwise different and pairwise adjacent.
:::

:::{prf:proposition} Bounds for the clique number
:label: prop-clique-number

Let $G$ be a finite graph with $n$ vertices, and let $n\geq1$.

1. We have $1\leq\omega(G)\leq n$.
1. We have $\omega(G)=n$ if and only if $G$ is complete.
1. We have $\omega(G)=1$ if and only if $G$ is edgeless.
:::

:::{prf:proof}
A set with one vertex is a clique, and no clique has more than $n$ elements. The only set with $n$ vertices is
$V(G)$, and it is a clique if and only if $G$ is complete. There is a clique with two elements if and only if
$G$ has an edge.
:::

By {prf:ref}`prop-clique-complement` the same bounds hold for the independence number: we have
$1\leq\alpha(G)\leq n$, with $\alpha(G)=n$ if and only if $G$ is edgeless, and $\alpha(G)=1$ if and only if $G$
is complete.

:::{prf:proposition} Neighbours in a graph without triangles
:label: prop-triangle-free-neighbourhoods

Let $G$ be a graph without triangles. Then the set $N(v)$ of the neighbours of $v$ is independent for every
vertex $v$.
:::

:::{prf:proof}
If two neighbours $u$ and $w$ of $v$ were adjacent, $\{u,v,w\}$ would be a triangle.
:::

So $d(v)\leq\alpha(G)$ for every vertex $v$ of a finite graph $G$ without triangles. A finite graph without
triangles in which some vertex has a large degree has a large independent set.

:::{prf:definition} Vertex cover
:label: def-vertex-cover

Let $G$ be a graph. A *vertex cover* of $G$ is a set $U$ of vertices such that every edge of $G$ has an end
in $U$. If $G$ is finite, the *vertex cover number* $\tau(G)$ is the least number of elements of a vertex
cover of $G$.
:::

The set $V(G)$ is a vertex cover, and a set of vertices that contains a vertex cover is a vertex cover.

:::{prf:proposition} Vertex covers and independent sets
:label: prop-vertex-cover-complement

Let $G$ be a graph. A set $U$ of vertices is a vertex cover of $G$ if and only if $V(G)\setminus U$ is an
independent set. If $G$ is finite with $n$ vertices, then

$$
\alpha(G)+\tau(G)=n.
$$
:::

:::{prf:proof}
The set $U$ is a vertex cover if and only if no edge has both ends in $V(G)\setminus U$, which means that this
set is independent. Let $G$ be finite. If $U$ is a vertex cover with $\tau(G)$ elements, its complement is an
independent set with $n-\tau(G)$ elements, so $n-\tau(G)\leq\alpha(G)$. If $A$ is an independent set with
$\alpha(G)$ elements, its complement is a vertex cover with $n-\alpha(G)$ elements, so
$\tau(G)\leq n-\alpha(G)$.
:::

:::{prf:proposition} Bounds for the vertex cover number
:label: prop-vertex-cover-number

Let $G$ be a finite graph with $n$ vertices, and let $n\geq1$.

1. We have $\tau(G)=0$ if and only if $G$ is edgeless.
1. We have $\tau(G)\leq n-1$, and equality holds if $G$ is complete.
1. We have $\tau(G)\leq|E(G)|$.
1. If there is an injective homomorphism from $G$ to a finite graph $H$, then $\tau(G)\leq\tau(H)$.
:::

:::{prf:proof}
(1) The empty set is a vertex cover if and only if there are no edges.

(2) Let $v$ be a vertex. Every edge has an end that is different from $v$, so $V(G)\setminus\{v\}$ is a vertex
cover. Suppose that $G$ is complete, and let $U$ be a set of vertices with fewer than $n-1$ elements. There are
two different vertices that do not belong to $U$, and the edge that joins them has no end in $U$. So $U$ is not
a vertex cover.

(3) If we choose an end of every edge, the chosen vertices form a vertex cover.

(4) Let $f$ be the homomorphism and let $U$ be a vertex cover of $H$ with $\tau(H)$ elements. If $vw$ is an edge
of $G$, then $f(v)f(w)$ is an edge of $H$, so $f(v)\in U$ or $f(w)\in U$. So $f^{-1}(U)$ is a vertex cover of
$G$, and it has at most $\tau(H)$ elements because $f$ is injective.
:::

By {prf:ref}`prop-clique-number` and {prf:ref}`prop-vertex-cover-complement` the equality $\tau(G)=n-1$ holds
only if $G$ is complete.

% history

Independent sets are also called stable sets (Section 1.1 of {cite}`Diestel2025`). This is the word used in the
*Handbook of combinatorics*, which calls the largest number of elements of a stable set the stability
number (Chapter 1, Section 4.2 of {cite}`HandbookCombinatorics1995`). The relation $\alpha(G)+\tau(G)=n$ is one of
two relations that the *Handbook* calls the Gallai identities, with a reference to a paper of Gallai of
1959. The other one is the same relation for sets of edges: if a finite graph with $n$ vertices has no isolated
vertex, then $n$ is the sum of the largest number of edges no two of which have a common end and of the least
number of edges that together contain every vertex (Chapter 3, Proposition 1.2 of {cite}`HandbookCombinatorics1995`).

% formalisation-note

The results of this page are formalised in Mathlib in the folder `Mathlib/Combinatorics/SimpleGraph`:
cliques and independent sets in the file `Clique.lean` by Yaël Dillies and Bhavik Mehta, and vertex
covers in `VertexCover.lean` by Vlad Tsyrklevich. The relation $\alpha(G)+\tau(G)=n$ is not stated there.
