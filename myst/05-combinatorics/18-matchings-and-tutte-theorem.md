(sec-matchings-and-tutte-theorem)=
# Matchings and Tutte's theorem

A matching of a graph is a set of edges no two of which have a common end. It pairs off some of the vertices
with neighbours, and it is perfect if it pairs off all of them. A finite graph with a perfect matching has an
even number of vertices, but this is not enough. If the removal of a set $S$ of vertices leaves more than $|S|$
components with an odd number of vertices, there is no perfect matching, because in each of these components
some vertex has to be paired with an element of $S$. Tutte's theorem says that there is no other obstacle.

This page contains the following statements.

* {prf:ref}`def-graph-matching`: matchings and perfect matchings.
* {prf:ref}`prop-matching-vertices`: the number of vertices that a matching covers.
* {prf:ref}`prop-clique-matching`: matchings of cliques.
* {prf:ref}`prop-two-perfect-matchings`: the edges in which two perfect matchings differ.
* {prf:ref}`prop-matching-exchange`: the exchange of edges along a cycle.
* {prf:ref}`lem-universal-vertices-matching`: vertices that are adjacent to all the others.
* {prf:ref}`thm-tutte`: Tutte's theorem.

Graphs are defined in {prf:ref}`def-graph`, components in {prf:ref}`def-connected-graph`, and cycles
in {prf:ref}`def-graph-cycle`. Matchings in bipartite graphs are the subject of Hall's marriage theorem
({prf:ref}`cor-hall-matchings`).

:::{prf:definition} Matching, perfect matching
:label: def-graph-matching

A *matching* of a graph $G$ is a set $M$ of edges of $G$ such that every vertex belongs to at most one edge
in $M$. It *covers* a vertex that belongs to an edge in $M$, and it is *perfect* if it covers every
vertex of $G$.
:::

A matching $M$ can be regarded as a subgraph of $G$ in which every vertex has degree $1$: its vertices are the
vertices that $M$ covers, and its edges are the elements of $M$. If two matchings do not cover a common vertex,
their union is a matching. A perfect matching is also called a $1$-factor.

:::{prf:proposition} Vertices covered by a matching
:label: prop-matching-vertices

Let $G$ be a graph.

1. A finite matching $M$ of $G$ covers $2|M|$ vertices. So a finite graph with a perfect matching has an even
   number of vertices.
1. Let $M$ be a perfect matching of $G$ and let $C$ be a component of $G$. The elements of $M$ that are edges
   of $C$ form a perfect matching of $C$. So the number of vertices of $C$ is even if it is finite.
:::

:::{prf:proof}
(1) Every edge has two ends, and no vertex is an end of two elements of $M$.

(2) Let $v$ be a vertex of $C$ and let $e$ be the element of $M$ that contains $v$. The ends of $e$ are joined,
so $e$ is an edge of $C$. The second assertion follows from (1).
:::

:::{prf:proposition} Matchings of cliques
:label: prop-clique-matching

Let $U$ be a finite clique of a graph $G$. There is a matching of $G$ that covers the elements of $U$ and no
other vertex if and only if $|U|$ is even. In particular, a finite complete graph has a perfect matching if and
only if the number of its vertices is even.
:::

:::{prf:proof}
If there is such a matching, $|U|$ is even by {prf:ref}`prop-matching-vertices`. Conversely, let
$U=\{u_1,\dots,u_{2m}\}$ with $2m$ different elements. The edges $u_{2i-1}u_{2i}$ for $1\leq i\leq m$ form a
matching that covers $U$ and no other vertex.
:::

For sets $A$ and $B$ let $A\mathbin{\triangle}B=(A\setminus B)\cup(B\setminus A)$ be their symmetric difference.

:::{prf:proposition} Two perfect matchings
:label: prop-two-perfect-matchings

Let $M$ and $N$ be perfect matchings of a finite graph $G$, and let $H$ be the graph with the vertices of $G$
and the set of edges $M\mathbin{\triangle}N$.

1. Every vertex $v$ has degree $0$ or $2$ in $H$. If the degree is $2$, one of the two edges of $H$ at $v$
   belongs to $M$ and the other one to $N$.
1. For every component $C$ of $H$ that has an edge there is a cycle $(v_0,\dots,v_n)$ whose vertices and
   edges are the vertices and edges of $C$. The number $n$ is even, and the edges $v_0v_1,\dots,v_{n-1}v_n$
   belong alternately to $M$ and to $N$.
:::

:::{prf:proof}
(1) Let $e$ be the element of $M$ that contains $v$, and let $f$ be the element of $N$ that contains $v$. If
$e=f$, no edge of $H$ contains $v$. Otherwise $e$ and $f$ are the edges of $H$ at $v$, and $e\notin N$ and
$f\notin M$.

(2) Every vertex of $C$ has degree $2$, because $C$ is connected and has an edge. So $C$ has as many edges as
vertices by {prf:ref}`thm-degree-sum`, and by (2) of {prf:ref}`cor-tree-number-of-edges` there is a
cycle $(v_0,\dots,v_n)$ in $C$. Each of its vertices is contained in two edges of the cycle, and these are the
only edges of $H$ at this vertex. So no edge of $C$ joins a vertex of the cycle to a vertex that does not belong
to the cycle. By {prf:ref}`prop-connected-boundary` every vertex of $C$ is a vertex of the cycle, and
therefore every edge of $C$ is an edge of the cycle.

By (1) one of two consecutive edges $v_{i-1}v_i$ and $v_iv_{i+1}$ belongs to $M$ and the other one to $N$, and
the same holds for $v_{n-1}v_n$ and $v_0v_1$. So $n$ is even.
:::

:::{prf:proposition} Exchange along a cycle
:label: prop-matching-exchange

Let $M$ be a perfect matching of a graph $G$, and let $(v_0,\dots,v_n)$ be a cycle in $G$ such that every vertex
of the cycle is contained in one edge of the cycle that belongs to $M$ and in one that does not belong to $M$.
Let $E$ be the set of the edges of the cycle. Then $M\mathbin{\triangle}E$ is a perfect matching of $G$.
:::

:::{prf:proof}
Let $v$ be a vertex of the cycle. The element of $M$ that contains $v$ belongs to $E$, so it does not belong to
$M\mathbin{\triangle}E$. The other edge of the cycle at $v$ is the only element of $M\mathbin{\triangle}E$ that
contains $v$. If $v$ is not a vertex of the cycle, no element of $E$ contains $v$, and the element of $M$ that
contains $v$ is the only element of $M\mathbin{\triangle}E$ that contains $v$.
:::

A component is called *odd* if its number of vertices is finite and odd. For a finite graph $H$ let $q(H)$
be the number of the odd components of $H$. The numbers $q(H)$ and $|V(H)|$ have the same parity, because
$|V(H)|$ is the sum of the numbers of vertices of the components.

:::{prf:lemma} Vertices that are adjacent to all the others
:label: lem-universal-vertices-matching

Let $G$ be a finite graph with an even number of vertices, and let $S$ be the set of the vertices of $G$ that
are adjacent to every other vertex. Suppose that every component of $G-S$ is a complete graph and that
$q(G-S)\leq|S|$. Then $G$ has a perfect matching.
:::

:::{prf:proof}
Choose a vertex $v_C$ in every odd component $C$ of $G-S$, and choose different elements $s_C$ of $S$ for these
components. This is possible because $q(G-S)\leq|S|$. The edges $v_Cs_C$ form a matching $M_1$. The vertices of
an odd component $C$ that are different from $v_C$ form a clique with an even number of elements, and so do the
vertices of a component that is not odd. By {prf:ref}`prop-clique-matching` there are matchings that
cover exactly these cliques. Together with $M_1$ they form a matching $M_2$ that covers all the vertices of
$G-S$ and the vertices $s_C$. The vertices that $M_2$ does not cover belong to $S$, so they form a clique. The
number of these vertices is even, because $G$ has an even number of vertices and $M_2$ covers an even number of
them. We apply {prf:ref}`prop-clique-matching` again and get a perfect matching of $G$.
:::

:::{prf:theorem} Tutte's theorem
:label: thm-tutte

A finite graph $G$ has a perfect matching if and only if

$$
q(G-S)\leq|S|\qquad\text{for every set }S\subseteq V(G),
$$

where $q(G-S)$ is the number of the components of $G-S$ with an odd number of vertices.
:::

:::{prf:proof}
Let $M$ be a perfect matching of $G$, let $S\subseteq V(G)$, and let $C$ be an odd component of $G-S$. The
elements of $M$ that are edges of $C$ cover an even number of vertices, by
{prf:ref}`prop-matching-vertices`. So there is a vertex $v_C$ of $C$ such that the other end $s_C$ of the
element of $M$ that contains $v_C$ is not a vertex of $C$. Since $v_C$ and $s_C$ are adjacent, $s_C$ does not
belong to another component of $G-S$, so $s_C\in S$. If $C$ and $D$ are different odd components, $v_C\neq v_D$,
and therefore $s_C\neq s_D$. This shows that $q(G-S)\leq|S|$.

Conversely, suppose that $q(G-S)\leq|S|$ for every $S\subseteq V(G)$ and that $G$ has no perfect matching. For
$S=\emptyset$ we get $q(G)=0$, so $G$ has an even number of vertices. We add edges to $G$ as long as the graph
that we get has no perfect matching. Since $G$ is finite, this ends with a graph $G'$ on the same vertices that
has no perfect matching, such that $G'+vw$ has a perfect matching for any two different vertices $v$ and $w$
that are not adjacent in $G'$. The hypothesis still holds for $G'$. Indeed, let $S\subseteq V(G)$. The vertex
set of a component of $G'-S$ is a disjoint union of vertex sets of components of $G-S$, and if it has an odd
number of elements, one of these components is odd. So $q(G'-S)\leq q(G-S)\leq|S|$. We may therefore replace $G$
by $G'$ and assume that $G+vw$ has a perfect matching for any two different vertices $v$ and $w$ that are not
adjacent in $G$.

Let $S$ be the set of the vertices that are adjacent to every other vertex. By
{prf:ref}`lem-universal-vertices-matching` there is a component $C$ of $G-S$ that is not complete. Let $a$ and
$a'$ be two different vertices of $C$ that are not adjacent, and let $x$, $y$, and $z$ be the first three
vertices of a walk of the least possible length from $a$ to $a'$ in $C$. By
{prf:ref}`prop-graph-distance` the distance from $x$ to $z$ in $C$ is $2$. So $xy$ and $yz$ are edges of
$G$, and $x$ and $z$ are different and not adjacent. Since $y\notin S$, there is a vertex $w\neq y$ that is not
adjacent to $y$. It is different from $x$ and from $z$.

Let $M$ be a perfect matching of $G+xz$ and let $N$ be a perfect matching of $G+yw$. Since $G$ has no perfect
matching, $xz\in M$ and $yw\in N$. The edges $xz$ and $yw$ are different and are not edges of $G$, so
$xz\notin N$ and $yw\notin M$. We apply {prf:ref}`prop-two-perfect-matchings` to $M$ and $N$, which are
perfect matchings of the graph with the vertices of $G$ and the set of edges $E(G)\cup\{xz,yw\}$. Let $H$ be the
graph with the set of edges $M\mathbin{\triangle}N$. The edge $yw$ belongs to a component of $H$, and the
vertices and edges of this component are those of a cycle. We write this cycle as $(u_0,\dots,u_n)$ with
$u_0=u_n=y$ and $u_1=w$. Then $n$ is even, and $u_iu_{i+1}$ belongs to $N\setminus M$ if $i$ is even and to
$M\setminus N$ if $i$ is odd.

Suppose first that $xz$ is not an edge of this cycle. Let $E$ be the set of the edges of the cycle. By
{prf:ref}`prop-matching-exchange` the set $N\mathbin{\triangle}E$ is a perfect matching. It does not
contain $yw$, because this edge belongs to $N$ and to $E$. It does not contain $xz$, because this edge belongs
neither to $N$ nor to $E$. So it is a perfect matching of $G$, which is a contradiction.

Suppose now that $xz=u_iu_{i+1}$. Then $i$ is odd, because $xz\in M$. We may assume that $u_i=x$ and
$u_{i+1}=z$, because $x$ and $z$ play the same role: both are adjacent to $y$. Since $u_1=w\neq x$, we have
$i\geq3$. The vertices $u_0,\dots,u_i$ are pairwise different, and $u_i=x$ is adjacent to $u_0=y$. So

$$
(u_0,u_1,\dots,u_i,u_0)
$$

is a cycle of the even length $i+1$. Its edge $xy$ does not belong to $N$, because $yw$ is the element of $N$
that contains $y$, and $w\neq x$. The other edges $u_ju_{j+1}$ with $j<i$ belong to $N$ if and only if $j$ is
even. So every vertex of this cycle is contained in one edge of the cycle that belongs to $N$ and in one that
does not. Let $E$ be the set of the edges of this cycle. By {prf:ref}`prop-matching-exchange` the set
$N\mathbin{\triangle}E$ is a perfect matching. It does not contain $yw$, which belongs to $N$ and to $E$. It
does not contain $xz=u_iu_{i+1}$, which belongs neither to $N$ nor to $E$. So it is a perfect matching of $G$,
which is a contradiction.
:::

The graph with the vertices $s$, $a$, $b$, and $c$ and the edges $sa$, $sb$, and $sc$ has an even number of
vertices. It has no perfect matching, because the removal of $s$ leaves three components with one vertex.

% history

Petersen proved in 1891 that a finite graph without bridges in which every vertex has degree $3$ has a perfect
matching. This follows from Tutte's theorem (Corollary 2.2.2 of {cite}`Diestel2025`). The
*Handbook of combinatorics* traces Petersen's theorem back to an attempt of Tait of 1880 to prove the four
colour conjecture (Chapter 3, Section 3.1 of {cite}`HandbookCombinatorics1995`).

Tutte's theorem is from 1947 (Theorem IV, p. 110 of {cite}`Tutte1947`). The paper deduces from it that every edge of
a connected graph with an even number of vertices, all of the same degree $d$, belongs to a perfect matching if the
graph cannot be disconnected by removing fewer than $d-1$ vertices, and notes that this contains Petersen's theorem
(p. 108 and Corollary of Theorem V, p. 111 of {cite}`Tutte1947`). Tutte's proof used Pfaffians, and several other
proofs have been found since (Chapter 3, Section 3.1 of {cite}`HandbookCombinatorics1995`). The proof given here
follows the one in Diestel's book, which is based on a proof of Lovász of 1975 (Chapter 2, notes of
{cite}`Diestel2025`; pp. 270–271 of {cite}`Lovasz1975`). Its last step, which starts from the edges in which two
perfect matchings differ, is the one of the proof in Mathlib, and it is also the last step of Lovász's proof.

For bipartite graphs there is a stronger result. Kőnig proved in 1931 that in a finite bipartite graph the
largest number of edges of a matching is the vertex cover number (Theorem 2.1.1 of {cite}`Diestel2025`). In every
finite graph it is at most the vertex cover number, because the edges of a matching have no common ends.

% formalisation-note

The results of this page are formalised in Mathlib in the folder `Mathlib/Combinatorics/SimpleGraph`:
matchings and the edges in which two perfect matchings differ in the file `Matching.lean` by Alena
Gusakov, Arthur Paulino, Kyle Miller, and Pim Otte, and Tutte's theorem in `Tutte.lean` and
`UniversalVerts.lean` by Pim Otte. A matching is defined there as a subgraph in which every vertex has
exactly one neighbour.
