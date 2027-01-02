(sec-weakly-homogeneous-forcing)=
# Weakly homogeneous forcing notions

A forcing notion is weakly homogeneous if its automorphisms can move every condition to a condition
that is compatible with any other given one. Then no single condition can carry information about a
statement that does not mention the conditions: the Boolean value of such a statement is $0$ or $1$.
This zero-one law is proved here for all formulas of set theory whose parameters are not moved by
the automorphisms, for example canonical names of sets. The forcing notion of the finite partial
functions between two sets is weakly homogeneous.

This page contains:

- [](#sec-weak-homogeneity): weakly homogeneous forcing notions, and the finite partial functions;
- [](#sec-fixed-elements-completion): the elements of the completion that are fixed by all
  automorphisms;
- [](#sec-zero-one-law-values): the action of the automorphisms on Boolean values, and the zero-one
  law.

On this page $e\colon P\to B$ is a completion map from a forcing notion $P$ to a complete Boolean
algebra $B$. An *automorphism* of $P$ is a bijection $f\colon P\to P$ such that $p\leq q$ if and
only if $f(p)\leq f(q)$. The automorphisms of $P$ form the group $\operatorname{Aut}(P)$. For
$f\in\operatorname{Aut}(P)$ let $\bar{f}$ be the induced automorphism of $B$, that is, the only
automorphism of $B$ with $\bar{f}(e(p))=e(f(p))$ for every $p\in P$; it is written $f_*$ in
{prf:ref}`thm-induced-completion-isomorphism`. On this page $f_*(\sigma)$ is the image of a $P$-name
$\sigma$ ({prf:ref}`def-image-forcing-name`), $\bar{f}_*(x)$ is the image of a $B$-name $x$
({prf:ref}`def-image-name`), and $\widehat{\sigma}$ is the translation of $\sigma$
({prf:ref}`def-translated-forcing-name`). Formulas are formulas of the language $L_\in$ of set
theory, and their values are as in {prf:ref}`def-boolean-value-formula`.

(sec-weak-homogeneity)=
## Weak homogeneity

:::{prf:definition} Weakly homogeneous forcing notion
:label: def-weakly-homogeneous-forcing

A forcing notion $P$ is *weakly homogeneous* if for all $p,q\in P$ there is an automorphism $f$ of
$P$ such that $f(p)$ and $q$ are compatible. Such forcing notions are also called *almost
homogeneous*.
:::

:::{prf:proposition} Orbits of conditions
:label: prop-weakly-homogeneous-orbits

Let $P$ be a forcing notion.

1. $P$ is weakly homogeneous if and only if for every $p\in P$ the orbit
   $\{f(p):f\in\operatorname{Aut}(P)\}$ is predense in $P$.
1. If any two conditions in $P$ are compatible, then $P$ is weakly homogeneous.
:::

:::{prf:proof}
(1) The orbit of $p$ is predense if and only if every $q\in P$ is compatible with $f(p)$ for some
$f\in\operatorname{Aut}(P)$.

(2) Take the identity map for $f$.
:::

:::{prf:proposition} Finite partial functions
:label: prop-partial-functions-homogeneous

For all sets $I$ and $J$ the forcing notion $\operatorname{Fn}(I,J)$ is weakly homogeneous.
:::

:::{prf:proof}
Let $p,q\in\operatorname{Fn}(I,J)$. For $i\in\operatorname{dom}(p)\cap\operatorname{dom}(q)$ let
$\pi_i\colon J\to J$ be the bijection that exchanges $p(i)$ and $q(i)$ and fixes all other elements
of $J$. For all other $i\in I$ let $\pi_i$ be the identity map of $J$. For
$r\in\operatorname{Fn}(I,J)$ let $f(r)$ be the function with the domain $\operatorname{dom}(r)$ and
$f(r)(i)=\pi_i(r(i))$. Since $\pi_i\circ\pi_i$ is the identity map for every $i$, $f(f(r))=r$ for
every $r$, so $f$ is bijective. If $r'$ extends $r$, then $f(r')$ extends $f(r)$, and the converse
follows by applying $f$ again. So $f$ is an automorphism. For
$i\in\operatorname{dom}(p)\cap\operatorname{dom}(q)$, $f(p)(i)=\pi_i(p(i))=q(i)$. So $f(p)$ and $q$
agree where both are defined, and they are compatible by
{prf:ref}`prop-compatible-partial-functions`.
:::

(sec-fixed-elements-completion)=
## Fixed elements of the completion

:::{prf:theorem} Weak homogeneity in the completion
:label: thm-weak-homogeneity-completion

The forcing notion $P$ is weakly homogeneous if and only if $0$ and $1$ are the only elements
$b\in B$ with $\bar{f}(b)=b$ for every $f\in\operatorname{Aut}(P)$.
:::

:::{prf:proof}
Let $P$ be weakly homogeneous, and suppose that $b\in B$ is fixed by all automorphisms $\bar{f}$ and
that $b\neq0$ and $b\neq1$. There are $p,q\in P$ with $e(p)\leq b$ and $e(q)\leq\neg b$. Let $f$ be
an automorphism of $P$ such that $f(p)$ and $q$ are compatible. Then
$e(f(p))=\bar{f}(e(p))\leq\bar{f}(b)=b$. So $e(f(p))\wedge e(q)\leq b\wedge\neg b=0$, which
contradicts {prf:ref}`prop-boolean-completion-map-order`(1).

Conversely, suppose that $0$ and $1$ are the only fixed elements, and let $p\in P$. Let
$b=\bigvee\{e(f(p)):f\in\operatorname{Aut}(P)\}$. For $g\in\operatorname{Aut}(P)$ the automorphism
$\bar{g}$ preserves suprema, so $\bar{g}(b)=\bigvee\{e(g(f(p))):f\in\operatorname{Aut}(P)\}=b$. As
$b\geq e(p)\neq0$, it follows that $b=1$. By {prf:ref}`prop-boolean-completion-antichains`(2) the
orbit of $p$ is predense, so $P$ is weakly homogeneous by
{prf:ref}`prop-weakly-homogeneous-orbits`(1).
:::

(sec-zero-one-law-values)=
## The zero-one law for Boolean values

:::{prf:theorem} Automorphisms and values
:label: thm-automorphisms-forcing-values

Let $f$ be an automorphism of $P$. Let $N$ be a class of $P$-names such that $f_*$ maps $N$ onto
$N$, for example the class $V^P$ of all $P$-names, and let
$\widehat{N}=\{\widehat{\sigma}:\sigma\in N\}$. Let $\varphi(x_1,\dots,x_n)$ be a formula, and let
$\sigma_1,\dots,\sigma_n\in N$. Then
$$
\bigl\lVert\varphi\bigl(\widehat{f_*(\sigma_1)},\dots,\widehat{f_*(\sigma_n)}\bigr)\bigr\rVert_{\widehat{N}}=\bar{f}\bigl(\lVert\varphi(\widehat{\sigma_1},\dots,\widehat{\sigma_n})\rVert_{\widehat{N}}\bigr).
$$
So for every $p\in P$,
$$
e(p)\leq\lVert\varphi(\widehat{\sigma_1},\dots,\widehat{\sigma_n})\rVert_{\widehat{N}}\iff e(f(p))\leq\bigl\lVert\varphi\bigl(\widehat{f_*(\sigma_1)},\dots,\widehat{f_*(\sigma_n)}\bigr)\bigr\rVert_{\widehat{N}}.
$$
For $N=V^P$ both statements also hold with the class $V^B$ in the place of $\widehat{N}$.
:::

:::{prf:proof}
The automorphism $f$ is a dense embedding ({prf:ref}`prop-forcing-dense-embeddings`(1)). So
$\widehat{f_*(\sigma)}=\bar{f}_*(\widehat{\sigma})$ for every $P$-name $\sigma$, by
{prf:ref}`prop-translated-names-rules`(4). It follows that $\bar{f}_*(\widehat{N})=\widehat{N}$, and
the formula is {prf:ref}`thm-image-names-formulas` for the homomorphism $\bar{f}$ and the class
$\widehat{N}$. Since $\bar{f}$ is an automorphism of $B$, $e(p)\leq b$ if and only if
$e(f(p))=\bar{f}(e(p))\leq\bar{f}(b)$, for every $b\in B$. This gives the second statement. The map
$f_*$ is a bijection from $V^P$ to itself by {prf:ref}`thm-image-forcing-names`(1), and values over
$\widehat{V^P}$ and over $V^B$ are the same by {prf:ref}`cor-translated-names-adequate`.
:::

:::{prf:theorem} Zero-one law
:label: thm-zero-one-law-forcing

Let $P$ be weakly homogeneous. Let $D$ be a class of $B$-names with $\bar{f}_*(x)\in D$ for every
$x\in D$ and every $f\in\operatorname{Aut}(P)$. Let $\varphi(x_1,\dots,x_n)$ be a formula, and let
$d_1,\dots,d_n\in D$ be such that $\lVert\bar{f}_*(d_i)=d_i\rVert=1$ for every
$f\in\operatorname{Aut}(P)$ and every $i\leq n$. Then $\lVert\varphi(d_1,\dots,d_n)\rVert_D$ is $0$
or $1$.
:::

:::{prf:proof}
Let $f\in\operatorname{Aut}(P)$ and $g=f^{-1}$. By {prf:ref}`thm-induced-completion-isomorphism`(2),
$\bar{g}$ is the inverse of $\bar{f}$, so by {prf:ref}`thm-image-names`(3) every $x\in D$ is the
image under $\bar{f}_*$ of the element $\bar{g}_*(x)$ of $D$. So $\bar{f}_*(D)=D$. By
{prf:ref}`thm-image-names-formulas` and {prf:ref}`prop-change-names-class`, applied to the class $D$
and two assignments,
$$
\bar{f}\bigl(\lVert\varphi(d_1,\dots,d_n)\rVert_D\bigr)=\lVert\varphi(\bar{f}_*(d_1),\dots,\bar{f}_*(d_n))\rVert_D=\lVert\varphi(d_1,\dots,d_n)\rVert_D .
$$
So the value is fixed by all automorphisms $\bar{f}$, and it is $0$ or $1$ by
{prf:ref}`thm-weak-homogeneity-completion`.
:::

:::{prf:corollary} Zero-one law for special parameters
:label: cor-zero-one-law-parameters

Let $P$ be weakly homogeneous, and let $\varphi(x_1,\dots,x_n)$ be a formula.

1. For all sets $a_1,\dots,a_n$ the value $\lVert\varphi(\check{a}_1,\dots,\check{a}_n)\rVert_{V^B}$ is
   $0$ or $1$.
1. Let $N$ be a class of $P$-names with $f_*(\sigma)\in N$ for every $\sigma\in N$ and every
   $f\in\operatorname{Aut}(P)$, let $\widehat{N}=\{\widehat{\sigma}:\sigma\in N\}$, and let
   $\sigma_1,\dots,\sigma_n\in N$ with $f_*(\sigma_i)=\sigma_i$ for every $f\in\operatorname{Aut}(P)$
   and every $i\leq n$. Then
   $\lVert\varphi(\widehat{\sigma_1},\dots,\widehat{\sigma_n})\rVert_{\widehat{N}}$ is $0$ or $1$.
:::

:::{prf:proof}
Apply {prf:ref}`thm-zero-one-law-forcing`. For (1), $\bar{f}_*(\check{a}_i)=\check{a}_i$ by
{prf:ref}`thm-image-names`(2). For (2), $\bar{f}_*(\widehat{\sigma})=\widehat{f_*(\sigma)}$ for
every $P$-name $\sigma$ by {prf:ref}`prop-translated-names-rules`(4) and
{prf:ref}`prop-forcing-dense-embeddings`(1). So $\bar{f}_*$ maps $\widehat{N}$ into itself and fixes
the names $\widehat{\sigma_i}$.
:::

So for a weakly homogeneous forcing notion $P$, if
$e(p)\leq\lVert\varphi(\check{a}_1,\dots,\check{a}_n)\rVert_{V^B}$ holds for one condition $p$, then
it holds for all conditions. The next example shows that this can fail for other forcing notions.

:::{prf:example} Two forcing notions side by side
:label: ex-not-weakly-homogeneous

Let $Q=\operatorname{Fn}(\mathbb{N},\{0,1\})$, let $a\notin Q$, and let $P=Q\cup\{a\}$, with the
order of $Q$, $a\leq a$, and no other relation between $a$ and the elements of $Q$.

1. The condition $a$ is the only one that is incompatible with all other conditions, because the empty
   function is compatible with every element of $Q$. So every automorphism of $P$ fixes $a$, and $P$ is
   not weakly homogeneous. The element $e(a)$ of $B$ is fixed by all automorphisms $\bar{f}$. It is not
   $0$, and it is not $1$, because $e(a)\wedge e(\emptyset)=0$.
1. Let $\varphi(x,y)$ be the formula $\forall z\,(\forall u\in z\;u\in x\to z\in y)$, which says that
   every subset of $x$ is an element of $y$, and let
   $b=\lVert\varphi(\check{\mathbb{N}},\mathcal{P}(\mathbb{N})\check{\ })\rVert_{V^B}$. Then $b=e(a)$.
   So $b$ is neither $0$ nor $1$.

   By {prf:ref}`thm-boolean-extensionality`(1), $b$ is the infimum of the elements
   $\lVert z\subseteq\check{\mathbb{N}}\rVert\Rightarrow\lVert z\in\mathcal{P}(\mathbb{N})\check{\ }\rVert$
   over all $B$-names $z$.

   First, $e(a)\leq b$. If $0\neq c\leq e(a)$, then there is $r\in P$ with $e(r)\leq c$. This condition
   is compatible with $a$, so $r=a$ and $c=e(a)$. So $e(a)$ is an atom of $B$, and the filter
   $F=\{c\in B:e(a)\leq c\}$ is generic over $V^B$, by {prf:ref}`thm-generic-filter-atomic-truth`(2).
   It has to be shown that
   $e(a)\wedge\lVert z\subseteq\check{\mathbb{N}}\rVert\leq\lVert z\in\mathcal{P}(\mathbb{N})\check{\ }\rVert$
   for every $B$-name $z$. If $\lVert z\subseteq\check{\mathbb{N}}\rVert\notin F$, then the left-hand
   side is $0$, because $e(a)$ is an atom. Let $\lVert z\subseteq\check{\mathbb{N}}\rVert\in F$. If
   $t\in\operatorname{dom}(z)$ and $z(t)\in F$, then $\lVert t\in\check{\mathbb{N}}\rVert\in F$, so
   $t^F\in\mathbb{N}$ by {prf:ref}`thm-generic-filter-atomic-truth`(1) and
   {prf:ref}`prop-name-valuation-rules`(1). So $z^F$ is a subset of $\mathbb{N}$, that is, $z^F$ is an
   element of the valuation $\mathcal{P}(\mathbb{N})$ of $\mathcal{P}(\mathbb{N})\check{\ }$ at $F$. By
   the same theorem $\lVert z\in\mathcal{P}(\mathbb{N})\check{\ }\rVert\in F$.

   Second, $e(\emptyset)\wedge b=0$. For $n\in\mathbb{N}$ let $u_n=\bigvee\{e(p):p\in Q,\ p(n)=1\}$,
   and let $\tau$ be the $B$-name with the domain $\{\check{n}:n\in\mathbb{N}\}$ and
   $\tau(\check{n})=u_n$. Then $\lVert\tau\subseteq\check{\mathbb{N}}\rVert=1$ and
   $\lVert\check{n}\in\tau\rVert=u_n$, by {prf:ref}`prop-names-from-families`(1) and
   {prf:ref}`thm-canonical-names`(2). So
   $b\leq\lVert\tau\in\mathcal{P}(\mathbb{N})\check{\ }\rVert=\bigvee_{s\subseteq\mathbb{N}}\lVert\tau=\check{s}\rVert$,
   by {prf:ref}`thm-canonical-names`(1). Suppose that
   $e(\emptyset)\wedge\lVert\tau=\check{s}\rVert\neq0$ for some $s\subseteq\mathbb{N}$. Then there is
   $p\in Q$ with $e(p)\leq\lVert\tau=\check{s}\rVert$. Let
   $n\in\mathbb{N}\setminus\operatorname{dom}(p)$, and for $i\in\{0,1\}$ let $q_i\in Q$ be the
   extension of $p$ with the domain $\operatorname{dom}(p)\cup\{n\}$ and $q_i(n)=i$. If $n\in s$, then
   $e(q_0)\leq\lVert\check{n}\in\tau\rVert=u_n$. But $e(q_0)\wedge u_n=0$, because $q_0$ is
   incompatible with every $r\in Q$ with $r(n)=1$. If $n\notin s$, then
   $e(q_1)\leq u_n\wedge\lVert\tau=\check{s}\rVert\leq\lVert\check{n}\in\check{s}\rVert=0$. Both cases
   are impossible.

   Finally, $e(a)\vee e(\emptyset)=1$ by {prf:ref}`prop-boolean-completion-antichains`(2), because
   every condition is compatible with $a$ or with $\emptyset$. So
   $b=b\wedge(e(a)\vee e(\emptyset))=e(a)$.
:::

% history

Cohen used symmetries of the conditions in his proof that the axiom of choice does not follow from the
axioms of ZF. Permutations of $\mathbb{N}$ act on the conditions and on the statements, and a condition
forces a statement if and only if its image forces the image of the statement (pp. 136–138 of
{cite}`Cohen1966`). Feferman proved with similar transformations, in a paper of 1964, that a sentence
that does not mention the generic sets is true in the model generated by a generic sequence of subsets
of $\mathbb{N}$ if and only if the empty condition forces its double negation; he adds that Lévy found
the same result independently at about the same time (Theorem 4.13 and footnote 6, p. 344 of
{cite}`Feferman1964Forcing`). Scott observed that the symmetry arguments become arguments with
automorphisms in Boolean-valued models (p. 109 of {cite}`Scott1967BooleanValued`). In 1970 Solovay
published results of Lévy on the forcing notion that collapses the ordinals below an inaccessible
cardinal. By permutations of $\mathbb{N}$ they show that the weakest condition decides every sentence
that does not mention the generic filter (p. 14, and Section 3.5, p. 17 of {cite}`Solovay1970`).
Shoenfield's paper of 1971 has weakly homogeneous ordered sets, under the name homogeneous, and the
zero-one law for all of them (p. 368 and Lemma 9.2 of {cite}`Shoenfield1971`); Grigorieff used the same
name in 1975 (§3.7, p. 461 of {cite}`Grigorieff1975`). Štěpánek and Rubin prove that a complete Boolean
algebra has the corresponding property if and only if its automorphisms have no common fixed elements
other than $0$ and $1$ (Lemma 2.5, p. 685 of {cite}`StepanekRubin1989`).

Kunen's first book has the zero-one law as an exercise, for formulas with canonical names as
parameters, and calls the forcing notions almost homogeneous (Exercise VII.E1 of {cite}`Kunen1980`).
His second book contains the notion under the name used here, the theorem for sentences without
parameters, and the example of two forcing notions side by side as an exercise (Definition IV.4.14,
Theorem IV.4.15, and Exercise IV.4.16 of {cite}`Kunen2011`). The action of the automorphisms on
names and values is used in Jech's book to prove Cohen's theorem that the axiom of choice does not
follow from the axioms of ZF (Lemma 14.37 and Theorem 14.36 of {cite}`Jech2003`). The zero-one law
for a class of names that is mapped into itself by the automorphisms follows the formalisation in
Tau Ceti.

% formalisation-note

The definition, the two theorems on automorphisms and values, and the zero-one laws of this page are
formalised in Tau Ceti by the Tau Ceti contributors, in the file
`TauCeti/SetTheory/Forcing/Homogeneous.lean`. Of {prf:ref}`thm-weak-homogeneity-completion` only the
direction that is needed for the zero-one law is formalised there, and of
{prf:ref}`thm-automorphisms-forcing-values` the statement on names.
{prf:ref}`prop-weakly-homogeneous-orbits` and {prf:ref}`prop-partial-functions-homogeneous` and
{prf:ref}`ex-not-weakly-homogeneous` are not formalised.
