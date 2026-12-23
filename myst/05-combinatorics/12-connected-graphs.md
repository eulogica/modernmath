(sec-connected-graphs)=
# Connected graphs

A graph is connected if one can walk from every vertex to every other one. A graph that is not connected falls
apart into connected pieces, its components. This page treats connected graphs and components, the edges whose
removal destroys the connection between their ends, which are called bridges, and graphs that stay connected
when fewer than $k$ edges are removed.

This page contains the following statements.

* {prf:ref}`def-connected-graph`: connected graphs and components.
* {prf:ref}`prop-graph-components`: basic properties of components.
* {prf:ref}`prop-connected-boundary`: a graph is connected if and only if edges leave every proper
  nonempty set of vertices.
* {prf:ref}`prop-connected-union`: unions of connected sets of vertices.
* {prf:ref}`prop-connected-or-complement`: a graph or its complement is connected.
* {prf:ref}`prop-connected-enumeration`: a finite connected graph can be built up vertex by vertex.
* {prf:ref}`cor-connected-number-of-edges`: the least number of edges of a connected graph.
* {prf:ref}`def-bridge`: bridges.
* {prf:ref}`prop-bridge`: bridges are the edges that do not lie on a cycle.
* {prf:ref}`def-edge-connectivity`: $k$-edge-connected graphs.
* {prf:ref}`prop-edge-connectivity`: their basic properties.

Graphs, subgraphs, and the notation $G[U]$, $G-v$, and $G-F$ are defined in {prf:ref}`def-graph`
and {prf:ref}`def-subgraph`, and walks and paths in {prf:ref}`def-graph-walk`. Graphs may be infinite unless we
say that they are finite.

:::{prf:definition} Connected graph, component
:label: def-connected-graph

Let $G$ be a graph. Two vertices $v$ and $w$ are *joined* in $G$ if there is a walk from $v$ to $w$. This
is an equivalence relation on $V(G)$, by the walks of length $0$ and by reversing and concatenating walks. A
*component* of $G$ is a subgraph $G[C]$ for an equivalence class $C$ of this relation.

The graph $G$ is *connected* if it has at least one vertex and any two vertices are joined. A set $U$ of
vertices is connected in $G$ if $G[U]$ is connected.
:::

By {prf:ref}`prop-walk-contains-path` two vertices are joined if and only if there is a path from one to
the other. The graph without vertices is not connected and has no components.

:::{prf:proposition} Components
:label: prop-graph-components

Let $G$ be a graph.

1. The set $V(G)$ is the disjoint union of the vertex sets of the components of $G$, and every edge of $G$ is
   an edge of exactly one component.
1. The vertex sets of the components are the maximal connected sets of vertices of $G$. So $G$ is connected
   if and only if it has exactly one component.
1. If $f$ is a surjective homomorphism from $G$ to a graph $H$ and $G$ is connected, then $H$ is connected.
   In particular, a graph that has a connected spanning subgraph is connected.
:::

:::{prf:proof}
(1) The equivalence classes form a partition of $V(G)$. The ends of an edge are joined, so they belong to the
same class.

(2) Let $C$ be an equivalence class. All the vertices of a walk in $G$ that starts in $C$ belong to $C$, so this
walk is a walk in $G[C]$, and $G[C]$ is connected. Let $U$ be a connected set of vertices. Then $U\neq\emptyset$
and any two elements of $U$ are joined in $G$, so $U$ is contained in one class $C$. So the classes are the
maximal connected sets. The graph $G$ is connected if and only if there is exactly one class.

(3) Let $x,y\in V(H)$, and let $x=f(v)$ and $y=f(w)$. The image of a walk from $v$ to $w$ is a walk from $x$ to
$y$ by {prf:ref}`prop-walk-homomorphism`. If $G$ is a spanning subgraph of $H$, the identity map of
$V(G)$ is a surjective homomorphism from $G$ to $H$.
:::

:::{prf:proposition} Edges that leave a set
:label: prop-connected-boundary

A graph $G$ with at least one vertex is connected if and only if for every set $U$ of vertices with
$\emptyset\neq U\neq V(G)$ there is an edge with one end in $U$ and the other end in $V(G)\setminus U$.
:::

:::{prf:proof}
Suppose that $G$ is connected, and let $(v_0,\dots,v_n)$ be a walk with $v_0\in U$ and $v_n\notin U$. If $i$ is
the least index with $v_i\notin U$, then $i\geq1$, and $v_{i-1}v_i$ is an edge as required. Conversely, suppose
that the condition holds and let $C$ be the vertex set of a component. By (1) of
{prf:ref}`prop-graph-components` no edge has exactly one end in $C$. So $C=V(G)$, and $G$ is connected.
:::

:::{prf:proposition} Unions of connected sets
:label: prop-connected-union

Let $G$ be a graph and let $\mathcal{U}$ be a nonempty family of connected sets of vertices of $G$ such that
$U\cap U'\neq\emptyset$ for all $U,U'\in\mathcal{U}$. Then the union of the members of $\mathcal{U}$ is
connected.
:::

:::{prf:proof}
Let $W$ be the union, and let $v\in U\in\mathcal{U}$ and $w\in U'\in\mathcal{U}$. Choose $u\in U\cap U'$. There
are walks from $v$ to $u$ in $G[U]$ and from $u$ to $w$ in $G[U']$. Both are walks in $G[W]$, and so is their
concatenation. Since the members of $\mathcal{U}$ are nonempty and $\mathcal{U}\neq\emptyset$, we have
$W\neq\emptyset$.
:::

:::{prf:proposition} A graph or its complement is connected
:label: prop-connected-or-complement

Let $G$ be a graph with at least one vertex. If $G$ is not connected, its complement $\overline{G}$ is
connected, and any two vertices are joined in $\overline{G}$ by a walk of length at most $2$.
:::

:::{prf:proof}
Let $v$ and $w$ be different vertices. If they belong to different components of $G$, they are not adjacent in
$G$ by {prf:ref}`prop-graph-components`, so they are adjacent in $\overline{G}$. If they belong to the
same component, there is a vertex $u$ in another component, because $G$ is not connected. Then $u$ is adjacent
in $\overline{G}$ to $v$ and to $w$, and $(v,u,w)$ is a walk in $\overline{G}$.
:::

:::{prf:proposition} Building up a connected graph
:label: prop-connected-enumeration

Let $G$ be a finite connected graph with $n$ vertices, and let $v$ be a vertex. There is an enumeration
$v_1,\dots,v_n$ of the vertices of $G$ without repetitions such that $v_1=v$ and the set $\{v_1,\dots,v_i\}$ is
connected for $1\leq i\leq n$. If $n\geq2$, the graph $G-v_n$ is connected.
:::

:::{prf:proof}
Let $v_1=v$. If $i<n$ and $v_1,\dots,v_i$ are chosen, {prf:ref}`prop-connected-boundary` for
$U=\{v_1,\dots,v_i\}$ gives an edge $uw$ with $u\in U$ and $w\notin U$, and we choose $v_{i+1}=w$. Every element
of $U$ is joined to $u$ in $G[U]$ and $u$ is adjacent to $w$, so $U\cup\{w\}$ is connected. We have
$G-v_n=G[\{v_1,\dots,v_{n-1}\}]$.
:::

So every finite connected graph with at least two vertices has a vertex whose removal leaves a connected graph.
As $v_1$ is arbitrary, there are at least two vertices with this property.

:::{prf:corollary} Number of edges of a connected graph
:label: cor-connected-number-of-edges

A finite connected graph with $n$ vertices has at least $n-1$ edges.
:::

:::{prf:proof}
Let $v_1,\dots,v_n$ be as in {prf:ref}`prop-connected-enumeration`. For $2\leq i\leq n$ the graph
$G[\{v_1,\dots,v_i\}]$ is connected and has more than one vertex, so $v_i$ has a neighbour in it. Hence there is
an edge $e_i=v_jv_i$ with $j<i$. The edges $e_2,\dots,e_n$ are pairwise different, because $i$ is the larger of
the two indices of the ends of $e_i$.
:::

The connected graphs with $n$ vertices and exactly $n-1$ edges are the trees
({prf:ref}`cor-tree-number-of-edges`).

:::{prf:definition} Bridge
:label: def-bridge

An edge $e=vw$ of a graph $G$ is a *bridge* of $G$ if $v$ and $w$ are not joined in $G-e$.
:::

:::{prf:proposition} Characterisation of bridges
:label: prop-bridge

Let $e=vw$ be an edge of a graph $G$.

1. The edge $e$ is a bridge if and only if $e$ is an edge of every walk from $v$ to $w$, and also if and only
   if $e$ is not an edge of any cycle.
1. If $e$ is not a bridge, the components of $G-e$ have the same vertex sets as the components of $G$.
1. Suppose that $e$ is a bridge, and let $C$ be the vertex set of the component of $G$ that contains $e$.
   Then $C$ is the union of the vertex sets of two different components of $G-e$, one of which contains $v$ and
   the other one $w$. The other components of $G$ are components of $G-e$.

In particular, if $G$ is connected, then $G-e$ is connected if and only if $e$ is not a bridge.
:::

:::{prf:proof}
(1) The walks in $G-e$ are the walks in $G$ that do not have $e$ as an edge, and this gives the first
equivalence. If $e$ is not a bridge, there is a path $(v_0,\dots,v_n)$ from $v$ to $w$ in $G-e$ by
{prf:ref}`prop-walk-contains-path`. We have $n\geq2$, because $v\neq w$ and $vw$ is not an edge of $G-e$.
So $(v_0,\dots,v_n,v_0)$ is a cycle in $G$, and $e$ is one of its edges. Conversely, let $e$ be an edge of a
cycle. After changing its starting point and its direction, the cycle is $(v_0,v_1,\dots,v_n)$ with $v_0=v_n=v$
and $v_1=w$. Since a cycle is a trail, $e$ is not an edge of the walk $(v_1,\dots,v_n)$ from $w$ to $v$. So $v$
and $w$ are joined in $G-e$.

(2) There is a walk from $v$ to $w$ in $G-e$. If we replace every step along $e$ in a walk in $G$ by this walk
or by its reverse, we get a walk in $G-e$ with the same ends. So the same vertices are joined in $G$ and in
$G-e$.

(3) Let $u\in C$, and let $P$ be a path from $u$ to $v$ in $G$. If $e$ is not an edge of $P$, then $u$ and $v$
are joined in $G-e$. If $e$ is an edge of $P$, it is the last one, because $v$ occurs only at the end of $P$.
The rest of $P$ is a path from $u$ to $w$ in $G-e$. So every element of $C$ is joined in $G-e$ to $v$ or to $w$,
and $v$ and $w$ are not joined in $G-e$. The components of $G$ that do not contain $e$ do not change.

The last assertion follows from (2) and (3) by {prf:ref}`prop-graph-components`.
:::

If $G$ is finite and $e$ is a bridge, $G-e$ has one component more than $G$.

:::{prf:definition} $k$-edge-connected graph
:label: def-edge-connectivity

Let $G$ be a graph and let $k\in\mathbb{N}$. Two vertices are *$k$-edge-connected* in $G$ if they are
joined in $G-F$ for every set $F$ of fewer than $k$ edges of $G$. The graph $G$ is *$k$-edge-connected* if
it has at least one vertex and any two vertices are $k$-edge-connected in $G$.
:::

For $k\geq1$ this means that $G-F$ is connected for every set $F$ of fewer than $k$ edges. Every graph with at
least one vertex is $0$-edge-connected. A graph with exactly one vertex is $k$-edge-connected for every $k$.
This case is often excluded.

:::{prf:proposition} Properties of $k$-edge-connectedness
:label: prop-edge-connectivity

Let $G$ be a graph and let $k\in\mathbb{N}$.

1. Being $k$-edge-connected in $G$ is an equivalence relation on $V(G)$. If two vertices are
   $k$-edge-connected, they are $\ell$-edge-connected for every $\ell\leq k$.
1. If two different vertices $v$ and $w$ are $k$-edge-connected and $v$ has only finitely many neighbours,
   then $k\leq d(v)$. So a finite $k$-edge-connected graph with at least two vertices has minimum degree at least
   $k$.
1. Let $k\geq1$. The graph $G$ is $(k+1)$-edge-connected if and only if $G$ is $k$-edge-connected and $G-e$
   is $k$-edge-connected for every edge $e$.
1. The graph $G$ is $1$-edge-connected if and only if it is connected, and $2$-edge-connected if and only if
   it is connected and has no bridge. The ends of an edge $e$ are $2$-edge-connected in $G$ if and only if $e$ is
   not a bridge.
:::

:::{prf:proof}
(1) For every set $F$ of fewer than $k$ edges, being joined in $G-F$ is an equivalence relation, and an
intersection of equivalence relations is an equivalence relation. The second assertion is clear.

(2) Let $F$ be the set of all the edges at $v$. It has $d(v)$ elements. In $G-F$ the vertex $v$ has no
neighbours, so it is not joined to $w$. Hence $F$ does not have fewer than $k$ elements.

(3) If $F$ is a set of fewer than $k$ edges of $G-e$, then $(G-e)-F=G-(F\cup\{e\})$, and $F\cup\{e\}$ has fewer
than $k+1$ elements. So the condition is necessary, by (1). Conversely, suppose that it holds and let $F$ be a
set of fewer than $k+1$ edges of $G$. If $F=\emptyset$, then $G-F=G$ is connected because $k\geq1$. If $e\in F$,
then $G-F=(G-e)-(F\setminus\{e\})$ is connected, because $F\setminus\{e\}$ has fewer than $k$ elements.

(4) The first assertion is clear, since $\emptyset$ is the only set with fewer than one element. The second one
follows from (3) for $k=1$ and from {prf:ref}`prop-bridge`. For the third one let $e=vw$ and let $F$ be a
set of at most one edge. If $F\neq\{e\}$, then $e$ is an edge of $G-F$, so $v$ and $w$ are joined in $G-F$. So
$v$ and $w$ are $2$-edge-connected if and only if they are joined in $G-e$.
:::

% history

In 1869 Jordan calls a system of points and edges *continu* if it is connected, and
*$n+1$ fois continu* if it is possible to cut $n$ of its edges without destroying the connection
(no. 1 of {cite}`Jordan1869`). This is not the notion of {prf:ref}`def-edge-connectivity`, where it must be
impossible to destroy the connection by removing fewer than $k$ edges. The systems *à continuité simple*
are the trees. In Kőnig's paper of 1916 a graph is *zusammenhängend* if one can go along its edges from any
of its points to any other one, and he remarks that a graph falls apart into connected parts in a unique way
(§1 of {cite}`Koenig1916`). The page follows the terminology of Diestel's book, which has the definitions and
several of the results (Section 1.4 of {cite}`Diestel2025`).

% formalisation-note

The results of this page are formalised in Mathlib in the folder
`Mathlib/Combinatorics/SimpleGraph/Connectivity`: components and bridges in the file
`Connected.lean` and connected sets of vertices in `Subgraph.lean`, both by Kyle Miller, and
$k$-edge-connected graphs in `EdgeConnectivity.lean` by Youheng Luo. The vertices whose removal leaves a
connected graph are treated in `Acyclic.lean`. A graph is called preconnected there if any two of its
vertices are joined, and connected if it also has a vertex.
