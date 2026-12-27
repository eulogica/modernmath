(sec-hypergraphs)=
# Hypergraphs

A hypergraph consists of a set of vertices and a set of subsets of it, which are called edges. In a graph every edge has two elements, and
in a hypergraph an edge can have any number of elements. The page contains the basic notions for hypergraphs, the images of hypergraphs
under maps, and the linear hypergraphs, in which two different edges have at most one vertex in common.

This page contains the following statements.

* {prf:ref}`def-hypergraph`: hypergraphs.
* {prf:ref}`ex-hypergraphs`: graphs and uniform hypergraphs.
* {prf:ref}`prop-hypergraph-isolated`: isolated vertices.
* {prf:ref}`def-hypergraph-image`: the image of a hypergraph under a map.
* {prf:ref}`prop-hypergraph-image`: images and the composition of maps.
* {prf:ref}`def-hypergraph-trivial-complete`: trivial and complete hypergraphs.
* {prf:ref}`prop-hypergraph-trivial-complete`: their basic properties.
* {prf:ref}`def-linear-hypergraph`: linear hypergraphs.
* {prf:ref}`prop-linear-hypergraph`: trivial hypergraphs are linear.
* {prf:ref}`ex-linear-hypergraphs`: graphs, lines, and the number of the edges.

:::{prf:definition} Hypergraph
:label: def-hypergraph

A *hypergraph* $H$ consists of a set $V(H)$ of *vertices* and a set $E(H)$ of subsets of $V(H)$, the *edges* of $H$. A
vertex $x$ and an edge $e$ are *incident* if $x\in e$. Two vertices $x$ and $y$ are *adjacent* if there is an edge that contains
$x$ and $y$. Two edges $e$ and $f$ are *adjacent* if $e\cap f\neq\emptyset$. An edge with exactly one element is a *loop*. A
vertex is *isolated* if it belongs to no edge. The hypergraph is *finite* if $V(H)$ is finite, and it is *$r$-uniform* if
every edge has exactly $r$ elements.
:::

The empty set can be an edge. By this definition a vertex $x$ is adjacent to itself if and only if it is not isolated. Often the edges
form a family of sets instead, so that the same set can occur several times. By other definitions the edges are not empty.

:::{prf:example} Graphs and uniform hypergraphs
:label: ex-hypergraphs

1. The graphs of {prf:ref}`def-graph` are the $2$-uniform hypergraphs. Two different vertices are adjacent in the graph if and
   only if they are adjacent in the hypergraph.
1. The hypergraphs with a given finite set $V$ of vertices are the families of subsets of $V$ in the sense of
   {prf:ref}`def-set-family`.
1. For a set $V$ and a number $r$, the set of all subsets of $V$ with $r$ elements is the set of edges of an $r$-uniform hypergraph. It
   is called the *complete $r$-uniform hypergraph* on $V$.
:::

:::{prf:proposition} Isolated vertices
:label: prop-hypergraph-isolated

The union of the edges of a hypergraph $H$ is contained in $V(H)$. It is equal to $V(H)$ if and only if $H$ has no isolated vertex.
:::

:::{prf:proof}
Every edge is a subset of $V(H)$. A vertex belongs to the union of the edges if and only if it belongs to some edge.
:::

:::{prf:definition} Image of a hypergraph
:label: def-hypergraph-image

Let $H$ be a hypergraph, and let $f\colon V(H)\to W$ be a map. The *image* $f(H)$ is the hypergraph with the vertex set $f(V(H))$
whose edges are the sets $f(e)=\{f(x):x\in e\}$ with $e\in E(H)$.
:::

Two different edges can have the same image. So $f(H)$ can have fewer edges than $H$, in contrast to the image of a multigraph
({prf:ref}`def-multigraph-image`).

:::{prf:proposition} Images and composition
:label: prop-hypergraph-image

Let $H$ be a hypergraph, and let $f\colon V(H)\to W$ and $g\colon W\to W'$ be maps. Then $g(f(H))=(g\circ f)(H)$, where $g(f(H))$ is the
image of $f(H)$ under the restriction of $g$ to $f(V(H))$.
:::

:::{prf:proof}
We have $g(f(U))=(g\circ f)(U)$ for all $U\subseteq V(H)$. For $U=V(H)$ this is the equality of the sets of vertices, and for the edges
$U$ of $H$ it gives the equality of the sets of edges.
:::

If $x$ and $y$ are adjacent vertices of $H$, then $f(x)$ and $f(y)$ are adjacent in $f(H)$, because $x,y\in e$ implies
$f(x),f(y)\in f(e)$. In the same way, the images of adjacent edges are adjacent.

:::{prf:definition} Trivial and complete hypergraphs
:label: def-hypergraph-trivial-complete

A hypergraph $H$ is *empty* if $V(H)=\emptyset$ and $E(H)=\emptyset$. It is *trivial* if $V(H)\neq\emptyset$ and
$E(H)=\emptyset$. It is *complete* if every subset of $V(H)$ is an edge.
:::

:::{prf:proposition} Properties of trivial and complete hypergraphs
:label: prop-hypergraph-trivial-complete

1. For every nonempty set $V$ the hypergraph with the vertex set $V$ and without edges is trivial. For every set $V$ the hypergraph
   with the vertex set $V$ whose edges are all subsets of $V$ is complete.
1. A complete hypergraph is neither empty nor trivial.
:::

:::{prf:proof}
(1) is clear. (2) The empty set is a subset of every set, so it is an edge of every complete hypergraph.
:::

So for every set $V$ there is exactly one complete hypergraph with the vertex set $V$. For $V=\emptyset$ it has one edge, the empty set.

:::{prf:definition} Linear hypergraph
:label: def-linear-hypergraph

A hypergraph is *linear* if any two different edges have at most one vertex in common.
:::

This means that for any two different vertices $x$ and $y$ there is at most one edge that contains $x$ and $y$, because two different
edges have two different common vertices $x$ and $y$ if and only if there are two different edges that contain $x$ and $y$.

:::{prf:proposition} Trivial hypergraphs are linear
:label: prop-linear-hypergraph

Every trivial hypergraph is linear.
:::

:::{prf:proof}
A trivial hypergraph has no edges, so there are no two different edges.
:::

:::{prf:example} Graphs, lines, and the number of the edges
:label: ex-linear-hypergraphs

1. Every graph is a linear hypergraph, because two sets with two elements are equal if they have two common elements.
1. The points and the lines of the plane $\mathbb R^2$ form a linear hypergraph, because there is exactly one line through two
   different points.
1. The complete hypergraph on a set $V$ is linear if and only if $V$ has at most two elements. If $V$ has at least three elements, then
   $V$ and a subset with two elements are edges with two common vertices.
1. Let $H$ be a linear hypergraph with $n$ vertices such that every edge has at least $r\geq2$ elements. Every edge contains at least
   $\binom r2$ sets with two elements, and each of the $\binom n2$ sets of two vertices is contained in at most one edge. So $H$ has at
   most $\binom n2/\binom r2$ edges.
:::

% history

The word *hypergraph* was suggested by Berge at a conference in Tihany in 1966. In the same year, a paper of Erdős and Hajnal on the
chromatic number of graphs and set systems appeared, and hypergraphs were developed as a common language for the theory of graphs and for
the theory of set systems (Chapter 7, Section 1.1 of {cite}`HandbookCombinatorics1995`). A conjecture of Erdős, Faber, and Lovász concerns the
colourings of the edges of a linear hypergraph with $n$ vertices: it says that $n$ colours are enough if edges with a common vertex get
different colours (Chapter 7, Conjecture 5.35 of {cite}`HandbookCombinatorics1995`). Kang, Kelly, Kühn, Methuku, and Osthus proved it for all
sufficiently large $n$ (Theorem 1.1 of {cite}`KangKellyKuhnMethukuOsthus2023`). Diestel only considers edges that are not empty
(Section 1.10 of {cite}`Diestel2025`).

% formalisation-note

The results of this page are formalised in Mathlib by Evan Spotte-Smith and Bhavik Mehta in the file
`Mathlib/Combinatorics/Hypergraph/Basic.lean`. The edges of a hypergraph form a set of sets there, as on this page, and not a
family.
