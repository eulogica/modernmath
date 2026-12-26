(sec-matroid-closure)=
# Closure and flats of a matroid

The closure of a subset of a matroid generalises the subspace that is spanned by a set of vectors. It consists of the set itself and of
all elements that depend on it. This page contains the main properties of the closure operator, the description of independent sets and
bases by closures, and the closed sets of a matroid, which are called flats. The conventions are those of the page about
[matroids](#sec-matroids).

This page contains the following statements.

* {prf:ref}`def-matroid-closure`: the closure of a set.
* {prf:ref}`prop-matroid-closure-basis`: the closure of a set and the closure of its bases.
* {prf:ref}`thm-matroid-closure-properties`: the four main properties of the closure operator.
* {prf:ref}`prop-matroid-independent-closure`: independent sets in terms of closures.
* {prf:ref}`def-matroid-flat`: flats.
* {prf:ref}`prop-matroid-flats`: intersections of flats, and the closure as the smallest flat.
* {prf:ref}`def-matroid-spanning-set`: spanning sets.
* {prf:ref}`prop-matroid-spanning-sets`: spanning sets, bases, and coindependent sets.
* {prf:ref}`prop-matroid-closure-intersection`: closures of intersections.
* {prf:ref}`prop-matroid-closure-minors`: closures in deletions and contractions.
* {prf:ref}`ex-closure-vectors-graphs`: closures in matroids of vectors and in cycle matroids.

:::{prf:definition} Closure
:label: def-matroid-closure

Let $M$ be a matroid on $E$ and let $X\subseteq E$. The *closure* $\operatorname{cl}(X)$ of $X$ is the set that consists of the
elements of $X$ and of all elements $e\in E$ for which there is an independent set $I\subseteq X$ such that $I\cup\{e\}$ is dependent.
:::

If there are several matroids, we write $\operatorname{cl}_M(X)$. The next proposition shows that one basis of $X$ is enough to find the
closure of $X$.

:::{prf:proposition} Closure and bases
:label: prop-matroid-closure-basis

Let $M$ be a matroid on $E$, let $X\subseteq E$, and let $I$ be an independent set.

1. If $I$ is a basis of $X$, then $\operatorname{cl}(X)$ consists of the elements of $I$ and of all $e\in E$ such that $I\cup\{e\}$ is
   dependent. Moreover, $\operatorname{cl}(X)=\operatorname{cl}(I)$, and $I$ is a basis of $\operatorname{cl}(X)$.
1. The set $I$ is a basis of $X$ if and only if $I\subseteq X\subseteq\operatorname{cl}(I)$.
:::

:::{prf:proof}
(1) Let $e\in\operatorname{cl}(X)\setminus I$. We show that $I\cup\{e\}$ is dependent. This is clear if $e\in X$, because $I$ is a basis
of $X$. If $e\notin X$, there is an independent set $I'\subseteq X$ such that $I'\cup\{e\}$ is dependent. By
{prf:ref}`prop-matroid-basis-of-set` (1) the set $I'$ is contained in a basis $J$ of $X\cup\{e\}$. Then $e\notin J$, so
$J\subseteq X$. Suppose that $I\cup\{e\}$ is independent. Since $I$ is a basis of $X$, the set $I\cup\{e\}$ is a basis of $X\cup\{e\}$. So
$I\cup\{e\}$ and $J$ are bases of the matroid $M|(X\cup\{e\})$ by {prf:ref}`thm-matroid-restriction`. The set $(I\cup\{e\})\cap X=I$ is
a basis of $X$, and $J\setminus X=\emptyset$ is a proper subset of $(I\cup\{e\})\setminus X=\{e\}$. This contradicts
{prf:ref}`prop-matroid-basis-of-set` (3).

Conversely, if $I\cup\{e\}$ is dependent, then $e\in\operatorname{cl}(X)$ because $I\subseteq X$. This proves the first part. The set $I$
is also a basis of $I$, so the first part describes $\operatorname{cl}(I)$ in the same way as $\operatorname{cl}(X)$. Finally,
$I\subseteq\operatorname{cl}(X)$, and $I\cup\{e\}$ is dependent for all $e\in\operatorname{cl}(X)\setminus I$, so $I$ is a basis of
$\operatorname{cl}(X)$.

(2) If $I$ is a basis of $X$, then $X\subseteq\operatorname{cl}(X)=\operatorname{cl}(I)$. Conversely, let
$I\subseteq X\subseteq\operatorname{cl}(I)$. By (1), applied to the basis $I$ of $I$, the set $I\cup\{e\}$ is dependent for all
$e\in X\setminus I$. So $I$ is a basis of $X$.
:::

:::{prf:theorem} Properties of the closure
:label: thm-matroid-closure-properties

Let $M$ be a matroid on $E$, let $X\subseteq Y\subseteq E$, and let $e,f\in E$.

1. We have $X\subseteq\operatorname{cl}(X)$.
1. We have $\operatorname{cl}(X)\subseteq\operatorname{cl}(Y)$.
1. We have $\operatorname{cl}(\operatorname{cl}(X))=\operatorname{cl}(X)$.
1. If $f\in\operatorname{cl}(X\cup\{e\})$ and $f\notin\operatorname{cl}(X)$, then $e\in\operatorname{cl}(X\cup\{f\})$ and
   $e\notin\operatorname{cl}(X)$.
:::

:::{prf:proof}
Parts (1) and (2) follow from the definition. For (3), let $I$ be a basis of $X$. By {prf:ref}`prop-matroid-closure-basis` it is
also a basis of $\operatorname{cl}(X)$, so $\operatorname{cl}(\operatorname{cl}(X))=\operatorname{cl}(I)=\operatorname{cl}(X)$.

(4) If $e\in\operatorname{cl}(X)$, then $X\cup\{e\}\subseteq\operatorname{cl}(X)$, and
$f\in\operatorname{cl}(\operatorname{cl}(X))=\operatorname{cl}(X)$ by (2) and (3). So $e\notin\operatorname{cl}(X)$. Suppose that
$e\notin\operatorname{cl}(X\cup\{f\})$. Then $e\neq f$ by (1). Let $I$ be a basis of $X$. Since $f\notin\operatorname{cl}(X)$, we have
$f\notin I$, and $I\cup\{f\}$ is independent. Since $e\notin\operatorname{cl}(X\cup\{f\})$, also $I\cup\{f\}\cup\{e\}$ is independent. So
$I\cup\{e\}$ is independent, and it is a basis of $X\cup\{e\}$ because $I$ is a basis of $X$. The set $(I\cup\{e\})\cup\{f\}$ is
independent and $f\notin I\cup\{e\}$. So $f\notin\operatorname{cl}(X\cup\{e\})$ by {prf:ref}`prop-matroid-closure-basis`, which is
a contradiction.
:::

:::{prf:proposition} Independent sets and closures
:label: prop-matroid-independent-closure

Let $M$ be a matroid on $E$. A set $I\subseteq E$ is independent if and only if $e\notin\operatorname{cl}(I\setminus\{e\})$ for all
$e\in I$. In particular, a matroid is determined by its ground set and its closure operator.
:::

:::{prf:proof}
Let $I$ be independent and $e\in I$. The set $I\setminus\{e\}$ is a basis of itself, and $(I\setminus\{e\})\cup\{e\}=I$ is independent. So
$e\notin\operatorname{cl}(I\setminus\{e\})$ by {prf:ref}`prop-matroid-closure-basis`. If $I$ is dependent, let $J$ be a basis of
$I$ and let $e\in I\setminus J$. Then $J$ is an independent subset of $I\setminus\{e\}$, and $J\cup\{e\}$ is dependent. So
$e\in\operatorname{cl}(I\setminus\{e\})$.
:::

:::{prf:definition} Flat
:label: def-matroid-flat

Let $M$ be a matroid on $E$. A set $F\subseteq E$ is a *flat* of $M$ if $\operatorname{cl}(F)=F$.
:::

:::{prf:proposition} Flats
:label: prop-matroid-flats

Let $M$ be a matroid on $E$.

1. The ground set $E$ is a flat, and the intersection of a nonempty family of flats is a flat.
1. Let $X\subseteq E$. The closure $\operatorname{cl}(X)$ is the smallest flat that contains $X$. It is the intersection of all flats
   that contain $X$.
:::

:::{prf:proof}
We use {prf:ref}`thm-matroid-closure-properties`. The first part of (1) is clear. Let $F$ be the intersection of the flats $F_k$ for
$k\in K$. Then $\operatorname{cl}(F)\subseteq\operatorname{cl}(F_k)=F_k$ for all $k\in K$, so $\operatorname{cl}(F)\subseteq F$. For (2),
the set $\operatorname{cl}(X)$ contains $X$, and it is a flat because $\operatorname{cl}(\operatorname{cl}(X))=\operatorname{cl}(X)$. If
$F$ is a flat with $X\subseteq F$, then $\operatorname{cl}(X)\subseteq\operatorname{cl}(F)=F$.
:::

:::{prf:definition} Spanning set
:label: def-matroid-spanning-set

Let $M$ be a matroid on $E$. A set $S\subseteq E$ is *spanning* if $\operatorname{cl}(S)=E$.
:::

:::{prf:proposition} Spanning sets and bases
:label: prop-matroid-spanning-sets

Let $M$ be a matroid on $E$.

1. A set $S\subseteq E$ is spanning if and only if it contains a base, and also if and only if $E\setminus S$ is coindependent.
1. For a set $B\subseteq E$ the following conditions are equivalent: $B$ is a base; $B$ is independent and spanning; $B$ is a minimal
   spanning set.
:::

:::{prf:proof}
(1) Let $I$ be a basis of $S$. If $S$ is spanning, then $I$ is a basis of $\operatorname{cl}(S)=E$ by
{prf:ref}`prop-matroid-closure-basis`, so it is a base of $M$. If $S$ contains a base $B$, then $B\cup\{e\}$ is dependent for all
$e\in E\setminus B$, so $\operatorname{cl}(S)=E$. The second equivalence is part of {prf:ref}`prop-matroid-dual`.

(2) A base is independent, and it is spanning by (1). If $B$ is independent and spanning, then it contains a base by (1), and it is equal
to this base because the bases are the maximal independent sets. So the first two conditions are equivalent. If $B$ is a base and
$S\subseteq B$ is spanning, then $S$ contains a base $B'\subseteq B$. By {prf:ref}`lem-matroid-base-differences` we have $B'=B$, so
$S=B$. Conversely, a minimal spanning set contains a base by (1), and this base is spanning, so they are equal.
:::

For linearly independent vectors, the span of an intersection of two subsets is the intersection of the spans. The same is true in
matroids.

:::{prf:proposition} Closure of an intersection
:label: prop-matroid-closure-intersection

Let $I$ be an independent set of a matroid, and let $(I_k)_{k\in K}$ be a nonempty family of subsets of $I$. Then

$$
\operatorname{cl}\Bigl(\bigcap_{k\in K}I_k\Bigr)=\bigcap_{k\in K}\operatorname{cl}(I_k).
$$
:::

:::{prf:proof}
Let $J=\bigcap_{k\in K}I_k$. The left-hand side is contained in the right-hand side by {prf:ref}`thm-matroid-closure-properties`. Let
$e$ be an element of $\operatorname{cl}(I_k)$ for all $k\in K$, and suppose that $e\notin\operatorname{cl}(J)$. Then $e\notin J$, so there
is a $k\in K$ with $e\notin I_k$. If $e\in I$, then $e\in\operatorname{cl}(I_k)\subseteq\operatorname{cl}(I\setminus\{e\})$, and $I$ is
dependent by {prf:ref}`prop-matroid-independent-closure`. This is a contradiction.

So $e\notin I$. Since $e\in\operatorname{cl}(I_k)\subseteq\operatorname{cl}(I)$, the set $I\cup\{e\}$ is dependent, and $I$ is a basis of
$I\cup\{e\}$. The set $J\cup\{e\}$ is independent because $e\notin\operatorname{cl}(J)$. By {prf:ref}`prop-matroid-basis-of-set` it
is contained in a basis $I'$ of $I\cup\{e\}$. Then $I'\setminus I=\{e\}$, so $I\setminus I'$ has exactly one element $f$ by
{prf:ref}`cor-matroid-augmentation`, and $I'=(I\setminus\{f\})\cup\{e\}$. Since $f\notin J$, there is a $k\in K$ with $f\notin I_k$.
Then $I_k\cup\{e\}\subseteq I'$ is independent. By {prf:ref}`prop-matroid-closure-basis` and $e\notin I_k$ it follows that
$e\notin\operatorname{cl}(I_k)$, which is a contradiction.
:::

:::{prf:proposition} Closure in minors
:label: prop-matroid-closure-minors

Let $M$ be a matroid on $E$, let $C\subseteq E$, and let $X\subseteq E\setminus C$.

1. We have $\operatorname{cl}_{M\setminus C}(X)=\operatorname{cl}_M(X)\setminus C$.
1. We have $\operatorname{cl}_{M/C}(X)=\operatorname{cl}_M(X\cup C)\setminus C$.
:::

:::{prf:proof}
(1) The independent sets of $M\setminus C$ are the independent sets of $M$ that are disjoint from $C$. So the equation follows from the
definition of the closure.

(2) Let $J$ be a basis of $C$ in $M$, and let $I$ be a basis of $X$ in $M/C$. By {prf:ref}`thm-matroid-contraction` the set $I\cup J$
is a basis of $X\cup C$ in $M$. Let $e\in E\setminus C$ with $e\notin I$. By {prf:ref}`prop-matroid-closure-basis`, $e$ is in
$\operatorname{cl}_{M/C}(X)$ if and only if $I\cup\{e\}$ is dependent in $M/C$, and $e$ is in $\operatorname{cl}_M(X\cup C)$ if and only
if $I\cup J\cup\{e\}$ is dependent in $M$. These conditions are equivalent by {prf:ref}`thm-matroid-contraction`. The elements of $I$
are in both sets.
:::

:::{prf:example} Vectors and graphs
:label: ex-closure-vectors-graphs

Let $M$ be the matroid of a family $(v_e)_{e\in E}$ of vectors ({prf:ref}`ex-vector-matroid`), let $X\subseteq E$, and let $I$ be a
basis of $X$. The vectors $v_x$ with $x\in I$ are a basis of the subspace $U$ that is spanned by all $v_x$ with $x\in X$. By
{prf:ref}`prop-matroid-closure-basis`, the closure of $X$ is the set of all $e\in E$ with $v_e\in U$. So the flats of $M$
correspond to the subspaces that are spanned by some of the vectors.

Let $M$ be the cycle matroid of a graph with the vertex set $V$ ({prf:ref}`ex-cycle-matroid`), and let $X$ be a set of edges. If $I$ is
a basis of $X$, then the components of the forest $(V,I)$ have the same vertex sets as those of the graph $(V,X)$ by
{prf:ref}`thm-spanning-trees`. By {prf:ref}`prop-bridge` an edge $e\notin I$ is contained in a cycle of $(V,I\cup\{e\})$ if and
only if its vertices are in the same component of $(V,I)$. So the closure of $X$ consists of all edges that join two vertices of the same
component of $(V,X)$.
:::

% history

The closure operator is one of the five notions by which Bruhn, Diestel, Kriesell, Pendavingh, and Wollan describe infinite matroids. They
prove that a map from the subsets of $E$ to the subsets of $E$ is the closure operator of a matroid if and only if it has the four
properties of {prf:ref}`thm-matroid-closure-properties` and the sets $I$ with $e\notin\operatorname{cl}(I\setminus\{e\})$ for all
$e\in I$ have the maximality property of {prf:ref}`def-matroid` (Theorem 4.2 of {cite}`BruhnEtAl2013`). The proof of
{prf:ref}`prop-matroid-closure-basis` is similar to their proof of the equation $\operatorname{cl}(X)=\operatorname{cl}(I)$.

For finite matroids the notions and most of the results of this page are in the second edition of Oxley's book on matroids. The closure of
a set $X$ is defined there by the rank function: it consists of all elements $e$ such that $X\cup\{e\}$ has the same rank as $X$ (Section
1.4 of {cite}`Oxley2011`). The four properties of {prf:ref}`thm-matroid-closure-properties` characterise the closure operators of matroids
on finite sets, and the fourth one is sometimes called the Mac Lane–Steinitz exchange property (Corollary 1.4.7 and Section 1.4 of
{cite}`Oxley2011`). Flats and spanning sets are defined in the same way as here (Section 1.4 of {cite}`Oxley2011`), and the book contains
the results on spanning sets (Propositions 1.4.10 and 2.1.6 of {cite}`Oxley2011`), on closures in minors (Proposition 3.1.11 and (3.1.15)
of {cite}`Oxley2011`), and, as exercises, on intersections of flats (Exercises 1 and 11 of Section 1.4 of {cite}`Oxley2011`).

% formalisation-note

The results of this page are formalised in Mathlib by Peter Nelson in the file `Closure.lean` of the folder
`Mathlib/Combinatorics/Matroid`, and the closures in minors in `Minor/Delete.lean` and `Minor/Contract.lean`. Flats
are defined there first. A set $F$ is a flat if every set $X$ is contained in $F$ that has a common basis with $F$, and the closure of a
set is the intersection of all flats that contain it. The closure is also defined for sets that are not contained in the ground set.
