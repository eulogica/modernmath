(sec-closed-distributive-forcing)=
# Closed and distributive forcing notions

A forcing notion is countably closed if every decreasing sequence of conditions has a common
strengthening, and countably distributive if the intersection of every sequence of dense lower
sets is dense. More generally, for a cardinal $\kappa$, the $<\kappa$-closed forcing notions are
those in which all decreasing sequences of length less than $\kappa$ have a common strengthening,
and the $<\kappa$-distributive ones are those in which the intersection of fewer than $\kappa$
dense lower sets is dense. In a $<\kappa$-distributive forcing notion one can strengthen a
condition so as to decide fewer than $\kappa$ questions at once. For this reason forcing with it
adds no new functions from smaller cardinals to the sets of the ground model.

Closed forcing notions are distributive ({prf:ref}`thm-closed-distributive`). The two properties
behave differently under a change of presentation: distributivity passes from a dense subset to
the whole forcing notion and back ({prf:ref}`thm-distributive-dense-embeddings`), and closedness
does not ({prf:ref}`ex-closed-presentation`). So a forcing notion with a $<\kappa$-closed dense
subset is $<\kappa$-distributive, even if it is not $<\kappa$-closed.

This page contains:

- [](#sec-closed-distributive-definitions): the definitions, the countable case, and the
  partial functions of small size;
- [](#sec-closed-implies-distributive): closed forcing notions are distributive, and forcing
  notions that are not countably distributive;
- [](#sec-distributive-dense-embeddings): distributivity under dense embeddings.

Forcing notions, dense sets, and lower sets are as in {prf:ref}`def-forcing-notion`
and {prf:ref}`def-dense-set-conditions`; the stronger conditions are the smaller ones.

(sec-closed-distributive-definitions)=
## Closed and distributive forcing notions

:::{prf:definition} Closed, distributive forcing notion
:label: def-closed-distributive-forcing

Let $P$ be a forcing notion and $\kappa$ a cardinal. For an ordinal $\delta$, a family
$(p_\xi)_{\xi<\delta}$ in $P$ is *decreasing* if $p_\xi\leq p_\eta$ for all $\eta\leq\xi<\delta$; it
has a *common strengthening* if the set $\{p_\xi:\xi<\delta\}$ has one.

1. $P$ is *$<\kappa$-closed* if for every ordinal $\delta<\kappa$ every decreasing family
   $(p_\xi)_{\xi<\delta}$ in $P$ has a common strengthening.
1. $P$ is *$<\kappa$-distributive* if for every set $I$ with $|I|<\kappa$ and every family
   $(D_i)_{i\in I}$ of dense lower sets in $P$ the intersection $\bigcap_{i\in I}D_i$ is dense in $P$; for
   $I=\emptyset$ this intersection is $P$.
1. $P$ is *countably closed* if every decreasing sequence $(p_n)_{n\in\mathbb{N}}$ in $P$ has a
   common strengthening.
1. $P$ is *countably distributive* if $\bigcap_{n\in\mathbb{N}}D_n$ is dense in $P$ for every
   sequence $(D_n)_{n\in\mathbb{N}}$ of dense lower sets in $P$.
:::

The terminology varies. A $<\kappa$-closed forcing notion is also called $\kappa$-closed; for other
authors a $\kappa$-closed forcing notion is one in which the decreasing families of length $\kappa$ have
a common strengthening too, and the same holds for distributivity.

The notions are of interest for uncountable $\kappa$. Every forcing notion is $<\aleph_0$-closed,
because the last term of a finite nonempty decreasing family is a common strengthening of it, and
$<\aleph_0$-distributive, by {prf:ref}`prop-dense-sets-conditions`(3).

:::{prf:proposition} Monotonicity and the countable case
:label: prop-closed-distributive-basic

Let $P$ be a forcing notion and let $\lambda\leq\kappa$ be cardinals.

1. If $P$ is $<\kappa$-closed, then it is $<\lambda$-closed. If $P$ is $<\kappa$-distributive, then it
   is $<\lambda$-distributive.
1. $P$ is $<\aleph_1$-closed if and only if it is countably closed, and $<\aleph_1$-distributive if and
   only if it is countably distributive.
:::

:::{prf:proof}
(1) This is clear from the definition.

(2) An ordinal $\delta$ is less than $\aleph_1$ if and only if it is countable. So a $<\aleph_1$-closed
forcing notion is countably closed, as one sees from $\delta=\omega$. Conversely, let $P$ be countably
closed, and let $(p_\xi)_{\xi<\delta}$ be a decreasing family with $\delta$ countable. If $\delta=0$,
every condition is a common strengthening, and if $\delta$ has a greatest element $\gamma$, then $p_\gamma$
is one. Otherwise the cofinality of
$\delta$ is $\aleph_0$ by {prf:ref}`prop-cofinality-orders`(2), so there is a sequence
$(\xi_n)_{n\in\mathbb{N}}$ in $\delta$ whose terms form a cofinal set, and we may replace $\xi_n$ by
$\max(\xi_0,\dots,\xi_n)$ and assume that $\xi_n\leq\xi_{n+1}$ for every $n$. The sequence
$(p_{\xi_n})_{n\in\mathbb{N}}$ is decreasing, so it has a common strengthening $q$. For $\xi<\delta$ there
is $n$ with $\xi\leq\xi_n$, and $q\leq p_{\xi_n}\leq p_\xi$. The assertion on distributivity holds
because the nonempty countable families of sets are, up to repetitions, the sequences of sets
({prf:ref}`prop-countable-sets`(1)), and the intersection of the empty family is $P$.
:::

:::{prf:example} Partial functions of small size
:label: ex-small-partial-functions-closed

Let $\kappa$ be a regular cardinal and let $I$ and $J$ be sets. Let $\operatorname{Fn}_\kappa(I,J)$ be the
set of all functions $p$ whose domain is a subset of $I$ of cardinality less than $\kappa$ and whose range
is contained in $J$, ordered by $q\leq p$ if and only if $q$ extends $p$. This forcing notion is
$<\kappa$-closed. Indeed, let $\delta<\kappa$ and let $(p_\xi)_{\xi<\delta}$ be decreasing. Any two of the
functions $p_\xi$ agree on the common part of their domains, because one of them extends the other. So their
union $p$ is a function. Its domain is a union of fewer than $\kappa$ sets of cardinality less than
$\kappa$, so it has cardinality less than $\kappa$ by
{prf:ref}`prop-regular-singular-cardinals`(2), and $p$ is a common strengthening. For
$\kappa=\aleph_0$ this is the forcing notion $\operatorname{Fn}(I,J)$ of the finite partial functions.
:::

(sec-closed-implies-distributive)=
## Closed forcing notions are distributive

:::{prf:theorem} Closed forcing notions are distributive
:label: thm-closed-distributive

Let $\kappa$ be a cardinal. Every $<\kappa$-closed forcing notion is $<\kappa$-distributive. In particular,
every countably closed forcing notion is countably distributive.
:::

:::{prf:proof}
Let $P$ be $<\kappa$-closed. A family of fewer than $\kappa$ dense lower sets can be indexed by its
cardinality, so let it be $(D_\xi)_{\xi<\delta}$ with an ordinal $\delta<\kappa$. Let $p\in P$. We choose
recursively a decreasing family $(p_\xi)_{\xi<\delta}$ with $p_\xi\leq p$ and $p_\xi\in D_\xi$. Suppose that
$p_\eta$ is chosen for every $\eta<\xi$. If $\xi=0$, let $q=p$. If $\xi>0$, let $q$ be a common
strengthening of the decreasing family $(p_\eta)_{\eta<\xi}$, which exists because $\xi<\kappa$; then
$q\leq p_0\leq p$. As $D_\xi$ is dense, there is $p_\xi\in D_\xi$ with $p_\xi\leq q$.

If $\delta=0$, the intersection of the family is $P$. If $\delta>0$, let $r$ be a common strengthening of
$(p_\xi)_{\xi<\delta}$. For every $\xi<\delta$ we have $r\leq p_\xi\in D_\xi$, so $r\in D_\xi$, because
$D_\xi$ is a lower set. Thus $r\leq p$ belongs to $\bigcap_{\xi<\delta}D_\xi$. The second assertion is the
case $\kappa=\aleph_1$, by {prf:ref}`prop-closed-distributive-basic`(2).
:::

:::{prf:example} Forcing notions that are not countably distributive
:label: ex-not-distributive

The following forcing notions are not countably distributive.

1. Let $P$ be the set $\mathbb{N}$ with the order in which $m$ is stronger than $n$ if $m\geq n$. The
   sets $D_n=\{m\in\mathbb{N}:m\geq n\}$ are dense lower sets in $P$, and
   $\bigcap_{n\in\mathbb{N}}D_n=\emptyset$. So $P$ is not countably distributive. Any two conditions are
   compatible, and $P$ is countable, so it satisfies all the chain conditions of
   {prf:ref}`def-forcing-chain-conditions`.
1. Let $I$ be infinite and $J$ nonempty, and let $i_0,i_1,\dots$ be distinct elements of $I$. The sets
   $\{p\in\operatorname{Fn}(I,J):i_n\in\operatorname{dom}(p)\}$ are dense lower sets
   ({prf:ref}`prop-dense-partial-functions`(1)), and no finite partial function belongs to all of
   them. So $\operatorname{Fn}(I,J)$ is not countably distributive.

By {prf:ref}`thm-closed-distributive` these forcing notions are not countably closed.
:::

(sec-distributive-dense-embeddings)=
## Changing the presentation

:::{prf:theorem} Distributivity and dense embeddings
:label: thm-distributive-dense-embeddings

Let $\kappa$ be a cardinal, $P$ and $Q$ forcing notions, and $f\colon P\to Q$ a map.

1. If $f$ is a dense embedding and $P$ is $<\kappa$-distributive, then $Q$ is $<\kappa$-distributive.
1. If $f$ is order-preserving, has dense range, and reflects the order, then $P$ is
   $<\kappa$-distributive if and only if $Q$ is $<\kappa$-distributive.
1. Let $S$ be a dense subset of $Q$, with the induced preorder. Then $S$ is $<\kappa$-distributive if and
   only if $Q$ is $<\kappa$-distributive.

The same holds for countable distributivity.
:::

:::{prf:proof}
(1) Let $(E_i)_{i\in I}$ be a family of dense lower sets in $Q$ with $|I|<\kappa$, and let
$D_i=f^{-1}(E_i)$. As $f$ is order-preserving, $D_i$ is a lower set. It is dense: if $p\in P$, there is
$e\in E_i$ with $e\leq f(p)$, and by {prf:ref}`prop-forcing-dense-embeddings`(3) there is $r\leq p$ with
$f(r)\leq e$, so that $f(r)\in E_i$. Let $q\in Q$, and choose $p\in P$ with $f(p)\leq q$. As $P$ is
$<\kappa$-distributive, there is $r\in\bigcap_{i\in I}D_i$ with $r\leq p$. Then $f(r)\leq f(p)\leq q$ and
$f(r)\in\bigcap_{i\in I}E_i$.

(2) By {prf:ref}`prop-forcing-dense-embeddings`(1) the map $f$ is a dense embedding, so one
implication is (1). Let $Q$ be $<\kappa$-distributive, let $(D_i)_{i\in I}$ be a family of dense
lower sets in $P$ with $|I|<\kappa$, and let $E_i$ be the downward closure of $f(D_i)$ in $Q$. It
is dense: if $q\in Q$, there are $p\in P$ with $f(p)\leq q$ and $d\in D_i$ with $d\leq p$, so that
$f(d)\in E_i$ and $f(d)\leq q$. Let $p\in P$. There is $e\in\bigcap_{i\in I}E_i$ with
$e\leq f(p)$, and there is $r\in P$ with $f(r)\leq e$. For every $i\in I$ there is $d\in D_i$ with
$e\leq f(d)$. So $f(r)\leq f(d)$, hence $r\leq d$, as $f$ reflects the order, and $r\in D_i$. In
the same way $f(r)\leq f(p)$ gives $r\leq p$.

(3) The inclusion of $S$ in $Q$ satisfies the hypotheses of (2). The assertion on countable distributivity
is the case $\kappa=\aleph_1$, by {prf:ref}`prop-closed-distributive-basic`(2).
:::

:::{prf:corollary} Closed dense subsets
:label: cor-closed-dense-subset

Let $\kappa$ be a cardinal and $P$ a forcing notion with a dense subset that is $<\kappa$-closed in the
induced preorder. Then $P$ is $<\kappa$-distributive.
:::

:::{prf:proof}
The dense subset is $<\kappa$-distributive by {prf:ref}`thm-closed-distributive`, and so is $P$ by
{prf:ref}`thm-distributive-dense-embeddings`(3).
:::

:::{prf:example} Dependence on the presentation
:label: ex-closed-presentation

The following examples show how the two properties depend on the presentation.

1. A forcing notion with a closed dense subset need not be closed. Let $P$ consist of distinct
   conditions $d_n$ and $x_n$, for $n\in\mathbb{N}$, where the strengthenings of $x_n$ are the conditions
   $x_m$ and $d_m$ with $m\geq n$, and $d_n$ has no strengthening other than itself. The set
   $S=\{d_n:n\in\mathbb{N}\}$ is dense in $P$. A decreasing family in $S$ is constant, so $S$ is
   $<\kappa$-closed for every cardinal $\kappa$, and $P$ is $<\kappa$-distributive for every $\kappa$ by
   {prf:ref}`cor-closed-dense-subset`. But $P$ is not countably closed, since the decreasing sequence
   $(x_n)_{n\in\mathbb{N}}$ has no common strengthening: neither $x_m$ nor $d_m$ is a strengthening of
   $x_{m+1}$.
1. In {prf:ref}`thm-distributive-dense-embeddings`(2) it is not enough that $f$ is a dense embedding.
   Let $P$ be the forcing notion of {prf:ref}`ex-not-distributive`(1), and let $Q$ have only one element.
   The map $P\to Q$ is a dense embedding, because any two conditions in $P$ are compatible. The forcing
   notion $Q$ is $<\kappa$-distributive for every $\kappa$, and $P$ is not countably distributive.
:::

% history

Jech credits to Solovay the observation that forcing with a $\lambda$-closed forcing notion, one
in which the decreasing families of length at most $\lambda$ have a common strengthening, produces
no new subsets of $\lambda$ (Historical Notes to Chapter 15 of {cite}`Jech2003`). Jech's book
proves more generally that forcing with a $\kappa$-distributive notion adds no new functions from
$\kappa$ to the ground model, and that closed notions are distributive (Theorem 15.6 and Lemma
15.8 of {cite}`Jech2003`); Kunen's book of 1980 has the result for closed notions (Theorem
VII.6.14 of {cite}`Kunen1980`). The forcing notion given by a normal Suslin tree is countably
distributive and satisfies the countable chain condition (Lemma 15.28 and Corollary 15.29 of
{cite}`Jech2003`).

The definitions of closed and distributive notions are those of Kunen and Jech, with the change of
terminology explained after {prf:ref}`def-closed-distributive-forcing` (Definition IV.7.13 of
{cite}`Kunen2011`; Definition VII.6.12 of {cite}`Kunen1980`; Definitions 15.5 and 15.7 of
{cite}`Jech2003`). Kunen shows that the partial functions of size less than a regular cardinal
form a closed forcing notion (Lemma VII.6.13 of {cite}`Kunen1980`; Lemma IV.7.14 of
{cite}`Kunen2011`). Jech notes that distributivity passes between a complete Boolean algebra and
its dense subsets (p. 228 of {cite}`Jech2003`).

% formalisation-note

The general results on this page are formalised in Tau Ceti by the Tau Ceti contributors, in the
file `Distributive.lean` of the folder `TauCeti/SetTheory/Forcing`, for the conditions in an
arbitrary preordered set; the decreasing families are there indexed by nonempty well-ordered
types. The file also contains the first part of {prf:ref}`ex-not-distributive`, and relates
distributivity to distributive laws in complete Boolean algebras.
{prf:ref}`ex-small-partial-functions-closed` and {prf:ref}`ex-closed-presentation` are not
formalised.
