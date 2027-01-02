(sec-chain-conditions)=
# Chain conditions for forcing notions

A forcing notion satisfies the countable chain condition if every set of pairwise incompatible
conditions is countable. This is a smallness condition on the forcing notion, although the set of all
conditions may be large: the finite partial functions from any set $I$ to $\{0,1\}$ satisfy it. Chain
conditions limit the effect of forcing on the cardinals.

Several stronger conditions are easier to verify, and behave better in constructions. They ask that
large sets of conditions contain large sets of pairwise compatible conditions, or that the forcing
notion is a countable union of sets of compatible conditions. {prf:ref}`thm-chain-condition-hierarchy`
puts them in order:
$$
\begin{aligned}
\text{countable}&\;\Rightarrow\;\sigma\text{-centred}\;\Rightarrow\;\sigma\text{-linked}\\
&\;\Rightarrow\;\text{Knaster property}\;\Rightarrow\;\text{countable chain condition}.
\end{aligned}
$$
The main example is {prf:ref}`thm-partial-functions-knaster`: by the $\Delta$-system lemma, the
finite partial functions with values in a countable set have the Knaster property.

This page contains:

- [](#sec-linked-centred-sets): antichains, linked sets, and centred sets;
- [](#sec-chain-condition-hierarchy): the chain conditions, the implications between them,
  and their forms for families of conditions;
- [](#sec-chain-condition-partial-functions): the finite partial functions;
- [](#sec-chain-condition-dense-embeddings): the chain conditions under dense embeddings.

Forcing notions, compatible conditions, and common strengthenings are as in
{prf:ref}`def-forcing-notion`; the stronger conditions are the smaller ones.

(sec-linked-centred-sets)=
## Antichains, linked sets, and centred sets

:::{prf:definition} Antichain, linked set, centred set
:label: def-linked-centred

Let $P$ be a forcing notion and $A\subseteq P$.

1. $A$ is an *antichain* if any two distinct elements of $A$ are incompatible.
1. $A$ is *linked* if any two elements of $A$ are compatible.
1. $A$ is *centred* if every finite nonempty subset of $A$ has a common strengthening in $P$.
:::

The common strengthenings of the subsets of $A$ need not belong to $A$. In the theory of ordered sets
the word antichain is also used for a set of pairwise incomparable elements. Incompatible conditions
are incomparable, but the converse fails: in $\operatorname{Fn}(\mathbb{N},\{0,1\})$ the functions
$\{(0,0)\}$ and $\{(1,0)\}$ are incomparable, and their union is a common strengthening.

:::{prf:proposition} Linked and centred sets
:label: prop-linked-centred

Let $P$ and $Q$ be forcing notions, $A\subseteq P$, and $f\colon P\to Q$ a map.

1. Every centred set is linked. Every subset of a linked set is linked, and every subset of a
   centred set is centred.
1. If $A$ has a common strengthening, then $A$ is centred. In particular, the empty set and the sets
   with one element are centred. Every filter on $P$ is centred.
1. $A$ is linked if and only if its upward closure is linked, and centred if and only if its upward
   closure is centred.
1. Let $f$ be order-preserving. If $A$ is linked, so is $f(A)$. If $A$ is centred, so is $f(A)$.
1. Let $B\subseteq Q$. If $f$ reflects compatibility and $B$ is linked, then $f^{-1}(B)$ is linked.
   If $f$ is a dense embedding and $B$ is centred, then $f^{-1}(B)$ is centred.
:::

:::{prf:proof}
(1) If $A$ is centred and $p,q\in A$, the set $\{p,q\}$ has a common strengthening. The other
assertions are clear.

(2) A common strengthening of $A$ is one of every subset of $A$. The empty set has every condition as a
common strengthening, and $p$ is a common strengthening of $\{p\}$. The assertion on filters is
{prf:ref}`prop-filters-conditions`(2).

(3) By (1) it is enough to consider the upward closure of a linked or centred set $A$. Let
$q_1,\dots,q_n$ be elements of the upward closure, and choose $p_k\in A$ with $p_k\leq q_k$. Every
common strengthening of $\{p_1,\dots,p_n\}$ is one of $\{q_1,\dots,q_n\}$. For linked sets take $n=2$.

(4) If $r$ is a common strengthening of $\{p_1,\dots,p_n\}$, then $f(r)$ is one of
$\{f(p_1),\dots,f(p_n)\}$.

(5) If $p,p'\in f^{-1}(B)$ and $B$ is linked, then $f(p)$ and $f(p')$ are compatible, and so are $p$ and
$p'$. If $f$ is a dense embedding, $B$ is centred, and $F$ is a finite nonempty subset of $f^{-1}(B)$,
then $f(F)$ has a common strengthening in $Q$, so $F$ has one in $P$ by
{prf:ref}`prop-forcing-dense-embeddings`(2).
:::

(sec-chain-condition-hierarchy)=
## The chain conditions

:::{prf:definition} Countable chain condition, Knaster property, $\sigma$-linked, $\sigma$-centred
:label: def-forcing-chain-conditions

Let $P$ be a forcing notion.

1. $P$ satisfies the *countable chain condition*, or is *ccc*, if every antichain in $P$ is
   countable.
1. $P$ has the *Knaster property*, or property (K), if every uncountable subset of $P$ has an
   uncountable linked subset.
1. $P$ is *$\sigma$-linked* if it is the union of a sequence $(A_n)_{n\in\mathbb{N}}$ of linked
   subsets.
1. $P$ is *$\sigma$-centred* if it is the union of a sequence $(A_n)_{n\in\mathbb{N}}$ of centred
   subsets.
:::

As the empty set is centred, it is the same to ask in (3) and (4) that $P$ is the union of a countable
family of linked or centred subsets.

:::{prf:theorem} Implications between the chain conditions
:label: thm-chain-condition-hierarchy

Let $P$ be a forcing notion.

1. If $P$ is countable, then $P$ is $\sigma$-centred.
1. If $P$ is $\sigma$-centred, then $P$ is $\sigma$-linked.
1. If $P$ is $\sigma$-linked, then $P$ has the Knaster property.
1. If $P$ has the Knaster property, then $P$ satisfies the countable chain condition.
:::

:::{prf:proof}
(1) $P$ is the union of the sets $\{p\}$, $p\in P$, which are centred by
{prf:ref}`prop-linked-centred`(2).

(2) Centred sets are linked.

(3) Let $P=\bigcup_{n\in\mathbb{N}}A_n$ with $A_n$ linked, and let $A\subseteq P$ be uncountable. As
$A=\bigcup_{n\in\mathbb{N}}(A\cap A_n)$, one of the sets $A\cap A_n$ is uncountable
({prf:ref}`prop-countable-sets`(4)), and it is linked.

(4) An uncountable antichain would have an uncountable linked subset. But distinct elements of an
antichain are incompatible, so a linked subset of an antichain has at most one element.
:::

:::{prf:proposition} Families of conditions
:label: prop-chain-condition-families

Let $P$ be a forcing notion and $(p_i)_{i\in I}$ a family of conditions, possibly with repetitions.

1. If $P$ satisfies the countable chain condition, and $p_i$ and $p_j$ are incompatible for all
   $i\neq j$, then $I$ is countable.
1. If $P$ has the Knaster property and $I$ is uncountable, there is an uncountable set
   $J\subseteq I$ such that $p_i$ and $p_j$ are compatible for all $i,j\in J$.
:::

:::{prf:proof}
(1) Every condition is compatible with itself, so $p_i\neq p_j$ for $i\neq j$. Hence $i\mapsto p_i$ is
a bijection of $I$ onto the antichain $\{p_i:i\in I\}$, which is countable.

(2) If there is $p\in P$ such that $J=\{i\in I:p_i=p\}$ is uncountable, this $J$ has the required
property. Otherwise $I$ is the union of the countable sets $\{i\in I:p_i=p\}$ for
$p\in A=\{p_i:i\in I\}$, so $A$ is uncountable by {prf:ref}`prop-countable-sets`(4). Let
$B\subseteq A$ be uncountable and linked, and choose for every $p\in B$ an index $i(p)$ with
$p_{i(p)}=p$. The map $p\mapsto i(p)$ is injective, so $J=\{i(p):p\in B\}$ is uncountable, and it has
the required property.
:::

(sec-chain-condition-partial-functions)=
## Finite partial functions

:::{prf:theorem} Chain conditions for finite partial functions
:label: thm-partial-functions-knaster

Let $I$ and $J$ be sets.

1. If $J$ is countable, the forcing notion $\operatorname{Fn}(I,J)$ of the finite partial functions
   from $I$ to $J$ has the Knaster property.
1. $\operatorname{Fn}(I,J)$ satisfies the countable chain condition if and only if $I$ is empty or $J$
   is countable.
:::

:::{prf:proof}
(1) Let $A\subseteq\operatorname{Fn}(I,J)$ be uncountable. The cardinal $\aleph_1$ is regular
({prf:ref}`thm-successor-cardinal-regular`), $|A|\geq\aleph_1$, and $|J|<\aleph_1$. So
{prf:ref}`thm-delta-system-agreement` applies to $\kappa=\aleph_1$, the family of finite sets
$(\operatorname{dom}(p))_{p\in A}$, the sets $Y_x=J$, and the functions $f_p=p$. It gives a set
$B\subseteq A$ with $|B|=\aleph_1$ such that $p(x)=q(x)$ for all $p,q\in B$ and all
$x\in\operatorname{dom}(p)\cap\operatorname{dom}(q)$. By
{prf:ref}`prop-compatible-partial-functions`, any two elements of $B$ are compatible.

(2) If $I$ is empty, the empty function is the only condition. If $J$ is countable, the assertion
follows from (1) and {prf:ref}`thm-chain-condition-hierarchy`(4). If $J$ is uncountable and $i\in I$,
the conditions $\{(i,j)\}$, for $j\in J$, form an uncountable antichain, by
{prf:ref}`prop-compatible-partial-functions`.
:::

:::{prf:example} Two implications that cannot be reversed
:label: ex-chain-conditions-strict

The converses of parts (1) and (3) of {prf:ref}`thm-chain-condition-hierarchy` fail.

1. In a linearly ordered set every finite nonempty subset has a least element, so the whole set is
   centred. Hence an uncountable linearly ordered set is a $\sigma$-centred forcing notion that is not
   countable.
1. Let $J$ be a countable set with two distinct elements $a$ and $b$, and let $I$ be a set with
   $|I|>2^{\aleph_0}$. The forcing notion $\operatorname{Fn}(I,J)$ has the Knaster property by
   {prf:ref}`thm-partial-functions-knaster`. It is not $\sigma$-linked. Indeed, suppose that it is the
   union of linked sets $A_n$, $n\in\mathbb{N}$, and choose a linear order on $I$
   ({prf:ref}`thm-well-ordering`). For $i\in I$ let $S_i$ be the set of all $n\in\mathbb{N}$ such that
   $\{(k,a),(i,b)\}\in A_n$ for some $k<i$. If $i<j$, there is $n$ with $\{(i,a),(j,b)\}\in A_n$, and
   $n\in S_j$. If $n$ were in $S_i$, there would be $k<i$ with $\{(k,a),(i,b)\}\in A_n$. But this
   condition and $\{(i,a),(j,b)\}$ take different values at $i$, so they are incompatible, although
   $A_n$ is linked. So $S_i\neq S_j$ for $i\neq j$, and $i\mapsto S_i$ is an injective map from $I$ to
   the set of subsets of $\mathbb{N}$, against $|I|>2^{\aleph_0}$.
:::

(sec-chain-condition-dense-embeddings)=
## Dense embeddings

:::{prf:theorem} Chain conditions and dense embeddings
:label: thm-chain-conditions-dense-embeddings

Let $P$ and $Q$ be forcing notions and $f\colon P\to Q$ a map.

1. Suppose that $f$ reflects compatibility. If $Q$ satisfies the countable chain condition, has the
   Knaster property, or is $\sigma$-linked, then $P$ has the same property.
1. Suppose that $f$ is order-preserving and has dense range. If $P$ satisfies the countable chain
   condition, has the Knaster property, is $\sigma$-linked, or is $\sigma$-centred, then $Q$ has the same
   property.
1. If $f$ is a dense embedding, then $P$ has any of these four properties if and only if $Q$ has it. In
   particular, this holds for the inclusion of a dense subset $P$ of $Q$.
:::

:::{prf:proof}
(1) Let $Q$ satisfy the countable chain condition and let $A$ be an antichain in $P$. For distinct
$p,p'\in A$ the conditions $f(p)$ and $f(p')$ are incompatible, so $A$ is countable by
{prf:ref}`prop-chain-condition-families`(1) for the family $(f(p))_{p\in A}$. Let $Q$ have the
Knaster property and let $A\subseteq P$ be uncountable. By
{prf:ref}`prop-chain-condition-families`(2) there is an uncountable set $B\subseteq A$ such that
$f(p)$ and $f(p')$ are compatible for all $p,p'\in B$. So $B$ is linked. If $Q$ is the union of linked
sets $B_n$, then $P$ is the union of the sets $f^{-1}(B_n)$, which are linked by
{prf:ref}`prop-linked-centred`(5).

(2) For every $q\in Q$ choose $g(q)\in P$ with $f(g(q))\leq q$. If $r$ is a common strengthening of
$g(q)$ and $g(q')$, then $f(r)\leq f(g(q))\leq q$ and $f(r)\leq f(g(q'))\leq q'$. So the map
$g\colon Q\to P$ reflects compatibility, and the first three assertions follow from (1) applied to $g$.
If $P$ is the union of centred sets $A_n$, let $B_n$ be the upward closure of $f(A_n)$, which is centred
by {prf:ref}`prop-linked-centred`(3) and (4). If $q\in Q$ and $g(q)\in A_n$, then $q\in B_n$, so
$Q$ is the union of the sets $B_n$.

(3) By (1) and (2) it remains to show that $P$ is $\sigma$-centred if $Q$ is. If $Q$ is the union of
centred sets $B_n$, then $P$ is the union of the sets $f^{-1}(B_n)$, which are centred by
{prf:ref}`prop-linked-centred`(5). The last assertion holds by
{prf:ref}`prop-forcing-dense-embeddings`(1).
:::

% history

Marczewski compared in 1947 two properties of a family of sets: that every subfamily of pairwise
disjoint sets is countable, and that every uncountable subfamily contains an uncountable subfamily
of sets any two of which intersect. The second implies the first, and Marczewski credits Knaster
with drawing attention to it in set theory and topology (p. 128 of {cite}`Marczewski1947`). The
paper also has the form for families with repetitions, and shows that the measurable sets of
positive measure have the second property ((ii) and (iii), pp. 128–129 of {cite}`Marczewski1947`).
For the nonempty open sets of a topological space, ordered by inclusion, these are the countable
chain condition of {prf:ref}`def-topological-chain-condition` and the Knaster property. The
relation between chain conditions and the preservation of cardinals in forcing is basically due to
Cohen (Historical Notes to Chapter 15 of {cite}`Jech2003`). His book of 1966 shows that the
forcing notion of the finite partial functions that gives many new subsets of $\mathbb{N}$ has
only countable sets of pairwise incompatible conditions, and derives from this that the cardinals
are preserved (Lemma 2, p. 131, and Theorem 2, p. 132 of {cite}`Cohen1966`). Solovay and
Tennenbaum use the countable chain condition for complete Boolean algebras. They prove that it is
preserved in transfinite iterations, and that a partially ordered set has the corresponding
property if and only if its Boolean completion satisfies the condition (Theorem 6.3, p. 228, and
Lemma 7.8, p. 237 of {cite}`SolovayTennenbaum1971`). Martin and Solovay state it in 1970 for
partially ordered sets, as the countable antichain condition; it is the hypothesis of the axiom
that they study, which is now called Martin's axiom (p. 149 of {cite}`MartinSolovay1970`). Kunen
and Tall state the countable chain condition, the Knaster property, and the property of being
$\sigma$-centred for partially ordered sets, beside the corresponding properties of topological
spaces (pp. 174 and 180 of {cite}`KunenTall1979`).

It is not decided by the axioms of set theory whether the countable chain condition implies the
Knaster property. Martin's axiom for $\aleph_1$ dense sets implies that it does (Theorem 16.21 of
{cite}`Jech2003`). On the other hand, the product of two forcing notions with the Knaster property
has it too (Lemma 15.14 of {cite}`Jech2003`), whereas a normal Suslin tree gives a forcing notion
with the countable chain condition whose square does not satisfy it (Exercise 15.28 of
{cite}`Jech2003`).

The definitions and the implications of {prf:ref}`thm-chain-condition-hierarchy` are in the books
of Kunen and Jech (Definitions III.3.3, III.3.23, III.3.56, and V.4.8, Lemmas III.3.24 and
III.3.25, and pp. 185 and 338 of {cite}`Kunen2011`; Definition 15.13 of {cite}`Jech2003`). Kunen
characterises the sets $I$ and $J$ for which $\operatorname{Fn}(I,J)$ satisfies the countable
chain condition (Lemma III.3.7 of {cite}`Kunen2011`); the argument with the $\Delta$-system lemma
is also in the book of 1980 (Lemma VII.5.4 of {cite}`Kunen1980`). Jech has the Knaster property
for all products of countable forcing notions, among them $\operatorname{Fn}(I,J)$ for countable
$J$ (Corollary 15.16 of {cite}`Jech2003`), and credits the theorem behind it, on products of
forcing notions with the Knaster property, to Engelking and Karłowicz (Theorem 15.15 and
Historical Notes to Chapter 15 of {cite}`Jech2003`).
{prf:ref}`thm-chain-conditions-dense-embeddings` is related to a lemma of Kunen on subsets of a
forcing notion (Lemma III.3.50 of {cite}`Kunen2011`).

% formalisation-note

The general results on this page are formalised in Tau Ceti by the Tau Ceti contributors, in the file
`ChainCondition.lean` of the folder `TauCeti/SetTheory/Forcing`, for the conditions
in an arbitrary preordered set. The statements on finite partial functions are not formalised there, but
the combinatorial part of the proof of {prf:ref}`thm-partial-functions-knaster` is, as
{prf:ref}`thm-delta-system-agreement`.
