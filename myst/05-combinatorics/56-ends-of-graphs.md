(sec-graph-ends)=
# Ends of graphs

An infinite graph can go to infinity in several ways. A line does so in two directions and the square grid in only one, while an infinite binary tree has as many directions as there are infinite sequences of zeros and ones. The ends of a graph make this idea precise. An end is a coherent choice, for every finite set $K$ of vertices, of one of the pieces into which the graph falls when $K$ is removed. The ends are also the classes of rays that cannot be separated by finitely many vertices. Geometric group theory uses ends for groups: the ends of a finitely generated group are the ends of its Cayley graph with respect to a finite generating set. Cayley graphs are the subject of [](#sec-cayley-graphs).

This page contains the following statements.

* {prf:ref}`def-graph-end`: the ends of a graph.
* {prf:ref}`prop-components-outside-finite-set`: the components that remain when a finite set of vertices is removed.
* {prf:ref}`cor-end-components-infinite`: ends choose infinite components.
* {prf:ref}`prop-rays-and-ends`: rays and ends.
* {prf:ref}`thm-existence-of-ends`: infinite, connected, and locally finite graphs have ends.
* {prf:ref}`thm-space-of-ends`: the topological space of the ends.
* {prf:ref}`prop-number-of-ends`: the number of ends.
* {prf:ref}`prop-ends-of-trees`: in a tree the ends correspond to the rays from a given vertex.
* {prf:ref}`ex-ends-of-graphs`: the line, the grid, the binary tree, and graphs without ends.

Graphs are defined in {prf:ref}`def-graph`. They have no loops and no multiple edges, and they may be infinite. If $K$ is a set of vertices of a graph $G$, then $G-K$ is the graph that remains when the vertices in $K$ and their edges are removed ({prf:ref}`def-subgraph`). The two vertices of an edge, and the first and the last vertex of a walk, are also called ends. On this page the word is used only for the ends of a graph, which are defined now.

(sec-ends-components)=
## Ends and infinite components

:::{prf:definition} End of a graph
:label: def-graph-end

Let $G$ be a graph. For a finite set $K$ of vertices of $G$ let $\mathcal{C}_K$ be the set of the vertex sets of the components of $G-K$ ({prf:ref}`def-connected-graph`). If $K\subseteq L$ are finite sets of vertices, then every $D\in\mathcal{C}_L$ is connected in $G-K$, so there is exactly one $C\in\mathcal{C}_K$ with $D\subseteq C$.

An *end* of $G$ is a family $e=(e(K))_K$, where $K$ runs over all finite sets of vertices of $G$, such that $e(K)\in\mathcal{C}_K$ for all $K$, and $e(L)\subseteq e(K)$ whenever $K\subseteq L$. We write $\Omega(G)$ for the set of the ends of $G$. A finite set $K$ of vertices *separates* two ends $e$ and $e'$ if $e(K)\ne e'(K)$.
:::

So $\Omega(G)$ is the inverse limit of the sets $\mathcal{C}_K$ with respect to the maps $\mathcal{C}_L\to\mathcal{C}_K$ that send $D$ to the element of $\mathcal{C}_K$ that contains $D$. The elements of $\mathcal{C}_K$ are nonempty and pairwise disjoint, and their union is the set of all vertices that do not belong to $K$. Therefore two elements of $\mathcal{C}_K$ that have a common vertex are equal, which is used many times below. For example, if $K$ separates $e$ and $e'$, then so does every finite set $L$ that contains $K$, because $e(L)$ and $e'(L)$ are subsets of the disjoint sets $e(K)$ and $e'(K)$.

:::{prf:proposition} Components outside a finite set
:label: prop-components-outside-finite-set

Let $K$ be a finite set of vertices of a graph $G$.

1. If $G$ is infinite, then $\mathcal{C}_K$ is not empty.
1. An element $C$ of $\mathcal{C}_K$ is infinite if and only if for every finite set $L$ of vertices with $K\subseteq L$ there is $D\in\mathcal{C}_L$ with $D\subseteq C$.
1. If $G$ is connected and $K$ is not empty, then every element of $\mathcal{C}_K$ contains a neighbour of an element of $K$.
1. If $G$ is connected and locally finite ({prf:ref}`def-locally-finite-graph`), then $\mathcal{C}_K$ is finite.

:::

:::{prf:proof}
(1) There is a vertex that does not belong to $K$.

(2) Let $C$ be infinite, and let $L$ be a finite set with $K\subseteq L$. There is a vertex $v\in C$ with $v\notin L$. The element $D$ of $\mathcal{C}_L$ that contains $v$ is a subset of an element of $\mathcal{C}_K$, which contains $v$ and is therefore equal to $C$. Conversely, let $C$ be finite. Then $L=K\cup C$ is a finite set, and every $D\in\mathcal{C}_L$ is nonempty and disjoint from $C$, so it is not a subset of $C$.

(3) Let $C\in\mathcal{C}_K$. Then $C$ is nonempty, and it is not the set of all vertices, because it is disjoint from $K$. By {prf:ref}`prop-connected-boundary` there is an edge $vw$ of $G$ with $v\in C$ and $w\notin C$. If $w$ did not belong to $K$, then $vw$ would be an edge of $G-K$, and $w$ would belong to $C$. So $w\in K$, and $v$ is a neighbour of $w$.

(4) If $K$ is empty, then $\mathcal{C}_K$ has one element. Otherwise choose in every element of $\mathcal{C}_K$ a neighbour of an element of $K$, by (3). Different elements of $\mathcal{C}_K$ are disjoint, so different vertices are chosen. The finitely many elements of $K$ have only finitely many neighbours, so $\mathcal{C}_K$ is finite.
:::

:::{prf:corollary} Ends choose infinite components
:label: cor-end-components-infinite

Let $e$ be an end of a graph $G$. Then $e(K)$ is infinite for every finite set $K$ of vertices of $G$. In particular a finite graph has no ends.
:::

:::{prf:proof}
For every finite set $L$ with $K\subseteq L$ we have $e(L)\in\mathcal{C}_L$ and $e(L)\subseteq e(K)$. So $e(K)$ is infinite by {prf:ref}`prop-components-outside-finite-set`(2).
:::

(sec-ends-rays)=
## Rays and the existence of ends

:::{prf:proposition} Rays and ends
:label: prop-rays-and-ends

Let $G$ be a graph.

1. Let $r=(v_n)_{n\in\mathbb{N}}$ be a ray in $G$ ({prf:ref}`def-locally-finite-graph`). For every finite set $K$ of vertices there is exactly one $e_r(K)\in\mathcal{C}_K$ that contains $v_n$ for all but finitely many $n$. The family $e_r$ is an end of $G$.
1. For rays $r$ and $s$ in $G$ the following are equivalent.
   - (a) $e_r=e_s$.
   - (b) There are infinitely many paths in $G$ ({prf:ref}`def-graph-walk`), no two of which have a common vertex, such that each of them joins a vertex of $r$ to a vertex of $s$.
   - (c) There is a ray in $G$ that has infinitely many vertices in common with $r$ and infinitely many vertices in common with $s$.
1. Every end of $G$ is of the form $e_r$ for a ray $r$ in $G$.

:::

:::{prf:proof}
(1) The vertices $v_n$ are pairwise different, so there is $m$ with $v_n\notin K$ for all $n\ge m$. Consecutive vertices are adjacent, so all $v_n$ with $n\ge m$ belong to the same element $e_r(K)$ of $\mathcal{C}_K$. No other element contains more than finitely many of the vertices $v_n$, since it is disjoint from $e_r(K)$. If $K\subseteq L$, then $e_r(K)$ and $e_r(L)$ have a common vertex. So $e_r(K)$ is the element of $\mathcal{C}_K$ that contains $e_r(L)$.

(2) Suppose that (a) holds. We choose disjoint paths $P_1,P_2,\dots$ one after the other. If $P_1,\dots,P_k$ are chosen, let $K$ be the finite set of all their vertices. The set $e_r(K)=e_s(K)$ contains a vertex of $r$ and a vertex of $s$, and there is a path in $G-K$ that joins them. Let $P_{k+1}$ be this path. It is disjoint from the paths that were chosen before, and (b) follows.

Suppose that (b) holds. If $r$ and $s$ have infinitely many common vertices, then (c) holds with the ray $r$. Otherwise we remove finitely many vertices from the beginning of $r$ and of $s$, so that $r=(r_n)$ and $s=(s_n)$ have no common vertex. Every removed vertex lies on at most one of the disjoint paths, so infinitely many of these paths still join a vertex of $r$ to a vertex of $s$. Follow such a path $P$ from its vertex on $r$ up to its first vertex on $s$, and then take only the part that starts at the last vertex on $r$ before that point. This part $Q$ of $P$ joins a vertex of $r$ to a vertex of $s$ and has no other vertices in common with $r$ and $s$. In this way we obtain pairwise disjoint paths $Q_1,Q_2,\dots$, where $Q_i$ joins $r_{a_i}$ to $s_{b_i}$. The numbers $a_i$ are pairwise different, and so are the numbers $b_i$. After passing to a subsequence we may assume that $a_1<a_2<\cdots$ and $b_1<b_2<\cdots$. Now follow $Q_1$ from $r_{a_1}$ to $s_{b_1}$, then $s$ from $s_{b_1}$ to $s_{b_2}$, then $Q_2$ backwards to $r_{a_2}$, then $r$ from $r_{a_2}$ to $r_{a_3}$, then $Q_3$ to $s_{b_3}$, and so on. No vertex occurs twice, because the parts of $r$, the parts of $s$, and the paths $Q_i$ that are used meet only in the vertices at which one of them is followed by the next. So this is a ray, and it contains all the vertices $r_{a_i}$ and $s_{b_i}$.

Suppose that (c) holds with the ray $t$, and let $K$ be a finite set of vertices. The set $e_t(K)$ contains all but finitely many vertices of $t$, and $e_r(K)$ contains all but finitely many vertices of $r$. As $r$ and $t$ have infinitely many common vertices, $e_t(K)$ and $e_r(K)$ have a common vertex, so they are equal. In the same way $e_t(K)=e_s(K)$.

(3) Let $e$ be an end of $G$, and let $D$ be the set of all vertices $d$ such that $d\in e(K)$ for every finite set $K$ of vertices with $d\notin K$. We consider two cases.

Suppose first that $D$ is infinite. We construct a ray that contains infinitely many elements of $D$. We start with an element of $D$. Suppose that we have a path whose last vertex $d$ belongs to $D$, and let $K$ be the set of its other vertices. Then $d\in e(K)$. Since $D$ is infinite, there is $d'\in D$ that does not lie on the path, and $d'\in e(K)$ as well. So $d$ and $d'$ are joined by a path all of whose vertices belong to $e(K)$. We attach it to the path that we have, and obtain a longer path, whose last vertex $d'$ belongs to $D$. In this way we get a ray $r$ with infinitely many vertices in $D$. Let $K$ be a finite set of vertices. Infinitely many vertices of $r$ belong to $D$ and not to $K$, and they belong to $e(K)$. So $e_r(K)=e(K)$.

Suppose now that $D$ is finite. For every vertex $v\notin D$ choose a finite set $K_v$ of vertices with $v\notin K_v$ and $v\notin e(K_v)$. Then no neighbour of $v$ belongs to $e(K_v)$. Choose $y\in e(D)$, and define finite sets $L_0\subseteq L_1\subseteq\cdots$ by $L_0=D\cup\{y\}$ and
$$
L_{n+1}=L_n\cup\bigcup_{v\in L_n\setminus D}K_v .
$$
We claim that no vertex $x$ belongs to $e(L_n)$ for all $n$. Suppose that $x$ does. Then $x\in e(L_0)\subseteq e(D)$, so there is a path from $x$ to $y$ all of whose vertices belong to $e(D)$. Let $n\ge0$. The path starts in $e(L_{n+1})$, and its last vertex $y\in L_0$ does not belong to $e(L_{n+1})$. Let $z$ be the first vertex of the path that does not belong to $e(L_{n+1})$. The vertex before $z$ belongs to $e(L_{n+1})$, so $z\in L_{n+1}$. Moreover $z\notin D$, because $z\in e(D)$. If $z$ belonged to $L_n$, then we would have $K_z\subseteq L_{n+1}$, so the vertex before $z$ would be a neighbour of $z$ in $e(L_{n+1})\subseteq e(K_z)$, which is impossible. So $z\in L_{n+1}\setminus L_n$. Hence the path contains an element of $L_{n+1}\setminus L_n$ for every $n\ge0$. These sets are pairwise disjoint and the path is finite, which is a contradiction.

For every $n$ choose a vertex $x_n\in e(L_n)$. Both $x_n$ and $x_{n+1}$ belong to $e(L_n)$, so there is a path $W_n$ from $x_n$ to $x_{n+1}$ all of whose vertices belong to $e(L_n)$. Let $H$ be the subgraph of $G$ that consists of the vertices and the edges of all the paths $W_n$. By the claim every vertex lies outside $e(L_n)$ for all large $n$, so it lies on only finitely many of the paths $W_n$. Hence $H$ is locally finite and infinite. It is connected, because $W_n$ and $W_{n+1}$ have the vertex $x_{n+1}$ in common. By {prf:ref}`thm-koenig-infinity-lemma` there is a ray $r$ in $H$.

We show that $e_r=e$. Let $K$ be a finite set of vertices. By the claim there is $n$ such that $e(L_n)$ is disjoint from $K$. Then $e(L_n)$ is connected in $G-K$, and it has a common vertex with $e(K)$, because both sets contain $e(K\cup L_n)$. So $e(L_n)\subseteq e(K)$. All but finitely many vertices of $r$ lie on none of the paths $W_0,\dots,W_{n-1}$. So they lie on paths $W_m$ with $m\ge n$, and belong to $e(L_m)\subseteq e(L_n)\subseteq e(K)$. Hence $e_r(K)=e(K)$.
:::

By (1) we have $e_r=e_s$ if and only if for every finite set $K$ of vertices all but finitely many vertices of $r$ and of $s$ lie in the same element of $\mathcal{C}_K$, that is, if $r$ and $s$ cannot be separated by finitely many vertices. By (3) the ends of a graph are therefore the same as the classes of rays with respect to this relation.

:::{prf:theorem} Existence of ends
:label: thm-existence-of-ends

Let $G$ be an infinite, connected, and locally finite graph ({prf:ref}`def-locally-finite-graph`), and let $K$ be a finite set of vertices of $G$. Then at least one element of $\mathcal{C}_K$ is infinite, and for every infinite $C\in\mathcal{C}_K$ there is an end $e$ of $G$ with $e(K)=C$. In particular $G$ has an end.
:::

:::{prf:proof}
The union of the elements of $\mathcal{C}_K$ is infinite, and $\mathcal{C}_K$ is finite by {prf:ref}`prop-components-outside-finite-set`(4). So at least one element of $\mathcal{C}_K$ is infinite. Let $C\in\mathcal{C}_K$ be infinite. The component $G[C]$ of $G-K$ is infinite, connected, and locally finite, so it contains a ray $r$ by {prf:ref}`thm-koenig-infinity-lemma`. All vertices of $r$ belong to $C$, so the end $e_r$ of {prf:ref}`prop-rays-and-ends`(1) satisfies $e_r(K)=C$.
:::

(sec-space-of-ends)=
## The space and the number of ends

:::{prf:theorem} The space of ends
:label: thm-space-of-ends

Let $G$ be a graph. The sets $\Omega(K,C)=\{e\in\Omega(G):e(K)=C\}$, where $K$ is a finite set of vertices and $C\in\mathcal{C}_K$, are a base of a topology on $\Omega(G)$. They are open and closed for this topology, and $\Omega(G)$ is a totally disconnected Hausdorff space ({prf:ref}`def-totally-disconnected`). If $G$ is connected and locally finite ({prf:ref}`def-locally-finite-graph`), then $\Omega(G)$ is compact and metrizable.
:::

:::{prf:proof}
Let $K$ and $L$ be finite sets of vertices, let $C\in\mathcal{C}_K$ and $D\in\mathcal{C}_L$, and let $e\in\Omega(K,C)\cap\Omega(L,D)$. Put $M=K\cup L$ and $E=e(M)$. Then $E\subseteq C\cap D$, so every end $e'$ with $e'(M)=E$ satisfies $e'(K)=C$ and $e'(L)=D$. This means that $e\in\Omega(M,E)\subseteq\Omega(K,C)\cap\Omega(L,D)$. Every end belongs to $\Omega(K,e(K))$, so the sets $\Omega(K,C)$ are a base of a topology. The complement of $\Omega(K,C)$ is the union of the sets $\Omega(K,C')$ with $C'\in\mathcal{C}_K$ and $C'\ne C$, so $\Omega(K,C)$ is closed. Let $e$ and $e'$ be different ends, and let $K$ separate them. Then $\Omega(K,e(K))$ and $\Omega(K,e'(K))$ are disjoint open sets that contain $e$ and $e'$. So $\Omega(G)$ is a Hausdorff space. Since $\Omega(K,e(K))$ is also closed, no connected subset of $\Omega(G)$ contains both $e$ and $e'$, and $\Omega(G)$ is totally disconnected.

Now let $G$ be connected and locally finite. By {prf:ref}`prop-components-outside-finite-set`(4) the sets $\mathcal{C}_K$ are finite. With the discrete topology they are compact, and by {prf:ref}`thm-tychonoff` so is their product $\prod_K\mathcal{C}_K$, with the product topology of {prf:ref}`def-product-topology`. The set $\Omega(G)$ is a subset of the product. Its topology is the subspace topology, because $\Omega(K,C)$ is the set of the elements of $\Omega(G)$ whose coordinate with index $K$ is $C$. It is a closed subset, because it is defined by the conditions $e(L)\subseteq e(K)$ for $K\subseteq L$, each of which depends on only two coordinates. So $\Omega(G)$ is compact by {prf:ref}`prop-compact-sets`(2). The graph $G$ has only countably many vertices. Indeed, if $v$ is a vertex, then for every $n$ there are only finitely many walks of length $n$ that start at $v$, and every vertex is the last vertex of such a walk for some $n$. So there are only countably many finite sets $K$ of vertices. For each of them $\mathcal{C}_K$ is finite, so the base that consists of the sets $\Omega(K,C)$ is countable. By {prf:ref}`thm-compact-metrizable`(1) the space $\Omega(G)$ is metrizable.
:::

:::{prf:proposition} The number of ends
:label: prop-number-of-ends

Let $G$ be a connected and locally finite graph ({prf:ref}`def-locally-finite-graph`), and let $n\ge1$ be an integer. Then $G$ has at least $n$ ends if and only if there is a finite set $K$ of vertices such that at least $n$ elements of $\mathcal{C}_K$ are infinite.
:::

:::{prf:proof}
Suppose that $C_1,\dots,C_n$ are different infinite elements of $\mathcal{C}_K$. Then $G$ is infinite, and by {prf:ref}`thm-existence-of-ends` there are ends $e_1,\dots,e_n$ with $e_i(K)=C_i$. They are different. Conversely, let $e_1,\dots,e_n$ be different ends. For $i<j$ let $K_{ij}$ be a finite set of vertices that separates $e_i$ and $e_j$, and let $K$ be the union of these sets. Then $K$ separates any two of the ends, so $e_1(K),\dots,e_n(K)$ are different elements of $\mathcal{C}_K$. They are infinite by {prf:ref}`cor-end-components-infinite`.
:::

(sec-ends-trees)=
## Trees and examples

:::{prf:proposition} Ends of trees
:label: prop-ends-of-trees

Let $v$ be a vertex of a tree $T$ ({prf:ref}`def-graph-tree`). For every end $e$ of $T$ there is exactly one ray $r$ in $T$ that starts at $v$ and satisfies $e=e_r$, where $e_r$ is the end of {prf:ref}`prop-rays-and-ends`(1).
:::

:::{prf:proof}
For a vertex $x$ let $p(x)$ be the path from $v$ to $x$, which is unique by {prf:ref}`thm-tree-characterisations`. If $w$ is a vertex of $p(x)$, then the part of $p(x)$ from $v$ to $w$ is $p(w)$. For a vertex $w$ let $T_w$ be the set of all vertices $x$ such that $w$ lies on $p(x)$. If $x$ and $y$ are adjacent, then $p(y)$ arises from $p(x)$ by adding $y$ at the end, or $p(x)$ arises from $p(y)$ by adding $x$ at the end. Indeed, if $y$ does not lie on $p(x)$, then $p(x)$ followed by $y$ is a path. If $y$ lies on $p(x)$, then $p(y)$ is a part of $p(x)$ that does not contain $x$, and $p(y)$ followed by $x$ is a path.

Let $K$ be a finite set of vertices that contains $v$ and that contains all vertices of $p(x)$ for every $x\in K$. We claim that $\mathcal{C}_K$ consists of the sets $T_w$, where $w\notin K$ and the vertex before $w$ on $p(w)$ belongs to $K$. Such a set $T_w$ is disjoint from $K$, because $w$ is not in $K$, while all vertices of $p(x)$ are in $K$ if $x\in K$. It is connected in $T-K$, because for $x\in T_w$ the part of $p(x)$ from $w$ to $x$ lies in $T_w$. Every vertex $x\notin K$ belongs to exactly one of these sets. Indeed, if $w$ is the first vertex of $p(x)$ that does not belong to $K$, then $T_w$ is one of the sets, and it contains $x$. Conversely, if $x$ belongs to one of the sets $T_w$, then the vertices before $w$ on $p(x)$ belong to $K$, so $w$ is the first vertex of $p(x)$ that does not belong to $K$. Finally, let $x\in T_w$ and let $y\notin K$ be adjacent to $x$. If $p(y)$ arises from $p(x)$ by adding $y$, then $y\in T_w$. If $p(x)$ arises from $p(y)$ by adding $x$, then $x\ne w$, since the vertex before $w$ belongs to $K$, so $w$ lies on $p(y)$ and $y\in T_w$. So there are no edges in $T-K$ between different sets $T_w$, and the claim follows.

Let $e$ be an end of $T$. We construct vertices $v_0,v_1,\dots$ such that $p(v_n)=(v_0,\dots,v_n)$ for all $n\ge0$, and $e(\{v_0,\dots,v_{n-1}\})=T_{v_n}$ for all $n\ge1$. Put $v_0=v$. If $v_0,\dots,v_n$ are constructed, then the claim applies to $K_n=\{v_0,\dots,v_n\}$, and $e(K_n)=T_w$ for a vertex $w\notin K_n$ such that the vertex before $w$ on $p(w)$ is $v_i$ for some $i\le n$. If $n=0$, then $i=n$. If $n\ge1$, then $w\in e(K_n)\subseteq e(K_{n-1})=T_{v_n}$. So $v_n$ lies on $p(w)$ and is different from $w$, and therefore it lies on $p(v_i)=(v_0,\dots,v_i)$. Hence again $i=n$. So we can take $v_{n+1}=w$. The vertices $v_n$ form a ray $r$ that starts at $v$.

We show that $e=e_r$. Let $K$ be a finite set of vertices. A vertex $x$ belongs to $T_{v_n}$ only if $n$ is at most the length of $p(x)$. So there is $n\ge1$ such that $T_{v_n}$ is disjoint from $K$. This set is connected in $T-K$, and it contains $v_m$ for all $m\ge n$, so $T_{v_n}\subseteq e_r(K)$. For $L=K\cup\{v_0,\dots,v_{n-1}\}$ the set $e(L)$ is contained in $e(K)$ and in $e(\{v_0,\dots,v_{n-1}\})=T_{v_n}$. So $e(K)$ and $e_r(K)$ have a common vertex, and they are equal.

Let $r=(r_n)$ and $s=(s_n)$ be different rays that start at $v$, and let $n$ be the least index with $r_n\ne s_n$. Then $n\ge1$ and $u=r_{n-1}=s_{n-1}$. We have $p(r_n)=(r_0,\dots,r_n)$ and $p(s_n)=(s_0,\dots,s_n)$. The set $K$ of the vertices of $p(u)$ satisfies the assumption of the claim, so $T_{r_n}$ and $T_{s_n}$ are different elements of $\mathcal{C}_K$. The first one contains $r_m$ and the second one contains $s_m$ for all $m\ge n$. So $e_r(K)\ne e_s(K)$.
:::

:::{prf:example} Graphs with few and with many ends
:label: ex-ends-of-graphs

1. The *line* is the graph with the set of vertices $\mathbb{Z}$ in which $n$ and $n+1$ are adjacent for all $n$. It is a tree, and exactly two rays start at $0$. So it has two ends by {prf:ref}`prop-ends-of-trees`.
1. The *square grid* is the graph with the set of vertices $\mathbb{Z}^2$ in which $(a,b)$ is adjacent to $(a\pm1,b)$ and $(a,b\pm1)$. It is connected, and every vertex has four neighbours. It has exactly one end. To see this, let $K$ be a finite set of vertices, choose $m\ge0$ with $K\subseteq\{-m,\dots,m\}^2$, and let $U$ be the set of all $(a,b)$ with $|a|>m$ or $|b|>m$. Rows $\mathbb{Z}\times\{b\}$ with $|b|>m$ and columns $\{a\}\times\mathbb{Z}$ with $|a|>m$ are subsets of $U$. A vertex $(a,b)\in U$ with $|a|>m$ is joined to $(a,m+1)$ in its column, and this vertex is joined to $(m+1,m+1)$ in its row. A vertex $(a,b)\in U$ with $|b|>m$ is joined to $(m+1,b)$ in its row, and this vertex is joined to $(m+1,m+1)$ in its column. So $U$ is connected in $G-K$, where $G$ is the grid. It is contained in one element of $\mathcal{C}_K$, and all other elements of $\mathcal{C}_K$ are finite. By {prf:ref}`prop-number-of-ends` the grid has at least one end, because $\mathcal{C}_K$ has an infinite element, and it does not have two.
1. The *binary tree* has the finite sequences of zeros and ones as its vertices, and every sequence is adjacent to the two sequences that extend it by one term. This graph is a tree, and every vertex has at most three neighbours. The rays that start at the empty sequence correspond to the infinite sequences of zeros and ones. So {prf:ref}`prop-ends-of-trees` gives a bijection between $\Omega(G)$ and the Cantor space $\{0,1\}^{\mathbb{N}}$. Let $K$ be the set of the sequences with fewer than $n$ terms, where $n\ge1$. Then the elements of $\mathcal{C}_K$ are the sets of all sequences with at least $n$ terms whose first $n$ terms are given. So the set of the ends that correspond to the infinite sequences with $n$ given first terms is of the form $\Omega(K,C)$, and the bijection $\Omega(G)\to\{0,1\}^{\mathbb{N}}$ is continuous. Since $\Omega(G)$ is compact by {prf:ref}`thm-space-of-ends` and the Cantor space is a Hausdorff space, it is a homeomorphism ({prf:ref}`thm-compact-to-hausdorff`(2)).
1. Let $G$ be the star with the set of vertices $\mathbb{N}$, in which $0$ is adjacent to all other vertices and there are no other edges. It is infinite and connected. For $K=\{0\}$ the elements of $\mathcal{C}_K$ have only one element each, so $G$ has no ends by {prf:ref}`cor-end-components-infinite`. An infinite graph whose components are finite has no ends either, as one sees with $K=\varnothing$. So neither of the assumptions that the graph is connected and that it is locally finite can be left out in {prf:ref}`thm-existence-of-ends`.

:::

% history

Ends were first defined for topological spaces, by Freudenthal in a dissertation of 1930 that was
published in 1931 {cite:p}`Freudenthal1931`. For surfaces they do the same as the boundary parts
that Kerékjártó had used before, as Freudenthal remarks (p. 693 of {cite}`Freudenthal1931`). There
an end point of a space is given by a descending sequence of connected open sets with compact
boundaries whose closures have no common point, and the space of a connected topological group is
shown to have at most two of them. Hopf continued this work in 1943 for noncompact spaces with a
discontinuous set of transformations that has a compact fundamental domain. He proved that such a
space has one end, two ends, or as many ends as there are real numbers. For a regular covering of
a finite polyhedron he showed that the ends of the covering space are determined by the group of
the covering, so that one can speak of the ends of a group with finitely many generators (pp.
81–83 of {cite}`Hopf1943`).

Hopf asked for a direct theory of the ends of groups, and Freudenthal gave it in 1944. It rests on
a theory of ends for countable sets in which it is laid down which elements are neighbours, and in
which every element has only finitely many neighbours (pp. 2–5 of {cite}`Freudenthal1944`). These
are the countable and locally finite graphs. Freudenthal defined an end as a maximal family of
sets of a certain kind, and characterised the ends by descending sequences of infinite components
(2.1, p. 7, and 4.1–4.4, pp. 10–11 of {cite}`Freudenthal1944`). Parts (3) and (4) of
{prf:ref}`prop-components-outside-finite-set` are in this paper (3.12 and 3.13, p. 10 of
{cite}`Freudenthal1944`), and so is the result that a connected graph of this kind becomes a
compact space of dimension zero when its ends are added, in which only the ends are limit points
(4.4, Satz 1, p. 11 of {cite}`Freudenthal1944`). This contains the compactness in
{prf:ref}`thm-space-of-ends`. The topology on the set of the ends is the one that Druţu and
Kapovich use for topological spaces. They leave it as an exercise that the space of ends is
totally disconnected and Hausdorff (Definition 9.8 and Exercise 9.9 of {cite}`DrutuKapovich2018`).

Halin introduced the ends of arbitrary graphs in 1964, as classes of rays. There two rays are
equivalent if a third one has infinitely many vertices in common with each of them. The
equivalence of the conditions in {prf:ref}`prop-rays-and-ends`(2), the description of the ends of
a tree, and the case $n=2$ of {prf:ref}`prop-number-of-ends` are all in this paper (§1 of
{cite}`Halin1964`). The binary tree is Halin's example of a countable graph with as many ends as
there are real numbers, and Bridson and Haefliger leave it as an exercise that the space of the
ends of a regular tree is homeomorphic to the Cantor set (Exercise I.8.31 of
{cite}`BridsonHaefliger1999`). The existence of ends in infinite, connected, and locally finite
graphs is deduced in Halin's paper from a theorem of Kőnig (p. 127 of {cite}`Halin1964`). The
history of Kőnig's infinity lemma is told on [](#sec-koenig-infinity-lemma).

The definition as an inverse limit that is used here is given for topological spaces by Druţu and
Kapovich, with compact subsets in the place of finite sets of vertices (Definition 9.8 of
{cite}`DrutuKapovich2018`). They define the number of ends by the components that are not
relatively compact, and leave it as an exercise that it is the number of elements of the space of
ends if one of the two is finite (Section 9.1.1 and Exercise 9.16 of {cite}`DrutuKapovich2018`).
For graphs the families of {prf:ref}`def-graph-end` are called directions by Diestel and Kühn, who
proved in 2003 that they correspond to the classes of rays in every infinite graph (Theorem 2.2 of
{cite}`DiestelKuehn2003`). This contains {prf:ref}`prop-rays-and-ends`(3). They report that
Robertson, Seymour, and Thomas had observed this connection before. The book of Druţu and Kapovich
and the one by Bridson and Haefliger treat the ends of groups (Chapter I.8 of
{cite}`BridsonHaefliger1999`).

% formalisation-note

The components outside a finite set of vertices and the ends of a graph are formalised in Mathlib by Anand Rao and Rémi Bottinelli, in the files `Defs.lean` and `Properties.lean` of the folder `Combinatorics/SimpleGraph/Ends`. The ends are the sections of a functor that assigns to a finite set $K$ of vertices the set of the components of $G-K$. The files contain {prf:ref}`prop-components-outside-finite-set` and {prf:ref}`cor-end-components-infinite`, and the existence of an end in an infinite, connected, and locally finite graph, with a proof that uses inverse limits of finite sets and not rays. Mathlib does not contain the connection with rays, the topology of the set of ends, or the results on the number of ends and on trees.
