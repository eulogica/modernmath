(sec-forcing-notions)=
# Forcing notions and generic filters

A forcing notion is a nonempty set with a preorder, whose elements, the conditions, stand for
pieces of information about an object to be constructed: $p\leq q$ means that $p$ contains at least
the information of $q$. The standard example is the set of finite partial functions from
$\mathbb{N}$ to $\{0,1\}$, ordered by extension, whose conditions are finite pieces of a function
$\mathbb{N}\to\{0,1\}$. A filter is a set of conditions that fit together, and it determines an
object; a dense set of conditions expresses a property that every condition can be strengthened to
ensure. A filter that meets every set of a given family of dense sets is generic for this family,
and the object that it determines has all the properties that these dense sets express.

The Rasiowa–Sikorski lemma ({prf:ref}`thm-rasiowa-sikorski`) gives a generic filter for every
countable family of dense sets. For example, it gives a function from $\mathbb{N}$ onto
$\{0,1\}$ that differs from all functions of a given sequence
({prf:ref}`cor-generic-function`). The restriction to countable families cannot be dropped:
if every condition has two incompatible strengthenings, no filter meets every dense set
({prf:ref}`prop-no-filter-all-dense`).

This page contains:

- [](#sec-conditions-compatibility): conditions and their compatibility, and the finite
  partial functions;
- [](#sec-dense-sets-generic-filters): dense sets, filters, and the
  Rasiowa–Sikorski lemma;
- [](#sec-forcing-dense-embeddings): dense embeddings, the maps along which the properties of
  forcing notions are compared.

Both conventions for the order are in use. Here the smaller conditions are the stronger ones, so
that the finite partial functions are ordered by $\supseteq$.

(sec-conditions-compatibility)=
## Conditions and compatibility

:::{prf:definition} Forcing notion, compatible conditions
:label: def-forcing-notion

A *preorder* on a set is a reflexive and transitive relation on it. A *forcing notion* is
a nonempty set $P$ with a preorder $\leq$. The elements of $P$ are called *conditions*. If
$q\leq p$, the condition $q$ is *stronger* than $p$, or a *strengthening* of $p$; in this
sense every condition is stronger than itself. A *common strengthening* of a set $A$ of
conditions is a condition $r$ with $r\leq p$ for every $p\in A$. Two conditions $p$ and $q$ are
*compatible* if they have a common strengthening, and *incompatible* otherwise.
:::

:::{prf:example} Orders, open sets, and Boolean algebras
:label: ex-forcing-notions

Orders, topological spaces, and Boolean algebras give forcing notions.

1. In a nonempty linearly ordered set any two conditions are compatible, since the smaller of
   the two is a common strengthening.
1. Let $X$ be a nonempty topological space. The nonempty open subsets of $X$, ordered by
   inclusion, form a forcing notion. Two conditions $U$ and $V$ are compatible if and only if
   $U\cap V\neq\emptyset$, and then $U\cap V$ is a common strengthening.
1. Let $B$ be a Boolean algebra with $0\neq1$. The set $B\setminus\{0\}$ with the order of $B$ is
   a forcing notion, and two conditions $a$ and $b$ are compatible if and only if
   $a\wedge b\neq0$.
:::

:::{prf:definition} Finite partial functions
:label: def-finite-partial-functions

Let $I$ and $J$ be sets. A *finite partial function* from $I$ to $J$ is a function $p$ whose
domain $\operatorname{dom}(p)$ is a finite subset of $I$ and whose range $\operatorname{ran}(p)$ is
a subset of $J$. The set $\operatorname{Fn}(I,J)$ of all finite partial functions from $I$ to $J$ is
a forcing notion with the order in which $q\leq p$ if and only if $q$ extends $p$, that is,
$\operatorname{dom}(p)\subseteq\operatorname{dom}(q)$ and $q(i)=p(i)$ for every
$i\in\operatorname{dom}(p)$. The empty function is the greatest element of
$\operatorname{Fn}(I,J)$.
:::

:::{prf:proposition} Compatible finite partial functions
:label: prop-compatible-partial-functions

Let $I$ and $J$ be sets, $n\geq1$, and $p_1,\dots,p_n\in\operatorname{Fn}(I,J)$. The following
conditions are equivalent.

1. The set $\{p_1,\dots,p_n\}$ has a common strengthening.
1. Any two of the conditions $p_1,\dots,p_n$ are compatible.
1. $p_k(i)=p_l(i)$ for all $k,l\in\{1,\dots,n\}$ and all
   $i\in\operatorname{dom}(p_k)\cap\operatorname{dom}(p_l)$.

If they hold, then $p_1\cup\dots\cup p_n$ is a common strengthening of $\{p_1,\dots,p_n\}$, and it
is extended by every other common strengthening.
:::

:::{prf:proof}
Clearly (1) implies (2). If $r$ extends $p_k$ and $p_l$, then $p_k(i)=r(i)=p_l(i)$ for every
$i\in\operatorname{dom}(p_k)\cap\operatorname{dom}(p_l)$, so (2) implies (3). If (3) holds, then
$p_1\cup\dots\cup p_n$ is a function. Its domain is finite, so it belongs to
$\operatorname{Fn}(I,J)$, and it extends every $p_k$. This proves (1). A function that extends every
$p_k$ extends their union.
:::

(sec-dense-sets-generic-filters)=
## Dense sets and generic filters

:::{prf:definition} Dense set, lower set
:label: def-dense-set-conditions

Let $P$ be a forcing notion. A set $D\subseteq P$ is *dense* if for every $p\in P$ there is
$d\in D$ with $d\leq p$. A set $D\subseteq P$ is a *lower set* if $q\in D$ whenever $p\in D$ and
$q\leq p$, and an *upper set* if $q\in D$ whenever $p\in D$ and $p\leq q$. For $A\subseteq P$,
the *downward closure* $\{q\in P:q\leq a\text{ for some }a\in A\}$ is the least lower set that
contains $A$, and the *upward closure* $\{q\in P:a\leq q\text{ for some }a\in A\}$ is the least
upper set that contains $A$. Dense lower sets are also called open dense sets.
:::

:::{prf:proposition} Dense lower sets
:label: prop-dense-sets-conditions

Let $P$ be a forcing notion.

1. The set $P$ is dense, and so is every subset of $P$ that contains a dense set. If $D$ is dense
   in $P$ and $E\subseteq D$ is dense in $D$ with the induced preorder, then $E$ is dense in $P$.
1. The downward closure of a dense set is a dense lower set.
1. The intersection of finitely many dense lower sets is a dense lower set.
1. The lower sets are the open sets of the lower set topology of $P$
   ({prf:ref}`def-preorder-topologies`). A set $D\subseteq P$ is dense if and only if it is
   dense for this topology, that is, meets every nonempty lower set.
:::

:::{prf:proof}
(1) The first assertion holds because $\leq$ is reflexive. If $p\in P$, there are $d\in D$ with
$d\leq p$ and $e\in E$ with $e\leq d$, so that $e\leq p$.

(2) The downward closure of a set contains the set, so this follows from (1).

(3) For the empty family the intersection is $P$. Let $D$ and $E$ be dense lower sets and $p\in P$.
There are $d\in D$ with $d\leq p$ and $e\in E$ with $e\leq d$. As $D$ is a lower set, $e\in D\cap E$,
and $e\leq p$. So $D\cap E$ is dense, and it is a lower set. The general case follows by induction.

(4) The first assertion is the definition of the topology. If $D$ is dense and $U$ is a lower set
with an element $p$, there is $d\in D$ with $d\leq p$, and $d\in D\cap U$. Conversely, let $D$ meet
every nonempty lower set, and let $p\in P$. The set $\{q\in P:q\leq p\}$ is a lower set that contains
$p$, so it contains an element of $D$.
:::

:::{prf:proposition} Dense sets of finite partial functions
:label: prop-dense-partial-functions

Let $I$ and $J$ be sets, with $J$ nonempty. The following sets are dense lower sets in
$\operatorname{Fn}(I,J)$.

1. $\{p:i\in\operatorname{dom}(p)\}$, for $i\in I$.
1. $\{p:j\in\operatorname{ran}(p)\}$, for $j\in J$, if $I$ is infinite.
1. $\{p:p(i)\neq h(i)\text{ for some }i\in\operatorname{dom}(p)\}$, for a function
   $h\colon I\to J$, if $I$ is infinite and $J$ has at least two elements.
:::

:::{prf:proof}
If a function has one of these properties, so does every function that extends it, so the three sets
are lower sets. Let $p\in\operatorname{Fn}(I,J)$. For (1), if $i\notin\operatorname{dom}(p)$, choose
$j\in J$; then $p\cup\{(i,j)\}$ extends $p$ and has $i$ in its domain. For (2) and (3) there is
$i\in I\setminus\operatorname{dom}(p)$, since $\operatorname{dom}(p)$ is finite. The function
$p\cup\{(i,j)\}$ has $j$ in its range, and $p\cup\{(i,j')\}$, where $j'\in J$ and $j'\neq h(i)$,
belongs to the set in (3).
:::

:::{prf:definition} Filter, generic filter
:label: def-generic-filter

A *filter* on a forcing notion $P$ is a nonempty upper set $G\subseteq P$ such that for all
$p,q\in G$ there is $r\in G$ with $r\leq p$ and $r\leq q$. Let $\mathcal{D}$ be a set of dense
subsets of $P$. A filter $G$ on $P$ is *$\mathcal{D}$-generic* if $G\cap D\neq\emptyset$ for
every $D\in\mathcal{D}$.
:::

:::{prf:proposition} Filters on a forcing notion
:label: prop-filters-conditions

Let $P$ be a forcing notion.

1. For every $p\in P$ the set $\{q\in P:p\leq q\}$ is a filter, and it is the least filter that
   contains $p$.
1. Every finite subset of a filter $G$ has a common strengthening that belongs to $G$. In
   particular, any two elements of $G$ are compatible.
1. If $(p_n)_{n\in\mathbb{N}}$ is a sequence in $P$ with $p_{n+1}\leq p_n$ for every $n$, then
   $\{q\in P:p_n\leq q\text{ for some }n\in\mathbb{N}\}$ is a filter that contains every $p_n$.
1. A filter meets a set $D\subseteq P$ if and only if it meets the downward closure of $D$. So,
   for a set $\mathcal{D}$ of dense subsets of $P$, a filter is $\mathcal{D}$-generic if and only if
   it is generic for the set of the downward closures of the elements of $\mathcal{D}$.
:::

:::{prf:proof}
(1) The set contains $p$, it is an upper set, and $p$ is a common strengthening of any two of its
elements. A filter that contains $p$ contains every $q\geq p$.

(2) A filter is nonempty, so the assertion holds for the empty subset. If $r\in G$ is a common
strengthening of $\{p_1,\dots,p_n\}\subseteq G$ and $p_{n+1}\in G$, there is $s\in G$ with $s\leq r$
and $s\leq p_{n+1}$, and $s$ is a common strengthening of $\{p_1,\dots,p_{n+1}\}$.

(3) The set contains every $p_n$, and it is an upper set. If $p_m\leq q$ and $p_n\leq q'$, let
$k=\max(m,n)$. Then $p_k\leq p_m\leq q$ and $p_k\leq p_n\leq q'$.

(4) If $q\in G$ and $q\leq d$ with $d\in D$, then $d\in G$, as $G$ is an upper set. The converse
holds because $D$ is contained in its downward closure. The downward closures are dense by
{prf:ref}`prop-dense-sets-conditions`(2).
:::

:::{prf:theorem} Rasiowa–Sikorski lemma
:label: thm-rasiowa-sikorski

Let $P$ be a forcing notion, $\mathcal{D}$ a countable set of dense subsets of $P$, and $p\in P$.
There is a $\mathcal{D}$-generic filter $G$ on $P$ with $p\in G$.
:::

:::{prf:proof}
If $\mathcal{D}$ is empty, take the filter of {prf:ref}`prop-filters-conditions`(1).
Otherwise there is a sequence $(D_n)_{n\in\mathbb{N}}$ with $\mathcal{D}=\{D_n:n\in\mathbb{N}\}$
({prf:ref}`prop-countable-sets`(1)). Put $p_0=p$ and choose recursively
$p_{n+1}\in D_n$ with $p_{n+1}\leq p_n$, which is possible because $D_n$ is dense. The filter
$\{q\in P:p_n\leq q\text{ for some }n\in\mathbb{N}\}$ of
{prf:ref}`prop-filters-conditions`(3) contains $p$, and it contains the element $p_{n+1}$ of
$D_n$ for every $n$.
:::

:::{prf:corollary} Generic functions
:label: cor-generic-function

Let $I$ be a countable infinite set, $J$ a countable set with at least two elements,
$p\in\operatorname{Fn}(I,J)$, and $\mathcal{H}$ a countable set of functions $I\to J$. There is a
surjective function $f\colon I\to J$ that extends $p$ and does not belong to $\mathcal{H}$. In
particular, the set of all functions $I\to J$ is uncountable.
:::

:::{prf:proof}
Let $\mathcal{D}$ be the set of the dense sets of {prf:ref}`prop-dense-partial-functions` for
all $i\in I$, all $j\in J$, and all $h\in\mathcal{H}$. It is countable by
{prf:ref}`prop-countable-sets`, so by {prf:ref}`thm-rasiowa-sikorski` there is a
$\mathcal{D}$-generic filter $G$ on $\operatorname{Fn}(I,J)$ with $p\in G$. Any two elements of $G$
are compatible ({prf:ref}`prop-filters-conditions`(2)), so they agree on the common part of
their domains ({prf:ref}`prop-compatible-partial-functions`). Hence the union $f$ of the
elements of $G$ is a function, and it extends $p$. As $G$ meets the sets in (1) and (2) of
{prf:ref}`prop-dense-partial-functions`, the domain of $f$ is $I$ and its range is $J$. For
$h\in\mathcal{H}$ there are $q\in G$ and $i\in\operatorname{dom}(q)$ with $f(i)=q(i)\neq h(i)$, so
$f\neq h$. If the set of all functions $I\to J$ were countable, it could be taken for
$\mathcal{H}$, and $f$ would not belong to it.
:::

:::{prf:proposition} No filter meets every dense set
:label: prop-no-filter-all-dense

Let $P$ be a forcing notion in which every condition has two incompatible strengthenings. For every
filter $G$ on $P$, the set $P\setminus G$ is a dense lower set. So no filter on $P$ meets every dense
subset of $P$. This applies to $\operatorname{Fn}(I,J)$ if $I$ is infinite and $J$ has at least two
elements.
:::

:::{prf:proof}
The complement of an upper set is a lower set. Let $p\in P$, and let $q$ and $r$ be incompatible
strengthenings of $p$. By {prf:ref}`prop-filters-conditions`(2) they do not both belong to
$G$, so $P\setminus G$ contains a strengthening of $p$. If $p\in\operatorname{Fn}(I,J)$,
$i\in I\setminus\operatorname{dom}(p)$, and $j$ and $j'$ are distinct elements of $J$, then
$p\cup\{(i,j)\}$ and $p\cup\{(i,j')\}$ are strengthenings of $p$, which are incompatible by
{prf:ref}`prop-compatible-partial-functions`.
:::

(sec-forcing-dense-embeddings)=
## Dense embeddings

:::{prf:definition} Dense embedding
:label: def-forcing-dense-embedding

Let $P$ and $Q$ be forcing notions. A map $i\colon P\to Q$ is *order-preserving* if $p\leq p'$
implies $i(p)\leq i(p')$, and it *reflects the order* if $i(p)\leq i(p')$ implies $p\leq p'$,
for all $p,p'\in P$. It *reflects compatibility* if $p$ and $p'$ are compatible in $P$ whenever
$i(p)$ and $i(p')$ are compatible in $Q$. It has *dense range* if the set $i(P)$ is dense in
$Q$. A *dense embedding* is an order-preserving map with dense range that reflects
compatibility.
:::

A dense embedding need not be injective. For example, the map of a linearly ordered set onto a set
with one element is a dense embedding.

:::{prf:proposition} Dense embeddings
:label: prop-forcing-dense-embeddings

Let $P$ and $Q$ be forcing notions and $i\colon P\to Q$ a map.

1. If $i$ is order-preserving, has dense range, and reflects the order, then $i$ is a dense
   embedding. In particular, isomorphisms of preordered sets and the inclusions of dense subsets of
   $Q$ with the induced preorder are dense embeddings.
1. Let $i$ be a dense embedding, and let $A$ be a finite nonempty subset of $P$. If $i(A)$ has a
   common strengthening in $Q$, then $A$ has a common strengthening in $P$.
1. Let $i$ be a dense embedding. For all $p\in P$ and $q\in Q$ with $q\leq i(p)$ there is
   $r\in P$ with $r\leq p$ and $i(r)\leq q$.
:::

:::{prf:proof}
(1) Let $q$ be a common strengthening of $i(p)$ and $i(p')$. As $i(P)$ is dense, there is $r\in P$
with $i(r)\leq q$. Then $i(r)\leq i(p)$ and $i(r)\leq i(p')$, so $r\leq p$ and $r\leq p'$.

(2) Let $A=\{p_1,\dots,p_n\}$, let $q$ be a common strengthening of $i(A)$, and choose $r_0\in P$ with
$i(r_0)\leq q$. We find $r_1,\dots,r_n\in P$ with $r_k\leq r_{k-1}$ and $r_k\leq p_k$ for
$k=1,\dots,n$; then $r_n$ is a common strengthening of $A$. Given $r_{k-1}\leq r_0$, we have
$i(r_{k-1})\leq i(r_0)\leq q\leq i(p_k)$. So $i(r_{k-1})$ and $i(p_k)$ are compatible, hence so are
$r_{k-1}$ and $p_k$, and we let $r_k$ be a common strengthening of them.

(3) There is $s\in P$ with $i(s)\leq q$. As $i(s)\leq i(p)$, the conditions $i(s)$ and $i(p)$ are
compatible, hence so are $s$ and $p$. A common strengthening $r$ of $s$ and $p$ satisfies $r\leq p$
and $i(r)\leq i(s)\leq q$.
:::

% history

Cohen introduced forcing in 1963 to prove that the continuum hypothesis does not follow from the
axioms of set theory ({cite}`Cohen1963`; Historical Notes to Chapter 14 of {cite}`Jech2003`). His
conditions are finite sets of statements about the sets to be constructed, and these sets are
obtained from a sequence of conditions that decides every statement (Definitions 5 and 8, pp. 1145
and 1147 of {cite}`Cohen1963`); such a complete sequence exists because the model is countable
(Lemma 4, p. 119 of {cite}`Cohen1966`). In Cohen's book of 1966 the conditions form a set with a
reflexive and transitive relation, and for one new subset of $\mathbb{N}$ the complete sequences
are characterised by the dense sets of conditions that belong to the model (pp. 126–128 of
{cite}`Cohen1966`). Solovay extended forcing to arbitrary partially ordered sets of conditions (p.
32 of {cite}`Kanamori2010`; p. 361 of {cite}`Shoenfield1971`). Solovay's paper of 1970 on the
measurability of all sets of reals, whose main results are of 1964, has the dense sets and the
generic filters. A footnote says that the original definition of a generic set used complete
sequences, and that the present one is due to Lévy (pp. 1 and 5 of {cite}`Solovay1970`). Martin
and Solovay replaced the model by an arbitrary collection of dense sets in the same year (Section
1.2, p. 148 of {cite}`MartinSolovay1970`). The lemma on countably many dense sets is older.
Rasiowa and Sikorski proved it in 1950 for Boolean algebras: if countably many suprema are given
in a Boolean algebra, every element other than the unit belongs to a prime ideal that preserves
all these suprema ((iv), p. 197 of {cite}`RasiowaSikorski1950`). They deduced this from a category
argument in the space of all prime ideals, and used it for a new proof of Gödel's completeness
theorem. The statement for dense subsets of an ordered set, proved with a sequence of stronger and
stronger conditions, is in the paper of Martin and Solovay for the dense sets in a countable model
(p. 147 of {cite}`MartinSolovay1970`), in Shoenfield's paper of 1971 for those that belong to a
countable set (Existence Theorem, p. 360 of {cite}`Shoenfield1971`), and in the books of Kunen and
Jech (Lemma II.2.6(c) of {cite}`Kunen1980`; Lemma 14.4 of {cite}`Jech2003`; Lemma III.3.14 of
{cite}`Kunen2011`). Martin's axiom asks for generic filters for all families of fewer than
$2^{\aleph_0}$ dense sets, in the forcing notions without uncountable sets of pairwise
incompatible conditions (Definition II.2.5 of {cite}`Kunen1980`); Solovay and Tennenbaum had
proved that the existence of a Suslin line cannot be proved in ZFC. Martin observed that their
construction depends only on general properties of the extensions, and suggested the axiom, as
Rowbottom did independently (pp. 144–145 of {cite}`MartinSolovay1970`).

The text follows Kunen's book of 2011 for the definitions (Definitions III.3.1, III.3.3, III.3.6,
III.3.8, III.3.10, and III.3.65 of {cite}`Kunen2011`). There a forcing notion is called a forcing
poset, and it has a greatest element, which dense embeddings preserve; neither condition is needed
here. The propositions on dense sets and filters are based on the same section (Example III.3.9,
Lemmas III.3.13, III.3.25, III.3.55, and III.3.66, and Definitions III.3.53 and III.3.54 of
{cite}`Kunen2011`). Jech defines filters and generic sets for partially ordered sets (Definition
14.1 of {cite}`Jech2003`). The examples of forcing notions, the example of a generic function, and
the argument of {prf:ref}`prop-no-filter-all-dense`, which shows that a generic filter over a
model of set theory does not belong to the model, are in Kunen's book of 1980, which defines dense
embeddings as is done here (Definitions II.2.1 and II.2.2, Chapter II, Section 2, Examples 1, 3,
4, and 5, Lemma VII.2.4, and Definition VII.7.7 of {cite}`Kunen1980`).

% formalisation-note

Preorders, lower sets, and cofinal sets, which are the dense sets of the opposite order, are
defined in Mathlib. Its filters on preordered sets are in `Mathlib/Order/PFilter.lean` (by Mathieu
Guay-Paquet), and the Rasiowa–Sikorski lemma is in `Mathlib/Order/Ideal.lean` (by David Wärn), for
the opposite order: the larger conditions are the stronger ones, and the lemma gives an ideal. The
description of filters used here is in `TauCeti/Order/PFilter.lean` (by the Tau Ceti
contributors). Tau Ceti has no name for forcing notions or dense embeddings; its files on forcing
state the properties of the preorder or the map that they need, and part (2) of
{prf:ref}`prop-forcing-dense-embeddings` follows from a lemma in the file `ChainCondition.lean` of
the folder `TauCeti/SetTheory/Forcing`. The finite partial functions, and
{prf:ref}`prop-no-filter-all-dense`, are not formalised in these libraries.
