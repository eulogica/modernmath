(sec-forcing-equivalence)=
# Equivalent forcing notions

Two forcing notions are forcing equivalent if their Boolean completions are isomorphic. For example,
let $I$ and $J$ be sets with $J\neq\emptyset$, and give $J^I$ the product of the discrete
topologies: the finite partial functions from $I$ to $J$, ordered by extension, are forcing
equivalent to the nonempty open subsets of $J^I$, ordered by inclusion.

Equivalent forcing notions can look very different as ordered sets. A forcing notion is equivalent
to each of its dense subsets, and to the set of the nonzero elements of exactly one complete Boolean
algebra, up to isomorphism. The properties of a forcing notion that can be expressed in its
completion are the same for equivalent forcing notions. This holds for the four chain conditions.
The distributivity of a forcing notion always gives a distributive law in the completion. The
converse holds for separative forcing notions, but not in general: a forcing notion that is not
countably distributive can be equivalent to a set with one element.

This page contains:

- [](#sec-forcing-equivalence-characterisations): the definition, characterisations by completion maps
  and dense embeddings, and examples;
- [](#sec-induced-completion-isomorphisms): the isomorphism of completions that a dense embedding
  induces;
- [](#sec-trivial-forcing): the forcing notions whose completion has only two elements;
- [](#sec-chain-conditions-completion): chain conditions in the completion;
- [](#sec-distributive-laws-completion): distributive laws in the completion.

Forcing notions, dense sets, and dense embeddings are as in {prf:ref}`def-forcing-notion`,
{prf:ref}`def-dense-set-conditions`, and {prf:ref}`def-forcing-dense-embedding`; the stronger
conditions are the smaller ones. Completion maps and Boolean completions are as in
{prf:ref}`def-boolean-completion-map`, and $\operatorname{RO}(P)$ with the canonical map $e_P$ is
the Boolean completion of $P$ by regular cuts ({prf:ref}`def-regular-cut`).

(sec-forcing-equivalence-characterisations)=
## Forcing equivalence

:::{prf:definition} Forcing equivalent
:label: def-forcing-equivalent

Two forcing notions $P$ and $Q$ are *forcing equivalent* if the Boolean algebras
$\operatorname{RO}(P)$ and $\operatorname{RO}(Q)$ are isomorphic.
:::

This is an equivalence relation, because isomorphisms can be inverted and composed. Such forcing
notions are also called strongly forcing equivalent, and condition (4) of
{prf:ref}`thm-forcing-equivalence-characterisations` is then used as the definition.

:::{prf:lemma} Composition of completion maps
:label: lem-completion-map-composition

Let $P$ and $Q$ be forcing notions, and let $B$ and $C$ be Boolean algebras.

1. If $f\colon P\to Q$ is a dense embedding and $e\colon Q\to B$ is a completion map, then
   $e\circ f\colon P\to B$ is a completion map.
1. If $e\colon P\to B$ is a completion map and $\varphi\colon B\to C$ is an isomorphism of Boolean
   algebras, then $\varphi\circ e\colon P\to C$ is a completion map.
:::

:::{prf:proof}
(1) The map $e\circ f$ is order-preserving, and its values are not $0$. If
$e(f(p))\wedge e(f(q))\neq0$, then $f(p)$ and $f(q)$ are compatible, and so are $p$ and $q$, because
$f$ reflects compatibility. For $b\neq0$ in $B$ there is $q\in Q$ with $e(q)\leq b$, and there is
$p\in P$ with $f(p)\leq q$. Then $e(f(p))\leq e(q)\leq b$.

(2) The isomorphism $\varphi$ preserves and reflects the order, meets, and $0$. For $c\neq0$ in $C$
there is $p\in P$ with $e(p)\leq\varphi^{-1}(c)$, that is, $\varphi(e(p))\leq c$.
:::

:::{prf:theorem} Characterisations of forcing equivalence
:label: thm-forcing-equivalence-characterisations

Let $P$ and $Q$ be forcing notions. The following conditions are equivalent.

1. $P$ and $Q$ are forcing equivalent.
1. There is a completion map from $P$ to $\operatorname{RO}(Q)$.
1. There are a complete Boolean algebra $B$ and completion maps $P\to B$ and $Q\to B$.
1. There are a forcing notion $R$ and dense embeddings $P\to R$ and $Q\to R$.

Moreover, let $B$ be a Boolean completion of $P$ and $C$ a Boolean completion of $Q$. Then $P$ and
$Q$ are forcing equivalent if and only if $B$ and $C$ are isomorphic.
:::

:::{prf:proof}
If $\varphi\colon\operatorname{RO}(P)\to\operatorname{RO}(Q)$ is an isomorphism, then
$\varphi\circ e_P$ is a completion map by {prf:ref}`lem-completion-map-composition`(2) and
{prf:ref}`thm-boolean-completion-unique`(1). So (1) implies (2). If (2) holds, then (3) holds with
$B=\operatorname{RO}(Q)$ and the canonical map $e_Q$. If (3) holds, the two completion maps are
dense embeddings into the forcing notion $R=B\setminus\{0\}$, and (4) holds. Let $f\colon P\to R$
and $g\colon Q\to R$ be dense embeddings. By {prf:ref}`lem-completion-map-composition`(1),
$e_R\circ f$ and $e_R\circ g$ are completion maps to $\operatorname{RO}(R)$. So
{prf:ref}`thm-boolean-completion-unique`(2) gives isomorphisms
$\operatorname{RO}(P)\cong\operatorname{RO}(R)\cong\operatorname{RO}(Q)$, and (4) implies (1). The
last assertion holds because $B\cong\operatorname{RO}(P)$ and $C\cong\operatorname{RO}(Q)$ by the
same theorem.
:::

:::{prf:proposition} Examples of forcing equivalence
:label: prop-forcing-equivalence-examples

Let $P$ and $Q$ be forcing notions.

1. If there is a dense embedding $P\to Q$, then $P$ and $Q$ are forcing equivalent. In particular,
   isomorphic forcing notions are forcing equivalent, and a dense subset of $Q$ with the induced order
   is forcing equivalent to $Q$.
1. If there are a forcing notion $S$ and dense embeddings $S\to P$ and $S\to Q$, then $P$ and $Q$ are
   forcing equivalent.
1. If $P\to B$ is a completion map to a Boolean algebra $B$, then $P$ is forcing equivalent to the
   forcing notion $B\setminus\{0\}$. In particular, $P$ is forcing equivalent to
   $\operatorname{RO}(P)\setminus\{\emptyset\}$.
1. $P$ is forcing equivalent to its separative quotient, and to the forcing notion that is obtained
   from $P$ by adding a new condition that is weaker than all conditions in $P$.
:::

:::{prf:proof}
(1) A dense embedding $P\to Q$ and the identity map of $Q$ are dense embeddings into $Q$, so
{prf:ref}`thm-forcing-equivalence-characterisations`(4) holds. Isomorphisms and the inclusions of
dense subsets are dense embeddings by {prf:ref}`prop-forcing-dense-embeddings`(1).

(2) By (1), $P$ and $Q$ are forcing equivalent to $S$.

(3) A completion map is a dense embedding into $B\setminus\{0\}$, so this follows from (1). The
canonical map $e_P$ is a completion map by {prf:ref}`thm-boolean-completion-unique`(1).

(4) The map $P\to P_{\mathrm{sep}}$ is a dense embedding by {prf:ref}`prop-separative-quotient`(1).
Let $P\cup\{1\}$ be obtained from $P$ by adding the weakest condition $1$. As $P$ is nonempty and
every condition in $P$ is stronger than $1$, $P$ is dense in $P\cup\{1\}$, and (1) applies.
:::

:::{prf:corollary} Complete Boolean algebras as forcing notions
:label: cor-forcing-equivalence-boolean-algebras

Let $B$ and $C$ be complete Boolean algebras in which $0\neq1$. The forcing notions
$B\setminus\{0\}$ and $C\setminus\{0\}$ are forcing equivalent if and only if $B$ and $C$ are
isomorphic. So every forcing notion is forcing equivalent to $B\setminus\{0\}$ for a complete
Boolean algebra $B$, which is unique up to isomorphism.
:::

:::{prf:proof}
By {prf:ref}`cor-completion-nonzero-elements`(1), $B$ and $C$ are Boolean completions of
$B\setminus\{0\}$ and $C\setminus\{0\}$. So the first assertion is the last one of
{prf:ref}`thm-forcing-equivalence-characterisations`. The second follows with
{prf:ref}`prop-forcing-equivalence-examples`(3).
:::

:::{prf:example} Finite partial functions and open sets
:label: ex-forcing-equivalence-open-sets

Let $I$ and $J$ be sets with $J\neq\emptyset$, and give $J^I$ the product topology for the discrete
topology on $J$. The following forcing notions are forcing equivalent, because each of them has the
complete Boolean algebra of the regular open subsets of $J^I$ as a Boolean completion, by
{prf:ref}`ex-regular-open-completion`:

1. the finite partial functions $\operatorname{Fn}(I,J)$;
1. the nonempty open subsets of $J^I$, ordered by inclusion;
1. the nonempty elements of any base of the topology of $J^I$, ordered by inclusion.
:::

(sec-induced-completion-isomorphisms)=
## Induced isomorphisms of completions

:::{prf:theorem} Induced isomorphisms
:label: thm-induced-completion-isomorphism

Let $f\colon P\to Q$ be a dense embedding of forcing notions, and let $B$ with the map $e$ be a
Boolean completion of $P$ and $C$ with the map $e'$ a Boolean completion of $Q$.

1. There is exactly one isomorphism of Boolean algebras $f_*\colon B\to C$ with $f_*(e(p))=e'(f(p))$
   for every $p\in P$.
1. The identity map of $P$ induces the identity map of $B$. If $g\colon Q\to R$ is a dense embedding
   and $D$ is a Boolean completion of $R$, then $g\circ f$ is a dense embedding and
   $(g\circ f)_*=g_*\circ f_*$.
1. Every automorphism $f$ of the preordered set $P$ extends in this way to an automorphism $f_*$ of
   $B$, and $f\mapsto f_*$ is a homomorphism from the group of the automorphisms of $P$ to the group of
   the automorphisms of $B$. It is injective if $P$ is separative and partially ordered.
:::

:::{prf:proof}
(1) By {prf:ref}`lem-completion-map-composition`(1), $e'\circ f$ is a completion map from $P$ to
$C$. So the assertion is {prf:ref}`thm-boolean-completion-unique`(3) for the completion maps $e$ and
$e'\circ f$.

(2) The first assertion follows from the uniqueness in (1). The map $g\circ f$ preserves the order
and reflects compatibility. For $r\in R$ there are $q\in Q$ with $g(q)\leq r$ and $p\in P$ with
$f(p)\leq q$, so $g(f(p))\leq r$. Let $e''$ be the completion map of $R$. Then
$g_*(f_*(e(p)))=g_*(e'(f(p)))=e''(g(f(p)))$ for every $p\in P$, and the uniqueness in (1) gives
$g_*\circ f_*=(g\circ f)_*$.

(3) An automorphism of $P$ is a dense embedding by {prf:ref}`prop-forcing-dense-embeddings`(1), so
$f_*$ is defined, with $C=B$ and $e'=e$, and (2) shows that $f\mapsto f_*$ is a homomorphism. If
$f_*$ is the identity map, then $e(f(p))=e(p)$ for every $p\in P$. If $P$ is separative, then
$f(p)\leq p$ and $p\leq f(p)$ by {prf:ref}`prop-boolean-completion-map-order`(4), and if $P$ is
moreover partially ordered, then $f(p)=p$.
:::

(sec-trivial-forcing)=
## Trivial forcing notions

:::{prf:proposition} Forcing notions with the two-element completion
:label: prop-trivial-forcing

Let $P$ be a forcing notion with a Boolean completion $B$. The following conditions are equivalent.

1. Any two conditions in $P$ are compatible.
1. $B$ has exactly two elements, $0$ and $1$.
1. $P$ is forcing equivalent to a forcing notion with exactly one element.
:::

:::{prf:proof}
Let $e\colon P\to B$ be the completion map. As $P$ is nonempty, $0\neq1$ in $B$. Suppose that (1)
holds, and let $b\in B$ with $b\neq0$. There is $q\in P$ with $e(q)\leq b$. For every $r\in P$, all
strengthenings of $r$ are compatible with $q$, so $e(r)\leq e(q)$ by
{prf:ref}`prop-boolean-completion-map-order`(4). By {prf:ref}`prop-boolean-completion-map-order`(5),
$1$ is the supremum of $\{e(r):r\in P\}$, so $1\leq e(q)\leq b$. Hence (2) holds. If (2) holds, then
$B\setminus\{0\}=\{1\}$, and (3) holds by {prf:ref}`prop-forcing-equivalence-examples`(3). Finally,
let $P$ be forcing equivalent to $\{x\}$. The Boolean algebra $\{0,1\}$ is a Boolean completion of
its set of nonzero elements, which is isomorphic to $\{x\}$, by
{prf:ref}`cor-completion-nonzero-elements`(1). So $B$ is isomorphic to $\{0,1\}$ by
{prf:ref}`thm-forcing-equivalence-characterisations`. Then $e(p)=1$ for every $p\in P$, so
$e(p)\wedge e(q)\neq0$ for all $p,q\in P$, and (1) holds.
:::

For example, every nonempty linearly ordered set is forcing equivalent to a set with one element.
This includes the set $\mathbb{N}$ in which larger numbers are stronger.

(sec-chain-conditions-completion)=
## Chain conditions

:::{prf:theorem} Chain conditions and Boolean completions
:label: thm-chain-conditions-completion

Let $P$ be a forcing notion.

1. Let $P\to B$ be a completion map to a Boolean algebra $B$. Then $P$ satisfies the countable chain
   condition if and only if $B\setminus\{0\}$ does. The same holds for the Knaster property, for being
   $\sigma$-linked, and for being $\sigma$-centred.
1. If $P$ and $Q$ are forcing equivalent, then $P$ has any of these four properties if and only if $Q$
   has it.
:::

:::{prf:proof}
(1) A completion map is a dense embedding into $B\setminus\{0\}$, so this is
{prf:ref}`thm-chain-conditions-dense-embeddings`(3).

(2) By {prf:ref}`thm-forcing-equivalence-characterisations` there are a forcing notion $R$ and dense
embeddings $P\to R$ and $Q\to R$. By {prf:ref}`thm-chain-conditions-dense-embeddings`(3), $P$ and
$Q$ have the same ones of the four properties as $R$.
:::

(sec-distributive-laws-completion)=
## Distributive laws

:::{prf:definition} Distributive law
:label: def-distributive-law

Let $B$ be a complete lattice and $\kappa$ a cardinal. $B$ satisfies the *$<\kappa$-distributive
law* if for every set $I$ with $|I|<\kappa$ and every family $(S_i)_{i\in I}$ of subsets of $B$
$$
\bigwedge_{i\in I}\bigvee S_i=\bigvee_{f\in\prod_{i\in I}S_i}\ \bigwedge_{i\in I}f(i).
$$
:::

:::{prf:proposition} Basic facts on distributive laws
:label: prop-distributive-law-basic

Let $B$ be a complete lattice and $\kappa$ a cardinal.

1. For every family $(S_i)_{i\in I}$ of subsets of $B$, the right-hand side of the equation in
   {prf:ref}`def-distributive-law` is at most the left-hand side.
1. If $B$ satisfies the $<\kappa$-distributive law and $\lambda\leq\kappa$ is a cardinal, then $B$
   satisfies the $<\lambda$-distributive law.
1. Let $B$ satisfy the $<\kappa$-distributive law, let $I$ be a set with $|I|<\kappa$, and for every
   $i\in I$ let $(b_{i,j})_{j\in J_i}$ be a family in $B$. Then
   $$
   \bigwedge_{i\in I}\bigvee_{j\in J_i}b_{i,j}=\bigvee_{g\in\prod_{i\in I}J_i}\ \bigwedge_{i\in I}b_{i,g(i)}.
   $$
1. The Boolean algebra of all subsets of a set $X$ satisfies the $<\kappa$-distributive law for every
   cardinal $\kappa$.
:::

:::{prf:proof}
(1) For $f\in\prod_{i\in I}S_i$ and $k\in I$, $\bigwedge_{i\in I}f(i)\leq f(k)\leq\bigvee S_k$.

(2) If $|I|<\lambda$, then $|I|<\kappa$.

(3) As in (1), the right-hand side is at most the left-hand side. Let $S_i=\{b_{i,j}:j\in J_i\}$.
For $f\in\prod_{i\in I}S_i$ choose $g(i)\in J_i$ with $f(i)=b_{i,g(i)}$ for every $i\in I$. Then
$\bigwedge_{i\in I}f(i)=\bigwedge_{i\in I}b_{i,g(i)}$ lies below the right-hand side, and the
$<\kappa$-distributive law for the sets $S_i$ gives the assertion.

(4) Let $S_i$ be a set of subsets of $X$ for every $i\in I$, and let $x$ belong to the union of
$S_i$ for every $i\in I$. Choose $f(i)\in S_i$ with $x\in f(i)$. Then $x\in\bigcap_{i\in I}f(i)$.
With (1) this proves the equation.
:::

:::{prf:theorem} Distributive forcing notions and the distributive law
:label: thm-distributive-law-completion

Let $B$ be a Boolean completion of a forcing notion $P$, and let $\kappa$ be a cardinal.

1. If $P$ is $<\kappa$-distributive, then $B$ satisfies the $<\kappa$-distributive law.
1. If $P$ is separative and $B$ satisfies the $<\kappa$-distributive law, then $P$ is
   $<\kappa$-distributive.
1. Let $C$ be a complete Boolean algebra with $0\neq1$. The forcing notion $C\setminus\{0\}$ is
   $<\kappa$-distributive if and only if $C$ satisfies the $<\kappa$-distributive law.
:::

:::{prf:proof}
Let $e\colon P\to B$ be the completion map.

(1) Let $|I|<\kappa$, let $(S_i)_{i\in I}$ be a family of subsets of $B$, and let $a$ and $c$ be the
left-hand side and the right-hand side of the equation. By
{prf:ref}`prop-distributive-law-basic`(1), $c\leq a$. To prove $a\leq c$ it is enough, by
{prf:ref}`prop-boolean-completion-map-order`(5), to show that $e(p)\leq c$ for every $p\in P$ with
$e(p)\leq a$. For $i\in I$ let $D_i$ be the set of the conditions $r$ such that $e(r)\leq s$ for
some $s\in S_i$, or $e(r)\wedge\bigvee S_i=0$. It is a lower set. It is dense: if
$e(r)\wedge\bigvee S_i\neq0$, then $e(r)\wedge s\neq0$ for some $s\in S_i$ by
{prf:ref}`prop-heyting-adjunction`(3), and $r$ has a strengthening $r'$ with $e(r')\leq s$ by
{prf:ref}`prop-boolean-completion-map-order`(2). So $\bigcap_{i\in I}D_i$ is dense. Let $q$ be a
strengthening of $p$. It has a strengthening $r\in\bigcap_{i\in I}D_i$. For every $i\in I$ we have
$0\neq e(r)\leq a\leq\bigvee S_i$, so we can choose $f(i)\in S_i$ with $e(r)\leq f(i)$. Hence
$e(r)\leq\bigwedge_{i\in I}f(i)\leq c$. By {prf:ref}`prop-boolean-completion-map-order`(3),
$e(p)\leq c$.

(2) Let $|I|<\kappa$, let $(D_i)_{i\in I}$ be a family of dense lower sets in $P$, and let $p\in P$.
Let $S_i=\{e(d):d\in D_i\}$. The dense set $D_i$ is predense by {prf:ref}`prop-predense-sets`(1), so
$\bigvee S_i=1$ by {prf:ref}`prop-boolean-completion-antichains`(2). By the distributive law, the
elements $\bigwedge_{i\in I}f(i)$ with $f\in\prod_{i\in I}S_i$ have the supremum $1$. So
$e(p)\wedge\bigwedge_{i\in I}f(i)\neq0$ for some $f$, by {prf:ref}`prop-heyting-adjunction`(3), and
$p$ has a strengthening $r$ with $e(r)\leq\bigwedge_{i\in I}f(i)$. For $i\in I$ let $d_i\in D_i$
with $f(i)=e(d_i)$. Then $e(r)\leq e(d_i)$, so $r\leq d_i$, because $P$ is separative
({prf:ref}`prop-boolean-completion-map-order`(4)), and $r\in D_i$. So $r\in\bigcap_{i\in I}D_i$.

(3) By {prf:ref}`cor-completion-nonzero-elements`(1), $C$ is a Boolean completion of
$C\setminus\{0\}$, which is separative by {prf:ref}`ex-separative-forcing`(1). So (1) and (2) apply.
:::

Every forcing notion is $<\aleph_0$-distributive, so every complete Boolean algebra satisfies the
$<\aleph_0$-distributive law, by part (3) if $0\neq1$. The theorem is of interest for uncountable
$\kappa$.

:::{prf:corollary} Distributivity of equivalent forcing notions
:label: cor-distributive-forcing-equivalence

Let $P$ and $Q$ be forcing equivalent forcing notions, and let $\kappa$ be a cardinal. If $P$ is
$<\kappa$-distributive and $Q$ is separative, then $Q$ is $<\kappa$-distributive. In particular, if
$P$ and $Q$ are separative, then $P$ is $<\kappa$-distributive if and only if $Q$ is.
:::

:::{prf:proof}
By {prf:ref}`thm-distributive-law-completion`(1), $\operatorname{RO}(P)$ satisfies the
$<\kappa$-distributive law, and so does the isomorphic Boolean algebra $\operatorname{RO}(Q)$.
{prf:ref}`thm-distributive-law-completion`(2) applies to $Q$.
:::

:::{prf:example} Distributivity without separativity
:label: ex-distributivity-not-separative

Let $P$ be the set $\mathbb{N}$ in which larger numbers are stronger. Any two conditions are
compatible, so $P$ is forcing equivalent to a set with one element, and its Boolean completion is
$\{0,1\}$ by {prf:ref}`prop-trivial-forcing`. This Boolean algebra is isomorphic to the algebra of
all subsets of a set with one element, so it satisfies the $<\kappa$-distributive law for every
cardinal $\kappa$ by {prf:ref}`prop-distributive-law-basic`(4). But $P$ is not countably
distributive ({prf:ref}`ex-not-distributive`(1)). So the hypothesis that $P$ is separative cannot be
omitted in {prf:ref}`thm-distributive-law-completion`(2), and the hypothesis on $Q$ cannot be
omitted in {prf:ref}`cor-distributive-forcing-equivalence`.
:::

% history

The definition of forcing equivalence by isomorphic completions agrees with that in Kunen's book of
2011, where two forcing notions are called strongly forcing equivalent if both have dense embeddings
into a third (Definition IV.4.25 of {cite}`Kunen2011`). Kunen states, as easy consequences of the
definition of the completion, that this holds if and only if the completions are isomorphic, and
that it follows from the existence of dense embeddings of a common forcing notion into both (Lemma
IV.4.26 of {cite}`Kunen2011`). Under the axiom $\diamondsuit$ the converse of the last implication
fails for two dense subsets of a Suslin tree (Exercise IV.4.27 of {cite}`Kunen2011`). There are also
weaker notions of equivalence, which compare only the generic extensions (p. 279 of
{cite}`Kunen2011`). In this weaker sense Kunen's book of 1980 treats the dense embeddings (Theorem
VII.7.11, pp. 221–222 of {cite}`Kunen1980`). That a forcing notion and its Boolean completion produce the same generic
extensions is shown in Jech's book (p. 206 of {cite}`Jech2003`). Jech also extends the automorphisms
of a separative forcing notion to its Boolean completion (p. 221 of {cite}`Jech2003`), which
Grigorieff's paper of 1975 states for every ordered set (§3.3, p. 459 of {cite}`Grigorieff1975`).

Erdős and Tarski introduced in 1943, in a problem about the representation of Boolean algebras by
fields of sets, the distributive law for fewer than $\kappa$ factors, each of which is the supremum
of fewer than $\kappa$ elements (Problem 1, pp. 326–327 of {cite}`ErdosTarski1943`), and Pierce
credits the notion to them (footnote 1, p. 983 of {cite}`Pierce1957`). Smith and Tarski studied in
1957 the law for $\alpha$ factors with $\beta$ terms each (Definition 2.1, p. 233 of
{cite}`SmithTarski1957`). In {prf:ref}`def-distributive-law`, as in Jech's book, the sets $S_i$ can
be arbitrarily large, so the law is formally stronger. For unions and intersections of sets, with
any number of factors, the law is in Hausdorff's book of 1914 ((11), pp. 41–42 of
{cite}`Hausdorff1914`). The law for any number of factors is called complete distributivity in the
book of Givant and Halmos, where the algebra of all subsets of a set is an example (p. 49 and p. 122
of {cite}`GivantHalmos2009`). Pierce characterised the law for at most $\alpha$ factors with at most
$\alpha$ terms each by common refinements of coverings of the unit element with at most $\alpha$
elements (Proposition 3.2 of {cite}`Pierce1957`). Jech proves that a complete Boolean algebra
satisfies the law for $\kappa$ factors if and only if the intersection of any $\kappa$ open dense
subsets is open and dense (Lemma 7.16 of {cite}`Jech2003`). This is
{prf:ref}`thm-distributive-law-completion`(3), up to the bound for the number of factors.

% formalisation-note

The general results on this page are formalised in Tau Ceti by the Tau Ceti contributors, in the
files `Equivalence.lean` and `Invariance.lean` of the folder
`TauCeti/SetTheory/Forcing/RegularCompletion`, and in the file `Distributive.lean` of the folder
`TauCeti/SetTheory/Forcing`. The conditions form there an arbitrary preordered set, which may be
empty, and forcing equivalence is defined by an order isomorphism of the algebras of regular cuts.
The induced isomorphisms of {prf:ref}`thm-induced-completion-isomorphism` are formalised for
isomorphisms of the forcing notions, not for dense embeddings. The separative quotient and
{prf:ref}`ex-forcing-equivalence-open-sets` are not formalised.
