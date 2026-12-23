(sec-graphs-and-degrees)=
# Graphs and degrees

A graph consists of points, called vertices, some of which are joined in pairs by edges. Nothing else about the
points and the edges matters: a graph records which pairs are joined, as a road map records which towns are
linked by a road. The degree of a vertex is the number of edges that meet there. In a finite graph, counting the
edges at every vertex counts each edge twice, so the sum of the degrees is twice the number of edges. This is
the first theorem of graph theory, and a consequence is that the number of vertices of odd degree in a finite
graph is always even.

This page contains the following statements.

* {prf:ref}`def-graph`: graphs, neighbours, and complements.
* {prf:ref}`def-subgraph`: subgraphs, spanning subgraphs, and induced subgraphs.
* {prf:ref}`def-graph-homomorphism`: homomorphisms, embeddings, and isomorphisms of graphs.
* {prf:ref}`prop-graph-homomorphism-image`: the image of an injective homomorphism.
* {prf:ref}`def-vertex-degree`: the degree of a vertex, and regular graphs.
* {prf:ref}`prop-vertex-degree`: basic properties of degrees.
* {prf:ref}`prop-maximal-number-of-edges`: the largest number of edges.
* {prf:ref}`thm-degree-sum`: the degree sum formula.
* {prf:ref}`cor-odd-degree-vertices`: the number of vertices of odd degree is even.
* {prf:ref}`def-bipartite-graph`: bipartite graphs.
* {prf:ref}`prop-bipartite-degree-sum`: the degree sums of a bipartite graph.
* {prf:ref}`cor-bipartite-number-of-edges`: the largest number of edges of a bipartite graph.

:::{prf:definition} Graph
:label: def-graph

A *graph* $G$ consists of a set $V(G)$, whose elements are the *vertices* of $G$, and of a set $E(G)$
of subsets of $V(G)$ with exactly two elements, the *edges* of $G$. We write $vw$ for the edge $\{v,w\}$.
Its *ends* are $v$ and $w$, and it is an edge *at* $v$ and at $w$.

Two vertices $v$ and $w$ are *adjacent*, or *neighbours*, if $vw$ is an edge. The set of the
neighbours of $v$ is denoted by $N(v)$, or by $N_G(v)$. The graph is *finite* if $V(G)$ is finite.

The graph is *complete* if any two different vertices are adjacent, and it is *edgeless* if
$E(G)=\emptyset$. The *complement* $\overline{G}$ of $G$ is the graph with the same vertices in which two
different vertices are adjacent if and only if they are not adjacent in $G$.
:::

The edges have no direction, no edge joins a vertex to itself, and two vertices are joined by at most one edge.
Such graphs are also called simple graphs. The graphs of {prf:ref}`def-serre-graph`, which are used for
groups acting on trees, may have loops and multiple edges, and each of their edges comes with its two
orientations. Every graph $G$ as above gives a graph of that kind with the same vertices: its edges are the
pairs $(v,w)$ of adjacent vertices, with origin $v$ and terminus $w$.

:::{prf:definition} Subgraph
:label: def-subgraph

Let $G$ be a graph. A *subgraph* of $G$ is a graph $H$ with $V(H)\subseteq V(G)$ and $E(H)\subseteq E(G)$.
It is *spanning* if $V(H)=V(G)$.

For a set $U$ of vertices of $G$, the subgraph $G[U]$ *induced* by $U$ is the graph with vertex set $U$
whose edges are the edges of $G$ with both ends in $U$. We write $G-U$ for $G[V(G)\setminus U]$ and $G-v$ for
$G-\{v\}$.

For a set $F$ of edges of $G$, let $G-F$ be the spanning subgraph with the set of edges $E(G)\setminus F$. We
write $G-e$ for $G-\{e\}$. If $v$ and $w$ are different vertices, $G+vw$ is the graph with vertex set $V(G)$ and
set of edges $E(G)\cup\{vw\}$.
:::

The spanning subgraphs of $G$ correspond to the subsets of $E(G)$. So they form a complete lattice, in which the
operations are union and intersection of sets of edges.

:::{prf:definition} Homomorphism, embedding, isomorphism
:label: def-graph-homomorphism

Let $G$ and $H$ be graphs. A *homomorphism* from $G$ to $H$ is a map $f\colon V(G)\to V(H)$ such that
$f(v)$ and $f(w)$ are adjacent in $H$ whenever $v$ and $w$ are adjacent in $G$. An *embedding* is an
injective map $f\colon V(G)\to V(H)$ such that $f(v)$ and $f(w)$ are adjacent in $H$ if and only if $v$ and $w$
are adjacent in $G$. An *isomorphism* is a bijective embedding, and $G$ and $H$ are *isomorphic* if
there is an isomorphism from $G$ to $H$.
:::

A bijective homomorphism need not be an isomorphism, because $H$ may have more edges than $G$. The identity map
from an edgeless graph with two vertices to the complete graph on the same vertices is an example.

:::{prf:proposition} Image of an injective homomorphism
:label: prop-graph-homomorphism-image

Let $f$ be an injective homomorphism from $G$ to $H$. Let $f(G)$ be the subgraph of $H$ with vertex set
$f(V(G))$ whose edges are the pairs $f(v)f(w)$ for $vw\in E(G)$. Then $f$ is an isomorphism from $G$ to $f(G)$.
If $f$ is an embedding, then $f(G)=H[f(V(G))]$.
:::

:::{prf:proof}
Since $f$ is a homomorphism, $f(G)$ is a subgraph of $H$. The map $f$ is a bijection from $V(G)$ to $f(V(G))$.
If $f(v)f(w)$ is an edge of $f(G)$, then $\{f(v),f(w)\}=\{f(v'),f(w')\}$ for an edge $v'w'$ of $G$, and
$\{v,w\}=\{v',w'\}$ because $f$ is injective. So $v$ and $w$ are adjacent in $G$, and $f$ is an isomorphism to
$f(G)$. If $f$ is an embedding, every edge of $H$ with both ends in $f(V(G))$ has the form $f(v)f(w)$ with
$vw\in E(G)$, so it is an edge of $f(G)$.
:::

A subgraph of $H$ that is isomorphic to $G$ is called a *copy* of $G$ in $H$. By the proposition, $H$
contains a copy of $G$ if and only if there is an injective homomorphism from $G$ to $H$.

:::{prf:definition} Degree
:label: def-vertex-degree

Let $G$ be a graph and let $v$ be a vertex with finitely many neighbours. The *degree* $d(v)=|N(v)|$ of $v$
is the number of its neighbours, which is the number of edges at $v$. We also write $d_G(v)$. A vertex of degree
$0$ is *isolated*.

If $G$ is finite and has at least one vertex, $\delta(G)=\min\{d(v):v\in V(G)\}$ is the *minimum degree*
and $\Delta(G)=\max\{d(v):v\in V(G)\}$ is the *maximum degree* of $G$. A graph is *$k$-regular* if
every vertex has degree $k$.
:::

:::{prf:proposition} Basic properties of degrees
:label: prop-vertex-degree

Let $G$ be a finite graph with $n$ vertices and let $v$ be a vertex of $G$.

1. We have $d(v)\leq n-1$, and equality holds if and only if $v$ is adjacent to every other vertex.
1. We have $d_{\overline{G}}(v)=n-1-d_G(v)$.
1. If $H$ is a subgraph of $G$ that contains $v$, then $d_H(v)\leq d_G(v)$.
1. If $f$ is an isomorphism from $G$ to a graph $H$, then $d_H(f(v))=d_G(v)$. So isomorphic finite graphs
   have the same number of edges, the same minimum degree, and the same maximum degree.
:::

:::{prf:proof}
The set $N_G(v)$ is a subset of $V(G)\setminus\{v\}$, which has $n-1$ elements, and this gives (1). The set
$V(G)\setminus\{v\}$ is the disjoint union of $N_G(v)$ and $N_{\overline{G}}(v)$, which gives (2). In (3) we
have $N_H(v)\subseteq N_G(v)$. In (4), the map $f$ restricts to a bijection from $N_G(v)$ to $N_H(f(v))$, and
$vw\mapsto f(v)f(w)$ is a bijection from $E(G)$ to $E(H)$.
:::

:::{prf:proposition} Largest number of edges
:label: prop-maximal-number-of-edges

A finite graph with $n$ vertices has at most $\binom{n}{2}$ edges, and it has exactly $\binom{n}{2}$ edges if
and only if it is complete.
:::

:::{prf:proof}
The set of edges is a subset of the set of all subsets of $V(G)$ with two elements, which has $\binom{n}{2}$
elements. The graph is complete if and only if the two sets are equal, and since they are finite this holds if
and only if they have the same number of elements.
:::

:::{prf:theorem} Degree sum formula
:label: thm-degree-sum

Let $G$ be a finite graph. Then

$$
\sum_{v\in V(G)}d(v)=2|E(G)|.
$$
:::

:::{prf:proof}
We count the pairs $(v,e)$ in which $e$ is an edge and $v$ is an end of $e$. For every vertex $v$ there are
$d(v)$ such pairs, and for every edge $e$ there are two.
:::

The theorem is also called the handshaking lemma: at a party, the numbers of hands shaken by the guests add up
to twice the number of handshakes. If $G$ is $k$-regular with $n$ vertices, the theorem says that $kn=2|E(G)|$.
So there is no $3$-regular graph with an odd number of vertices.

:::{prf:corollary} Vertices of odd degree
:label: cor-odd-degree-vertices

The number of vertices of odd degree of a finite graph is even. So if a finite graph has a vertex of odd degree,
it has another one.
:::

:::{prf:proof}
By {prf:ref}`thm-degree-sum` the sum of all the degrees is even. The sum of the even degrees is even, so the
sum of the odd degrees is even. A sum of odd numbers is even only if the number of its terms is even.
:::

:::{prf:definition} Bipartite graph
:label: def-bipartite-graph

Let $G$ be a graph. A *bipartition* of $G$ is a pair $(A,B)$ of disjoint sets with $A\cup B=V(G)$ such that
every edge has one end in $A$ and one end in $B$. The graph is *bipartite* if it has a bipartition. It is
*complete bipartite* if it has a bipartition $(A,B)$ such that every element of $A$ is adjacent to every
element of $B$.
:::

A bipartition is the same as a colouring of the vertices with two colours in which adjacent vertices have
different colours ({prf:ref}`def-graph-colouring`). It need not be unique: in an edgeless graph every partition of the vertices into two sets is
a bipartition. A graph is bipartite if and only if it has no cycle of odd length
({prf:ref}`thm-bipartite-odd-cycles`).

:::{prf:proposition} Degree sums of a bipartite graph
:label: prop-bipartite-degree-sum

Let $G$ be a finite graph with a bipartition $(A,B)$. Then

$$
\sum_{a\in A}d(a)=|E(G)|=\sum_{b\in B}d(b).
$$
:::

:::{prf:proof}
Every edge has exactly one end in $A$, and for every $a\in A$ there are $d(a)$ edges whose end in $A$ is $a$.
This gives the first equality, and the second one follows in the same way.
:::

:::{prf:corollary} Number of edges of a bipartite graph
:label: cor-bipartite-number-of-edges

Let $G$ be a finite graph with $n$ vertices and with a bipartition $(A,B)$. Then

$$
|E(G)|\leq|A|\,|B|\leq\frac{n^2}{4}.
$$

Every subgraph $H$ of $G$ is bipartite, with the bipartition $(A\cap V(H),B\cap V(H))$.
:::

:::{prf:proof}
Every $a\in A$ has at most $|B|$ neighbours, since they all belong to $B$. So the first inequality follows from
{prf:ref}`prop-bipartite-degree-sum`. The second one holds because $|A|+|B|=n$ and

$$
n^2-4|A|\,|B|=(|A|+|B|)^2-4|A|\,|B|=(|A|-|B|)^2\geq0.
$$

The last assertion is clear from the definition, because every edge of $H$ is an edge of $G$.
:::

% history

The degree sum formula and the corollary on vertices of odd degree are in the paper on the seven bridges of
Königsberg that Euler presented to the Academy of Saint Petersburg in 1735 and that was printed in 1741. Euler
does not speak of graphs. He has regions separated by water, writes down for each region the number of bridges
that lead to it, and observes that the sum of these numbers is twice the number of bridges, because every bridge
is counted for each of the two regions that it joins. He concludes that the number of regions with an odd number
of bridges is even (§§16–17 of {cite}`Euler1741`). The history of the problem of the bridges is told on
[](#sec-eulerian-trails).

In 1869 Jordan studied systems of points joined in pairs by edges, straight or curved, under the name of
*assemblages de lignes*. He called two such systems *pareils* if there is a correspondence of the
points and of the edges that preserves the ends of the edges, which is the notion of an isomorphism, and he
determined their symmetries (no. 1 of {cite}`Jordan1869`). The word *graph* was first used in this sense by
Sylvester, in a note that links the theory of invariants with chemistry
(Chapter 44, Section 5 of {cite}`HandbookCombinatorics1995`). Bipartite graphs, regular graphs, and their factors are
the subject of Kőnig's paper of 1916, which has the applications of graphs to determinants and to set theory
{cite:p}`Koenig1916`. The definitions and the notation of this page are those of Diestel's book
(1.1–1.2 of {cite}`Diestel2025`).

% formalisation-note

The results of this page are formalised in Mathlib in the folder `Mathlib/Combinatorics/SimpleGraph`:
graphs in the file `Basic.lean` by Aaron Anderson, Jalex Stark, Kyle Miller, Alena Gusakov, and Hunter
Monroe, homomorphisms in `Maps.lean` by Hunter Monroe and Kyle Miller, subgraphs in
`Subgraph.lean`, degrees in `Finite.lean`, the degree sum formula in `DegreeSum.lean` by
Kyle Miller, and bipartite graphs in `Bipartite.lean` by Mitchell Horner. A graph is given there by a
symmetric relation of adjacency on a type of vertices, under which no vertex is adjacent to itself.
