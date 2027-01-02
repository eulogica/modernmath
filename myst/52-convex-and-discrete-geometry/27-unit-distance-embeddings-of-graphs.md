(sec-unit-distance-embeddings-of-graphs)=
# Unit-distance embeddings of graphs

A graph can be drawn in such a way that all its edges are segments of length $1$, if the space has enough dimensions. An equilateral triangle with the sides $1$ is such a drawing of the complete graph with three vertices in the plane. The complete graph with four vertices needs three dimensions, where the vertices of a regular tetrahedron can be used. Edges may cross each other, and two vertices that are not joined by an edge may also have the distance $1$.

The least dimension of a Euclidean space that is sufficient for a graph is the dimension of the graph. It is large for complete graphs. On the other hand, every finite complete bipartite graph has such a drawing in a space of dimension four, no matter how many vertices it has. More generally, twice the chromatic number of a finite graph is an upper bound for its dimension.

This page contains the following statements.

* {prf:ref}`def-unit-distance-embedding` and {prf:ref}`prop-unit-distance-embeddings-of-subgraphs`: unit-distance embeddings, the dimension of a graph, and subgraphs.
* {prf:ref}`prop-unit-distance-embeddings-of-complete-graphs` and {prf:ref}`prop-unit-distance-embeddings-of-complete-bipartite-graphs`: complete graphs and complete bipartite graphs.
* {prf:ref}`thm-dimension-and-chromatic-number` and {prf:ref}`ex-unit-distance-embeddings-of-cubes`: the dimension and the chromatic number, and the graphs of cubes.

Throughout, graphs are those of {prf:ref}`def-graph`, and they may be infinite unless the contrary is said. The space $\mathbb{R}^n$ has the Euclidean distance $|x-y|$. For $n\ge1$ we write $K_n$ for a complete graph with $n$ vertices. For $m,n\ge1$ we write $K_{m,n}$ for a complete bipartite graph with a bipartition into a set of $m$ and a set of $n$ vertices ({prf:ref}`def-bipartite-graph`).

:::{prf:definition} Unit-distance embedding and dimension of a graph
:label: def-unit-distance-embedding

Let $G$ be a graph, and let $E$ be a metric space with the metric $d$. A *unit-distance embedding* of $G$ into $E$ is an injective map $p\colon V(G)\to E$ such that $d(p(v),p(w))=1$ for all adjacent vertices $v$ and $w$ of $G$. The *dimension* $\dim G$ of $G$ is the least $n\ge0$ for which there is a unit-distance embedding of $G$ into $\mathbb{R}^n$, and $\dim G=\infty$ if there is no such $n$.
:::

If $G$ has no edges, then every injective map $V(G)\to E$ is a unit-distance embedding. If there is a unit-distance embedding into $\mathbb{R}^n$, then there is one into $\mathbb{R}^m$ for all $m\ge n$.

:::{prf:proposition} Unit-distance embeddings of subgraphs
:label: prop-unit-distance-embeddings-of-subgraphs

Let $p$ be a unit-distance embedding of a graph $G$ into a metric space $E$, and let $f\colon V(H)\to V(G)$ be an injective homomorphism from a graph $H$ to $G$. Then $p\circ f$ is a unit-distance embedding of $H$ into $E$. In particular $\dim H\le\dim G$ if $H$ is isomorphic to a subgraph of $G$, and isomorphic graphs have the same dimension.
:::

:::{prf:proof}
The map $p\circ f$ is injective. If $v$ and $w$ are adjacent in $H$, then $f(v)$ and $f(w)$ are adjacent in $G$, and so $p(f(v))$ and $p(f(w))$ have the distance $1$.
:::

:::{prf:proposition} Complete graphs
:label: prop-unit-distance-embeddings-of-complete-graphs

For $n\ge1$ we have $\dim K_n=n-1$. So $\mathbb{R}^m$ contains at most $m+1$ points that have the distance $1$ from each other.
:::

:::{prf:proof}
Let $e_1,\dots,e_n$ be the standard basis of $\mathbb{R}^n$. The points $\frac1{\sqrt2}e_i$ have the distance $1$ from each other. They belong to the affine hyperplane of the points whose coordinates have the sum $\frac1{\sqrt2}$, and this hyperplane is isometric to $\mathbb{R}^{n-1}$. So $\dim K_n\le n-1$.

Conversely, let $p_0,\dots,p_{n-1}\in\mathbb{R}^m$ have the distance $1$ from each other, and let $v_i=p_i-p_0$ for $1\le i\le n-1$. Then $v_i\cdot v_i=1$, and $v_i\cdot v_j=\frac12(|v_i|^2+|v_j|^2-|v_i-v_j|^2)=\frac12$ for $i\ne j$. Hence

$$
\Bigl|\sum_ia_iv_i\Bigr|^2=\tfrac12\sum_ia_i^2+\tfrac12\Bigl(\sum_ia_i\Bigr)^2
$$

for all real numbers $a_1,\dots,a_{n-1}$. This is positive unless all $a_i$ are $0$. So the vectors $v_1,\dots,v_{n-1}$ are linearly independent, and $m\ge n-1$.
:::

:::{prf:proposition} Complete bipartite graphs
:label: prop-unit-distance-embeddings-of-complete-bipartite-graphs

Let $1\le m\le n$.

1. We have $\dim K_{1,1}=\dim K_{1,2}=1$, and $\dim K_{1,n}=2$ for $n\ge3$.
1. We have $\dim K_{2,2}=2$, and $\dim K_{2,n}=3$ for $n\ge3$.
1. We have $\dim K_{m,n}=4$ for $m\ge3$.
:::

:::{prf:proof}
First we give the embeddings. The points $-1$, $0$, and $1$ of $\mathbb{R}$ give an embedding of $K_{1,2}$, and a part of it is one of $K_{1,1}$. The centre and $n$ points of a circle of radius $1$ give an embedding of $K_{1,n}$ into $\mathbb{R}^2$. The vertices of a square with the sides $1$ give an embedding of $K_{2,2}$. In $\mathbb{R}^3$ all points $(0,y,z)$ with $y^2+z^2=\frac34$ have the distance $1$ from the two points $(\pm\frac12,0,0)$. This gives embeddings of $K_{2,n}$. Finally all points $(x,y,0,0)$ with $x^2+y^2=\frac12$ have the distance $1$ from all points $(0,0,z,w)$ with $z^2+w^2=\frac12$. This gives embeddings of $K_{m,n}$ into $\mathbb{R}^4$.

Now we show that smaller dimensions are not sufficient. A graph with an edge has no unit-distance embedding into $\mathbb{R}^0$. A point of $\mathbb{R}$ has the distance $1$ from exactly two points. So $K_{1,3}$ has no unit-distance embedding into $\mathbb{R}$, and neither has $K_{2,2}$, because the two points at the distance $1$ from $a$ determine $a$. In $\mathbb{R}^2$ two circles of radius $1$ with different centres have at most two common points. So $K_{2,3}$ has no unit-distance embedding into $\mathbb{R}^2$.

Suppose that $K_{3,3}$ has a unit-distance embedding into $\mathbb{R}^3$. Then there are different points $a_1,a_2,a_3$ and different points $b_1,b_2,b_3$ with $|b_j-a_i|=1$ for all $i$ and $j$. A line meets a sphere in at most two points. So $a_1,a_2,a_3$ are not on a line, because they are on the sphere with the centre $b_1$ and the radius $1$. Every $b=b_j$ satisfies the two linear equations

$$
2b\cdot(a_i-a_1)=|a_i|^2-|a_1|^2\qquad(i=2,3),
$$

which follow from $|b-a_i|^2=|b-a_1|^2$. The vectors $a_2-a_1$ and $a_3-a_1$ are linearly independent, so the solutions of these equations form a line. This line contains the three points $b_j$ of the sphere with the centre $a_1$ and the radius $1$, a contradiction. The lower bounds for the other graphs follow from {prf:ref}`prop-unit-distance-embeddings-of-subgraphs`.
:::

:::{prf:theorem} Dimension and chromatic number
:label: thm-dimension-and-chromatic-number

Let $G$ be a graph that has at most as many vertices as there are real numbers, for example a finite or countable graph, and let $G$ be $k$-colourable for some $k\ge1$. Then $\dim G\le2k$. In particular $\dim G\le2\chi(G)$.
:::

:::{prf:proof}
Let $c\colon V(G)\to\{1,\dots,k\}$ be a colouring. For $1\le i\le k$ let $C_i\subseteq\mathbb{R}^{2k}$ be the circle of the points $x$ with $x_{2i-1}^2+x_{2i}^2=\frac12$ whose other coordinates are $0$. The circles are disjoint, and each of them has as many points as there are real numbers. So there are injective maps $c^{-1}(i)\to C_i$. Together they form an injective map $p\colon V(G)\to\mathbb{R}^{2k}$. If $v$ and $w$ are adjacent, then $p(v)$ and $p(w)$ belong to different circles $C_i$ and $C_j$. So they are orthogonal, and $|p(v)-p(w)|^2=\frac12+\frac12=1$.
:::

The bound is attained by the graphs $K_{m,n}$ with $m,n\ge3$. There are bipartite graphs with arbitrarily many edges at each vertex for which the dimension is smaller.

:::{prf:example} Graphs of cubes
:label: ex-unit-distance-embeddings-of-cubes

For $n\ge1$ let $Q_n$ be the graph with the vertices $\{0,1\}^n$ in which two vertices are adjacent if they differ in exactly one coordinate. Then $\dim Q_1=1$, and $\dim Q_n=2$ for all $n\ge2$.

To see this, we choose unit vectors $u_1,u_2,\dots$ in $\mathbb{R}^2$ one after the other, such that $u_{n+1}$ is not a difference of two of the finitely many vectors $\sum_{i\in I}u_i$ with $I\subseteq\{1,\dots,n\}$. Then all vectors $\sum_{i\in I}u_i$ with finite sets $I$ are different. So the map $p(\varepsilon)=\sum_i\varepsilon_iu_i$ is a unit-distance embedding of $Q_n$ into $\mathbb{R}^2$. The graph $Q_1$ is $K_{1,1}$, and for $n\ge2$ the graph $Q_n$ has a subgraph that is isomorphic to $Q_2$ and so to $K_{2,2}$.
:::

% history

The construction with orthogonal circles was found by Lenz in 1955 and not published. Erdős described it in a paper of 1960 on the number of pairs of points with the same distance among $n$ points, for four dimensions, and extended it to all even dimensions (pp. 165–166 of {cite}`Erdos1960`). Erdős, Harary, and Tutte defined the dimension of a graph in 1965. They treated complete graphs, complete bipartite graphs, wheels, and cubes, and gave embeddings, by coordinates for $K_{m,n}$ in dimension four and by figures for small cases, but not the proofs that smaller dimensions are not sufficient (pp. 118–120 of {cite}`ErdosHararyTutte1965`). Frankl, Kupavskii, and Swanepoel proved for $d\ge1$ that a finite graph in which every vertex has at most $d$ neighbours has a unit-distance embedding into $\mathbb{R}^d$, except if $d=3$ and $K_{3,3}$ is a subgraph (Theorem 1, p. 2 of {cite}`FranklKupavskiiSwanepoel2020`).

Hong and Ismailescu require in addition that vertices that are not adjacent do not have the distance $1$ (p. 1 of {cite}`HongIsmailescu2014`). The definition on this page, which does not require this, is the one of Erdős, Harary, and Tutte and of Mathlib.

% formalisation-note

Unit-distance embeddings into metric spaces are formalised in Mathlib, in `Mathlib/Combinatorics/SimpleGraph/UnitDistance/Basic.lean` (by Jeremy Tan), with the statements on edgeless graphs and on subgraphs. The dimension of a graph and the results on special graphs were not found there.
