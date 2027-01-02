(sec-boolean-completions)=
# Boolean completions of forcing notions

A Boolean completion of a forcing notion $P$ is a complete Boolean algebra $B$ with a dense
embedding of $P$ into the forcing notion of the nonzero elements of $B$. For example, the regular
open subsets of a topological space form a Boolean completion of the forcing notion of its nonempty
open subsets ({prf:ref}`ex-regular-open-completion`).

Every forcing notion has a Boolean completion, which is unique up to a unique isomorphism
({prf:ref}`thm-boolean-completion-unique`). It can be constructed from the regular cuts of $P$:
these are the sets $U$ of conditions, closed under strengthening, that contain every condition below
which $U$ is dense. In the completion there are suprema, infima, and complements, and one computes
with them through the conditions: an element $b$ is determined by the conditions $p$ whose image
lies below $b$. The completion need not remember the order of the conditions, because distinct
conditions, even comparable ones, can have the same image. In the forcing notions called separative
the order can be read off from the completion.

This page contains:

- [](#sec-separative-forcing): separative forcing notions and the separative quotient;
- [](#sec-regular-cuts): the complete Boolean algebra of the regular cuts;
- [](#sec-boolean-completion-maps): completion maps, the operations of the completion, and its
  existence and uniqueness;
- [](#sec-boolean-completion-antichains): antichains, predense sets, and chain conditions;
- [](#sec-boolean-completion-atoms): the atoms of the completion.

Forcing notions, dense sets, lower sets, and dense embeddings are as in
{prf:ref}`def-forcing-notion`, {prf:ref}`def-dense-set-conditions`, and
{prf:ref}`def-forcing-dense-embedding`; the stronger conditions are the smaller ones, and a forcing
notion is nonempty. Boolean algebras are as in {prf:ref}`def-lattice`. They are Heyting algebras, in
which $\neg a$ is the complement of $a$ and $a\Rightarrow b=\neg a\vee b$
({prf:ref}`prop-heyting-examples`(1)). In a complete Boolean algebra
$a\wedge\bigvee_{i\in I}b_i=\bigvee_{i\in I}(a\wedge b_i)$ holds for every family $(b_i)_{i\in I}$
({prf:ref}`prop-heyting-adjunction`(3)).

(sec-separative-forcing)=
## Separative forcing notions

:::{prf:definition} Separative forcing notion
:label: def-separative-forcing

Let $P$ be a forcing notion. For $p,q\in P$ write $p\leq^*q$ if every strengthening of $p$ is
compatible with $q$. The forcing notion $P$ is *separative* if $p\leq^*q$ implies $p\leq q$ for all
$p,q\in P$.
:::

So $P$ is separative if and only if every condition $p$ with $p\not\leq q$ has a strengthening that
is incompatible with $q$. Often a separative forcing notion is also required to be partially
ordered.

:::{prf:proposition} The separative preorder
:label: prop-separative-order

Let $P$ be a forcing notion with the order $\leq$.

1. For $p,q\in P$, $p\leq^*q$ if and only if every condition that is compatible with $p$ is compatible
   with $q$.
1. The relation $\leq^*$ is a preorder on $P$, and $p\leq q$ implies $p\leq^*q$.
1. Two conditions are compatible for the order $\leq$ if and only if they are compatible for the order
   $\leq^*$.
1. The set $P$ with the preorder $\leq^*$ is a separative forcing notion, and the identity map is a
   dense embedding of $P$ with the order $\leq$ into $P$ with the order $\leq^*$.
:::

:::{prf:proof}
(1) A strengthening of $p$ is compatible with $p$, so the condition implies $p\leq^*q$. Conversely,
let $p\leq^*q$ and let $s$ be compatible with $p$. A common strengthening $r$ of $s$ and $p$ is
compatible with $q$, and a common strengthening of $r$ and $q$ is one of $s$ and $q$.

(2) By (1) the relation is reflexive and transitive. If $p\leq q$, every strengthening $r$ of $p$ is
a common strengthening of $r$ and $q$, so $p\leq^*q$.

(3) By (2), compatible conditions for $\leq$ are compatible for $\leq^*$. Conversely, let $r\leq^*p$
and $r\leq^*q$. As $r$ is a strengthening of itself, it is compatible with $p$, so there is $s$ with
$s\leq r$ and $s\leq p$. As $r\leq^*q$, the condition $s$ is compatible with $q$, and a common
strengthening of $s$ and $q$ is one of $p$ and $q$.

(4) Suppose that every $r$ with $r\leq^*p$ is compatible with $q$ for $\leq^*$. If $r\leq p$, then
$r\leq^*p$ by (2), so $r$ and $q$ are compatible for $\leq^*$, and by (3) for $\leq$. Hence
$p\leq^*q$, and $P$ with $\leq^*$ is separative. The identity map preserves the order by (2),
reflects compatibility by (3), and is surjective.
:::

:::{prf:proposition} Separative quotient
:label: prop-separative-quotient

Let $P$ be a forcing notion. Call $p,q\in P$ equivalent if $p\leq^*q$ and $q\leq^*p$, and let
$P_{\mathrm{sep}}$ be the set of the equivalence classes $[p]$, with the order in which $[p]\leq[q]$
if and only if $p\leq^*q$. It is called the *separative quotient* of $P$.

1. $P_{\mathrm{sep}}$ is a partially ordered set and a separative forcing notion, and the map
   $p\mapsto[p]$ is a surjective dense embedding $P\to P_{\mathrm{sep}}$.
1. Let $Q$ be a partially ordered set that is a separative forcing notion, and let $f\colon P\to Q$ be
   a surjective dense embedding. Then $f(p)\leq f(q)$ if and only if $p\leq^*q$, and there is exactly
   one isomorphism $g\colon P_{\mathrm{sep}}\to Q$ of partially ordered sets with $g([p])=f(p)$ for
   every $p\in P$.
:::

:::{prf:proof}
(1) As $\leq^*$ is a preorder, the order of $P_{\mathrm{sep}}$ is well defined and a partial order.
The map $p\mapsto[p]$ is surjective, and it preserves and reflects the order $\leq^*$. So two
conditions are compatible for $\leq^*$ if and only if their classes are compatible, and
$P_{\mathrm{sep}}$ is separative because $P$ with $\leq^*$ is, by
{prf:ref}`prop-separative-order`(4). For the order $\leq$ the map $p\mapsto[p]$ is order-preserving,
and it reflects compatibility by {prf:ref}`prop-separative-order`(3).

(2) As $f$ preserves the order and reflects compatibility, two conditions $p$ and $s$ are compatible
in $P$ if and only if $f(p)$ and $f(s)$ are compatible in $Q$. As $Q$ is separative, $f(p)\leq f(q)$
if and only if every condition of $Q$ that is compatible with $f(p)$ is compatible with $f(q)$, by
{prf:ref}`prop-separative-order`(1) and (2). As $f$ is surjective, this means that every $s\in P$
that is compatible with $p$ is compatible with $q$, that is, $p\leq^*q$. If $[p]=[q]$, then
$f(p)\leq f(q)$ and $f(q)\leq f(p)$, so $f(p)=f(q)$, because $Q$ is partially ordered. So
$g([p])=f(p)$ defines a map, which preserves and reflects the order. It is injective, because
$P_{\mathrm{sep}}$ is partially ordered, and surjective, because $f$ is. It is unique, because every
element of $P_{\mathrm{sep}}$ is a class $[p]$.
:::

:::{prf:example} Separative and non-separative forcing notions
:label: ex-separative-forcing

The forcing notions of {prf:ref}`ex-forcing-notions` and the finite partial functions behave as
follows.

1. Let $B$ be a Boolean algebra with $0\neq1$. The forcing notion $B\setminus\{0\}$ is separative: if
   $a\not\leq b$, then $a\wedge\neg b\neq0$ is a strengthening of $a$ that is incompatible with $b$.
1. Let $I$ and $J$ be sets, where $J$ has at least two elements. The forcing notion
   $\operatorname{Fn}(I,J)$ is separative. Indeed, let $p$ not extend $q$. Then there is
   $i\in\operatorname{dom}(q)$ such that $p(i)\neq q(i)$ or $i\notin\operatorname{dom}(p)$. In the
   first case $p$ is incompatible with $q$. In the second case choose $j\in J$ with $j\neq q(i)$; the
   function $p\cup\{(i,j)\}$ is a strengthening of $p$ that is incompatible with $q$.
1. If any two conditions of $P$ are compatible, then $p\leq^*q$ for all $p,q\in P$, and the separative
   quotient of $P$ has only one element. This holds for every nonempty linearly ordered set, which is
   therefore not separative if it has more than one element.
1. Let $P$ be the forcing notion of the nonempty open subsets of a nonempty topological space. Then
   $U\leq^*V$ if and only if every nonempty open subset of $U$ meets $V$, that is,
   $U\subseteq\overline{V}$, or equivalently $U\subseteq\operatorname{int}(\overline{V})$. So $U$ and
   $V$ are equivalent if and only if
   $\operatorname{int}(\overline{U})=\operatorname{int}(\overline{V})$, and
   $[U]\mapsto\operatorname{int}(\overline{U})$ is an isomorphism of the separative quotient onto the
   set of the nonempty regular open sets, ordered by inclusion. For the space $\mathbb{R}$ the forcing
   notion $P$ is not separative, since $\mathbb{R}\leq^*\mathbb{R}\setminus\{0\}$.
:::

(sec-regular-cuts)=
## Regular cuts

:::{prf:definition} Regular cut, canonical map
:label: def-regular-cut

Let $P$ be a forcing notion. For a lower set $U\subseteq P$ let $\neg U$ be the set of the
conditions $p\in P$ such that no strengthening of $p$ belongs to $U$. A *regular cut* in $P$ is a
lower set $U\subseteq P$ that contains every $p\in P$ with the property that each strengthening of
$p$ has a strengthening in $U$. The set of the regular cuts in $P$, ordered by inclusion, is written
$\operatorname{RO}(P)$. The *canonical map* $e_P\colon P\to\operatorname{RO}(P)$ is given by
$$
e_P(p)=\{q\in P:q\leq^*p\}.
$$
:::

The set $e_P(p)$ is a regular cut: it is a lower set by {prf:ref}`prop-separative-order`(2), and if
each strengthening $r$ of $q$ has a strengthening $s\leq^*p$, then $s$ is compatible with $p$, hence
so is $r$, and $q\leq^*p$. The letters RO stand for regular open.

:::{prf:proposition} The frame of lower sets
:label: prop-pseudocomplement-lower-sets

Let $P$ be a forcing notion, and let $L$ be the set of the lower sets of $P$, ordered by inclusion.

1. $L$ is a frame. The supremum of a family in $L$ is its union, and the infimum is its intersection,
   which is $P$ for the empty family.
1. For $U\in L$ the set $\neg U$ is the pseudocomplement of $U$ in $L$, and
   $$
   \neg\neg U=\{p\in P:\text{each strengthening of $p$ has a strengthening in $U$}\}.
   $$
1. The regular cuts in $P$ are the regular elements of $L$. They are also the regular open sets of $P$
   with the lower set topology.
1. A lower set $U$ is dense in $P$ if and only if $\neg U=\emptyset$, and if and only if
   $\neg\neg U=P$.
:::

:::{prf:proof}
(1) Unions and intersections of lower sets are lower sets, and
$U\cap\bigcup_{i\in I}V_i=\bigcup_{i\in I}(U\cap V_i)$.

(2) The set $\neg U$ is a lower set, and it is disjoint from $U$, because every condition is a
strengthening of itself. If $V$ is a lower set with $U\cap V=\emptyset$ and $p\in V$, then every
strengthening of $p$ belongs to $V$, so it does not belong to $U$, and $p\in\neg U$. So $\neg U$ is
the largest lower set that is disjoint from $U$, which is the pseudocomplement by
{prf:ref}`prop-heyting-adjunction`(1). A condition $p$ belongs to $\neg\neg U$ if and only if no
strengthening $q$ of $p$ belongs to $\neg U$, that is, if and only if every strengthening $q$ of $p$
has a strengthening in $U$.

(3) By (2), a lower set $U$ is a regular cut if and only if $\neg\neg U\subseteq U$. As
$U\subseteq\neg\neg U$ for every $U$ ({prf:ref}`prop-pseudocomplement-rules`(2)), this means that
$\neg\neg U=U$. The lower sets are the open sets of the lower set topology
({prf:ref}`prop-dense-sets-conditions`(4)), so the second assertion follows from
{prf:ref}`cor-regular-open-sets`.

(4) The set $U$ is dense if and only if every condition has a strengthening in $U$, that is,
$\neg U=\emptyset$. If $\neg U=\emptyset$, then $\neg\neg U=\neg\emptyset=P$, and if $\neg\neg U=P$,
then $\neg U=\neg\neg\neg U=\neg P=\emptyset$, by {prf:ref}`prop-pseudocomplement-rules`(1) and (2).
:::

:::{prf:theorem} The Boolean algebra of the regular cuts
:label: thm-regular-cuts-boolean

Let $P$ be a forcing notion. The set $\operatorname{RO}(P)$ of the regular cuts in $P$ is a complete
Boolean algebra. Its least element is $\emptyset$, its greatest element is $P\neq\emptyset$, and the
complement of $U$ is $\neg U$. For a family $(U_i)_{i\in I}$ of regular cuts the infimum is
$\bigcap_{i\in I}U_i$, which is $P$ for $I=\emptyset$, and the supremum is the set of the conditions
$p$ such that each strengthening of $p$ has a strengthening in $\bigcup_{i\in I}U_i$. For every
lower set $U$ of $P$ the set $\neg\neg U$ is the least regular cut that contains $U$.
:::

:::{prf:proof}
By {prf:ref}`prop-pseudocomplement-lower-sets`, $\operatorname{RO}(P)$ is the set of the regular
elements of a frame, in which the joins are the unions, the meets are the intersections, and $\neg$
is the pseudocomplement. So {prf:ref}`thm-regular-elements-frame` gives the first assertions, with
the supremum $\neg\neg\bigcup_{i\in I}U_i$, which {prf:ref}`prop-pseudocomplement-lower-sets`(2)
describes, and {prf:ref}`thm-regular-boolean` gives the complement and the last assertion.
:::

:::{prf:proposition} The canonical map
:label: prop-canonical-map-regular-cuts

Let $P$ be a forcing notion, let $p,q\in P$, and let $U\in\operatorname{RO}(P)$.

1. $e_P(p)$ is the least regular cut that contains $p$. So $e_P(p)\subseteq U$ if and only if $p\in U$.
1. $e_P(p)\subseteq e_P(q)$ if and only if $p\leq^*q$. If $P$ is separative, this holds if and only if
   $p\leq q$.
1. $e_P(p)\cap e_P(q)\neq\emptyset$ if and only if $p$ and $q$ are compatible.
1. $U$ is the supremum of $\{e_P(p):p\in U\}$ in $\operatorname{RO}(P)$.
:::

:::{prf:proof}
(1) Let $V=\{q\in P:q\leq p\}$. By {prf:ref}`prop-pseudocomplement-lower-sets`(2), $\neg\neg V$ is
the set of the conditions $q$ such that every strengthening of $q$ is compatible with $p$, which is
$e_P(p)$. By {prf:ref}`thm-regular-cuts-boolean` it is the least regular cut that contains $V$, and
a lower set contains $V$ if and only if it contains $p$.

(2) By (1), $e_P(p)\subseteq e_P(q)$ if and only if $p\in e_P(q)$, that is, $p\leq^*q$. If $P$ is
separative, $p\leq^*q$ if and only if $p\leq q$, by {prf:ref}`prop-separative-order`(2).

(3) The set $e_P(p)\cap e_P(q)$ is nonempty if and only if $p$ and $q$ are compatible for the order
$\leq^*$. This is compatibility for $\leq$, by {prf:ref}`prop-separative-order`(3).

(4) By (1), $e_P(p)\subseteq U$ for every $p\in U$, and a regular cut that contains $e_P(p)$ for
every $p\in U$ contains $U$, because $p\in e_P(p)$.
:::

(sec-boolean-completion-maps)=
## Completion maps

:::{prf:definition} Completion map, Boolean completion
:label: def-boolean-completion-map

Let $P$ be a forcing notion and $B$ a Boolean algebra. A *completion map* from $P$ to $B$ is a map
$e\colon P\to B$ with the following properties.

1. If $p\leq q$, then $e(p)\leq e(q)$.
1. $e(p)\neq0$ for every $p\in P$.
1. If $e(p)\wedge e(q)\neq0$, then $p$ and $q$ are compatible.
1. For every $b\in B$ with $b\neq0$ there is $p\in P$ with $e(p)\leq b$.

Equivalently, $0\neq1$ in $B$, and $e$ is a dense embedding of $P$ into the forcing notion
$B\setminus\{0\}$. A *Boolean completion* of $P$ is a complete Boolean algebra $B$ together with a
completion map $P\to B$.
:::

:::{prf:proposition} Order and compatibility in the completion
:label: prop-boolean-completion-map-order

Let $e\colon P\to B$ be a completion map, and let $p,q\in P$ and $b,c\in B$.

1. $e(p)\wedge e(q)\neq0$ if and only if $p$ and $q$ are compatible.
1. If $e(p)\wedge b\neq0$, then $p$ has a strengthening $r$ with $e(r)\leq b$.
1. $e(p)\leq b$ if and only if each strengthening of $p$ has a strengthening $r$ with $e(r)\leq b$.
1. $e(p)\leq e(q)$ if and only if $p\leq^*q$. If $P$ is separative, this holds if and only if
   $p\leq q$.
1. $b\leq c$ if and only if $e(r)\leq c$ for every $r\in P$ with $e(r)\leq b$. In particular, $b$ is
   the supremum of $\{e(r):r\in P,\ e(r)\leq b\}$.
:::

:::{prf:proof}
(1) If $r$ is a common strengthening of $p$ and $q$, then $0\neq e(r)\leq e(p)\wedge e(q)$. The
converse is part of the definition.

(2) There is $s\in P$ with $e(s)\leq e(p)\wedge b$. Then $e(s)\wedge e(p)=e(s)\neq0$, so $s$ and $p$
have a common strengthening $r$, and $e(r)\leq e(s)\leq b$.

(3) If $e(p)\leq b$, then $e(r)\leq b$ for every strengthening $r$ of $p$. If $e(p)\not\leq b$, then
$e(p)\wedge\neg b\neq0$, and by (2) there is a strengthening $q$ of $p$ with $e(q)\leq\neg b$. Every
strengthening $r$ of $q$ satisfies $0\neq e(r)\leq\neg b$, so $e(r)\not\leq b$.

(4) Let $e(p)\leq e(q)$. A strengthening $r$ of $p$ satisfies $0\neq e(r)\leq e(q)$, so it is
compatible with $q$ by (1). Conversely, let $p\leq^*q$. Every strengthening of $p$ has a
strengthening $r$ with $r\leq q$, hence $e(r)\leq e(q)$, and (3) gives $e(p)\leq e(q)$. If $P$ is
separative, $p\leq^*q$ is equivalent to $p\leq q$ by {prf:ref}`prop-separative-order`(2).

(5) If $b\not\leq c$, then $b\wedge\neg c\neq0$, and there is $r$ with $e(r)\leq b\wedge\neg c$.
Then $e(r)\leq b$, and $e(r)\not\leq c$, because $e(r)\neq0$. This proves the first assertion. So
$b$ lies below every upper bound $c$ of the set $\{e(r):e(r)\leq b\}$, and it is an upper bound
itself.
:::

:::{prf:theorem} Computing in a Boolean completion
:label: thm-boolean-completion-operations

Let $e\colon P\to B$ be a completion map to a complete Boolean algebra. Let $p,q\in P$ and
$a,b\in B$, and let $(b_i)_{i\in I}$ and $(p_i)_{i\in I}$ be families in $B$ and in $P$.

1. $e(p)\leq\neg b$ if and only if no strengthening $r$ of $p$ satisfies $e(r)\leq b$.
1. $e(p)\leq a\Rightarrow b$ if and only if every strengthening $r$ of $p$ with $e(r)\leq a$ satisfies
   $e(r)\leq b$.
1. $e(p)\leq e(q)\Rightarrow b$ if and only if every common strengthening $r$ of $p$ and $q$ satisfies
   $e(r)\leq b$.
1. $e(p)\leq\bigvee_{i\in I}b_i$ if and only if each strengthening of $p$ has a strengthening $r$ such
   that $e(r)\leq b_i$ for some $i\in I$.
1. $e(p)\leq\bigvee_{i\in I}(e(p_i)\wedge b_i)$ if and only if each strengthening of $p$ has a
   strengthening $r$ such that $r\leq p_i$ and $e(r)\leq b_i$ for some $i\in I$.
:::

:::{prf:proof}
(2) By the definition of the implication, $e(p)\leq a\Rightarrow b$ means that $e(p)\wedge a\leq b$.
If this holds, and $r$ is a strengthening of $p$ with $e(r)\leq a$, then
$e(r)\leq e(p)\wedge a\leq b$. If it fails, then $e(p)\wedge a\wedge\neg b\neq0$, and by
{prf:ref}`prop-boolean-completion-map-order`(2) there is a strengthening $r$ of $p$ with
$e(r)\leq a\wedge\neg b$. Then $e(r)\leq a$, and $e(r)\not\leq b$ because $e(r)\neq0$.

(1) This is (2) for the elements $b$ and $0$, since $\neg b=b\Rightarrow0$ and $e(r)\not\leq0$ for
every $r$.

(3) If $e(p)\leq e(q)\Rightarrow b$ and $r$ is a common strengthening of $p$ and $q$, then
$e(r)\leq e(q)$, and $e(r)\leq b$ by (2). Conversely, suppose that the condition holds, and let $r$
be a strengthening of $p$ with $e(r)\leq e(q)$. By {prf:ref}`prop-boolean-completion-map-order`(4),
every strengthening $s$ of $r$ is compatible with $q$. A common strengthening $t$ of $s$ and $q$ is
a common strengthening of $p$ and $q$, so $e(t)\leq b$. Hence $e(r)\leq b$ by
{prf:ref}`prop-boolean-completion-map-order`(3), and (2) gives $e(p)\leq e(q)\Rightarrow b$.

(4) Let $e(p)\leq\bigvee_{i\in I}b_i$ and let $s$ be a strengthening of $p$. Then
$0\neq e(s)=\bigvee_{i\in I}(e(s)\wedge b_i)$, so $e(s)\wedge b_i\neq0$ for some $i$, and $s$ has a
strengthening $r$ with $e(r)\leq b_i$ by {prf:ref}`prop-boolean-completion-map-order`(2).
Conversely, if the condition holds, each strengthening of $p$ has a strengthening $r$ with
$e(r)\leq\bigvee_{i\in I}b_i$, and {prf:ref}`prop-boolean-completion-map-order`(3) applies.

(5) If the condition holds, then $e(r)\leq e(p_i)\wedge b_i$, and (4) applies. Conversely, by (4)
each strengthening of $p$ has a strengthening $s$ with $e(s)\leq e(p_i)\wedge b_i$ for some $i$. As
$e(s)\wedge e(p_i)=e(s)\neq0$, the conditions $s$ and $p_i$ have a common strengthening $r$, and
$e(r)\leq e(s)\leq b_i$.
:::

:::{prf:theorem} Existence and uniqueness of the Boolean completion
:label: thm-boolean-completion-unique

Let $P$ be a forcing notion.

1. The complete Boolean algebra $\operatorname{RO}(P)$ with the canonical map $e_P$ is a Boolean
   completion of $P$.
1. Let $B$ with the map $e$ be a Boolean completion of $P$. The map
   $$
   B\to\operatorname{RO}(P),\qquad b\mapsto\{p\in P:e(p)\leq b\},
   $$
   is an isomorphism of Boolean algebras that takes $e(p)$ to $e_P(p)$ for every $p\in P$. Its inverse
   takes $U$ to $\bigvee_{p\in U}e(p)$.
1. Let $B$ with the map $e$ and $B'$ with the map $e'$ be Boolean completions of $P$. There is exactly
   one isomorphism of Boolean algebras $\varphi\colon B\to B'$ with $\varphi(e(p))=e'(p)$ for every
   $p\in P$.
:::

:::{prf:proof}
(1) The four properties of {prf:ref}`def-boolean-completion-map` follow from
{prf:ref}`prop-canonical-map-regular-cuts`: the first from (2), the second from $p\in e_P(p)$, the
third from (3), and the fourth from (1), applied to an element $p$ of a nonempty regular cut $U$.

(2) Let $\beta(b)=\{p\in P:e(p)\leq b\}$. It is a lower set, and it is a regular cut by
{prf:ref}`prop-boolean-completion-map-order`(3). By {prf:ref}`prop-boolean-completion-map-order`(5),
$b\leq c$ if and only if $\beta(b)\subseteq\beta(c)$. Let $U\in\operatorname{RO}(P)$ and
$b=\bigvee_{p\in U}e(p)$. Clearly $U\subseteq\beta(b)$. Let $p\in\beta(b)$. By
{prf:ref}`thm-boolean-completion-operations`(4), each strengthening of $p$ has a strengthening $r$
with $e(r)\leq e(s)$ for some $s\in U$. Then $r$ and $s$ are compatible by
{prf:ref}`prop-boolean-completion-map-order`(1), and a common strengthening of them belongs to $U$.
So each strengthening of $p$ has a strengthening in $U$, and $p\in U$, because $U$ is a regular cut.
Hence $\beta(b)=U$. So $\beta$ is an isomorphism of partially ordered sets with the inverse that is
stated, and it preserves the operations of the Boolean algebras, which are determined by the order.
By {prf:ref}`prop-boolean-completion-map-order`(4), $\beta(e(p))=\{q\in P:q\leq^*p\}=e_P(p)$.

(3) Composing the isomorphism $B\to\operatorname{RO}(P)$ of (2) with the inverse of the isomorphism
$B'\to\operatorname{RO}(P)$ gives an isomorphism $\varphi$ with $\varphi(e(p))=e'(p)$. Let $\varphi$
be any isomorphism with this property. It preserves suprema, so
{prf:ref}`prop-boolean-completion-map-order`(5) gives
$\varphi(b)=\bigvee\{e'(p):p\in P,\ e(p)\leq b\}$. So $\varphi$ is determined by $e$ and $e'$.
:::

:::{prf:corollary} Completion of a Boolean algebra
:label: cor-completion-nonzero-elements

Let $B$ be a Boolean algebra with $0\neq1$, and for $b\in B$ let
$\iota(b)=\{a\in B\setminus\{0\}:a\leq b\}$.

1. The inclusion of $B\setminus\{0\}$ in $B$ is a completion map. If $B$ is complete, then $B$ is a
   Boolean completion of $B\setminus\{0\}$, and $\iota$ is an isomorphism of $B$ onto
   $\operatorname{RO}(B\setminus\{0\})$.
1. If $B$ is complete and $D$ is a dense subset of $B\setminus\{0\}$, then $B$ with the inclusion of
   $D$ is a Boolean completion of the forcing notion $D$.
1. The map $\iota\colon B\to\operatorname{RO}(B\setminus\{0\})$ is an injective homomorphism of Boolean
   algebras. For every nonzero element $U$ of $\operatorname{RO}(B\setminus\{0\})$ there is
   $a\in B\setminus\{0\}$ with $\iota(a)\subseteq U$. So every Boolean algebra is isomorphic to a dense
   subalgebra of a complete Boolean algebra.
:::

:::{prf:proof}
(1) and (2) The inclusions of $B\setminus\{0\}$ and of $D$ in $B$ have the four properties of
{prf:ref}`def-boolean-completion-map`: if $a\wedge b\neq0$ for $a,b\in D$, there is $d\in D$ with
$d\leq a\wedge b$, and for $b\neq0$ there is $d\in D$ with $d\leq b$. The last assertion of (1) is
{prf:ref}`thm-boolean-completion-unique`(2).

(3) The forcing notion $P=B\setminus\{0\}$ is separative by {prf:ref}`ex-separative-forcing`(1), so
$\iota(b)=e_P(b)$ for $b\neq0$, and $\iota(0)=\emptyset$. Hence $\iota$ takes its values in
$\operatorname{RO}(P)$ and is injective. Clearly $\iota(a\wedge b)=\iota(a)\cap\iota(b)$ and
$\iota(1)=P$. A nonzero element $c$ belongs to $\neg\iota(b)$ if and only if no nonzero element
below $c$ lies below $b$, that is, $c\wedge b=0$, or $c\leq\neg b$. So $\iota(\neg b)=\neg\iota(b)$.
As $\iota$ preserves meets and complements, it preserves joins. The assertion on $U$ is
{prf:ref}`prop-canonical-map-regular-cuts`(1), for an element $a$ of $U$. If $0=1$ in a Boolean
algebra, it has one element and is complete.
:::

:::{prf:example} Regular open sets as Boolean completions
:label: ex-regular-open-completion

Let $X$ be a nonempty topological space, and let $B$ be the complete Boolean algebra of its regular
open subsets ({prf:ref}`thm-regular-elements-frame`(4)).

1. Let $P$ be the forcing notion of the nonempty open subsets of $X$. The map
   $U\mapsto\operatorname{int}(\overline{U})$ is a completion map from $P$ to $B$. It preserves
   inclusions, and $U\subseteq\operatorname{int}(\overline{U})$. Let
   $W=\operatorname{int}(\overline{U})\cap\operatorname{int}(\overline{V})$ be nonempty. The nonempty
   open set $W$ is contained in $\overline{U}$, so $W\cap U$ is nonempty; it is open and contained in
   $\overline{V}$, so $W\cap U\cap V$ is nonempty, and $U$ and $V$ are compatible. Finally, a nonempty
   regular open set is the image of itself.
1. If $\mathcal{S}$ is a base of the topology of $X$, then the set of the nonempty elements of
   $\mathcal{S}$, ordered by inclusion, is a forcing notion, and
   $U\mapsto\operatorname{int}(\overline{U})$ is a completion map from it to $B$. Indeed, if $U$ and
   $V$ in $\mathcal{S}$ meet, then $U\cap V$ contains a nonempty element of $\mathcal{S}$, and so does
   every nonempty regular open set $W$; if $U\subseteq W$, then
   $\operatorname{int}(\overline{U})\subseteq\operatorname{int}(\overline{W})=W$.
1. Let $I$ and $J$ be sets with $J\neq\emptyset$, and let $X=J^I$ be the product of copies of the
   discrete space $J$. The map $p\mapsto\{x\in J^I:x\text{ extends }p\}$ is a completion map from
   $\operatorname{Fn}(I,J)$ to the complete Boolean algebra of the regular open subsets of $J^I$. These
   sets are nonempty, open, and closed, hence regular open, and they form a base of the topology. If
   the sets of $p$ and $q$ have a common element $x$, then $p\cup q$ is a restriction of $x$ and a
   common strengthening of $p$ and $q$.
:::

(sec-boolean-completion-antichains)=
## Antichains and predense sets

:::{prf:definition} Predense set, maximal antichain
:label: def-predense-set

Let $P$ be a forcing notion. A set $S\subseteq P$ is *predense* if every condition is compatible
with an element of $S$. A *maximal antichain* in $P$ is an antichain that is not properly contained
in another antichain.
:::

:::{prf:proposition} Predense sets
:label: prop-predense-sets

Let $P$ be a forcing notion.

1. A set $S\subseteq P$ is predense if and only if its downward closure is dense. In particular, dense
   sets are predense.
1. An antichain is maximal if and only if it is predense.
1. Every dense set $D\subseteq P$ contains a maximal antichain of $P$.
:::

:::{prf:proof}
(1) A condition $p$ has a strengthening in the downward closure of $S$ if and only if $p$ and some
$s\in S$ have a common strengthening.

(2) Let $A$ be an antichain. A condition $p$ that is incompatible with every element of $A$ does not
belong to $A$, and $A\cup\{p\}$ is an antichain. Conversely, if $A$ is properly contained in an
antichain $A'$, the elements of $A'\setminus A$ are incompatible with every element of $A$.

(3) The union of a chain of antichains is an antichain, so by Zorn's lemma
({prf:ref}`thm-zorn-lemma`) there is a maximal element $A$ among the antichains that are contained
in $D$. Let $p\in P$, and let $d\in D$ with $d\leq p$. If $d\notin A$, then $A\cup\{d\}$ is not an
antichain, so $d$ is compatible with an element of $A$; this holds also if $d\in A$. Then $p$ is
compatible with this element. So $A$ is predense, and it is maximal by (2).
:::

:::{prf:proposition} Antichains in the completion
:label: prop-boolean-completion-antichains

Let $e\colon P\to B$ be a completion map to a complete Boolean algebra, and let $S\subseteq P$.

1. $S$ is an antichain if and only if $e(p)\wedge e(q)=0$ for all distinct $p,q\in S$. In this case $e$
   is injective on $S$.
1. For $p\in P$, $e(p)\leq\bigvee_{s\in S}e(s)$ if and only if every strengthening of $p$ is compatible
   with an element of $S$. In particular, $\bigvee_{s\in S}e(s)=1$ if and only if $S$ is predense.
1. $S$ is a maximal antichain if and only if $\bigvee_{s\in S}e(s)=1$ and $e(p)\wedge e(q)=0$ for all
   distinct $p,q\in S$.
:::

:::{prf:proof}
(1) The first assertion is {prf:ref}`prop-boolean-completion-map-order`(1). If $e(p)=e(q)$, then
$e(p)\wedge e(q)=e(p)\neq0$.

(2) By {prf:ref}`thm-boolean-completion-operations`(4), the inequality holds if and only if each
strengthening $q$ of $p$ has a strengthening $r$ with $e(r)\leq e(s)$ for some $s\in S$. In this
case $r$ is compatible with $s$ by {prf:ref}`prop-boolean-completion-map-order`(1), and so is $q$.
Conversely, if $q$ is compatible with $s\in S$, a common strengthening $r$ of them satisfies
$e(r)\leq e(s)$. By {prf:ref}`prop-boolean-completion-map-order`(5), the supremum is $1$ if and only
if it lies above $e(p)$ for every $p\in P$, that is, if and only if every condition is compatible
with an element of $S$.

(3) This follows from (1), (2), and {prf:ref}`prop-predense-sets`(2).
:::

:::{prf:proposition} Elements as suprema of antichains
:label: prop-boolean-completion-refining

Let $e\colon P\to B$ be a completion map to a complete Boolean algebra.

1. For every $b\in B$ there is an antichain $A$ in $P$ with $\bigvee_{p\in A}e(p)=b$.
1. Let $S$ be a set of nonzero elements of $B$ with $b\wedge c=0$ for all distinct $b,c\in S$. There is
   a family $(p_b)_{b\in S}$ in $P$ such that $e(p_b)\leq b$ for every $b\in S$ and the conditions
   $p_b$ and $p_c$ are incompatible for all distinct $b,c\in S$.
:::

:::{prf:proof}
(1) By Zorn's lemma ({prf:ref}`thm-zorn-lemma`) there is a maximal element $A$ among the antichains
that are contained in $\{p\in P:e(p)\leq b\}$. Let $c=\bigvee_{p\in A}e(p)$. Then $c\leq b$. If
$c\neq b$, then $b\wedge\neg c\neq0$, and there is $q\in P$ with $e(q)\leq b\wedge\neg c$. For every
$p\in A$ we have $e(q)\wedge e(p)\leq\neg c\wedge c=0$, so $q\notin A$, and $A\cup\{q\}$ is an
antichain by {prf:ref}`prop-boolean-completion-antichains`(1). This contradicts the choice of $A$.

(2) Choose $p_b$ with $e(p_b)\leq b$. For distinct $b,c\in S$ we have
$e(p_b)\wedge e(p_c)\leq b\wedge c=0$, so $p_b$ and $p_c$ are incompatible by
{prf:ref}`prop-boolean-completion-map-order`(1).
:::

:::{prf:theorem} Sizes of antichains
:label: thm-boolean-completion-antichain-size

Let $e\colon P\to B$ be a completion map to a complete Boolean algebra, and let $\kappa$ be a
cardinal. Every antichain in $P$ has cardinality less than $\kappa$ if and only if every set
$S\subseteq B\setminus\{0\}$ with $b\wedge c=0$ for all distinct $b,c\in S$ has cardinality less
than $\kappa$. In particular, $P$ satisfies the countable chain condition if and only if every such
set $S$ is countable.
:::

:::{prf:proof}
If $A$ is an antichain in $P$, then $e$ is injective on $A$ by
{prf:ref}`prop-boolean-completion-antichains`(1), and $S=e(A)$ is a set as in the statement with
$|S|=|A|$. Conversely, for a set $S$ as in the statement, let $(p_b)_{b\in S}$ be as in
{prf:ref}`prop-boolean-completion-refining`(2). As every condition is compatible with itself, the
conditions $p_b$ are distinct, and they form an antichain of cardinality $|S|$. The last assertion
is the case $\kappa=\aleph_1$.
:::

(sec-boolean-completion-atoms)=
## Atoms

:::{prf:definition} Atom, atomless and atomic Boolean algebras
:label: def-boolean-atom

Let $B$ be a Boolean algebra. An *atom* of $B$ is an element $a\neq0$ such that $0$ and $a$ are the
only elements $b\in B$ with $b\leq a$. The Boolean algebra $B$ is *atomless* if it has no atoms, and
*atomic* if for every $b\in B$ with $b\neq0$ there is an atom $a$ with $a\leq b$.
:::

:::{prf:proposition} Atoms of a Boolean algebra
:label: prop-boolean-atoms

Let $B$ be a Boolean algebra.

1. For an element $a\neq0$ of $B$ the following conditions are equivalent: $a$ is an atom; for every
   $b\in B$, $a\leq b$ or $a\wedge b=0$; if $b,c\leq a$ are nonzero, then $b\wedge c\neq0$.
1. If $a$ and $b$ are distinct atoms, then $a\wedge b=0$.
1. $B$ is atomic if and only if every element $b$ of $B$ is the supremum of the set of the atoms $a$
   with $a\leq b$.
:::

:::{prf:proof}
(1) Let $a$ be an atom and $b\in B$. As $a\wedge b\leq a$, the element $a\wedge b$ is $0$ or $a$,
and in the second case $a\leq b$. If the second condition holds and $b,c\leq a$ are nonzero, then
$a\wedge b=b\neq0$, so $a\leq b$, and $b\wedge c=c\neq0$. If the third condition holds and
$0\neq b\leq a$, then the element $c=a\wedge\neg b$ satisfies $b\wedge c=0$ and $c\leq a$, so $c=0$,
that is, $a\leq b$, and $b=a$.

(2) If $a\wedge b\neq0$, then $a\leq b$ and $b\leq a$ by (1).

(3) Let $B$ be atomic, and let $c$ be an upper bound of the set of the atoms below $b$. If
$b\not\leq c$, there is an atom $a\leq b\wedge\neg c$. Then $a\leq b$, so $a\leq c$, and
$a\leq c\wedge\neg c=0$, which is impossible. So $b\leq c$, and $b$ is the supremum. Conversely, if
$b\neq0$ is the supremum of the set of the atoms below $b$, this set is not empty.
:::

:::{prf:theorem} Atoms of the Boolean completion
:label: thm-boolean-completion-atoms

Let $e\colon P\to B$ be a completion map.

1. For $p\in P$, $e(p)$ is an atom of $B$ if and only if any two strengthenings of $p$ are compatible.
1. Every atom of $B$ is of the form $e(p)$ for some $p\in P$.
1. $B$ is atomless if and only if every condition has two incompatible strengthenings.
1. $B$ is atomic if and only if every condition has a strengthening $p$ such that any two
   strengthenings of $p$ are compatible.
:::

:::{prf:proof}
(1) Let $e(p)$ be an atom, and let $q$ and $r$ be strengthenings of $p$. The nonzero elements $e(q)$
and $e(r)$ lie below $e(p)$, so they are equal to $e(p)$, and $q$ and $r$ are compatible by
{prf:ref}`prop-boolean-completion-map-order`(1). Conversely, suppose that any two strengthenings of
$p$ are compatible, and let $b,c\leq e(p)$ be nonzero. By
{prf:ref}`prop-boolean-completion-map-order`(2) there are strengthenings $q$ and $r$ of $p$ with
$e(q)\leq b$ and $e(r)\leq c$. As they are compatible, $0\neq e(q)\wedge e(r)\leq b\wedge c$. So
$e(p)$ is an atom by {prf:ref}`prop-boolean-atoms`(1).

(2) If $b$ is an atom, there is $p\in P$ with $0\neq e(p)\leq b$, and $e(p)=b$.

(3) By (1) and (2), $B$ has an atom if and only if there is a condition $p$ such that any two
strengthenings of $p$ are compatible.

(4) Let $B$ be atomic and $q\in P$. There is an atom $a\leq e(q)$, and by
{prf:ref}`prop-boolean-completion-map-order`(2) there is a strengthening $p$ of $q$ with
$e(p)\leq a$. Then $e(p)=a$, and (1) applies to $p$. Conversely, let $b\in B$ be nonzero, and let
$q\in P$ with $e(q)\leq b$. If $p$ is a strengthening of $q$ as in the condition, then $e(p)$ is an
atom by (1), and $e(p)\leq b$.
:::

:::{prf:example} Finite partial functions
:label: ex-boolean-completion-atoms

Let $J$ be a set with at least two elements.

1. If $I$ is infinite, every Boolean completion of $\operatorname{Fn}(I,J)$ is atomless. Indeed, for a
   condition $p$ let $i\in I\setminus\operatorname{dom}(p)$, and let $j$ and $j'$ be distinct elements
   of $J$. The strengthenings $p\cup\{(i,j)\}$ and $p\cup\{(i,j')\}$ of $p$ are incompatible. So the
   complete Boolean algebra of the regular open subsets of $J^I$ is atomless, by
   {prf:ref}`ex-regular-open-completion`(3).
1. If $I$ is finite, every Boolean completion of $\operatorname{Fn}(I,J)$ is atomic: every condition
   has a strengthening with the domain $I$, whose only strengthening is itself.

The condition in {prf:ref}`thm-boolean-completion-atoms`(3) is also the hypothesis of
{prf:ref}`prop-no-filter-all-dense`. So, if the Boolean completions of $P$ are atomless, no filter
on $P$ meets every dense subset of $P$.
:::

% history

Jech credits the existence of the completion of a Boolean algebra
({prf:ref}`cor-completion-nonzero-elements`) to Stone (Historical Notes to Chapter 7, p. 89 of
{cite}`Jech2003`). Stone's paper of 1936 calls an ideal of a Boolean algebra normal if it is equal
to $\mathfrak{a}''$, where $\mathfrak{a}'$ is the ideal of the elements that are disjoint from all
elements of the ideal $\mathfrak{a}$. The normal ideals form a Boolean algebra with sums and
products of arbitrary families, and the normal ideals of this new Boolean algebra are all principal
(Theorem 29 of {cite}`Stone1936Representations`). The principal ideals of the given algebra form a
subalgebra of the algebra of its normal ideals, and this subalgebra is isomorphic to the given
algebra (Theorem 31 of {cite}`Stone1936Representations`). In 1937 Stone showed that the normal
ideals correspond to the regular open sets of the space that represents the algebra (Theorem 5 of
{cite}`Stone1937`). In the same year MacNeille extended to partially ordered sets the method by
which Dedekind had constructed the real numbers from the rational numbers (p. 219 of
{cite}`GivantHalmos2009`). He proved that the extension of a Boolean algebra by cuts is a complete
Boolean algebra, and that every partially ordered set can be extended to a complete Boolean algebra
(Theorems 11.13 and 13.19 of {cite}`MacNeille1937`). Givant and Halmos credit the existence of the
completion of a Boolean algebra to MacNeille and, independently, to Tarski (p. 215 of
{cite}`GivantHalmos2009`). Sikorski proved in 1950 that the minimal extensions of a Boolean algebra
are the complete Boolean algebras that contain a copy of it as a dense subalgebra, and that they are
all isomorphic; for this he refers to MacNeille (Theorem 3.6, p. 36 of {cite}`Sikorski1950`).

Complete Boolean algebras came into the theory of forcing after Solovay had observed that the
forcing relation can be viewed as an assignment of Boolean values to formulas. The Boolean-valued
form of the method was worked out by Scott, Solovay, and Vopěnka; Vopěnka had used the open sets of
a topological space as conditions before (Historical Notes to Chapter 14, p. 224 of
{cite}`Jech2003`).

The construction by regular cuts is the one in Jech's book, where it is carried out for Boolean
algebras and for separative partially ordered sets (Theorems 7.13 and 14.10 of {cite}`Jech2003`);
the general case follows there by way of the separative quotient (Lemma 14.11 and Corollary 14.12 of
{cite}`Jech2003`). Kunen uses the regular open sets of the topology in which the open sets are the
lower sets of the forcing notion (Lemma II.3.3 of {cite}`Kunen1980`; Lemma III.4.8 of
{cite}`Kunen2011`). By {prf:ref}`prop-pseudocomplement-lower-sets` these are the same sets.
Grigorieff's paper of 1975 recalls, without proofs, that the separative ordered sets are those that
are isomorphic to a dense subset of a complete Boolean algebra, which is unique up to isomorphism
and can be taken to consist of the regular open sets, and it contains the separative quotient (§2.2,
p. 453 of {cite}`Grigorieff1975`). Koppelberg proves the existence of the completion, also by
regular open sets, and its uniqueness for all partially ordered sets (Theorems 4.13 and 4.14 of
{cite}`Koppelberg1989`). Jech and Kunen define separative forcing notions for partially ordered sets
only (Definition 14.8 of {cite}`Jech2003`; Definition III.4.10 of {cite}`Kunen2011`). Fremlin works
with preordered sets, as this page does; his book contains the separative preordered sets and the
isomorphism of {prf:ref}`thm-boolean-completion-unique`(2) (511B(k), p. 14, and 514S, p. 47 of
{cite}`Fremlin2008`).

The atoms of a Boolean algebra are in Peirce's paper of 1880, where an individual is a term that is
not $0$ and that contains no term smaller than itself but $0$ (p. 43 of {cite}`Peirce1880`).
Schröder uses the same word in his lectures of 1891, and proves that Peirce's definition is equivalent
to two others (§47, pp. 320–328 of {cite}`Schroeder1891`). Tarski's paper of 1935 refers to
Schröder, speaks of atom elements, and proves that a complete Boolean algebra is atomic if and only
if every element is the sum of the atoms below it (pp. 191–194 of {cite}`Tarski1935Boole`). For the
completion of a Boolean algebra, Givant and Halmos credit to Tarski the theorem that it is atomic if
and only if the given algebra is atomic (Chapter 25, Exercise 3 of {cite}`GivantHalmos2009`). Erdős
and Tarski studied in 1943 the cardinalities of the sets of pairwise disjoint elements of a
partially ordered set, which are the antichains of this page (pp. 316–317 of
{cite}`ErdosTarski1943`).

% formalisation-note

The results on regular cuts, completion maps, antichains, and atoms are formalised in Tau Ceti by
the Tau Ceti contributors, in the file `RegularCompletion.lean` of the folder
`TauCeti/SetTheory/Forcing` and in the files `Antichain.lean`, `Atoms.lean`, and `Equivalence.lean`
of its subfolder `RegularCompletion`. The conditions form there an arbitrary preordered set, which
may be empty, and the algebra of the regular cuts is defined as the set of the regular elements of
the frame of lower sets. Atoms and atomic Boolean algebras are defined in Mathlib, in the file
`Mathlib/Order/Atoms.lean` (by Aaron Anderson). Separative forcing notions have no name of their own
in Tau Ceti, where the condition is written out in the theorems that need it. The separative
quotient ({prf:ref}`prop-separative-quotient`), maximal antichains, and the examples are not
formalised.
