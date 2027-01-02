(sec-vertex-connectivity)=
# Vertex connectivity and Menger's theorem

The connectivity of a graph is the least number of vertices whose removal cuts the graph apart. By Menger's theorem one
can also measure it by counting paths: two vertices that are not adjacent cannot be separated by fewer than $k$
other vertices if and only if there are $k$ paths between them that meet only in their ends.

Consider for example the graph of the cube. Its vertices are the words $000,001,\dots,111$ of length three in the
letters $0$ and $1$, and two words are adjacent if they differ in exactly one place. The three paths

$$
(000,100,110,111),\qquad(000,010,011,111),\qquad(000,001,101,111)
$$

have only their ends in common. If we remove two vertices other than the ends, at least one of the three paths
remains, and so $000$ and $111$ are still joined. If we remove the three neighbours $100$, $010$, and $001$ of
$000$, they are not joined any more. So three is the least number of vertices that separate $000$ from $111$, and
it is the greatest number of paths from $000$ to $111$ that meet only in their ends.

This page contains the following statements.

* {prf:ref}`def-cut-vertex`: separating sets, cut vertices, and blocks.
* {prf:ref}`prop-cut-vertex`: characterisations and existence of cut vertices.
* {prf:ref}`prop-blocks`: how the blocks of a graph meet.
* {prf:ref}`thm-block-graph`: the block graph of a connected graph is a tree.
* {prf:ref}`def-vertex-connectivity`: $k$-connected graphs, connectivity, and edge connectivity.
* {prf:ref}`thm-connectivity-inequalities`: the connectivity is at most the edge connectivity, which is at
  most the minimum degree.
* {prf:ref}`ex-prescribed-connectivity`: graphs for which these three numbers are prescribed.
* {prf:ref}`prop-large-minimum-degree`: a large minimum degree is equal to the edge connectivity.
* {prf:ref}`thm-menger`: Menger's theorem on disjoint paths between two sets of vertices.
* {prf:ref}`cor-menger-paths`: paths between two vertices without common inner vertices or without common
  edges.
* {prf:ref}`thm-menger-global`: $k$-connected graphs in terms of paths.
* {prf:ref}`cor-fan`: disjoint paths and fans in a $k$-connected graph.
* {prf:ref}`thm-cycles-through-vertices`: cycles through given vertices.
* {prf:ref}`thm-two-connected-graphs`: characterisations of $2$-connected graphs.
* {prf:ref}`prop-harary-graphs`: the least number of edges of a $k$-connected graph.

All graphs on this page are finite. Paths and cycles are defined in {prf:ref}`def-graph-walk`
and {prf:ref}`def-graph-cycle`, and a path may have length $0$. The *inner vertices* of a path are its vertices other
than its ends. We say that paths are *disjoint* if no two of them have a common vertex.

:::{prf:definition} Separating set, cut vertex, block
:label: def-cut-vertex

Let $G$ be a graph.

Let $A$, $B$, and $S$ be sets of vertices. A *path from $A$ to $B$* is a path from an element of $A$ to an
element of $B$. The set $S$ *separates* $A$ from $B$ if every path from $A$ to $B$ contains an element of $S$.
It separates a vertex $a$ from a vertex $b$ if $a,b\notin S$ and $S$ separates $\{a\}$ from $\{b\}$, that is, if
$a$ and $b$ are vertices of $G-S$ that are not joined in $G-S$.

A vertex $v$ is a *cut vertex* of $G$ if there are vertices that are joined in $G$ and that are separated by
$\{v\}$.

A *block* of $G$ is a maximal element of the family of all sets $U$ of vertices for which $G[U]$ is connected
and has no cut vertex.
:::

If $S$ separates $A$ from $B$, then $A\cap B\subseteq S$, because of the paths of length $0$. A set $U$ with at least
two elements belongs to the family in the definition of a block if and only if $U\setminus\{x\}$ is connected in $G$ for
every $x\in U$ and $U$ is connected in $G$.

:::{prf:proposition} Cut vertices
:label: prop-cut-vertex

Let $G$ be a connected graph.

1. For a vertex $v$ of $G$ the following are equivalent: $v$ is a cut vertex; the graph $G-v$ has at least one
   vertex and is not connected; there are vertices $u$ and $w$ different from $v$ such that $v$ is a vertex of every
   path from $u$ to $w$.
1. If $G$ has at least two vertices, then at least two vertices of $G$ are not cut vertices.
1. If $G$ is a tree, a vertex $v$ is a cut vertex if and only if $d(v)\geq2$.
:::

:::{prf:proof}
(1) Since $G$ is connected, any two vertices are joined in $G$. So $v$ is a cut vertex if and only if $G-v$ has two
vertices $u$ and $w$ that are not joined in $G-v$. This is the second condition. By
{prf:ref}`prop-walk-contains-path` it is also the third one, because the paths in $G-v$ are the paths in $G$
that do not contain $v$.

(2) Let $u$ be a vertex. By {prf:ref}`prop-connected-enumeration` there is a vertex $v\neq u$ such that $G-v$ is
connected. By the same proposition for $v$ instead of $u$ there is a vertex $w\neq v$ such that $G-w$ is connected. By
(1) neither $v$ nor $w$ is a cut vertex.

(3) If $u$ and $w$ are two different neighbours of $v$, then $(u,v,w)$ is the only path from $u$ to $w$ by
{prf:ref}`thm-tree-characterisations`. So $v$ is a cut vertex. If $d(v)=1$, the graph $G-v$ is a tree by
{prf:ref}`prop-tree-leaves`, and it is connected. If $d(v)=0$, then $v$ is the only vertex of $G$.
:::

:::{prf:proposition} Blocks
:label: prop-blocks

Let $G$ be a graph.

1. Two different blocks of $G$ have at most one common vertex. For every edge there is exactly one block that
   contains both of its ends. For every cycle there is exactly one block that contains all of its vertices.
1. A vertex of $G$ is a cut vertex if and only if it belongs to at least two blocks.
:::

:::{prf:proof}
Let $\mathcal{F}$ be the family of the sets $U$ of vertices for which $G[U]$ is connected and has no cut vertex. Every
element of $\mathcal{F}$ is contained in a maximal one, which is a block, because $G$ is finite.

(1) Let $U,U'\in\mathcal{F}$ have at least two common elements. Then $U\cup U'$ is connected by
{prf:ref}`prop-connected-union`. Let $x\in U\cup U'$. The sets $U\setminus\{x\}$ and $U'\setminus\{x\}$ are
connected, and they have a common element. So their union $(U\cup U')\setminus\{x\}$ is connected. Hence
$U\cup U'\in\mathcal{F}$. If $U$ and $U'$ are blocks, it follows that $U=U\cup U'=U'$.

Let $e$ be an edge. The set of its two ends belongs to $\mathcal{F}$, so it is contained in a block. Let $C$ be the set
of the vertices of a cycle. Then $C$ is connected, and if we remove a vertex from the cycle, the other ones are the
vertices of a path. So $C\in\mathcal{F}$, and $C$ is contained in a block. In both cases there is only one such block,
since two different blocks have at most one common vertex.

(2) Let $v$ be a cut vertex. There are vertices $u$ and $w$ with a path between them in $G$ that are not joined in
$G-v$. The path contains $v$. Let $a$ and $b$ be the vertices before and after $v$ on the path. Then $a$ and $b$ are not
joined in $G-v$, since $u$ is joined to $a$ there, and $b$ to $w$. By (1) there are a block $B$ with $a,v\in B$ and a
block $B'$ with $b,v\in B'$. If $B=B'$, then $B\setminus\{v\}$ is connected and contains $a$ and $b$, and so $a$ and $b$
are joined in $G-v$, a contradiction. So $v$ belongs to two different blocks.

Conversely, let $v$ belong to two different blocks $B$ and $B'$. By maximality neither of them is contained in the
other one. So there are $u\in B\setminus B'$ and $w\in B'\setminus B$, and $B\cap B'=\{v\}$ by (1). The vertices $u$ and
$w$ are joined in $G$, because both are joined to $v$. Suppose that $v$ is not a cut vertex. Then there is a path $P$
from $u$ to $w$ in $G-v$. Let $U$ be the union of $B$, $B'$, and the set of the vertices of $P$. We show that
$U\in\mathcal{F}$. This contradicts the maximality of $B$.

The set $U$ is connected by {prf:ref}`prop-connected-union`, applied twice. Let $x\in U$. If $x=v$, then
$B\setminus\{v\}$ and $B'\setminus\{v\}$ are connected and have common elements with $P$, and so $U\setminus\{v\}$ is
connected. Let $x\neq v$. Then $B\setminus\{x\}$ and $B'\setminus\{x\}$ are connected and contain $v$. So their union $D$
is connected. If $x$ is not a vertex of $P$, then $P$ has a common vertex with $D$, and so $U\setminus\{x\}$ is connected.
If $x$ is a vertex of $P$, the other vertices of $P$ form at most two paths, each of which contains $u$ or $w$ and hence
an element of $D$. So again $U\setminus\{x\}$ is connected.
:::

:::{prf:theorem} Block graph
:label: thm-block-graph

Let $G$ be a connected graph. The *block graph* of $G$ is the bipartite graph whose vertices are the blocks and
the cut vertices of $G$, and in which a cut vertex $v$ and a block $B$ are adjacent if $v\in B$. It is a tree. If $G$
has a cut vertex, then at least two blocks of $G$ contain exactly one cut vertex.
:::

:::{prf:proof}
Let $T$ be the block graph. First we show that $T$ is connected. It has a vertex, because $G$ has a block. Every cut
vertex is adjacent in $T$ to a block. So let $B$ and $B'$ be blocks, and let $(x_0,\dots,x_n)$ be a path in $G$ with
$x_0\in B$ and $x_n\in B'$. Let $B_0=B$ and $B_{n+1}=B'$. For $1\leq i\leq n$ let $B_i$ be the block that contains the
ends of the edge $x_{i-1}x_i$. For $0\leq i\leq n$ the blocks $B_i$ and $B_{i+1}$ both contain $x_i$. If they are
different, $x_i$ is a cut vertex by {prf:ref}`prop-blocks`, and it is adjacent to both of them in $T$. So $B$
and $B'$ are joined in $T$.

Suppose that $T$ has a cycle. It passes alternately through cut vertices and blocks. So for some $m\geq2$ there are
different cut vertices $v_1,\dots,v_m$ and different blocks $B_1,\dots,B_m$ with $v_i\in B_{i-1}\cap B_i$ for
$1\leq i\leq m$, where $B_0=B_m$. Let $U=B_1\cup\dots\cup B_m$, and let $x\in U$. Each block $B_i$ has at least two
elements, so $B_i\setminus\{x\}$ is connected. There is at most one index $i$ with $v_i=x$. For every other index $i$ the
sets $B_{i-1}\setminus\{x\}$ and $B_i\setminus\{x\}$ have the common element $v_i$. So we can arrange the sets
$B_1\setminus\{x\},\dots,B_m\setminus\{x\}$ in a sequence, starting after the exceptional index, such that any two
consecutive ones have a common element. By {prf:ref}`prop-connected-union` their union $U\setminus\{x\}$ is
connected. In the same way $U$ is connected. Hence $G[U]$ is connected and has no cut vertex. Since $B_1$ is a block,
$U=B_1$ and $B_2\subseteq B_1$. This contradicts the maximality of $B_2$. So $T$ is a tree.

Suppose now that $G$ has a cut vertex. By {prf:ref}`prop-blocks` every cut vertex has degree at least $2$ in $T$.
By {prf:ref}`prop-tree-leaves` the tree $T$ has at least two leaves. They are blocks that contain exactly one
cut vertex.
:::

:::{prf:definition} $k$-connected graph, connectivity, edge connectivity
:label: def-vertex-connectivity

Let $G$ be a graph with at least one vertex, and let $k\in\mathbb{N}$. The graph $G$ is *$k$-connected* if it has
more than $k$ vertices and $G-S$ is connected for every set $S$ of fewer than $k$ vertices. The *connectivity*
$\kappa(G)$ of $G$ is the greatest $k$ for which $G$ is $k$-connected.

Let $G$ have at least two vertices. The *edge connectivity* $\lambda(G)$ of $G$ is the greatest $k$ for which $G$ is
$k$-edge-connected ({prf:ref}`def-edge-connectivity`).
:::

Every graph with at least one vertex is $0$-connected, and a $k$-connected graph is $\ell$-connected for every
$\ell\leq k$. A graph is $1$-connected if and only if it is connected and has at least two vertices. By
{prf:ref}`prop-cut-vertex` it is $2$-connected if and only if it is connected, has at least three vertices, and
has no cut vertex. The greatest $k$ in the definition of $\lambda(G)$ exists because a $k$-edge-connected graph with at
least two vertices has minimum degree at least $k$, by {prf:ref}`prop-edge-connectivity`. So $\lambda(G)$ is the
least number of elements of a set $F$ of edges for which $G-F$ is not connected. The graph with one vertex is
$k$-edge-connected for every $k$, and its connectivity is $0$.

:::{prf:theorem} Connectivity, edge connectivity, and minimum degree
:label: thm-connectivity-inequalities

Let $G$ be a graph with at least two vertices.

1. We have $\kappa(G)\leq\lambda(G)\leq\delta(G)$.
1. If $G$ is complete and has $n$ vertices, then $\kappa(G)=\lambda(G)=n-1$. If $G$ is not complete, $\kappa(G)$ is the
   least number of elements of a set of vertices that separates two vertices of $G$.
1. If $G$ is a complete bipartite graph whose classes have $m$ and $n$ elements, where $1\leq m\leq n$, then
   $\kappa(G)=\lambda(G)=m$.
1. We have $\kappa(G-v)\geq\kappa(G)-1$ for every vertex $v$ and $\kappa(G-e)\geq\kappa(G)-1$ for every edge $e$. If
   $H$ is a spanning subgraph of $G$, then $\kappa(H)\leq\kappa(G)$.
:::

:::{prf:proof}
(1) We have $\lambda(G)\leq\delta(G)$ by {prf:ref}`prop-edge-connectivity`. For the other inequality let $F$ be a
set of $\lambda(G)$ edges such that $G-F$ is not connected. By {prf:ref}`prop-connected-boundary` there is a set
$U$ of vertices with $\emptyset\neq U\neq V(G)$ such that all the edges of $G$ with one end in $U$ and the other end in
$W=V(G)\setminus U$ belong to $F$. So there are at most $\lambda(G)$ such edges.

If every vertex in $U$ is adjacent to every vertex in $W$, then

$$
\lambda(G)\geq|U|\,|W|\geq|U|+|W|-1\geq\kappa(G),
$$

where the second inequality holds because $(|U|-1)(|W|-1)\geq0$, and the third one because $G$ has more than
$\kappa(G)$ vertices. Otherwise there are $u\in U$ and $w\in W$ that are not adjacent. Let $S$ be the set of the
neighbours of $u$ in $W$ and of the vertices in $U\setminus\{u\}$ that have a neighbour in $W$. We assign to every
$s\in S\cap W$ the edge $us$, and to every $s\in S\cap U$ an edge with one end $s$ and the other end in $W$. These
edges are pairwise different, and they belong to $F$. So $|S|\leq\lambda(G)$. A path from $u$ to $w$ contains an edge
$xy$ with $x\in U$ and $y\in W$. If $x=u$, then $y\in S$, and otherwise $x\in S$. We have $u,w\notin S$. So $S$
separates $u$ from $w$, and $G$ is not $(|S|+1)$-connected. Hence $\kappa(G)\leq|S|\leq\lambda(G)$.

(2) Let $G$ be complete with $n$ vertices. If we remove fewer than $n$ vertices, a complete graph with at least one vertex
remains, and it is connected. So $G$ is $k$-connected if and only if $k<n$, and $\kappa(G)=n-1$. Since $\delta(G)=n-1$, we
have $\lambda(G)=n-1$ by (1).

Let $G$ not be complete. If $u$ and $w$ are not adjacent and $u\neq w$, the set $V(G)\setminus\{u,w\}$ separates $u$ from
$w$. Let $s$ be the least number of elements of a set that separates two vertices. Then $s\leq|V(G)|-2$. The graph $G-S$
is connected for every $S$ with $|S|<k$ if and only if $k\leq s$. So $G$ is $k$-connected if and only if $k\leq s$.

(3) Let $S$ be a set of fewer than $m$ vertices. Both classes contain an element outside $S$, say $a$ and $b$. In $G-S$
they are adjacent, and every other vertex is adjacent to one of them. So $G-S$ is connected, and $\kappa(G)\geq m$.
Moreover $\delta(G)=m$, and the assertion follows from (1).

(4) Let $k=\kappa(G)$. We may assume that $k\geq1$. The graph $G-v$ has at least $k$ vertices. If $S$ is a set of fewer
than $k-1$ vertices of $G-v$, then $(G-v)-S=G-(S\cup\{v\})$ is connected. So $G-v$ is $(k-1)$-connected.

Let $e=vw$ be an edge, and let $S$ be a set of fewer than $k-1$ vertices. If $S$ contains $v$ or $w$, then
$(G-e)-S=G-S$ is connected. Otherwise $(G-e)-S=(G-S)-e$. Suppose that it is not connected. Then $e$ is a bridge of the
connected graph $G-S$, and by {prf:ref}`prop-bridge` the graph $(G-S)-e$ has two components, one of which
contains $v$ and the other one $w$. Since $G-S$ has more than two vertices, it has a vertex $x$ different from $v$ and
$w$. By symmetry we may assume that $x$ belongs to the component of $v$. Then the set $S\cup\{v\}$ separates $x$ from
$w$ in $G$, and it has fewer than $k$ elements. This is a contradiction. So $G-e$ is $(k-1)$-connected.

If $H$ is $k$-connected, then $G$ has more than $k$ vertices, and for every set $S$ of fewer than $k$ vertices the graph
$G-S$ has the connected spanning subgraph $H-S$. So $G-S$ is connected by {prf:ref}`prop-graph-components`.
:::

The edge connectivity has the properties in (4) as well, by {prf:ref}`prop-edge-connectivity`
and {prf:ref}`prop-graph-components`, except that $\lambda(G-v)$ can be much smaller than $\lambda(G)$: if two complete graphs
with $n\geq2$ vertices have exactly one common vertex $v$, their union has the edge connectivity $n-1$, and $v$ is a cut
vertex.

:::{prf:example} Prescribed connectivity
:label: ex-prescribed-connectivity

Let $1\leq\kappa\leq\lambda\leq\delta$ be integers. There is a graph $G$ with $\kappa(G)=\kappa$,
$\lambda(G)=\lambda$, and $\delta(G)=\delta$.

Let $A=\{a_0,\dots,a_\delta\}$ and $B=\{b_0,\dots,b_\delta\}$ be disjoint sets with $\delta+1$ elements. In $G$ any two
different vertices in $A$ are adjacent, and any two different vertices in $B$. Moreover $G$ has the edges $a_ib_i$ for
$1\leq i\leq\kappa$ and $a_1b_j$ for $\kappa<j\leq\lambda$. These are $\lambda$ edges between $A$ and $B$.

Every vertex has degree at least $\delta$, and $a_0$ has degree $\delta$. So $\delta(G)=\delta$.

If we remove the $\lambda$ edges between $A$ and $B$, the graph is not connected any more. Conversely, let $F$ be a
set of edges such that $G-F$ is not connected. By {prf:ref}`prop-connected-boundary` there is a set $U$ of
vertices with $\emptyset\neq U\neq V(G)$ such that $F$ contains all the edges between $U$ and $V(G)\setminus U$. If
$U$ contains some but not all the elements of $A$, say $i$ of them, then $F$ has at least
$i(\delta+1-i)\geq\delta\geq\lambda$ elements. The same holds for $B$. Otherwise $U=A$ or $U=B$, and $F$ has at least
$\lambda$ elements. So $\lambda(G)=\lambda$.

The set $\{a_1,\dots,a_\kappa\}$ separates $a_0$ from $b_0$. Let $S$ be a set of fewer than $\kappa$ vertices. There is an
index $i$ with $1\leq i\leq\kappa$ and $a_i,b_i\notin S$. Any two vertices in $A\setminus S$ are adjacent or equal, and so
are any two vertices in $B\setminus S$, and $a_i$ and $b_i$ are adjacent. So $G-S$ is connected. Hence
$\kappa(G)=\kappa$.
:::

:::{prf:proposition} Large minimum degree
:label: prop-large-minimum-degree

Let $G$ be a graph with $n\geq2$ vertices. If $\delta(G)\geq(n-1)/2$, then $G$ is connected and
$\lambda(G)=\delta(G)$.
:::

:::{prf:proof}
Let $\delta=\delta(G)$. Let $F$ be a set of edges such that $G-F$ is not connected. By
{prf:ref}`prop-connected-boundary` there is a set $U$ of vertices with $\emptyset\neq U\neq V(G)$ such that $F$
contains all the edges between $U$ and $V(G)\setminus U$. We may assume that $|U|\leq n/2$, and hence
$|U|\leq\delta+\frac12$. So $1\leq|U|\leq\delta$, since $|U|$ is an integer and $\delta\geq1$. Every vertex in $U$ has at
most $|U|-1$ neighbours in $U$, and so at least $\delta-|U|+1$ neighbours outside $U$. Therefore

$$
|F|\geq|U|\,(\delta-|U|+1)=\delta+(|U|-1)(\delta-|U|)\geq\delta.
$$

So $\lambda(G)\geq\delta\geq1$. In particular $G$ is connected. The inequality $\lambda(G)\leq\delta$ is part of
{prf:ref}`thm-connectivity-inequalities`.
:::

The bound cannot be lowered. If $n=2m$ with $m\geq2$, the disjoint union of two complete graphs with $m$ vertices has the
minimum degree $m-1=(n-2)/2$ and the edge connectivity $0$.

:::{prf:theorem} Menger's theorem
:label: thm-menger

Let $G$ be a graph, and let $A$ and $B$ be sets of vertices. The least number of elements of a set of vertices that
separates $A$ from $B$ is equal to the greatest number of pairwise disjoint paths from $A$ to $B$.
:::

:::{prf:proof}
Let $k$ be the least number of elements of a set that separates $A$ from $B$. If $S$ separates $A$ from $B$, then $S$
has an element in every path from $A$ to $B$, and for disjoint paths these elements are different. So there are at
most $k$ pairwise disjoint paths. We show by induction on the number of edges that there are $k$ pairwise disjoint
paths from $A$ to $B$.

If $G$ has no edge, every path has length $0$, and $A\cap B$ is the smallest set that separates $A$ from $B$. So $|A\cap
B|=k$, and the elements of $A\cap B$ give $k$ disjoint paths.

Let $e$ be an edge, and let $G'=G-e$. If every set that separates $A$ from $B$ in $G'$ has at least $k$ elements, the
assertion follows from the induction hypothesis for $G'$. So we may assume that there is a set $S$ with $|S|<k$ that
separates $A$ from $B$ in $G'$. Since $S$ does not separate $A$ from $B$ in $G$, there is a path $P$ from $A$ to $B$
in $G$ that contains no element of $S$, and $e$ is an edge of $P$. Let $e=xy$, where $P$ passes through $x$ before
$y$. In particular $x,y\notin S$. Let

$$
X=S\cup\{x\},\qquad Y=S\cup\{y\}.
$$

Every path from $A$ to $B$ in $G$ that contains no element of $S$ has the edge $e$. So $X$ and $Y$ separate $A$ from
$B$ in $G$, and they have at least $k$ elements. Hence $|S|=k-1$ and $|X|=|Y|=k$.

We claim that a set $T$ that separates $A$ from $X$ in $G'$ separates $A$ from $B$ in $G$. Let $Q$ be a path from $A$
to $B$ in $G$, and let $z$ be the first vertex of $Q$ in $X$. Let $Q_1$ be the part of $Q$ up to $z$. If $e$ is not an
edge of $Q_1$, then $Q_1$ is a path from $A$ to $X$ in $G'$, and it contains an element of $T$. Suppose that $e$ is an
edge of $Q_1$. Then $x$ is a vertex of $Q_1$, so $z=x$, and $y$ is the vertex of $Q$ before $x$. The part of $Q$ up to
$y$ and the part of $P$ that starts at $y$ do not have the edge $e$ and contain no element of $S$. They form a walk
from $A$ to $B$ in $G'$ that avoids $S$. This is a contradiction, since $S$ separates $A$ from $B$ in $G'$.

It follows that $|T|\geq k$ for every such $T$. By the induction hypothesis there are $k$ pairwise disjoint paths from
$A$ to $X$ in $G'$. Since $|X|=k$, every element of $X$ is the end of exactly one of them. We denote by $P_z$ the path
that ends in $z\in X$. It contains no element of $X$ other than $z$, because this element would also be a vertex of
another one of the paths. If we reverse all paths and exchange the roles of $A$ and $B$ and of $x$ and $y$, we see in
the same way that there are pairwise disjoint paths $Q_z$ in $G'$ for $z\in Y$, where $Q_z$ starts in $z$, ends in
$B$, and contains no element of $Y$ other than $z$.

Let $u$ be a common vertex of $P_z$ and $Q_w$, where $z\in X$ and $w\in Y$. If $u\notin S$, then the part of $P_z$ up
to $u$ contains no element of $S$, since $z$ is the only vertex of $P_z$ in $X$ and it is the last one. In the same
way the part of $Q_w$ that starts at $u$ contains no element of $S$. Together they form a walk from $A$ to $B$ in $G'$
that avoids $S$, a contradiction. So $u\in S$, and then $u=z$ and $u=w$.

Therefore $P_z$ and $Q_z$ form a path from $A$ to $B$ for every $z\in S$, and $P_x$, the edge $e$, and $Q_y$ form another
one. These $k$ paths are pairwise disjoint.
:::

:::{prf:corollary} Paths between two vertices
:label: cor-menger-paths

Let $a$ and $b$ be different vertices of a graph $G$.

1. If $a$ and $b$ are not adjacent, the least number of elements of a set of vertices that separates $a$ from $b$ is
   equal to the greatest number of paths from $a$ to $b$ no two of which have a common inner vertex.
1. The least number of elements of a set $F$ of edges such that $a$ and $b$ are not joined in $G-F$ is equal to the
   greatest number of paths from $a$ to $b$ no two of which have a common edge. So $a$ and $b$ are $k$-edge-connected
   if and only if there are $k$ such paths.
:::

:::{prf:proof}
(1) We apply {prf:ref}`thm-menger` to the graph $G-\{a,b\}$ and to the sets $N(a)$ and $N(b)$. Since $a$ and $b$
are different and not adjacent, every path from $a$ to $b$ has at least one inner vertex, and its inner vertices form
a path from $N(a)$ to $N(b)$ in $G-\{a,b\}$. Conversely, we obtain a path from $a$ to $b$ from every path from $N(a)$
to $N(b)$ in $G-\{a,b\}$ if we add $a$ and $b$. So a set of vertices other than $a$ and $b$ separates $a$ from $b$ in
$G$ if and only if it separates $N(a)$ from $N(b)$ in $G-\{a,b\}$, and the two kinds of families of paths correspond
to each other.

(2) Let $H$ be the graph whose vertices are the edges of $G$, and in which two different edges are adjacent if they have a
common end. Let $A$ be the set of the edges at $a$, and let $B$ be the set of the edges at $b$. We apply
{prf:ref}`thm-menger` to $H$, $A$, and $B$.

Let $e_1,\dots,e_n$ be the edges of a path from $a$ to $b$ in $G$, in this order. Then $(e_1,\dots,e_n)$ is a path
from $A$ to $B$ in $H$. Conversely, let $(e_1,\dots,e_n)$ be a path from $A$ to $B$ in $H$. All the ends of the edges
$e_1,\dots,e_n$ are joined in the subgraph of $G$ with these edges, since consecutive edges have a common end. So
there is a path from $a$ to $b$ in $G$ all of whose edges belong to $\{e_1,\dots,e_n\}$. Hence a set $F$ of edges of
$G$ separates $A$ from $B$ in $H$ if and only if every path from $a$ to $b$ in $G$ has an edge in $F$, that is, if $a$
and $b$ are not joined in $G-F$. Moreover there are $m$ disjoint paths from $A$ to $B$ in $H$ if and only if there are
$m$ paths from $a$ to $b$ in $G$ no two of which have a common edge. This gives the first assertion. The second one
follows from it, because $a$ and $b$ are $k$-edge-connected if and only if every set $F$ as above has at least $k$
elements.
:::

If $a$ and $b$ are adjacent, no set of vertices separates them. The greatest number of paths without common inner
vertices is then one more than the greatest number of such paths in $G-ab$.

:::{prf:theorem} Menger's theorem for $k$-connected graphs
:label: thm-menger-global

Let $G$ be a graph with at least two vertices, and let $k\geq1$.

1. The graph $G$ is $k$-connected if and only if for any two different vertices $a$ and $b$ there are $k$ different
   paths from $a$ to $b$ no two of which have a common inner vertex.
1. The graph $G$ is $k$-edge-connected if and only if for any two different vertices $a$ and $b$ there are $k$
   paths from $a$ to $b$ no two of which have a common edge.
:::

:::{prf:proof}
(1) Suppose that there are such paths for any two different vertices. Let $a$ and $b$ be two vertices, and consider $k$
different paths from $a$ to $b$ without common inner vertices. At most one of them has length $1$, and the other ones have
different inner vertices. So $G$ has at least $2+(k-1)=k+1$ vertices. Let $S$ be a set of fewer than $k$ vertices. If
$a,b\notin S$ are different, at least one of the $k$ paths from $a$ to $b$ contains no element of $S$. So $G-S$ is
connected.

Conversely, let $G$ be $k$-connected, and let $a\neq b$ be vertices. A set that separates $a$ from $b$ has at least
$k$ elements. So the assertion follows from {prf:ref}`cor-menger-paths` if $a$ and $b$ are not adjacent. Let $a$
and $b$ be adjacent, and let $G'=G-ab$. It suffices to find $k-1$ paths from $a$ to $b$ in $G'$ without common inner
vertices, because $(a,b)$ is another path in $G$. Suppose that there are no such paths. By
{prf:ref}`cor-menger-paths` there is a set $S$ with at most $k-2$ elements that separates $a$ from $b$ in $G'$.
Since $G$ has more than $k$ vertices, there is a vertex $v$ outside $S\cup\{a,b\}$. In $G'-S$ it is not joined to both
$a$ and $b$. By symmetry we may assume that it is not joined to $a$. A path from $v$ to $a$ in $G$ that does not
contain $b$ does not have the edge $ab$, so it is a path in $G'$ and contains an element of $S$. Hence $S\cup\{b\}$
separates $v$ from $a$ in $G$. This set has at most $k-1$ elements, which contradicts the assumption that $G$ is
$k$-connected.

(2) This is {prf:ref}`cor-menger-paths`(2), applied to all pairs of different vertices.
:::

:::{prf:corollary} Disjoint paths and fans
:label: cor-fan

Let $k\geq1$, and let $G$ be a $k$-connected graph.

1. Let $A$ and $B$ be sets of at least $k$ vertices. There are $k$ pairwise disjoint paths from $A$ to $B$ such
   that the first vertex of each path is its only vertex in $A$ and the last one is its only vertex in $B$.
1. Let $v$ be a vertex, and let $B$ be a set of at least $k$ vertices with $v\notin B$. There are $k$ paths from $v$ to
   $B$ such that $v$ is the only common vertex of any two of them and the last vertex of each path is its only vertex in
   $B$.
:::

:::{prf:proof}
(1) Let $S$ be a set of fewer than $k$ vertices. There are $a\in A\setminus S$ and $b\in B\setminus S$, and they are
joined in $G-S$. So $S$ does not separate $A$ from $B$. By {prf:ref}`thm-menger` there are $k$ disjoint paths from
$A$ to $B$. We end each of them at its first vertex in $B$, and then we let it start at its last vertex in $A$.

(2) Let $S$ be a set of fewer than $k$ vertices of $G-v$. There is an element $b\in B\setminus S$, and it is joined to
$v$ in $G-S$ by a path. If we omit $v$ from this path, we obtain a path from $N(v)$ to $B$ in $G-v$ that avoids $S$.
So $S$ does not separate $N(v)$ from $B$ in $G-v$. By {prf:ref}`thm-menger` there are $k$ disjoint paths from
$N(v)$ to $B$ in $G-v$. We end each of them at its first vertex in $B$, and we add $v$ at the beginning.
:::

:::{prf:theorem} Cycles through given vertices
:label: thm-cycles-through-vertices

Let $k\geq2$, and let $G$ be a $k$-connected graph. For every set $X$ of at most $k$ vertices there is a cycle in $G$ that
contains all the elements of $X$. There is a $k$-connected graph with a set of $k+1$ vertices that is not contained in the
set of the vertices of a cycle.
:::

:::{prf:proof}
By {prf:ref}`thm-connectivity-inequalities` we have $\delta(G)\geq k\geq2$. So the connected graph $G$ has no
vertex of degree $1$ and more than two vertices, and by {prf:ref}`prop-tree-leaves` it is not a tree. Hence it
has a cycle. We choose a cycle $C$ that contains as many elements of $X$ as possible. Suppose that there is an
$x\in X$ that is not a vertex of $C$. Let $Y$ be the set of the elements of $X$ that are vertices of $C$. Then
$|Y|\leq k-1$.

Suppose first that $C$ has fewer than $k$ vertices. Let $\ell$ be their number. The graph $G$ is $\ell$-connected, and
by {prf:ref}`cor-fan`(2) there are $\ell$ paths from $x$ to the vertices of $C$, with different ends, that have
only $x$ in common and only their last vertices in $C$. So every vertex of $C$ is the end of one of these paths. Let
$c$ and $c'$ be consecutive vertices of $C$. We replace the edge $cc'$ of $C$ by the path from $c$ to $x$ and the path
from $x$ to $c'$. This gives a cycle that contains $x$ and all the vertices of $C$, which contradicts the choice of
$C$.

Suppose now that $C$ has at least $k$ vertices. By {prf:ref}`cor-fan`(2) there are $k$ paths from $x$ to vertices
of $C$, with different ends, that have only $x$ in common and only their last vertices in $C$. Let $D$ be the set of
these last vertices. It has $k$ elements. We claim that there are different elements $c$ and $c'$ of $D$ such that one
of the two parts of $C$ between $c$ and $c'$ has no inner vertex in $Y$. If $Y=\emptyset$, this holds for any two
elements of $D$. If $Y\neq\emptyset$, we go around $C$ in one direction and assign to each vertex of $C$ the last
element of $Y$ that we have met, which is the vertex itself if it belongs to $Y$. Since $|D|>|Y|$, two different
elements of $D$ are assigned to the same $y\in Y$, and the part of $C$ from the first to the second of them has no
inner vertex in $Y$. This proves the claim. We replace this part of $C$ by the path from $c$ to $x$ and the path from
$x$ to $c'$. The result is a cycle that contains $x$ and all the elements of $Y$. This contradicts the choice of $C$.

For the last assertion let $G$ be a complete bipartite graph whose classes have $k$ and $k+1$ elements. It is
$k$-connected by {prf:ref}`thm-connectivity-inequalities`. A cycle passes alternately through the two classes, so
it contains at most $k$ vertices of each class. Hence no cycle contains all $k+1$ elements of the larger class.
:::

:::{prf:theorem} $2$-connected graphs
:label: thm-two-connected-graphs

For a graph $G$ with at least three vertices the following are equivalent.

1. $G$ is $2$-connected.
1. For any two vertices of $G$ there is a cycle that contains both of them.
1. $G$ has no isolated vertex, and for any two edges of $G$ there is a cycle that has both of them as edges.
1. There are subgraphs $G_0,\dots,G_m$ of $G$ with $G_m=G$ such that $G_0$ consists of the vertices and edges of a
   cycle, and for $1\leq i\leq m$ the graph $G_i$ arises from $G_{i-1}$ by adding the vertices and the edges of a path
   of positive length whose ends are two different vertices of $G_{i-1}$ and whose inner vertices and edges do not
   belong to $G_{i-1}$.
:::

:::{prf:proof}
(1) implies (2) by {prf:ref}`thm-cycles-through-vertices` for $k=2$.

(2) implies (1). Two different vertices on a cycle are joined, and they are still joined if we remove another vertex
of $G$. So $G$ is connected, and $G-x$ is connected for every vertex $x$.

(1) implies (3). Since $G$ is connected and has at least three vertices, it has no isolated vertex and at least two
edges. So it suffices to consider two different edges $e=ab$ and $f=cd$. By {prf:ref}`cor-fan`(1) there are two
disjoint paths from $\{a,b\}$ to $\{c,d\}$. We may assume that the first one, $P$, goes from $a$ to $c$, and the
second one, $Q$, from $b$ to $d$. Since $P$ contains neither $b$ nor $d$, and $Q$ contains neither $a$ nor $c$,
neither $e$ nor $f$ is an edge of $P$ or of $Q$. If $P$ and $Q$ both had length $0$, we would have $e=f$. So we obtain
a cycle from $P$, $f$, the reverse of $Q$, and $e$.

(3) implies (2). Let $a$ and $b$ be different vertices. They are not isolated. So there are an edge $e$ at $a$ and an
edge $f$ at $b$. If $e\neq f$, a cycle with the edges $e$ and $f$ contains $a$ and $b$. If $e=f=ab$, let $c$ be a
third vertex. There is an edge at $c$, and a cycle that has this edge and the edge $ab$ contains $a$ and $b$.

(1) implies (4). As in the proof of {prf:ref}`thm-cycles-through-vertices` the graph $G$ has a cycle. So there are
subgraphs $G_0,\dots,G_m$ with the properties in (4) except perhaps $G_m=G$. We choose them such that $H=G_m$ has as
many edges as possible. If $v$ and $w$ are vertices of $H$ and $vw$ is an edge of $G$, then $vw$ is an edge of $H$,
since otherwise we could add the path $(v,w)$. So if $H\neq G$, then $V(H)\neq V(G)$. Since $G$ is connected, there is
an edge $vw$ of $G$ with $v\in V(H)$ and $w\notin V(H)$. The graph $G-v$ is connected. So it has a path from $w$ to an
element of $V(H)\setminus\{v\}$, and we end it at its first vertex in $V(H)$. If we add $v$ at the beginning, we
obtain a path whose ends are two different vertices of $H$ and whose inner vertices and edges do not belong to $H$. So
we could add it to $H$, a contradiction.

(4) implies (1). The vertices and edges of a cycle form a $2$-connected graph, because the other vertices of the cycle
form a path if we remove one. Let $H$ be a $2$-connected graph, and let $H'$ arise from $H$ by adding a path $P$ from
$u$ to $w$ as in (4). Then $H'$ is connected. Let $x$ be a vertex of $H'$. If $x$ is an inner vertex of $P$, the graph
$H$ is connected, and the vertices of $P$ other than $x$ form two paths, one of which contains $u$ and the other one
$w$. If $x$ is not an inner vertex of $P$, the graph $H-x$ is connected, and the vertices of $P$ other than $x$ form a
path that contains $u$ or $w$. In both cases $H'-x$ is connected by {prf:ref}`prop-connected-union`. So $H'$ is
$2$-connected. By induction $G$ is $2$-connected.
:::

:::{prf:proposition} Harary graphs
:label: prop-harary-graphs

Let $k$ and $n$ be integers with $2\leq k<n$. The least number of edges of a $k$-connected graph with $n$ vertices is
$\lceil kn/2\rceil$. The least number of edges of a $1$-connected graph with $n\geq2$ vertices is $n-1$.
:::

:::{prf:proof}
For $k=1$ the assertion follows from {prf:ref}`cor-connected-number-of-edges`, and the trees with $n$ vertices
have $n-1$ edges. Let $k\geq2$. If $G$ is $k$-connected, then $\delta(G)\geq k$ by
{prf:ref}`thm-connectivity-inequalities`, and $2|E(G)|\geq kn$ by {prf:ref}`thm-degree-sum`. It remains to
construct a $k$-connected graph with $n$ vertices and $\lceil kn/2\rceil$ edges. Let $r\geq1$ be the integer with
$k=2r$ or $k=2r+1$. The vertices are the elements of $\mathbb{Z}/n\mathbb{Z}$, which we imagine on a circle. Let $G_0$
be the graph in which $i$ is adjacent to $i\pm1,\dots,i\pm r$ for every $i$. Since $2r\leq k<n$, these are $2r$
different elements, and $G_0$ has $rn$ edges.

*Separating sets of $G_0$.* Let $S$ be a set of vertices, and let $a$ and $b$ be different vertices outside $S$.
There are two arcs of the circle from $a$ to $b$. Suppose that one of them does not contain $r$ consecutive elements
of $S$. We go from $a$ to $b$ along this arc and omit the elements of $S$. Each step leads from a vertex to another
one at a distance of at most $r$ on the circle, and so to an adjacent one. Hence $a$ and $b$ are joined in $G_0-S$. So
if $S$ separates $a$ from $b$, then both arcs contain $r$ consecutive elements of $S$, and $|S|\geq2r$.

*Even $k$.* Let $k=2r$. Then $G_0$ has $kn/2$ edges, and it is $k$-connected by what we have just shown.

*Odd $k$.* Let $k=2r+1$, and let $m=\lfloor n/2\rfloor$. We add edges to $G_0$. If $n=2m$, we add the edges
between $i$ and $i+m$ for all $i$. These are $m$ edges, and the new graph $G$ has $rn+n/2=kn/2$ edges. If $n=2m+1$, we
add the edges between $i$ and $i+m$ for $i=0,1,\dots,m$. These are $m+1$ edges, and every element of
$\mathbb{Z}/n\mathbb{Z}$ is an end of at least one of them. The new graph $G$ has
$rn+(n+1)/2=(kn+1)/2=\lceil kn/2\rceil$ edges. Since $n\geq2r+2$, we have $m>r$, so that the new edges do not belong
to $G_0$. In both cases every vertex $i$ is an end of a new edge whose other end is $i+m$ or $i+n-m$.

Let $S$ be a set of fewer than $k$ vertices, that is, $|S|\leq2r$. If $G_0-S$ is connected, then so is $G-S$.
Otherwise $S$ separates two vertices $a$ and $b$ in $G_0$. So each of the two arcs from $a$ to $b$ contains $r$
consecutive elements of $S$, and $S$ has no other elements. Hence the vertices outside $S$ form two nonempty arcs $I$
and $J$, and between them there are on both sides $r$ elements of $S$. Each of $I$ and $J$ is connected in $G_0-S$,
because $r\geq1$. Let $s=|I|\leq|J|$. Then $2s\leq n-2r$, and so $s\leq m-r$. Numbering the vertices anew along the
circle we may write

$$
I=\{c,c+1,\dots,c+s-1\},\qquad J=\{c+s+r,\dots,c+n-r-1\}.
$$

Let $i=c+t$ be an element of $I$, where $0\leq t\leq s-1\leq m-r-1$. It is an end of a new edge whose other end is
$c+t+m'$ with $m'=m$ or $m'=n-m$. Here $t+m'\geq m\geq s+r$ and $t+m'\leq(m-r-1)+(n-m)=n-r-1$. So the other end
belongs to $J$. Hence $G-S$ is connected. Since $n>k$, the graph $G$ is $k$-connected.
:::

% history

Menger proved his theorem in 1927 in a paper on the theory of curves ({cite}`Goring2002`; Theorem
3.3.1 of {cite}`Diestel2025`). The proof on this page is by induction on the number of edges, like
the short proof that Göring published in 2002 (pp. 111–112 of {cite}`Goring2002`). He contracts an
edge, and here it is deleted. This version is in Schrijver's lecture notes, for directed graphs
(Theorem 4.1 of {cite}`Schrijver2017`). The book of Diestel has three different proofs (Section
3.3 of {cite}`Diestel2025`).

Cut vertices and the decomposition of a graph into its blocks were studied by Whitney in a paper
of 1932 (Theorems 5–12, pp. 342–344 of {cite}`Whitney1932`). There he also proves the
characterisations of $2$-connected graphs by cycles through two vertices and by the addition of
paths (Theorems 7 and 19 of {cite}`Whitney1932`). The characterisation of $k$-connected graphs by
paths is his as well, and he published it in the same year (Chapter 2, Theorem 7.5 of
{cite}`HandbookCombinatorics1995`). The theorem on cycles through given vertices was proved by
Dirac in 1960 (Chapter 1, Theorem 4.4 of {cite}`HandbookCombinatorics1995`). Watkins and Mesner
determined in 1967 the $k$-connected graphs in which some set of $k+1$ vertices is not contained
in a cycle (Chapter 1, Remark 4.5 of {cite}`HandbookCombinatorics1995`). That the edge
connectivity of a graph with $n$ vertices is equal to the minimum degree $\delta$ if
$n\leq2\delta+1$ is a result of Chartrand from 1966 (Corollary 3.10 of
{cite}`HellwigVolkmann2003`). Hellwig and Volkmann prove it under weaker conditions on the
degrees, and also for directed graphs (Theorem 2.3 of {cite}`HellwigVolkmann2003`). The graphs in
the proof of {prf:ref}`prop-harary-graphs` are known as Harary graphs.

% formalisation-note

Most results of this page are formalised in Tau Ceti, by the Tau Ceti contributors, in the folder
`TauCeti/Combinatorics/SimpleGraph/Connectivity`: cut vertices, blocks, and the block graph in the files
`CutVertex.lean`, `Block.lean`, and `BlockCut/Forest.lean`, the connectivity in
`VertexConnectivity.lean`, Menger's theorem in `Menger.lean`, fans in `Fan.lean`, cycles through
given vertices in `PrescribedCycle.lean` and `CommonCycle.lean`, and the construction of $2$-connected
graphs in `Ear/Open.lean`. The theorem on paths without common edges is proved in
`TauCeti/Combinatorics/Graph/Connectivity/Menger/Edge.lean`, also for graphs with multiple edges.
