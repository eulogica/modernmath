(sec-andrasfai-erdos-sos-theorem)=
# The Andrásfai–Erdős–Sós theorem

A graph without triangles can have a large chromatic number, so a graph without a clique with $r+1$ elements need not
be $r$-colourable. The graphs without such a clique that have the largest number of edges are $r$-colourable by
Turán's theorem. The Andrásfai–Erdős–Sós theorem says that a large minimum degree is enough: if a graph with $n$
vertices has no clique with $r+1$ elements and every vertex has more than $\frac{3r-4}{3r-1}\,n$ neighbours, the graph
is $r$-colourable. For $r=2$ this says that a graph without triangles in which every vertex has more than
$\frac{2}{5}n$ neighbours is bipartite. The cycle with five vertices shows that the number $\frac25$ cannot be
replaced by a smaller one.

This page contains the following statements.

* {prf:ref}`def-maximal-clique-free-graph`: maximal graphs without a clique with $m$ elements.
* {prf:ref}`def-five-wheel-like`: five-wheel-like configurations.
* {prf:ref}`prop-five-wheel-like-existence`: they exist in maximal graphs that are not complete
  multipartite.
* {prf:ref}`prop-five-wheel-like-colouring`: colourings and five-wheel-like configurations.
* {prf:ref}`prop-five-wheel-like-degree`: five-wheel-like configurations and the minimum degree.
* {prf:ref}`thm-andrasfai-erdos-sos`: the Andrásfai–Erdős–Sós theorem.
* {prf:ref}`prop-andrasfai-erdos-sos-sharp`: the bound cannot be improved.

Graphs are defined in {prf:ref}`def-graph`, and colourings in {prf:ref}`def-graph-colouring`. The proof
looks at a configuration of vertices that is contained in every graph without a clique with $r+1$ elements that is maximal
with this property and that is not $r$-colourable.

:::{prf:definition} Maximal graph without a clique
:label: def-maximal-clique-free-graph

Let $m\geq2$. A graph $G$ is *maximal without a clique with $m$ elements* if it has no clique with $m$ elements
and if $G+vw$ has a clique with $m$ elements for all different vertices $v$ and $w$ that are not adjacent in $G$.
:::

If $G$ is a finite graph without a clique with $m$ elements, we can add edges to $G$ as long as no clique with $m$
elements arises. So $G$ is a spanning subgraph of a graph that is maximal without a clique with $m$ elements.

:::{prf:definition} Five-wheel-like configuration
:label: def-five-wheel-like

Let $G$ be a graph, and let $r\geq2$ and $k\geq0$ be integers. A *five-wheel-like configuration* of type $(r,k)$
in $G$ consists of vertices $v$, $w_1$, and $w_2$ and of cliques $Q_1$ and $Q_2$ with $r-1$ elements such that the
following conditions hold.

1. The vertices $w_1$ and $w_2$ are adjacent, and $v$ is different from $w_1$ and $w_2$ and not adjacent to them.
1. The vertex $v$ is adjacent to every element of $Q_1\cup Q_2$, the vertex $w_1$ is adjacent to every element of
   $Q_1$, and $w_2$ is adjacent to every element of $Q_2$.
1. The set $Q_1\cap Q_2$ has $k$ elements.
:::

The three vertices do not belong to $Q_1\cup Q_2$: a vertex is not adjacent to itself, so $v\notin Q_1\cup Q_2$, and
$w_1,w_2\notin Q_1\cup Q_2$ because $v$ is not adjacent to $w_1$ and $w_2$. A configuration of type $(2,0)$ consists
of the five vertices of a cycle, in which $v$ is opposite to the edge $w_1w_2$. For $r=3$ and $k=1$ the vertices are
those of a cycle with five vertices and one more vertex that is adjacent to all of them, which is a wheel with five
spokes.

If $G$ has no clique with $r+1$ elements, then $Q_1\neq Q_2$ and therefore $k\leq r-2$. Otherwise
$Q_1\cup\{w_1,w_2\}$ would be a clique with $r+1$ elements.

:::{prf:proposition} Existence of five-wheel-like configurations
:label: prop-five-wheel-like-existence

Let $r\geq2$, and let $G$ be a graph that is maximal without a clique with $r+1$ elements. If $G$ is not a complete
multipartite graph, then there is a five-wheel-like configuration of type $(r,k)$ in $G$ for some $k\leq r-2$.
:::

:::{prf:proof}
We write $u\sim v$ if $u=v$ or if $u$ and $v$ are not adjacent. If this relation is transitive, it is an equivalence
relation, and $G$ is the complete multipartite graph whose parts are the classes. So it is not transitive, and there are
vertices $v$,
$w_1$, and $w_2$ such that $w_1$ and $w_2$ are adjacent and $v$ is different from $w_1$ and $w_2$ and not adjacent to
them. Let $i\in\{1,2\}$. By assumption $G+vw_i$ has a clique with $r+1$ elements. It contains $v$ and $w_i$, because
it is not a clique of $G$. Let $Q_i$ be the set of its other elements. It is a clique of $G$ with $r-1$ elements, and
$v$ and $w_i$ are adjacent to all its elements in $G$. So we have a configuration of type $(r,k)$ with
$k=|Q_1\cap Q_2|$, and $k\leq r-2$ because $G$ has no clique with $r+1$ elements.
:::

:::{prf:proposition} Colourings and five-wheel-like configurations
:label: prop-five-wheel-like-colouring

Let $r\geq2$ and let $G$ be a graph.

1. If there is a five-wheel-like configuration of type $(r,k)$ in $G$ for some $k$, then $G$ is not $r$-colourable.
1. If $G$ is maximal without a clique with $r+1$ elements, then $G$ is $r$-colourable if and only if $G$ is a
   complete multipartite graph.
:::

:::{prf:proof}
(1) Let $c$ be an $r$-colouring of $G$, and let $v$, $w_1$, $w_2$, $Q_1$, and $Q_2$ be a configuration of type
$(r,k)$. Let $i\in\{1,2\}$. The $r-1$ elements of $Q_i$ have different colours. The vertices $v$ and $w_i$ are
adjacent to all of them, so both have the one colour that does not occur in $Q_i$. So $c(w_1)=c(v)=c(w_2)$, but $w_1$
and $w_2$ are adjacent, a contradiction.

(2) If $G$ is not a complete multipartite graph, then it is not $r$-colourable by (1) and
{prf:ref}`prop-five-wheel-like-existence`. If $G$ is a complete multipartite graph, at most $r$ of its parts
are not empty, because a set that contains one element of every nonempty part is a clique. If we give the elements of
each part the same colour, and elements of different parts different colours, we get an $r$-colouring.
:::

:::{prf:proposition} Five-wheel-like configurations and the minimum degree
:label: prop-five-wheel-like-degree

Let $r\geq2$ and $k\geq0$, and let $G$ be a graph with $n$ vertices that has no clique with $r+1$ elements. Suppose
that there is a five-wheel-like configuration of type $(r,k)$ in $G$ and that there is none of type $(r,k+1)$. Then

$$
\delta(G)\leq\frac{2r+k-2}{2r+k+1}\,n.
$$
:::

:::{prf:proof}
Let $v$, $w_1$, $w_2$, $Q_1$, and $Q_2$ be a configuration of type $(r,k)$, and let
$W=\{v,w_1,w_2\}\cup Q_1\cup Q_2$. This set has $p=3+2(r-1)-k=2r+1-k$ elements. Let $X$ be the set of the vertices of
$G$ that are adjacent to every element of $Q_1\cap Q_2$. We estimate the number of neighbours in $W$ of a vertex $x$
of $G$.

If $x\notin X$, some element of $W$ is not adjacent to $x$, so $x$ has at most $p-1$ neighbours in $W$.

Let $x\in X$. We claim that $x$ has at most $p-3$ neighbours in $W$. Let $M$ be the set of the elements of $W$ that
are not neighbours of $x$. If $x\in W$, then $x\in M$. The sets

$$
Q_1\cup\{v\},\quad Q_1\cup\{w_1\},\quad Q_2\cup\{v\},\quad Q_2\cup\{w_2\}
$$

are cliques with $r$ elements. Since $G$ has no clique with $r+1$ elements, $x$ is not adjacent to all the elements of
one of them, so $M$ meets each of the four sets. Moreover $M\cap Q_1\cap Q_2=\emptyset$ because $x\in X$. Put
$A_1=Q_1\setminus Q_2$ and $A_2=Q_2\setminus Q_1$. If $v\in M$, then $M$ also meets the disjoint sets
$A_1\cup\{w_1\}$ and $A_2\cup\{w_2\}$, so $|M|\geq3$.

Suppose that $v\notin M$ and $|M|\leq2$. Then $M$ meets $A_1$ and $A_2$, so $M=\{a_1,a_2\}$ with $a_1\in A_1$ and
$a_2\in A_2$. Let $Q_i'=(Q_i\setminus\{a_i\})\cup\{x\}$ for $i\in\{1,2\}$. The vertex $x$ is adjacent to $v$, $w_1$,
and $w_2$ and to all the elements of $Q_i\setminus\{a_i\}$. So $Q_1'$ and $Q_2'$ are cliques with $r-1$ elements, and
$v$, $w_1$, $w_2$, $Q_1'$, and $Q_2'$ are a five-wheel-like configuration. We have
$Q_1'\cap Q_2'=(Q_1\cap Q_2)\cup\{x\}$, because $a_1\notin Q_2$ and $a_2\notin Q_1$, and $x\notin Q_1\cap Q_2$ because
$x\in X$. So the configuration has type $(r,k+1)$, a contradiction. This proves the claim.

An element $q$ of $Q_1\cap Q_2$ is not adjacent to $n-d(q)\leq n-\delta(G)$ vertices, so
$|V(G)\setminus X|\leq k(n-\delta(G))$. We count the pairs $(z,x)$ of adjacent vertices with $z\in W$ and get

$$
p\,\delta(G)\leq\sum_{z\in W}d(z)\leq(p-1)n-2|X|\leq(p-3)n+2k\bigl(n-\delta(G)\bigr).
$$

So $(p+2k)\,\delta(G)\leq(p+2k-3)\,n$. Since $p+2k=2r+k+1$, this is the assertion.
:::

:::{prf:theorem} Andrásfai–Erdős–Sós theorem
:label: thm-andrasfai-erdos-sos

Let $r\geq2$, and let $G$ be a graph with $n\geq1$ vertices that has no clique with $r+1$ elements. If

$$
\delta(G)>\frac{3r-4}{3r-1}\,n,
$$

then $G$ is $r$-colourable.
:::

:::{prf:proof}
The graph $G$ is a spanning subgraph of a graph $G'$ that is maximal without a clique with $r+1$ elements, and
$\delta(G')\geq\delta(G)$. If $G'$ is a complete multipartite graph, then $G'$ is $r$-colourable by
{prf:ref}`prop-five-wheel-like-colouring`, so $G$ is $r$-colourable by
{prf:ref}`prop-colouring-homomorphism`.

Suppose that $G'$ is not a complete multipartite graph. By {prf:ref}`prop-five-wheel-like-existence` there is a
largest $k\leq r-2$ such that there is a five-wheel-like configuration of type $(r,k)$ in $G'$, and there is none of
type $(r,k+1)$. By {prf:ref}`prop-five-wheel-like-degree`

$$
\delta(G)\leq\delta(G')\leq\Bigl(1-\frac{3}{2r+k+1}\Bigr)n\leq\Bigl(1-\frac{3}{3r-1}\Bigr)n=\frac{3r-4}{3r-1}\,n,
$$

a contradiction.
:::

:::{prf:proposition} The bound cannot be improved
:label: prop-andrasfai-erdos-sos-sharp

Let $r\geq2$ and $m\geq1$, and let $n=(3r-1)m$. There is a graph with $n$ vertices that has no clique with $r+1$
elements, in which every vertex has degree $\frac{3r-4}{3r-1}\,n$, and that is not $r$-colourable.
:::

:::{prf:proof}
Let $V_1,\dots,V_{r-2}$ be sets with $3m$ elements and let $U_0,\dots,U_4$ be sets with $m$ elements, all of them
pairwise disjoint. Their union has $3m(r-2)+5m=n$ elements. We define a graph on it. A vertex of $V_i$ is adjacent to
the vertices that do not belong to $V_i$. A vertex of $U_j$ is adjacent to the elements of all the sets $V_i$ and to
the elements of $U_{j-1}$ and $U_{j+1}$, where the indices are read modulo $5$. Every vertex has $3m$ non-neighbours,
if we count the vertex itself. So every degree is $n-3m=(3r-4)m$.

A clique has at most one element in each set $V_i$. It has at most two elements in $U_0\cup\dots\cup U_4$, because
among three numbers modulo $5$ there are two that are equal or not consecutive. So it has at most $r$ elements.

Choose $v_i\in V_i$ for every $i$ and $u_j\in U_j$ for every $j$. The vertices $u_0,\dots,u_4$ are the vertices of a
cycle of length $5$, so by {prf:ref}`prop-chromatic-number-cycles` they have at least three different colours in
every colouring. The colours of $v_1,\dots,v_{r-2}$ are different from each other and from the colours of the $u_j$.
So every colouring uses at least $r+1$ colours.
:::

% history

Andrásfai, Erdős, and Sós proved {prf:ref}`thm-andrasfai-erdos-sos` in a paper that appeared in 1974. They state it
for graphs with chromatic number at least $r$ and without a complete subgraph with $r$ vertices, and they prove that
for every $n$ that is divisible by $3r-4$ there is only one graph for which equality holds in the bound
(Theorem 1.1 of {cite}`AndrasfaiErdosSos1974`). This is the graph of {prf:ref}`prop-andrasfai-erdos-sos-sharp`. Their
proof uses an induction on $r$. The short proof of this page is due to Brandt, who introduced the five-wheel-like graphs in 2003. He
forbids cliques with $r$ elements, so his $r$ is our $r+1$. He mentions a simpler proof in a special case that Kleitman sketched
in his review of the original paper {cite:p}`Brandt2003`.

% formalisation-note

The results of this page are formalised in Mathlib in the file
`Mathlib/Combinatorics/SimpleGraph/FiveWheelLike.lean` by John Talbot and Lian Bremner Tattersall, which
follows Brandt's proof. The cliques of a five-wheel-like configuration have $r$ elements there, so the number $r$ of
Mathlib is our $r-1$. That the bound cannot be improved is not proved there.
