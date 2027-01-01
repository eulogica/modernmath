---
description: "Boolean-valued names for the elements and subsets of a set: how a name for an element of a set in the ground model can differ from every canonical name."
---

(sec-boolean-valued-names-for-subsets)=
# Names for elements and subsets of a set

Let $B$ be a complete Boolean algebra and $x$ a set, and let $\tau$ be a $B$-name for an element of
$x$; that is, the value of $\tau\in\check{x}$ is $1$. This does not mean that $\tau$ is the
canonical name of an element of $x$, even up to equality of value $1$. The value $1$ is only the
supremum of the values $\lVert\tau=\check{z}\rVert$ for the elements $z$ of $x$. These values are
pairwise disjoint, and they show to what extent $\tau$ is equal to each of the elements of $x$.

This page derives from two properties of $B$ how far such names are from canonical ones. If all sets
of pairwise disjoint elements of $B$ are small, for example countable, then $\tau$ has only few
possible values. This fact is the reason why forcing with a ccc forcing notion preserves cardinals.
If $B$ satisfies a distributive law, then a short family of such names is equal, on each part of a
decomposition of $1$, to a family of canonical names; so there are no new short sequences of
elements of $x$, and no new subsets of small sets. The property of the sequences is even equivalent
to the distributive law.

This page contains:

- [](#sec-possible-values): the possible values of a name;
- [](#sec-possible-values-chain): their number, under a chain condition;
- [](#sec-names-sequences): names for sequences, and the distributive law;
- [](#sec-names-subsets): names for subsets, and an example with a new subset of $\mathbb{N}$.

The conventions of Page [](#sec-boolean-valued-names) are in force; in particular $\check{x}$
is the canonical name of a set $x$ ({prf:ref}`def-canonical-name`), and a family $(b_i)_{i\in I}$ in
$B$ is disjoint if $b_i\wedge b_j=0$ for all $i\neq j$. Forcing notions and completion maps are as
on Pages [](#sec-forcing-notions) and [](#sec-boolean-completions).

(sec-possible-values)=
## Possible values

:::{prf:definition} Possible value of a name
:label: def-possible-value

Let $\tau$ be a $B$-name and $b\in B$. A set $z$ is a *possible value* of $\tau$ below $b$ if
$b\wedge\lVert\tau=\check{z}\rVert\neq0$.
:::

:::{prf:proposition} Possible values of a name for an element
:label: prop-possible-values

Let $x$ be a set, $\tau$ a $B$-name, and $b\in B$ with $b\leq\lVert\tau\in\check{x}\rVert$. Let $Y$
be the class of the possible values of $\tau$ below $b$.

1. $Y$ is a subset of $x$.
1. $\bigl(b\wedge\lVert\tau=\check{z}\rVert\bigr)_{z\in Y}$ is a disjoint family of nonzero elements of
   $B$, and its supremum is $b$.
1. Let $Z$ be a set. Then $b\leq\lVert\tau\in\check{Z}\rVert$ if and only if $Y\subseteq Z$.
:::

:::{prf:proof}
(1) Let $z\in Y$. By the laws of equality,
$0\neq b\wedge\lVert\tau=\check{z}\rVert\leq\lVert\check{z}\in\check{x}\rVert$. So $z\in x$ by
{prf:ref}`thm-canonical-names`(2).

(2) The elements are nonzero by definition, and they are disjoint by
{prf:ref}`thm-canonical-names`(3). By {prf:ref}`thm-canonical-names`(1) and the distributive law,
$b=\bigvee_{z\in x}(b\wedge\lVert\tau=\check{z}\rVert)$, and by (1) the terms with $z\notin Y$ are
$0$.

(3) If $b\leq\lVert\tau\in\check{Z}\rVert$, then $Y\subseteq Z$ by (1), applied to $Z$. If
$Y\subseteq Z$, then $b\leq\bigvee_{z\in Z}\lVert\tau=\check{z}\rVert=\lVert\tau\in\check{Z}\rVert$
by (2) and {prf:ref}`thm-canonical-names`(1).
:::

Conversely, every disjoint family in $B$ is given in this way by a name.

:::{prf:proposition} Mixtures of canonical names
:label: prop-mixtures-canonical-names

Let $(z_i)_{i\in I}$ be a family of sets with $z_i\neq z_j$ for all $i\neq j$, let $(b_i)_{i\in I}$
be a disjoint family in $B$, and let $b=\bigvee_{i\in I}b_i$. Let $\tau$ be the mixture of the
canonical names $\check{z}_i$ with the coefficients $b_i$. Then
$b\wedge\lVert\tau=\check{z}_i\rVert=b_i$ for every $i\in I$. In particular,
$b\leq\lVert\tau\in\check{Z}\rVert$ for the set $Z=\{z_i:i\in I\}$.
:::

:::{prf:proof}
By the mixing lemma ({prf:ref}`thm-mixing-lemma`(1)), $b_i\leq\lVert\tau=\check{z}_i\rVert$. If
$j\neq i$, then
$b_j\wedge\lVert\tau=\check{z}_i\rVert\leq\lVert\tau=\check{z}_j\rVert\wedge\lVert\tau=\check{z}_i\rVert=0$
by {prf:ref}`thm-canonical-names`(3). Take the supremum of $b_j\wedge\lVert\tau=\check{z}_i\rVert$
over all $j\in I$. The last statement follows from $b_i\leq\lVert\tau=\check{z}_i\rVert$ and
{prf:ref}`thm-canonical-names`(1).
:::

(sec-possible-values-chain)=
## The number of possible values

:::{prf:theorem} Bounds for the possible values
:label: thm-possible-values-bounds

Let $x$ be a set, $b\in B$, and $(\tau_i)_{i\in I}$ a family of $B$-names with
$b\leq\lVert\tau_i\in\check{x}\rVert$ for every $i\in I$. Let $Y_i$ be the set of the possible
values of $\tau_i$ below $b$, and $Y=\bigcup_{i\in I}Y_i$. Then $Y\subseteq x$, and
$b\leq\lVert\tau_i\in\check{Y}\rVert$ for every $i\in I$.

1. Let $\kappa$ be a cardinal such that every set of pairwise disjoint nonzero elements of $B$ has
   cardinality less than $\kappa$. Then $|Y_i|<\kappa$ for every $i\in I$. If moreover $\kappa$ is
   regular and $|I|<\kappa$, then $|Y|<\kappa$.
1. Let $\mu$ be an infinite cardinal such that every set of pairwise disjoint nonzero elements of $B$
   has cardinality at most $\mu$. If $|I|\leq\mu$, then $|Y|\leq\mu$.

In particular, if every set of pairwise disjoint nonzero elements of $B$ is countable and $I$ is
countable, then $Y$ is countable.
:::

:::{prf:proof}
The first two statements are {prf:ref}`prop-possible-values`(1) and (3). By
{prf:ref}`prop-possible-values`(2) the map $z\mapsto b\wedge\lVert\tau_i=\check{z}\rVert$ is a
bijection from $Y_i$ to a set of pairwise disjoint nonzero elements of $B$. This gives the bound for
$|Y_i|$ in (1), and $|Y_i|\leq\mu$ in (2).

In (1) let $\kappa$ be regular and $|I|<\kappa$. If $|Y|\geq\kappa$, then $Y$ has a subset of
cardinality $\kappa$ ({prf:ref}`prop-cardinality-basic`(4)), and this is the union of its
intersections with the sets $Y_i$, which contradicts {prf:ref}`prop-small-unions`. In (2) the claim
follows from {prf:ref}`thm-cardinal-absorption`(3). The last statement is the case $\mu=\aleph_0$ of
(2).
:::

:::{prf:corollary} Possible values for a forcing notion
:label: cor-possible-values-forcing

Let $e\colon P\to B$ be a completion map from a forcing notion $P$, and let $\kappa$ be a cardinal
such that every antichain in $P$ has cardinality less than $\kappa$. Let $x$ be a set, $\tau$ a
$B$-name, and $p\in P$ with $e(p)\leq\lVert\tau\in\check{x}\rVert$. Then there is a set
$Y\subseteq x$ with $|Y|<\kappa$ such that every strengthening of $p$ has a strengthening $r$ with
$e(r)\leq\lVert\tau=\check{z}\rVert$ for some $z\in Y$.

In particular, if $P$ satisfies the countable chain condition, there is a countable set
$Y\subseteq x$ with this property.
:::

:::{prf:proof}
By {prf:ref}`thm-boolean-completion-antichain-size` every set of pairwise disjoint nonzero elements
of $B$ has cardinality less than $\kappa$. Let $Y$ be the set of the possible values of $\tau$ below
$e(p)$. Then $|Y|<\kappa$ by {prf:ref}`thm-possible-values-bounds`(1), and
$e(p)\leq\bigvee_{z\in Y}\lVert\tau=\check{z}\rVert$ by {prf:ref}`prop-possible-values`(2). So the
statement follows from {prf:ref}`thm-boolean-completion-operations`(4).
:::

(sec-names-sequences)=
## Names for sequences

A family $(\tau_i)_{i\in I}$ of $B$-names, each for an element of a set $x_i$, describes an element
of the product of the sets $x_i$ in the Boolean-valued sense. The next theorem says when it can be
replaced by true elements of the product.

:::{prf:theorem} Distributive law and names for sequences
:label: thm-distributive-law-names

Let $\kappa$ be a cardinal. The following statements are equivalent.

1. $B$ satisfies the $<\kappa$-distributive law.
1. For every set $I$ with $|I|<\kappa$, every family $(x_i)_{i\in I}$ of sets, and every family
   $(\tau_i)_{i\in I}$ of $B$-names,
   $$
   \bigwedge_{i\in I}\lVert\tau_i\in\check{x}_i\rVert=\bigvee_{f\in\prod_{i\in I}x_i}\ \bigwedge_{i\in I}\lVert\tau_i=f(i)\check{\ }\rVert .
   $$
:::

:::{prf:proof}
Assume (1). Let $S_i=\{\lVert\tau_i=\check{z}\rVert:z\in x_i\}$. By
{prf:ref}`thm-canonical-names`(1), $\bigvee S_i=\lVert\tau_i\in\check{x}_i\rVert$. Each
$f\in\prod_{i\in I}x_i$ gives the element $g$ of $\prod_{i\in I}S_i$ with
$g(i)=\lVert\tau_i=f(i)\check{\ }\rVert$, and by the axiom of choice each element of
$\prod_{i\in I}S_i$ arises in this way. So (2) follows from the distributive law for the sets $S_i$.

Assume (2). Let $|I|<\kappa$, and let $(S_i)_{i\in I}$ be a family of subsets of $B$. The element
$\bigvee_{f}\bigwedge_{i}f(i)$, with $f$ in $\prod_{i\in I}S_i$, is at most $\bigwedge_i\bigvee S_i$
by {prf:ref}`prop-distributive-law-basic`(1). For the converse, choose a well-ordering of $S_i$ for
every $i\in I$ ({prf:ref}`thm-well-ordering`), and let
$$
c_{i,s}=s\wedge\neg\bigvee\{t\in S_i:t<_is\}\qquad(s\in S_i),
$$
where $<_i$ is the well-ordering. The family $(c_{i,s})_{s\in S_i}$ is disjoint. Its supremum $u$ is
$\bigvee S_i$: otherwise let $s$ be the least element of $S_i$, with respect to $<_i$, with
$s\not\leq u$. Then $t\leq u$ for every $t\in S_i$ with $t<_is$, and so
$s\leq c_{i,s}\vee\bigvee\{t\in S_i:t<_is\}\leq u$, a contradiction.

Let $\tau_i$ be the mixture of the canonical names $\check{s}$ of the elements $s$ of $S_i$ with the
coefficients $c_{i,s}$, let $b_i=\bigvee S_i$, and let $b=\bigwedge_{i\in I}b_i$. By
{prf:ref}`prop-mixtures-canonical-names`, $b_i\leq\lVert\tau_i\in\check{S}_i\rVert$ and
$b_i\wedge\lVert\tau_i=\check{s}\rVert=c_{i,s}\leq s$. So $b$ is at most the left-hand side of the
equation in (2), for $x_i=S_i$, and by (2) and the distributive law for one supremum
$$
b=\bigvee_{f\in\prod_{i\in I}S_i}\Bigl(b\wedge\bigwedge_{i\in I}\lVert\tau_i=f(i)\check{\ }\rVert\Bigr)\leq\bigvee_{f\in\prod_{i\in I}S_i}\ \bigwedge_{i\in I}f(i).
$$
This proves (1).
:::

:::{prf:corollary} Conditions that decide a sequence
:label: cor-deciding-sequences

Let $\kappa$ be a cardinal, $P$ a $<\kappa$-distributive forcing notion, and $e\colon P\to B$ a
completion map. Let $I$ be a set with $|I|<\kappa$, let $(x_i)_{i\in I}$ be a family of sets and
$(\tau_i)_{i\in I}$ a family of $B$-names, and let $p\in P$ with
$e(p)\leq\lVert\tau_i\in\check{x}_i\rVert$ for every $i\in I$. Then every strengthening of $p$ has a
strengthening $r$ for which there is $f\in\prod_{i\in I}x_i$ with
$$
e(r)\leq\lVert\tau_i=f(i)\check{\ }\rVert\qquad\text{for every }i\in I .
$$
:::

:::{prf:proof}
By {prf:ref}`thm-distributive-law-completion`(1), $B$ satisfies the $<\kappa$-distributive law. So
$e(p)\leq\bigvee_{f}\bigwedge_{i\in I}\lVert\tau_i=f(i)\check{\ }\rVert$ by
{prf:ref}`thm-distributive-law-names`, and the statement follows from
{prf:ref}`thm-boolean-completion-operations`(4).
:::

(sec-names-subsets)=
## Names for subsets

:::{prf:theorem} No new subsets of small sets
:label: thm-no-new-subsets

Let $\kappa$ be a cardinal, let $B$ satisfy the $<\kappa$-distributive law, and let $a$ be a set
with $|a|<\kappa$. Then for every $B$-name $\tau$
$$
\lVert\tau\subseteq\check{a}\rVert=\bigvee_{z\subseteq a}\lVert\tau=\check{z}\rVert .
$$
:::

:::{prf:proof}
Let $z\subseteq a$. By {prf:ref}`prop-boolean-values-rules`(1) and (2) and
{prf:ref}`thm-canonical-names`(1), for every $s\in\operatorname{dom}(\tau)$
$$
\lVert\tau=\check{z}\rVert\wedge\tau(s)\leq\lVert\tau\subseteq\check{z}\rVert\wedge\tau(s)\leq\lVert s\in\check{z}\rVert\leq\lVert s\in\check{a}\rVert .
$$
So $\lVert\tau=\check{z}\rVert\leq\lVert\tau\subseteq\check{a}\rVert$. This proves one inequality.

For $z\subseteq a$ let
$$
c_z=\bigwedge_{y\in z}\lVert\check{y}\in\tau\rVert\wedge\bigwedge_{y\in a\setminus z}\neg\lVert\check{y}\in\tau\rVert .
$$
The $<\kappa$-distributive law for the sets
$\{\lVert\check{y}\in\tau\rVert,\neg\lVert\check{y}\in\tau\rVert\}$ with $y\in a$, whose suprema are
$1$, says that $1$ is the supremum of the elements $\bigwedge_{y\in a}g(y)$, where $g(y)$ is one of
the two elements of the set with the index $y$. For $z=\{y\in a:g(y)=\lVert\check{y}\in\tau\rVert\}$
this infimum is $c_z$. Hence $\bigvee_{z\subseteq a}c_z=1$, and it suffices to show that
$\lVert\tau\subseteq\check{a}\rVert\wedge c_z\leq\lVert\tau=\check{z}\rVert$ for every
$z\subseteq a$.

By {prf:ref}`thm-canonical-names`(1), $c_z\leq\lVert\check{z}\subseteq\tau\rVert$. Let
$s\in\operatorname{dom}(\tau)$. Then
$\lVert\tau\subseteq\check{a}\rVert\wedge\tau(s)\leq\lVert s\in\check{a}\rVert\wedge\lVert s\in\tau\rVert$,
and therefore
$$
\lVert\tau\subseteq\check{a}\rVert\wedge c_z\wedge\tau(s)\leq\bigvee_{y\in a}\bigl(c_z\wedge\lVert s=\check{y}\rVert\wedge\lVert s\in\tau\rVert\bigr)
\leq\bigvee_{y\in a}\bigl(c_z\wedge\lVert s=\check{y}\rVert\wedge\lVert\check{y}\in\tau\rVert\bigr).
$$
The terms with $y\notin z$ are $0$, because $c_z\leq\neg\lVert\check{y}\in\tau\rVert$. The terms
with $y\in z$ are at most $\lVert s\in\check{z}\rVert$. So
$\lVert\tau\subseteq\check{a}\rVert\wedge c_z\leq\lVert\tau\subseteq\check{z}\rVert$ by
{prf:ref}`prop-boolean-values-rules`(2).
:::

:::{prf:example} A new subset of $\mathbb{N}$
:label: ex-new-subset-integers

Let $B$ be the complete Boolean algebra of the regular open subsets of the space
$X=\{0,1\}^{\mathbb{N}}$. For $n\in\mathbb{N}$ let $u_n=\{x\in X:x(n)=1\}$. This set is open and
closed, so $u_n\in B$, and $\neg u_n=\{x\in X:x(n)=0\}$. Let $\tau$ be the $B$-name with the domain
$\{\check{n}:n\in\mathbb{N}\}$ and $\tau(\check{n})=u_n$. Then
$\lVert\tau\subseteq\check{\mathbb{N}}\rVert=1$, since
$\lVert\check{n}\in\check{\mathbb{N}}\rVert=1$ for every $n$. By
{prf:ref}`prop-names-from-families`(1),
$\lVert\check{n}\in\tau\rVert=\bigvee_{m\in\mathbb{N}}(u_m\wedge\lVert\check{n}=\check{m}\rVert)=u_n$.

Let $z\subseteq\mathbb{N}$. By the laws of equality, $\lVert\tau=\check{z}\rVert$ is contained in
$u_n$ for every $n\in z$ and in $\neg u_n$ for every $n\in\mathbb{N}\setminus z$. So this open set
has at most one element. As $X$ has no isolated points, $\lVert\tau=\check{z}\rVert=0$.

So $\tau$ is, with the value $1$, a subset of $\mathbb{N}$, but the value that it is equal to a
given subset of $\mathbb{N}$ is always $0$. By {prf:ref}`thm-no-new-subsets`, $B$ does not satisfy
the $<\aleph_1$-distributive law. As $B$ is a Boolean completion of the forcing notion
$\operatorname{Fn}(\mathbb{N},\{0,1\})$ ({prf:ref}`ex-regular-open-completion`(3)), this forcing
notion is not $<\aleph_1$-distributive, by {prf:ref}`thm-distributive-law-completion`(1).
:::

% history

The statements on this page are Boolean-valued forms of well-known facts about generic extensions.
That a function in an extension by a ccc forcing notion has, in the ground model, countably many
possible values at each argument is the main step in the proof that such forcing notions preserve
cardinals. For the conditions of the first independence proof this is in Cohen's book of 1966, where
the preservation of cardinals is deduced from it (Lemma 3 and Theorem 2, pp. 131–132 of
{cite}`Cohen1966`). Jech, who calls the theorem on the preservation of cardinals one of the basic
tools of forcing, shows it within the proof (Theorem 14.34, p. 220 of {cite}`Jech2003`), and Kunen
states it as a lemma of its own, the approximation lemma (Lemma IV.3.5, p. 264 of
{cite}`Kunen2011`). Jech's historical notes say that the relation between the chain condition and
the preservation of cardinals is basically due to Cohen, and credit Solovay with the observation
that a forcing notion in which all decreasing sequences of length at most $\lambda$ have lower
bounds adds no new subsets of $\lambda$ (p. 264 of {cite}`Jech2003`). Vopěnka's paper of 1967
characterises in terms of families of elements of the Boolean algebra when two cardinals of the
ground model have the same cardinality in the quotient of the Boolean-valued model by an ultrafilter
(Section 6, Theorem 1, pp. 160–161 of {cite}`Vopenka1967`).

That a distributive forcing notion adds no new functions on small sets, and that this property is
equivalent to a distributive law of the Boolean algebra, is in Jech's book (Theorems 15.6 and 15.38
of {cite}`Jech2003`); the origin of the distributive laws is treated in the History of Page
[](#sec-forcing-equivalence). The property of the subsets in {prf:ref}`thm-no-new-subsets` is
weaker in general than the distributive law. Under the continuum hypothesis, Namba forcing adds no
new function from $\mathbb{N}$ to $\{0,1\}$, but it adds a new function from $\mathbb{N}$ to
$\omega_2$, whose values are cofinal in $\omega_2$ (Theorem 28.10 and its proof, pp. 561–563 of
{cite}`Jech2003`). Hamkins and Seabold compare names that are equal to some canonical name with the
value $1$, but not to a particular one, with superpositions of sets (p. 5 of
{cite}`HamkinsSeabold2012`). The equation in {prf:ref}`thm-distributive-law-names` and its proof
without generic filters follow the formalisation in Tau Ceti. The name in
{prf:ref}`ex-new-subset-integers` describes a new subset of $\mathbb{N}$ of the kind that is called
a Cohen real. Jech adds $\aleph_2$ of them at once to show that the continuum hypothesis cannot be
proved, and credits the independence of this hypothesis to Cohen ({cite}`Cohen1963`; Theorem 14.32,
p. 219, p. 224, and p. 225 of {cite}`Jech2003`).

% formalisation-note

Apart from the exceptions named below, the propositions, the theorems, and the corollaries on this
page are formalised in Tau Ceti by the Tau Ceti contributors, in the files `GroundValue.lean` and
`Distributive.lean` of the folder `TauCeti/SetTheory/Forcing/BName`. The possible values below an
element are there the members of a pre-set with the properties in {prf:ref}`prop-possible-values`,
and they have no name of their own. One implication of {prf:ref}`prop-possible-values`(3), for a set
$Z$ that contains the possible values, and the last statement of
{prf:ref}`prop-mixtures-canonical-names` are not stated there. {prf:ref}`ex-new-subset-integers` is
not formalised.
