(sec-graph-colourings)=
# Colourings of graphs

How many colours does one need to colour a map in such a way that countries with a common border have different
colours? If the countries are the vertices of a graph, and two of them are adjacent when they have a common
border, the question is about colourings of the vertices of a graph in which adjacent vertices have different
colours. The least number of colours for which there is such a colouring is the chromatic number of the graph.
This page proves the basic properties of colourings and computes the chromatic number of cycles and of complete
multipartite graphs.

This page contains the following statements.

* {prf:ref}`def-graph-colouring`: colourings and the chromatic number.
* {prf:ref}`prop-colouring-homomorphism`: colourings and homomorphisms.
* {prf:ref}`prop-colour-classes`: colourings and partitions into independent sets.
* {prf:ref}`prop-chromatic-number-bounds`: bounds for the chromatic number.
* {prf:ref}`prop-small-chromatic-number`: graphs with chromatic number at most $2$.
* {prf:ref}`prop-chromatic-number-components`: colourings and components.
* {prf:ref}`prop-surjective-colourings`: colourings that use every colour.
* {prf:ref}`prop-chromatic-number-cycles`: the chromatic number of paths and cycles.
* {prf:ref}`def-complete-multipartite-graph`: complete multipartite graphs.
* {prf:ref}`prop-complete-multipartite-graph`: their chromatic number and their cliques.

Graphs are defined in {prf:ref}`def-graph`: they have no loops and no multiple edges, and they may be
infinite. In the set $\mathbb{N}\cup\{\infty\}$ we have $n<\infty$ for every $n\in\mathbb{N}$.

:::{prf:definition} Colouring, chromatic number
:label: def-graph-colouring

Let $G$ be a graph and let $C$ be a set. A *colouring* of $G$ with colours in $C$ is a map
$c\colon V(G)\to C$ such that $c(v)\neq c(w)$ for all adjacent vertices $v$ and $w$. For $i\in C$ the set
$c^{-1}(i)$ is the *colour class* of $i$.

Let $k\in\mathbb{N}$. A *$k$-colouring* is a colouring with colours in $\{1,\dots,k\}$. The graph is
*$k$-colourable* if it has a $k$-colouring. The *chromatic number* $\chi(G)$ of $G$ is the least
$k\in\mathbb{N}$ such that $G$ is $k$-colourable, and $\chi(G)=\infty$ if there is no such $k$.
:::

A $k$-colouring need not use every colour. The identity map of $V(G)$ is a colouring of $G$, in which all the
vertices have different colours.

:::{prf:proposition} Colourings and homomorphisms
:label: prop-colouring-homomorphism

Let $G$ and $H$ be graphs and let $k\in\mathbb{N}$.

1. Let $C$ be a set. The colourings of $G$ with colours in $C$ are the homomorphisms from $G$ to the complete
   graph with vertex set $C$.
1. If $C$ is a set with at most $k$ elements and $G$ has a colouring with colours in $C$, then $G$ is
   $k$-colourable. So $G$ is $k$-colourable if and only if $\chi(G)\leq k$.
1. If there is a homomorphism from $G$ to $H$ and $H$ is $k$-colourable, then $G$ is $k$-colourable. So
   $\chi(G)\leq\chi(H)$.

In particular, $\chi(G)\leq\chi(H)$ if $G$ is a subgraph of $H$, and isomorphic graphs have the same chromatic
number.
:::

:::{prf:proof}
(1) In the complete graph with vertex set $C$ two vertices are adjacent if and only if they are different.

(2) If $c$ is a colouring with colours in $C$ and $j\colon C\to\{1,\dots,k\}$ is an injective map, $j\circ c$ is
a $k$-colouring. If $\chi(G)\leq k$, then $G$ has a colouring with colours in $\{1,\dots,\chi(G)\}$, so it is
$k$-colourable. The converse holds by the definition of $\chi(G)$.

(3) If $f$ is a homomorphism from $G$ to $H$ and $c$ is a $k$-colouring of $H$, then $c\circ f$ is a
$k$-colouring of $G$, because $f$ sends adjacent vertices to adjacent vertices. The inclusion of a subgraph is a
homomorphism, and an isomorphism and its inverse are homomorphisms.
:::

:::{prf:proposition} Partitions into independent sets
:label: prop-colour-classes

Let $G$ be a graph and let $k\in\mathbb{N}$.

1. The colour classes of a colouring of $G$ are independent sets, and those that are not empty form a
   partition of $V(G)$.
1. The graph $G$ is $k$-colourable if and only if $V(G)$ has a partition into at most $k$ independent sets.
:::

:::{prf:proof}
Two vertices with the same colour are not adjacent, and every vertex belongs to exactly one colour class. This
proves (1) and one direction of (2). Conversely, let $P$ be a partition of $V(G)$ into at most $k$ independent
sets. The map that sends a vertex to the element of $P$ to which it belongs is a colouring with colours in $P$,
because adjacent vertices belong to different elements of $P$. So $G$ is $k$-colourable by
{prf:ref}`prop-colouring-homomorphism`.
:::

:::{prf:proposition} Bounds for the chromatic number
:label: prop-chromatic-number-bounds

Let $G$ be a graph.

1. If $G$ has a clique with $m$ elements, then $m\leq\chi(G)$.
1. If $G$ is finite with $n$ vertices, then $\omega(G)\leq\chi(G)\leq n$ and $n\leq\chi(G)\,\alpha(G)$.
1. If $G$ is finite with $n$ vertices, then $\chi(G)=n$ if and only if $G$ is complete.
1. If $G$ is complete and infinite, then $\chi(G)=\infty$.
:::

:::{prf:proof}
(1) The elements of a clique have pairwise different colours in every colouring.

(2) The first inequality follows from (1), and the second one holds because the identity map of $V(G)$ is a
colouring. By {prf:ref}`prop-colour-classes` the set $V(G)$ is a union of at most $\chi(G)$ independent
sets, and each of them has at most $\alpha(G)$ elements.

(3) If $G$ is complete, $V(G)$ is a clique with $n$ elements, and $\chi(G)=n$ by (1) and (2). If $G$ is not
complete, there are two different vertices $v$ and $w$ that are not adjacent. The map that is the identity on
$V(G)\setminus\{w\}$ and sends $w$ to $v$ is a colouring with $n-1$ colours, so $\chi(G)\leq n-1$.

(4) Every finite set of vertices is a clique, so this follows from (1).
:::

A graph can have a large chromatic number although it has no large clique. By
{prf:ref}`prop-chromatic-number-cycles` the chromatic number of a cycle with five vertices is $3$, and
its clique number is $2$.

:::{prf:proposition} Small chromatic numbers
:label: prop-small-chromatic-number

Let $G$ be a graph.

1. We have $\chi(G)=0$ if and only if $G$ has no vertices.
1. We have $\chi(G)=1$ if and only if $G$ has a vertex and is edgeless.
1. We have $\chi(G)\leq2$ if and only if $G$ is bipartite. This is the case if and only if every closed walk
   in $G$ has even length.
:::

:::{prf:proof}
(1) There is a map from $V(G)$ to the empty set if and only if $V(G)$ is empty.

(2) The only map from $V(G)$ to $\{1\}$ is a colouring if and only if there are no adjacent vertices.

(3) If $c$ is a $2$-colouring, then $(c^{-1}(1),c^{-1}(2))$ is a bipartition. If $(A,B)$ is a bipartition, the
map that sends the elements of $A$ to $1$ and the elements of $B$ to $2$ is a $2$-colouring. The second
assertion is contained in {prf:ref}`thm-bipartite-odd-cycles`.
:::

By {prf:ref}`thm-bipartite-odd-cycles` it is also equivalent that $G$ has no cycle of odd length. So
$\chi(G)\geq3$ if and only if $G$ has a cycle of odd length.

:::{prf:proposition} Colourings and components
:label: prop-chromatic-number-components

Let $k\in\mathbb{N}$. A graph $G$ is $k$-colourable if and only if every component of $G$ is $k$-colourable. So
$\chi(G)$ is the least upper bound of the chromatic numbers of the components of $G$.
:::

:::{prf:proof}
The restriction of a colouring of $G$ to a component is a colouring. Conversely, choose a $k$-colouring of every
component. Since $V(G)$ is the disjoint union of the vertex sets of the components, by
{prf:ref}`prop-graph-components`, there is a map $c\colon V(G)\to\{1,\dots,k\}$ whose restriction to
every component is the chosen colouring. Adjacent vertices belong to the same component, so $c$ is a colouring.
The last assertion follows, since $G$ is $k$-colourable if and only if $\chi(G)\leq k$.
:::

:::{prf:proposition} Colourings that use every colour
:label: prop-surjective-colourings

Let $G$ be a graph and let $k\in\mathbb{N}$. We have $\chi(G)\geq k$ if and only if every $k$-colouring of $G$
is surjective. So if $G$ is $k$-colourable, then $\chi(G)=k$ if and only if every $k$-colouring of $G$ uses all
the $k$ colours.
:::

:::{prf:proof}
If some $k$-colouring is not surjective, its values belong to a set with $k-1$ elements, so $\chi(G)\leq k-1$ by
{prf:ref}`prop-colouring-homomorphism`. If $\chi(G)<k$, then $G$ has a $(k-1)$-colouring. Its values are
different from $k$, so it is a $k$-colouring that is not surjective. If $G$ is $k$-colourable, then
$\chi(G)\leq k$, and the last assertion follows.
:::

:::{prf:proposition} Paths and cycles
:label: prop-chromatic-number-cycles

Let $n\in\mathbb{N}$.

1. If $n\geq2$, the graph with the vertices $0,\dots,n-1$ and the edges $\{i-1,i\}$ for $1\leq i\leq n-1$ has
   the chromatic number $2$.
1. If $n\geq3$, let $C_n$ be the graph with the same vertices whose edges are these edges and the edge
   $\{n-1,0\}$. Then $\chi(C_n)=2$ if $n$ is even, and $\chi(C_n)=3$ if $n$ is odd.
:::

:::{prf:proof}
All these graphs have an edge, so their chromatic numbers are at least $2$. Colour the even vertices with $1$
and the odd vertices with $2$. The ends of $\{i-1,i\}$ have different colours. This proves (1). If $n$ is even,
$n-1$ is odd, so the ends of $\{n-1,0\}$ have different colours too, and $\chi(C_n)=2$.

Let $n$ be odd. The closed walk $(0,1,\dots,n-1,0)$ has the odd length $n$, so $\chi(C_n)\geq3$ by
{prf:ref}`prop-small-chromatic-number`. If we give the vertex $n-1$ the colour $3$ and leave the colours
of the other vertices as they are, we get a $3$-colouring.
:::

:::{prf:definition} Complete multipartite graph
:label: def-complete-multipartite-graph

Let $(V_i)_{i\in I}$ be a family of pairwise disjoint sets. The *complete multipartite graph* with the
*parts* $V_i$ is the graph with vertex set $\bigcup_{i\in I}V_i$ in which two vertices are adjacent if and
only if they belong to different parts.
:::

If there are two parts, these graphs are the complete bipartite graphs of {prf:ref}`def-bipartite-graph`.
If every part has exactly one element, the graph is complete.

:::{prf:proposition} Colourings of complete multipartite graphs
:label: prop-complete-multipartite-graph

Let $G$ be the complete multipartite graph with the parts $V_1,\dots,V_r$, and suppose that all the parts are
nonempty. Then $\chi(G)=r$. There is a clique of $G$ with $r$ elements, and no clique of $G$ has more than $r$
elements.
:::

:::{prf:proof}
The map that sends the elements of $V_i$ to $i$ is an $r$-colouring, so $\chi(G)\leq r$. If we choose an element
of every part, we get a clique with $r$ elements. So $\chi(G)\geq r$, and no clique has more than $\chi(G)=r$
elements, by {prf:ref}`prop-chromatic-number-bounds`.
:::

The chromatic number of an infinite graph depends only on its finite subgraphs. By the De Bruijn–Erdős theorem
({prf:ref}`thm-de-bruijn-erdos`) a graph is $k$-colourable if all its finite induced subgraphs are
$k$-colourable.

% history

The four colour problem asks whether every map can be coloured with four colours. It was raised by Francis
Guthrie in 1852, and Cayley presented it to the London Mathematical Society in 1878
(Chapter 5, notes of {cite}`Diestel2025`). De Morgan mentioned it in a letter to Hamilton in 1852 and in print in
1860. The *Handbook of combinatorics* says that the theory of colourings and much of graph theory began
with the work on this problem (Chapter 4, Section 1 of {cite}`HandbookCombinatorics1995`). Kempe published a proof in
1879, in which Heawood found a gap in 1890. Heawood proved in the same paper that five colours are enough. The
first proof for four colours that was widely accepted is the one of Appel and Haken, published in 1977
(Chapter 5, notes of {cite}`Diestel2025`).

That a graph is $2$-colourable if and only if it has no cycle of odd length is Kőnig's theorem of 1916 on
bipartite graphs. Its history is told on [](#sec-walks-paths-cycles).

% formalisation-note

The results of this page are formalised in Mathlib in the folder `Mathlib/Combinatorics/SimpleGraph`:
colourings in the file `Coloring/Vertex.lean`, and partitions into independent sets in
`Partition.lean`, both by Arthur Paulino and Kyle Miller, the colourings of paths and cycles in
`Coloring/Constructions.lean` by Iván Renison, and the cliques of complete multipartite graphs in
`Clique.lean` by Yaël Dillies and Bhavik Mehta. A colouring is defined there as a homomorphism to a
complete graph. The inequality $n\leq\chi(G)\,\alpha(G)$ is not stated there.
