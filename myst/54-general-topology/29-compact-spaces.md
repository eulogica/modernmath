(sec-compact-spaces)=
# Compact spaces

A space is compact if every open cover of it has a finite subcover
({prf:ref}`def-compact-space`). Equivalently, a family of closed sets has a common
point as soon as each of its finite subfamilies has one, every proper filter has a cluster
point, or every ultrafilter converges ({prf:ref}`thm-compact-criteria`). Compactness
passes to closed subsets and to continuous images ({prf:ref}`prop-compact-sets`),
and it can be tested on covers by sets of a subbase, by Alexander's theorem
({prf:ref}`thm-alexander-subbase`).

No separation axiom is part of the definition. Elsewhere the spaces defined here are often
called quasi-compact, and compact if they are also Hausdorff spaces. Several other parts of this
encyclopaedia follow the second convention, and say so. Products of compact spaces are in
[](#sec-products-of-compact-spaces), and compact sets in Hausdorff and regular spaces in
[](#sec-compact-hausdorff-spaces).

:::{prf:definition} Compact set, compact space
:label: def-compact-space

Let $X$ be a topological space. A set $A\subseteq X$ is *compact* if every open cover
of $A$ has a finite subcover: for every family $(U_i)_{i\in I}$ of open subsets of $X$ with
$A\subseteq\bigcup_{i\in I}U_i$ there is a finite set $J\subseteq I$ with
$A\subseteq\bigcup_{i\in J}U_i$. The space $X$ is a *compact space* if the set $X$ is
compact, and a *noncompact space* otherwise.
:::

:::{prf:theorem} Characterisations of compact sets
:label: thm-compact-criteria

Let $X$ be a topological space and $A\subseteq X$. The following are equivalent:

- (a) $A$ is compact;
- (b) for every family $(F_i)_{i\in I}$ of closed subsets of $X$ with
   $A\cap\bigcap_{i\in I}F_i=\emptyset$ there is a finite set $J\subseteq I$ with
   $A\cap\bigcap_{i\in J}F_i=\emptyset$;
- (c) every proper filter on $X$ that contains $A$ has a cluster point in $A$;
- (d) every ultrafilter on $X$ that contains $A$ converges to a point of $A$.

In particular, $X$ is a compact space if and only if every family of closed subsets of $X$
with the finite intersection property has a nonempty intersection, if and only if every proper filter on $X$ has a
cluster point, and if and only if every ultrafilter on $X$ converges.
:::

:::{prf:proof}
(a) and (b) are equivalent: put $F_i=X\setminus U_i$. Then
$A\cap\bigcap_{i\in J}F_i=\emptyset$ means that $A\subseteq\bigcup_{i\in J}U_i$, for every
$J\subseteq I$.

(b) implies (c): let $\mathcal{F}$ be a proper filter on $X$ with $A\in\mathcal{F}$, and
suppose that no point of $A$ is a cluster point of $\mathcal{F}$, that is, that
$A\cap\bigcap_{M\in\mathcal{F}}\overline{M}=\emptyset$. By (b) there are
$M_1,\dots,M_n\in\mathcal{F}$ with
$A\cap\overline{M_1}\cap\dots\cap\overline{M_n}=\emptyset$. Then
$A\cap M_1\cap\dots\cap M_n=\emptyset$ belongs to $\mathcal{F}$, which is impossible.

(c) implies (d), because an ultrafilter converges to each of its cluster points
({prf:ref}`prop-cluster-points`).

(d) implies (b): suppose that $A\cap\bigcap_{i\in J}F_i\neq\emptyset$ for every finite
$J\subseteq I$. Then the set that consists of $A$ and of the $F_i$ has the finite
intersection property, so it is contained in an ultrafilter $\mathcal{U}$
({prf:ref}`lem-ultrafilter-lemma`). By (d), $\mathcal{U}$ converges to a point $x\in A$,
which is a cluster point of $\mathcal{U}$. So $x\in\overline{F_i}=F_i$ for every $i$, and
$A\cap\bigcap_{i\in I}F_i\neq\emptyset$.

The last assertion is the case $A=X$.
:::

:::{prf:proposition} Compact sets
:label: prop-compact-sets

Let $X$ and $Y$ be topological spaces.

1. Every finite subset of $X$ is compact, and the union of a finite family of compact
   subsets of $X$ is compact.
1. If $A\subseteq X$ is compact, $F\subseteq X$ is closed, and $U\subseteq X$ is open,
   then $A\cap F$ and $A\setminus U$ are compact. In particular a closed subset of a compact
   set is compact, and so is a closed subset of a compact space.
1. If $A\subseteq X$ is compact and $f\colon X\to Y$ is continuous, or only continuous
   on $A$, then $f(A)$ is compact. If $X$ is a compact space and
   $f\colon X\to Y$ is continuous and surjective, then $Y$ is a compact space; in particular quotient spaces of compact spaces
   are compact.
1. A set $A\subseteq X$ is compact if and only if the subspace $A$ is a compact space. If
   $f\colon X\to Y$ is inducing, a set $A\subseteq X$ is compact if and only if $f(A)$ is
   compact.
1. If $f\colon X\to Y$ is inducing, $f(X)$ is closed, and $B\subseteq Y$ is compact, then
   $f^{-1}(B)$ is compact. In particular this holds for a closed embedding $f$, and then $X$
   is a compact space if $Y$ is one.
1. A compact set $A\subseteq X$ whose subspace topology is discrete is finite. So a subset
   of a discrete space is compact if and only if it is finite, and a discrete space is compact
   if and only if it is finite.
1. If a sequence $(x_n)$ in $X$ converges to $x$, the set $\{x\}\cup\{x_n:n\in\mathbb{N}\}$
   is compact.
1. A set $A\subseteq X$ is compact if and only if its neighbourhood kernel $\ker(A)$ is
   compact.

:::

:::{prf:proof}
(1) A finite subset, and a union of finitely many compact sets, are covered by finitely many
sets of an open cover, since each point, or each of the compact sets, is.

(2) Let $(U_i)_{i\in I}$ be an open cover of $A\cap F$. The $U_i$ and $X\setminus F$ form an
open cover of $A$. Finitely many of these sets cover $A$, and those among them that are sets
$U_i$ cover $A\cap F$. The set $A\setminus U$ is $A\cap(X\setminus U)$.

(3) Let $f$ be continuous and let $(V_i)_{i\in I}$ be an open cover of $f(A)$. The sets
$f^{-1}(V_i)$ form an open cover of $A$, so $A\subseteq\bigcup_{i\in J}f^{-1}(V_i)$ for a
finite set $J$, and $f(A)\subseteq\bigcup_{i\in J}V_i$. If $f$ is only continuous on $A$, its
restriction to the subspace $A$ is continuous ({prf:ref}`prop-subspace-maps`), and
$A$ is a compact space by (4), whose proof does not use this assertion. The canonical map
onto a quotient space is continuous and surjective.

(4) Let $f\colon X\to Y$ be inducing. The open sets of $X$ are the sets $f^{-1}(V)$ with $V$
open in $Y$, and $A\subseteq\bigcup_{i\in J}f^{-1}(V_i)$ if and only if
$f(A)\subseteq\bigcup_{i\in J}V_i$. So $A$ is compact if and only if $f(A)$ is. The first
assertion is the case where $f$ is the inclusion of the subspace $A$ in $X$.

(5) The set $f(f^{-1}(B))=B\cap f(X)$ is compact by (2), so $f^{-1}(B)$ is compact by (4).

(6) For every $x\in A$ there is an open set $U_x\subseteq X$ with $U_x\cap A=\{x\}$. Finitely
many of the $U_x$ cover $A$, so $A$ is finite. The converse is (1).

(7) Let $(U_i)_{i\in I}$ be an open cover of the set and $x\in U_k$. Then $U_k$ contains $x_n$
for all but finitely many $n$, and the remaining finitely many points lie in finitely many of
the $U_i$.

(8) An open set contains $A$ if and only if it contains $\ker(A)$, by
{prf:ref}`prop-neighbourhood-kernel`. So a family of open sets is a cover of $A$ if and
only if it is a cover of $\ker(A)$, and the same holds for its finite subfamilies.
:::

:::{prf:proposition} Cluster points and limits in compact sets
:label: prop-compact-cluster-points

Let $X$ be a topological space, $A\subseteq X$ a compact set, $I$ a set, $\mathcal{F}$ a
filter on $I$, and $f\colon I\to X$ a map.

1. If $f^{-1}(A)$ meets every set of $\mathcal{F}$, then $f$ has a cluster point along
   $\mathcal{F}$ that belongs to $A$. In particular every net and every sequence of points of
   $A$ has a cluster point in $A$.
1. Suppose that $f^{-1}(A)\in\mathcal{F}$, and let $B\subseteq X$ be a set that contains
   every cluster point of $f$ along $\mathcal{F}$ that belongs to $A$. Then
   $f^{-1}(V)\in\mathcal{F}$ for every neighbourhood $V$ of $B$. In particular, if $y\in X$ and no
   point of $A$ other than $y$ is a cluster point of $f$ along $\mathcal{F}$, then $f$ has
   limit $y$ along $\mathcal{F}$.
1. If $S\subseteq A$ is infinite, there is a point $x\in A$ such that every neighbourhood of
   $x$ contains infinitely many points of $S$; in
   particular $x$ is an accumulation point of $S$.

:::

:::{prf:proof}
(1) Let $\mathcal{G}$ be the filter on $I$ generated by $\mathcal{F}$ and $f^{-1}(A)$. It is
proper, because $f^{-1}(A)$ meets every set of $\mathcal{F}$
({prf:ref}`prop-filter-generation`). So $f_*(\mathcal{G})$ is a proper filter that
contains $A$, and it has a cluster point $x\in A$ by {prf:ref}`thm-compact-criteria`. Since
$f_*(\mathcal{F})\subseteq f_*(\mathcal{G})$, the point $x$ is a cluster point of
$f_*(\mathcal{F})$ ({prf:ref}`prop-cluster-points`), that is, of $f$ along
$\mathcal{F}$. For a net, take for $\mathcal{F}$ the filter of sections.

(2) We may assume that $V$ is open. If $f^{-1}(V)\notin\mathcal{F}$, no set
$M\in\mathcal{F}$ satisfies $M\cap f^{-1}(A)\subseteq f^{-1}(V)$, because
$M\cap f^{-1}(A)\in\mathcal{F}$. So $f^{-1}(A\setminus V)$ meets every set of $\mathcal{F}$.
The set $A\setminus V$ is compact ({prf:ref}`prop-compact-sets`), so by (1) it contains
a cluster point of $f$ along $\mathcal{F}$. This point belongs to $B\subseteq V$, which is
impossible. For the last assertion take $B=\{y\}$.

(3) The sets $S\setminus E$ with $E$ finite are nonempty and closed under finite
intersections, so they generate a proper filter on $X$, which contains $A$. Let $x\in A$ be a
cluster point of it. If $V$ is a neighbourhood of $x$, then $V\cap(S\setminus E)\neq\emptyset$
for every finite set $E$, so $V\cap S$ is infinite.
:::

:::{prf:proposition} Directed families
:label: prop-compact-intersections

Let $X$ be a topological space.

1. Let $(K_i)_{i\in I}$ be a nonempty family of closed compact subsets of $X$ such that for
   all $i,j\in I$ there is $k\in I$ with $K_k\subseteq K_i\cap K_j$. Every neighbourhood of
   $\bigcap_{i\in I}K_i$ contains some $K_i$. In
   particular, if every $K_i$ is nonempty, then $\bigcap_{i\in I}K_i\neq\emptyset$.
1. If $K_0\supseteq K_1\supseteq K_2\supseteq\cdots$ are nonempty closed subsets of $X$ and
   $K_0$ is compact, then $\bigcap_{n\in\mathbb{N}}K_n\neq\emptyset$.
1. Let $A\subseteq X$ be compact and let $(U_i)_{i\in I}$ be a nonempty family of open sets
   with $A\subseteq\bigcup_{i\in I}U_i$ such that for all $i,j\in I$ there is $k\in I$ with
   $U_i\cup U_j\subseteq U_k$. Then $A\subseteq U_i$ for some $i\in I$.

:::

:::{prf:proof}
(1) It is enough to consider an open neighbourhood $U$. Choose $i_0\in I$. The set
$K_{i_0}\setminus U$ is compact ({prf:ref}`prop-compact-sets`) and does not meet
$\bigcap_{i\in I}K_i$, so by {prf:ref}`thm-compact-criteria` there is a finite set
$J\subseteq I$ with $(K_{i_0}\setminus U)\cap\bigcap_{i\in J}K_i=\emptyset$. By the
hypothesis on the family there is $k\in I$ with $K_k\subseteq K_{i_0}\cap\bigcap_{i\in J}K_i$,
and $K_k\subseteq U$. If $\bigcap_{i\in I}K_i=\emptyset$, take $U=\emptyset$: some $K_k$ is
empty.

(2) The $K_n$ are compact as closed subsets of $K_0$, and (1) applies.

(3) Finitely many of the $U_i$ cover $A$, and some $U_k$ contains them all; if $A=\emptyset$,
any $i\in I$ will do.
:::

:::{prf:theorem} Alexander's subbase theorem
:label: thm-alexander-subbase

Let $X$ be a topological space, $\mathcal{S}$ a subbase of its topology, and $A\subseteq X$. If
every cover of $A$ by sets of $\mathcal{S}$ has a finite subcover, then $A$ is compact. In
particular, $X$ is a compact space if every cover of $X$ by sets of $\mathcal{S}$ has a finite
subcover.
:::

:::{prf:proof}
Suppose that $A$ is not compact. By {prf:ref}`thm-compact-criteria` there is an ultrafilter
$\mathcal{U}$ on $X$ that contains $A$ and converges to no point of $A$. Let $x\in A$. Some
neighbourhood of $x$ does not belong to $\mathcal{U}$, so by
{prf:ref}`prop-generated-topology` there are $G_1,\dots,G_n\in\mathcal{S}$ that contain
$x$ with $G_1\cap\dots\cap G_n\notin\mathcal{U}$. Hence $G_k\notin\mathcal{U}$ for some $k$. So
the sets of $\mathcal{S}$ that do not belong to $\mathcal{U}$ cover $A$. If finitely many of
them, say $H_1,\dots,H_m$, covered $A$, then $H_1\cup\dots\cup H_m\in\mathcal{U}$, and
$H_k\in\mathcal{U}$ for some $k$ by {prf:ref}`prop-ultrafilter-properties`, which is
impossible. So this cover of $A$ by sets of $\mathcal{S}$ has no finite subcover.
:::

:::{prf:proposition} Compact sets and bases
:label: prop-compact-bases

Let $X$ be a topological space and $\mathcal{B}$ a base of its topology.

1. A set $A\subseteq X$ is compact if and only if every cover of $A$ by sets of
   $\mathcal{B}$ has a finite subcover.
1. Every compact open subset of $X$ is the union of a finite subset of $\mathcal{B}$. If
   every set of $\mathcal{B}$ is compact, the compact open subsets of $X$ are exactly the unions
   of the finite subsets of $\mathcal{B}$.

:::

:::{prf:proof}
(1) Suppose that the condition holds and let $(U_i)_{i\in I}$ be an open cover of $A$. The sets
of $\mathcal{B}$ that are contained in some $U_i$ cover $A$
({prf:ref}`prop-topological-basis`). Finitely many of them cover $A$, and so do the
$U_i$ that contain them, one for each. The converse is clear.

(2) A compact open set $U$ is covered by the sets of $\mathcal{B}$ contained in $U$, hence by
finitely many of them, and their union is $U$. Conversely, a union of finitely many compact
open sets is compact ({prf:ref}`prop-compact-sets`) and open.
:::

:::{prf:proposition} Minimal closed sets
:label: prop-minimal-closed-sets

Let $X$ be a compact space and $S\subseteq X$ a nonempty closed set.

1. There is a nonempty closed set $M\subseteq S$ such that every nonempty closed subset of
   $M$ is equal to $M$.
1. If $X$ is a $T_0$ space, there is a point $x\in S$ such that $\{x\}$ is closed.

:::

:::{prf:proof}
(1) A nonempty chain of nonempty closed subsets of $S$ has the finite intersection property, so
its intersection is nonempty by {prf:ref}`thm-compact-criteria`, and it is closed. So the set
of the nonempty closed subsets of $S$ has a minimal element $M$ by Zorn's lemma
({prf:ref}`thm-zorn-lemma`).

(2) Let $M$ be as in (1) and $x,y\in M$. Then $\overline{\{x\}}$ is a nonempty closed subset of
$M$, so $\overline{\{x\}}=M$, and likewise $\overline{\{y\}}=M$. Hence $x=y$, because $X$ is a
$T_0$ space ({prf:ref}`prop-t0-criteria`). So $M=\{x\}$ for a point $x\in S$.
:::

% history

Compactness was abstracted from a property of closed intervals. In a paper of 1895 Borel showed
that finitely many intervals of a countable family suffice to cover a closed interval whose
points are interior to some of them {cite:p}`Borel1895`, and Lebesgue removed the restriction to
countable families (p. 132 of {cite}`Engelking1989`). Fréchet introduced the word compact in
1906, for sets in which every infinite subset has a limit point {cite:p}`Frechet1906`; this is
close to the countable compactness of [](#sec-countably-compact-spaces). Riesz observed in 1908
that a family of bounded closed subsets of a Euclidean space has a common point as soon as its
finite subfamilies have one {cite:p}`Riesz1909`.

The spaces of this section were defined twice. In 1921 Vietoris introduced them among the
regular spaces, under the name *lückenlos* (without gaps), by a condition on cluster points of
generalised sequences, and showed that it is equivalent to the finite intersection property for
closed sets ({cite}`Vietoris1921`; Section 2 of {cite}`Reitberger1997`). Independently,
Alexandroff and Urysohn defined the bicompact spaces in 1923, as those in which every infinite
set $M$ has a point all of whose neighbourhoods contain as many points of $M$ as $M$ has
{cite:p}`AlexandroffUrysohn1923`. In their memoir, written in 1923 and published in 1929, they
showed that this means that every open cover has a finite subcover, and that every decreasing
well-ordered family of nonempty closed sets has a common point {cite:p}`AlexandroffUrysohn1929`.
Kuratowski and Sierpiński had proved a similar equivalence in 1921 for the spaces that Fréchet
defined by convergent sequences {cite:p}`KuratowskiSierpinski1921`.

The characterisation by ultrafilters is due to Cartan, in the second of the two notes of 1937
that introduced filters {cite:p}`Cartan1937Ultrafilters`. Alexander's theorem goes back to a
lemma on families of sets with the finite intersection property, which Alexander proved in 1939
{cite:p}`Alexander1939`.

The text follows Chapter 5 of Kelley's book {cite:p}`Kelley1975`, where compact spaces need not
be Hausdorff, and Bourbaki, where cluster points of filters define compactness (Chapter I, §9 of
{cite}`Bourbaki1989`). Bourbaki and Engelking call the spaces defined here quasi-compact, and
call them compact if they are also Hausdorff spaces (Chapter I, §9, no. 1 of
{cite}`Bourbaki1989`; Section 3.1 of {cite}`Engelking1989`). The older name bicompact stood for
compact in the present sense, usually for Hausdorff spaces.

% formalisation-note

The statements are formalised in Mathlib, in the files
`Topology/Compactness/Compact.lean`, by Johannes Hölzl, Mario Carneiro, and Yury
Kudryashov, `Topology/Compactness/Bases.lean`, by Andrew Yang and Dagur Asgeirsson,
`Topology/Compactness/NhdsKer.lean`, by Yury Kudryashov, and
`Topology/Separation/Basic.lean`, by Johannes Hölzl and Mario Carneiro.
