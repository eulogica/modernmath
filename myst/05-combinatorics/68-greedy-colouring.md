(sec-greedy-colouring)=
# Greedy colouring

The simplest way to colour a graph is to go through its vertices one after the other and to give each vertex the least
colour that does not occur among its neighbours that have been coloured before. How many colours this greedy method
uses depends on the order of the vertices, and a good order gives good upper bounds for the chromatic number.

Consider for example a path with four vertices $a$, $b$, $c$, $d$ in this order along the path. If we colour them in
the order $a,b,c,d$, they receive the colours $1,2,1,2$. If we colour them in the order $a,d,b,c$, then $a$ and $d$
receive the colour $1$, and $b$ receives the colour $2$. The vertex $c$ has the neighbours $b$ and $d$ with the
colours $2$ and $1$, and so it receives the colour $3$. In the second order the greedy method uses three colours,
although two are enough.

This page contains the following statements.

* {prf:ref}`def-greedy-colouring`: the greedy colouring for an order of the vertices.
* {prf:ref}`prop-greedy-colouring`: the number of its colours, the bound $\chi\leq\Delta+1$, and good orders.
* {prf:ref}`ex-greedy-colouring-bad-order`: a bad order for a bipartite graph.
* {prf:ref}`thm-colouring-number`: a bound by the minimum degrees of the subgraphs.
* {prf:ref}`thm-brooks`: Brooks's theorem.
* {prf:ref}`prop-chromatic-number-edges`: the chromatic number and the number of edges.
* {prf:ref}`thm-nordhaus-gaddum`: the chromatic numbers of a graph and of its complement.
* {prf:ref}`thm-mycielski-construction`: graphs without triangles and with large chromatic number.
* {prf:ref}`thm-gallai-roy`: the chromatic number and directed paths.
* {prf:ref}`cor-tournament-hamiltonian-path`: every tournament has a directed path through all its vertices.
* {prf:ref}`def-fractional-chromatic-number`: colouring as an integer program, and the fractional chromatic
  number.
* {prf:ref}`prop-fractional-chromatic-number`: bounds for the fractional chromatic number, and its value
  for odd cycles.
* {prf:ref}`thm-interval-graphs`: colourings of interval graphs.

All graphs on this page are finite. Colourings and the chromatic number $\chi(G)$ are defined in
{prf:ref}`def-graph-colouring`, degrees in {prf:ref}`def-vertex-degree`, and the numbers $\omega(G)$ and
$\alpha(G)$ in {prf:ref}`def-graph-clique`.

:::{prf:definition} Greedy colouring
:label: def-greedy-colouring

Let $G$ be a graph, and let $v_1,\dots,v_n$ be its vertices in some order. The *greedy colouring* of $G$ for this
order is the map $c$ from $V(G)$ to the positive integers that is defined recursively as follows: $c(v_i)$ is the
least positive integer that is different from $c(v_j)$ for all $j<i$ such that $v_j$ and $v_i$ are adjacent.
:::

:::{prf:proposition} Number of colours of a greedy colouring
:label: prop-greedy-colouring

Let $G$ be a graph with $n\geq1$ vertices.

1. The greedy colouring for the order $v_1,\dots,v_n$ is a colouring of $G$. If every vertex $v_i$ has at most $k$
   neighbours $v_j$ with $j<i$, it has values in $\{1,\dots,k+1\}$. In particular $\chi(G)\leq\Delta(G)+1$.
1. For some order of the vertices the greedy colouring uses exactly $\chi(G)$ colours.
:::

:::{prf:proof}
(1) Let $v_j$ and $v_i$ be adjacent with $j<i$. Then $c(v_i)\neq c(v_j)$ by the definition. If $v_i$ has at most $k$
neighbours that precede it, one of the numbers $1,\dots,k+1$ does not occur among their colours, and so
$c(v_i)\leq k+1$. For $k=\Delta(G)$ the condition holds for every order.

(2) Let $f$ be a colouring of $G$ with colours in $\{1,\dots,\chi(G)\}$. We order the vertices such that
$f(v_1)\leq f(v_2)\leq\dots\leq f(v_n)$, and show by induction on $i$ that $c(v_i)\leq f(v_i)$. Let $v_j$ be a
neighbour of $v_i$ with $j<i$. Then $f(v_j)\neq f(v_i)$, so $f(v_j)<f(v_i)$, and by induction
$c(v_j)\leq f(v_j)<f(v_i)$. So the colour $f(v_i)$ does not occur among the colours of these neighbours, and
$c(v_i)\leq f(v_i)$. Hence $c$ has values in $\{1,\dots,\chi(G)\}$, and it uses all these colours by the definition of
$\chi(G)$.
:::

:::{prf:example} A bad order for a bipartite graph
:label: ex-greedy-colouring-bad-order

Let $n\geq2$, and let $G$ be the bipartite graph with the classes $\{a_1,\dots,a_n\}$ and $\{b_1,\dots,b_n\}$ in which
$a_i$ and $b_j$ are adjacent if $i\neq j$. Then $\chi(G)=2$. But for the order $a_1,b_1,a_2,b_2,\dots,a_n,b_n$ the
greedy colouring uses $n$ colours. Indeed, $a_i$ and $b_i$ receive the colour $i$: by induction the colours of the
neighbours of $a_i$ that precede it are those of $b_1,\dots,b_{i-1}$, which are $1,\dots,i-1$, and the same holds for
$b_i$.
:::

:::{prf:theorem} Minimum degrees of subgraphs and colourings
:label: thm-colouring-number

Let $G$ be a graph with at least one vertex, and let $k\in\mathbb{N}$. The following are equivalent.

1. Every subgraph of $G$ with at least one vertex has a vertex of degree at most $k$ in this subgraph.
1. There is an order $v_1,\dots,v_n$ of the vertices of $G$ such that every $v_i$ has at most $k$ neighbours $v_j$
   with $j<i$.

If they hold, then $\chi(G)\leq k+1$. So

$$
\chi(G)\leq1+\max\{\delta(H):H\text{ is a subgraph of }G\text{ with at least one vertex}\}.
$$
:::

:::{prf:proof}
(1) implies (2): Let $n$ be the number of vertices of $G$. We choose the vertices in the order
$v_n,v_{n-1},\dots,v_1$. If $v_n,\dots,v_{i+1}$ have been chosen, let $v_i$ be a vertex of degree at most $k$ in
$G-\{v_n,\dots,v_{i+1}\}$. Its neighbours $v_j$ with $j<i$ are its neighbours in this graph, so there are at most $k$
of them.

(2) implies (1): Let $H$ be a subgraph with at least one vertex, and let $v_i$ be the vertex of $H$ with the largest
index. All its neighbours in $H$ have smaller indices, so there are at most $k$ of them.

If (2) holds, then $\chi(G)\leq k+1$ by {prf:ref}`prop-greedy-colouring`. The last assertion follows, since (1)
holds if $k$ is the maximum on the right.
:::

The least $k$ with these properties is called the *degeneracy* of $G$. For example, a forest with at least one
edge has degeneracy $1$, because every tree with more than one vertex has a vertex of degree $1$. So we obtain again
that forests are $2$-colourable.

:::{prf:theorem} Brooks's theorem
:label: thm-brooks

Let $G$ be a connected graph. If $G$ is neither a complete graph nor a cycle of odd length, then $\chi(G)\leq\Delta(G)$.
:::

:::{prf:proof}
Let $\Delta=\Delta(G)$. A connected graph with $\Delta\leq1$ is complete. Let $\Delta=2$. If $G$ contains a cycle $C$
of odd length, no vertex of $C$ has a neighbour outside $C$ or a further neighbour on $C$. Since $G$ is connected,
$G=C$, which is excluded. So $G$ is bipartite by {prf:ref}`thm-bipartite-odd-cycles`, and $\chi(G)\leq2$. From now
on let $\Delta\geq3$.

We use the following remark. Let $H$ be a connected graph with $\Delta(H)\leq\Delta$, and let $r$ be a vertex of $H$.
We order the vertices of $H$ such that their distances from $r$ do not increase, so that $r$ is the last one. Every
vertex $v\neq r$ has a neighbour that is closer to $r$ and therefore comes later. So at most $\Delta-1$ neighbours of
$v$ precede it, and $v$ receives a colour in $\{1,\dots,\Delta\}$ in the greedy colouring. Hence $H$ has a
$\Delta$-colouring if $d_H(r)<\Delta$.

So we may assume that every vertex of $G$ has degree $\Delta$.

*First case: $G$ has a cut vertex $x$.* Let $C$ be the vertex set of a component of $G-x$, and let
$G_1=G[C\cup\{x\}]$ and $G_2=G[V(G)\setminus C]$. Both graphs are connected, and $x$ has a neighbour in $C$ and one
outside $C$. So the degree of $x$ is less than $\Delta$ in both of them, and by the remark both have a
$\Delta$-colouring. By permuting the colours of one of them we achieve that $x$ has the same colour in both. Then they
form a colouring of $G$, because there is no edge between $C$ and $V(G)\setminus(C\cup\{x\})$.

*Second case: $G$ has no cut vertex.* We show that there are vertices $x$, $y$, $z$ such that $y$ and $z$ are
neighbours of $x$ that are different and not adjacent, and such that $G-\{y,z\}$ is connected. Then we order the
vertices of $G$ as follows: first $y$ and $z$, and then the vertices of $G-\{y,z\}$ such that their distances from $x$
in this graph do not increase. In the greedy colouring $y$ and $z$ receive the colour $1$. As in the remark, all the
other vertices except $x$ receive colours in $\{1,\dots,\Delta\}$. The $\Delta$ neighbours of $x$ have at most
$\Delta-1$ different colours, since $y$ and $z$ have the same one. So $x$ also receives a colour in
$\{1,\dots,\Delta\}$.

Suppose first that $G-v$ has no cut vertex for any vertex $v$. Then $G-\{y,z\}$ is connected for any two vertices $y$
and $z$. Since $G$ is connected and not complete, there are two vertices $y$ and $z$ with distance $2$. We take for
$x$ a common neighbour of them.

Suppose now that there is a vertex $x$ such that $H=G-x$ has a cut vertex. The graph $H$ is connected, because $x$ is
not a cut vertex of $G$. We show the following. If $w$ is a cut vertex of $H$ and $C$ is the vertex set of a component
of $H-w$, then there is a neighbour $y\in C$ of $x$ such that $H-y$ is connected. For this we consider all pairs
$(w',C')$ of a cut vertex $w'$ of $H$ and the vertex set $C'$ of a component of $H-w'$ with $C'\subseteq C$, and
choose one for which $C'$ has the least number of elements. Suppose that some $u\in C'$ is a cut vertex of $H$. The
graph $H[V(H)\setminus C']$ is connected, because all the components of $H-w'$ have a neighbour of $w'$. So it is
contained in one component of $H-u$. The vertex set of another component of $H-u$ is contained in $C'\setminus\{u\}$,
which contradicts the choice of $(w',C')$. Hence no vertex in $C'$ is a cut vertex of $H$. Since $w'$ is not a cut
vertex of $G$, the graph $G-w'$ is connected, and by {prf:ref}`prop-connected-boundary` it has an edge with
exactly one end in $C'$. Its other end is $x$, because $C'$ is the vertex set of a component of $G-w'-x$. So $x$ has a
neighbour $y$ in $C'$, and $H-y$ is connected.

Let $w$ be a cut vertex of $H$, and let $C$ and $D$ be the vertex sets of two components of $H-w$. We choose $y\in C$
and $z\in D$ as above. They are neighbours of $x$, and they are not adjacent. We show that every vertex $u$ of
$H-\{y,z\}$ different from $w$ is joined to $w$ in this graph. If $u\in C$, there is a path from $u$ to $w$ in the
connected graph $H-y$. All its vertices before $w$ belong to $C$, so it does not contain $z$. If $u\notin C$, there is
a path from $u$ to $w$ in the connected graph $H-z$. Its vertices before $w$ do not belong to $C$, so it does not
contain $y$. Hence $H-\{y,z\}$ is connected. Since $d(x)=\Delta\geq3$, the vertex $x$ has a neighbour in $H-\{y,z\}$,
and so $G-\{y,z\}$ is connected.
:::

For a complete graph with $n\geq1$ vertices we have $\chi=n=\Delta+1$, and for a cycle of odd length
$\chi=3=\Delta+1$. So the theorem describes all connected graphs for which the bound $\chi\leq\Delta+1$ is attained.

:::{prf:proposition} Chromatic number and number of edges
:label: prop-chromatic-number-edges

Let $G$ be a graph with $n\geq1$ vertices and $m$ edges.

1. We have $m\geq\binom{\chi(G)}2$, and so $\chi(G)\leq\frac12+\sqrt{2m+\frac14}$.
1. We have $2m<n^2$ and $\chi(G)\geq\dfrac{n^2}{n^2-2m}$.
:::

:::{prf:proof}
Let $k=\chi(G)$, and let $V_1,\dots,V_k$ be the classes of a colouring with $k$ colours.

(1) For $i\neq j$ there is an edge between $V_i$ and $V_j$, because otherwise we could give the same colour to all the
elements of $V_i\cup V_j$. So $m\geq\binom k2$. This means that $(k-\frac12)^2\leq2m+\frac14$.

(2) The number of pairs $(u,v)\in V(G)\times V(G)$ with $u$ and $v$ not adjacent is $n^2-2m$. It is at least $n$,
because of the pairs $(v,v)$. All pairs of elements of the same class belong to them, so

$$
n^2-2m\geq\sum_{i=1}^k|V_i|^2\geq\frac1k\Bigl(\sum_{i=1}^k|V_i|\Bigr)^2=\frac{n^2}k
$$

by the Cauchy–Schwarz inequality.
:::

:::{prf:theorem} Nordhaus–Gaddum theorem
:label: thm-nordhaus-gaddum

Let $G$ be a graph with $n\geq1$ vertices. Then

$$
2\sqrt n\leq\chi(G)+\chi(\overline G)\leq n+1\qquad\text{and}\qquad n\leq\chi(G)\,\chi(\overline G)\leq\Bigl(\frac{n+1}2\Bigr)^2.
$$
:::

:::{prf:proof}
Let $c$ and $\overline c$ be colourings of $G$ and $\overline G$ with $\chi(G)$ and $\chi(\overline G)$ colours. Any
two different vertices are adjacent in $G$ or in $\overline G$, so they have different values under the map
$v\mapsto(c(v),\overline c(v))$. Hence $n\leq\chi(G)\,\chi(\overline G)$. By the inequality of the arithmetic and the
geometric mean

$$
\chi(G)\,\chi(\overline G)\leq\Bigl(\frac{\chi(G)+\chi(\overline G)}2\Bigr)^2 .
$$

This gives the lower bound for the sum, and it gives the upper bound for the product if the upper bound for the sum is
known.

Let $k$ and $\ell$ be the largest minimum degrees of the subgraphs of $G$ and $\overline G$ with at least one vertex.
By {prf:ref}`thm-colouring-number` we have $\chi(G)\leq k+1$ and $\chi(\overline G)\leq\ell+1$. So it suffices to
show that $k+\ell\leq n-1$. Suppose that $k+\ell\geq n$. Let $H$ be a subgraph of $G$ with $\delta(H)=k$, and let $H'$
be a subgraph of $\overline G$ with $\delta(H')=\ell$. They have at least $k+1$ and $\ell+1$ vertices. Since
$k+\ell+2>n$, they have a common vertex $v$. It has degree at least $k$ in $G$ and at least $\ell$ in $\overline G$.
But the sum of its degrees in $G$ and $\overline G$ is $n-1$. This is a contradiction.
:::

The bound $n+1$ is attained for a complete graph. The lower bounds are attained for $n=q^2$: let the vertex set be
divided into $q$ classes with $q$ elements, and let two vertices be adjacent if they belong to different classes. Then
$\chi(G)=q$, and $\overline G$ consists of $q$ complete graphs with $q$ vertices, so $\chi(\overline G)=q$.

:::{prf:theorem} Mycielski's construction
:label: thm-mycielski-construction

Let $G$ be a graph with the vertices $v_1,\dots,v_n$. Let $M(G)$ be the graph with the vertices
$v_1,\dots,v_n,u_1,\dots,u_n,w$ whose edges are the edges of $G$, the edges $u_iv_j$ for all $i$ and $j$ such that
$v_i$ and $v_j$ are adjacent in $G$, and the edges $u_iw$ for $1\leq i\leq n$.

1. We have $\chi(M(G))=\chi(G)+1$.
1. If $G$ has no triangles, then $M(G)$ has no triangles.

So for every $k\geq1$ there is a graph without triangles whose chromatic number is $k$.
:::

:::{prf:proof}
(1) Let $c$ be a colouring of $G$ with the colours $1,\dots,\chi(G)$. We give $u_i$ the colour $c(v_i)$ and $w$ the
colour $\chi(G)+1$. This is a colouring of $M(G)$. So $\chi(M(G))\leq\chi(G)+1$.

Conversely, let $c$ be a colouring of $M(G)$ with the colours $1,\dots,k$, where $k=\chi(M(G))$. We may assume that
$c(w)=k$. Then $c(u_i)<k$ for every $i$. We define $c'(v_i)=c(v_i)$ if $c(v_i)<k$, and $c'(v_i)=c(u_i)$ if $c(v_i)=k$.
Let $v_i$ and $v_j$ be adjacent. Then at most one of them has the colour $k$ under $c$. If none has it,
$c'(v_i)\neq c'(v_j)$. If $c(v_i)=k$, then $c'(v_i)=c(u_i)\neq c(v_j)=c'(v_j)$, because $u_i$ and $v_j$ are adjacent.
So $c'$ is a colouring of $G$ with the colours $1,\dots,k-1$, and $\chi(G)\leq k-1$.

(2) The vertices $u_1,\dots,u_n$ are pairwise not adjacent, and $w$ is adjacent only to them. So a triangle in $M(G)$
does not contain $w$, and it contains at most one $u_i$. If it consists of $u_i$, $v_j$, and $v_l$, then $v_i$, $v_j$,
and $v_l$ form a triangle in $G$. Otherwise it is a triangle of $G$.

A graph with one vertex has no triangles and chromatic number $1$. By applying the construction $k-1$ times we obtain
the last assertion.
:::

If $G$ consists of two vertices and one edge, $M(G)$ is a cycle of length $5$. If we apply the construction to this
cycle, we obtain a graph with $11$ vertices without triangles whose chromatic number is $4$.

:::{prf:theorem} Gallai–Roy theorem
:label: thm-gallai-roy

Let $G$ be a graph with at least one vertex. An *orientation* of $G$ is a set $D$ of pairs of vertices that
contains exactly one of the pairs $(u,v)$ and $(v,u)$ for every edge $uv$ of $G$, and no other pairs. A *directed
path* of $D$ is a path $(v_1,\dots,v_l)$ in $G$ with $(v_i,v_{i+1})\in D$ for $1\leq i<l$.

1. Every orientation of $G$ has a directed path with at least $\chi(G)$ vertices.
1. There is an orientation of $G$ in which no directed path has more than $\chi(G)$ vertices.
:::

:::{prf:proof}
(1) Let $D$ be an orientation, and let $F$ be a subset of $D$ that does not contain all the pairs
$(v_1,v_2),\dots,(v_{l-1},v_l),(v_l,v_1)$ of a directed cycle and that has the largest possible number of elements.
For every vertex $v$ let $c(v)$ be the largest number of vertices of a directed path with pairs in $F$ that ends in
$v$. We show that $c$ is a colouring of $G$. Since all values of $c$ are at most the largest number of vertices of a
directed path of $D$, this proves (1).

Let $(u,v)\in F$. A directed path with pairs in $F$ that ends in $u$ does not contain $v$, because there is no
directed cycle in $F$. So we can extend it by $v$, and $c(v)>c(u)$. It follows that $c(v)>c(u)$ whenever there is a
directed path with pairs in $F$ from $u$ to $v\neq u$. Let $(u,v)\in D\setminus F$. By the choice of $F$ there is a
directed cycle with pairs in $F\cup\{(u,v)\}$, and it contains the pair $(u,v)$. So there is a directed path with
pairs in $F$ from $v$ to $u$, and $c(u)>c(v)$. In both cases $c(u)\neq c(v)$.

(2) Let $c$ be a colouring of $G$ with the colours $1,\dots,\chi(G)$. Let $D$ be the set of all pairs $(u,v)$ of
adjacent vertices with $c(u)<c(v)$. This is an orientation, and the colours increase along every directed path.
:::

:::{prf:corollary} Directed paths in tournaments
:label: cor-tournament-hamiltonian-path

Every orientation of a complete graph with $n\geq1$ vertices has a directed path that contains all the vertices.
:::

:::{prf:proof}
The chromatic number of the graph is $n$. So there is a directed path with $n$ vertices by {prf:ref}`thm-gallai-roy`.
:::

An orientation of a complete graph is called a *tournament*. If each of $n$ players has played once against each
of the others and no game was drawn, the players can be arranged in a list such that everyone has won against the next
one.

:::{prf:definition} Fractional chromatic number
:label: def-fractional-chromatic-number

Let $G$ be a graph, and let $\mathcal{I}$ be the set of its independent sets. A *fractional colouring* of $G$ is
a family $(x_S)_{S\in\mathcal{I}}$ of real numbers $x_S\geq0$ such that

$$
\sum_{S\in\mathcal{I},\,v\in S}x_S\geq1\qquad\text{for every vertex }v.
$$

The *fractional chromatic number* $\chi_f(G)$ of $G$ is the least value of $\sum_{S\in\mathcal{I}}x_S$ for a
fractional colouring of $G$.
:::

There is a least value: we obtain a fractional colouring with $x_S\leq1$ for all $S$ if we replace $x_S$ by
$\min\{x_S,1\}$, and so it suffices to consider the fractional colourings in the compact set $[0,1]^{\mathcal{I}}$.

:::{prf:proposition} Colouring as an integer program
:label: prop-fractional-chromatic-number

Let $G$ be a graph with $n\geq1$ vertices.

1. The chromatic number $\chi(G)$ is the least value of $\sum_{S}x_S$ for the fractional colourings of $G$ for
   which all the $x_S$ are integers.
1. If $y_v\geq0$ are real numbers, for $v\in V(G)$, with $\sum_{v\in S}y_v\leq1$ for every independent set $S$,
   then $\sum_vy_v\leq\chi_f(G)$.
1. We have

$$
  \max\Bigl\{\omega(G),\frac n{\alpha(G)}\Bigr\}\leq\chi_f(G)\leq\chi(G).
$$

1. If $G$ is a cycle of length $2k+1$ with $k\geq1$, then $\chi_f(G)=2+\dfrac1k$.
:::

:::{prf:proof}
(1) If $V_1,\dots,V_k$ are the classes of a colouring with $k=\chi(G)$ colours, they are different and not empty, and
we can take $x_S=1$ for these sets and $x_S=0$ for the other ones. Conversely, let $(x_S)$ be a fractional colouring
whose values are integers. Then every vertex belongs to a set $S$ with $x_S\geq1$. Let $S_1,\dots,S_l$ be the sets
with $x_S\geq1$. If we give every vertex $v$ the least $i$ with $v\in S_i$ as its colour, we obtain a colouring. So
$\chi(G)\leq l\leq\sum_Sx_S$.

(2) For every fractional colouring $(x_S)$ we have

$$
\sum_vy_v\leq\sum_vy_v\sum_{S\ni v}x_S=\sum_Sx_S\sum_{v\in S}y_v\leq\sum_Sx_S.
$$

(3) The second inequality follows from (1). For the first one we apply (2). Let $K$ be a clique with $\omega(G)$
elements, and let $y_v=1$ for $v\in K$ and $y_v=0$ otherwise. Since an independent set contains at most one element of
$K$, we obtain $\omega(G)\leq\chi_f(G)$. With $y_v=1/\alpha(G)$ for all $v$ we obtain $n/\alpha(G)\leq\chi_f(G)$.

(4) Let the vertices be the elements of $\mathbb{Z}/(2k+1)$, where $i$ and $i+1$ are adjacent. An independent set $S$
and the set $S+1$ have no common element, so $2|S|\leq2k+1$ and $|S|\leq k$. By (3) we have $\chi_f(G)\geq(2k+1)/k$.
The $2k+1$ sets $S_i=\{i,i+2,\dots,i+2(k-1)\}$ are independent, since the difference of two of their elements is one
of $\pm2,\pm4,\dots,\pm2(k-1)$, and it is not $\pm1$. They are different, because $i$ is the only element $j$ of $S_i$
with $j-2\notin S_i$, and every vertex belongs to exactly $k$ of them. So $x_{S_i}=1/k$, and $x_S=0$ for the other
sets, is a fractional colouring, with the sum $(2k+1)/k$.
:::

For example, a cycle of length $5$ has $\omega=2$, $\chi_f=\frac52$, and $\chi=3$.

:::{prf:theorem} Colourings of interval graphs
:label: thm-interval-graphs

Let $G$ be a graph with $n\geq1$ vertices, and suppose that there are intervals $I_v=[a_v,b_v]$ of real numbers with
$a_v\leq b_v$, for $v\in V(G)$, such that two different vertices $u$ and $v$ are adjacent if and only if
$I_u\cap I_v\neq\emptyset$. Let $v_1,\dots,v_n$ be the vertices in an order with
$a_{v_1}\leq a_{v_2}\leq\dots\leq a_{v_n}$. Then the greedy colouring for this order uses exactly $\omega(G)$ colours.
In particular $\chi(G)=\omega(G)$.
:::

:::{prf:proof}
Let $v_j$ be a neighbour of $v_i$ with $j<i$. Then $a_{v_j}\leq a_{v_i}\leq b_{v_j}$, since the two intervals have a
common point. So $a_{v_i}$ belongs to the intervals of $v_i$ and of all its neighbours $v_j$ with $j<i$. Hence these
vertices form a clique, and there are at most $\omega(G)-1$ such neighbours. By
{prf:ref}`prop-greedy-colouring` the greedy colouring uses at most $\omega(G)$ colours. On the other hand
$\chi(G)\geq\omega(G)$.
:::

If the intervals are the times of lectures, $\omega(G)$ is the largest number of lectures that take place at the same
time. So this number of rooms is sufficient, and the rooms can be assigned in the order in which the lectures begin.

% history

Brooks proved his theorem in 1941 (Theorem 5.2.4 of {cite}`Diestel2025`). His own proof exchanges
colours in a greedy colouring (Chapter 4, Section 4.1 of {cite}`HandbookCombinatorics1995`). The
proof with a suitable order of the vertices is from a paper of Lovász of 1975. He remarks that
Ponstein had used a related idea in 1969 (pp. 269–270 of {cite}`Lovasz1975`). Instead of blocks we
use here components with the least number of vertices. The bound in {prf:ref}`thm-colouring-number`
was found by Szekeres and Wilf in 1968 (Chapter 4, Section 4.2 of
{cite}`HandbookCombinatorics1995`).

{prf:ref}`thm-nordhaus-gaddum` is named after Nordhaus and Gaddum, whose paper appeared in 1956.
There are many similar theorems for other numbers that belong to a graph and its complement
(Section 1 of {cite}`FurediKostochkaSkrekovskiStiebitzWest2005`). The lower bound for the product is
older. It is a special case of a theorem of Zykov, from 1949, on the union of several graphs
(Chapter 2, §1, Theorem 2, of {cite}`Zykov1949`). Mycielski found his construction in 1955.
Before him Descartes and Zykov had constructed graphs without triangles whose chromatic number is
arbitrarily large (Chapter 4, Section 2 of {cite}`HandbookCombinatorics1995`; Chapter 3, §3,
Theorem 8, of {cite}`Zykov1949`).

Roy proved both parts of {prf:ref}`thm-gallai-roy` in 1967. The first one had been conjectured by
Berge, and Vitaver had proved it in 1962 for orientations without directed cycles (pp. 129–132 of
{cite}`Roy1967`). Gallai's paper with the same theorem appeared in 1968 (Chapter 1, Section 4 of
{cite}`HandbookCombinatorics1995`). {prf:ref}`cor-tournament-hamiltonian-path` was proved by Rédei
in 1934 (Chapter 1, Section 3.1 of {cite}`HandbookCombinatorics1995`). Fractional colourings were
introduced in 1973, in connection with the four colour problem (Section 1 of
{cite}`DvorakSereniVolec2014`).

To decide whether a graph is $3$-colourable is an NP-complete problem (Section 7.1, after
Theorem 7.2, of {cite}`Schrijver2017`). So no method is known that finds a good order of the
vertices quickly for every graph.

% formalisation-note

In Tau Ceti, by the Tau Ceti contributors, the folder `TauCeti/Combinatorics/SimpleGraph/Coloring` contains the
bound by the degrees of the subgraphs in `Degeneracy.lean`, the inequalities for a graph and its complement in
`Compl.lean`, Mycielski's construction in `Mycielskian.lean`, the Gallai–Roy theorem in
`Orientation.lean`, and fractional colourings in the folder `Fractional`. The equation for interval graphs
is a special case of a theorem in `TauCeti/Combinatorics/SimpleGraph/Perfect/Comparability.lean`. The bound in
{prf:ref}`prop-chromatic-number-edges`(2) follows from Turán's theorem, which is in Mathlib in the file
`Mathlib/Combinatorics/SimpleGraph/Extremal/Turan.lean` by Jeremy Tan. Brooks's theorem was not found in Tau Ceti
or in Mathlib at the commits to which the links of this page refer.
