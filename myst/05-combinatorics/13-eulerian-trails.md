(sec-eulerian-trails)=
# Eulerian trails

In the city of Königsberg seven bridges led over the arms of the river Pregel, and people asked whether one
could take a walk that crosses every bridge exactly once. It is impossible, and there is a rule for all such
questions: what matters is only the number of places at which an odd number of bridges meet. In the language of
graphs, a finite connected graph has a closed walk that uses every edge exactly once if and only if every vertex
has even degree.

This page contains the following statements.

* {prf:ref}`def-eulerian-trail`: Eulerian trails and Euler tours.
* {prf:ref}`prop-eulerian-trail-degrees`: the degrees of a graph with an Eulerian trail.
* {prf:ref}`thm-euler-tours`: Euler's theorem.
* {prf:ref}`ex-koenigsberg-bridges`: the bridges of Königsberg.

Walks and trails are defined in {prf:ref}`def-graph-walk`, and connected graphs in
{prf:ref}`def-connected-graph`.

:::{prf:definition} Eulerian trail, Euler tour
:label: def-eulerian-trail

An *Eulerian trail* of a graph $G$ is a trail in $G$ such that every edge of $G$ is an edge of the trail.
So it uses every edge of $G$ exactly once. An *Euler tour* of $G$ is a closed Eulerian trail. The graph $G$
is *Eulerian* if it has an Euler tour.
:::

A graph with an Eulerian trail has finitely many edges, because trails are finite.

:::{prf:proposition} Degrees and Eulerian trails
:label: prop-eulerian-trail-degrees

Let $G$ be a graph with an Eulerian trail from $v$ to $w$.

1. If $v=w$, every vertex of $G$ has even degree.
1. If $v\neq w$, then $v$ and $w$ have odd degree, and every other vertex has even degree.

So the number of vertices of odd degree is $0$ or $2$.
:::

:::{prf:proof}
Let $(v_0,\dots,v_n)$ be the trail, and let $u$ be a vertex. Every edge at $u$ occurs exactly once among the
edges $v_{i-1}v_i$ with $1\leq i\leq n$, and $u$ is equal to exactly one of the two vertices $v_{i-1}$ and
$v_i$. So

$$
\begin{aligned}
d(u)&=|\{i:1\leq i\leq n,\ v_i=u\}|+|\{i:0\leq i\leq n-1,\ v_i=u\}|\\
&=2\,|\{i:0<i<n,\ v_i=u\}|+a+b
\end{aligned}
$$

if $n\geq1$, where $a=1$ if $v_0=u$ and $a=0$ otherwise, and $b=1$ if $v_n=u$ and $b=0$ otherwise. So $d(u)$ is
odd if and only if $u$ is equal to exactly one of $v$ and $w$. If $n=0$, then $v=w$ and $G$ has no edges.
:::

:::{prf:theorem} Euler's theorem on trails
:label: thm-euler-tours

Let $G$ be a finite connected graph.

1. The graph $G$ has an Euler tour if and only if every vertex has even degree.
1. Let $v$ and $w$ be different vertices. There is an Eulerian trail of $G$ from $v$ to $w$ if and only if
   $v$ and $w$ are the only vertices of odd degree.

So $G$ has an Eulerian trail if and only if at most two of its vertices have odd degree.
:::

:::{prf:proof}
The conditions are necessary by {prf:ref}`prop-eulerian-trail-degrees`.

(1) Suppose that every vertex has even degree. Let $T=(v_0,\dots,v_n)$ be a trail of $G$ of the greatest
possible length, and let $F$ be the set of its edges. Since $T$ cannot be extended at its end, all the edges at
$v_n$ belong to $F$, and their number is even. By {prf:ref}`prop-eulerian-trail-degrees`, applied to the
graph with vertex set $V(G)$ and set of edges $F$, the number of edges in $F$ at $v_n$ is odd if $v_n\neq v_0$.
So $v_n=v_0$, and $T$ is closed.

Suppose that $F\neq E(G)$. Then there is an edge that does not belong to $F$ and has an end that is a vertex of
$T$. This is clear if all the vertices of $G$ are vertices of $T$. Otherwise
{prf:ref}`prop-connected-boundary` gives an edge with exactly one end among the vertices of $T$, and this
edge does not belong to $F$. Let $uv_i$ be such an edge. If $n=0$, then $(v_0,u)$ is a trail that is longer than
$T$. If $n\geq1$, we may assume that $1\leq i\leq n$, because $v_0=v_n$, and

$$
(u,v_i,v_{i+1},\dots,v_n,v_1,\dots,v_i)
$$

is a trail of length $n+1$. Both contradict the choice of $T$. So $F=E(G)$, and $T$ is an Euler tour.

(2) Suppose that $v$ and $w$ are the only vertices of odd degree. Let $G'$ be the graph that we get from $G$ by
adding a new vertex $z$ and the edges $zv$ and $zw$. It is finite and connected, and all its degrees are even.
By (1) it has an Euler tour. We may assume that the tour starts at $z$. It contains the vertex $z$ only at the
beginning and at the end, because only two edges have the end $z$. After reversing the tour if necessary, its
first edge is $zv$ and its last edge is $wz$. If we omit these two edges, an Eulerian trail of $G$ from $v$ to
$w$ remains.

By {prf:ref}`cor-odd-degree-vertices` the number of vertices of odd degree is not $1$, so the last
assertion follows from (1) and (2).
:::

For example, the complete graph with $n\geq1$ vertices has an Euler tour if and only if $n$ is odd, because
every vertex has degree $n-1$.

:::{prf:example} The bridges of Königsberg
:label: ex-koenigsberg-bridges

The river divided Königsberg into four regions $A$, $B$, $C$, and $D$. There were seven bridges: two between $A$
and $B$, two between $A$ and $C$, and one each between $A$ and $D$, between $B$ and $D$, and between $C$ and
$D$. Let $G$ be the graph whose vertices are the four regions and the seven bridges, in which a bridge is
adjacent to the two regions that it connects. There is no route that crosses every bridge exactly once.
:::

:::{prf:proof}
A route that crosses every bridge exactly once gives a walk in $G$ in which regions and bridges alternate, which
starts and ends with a region. Every bridge occurs exactly once in it, between the two regions that it connects,
so the walk is an Eulerian trail of $G$. The vertex $A$ has degree $5$, and the vertices $B$, $C$, and $D$ have
degree $3$. So four vertices have odd degree, and by {prf:ref}`prop-eulerian-trail-degrees` there is no
Eulerian trail of $G$.
:::

The bridges are vertices of this graph because two regions may be connected by more than one bridge, while in a
graph as in {prf:ref}`def-graph` two vertices are joined by at most one edge. In the same way the results
of this page can be applied to graphs with multiple edges.

% history

Euler presented his solution of the problem of the bridges to the Academy of Saint Petersburg on 26 August 1735.
The paper was written in 1736 and printed in 1741 (Chapter 44, Section 5 of {cite}`HandbookCombinatorics1995`). It
ends with a rule for any number of regions and bridges. If an odd number of bridges leads to more than two
regions, there is no route that crosses every bridge exactly once. If there are exactly two such regions, there
is a route, and it has to start in one of the two. If there is no such region, there is a route that starts in
any region (§20 of {cite}`Euler1741`). Euler proves that the conditions are necessary. For the existence of the
route he only says that it is easily found, after pairs of bridges between the same two regions have been left
out (§21 of {cite}`Euler1741`).

The first complete proof was found by Hierholzer. He had presented it to a circle of friends before he died in
September 1871. As he left no written notes, Wiener, with the help of Lüroth, wrote it down from memory, and it
appeared in 1873 {cite:p}`Hierholzer1873`. Hierholzer follows a trail until it cannot be continued, which can only
happen at its starting point or at a vertex of odd degree, and then inserts closed trails until all the edges
are used. The proof in Diestel's book chooses a longest closed trail and joins to it an Euler tour of a
component of the graph that remains, which exists by induction (Theorem 1.8.1 of {cite}`Diestel2025`). The proof on
this page is shorter, since it starts from a longest trail. A note of the editors of the journal points out that
the main content of the paper is in Listing's *Vorstudien zur Topologie* of 1847, in a shorter form and
partly without detailed proofs (p. 32 of {cite}`Hierholzer1873`).

Poinsot showed in 1810 that a single stroke of the pen suffices to draw an odd number of points all of which are
joined in pairs, but in general not an even number. The term *Eulerian graph* is due to Kőnig, in his book
of 1936 (Chapter 44, Section 5 of {cite}`HandbookCombinatorics1995`).

% formalisation-note

Eulerian trails are defined in Mathlib in the file `Mathlib/Combinatorics/SimpleGraph/Trails.lean` by
Kyle Miller, which contains {prf:ref}`prop-eulerian-trail-degrees`. The converse, that a finite connected
graph with at most two vertices of odd degree has an Eulerian trail, is listed there as still to be proved.
{prf:ref}`ex-koenigsberg-bridges` is formalised, with the same graph, in the file
`Archive/Wiedijk100Theorems/Konigsberg.lean` of Mathlib's archive, also by Kyle Miller.
