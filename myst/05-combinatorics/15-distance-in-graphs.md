(sec-distance-in-graphs)=
# Distance in graphs

The distance between two vertices of a graph is the least number of edges that one has to pass to go from one to
the other. It makes the vertices of a connected graph into a metric space. The largest distance is the diameter
of the graph, and the radius is the least number $r$ such that all the vertices are at distance at most $r$ from
a suitable vertex. This page compares the diameter with the radius and with the length of the shortest cycles.

This page contains the following statements.

* {prf:ref}`def-graph-distance`: the distance of two vertices.
* {prf:ref}`prop-graph-distance`: the distance is a metric, and shortest walks.
* {prf:ref}`prop-graph-distance-homomorphism`: distances under homomorphisms and in subgraphs.
* {prf:ref}`def-graph-diameter`: eccentricity, diameter, radius, and centre.
* {prf:ref}`prop-radius-diameter`: the radius and the diameter.
* {prf:ref}`prop-girth-diameter`: the girth and the diameter.

Walks and paths are defined in {prf:ref}`def-graph-walk`, and connected graphs in
{prf:ref}`def-connected-graph`. In the set $\mathbb{N}\cup\{\infty\}$ we have $n<\infty$ and
$n+\infty=\infty+\infty=2\cdot\infty=\infty$ for every $n\in\mathbb{N}$.

:::{prf:definition} Distance
:label: def-graph-distance

Let $v$ and $w$ be vertices of a graph $G$. The *distance* $d(v,w)$, or $d_G(v,w)$, is the least length of
a walk from $v$ to $w$ if the vertices are joined, and it is $\infty$ if they are not.
:::

By {prf:ref}`prop-walk-contains-path` it does not matter whether one considers walks or paths. In a tree
$d(v,w)$ is the length of the only path from $v$ to $w$.

:::{prf:proposition} Properties of the distance
:label: prop-graph-distance

Let $G$ be a graph, and let $u$, $v$, and $w$ be vertices.

1. We have $d(v,w)=0$ if and only if $v=w$. We have $d(v,w)=d(w,v)$ and $d(u,w)\leq d(u,v)+d(v,w)$. So $d$ is
   a metric on $V(G)$ if $G$ is connected.
1. We have $d(v,w)=1$ if and only if $v$ and $w$ are adjacent.
1. Let $(v_0,\dots,v_n)$ be a walk from $v$ to $w$ with $n=d(v,w)$. It is a path, and $d(v_i,v_j)=|i-j|$ for
   all $i$ and $j$.
1. If $v$ and $w$ are adjacent and $u$ is joined to them, then $|d(u,v)-d(u,w)|\leq1$.
:::

:::{prf:proof}
(1) A walk of length $0$ has only one vertex, and by reversing a walk we get a walk of the same length. If $u$
and $v$ are joined and $v$ and $w$ are joined, the concatenation of shortest walks has the length
$d(u,v)+d(v,w)$. Otherwise the right-hand side of the inequality is $\infty$.

(2) A walk of length $1$ from $v$ to $w$ consists of two adjacent vertices, and these are different.

(3) The walk is a path by {prf:ref}`prop-walk-contains-path`. Let $i<j$. Then $d(v_i,v_j)\leq j-i$. If
there were a shorter walk from $v_i$ to $v_j$, we could replace the part of the given walk between $v_i$ and
$v_j$ by it and would get a walk from $v$ to $w$ that is shorter than $n$.

(4) By (1) and (2) we have $d(u,v)\leq d(u,w)+1$ and $d(u,w)\leq d(u,v)+1$, and these numbers are finite.
:::

:::{prf:proposition} Distances under homomorphisms
:label: prop-graph-distance-homomorphism

Let $f$ be a homomorphism from a graph $G$ to a graph $H$, and let $v$ and $w$ be vertices of $G$. Then
$d_H(f(v),f(w))\leq d_G(v,w)$, and equality holds if $f$ is an isomorphism. If $G$ is a subgraph of $H$, then
$d_H(v,w)\leq d_G(v,w)$.
:::

:::{prf:proof}
By {prf:ref}`prop-walk-homomorphism` the image of a walk from $v$ to $w$ is a walk of the same length
from $f(v)$ to $f(w)$. This gives the inequality. If $f$ is an isomorphism, we apply it also to the inverse map.
If $G$ is a subgraph of $H$, the inclusion of $V(G)$ in $V(H)$ is a homomorphism.
:::

:::{prf:definition} Eccentricity, diameter, radius, centre
:label: def-graph-diameter

Let $G$ be a graph with at least one vertex. The *eccentricity* of a vertex $v$ is

$$
\operatorname{ecc}(v)=\sup\{d(v,w):w\in V(G)\}\in\mathbb{N}\cup\{\infty\}.
$$

The *diameter* of $G$ is $\operatorname{diam}(G)=\sup\{\operatorname{ecc}(v):v\in V(G)\}$, and the
*radius* of $G$ is $\operatorname{rad}(G)=\min\{\operatorname{ecc}(v):v\in V(G)\}$. The *centre* of
$G$ is the set of the vertices $v$ with $\operatorname{ecc}(v)=\operatorname{rad}(G)$.
:::

So the diameter is the supremum of all the distances. The centre is not empty, because every nonempty subset of
$\mathbb{N}\cup\{\infty\}$ has a least element.

:::{prf:proposition} Radius and diameter
:label: prop-radius-diameter

Let $G$ be a graph with at least one vertex.

1. We have $\operatorname{rad}(G)\leq\operatorname{diam}(G)\leq2\operatorname{rad}(G)$.
1. If $\operatorname{rad}(G)$ is finite, then $\operatorname{diam}(G)$ is finite and $G$ is connected. If $G$
   is finite and connected, then $\operatorname{rad}(G)$ and $\operatorname{diam}(G)$ are finite.
1. We have $\operatorname{diam}(G)\leq1$ if and only if $G$ is complete.
:::

:::{prf:proof}
(1) The first inequality is clear. Let $c$ be a vertex in the centre. For all vertices $v$ and $w$ we have
$d(v,w)\leq d(v,c)+d(c,w)\leq2\operatorname{rad}(G)$ by {prf:ref}`prop-graph-distance`.

(2) If $\operatorname{rad}(G)$ is finite, so is $\operatorname{diam}(G)$ by (1), so all distances are finite and
$G$ is connected. If $G$ is connected and has $n$ vertices, all distances are at most $n-1$ by
{prf:ref}`prop-walk-contains-path`.

(3) By {prf:ref}`prop-graph-distance` we have $d(v,w)\leq1$ if and only if $v$ and $w$ are equal or
adjacent.
:::

If a graph consists of the vertices and the edges of a single cycle, all its vertices have the same
eccentricity, so the radius is equal to the diameter. For the graph with vertices $0,1,\dots,2r$ in which $i$ is
adjacent to $i+1$ for $i<2r$, the diameter is $2r$, the radius is $r$, and the centre consists of the vertex
$r$. So both inequalities in (1) can be equalities. By {prf:ref}`prop-connected-or-complement` the
complement of a graph that is not connected has diameter at most $2$.

:::{prf:proposition} Girth and diameter
:label: prop-girth-diameter

Let $G$ be a graph with at least one vertex.

1. We have $g(G)\geq3$, and $g(G)=\infty$ if and only if $G$ is a forest. If $H$ is a subgraph of $G$, then
   $g(G)\leq g(H)$.
1. If $G$ is not a forest, then $g(G)\leq2\operatorname{diam}(G)+1$.
:::

:::{prf:proof}
(1) The length of a cycle is at least $3$ by definition, and every cycle in $H$ is a cycle in $G$.

(2) We may assume that $D=\operatorname{diam}(G)$ is finite. Suppose that $g(G)\geq2D+2$, and let
$(v_0,\dots,v_m)$ be a cycle of length $m=g(G)$. Since $D+1<m$, the walk $Q=(v_0,\dots,v_{D+1})$ is a path of
length $D+1$. By {prf:ref}`prop-walk-contains-path` there is a path $P$ from $v_0$ to $v_{D+1}$ of length
$d(v_0,v_{D+1})\leq D$. As $P\neq Q$, {prf:ref}`prop-finding-cycles` gives a cycle all of whose edges are
edges of $P$ or of $Q$. A cycle is a trail, so its length is at most the number of these edges, which is at most
$2D+1$. This contradicts the choice of $m$.
:::

Equality holds in (2) for the complete graphs with at least three vertices, where the girth is $3$ and the
diameter is $1$, and for the graphs that consist of a single cycle of odd length.

% history

The centre goes back to Jordan, who defined two notions of a centre for finite trees in 1869. The centre of the
first kind is a vertex none of whose branches contains more than half of the edges or, if there is no such
vertex, an edge with a similar property. The centre of the second kind is found by removing all the edges with a
free end, again and again, until there remains one edge, or several edges that meet in one vertex
(nos. 3 and 4 of {cite}`Jordan1869`). Cayley then counted trees by starting from their centres
(Chapter 44, Section 5 of {cite}`HandbookCombinatorics1995`).

The definitions and the inequalities of this page follow Diestel's book (Section 1.3 of {cite}`Diestel2025`). The
proof of {prf:ref}`prop-girth-diameter` differs from the one given there, since it uses that two
different paths with the same ends contain a cycle. In the *Handbook of combinatorics* the girth of a graph
without cycles is defined to be $0$ (Chapter 1, Section 1.4 of {cite}`HandbookCombinatorics1995`).

% formalisation-note

The results of this page are formalised in Mathlib in the folder `Mathlib/Combinatorics/SimpleGraph`:
distances in the file `Metric.lean` by Kyle Miller, Vincent Beffara, Rida Hamadani, and Nelson Spence,
the diameter and the radius in `Diam.lean` by Rida Hamadani, and the girth in `Girth.lean` by Yaël
Dillies. Mathlib has two versions of the distance: `edist` with values in $\mathbb{N}\cup\{\infty\}$, as
on this page, and `dist` with values in $\mathbb{N}$, which is $0$ for vertices that are not joined.
