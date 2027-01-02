(sec-line-graphs)=
# Line graphs

The line graph of a graph has the edges of the given graph as its vertices, and two of them are adjacent if they have
a common end. Questions about the edges of a graph become questions about the vertices of its line graph: a matching
is an independent set of the line graph, and a colouring of the edges is a colouring of its vertices.

Consider for example the graph with the vertices $a$, $b$, $c$, $d$ and the edges $ab$, $bc$, $ca$, and $cd$. It is a
triangle with one more edge. Its line graph has the four vertices $ab$, $bc$, $ca$, and $cd$. The first three are
adjacent in pairs, because the edges of a triangle meet in pairs. The edge $cd$ meets $bc$ and $ca$ in $c$, and it
does not meet $ab$. So the line graph is a complete graph with four vertices from which one edge has been removed. It
has five edges, one for each pair of edges with a common end: one such pair meets in $a$, one in $b$, and three in
$c$.

This page contains the following statements.

* {prf:ref}`def-line-graph`: the line graph of a graph.
* {prf:ref}`prop-line-graph-cliques`: degrees, the number of edges, and the cliques of a line graph.
* {prf:ref}`ex-line-graphs`: the line graphs of cycles, paths, complete graphs, and complete bipartite graphs.
* {prf:ref}`prop-connected-line-graph`: a line graph is connected if the graph is.
* {prf:ref}`def-edge-colouring`: edge colourings and the chromatic index.
* {prf:ref}`prop-edge-colourings-line-graph`: matchings and edge colourings in terms of the line graph, and
  the chromatic index of a complete graph.
* {prf:ref}`thm-line-graph-isomorphisms`: a connected graph is determined by its line graph, with one exception.
* {prf:ref}`thm-clique-partitions-line-graph`: a description of the graphs that are line graphs.
* {prf:ref}`prop-induced-subgraphs-line-graph`: two graphs that do not occur as induced subgraphs of a line
  graph.
* {prf:ref}`thm-hamiltonian-line-graph`: when is a line graph Hamiltonian?
* {prf:ref}`cor-eulerian-line-graph`: line graphs of Eulerian graphs and of Hamiltonian graphs.
* {prf:ref}`thm-line-graph-incidence-matrix`: the eigenvalues of a line graph are at least $-2$.
* {prf:ref}`thm-regular-line-graph`: the eigenvalues of the line graph of a regular graph.
* {prf:ref}`ex-triangular-graph-spectrum`: the eigenvalues of the Petersen graph.

Graphs are as in {prf:ref}`def-graph`, without loops and multiple edges. They may be infinite unless we say that
they are finite. For a vertex $v$ of a graph $G$ let $E(v)$ be the set of the edges of $G$ with end $v$.

:::{prf:definition} Line graph
:label: def-line-graph

Let $G$ be a graph. The *line graph* $L(G)$ of $G$ is the graph whose vertices are the edges of $G$, and in which
two different edges of $G$ are adjacent if they have a common end.
:::

Two different edges of $G$ have at most one common end. Isolated vertices of $G$, which are the vertices of degree
$0$, have no influence on $L(G)$.

:::{prf:proposition} Degrees and cliques of a line graph
:label: prop-line-graph-cliques

Let $G$ be a graph.

1. For every vertex $v$ of $G$ the set $E(v)$ is a clique of $L(G)$. Every vertex of $L(G)$ belongs to $E(v)$
   for exactly two vertices $v$, and the two ends of an edge of $L(G)$ belong together to $E(v)$ for exactly one $v$.
1. If $G$ is finite, an edge $uv$ has the degree $d(u)+d(v)-2$ in $L(G)$, and the number of edges of $L(G)$ is

$$
  \sum_{v\in V(G)}\binom{d(v)}2=\frac12\sum_{v\in V(G)}d(v)^2-|E(G)|.
$$

1. Three edges of $G$ that are pairwise adjacent in $L(G)$ have a common end, or they are the edges of a triangle
   of $G$. A clique of $L(G)$ with more than three elements is contained in $E(v)$ for some vertex $v$.
:::

:::{prf:proof}
(1) The vertex $uv$ of $L(G)$ belongs to $E(u)$ and to $E(v)$, and to $E(x)$ for no other vertex $x$. Two edges that
are adjacent in $L(G)$ have exactly one common end $w$, and $w$ is the only vertex for which $E(w)$ contains both.

(2) The neighbours of $uv$ in $L(G)$ are the $d(u)-1$ other elements of $E(u)$ and the $d(v)-1$ other elements of
$E(v)$, and no edge belongs to both of these sets. By (1) the number of edges of $L(G)$ is the sum of the numbers of
pairs of elements of $E(v)$. The last equation follows from $\sum_vd(v)=2|E(G)|$ ({prf:ref}`thm-degree-sum`).

(3) Let $C$ be a clique of $L(G)$ with at least three elements, and let $uv$ and $uw$ be two of them, with $v\neq w$.
An edge that has a common end with both of them contains $u$, or it is equal to $vw$. So if $vw\notin C$, then
$C\subseteq E(u)$. Let $vw\in C$. An element of $C$ that is different from $vw$ contains $u$ and has a common end with
$vw$. So it is $uv$ or $uw$, and $C$ consists of the edges of a triangle.
:::

:::{prf:example} Line graphs
:label: ex-line-graphs

1. The line graph of a cycle of length $n$ is a cycle of length $n$. The line graph of a path with $n\geq1$ edges
   is a path with $n$ vertices.
1. A *star* is a graph with a vertex $v$ that belongs to every edge and is adjacent to all the other vertices.
   The line graph of a star with $n$ edges is a complete graph with $n$ vertices. In particular a star with three edges
   and a triangle have isomorphic line graphs.
1. The line graph of a complete graph with the vertices $1,\dots,n$ has the subsets of $\{1,\dots,n\}$ with two
   elements as vertices, and two of them are adjacent if they have exactly one common element. For $n=4$ every vertex
   is adjacent to all the others except its complement, so we obtain the graph of the octahedron. For $n=5$ we obtain
   the complement of the Petersen graph ({prf:ref}`prop-petersen-graph`).
1. The edges of a complete bipartite graph whose classes have $m$ and $n$ elements correspond to the squares of a
   chessboard with $m$ rows and $n$ columns. Two squares are adjacent in the line graph if they lie in the same row or
   in the same column, which means that a rook can move from one to the other.
:::

:::{prf:proposition} Connected line graphs
:label: prop-connected-line-graph

Let $G$ be a graph with at least one edge and without isolated vertices. Then $L(G)$ is connected if and only if $G$
is connected.
:::

:::{prf:proof}
Suppose that $G$ is connected. Let $e$ and $f$ be edges, and let $(v_0,\dots,v_n)$ be a walk in $G$ from an end of $e$
to an end of $f$. In the sequence $e,v_0v_1,\dots,v_{n-1}v_n,f$ any two successive edges are equal or adjacent in
$L(G)$. So $e$ and $f$ are joined by a walk in $L(G)$.

Suppose that $L(G)$ is connected. Let $v$ and $w$ be vertices of $G$. By assumption there are edges $e\in E(v)$ and
$f\in E(w)$, and there is a walk $(e_0,\dots,e_n)$ in $L(G)$ with $e_0=e$ and $e_n=f$. Since $e_{i-1}$ and $e_i$ have
a common end for $1\leq i\leq n$, all the ends of these edges belong to the same component of $G$. So $v$ and $w$ are
joined by a walk in $G$.
:::

:::{prf:definition} Edge colouring, chromatic index
:label: def-edge-colouring

Let $G$ be a graph, and let $k\in\mathbb{N}$. A *$k$-edge colouring* of $G$ is a map
$c\colon E(G)\to\{1,\dots,k\}$ such that $c(e)\neq c(f)$ for any two different edges $e$ and $f$ with a common end. If
$G$ is finite, the *chromatic index* $\chi'(G)$ of $G$ is the least $k$ for which there is a $k$-edge colouring.
:::

:::{prf:proposition} Matchings and edge colourings
:label: prop-edge-colourings-line-graph

Let $G$ be a finite graph.

1. A set of edges of $G$ is a matching if and only if it is an independent set of $L(G)$. So the largest number of
   edges in a matching of $G$ is $\alpha(L(G))$.
1. The $k$-edge colourings of $G$ are the $k$-colourings of $L(G)$. So $\chi'(G)=\chi(L(G))$.
1. We have $\Delta(G)\leq\chi'(G)$ and $|E(G)|\leq\chi'(G)\,\alpha(L(G))$.
1. Let $G$ be a complete graph with $n\geq2$ vertices. Then $\chi'(G)=n-1$ if $n$ is even, and $\chi'(G)=n$ if $n$
   is odd.
:::

:::{prf:proof}
(1) and (2) follow from the definitions.

(3) The edges in $E(v)$ have different colours, so $d(v)\leq\chi'(G)$ for every vertex $v$. The edges of one colour
form a matching, and so there are at most $\alpha(L(G))$ of them.

(4) Let $n$ be odd, so that $n\geq3$. A matching has at most $(n-1)/2$ edges, and $G$ has $n(n-1)/2$ edges. By (3) we
have $\chi'(G)\geq n$. Let the vertices be the elements of $\mathbb{Z}/n$. If we give the edge $ij$ the colour
$i+j\in\mathbb{Z}/n$, edges with a common end have different colours. So $\chi'(G)=n$.

Let $n$ be even. By (3) we have $\chi'(G)\geq n-1$. For $n=2$ there is only one edge. Let $n\geq4$. We take the
elements of $\mathbb{Z}/(n-1)$ and one more element $z$ as vertices, and give the edge $ij$ with
$i,j\in\mathbb{Z}/(n-1)$ the colour $i+j$ and the edge $iz$ the colour $2i$. Two edges $ij$ and $ik$ have different
colours, and so have $ij$ and $iz$, because $j\neq i$. The edges $iz$ and $jz$ have different colours for $i\neq j$,
since $n-1$ is odd. So $n-1$ colours suffice.
:::

The last part says that $n$ teams, with $n$ even, can play a tournament in $n-1$ rounds, in which any two teams meet
once and every team plays in every round.

:::{prf:theorem} Graphs with isomorphic line graphs
:label: thm-line-graph-isomorphisms

Let $G$ and $G'$ be connected graphs with at least one edge, and let $\varphi\colon L(G)\to L(G')$ be an isomorphism.

1. The graphs $G$ and $G'$ are isomorphic, unless one of them is a triangle and the other one is a star with three
   edges.
1. If $G$ has more than four vertices, there is exactly one isomorphism $\psi\colon G\to G'$ such that
   $\varphi(vw)=\psi(v)\psi(w)$ for every edge $vw$ of $G$.
:::

:::{prf:proof}
*First case.* Suppose that there are three edges $va$, $vb$, $vc$ of $G$ with a common end whose images are the
edges of a triangle of $G'$ with the set of vertices $T$. An edge of $G'$ that is not one of these three has at most
one end in $T$. So it is adjacent in $L(G')$ to none of them or to exactly two. Since $\varphi$ is an isomorphism,
every edge $e$ of $G$ different from $va$, $vb$, and $vc$ has a common end with none of them or with exactly two. So
$e$ does not contain $v$, and it does not have exactly one end in $\{a,b,c\}$. Hence no edge of $G$ has exactly one
end in $\{v,a,b,c\}$. Since $G$ is connected, {prf:ref}`prop-connected-boundary` shows that $V(G)=\{v,a,b,c\}$.
Let $j$ be the number of the other edges of $G$. They belong to $\{ab,ac,bc\}$.

The image of each of them is an edge of $G'$ with exactly one end in $T$. This end is the common end of the images of
two of the edges $va$, $vb$, $vc$, and different edges among $ab$, $ac$, $bc$ give different ends in $T$. If $j\geq2$,
the images of the $j$ edges are pairwise adjacent in $L(G')$, and so any two of them have their end outside $T$ in
common. So all of them have the same end $z$ outside $T$. Since $G'$ is connected, it has no further vertices. If
$j=0$, then $G$ is a star with three edges and $G'$ is a triangle. If $j\geq1$, then $G'$ consists of a triangle and a
vertex $z$ that is adjacent to exactly $j$ of its vertices. For $j=1$ the graph $G$ is also a triangle with one more
edge at one of its vertices. For $j=2$ and $j=3$ each of $G$ and $G'$ has four vertices and $3+j$ edges, so it is a
complete graph with four vertices from which $3-j$ edges have been removed. Hence $G$ and $G'$ are isomorphic if
$j\geq1$. In this case both of them have four vertices.

If there are three edges of $G'$ with a common end whose images under $\varphi^{-1}$ are the edges of a triangle of
$G$, we exchange the roles of $G$ and $G'$. In both cases $G$ has at most four vertices.

*Second case.* Suppose that neither of these situations occurs. By {prf:ref}`prop-line-graph-cliques`(3)
both $\varphi$ and $\varphi^{-1}$ map any three edges with a common end to three edges with a common end. Let $W$ and
$W'$ be the sets of the vertices of $G$ and $G'$ that have at least two neighbours. We show that for every $v\in W$
there is a $v'\in W'$ with $\varphi(E(v))=E(v')$.

Let $E(v)$ have at least three elements. We choose different edges $e$ and $f$ in $E(v)$, and denote by $v'$ the
common end of $\varphi(e)$ and $\varphi(f)$. For every other $g\in E(v)$ the edges $\varphi(e)$, $\varphi(f)$, and
$\varphi(g)$ have a common end, and this can only be $v'$. So $\varphi(E(v))\subseteq E(v')$. Hence $E(v')$ has at
least three elements, and in the same way there is a vertex $w$ of $G$ with $\varphi^{-1}(E(v'))\subseteq E(w)$. Since
$e,f\in E(w)$, we have $w=v$. So $\varphi(E(v))=E(v')$.

Let $E(v)=\{e,f\}$ with $e\neq f$, and let $v'$ be the common end of $\varphi(e)$ and $\varphi(f)$. If $E(v')$ had
more than two elements, then $\varphi^{-1}(E(v'))=E(w)$ for some vertex $w$ with at least three neighbours, by what
we have just shown. Since $e,f\in E(w)$, we would have $w=v$, a contradiction. So $E(v')=\{\varphi(e),\varphi(f)\}$.

A vertex in $W$ is determined by the set $E(v)$, because two different edges have at most one common end. The same
holds for $W'$ and $\varphi^{-1}$. So $v\mapsto v'$ is a bijection from $W$ onto $W'$, and an edge $e$ contains
$v\in W$ if and only if $\varphi(e)$ contains $v'$. Therefore $e$ and $\varphi(e)$ have the same number of ends of
degree $1$. Since a vertex of degree $1$ belongs to exactly one edge, and since $G$ and $G'$ have no isolated
vertices, we can extend $v\mapsto v'$ to a bijection $\psi\colon V(G)\to V(G')$ that maps the ends of $e$ onto the
ends of $\varphi(e)$ for every edge $e$. It is an isomorphism with $\varphi(vw)=\psi(v)\psi(w)$ for every edge $vw$.
This proves (1) and the existence in (2).

For the uniqueness in (2) let $\psi$ be an isomorphism with this property. If $v$ has at least two edges $e$ and $f$,
then $\psi(v)$ is the common end of $\varphi(e)$ and $\varphi(f)$. If $v$ has degree $1$, its neighbour $w$ has at
least two neighbours, because $G$ is connected and has more than two vertices. So $\psi(w)$ is determined by
$\varphi$, and $\psi(v)$ is the other end of $\varphi(vw)$.
:::

The bound in (2) cannot be improved. The line graph of a complete graph with four vertices is the graph of the
octahedron. It has $2^3\cdot3!=48$ automorphisms, because they permute the three pairs of opposite vertices, but the
complete graph has only $4!=24$.

:::{prf:theorem} Characterisation of line graphs by cliques
:label: thm-clique-partitions-line-graph

A graph $H$ is isomorphic to the line graph of a graph if and only if there is a family $(C_i)_{i\in I}$ of cliques of
$H$ with the following two properties.

1. For every edge $xy$ of $H$ there is exactly one $i\in I$ with $x,y\in C_i$.
1. For every vertex $x$ of $H$ there are at most two $i\in I$ with $x\in C_i$.
:::

:::{prf:proof}
The line graph of $G$ has such a family, namely $(E(v))_{v\in V(G)}$, by {prf:ref}`prop-line-graph-cliques`(1).
An isomorphism carries it over to every graph that is isomorphic to $L(G)$.

Conversely, let $(C_i)_{i\in I}$ be such a family. If a vertex $x$ belongs to only one of the cliques, we add the
clique $\{x\}$ to the family, and if it belongs to none of them, we add $\{x\}$ twice, with two different indices.
This does not change (1). So we may assume that for every vertex $x$ there are exactly two indices $i$ and $j$ with
$x\in C_i$ and $x\in C_j$. Let $e_x=\{i,j\}$ be the set of these two indices, and let $G$ be the graph with vertex set
$I$ and set of edges $\{e_x:x\in V(H)\}$.

Let $x$ and $y$ be different vertices of $H$. If $i\in e_x\cap e_y$, then $x$ and $y$ belong to the clique $C_i$, so
they are adjacent. By (1) there is no second index in $e_x\cap e_y$. So $e_x\neq e_y$. If $x$ and $y$ are adjacent,
then (1) gives an index in $e_x\cap e_y$. Hence $x\mapsto e_x$ is a bijection from $V(H)$ onto $E(G)$, and $x$ and $y$
are adjacent if and only if $e_x$ and $e_y$ have a common end. So $H$ is isomorphic to $L(G)$.
:::

:::{prf:proposition} Induced subgraphs of line graphs
:label: prop-induced-subgraphs-line-graph

1. Every induced subgraph of a line graph is a line graph.
1. Neither a star with three edges nor a complete graph with five vertices from which one edge has been removed is
   isomorphic to an induced subgraph of a line graph.
:::

:::{prf:proof}
(1) Let $F$ be a set of edges of a graph $G$. The subgraph of $L(G)$ that is induced by $F$ is the line graph of the
graph with vertex set $V(G)$ and set of edges $F$.

(2) Let $uv$ be an edge of $G$, and let three other edges have a common end with $uv$. Then two of them contain $u$,
or two of them contain $v$. So these two are adjacent in $L(G)$. This excludes the star. Let $p$, $q$, $a$, $b$, and
$c$ be five edges of $G$ any two of which, except possibly $p$ and $q$, are adjacent in $L(G)$. By
{prf:ref}`prop-line-graph-cliques`(3) the edges $p,a,b,c$ have a common end $u$, and the edges $q,a,b,c$ have a
common end $u'$. Since $a$ and $b$ have only one common end, $u=u'$. So $p$ and $q$ are adjacent.
:::

For example, the Petersen graph is not a line graph, because the three neighbours of a vertex are pairwise not adjacent.

:::{prf:theorem} Hamiltonian line graphs
:label: thm-hamiltonian-line-graph

Let $G$ be a finite graph with at least three edges. The line graph $L(G)$ is Hamiltonian if and only if there is a
closed trail $(v_0,\dots,v_n)$ in $G$, with $n\geq0$, such that every edge of $G$ has an end in $\{v_0,\dots,v_n\}$.
:::

:::{prf:proof}
Let $(v_0,\dots,v_n)$ be such a trail. If $n=0$, all edges contain $v_0$. Then $L(G)$ is a complete graph with at
least three vertices, and it is Hamiltonian. Let $n\geq1$, and let $e_i=v_{i-1}v_i$ for $1\leq i\leq n$. Since
$v_0=v_n$, we can choose for every edge $g$ that does not belong to the trail an index $i(g)\in\{1,\dots,n\}$ with
$v_{i(g)}\in g$. We arrange the edges of $G$ as follows: first $e_1$, then all $g$ with $i(g)=1$ in any order, then
$e_2$, then all $g$ with $i(g)=2$, and so on, up to $e_n$ and all $g$ with $i(g)=n$. Every edge occurs exactly once.
The edge $e_i$, the edges $g$ with $i(g)=i$, and the next edge $e_{i+1}$ contain $v_i$. For $i=n$ the next edge is
$e_1$, which contains $v_0=v_n$. So any two successive edges, and also the last and the first one, have a common end.
This is a Hamiltonian cycle of $L(G)$.

Conversely, let $(f_0,f_1,\dots,f_m)$ with $f_m=f_0$ be a Hamiltonian cycle of $L(G)$. For $1\leq i\leq m$ let $w_i$
be the common end of $f_{i-1}$ and $f_i$, and let $w_{m+1}=w_1$. The edge $f_i$ contains $w_i$ and $w_{i+1}$ for
$1\leq i\leq m$. So $w_i=w_{i+1}$ or $f_i=w_iw_{i+1}$. Hence the sequence $(w_1,\dots,w_{m+1})$ becomes a closed walk
if we omit every $w_{i+1}$ that is equal to $w_i$. Its edges are the $f_i$ with $w_i\neq w_{i+1}$, and they are
pairwise different, so it is a trail. It contains all the $w_i$. So every edge $f_i$ of $G$ has an end that occurs in
it.
:::

:::{prf:corollary} Line graphs of Eulerian and Hamiltonian graphs
:label: cor-eulerian-line-graph

Let $G$ be a finite connected graph with at least three edges.

1. If $G$ is Eulerian or Hamiltonian, then $L(G)$ is Hamiltonian.
1. The graph $L(G)$ is Eulerian if and only if the degrees of the vertices of $G$ are all even or all odd.
:::

:::{prf:proof}
(1) An Euler tour and a Hamiltonian cycle are closed trails as in {prf:ref}`thm-hamiltonian-line-graph`.

(2) The graph $L(G)$ is connected by {prf:ref}`prop-connected-line-graph`. By {prf:ref}`thm-euler-tours` it
is Eulerian if and only if $d(u)+d(v)-2$ is even for every edge $uv$. This means that the degrees of any two adjacent
vertices are both even or both odd. Since $G$ is connected, this holds if and only if all degrees are even or all are
odd.
:::

:::{prf:theorem} Eigenvalues of a line graph
:label: thm-line-graph-incidence-matrix

Let $G$ be a finite graph with $n$ vertices and $m\geq1$ edges. Let $B$ be the matrix with rows indexed by the
vertices and columns indexed by the edges of $G$ whose entry in the row of $v$ and the column of $e$ is $1$ if $v$ is
an end of $e$, and $0$ otherwise. Let $D$ be the diagonal matrix of the degrees of $G$, and let $A(G)$ and $A(L(G))$
be the adjacency matrices of $G$ and $L(G)$ over $\mathbb{R}$.

1. We have $BB^T=A(G)+D$ and $B^TB=A(L(G))+2\cdot1_m$.
1. All eigenvalues of $A(L(G))$ are real numbers $\geq-2$.
1. The dimension of the space of all $x$ with $A(L(G))x=-2x$ is $m-n+b$, where $b$ is the number of components of
   $G$ that are bipartite.
:::

:::{prf:proof}
(1) The entry of $BB^T$ in the row of $u$ and the column of $v$ is the number of edges that have the ends $u$ and $v$.
This is $d(u)$ if $u=v$, it is $1$ if $u$ and $v$ are adjacent, and otherwise it is $0$. The entry of $B^TB$ in the
row of $e$ and the column of $f$ is the number of common ends of $e$ and $f$. This is $2$ if $e=f$, it is $1$ if $e$
and $f$ are adjacent in $L(G)$, and otherwise it is $0$.

(2) The matrix $A(L(G))$ is real and symmetric, so its eigenvalues are real. By (1) the matrix $A(L(G))+2\cdot1_m$ is
positive semidefinite, and its eigenvalues are $\geq0$ by
{prf:ref}`thm-characterisations-of-positive-semidefinite-matrices`.

(3) By (1) the space consists of all $x\in\mathbb{R}^m$ with $B^TBx=0$. This equation implies $(Bx)^T(Bx)=x^TB^TBx=0$,
and so $Bx=0$. So the dimension of the space is $m-r$, where $r$ is the rank of $B$. We also have $r=n-s$, where $s$
is the dimension of the space of all $y\in\mathbb{R}^n$ with $B^Ty=0$. This equation means that $y_u=-y_v$ for every
edge $uv$. So $y$ is determined on every component of $G$ by its value at one vertex. If a component is bipartite with
classes $U$ and $W$, we can prescribe this value, since we can take the same number on all of $U$ and its negative on
$W$. If $y$ is not $0$ at some vertex of a component, it is not $0$ at any vertex of the component, and the vertices
$u$ with $y_u>0$ and those with $y_u<0$ are two classes that show that the component is bipartite. So $s=b$.
:::

:::{prf:theorem} Line graph of a regular graph
:label: thm-regular-line-graph

Let $k\geq1$, and let $G$ be a finite $k$-regular graph with $n\geq1$ vertices and $m$ edges. Let $p_G$ and $p_{L(G)}$
be the characteristic polynomials of the adjacency matrices of $G$ and $L(G)$ over $\mathbb{R}$. Then $L(G)$ is
$(2k-2)$-regular, $2m=kn$, and

$$
(t+2)^n\,p_{L(G)}(t)=(t+2)^m\,p_G(t+2-k).
$$

So if $k\geq2$ and $\theta_1,\dots,\theta_n$ are the eigenvalues of $G$, repeated according to their multiplicities,
then the eigenvalues of $L(G)$ are $\theta_1+k-2,\dots,\theta_n+k-2$, and $-2$ another $m-n$ times.
:::

:::{prf:proof}
The first two assertions follow from {prf:ref}`prop-line-graph-cliques`(2) and {prf:ref}`thm-degree-sum`.
Let $B$ be the matrix in {prf:ref}`thm-line-graph-incidence-matrix`. By
{prf:ref}`prop-characteristic-polynomials-of-products` we have $t^n\chi_{B^TB}=t^m\chi_{BB^T}$. Here

$$
\begin{aligned}
\chi_{B^TB}(t)&=\det\bigl((t-2)1_m-A(L(G))\bigr)=p_{L(G)}(t-2),\\
\chi_{BB^T}(t)&=\det\bigl((t-k)1_n-A(G)\bigr)=p_G(t-k).
\end{aligned}
$$

If we replace $t$ by $t+2$, we obtain the equation. If $k\geq2$, then $m\geq n$, and we can divide by $(t+2)^n$. The
zeros of $p_G(t+2-k)$ are the numbers $\theta_i+k-2$.
:::

:::{prf:example} Eigenvalues of the Petersen graph
:label: ex-triangular-graph-spectrum

Let $G$ be a complete graph with $n\geq3$ vertices. Its adjacency matrix is $J-1_n$, where all entries of $J$ are $1$.
So its eigenvalues are $n-1$, once, and $-1$, with multiplicity $n-1$. By {prf:ref}`thm-regular-line-graph` with
$k=n-1$ the eigenvalues of $L(G)$ are $2n-4$, once, $n-4$, with multiplicity $n-1$, and $-2$, with multiplicity
$n(n-3)/2$.

For $n=5$ the eigenvalues of $L(G)$ are $6$, once, $1$, four times, and $-2$, five times. The Petersen graph $P$ is
the complement of $L(G)$. So $A(P)=J-1_{10}-A(L(G))$, where $J$ now has ten rows. The vector with all entries $1$ is
an eigenvector of $A(P)$ with the eigenvalue $3$. The other eigenvectors of $A(L(G))$ can be chosen orthogonal to it,
and $J$ maps them to $0$. So they are eigenvectors of $A(P)$, and the eigenvalue $\theta$ becomes $-1-\theta$. Hence
the eigenvalues of the Petersen graph are $3$, once, $1$, five times, and $-2$, four times.
:::

% history

Whitney proved in 1932 that a connected line graph that is not a triangle comes from only one
connected graph. More precisely, he showed that for finite graphs the isomorphisms between line
graphs come from isomorphisms of the graphs, with four exceptions. Jung published a short proof in
1966 that also applies to infinite graphs (pp. 270–271 of {cite}`Jung1966`). The characterisation
of line graphs in {prf:ref}`thm-clique-partitions-line-graph` was given by Krausz in 1943 (Theorem
I, p. 76 of {cite}`Krausz1943`). He derives a new proof of Whitney's theorem from it (Theorem II,
pp. 77–84 of {cite}`Krausz1943`), and he remarks that line graphs are also useful for the study of
Hamiltonian cycles. Later van Rooij and Wilf found a characterisation by means of triangles, and
Beineke one by means of forbidden induced subgraphs, in 1970 (Section 1 of {cite}`Stanic2025`).
Beineke's list has nine graphs: a graph is a line graph if and only if none of them is isomorphic
to an induced subgraph. The two graphs in {prf:ref}`prop-induced-subgraphs-line-graph` belong to
the list (Theorem 1.1 and Figure 1 of {cite}`AndersonBernshteyn2024`).

{prf:ref}`thm-hamiltonian-line-graph` is due to Harary and Nash-Williams (Chapter 1, Proposition
5.32 of {cite}`HandbookCombinatorics1995`). The chromatic index of a finite bipartite graph is
equal to its maximum degree, as Kőnig proved in 1916. Vizing proved in 1964 that the chromatic
index of a finite graph $G$ is always $\Delta(G)$ or $\Delta(G)+1$ (Section 5.3 of
{cite}`Diestel2025`). The graphs whose eigenvalues are all at least $-2$ have been described by
means of root systems by Cameron, Goethals, Seidel, and Shult in 1976 (Chapter 31, Section 6 of
{cite}`HandbookCombinatorics1995`). Apart from finitely many exceptions, the connected ones among
them belong to a family that slightly extends the line graphs (Theorem 8.4.1 of
{cite}`BrouwerHaemers2012`).

% formalisation-note

Line graphs are defined in Mathlib in the file `Mathlib/Combinatorics/SimpleGraph/LineGraph.lean` by Bhavik
Mehta and Snir Broshi. Edge colourings and the chromatic index are defined in Tau Ceti, by the Tau Ceti contributors,
in the file `TauCeti/Combinatorics/SimpleGraph/Coloring/Edge.lean`. The eigenvalues of line graphs are treated
in the file `TauCeti/Combinatorics/SimpleGraph/LineGraph/Spectrum.lean`, and those of the Petersen graph are a
special case of the results in the folder `TauCeti/Combinatorics/SimpleGraph/StronglyRegular`.
