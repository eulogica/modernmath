(sec-weights-uncolourable-hypergraphs)=
# Weights on hypergraphs that are not $j$-colourable

A proper colouring of a hypergraph gives a colour to every vertex in such a way that no edge has all its vertices in one colour. Suppose
that every edge of a finite hypergraph has at least two vertices and that the hypergraph has no proper colouring with a given large number
of colours. Then there are probability distributions on its edges and on its vertices with the following property. For every set of at least
two vertices it seldom happens, in comparison with the weight of the set, that a random edge contains the set and that a random vertex of
this edge belongs to the set. For example, the complete graph with $j+1$ vertices has no proper colouring with $j$ colours. If an edge is
chosen at random, all edges with the same probability, then it is equal to a given pair of vertices with the probability $\frac2{j(j+1)}$,
while each vertex has the weight $\frac1{j+1}$ in the uniform distribution. So this probability is only $\frac1j$ times the weight
$\frac2{j+1}$ of the pair. The general theorem also gives a positive number for each vertex, which describes how a random vertex of an edge
is chosen and which satisfies an equation with the other weights. If the edges are the supports of linear relations with the coefficients
$1$ and $-1$ in an abelian group, then the entropy of random sums of these relations restricts the sizes and the overlaps of the edges.

This page contains, as its main results, a condition under which a finite hypergraph has a proper colouring
({prf:ref}`lem-partial-resampling`); the existence of the weights on a hypergraph without a proper colouring
({prf:ref}`thm-hypergraph-colouring-weights`); and a proposition on the edges that are supports of relations in an abelian group: edges of
small size have little weight in total, and there is a lower bound for the overlaps ({prf:ref}`prop-hypergraph-weights-overlap`).

It also contains the definition of a proper colouring ({prf:ref}`def-hypergraph-proper-colouring`); a consequence of the lemma for
hypergraphs in which every vertex belongs to few edges ({prf:ref}`cor-hypergraph-colouring-bounded-degree`); the weights for a given
distribution on every edge ({prf:ref}`prop-dual-weights-uncolourable-hypergraph`); the weights on a complete graph
({prf:ref}`ex-weights-on-a-complete-graph`); the division of the edges into dyadic scales ({prf:ref}`def-dyadic-scales-of-edges` and
{prf:ref}`lem-rates-at-a-dyadic-scale`) and two sums over the scales ({prf:ref}`lem-sums-over-dyadic-scales`); the combination of the
theorem and the proposition for families of group elements ({prf:ref}`cor-weights-for-signed-relations`); and an example with only one edge
({prf:ref}`ex-weights-of-one-circuit`).

**Conventions.** The number of elements of a finite set $B$ is $|B|$, and logarithms are natural. An empty sum is $0$, and an empty product
is $1$. If a set $V$ is given, then a sum over all $B\ni i$ is a sum over the subsets $B$ of $V$ that contain $i$. In the same way, in a sum
over all $e\ni i$ or $e\supseteq B$ the letter $e$ runs over the edges with this property. The entropy of a discrete random variable $X$ is
$H(X)$ ({prf:ref}`def-shannon-entropy`); so hypergraphs are denoted by $H$ only in the first three sections, in which no entropy occurs. For
a finite set $V$ the space $\mathbb{R}^V$ has the inner product $\langle x,y\rangle=\sum_{i\in V}x_iy_i$ and the norm $|x|=\langle
x,x\rangle^{1/2}$.

(sec-proper-colourings-of-hypergraphs)=
## Proper colourings

:::{prf:definition} Proper colouring of a hypergraph
:label: def-hypergraph-proper-colouring

Let $H$ be a hypergraph, let $j\geq1$ be an integer, and let $c\colon V(H)\to\{1,\dots,j\}$ be a map. A set $B\subseteq V(H)$ is
*monochromatic* under $c$ if $B\subseteq c^{-1}(k)$ for some $k\in\{1,\dots,j\}$. The map $c$ is a *proper $j$-colouring* of $H$ if no edge
of $H$ is monochromatic under $c$. The hypergraph $H$ is *$j$-colourable* if it has a proper $j$-colouring.
:::

A set with at most one element is monochromatic under every map. So a hypergraph with an edge that has at most one element is not
$j$-colourable for any $j$. A hypergraph without edges is $j$-colourable for every $j\geq1$. If the edges of $H$ are the sets $\{x,y\}$ of
two adjacent vertices of a graph, then the proper $j$-colourings of $H$ are the $j$-colourings of the graph; compare
{prf:ref}`def-graph-colouring`.

(sec-partial-resampling)=
## Partial resampling

The next lemma belongs to the following procedure. Give every vertex a random colour. As long as there is a monochromatic edge $e$, choose
at random a set $B\subseteq e$ that contains a fixed vertex $r(e)$ of $e$, and give new random colours to the vertices in $B$. In general
only a part of the edge is coloured again. The numbers $z_B$ of the lemma determine the probabilities with which the sets $B$ are chosen.

:::{prf:lemma} Partial resampling
:label: lem-partial-resampling

Let $H$ be a finite hypergraph, let $j\geq1$ be an integer, let $s>0$ be a real number, and for every nonempty set $B\subseteq V(H)$ let
$z_B\geq0$ be a real number. Suppose that the following two conditions hold.

1. For every vertex $i$

   $$
     \sum_{B\ni i}(1+s)^{|B|}\,j^{1-|B|}\,z_B\leq s .
   $$
1. Every edge $e$ contains a vertex $r(e)$ such that the sum of the numbers $z_B$ over all sets $B$ with $r(e)\in B\subseteq e$ is at least
   $1$.

Then $H$ is $j$-colourable.
:::

:::{prf:proof}
Let $V=V(H)$, and let $\mathcal{B}$ be the finite set of all nonempty subsets of $V$. For $B\in\mathcal{B}$ let

$$
\gamma_B=j^{1-|B|}z_B\qquad\text{and}\qquad y_B=(1+s)^{|B|}\gamma_B .
$$

So (1) says that

$$
\sum_{B\ni i}y_B\leq s\qquad(i\in V) .
$$ (eq-resampling-budget)

Suppose that $H$ is not $j$-colourable. For every edge $e$ we fix a vertex $r(e)$ as in (2), and we fix a linear order of the finite set of
the edges. For an edge $e$ and $B\in\mathcal{B}$ let $p_e(B)$ be the quotient of $z_B$ and the sum of the $z_{B'}$ over all $B'$ with
$r(e)\in B'\subseteq e$, if $r(e)\in B\subseteq e$, and let $p_e(B)=0$ for all other $B$. By (2) the denominator is at least $1$. So

$$
0\leq p_e(B)\leq z_B\qquad\text{and}\qquad\sum_{B\in\mathcal{B}}p_e(B)=1 .
$$

*Words.* Let $N\geq1$ be an integer, and let $\mathcal{X}$ be the set of all families $x=(x_{i,k})$ of elements of $\{1,\dots,j\}$ with the
indices $i\in V$ and $0\leq k<N$. We regard $x_{i,0},x_{i,1},\dots$ as the colours that the vertex $i$ receives one after the other. A
*word* is a sequence $W=(B_1,\dots,B_N)$ of elements of $\mathcal{B}$. For $i\in V$ and $1\leq n\leq N$ let $s_i(n)$ be the number of the
indices $k<n$ with $i\in B_k$, and let $c_n(i)=x_{i,s_i(n)}$. This is defined because $s_i(n)\leq n-1<N$. Since $H$ is not $j$-colourable,
there is an edge that is monochromatic under $c_n$. Let $e_n$ be the first such edge in the fixed order. The map $c_n$ and the edge $e_n$
depend only on $x$ and on $B_1,\dots,B_{n-1}$. Let

$$
\omega_x(W)=\prod_{n=1}^Np_{e_n}(B_n) .
$$

We sum over $B_N$ first, then over $B_{N-1}$, and so on, and obtain

$$
\sum_{W\in\mathcal{B}^N}\omega_x(W)=1\qquad(x\in\mathcal{X}) .
$$ (eq-resampling-total-weight)

*Levels.* Let $W=(B_1,\dots,B_N)$ be a word. We define integers $\ell(n)\geq1$ for $n=1,\dots,N$ one after the other: $\ell(n)$ is $1$ plus
the largest of the numbers $\ell(k)$ with $k<n$ and $B_k\cap B_n\neq\emptyset$, and $\ell(n)=1$ if there is no such $k$. So if $k<n$ and
$B_k\cap B_n\neq\emptyset$, then $\ell(k)<\ell(n)$. Hence the sets $B_n$ with the same number $\ell(n)=l$ are pairwise disjoint, and they
are different for different $n$, because they are not empty. Let $R_l$ be the set of the $B_n$ with $\ell(n)=l$, and let $h$ be the largest
of the numbers $\ell(n)$. By the definition of $\ell(n)$, every member of $R_{l+1}$ with $1\leq l<h$ meets a member of $R_l$, and none of
the sets $R_1,\dots,R_h$ is empty. The sequence $\tau(W)=(R_1,\dots,R_h)$ is the *type* of $W$.

We consider all sequences of this kind. Let $\mathcal{T}$ be the set of the finite sequences $\tau=(R_1,\dots,R_h)$ with $h\geq1$ such that
every $R_l$ is a nonempty set of pairwise disjoint elements of $\mathcal{B}$ and every member of $R_{l+1}$, for $1\leq l<h$, meets a member
of $R_l$. Let $\mathcal{T}_N$ be the set of the $\tau\in\mathcal{T}$ with $|R_1|+\dots+|R_h|=N$. It is finite, and it contains the types of
all words in $\mathcal{B}^N$. For $\tau=(R_1,\dots,R_h)\in\mathcal{T}_N$, $1\leq l\leq h$, and $B\in R_l$ let $Z_\tau(l,B)$ be the set of
the pairs $(i,k)$ such that $i\in B$ and $k$ is the number of the indices $l'<l$ for which $i$ belongs to a member of $R_{l'}$. This is a
subset of $V\times\{0,\dots,N-1\}$ with $|B|$ elements, because $l\leq h\leq N$. For different pairs $(l,B)$ these sets are disjoint: if
$l=l'$, then the two sets of vertices are disjoint; if $l<l'$, then for a common vertex $i$ the number that belongs to $l'$ is larger.

*The type determines the word.* We show two properties of a word $W$ with the type $\tau=(R_1,\dots,R_h)$. The first one is that

$$
\{(i,s_i(n)):i\in B_n\}=Z_\tau(\ell(n),B_n)\qquad(1\leq n\leq N) .
$$ (eq-resampling-cells)

Indeed, let $i\in B_n$. If $k\neq n$ is another index with $i\in B_k$, then $k<n$ if and only if $\ell(k)<\ell(n)$, since $B_k$ and $B_n$
meet. So $s_i(n)$ is the number of the indices $k$ with $i\in B_k$ and $\ell(k)<\ell(n)$. For every level there is at most one such $k$.
This proves {eq}`eq-resampling-cells`.

The second property is that for every $x\in\mathcal{X}$ there is at most one word $W$ with the type $\tau$ and with $\omega_x(W)>0$. Suppose
that $W=(B_1,\dots,B_N)$ and $W'=(B_1',\dots,B_N')$ are two different words with these properties, and let $n$ be the first index with
$B_n\neq B_n'$. Then the edge $e_n$ is the same for both words. Let $i=r(e_n)$. Since $p_{e_n}(B_n)>0$ and $p_{e_n}(B_n')>0$, the vertex $i$
belongs to $B_n$ and to $B_n'$. Let $k$ be the number of the indices $n'<n$ with $i\in B_{n'}$, which is the same for both words. The
members of the word $W$ that contain $i$ have strictly increasing levels, in their order in the word. So $B_n$ is the member that contains
$i$ of the set $R_l$, where $l$ is the $(k+1)$-st number such that a member of $R_l$ contains $i$. This description uses only $\tau$, $i$,
and $k$. So $B_n=B_n'$, a contradiction.

*The mean value.* Let $\tau=(R_1,\dots,R_h)\in\mathcal{T}_N$, and let $W$ be a word with the type $\tau$ and with $\omega_x(W)>0$. For every
$n$ we have $B_n\subseteq e_n$, because $p_{e_n}(B_n)>0$. So $c_n$ is constant on $B_n$, and by {eq}`eq-resampling-cells` the family $x$ is
constant on the set $Z_\tau(\ell(n),B_n)$. Moreover $\omega_x(W)\leq z_{B_1}\cdots z_{B_N}$. With the second property we conclude: the sum
of $\omega_x(W)$ over all words $W$ with the type $\tau$ is at most $\prod_{l=1}^h\prod_{B\in R_l}z_B$, and it is $0$ if there are $l$ and
$B\in R_l$ such that $x$ is not constant on $Z_\tau(l,B)$. The sets $Z_\tau(l,B)$ are pairwise disjoint and have $|B|$ elements. So the
proportion of the $x\in\mathcal{X}$ that are constant on each of them is the product of the numbers $j\cdot j^{-|B|}$. It follows that

$$
\frac1{|\mathcal{X}|}\sum_{x\in\mathcal{X}}\ \sum_{W:\,\tau(W)=\tau}\omega_x(W)\leq\gamma(\tau),
\qquad\text{where}\quad\gamma(\tau)=\prod_{l=1}^h\prod_{B\in R_l}\gamma_B .
$$

We add these inequalities for all $\tau\in\mathcal{T}_N$. By {eq}`eq-resampling-total-weight` the sum of the left sides is $1$. Hence

$$
1\leq\sum_{\tau\in\mathcal{T}_N}\gamma(\tau)\qquad(N\geq1) .
$$ (eq-resampling-lower-bound)

*The sum over all types.* For a nonempty set $R$ of pairwise disjoint elements of $\mathcal{B}$ let $y(R)=\prod_{B\in R}y_B$, and for
$h\geq1$ let $S_h(R)$ be the sum of $\gamma(\tau)$ over all $\tau\in\mathcal{T}$ that have at most $h$ members and have the first member
$R$. We prove by induction on $h$ that $S_h(R)\leq y(R)$. For $h=1$ this holds because $S_1(R)=\prod_{B\in R}\gamma_B$ and $\gamma_B\leq
y_B$. Suppose that it holds for $h$. Let $U$ be the union of the members of $R$. We split off the first member of a sequence and get

$$
S_{h+1}(R)=\prod_{B\in R}\gamma_B\cdot\Big(1+\sum_{R'}S_h(R')\Big)\leq\prod_{B\in R}\gamma_B\cdot\Big(1+\sum_{R'}y(R')\Big) ,
$$

where $R'$ runs over the nonempty sets of pairwise disjoint elements of $\mathcal{B}$ that all meet $U$. We claim that

$$
1+\sum_{R'}y(R')\leq\prod_{i\in U}\Big(1+\sum_{B'\ni i}y_{B'}\Big) .
$$ (eq-resampling-product-over-vertices)

If we expand the product on the right, then we get a sum over all maps that assign to each $i\in U$ either nothing or a set
$B'\in\mathcal{B}$ with $i\in B'$, and the term of such a map is the product of the numbers $y_{B'}$ of the assigned sets. We fix a linear
order of $V$. To a set $R'$ as above we let correspond the map that assigns each $B'\in R'$ to the least element of $B'\cap U$, and nothing
to the other elements of $U$. It is well defined, since the members of $R'$ are pairwise disjoint. The term of this map is $y(R')$, and $R'$
is the set of the assigned sets. So different sets $R'$ give different maps, which are also different from the map that assigns nothing and
has the term $1$. All terms are $\geq0$, and {eq}`eq-resampling-product-over-vertices` follows. By {eq}`eq-resampling-budget` the right side
of {eq}`eq-resampling-product-over-vertices` is at most $(1+s)^{|U|}=\prod_{B\in R}(1+s)^{|B|}$. So $S_{h+1}(R)\leq\prod_{B\in
R}(1+s)^{|B|}\gamma_B=y(R)$.

Let $C$ be the sum of $y(R)$ over all nonempty sets $R$ of pairwise disjoint elements of $\mathcal{B}$. It is a finite sum. For every
$m\geq1$ the sequences in $\mathcal{T}_1\cup\dots\cup\mathcal{T}_m$ have at most $m$ members, and the sets
$\mathcal{T}_1,\mathcal{T}_2,\dots$ are pairwise disjoint. So

$$
\sum_{N=1}^m\ \sum_{\tau\in\mathcal{T}_N}\gamma(\tau)\leq\sum_RS_m(R)\leq C .
$$

By {eq}`eq-resampling-lower-bound` the left side is at least $m$. This is a contradiction for $m>C$. So $H$ is $j$-colourable.
:::

:::{prf:corollary} Hypergraphs in which every vertex belongs to few edges
:label: cor-hypergraph-colouring-bounded-degree

Let $j\geq1$, $k\geq2$, and $d\geq0$ be integers, and let $H$ be a finite hypergraph in which every edge has at least $k$ elements and every
vertex belongs to at most $d$ edges. If

$$
\exp(1)\,k\,d\leq j^{k-1} ,
$$

then $H$ is $j$-colourable.
:::

:::{prf:proof}
For every edge $e$ we choose a set $e'\subseteq e$ with $k$ elements. Let $z_B=1$ if $B=e'$ for an edge $e$, and $z_B=0$ for all other
nonempty sets $B\subseteq V(H)$. We verify the conditions of {prf:ref}`lem-partial-resampling` for $s=\frac1{k-1}$. Condition (2) holds for
every $r(e)\in e'$. Let $i$ be a vertex. The number of the sets $B\ni i$ with $z_B=1$ is at most the number of the edges that contain $i$,
so it is at most $d$. Hence the sum in (1) is at most $d\,(1+s)^kj^{1-k}$, and we have to show that $d\,(1+s)^ks^{-1}\leq j^{k-1}$. Since
$1+s=\frac k{k-1}$, we have

$$
(1+s)^ks^{-1}=\Big(\frac k{k-1}\Big)^k(k-1)=k\Big(1+\frac1{k-1}\Big)^{k-1}\leq k\exp(1) ,
$$

because $1+t\leq\exp(t)$ for all real $t$ ({prf:ref}`prop-convex-elementary-functions`(1)). So the claim follows from the hypothesis.
:::

A condition of the same kind follows from the Lovász local lemma, applied to the events that single edges are monochromatic; compare
{prf:ref}`thm-lovasz-local-lemma` and {prf:ref}`cor-local-lemma-finite-products`. In {prf:ref}`lem-partial-resampling` the edges can have
very different sizes, and the numbers $z_B$ can be chosen freely. This freedom is what the next section uses.

(sec-weights-on-edges-and-vertices)=
## Weights on the edges and on the vertices

Suppose that a finite hypergraph is not $j$-colourable. Then there are no numbers $z_B$ that satisfy the conditions of
{prf:ref}`lem-partial-resampling`. Condition (2) follows if, for each edge $e$, a weighted mean of the sums that belong to the vertices of
$e$ is at least $1$. In this form both conditions are linear inequalities for the numbers $z_B$. A theorem of alternatives says that a
system of linear inequalities without a solution has multipliers with special properties, and these multipliers are the weights.

:::{prf:proposition} Weights for given distributions on the edges
:label: prop-dual-weights-uncolourable-hypergraph

Let $j\geq1$ be an integer, and let $H$ be a finite hypergraph that is not $j$-colourable and in which every edge has at least two elements.
For every edge $e$ let $(\alpha_i(e))_{i\in e}$ be a family of real numbers $\alpha_i(e)\geq0$ with $\sum_{i\in e}\alpha_i(e)=1$. Let
$q=\frac4j$. Then there are real numbers $\mu_e\geq0$ for $e\in E(H)$ and $\lambda_i>0$ for $i\in V(H)$ with

$$
\sum_{e\in E(H)}\mu_e=1,\qquad\sum_{i\in V(H)}\lambda_i=1 ,
$$

and

$$
\sum_{e\supseteq B}\mu_e\sum_{i\in B}\alpha_i(e)<q^{|B|-1}\sum_{i\in B}\lambda_i
\qquad\text{for every }B\subseteq V(H)\text{ with }|B|\geq2 .
$$ (eq-edge-and-vertex-weights)
:::

:::{prf:proof}
Let $V=V(H)$ and $E=E(H)$. A hypergraph without edges is $j$-colourable. So $E$ is not empty, and $V$ has at least two elements. Let
$\mathcal{B}_2$ be the set of the $B\subseteq V$ with $|B|\geq2$. We consider the following system of linear inequalities for a family
$(z_B)_{B\in\mathcal{B}_2}$ of real numbers:

$$
\begin{aligned}
z_B&\geq0&&(B\in\mathcal{B}_2), \\
\sum_{B\ni i}q^{|B|-1}z_B&\leq1&&(i\in V),
\end{aligned}
$$ (eq-vertex-budgets)

$$
\begin{aligned}
\sum_{B\subseteq e}z_B\sum_{i\in B}\alpha_i(e)&\geq1&&(e\in E),
\end{aligned}
$$ (eq-edge-requirements)

where $B$ runs over elements of $\mathcal{B}_2$.

*The system has no solution.* Suppose that $(z_B)$ is a solution, and let $z_B=0$ for $|B|=1$. For $|B|\geq2$ we have $|B|\leq2(|B|-1)$, so
$2^{|B|}j^{1-|B|}\leq4^{|B|-1}j^{1-|B|}=q^{|B|-1}$. So {eq}`eq-vertex-budgets` gives condition (1) of {prf:ref}`lem-partial-resampling` for
$s=1$. Let $e$ be an edge. By {eq}`eq-edge-requirements`

$$
\sum_{i\in e}\alpha_i(e)\Big(\sum_{B:\,i\in B\subseteq e}z_B\Big)=\sum_{B\subseteq e}z_B\sum_{i\in B}\alpha_i(e)\geq1 .
$$

The left side is a weighted mean of the numbers in the brackets. So at least one of these numbers, for a vertex $i=r(e)$ of $e$, is at least
$1$. This is condition (2) of the lemma. Hence $H$ is $j$-colourable, a contradiction.

*The multipliers.* We multiply the inequalities $z_B\geq0$ and {eq}`eq-edge-requirements` by $-1$, so that all inequalities of the system
have the sign $\leq$, and we apply {prf:ref}`thm-solvability-of-linear-inequalities` over the field $\mathbb{R}$. Since the system has no
solution, there are $\nu_B\geq0$ for $B\in\mathcal{B}_2$, $\lambda_i'\geq0$ for $i\in V$, and $\mu_e'\geq0$ for $e\in E$ with

$$
q^{|B|-1}\sum_{i\in B}\lambda_i'-\sum_{e\supseteq B}\mu_e'\sum_{i\in B}\alpha_i(e)=\nu_B\quad(B\in\mathcal{B}_2)
\qquad\text{and}\qquad\sum_{i\in V}\lambda_i'-\sum_{e\in E}\mu_e'<0 .
$$

Since the numbers $\nu_B$ are not negative, this gives

$$
\sum_{e\supseteq B}\mu_e'\sum_{i\in B}\alpha_i(e)\leq q^{|B|-1}\sum_{i\in B}\lambda_i'\quad(B\in\mathcal{B}_2)
\qquad\text{and}\qquad\sum_{e\in E}\mu_e'>\sum_{i\in V}\lambda_i' .
$$

The sum of the $\mu_e'$ is positive. We divide all $\mu_e'$ and all $\lambda_i'$ by it and may assume that it is $1$. Let $\mu_e=\mu_e'$,
let $\kappa=1-\sum_i\lambda_i'>0$, and let $\lambda_i=\lambda_i'+\frac\kappa{|V|}$. Then $\sum_i\lambda_i=1$ and $\lambda_i>\lambda_i'\geq0$
for all $i$. Since $q>0$, the inequalities {eq}`eq-edge-and-vertex-weights` hold.
:::

The proposition has the following meaning. Choose a random edge $e$ with the probabilities $\mu_e$, and then a random vertex $i$ of $e$ with
the probabilities $\alpha_i(e)$. The left side of {eq}`eq-edge-and-vertex-weights` is the probability that $B\subseteq e$ and $i\in B$. So
it is less than $q^{|B|-1}$ times the weight of the set $B$ in the distribution $\lambda$. In the next theorem the distributions
$(\alpha_i(e))$ are not given in advance. They depend on positive weights $w_i$ of the vertices, and these are obtained from $\mu$,
$\lambda$, and $\alpha$ again.

:::{prf:theorem} Weights on a hypergraph that is not $j$-colourable
:label: thm-hypergraph-colouring-weights

Let $j\geq1$ be an integer, and let $H$ be a finite hypergraph that is not $j$-colourable and in which every edge has at least two elements.
Let $m$ be the number of the vertices of $H$, and let $q=\frac4j$. Then there are real numbers

$$
\mu_e\geq0\quad(e\in E(H)),\qquad\lambda_i>0\quad\text{and}\quad w_i>0\quad(i\in V(H))
$$

with $\sum_e\mu_e=1$, $\sum_i\lambda_i=1$, and $\sum_iw_i=3$ such that for the numbers

$$
\alpha_i(e)=\frac{w_i^{-1/2}}{\sum_{k\in e}w_k^{-1/2}}\qquad(e\in E(H),\ i\in e)
$$

the following holds:

$$
\begin{aligned}
w_i&=\frac1m+\lambda_i+\sum_{e\ni i}\mu_e\,\alpha_i(e)&&\text{for every }i\in V(H),
\end{aligned}
$$ (eq-equation-for-vertex-weights)

$$
\begin{aligned}
\sum_{e\supseteq B}\mu_e\sum_{i\in B}\alpha_i(e)&<q^{|B|-1}\sum_{i\in B}\lambda_i
&&\text{for every }B\subseteq V(H)\text{ with }|B|\geq2 .
\end{aligned}
$$ (eq-weights-of-small-sets)
:::

:::{prf:proof}
Let $V=V(H)$ and $E=E(H)$. By {prf:ref}`prop-dual-weights-uncolourable-hypergraph` the set $E$ is not empty, since the sum of the $\mu_e$
there is $1$. So $V$ is not empty. Let

$$
K=\Big\{w\in\mathbb{R}^V:w_i\geq\frac1m\text{ for all }i\in V,\ \sum_{i\in V}w_i=3\Big\} .
$$

This set is convex, closed, and bounded, and it contains the point with all coordinates $\frac3m$. So it is a nonempty compact convex set
({prf:ref}`thm-heine-borel`(3)). For $w\in K$, $e\in E$, and $i\in e$ let $\alpha_i(e;w)=w_i^{-1/2}/\sum_{k\in e}w_k^{-1/2}$. These are
positive numbers with $\sum_{i\in e}\alpha_i(e;w)=1$, and they are continuous functions of $w\in K$
({prf:ref}`prop-exponential-logarithm-powers`(3) and {prf:ref}`lem-continuous-real-functions`(1)).

*A continuous choice of $\mu$ and $\lambda$.* Let $P$ be the set of the pairs $(\mu,\lambda)$ of families $\mu=(\mu_e)_{e\in E}$ and
$\lambda=(\lambda_i)_{i\in V}$ of real numbers with $\mu_e\geq0$, $\lambda_i>0$, $\sum_e\mu_e=1$, and $\sum_i\lambda_i=1$. For
$(\mu,\lambda)\in P$ and $w\in K$ let $g_{\mu,\lambda}(w)$ be the minimum of the numbers

$$
q^{|B|-1}\sum_{i\in B}\lambda_i-\sum_{e\supseteq B}\mu_e\sum_{i\in B}\alpha_i(e;w)
$$

over the finitely many $B\subseteq V$ with $|B|\geq2$; there are such sets because every edge has at least two elements. The function
$g_{\mu,\lambda}$ is continuous on $K$ ({prf:ref}`lem-continuous-real-functions`(1)). By
{prf:ref}`prop-dual-weights-uncolourable-hypergraph`, applied to the numbers $\alpha_i(e;w)$, for every $w\in K$ there is a pair
$(\mu,\lambda)\in P$ with $g_{\mu,\lambda}(w)>0$. So the sets $\{w\in K:g_{\mu,\lambda}(w)>0\}$ for $(\mu,\lambda)\in P$ form an open cover
of the compact space $K$. Let $(\mu^1,\lambda^1),\dots,(\mu^p,\lambda^p)$ be the pairs that belong to a finite subcover, and let
$\delta_\nu(w)=\max(g_{\mu^\nu,\lambda^\nu}(w),0)$ for $1\leq\nu\leq p$. The functions $\delta_\nu$ are continuous and $\geq0$, and their
sum is positive at every point of $K$. Hence

$$
\mu(w)=\frac{\sum_\nu\delta_\nu(w)\,\mu^\nu}{\sum_\nu\delta_\nu(w)}\qquad\text{and}\qquad
\lambda(w)=\frac{\sum_\nu\delta_\nu(w)\,\lambda^\nu}{\sum_\nu\delta_\nu(w)}
$$

are continuous functions of $w\in K$, and $(\mu(w),\lambda(w))\in P$. For a fixed $w$ the pair $(\mu(w),\lambda(w))$ is a convex combination
of the pairs $(\mu^\nu,\lambda^\nu)$ with $\delta_\nu(w)>0$. These pairs satisfy the inequalities {eq}`eq-weights-of-small-sets` for the
numbers $\alpha_i(e;w)$, and both sides of these inequalities are linear in $(\mu,\lambda)$. So the pair $(\mu(w),\lambda(w))$ satisfies
them too.

*The fixed point.* For $w\in K$ let $F(w)\in\mathbb{R}^V$ be the point with the coordinates

$$
F(w)_i=\frac1m+\lambda_i(w)+\sum_{e\ni i}\mu_e(w)\,\alpha_i(e;w) .
$$

All coordinates are at least $\frac1m$, and their sum is $1+1+\sum_e\mu_e(w)\sum_{i\in e}\alpha_i(e;w)=3$. So $F$ is a continuous map from
$K$ to $K$. By {prf:ref}`thm-brouwer-fixed-point` there is a point $w\in K$ with $F(w)=w$. The numbers $w_i$, $\mu_e=\mu_e(w)$, and
$\lambda_i=\lambda_i(w)$ have all the required properties.
:::

The proof uses only that the numbers $\alpha_i(e)$ depend continuously on $w$. So the theorem holds in the same form for every other
continuous rule that assigns a probability distribution on each edge to every family $w$ of numbers $w_i\geq\frac1m$ with the sum $3$. The
rule of the theorem prefers the vertices with a small weight; its exponent $-\frac12$ is used in the next section.

For $j\leq4$ we have $q\geq1$, and the inequalities say very little: if one takes any $\mu$ and lets $\lambda_i=\sum_{e\ni
i}\mu_e\alpha_i(e)$, then the left side of {eq}`eq-weights-of-small-sets` is at most $\sum_{i\in B}\lambda_i$. For large $j$ they are a
strong condition, as the following example shows.

:::{prf:example} Complete graphs
:label: ex-weights-on-a-complete-graph

Let $j\geq1$ and $m=j+1$, and let $H$ be the hypergraph whose edges are all subsets with two elements of a set $V$ with $m$ elements. It is
not $j$-colourable, since every map from $V$ to $\{1,\dots,j\}$ has the same value at two vertices.

1. The numbers

   $$
     \mu_e=\frac2{m(m-1)},\qquad\lambda_i=\frac1m,\qquad w_i=\frac3m
   $$

   have all the properties in {prf:ref}`thm-hypergraph-colouring-weights`. Indeed $\alpha_i(e)=\frac12$ for $i\in e$. Every vertex belongs
   to $m-1$ edges, so $\sum_{e\ni i}\mu_e\alpha_i(e)=\frac1m$, and {eq}`eq-equation-for-vertex-weights` holds. If $B$ is an edge, then
   {eq}`eq-weights-of-small-sets` says that $\frac2{m(m-1)}<\frac4j\cdot\frac2m$, which is true because $m-1=j$. If $|B|\geq3$, then the
   left side of {eq}`eq-weights-of-small-sets` is $0$.
1. For this hypergraph the number $4$ in $q=\frac4j$ cannot be replaced by a number $\leq1$. Let $q>0$, let $\mu$ and $\lambda$ be
   probability distributions on $E(H)$ and $V$, and let $(\alpha_i(e))_{i\in e}$ be probability distributions on the edges, such that
   {eq}`eq-weights-of-small-sets` holds for all $B$ with two elements. For such a set $B$ the left side is $\mu_B$. We add all these
   inequalities. Every vertex belongs to $m-1=j$ of the sets $B$. So $1<qj$, that is, $q>\frac1j$.
:::

(sec-dyadic-scales-of-edges)=
## Dyadic scales

The weights $w_i$ of {prf:ref}`thm-hypergraph-colouring-weights` can have very different sizes. We divide the edges into groups according to
the smallest weight of a vertex of the edge. A number $a$ is called *dyadic* if $a=2^k$ for an integer $k$.

:::{prf:definition} Dyadic scales
:label: def-dyadic-scales-of-edges

Let $V$ be a finite nonempty set, let $\mathcal{E}$ be a set of nonempty subsets of $V$, and let $w_i>0$ for $i\in V$ and $\mu_e\geq0$ for
$e\in\mathcal{E}$ be real numbers. For a dyadic number $a$ let $\mathcal{E}_a$ be the set of the $e\in\mathcal{E}$ with

$$
a\leq\min_{i\in e}w_i<2a ,
$$

and for $i\in V$ let $z^{(a)}_i=(a/w_i)^{1/2}$ if $w_i\geq a$, and $z^{(a)}_i=0$ if $w_i<a$. For $e\in\mathcal{E}_a$ let

$$
D_e=\sum_{i\in e}z^{(a)}_i\qquad\text{and}\qquad t_e=\frac{\mu_e}{a\,D_e} .
$$

The number $D_e$ is the *weighted size* of $e$, and $t_e$ is the *rate* of $e$.
:::

Every $e\in\mathcal{E}$ belongs to exactly one of the sets $\mathcal{E}_a$. So $D_e$ and $t_e$ are defined for every $e\in\mathcal{E}$, and
only finitely many of the sets $\mathcal{E}_a$ are not empty. We have $D_e>0$, because $w_i\geq a$ and so $z^{(a)}_i>0$ for all $i\in e$ if
$e\in\mathcal{E}_a$. The number $D_e$ counts the vertices of $e$ in such a way that a vertex counts less if its weight is large in
comparison with the smallest weight in $e$.

:::{prf:lemma} Rates at a dyadic scale
:label: lem-rates-at-a-dyadic-scale

Let $V$, $\mathcal{E}$, $w_i$, $\mu_e$, $\mathcal{E}_a$, $z^{(a)}_i$, $D_e$, and $t_e$ be as in {prf:ref}`def-dyadic-scales-of-edges`. For
$e\in\mathcal{E}$ and $i\in e$ let $\alpha_i(e)=w_i^{-1/2}/\sum_{k\in e}w_k^{-1/2}$. Let $a$ be dyadic.

1. For $e\in\mathcal{E}_a$ and $i\in e$ we have $w_i\geq a$ and $\alpha_i(e)=z^{(a)}_i/D_e$. Moreover $\frac1{\sqrt2}<D_e\leq|e|$.
1. If $w_i\geq\sum_{e\ni i}\mu_e\,\alpha_i(e)$ for a vertex $i\in V$ with $w_i\geq a$, then

   $$
     \sum_{e\in\mathcal{E}_a,\,e\ni i}t_e\leq\Big(\frac{w_i}a\Big)^{3/2} .
   $$
:::

:::{prf:proof}
(1) Let $e\in\mathcal{E}_a$. Then $w_i\geq a$ and $z^{(a)}_i=a^{1/2}w_i^{-1/2}\in(0,1]$ for all $i\in e$. So $D_e=a^{1/2}\sum_{k\in
e}w_k^{-1/2}$, which gives the formula for $\alpha_i(e)$, and $D_e\leq|e|$. There is an $i\in e$ with $w_i<2a$. For this $i$ we have
$z^{(a)}_i>\frac1{\sqrt2}$, so $D_e>\frac1{\sqrt2}$.

(2) By (1) we have $\mu_e\alpha_i(e)=a\,t_eD_e\alpha_i(e)=a\,t_e\,z^{(a)}_i$ for $e\in\mathcal{E}_a$ with $i\in e$. So

$$
w_i\geq\sum_{e\in\mathcal{E}_a,\,e\ni i}\mu_e\,\alpha_i(e)=a\,z^{(a)}_i\sum_{e\in\mathcal{E}_a,\,e\ni i}t_e ,
$$

and the claim follows from $w_i/(a\,z^{(a)}_i)=(w_i/a)^{3/2}$.
:::

:::{prf:lemma} Two sums over dyadic scales
:label: lem-sums-over-dyadic-scales

Let $F\colon[0,\infty)\to[0,\infty)$ be the function with $F(0)=0$, with $F(u)=u(1+|\log u|)$ for $0<u\leq1$, and with $F(u)=1+\log u$ for
$u>1$. Let $1\leq\rho_0<2$, let $\rho_k=2^k\rho_0$ for all integers $k\geq0$, and let $r\geq1$ be a real number. Then

$$
\sum_{k\geq0}\frac{F(\rho_k^{3/2})}{\rho_k}\leq2+3\log2
\qquad\text{and}\qquad
\sum_{k\geq0}\frac{F(\rho_k^{3/2}r^{-2})}{\rho_k}\leq\frac{15}2\,(1+\log r)\,r^{-4/3} .
$$
:::

:::{prf:proof}
*A first sum.* Let $\theta\geq1$ be a real number. We have $\sum_{k\geq0}2^{-k}=2$ ({prf:ref}`thm-geometric-series`), and
$\sum_{k\geq0}k2^{-k}=\sum_{l\geq1}\sum_{k\geq l}2^{-k}=\sum_{l\geq1}2^{1-l}=2$. So

$$
\sum_{k\geq0}\frac{1+\frac32\log(2^k\theta)}{2^k\theta}=\frac1\theta\Big(2+3\log\theta+3\log2\Big) .
$$

By {prf:ref}`prop-convex-elementary-functions`(1) we have $\log\theta\leq\theta-1$. Hence the right side is at most
$3+\frac{3\log2-1}\theta$. Since $3\log2>1$ and $\theta\geq1$, this is at most $2+3\log2$. So

$$
\sum_{k\geq0}\frac{1+\frac32\log(2^k\theta)}{2^k\theta}\leq2+3\log2\qquad(\theta\geq1) .
$$ (eq-first-dyadic-sum)

The first claim is {eq}`eq-first-dyadic-sum` for $\theta=\rho_0$, because $F(u)=1+\log u$ for all $u\geq1$.

*The second claim.* Let $R=r^{4/3}\geq1$. Then $\rho_k^{3/2}r^{-2}=(\rho_k/R)^{3/2}$. For the $k$ with $\rho_k\leq R$ we have $\rho_k\geq1$,
so

$$
F\big((\rho_k/R)^{3/2}\big)=\Big(\frac{\rho_k}R\Big)^{3/2}\Big(1+\frac32\log\frac R{\rho_k}\Big)
\leq\Big(\frac{\rho_k}R\Big)^{3/2}(1+2\log r) .
$$

We divide by $\rho_k$ and add. The numbers $\rho_k^{1/2}$ with $\rho_k\leq R$ are at most $R^{1/2},R^{1/2}2^{-1/2},R^{1/2}2^{-1},\dots$ if
they are taken in decreasing order. So their sum is at most $R^{1/2}(1-2^{-1/2})^{-1}=R^{1/2}(2+\sqrt2)$. Hence the part of the sum with
$\rho_k\leq R$ is at most $R^{-1}(2+\sqrt2)(1+2\log r)$.

Let $\rho_n$ be the least of the numbers $\rho_k$ with $\rho_k>R$, and let $\theta=\rho_n/R>1$. The numbers $\rho_k$ with $k\geq n$ are the
numbers $2^kR\theta$ with $k\geq0$, and $F((2^k\theta)^{3/2})=1+\frac32\log(2^k\theta)$. So by {eq}`eq-first-dyadic-sum` the part of the sum
with $\rho_k>R$ is at most $R^{-1}(2+3\log2)$. The whole sum is at most

$$
R^{-1}\big((2+\sqrt2)+(2+3\log2)+2(2+\sqrt2)\log r\big)\leq\frac{15}2\,R^{-1}(1+\log r) ,
$$

since $\sqrt2<1.415$ and $\log2<0.694$ give $4+\sqrt2+3\log2<7.5$ and $2(2+\sqrt2)<7.5$.
:::

(sec-edges-that-are-supports-of-relations)=
## Edges that are supports of relations

Let $(s_i)_{i\in V}$ be a finite family of elements of an abelian group. Its *signed relations* are the families $x\in\{-1,0,1\}^V$ with
$x\neq0$ and $\sum_{i\in V}x_is_i=0$, and the *support* of $x$ is the set of the $i$ with $x_i\neq0$; compare
{prf:ref}`def-signed-relation-colouring`. We now take supports of signed relations as the edges. To each scale $a$ belongs a random relation
$Y_a$, the signed Poisson sum with the rates $t_e$. If the family has the property $\mathrm{PP}_{2r}(1-\varepsilon)$ of
{prf:ref}`def-proportional-independence`(2) with a large $r$ and a small $\varepsilon$, then most of the elements are independent up to the
height $2r$, and so the entropy of $Y_a$ is small. On the other hand, many short edges or edges with small overlaps would make the entropy
large.

:::{prf:proposition} Weighted sizes and overlaps of supports of relations
:label: prop-hypergraph-weights-overlap

Let $\Gamma$ be an abelian group, let $V$ be a finite nonempty set, let $r\geq1$ be an integer, let $0\leq\varepsilon\leq1$, and let
$(s_i)_{i\in V}$ be a family of elements of $\Gamma$ that has the property $\mathrm{PP}_{2r}(1-\varepsilon)$ of
{prf:ref}`def-proportional-independence`(2). Let $\mathcal{E}$ be a set of nonempty subsets of $V$, and for every $e\in\mathcal{E}$ let
$x_e=(x_{e,i})_{i\in V}\in\{-1,0,1\}^V$ be such that

$$
e=\{i\in V:x_{e,i}\neq0\}\qquad\text{and}\qquad\sum_{i\in V}x_{e,i}s_i=0 .
$$

Let $w_i>0$ for $i\in V$ and $\mu_e\geq0$ for $e\in\mathcal{E}$ be real numbers with

$$
\sum_{i\in V}w_i\leq3\qquad\text{and}\qquad w_i\geq\sum_{e\ni i}\mu_e\,\frac{w_i^{-1/2}}{\sum_{k\in e}w_k^{-1/2}}\quad(i\in V) ,
$$

and let $\mathcal{E}_a$, $z^{(a)}_i$, $D_e$, and $t_e$ be as in {prf:ref}`def-dyadic-scales-of-edges`. For every dyadic number $a$ let
$\mathcal{F}_a$ be a subset of $\mathcal{E}_a$, and let $Y_a$ be a signed Poisson sum of the vectors $x_e$, $e\in\mathcal{F}_a$, with the
rates $t_e$. In all sums over $a$ the letter $a$ runs over the dyadic numbers, and only finitely many terms are not $0$. Let

$$
\eta=31\,\varepsilon+57\,(1+\log r)\,r^{-4/3} .
$$

1. $\sum_aa\,H(Y_a)\leq\eta$.
1. For every real number $M>0$ the sum of the $\mu_e$ over all $e\in\mathcal{E}$ with $D_e\leq M$ is at most $7M^2\eta$.
1. For every dyadic $a$ let $A_a$ be a linear map from $\mathbb{R}^V$ to $\mathbb{R}^{d_a}$ with $d_a\geq1$, let $v_e=A_ax_e$ for
   $e\in\mathcal{F}_a$, and let

   $$
     E_a=\sum_{e\in\mathcal{F}_a}t_e|v_e|^2\qquad\text{and}\qquad
     K_a=\sum_{e,f\in\mathcal{F}_a}t_et_f\,\langle v_e,v_f\rangle\,\sinh\langle v_e,v_f\rangle .
   $$

   Let $X=\sum_aa\,E_a$. Then

   $$
     X\leq\sqrt{8\eta}\,\Big(\sqrt X+\Big(\sum_aa\,K_a\Big)^{1/2}\Big) .
   $$

   If $X\geq32\eta$, then $\sum_aa\,K_a\geq\frac{X^2}{32\eta}$.
1. In (3) one can take $\mathbb{R}^{d_a}=\mathbb{R}^V$ and the maps $A_a$ with $(A_ax)_i=(z^{(a)}_i)^{1/2}x_i$ for $i\in V$. Then

   $$
     |v_e|^2=D_e\qquad\text{and}\qquad\langle v_e,v_f\rangle=\sum_{i\in e\cap f}x_{e,i}\,x_{f,i}\,z^{(a)}_i\qquad(e,f\in\mathcal{F}_a) ,
   $$

   and $a\,E_a$ is the sum of the $\mu_e$ over all $e\in\mathcal{F}_a$. So if $\kappa$ is the sum of the $\mu_e$ over all $a$ and all
   $e\in\mathcal{F}_a$, and if $\kappa\geq32\eta$, then $\sum_aa\,K_a\geq\frac{\kappa^2}{32\eta}$ for these maps.
:::

:::{prf:proof}
If $\mathcal{F}_a$ is empty, then $Y_a=0$ almost surely, and $H(Y_a)=E_a=K_a=0$. So only finitely many terms in the sums are not $0$. Let
$F$ be the function of {prf:ref}`lem-sums-over-dyadic-scales`, which is also the function in
{prf:ref}`prop-entropy-of-an-integer-variable`(2).

(1) Let $a$ be a dyadic number such that $\mathcal{F}_a$ is not empty, and let $I=\{i\in V:w_i\geq a\}$. We write $Y_{a,i}$ for the
coordinates of $Y_a$, and $\rho_i=w_i/a$. By {prf:ref}`lem-rates-at-a-dyadic-scale`(1) every $e\in\mathcal{F}_a$ is contained in $I$. By
{prf:ref}`prop-signed-poisson-sums`(5) the values of $Y_a$ are almost surely integer combinations of the vectors $x_e$ with
$e\in\mathcal{F}_a$. So almost surely

$$
Y_a\in\mathbb{Z}^V,\qquad Y_{a,i}=0\quad(i\in V\setminus I),\qquad\sum_{i\in I}Y_{a,i}s_i=0 .
$$

By {prf:ref}`prop-signed-poisson-sums`(4) and {prf:ref}`lem-rates-at-a-dyadic-scale`(2), for $i\in I$

$$
\mathbb{E}(Y_{a,i}^2)=\sum_{e\in\mathcal{F}_a,\,e\ni i}t_e\leq\rho_i^{3/2} .
$$ (eq-second-moment-at-a-scale)

Now we use the property $\mathrm{PP}_{2r}(1-\varepsilon)$ for the finite set $I$ and the numbers $F(\rho_i^{3/2})$. It gives a set
$J\subseteq I$ such that the family $(s_i)_{i\in J}$ is $2r$-independent and

$$
\sum_{i\in I\setminus J}F(\rho_i^{3/2})\leq\varepsilon\sum_{i\in I}F(\rho_i^{3/2}) .
$$

Every integer $k$ can be written in exactly one way as $k=(2r+1)l+k'$ with integers $l$ and $k'$ and $|k'|\leq r$. Let $g(k)=l$. If
$g(k_1)=g(k_2)$, then $|k_1-k_2|\leq2r$. We have $|g(k)|\leq\frac{|k|}r$: this holds if $l=0$, and if $l\neq0$, then $|k|\geq(2r+1)|l|-r\geq
r|l|$. So by {eq}`eq-second-moment-at-a-scale` the second moment of $g(Y_{a,i})$ is at most $\rho_i^{3/2}r^{-2}$. We apply
{prf:ref}`lem-entropy-of-random-relations` to the family $(s_i)_{i\in I}$, the set $J$, the maps $g_i=g$, and the random variable
$(Y_{a,i})_{i\in I}$. Its entropy is $H(Y_a)$ by {prf:ref}`prop-shannon-entropy`(3), since the other coordinates of $Y_a$ are $0$ almost
surely. With {prf:ref}`prop-entropy-of-an-integer-variable`(2) we obtain

$$
\begin{aligned}
H(Y_a)&\leq\sum_{i\in I\setminus J}H(Y_{a,i})+\sum_{i\in J}H(g(Y_{a,i}))\\
&\leq\frac52\sum_{i\in I\setminus J}F(\rho_i^{3/2})+\frac52\sum_{i\in J}F(\rho_i^{3/2}r^{-2})\\
&\leq\frac52\sum_{i\in I}\Big(\varepsilon F(\rho_i^{3/2})+F(\rho_i^{3/2}r^{-2})\Big) .
\end{aligned}
$$

We multiply by $a=w_i/\rho_i$ and add over all $a$ with $\mathcal{F}_a\neq\emptyset$. On the right side we may add over all dyadic $a\leq
w_i$ for each $i\in V$, because all terms are $\geq0$. Let $a_0$ be the largest dyadic number with $a_0\leq w_i$. Then the dyadic numbers
$a\leq w_i$ are the numbers $2^{-k}a_0$ with $k\geq0$, and the numbers $w_i/a$ are $2^k\rho_0$ with $\rho_0=w_i/a_0\in[1,2)$. So by
{prf:ref}`lem-sums-over-dyadic-scales`

$$
\sum_aa\,H(Y_a)\leq\frac52\sum_{i\in V}w_i\Big(\varepsilon\,(2+3\log2)+\frac{15}2\,(1+\log r)\,r^{-4/3}\Big) .
$$

Here $\frac52\sum_iw_i\leq\frac{15}2$. Since $\log2<0.694$, we have $\frac{15}2(2+3\log2)<31$, and $\frac{15}2\cdot\frac{15}2<57$. This
proves (1).

(2) All claims up to this point hold for every choice of the sets $\mathcal{F}_a$. We now choose $\mathcal{F}_a=\{e\in\mathcal{E}_a:D_e\leq
M\}$. Let $a$ be a dyadic number such that $\mathcal{F}_a$ is not empty, let $T=\{i\in V:a\leq w_i<2a\}$, and let
$Q\colon\mathbb{R}^V\to\mathbb{R}^T$ be the map that omits the coordinates outside $T$. For $e\in\mathcal{F}_a$ let $n_e=|e\cap T|$. Then
$n_e\geq1$ by the definition of $\mathcal{E}_a$. For $i\in T$ we have $z^{(a)}_i>\frac1{\sqrt2}$. So $n_e\leq\sqrt2\,D_e\leq\sqrt2\,M$.

We may assume that $Y_a$ is the sum $\sum_e\sum_{k\leq N_e}\varepsilon_{e,k}x_e$ of {prf:ref}`def-signed-poisson-sum`, since the entropy
depends only on the distribution. Let $N=(N_e)_{e\in\mathcal{F}_a}$. For $\nu\in\mathbb{N}^{\mathcal{F}_a}$ let $b(\nu)$ be the number of
the $i\in T$ that belong to an edge $e\in\mathcal{F}_a$ with $\nu_e\geq1$. The vectors $Qx_e$ with $\nu_e\geq1$ span a subspace of
$\mathbb{R}^T$, and we choose a basis of it among them. If $i\in T$ is one of the $b(\nu)$ elements, then a vector $Qx_e$ with $\nu_e\geq1$
has a coordinate different from $0$ at $i$, and so a member of the basis has this property too. Each member of the basis has at most
$\sqrt2\,M$ coordinates that are not $0$. So the dimension of the subspace is at least $b(\nu)/(\sqrt2\,M)$. The signs $\varepsilon_{e,k}$
and $N$ are independent ({prf:ref}`prop-independent-blocks`). So if $P(N=\nu)>0$, then under the condition $N=\nu$ the vector $QY_a$ has the
distribution of $\sum_e\sum_{k\leq\nu_e}\varepsilon_{e,k}Qx_e$, a sum with independent random signs. By
{prf:ref}`prop-entropy-of-random-signed-sums` its entropy is at least $\log2$ times the dimension of the subspace that is spanned by the
vectors in this sum. If there are no vectors, then $b(\nu)=0$, and the bound is trivial. Now items (3) and (4) of
{prf:ref}`prop-shannon-entropy` give

$$
H(Y_a)\geq H(QY_a)\geq H(QY_a\mid N)\geq\frac{\log2}{\sqrt2\,M}\,\mathbb{E}(b(N)) .
$$

For $i\in T$ let $d_i=\sum_{e\in\mathcal{F}_a,\,e\ni i}t_e$. The variables $N_e$ are independent, and $P(N_e=0)=\exp(-t_e)$. So the
probability that $i$ belongs to an edge $e\in\mathcal{F}_a$ with $N_e\geq1$ is $1-\exp(-d_i)$. By {prf:ref}`lem-rates-at-a-dyadic-scale`(2)
we have $d_i\leq2^{3/2}=2\sqrt2$. The function $u\mapsto1-\exp(-u)$ is concave ({prf:ref}`prop-convex-elementary-functions`(1)) and has the
value $0$ at $0$. So it is at least $\frac u{2\sqrt2}(1-\exp(-2\sqrt2))$ for $0\leq u\leq2\sqrt2$. Since $\log2<0.694$, we have
$\log16=4\log2<2.8<2\sqrt2$, and so $\exp(-2\sqrt2)<\frac1{16}$. We get

$$
\mathbb{E}(b(N))=\sum_{i\in T}\big(1-\exp(-d_i)\big)\geq\frac{15}{32\sqrt2}\sum_{i\in T}d_i .
$$

Finally

$$
\sum_{i\in T}d_i=\sum_{e\in\mathcal{F}_a}t_en_e\geq\sum_{e\in\mathcal{F}_a}\frac{\mu_e}{a\,D_e}\geq\frac1{aM}\sum_{e\in\mathcal{F}_a}\mu_e .
$$

The three estimates together give

$$
a\,H(Y_a)\geq\frac{15\log2}{64\,M^2}\sum_{e\in\mathcal{F}_a}\mu_e\geq\frac1{7M^2}\sum_{e\in\mathcal{F}_a}\mu_e ,
$$

since $\log2>0.69$. We add over all $a$ and use (1).

(3) Let $\mathcal{F}_a$ be arbitrary subsets of $\mathcal{E}_a$ again. By {prf:ref}`thm-entropy-signed-poisson-sum`(1), multiplied by $a$,

$$
a\,E_a\leq\sqrt{8a\,H(Y_a)}\,\big(\sqrt{a\,E_a}+\sqrt{a\,K_a}\big) ,
$$

and $K_a\geq0$. We add these inequalities over all $a$ with $\mathcal{F}_a\neq\emptyset$ and apply the Cauchy–Schwarz inequality
({prf:ref}`prop-cauchy-schwarz`) to each of the two sums on the right side. With (1) this gives the first claim. Let $X\geq32\eta$. We have
$\eta>0$. Then $\sqrt{X/(8\eta)}\geq2$, and the first claim gives

$$
\Big(\sum_aa\,K_a\Big)^{1/2}\geq\sqrt X\,\Big(\sqrt{\frac X{8\eta}}-1\Big)\geq\frac{\sqrt X}2\sqrt{\frac X{8\eta}}=\frac X{\sqrt{32\eta}} .
$$

(4) We number the elements of $V$ and identify $\mathbb{R}^V$ with $\mathbb{R}^{|V|}$. Since $x_{e,i}^2=1$ for $i\in e$ and $x_{e,i}=0$ for
$i\notin e$, we have $|v_e|^2=\sum_{i\in e}z^{(a)}_i=D_e$, and the formula for $\langle v_e,v_f\rangle$ holds. So
$a\,E_a=\sum_{e\in\mathcal{F}_a}a\,t_eD_e=\sum_{e\in\mathcal{F}_a}\mu_e$, and $X=\kappa$ in (3).
:::

The sums $K_a$ contain the terms with $e=f$. For the maps in (4) such a term is $t_e^2D_e\sinh D_e$, and it is large if $D_e$ is large in
comparison with $\log(1/t_e)$. So a large value of $\sum_aa\,K_a$ can come from the overlaps of different edges, but also from single edges
with a large weighted size. In (2) and (3) the constants are not the best possible ones.

Suppose that for a finite family of group elements every colouring with $j$ colours has a monochromatic signed relation. Then
{prf:ref}`thm-hypergraph-colouring-weights` and {prf:ref}`prop-hypergraph-weights-overlap` can be combined.

:::{prf:corollary} Weights for families with monochromatic signed relations
:label: cor-weights-for-signed-relations

Let $j\geq1$ and $r\geq1$ be integers, let $0\leq\varepsilon<1$, let $\Gamma$ be an abelian group, let $V$ be a finite set with $m$
elements, and let $(s_i)_{i\in V}$ be a family of elements of $\Gamma$ that has the property $\mathrm{PP}_{2r}(1-\varepsilon)$ of
{prf:ref}`def-proportional-independence`(2). Suppose that for every map $c\colon V\to\{1,\dots,j\}$ there is an $x\in\{-1,0,1\}^V$ with
$x\neq0$ and $\sum_{i\in V}x_is_i=0$ such that $c$ is constant on the set $\{i\in V:x_i\neq0\}$. Let $\mathcal{E}$ be the set of all sets
$\{i\in V:x_i\neq0\}$ for $x\in\{-1,0,1\}^V$ with $x\neq0$ and $\sum_{i\in V}x_is_i=0$, and for every $e\in\mathcal{E}$ let $x_e$ be one of
these families $x$ with $e=\{i\in V:x_i\neq0\}$. Let $\eta=31\varepsilon+57(1+\log r)r^{-4/3}$.

Then every $e\in\mathcal{E}$ has at least two elements. There are real numbers $\mu_e\geq0$ for $e\in\mathcal{E}$, and $\lambda_i>0$ and
$w_i>0$ for $i\in V$, with $\sum_e\mu_e=1$, $\sum_i\lambda_i=1$, and $\sum_iw_i=3$ that satisfy {eq}`eq-equation-for-vertex-weights` and
{eq}`eq-weights-of-small-sets` with $q=\frac4j$ for the hypergraph with the vertex set $V$ and the edge set $\mathcal{E}$, where the numbers
$\alpha_i(e)$ are computed from the $w_i$ as in {prf:ref}`thm-hypergraph-colouring-weights`. For all such numbers, and with the notation of
{prf:ref}`def-dyadic-scales-of-edges`, the following holds.

1. For every real number $M>0$ the sum of the $\mu_e$ over all $e\in\mathcal{E}$ with $D_e\leq M$ is at most $7M^2\eta$.
1. For $e,f\in\mathcal{E}_a$ let $\theta(e,f)=\sum_{i\in e\cap f}x_{e,i}x_{f,i}z^{(a)}_i$. If $\eta\leq\frac1{32}$, then

   $$
     \sum_aa\sum_{e,f\in\mathcal{E}_a}t_et_f\,\theta(e,f)\,\sinh\theta(e,f)\geq\frac1{32\eta} ,
   $$

   where $a$ runs over the dyadic numbers.
:::

:::{prf:proof}
Let $i\in V$. We use the property $\mathrm{PP}_{2r}(1-\varepsilon)$ for the set $\{i\}$ and the number $1$. Since $1-\varepsilon>0$, the
family with the only member $s_i$ is $2r$-independent. So $s_i\neq0$. Hence no element of $\mathcal{E}$ has exactly one element, and by
definition the elements of $\mathcal{E}$ are not empty. The hypothesis on the maps $c$ says that the hypergraph with the vertex set $V$ and
the edge set $\mathcal{E}$ is not $j$-colourable. So {prf:ref}`thm-hypergraph-colouring-weights` gives the numbers $\mu_e$, $\lambda_i$, and
$w_i$. In particular $V$ is not empty. By {eq}`eq-equation-for-vertex-weights` such numbers satisfy the hypotheses of
{prf:ref}`prop-hypergraph-weights-overlap`. Its item (2) is claim (1), and its item (4) for $\mathcal{F}_a=\mathcal{E}_a$ and $\kappa=1$ is
claim (2).
:::

For $r=j$ and $\varepsilon=\frac1j$ the number $\eta=\frac{31}j+57(1+\log j)j^{-4/3}$ tends to $0$ for $j\to\infty$. So if there is a family
as in the corollary for each $j$ in an infinite set of integers, then along these families the total weight of the edges with $D_e\leq M$
tends to $0$ for every fixed $M$, and the sum in (2) tends to $\infty$. The corollary does not say whether such families exist. This
question belongs to the partition of Sidon sets into finitely many quasi-independent sets, which are the dissociated sets of
{prf:ref}`def-dissociated-set`; compare {prf:ref}`thm-quasi-independent-partition-forms`.

:::{prf:example} One circuit
:label: ex-weights-of-one-circuit

Let $n\geq2$, let $V=\{1,\dots,n\}$, let $s_1,\dots,s_{n-1}$ be the standard basis of $\mathbb{Z}^{n-1}$, and let $s_n=s_1+\dots+s_{n-1}$.

1. A family $y\in\mathbb{Z}^V$ satisfies $\sum_iy_is_i=0$ if and only if $y_i=-y_n$ for all $i<n$. So the relations are the integer
   multiples of $x=(1,\dots,1,-1)$, every subfamily with fewer than $n$ members is $h$-independent for every integer $h\geq1$, and $V$ is
   the only support of a signed relation. If numbers $u_i\geq0$ for $i\in V$ are given, then we omit an index with the least $u_i$, and the
   others have a sum of at least $(1-\frac1n)\sum_iu_i$. From a proper subset of $V$ nothing has to be omitted. So the family has the
   property $\mathrm{PP}_{2r}(1-\frac1n)$ for every $r\geq1$.
1. The hypergraph with the vertex set $V$ and the only edge $V$ is not $1$-colourable. For $j=1$ and $q=4$ the numbers $\mu_V=1$,
   $\lambda_i=\frac1n$, and $w_i=\frac3n$ have the properties in {prf:ref}`thm-hypergraph-colouring-weights`. Indeed $\alpha_i(V)=\frac1n$,
   the equation {eq}`eq-equation-for-vertex-weights` is $\frac3n=\frac1n+\frac1n+\frac1n$, and {eq}`eq-weights-of-small-sets` is $1<4^{n-1}$
   for $B=V$, while its left side is $0$ for $B\neq V$.
1. Let $a$ be the dyadic number with $a\leq\frac3n<2a$, and let $z=(\frac{an}3)^{1/2}$. Then $\frac1{\sqrt2}<z\leq1$, the edge $V$ belongs
   to $\mathcal{E}_a$, and

   $$
     D_V=nz,\qquad t_V=\frac1{anz}=\frac1{3z^3}\geq\frac13 .
   $$

   Let $Y_a$ be a signed Poisson sum of the vector $x$ with the rate $t_V$. Under the condition that the number of its terms has a given
   value $\geq1$, it is a sum with random signs whose terms span a space of the dimension $1$, and the number of the terms is at least $1$
   with the probability $1-\exp(-t_V)$. So by {prf:ref}`prop-entropy-of-random-signed-sums` and {prf:ref}`prop-shannon-entropy`(4) we have
   $H(Y_a)\geq(1-\exp(-\frac13))\log2$. Since $a>\frac3{2n}$, $1-\exp(-\frac13)>0.28$, and $\log2>0.69$, this gives $a\,H(Y_a)>\frac1{4n}$.
   On the other hand, {prf:ref}`prop-hypergraph-weights-overlap`(1) holds with $\varepsilon=\frac1n$ for every $r\geq1$, and so
   $a\,H(Y_a)\leq\frac{31}n$. Hence the term $31\varepsilon$ in the number $\eta$ cannot be replaced by a term $C\varepsilon$ with a
   constant $C\leq\frac14$. So its order of magnitude is correct.
:::

% history

In the proof of {prf:ref}`lem-partial-resampling` the members of a word are sorted into levels, such that the order of disjoint sets in the
word is forgotten. This normal form is older than the lemma. In a monograph of 1969 Cartier and Foata study words in which some pairs of
letters may be interchanged, and prove that every class of such words has exactly one decomposition into a sequence of sets of commuting
letters in which every letter of a set is linked to the preceding set (Théorème 1.2 of {cite}`CartierFoata1969`).

Erdős and Lovász treat colourings of hypergraphs in an article in the proceedings of a conference of 1973. They define the chromatic number
of a hypergraph (p. 609 of {cite}`ErdosLovasz1975`), and they prove that an $r$-uniform hypergraph with the chromatic number $j+1$ has an
edge that meets at least $\frac14j^{r-1}$ other edges (Theorem 2, p. 611 of {cite}`ErdosLovasz1975`). For the proof they use a lemma on
events in a probability space which is now called the Lovász local lemma (Lemma, p. 616 of {cite}`ErdosLovasz1975`). A corollary contains
the bound $\frac1{4r}j^{r-1}$ for the number of the edges at a vertex (Corollary 1, p. 618 of {cite}`ErdosLovasz1975`).
{prf:ref}`cor-hypergraph-colouring-bounded-degree` is a statement of this kind, with $\exp(1)$ in place of $4$.

An article of Moser and Tardos of 2010 proves the local lemma, for events that are determined by independent variables, by an algorithm: it
chooses new values for all variables of an event that occurs, until none of the events occurs. The proof describes the course of the
algorithm by trees and bounds the sum of the probabilities of these trees (Algorithm 1.1, Theorem 1.2, and Sections 2–3 of
{cite}`MoserTardos2010`). Harris and Srinivasan changed the algorithm in such a way that only a random part of the variables of the event
receives new values, and obtained better bounds for some applications (Algorithm 1 and Theorem 2.6 of the arXiv version of
{cite}`HarrisSrinivasan2019`). In their algorithm the part is chosen among all subsets of the variables of the event, with probabilities
that are proportional to given numbers. In {prf:ref}`lem-partial-resampling` the chosen sets contain a fixed vertex of the edge. So any two
sets that can be chosen for the same edge have a common vertex, and this is used in the proof.

{prf:ref}`thm-hypergraph-colouring-weights` and {prf:ref}`prop-hypergraph-weights-overlap`, with {prf:ref}`lem-partial-resampling` and
{prf:ref}`prop-dual-weights-uncolourable-hypergraph` as steps of the proof, come from a preprint by Lupini on Sidon sets, which has not been
refereed (Section 7.2 and Proposition 7.5 of {cite}`LupiniSidon2026`). There they are conditions that a counterexample to a statement on
partitions of Sidon sets would have to satisfy: the hypergraph consists of the supports of signed relations among integers, $j$ is greater
than $32$, and the number $\frac4j$ of this page is $\frac{32}j$. The proof of the preprint uses only that the hypergraph has no proper
colouring with $j$ colours, and so it gives the theorem for all finite hypergraphs whose edges have at least two elements. Its estimates are
also sufficient for the number $\frac8j$, because $2^{|B|+1}\leq8^{|B|-1}$ for $|B|\geq2$. The number $\frac4j$ is the result of a different
estimate at the end of the proof of the lemma: here the weights of all types are added without a factor for each set. The preprint states
the proposition in the form of limits for $j\to\infty$. The number $\eta$, the constants in the proposition, and the statement for arbitrary
$r$ and $\varepsilon$ are added here, and so are {prf:ref}`cor-hypergraph-colouring-bounded-degree` and the examples.

% formalisation-note

Hypergraphs are defined in Mathlib, in the file `Mathlib/Combinatorics/Hypergraph/Basic.lean`, but no proper colourings of hypergraphs were
found there. Tau Ceti has a theorem on colourings with two colours, in the files `TwoColoring.lean` and `TwoColouring.lean` of the folder
`TauCeti/Combinatorics/Hypergraph`: a finite hypergraph is $2$-colourable if every edge has at least $k$ elements and meets at most $d$
other edges, and if $2\exp(1)(d+1)\leq2^k$. This is a condition of the same kind as the one in
{prf:ref}`cor-hypergraph-colouring-bounded-degree` for $j=2$. It is deduced there from the symmetric local lemma, which is in the folder
`TauCeti/Probability/LovaszLocalLemma`. Colourings of hypergraphs with more than two colours, the lemma on partial resampling, the weights
of the theorem, and the estimates for supports of relations were not found in these libraries.
