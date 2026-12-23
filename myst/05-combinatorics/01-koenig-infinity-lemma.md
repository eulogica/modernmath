(sec-koenig-infinity-lemma)=
# Kőnig's infinity lemma

Kőnig's infinity lemma says that an infinite connected graph in which every vertex has
only finitely many neighbours contains an infinite path. For example, join every finite
sequence of zeros and ones to the two sequences that extend it by one term. In this graph
every vertex has at most three neighbours, and the infinite paths that start at the empty
sequence are the infinite sequences of zeros and ones. The lemma is a principle for
passing from the finite to the infinite: an infinite object is found as soon as finite
approximations of every size exist and each of them can be extended in only finitely many
ways.

This entry contains the following statements.

* {prf:ref}`def-locally-finite-graph`: graphs, paths, rays, and locally finite
  graphs.
* {prf:ref}`thm-koenig-ordered-sets`: the lemma for partially ordered sets, from
  which the other versions are deduced.
* {prf:ref}`thm-koenig-infinity-lemma`: the lemma for graphs.
* {prf:ref}`ex-koenig-hypotheses`: neither local finiteness nor connectedness can
  be left out.
* {prf:ref}`cor-koenig-inverse-sequences`: the lemma for sequences of nonempty
  sets connected by maps with finite fibres.
* {prf:ref}`cor-koenig-finite-sets`: the lemma for sequences of finite sets
  connected by relations.
* {prf:ref}`prop-koenig-trees`: the lemma for trees of finite sequences.
* {prf:ref}`prop-countable-graph-colouring`: a countable graph has a colouring
  with $k$ colours if its finite subgraphs have one.

Kőnig's theorem on sums and products of cardinals ({prf:ref}`thm-koenig-sum-product`) is a
different result. The proofs below use the axiom of choice to make infinitely many choices one
after the other.

:::{prf:definition} Graph, path, ray, locally finite graph
:label: def-locally-finite-graph

In this entry a *graph* $G$ consists of a set $V$, whose elements are the
*vertices* of $G$, and of a set of subsets of $V$ with exactly two elements, the
*edges* of $G$. Two vertices $v$ and $w$ are *neighbours*, or *adjacent*,
if $\{v,w\}$ is an edge. The graph is *infinite* if $V$ is infinite, and it is
*locally finite* if every vertex has only finitely many neighbours.

A *path* from $v$ to $w$ is a finite sequence $(v_0,\dots,v_n)$ of pairwise different
vertices, where $n\geq0$, with $v_0=v$ and $v_n=w$, such that $v_i$ and $v_{i+1}$ are
adjacent for all $i<n$. The graph is *connected* if $V\neq\emptyset$ and there is a
path from $v$ to $w$ for all vertices $v$ and $w$. A *ray* from $v$, or infinite path,
is a sequence $(v_n)_{n\in\mathbb{N}}$ of pairwise different vertices with $v_0=v$ such
that $v_n$ and $v_{n+1}$ are adjacent for every $n\in\mathbb{N}$.
:::

These graphs have no loops, no multiple edges, and no orientation. The graphs of
{prf:ref}`def-serre-graph`, which are used for groups acting on trees, may have loops
and multiple edges, and each of their edges comes with its two orientations.

:::{prf:theorem} Kőnig's infinity lemma for ordered sets
:label: thm-koenig-ordered-sets

Let $P$ be a partially ordered set. An element $c\in P$ *covers* $a\in P$ if $a<c$ and
there is no $x\in P$ with $a<x<c$. Suppose that

1. for all $a,x\in P$ with $a<x$ there is an element $c$ that covers $a$ and satisfies
   $c\leq x$;
1. every element of $P$ is covered by only finitely many elements.

Let $b\in P$ be such that the set $\{x\in P:x\geq b\}$ is infinite. Then there is a sequence
$(a_n)_{n\in\mathbb{N}}$ in $P$ such that $a_0=b$ and $a_{n+1}$ covers $a_n$ for every
$n\in\mathbb{N}$.
:::

:::{prf:proof}
For $a\in P$ let $P_a=\{x\in P:x\geq a\}$. We show that if $P_a$ is infinite, then $a$ is
covered by an element $c$ for which $P_c$ is infinite. By (1), every element of $P_a$
other than $a$ belongs to $P_c$ for some $c$ that covers $a$. So $P_a$ is the union of
$\{a\}$ and of the sets $P_c$ for the elements $c$ that cover $a$, of which there are
finitely many by (2). As $P_a$ is infinite, one of the sets $P_c$ is infinite.

Put $a_0=b$. If $a_n$ is chosen and $P_{a_n}$ is infinite, choose for $a_{n+1}$ an element
that covers $a_n$ and for which $P_{a_{n+1}}$ is infinite. The sequence $(a_n)$ has the
required properties.
:::

:::{prf:theorem} Kőnig's infinity lemma
:label: thm-koenig-infinity-lemma

Every infinite, connected, and locally finite graph contains a ray. More precisely, for every vertex $v$ of such a graph there
is a ray from $v$.
:::

:::{prf:proof}
Let $G$ be the graph and let $P$ be the set of all paths in $G$ that start at $v$. For
$s,t\in P$ let $s\leq t$ if $s$ is an initial segment of $t$. This is a partial order. If
$s<t$, then the initial segment of $t$ that has one vertex more than $s$ is a path $s'$ from
$v$ with $s<s'\leq t$. So a path covers $s=(v_0,\dots,v_n)$ if and only if it is of the form
$(v_0,\dots,v_n,w)$, and condition (1) of {prf:ref}`thm-koenig-ordered-sets` holds. In
$(v_0,\dots,v_n,w)$ the vertex $w$ is a neighbour of $v_n$, so condition (2) holds because
$G$ is locally finite.

The path $(v)$ is the least element of $P$. As $G$ is connected, every vertex is the last
vertex of an element of $P$, and so $P$ is infinite. {prf:ref}`thm-koenig-ordered-sets`
with $b=(v)$ gives paths $s_0,s_1,s_2,\dots$ in $P$ such that $s_0=(v)$ and $s_{n+1}$
extends $s_n$ by one vertex. So there is a sequence $(v_n)_{n\in\mathbb{N}}$ of vertices with
$s_n=(v_0,\dots,v_n)$ for every $n$. Any two terms of this sequence are terms of one path
$s_n$, so they are different, and $v_n$ and $v_{n+1}$ are adjacent because $s_{n+1}$ is a
path. Hence $(v_n)_{n\in\mathbb{N}}$ is a ray from $v$.
:::

:::{prf:example} The hypotheses are needed
:label: ex-koenig-hypotheses

1. Let $V=\mathbb{N}$ and let the edges be the sets $\{0,n\}$ for $n\geq1$. This graph, a
   star, is infinite and connected, and it contains no ray, since a path in it has at most
   three vertices. It is not locally finite, because every $n\geq1$ is a neighbour of $0$.
1. Let $G$ be the disjoint union of cycles $C_3,C_4,C_5,\dots$, where $C_n$ has $n$
   vertices. Every vertex of $G$ has two neighbours, so $G$ is infinite and locally finite.
   It is not connected, and it contains no ray, since all vertices of a path lie in one
   cycle. It contains paths with any given finite number of vertices.
1. Let $T$ be the set of all strictly decreasing finite sequences of natural numbers, a tree
   on $\mathbb{N}$ in the sense of {prf:ref}`def-tree`. It is infinite and has no infinite
   branch, because there is no infinite strictly decreasing sequence of natural numbers. The
   empty sequence has infinitely many extensions by one term. So the hypothesis on $T$ in
   {prf:ref}`prop-koenig-trees` is needed.

:::

:::{prf:corollary} Kőnig's infinity lemma for sequences of sets
:label: cor-koenig-inverse-sequences

Let $(E_n)_{n\in\mathbb{N}}$ be a sequence of nonempty sets and let
$p_n\colon E_{n+1}\to E_n$ be maps, for $n\in\mathbb{N}$. Suppose that $E_0$ is finite and that
$p_n^{-1}(x)$ is finite for all $n\in\mathbb{N}$ and $x\in E_n$. Then there is a sequence
$(a_n)_{n\in\mathbb{N}}$ with $a_n\in E_n$ and $p_n(a_{n+1})=a_n$ for every
$n\in\mathbb{N}$.
:::

:::{prf:proof}
For $m\leq n$ let $p_{m,n}\colon E_n\to E_m$ be the composite
$p_m\circ p_{m+1}\circ\dots\circ p_{n-1}$, the identity if $m=n$. Let $P$ be the set of
the pairs $(n,x)$ with $n\in\mathbb{N}$ and $x\in E_n$, and let $(m,x)\leq(n,y)$ if $m\leq n$
and $p_{m,n}(y)=x$. This is a partial order, since $p_{l,m}\circ p_{m,n}=p_{l,n}$ for
$l\leq m\leq n$. If $(m,x)<(n,y)$, then $m<n$, and the pair $(m+1,p_{m+1,n}(y))$ lies above
$(m,x)$ and below or at $(n,y)$. So $(n,y)$ covers $(m,x)$ if and only if $n=m+1$ and
$p_m(y)=x$. Hence $P$ satisfies condition (1) of
{prf:ref}`thm-koenig-ordered-sets`, and condition (2) because the sets $p_m^{-1}(x)$ are
finite.

As the sets $E_n$ are nonempty, $P$ is infinite. Every element $(n,y)$ of $P$ lies above
$(0,p_{0,n}(y))$. Since $E_0$ is finite, there is $x\in E_0$ such that infinitely many
elements of $P$ lie above $(0,x)$. {prf:ref}`thm-koenig-ordered-sets` with $b=(0,x)$ gives
a sequence in $P$ that starts at $(0,x)$ and in which every term covers the preceding one.
Its terms are of the form $(n,a_n)$ with $a_n\in E_n$ and $p_n(a_{n+1})=a_n$.
:::

:::{prf:corollary} Kőnig's infinity lemma for sequences of finite sets
:label: cor-koenig-finite-sets

Let $(E_n)_{n\in\mathbb{N}}$ be a sequence of finite nonempty sets, and for every
$n\in\mathbb{N}$ let $R_n\subseteq E_n\times E_{n+1}$ be a relation such that for every
$y\in E_{n+1}$ there is $x\in E_n$ with $(x,y)\in R_n$. Then there is a sequence
$(a_n)_{n\in\mathbb{N}}$ with $a_n\in E_n$ and $(a_n,a_{n+1})\in R_n$ for every
$n\in\mathbb{N}$.
:::

:::{prf:proof}
For every $n\in\mathbb{N}$ choose a map $p_n\colon E_{n+1}\to E_n$ with
$(p_n(y),y)\in R_n$ for every $y\in E_{n+1}$. The sets $E_n$ are finite, so the hypotheses of
{prf:ref}`cor-koenig-inverse-sequences` hold. The sequence that it gives satisfies
$(a_n,a_{n+1})=(p_n(a_{n+1}),a_{n+1})\in R_n$.
:::

:::{prf:proposition} Kőnig's lemma for trees
:label: prop-koenig-trees

Let $T$ be a tree on a set $A$ such that for every $s\in T$ there are only finitely many
$a\in A$ with $s^\frown a\in T$. Then $T$ has an infinite branch if and only if $T$ is
infinite. More precisely, if $s\in T$ is an
initial segment of infinitely many elements of $T$, then $s$ is an initial segment of an
infinite branch of $T$.
:::

:::{prf:proof}
If $x\in A^{\mathbb{N}}$ is an infinite branch, then the sequences $x|n$ for $n\in\mathbb{N}$
are infinitely many elements of $T$.

Order $T$ by letting $s\leq t$ if $s$ is an initial segment of $t$. If $s<t$, then the
initial segment of $t$ that has one term more than $s$ belongs to $T$. So the elements that
cover $s$ are the sequences $s^\frown a\in T$ with $a\in A$, and conditions (1) and (2) of
{prf:ref}`thm-koenig-ordered-sets` hold. Let $s\in T$ be an initial segment of infinitely
many elements of $T$. The theorem with $b=s$ gives elements $s=t_0,t_1,t_2,\dots$ of $T$ such
that $t_{n+1}$ extends $t_n$ by one term. They are initial segments of one sequence
$x\in A^{\mathbb{N}}$. Every $x|n$ is an initial segment of some $t_k$, so it belongs to $T$,
and $x$ is an infinite branch of $T$ with initial segment $s$. If $T$ is infinite, this
applies to the empty sequence, which is an initial segment of every element of $T$ and
therefore belongs to $T$.
:::

:::{prf:proposition} Colourings of countable graphs
:label: prop-countable-graph-colouring

Let $k\in\mathbb{N}$. A *colouring* with $k$ colours of a graph with vertex set $V$ is a
map $c\colon V\to\{1,\dots,k\}$ with $c(v)\neq c(w)$ for all adjacent vertices $v$ and $w$.
Let $G$ be a graph with a countable set $V$ of vertices. Suppose that for every finite set
$F\subseteq V$ the graph with vertex set $F$ whose edges are the edges of $G$ contained in $F$
has a colouring with $k$ colours. Then $G$ has a colouring with $k$ colours.
:::

:::{prf:proof}
If $V$ is finite, take $F=V$. Otherwise let $v_0,v_1,v_2,\dots$ be an
enumeration of $V$ without repetitions. For $n\in\mathbb{N}$ let $V_n=\{v_i:i<n\}$, and let
$E_n$ be the set of the colourings with $k$ colours of the graph with vertex set $V_n$ whose
edges are the edges of $G$ contained in $V_n$. The set $E_n$ is finite, and by hypothesis it
is nonempty. The restriction to $V_n$ of a colouring in $E_{n+1}$ belongs to $E_n$. By
{prf:ref}`cor-koenig-inverse-sequences` there are $c_n\in E_n$ such that $c_n$ is the
restriction of $c_{n+1}$ for every $n$. Let $c\colon V\to\{1,\dots,k\}$ be the map whose
restriction to $V_n$ is $c_n$ for every $n$. Two adjacent vertices belong to a common set
$V_n$, so they have different colours.
:::

The same holds for graphs with an arbitrary set of vertices, by the De Bruijn–Erdős theorem
({prf:ref}`thm-de-bruijn-erdos`).

% history

Infinite graphs were introduced by Dénes Kőnig in a paper of 1916 on graphs and their
applications to determinants and to set theory (§3 of {cite}`Koenig1916`). The infinity lemma
came out of the analysis of a proof in set theory that Kőnig had given together with Stephan
Valkó {cite:p}`KoenigValko1926`. It first appeared in 1926, in a paper on correspondences
between sets (§3 of {cite}`Koenig1926`), and a paper of 1927 is devoted to it
{cite:p}`Koenig1927`. This account of the origin of the lemma is Kőnig's own (p. 121 of
{cite}`Koenig1927`).

The paper of 1927 begins with the statement for sequences of finite sets, called Lemma A there,
which is {prf:ref}`cor-koenig-finite-sets`. It deduces the lemma for graphs,
{prf:ref}`thm-koenig-infinity-lemma`, and shows with a star and with a disjoint union of
polygons, as in {prf:ref}`ex-koenig-hypotheses`, that neither of the two hypotheses can be left
out. The other sections give four applications (§§2–5 of {cite}`Koenig1927`). The first is a
generalisation of Borel's covering theorem. The second reduces the colouring of infinite maps to
the colouring of finite ones, a result that L. H. Thomas had found shortly before; the proof of
{prf:ref}`prop-countable-graph-colouring` is the same argument, with a graph in the place of the
map. The third is on lines of descent. The fourth, which Kőnig owed to von Neumann, is on games
such as chess: for every position from which a player can force a win there is a number of moves
within which the win can be forced. An addendum contains proofs by Zermelo, who had lectured on
the theory of chess in 1912.

The lemma for trees of finite sequences, {prf:ref}`prop-koenig-trees`, is stated in this form by
Hrbacek and Jech (Chapter 12, Lemma 3.3 of {cite}`HrbacekJech1999`), whose book also has the
tree without an infinite branch of {prf:ref}`ex-koenig-hypotheses` (Chapter 12, Example 3.2(d)
of {cite}`HrbacekJech1999`). The theorem on sums and products of cardinals mentioned at the
beginning is due to Julius Kőnig; its history is in [](#sec-cardinals).

% formalisation-note

The versions of the lemma for ordered sets ({prf:ref}`thm-koenig-ordered-sets`) and for
sequences of sets ({prf:ref}`cor-koenig-inverse-sequences`) are formalised in Mathlib, in
the file `Mathlib/Order/KonigLemma.lean` by Peter Nelson; the first one is stated here
in the form given there. {prf:ref}`prop-countable-graph-colouring` is formalised for
arbitrary graphs, by compactness and not by Kőnig's lemma, in
`Mathlib/Combinatorics/SimpleGraph/Finsubgraph.lean` by Joanna Choules. The version for
graphs ({prf:ref}`thm-koenig-infinity-lemma`) is not in Mathlib, where the first of these
files lists it as still to be done, and neither is the version for trees
({prf:ref}`prop-koenig-trees`).
