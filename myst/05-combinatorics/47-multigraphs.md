(sec-multigraphs)=
# Multigraphs

In a multigraph two vertices can be joined by several edges, and an edge can join a vertex to itself. So an edge is not determined by its
ends, and the edges are given as a set of their own. This page contains the definition of multigraphs, their subgraphs and the operations
that produce them, the images under maps of the vertices, and the relation to graphs without loops and multiple edges.

This page contains the following statements.

* {prf:ref}`def-multigraph`: multigraphs.
* {prf:ref}`prop-multigraph-incidence`: a multigraph is determined by the incidence of vertices and edges.
* {prf:ref}`ex-multigraphs`: multigraphs with one or two vertices, and the multigraph of a quiver.
* {prf:ref}`def-submultigraph`: subgraphs of multigraphs.
* {prf:ref}`prop-submultigraph-compatible`: characterisation of subgraphs.
* {prf:ref}`def-multigraph-deletion`: restriction, deletion, and induced subgraphs.
* {prf:ref}`prop-multigraph-deletion`: rules for these operations.
* {prf:ref}`prop-closed-subgraph`: closed subgraphs.
* {prf:ref}`prop-multigraph-meet`: the intersection of two multigraphs.
* {prf:ref}`def-multigraph-image`: the image of a multigraph under a map.
* {prf:ref}`prop-multigraph-image`: rules for images.
* {prf:ref}`def-simple-multigraph`: simple multigraphs and the underlying graph.
* {prf:ref}`prop-simple-multigraph`: simple multigraphs and graphs.

:::{prf:definition} Multigraph
:label: def-multigraph

A *multigraph* $G$ consists of a set $V(G)$ of *vertices*, a set $E(G)$ of *edges*, and a map that assigns to every edge
$e$ a set of one or two vertices, the *ends* of $e$. We say that $e$ is *incident* with its ends, and that $e$ *joins* $x$
and $y$ if $\{x,y\}$ is the set of the ends of $e$. An edge with only one end $x$ is a *loop* at $x$. Two edges are *parallel*
if they have the same ends. Two vertices $x$ and $y$ are *adjacent* if there is an edge that joins $x$ and $y$. So a vertex is
adjacent to itself if and only if there is a loop at this vertex. The multigraph is *finite* if $V(G)$ and $E(G)$ are finite.
:::

:::{prf:proposition} Incidence
:label: prop-multigraph-incidence

Let $G$ and $H$ be multigraphs with the same set of vertices and the same set of edges. If every edge is incident in $G$ and in $H$ with
the same vertices, then $G=H$.
:::

:::{prf:proof}
The set of the ends of an edge is the set of the vertices with which it is incident.
:::

:::{prf:example} Small multigraphs, and the multigraph of a quiver
:label: ex-multigraphs

1. For every set $X$ there is the multigraph with the set $X$ of vertices and without edges.
1. Let $u$ and $v$ be vertices, and let $F$ be a set. There is a multigraph with the set $\{u,v\}$ of vertices and the set $F$ of edges
   in which every edge joins $u$ and $v$. For $u\neq v$ all its edges are parallel, and it has no loops. For $u=v$ all its edges are loops,
   and it is called a *bouquet*. A multigraph with exactly one vertex is a bouquet, because every edge has at least one end.
1. Every quiver $Q$ gives a multigraph with the same vertices whose edges are the arrows of $Q$. The ends of an arrow are its source
   and its target. Every multigraph arises in this way: for every edge that is not a loop we can choose which of its ends is the source.
:::

:::{prf:definition} Subgraph of a multigraph
:label: def-submultigraph

Let $G$ be a multigraph. A *subgraph* of $G$ is a multigraph $H$ with $V(H)\subseteq V(G)$ and $E(H)\subseteq E(G)$ such that every
edge of $H$ has the same ends in $H$ and in $G$. We write $H\leq G$. The subgraph $H$ is

* *spanning* if $V(H)=V(G)$;
* *induced* if every edge of $G$ whose ends belong to $V(H)$ is an edge of $H$;
* *closed* if every edge of $G$ that is incident with a vertex of $H$ is an edge of $H$.
:::

The relation $\leq$ is a partial order. A closed subgraph is induced, because every edge has an end. A spanning subgraph that is induced
is equal to $G$. Every component of a graph is a closed subgraph of it.

:::{prf:proposition} Characterisation of subgraphs
:label: prop-submultigraph-compatible

We call two multigraphs $G$ and $H$ *compatible* if every element of $E(G)\cap E(H)$ has the same ends in $G$ and in $H$.

1. We have $H\leq G$ if and only if $G$ and $H$ are compatible, $V(H)\subseteq V(G)$, and $E(H)\subseteq E(G)$.
1. Any two subgraphs of the same multigraph are compatible. So if $H$ and $K$ are subgraphs of $G$, then $H\leq K$ if and only if
   $V(H)\subseteq V(K)$ and $E(H)\subseteq E(K)$.
:::

:::{prf:proof}
(1) If $E(H)\subseteq E(G)$, then $E(G)\cap E(H)=E(H)$, so the compatibility is the condition on the ends in
{prf:ref}`def-submultigraph`. (2) An edge that belongs to two subgraphs of $G$ has in both of them the same ends as in $G$. The
second statement follows from (1).
:::

:::{prf:definition} Restriction, deletion, induced subgraph
:label: def-multigraph-deletion

Let $G$ be a multigraph, let $F$ be a set, and let $X\subseteq V(G)$.

1. The *restriction* $G|F$ is the spanning subgraph of $G$ with the edge set $E(G)\cap F$.
1. The graph $G-F$ is the spanning subgraph of $G$ with the edge set $E(G)\setminus F$. We write $G-e$ for $G-\{e\}$.
1. The *induced subgraph* $G[X]$ is the subgraph of $G$ with the vertex set $X$ whose edges are the edges of $G$ with all ends in
   $X$. We write $G-X$ for $G[V(G)\setminus X]$.
:::

It is always clear from the context whether $G-F$ refers to a set of edges or to a set of vertices.

:::{prf:proposition} Rules for restriction and deletion
:label: prop-multigraph-deletion

Let $G$ and $H$ be multigraphs, and let $F$ and $F'$ be sets.

1. We have $G|F=G-(E(G)\setminus F)$ and $G-F=G|(E(G)\setminus F)$.
1. We have $(G|F)|F'=G|(F\cap F')$ and $(G-F)-F'=G-(F\cup F')$.
1. We have $G|F=G$ if and only if $E(G)\subseteq F$.
1. If $H\leq G$, then $H|F\leq G|F$ and $H-F\leq G-F$. If $F\subseteq F'$, then $G|F\leq G|F'$.
1. We have $G[V(G)]=G$ and $G-\emptyset=G$.
:::

:::{prf:proof}
In (1), (2), (3), and (5) all multigraphs are subgraphs of $G$. By {prf:ref}`prop-submultigraph-compatible` it is enough to compare
their sets of vertices and edges, and this is a statement about sets. In (4) all multigraphs are subgraphs of $G$ as well, and the
inclusions are clear.
:::

:::{prf:proposition} Closed subgraphs
:label: prop-closed-subgraph

Let $H$ be a subgraph of a multigraph $G$.

1. Suppose that $H$ is closed, and let $e$ be an edge of $G$ that joins $x$ and $y$. Then $x\in V(H)$ if and only if $y\in V(H)$, and
   also if and only if $e\in E(H)$.
1. Suppose that $H$ is induced. Then $H$ is closed if and only if no vertex of $H$ is adjacent in $G$ to a vertex that does not belong
   to $H$.
:::

:::{prf:proof}
(1) If $x\in V(H)$, then $e\in E(H)$, because $H$ is closed. If $e\in E(H)$, then the ends of $e$ belong to $V(H)$. The same holds for
$y$.

(2) If $H$ is closed, then the condition holds by (1). Conversely, let $e$ be an edge of $G$ that is incident with a vertex $x$ of $H$,
and let it join $x$ and $y$. By the condition $y\in V(H)$. Since $H$ is induced, $e\in E(H)$.
:::

:::{prf:proposition} Intersection
:label: prop-multigraph-meet

Let $G$ and $H$ be multigraphs. Let $G\wedge H$ be the multigraph with the vertex set $V(G)\cap V(H)$ whose edges are the elements of
$E(G)\cap E(H)$ that have the same ends in $G$ and in $H$. Then $G\wedge H$ is a subgraph of $G$ and of $H$, and every multigraph that is
a subgraph of $G$ and of $H$ is a subgraph of $G\wedge H$. If $G$ and $H$ are compatible, then $E(G\wedge H)=E(G)\cap E(H)$.
:::

:::{prf:proof}
The ends of an edge of $G\wedge H$ belong to $V(G)$ and to $V(H)$, so $G\wedge H$ is a multigraph, and it is a subgraph of $G$ and of $H$.
If $K\leq G$ and $K\leq H$, then every edge of $K$ has the same ends in $G$, in $H$, and in $K$. So it is an edge of $G\wedge H$, and
$K\leq G\wedge H$. The last statement is clear.
:::

So any two multigraphs have a greatest lower bound for the order $\leq$. In general they have no upper bound: if some element of
$E(G)\cap E(H)$ has different ends in $G$ and in $H$, then no multigraph contains both.

:::{prf:definition} Image of a multigraph
:label: def-multigraph-image

Let $G$ be a multigraph, and let $f\colon V(G)\to W$ be a map. The *image* $f(G)$ is the multigraph with the vertex set $f(V(G))$ and
the edge set $E(G)$ in which an edge that joins $x$ and $y$ in $G$ joins $f(x)$ and $f(y)$.
:::

So $f$ identifies vertices, and no edge gets lost. An edge that joins different vertices $x$ and $y$ becomes a loop if $f(x)=f(y)$.

:::{prf:proposition} Rules for images
:label: prop-multigraph-image

Let $G$ be a multigraph, and let $f\colon V(G)\to W$ and $g\colon W\to W'$ be maps.

1. We have $g(f(G))=(g\circ f)(G)$, where $g(f(G))$ is the image of $f(G)$ under the restriction of $g$ to $f(V(G))$. The image of $G$
   under the identity map of $V(G)$ is $G$.
1. An edge $e$ is incident with $x$ in $f(G)$ if and only if it is incident in $G$ with some vertex $v$ such that $f(v)=x$. Two
   elements $x$ and $y$ of $W$ are adjacent in $f(G)$ if and only if there are adjacent vertices $v$ and $w$ of $G$ with $f(v)=x$ and
   $f(w)=y$.
1. If $H\leq G$, then the image of $H$ under the restriction of $f$ to $V(H)$ is a subgraph of $f(G)$. It is a spanning subgraph if $H$
   is a spanning subgraph of $G$.
:::

:::{prf:proof}
If $\{v,w\}$ is the set of the ends of $e$ in $G$, then $\{f(v),f(w)\}$ is the set of its ends in $f(G)$. All statements follow from this.
:::

:::{prf:definition} Simple multigraph, underlying graph
:label: def-simple-multigraph

A multigraph is *simple* if it has no loops and no two different parallel edges. The *underlying graph* of a multigraph $G$ is
the graph with the vertex set $V(G)$ in which two different vertices are adjacent if they are adjacent in $G$.
:::

:::{prf:proposition} Simple multigraphs and graphs
:label: prop-simple-multigraph

1. Every subgraph of a multigraph without loops has no loops, and every subgraph of a simple multigraph is simple.
1. Every graph $\Gamma$ is a simple multigraph, in which the ends of an edge $\{x,y\}$ are $x$ and $y$. Its underlying graph is
   $\Gamma$. If $G$ is a simple multigraph and $\Gamma$ is its underlying graph, then the map that assigns to every edge of $G$ the set of
   its ends is a bijection from $E(G)$ to $E(\Gamma)$.
1. If $H$ is a spanning subgraph of a multigraph $G$, then the underlying graph of $H$ is a subgraph of the underlying graph of $G$.
:::

:::{prf:proof}
(1) and (3) hold because an edge of a subgraph has the same ends in the larger multigraph. In (2) the first two statements are clear. If
$G$ is simple, then every edge has two ends, and these are adjacent in $\Gamma$. The map is injective, because there are no two different
parallel edges, and it is surjective by the definition of $\Gamma$.
:::

% history

In the book of Diestel, a graph has no loops and no multiple edges, and multigraphs are introduced as a different notion. He allows
multigraphs where they arise more naturally than graphs, for example when an edge is contracted, because parallel edges and loops can
arise in this way (Section 1.10 of {cite}`Diestel2025`). The words are not used uniformly. In the *Handbook of Combinatorics* a graph can
have loops and multiple edges, a multigraph is a graph without loops, and a graph with neither loops nor multiple edges is called simple
(Chapter 1, Section 1.1 of {cite}`HandbookCombinatorics1995`).

% formalisation-note

The results of this page are formalised in Mathlib by Peter Nelson and Jun Kwon in the folder `Mathlib/Combinatorics/Graph`, in the
files `Basic.lean`, `Subgraph.lean`, `Delete.lean`, `Lattice.lean`, `Maps.lean`, and
`Simple.lean`. The vertices and the edges of a multigraph are given there by subsets of two types, and the ends of the edges by a
relation between edges and pairs of vertices.
