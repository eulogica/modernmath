(sec-trees-and-forests)=
# Trees and forests

A tree is a connected graph without cycles, and a forest is a graph without cycles, so that its components are
trees. Trees are the most economical connected graphs: every edge is needed, and any two vertices are joined by
exactly one path. Every connected graph contains a tree with the same vertices. This page proves these facts,
and it shows that a finite tree has one vertex more than it has edges.

This page contains the following statements.

* {prf:ref}`def-graph-tree`: forests, trees, leaves, and spanning trees.
* {prf:ref}`prop-forest-characterisations`: characterisations of forests.
* {prf:ref}`thm-tree-characterisations`: characterisations of trees.
* {prf:ref}`thm-spanning-trees`: spanning trees and maximal forests.
* {prf:ref}`cor-forest-bipartite`: forests are bipartite.
* {prf:ref}`prop-tree-leaves`: a finite tree has leaves.
* {prf:ref}`thm-forest-number-of-edges`: the number of edges of a forest.
* {prf:ref}`cor-tree-number-of-edges`: trees and the number of edges.

Cycles are defined in {prf:ref}`def-graph-cycle`, and connected graphs and components in
{prf:ref}`def-connected-graph`. Graphs may be infinite unless we say that they are finite. The trees of
finite sequences in {prf:ref}`def-tree` are a different notion. But every nonempty set of this kind
becomes a tree in the sense of this page if every nonempty sequence in it is joined to the sequence without the
last term.

:::{prf:definition} Forest, tree, leaf, spanning tree
:label: def-graph-tree

A *forest*, or *acyclic graph*, is a graph that has no cycle. A *tree* is a connected forest. A
*leaf* of a tree is a vertex of degree $1$. A *spanning tree* of a graph $G$ is a spanning subgraph of
$G$ that is a tree.
:::

A graph is a forest if and only if its components are trees, because all the vertices of a cycle belong to the
same component. Every subgraph of a forest is a forest. The graph with one vertex is a tree. The trees of
{prf:ref}`def-serre-graph` are the same as the trees of this page, except that every edge appears there
with both orientations: loops and multiple edges are circuits, so these trees have none.

:::{prf:proposition} Characterisations of forests
:label: prop-forest-characterisations

For a graph $G$ the following are equivalent.

1. $G$ is a forest.
1. Every edge of $G$ is a bridge.
1. For any two vertices $v$ and $w$ there is at most one path from $v$ to $w$.
:::

:::{prf:proof}
By {prf:ref}`prop-bridge` an edge is a bridge if and only if it does not lie on a cycle, so (1) and (2)
are equivalent. If there are two different paths from $v$ to $w$, there is a cycle by
{prf:ref}`prop-finding-cycles`, so (1) implies (3). If $(v_0,\dots,v_n)$ is a cycle, then $(v_0,v_1)$ and
$(v_n,v_{n-1},\dots,v_1)$ are paths from $v_0=v_n$ to $v_1$. They are different because the second one has
length $n-1\geq2$. So (3) implies (1).
:::

:::{prf:theorem} Characterisations of trees
:label: thm-tree-characterisations

For a graph $T$ with at least one vertex the following are equivalent.

1. $T$ is a tree.
1. For any two vertices $v$ and $w$ there is exactly one path from $v$ to $w$.
1. $T$ is connected, and $T-e$ is not connected for any edge $e$ of $T$.
1. $T$ has no cycle, and $T+vw$ has a cycle for any two different vertices $v$ and $w$ that are not adjacent.
:::

:::{prf:proof}
Since $T$ has a vertex, it is connected if and only if there is at least one path between any two vertices, by
{prf:ref}`prop-walk-contains-path`. So (1) and (2) are equivalent by
{prf:ref}`prop-forest-characterisations`. If $T$ is connected, $T-e$ is not connected if and only if $e$
is a bridge, by {prf:ref}`prop-bridge`. So (1) and (3) are equivalent, again by
{prf:ref}`prop-forest-characterisations`.

Suppose that $T$ is a tree and that $v$ and $w$ are different and not adjacent. Let $(v_0,\dots,v_n)$ be the
path from $v$ to $w$. Then $n\geq2$, and $(v_0,\dots,v_n,v_0)$ is a cycle in $T+vw$. So (1) implies (4). Suppose
that (4) holds, and let $v$ and $w$ be different vertices that are not adjacent. The graph $T+vw$ has a cycle,
and $vw$ is an edge of this cycle, because $T$ has no cycle. By {prf:ref}`prop-bridge` the edge $vw$ is
not a bridge of $T+vw$, so $v$ and $w$ are joined in $T$. Hence $T$ is connected, and (4) implies (1).
:::

So trees are the minimal connected graphs and the maximal graphs without cycles on a given nonempty set of
vertices.

:::{prf:theorem} Spanning trees
:label: thm-spanning-trees

Let $G$ be a graph and let $H$ be a spanning subgraph of $G$ that is a forest.

1. The forest $H$ is maximal among the spanning subgraphs of $G$ that are forests if and only if the
   components of $H$ have the same vertex sets as the components of $G$.
1. There is a forest $F$ with $E(H)\subseteq E(F)\subseteq E(G)$ and $V(F)=V(G)$ whose components have the
   same vertex sets as the components of $G$.

In particular, if $G$ is connected, every spanning subgraph of $G$ without cycles is contained in a spanning
tree of $G$, and $G$ has a spanning tree.
:::

:::{prf:proof}
(1) Suppose that the components of $H$ and $G$ have the same vertex sets, and let $F$ be a spanning subgraph of
$G$ with $E(H)\subsetneq E(F)$. Let $vw$ be an edge of $F$ that is not an edge of $H$. The vertices $v$ and $w$
belong to the same component of $G$, so there is a path $(v_0,\dots,v_n)$ from $v$ to $w$ in $H$ by
{prf:ref}`prop-walk-contains-path`. We have $n\geq2$ because $vw$ is not an edge of $H$. So
$(v_0,\dots,v_n,v_0)$ is a cycle in $F$, and $F$ is not a forest. Hence $H$ is maximal.

Conversely, suppose that $H$ is maximal, and let $vw$ be an edge of $G$ that is not an edge of $H$. Then $H+vw$
has a cycle, and $vw$ is one of its edges because $H$ is a forest. By {prf:ref}`prop-bridge` the edge
$vw$ is not a bridge of $H+vw$, so $v$ and $w$ are joined in $H$. So the ends of every edge of $G$ are joined in
$H$, and the same holds for the ends of every walk in $G$. So the same vertices are joined in $G$ and in $H$.

(2) Let $\mathcal{F}$ be the set of the spanning subgraphs $F$ of $G$ that are forests with
$E(H)\subseteq E(F)$, ordered by the inclusion of the sets of edges. Let $\mathcal{C}$ be a nonempty chain in
$\mathcal{F}$, and let $F$ be the spanning subgraph whose set of edges is the union of the sets of edges of the
members of $\mathcal{C}$. A cycle in $F$ has finitely many edges, so they would all be edges of one member of
$\mathcal{C}$, which is impossible. So $F\in\mathcal{F}$. By Zorn's lemma ({prf:ref}`thm-zorn-lemma`)
$\mathcal{F}$ has a maximal element. It is maximal among all the spanning subgraphs of $G$ that are forests, and
the assertion follows from (1).

If $G$ is connected, the forest $F$ in (2) has exactly one component by {prf:ref}`prop-graph-components`,
so it is a tree. The spanning subgraph without edges is a forest, so there is a spanning tree.
:::

:::{prf:corollary} Forests are bipartite
:label: cor-forest-bipartite

Every forest is a bipartite graph.
:::

:::{prf:proof}
A forest has no cycle, so it has no cycle of odd length, and it is bipartite by
{prf:ref}`thm-bipartite-odd-cycles`.
:::

:::{prf:proposition} Leaves of a finite tree
:label: prop-tree-leaves

Let $T$ be a finite tree with at least two vertices.

1. $T$ has at least two leaves.
1. If $v$ is a leaf of $T$, then $T-v$ is a tree.
:::

:::{prf:proof}
(1) Let $(v_0,\dots,v_n)$ be a path in $T$ of the greatest possible length, which exists by (3) of
{prf:ref}`prop-walk-contains-path`. We have $n\geq1$, because $T$ is connected and has two different
vertices. Suppose that $v_0$ has a neighbour $u\neq v_1$. If $u$ is not a vertex of the path, then
$(u,v_0,\dots,v_n)$ is a longer path. If $u=v_j$ with $j\geq2$, then $(v_0,\dots,v_j,v_0)$ is a cycle. Both are
impossible, so $v_0$ is a leaf. In the same way $v_n$ is a leaf, and $v_0\neq v_n$.

(2) The graph $T-v$ has at least one vertex and no cycle. Let $u$ and $w$ be vertices of $T-v$. The path from
$u$ to $w$ in $T$ does not contain $v$, because a vertex of a path that is not one of its ends has at least two
neighbours. So $u$ and $w$ are joined in $T-v$.
:::

By the proposition, statements on finite trees can be proved by induction on the number of vertices. An infinite
tree need not have leaves: in the graph with vertex set $\mathbb{Z}$ in which $n$ is adjacent to $n+1$ for every
$n\in\mathbb{Z}$, every vertex has degree $2$.

:::{prf:theorem} Number of edges of a forest
:label: thm-forest-number-of-edges

A finite forest with $n$ vertices and $c$ components has $n-c$ edges.
:::

:::{prf:proof}
We use induction on the number $m$ of edges. If $m=0$, every vertex is a component, so $c=n$. Let $m\geq1$ and
let $e$ be an edge of the forest $F$. It is a bridge by {prf:ref}`prop-forest-characterisations`, so the
forest $F-e$ has $c+1$ components by {prf:ref}`prop-bridge`. By induction $m-1=n-(c+1)$, so $m=n-c$.
:::

:::{prf:corollary} Trees and the number of edges
:label: cor-tree-number-of-edges

Let $G$ be a finite graph with $n\geq1$ vertices.

1. Any two of the following conditions imply the third one: $G$ is connected; $G$ is a forest; $G$ has
   exactly $n-1$ edges. So a tree with $n$ vertices has $n-1$ edges.
1. If $G$ has at least $n$ edges, then $G$ has a cycle.
:::

:::{prf:proof}
Let $c$ be the number of components of $G$, so that $c\geq1$. If $G$ is a forest, it has $n-c\leq n-1$ edges by
{prf:ref}`thm-forest-number-of-edges`. This shows (2). It also shows that a forest has exactly $n-1$ edges if
and only if $c=1$, that is, if and only if it is connected ({prf:ref}`prop-graph-components`). Finally,
let $G$ be connected with exactly $n-1$ edges, and suppose that it has a cycle. If $e$ is an edge of the cycle,
$G-e$ is connected by {prf:ref}`prop-bridge`, and it has $n-2$ edges. This contradicts
{prf:ref}`cor-connected-number-of-edges`.
:::

% history

The word *tree* was first used in print by Cayley in 1857. The notion had been used without a name ten
years earlier by von Staudt and by Kirchhoff (Chapter 44, Section 5 of {cite}`HandbookCombinatorics1995`). Cayley's
trees have a root. They describe the terms that arise when several differential operators are applied one after
the other, and he counts the trees with a given number of branches {cite:p}`Cayley1857`. Jordan studied trees in
1869, as the systems of points and edges that fall apart as soon as one edge is cut, and he showed that each of
them has a centre, which is a vertex or an edge and is preserved by all its symmetries
(nos. 3–5 of {cite}`Jordan1869`).

According to the *Handbook of combinatorics*, the formula for the number of edges of a forest was first
noted by Listing in 1862 (Chapter 1, Section 1.4 of {cite}`HandbookCombinatorics1995`). The theorem on the
characterisations of trees and the proof that a connected graph with $n$ vertices is a tree if and only if it
has $n-1$ edges are in Diestel's book (Section 1.5 of {cite}`Diestel2025`).

% formalisation-note

The results of this page are formalised in Mathlib in the file
`Mathlib/Combinatorics/SimpleGraph/Acyclic.lean` by Kyle Miller and Snir Broshi. The minimal connected
graphs and the maximal graphs without cycles are taken there with respect to the order in which $G\leq H$ if
every edge of $G$ is an edge of $H$.
