(sec-sequential-spaces)=
# Sequential spaces and Fréchet–Urysohn spaces

Sequences do not describe a topology in general, but they do in the spaces treated here. The
sequential closure of a set consists of the limits of the sequences in it, and sequentially
closed sets and sequentially continuous maps are defined by sequences
({prf:ref}`def-sequential-closure` and {prf:ref}`prop-sequential-closure`). In a Fréchet–Urysohn
space closures are sequential closures, and in a sequential space the sequentially closed sets
are the closed sets ({prf:ref}`def-sequential-space`); first countable spaces are
Fréchet–Urysohn, and Fréchet–Urysohn spaces are sequential
({prf:ref}`thm-first-countable-frechet`). Limits of maps can be computed with sequences in
Fréchet–Urysohn spaces ({prf:ref}`prop-frechet-urysohn`), and continuity can be tested on
sequences in sequential spaces, a class closed under quotients and sums
({prf:ref}`prop-sequential-spaces`). In a first countable space every cluster point of a
sequence is the limit of a subsequence ({prf:ref}`thm-cluster-point-subsequence`).

Sequences are maps $\mathbb{N}\to X$, and their limits and cluster points are taken along the
filter of sections of $\mathbb{N}$, the cofinite filter ({prf:ref}`def-filter-convergence` and
{prf:ref}`def-cluster-point`). A subsequence of $(x_n)$ is a sequence $(x_{\varphi(k)})$ with
$\varphi\colon\mathbb{N}\to\mathbb{N}$ strictly increasing. The Fréchet–Urysohn spaces are
elsewhere called Fréchet spaces; the name used here avoids a clash with the Fréchet spaces of
functional analysis.

:::{prf:definition} Sequential closure, sequentially closed set, sequential continuity
:label: def-sequential-closure

Let $X$ be a topological space and $A\subseteq X$. The *sequential closure* of $A$
is the set $[A]_{\mathrm{seq}}$ of the points $x\in X$ such that some sequence of
points of $A$ converges to $x$. The set $A$ is
*sequentially closed* if it contains the limits of all convergent sequences of its
points, that is, if $x\in A$ whenever $x_n\in A$ for every $n$ and $(x_n)$ converges to
$x$. A map $f\colon X\to Y$ to a topological space $Y$
is *sequentially continuous* if $(f(x_n))$ converges to $f(x)$ for every sequence
$(x_n)$ in $X$ that converges to a point $x$.
:::

The sequential closure of a set need not be sequentially closed.

:::{prf:proposition} Sequential closure
:label: prop-sequential-closure

Let $X$ and $Y$ be topological spaces and $A\subseteq X$.

1. $A\subseteq[A]_{\mathrm{seq}}\subseteq\overline{A}$. The set $A$ is sequentially
   closed if and only if $[A]_{\mathrm{seq}}=A$, and every closed set is sequentially
   closed.
1. Every continuous map $f\colon X\to Y$ is sequentially continuous. If
   $f\colon X\to Y$ is sequentially continuous and $B\subseteq Y$ is sequentially closed,
   then $f^{-1}(B)$ is sequentially closed.

:::

:::{prf:proof}
(1) The constant sequence at a point of $A$ converges to it. If $x_n\in A$ for every $n$
and $(x_n)$ converges to $x$, every neighbourhood of $x$ contains some $x_n$, so it
meets $A$, and $x\in\overline{A}$ by {prf:ref}`prop-closure`. The set $A$ is
sequentially closed if and only if $[A]_{\mathrm{seq}}\subseteq A$, which together with
$A\subseteq[A]_{\mathrm{seq}}$ gives the second statement. If $A$ is closed, then
$[A]_{\mathrm{seq}}\subseteq\overline{A}=A$ ({prf:ref}`prop-closure`).

(2) A continuous map is continuous at every point, and the composite of a sequence
converging to $x$ with a map continuous at $x$ converges to $f(x)$
({prf:ref}`prop-continuity-at-point`). If $x_n\in f^{-1}(B)$ for every $n$ and
$(x_n)$ converges to $x$, then $(f(x_n))$ is a sequence in $B$ that converges to $f(x)$,
so $f(x)\in B$.
:::

:::{prf:definition} Fréchet–Urysohn space, sequential space
:label: def-sequential-space

A topological space $X$ is a *Fréchet–Urysohn space* if $\overline{A}\subseteq
[A]_{\mathrm{seq}}$ for every $A\subseteq X$, that is, if every point of the closure of a
set is the limit of a sequence of points of the set. It is a *sequential space* if
every sequentially closed subset of $X$ is closed.
:::

:::{prf:theorem} First countable spaces are Fréchet–Urysohn spaces
:label: thm-first-countable-frechet

Every first countable space is a Fréchet–Urysohn space, and every Fréchet–Urysohn space
is a sequential space.
:::

:::{prf:proof}
Let $X$ be first countable, $A\subseteq X$, and $x\in\overline{A}$. By
{prf:ref}`prop-first-countable`, $x$ has a fundamental system of neighbourhoods
$V_0\supseteq V_1\supseteq\cdots$. Every $V_n$ meets $A$
({prf:ref}`prop-closure`); choose $x_n\in V_n\cap A$. Every neighbourhood of $x$
contains some $V_m$, hence $x_n$ for every $n\geq m$, so $(x_n)$ converges to $x$ and
$x\in[A]_{\mathrm{seq}}$.

Let $X$ be a Fréchet–Urysohn space and $A$ a sequentially closed subset. Then
$\overline{A}\subseteq[A]_{\mathrm{seq}}=A$ ({prf:ref}`prop-sequential-closure`),
so $A$ is closed ({prf:ref}`prop-closure`).
:::

:::{prf:proposition} Fréchet–Urysohn spaces
:label: prop-frechet-urysohn

Let $X$ be a Fréchet–Urysohn space, $A\subseteq X$, and $x\in X$.

1. The point $x$ belongs to $\overline{A}$ if and only if some sequence of points of
   $A$ converges to $x$; that is, $[A]_{\mathrm{seq}}=\overline{A}$.
1. Let $f\colon X\to Y$ be a map to a topological space and $y\in Y$. Then $f$ has
   limit $y$ along $\mathcal{N}(x)$ if and only if $(f(x_n))$ converges to $y$ for every
   sequence $(x_n)$ that converges to $x$.
1. If $g\colon Z\to X$ is an inducing map of topological spaces, then $Z$ is a
   Fréchet–Urysohn space. In particular every subspace of a Fréchet–Urysohn space is a
   Fréchet–Urysohn space.

:::

:::{prf:proof}
(1) This is the definition together with $[A]_{\mathrm{seq}}\subseteq\overline{A}$
({prf:ref}`prop-sequential-closure`).

(2) If $f$ has limit $y$ along $\mathcal{N}(x)$ and $(x_n)$ converges to $x$, then for
every neighbourhood $W$ of $y$ the set $f^{-1}(W)$ is a neighbourhood of $x$, which
contains $x_n$ for all but finitely many $n$; so $f(x_n)\in W$ for all but finitely many
$n$. Conversely, suppose that $f$ does not have limit $y$: some neighbourhood $W$ of $y$
has $f^{-1}(W)\notin\mathcal{N}(x)$. Then $x\notin\operatorname{int}(f^{-1}(W))$
({prf:ref}`prop-interior`), that is, $x$ lies in the closure of
$X\setminus f^{-1}(W)$ ({prf:ref}`prop-closure`). By (1) there is a sequence
$(x_n)$ in $X\setminus f^{-1}(W)$ that converges to $x$, and no $f(x_n)$ lies in $W$, so
$(f(x_n))$ does not converge to $y$.

(3) Let $A\subseteq Z$ and $z\in\overline{A}$. The map $g$ is continuous
({prf:ref}`prop-embeddings`), so $g(z)\in\overline{g(A)}$
({prf:ref}`prop-continuity-at-point`), and by (1) there is a sequence $(a_n)$ in
$A$ such that $(g(a_n))$ converges to $g(z)$. Every neighbourhood of $z$ contains
$g^{-1}(V)$ for a neighbourhood $V$ of $g(z)$ ({prf:ref}`prop-embeddings`), and
$a_n\in g^{-1}(V)$ for all but finitely many $n$; so $(a_n)$ converges to $z$. The
inclusion of a subspace is an embedding, hence inducing ({prf:ref}`prop-embeddings`).
:::

:::{prf:proposition} Sequential spaces
:label: prop-sequential-spaces

1. Let $X$ be a sequential space. A subset of $X$ is closed if and only if it is
   sequentially closed, and a map $f\colon X\to Y$ to a topological space is continuous
   if and only if it is sequentially continuous.
1. Let $X$ be a sequential space, $S$ a set, and $f\colon X\to S$ a map. Then $S$ with
   the topology coinduced by $f$ is a sequential space. In particular, if
   $f\colon X\to Y$ is a quotient map of topological spaces, then $Y$ is a sequential
   space,
   and every quotient space of $X$ is sequential.
1. Let $(\mathcal{T}_i)_{i\in I}$ be a family of topologies on a set $S$, for each of
   which $S$ is a sequential space. Then $S$ is a sequential space for the topology whose
   open sets are the sets open for every $\mathcal{T}_i$.
1. The sum of a family of sequential spaces is a sequential space.

:::

:::{prf:proof}
(1) Closed sets are sequentially closed ({prf:ref}`prop-sequential-closure`), and
the converse is the definition. Continuous maps are sequentially continuous
({prf:ref}`prop-sequential-closure`). If $f$ is sequentially continuous and
$F\subseteq Y$ is closed, then $F$ is sequentially closed, so $f^{-1}(F)$ is sequentially
closed ({prf:ref}`prop-sequential-closure`) and therefore closed, and $f$ is
continuous by {prf:ref}`thm-continuity-criteria`.

(2) Let $B\subseteq S$ be sequentially closed for the coinduced topology. The map $f$ is
continuous for it ({prf:ref}`prop-final-topologies`), hence sequentially
continuous, so $f^{-1}(B)$ is sequentially closed in $X$ and therefore closed. A set
whose preimage is closed is closed for the coinduced topology, since the open sets are
those whose preimage is open and preimages commute with complements; so $B$ is closed.
A quotient map is surjective and its codomain carries the coinduced topology
({prf:ref}`def-quotient-map`), and the quotient topology is coinduced by the
canonical map ({prf:ref}`def-quotient-space`).

(3) Let $\mathcal{T}$ be the topology of the sets open for every $\mathcal{T}_i$
({prf:ref}`prop-lattice-of-topologies`); it is coarser than every $\mathcal{T}_i$,
so a sequence that converges for $\mathcal{T}_i$ converges for $\mathcal{T}$
({prf:ref}`prop-continuity-comparison` and
{prf:ref}`prop-continuity-at-point`). Hence a $\mathcal{T}$-sequentially closed
set $B$ is $\mathcal{T}_i$-sequentially closed for every $i$, so it is
$\mathcal{T}_i$-closed for every $i$, and its complement is $\mathcal{T}$-open.

(4) Let $B$ be a sequentially closed subset of the sum $\bigsqcup_iX_i$. Every
injection $\mathrm{in}_i$ is continuous ({prf:ref}`prop-sum-topology`), so
$\mathrm{in}_i^{-1}(B)$ is sequentially closed in $X_i$
({prf:ref}`prop-sequential-closure`) and therefore closed, and $B$ is closed by
{prf:ref}`prop-sum-topology`.
:::

:::{prf:theorem} Cluster points and subsequences
:label: thm-cluster-point-subsequence

Let $X$ be a first countable space and $x\in X$.

1. Let $I$ be a set, $\mathcal{F}$ the filter on $I$ generated by a countable set of
   subsets of $I$, and $f\colon I\to X$ a map of which $x$ is a cluster point along
   $\mathcal{F}$. Then there is a sequence $(i_n)$ in $I$ such that, for every
   $M\in\mathcal{F}$, $i_n\in M$ for all but finitely many $n$, and $(f(i_n))$ converges
   to $x$. In particular, if $x$ is a cluster point of such a filter $\mathcal{F}$ on $X$,
   some sequence converges to $x$ and lies eventually in every set of $\mathcal{F}$.
1. If $x$ is a cluster point of a sequence $(x_n)$ in $X$, there is a strictly
   increasing map $\varphi\colon\mathbb{N}\to\mathbb{N}$ such that the subsequence
   $(x_{\varphi(k)})$ converges to $x$.

:::

:::{prf:proof}
(1) Let $\mathcal{G}$ be a countable set of subsets that generates $\mathcal{F}$, and
$G_0,G_1,\dots$ an enumeration of $\mathcal{G}\cup\{I\}$. The sets
$M_n=G_0\cap\dots\cap G_n$ decrease, belong to $\mathcal{F}$, and every set of
$\mathcal{F}$ contains one of them, since it contains a finite intersection of sets of
$\mathcal{G}$ ({prf:ref}`prop-filter-generation`). Let $V_0\supseteq
V_1\supseteq\cdots$ be a fundamental system of neighbourhoods of $x$
({prf:ref}`prop-first-countable`). As $x$ is a cluster point of $f$ along
$\mathcal{F}$, for every $n$ there is $i_n\in M_n$ with $f(i_n)\in V_n$
({prf:ref}`prop-map-limits`). If $M\in\mathcal{F}$ contains $M_m$, then $i_n\in
M_n\subseteq M$ for every $n\geq m$; and if a neighbourhood $V$ of $x$ contains $V_m$,
then $f(i_n)\in V$ for every $n\geq m$. For the second statement take $I=X$ and $f$ the
identity.

(2) The cofinite filter on $\mathbb{N}$ is generated by the countable set of the sets
$\{n:n\geq m\}$, $m\in\mathbb{N}$, so (1) gives a sequence $(j_n)$ in $\mathbb{N}$ such
that, for every $m$, $j_n\geq m$ for all but finitely many $n$, and such that $(x_{j_n})$
converges to $x$. Define $n_0=0$ and, recursively, $n_{k+1}>n_k$ with
$j_{n_{k+1}}>j_{n_k}$; then $\varphi(k)=j_{n_k}$ is strictly increasing, and
$(x_{\varphi(k)})$ converges to $x$, since for every neighbourhood $V$ of $x$ all but
finitely many $x_{j_n}$ lie in $V$ and $n_k\geq k$.
:::

% history

The study of abstract spaces began with sequences. In 1906 Fréchet considered sets on which
certain sequences have a limit, subject to the two conditions that a constant sequence converge
to its value and that every subsequence of a convergent sequence have the same limit; closed
sets, derived sets, and continuity are defined there by sequences {cite:p}`Frechet1906`. Urysohn
showed, in a note written in 1922 or 1923 and published in 1926, which convergences can be
recovered from the derived sets that they define: those for which a sequence converges to a
point as soon as each of its subsequences has a subsequence converging to the point
{cite:p}`Urysohn1926`.

The relation between such convergences and topologies was worked out around 1960. Kisyński
extended the result of Urysohn to the topology whose closed sets are the sequentially closed
ones {cite:p}`Kisynski1960`, Dolcher studied the passage from convergences to topologies and
back as a pair of functors {cite:p}`Dolcher1960`, and Dudley wrote on sequential convergence in
1964 {cite:p}`Dudley1964`. Herrlich and Strecker describe this development, and call Dolcher's
paper the first systematic investigation of it by categories (pp. 289–292 of
{cite}`HerrlichStrecker1997`).

Sequential spaces and Fréchet–Urysohn spaces were known informally for a long time, and Franklin
was the first to examine them thoroughly, in 1965 {cite:p}`Franklin1965` and 1967
{cite:p}`Franklin1967`, as Engelking notes (p. 55 of {cite}`Engelking1989`). Franklin does not
assume that limits are unique, and describes the sequential spaces as the quotients of the first
countable spaces, or of the metric spaces. The Fréchet–Urysohn spaces are the sequential spaces
all of whose subspaces are sequential; Franklin and Engelking call them Fréchet spaces, as
Arhangel'skii did in 1963 in a note that relates them to the images of metric spaces under
certain maps {cite:p}`Arhangelskii1963`.

The text follows Engelking (Section 1.6 of {cite}`Engelking1989`), the second chapter of
Kelley's book {cite:p}`Kelley1975`, from which {prf:ref}`thm-cluster-point-subsequence` is
taken, and Franklin's first paper. Kelley's subsequences are more general: only the indices have
to tend to infinity (Chapter 2, p. 63 of {cite}`Kelley1975`). The name Fréchet–Urysohn space is
the one used in Mathlib.

% formalisation-note

The statements are formalised in Mathlib, in the files
`Topology/Defs/Sequences.lean` and `Topology/Sequences.lean`, by
Jan-David Salchow, Patrick Massot, and Yury Kudryashov, and, for subsequences, in
`Topology/Bases.lean`, by Johannes Hölzl and Mario Carneiro.
