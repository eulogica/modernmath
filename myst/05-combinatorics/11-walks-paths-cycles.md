(sec-walks-paths-cycles)=
# Walks, paths, and cycles

A walk in a graph goes from vertex to vertex along edges. It may come back to a vertex and use an edge again. A
path is a walk that never comes back to a vertex, and a cycle is a walk that comes back only at the end, to the
vertex at which it started. This page shows how to find paths and cycles in longer walks. It proves that a graph
is bipartite if and only if it has no cycle of odd length, and that the powers of the adjacency matrix of a
graph count its walks.

This page contains the following statements.

* {prf:ref}`def-graph-walk`: walks, trails, and paths.
* {prf:ref}`prop-walk-contains-path`: every walk contains a path with the same ends.
* {prf:ref}`prop-walk-homomorphism`: images of walks under homomorphisms.
* {prf:ref}`def-graph-cycle`: cycles and the girth.
* {prf:ref}`prop-finding-cycles`: cycles in closed trails and in the union of two paths.
* {prf:ref}`lem-odd-closed-walk`: a closed walk of odd length contains a cycle of odd length.
* {prf:ref}`thm-bipartite-odd-cycles`: bipartite graphs are the graphs without cycles of odd length.
* {prf:ref}`def-adjacency-matrix`: the adjacency matrix.
* {prf:ref}`thm-adjacency-matrix-powers`: the powers of the adjacency matrix count walks.

Graphs are defined in {prf:ref}`def-graph`: they have no loops and no multiple edges. They may be
infinite, but walks are finite.

:::{prf:definition} Walk, trail, path
:label: def-graph-walk

Let $G$ be a graph and let $n\in\mathbb{N}$. A *walk* of length $n$ from $v$ to $w$ is a sequence
$(v_0,\dots,v_n)$ of vertices with $v_0=v$ and $v_n=w$ such that $v_{i-1}$ and $v_i$ are adjacent for
$1\leq i\leq n$. Its *edges* are $v_0v_1,\dots,v_{n-1}v_n$, and its *ends* are $v$ and $w$. The walk
is *closed* if $v_0=v_n$. It is a *trail* if its edges are pairwise different, and it is a *path*
if its vertices are pairwise different.

The *reverse* of the walk is the walk $(v_n,\dots,v_0)$ from $w$ to $v$. If $(w_0,\dots,w_m)$ is a walk
with $w_0=v_n$, the *concatenation* of the two walks is the walk $(v_0,\dots,v_n,w_1,\dots,w_m)$ of length
$n+m$.
:::

A path is a trail, because an edge that occurs twice in a walk contains a vertex that occurs twice. The walk
$(v)$ of length $0$ is a path for every vertex $v$.

:::{prf:proposition} Paths in walks
:label: prop-walk-contains-path

Let $G$ be a graph and let $v$ and $w$ be vertices.

1. For every walk from $v$ to $w$ there is a path from $v$ to $w$ whose vertices and edges are vertices and
   edges of the walk. The length of the path is at most the length of the walk.
1. If there is a walk from $v$ to $w$, every walk from $v$ to $w$ of the least possible length is a path.
1. If $G$ is finite with $n$ vertices, the length of every path is at most $n-1$.
:::

:::{prf:proof}
Let $(v_0,\dots,v_n)$ be a walk with $v_i=v_j$ for some $i<j$. Then $(v_0,\dots,v_i,v_{j+1},\dots,v_n)$ is a
shorter walk with the same ends, and its vertices and edges are vertices and edges of the given walk. This
proves (2), and (1) follows if we repeat the step until no vertex occurs twice. A path of length $\ell$ has
$\ell+1$ different vertices, which gives (3).
:::

:::{prf:proposition} Images of walks
:label: prop-walk-homomorphism

Let $f$ be a homomorphism from a graph $G$ to a graph $H$. If $(v_0,\dots,v_n)$ is a walk in $G$, then
$(f(v_0),\dots,f(v_n))$ is a walk of the same length in $H$. If $f$ is injective, the images of trails are
trails, and the images of paths are paths.
:::

:::{prf:proof}
Adjacent vertices have adjacent images, so the images form a walk. If $f$ is injective, it sends different
vertices to different vertices and different edges to different edges.
:::

:::{prf:definition} Cycle, girth
:label: def-graph-cycle

A *cycle* in a graph $G$ is a closed walk $(v_0,\dots,v_n)$ with $n\geq3$ whose vertices $v_1,\dots,v_n$
are pairwise different. The *girth* $g(G)$ of $G$ is the least length of a cycle in $G$, and $g(G)=\infty$
if $G$ has no cycle.
:::

A cycle is a trail, because $n\geq3$ and $v_1,\dots,v_n$ are pairwise different. Conversely, a closed trail of
positive length whose vertices $v_1,\dots,v_n$ are pairwise different is a cycle: we have $n\neq1$ because
adjacent vertices are different, and $n\neq2$ because the two edges of the walk $(v_0,v_1,v_0)$ are equal. If
$(v_0,\dots,v_n)$ is a cycle, so are its reverse and the walks $(v_i,\dots,v_n,v_1,\dots,v_i)$, which start at
another vertex.

:::{prf:proposition} Finding cycles
:label: prop-finding-cycles

Let $G$ be a graph.

1. For every closed trail of positive length there is a cycle all of whose edges are edges of the trail. The
   length of the cycle is at most the length of the trail.
1. If $P$ and $Q$ are two different paths from $v$ to $w$, there is a cycle all of whose edges are edges of
   $P$ or of $Q$.
:::

:::{prf:proof}
(1) Let $(v_0,\dots,v_n)$ be a closed trail with $n\geq1$. Among the pairs $i<j$ with $v_i=v_j$ choose one for
which $j-i$ is as small as possible. Then $(v_i,\dots,v_j)$ is a closed trail of positive length, and
$v_{i+1},\dots,v_j$ are pairwise different. So it is a cycle, as we have just seen.

(2) Let $P=(v_0,\dots,v_n)$ and $Q=(w_0,\dots,w_m)$. Let $i$ be the largest index such that $v_k=w_k$ for all
$k\leq i$. If $i=n$, then $w_i=w=w_m$, so $m=i$ and $P=Q$. So $i<n$, and in the same way $i<m$. Let $j>i$ be the
least index greater than $i$ such that $v_j$ is a vertex of $Q$. It exists because $v_n=w$ is a vertex of $Q$.
Let $v_j=w_k$. Since $P$ is a path, $v_j$ differs from $v_0,\dots,v_i$, so $k>i$. The walk

$$
(v_i,v_{i+1},\dots,v_j,w_{k-1},\dots,w_i)
$$

is closed. Its length is $(j-i)+(k-i)\geq2$. The vertices $v_i,\dots,v_j$ are pairwise different, the vertices
$w_i,\dots,w_k$ are pairwise different, and the vertices $v_{i+1},\dots,v_{j-1}$ do not belong to $Q$. So all
the vertices of this walk except the last one are pairwise different. The length is not $2$, since otherwise
$j=k=i+1$ and $v_{i+1}=w_{i+1}$, which contradicts the choice of $i$. So the walk is a cycle.
:::

:::{prf:lemma} Closed walks of odd length
:label: lem-odd-closed-walk

For every closed walk of odd length there is a cycle of odd length all of whose edges are edges of the walk.
:::

:::{prf:proof}
We use induction on the length $n$ of the closed walk $(v_0,\dots,v_n)$. If $v_1,\dots,v_n$ are pairwise
different, the walk is a cycle, because $n$ is odd and $n\neq1$. Otherwise there are $1\leq i<j\leq n$ with
$v_i=v_j$. The walks $(v_i,\dots,v_j)$ and $(v_0,\dots,v_i,v_{j+1},\dots,v_n)$ are closed and shorter than the
given walk, and the sum of their lengths is $n$. So one of the two lengths is odd, and the assertion follows by
induction.
:::

:::{prf:theorem} Kőnig's characterisation of bipartite graphs
:label: thm-bipartite-odd-cycles

For a graph $G$ the following are equivalent.

1. $G$ is bipartite.
1. Every closed walk in $G$ has even length.
1. $G$ has no cycle of odd length.
:::

:::{prf:proof}
Suppose that $(A,B)$ is a bipartition of $G$. The vertices of a walk belong alternately to $A$ and to $B$. So a
walk whose ends belong to the same set has even length, and (2) holds. Clearly (2) implies (3), and (3) implies
(2) by {prf:ref}`lem-odd-closed-walk`.

Suppose that (2) holds. Being joined by a walk is an equivalence relation on $V(G)$, by reversing and
concatenating walks. We choose one vertex in every equivalence class. If $r$ is the vertex chosen in the class
of $v$, all the walks from $r$ to $v$ have lengths of the same parity: if $P$ and $Q$ are two such walks, the
concatenation of $P$ and the reverse of $Q$ is a closed walk, so the sum of their lengths is even. Let $A$ be
the set of the vertices $v$ for which these lengths are even, and let $B$ be the set of the others. If $v$ and
$w$ are adjacent, they belong to the same class, and a walk from $r$ to $v$ extends to a walk from $r$ to $w$
whose length is greater by one. So one of the two vertices belongs to $A$ and the other to $B$, and $(A,B)$ is a
bipartition.
:::

The proof gives a method for finding a bipartition of a finite graph: starting at a vertex, assign the two sides
alternately along walks. If a vertex is assigned to both sides, there is a cycle of odd length.

:::{prf:definition} Adjacency matrix
:label: def-adjacency-matrix

Let $G$ be a finite graph and let $R$ be a commutative ring. The *adjacency matrix* of $G$ over $R$ is the
matrix $A=(a_{vw})$ whose rows and columns are indexed by the vertices of $G$, with $a_{vw}=1$ if $v$ and $w$
are adjacent, and $a_{vw}=0$ otherwise.
:::

The matrix is symmetric, and the entries on its diagonal are $0$.

:::{prf:theorem} Counting walks
:label: thm-adjacency-matrix-powers

Let $A$ be the adjacency matrix over $R$ of a finite graph $G$, and let $n\in\mathbb{N}$. For all vertices $v$
and $w$ the entry of $A^n$ in the row of $v$ and the column of $w$ is the number of walks of length $n$ from $v$
to $w$, regarded as an element of $R$. In particular, the entry of $A^2$ in the row and the column of $v$ is the
degree of $v$.
:::

:::{prf:proof}
We use induction on $n$. The matrix $A^0$ is the identity matrix, and there is one walk of length $0$ from $v$
to $w$ if $v=w$, and none otherwise. A walk of length $n+1$ from $v$ to $w$ consists of a walk of length $n$
from $v$ to a vertex $u$ and of the edge $uw$. So the number of these walks is the sum, over all $u$ that are
adjacent to $w$, of the number of walks of length $n$ from $v$ to $u$. If the assertion holds for $n$, this
number, regarded as an element of $R$, is

$$
\sum_{u\in V(G)}(A^n)_{vu}\,a_{uw}=(A^{n+1})_{vw}.
$$

The walks of length $2$ from $v$ to $v$ are the walks $(v,u,v)$ in which $u$ is a neighbour of $v$, so their
number is $d(v)$.
:::

Since the trace of $A^2$ is the sum of the degrees, it is $2|E(G)|$ by {prf:ref}`thm-degree-sum`.

% history

Kőnig introduced bipartite graphs in 1916, in a paper on graphs and their applications to determinants and to
set theory. He calls them *paare Graphen* and defines them by the condition that every closed walk along
edges of the graph has an even number of edges, and he proves that this holds if and only if the vertices can be
divided into two groups such that only vertices of different groups are joined (§1 of {cite}`Koenig1916`). The
equivalence is stated for circuits in the *Handbook of combinatorics*, with a proof that finds the
bipartition by a search through the graph (Chapter 1, Theorem 1.8 of {cite}`HandbookCombinatorics1995`), and in
Diestel's book (Proposition 1.6.1 of {cite}`Diestel2025`).

The words for walks are not uniform. In the *Handbook of combinatorics* a cycle is called a circuit, and it
is recalled there that cycles have also been called polygons, and that the word cycle was first used for all
graphs in which every vertex has even degree (Chapter 1, 1.2–1.4 of {cite}`HandbookCombinatorics1995`). In
Diestel's book paths and cycles are graphs, and here they are sequences of vertices.

% formalisation-note

The results of this page are formalised in Mathlib in the folder `Mathlib/Combinatorics/SimpleGraph`:
walks in the folder `Walk`, trails, paths, and cycles in the file `Paths.lean` by Kyle Miller, the
girth in `Girth.lean` by Yaël Dillies, the characterisation of bipartite graphs in
`Coloring/Constructions.lean` by Iván Renison, and the adjacency matrix in `AdjMatrix.lean` by
Aaron Anderson, Jalex Stark, Kyle Miller, and Lu-Ming Zhang. The characterisation is stated there for closed
walks and not for cycles.
