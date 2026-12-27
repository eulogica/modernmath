(sec-erdos-stone-theorem)=
# The Erdős–Stone theorem

Turán's theorem gives the largest number of edges of a graph with $n$ vertices that has no complete subgraph with
$r+1$ vertices. For other forbidden graphs $H$ the exact number is known only in some cases, but its order of growth
is known as soon as $H$ is not bipartite. The number depends only on the chromatic number of $H$, up to an error that
is small compared with $n^2$. This follows from the Erdős–Stone theorem: a graph with slightly more edges than
the Turán graph contains not only a complete graph with $r+1$ vertices, but also a complete multipartite graph with
$r+1$ large parts.

This page contains the following statements.

* {prf:ref}`prop-extremal-number-monotone`: the quotient of $\mathrm{ex}(n,H)$ and $\binom{n}{2}$
  decreases.
* {prf:ref}`def-turan-density`: the Turán density.
* {prf:ref}`prop-turan-density`: basic properties of the Turán density.
* {prf:ref}`cor-turan-density-complete`: the Turán density of complete graphs.
* {prf:ref}`def-complete-equipartite-graph`: complete multipartite graphs with parts of equal size.
* {prf:ref}`prop-complete-equipartite-graph`: their edges and their subgraphs.
* {prf:ref}`thm-erdos-stone-minimum-degree`: the Erdős–Stone theorem for graphs of large minimum degree.
* {prf:ref}`lem-subgraph-minimum-degree`: subgraphs of large minimum degree.
* {prf:ref}`thm-erdos-stone`: the Erdős–Stone theorem.
* {prf:ref}`thm-erdos-simonovits`: the Erdős–Stone–Simonovits theorem on the Turán density.

Graphs are defined in {prf:ref}`def-graph`. A copy of $H$ in $G$ is a subgraph of $G$ that is isomorphic to $H$,
and $\mathrm{ex}(n,H)$ is the extremal number of {prf:ref}`def-extremal-number`.

:::{prf:proposition} Monotonicity
:label: prop-extremal-number-monotone

Let $H$ be a graph and let $n\geq2$ be an integer. Then

$$
\frac{\mathrm{ex}(n+1,H)}{\binom{n+1}{2}}\leq\frac{\mathrm{ex}(n,H)}{\binom{n}{2}}.
$$
:::

:::{prf:proof}
We may assume that there is an $H$-free graph with $n+1$ vertices, because otherwise the left hand side is $0$. Let $G$
be an extremal graph for $H$ with $n+1$ vertices. For every vertex $v$ the graph $G-v$ is $H$-free and has $n$
vertices, so it has at most $\mathrm{ex}(n,H)$ edges by {prf:ref}`prop-extremal-number`. An edge of $G$ is an
edge of $G-v$ for $n-1$ vertices $v$. So

$$
(n-1)\,\mathrm{ex}(n+1,H)=\sum_{v\in V(G)}|E(G-v)|\leq(n+1)\,\mathrm{ex}(n,H).
$$

We divide by $\frac12(n+1)n(n-1)$ and get the assertion.
:::

A decreasing sequence of numbers that are not negative converges to its infimum. So the following limit exists.

:::{prf:definition} Turán density
:label: def-turan-density

The *Turán density* of a graph $H$ is

$$
\pi(H)=\lim_{n\to\infty}\frac{\mathrm{ex}(n,H)}{\binom{n}{2}}.
$$
:::

:::{prf:proposition} Properties of the Turán density
:label: prop-turan-density

Let $H$ be a graph.

1. We have $\pi(H)\binom{n}{2}\leq\mathrm{ex}(n,H)$ for every $n\geq2$, and $\pi(H)$ is the largest number with this
   property.
1. We have $0\leq\pi(H)\leq1$.
1. If a graph $H'$ contains a copy of $H$, then $\pi(H)\leq\pi(H')$.
1. For every $\varepsilon>0$ there is an integer $n_0$ such that every graph with $n\geq n_0$ vertices and with at
   least $(\pi(H)+\varepsilon)\binom{n}{2}$ edges contains a copy of $H$.
1. If $\pi(H)\neq0$, then the quotient of $\mathrm{ex}(n,H)$ and $\pi(H)\binom{n}{2}$ converges to $1$ for
   $n\to\infty$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-extremal-number-monotone` the limit $\pi(H)$ is the infimum of the numbers
$\mathrm{ex}(n,H)/\binom{n}{2}$ for $n\geq2$.

(2) and (3) We have $0\leq\mathrm{ex}(n,H)\leq\binom{n}{2}$ and $\mathrm{ex}(n,H)\leq\mathrm{ex}(n,H')$ by
{prf:ref}`prop-extremal-number`.

(4) If $n$ is large, then $\mathrm{ex}(n,H)<(\pi(H)+\varepsilon)\binom{n}{2}$, and a graph with $n$ vertices and more
than $\mathrm{ex}(n,H)$ edges contains a copy of $H$ by {prf:ref}`prop-extremal-number`.

(5) We divide $\mathrm{ex}(n,H)/\binom{n}{2}$ by its limit.
:::

:::{prf:corollary} Turán density of complete graphs
:label: cor-turan-density-complete

Let $r\geq1$. The Turán density of a complete graph with $r+1$ vertices is $1-\frac{1}{r}$.
:::

:::{prf:proof}
By {prf:ref}`thm-turan` the extremal number is the number of edges $t_r(n)$ of the Turán graph $T_r(n)$. By
{prf:ref}`prop-turan-number` the difference of $t_r(n)$ and $\bigl(1-\frac1r\bigr)\frac{n^2}{2}$ is bounded for
fixed $r$, and the quotient of $\frac{n^2}{2}$ and $\binom{n}{2}$ converges to $1$.
:::

:::{prf:definition} Complete equipartite graph
:label: def-complete-equipartite-graph

Let $r,t\geq0$ be integers. The *complete equipartite graph* $K_r(t)$ is the complete multipartite graph with
vertex set $\{1,\dots,r\}\times\{1,\dots,t\}$ and with the $r$ parts $\{i\}\times\{1,\dots,t\}$, where $1\leq i\leq r$.
:::

So a graph $G$ contains a copy of $K_r(t)$ if and only if there are pairwise disjoint sets $A_1,\dots,A_r$ of vertices
of $G$ with $t$ elements such that every element of $A_i$ is adjacent to every element of $A_j$ for all $i\neq j$. Two
elements of the same set $A_i$ may be adjacent. The graph $K_r(1)$ is a complete graph with $r$ vertices.

:::{prf:proposition} Properties of complete equipartite graphs
:label: prop-complete-equipartite-graph

Let $r\geq1$ and $t\geq0$ be integers.

1. The graph $K_r(t)$ is isomorphic to the Turán graph $T_r(rt)$. All its vertices have degree $(r-1)t$, and it has
   $\binom{r}{2}t^2$ edges.
1. The graph $K_r(t)$ is $r$-colourable. A finite graph $H$ with at most $t$ vertices is $r$-colourable if and only
   if $H$ is isomorphic to a subgraph of $K_r(t)$.
:::

:::{prf:proof}
(1) All the parts have $t$ elements, so the first assertion follows from {prf:ref}`prop-turan-graph`. A vertex is
adjacent to the elements of the $r-1$ other parts. For any two of the parts there are $t^2$ edges between them.

(2) The map $(i,j)\mapsto i$ is an $r$-colouring of $K_r(t)$. So every graph that is isomorphic to a subgraph of $K_r(t)$
is $r$-colourable by {prf:ref}`prop-colouring-homomorphism`. Conversely, let $H$ have at most $t$ vertices, and let
$c$ be an $r$-colouring of $H$. For every $i$ let $g_i$ be an injective map from the colour class of $i$ to
$\{1,\dots,t\}$. The map $v\mapsto(c(v),g_{c(v)}(v))$ is injective, and it is a homomorphism from $H$ to $K_r(t)$,
because adjacent vertices have different colours. So $H$ is isomorphic to a subgraph of $K_r(t)$ by
{prf:ref}`prop-graph-homomorphism-image`.
:::

:::{prf:theorem} Erdős–Stone theorem for the minimum degree
:label: thm-erdos-stone-minimum-degree

Let $r,t\geq1$ be integers and let $\varepsilon>0$. There is an integer $n_0$ such that every graph $G$ with $n\geq n_0$
vertices and with

$$
\delta(G)\geq\Bigl(1-\frac1r+\varepsilon\Bigr)n
$$

contains a copy of $K_{r+1}(t)$.
:::

:::{prf:proof}
We use induction on $r$. Let $T=\lceil2t/\varepsilon\rceil$. If $n$ is large, $G$ contains a copy of $K_r(T)$: if $r=1$,
this is an edgeless graph with $T$ vertices, and if $r\geq2$, this holds by the induction hypothesis, because
$1-\frac1r>1-\frac1{r-1}$. So there are pairwise disjoint sets $A_1,\dots,A_r$ with $T$ elements such that the elements
of different sets are adjacent. Let $K$ be their union, and let $W$ be the set of the vertices $x\notin K$ that have at
least $t$ neighbours in each of the sets $A_1,\dots,A_r$.

A vertex $x\notin K\cup W$ has less than $t$ neighbours in one of the sets $A_i$, so it has at most $(r-1)T+t$ neighbours
in $K$. Every vertex has at most $rT$ neighbours in $K$. We count the pairs $(z,x)$ of adjacent vertices with $z\in K$
and get

$$
rT\Bigl(1-\frac1r+\varepsilon\Bigr)n\leq\sum_{z\in K}d(z)\leq\bigl((r-1)T+t\bigr)n+\bigl(|W|+rT\bigr)rT.
$$

The left hand side is $(r-1)Tn+r\varepsilon Tn$, and $r\varepsilon T\geq2t$. So $tn\leq(|W|+rT)rT$. Since $r$, $t$, and
$T$ do not depend on $n$, we have $|W|>(t-1)\binom{T}{t}^r$ if $n$ is large.

For every $x\in W$ we choose sets $B_i(x)\subseteq A_i\cap N(x)$ with $t$ elements, for $1\leq i\leq r$. There are at
most $\binom{T}{t}^r$ possibilities for $(B_1(x),\dots,B_r(x))$. So by {prf:ref}`thm-pigeonhole` there are $t$
elements of $W$ for which these sets are the same sets $B_1,\dots,B_r$. Let $B_{r+1}$ be the set of these $t$ elements. The sets $B_1,\dots,B_{r+1}$ are pairwise
disjoint, and elements of different sets are adjacent. So $G$ contains a copy of $K_{r+1}(t)$.
:::

:::{prf:lemma} Subgraphs of large minimum degree
:label: lem-subgraph-minimum-degree

Let $c\geq0$ and $\varepsilon>0$ be real numbers with $c+\varepsilon\leq1$. Let $G$ be a graph with
$n\geq4/\varepsilon$ vertices and with at least $(c+\varepsilon)\frac{n^2}{2}$ edges. Then there is a set $U$ of $m$
vertices of $G$ with $m>\frac12\sqrt{\varepsilon}\,n$ such that
$\delta(G[U])\geq\bigl(c+\frac{\varepsilon}{2}\bigr)m$.
:::

:::{prf:proof}
We begin with $U=V(G)$. As long as $G[U]$ has a vertex whose degree is less than
$\bigl(c+\frac\varepsilon2\bigr)|U|$, we remove such a vertex from $U$. Let $U$ be the set that we have at the end, and let
$m$ be the number of its elements. When $U$ has $j$ elements and a vertex is removed, less than
$\bigl(c+\frac\varepsilon2\bigr)j$ edges disappear. So altogether at most

$$
\Bigl(c+\frac\varepsilon2\Bigr)\sum_{j=1}^nj=\Bigl(c+\frac\varepsilon2\Bigr)\frac{n^2+n}{2}
\leq\Bigl(c+\frac\varepsilon2\Bigr)\frac{n^2}{2}+\frac n2
$$

edges disappear, and

$$
|E(G[U])|\geq\frac{\varepsilon n^2}{4}-\frac n2\geq\frac{\varepsilon n^2}{8}>0,
$$

because $n\geq4/\varepsilon$. So $U\neq\emptyset$, and by {prf:ref}`prop-maximal-number-of-edges` we have
$|E(G[U])|\leq\binom m2<\frac{m^2}{2}$. Hence $m^2>\frac{\varepsilon n^2}{4}$. By construction every vertex of $G[U]$ has
degree at least $\bigl(c+\frac\varepsilon2\bigr)m$.
:::

:::{prf:theorem} Erdős–Stone theorem
:label: thm-erdos-stone

Let $r,t\geq1$ be integers and let $\varepsilon>0$. There is an integer $n_0$ such that every graph with $n\geq n_0$
vertices and with at least

$$
\Bigl(1-\frac1r+\varepsilon\Bigr)\frac{n^2}{2}
$$

edges contains a copy of $K_{r+1}(t)$.
:::

:::{prf:proof}
If $\varepsilon>\frac1r$, no graph with $n\geq1$ vertices has so many edges, by
{prf:ref}`prop-maximal-number-of-edges`. So let $\varepsilon\leq\frac1r$, and let $n\geq4/\varepsilon$. By
{prf:ref}`lem-subgraph-minimum-degree` with $c=1-\frac1r$ the graph has an induced subgraph with
$m>\frac12\sqrt\varepsilon\,n$ vertices and with minimum degree at least
$\bigl(1-\frac1r+\frac\varepsilon2\bigr)m$. If $n$ is large, then $m$ is large, and the subgraph contains a copy of
$K_{r+1}(t)$ by {prf:ref}`thm-erdos-stone-minimum-degree`.
:::

:::{prf:theorem} Erdős–Stone–Simonovits theorem
:label: thm-erdos-simonovits

Let $H$ be a finite graph that has at least one edge. Then

$$
\lim_{n\to\infty}\frac{\mathrm{ex}(n,H)}{\binom n2}=\pi(H)=1-\frac{1}{\chi(H)-1}.
$$
:::

:::{prf:proof}
Let $r=\chi(H)-1$. Since $H$ has an edge, $r\geq1$ by {prf:ref}`prop-small-chromatic-number`. The Turán graph
$T_r(n)$ is $r$-colourable by {prf:ref}`prop-turan-graph`, and $H$ is not. So $T_r(n)$ is $H$-free by
{prf:ref}`prop-colouring-homomorphism`, and $\mathrm{ex}(n,H)\geq t_r(n)$. The quotient of $t_r(n)$ and
$\binom n2$ converges to $1-\frac1r$ by {prf:ref}`prop-turan-number`, so $\pi(H)\geq1-\frac1r$.

Let $\varepsilon>0$ and let $t$ be the number of vertices of $H$. The graph $H$ is $(r+1)$-colourable, so $K_{r+1}(t)$
contains a copy of $H$ by {prf:ref}`prop-complete-equipartite-graph`, and every $H$-free graph is
$K_{r+1}(t)$-free. By {prf:ref}`thm-erdos-stone` we have
$\mathrm{ex}(n,H)\leq\bigl(1-\frac1r+\varepsilon\bigr)\frac{n^2}{2}$ for all large $n$, so
$\pi(H)\leq1-\frac1r+\varepsilon$. This holds for every $\varepsilon>0$.
:::

If $H$ is bipartite and has an edge, then $\chi(H)=2$ and $\pi(H)=0$. In this case the theorem says only that
$\mathrm{ex}(n,H)$ is small compared with $n^2$. [](#sec-zarankiewicz-problem) proves a better bound.

% history

Erdős and Stone proved {prf:ref}`thm-erdos-stone` in 1946. They state it first for the complement, and they give
the formulation used here afterwards (pp. 1087–1088 of {cite}`ErdosStone1946`). The *Handbook of combinatorics* calls it
the fundamental theorem of extremal graph theory (Chapter 23, Section 1.4 of {cite}`HandbookCombinatorics1995`). The proof
given here is the one of the *Handbook*, without its estimate of how large $t$ can be. It passes to a subgraph of
large minimum degree and then uses induction on $r$. Diestel derives the theorem from the regularity lemma
(Section 7.5 of {cite}`Diestel2025`).

{prf:ref}`thm-erdos-simonovits` is due to Erdős and Simonovits, who prove it for a finite set of forbidden graphs
(Theorem 1 of {cite}`ErdosSimonovits1966`). Diestel remarks that this application was found only twenty years after the
theorem of Erdős and Stone (Chapter 7, notes of {cite}`Diestel2025`). That the quotient of the extremal number and the number
of all pairs is monotone was proved in 1964 by Katona, Nemetz, and Simonovits, more generally for sets with $m$ elements
in place of edges (Theorem 1 and Corollary 1 of {cite}`KatonaNemetzSimonovits1964`). Zhao calls the limit the Turán density
(Definition 1.3.2 of {cite}`Zhao2023`).

% formalisation-note

The Turán density and the theorem on the minimum degree are formalised in Mathlib in the files
`TuranDensity.lean` and `ErdosStoneSimonovits.lean` of the folder
`Mathlib/Combinatorics/SimpleGraph/Extremal`, both by Mitchell Horner. The complete equipartite graphs are in the
file `CompleteMultipartite.lean` of the folder `Mathlib/Combinatorics/SimpleGraph`. The version of the
Erdős–Stone theorem for the number of edges and the theorem of Erdős and Simonovits are not in Mathlib at the version
used here.
