(sec-triangle-removal-lemma)=
# The triangle removal lemma

A graph with $n$ vertices can have about $n^3/6$ triangles. The triangle removal lemma says that a graph that has only few
triangles, compared with $n^3$, can be made free of triangles by removing few edges, compared with $n^2$. This is not obvious,
because every edge may belong to many triangles, or the triangles may be spread over the graph in such a way that no edge
belongs to more than one of them. The lemma is proved with Szemerédi's regularity lemma. One of its consequences is that a
graph in which every edge belongs to exactly one triangle has few edges.

This page contains the following statements.

* {prf:ref}`lem-uniform-pair-degrees`: degrees in uniform pairs.
* {prf:ref}`thm-triangle-counting`: the triangle counting lemma.
* {prf:ref}`def-locally-linear-graph`: edge-disjoint triangles and locally linear graphs.
* {prf:ref}`prop-locally-linear-graph`: their number of edges.
* {prf:ref}`def-far-from-triangle-free`: graphs that are far from being triangle-free.
* {prf:ref}`prop-far-from-triangle-free`: basic properties of these graphs.
* {prf:ref}`lem-reduced-graph`: the reduced graph of a uniform equipartition.
* {prf:ref}`thm-triangle-removal`: the triangle removal lemma.
* {prf:ref}`cor-locally-linear-few-edges`: locally linear graphs have few edges.

Graphs are defined in {prf:ref}`def-graph`. All graphs on this page are finite. A triangle is a set of three pairwise
adjacent vertices. A graph is *triangle-free* if it has no triangle. The edge density $d(A,B)$ is defined in
{prf:ref}`def-edge-density`, and $\varepsilon$-uniform pairs are defined in {prf:ref}`def-uniform-pair`.

:::{prf:lemma} Degrees in uniform pairs
:label: lem-uniform-pair-degrees

Let $0<\varepsilon\leq1$, and let $(A,B)$ be an $\varepsilon$-uniform pair of nonempty sets of vertices of a graph. Then
fewer than $\varepsilon|A|$ elements of $A$ have fewer than $(d(A,B)-\varepsilon)|B|$ neighbours in $B$.
:::

:::{prf:proof}
Let $A'$ be the set of the elements of $A$ that have fewer than $(d(A,B)-\varepsilon)|B|$ neighbours in $B$. Suppose that
$|A'|\geq\varepsilon|A|$. Then $A'\neq\emptyset$ and $e(A',B)<|A'|\,(d(A,B)-\varepsilon)|B|$, so
$d(A',B)<d(A,B)-\varepsilon$. This contradicts the $\varepsilon$-uniformity of $(A,B)$.
:::

:::{prf:theorem} Triangle counting lemma
:label: thm-triangle-counting

Let $\varepsilon>0$, and let $A$, $B$, and $C$ be sets of vertices of a graph such that the pairs $(A,B)$, $(A,C)$, and
$(B,C)$ are $\varepsilon$-uniform and have edge density at least $2\varepsilon$. Then there are at least

$$
(1-2\varepsilon)\,\varepsilon^3\,|A|\,|B|\,|C|
$$

triples $(a,b,c)\in A\times B\times C$ such that $a$, $b$, and $c$ are pairwise adjacent.
:::

:::{prf:proof}
We may assume that the three sets are nonempty. Since an edge density is at most $1$, we have $2\varepsilon\leq1$. Let $A'$ be
the set of the elements of $A$ that have at least $\varepsilon|B|$ neighbours in $B$ and at least $\varepsilon|C|$ neighbours in
$C$. We have $d(A,B)-\varepsilon\geq\varepsilon$ and $d(A,C)-\varepsilon\geq\varepsilon$, so
$|A'|\geq(1-2\varepsilon)|A|$ by {prf:ref}`lem-uniform-pair-degrees`.

Let $a\in A'$, and let $B'$ and $C'$ be the sets of the neighbours of $a$ in $B$ and in $C$. Since $(B,C)$ is
$\varepsilon$-uniform, $d(B',C')>d(B,C)-\varepsilon\geq\varepsilon$. So there are at least
$\varepsilon|B'|\,|C'|\geq\varepsilon^3|B|\,|C|$ pairs $(b,c)\in B'\times C'$ of adjacent vertices, and for each of them the
vertices $a$, $b$, and $c$ are pairwise adjacent. The assertion follows if we add these numbers for all $a\in A'$.
:::

:::{prf:definition} Edge-disjoint triangles, locally linear graph
:label: def-locally-linear-graph

A graph has *edge-disjoint triangles* if any two different triangles have at most one vertex in common. It is
*locally linear* if it has edge-disjoint triangles and every edge is contained in a triangle.
:::

Two different triangles have two vertices in common if and only if they have an edge in common. So a graph is locally linear
if and only if every edge is contained in exactly one triangle.

:::{prf:proposition} Edges and triangles
:label: prop-locally-linear-graph

Let $G$ be a graph with edge-disjoint triangles, and let $\tau$ be the number of its triangles. Then $3\tau\leq|E(G)|$. If $G$
is locally linear, then $3\tau=|E(G)|$.
:::

:::{prf:proof}
Every triangle contains exactly three edges, and no edge is contained in two triangles. So $3\tau$ is the number of the edges
that are contained in a triangle. If $G$ is locally linear, these are all the edges.
:::

:::{prf:definition} Far from being triangle-free
:label: def-far-from-triangle-free

Let $G$ be a graph with $n$ vertices and let $\varepsilon$ be a real number. The graph $G$ is *$\varepsilon$-far from
being triangle-free* if $|F|\geq\varepsilon n^2$ for every set $F$ of edges of $G$ such that $G-F$ is triangle-free.
:::

:::{prf:proposition} Graphs that are far from being triangle-free
:label: prop-far-from-triangle-free

Let $G$ be a graph with $n$ vertices and let $\varepsilon$ be a real number.

1. If $G$ is $\varepsilon$-far from being triangle-free and $\varepsilon'\leq\varepsilon$, then $G$ is $\varepsilon'$-far from
   being triangle-free.
1. If $G$ is $\varepsilon$-far from being triangle-free, $\varepsilon>0$, and $n\geq1$, then $G$ has a triangle.
1. If $G$ is $\varepsilon$-far from being triangle-free and $n\geq1$, then $\varepsilon<\frac12$.
1. If there is a set of at least $\varepsilon n^2$ triangles of $G$ any two of which have at most one vertex in common, then
   $G$ is $\varepsilon$-far from being triangle-free.
:::

:::{prf:proof}
(1) This holds by definition.

(2) If $G$ is triangle-free, we can take $F=\emptyset$, and $0<\varepsilon n^2$.

(3) The graph $G-E(G)$ is triangle-free. So $\varepsilon n^2\leq|E(G)|\leq\binom n2<\frac{n^2}{2}$ by
{prf:ref}`prop-maximal-number-of-edges`.

(4) Let $F$ be a set of edges such that $G-F$ is triangle-free. Then $F$ contains an edge of each of the given triangles, and
these edges are different, because no two of the triangles have an edge in common. So $|F|\geq\varepsilon n^2$.
:::

:::{prf:lemma} Reduced graph
:label: lem-reduced-graph

Let $0<\varepsilon\leq1$, and let $G$ be a graph with $n$ vertices. Let $P$ be an $\frac{\varepsilon}{8}$-uniform equipartition
of $V(G)$ into $k\geq\frac4\varepsilon$ parts. Let $R$ be the spanning subgraph of $G$ whose edges are the edges $vw$ of $G$ such
that $v$ and $w$ belong to different parts $U$ and $W$ of $P$, the pair $(U,W)$ is $\frac{\varepsilon}{8}$-uniform, and
$d(U,W)\geq\frac{\varepsilon}{4}$. Then

$$
|E(G)|-|E(R)|<\varepsilon n^2.
$$
:::

:::{prf:proof}
By {prf:ref}`prop-uniform-partition` every part has less than $\frac nk+1$ elements, and $\frac nk+1\leq\frac{2n}{k}$
because the $k$ parts are nonempty. We count the pairs $(v,w)$ of vertices that are adjacent in $G$ but not in $R$. There are
three cases.

1. The vertices $v$ and $w$ belong to the same part. For a given $v$ there are less than $\frac nk$ such vertices $w\neq v$, so
   there are at most $\frac{n^2}{k}\leq\frac{\varepsilon}{4}n^2$ such pairs.
1. They belong to different parts $U$ and $W$, and $(U,W)$ is not $\frac\varepsilon8$-uniform. There are at most
   $\frac\varepsilon8k^2$ such pairs $(U,W)$, so there are at most
   $\frac\varepsilon8k^2\cdot\frac{4n^2}{k^2}=\frac\varepsilon2n^2$ such pairs $(v,w)$.
1. They belong to different parts $U$ and $W$ with $d(U,W)<\frac\varepsilon4$. The number of these pairs $(v,w)$ is at most the
   sum of the numbers $\frac\varepsilon4|U|\,|W|$ over all pairs $(U,W)$ of parts, which is $\frac\varepsilon4n^2$.

So there are at most $\varepsilon n^2$ such pairs $(v,w)$. Every edge of $G$ that is not an edge of $R$ gives two of them, so there
are at most $\frac\varepsilon2n^2$ such edges, and $\frac\varepsilon2n^2<\varepsilon n^2$ because $n\geq k>0$.
:::

:::{prf:theorem} Triangle removal lemma
:label: thm-triangle-removal

For every $\varepsilon>0$ there is a $\delta>0$ with the following property. If a graph $G$ with $n\geq1$ vertices has fewer than
$\delta n^3$ triangles, then there is a set $F$ of fewer than $\varepsilon n^2$ edges of $G$ such that $G-F$ is triangle-free.

In other words, a graph with $n\geq1$ vertices that is $\varepsilon$-far from being triangle-free has at least $\delta n^3$
triangles.
:::

:::{prf:proof}
The two formulations are equivalent by the definition. We may assume that $\varepsilon\leq1$, because for a larger
$\varepsilon$ we can take the number $\delta$ that belongs to $1$. Let $l=\lceil4/\varepsilon\rceil$, let $M$ be the number that
{prf:ref}`thm-szemeredi-regularity` gives for $\frac\varepsilon8$ and $l$, and let

$$
\delta=\min\Bigl\{\frac{1}{l^3},\Bigl(1-\frac\varepsilon4\Bigr)\Bigl(\frac{\varepsilon}{16M}\Bigr)^3\Bigr\}.
$$

Let $G$ be a graph with $n\geq1$ vertices and with fewer than $\delta n^3$ triangles. If $n\leq l$, then $\delta n^3\leq1$. So $G$ has no
triangle, and we take $F=\emptyset$.

Let $n>l$. By {prf:ref}`thm-szemeredi-regularity` there is an $\frac\varepsilon8$-uniform equipartition $P$ of $V(G)$ into $k$
parts with $l\leq k\leq M$. Let $R$ be the graph of {prf:ref}`lem-reduced-graph`, and let $F$ be the set of the edges of $G$ that
are not edges of $R$. Then $|F|<\varepsilon n^2$ and $G-F=R$.

Suppose that $R$ has a triangle. By the definition of $R$ its vertices belong to three different parts $A$, $B$, and $C$ of $P$, and
the pairs $(A,B)$, $(A,C)$, and $(B,C)$ are $\frac\varepsilon8$-uniform and have edge density at least $\frac\varepsilon4$ in $G$.
By {prf:ref}`thm-triangle-counting`, applied with $\frac\varepsilon8$, there are at least

$$
\Bigl(1-\frac\varepsilon4\Bigr)\Bigl(\frac\varepsilon8\Bigr)^3|A|\,|B|\,|C|
$$

triples $(a,b,c)\in A\times B\times C$ of pairwise adjacent vertices. Since $A$, $B$, and $C$ are pairwise disjoint, different
triples give different triangles. By {prf:ref}`prop-uniform-partition` each of the three sets has at least
$\lfloor\frac nk\rfloor\geq\frac{n}{2k}\geq\frac{n}{2M}$ elements, because $n\geq k$. So $G$ has at least
$\bigl(1-\frac\varepsilon4\bigr)\bigl(\frac{\varepsilon}{16M}\bigr)^3n^3\geq\delta n^3$ triangles, a contradiction.
:::

:::{prf:corollary} Locally linear graphs have few edges
:label: cor-locally-linear-few-edges

For every $\varepsilon>0$ there is an integer $n_0$ such that every locally linear graph with $n\geq n_0$ vertices has at most
$\varepsilon n^2$ edges.
:::

:::{prf:proof}
Let $\delta$ be the number that {prf:ref}`thm-triangle-removal` gives for $\frac\varepsilon3$. Let $G$ be a locally linear graph
with $n>\frac{1}{6\delta}$ vertices, and let $\tau$ be the number of its triangles. By {prf:ref}`prop-locally-linear-graph`
we have $\tau=\frac13|E(G)|\leq\frac{n^2}{6}<\delta n^3$. By {prf:ref}`thm-triangle-removal` the graph $G$ is not
$\frac\varepsilon3$-far from being triangle-free. So $\tau<\frac\varepsilon3n^2$ by
{prf:ref}`prop-far-from-triangle-free`, and $|E(G)|=3\tau<\varepsilon n^2$.
:::

% history

Zhao attributes the triangle removal lemma to a paper of Ruzsa and Szemerédi from 1978, and he says that it was one of the
first major applications of the regularity lemma. It was considered at first in an equivalent form, as a theorem on
hypergraphs whose edges have three elements (Section 2.3 of {cite}`Zhao2023`). We have not seen this paper. There is a similar lemma for
every graph in place of the triangle (Lemma 7.6.3 of {cite}`Diestel2025`). The proof given here, with its constants, is the one that
Dillies and Mehta formalised (Section 2.2 of {cite}`DilliesMehta2022`). They used notes of Zhao.

The lemma and its corollary have consequences in number theory. Ruzsa and Szemerédi used them for a new proof of Roth's theorem,
which says that a set of integers of positive upper density contains an arithmetic progression with three elements
(Section 2.4 of {cite}`Zhao2023`).

% formalisation-note

The results of this page are formalised in Mathlib in the folder
`Mathlib/Combinatorics/SimpleGraph/Triangle` by Yaël Dillies and Bhavik Mehta. {prf:ref}`cor-locally-linear-few-edges` is not stated there.
