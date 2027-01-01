(sec-delta-system-lemma)=
# The $\Delta$-system lemma

A $\Delta$-system is a family of sets any two of which have the same intersection, called the root of
the $\Delta$-system. The $\Delta$-system lemma says that every uncountable family of finite sets has
an uncountable subfamily that is a $\Delta$-system. It reduces questions about uncountably many
finite sets to the simple case in which the sets are pairwise disjoint outside a fixed finite set.

The general form ({prf:ref}`thm-delta-system-lemma`) is about families of $\kappa$ finite sets,
where $\kappa$ is a regular uncountable cardinal. If all sets have the same number of elements,
$\kappa$ may also be $\aleph_0$ ({prf:ref}`thm-delta-system-fixed-size`).
{prf:ref}`ex-delta-system-hypotheses` shows that the lemma fails for $\kappa=\aleph_0$ if the
sizes of the sets are not bounded, and for every singular cardinal $\kappa$, even for sets with two
elements. When functions with few values are given on the finite sets, the subfamily can be chosen so
that the functions agree on the root ({prf:ref}`thm-delta-system-agreement`). In this form the
lemma shows that among uncountably many finite partial functions with values in a countable set there
are uncountably many any two of which have a common extension
({prf:ref}`thm-partial-functions-knaster`).

This page contains:

- [](#sec-delta-systems): $\Delta$-systems and their properties;
- [](#sec-finding-delta-systems): the $\Delta$-system lemma, first for sets of the same size;
- [](#sec-delta-systems-functions): $\Delta$-systems on which given functions agree;
- [](#sec-delta-system-limits): families without large $\Delta$-systems.

(sec-delta-systems)=
## $\Delta$-systems

A family $(A_i)_{i\in I}$ may have repetitions. For $B\subseteq I$, the family $(A_i)_{i\in B}$ is a
*subfamily* of it.

:::{prf:definition} $\Delta$-system
:label: def-delta-system

Let $(A_i)_{i\in I}$ be a family of sets and $R$ a set. The family $(A_i)_{i\in I}$ is a
*$\Delta$-system with root $R$* if $A_i\cap A_j=R$ for all $i,j\in I$ with $i\neq j$. A set
$\mathcal{A}$ of sets is a $\Delta$-system if the family $(A)_{A\in\mathcal{A}}$ is one.
$\Delta$-systems are also called *sunflowers*.
:::

:::{prf:proposition} Properties of $\Delta$-systems
:label: prop-delta-system-basic

Let $(A_i)_{i\in I}$ be a family of sets and $R$ a set.

1. If $(A_i)_{i\in I}$ is a $\Delta$-system with root $R$, so is each of its subfamilies. A family
   with at most one index is a $\Delta$-system with every root. If $I$ has at least two elements and
   $(A_i)_{i\in I}$ is a $\Delta$-system with root $R$, then $R\subseteq A_i$ for every $i\in I$.
1. $(A_i)_{i\in I}$ is a $\Delta$-system with root $\emptyset$ if and only if the sets $A_i$ are
   pairwise disjoint, that is, $A_i\cap A_j=\emptyset$ for $i\neq j$.
1. If $(A_i)_{i\in I}$ is a $\Delta$-system with root $R$, then $(A_i\cup\{a\})_{i\in I}$ is a
   $\Delta$-system with root $R\cup\{a\}$, for every $a$.
1. Let $(A_i)_{i\in I}$ be a $\Delta$-system with root $R$, and let $f_i$ be a function with domain
   $A_i$, for $i\in I$. If $f_i(x)=f_j(x)$ for all $i,j\in I$ and all $x\in R\cap A_i\cap A_j$, then
   $f_i(x)=f_j(x)$ for all $i,j\in I$ and all $x\in A_i\cap A_j$.
:::

:::{prf:proof}
(1) The first two assertions are clear. If $i\in I$ and $j\in I\setminus\{i\}$, then
$R=A_i\cap A_j\subseteq A_i$.

(2) This is the definition.

(3) For $i\neq j$ we have $(A_i\cup\{a\})\cap(A_j\cup\{a\})=(A_i\cap A_j)\cup\{a\}=R\cup\{a\}$.

(4) This is clear for $i=j$. For $i\neq j$ every $x\in A_i\cap A_j$ belongs to $R$.
:::

(sec-finding-delta-systems)=
## Finding large $\Delta$-systems

:::{prf:lemma} Pairwise disjoint subfamilies
:label: lem-disjoint-subfamily

Let $\kappa$ be a regular cardinal and $(A_i)_{i\in I}$ a family of finite sets with
$|I|\geq\kappa$. Suppose that $|\{i\in I:x\in A_i\}|<\kappa$ for every $x$. There is $B\subseteq I$
with $|B|=\kappa$ such that the sets $A_i$, $i\in B$, are pairwise disjoint.
:::

:::{prf:proof}
We choose recursively distinct $i_\xi\in I$, for $\xi<\kappa$, such that $A_{i_\xi}$ is disjoint from
$A_{i_\eta}$ for every $\eta<\xi$. Let $\xi<\kappa$, and suppose that $i_\eta$ is chosen for every
$\eta<\xi$. The set $S=\bigcup_{\eta<\xi}A_{i_\eta}$ is a union of fewer than $\kappa$ finite sets, so
$|S|<\kappa$ by {prf:ref}`prop-regular-singular-cardinals`(2). By the same proposition the set
$$
\{i\in I:A_i\cap S\neq\emptyset\}=\bigcup_{x\in S}\{i\in I:x\in A_i\}
$$
has cardinality less than $\kappa$, and so has its union with $\{i_\eta:\eta<\xi\}$, by
{prf:ref}`thm-cardinal-absorption`(2). As $|I|\geq\kappa$, there is $i_\xi\in I$ outside this union.
It is different from every $i_\eta$ with $\eta<\xi$, and $A_{i_\xi}\cap S=\emptyset$. The set
$B=\{i_\xi:\xi<\kappa\}$ has the required properties.
:::

:::{prf:theorem} $\Delta$-system lemma for sets of the same size
:label: thm-delta-system-fixed-size

Let $\kappa$ be a regular cardinal, for example $\aleph_0$, let $n\in\mathbb{N}$, and let
$(A_i)_{i\in I}$ be a family of sets with exactly $n$ elements, where $|I|\geq\kappa$. There is
$B\subseteq I$ with $|B|=\kappa$ such that $(A_i)_{i\in B}$ is a $\Delta$-system.
:::

:::{prf:proof}
We argue by induction on $n$. If $n=0$, all sets $A_i$ are empty, and every $B\subseteq I$ with
$|B|=\kappa$ will do. Let the assertion hold for $n$, and let the sets $A_i$ have $n+1$ elements.
Suppose first that there is $x$ such that the set $I_x=\{i\in I:x\in A_i\}$ has cardinality at least
$\kappa$. By the inductive hypothesis for the family $(A_i\setminus\{x\})_{i\in I_x}$ there is
$B\subseteq I_x$ with $|B|=\kappa$ such that $(A_i\setminus\{x\})_{i\in B}$ is a $\Delta$-system. By
{prf:ref}`prop-delta-system-basic`(3), $(A_i)_{i\in B}$ is a $\Delta$-system. If there is no
such $x$, {prf:ref}`lem-disjoint-subfamily` gives $B\subseteq I$ with $|B|=\kappa$ such that the sets
$A_i$, $i\in B$, are pairwise disjoint, and they form a $\Delta$-system with root $\emptyset$.
:::

:::{prf:theorem} $\Delta$-system lemma
:label: thm-delta-system-lemma

Let $\kappa$ be a regular uncountable cardinal and $(A_i)_{i\in I}$ a family of finite sets with
$|I|\geq\kappa$. There is $B\subseteq I$ with $|B|=\kappa$ such that $(A_i)_{i\in B}$ is a
$\Delta$-system.
:::

:::{prf:proof}
The set $I$ is the union of the sets $I_n=\{i\in I:|A_i|=n\}$ for $n\in\mathbb{N}$. As
$\aleph_0<\kappa\leq|I|$, {prf:ref}`prop-regular-singular-cardinals`(2) shows that
$|I_n|\geq\kappa$ for some $n$. Apply {prf:ref}`thm-delta-system-fixed-size` to
$(A_i)_{i\in I_n}$.
:::

:::{prf:lemma} $\Delta$-system lemma for uncountable families
:label: lem-delta-system

Let $(A_i)_{i\in I}$ be a family of finite sets with an uncountable index set $I$. There are an
uncountable set $B\subseteq I$, a finite set $R$, and a number $n$ such that $A_i$ has $n$ elements
for every $i\in B$ and $A_i\cap A_j=R$ for all distinct $i,j\in B$. In particular, every uncountable
set of finite sets has an uncountable subset that is a $\Delta$-system.
:::

:::{prf:proof}
The set $I$ is the union of the sets $I_n=\{i\in I:|A_i|=n\}$ for $n\in\mathbb{N}$, so $I_n$ is
uncountable for some $n$, by {prf:ref}`prop-countable-sets`(4). The cardinal $\aleph_1$ is regular
({prf:ref}`thm-successor-cardinal-regular`), and $|I_n|\geq\aleph_1$. So
{prf:ref}`thm-delta-system-lemma` for $\kappa=\aleph_1$ and the family $(A_i)_{i\in I_n}$ gives an
uncountable set $B\subseteq I_n$ and a root $R$. The root is finite, since it is contained in the finite set $A_i$ for every
$i\in B$ ({prf:ref}`prop-delta-system-basic`(1)). For the second assertion, index the set of
finite sets by itself.
:::

(sec-delta-systems-functions)=
## Functions on the sets of a $\Delta$-system

:::{prf:theorem} $\Delta$-systems and functions
:label: thm-delta-system-agreement

Let $\kappa$ be a regular uncountable cardinal, $(A_i)_{i\in I}$ a family of finite sets with
$|I|\geq\kappa$, and $X=\bigcup_{i\in I}A_i$. For every $x\in X$ let $Y_x$ be a set with
$|Y_x|<\kappa$, and for every $i\in I$ let $f_i$ be a function with domain $A_i$ such that
$f_i(x)\in Y_x$ for every $x\in A_i$. There is $B\subseteq I$ with $|B|=\kappa$ such that
$(A_i)_{i\in B}$ is a $\Delta$-system and $f_i(x)=f_j(x)$ for all $i,j\in B$ and all
$x\in A_i\cap A_j$.
:::

:::{prf:proof}
By {prf:ref}`thm-delta-system-lemma` there is $C\subseteq I$ with $|C|=\kappa$ such that
$(A_i)_{i\in C}$ is a $\Delta$-system. Let $R$ be its root. By
{prf:ref}`prop-delta-system-basic`(1) we have $R\subseteq A_i$ for every $i\in C$, so $R$ is
finite. The restriction of $f_i$ to $R$ is an element of $\prod_{x\in R}Y_x$. This is a product of
finitely many sets of cardinality less than $\kappa$, so its cardinality is less than $\kappa$, by
{prf:ref}`prop-cardinality-set-operations`(2) and {prf:ref}`thm-cardinal-absorption`(2).
Hence $C$ is the union of fewer than $\kappa$ sets on each of which the map $i\mapsto f_i|_R$ is
constant, and by {prf:ref}`prop-regular-singular-cardinals`(2) one of them, say $B$, has
cardinality $\kappa$. The functions $f_i$, $i\in B$, agree on $R$, so
{prf:ref}`prop-delta-system-basic`(4) applies to the subfamily $(A_i)_{i\in B}$.
:::

(sec-delta-system-limits)=
## The hypotheses

:::{prf:example} The hypotheses of the $\Delta$-system lemma
:label: ex-delta-system-hypotheses

The hypotheses on $\kappa$ in the $\Delta$-system lemma cannot be dropped.

1. Let $A_n=\{0,\dots,n-1\}$ for $n\in\mathbb{N}$. If $l<m<n$, then $A_l\cap A_m=A_l$ and
   $A_m\cap A_n=A_m\neq A_l$. So no three of these sets form a $\Delta$-system, and
   {prf:ref}`thm-delta-system-lemma` does not hold for $\kappa=\aleph_0$.
1. Let $\kappa$ be a singular cardinal and $\theta=\operatorname{cf}(\kappa)<\kappa$. There are
   ordinals $\kappa_\xi<\kappa$, for $\xi<\theta$, that form a cofinal subset of $\kappa$. For
   $\theta\leq\alpha<\kappa$ let $g(\alpha)$ be the least $\xi<\theta$ with $\alpha<\kappa_\xi$, and let
   $A_\alpha=\{g(\alpha),\alpha\}$, a set with two elements since $g(\alpha)<\theta\leq\alpha$. The
   index set $\kappa\setminus\theta$ has cardinality $\kappa$, but no subfamily with $\kappa$ indices is
   a $\Delta$-system. Indeed, let $(A_\alpha)_{\alpha\in B}$ be a $\Delta$-system with root $R$, where
   $B$ has at least two elements. An ordinal $\alpha\geq\theta$ belongs to $A_\alpha$ only, so
   $R\subseteq\theta$. If $R=\{\xi\}$, then $g(\alpha)=\xi$ for every $\alpha\in B$, so
   $B\subseteq\kappa_\xi$ and $|B|<\kappa$. If $R=\emptyset$, then $g$ is injective on $B$, so
   $|B|\leq\theta<\kappa$. Hence the regularity of $\kappa$ is needed in
   {prf:ref}`thm-delta-system-lemma` and in {prf:ref}`thm-delta-system-fixed-size`.
:::

% history

Jech credits the $\Delta$-system lemma for uncountable families to a note of Shanin of 1946
({cite}`Shanin1946`; Theorem 9.18 and Historical Notes to Chapter 9 of {cite}`Jech2003`). Kunen
credits to Shanin both the lemma and the notion of a calibre of a topological space (p. 171 of
{cite}`Kunen2011`). Shanin's monograph of 1948 is a revised version of a dissertation defended in
1945. It says that the note states a part of the results of its first chapter in a somewhat
different form (pp. 5 and 6 of {cite}`Shanin1948`). That chapter proves
{prf:ref}`thm-delta-system-fixed-size`, in terms of functions whose values are finite sets with
the same number of elements (Theorem 2 of {cite}`Shanin1948`). The root is found there as a finite
set of the largest possible size among those contained in $\kappa$ of the sets (pp. 32 and 33 of
{cite}`Shanin1948`). A more general theorem covers all infinite cardinals, also the singular ones
(Theorem 1 of {cite}`Shanin1948`). Shanin uses these theorems to study the calibres of products of
topological spaces (p. 6 of {cite}`Shanin1948`).

Marczewski studied products of topological spaces in a paper of 1947, whose main results he had
presented in Lwów in May 1941 (p. 127 of {cite}`Marczewski1947`). He proved that a product has
property (K) if and only if each factor has it; the property says that every uncountable family of
open sets that are not empty has an uncountable subfamily whose members meet in pairs. The proof
does not state a lemma on $\Delta$-systems, but it distinguishes the same two cases as that of
{prf:ref}`thm-delta-system-fixed-size`, for $\kappa=\aleph_1$: an index belongs to uncountably many
of the given finite sets of indices, or pairwise disjoint sets are chosen among them by
transfinite recursion (pp. 128, 130, and 139–141 of {cite}`Marczewski1947`).

Erdős and Rado studied $\Delta$-systems of sets of any cardinality in 1960, for families that may
have repetitions; they call the root the kernel (p. 85 of {cite}`ErdosRado1960`). They proved that
for cardinals $a\geq2$ and $b\geq1$, not both finite, every family of more than $a^b$ sets of
cardinality at most $b$ contains a $\Delta$-system of more than $a$ sets, and that the number
$a^b$ is the best possible. For finite $a$ and $b$ they gave a bound, and suggested that it can be
improved (Theorems I, II, and III, and p. 86 of {cite}`ErdosRado1960`).

The proof of {prf:ref}`thm-delta-system-fixed-size`, by induction on the size of the sets, is that
of Kunen and Jech (Definition III.2.5 and Lemma III.2.6 of {cite}`Kunen2011`; Definition 9.17 and
Theorem 9.18 of {cite}`Jech2003`). Kunen's book of 1980 has a different proof, which also covers
families of infinite sets (Theorems II.1.5 and II.1.6 of {cite}`Kunen1980`).
{prf:ref}`ex-delta-system-hypotheses` is from the book of 2011 (p. 167 and Exercise III.2.7 of
{cite}`Kunen2011`). The argument of {prf:ref}`thm-delta-system-agreement` is that of the proofs
that the finite partial functions with values in a countable set satisfy the countable chain
condition (Lemma VII.5.4 of {cite}`Kunen1980`; Lemma 14.35 of {cite}`Jech2003`). Farah states
{prf:ref}`lem-delta-system` in the book on the set theory of C$^*$-algebras (Propositions 6.6.2
and 6.6.3 of {cite}`Farah2026`).

% formalisation-note

The results on this page are formalised in Tau Ceti by the Tau Ceti contributors, in the file
`DeltaSystem.lean` of the folder `TauCeti/SetTheory/Cardinal`, for families
indexed by a subset of a type. The proofs are those given here, except that a maximal pairwise
disjoint subfamily replaces the transfinite recursion in the proof of
{prf:ref}`lem-disjoint-subfamily`. The examples that show that the hypotheses are needed are not
formalised.
