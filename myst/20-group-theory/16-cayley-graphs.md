(sec-cayley-graphs)=
# Cayley graphs and word metrics

A generating set $X$ of a group $G$ measures the size of the elements of $G$ by the lengths of the words that represent them. This leads to a metric on $G$, the word metric. The same metric arises from a graph, the Cayley graph, whose vertices are the elements of $G$ and whose edges join $g$ to $gx$ for $x\in X$. The group acts on this graph by multiplication from the left. So algebraic properties of $G$ and $X$ can be read off from the shape of a graph.

This page describes the exact relations between words, walks in the Cayley graph, and the word metric for a fixed set $X$, which may be infinite. The Cayley graph is connected if and only if $X$ generates $G$, and then its distance is the word metric ({prf:ref}`thm-cayley-graph-distance`). It is a tree if and only if $G$ is a free group with the basis $X$ ({prf:ref}`thm-cayley-graph-tree`). The last part is about the Gromov product, which in a free group is the length of a common prefix ({prf:ref}`prop-gromov-product`). How the word metric depends on the finite generating set is treated on [](#sec-quasi-isometries), and hyperbolic groups are treated on [](#sec-hyperbolic-groups).

Words, the elements that they represent, and generating sets are those of {prf:ref}`def-generating-set`. For a subset $X$ of a group we write $X^{-1}=\{x^{-1}:x\in X\}$. On this page a graph has neither loops nor multiple edges ({prf:ref}`def-graph`).

## Word length

:::{prf:definition} Word length, geodesic words, and word metric
:label: def-word-length

Let $G$ be a group with a generating set $X$. The *word length* $|g|_X$ of an element $g\in G$ is the least length of a word in $X$ that represents $g$. A word $w$ in $X$ that represents $g$ is *geodesic* if its length is $|g|_X$. The *word metric* on $G$ is the function $d_X(g,h)=|g^{-1}h|_X$.
:::

If $X$ is finite, this is the word metric of {prf:ref}`def-word-metric`. In a free group with the basis $X$ every element is represented by exactly one reduced word, that is, a word in which no letter is followed by its inverse. Cancelling such pairs shortens a word, so the reduced words are the geodesic ones, and $|g|_X$ is the length of the reduced word for $g$.

:::{prf:proposition} Properties of the word length
:label: prop-word-length

Let $G$ be a group with a generating set $X$, let $g,h,k\in G$, and let $n\ge0$ be an integer.

1. The element $g$ is represented by a geodesic word. We have $|g|_X\le n$ if and only if $g$ is represented by a word of length at most $n$, and $|g|_X=0$ if and only if $g=1$.
1. We have $|g^{-1}|_X=|g|_X$ and $|gh|_X\le|g|_X+|h|_X$.
1. The word metric $d_X$ is a metric on $G$, and $d_X(kg,kh)=d_X(g,h)$.
1. Let $x_1^{\varepsilon_1}\cdots x_n^{\varepsilon_n}$ be a geodesic word, and let $g_i$ be the element that is represented by its first $i$ letters. Then $d_X(g_i,g_j)=|i-j|$ for all $i,j\in\{0,\dots,n\}$.
1. Let $Y$ be another generating set of $G$, and let $m$ be an integer with $|y|_X\le m$ for all $y\in Y$. Then $|g|_X\le m\,|g|_Y$.

:::

:::{prf:proof}
(1) Since $X$ is a generating set, there is a word that represents $g$, and hence one of the least length. The other assertions follow from the definition, because only the empty word has length $0$.

(2) If $v$ and $w$ are geodesic words that represent $g$ and $h$, then the word $v^{-1}$ represents $g^{-1}$ and has the same length as $v$, and $vw$ represents $gh$. So $|g^{-1}|_X\le|g|_X$ and $|gh|_X\le|g|_X+|h|_X$. The first inequality for $g^{-1}$ gives the equality.

(3) By (1) we have $d_X(g,h)=0$ if and only if $g=h$. By (2) the function $d_X$ is symmetric, since $(g^{-1}h)^{-1}=h^{-1}g$, and it satisfies the triangle inequality, since $g^{-1}k=g^{-1}h\cdot h^{-1}k$. The last assertion holds because $(kg)^{-1}kh=g^{-1}h$.

(4) Let $i<j$. The element $g_i^{-1}g_j$ is represented by the letters with the indices $i+1,\dots,j$, so $d_X(g_i,g_j)\le j-i$. In the same way $d_X(1,g_i)\le i$ and $d_X(g_j,g_n)\le n-j$. Since $n=d_X(1,g_n)\le d_X(1,g_i)+d_X(g_i,g_j)+d_X(g_j,g_n)$, we get $d_X(g_i,g_j)\ge j-i$.

(5) Replace every letter of a geodesic word in $Y$ that represents $g$ by a word in $X$ of length at most $m$.
:::

## Cayley graphs

:::{prf:definition} Cayley graph
:label: def-cayley-graph

Let $X$ be a subset of a group $G$. The *Cayley graph* $\operatorname{Cay}(G,X)$ is the graph with the vertex set $G$ in which two different elements $g$ and $h$ are adjacent if and only if $g^{-1}h\in X$ or $h^{-1}g\in X$.
:::

So the neighbours of $g$ are the elements $gx$ and $gx^{-1}$ with $x\in X\setminus\{1\}$. The graph does not record which elements of $X$ give rise to an edge. In another version of the definition there is a directed edge with the label $x$ from $g$ to $gx$ for every $g\in G$ and every $x\in X$, so that loops and several edges between two vertices are possible. The Cayley graph after {prf:ref}`def-schreier-graph` is of this kind, but there the arrows go from $g$ to $xg$. The map $g\mapsto g^{-1}$ exchanges the edges $\{g,xg\}$ with the edges $\{h,hx^{-1}\}$, where $h=g^{-1}$, so both conventions lead to isomorphic graphs if directions and labels are ignored.

:::{prf:proposition} Properties of Cayley graphs
:label: prop-cayley-graph-properties

Let $X$ and $Y$ be subsets of a group $G$.

1. Two elements are adjacent in $\operatorname{Cay}(G,X\cup Y)$ if and only if they are adjacent in $\operatorname{Cay}(G,X)$ or in $\operatorname{Cay}(G,Y)$. The Cayley graph does not change if $X$ is replaced by $X^{-1}$, by $X\cup\{1\}$, or by $X\setminus\{1\}$. The graph $\operatorname{Cay}(G,\varnothing)$ has no edges, and $\operatorname{Cay}(G,G)$ is complete.
1. For every $k\in G$ the map $g\mapsto kg$ is an isomorphism from $\operatorname{Cay}(G,X)$ to itself.
1. Every vertex has $|(X\cup X^{-1})\setminus\{1\}|$ neighbours.
1. Let $\Gamma$ be a graph, and let $G$ act on $\Gamma$ by isomorphisms from $\Gamma$ to itself. Suppose that for all vertices $v$ and $w$ there is exactly one element $g\in G$ with $gv=w$. Let $v$ be a vertex, and let $Z$ be the set of all $g\in G$ such that $gv$ is adjacent to $v$. Then $g\mapsto gv$ is an isomorphism from $\operatorname{Cay}(G,Z)$ to $\Gamma$.

:::

:::{prf:proof}
(1) and (3) follow from the definition. The elements of $(X\cup X^{-1})\setminus\{1\}$ correspond to the neighbours of $g$ by $z\mapsto gz$.

(2) The map is bijective, and $(kg)^{-1}kh=g^{-1}h$.

(4) The map is bijective by assumption. Let $g$ and $h$ be different elements of $G$. Since $g$ acts by an isomorphism, $gv$ and $hv$ are adjacent if and only if $v$ and $g^{-1}hv$ are adjacent, that is, if and only if $g^{-1}h\in Z$. By symmetry this is also equivalent to $h^{-1}g\in Z$.
:::

By (2) the group $G$ acts on its Cayley graphs, and the action is transitive on the vertices. By (4) every graph with at least one vertex is a Cayley graph if it has a group of automorphisms that contains, for any two vertices $v$ and $w$, exactly one element that maps $v$ to $w$.

:::{prf:theorem} Distances in Cayley graphs
:label: thm-cayley-graph-distance

Let $X$ be a subset of a group $G$, let $g,h\in G$, and let $n\ge0$ be an integer.

1. There is a walk of length $n$ from $g$ to $h$ in $\operatorname{Cay}(G,X)$ if and only if $g^{-1}h$ is a product of $n$ elements of $(X\cup X^{-1})\setminus\{1\}$.
1. There is a walk from $g$ to $h$ if and only if $g\langle X\rangle=h\langle X\rangle$. In particular, $\operatorname{Cay}(G,X)$ is connected if and only if $X$ is a generating set of $G$.
1. If $X$ is a generating set, then the distance of $g$ and $h$ in $\operatorname{Cay}(G,X)$ is $d_X(g,h)$.

:::

:::{prf:proof}
(1) If $(v_0,\dots,v_n)$ is a walk from $g$ to $h$, then $z_i=v_{i-1}^{-1}v_i$ belongs to $(X\cup X^{-1})\setminus\{1\}$ for $1\le i\le n$, and $z_1\cdots z_n=g^{-1}h$. Conversely, if $g^{-1}h=z_1\cdots z_n$ is such a product, then the elements $v_i=gz_1\cdots z_i$ for $0\le i\le n$ form a walk from $g$ to $h$.

(2) The elements of $\langle X\rangle$ are the products of finitely many elements of $X\cup X^{-1}$, and factors that are equal to $1$ can be omitted. So the claim follows from (1).

(3) By (1) the distance is the least $n$ such that $g^{-1}h$ is a product of $n$ elements of $(X\cup X^{-1})\setminus\{1\}$. Since letters that represent $1$ can be omitted from a word, this number is $|g^{-1}h|_X$.
:::

By (3) the geodesic words that represent $g^{-1}h$ determine walks of the least length from $g$ to $h$, and every such walk arises in this way. If $X$ is finite, then every vertex has only finitely many neighbours, and all balls for the word metric are finite. Their sizes are studied on [](#sec-growth-of-groups).

:::{prf:theorem} Cayley graphs that are trees
:label: thm-cayley-graph-tree

Let $X$ be a subset of a group $G$ with $X\cap X^{-1}=\varnothing$. Then $\operatorname{Cay}(G,X)$ is a tree if and only if $G$ is a free group with the basis $X$.
:::

:::{prf:proof}
Let $\pi\colon F(X)\to G$ be the homomorphism from the free group with the basis $X$ that extends the inclusion of $X$. We have to show that $\operatorname{Cay}(G,X)$ is a tree if and only if $\pi$ is bijective. By {prf:ref}`thm-cayley-graph-distance`(2) the graph is connected if and only if $\pi$ is surjective.

A word $x_1^{\varepsilon_1}\cdots x_n^{\varepsilon_n}$ determines the walk $(v_0,\dots,v_n)$ from $v_0=1$ with $v_i=x_1^{\varepsilon_1}\cdots x_i^{\varepsilon_i}$. Since $X\cap X^{-1}=\varnothing$, the set $X$ does not contain $1$, and the elements $x^{\varepsilon}$ of $G$ with $x\in X$ and $\varepsilon\in\{1,-1\}$ are pairwise different. So this is a bijection from the words of length $n$ to the walks of length $n$ that start at $1$. We have $v_{i-1}=v_{i+1}$ if and only if $x_{i+1}^{\varepsilon_{i+1}}$ is the inverse of $x_i^{\varepsilon_i}$. So the reduced words correspond to the walks with $v_{i-1}\ne v_{i+1}$ for $0<i<n$, which we call walks without backtracking.

Suppose that $\operatorname{Cay}(G,X)$ is a tree and that $\pi$ is not injective. Then a nonempty reduced word represents $1$. Its walk $(v_0,\dots,v_n)$ has no backtracking, and $v_0=v_n$. Choose $i<j$ with $v_i=v_j$ such that $j-i$ is as small as possible. Then $j-i\ge3$, because consecutive vertices are different and there is no backtracking, and the vertices $v_i,\dots,v_{j-1}$ are pairwise different. So the walk $(v_i,\dots,v_j)$ is a cycle ({prf:ref}`def-graph-cycle`), a contradiction.

Conversely, suppose that $\pi$ is bijective and that $\operatorname{Cay}(G,X)$ has a cycle $(v_0,\dots,v_n)$ with $v_0=v_n$. By {prf:ref}`prop-cayley-graph-properties`(2) we may assume that $v_0=1$. Since $n\ge3$ and $v_0,\dots,v_{n-1}$ are pairwise different, this is a walk without backtracking. So it comes from a nonempty reduced word that represents $1$, which contradicts the injectivity of $\pi$.
:::

A basis of a free group satisfies the assumption $X\cap X^{-1}=\varnothing$. In general it cannot be omitted. If $G$ has order $2$ and $X$ consists of the generator, then the Cayley graph is a tree with two vertices, but $G$ is not free. Since a subgroup $H$ of a free group $G$ acts on the tree $\operatorname{Cay}(G,X)$ by multiplication from the left, {prf:ref}`thm-cayley-graph-tree` is the starting point of a proof that subgroups of free groups are free ({prf:ref}`thm-schreier`).

:::{prf:example} Cayley graphs of some groups
:label: ex-cayley-graphs

1. In the Cayley graph of the additive group $\mathbb{Z}$ with respect to $\{1\}$ the neighbours of $n$ are $n-1$ and $n+1$. The graph is a path that is infinite in both directions, and the word length of $n$ is $|n|$. With respect to the generating set $\{2,3\}$ every vertex $n$ has the four neighbours $n\pm2$ and $n\pm3$. The word length of $1=3-2$ is $2$.
1. The Cayley graph of a cyclic group of order $n\ge3$ with respect to a generator is a cycle with $n$ vertices.
1. The Cayley graph of $\mathbb{Z}^2$ with respect to $\{(1,0),(0,1)\}$ is the square grid, and the word length of $(a,b)$ is $|a|+|b|$. This graph has cycles of length $4$, which express that the two generators commute.
1. The Cayley graph of a free group with respect to a basis with $k$ elements is a tree in which every vertex has $2k$ neighbours ({prf:ref}`thm-cayley-graph-tree`).

:::

## The Gromov product

The Gromov product $(x,y)_p=\frac12\bigl(d(x,p)+d(y,p)-d(x,y)\bigr)$ of two points $x$ and $y$ of a metric space with respect to a point $p$ was introduced in {prf:ref}`def-gromov-hyperbolic`, where it is used to define hyperbolic spaces. It measures how far the shortest ways from $p$ to $x$ and to $y$ stay together. In a free group this is exact.

:::{prf:proposition} Properties of the Gromov product
:label: prop-gromov-product

Let $x,y,p,q$ be points of a metric space with the metric $d$.

1. We have $0\le(x,y)_p\le\min\bigl(d(x,p),d(y,p)\bigr)$, $(x,y)_p=(y,x)_p$, $(x,x)_p=d(x,p)$, and $(x,p)_p=0$.
1. We have $(x,y)_p+(p,y)_x=d(x,p)$.
1. We have $|(x,y)_p-(x,y)_q|\le d(p,q)$.
1. Let $F$ be a free group with a basis $S$ and with the word metric $d_S$, and let $g,h\in F$. Then $(g,h)_1$ is the length of the longest common prefix of the reduced words that represent $g$ and $h$. The metric space $F$ is $0$-hyperbolic.

:::

:::{prf:proof}
(1) and (2) follow from the definition and the triangle inequality.

(3) The numbers $d(x,p)$ and $d(x,q)$ differ by at most $d(p,q)$, and the same holds for $y$.

(4) Let $u$ be the longest common prefix, and let $ua$ and $ub$ be the reduced words that represent $g$ and $h$. The words $a$ and $b$ do not start with the same letter, so $a^{-1}b$ is a reduced word. It represents $g^{-1}h$, and hence $d_S(g,h)=|a|+|b|$. Therefore
$$
(g,h)_1=\tfrac12\bigl(|u|+|a|+|u|+|b|-|a|-|b|\bigr)=|u|.
$$
If the reduced word for an element $k$ has a common prefix of length $m$ with those for $g$ and for $h$, then the latter also have a common prefix of length $m$. So $(g,h)_1\ge\min\bigl((g,k)_1,(k,h)_1\bigr)$. Since $d_S$ is invariant under multiplication from the left ({prf:ref}`prop-word-length`(3)), we have $(g,h)_p=(p^{-1}g,p^{-1}h)_1$ for all $p\in F$, and the inequality holds for all base points.
:::

% history

Cayley represented finite groups by graphs in 1878. The elements of the group are points, and for
every generator the products with it are shown by directed lines of one colour (pp. 174–175 of
{cite}`Cayley1878`). The graphs are named after him, as Bridson
and Haefliger and the book of Ceccherini-Silberstein and D'Adderio report (Chapter I.1 of
{cite}`BridsonHaefliger1999`; Section 7.10 of {cite}`CeccheriniSilbersteinDAdderio2021`). The
latter adds that Dehn introduced them again, under the name *Gruppenbild*, in unpublished lectures
of 1909 and 1910, and that Schreier extended the notion to the cosets of a subgroup in the paper on the subgroups of free groups
(pp. 163 and 180 of {cite}`Schreier1927`). In that book the generating sets are
finite and contain the inverses of their elements. According to de Cornulier and de la Harpe, Dehn
introduced word metrics in his papers on decision problems of 1910 and 1911 (Section 1.A of
{cite}`CornulierHarpe2016`). The textbook of Lyndon and Schupp adds discs to the graph, in general
one for every relator and every vertex, where discs with the same boundary, which arise from
relators that are proper powers, are identified, and studies the complexes that arise in this way
(Chapter III, §4 of {cite}`LyndonSchupp2001`).

Sabidussi proved in 1958 that a finite graph is isomorphic to the Cayley graph of a group if and only if its automorphism group
has a subgroup that acts transitively on the vertices and has as many elements as there are vertices (Lemma 4, p. 802 of
{cite}`Sabidussi1958`). Serre proved {prf:ref}`thm-cayley-graph-tree` in his book on groups that act on trees (Chapter I,
§3.2 of {cite}`Serre2003`). Gromov studied infinite groups as metric spaces in papers of 1984 and
1987, and the second paper introduces hyperbolic groups ({cite}`Gromov1984`; {cite}`Gromov1987`).
Definitions of word metrics and Cayley graphs with a view to such applications are in the book of
Druţu and Kapovich (Section 7.9 of {cite}`DrutuKapovich2018`).

% formalisation-note

Word length, geodesic words, and the word metric are formalised in Mathlib by Hang Lu Su in the file `Geometry/Group/WordMetric.lean`. There a generating family takes the place of the set $X$, and the word metric belongs to a norm on the group. The file `Combinatorics/SimpleGraph/Cayley.lean` by Edward van de Meent defines Cayley graphs, more generally for a set with a multiplication, and the file `Topology/MetricSpace/GromovProduct.lean` by Hang Lu Su and Katerina Hristova contains the first two parts of {prf:ref}`prop-gromov-product`. Mathlib does not connect Cayley graphs with word metrics. {prf:ref}`thm-cayley-graph-distance` and {prf:ref}`thm-cayley-graph-tree`, the last two parts of {prf:ref}`prop-word-length`, {prf:ref}`prop-cayley-graph-properties`, and {prf:ref}`prop-gromov-product`, and {prf:ref}`ex-cayley-graphs` are not in Mathlib.
