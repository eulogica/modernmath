(sec-hamiltonian-graphs)=
# Hamiltonian graphs

A Hamiltonian cycle of a graph is a cycle that passes through every vertex. Eulerian trails, which use every edge
once, are easy to recognise by the degrees of the vertices, but there is no such simple criterion for Hamiltonian
cycles. There are good sufficient conditions, which ask for many edges at each vertex, or for a large connectivity.

Consider for example the graph of the cube. Its vertices are the words of length three in the letters $0$ and $1$, and
two words are adjacent if they differ in exactly one place. The closed walk

$$
(000,\,001,\,011,\,010,\,110,\,111,\,101,\,100,\,000)
$$

is a Hamiltonian cycle: consecutive words differ in one place, and each of the eight words occurs once, except that
the first one is also the last one. All degrees in this graph are odd, so it has no Euler tour. On the other hand, let
five vertices be divided into a class $A$ with two elements and a class $B$ with three, and let the edges be the six
pairs of a vertex in $A$ and one in $B$. This graph has no Hamiltonian cycle: a cycle passes alternately through the
two classes, so it contains equally many vertices of both.

This page contains the following statements.

* {prf:ref}`def-hamiltonian-graph`: Hamiltonian cycles, Hamiltonian paths, and Hamiltonian graphs.
* {prf:ref}`ex-hamiltonian-graphs`: cycles, complete graphs, complete bipartite graphs, and cubes.
* {prf:ref}`prop-hamiltonian-toughness`: if $s$ vertices are removed from a Hamiltonian graph, at most $s$
  components remain.
* {prf:ref}`prop-petersen-graph`: the Petersen graph is not Hamiltonian.
* {prf:ref}`lem-hamiltonian-degree-sum`: adding an edge between two vertices of large degree.
* {prf:ref}`def-degree-closure`: the closure of a graph.
* {prf:ref}`thm-bondy-chvatal`: a graph is Hamiltonian if and only if its closure is.
* {prf:ref}`thm-ore-dirac`: Ore's theorem and Dirac's theorem on graphs with large degrees.
* {prf:ref}`thm-chvatal-degree-condition`: Chvátal's condition on the sequence of the degrees, which is the
  best possible one.
* {prf:ref}`cor-posa-condition`: Pósa's condition on the number of vertices of small degree.
* {prf:ref}`cor-hamiltonian-path-degrees`: a condition for a Hamiltonian path.
* {prf:ref}`thm-chvatal-erdos`: the Chvátal–Erdős theorem on graphs whose connectivity is at least the
  independence number.

All graphs on this page are finite. The notation for graphs is that of {prf:ref}`def-graph`, {prf:ref}`def-subgraph`,
and {prf:ref}`def-vertex-degree`. The connectivity $\kappa(G)$ is defined in {prf:ref}`def-vertex-connectivity`, and the
independence number $\alpha(G)$ in {prf:ref}`def-graph-clique`.

:::{prf:definition} Hamiltonian graph
:label: def-hamiltonian-graph

Let $G$ be a graph. A *Hamiltonian cycle* of $G$ is a cycle in $G$ that contains every vertex of $G$. A
*Hamiltonian path* of $G$ is a path in $G$ that contains every vertex of $G$. The graph $G$ is *Hamiltonian*
if it has a Hamiltonian cycle.
:::

A Hamiltonian graph with $n$ vertices has $n\geq3$, and a Hamiltonian cycle has length $n$. If we remove an edge from
a Hamiltonian cycle, a Hamiltonian path remains. If $H$ is a spanning subgraph of $G$ and $H$ is Hamiltonian, then so
is $G$.

:::{prf:example} Hamiltonian graphs
:label: ex-hamiltonian-graphs

1. Every complete graph with at least three vertices is Hamiltonian, because any enumeration of its vertices gives
   a Hamiltonian cycle.
1. A complete bipartite graph whose classes have $m$ and $n$ elements is Hamiltonian if and only if $m=n\geq2$. A
   cycle passes alternately through the two classes, so the condition is necessary. Conversely, if $a_1,\dots,a_n$ and
   $b_1,\dots,b_n$ are the two classes and $n\geq2$, then $(a_1,b_1,a_2,b_2,\dots,a_n,b_n,a_1)$ is a Hamiltonian cycle.
1. For $d\geq1$ let $Q_d$ be the graph of the cube of dimension $d$. Its vertices are the words of length $d$ in
   the letters $0$ and $1$, and two words are adjacent if they differ in exactly one place. It is Hamiltonian for
   $d\geq2$. To see this we note first that $Q_1$ has a Hamiltonian path. Let $(v_1,\dots,v_N)$ be a Hamiltonian path
   of $Q_d$. We write $v0$ and $v1$ for the words that arise from $v$ by adding a letter at the end. Then

$$
  (v_10,\,v_20,\,\dots,\,v_N0,\,v_N1,\,\dots,\,v_21,\,v_11,\,v_10)
$$

   is a Hamiltonian cycle of $Q_{d+1}$, and so $Q_{d+1}$ also has a Hamiltonian path. The assertion follows by induction.
:::

:::{prf:proposition} Removing vertices from a Hamiltonian graph
:label: prop-hamiltonian-toughness

Let $G$ be a graph, and let $S$ be a set of vertices of $G$.

1. If $G$ is Hamiltonian and $S\neq\emptyset$, then $G-S$ has at most $|S|$ components. In particular $G$ is
   $2$-connected.
1. If $G$ has a Hamiltonian path, then $G-S$ has at most $|S|+1$ components.
:::

:::{prf:proof}
(1) Let $C$ be a Hamiltonian cycle. If we remove the elements of $S$ from $C$, at most $|S|$ paths remain, since
between two elements of $S$ that follow each other on $C$ there is at most one path. Every vertex of $G-S$ belongs to
one of these paths, and the vertices of a path belong to the same component of $G-S$. So there are at most $|S|$
components. If $S$ has one element, then $G-S$ has at least two vertices and exactly one component. Moreover $G$ is
connected and has at least three vertices. So it is $2$-connected.

(2) If we remove the elements of $S$ from a Hamiltonian path, at most $|S|+1$ paths remain.
:::

A connected graph $G$ is called *tough* if $G-S$ has at most $|S|$ components for every nonempty set $S$ of
vertices. The next proposition shows that a tough graph need not be Hamiltonian.

:::{prf:proposition} Petersen graph
:label: prop-petersen-graph

The *Petersen graph* $P$ is the graph whose vertices are the subsets of $\{1,2,3,4,5\}$ with two elements, and in
which two vertices are adjacent if they are disjoint.

1. The graph $P$ has ten vertices, it is $3$-regular, and its girth is $5$.
1. We have $\kappa(P)=3$ and $\alpha(P)=4$. For every nonempty set $S$ of vertices, $P-S$ has at most $|S|$ components.
1. The graph $P$ is not Hamiltonian, but it has a Hamiltonian path.
:::

:::{prf:proof}
We write $ij$ for the set $\{i,j\}$.

(1) There are $\binom52=10$ vertices, and the vertices that are adjacent to a vertex $v$ are the three subsets with
two elements of the complement of $v$. Three pairwise disjoint sets with two elements would need six elements, so $P$
has no cycle of length $3$. Two different vertices that are not adjacent have the form $ij$ and $ik$, and their only
common neighbour is the complement of $\{i,j,k\}$. In a cycle of length $4$ the first and the third vertex are not
adjacent, because there is no cycle of length $3$, and they have two common neighbours. So there is no cycle of length
$4$. Finally $(12,34,15,23,45,12)$ is a cycle of length $5$.

(2) For a set $U$ of vertices let $e(U)$ be the number of the edges between $U$ and its complement. Clearly $e(U)$
does not change if we replace $U$ by its complement. Let $f$ be the number of the edges of $P[U]$. By counting the
ends in $U$ of all edges we obtain $e(U)=3|U|-2f$. Let $1\leq|U|\leq4$. Since the girth is $5$, the graph $P[U]$ has
no cycle, and so $f\leq|U|-1$ by {prf:ref}`cor-tree-number-of-edges`. Hence $e(U)\geq|U|+2$. Let $|U|=5$. If
$P[U]$ has a cycle, its length is $5$, and $P[U]$ has no other edges, since another one would give a shorter cycle. So
$f\leq5$ and $e(U)\geq5$. In all these cases $e(U)\geq3$, and $e(U)=3$ only if $|U|=1$.

Let $S$ be a nonempty set of vertices, and let $c$ be the number of components of $P-S$. Let $c\geq2$. Every edge
between the vertex set of a component and its complement has an end in $S$. So for every component there are at least
$3$ edges between it and $S$, and hence $3c\leq3|S|$, because there are at most $3|S|$ edges with an end in $S$. This
shows that $c\leq|S|$, which is also true for $c\leq1$.

In particular $P-S$ is connected if $|S|=1$. So $P$ is connected as well, because every vertex has a neighbour.
Let $|S|=2$, and suppose that $c=2$. Then equality holds in the
estimates above, so $e(U)=3$ for the vertex sets $U$ of both components. Then $U$ or its complement has exactly one
element. So each of the two components has one or nine vertices. This is impossible, since together they have eight
vertices. So $P-S$ is connected, and $\kappa(P)\geq3$. By {prf:ref}`thm-connectivity-inequalities` we have
$\kappa(P)\leq\delta(P)=3$.

An independent set consists of sets with two elements any two of which have a common element. If it contains $ij$ and
$ik$, every other element is $jk$ or contains $i$. If it contains $jk$, it has no other element, because a set that
contains $i$ and meets $jk$ is $ij$ or $ik$. Otherwise all its elements contain $i$, and there are at most four of
them. So $\alpha(P)=4$, and the four sets that contain $1$ form an independent set.

(3) Suppose that $(v_0,\dots,v_9,v_0)$ is a Hamiltonian cycle. We read the indices modulo $10$. Every $v_i$ has
exactly one neighbour $v_j$ with $j\neq i\pm1$. Since $P$ has no cycle of length $3$ or $4$, we have
$j\in\{i+4,i+5,i+6\}$. If $v_i$ and $v_{i+5}$ were adjacent for every $i$, then $(v_0,v_1,v_6,v_5,v_0)$ would be a
cycle of length $4$. So we may assume, after a change of the numbering, that $v_0$ and $v_4$ are adjacent. The third
neighbour of $v_5$ is $v_9$, $v_0$, or $v_1$. It is not $v_0$, whose neighbours are $v_1$, $v_4$, and $v_9$. If it is
$v_9$, then $(v_0,v_4,v_5,v_9,v_0)$ is a cycle of length $4$. If it is $v_1$, then $(v_0,v_4,v_5,v_1,v_0)$ is a cycle
of length $4$. This is a contradiction. The path

$$
(12,\,34,\,15,\,23,\,45,\,13,\,24,\,35,\,14,\,25)
$$

is a Hamiltonian path.
:::

:::{prf:lemma} Vertices with a large degree sum
:label: lem-hamiltonian-degree-sum

Let $G$ be a graph with $n$ vertices, and let $u$ and $v$ be different vertices that are not adjacent, with
$d(u)+d(v)\geq n$. Then $G$ is Hamiltonian if and only if $G+uv$ is Hamiltonian.
:::

:::{prf:proof}
If $G$ is Hamiltonian, so is $G+uv$. Conversely, let $C$ be a Hamiltonian cycle of $G+uv$. If $uv$ is not an edge of
$C$, then $C$ is a Hamiltonian cycle of $G$. Otherwise $G$ has a Hamiltonian path $(x_1,\dots,x_n)$ with $x_1=u$ and
$x_n=v$. Consider the sets

$$
I=\{i:1\leq i\leq n-1,\ x_1x_{i+1}\in E(G)\},\qquad J=\{i:1\leq i\leq n-1,\ x_ix_n\in E(G)\}.
$$

We have $|I|=d(u)$ and $|J|=d(v)$. Since $|I|+|J|\geq n$ and $I\cup J$ has at most $n-1$ elements, there is an
$i\in I\cap J$. Then

$$
(x_1,x_2,\dots,x_i,x_n,x_{n-1},\dots,x_{i+1},x_1)
$$

is a closed walk in $G$ in which every vertex occurs once, except that the first one is also the last one. Since
$G+uv$ is Hamiltonian, $n\geq3$. So this is a Hamiltonian cycle of $G$.
:::

:::{prf:definition} Closure of a graph
:label: def-degree-closure

Let $n\geq1$. We call a graph $H$ with $n$ vertices *degree-closed* if $d_H(u)+d_H(v)<n$ for any two different
vertices $u$ and $v$ that are not adjacent in $H$.

Let $G$ be a graph with $n$ vertices. The *closure* $\operatorname{cl}(G)$ of $G$ is the graph with vertex set
$V(G)$ whose edges are the edges that belong to all degree-closed graphs $H$ with $V(H)=V(G)$ and
$E(G)\subseteq E(H)$.
:::

The complete graph with vertex set $V(G)$ is degree-closed, so there is at least one such $H$.

:::{prf:theorem} Closure and Hamiltonian cycles
:label: thm-bondy-chvatal

Let $G$ be a graph with $n\geq1$ vertices.

1. The closure $\operatorname{cl}(G)$ is degree-closed. So it is the least degree-closed graph with vertex set
   $V(G)$ that contains $G$.
1. If we add to $G$, one after the other, edges between vertices that are not adjacent and whose degrees in the
   present graph have a sum of at least $n$, until this is not possible any more, the result is $\operatorname{cl}(G)$,
   for every order of the steps.
1. The graph $G$ is Hamiltonian if and only if $\operatorname{cl}(G)$ is Hamiltonian. In particular, if $n\geq3$ and
   $\operatorname{cl}(G)$ is complete, then $G$ is Hamiltonian.
:::

:::{prf:proof}
(1) Let $u$ and $v$ be different vertices that are not adjacent in $\operatorname{cl}(G)$. Then they are not adjacent
in some degree-closed graph $H$ with $V(H)=V(G)$ and $E(G)\subseteq E(H)$. Since $\operatorname{cl}(G)$ is a subgraph
of $H$, the sum of the degrees of $u$ and $v$ in $\operatorname{cl}(G)$ is at most $d_H(u)+d_H(v)<n$.

(2) Let $G=G_0,G_1,\dots,G_m$ be the graphs that we obtain, and let $H$ be a degree-closed graph with $V(H)=V(G)$ that
contains $G$. We show by induction that $H$ contains $G_i$. Suppose that $H$ contains $G_{i-1}$, and let $uv$ be the
edge that is added to $G_{i-1}$. Then $d_H(u)+d_H(v)\geq d_{G_{i-1}}(u)+d_{G_{i-1}}(v)\geq n$, and so $uv$ is an edge
of $H$. Hence $H$ contains $G_i$. So $G_m$ is contained in $\operatorname{cl}(G)$. On the other hand $G_m$ is
degree-closed, since no further step is possible. Hence $G_m=\operatorname{cl}(G)$.

(3) The first assertion follows from (2) and from {prf:ref}`lem-hamiltonian-degree-sum`, applied to each step. The
second one follows from the first one and from {prf:ref}`ex-hamiltonian-graphs`.
:::

:::{prf:theorem} Ore's theorem and Dirac's theorem
:label: thm-ore-dirac

Let $G$ be a graph with $n\geq3$ vertices.

1. If $d(u)+d(v)\geq n$ for any two different vertices $u$ and $v$ that are not adjacent, then $G$ is Hamiltonian.
1. If $\delta(G)\geq n/2$, then $G$ is Hamiltonian.

For every $n\geq3$ there is a graph with $n$ vertices and minimum degree $\lceil n/2\rceil-1$ that is not Hamiltonian.
:::

:::{prf:proof}
(1) Suppose that there are different vertices $u$ and $v$ that are not adjacent in $\operatorname{cl}(G)$. They are
not adjacent in $G$ either, and so the sum of their degrees in $\operatorname{cl}(G)$ is at least
$d_G(u)+d_G(v)\geq n$. This is impossible, because $\operatorname{cl}(G)$ is degree-closed. So $\operatorname{cl}(G)$
is complete, and the assertion follows from {prf:ref}`thm-bondy-chvatal`.

(2) This follows from (1).

For the last assertion let $n=2m+1$ or $n=2m+2$ with $m\geq1$, so that $\lceil n/2\rceil-1=m$. Let $G$ be the complete
bipartite graph whose classes have $m$ and $n-m$ elements. Since $n-m>m$, its minimum degree is $m$, and it is not
Hamiltonian by {prf:ref}`ex-hamiltonian-graphs`.
:::

:::{prf:theorem} Chvátal's condition on the degrees
:label: thm-chvatal-degree-condition

Let $n\geq3$.

1. Let $G$ be a graph with $n$ vertices whose degrees are $d_1\leq d_2\leq\dots\leq d_n$. Suppose that

$$
  d_i\leq i\ \text{ implies }\ d_{n-i}\geq n-i\qquad\text{for every integer }i\text{ with }1\leq i<n/2.
$$

   Then the closure of $G$ is complete, and $G$ is Hamiltonian.
1. Let $a_1\leq a_2\leq\dots\leq a_n$ be integers with $0\leq a_1$ and $a_n\leq n-1$ that do not satisfy the
   condition in (1). Then there is a graph with $n$ vertices that is not Hamiltonian and whose degrees
   $d_1\leq\dots\leq d_n$ satisfy $a_i\leq d_i$ for $1\leq i\leq n$.
:::

:::{prf:proof}
(1) Let $H=\operatorname{cl}(G)$, and let $d'_1\leq\dots\leq d'_n$ be the degrees of $H$. Every vertex has at least
the same degree in $H$ as in $G$. Hence $d_i\leq d'_i$ for every $i$. So $H$ satisfies the condition as well: if
$d'_i\leq i$, then $d_i\leq i$, and so $d'_{n-i}\geq d_{n-i}\geq n-i$.

Suppose that $H$ is not complete. Among the pairs of different vertices that are not adjacent in $H$ we choose $u$ and
$v$ such that $d_H(u)+d_H(v)$ is as large as possible, and such that $d_H(u)\leq d_H(v)$. Let $i=d_H(u)$. Since $H$ is
degree-closed,

$$
i+d_H(v)\leq n-1,
$$

and in particular $2i\leq n-1$.

Suppose first that $i\geq1$. There are $n-1-d_H(v)\geq i$ vertices different from $v$ that are not adjacent to $v$. By
the choice of $u$ and $v$ all of them have degree at most $i$ in $H$. So $d'_i\leq i$. There are $n-1-i$ vertices
different from $u$ that are not adjacent to $u$. By the choice of $u$ and $v$ they have degree at most
$d_H(v)\leq n-1-i$. The degree $i$ of $u$ itself is also at most $n-1-i$. So there are at least $n-i$ vertices of
degree at most $n-1-i$, and $d'_{n-i}\leq n-1-i$. This contradicts the condition for $i$.

Suppose now that $i=0$. Then $d'_1=0$, and the condition for the index $1$ gives $d'_{n-1}\geq n-1$. So some vertex is
adjacent to all the other ones, and hence to $u$. This is a contradiction. So $H$ is complete, and $G$ is Hamiltonian
by {prf:ref}`thm-bondy-chvatal`.

(2) By assumption there is an integer $m$ with $1\leq m<n/2$, $a_m\leq m$, and $a_{n-m}\leq n-m-1$. Let $V$ be the
disjoint union of sets $A$, $B$, and $C$ with $|A|=|B|=m$ and $|C|=n-2m$. Let $G$ be the graph with vertex set $V$ in
which two different vertices are adjacent if at least one of them belongs to $B$ or if both belong to $C$. The $m$
vertices in $A$ have degree $m$, the $n-2m$ vertices in $C$ have degree $n-m-1$, and the $m$ vertices in $B$ have
degree $n-1$. Here $m\leq n-m-1\leq n-1$. So $d_i=m\geq a_m\geq a_i$ for $i\leq m$, and
$d_i=n-m-1\geq a_{n-m}\geq a_i$ for $m<i\leq n-m$, and $d_i=n-1\geq a_i$ for $i>n-m$. The graph $G-B$ has $m+1$
components, namely the $m$ single vertices in $A$ and the nonempty set $C$. By
{prf:ref}`prop-hamiltonian-toughness` the graph $G$ is not Hamiltonian.
:::

:::{prf:corollary} Pósa's condition
:label: cor-posa-condition

Let $G$ be a graph with $n\geq3$ vertices. Suppose that for every integer $i$ with $1\leq i<(n-1)/2$ fewer than $i$
vertices have degree at most $i$, and, if $n$ is odd, that at most $(n-1)/2$ vertices have degree at most $(n-1)/2$.
Then $G$ is Hamiltonian.
:::

:::{prf:proof}
Let $d_1\leq\dots\leq d_n$ be the degrees, and let $1\leq i<n/2$ with $d_i\leq i$. Then at least $i$ vertices have
degree at most $i$. So $i\geq(n-1)/2$ by assumption. Since $i<n/2$, it follows that $n$ is odd and $i=(n-1)/2$. By
assumption at most $i$ vertices have degree at most $i$, and so $d_{i+1}\geq i+1$. This is the inequality
$d_{n-i}\geq n-i$, because $n-i=i+1$. So the assertion follows from {prf:ref}`thm-chvatal-degree-condition`.
:::

If $\delta(G)\geq n/2$, no vertex has a degree at most $(n-1)/2$. So Dirac's theorem is a special case of the corollary.

:::{prf:corollary} Degree sums and Hamiltonian paths
:label: cor-hamiltonian-path-degrees

Let $G$ be a graph with $n\geq1$ vertices. If $d(u)+d(v)\geq n-1$ for any two different vertices $u$ and $v$ that are
not adjacent, then $G$ has a Hamiltonian path.
:::

:::{prf:proof}
We may assume that $n\geq2$. Let $G'$ arise from $G$ by adding a new vertex $z$ that is adjacent to all the vertices
of $G$. Then $G'$ has $n+1\geq3$ vertices. Two different vertices $u$ and $v$ that are not adjacent in $G'$ belong to
$G$, and the sum of their degrees in $G'$ is $d(u)+d(v)+2\geq n+1$. By {prf:ref}`thm-ore-dirac` the graph $G'$ has
a Hamiltonian cycle. If we remove $z$ from it, a Hamiltonian path of $G$ remains.
:::

:::{prf:theorem} Chvátal–Erdős theorem
:label: thm-chvatal-erdos

Let $G$ be a graph with $n$ vertices.

1. If $n\geq3$ and $\kappa(G)\geq\alpha(G)$, then $G$ is Hamiltonian.
1. If $n\geq1$ and $\kappa(G)\geq\alpha(G)-1$, then $G$ has a Hamiltonian path.

For every $k\geq2$ there is a graph $G$ with $\kappa(G)=k$ and $\alpha(G)=k+1$ that is not Hamiltonian.
:::

:::{prf:proof}
(1) Let $k=\kappa(G)$. If $\alpha(G)=1$, then $G$ is complete, and it is Hamiltonian. So we may assume that
$k\geq\alpha(G)\geq2$. By {prf:ref}`thm-connectivity-inequalities` all degrees are at least $2$. So $G$ has at
least $n$ edges, and it has a cycle by {prf:ref}`cor-tree-number-of-edges`. Let $C$ be a cycle of the greatest
possible length, and suppose that there is a vertex $x$ that does not belong to $C$. We choose a direction on $C$ and
denote by $c^+$ the vertex that follows $c$ on $C$.

Let $\ell$ be the minimum of $k$ and the number of vertices of $C$. By {prf:ref}`cor-fan` there are paths
$P_1,\dots,P_\ell$ from $x$ to different vertices $c_1,\dots,c_\ell$ of $C$ such that $x$ is the only common vertex of
any two of them and $c_i$ is the only common vertex of $P_i$ and $C$. We have $c_i^+\neq c_j$ for all $i$ and $j$.
Otherwise we could replace the edge $c_ic_j$ of $C$ by $P_i$ and $P_j$ and obtain a longer cycle. So not every vertex
of $C$ belongs to $\{c_1,\dots,c_\ell\}$, and therefore $\ell=k$.

The vertex $x$ is not adjacent to any $c_i^+$. Otherwise we could replace the edge $c_ic_i^+$ of $C$ by $P_i$ and the
edge $xc_i^+$. Let $i\neq j$, and suppose that $c_i^+$ and $c_j^+$ are adjacent. Then there is a cycle that goes from
$c_i^+$ along $C$ to $c_j$, through $P_j$ to $x$, through $P_i$ to $c_i$, from there on $C$ in the opposite direction
to $c_j^+$, and back to $c_i^+$. It contains $x$ and all the vertices of $C$, so it is longer than $C$. This is a
contradiction. Hence $\{x,c_1^+,\dots,c_k^+\}$ is an independent set with $k+1$ elements, and $\alpha(G)>k$. This
contradicts the assumption. So $C$ is a Hamiltonian cycle.

(2) We may assume that $n\geq2$. Let $G'$ arise from $G$ by adding a new vertex $z$ that is adjacent to all the
vertices of $G$. An independent set of $G'$ with at least two elements does not contain $z$, and so
$\alpha(G')=\alpha(G)$. Let $S$ be a set of at most $\kappa(G)$ vertices of $G'$. If $z\notin S$, then $G'-S$ is
connected, because $z$ is adjacent to all its other vertices. If $z\in S$, then $G'-S=G-(S\setminus\{z\})$ is
connected, because $S\setminus\{z\}$ has fewer than $\kappa(G)$ elements. So $G'$ is $(\kappa(G)+1)$-connected, and
$\kappa(G')\geq\alpha(G')$. By (1) the graph $G'$ has a Hamiltonian cycle. If we remove $z$ from it, a Hamiltonian
path of $G$ remains.

For the last assertion we take the complete bipartite graph whose classes have $k$ and $k+1$ elements. Its
connectivity is $k$ by {prf:ref}`thm-connectivity-inequalities`, and it is not Hamiltonian by
{prf:ref}`ex-hamiltonian-graphs`. An independent set is contained in one of the classes, so the independence number
is $k+1$.
:::

The Petersen graph is another example of this kind, with $\kappa=3$ and $\alpha=4$
({prf:ref}`prop-petersen-graph`).

% history

To decide whether a given graph is Hamiltonian is an NP-complete problem (Chapter 1, Section 2.1
of {cite}`HandbookCombinatorics1995`). So one does not expect a criterion that can be tested
quickly for every graph. Dirac proved in 1952 that a graph with $n\geq3$ vertices and minimum
degree at least $n/2$ is Hamiltonian, and Ore found the generalisation in {prf:ref}`thm-ore-dirac`
in 1960 (Chapter 1, Sections 2.1 and 2.2 of {cite}`HandbookCombinatorics1995`). Chvátal tells the
history of his theorem on the degrees, which he proved in January 1971, in his lecture notes
(Section 1 of {cite}`Chvatal2020`). It was the last one in a sequence of theorems with weaker and
weaker conditions on the degrees. Pósa proved {prf:ref}`cor-posa-condition` in 1962, and he
remarks that his method also gives a very simple proof of Dirac's theorem (pp. 225–226 of
{cite}`Posa1962`). The closure was introduced by Bondy and Chvátal in 1976 (Chapter 1, Section 2.2
of {cite}`HandbookCombinatorics1995`). It came out of the attempt to turn the proof of Chvátal's
theorem into an algorithm that finds a Hamiltonian cycle (Section 1 of {cite}`Chvatal2020`).

Chvátal and Erdős proved {prf:ref}`thm-chvatal-erdos` in 1972. They also show that any two
vertices are the ends of a Hamiltonian path if $\kappa(G)>\alpha(G)$, and they give the Petersen
graph as an example for the last assertion (Theorems 1–3 of {cite}`ChvatalErdos1972`). That the
Petersen graph is not Hamiltonian can also be seen from the eigenvalues of its line graph (Section
4.6.1 of {cite}`BrouwerHaemers2012`). Chvátal conjectured in 1973 that there is a number $t$ such
that every graph $G$ with at least three vertices is Hamiltonian if $G-S$ has at most $|S|/t$
components for every set $S$ for which $G-S$ is not connected (Section 10.1 of
{cite}`Diestel2025`). This was still open in 2020, when it was known that such a number $t$ must
be at least $9/4$ (Section 2 of {cite}`Chvatal2020`).

% formalisation-note

Hamiltonian cycles and paths are defined in Mathlib in the file
`Mathlib/Combinatorics/SimpleGraph/Hamiltonian.lean` by Bhavik Mehta, Rishi Mehta, Linus Sommer, Yue Sun, and
Snir Broshi. There a graph with one vertex is Hamiltonian by definition. The theorems on degrees are formalised in
Tau Ceti, by the Tau Ceti contributors, in the folder `TauCeti/Combinatorics/SimpleGraph/Hamiltonian`: the
number of components in the file `Toughness.lean`, {prf:ref}`lem-hamiltonian-degree-sum` in
`DegreeSum.lean`, the closure and the theorems of Ore and Dirac in `Closure.lean`, and the conditions of
Chvátal and Pósa in `Chvatal.lean` and `Extremal.lean`. The Chvátal–Erdős theorem was not found there or
in Mathlib at the commits to which the links of this page refer.
