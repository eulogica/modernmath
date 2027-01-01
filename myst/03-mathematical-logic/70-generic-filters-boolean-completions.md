(sec-generic-filters-boolean-completions)=
# Generic filters and Boolean completions

A filter $G$ on a forcing notion $P$ generates a filter on every Boolean completion $B$ of $P$: it
consists of the elements of $B$ that lie above the image of a condition in $G$. For example, let $B$
be the algebra of the regular open subsets of a topological space, and let $P$ be the set of the
nonempty open subsets. If $G$ consists of the open neighbourhoods of a point $x$, then the filter
that $G$ generates consists of the regular open sets that contain an open neighbourhood of $x$, that
is, of the regular open neighbourhoods of $x$.

An element $b$ of the completion can be regarded as a statement about $G$, which holds if $b$
belongs to the generated filter. The filter $G$ decides the statement if $b$ or $\neg b$ belongs to
the generated filter. This happens exactly if $G$ meets a certain dense set of conditions, so a
filter that meets enough dense sets decides every element of $B$, and then it generates an
ultrafilter. In the same way, enough genericity allows one to recover $G$ from the filter that it
generates. If $P$ is separative, no genericity is needed for this.

This page contains:

- [](#sec-generated-completion-filter): the generated filter, and how to recover $G$ from it;
- [](#sec-deciding-boolean-elements): the dense sets that decide elements of the completion, and
  generated ultrafilters;
- [](#sec-genericity-completion): genericity in $P$ and in the completion;
- [](#sec-filters-separative-forcing): the filters on a separative forcing notion as filters on its
  completion.

Forcing notions, dense sets, and filters on them are as in {prf:ref}`def-forcing-notion`,
{prf:ref}`def-dense-set-conditions`, and {prf:ref}`def-generic-filter`; the stronger conditions are
the smaller ones. Completion maps are as in {prf:ref}`def-boolean-completion-map`, and filters in a
Boolean algebra are as in {prf:ref}`def-lattice-filter`. The Boolean algebra need not be complete
unless this is said.

(sec-generated-completion-filter)=
## The generated filter

:::{prf:definition} Generated filter
:label: def-generated-completion-filter

Let $e\colon P\to B$ be a completion map, and let $G$ be a filter on $P$. The set
$$
\widehat{G}=\{b\in B:e(p)\leq b\text{ for some }p\in G\}
$$
is called the filter on $B$ *generated* by $G$.
:::

:::{prf:proposition} Properties of the generated filter
:label: prop-generated-completion-filter

Let $e\colon P\to B$ be a completion map, and let $G$ and $H$ be filters on $P$.

1. $\widehat{G}$ is a proper filter in $B$, and $e(p)\in\widehat{G}$ for every $p\in G$. A filter $U$
   in $B$ contains $\widehat{G}$ if and only if $e(p)\in U$ for every $p\in G$.
1. If $G\subseteq H$, then $\widehat{G}\subseteq\widehat{H}$.
1. For every $b\in\widehat{G}$ there is $p\in P$ with $e(p)\in\widehat{G}$ and $e(p)\leq b$.
:::

:::{prf:proof}
(1) The set $\widehat{G}$ is an upper set, and it contains $e(p)$ for every $p\in G$, so it is
nonempty. If $e(p)\leq a$ and $e(q)\leq b$ with $p,q\in G$, there is $r\in G$ with $r\leq p$ and
$r\leq q$, and $e(r)\leq a\wedge b$. As $e(p)\neq0$ for every $p$, $0\notin\widehat{G}$. A filter
$U$ in $B$ is an upper set, so it contains $\widehat{G}$ if it contains $e(p)$ for every $p\in G$.

(2) and (3) follow from the definition; in (3) one can take $p\in G$.
:::

:::{prf:proposition} Recovering the filter
:label: prop-recovering-generic-filter

Let $e\colon P\to B$ be a completion map, let $G$ be a filter on $P$, and let $p\in P$.

1. The set $E_p$ of the conditions that are strengthenings of $p$ or incompatible with $p$ is a dense
   lower set in $P$. If $G$ meets $E_p$, then $p\in G$ if and only if $e(p)\in\widehat{G}$.
1. If $P$ is separative, then $p\in G$ if and only if $e(p)\in\widehat{G}$.

So $G=\{p\in P:e(p)\in\widehat{G}\}$ if $P$ is separative, or if $G$ meets the set $E_p$ for every
$p\in P$.
:::

:::{prf:proof}
If $p\in G$, then $e(p)\in\widehat{G}$. Conversely, let $e(p)\in\widehat{G}$, and let $q\in G$ with
$e(q)\leq e(p)$.

(1) A strengthening of an element of $E_p$ belongs to $E_p$. A condition that is not in $E_p$ is
compatible with $p$, so it has a strengthening that is a strengthening of $p$. So $E_p$ is a dense
lower set. Let $r\in G\cap E_p$. By {prf:ref}`prop-filters-conditions`(2), $q$ and $r$ have a common
strengthening $s$. As $0\neq e(s)\leq e(q)\leq e(p)$, the conditions $s$ and $p$ are compatible by
{prf:ref}`prop-boolean-completion-map-order`(1), and so are $r$ and $p$. As $r\in E_p$, it follows
that $r\leq p$, and $p\in G$, because $G$ is an upper set.

(2) If $P$ is separative, then $q\leq p$ by {prf:ref}`prop-boolean-completion-map-order`(4), and
$p\in G$.
:::

:::{prf:example} A filter that is not recovered
:label: ex-filter-not-recovered

Let $P=\{p,q\}$ with $p\leq q$ and $q\not\leq p$. The set $G=\{q\}$ is a filter on $P$. Any two
conditions are compatible, so the Boolean completion of $P$ is $\{0,1\}$, with $e(p)=e(q)=1$
({prf:ref}`prop-trivial-forcing`). Hence $e(p)\in\widehat{G}$, but $p\notin G$. The filter $G$ does
not meet the dense set $E_p=\{p\}$.
:::

(sec-deciding-boolean-elements)=
## Deciding elements of the completion

:::{prf:definition} Deciding a Boolean element
:label: def-deciding-boolean-element

Let $e\colon P\to B$ be a completion map, and let $b\in B$. A condition $p\in P$ *decides* $b$ if
$e(p)\leq b$ or $e(p)\leq\neg b$.
:::

:::{prf:theorem} Generated ultrafilters
:label: thm-generated-ultrafilter

Let $e\colon P\to B$ be a completion map, and let $G$ be a filter on $P$.

1. For every $b\in B$ the set of the conditions that decide $b$ is a dense lower set in $P$.
1. For $b\in B$, $G$ contains a condition that decides $b$ if and only if $b\in\widehat{G}$ or
   $\neg b\in\widehat{G}$.
1. The filter $\widehat{G}$ is prime if and only if for every $b\in B$ there is a condition in $G$ that
   decides $b$.
:::

:::{prf:proof}
(1) If $p$ decides $b$, then every strengthening of $p$ decides $b$. If $e(p)\not\leq\neg b$, then
$e(p)\wedge b\neq0$ by {prf:ref}`prop-heyting-adjunction`(1), and $p$ has a strengthening $r$ with
$e(r)\leq b$ by {prf:ref}`prop-boolean-completion-map-order`(2).

(2) This is the definition of $\widehat{G}$.

(3) By (2) it is enough to show that a proper filter $U$ in $B$ is prime if and only if $b\in U$ or
$\neg b\in U$ for every $b\in B$, since $\widehat{G}$ is proper by
{prf:ref}`prop-generated-completion-filter`(1). If $U$ is prime, this follows from
$b\vee\neg b=1\in U$. Conversely, suppose that the condition holds, and let $a\vee b\in U$ and
$a\notin U$. Then $\neg a\in U$, so $\neg a\wedge(a\vee b)=\neg a\wedge b$ belongs to $U$, and so
does $b$.
:::

The prime filters in a Boolean algebra are also called its ultrafilters.

:::{prf:theorem} Reading an element along a family of conditions
:label: thm-reading-along-conditions

Let $e\colon P\to B$ be a completion map, let $b\in B$, and let $(r_j)_{j\in J}$ be a family in $P$.
Let $E$ be the set of the conditions $q$ such that $q\leq r_j$ for some $j\in J$, or
$e(q)\wedge b=0$.

1. If $e(r_j)\leq b$ for every $j\in J$ and the filter $G$ on $P$ meets $E$, then $b\in\widehat{G}$ if
   and only if $r_j\in G$ for some $j\in J$.
1. If $B$ is complete and $b\leq\bigvee_{j\in J}e(r_j)$, then $E$ is a dense lower set in $P$.
:::

:::{prf:proof}
(1) If $r_j\in G$, then $b\in\widehat{G}$, because $e(r_j)\leq b$. Conversely, let
$b\in\widehat{G}$, and let $q\in G\cap E$. Then $e(q)\wedge b$ belongs to $\widehat{G}$, so it is
not $0$ by {prf:ref}`prop-generated-completion-filter`(1). Hence $q\leq r_j$ for some $j\in J$, and
$r_j\in G$.

(2) Clearly $E$ is a lower set. Let $q\in P$ with $e(q)\wedge b\neq0$. By
{prf:ref}`prop-boolean-completion-map-order`(2), $q$ has a strengthening $q'$ with
$e(q')\leq b\leq\bigvee_{j\in J}e(r_j)$. By {prf:ref}`thm-boolean-completion-operations`(4), $q'$
has a strengthening $s$ with $e(s)\leq e(r_j)$ for some $j\in J$. Then $e(s)\wedge e(r_j)\neq0$, so
$s$ and $r_j$ have a common strengthening, which belongs to $E$ and is a strengthening of $q$.
:::

For example, let $A$ be an antichain in $P$ with $\bigvee_{p\in A}e(p)=b$, which exists by
{prf:ref}`prop-boolean-completion-refining`(1) if $B$ is complete. For a filter $G$ that meets the
dense set $E$ of $A$, the theorem says that $b\in\widehat{G}$ if and only if $G$ contains an element
of $A$. This element is unique, because any two elements of $G$ are compatible.

(sec-genericity-completion)=
## Genericity in the completion

:::{prf:theorem} Dense sets in the completion
:label: thm-genericity-completion

Let $e\colon P\to B$ be a completion map, and let $G$ be a filter on $P$. For a set $D\subseteq B$
let $D_P=\{p\in P:e(p)\leq d\text{ for some }d\in D\}$.

1. $\widehat{G}$ meets $D$ if and only if $G$ meets $D_P$.
1. If $D$ is a dense subset of the forcing notion $B\setminus\{0\}$, then $D_P$ is a dense lower set in
   $P$.
1. Let $\mathcal{D}$ be a set of dense subsets of $B\setminus\{0\}$. The set $\widehat{G}$ is a
   $\mathcal{D}$-generic filter on $B\setminus\{0\}$ if and only if $G$ is generic for the set
   $\{D_P:D\in\mathcal{D}\}$.
1. Let $D$ be a dense subset of $P$. Then $e(D)$ is a dense subset of $B\setminus\{0\}$. If $P$ is
   separative, or if $G$ meets the set $E_d$ of {prf:ref}`prop-recovering-generic-filter`(1) for every
   $d\in D$, then $G$ meets $D$ if and only if $\widehat{G}$ meets $e(D)$.
:::

:::{prf:proof}
(1) If $d\in D\cap\widehat{G}$, there is $p\in G$ with $e(p)\leq d$, and $p\in D_P$. Conversely, if
$p\in G$ and $e(p)\leq d$ with $d\in D$, then $d\in\widehat{G}$.

(2) Clearly $D_P$ is a lower set. Let $q\in P$. There is $d\in D$ with $0\neq d\leq e(q)$. As
$e(q)\wedge d\neq0$, the condition $q$ has a strengthening $r$ with $e(r)\leq d$ by
{prf:ref}`prop-boolean-completion-map-order`(2).

(3) By {prf:ref}`prop-generated-completion-filter`(1), $\widehat{G}$ is a filter in $B$ that does
not contain $0$. So it is a filter on the forcing notion $B\setminus\{0\}$, and the assertion
follows from (1) and (2).

(4) Let $b\in B$ with $b\neq0$. There is $p\in P$ with $e(p)\leq b$, and there is $d\in D$ with
$d\leq p$, so $0\neq e(d)\leq b$. If $d\in G\cap D$, then $e(d)\in\widehat{G}$. Conversely, if
$d\in D$ and $e(d)\in\widehat{G}$, then $d\in G$ by {prf:ref}`prop-recovering-generic-filter`.
:::

(sec-filters-separative-forcing)=
## Separative forcing notions

:::{prf:theorem} Filters on a separative forcing notion
:label: thm-filters-separative-forcing

Let $e\colon P\to B$ be a completion map, and let $P$ be separative.

1. For filters $G$ and $H$ on $P$, $\widehat{G}\subseteq\widehat{H}$ if and only if $G\subseteq H$. So
   the map $G\mapsto\widehat{G}$ is injective.
1. A filter $U$ in $B$ is equal to $\widehat{G}$ for a filter $G$ on $P$ if and only if for every
   $b\in U$ there is $p\in P$ with $e(p)\in U$ and $e(p)\leq b$. In this case $G=\{p\in P:e(p)\in U\}$.
:::

:::{prf:proof}
(1) If $\widehat{G}\subseteq\widehat{H}$ and $p\in G$, then $e(p)\in\widehat{H}$, and $p\in H$ by
{prf:ref}`prop-recovering-generic-filter`(2). The converse is
{prf:ref}`prop-generated-completion-filter`(2).

(2) The condition is necessary by {prf:ref}`prop-generated-completion-filter`(3), and if
$U=\widehat{G}$, then $G=\{p\in P:e(p)\in U\}$ by {prf:ref}`prop-recovering-generic-filter`(2).
Conversely, suppose that $U$ satisfies the condition, and let $G=\{p\in P:e(p)\in U\}$. It is an
upper set, and it is nonempty by the condition for $b=1$. Let $p,q\in G$. Then
$e(p)\wedge e(q)\in U$, and there is $r\in P$ with $e(r)\in U$ and $e(r)\leq e(p)\wedge e(q)$. As
$P$ is separative, $r\leq p$ and $r\leq q$ by {prf:ref}`prop-boolean-completion-map-order`(4). So
$G$ is a filter on $P$. By the condition, $U\subseteq\widehat{G}$, and $\widehat{G}\subseteq U$ by
{prf:ref}`prop-generated-completion-filter`(1).
:::

% history

In the theory of forcing the filter $G$ is generic over a transitive model $M$ of set theory, which
means that it meets every dense subset of $P$ that belongs to $M$. Jech remarks that then $G$ and
the filter that it generates on the Boolean completion of $P$, formed in $M$, are definable from
each other, that one of them is generic if and only if the other is, and that they produce the same
extension of $M$ (p. 206 of {cite}`Jech2003`). For an arbitrary dense embedding of
forcing notions in $M$, Kunen proves that the filter generated by a generic filter is generic, that
the inverse image of a generic filter is generic, and that the extensions are the same (Theorem VII.7.11 of {cite}`Kunen1980`; Lemma IV.4.7 of
{cite}`Kunen2011`). For a separative ordered set the correspondence between the generic filters and
the ultrafilters on the completion that are complete in the sense of $M$ is mentioned in
Grigorieff's paper of 1975 (§2.2, p. 453 of {cite}`Grigorieff1975`). For a filter $G$ that is not
assumed to be generic, the genericity of $\widehat{G}$ implies that of $G$ if $P$ is separative, but
not in general, as {prf:ref}`ex-filter-not-recovered` shows. On the completion the generic filters
are ultrafilters (Exercise 14.10 of {cite}`Jech2003`). The results on this page isolate the
combinatorial part of these facts, for a filter that meets only the dense sets that are needed.

Hamkins and Seabold consider ultrafilters on a separative forcing notion and on its Boolean
completion. They characterise those that generate an ultrafilter on the completion by a condition on
maximal antichains, and show that every incomplete Boolean algebra has an ultrafilter that does not
generate an ultrafilter on the completion (Theorems 40 and 41 of {cite}`HamkinsSeabold2012`).

% formalisation-note

Most of the propositions and theorems on this page are formalised in Tau Ceti by the Tau Ceti
contributors, in the file `Filter.lean` of the folder `TauCeti/SetTheory/Forcing/RegularCompletion`.
The conditions form there an arbitrary preordered set, and filters are the filters of preordered
sets in Mathlib (`Mathlib/Order/PFilter.lean`, by Mathieu Guay-Paquet). That file does not treat
genericity over a model of set theory, to which the History refers.
{prf:ref}`ex-filter-not-recovered` is not formalised.
