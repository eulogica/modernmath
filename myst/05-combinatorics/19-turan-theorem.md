(sec-turan-theorem)=
# Turán's theorem

How many edges can a graph with $n$ vertices have if no three of its vertices are pairwise adjacent? If the
vertices are divided into two halves and every vertex of one half is joined to every vertex of the other half,
there are about $n^2/4$ edges and no triangle. Mantel's theorem says that one cannot do better. Turán's theorem
answers the same question for complete graphs with any number of vertices, and it also says which graphs have the
largest number of edges. These are the first results of extremal graph theory, which asks how large a graph can be
if it does not contain a given graph.

This page contains the following statements.

* {prf:ref}`def-extremal-number`: extremal graphs and extremal numbers.
* {prf:ref}`prop-extremal-number`: basic properties of extremal numbers.
* {prf:ref}`def-turan-graph`: Turán graphs.
* {prf:ref}`prop-turan-graph`: their parts and their cliques.
* {prf:ref}`prop-turan-number`: their number of edges.
* {prf:ref}`lem-vertex-duplication`: replacing a vertex by a copy of another one.
* {prf:ref}`prop-extremal-graphs-multipartite`: the extremal graphs are complete multipartite.
* {prf:ref}`thm-turan`: Turán's theorem.
* {prf:ref}`cor-turan-bound`: the bound $(1-1/r)n^2/2$.
* {prf:ref}`cor-turan-minimum-degree`: a bound for the minimum degree.
* {prf:ref}`cor-mantel`: Mantel's theorem.

Graphs are defined in {prf:ref}`def-graph`. The complete graph with $m$ vertices is denoted by $K_m$. By
{prf:ref}`prop-clique-complete-subgraph` a graph has a subgraph isomorphic to $K_m$ if and only if it has a
clique with $m$ elements.

:::{prf:definition} Extremal number
:label: def-extremal-number

Let $G$ and $H$ be graphs. A *copy* of $H$ in $G$ is a subgraph of $G$ that is isomorphic to $H$. The graph
$G$ is *$H$-free* if there is no copy of $H$ in $G$.

Let $n\in\mathbb{N}$. The *extremal number* $\mathrm{ex}(n,H)$ is the largest number of edges of an $H$-free
graph with $n$ vertices. If there is no $H$-free graph with $n$ vertices, we put $\mathrm{ex}(n,H)=0$. A graph with
$n$ vertices is *extremal* for $H$ if it is $H$-free and has $\mathrm{ex}(n,H)$ edges.
:::

By {prf:ref}`prop-graph-homomorphism-image` there is a copy of $H$ in $G$ if and only if there is an
injective homomorphism from $H$ to $G$. The copy need not be an induced subgraph.

If $H$ has an edge, the edgeless graph with $n$ vertices is $H$-free, and if $H$ has more than $n$ vertices, every graph
with $n$ vertices is $H$-free. If $H$ is edgeless and has at most $n$ vertices, every graph with $n$ vertices contains a
copy of $H$. So this is the only case in which there is no $H$-free graph with $n$ vertices.

:::{prf:proposition} Properties of extremal numbers
:label: prop-extremal-number

Let $H$ be a graph and let $n\in\mathbb{N}$.

1. If there is an $H$-free graph with $n$ vertices, then there is an extremal graph for $H$ with $n$ vertices.
1. Every $H$-free graph with $n$ vertices has at most $\mathrm{ex}(n,H)$ edges. So every graph with $n$ vertices
   and more than $\mathrm{ex}(n,H)$ edges contains a copy of $H$.
1. If a graph $H'$ contains a copy of $H$, then $\mathrm{ex}(n,H)\leq\mathrm{ex}(n,H')$. So isomorphic graphs
   have the same extremal numbers.
1. We have $\mathrm{ex}(n,H)\leq\binom{n}{2}$.
1. Let $n\geq1$, let $G$ be an $H$-free graph with $n$ vertices, and let $v$ be a vertex of $G$. Then
   $|E(G)|\leq\mathrm{ex}(n-1,H)+d(v)$.
:::

:::{prf:proof}
(1) A graph with $n$ vertices has at most $\binom{n}{2}$ edges by {prf:ref}`prop-maximal-number-of-edges`. So
there is a largest number of edges of an $H$-free graph with $n$ vertices if there is such a graph.

(2) This holds by definition.

(3) If $G$ is $H$-free, then $G$ is $H'$-free, because a composition of injective homomorphisms is an injective
homomorphism. So if there is an $H$-free graph with $n$ vertices, an extremal one has at most $\mathrm{ex}(n,H')$
edges. If there is none, then $\mathrm{ex}(n,H)=0$.

(4) This follows from {prf:ref}`prop-maximal-number-of-edges`.

(5) The graph $G-v$ is $H$-free and has $n-1$ vertices and $|E(G)|-d(v)$ edges, so the inequality follows from (2).
:::

:::{prf:definition} Turán graph
:label: def-turan-graph

Let $r\geq1$ and $n\geq0$ be integers. The *Turán graph* $T_r(n)$ is the complete multipartite graph with
vertex set $\{0,1,\dots,n-1\}$ and with the $r$ parts

$$
V_i=\{v\in\{0,1,\dots,n-1\}:v\equiv i\pmod r\}\qquad(0\leq i<r).
$$

Its number of edges is denoted by $t_r(n)$.
:::

If $n<r$, some of the parts are empty. The graph $T_1(n)$ is edgeless, and $T_2(n)$ is a complete bipartite graph.

:::{prf:proposition} Parts and cliques of Turán graphs
:label: prop-turan-graph

Let $r\geq1$ and $n\geq0$ be integers, and write $n=qr+s$ with integers $q$ and $s$ such that $0\leq s<r$.

1. The graph $T_r(n)$ has $s$ parts with $q+1$ elements and $r-s$ parts with $q$ elements.
1. Let $G$ be a complete multipartite graph with $n$ vertices and $r$ parts, some of which may be empty. If the
   numbers of elements of any two parts differ by at most $1$, then $G$ is isomorphic to $T_r(n)$.
1. The graph $T_r(n)$ is $r$-colourable, and it has no clique with $r+1$ elements.
1. If $n\leq r$, then $T_r(n)$ is complete.
:::

:::{prf:proof}
(1) The part $V_i$ contains the numbers $i,i+r,\dots,i+(q-1)r$, and it contains $i+qr$ if and only if $i<s$.

(2) Let $m$ be the least number of elements of a part of $G$, and let $a$ be the number of parts with $m+1$
elements. Then $a<r$ and $n=mr+a$, so $m=q$ and $a=s$. By (1) there is a bijection from the vertices of $G$ to the
vertices of $T_r(n)$ that sends parts to parts. It is an isomorphism, because in both graphs two vertices are
adjacent if and only if they belong to different parts.

(3) The map that sends the elements of $V_i$ to $i+1$ is an $r$-colouring. Among $r+1$ vertices there are two that
belong to the same part, by {prf:ref}`thm-pigeonhole`, and they are not adjacent.

(4) If $n\leq r$, every part has at most one element.
:::

:::{prf:proposition} Number of edges of Turán graphs
:label: prop-turan-number

Let $r\geq1$ and $n\geq0$ be integers, and let $s$ be the remainder of the division of $n$ by $r$.

1. We have

   $$
   t_r(n)=\frac{r-1}{2r}\,(n^2-s^2)+\binom{s}{2}.
   $$

1. We have $t_r(n)\leq\bigl(1-\frac{1}{r}\bigr)\frac{n^2}{2}$, and equality holds if and only if $r$ divides $n$.
1. We have $t_2(n)=\lfloor n^2/4\rfloor$ and $t_3(n)=\lfloor n^2/3\rfloor$.
:::

:::{prf:proof}
(1) Let $n=qr+s$. The number of pairs $(v,w)$ of vertices that belong to the same part is $\sum_i|V_i|^2$, and
every edge gives two pairs of vertices in different parts. By {prf:ref}`prop-turan-graph`,

$$
2t_r(n)=n^2-s(q+1)^2-(r-s)q^2=n^2-rq^2-2sq-s.
$$

Since $n^2=q^2r^2+2qrs+s^2$, this is equal to

$$
(r-1)(q^2r+2qs)+s^2-s=\frac{r-1}{r}\,(n^2-s^2)+s(s-1).
$$

(2) By (1) the difference of the right hand side and the left hand side is

$$
\frac{r-1}{2r}\,s^2-\frac{s(s-1)}{2}=\frac{s(r-s)}{2r}.
$$

It is not negative, and it is $0$ if and only if $s=0$, because $0\leq s<r$.

(3) Let $r=2$. Then $s\in\{0,1\}$ and $t_2(n)=(n^2-s^2)/4$. This is an integer that differs from $n^2/4$ by less
than $1$. Let $r=3$. Then $t_3(n)$ is $n^2/3$ if $s=0$, and it is $(n^2-1)/3$ if $s=1$ or $s=2$.
:::

The proof of Turán's theorem on this page compares a graph with the graphs that one gets when a vertex is replaced by a
copy of another vertex.

:::{prf:lemma} Duplication of a vertex
:label: lem-vertex-duplication

Let $G$ be a finite graph and let $v$ and $w$ be different vertices of $G$ that are not adjacent. Let $G'$ be the
graph with the same vertices in which two vertices different from $w$ are adjacent if and only if they are adjacent
in $G$, and in which the neighbours of $w$ are the vertices of $N_G(v)$.

1. We have $|E(G')|=|E(G)|-d_G(w)+d_G(v)$.
1. If $G$ has no clique with $m$ elements, then $G'$ has no clique with $m$ elements.
:::

:::{prf:proof}
(1) The graphs $G-w$ and $G'-w$ are equal. The first one has $|E(G)|-d_G(w)$ edges, and in $G'$ there are $d_G(v)$
edges at $w$, because $w\notin N_G(v)$.

(2) Let $K$ be a clique of $G'$ with $m$ elements. If $w\notin K$, then $K$ is a clique of $G$. If $w\in K$, then
$v\notin K$, because $v$ is not a neighbour of $v$ and therefore not a neighbour of $w$ in $G'$. The other elements
of $K$ are neighbours of $v$ in $G$, so $(K\setminus\{w\})\cup\{v\}$ is a clique of $G$ with $m$ elements.
:::

:::{prf:proposition} Extremal graphs for complete graphs
:label: prop-extremal-graphs-multipartite

Let $r\geq1$, and let $G$ be an extremal graph for $K_{r+1}$ with $n$ vertices.

1. Two different vertices of $G$ that are not adjacent have the same degree.
1. If $u$ and $v$ are not adjacent and $v$ and $w$ are not adjacent, then $u$ and $w$ are not adjacent.
1. The graph $G$ is a complete multipartite graph with $r$ parts, some of which may be empty, and the numbers of
   elements of any two parts differ by at most $1$.
:::

:::{prf:proof}
By {prf:ref}`prop-extremal-number` every graph with $n$ vertices that has no clique with $r+1$ elements has
at most $|E(G)|$ edges.

(1) Suppose that $v$ and $w$ are different vertices that are not adjacent, and that $d(v)>d(w)$. By
{prf:ref}`lem-vertex-duplication` there is a graph with $n$ vertices and without a clique with $r+1$ elements that
has $|E(G)|-d(w)+d(v)>|E(G)|$ edges, a contradiction.

(2) Suppose that $u$ and $w$ are adjacent. Then $u$, $v$, and $w$ are different, and by (1) they have the same
degree $d$. Let $G_1$ be the graph that we get from $G$ if we replace $u$ by a copy of $v$ as in
{prf:ref}`lem-vertex-duplication`. It has $|E(G)|$ edges. In $G_1$ the vertex $u$ is not adjacent to $v$ or to
$w$, because these are not neighbours of $v$ in $G$. So $v$ has degree $d$ in $G_1$, and $w$ has degree $d-1$,
because it has lost the neighbour $u$. The vertices $v$ and $w$ are not adjacent in $G_1$. If we replace $w$ by a
copy of $v$ in $G_1$, we get a graph without a clique with $r+1$ elements that has $|E(G)|-(d-1)+d=|E(G)|+1$ edges,
a contradiction.

(3) We write $u\sim v$ if $u=v$ or if $u$ and $v$ are not adjacent. By (2) this is an equivalence relation on $V(G)$.
Two vertices are adjacent if and only if they belong to different classes, so $G$ is a complete multipartite graph whose
parts are the classes. If we choose an element of every class, we get a clique, so there are at most $r$ classes. We
add empty parts and get parts $V_1,\dots,V_r$.

Suppose that $|V_i|\geq|V_j|+2$ for some $i$ and $j$. We move an element $v$ from $V_i$ to $V_j$ and consider the
complete multipartite graph with the new parts. It has no clique with $r+1$ elements, because two elements of the
same part are not adjacent. The vertex $v$ loses the $|V_j|$ neighbours in $V_j$ and gains $|V_i|-1$ neighbours, and
no other pair of vertices changes. So the new graph has more edges than $G$, a contradiction.
:::

:::{prf:theorem} Turán's theorem
:label: thm-turan

Let $r\geq1$ and $n\geq0$ be integers. Then $\mathrm{ex}(n,K_{r+1})=t_r(n)$, and a graph with $n$ vertices is
extremal for $K_{r+1}$ if and only if it is isomorphic to $T_r(n)$.

In other words, a graph with $n$ vertices that has no clique with $r+1$ elements has at most $t_r(n)$ edges, and if
it has $t_r(n)$ edges, it is isomorphic to the Turán graph $T_r(n)$.
:::

:::{prf:proof}
The edgeless graph with $n$ vertices is $K_{r+1}$-free, so there is an extremal graph for $K_{r+1}$ with $n$ vertices by
{prf:ref}`prop-extremal-number`. By {prf:ref}`prop-extremal-graphs-multipartite`
and {prf:ref}`prop-turan-graph` every extremal graph for $K_{r+1}$ with $n$ vertices is isomorphic to $T_r(n)$. So
$T_r(n)$ is extremal and $\mathrm{ex}(n,K_{r+1})=t_r(n)$. The second formulation follows because a graph is
$K_{r+1}$-free if and only if it has no clique with $r+1$ elements, by
{prf:ref}`prop-clique-complete-subgraph`.
:::

:::{prf:corollary} Bound for the number of edges
:label: cor-turan-bound

Let $r\geq1$, and let $G$ be a graph with $n$ vertices that has no clique with $r+1$ elements. Then

$$
|E(G)|\leq\Bigl(1-\frac{1}{r}\Bigr)\frac{n^2}{2}.
$$

Equality holds if and only if $r$ divides $n$ and $G$ is isomorphic to $T_r(n)$.
:::

:::{prf:proof}
By {prf:ref}`thm-turan` we have $|E(G)|\leq t_r(n)$, with equality if and only if $G$ is isomorphic to $T_r(n)$.
By {prf:ref}`prop-turan-number` the number $t_r(n)$ is at most the right hand side, with equality if and only
if $r$ divides $n$.
:::

:::{prf:corollary} Bound for the minimum degree
:label: cor-turan-minimum-degree

Let $r\geq1$, and let $G$ be a graph with $n\geq1$ vertices that has no clique with $r+1$ elements. Then
$\delta(G)\leq\bigl(1-\frac{1}{r}\bigr)n$.
:::

:::{prf:proof}
By {prf:ref}`thm-degree-sum` and {prf:ref}`cor-turan-bound` we have
$n\,\delta(G)\leq2|E(G)|\leq\bigl(1-\frac{1}{r}\bigr)n^2$.
:::

:::{prf:corollary} Mantel's theorem
:label: cor-mantel

A graph with $n$ vertices that has no triangle has at most $\lfloor n^2/4\rfloor$ edges. It has exactly
$\lfloor n^2/4\rfloor$ edges if and only if it is a complete bipartite graph with a bipartition $(A,B)$ such that
$|A|=\lfloor n/2\rfloor$ and $|B|=\lceil n/2\rceil$.
:::

:::{prf:proof}
A triangle is a clique with three elements, so we can apply {prf:ref}`thm-turan` with $r=2$. By
{prf:ref}`prop-turan-number` we have $t_2(n)=\lfloor n^2/4\rfloor$. By {prf:ref}`prop-turan-graph` the
parts of $T_2(n)$ have $\lfloor n/2\rfloor$ and $\lceil n/2\rceil$ elements.
:::

How the number of edges behaves if another graph is forbidden is the subject of [](#sec-erdos-stone-theorem).

% history

The *Handbook of combinatorics* attributes the case of triangles to a paper of Mantel from 1907, and it says
that the theorem of Turán from 1941 was the starting point of extremal graph theory
(Chapter 23, Section 1.1 of {cite}`HandbookCombinatorics1995`). Erdős and Stone write in 1946 that, as far as they know,
Turán's theorem is the first result on the configurations that a graph with many edges must contain
(Introduction of {cite}`ErdosStone1946`). Turán wrote in 1954 that he had found his theorem in 1940. In the appendix of this paper
he repeats the proof of his Hungarian paper of 1941, with some simplifications (p. 20 and Appendix, pp. 26–30 of
{cite}`Turan1954`). We have not seen the papers of Mantel of 1907 and of Turán of 1941.

The proof given here is due to Zykov. His paper was received in 1947 and appeared in 1949. He says that a graph of
*density* $d$, which means a graph whose largest cliques have $d$ elements, is *maximally saturated* if no
graph with the same number of vertices and the same density has more edges. He proves that non-adjacency is a
transitive relation in such a graph, and he describes these graphs up to isomorphism
(Chapter 4, §3 of {cite}`Zykov1949`). Turán's paper is not in his list of references. Diestel writes that the second proof in his
book is a version of Zykov's proof that is due to Brandt (Chapter 7, notes of {cite}`Diestel2025`). Katona, Nemetz, and
Simonovits gave two other proofs in 1964 {cite:p}`KatonaNemetzSimonovits1964`. The notation follows
Diestel (Section 7.1 of {cite}`Diestel2025`), and {prf:ref}`cor-turan-bound` follows Zhao (Corollary 1.2.6 of {cite}`Zhao2023`).

The bound for the minimum degree is called Zarankiewicz's theorem by Andrásfai, Erdős, and Sós, who remark that it
is an easy consequence of Turán's theorem (Theorem 0.2 of {cite}`AndrasfaiErdosSos1974`). Turán had shown in 1954 how the result
of Zarankiewicz, which he dates to 1947, follows from his own theorem (pp. 22–23 of {cite}`Turan1954`).

% formalisation-note

The results of this page are formalised in Mathlib in the folder `Mathlib/Combinatorics/SimpleGraph`:
extremal numbers in the file `Extremal/Basic.lean` by Mitchell Horner, and Turán's theorem in
`Extremal/Turan.lean` by Jeremy Tan, where it is proved in the same way as here. The duplication of a vertex
is the operation `replaceVertex` in `Operations.lean`. There the Turán graph with $r=0$ is the
complete graph.
