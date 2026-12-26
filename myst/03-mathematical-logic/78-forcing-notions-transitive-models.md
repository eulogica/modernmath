(sec-forcing-notions-transitive-models)=
# Forcing notions in transitive models

In the method of forcing one starts with a transitive set $M$ that satisfies the axioms of set
theory, and with a forcing notion $P$ that is an element of $M$. Some properties of $P$ and of its
subsets mean the same in $M$ as outside $M$: a set $D\in M$ is dense in $P$ if and only if $M$
satisfies the formula that says so. Others do not. An antichain of $P$ that belongs to $M$ can be
countable, although $M$ contains no function that shows this; and $M$ need not contain all regular
cuts in $P$, so that the Boolean completion of $P$ in the sense of $M$ is in general smaller than
$\operatorname{RO}(P)$.

This page treats the first steps of this comparison. It first shows that the notions for forcing
notions and for sets of conditions that are used on Pages {prf:ref}`sec-forcing-notions` and
{prf:ref}`sec-boolean-completions` are given by $\Delta_0$-formulas, so they are absolute for
transitive sets. It then considers chain conditions in the sense of $M$, and it proves that the
regular cuts in $P$ that belong to $M$ form a Boolean algebra which is an element of $M$ and which
contains the suprema of all its subsets that belong to $M$.

This page contains:

- [](#sec-order-notions-absolute): forcing notions in a transitive set, and the absoluteness of the
  notions of order;
- [](#sec-chain-conditions-model): chain conditions in the sense of a transitive set;
- [](#sec-completion-in-model): the completion in the sense of a transitive model of ZF.

Transitive sets are regarded as structures for the language $L_\in$ of set theory, as in
{prf:ref}`def-language-set-theory`. ZF is the theory whose axioms are the axioms of ZFC that are
listed on Page {prf:ref}`sec-zfc-sets`, without the axiom of choice. A transitive set $M$ with
$M\models\mathrm{ZF}$ is called a *transitive model* of ZF. For example, $V_\kappa$ is a transitive
model of ZF for every inaccessible cardinal $\kappa$ ({prf:ref}`cor-inaccessible-zfc`). If $M$ is
countable and $P\in M$ is a forcing notion, then the set of the dense subsets of $P$ that belong to
$M$ is countable, and by {prf:ref}`thm-rasiowa-sikorski` every condition in $P$ belongs to a filter
that meets all of them.

(sec-order-notions-absolute)=
## Order notions are absolute

:::{prf:definition} Forcing notion in a transitive set
:label: def-forcing-notion-transitive-set

Let $M$ be a transitive set. A *forcing notion in $M$* is a forcing notion $P$ such that the set $P$
and the set
$$
R_P=\{(p,q)\in P\times P:p\leq q\}
$$
are elements of $M$.
:::

Since $M$ is transitive, all conditions in $P$ are elements of $M$. A subset of $P$ need not be an
element of $M$.

:::{prf:theorem} Absoluteness of the order notions
:label: thm-absolute-order-notions

For each of the following statements there is a $\Delta_0$-formula $\varphi$ such that for every
transitive set $M$ the statement holds if and only if $M$ satisfies $\varphi$ at the sets that occur
in the statement, together with $P$ and $R_P$ in (2)–(6). The formula depends neither on $M$ nor on
$P$. In (2)–(6), $P$ is a forcing notion in $M$.

1. For $C,R\in M$: $R\subseteq C\times C$, and $C$ is a forcing notion with the order in which
   $p\leq q$ if and only if $(p,q)\in R$.
1. For $D\in M$: $D$ is a dense subset of $P$, a lower set, an upper set, a filter, an antichain, or a
   predense set in $P$.
1. For $U\in M$: $U$ is a regular cut in $P$.
1. For $p,q\in P$: $p\leq q$, $p$ and $q$ are compatible, or $p\leq^*q$.
1. For $p\in P$ and a regular cut $U\in M$: $p\in\neg U$.
1. For $p\in P$ and a set $F\in M$ of regular cuts in $P$: $p$ belongs to the supremum of $F$ in
   $\operatorname{RO}(P)$, or $p$ belongs to the infimum of $F$ in $\operatorname{RO}(P)$.
:::

:::{prf:proof}
A $\Delta_0$-formula holds in $M$ at elements of $M$ if and only if it holds in every transitive set
that contains $M$ ({prf:ref}`prop-delta-zero-absolute`), and there its bounded quantifiers range
over all elements of the sets that bound them. So it is enough to express the statements with
quantifiers that are bounded by the given sets, by $P$ and $R_P$, or by elements of these sets.

By {prf:ref}`ex-delta-zero-formulas`(2) the relation $z=\{x,y\}$ is given by a $\Delta_0$-formula.
So $z=(x,y)$ is given by the $\Delta_0$-formula
$$
\exists u\in z\;\exists v\in z\;\bigl(u=\{x,x\}\wedge v=\{x,y\}\wedge\forall w\in z\;(w=u\vee w=v)\bigr),
$$
and $p\leq q$ by $\exists z\in R_P\;z=(p,q)$. Below, $p$, $q$, $r$, and $s$ are bounded by $P$, or
by $C$ in (1).

(1) The set $C$ has an element, every $z\in R$ is equal to $(p,q)$ for some $p\in C$ and $q\in C$,
and the relation $\exists z\in R\;z=(p,q)$ is reflexive and transitive on $C$.

(4) The conditions $p$ and $q$ are compatible if there is $r$ with $r\leq p$ and $r\leq q$, and
$p\leq^*q$ means that every $r$ with $r\leq p$ is compatible with $q$.

(2) All these sets satisfy $\forall p\in D\;p\in P$. In addition, $D$ is dense if for every $p$
there is $q\in D$ with $q\leq p$. It is a lower set if for every $p\in D$ and every $q$ with
$q\leq p$ also $q\in D$, and similarly for upper sets. It is a filter if it is an upper set, has an
element, and for all $p,q\in D$ there is $r\in D$ with $r\leq p$ and $r\leq q$. It is an antichain
if any two compatible elements $p,q\in D$ are equal, and predense if every $p$ is compatible with
some $q\in D$.

(3) A lower set $U$ is a regular cut if for every $p\notin U$ there is $q\leq p$ such that no
$r\leq q$ belongs to $U$.

(5) By definition $p\in\neg U$ if $q\notin U$ for every $q\leq p$.

(6) By {prf:ref}`thm-regular-cuts-boolean`, $p$ belongs to the supremum of $F$ if for every
$q\leq p$ there are $U\in F$ and $r\in U$ with $r\leq q$, and $p$ belongs to the infimum if $p\in U$
for every $U\in F$.
:::

(sec-chain-conditions-model)=
## Chain conditions in a transitive set

:::{prf:definition} Chain condition in a transitive set
:label: def-chain-condition-transitive-set

Let $M$ be a transitive set, $P$ a forcing notion in $M$, and $\kappa\in M$. The forcing notion $P$
satisfies the *$\kappa$-chain condition in $M$* if there are no antichain $A\in M$ in $P$ and
injective function $f\colon\kappa\to A$ with $f\in M$.
:::

Functions are sets of pairs here, so $f\in M$ is meaningful. If $M$ is a transitive model of ZFC and
$\kappa$ is an infinite cardinal in the sense of $M$, then this is the statement that all antichains
have cardinality less than $\kappa$, interpreted in $M$.

:::{prf:proposition} Chain conditions inside and outside
:label: prop-chain-condition-transitive-set

Let $M$ be a transitive set, $P$ a forcing notion in $M$, and $\kappa\in M$.

1. There is an $L_\in$-formula $\chi(x,y,z)$, which depends neither on $M$ nor on $P$ and $\kappa$,
   such that $P$ satisfies the $\kappa$-chain condition in $M$ if and only if
   $M\models\chi(P,R_P,\kappa)$.
1. If every antichain $A\in M$ in $P$ has cardinality $|A|<|\kappa|$, then $P$ satisfies the
   $\kappa$-chain condition in $M$.
1. If $P$ satisfies the countable chain condition and the set $\kappa$ is uncountable, not only in the
   sense of $M$, then $P$ satisfies the $\kappa$-chain condition in $M$.
1. Suppose that $\kappa\neq\emptyset$ and that $P$ is the set $\kappa$ with the order in which
   $p\leq q$ only if $p=q$. Then $P$ does not satisfy the $\kappa$-chain condition in $M$. If $M$ is
   countable, then $P$, like every forcing notion in $M$, satisfies the countable chain condition.
:::

:::{prf:proof}
(1) By the proof of {prf:ref}`thm-absolute-order-notions`, there are $\Delta_0$-formulas that say
that $A$ is an antichain in $P$ and that $v=(x,y)$. That $f$ is an injective function from $\kappa$
to $A$ can be written as follows: every $v\in f$ is equal to $(x,y)$ for some $x\in\kappa$ and
$y\in A$; for every $x\in\kappa$ there are $y\in A$ and $v\in f$ with $v=(x,y)$; and if $v,v'\in f$
are equal to $(x,y)$ and $(x',y')$ for $x,x'\in\kappa$ and $y,y'\in A$, then $x=x'$ if and only if
$y=y'$. This is again a $\Delta_0$-formula. Let $\chi$ say that there are no sets $A$ and $f$ for
which both formulas hold. The two unbounded quantifiers of $\chi$ range over $M$, and
$\Delta_0$-formulas are absolute for $M$ ({prf:ref}`prop-delta-zero-absolute`).

(2) An injective function $\kappa\to A$ gives $|\kappa|\leq|A|$.

(3) If $A$ is a countable set and $\kappa$ is uncountable, then $|A|<|\kappa|$.

(4) Any two distinct elements of $P$ are incompatible, so $A=\kappa=P$ is an antichain that belongs
to $M$. The identity map of $\kappa$ is the set $\{(x,x):x\in\kappa\}=R_P$, which belongs to $M$
because $P$ is a forcing notion in $M$. If $M$ is countable, then so are all subsets of $M$, and all
antichains in forcing notions in $M$ are subsets of $M$.
:::

For example, let $M$ be a countable transitive model of ZF, and let $\kappa$ be the first
uncountable cardinal in the sense of $M$. The set $\kappa$, with the order in which $p\leq q$ only
if $p=q$, is a forcing notion in $M$, because the set of the pairs $(x,x)$ with $x\in\kappa$ belongs
to $M$ by the axiom of separation in $M$. By (4) it satisfies the countable chain condition, but not
the $\kappa$-chain condition in $M$. So the notion is not absolute, in contrast to the notions in
{prf:ref}`thm-absolute-order-notions`. In the theory of forcing the condition in the sense of $M$ is
the relevant one.

(sec-completion-in-model)=
## The completion in the sense of a model

:::{prf:proposition} Definable sets of conditions
:label: prop-definable-sets-conditions

Let $M$ be a transitive model of ZF, and let $P$ be a forcing notion in $M$.

1. If $\varphi(x,y_1,\dots,y_n)$ is an $L_\in$-formula and $a_1,\dots,a_n\in M$, then
   $\{p\in P:M\models\varphi(p,a_1,\dots,a_n)\}\in M$.
1. If $U$ and $V$ are regular cuts in $P$ that belong to $M$, then $U\cap V$ and $\neg U$ belong to
   $M$. The sets $\{q\in P:q\leq p\}$ and $e_P(p)=\{q\in P:q\leq^*p\}$ belong to $M$ for every
   $p\in P$.
1. If $F\in M$ is a set of regular cuts in $P$, then the supremum and the infimum of $F$ in
   $\operatorname{RO}(P)$ belong to $M$.
:::

:::{prf:proof}
(1) As the axiom of separation holds in $M$, there is $Y\in M$ such that for every $x\in M$,
$x\in Y$ if and only if $x\in P$ and $M\models\varphi(x,a_1,\dots,a_n)$. The elements of $Y$ and of
$P$ belong to $M$, because $M$ is transitive. So $Y$ is the given set.

(2) and (3) Apply (1) to the formulas of {prf:ref}`thm-absolute-order-notions`(4)–(6), and to the
formula $x\in U\wedge x\in V$.
:::

:::{prf:theorem} Boolean completion in a transitive model
:label: thm-completion-transitive-model

Let $M$ be a transitive model of ZF, let $P$ be a forcing notion in $M$, and let
$\operatorname{RO}^M(P)=\operatorname{RO}(P)\cap M$ be the set of the regular cuts in $P$ that
belong to $M$.

1. $\operatorname{RO}^M(P)$ is a Boolean subalgebra of $\operatorname{RO}(P)$: it contains the least
   and the greatest element and is closed under $\wedge$, $\vee$, and $\neg$.
1. If $F\in M$ and $F\subseteq\operatorname{RO}^M(P)$, then the supremum and the infimum of $F$ in
   $\operatorname{RO}(P)$ belong to $\operatorname{RO}^M(P)$. They are also the supremum and the
   infimum of $F$ in $\operatorname{RO}^M(P)$.
1. $\operatorname{RO}^M(P)$ is an element of $M$. It is the only $A\in M$ such that for every $U\in M$,
   $U\in A$ if and only if $M$ satisfies the formula of {prf:ref}`thm-absolute-order-notions`(3) at
   $U$, $P$, and $R_P$.
1. The map $p\mapsto e_P(p)$ is a completion map from $P$ to the Boolean algebra
   $\operatorname{RO}^M(P)$.
:::

:::{prf:proof}
(1) The greatest element $P$ belongs to $M$, and so does the least element $\emptyset=\neg P$, by
{prf:ref}`prop-definable-sets-conditions`(2). By the same proposition $\operatorname{RO}^M(P)$ is
closed under $U\wedge V=U\cap V$ and under $\neg$, so also under $U\vee V=\neg(\neg U\wedge\neg V)$.

(2) The first statement is {prf:ref}`prop-definable-sets-conditions`(3). An element of
$\operatorname{RO}^M(P)$ that is the least upper bound of $F$ in the larger set
$\operatorname{RO}(P)$ is also the least upper bound in $\operatorname{RO}^M(P)$, and similarly for
lower bounds.

(3) By the axiom of the power set in $M$ there is $Q\in M$ whose elements in $M$ are the $U\in M$
with $M\models U\subseteq P$. As $M$ is transitive and $U\subseteq P$ is given by a
$\Delta_0$-formula, $Q=\{U\in M:U\subseteq P\}$. By the axiom of separation in $M$, applied to $Q$
and the formula of {prf:ref}`thm-absolute-order-notions`(3), the set
$\{U\in M:U\text{ is a regular cut in }P\}=\operatorname{RO}^M(P)$ belongs to $M$. An element $A$ of
$M$ is determined by its elements, which belong to $M$.

(4) By {prf:ref}`prop-definable-sets-conditions`(2) the values of the map belong to
$\operatorname{RO}^M(P)$. It is order-preserving, $p\in e_P(p)\neq\emptyset$, and if
$e_P(p)\cap e_P(q)\neq\emptyset$, then $p$ and $q$ are compatible, by
{prf:ref}`prop-canonical-map-regular-cuts`. If $U\in\operatorname{RO}^M(P)$ is not empty and
$p\in U$, then $e_P(p)\subseteq U$ by part (1) of the same proposition.
:::

So $\operatorname{RO}^M(P)$ is the set that $M$ takes for the Boolean algebra of all regular cuts in
$P$, and all suprema and infima that can be formed in $M$ exist in it. The next proposition shows
that it is usually not complete if $M$ is countable.

:::{prf:proposition} Completeness is not absolute
:label: prop-internal-completion-incomplete

Let $M$ be a countable transitive model of ZF, and let $P$ be a forcing notion in $M$ that has an
infinite antichain. Then the Boolean algebra $\operatorname{RO}^M(P)$ is not complete. In particular
$\operatorname{RO}^M(P)\neq\operatorname{RO}(P)$.
:::

:::{prf:proof}
Let $(p_n)_{n\in\mathbb{N}}$ be a sequence of pairwise incompatible conditions. For $n\in\mathbb{N}$
let $u_n=e_P(p_n)\in\operatorname{RO}^M(P)$. Then $u_n\neq\emptyset$, and $u_n\wedge u_m=\emptyset$
for $n\neq m$ by {prf:ref}`prop-canonical-map-regular-cuts`(3). Suppose that
$\operatorname{RO}^M(P)$ is complete, and for $S\subseteq\mathbb{N}$ let $b_S$ be the supremum of
$\{u_n:n\in S\}$ in $\operatorname{RO}^M(P)$. For $m\notin S$ the element $\neg u_m$ of
$\operatorname{RO}^M(P)$ is an upper bound of this set, so $b_S\leq\neg u_m$, and $u_m\not\leq b_S$.
So $S=\{n\in\mathbb{N}:u_n\leq b_S\}$, and the map $S\mapsto b_S$ from $\mathcal{P}(\mathbb{N})$ to
the countable set $M$ is injective. This is impossible, because $\mathcal{P}(\mathbb{N})$ is
uncountable ({prf:ref}`thm-cantor-cardinality`). The last statement follows, because
$\operatorname{RO}(P)$ is complete ({prf:ref}`thm-regular-cuts-boolean`).
:::

% history

The formulas with bounded quantifiers and their absoluteness for transitive models are treated in
both books that are cited here (Definition IV.3.5 and Corollary IV.3.6 of {cite}`Kunen1980`;
Definition 12.8 and Lemma 12.9 of {cite}`Jech2003`). Kunen remarks that the notions of a partial
order and of a dense set are absolute for transitive models, that the set of the dense sets in the
model is usually not countable in the model (p. 187 of {cite}`Kunen1980`), and that every forcing
notion in a countable transitive model satisfies the countable chain condition, but not necessarily
in the model (p. 188 of {cite}`Kunen1980`). He uses the completion of a forcing notion in the sense
of a transitive model to compare forcing with ordered sets and forcing with complete Boolean
algebras, and points out that this completion need not be complete outside the model (pp. 223–224 of
{cite}`Kunen1980`). Vopěnka also considered Boolean algebras that are complete in the sense of a
model (Section 8 of {cite}`Vopenka1967`). The description of the completion in the sense of $M$ as a
Boolean subalgebra of $\operatorname{RO}(P)$ follows the formalisation in Tau Ceti.

% formalisation-note

The results of this page are formalised in Tau Ceti by the Tau Ceti contributors, in the files
`CodedPreorder.lean`, `CodedPreorder/ChainCondition.lean`, and
`CodedPreorder/RegularCompletion.lean` of the folder `TauCeti/SetTheory/Forcing`, with the
exceptions of {prf:ref}`prop-chain-condition-transitive-set`(4) and
{prf:ref}`prop-internal-completion-incomplete`. A forcing notion in $M$ is there a pair of elements
of $M$, and its conditions form a type of their own; the set of conditions may be empty. The
formulas are written down as terms of the first-order language, and it is proved that they are
satisfied in $M$ if and only if the statements hold; it is not stated that they are
$\Delta_0$-formulas.
