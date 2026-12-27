(sec-zero-dimensional-spaces)=
# Zero-dimensional spaces

A topological space is zero-dimensional if its clopen sets form a base ({prf:ref}`def-zero-dimensional-space`).
Such a space is completely regular ({prf:ref}`prop-zero-dimensional-spaces`), and a completely regular space with
fewer than $2^{\aleph_0}$ points is zero-dimensional ({prf:ref}`prop-small-completely-regular`). In a compact
zero-dimensional space clopen sets separate disjoint closed sets, and every open cover is refined by a finite partition into
clopen sets ({prf:ref}`thm-clopen-partitions`). So continuous maps on such a space are approximated by locally constant
maps with finitely many values ({prf:ref}`prop-locally-constant-approximation`).

The definition includes no separation axiom, and the empty space is zero-dimensional. With some
definitions a zero-dimensional space is moreover a nonempty $T_1$ space. The relation with other
forms of disconnectedness is discussed in {prf:ref}`rem-kinds-of-disconnectedness`, and
zero-dimensional Polish spaces are the subject of {prf:ref}`thm-zero-dimensional`.

:::{prf:definition} Zero-dimensional space
:label: def-zero-dimensional-space

A topological space is *zero-dimensional* if its clopen subsets form a base of its topology, that is, if every
neighbourhood of every point $x$ contains a clopen set that contains $x$.
:::

:::{prf:proposition} Zero-dimensional spaces
:label: prop-zero-dimensional-spaces

Let $X$ be a topological space.

1. If the topology of $X$ has a base that consists of clopen sets, or if every point of $X$ has a fundamental system of
   neighbourhoods that consists of clopen sets, then $X$ is zero-dimensional.
1. Discrete spaces, indiscrete spaces, and the ultrafilter spaces of all sets are zero-dimensional.
1. If there is an inducing map from $X$ to a zero-dimensional space, $X$ is zero-dimensional; in particular subspaces of
   zero-dimensional spaces are zero-dimensional. Products and sums of zero-dimensional
   spaces are zero-dimensional.
1. If $X$ is zero-dimensional, it is completely regular. In particular every zero-dimensional $T_0$ space is a Tychonoff
   space.

:::

:::{prf:proof}
(1) In both cases every neighbourhood of a point $x$ contains a clopen set that contains $x$
({prf:ref}`prop-topological-basis`).

(2) Every subset of a discrete space is clopen. The open sets of an indiscrete space $X$ are $\emptyset$ and $X$, and they are
clopen. The base of the definition of an ultrafilter space consists of clopen sets ({prf:ref}`prop-ultrafilter-space`).

(3) If $f\colon X\to Y$ is inducing and $\mathcal{B}$ is a base of $Y$ that consists of clopen sets, the sets $f^{-1}(B)$ with
$B\in\mathcal{B}$ are clopen, and they form a base of $X$ ({prf:ref}`prop-basis-constructions`). Let $(X_i)_{i\in I}$ be a
family of zero-dimensional spaces. The sets $\prod_{j\in J}B_j\times\prod_{i\in I\setminus J}X_i$ with $J\subseteq I$ finite and
$B_j\subseteq X_j$ clopen form a base of the product ({prf:ref}`prop-basis-constructions`). Such a set is a finite
intersection of inverse images of clopen sets under projections, so it is clopen. The images in the sum of the clopen
subsets of the $X_i$ form a base of the sum ({prf:ref}`prop-basis-constructions`), and they are clopen
({prf:ref}`prop-sum-topology`).

(4) Let $F\subseteq X$ be closed and $x\in X\setminus F$. There is a clopen set $C$ with $x\in C\subseteq X\setminus F$. The
function that is $0$ on $C$ and $1$ on $X\setminus C$ is continuous, because the inverse image of every set is $\emptyset$, $C$,
$X\setminus C$, or $X$, and it is $0$ at $x$ and $1$ on $F$.
:::

:::{prf:proposition} Completely regular spaces with few points
:label: prop-small-completely-regular

1. Every completely regular space of cardinality less than $2^{\aleph_0}$ is zero-dimensional.
1. Every countable regular space is zero-dimensional.

:::

:::{prf:proof}
(1) Let $X$ be such a space, $x\in X$, and $U$ an open set that contains $x$. There is a continuous function
$f\colon X\to[0,1]$ with $f(x)=0$ and $f(y)=1$ for every $y\in X\setminus U$. The interval $(0,1)$ has cardinality $2^{\aleph_0}$
({prf:ref}`thm-continuum-cardinality`), and $f(X)$ has at most as many elements as $X$, so there is a number $r\in(0,1)$ that
is not a value of $f$. The set $f^{-1}([0,r))=f^{-1}([0,r])$ is clopen, it contains $x$, and it is contained in $U$.

(2) A countable space is a Lindelöf space ({prf:ref}`prop-lindelof-spaces`), so a countable regular space is normal
({prf:ref}`thm-regular-lindelof-normal`). A regular space is an $R_0$ space ({prf:ref}`prop-regular-hierarchy`
and {prf:ref}`prop-hausdorff-hierarchy`), and a normal $R_0$ space is completely regular
({prf:ref}`cor-normal-completely-regular`). Since $\aleph_0<2^{\aleph_0}$ ({prf:ref}`thm-continuum-cardinality`), the
assertion follows from (1).
:::

:::{prf:theorem} Clopen sets in compact zero-dimensional spaces
:label: thm-clopen-partitions

Let $X$ be a compact zero-dimensional space.

1. If $F\subseteq X$ is closed, $U\subseteq X$ is open, and $F\subseteq U$, there is a clopen set $C$ with
   $F\subseteq C\subseteq U$.
1. Let $Z_1,\dots,Z_n$ be pairwise disjoint closed subsets of $X$ and $D_1,\dots,D_n$ clopen subsets with
   $Z_i\subseteq D_i$ for every $i$. Then there are pairwise disjoint clopen sets $C_1,\dots,C_n$ with
   $Z_i\subseteq C_i\subseteq D_i$ for every $i$ and $C_1\cup\dots\cup C_n=D_1\cup\dots\cup D_n$.
1. For every open cover $(U_i)_{i\in I}$ of $X$ there is a partition of $X$ into finitely many nonempty clopen sets each of
   which is contained in some $U_i$.
:::

:::{prf:proof}
(1) Every point of $F$ belongs to a clopen set contained in $U$. The set $F$ is compact ({prf:ref}`prop-compact-sets`), so
finitely many of these sets cover it. Their union is clopen and has the required properties.

(2) For every $i$ the set $D_i\setminus\bigcup_{j\neq i}Z_j$ is open and contains $Z_i$. By (1) there is a clopen set $E_i$ with
$Z_i\subseteq E_i\subseteq D_i$ that does not meet $Z_j$ for $j\neq i$. The clopen sets
$E'_i=E_i\setminus(E_1\cup\dots\cup E_{i-1})$ are pairwise disjoint, and $Z_i\subseteq E'_i\subseteq D_i$. Let $R$ be the
complement of $E'_1\cup\dots\cup E'_n$ in $D_1\cup\dots\cup D_n$, and let
$C_i=E'_i\cup\bigl((R\cap D_i)\setminus(D_1\cup\dots\cup D_{i-1})\bigr)$. These sets are clopen and pairwise disjoint, they satisfy
$Z_i\subseteq C_i\subseteq D_i$, and their union is $D_1\cup\dots\cup D_n$.

(3) Every point of $X$ belongs to a clopen set that is contained in some $U_i$. Since $X$ is compact, finitely many of these clopen
sets, say $V_1,\dots,V_m$, cover $X$. The sets $V_k\setminus(V_1\cup\dots\cup V_{k-1})$ are clopen and pairwise disjoint, and they
cover $X$. Those that are not empty form the partition.
:::

:::{prf:proposition} Approximation by locally constant maps
:label: prop-locally-constant-approximation

Let $X$ be a compact Hausdorff zero-dimensional space, $V$ a topological space, $f\colon X\to V$ a continuous map, and
$S\subseteq V\times V$ a neighbourhood of the diagonal $\{(v,v):v\in V\}$.

1. There is a partition of $X$ into finitely many nonempty clopen sets $D_1,\dots,D_n$ such that $(f(x),f(x'))\in S$
   whenever $x$ and $x'$ belong to the same $D_i$.
1. There are such a partition and points $v_1,\dots,v_n\in V$ such that the map $g\colon X\to V$ with value $v_i$ on $D_i$
   satisfies $(f(x),g(x))\in S$ for every $x\in X$. The map $g$ is continuous.
1. If $V$ is a commutative monoid, written additively, the map $g$ of (2) is the sum $g_1+\dots+g_n$, where $g_i$ is equal to
   $v_i$ on $D_i$ and to $0$ on $X\setminus D_i$.

:::

:::{prf:proof}
(1) Let $x\in X$. The set $S$ is a neighbourhood of $(f(x),f(x))$, so there is an open set $W_x\subseteq V$ with $f(x)\in W_x$ and
$W_x\times W_x\subseteq S$ ({prf:ref}`prop-product-topology`). The sets $f^{-1}(W_x)$ form an open cover of $X$. Let
$D_1,\dots,D_n$ be a partition as in {prf:ref}`thm-clopen-partitions`(3) for this cover. If $y,y'\in D_i\subseteq f^{-1}(W_x)$,
then $(f(y),f(y'))\in W_x\times W_x\subseteq S$.

(2) Choose $x_i\in D_i$ and let $v_i=f(x_i)$. For $x\in D_i$ we have $(f(x),g(x))=(f(x),f(x_i))\in S$. The map $g$ is constant on each
of the open sets $D_i$, which cover $X$, so it is continuous ({prf:ref}`prop-pasting`).

(3) Every $x\in X$ belongs to exactly one $D_i$, so $g_1(x)+\dots+g_n(x)=v_i=g(x)$.
:::

For example, if $V$ is a normed space, $\varepsilon>0$, and $S$ is the set of the pairs $(v,w)$ with $\|v-w\|<\varepsilon$, the
proposition gives a map $g=v_1\mathbf{1}_{D_1}+\dots+v_n\mathbf{1}_{D_n}$ with $\|f(x)-g(x)\|<\varepsilon$ for every $x\in X$.

% history

The first space to be described as having dimension zero was the space of sequences of natural
numbers, introduced by Baire in 1909 {cite:p}`Baire1909`. In 1910 Fréchet compared the
dimensions of abstract sets by means of embeddings, and identified Baire's space of dimension
zero among the types below the line {cite:p}`Frechet1910`. Sierpiński considered in 1921, without
giving them a name, the subsets of Euclidean spaces in which every point has arbitrarily small
neighbourhoods that are open and closed in the set, and proved that they are, among the sets that
contain no continuum with more than one point, those homeomorphic to a set of real numbers (§2,
p. 89 of {cite}`Sierpinski1921`). The paper also contains a totally separated subset of the plane
that is not of this kind (p. 94 of {cite}`Sierpinski1921`). Engelking credits Sierpiński with the
definition of zero-dimensional spaces, before the beginnings of dimension theory (notes to
Section 6.2 of {cite}`Engelking1989`). In the dimension theory
of Menger (pp. 157–159 of {cite}`Menger1923`) and Urysohn {cite:p}`Urysohn1925Cantoriennes` they became the
spaces of dimension zero. Alexandroff and Urysohn devoted a paper to them in 1928, in which the
space of irrational numbers is characterised among the separable completely metrizable ones as
the only nonempty one in which no nonempty open set is compact ({cite}`AlexandroffUrysohn1928`;
Exercise 6.2.A of {cite}`Engelking1989`).

There is a second definition of dimension zero, by the separation of disjoint closed sets, which
Čech used; the spaces that satisfy it are now called strongly zero-dimensional. Vedenissoff
showed in 1939 that the two definitions are equivalent for compact Hausdorff spaces
{cite:p}`Vedenissoff1939`; this is the content of {prf:ref}`thm-clopen-partitions`. Engelking
credits Vedenissoff also with the extension of this result to Lindelöf spaces, and with the
theorem that every zero-dimensional $T_1$ space is a subspace of a power of the discrete space
with two points (Theorems 6.2.7 and 6.2.16 of {cite}`Engelking1989`).

The definition is that of Willard (Definition 29.4 of {cite}`Willard1970`). Engelking requires
in addition that the space be nonempty and that its points be closed. The text follows Engelking
for the permanence properties and for the countable spaces (Section 6.2 of
{cite}`Engelking1989`).

% formalisation-note

The statements are formalised in Mathlib, in the files `Topology/InductiveDimension/Classes.lean`, by Fernando Chu,
Andrew Yang, and Felix Pernegger, `Topology/Separation/CompletelyRegular.lean`, by Matias Heikkilä, and
`Topology/Separation/DisjointCover.lean`, by David Loeffler. Mathlib defines the zero-dimensional spaces as the spaces
of small inductive dimension at most $0$.
