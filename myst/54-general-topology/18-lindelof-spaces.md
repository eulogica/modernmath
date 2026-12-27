(sec-lindelof-spaces)=
# Lindelöf spaces

A set in a topological space is Lindelöf if every cover of it by open sets has a
countable subcover, and a space is Lindelöf, or hereditarily Lindelöf, if the space, or
every subset of it, is Lindelöf ({prf:ref}`def-lindelof`). Lindelöf sets can be
described by closed sets and by filters closed under countable intersections
({prf:ref}`thm-lindelof-criteria`); they are closed under countable unions, closed
subsets, and continuous images ({prf:ref}`prop-lindelof-sets`
and {prf:ref}`prop-lindelof-spaces`). Lindelöf's theorem says that second countable spaces
are hereditarily Lindelöf ({prf:ref}`thm-second-countable-lindelof`), and in a
hereditarily Lindelöf space every family of open sets has a
countable subfamily with the same union ({prf:ref}`prop-hereditarily-lindelof`).

No separation axiom is assumed; elsewhere Lindelöf spaces are defined among the regular spaces.
A cover of a set $A\subseteq X$ is a family of sets whose union contains $A$, and a subcover is
a subfamily that is still a cover; covers by open subsets of $X$ are called open covers of $A$.
A filter $\mathcal{F}$ is *closed under countable intersections* if the intersection of every
countable family of sets of $\mathcal{F}$ belongs to $\mathcal{F}$. For a proper filter this is
stronger than the countable intersection property, by which every countable family of sets of
$\mathcal{F}$ has nonempty intersection. Countable sets are those of {prf:ref}`def-cardinality`.

:::{prf:definition} Lindelöf set, Lindelöf space, hereditarily Lindelöf space
:label: def-lindelof

Let $X$ be a topological space. A set $A\subseteq X$ is *Lindelöf* if every open
cover of $A$ has a countable subcover: for every family $(U_i)_{i\in I}$ of open subsets
of $X$ with $A\subseteq\bigcup_{i\in I}U_i$ there is a countable set $J\subseteq I$ with
$A\subseteq\bigcup_{i\in J}U_i$. The space $X$ is a *Lindelöf space* if the set $X$
is Lindelöf, and a *non-Lindelöf space*
otherwise. A set $A\subseteq X$ is *hereditarily Lindelöf* if every subset of $A$ is
Lindelöf, and $X$ is a *hereditarily Lindelöf space* if the set $X$ is hereditarily
Lindelöf.
:::

:::{prf:theorem} Criteria for Lindelöf sets
:label: thm-lindelof-criteria

Let $X$ be a topological space and $A\subseteq X$. The following are equivalent:

- (a) $A$ is Lindelöf;
- (b) for every family $(F_i)_{i\in I}$ of closed subsets of $X$ with
   $A\cap\bigcap_{i\in I}F_i=\emptyset$ there is a countable set $J\subseteq I$ with
   $A\cap\bigcap_{i\in J}F_i=\emptyset$;
- (c) every proper filter $\mathcal{F}$ on $X$ that contains $A$ and is closed under
  countable intersections (the
   intersection of every countable family of sets of
   $\mathcal{F}$ belongs to $\mathcal{F}$) has a cluster point in $A$.

In particular, $X$ is a Lindelöf space if and only if every family of closed subsets of
$X$ with empty intersection has a countable subfamily with empty intersection.
:::

:::{prf:proof}
(a) and (b) are equivalent by passing to complements: $F_i$ is closed if and only if
$U_i=X\setminus F_i$ is open ({prf:ref}`prop-open-closed-sets`), and
$A\cap\bigcap_{i\in J}F_i=\emptyset$ if and only if $A\subseteq\bigcup_{i\in J}U_i$.

(a) implies (c). Let $\mathcal{F}$ be a proper filter that contains $A$, is closed
under
countable intersections, and has no cluster point in $A$. By
{prf:ref}`prop-cluster-points`, every $x\in A$ has an open neighbourhood $U_x$
that is disjoint from some $M_x\in\mathcal{F}$. The sets $U_x$ cover $A$, so countably
many of them, $U_{x_0},U_{x_1},\dots$, cover $A$. The set
$M=A\cap\bigcap_nM_{x_n}$ belongs to $\mathcal{F}$, which is closed under countable intersections, and it is empty, since a point of $M$ lies in $A$, hence in some $U_{x_n}$,
which is disjoint from $M_{x_n}$. This contradicts the properness of $\mathcal{F}$.

(c) implies (a). Let $(U_i)_{i\in I}$ be an open cover of $A$ without countable
subcover. Let $\mathcal{F}$ be the set of the subsets of $X$ that contain
$A\setminus\bigcup_{i\in J}U_i$ for some countable $J\subseteq I$. It is a filter that
contains $A$ (take $J=\emptyset$), it is proper because no countable subfamily covers
$A$, and it is closed under countable intersections, because a countable union of
countable sets is countable ({prf:ref}`prop-countable-sets`) and
$\bigcap_n(A\setminus\bigcup_{i\in J_n}U_i)=A\setminus\bigcup_{i\in\bigcup_nJ_n}U_i$. Let
$x\in A$ be a cluster point of $\mathcal{F}$, and $i$ an index with $x\in U_i$. Then
$U_i$ is a neighbourhood of $x$ ({prf:ref}`prop-neighbourhoods`) disjoint from
$A\setminus U_i\in\mathcal{F}$, which contradicts {prf:ref}`prop-cluster-points`.

The last statement is (b) for $A=X$.
:::

:::{prf:proposition} Lindelöf sets
:label: prop-lindelof-sets

Let $X$ and $Y$ be topological spaces.

1. Every countable subset of $X$, in particular every finite one, is Lindelöf. The
   union of a countable family of Lindelöf sets is Lindelöf.
1. If $A\subseteq X$ is Lindelöf and $F\subseteq X$ is closed, then $A\cap F$ is
   Lindelöf; in particular a closed subset of a Lindelöf set is Lindelöf, and every closed
   subset of a Lindelöf space is Lindelöf.
1. If $A\subseteq X$ is Lindelöf and $f\colon X\to Y$ is continuous, or only
   continuous on $A$, then $f(A)$ is Lindelöf; if $X$ is a Lindelöf space and
   $f$ is continuous, then $f(X)$ is Lindelöf.
1. A set $A\subseteq X$ is Lindelöf if and only if the subspace $A$ is a Lindelöf
   space. If $f\colon X\to Y$ is inducing, a set $A\subseteq X$ is Lindelöf if and only if
   $f(A)$ is Lindelöf. If $f\colon X\to Y$ is a closed embedding and $B\subseteq Y$ is
   Lindelöf, then $f^{-1}(B)$ is Lindelöf.
1. If $X$ is discrete, a subset of $X$ is Lindelöf if and only if it is countable; in
   particular a discrete Lindelöf space is countable.

:::

:::{prf:proof}
(1) If $A$ is countable and $(U_i)_{i\in I}$ covers $A$, choose for every $a\in A$ an
index $i_a$ with $a\in U_{i_a}$; the indices $i_a$ form a countable subcover. If
$A_0,A_1,\dots$ are Lindelöf (a countable family can be indexed by a subset of
$\mathbb{N}$) and the $U_i$ cover their union, choose a countable $J_n\subseteq I$ with
$A_n\subseteq\bigcup_{i\in J_n}U_i$; the union of the $J_n$ is countable
({prf:ref}`prop-countable-sets`) and gives a subcover.

(2) If $(U_i)_{i\in I}$ is an open cover of $A\cap F$, adding the open set $X\setminus F$
({prf:ref}`prop-open-closed-sets`) gives an open cover of $A$, which has a
countable subcover; its sets other than $X\setminus F$ cover $A\cap F$. A closed set
$F\subseteq A$ is $A\cap F$, and a closed subset of a Lindelöf space $X$ is $X\cap F$.

(3) Let $(V_i)_{i\in I}$ be an open cover of $f(A)$. If $f$ is continuous on $A$, there
are open sets $U_i\subseteq X$ with $A\cap f^{-1}(V_i)=A\cap U_i$
({prf:ref}`prop-relative-continuity`); the $U_i$ cover $A$, so countably many,
with $i\in J$, cover $A$, and then the $V_i$ with $i\in J$ cover $f(A)$. A continuous map
is continuous on every set ({prf:ref}`prop-relative-continuity`), and $f(X)$ is the image of the Lindelöf set $X$.

(4) The open sets of the subspace $A$ are the sets $U\cap A$ with $U$ open in $X$
({prf:ref}`def-subspace`), so open covers of the set $A$ in $X$ correspond to open
covers of the space $A$, with the same countable subcovers. If $f$ is inducing, the open
sets of $X$ are the sets $f^{-1}(V)$ with $V$ open in $Y$
({prf:ref}`prop-embeddings`), and for open sets $V_i\subseteq Y$ and every
$J\subseteq I$, $A\subseteq\bigcup_{i\in J}f^{-1}(V_i)$ if and only if
$f(A)\subseteq\bigcup_{i\in J}V_i$. So writing an open cover of $A$ as
$(f^{-1}(V_i))_{i\in I}$ gives an open cover $(V_i)_{i\in I}$ of $f(A)$, and conversely,
with the same countable subcovers. If $f$ is a closed embedding, then
$f^{-1}(B)=f^{-1}(B\cap f(X))$, the set $B\cap f(X)$ is Lindelöf by (2), as $f(X)$ is
closed, and $f^{-1}(B)$ is Lindelöf by the second statement, since $f$ is inducing and
$f(f^{-1}(B))=B\cap f(X)$.

(5) Countable sets are Lindelöf by (1). If $X$ is discrete and $A\subseteq X$ is
Lindelöf, the singletons $\{a\}$, $a\in A$, are open
({prf:ref}`prop-discrete-indiscrete`) and cover $A$, and a countable subcover
must contain them all, so $A$ is countable.
:::

:::{prf:proposition} Lindelöf spaces
:label: prop-lindelof-spaces

Let $X$ and $Y$ be topological spaces.

1. Every countable space is a Lindelöf space.
1. If $f\colon X\to Y$ is a closed embedding and $Y$ is a Lindelöf space, then $X$ is a
   Lindelöf space; in particular closed subspaces of Lindelöf spaces are Lindelöf spaces.
1. If $X$ is a Lindelöf space and $f\colon X\to Y$ is continuous and surjective, then
   $Y$ is a Lindelöf space; in particular quotient spaces of Lindelöf spaces are Lindelöf
   spaces.
1. If $X$ is a Lindelöf space and $U_x$ is a neighbourhood of $x$ for every $x\in X$,
   there is a countable set $C\subseteq X$ with $X=\bigcup_{x\in C}U_x$.

:::

:::{prf:proof}
(1) is {prf:ref}`prop-lindelof-sets`(1) for $A=X$. (2) is
{prf:ref}`prop-lindelof-sets`(4) for $B=Y$. (3) By
{prf:ref}`prop-lindelof-sets`(3), $Y=f(X)$ is Lindelöf; the canonical map onto a
quotient space is continuous and surjective ({prf:ref}`prop-quotient-maps`). (4)
The interiors of the sets $U_x$ form an open cover of $X$, since $x\in
\operatorname{int}(U_x)$ ({prf:ref}`prop-interior`), and a countable subcover is
indexed by a countable set $C$.
:::

:::{prf:theorem} Lindelöf's theorem
:label: thm-second-countable-lindelof

Let $X$ be a second countable space. Every family $(U_i)_{i\in I}$ of open subsets of $X$
has a countable subfamily with the same union: there is a countable $J\subseteq I$ with
$\bigcup_{i\in J}U_i=\bigcup_{i\in I}U_i$.
Consequently every open cover of every subset of $X$ has a countable subcover, that is, $X$ is a hereditarily Lindelöf space;
and if $U_x$ is a neighbourhood of $x$ for every $x\in X$, there is a countable set
$C\subseteq X$ with $X=\bigcup_{x\in C}U_x$.
:::

:::{prf:proof}
Let $\mathcal{B}$ be a countable base, and $\mathcal{B}_0$ the set of the
$B\in\mathcal{B}$ contained in some $U_i$. For every $B\in\mathcal{B}_0$ choose such an
index $i_B$; the set $J$ of these indices is countable. If $x\in U_i$, there is
$B\in\mathcal{B}$ with $x\in B\subseteq U_i$ ({prf:ref}`prop-topological-basis`);
then $B\in\mathcal{B}_0$ and $x\in U_{i_B}$, so the $U_i$ with $i\in J$ have the same
union as all the $U_i$. If $(U_i)$ is an open cover of $A\subseteq X$, the same $J$ gives
a countable subcover. The last statement follows, as $X$ is a Lindelöf space
({prf:ref}`prop-lindelof-spaces`).
:::

:::{prf:proposition} Hereditarily Lindelöf spaces
:label: prop-hereditarily-lindelof

Let $X$ be a topological space.

1. The space $X$ is hereditarily Lindelöf if and only if every open subset of $X$ is
   Lindelöf. Every hereditarily Lindelöf space is a Lindelöf space.
1. If $X$ is hereditarily Lindelöf, every family $(U_i)_{i\in I}$ of open subsets of
   $X$ has a countable subfamily with the same union, and every family $(F_i)_{i\in I}$
   of closed subsets of $X$ has a countable subfamily with the same intersection.

:::

:::{prf:proof}
(1) Let every open set be Lindelöf, and let $(U_i)_{i\in I}$ be an open cover of a set
$A\subseteq X$. The union $U$ of the $U_i$ is open ({prf:ref}`prop-open-closed-sets`),
so it is Lindelöf, and the $U_i$ have a countable subfamily covering $U$, hence $A$. The
converse is clear, and a hereditarily Lindelöf space is Lindelöf because $X$ is a subset
of itself.

(2) The open set $U=\bigcup_{i\in I}U_i$ is Lindelöf, and the $U_i$ form an open cover of
it, so some countable subfamily covers $U$, that is, has union $U$. The statement on
closed sets follows by passing to complements, which are open
({prf:ref}`prop-open-closed-sets`).
:::

% history

In a note of 1903 Lindelöf showed that, if every point of a set in a Euclidean space is the
centre of a ball, then countably many of these balls suffice to cover the set. This generalised
a theorem of Borel, and it replaced the transfinite numbers in the proofs of several theorems on
sets of points {cite:p}`Lindelof1903`. A paper of 1905 derives from it, among others, the
theorem that an uncountable set of points has a perfect set of condensation points, outside
which it is countable {cite:p}`Lindelof1905`. In 1914 Hausdorff placed results of this kind
among the consequences of the second axiom of countability, and traced them to W. H. Young,
Bernstein, and Lindelöf (Chapter VIII, p. 272 of {cite}`Hausdorff1914`). They are the origin of
{prf:ref}`thm-second-countable-lindelof`.

The spaces in which every open cover has a countable subcover were defined by Alexandroff and
Urysohn in their memoir on compact spaces, of 1929 {cite:p}`AlexandroffUrysohn1929` (notes to
Section 3.8 of {cite}`Engelking1989`).

The text follows the first chapter of Kelley's book, where no separation axiom is assumed
(Chapter 1, p. 50 of {cite}`Kelley1975`). Engelking defines Lindelöf spaces among the regular
spaces (Section 3.8 of {cite}`Engelking1989`), so that the results given there are not used
here, but proves {prf:ref}`thm-second-countable-lindelof` for all second countable spaces
(Theorem 1.1.14 of {cite}`Engelking1989`). The description of Lindelöf sets by filters with the
countable intersection property ({prf:ref}`thm-lindelof-criteria`) and the notion of a Lindelöf
set in an arbitrary space are treated as in Mathlib. There, as here, the filter is closed under
countable intersections; Engelking asks only that countable intersections of its sets be
nonempty (Section 3.8 of {cite}`Engelking1989`).

% formalisation-note

The statements are formalised in Mathlib, in the file
`Topology/Compactness/Lindelof.lean`, by Josha Dekker, and, for second countable
spaces, in `Topology/Bases.lean`, by Johannes Hölzl and Mario Carneiro.
