---
description: "Categorical theories, the Łoś–Vaught test for completeness, and the theory of dense linear orders without endpoints, whose nonempty countable models are isomorphic to ℚ."
---
(sec-categoricity)=
# Categorical theories and dense linear orders

A theory is categorical in a cardinal $\kappa$ if it has, up to isomorphism, at most one model
of cardinality $\kappa$ ({prf:ref}`def-categorical-theory`). A first-order theory with an
infinite model has models of many infinite cardinalities, so the most that can be asked is that
it determines its models of a given cardinality. This has a strong consequence: by the
Łoś–Vaught test, a satisfiable theory without finite models that is categorical in a large enough
cardinal is complete, that is, it decides every sentence ({prf:ref}`thm-vaught-test`). The
simplest case is that of infinite sets without further structure
({prf:ref}`prop-empty-language-categorical` and {prf:ref}`prop-infinite-sets-complete` and
{prf:ref}`ex-categorical-not-complete`). The main example of the page is the theory of dense
linear orders without endpoints. The page introduces the language of orders and the theories of
preorders, partial orders, and linear orders ({prf:ref}`def-order-language` and
{prf:ref}`prop-models-of-order-theories` and {prf:ref}`prop-order-theories-universal`) and the
theory $\mathrm{DLO}$ ({prf:ref}`def-dense-linear-order-theory` and
{prf:ref}`prop-models-of-dlo`). The method of back and forth rests on two lemmas on finite sets
of points ({prf:ref}`lem-point-between-finite-sets` and
{prf:ref}`lem-one-point-extension-orders`). It gives Cantor's theorem that all nonempty
countable dense linear orders without endpoints are isomorphic
({prf:ref}`thm-cantor-dense-orders`), and the embedding of every countable linear order into the
rational numbers ({prf:ref}`thm-countable-orders-embed-dense`). It follows that $\mathrm{DLO}$
is $\aleph_0$-categorical and complete ({prf:ref}`thm-dlo-complete`), although it is not
categorical in the cardinality of the continuum ({prf:ref}`ex-dlo-not-continuum-categorical`).
{prf:ref}`rem-categoricity-history` is about the names of the two main methods.

On this page, $L$ is a first-order language and $|L|$ is the cardinality of its set of
symbols ({prf:ref}`def-first-order-language`). Structures may be empty;
$T\models\varphi$ means that the sentence $\varphi$ holds in every nonempty model of
the theory $T$ ({prf:ref}`def-semantic-consequence`), and $T$ is satisfiable if
it has a nonempty model ({prf:ref}`def-satisfiable-theory`). For a relation $\le$
on a set $P$ and $x,y\in P$, $x<y$ means that $x\le y$ and not $y\le x$. A
*preorder* is a reflexive and transitive relation, a *partial order* is an
antisymmetric preorder, and a *linear order* is a partial order in which any two
elements are comparable. A map $f$ between linearly ordered sets is *strictly
increasing* if $x<y$ implies $f(x)<f(y)$; such a map is injective, and $f(x)<f(y)$
implies $x<y$, since $y\le x$ would give $f(y)\le f(x)$. An *isomorphism* of
linearly ordered sets is a strictly increasing bijection.

(sec-los-vaught-test)=
## Categorical theories and the Łoś–Vaught test

:::{prf:definition} Categorical theory
:label: def-categorical-theory

Let $T$ be an $L$-theory and $\kappa\geq1$ a cardinal. The theory $T$ is
*$\kappa$-categorical*, or *categorical in $\kappa$*, if any two models of
$T$ of cardinality $\kappa$ are isomorphic. A theory without models of cardinality
$\kappa$ is $\kappa$-categorical by this definition; elsewhere it is required in addition
that $T$ has a model of cardinality $\kappa$.
:::

:::{prf:theorem} Łoś–Vaught test
:label: thm-vaught-test

Let $T$ be a satisfiable $L$-theory all of whose nonempty models are infinite, and let
$\kappa$ be a cardinal with $\kappa\geq\max(|L|,\aleph_0)$. If $T$ is
$\kappa$-categorical, then $T$ is complete.
:::

:::{prf:proof}
Suppose that $T$ is $\kappa$-categorical and not complete. Since $T$ is satisfiable,
there is a sentence $\varphi$ such that neither $T\models\varphi$ nor
$T\models\neg\varphi$. So there are a nonempty model $M$ of $T$ in which $\varphi$
fails and a nonempty model $N$ of $T$ in which $\neg\varphi$ fails, that is,
$M\models T\cup\{\neg\varphi\}$ and $N\models T\cup\{\varphi\}$. By hypothesis $M$ and
$N$ are infinite. So each of the theories $T\cup\{\neg\varphi\}$ and
$T\cup\{\varphi\}$ has an infinite model, and by
{prf:ref}`cor-lowenheim-skolem-theories` there are a model $M'$ of
$T\cup\{\neg\varphi\}$ and a model $N'$ of $T\cup\{\varphi\}$, both of cardinality
$\kappa$. Both are models of $T$, so they are isomorphic. Isomorphic structures
satisfy the same sentences ({prf:ref}`prop-satisfaction-isomorphism`), but
$\varphi$ holds in $N'$ and fails in $M'$, a contradiction.
:::

:::{prf:proposition}
:label: prop-empty-language-categorical

Every theory in the empty language, the language without symbols, is
$\kappa$-categorical for every cardinal $\kappa\geq1$.
:::

:::{prf:proof}
A structure for the empty language is a set, and an isomorphism of two such
structures is a bijection, since there are no functions and relations to preserve. Two
sets of the same cardinality $\kappa$ are in bijection.
:::

:::{prf:proposition} Infinite sets
:label: prop-infinite-sets-complete

Let $T_\infty$ be the theory, in the empty language, whose axioms say for every
$n\geq1$ that there are at least $n$ elements, so that the models of $T_\infty$ are
the infinite sets. The theory $T_\infty$ is complete. Hence a sentence of the empty
language holds in all infinite sets or in none.
:::

:::{prf:proof}
The set $\mathbb{N}$ is a model of $T_\infty$, so $T_\infty$ is satisfiable, and all
its models are infinite. The language has no symbols, and $T_\infty$ is
$\aleph_0$-categorical by {prf:ref}`prop-empty-language-categorical`. So
{prf:ref}`thm-vaught-test` applies with $\kappa=\aleph_0$. If $\varphi$ is a
sentence, then $T_\infty\models\varphi$ and $\varphi$ holds in all infinite sets, or
$T_\infty\models\neg\varphi$ and $\varphi$ holds in none.
:::

:::{prf:example}
:label: ex-categorical-not-complete

The hypothesis of {prf:ref}`thm-vaught-test` on finite models cannot be omitted.
The empty set of axioms is a satisfiable theory in the empty language. It
is $\kappa$-categorical for every $\kappa\geq1$, by
{prf:ref}`prop-empty-language-categorical`. It is not complete: the sentence
$\forall x\,\forall y\;x=y$ holds in a set with one element and fails in a set with
two elements. A second example is the theory of the Abelian groups in which $x+x=0$
for every element $x$: it is categorical in every infinite cardinal and not complete.
:::

(sec-order-axioms)=
## Axioms for orders

:::{prf:definition} Theories of orders
:label: def-order-language

The *language of orders* $L_\le$ has one symbol, the binary relation symbol $\le$.
Every set with a binary relation is an $L_\le$-structure, in particular every ordered
set. The formula $x<y$ is an abbreviation of $x\le y\wedge\neg\,y\le x$. The
*theory of preorders* consists of the sentences
$$
\forall x\;x\le x,\qquad
\forall x\,\forall y\,\forall z\,(x\le y\to(y\le z\to x\le z)).
$$
The *theory of partial orders* has in addition the axiom
$\forall x\,\forall y\,(x\le y\to(y\le x\to x=y))$, and the *theory of linear
orders* $\mathrm{LO}$ has in addition to these the axiom
$\forall x\,\forall y\,(x\le y\vee y\le x)$. These are also theories in every language
that contains the symbol $\le$.

A homomorphism between two ordered sets, as $L_\le$-structures, is an
order-preserving map, that is, a map $f$ such that $x\le y$ implies $f(x)\le f(y)$. The
embeddings between two linearly ordered sets are the strictly increasing maps, and the
isomorphisms are the isomorphisms of linearly ordered sets.
:::

:::{prf:proposition}
:label: prop-models-of-order-theories

Let $L$ be a language that contains the symbol $\le$, and let $M$ be an $L$-structure.
The structure $M$ is a model of the theory of preorders, of partial orders, or of linear
orders if and only if the relation $\le^M$ is, respectively, a preorder, a partial order,
or a linear order on the set $M$.
:::

:::{prf:proof}
By the definition of satisfaction, the four axioms of $\mathrm{LO}$ hold in $M$ if and
only if $\le^M$ is, respectively, reflexive, transitive, antisymmetric, and such that
$a\le^Mb$ or $b\le^Ma$ for all $a,b\in M$.
:::

:::{prf:proposition}
:label: prop-order-theories-universal

The theories of preorders, of partial orders, and of linear orders consist of universal
sentences. If $L$ is a language that contains the symbol $\le$, $M$ is an $L$-structure
that is a model of one of these three theories, and $f\colon N\to M$ is an embedding of
$L$-structures, then $N$ is a model of the same theory. In particular every
substructure of $M$ is a model of the same theory.
:::

:::{prf:proof}
Each of the four axioms has the form $\forall\bar x\,\theta(\bar x)$ with $\theta$
quantifier-free, so it is universal. Suppose that $\forall\bar x\,\theta(\bar x)$
holds in $M$, and let $\bar a$ be a tuple of elements of $N$. Then
$M\models\theta[f(\bar a)]$, and embeddings reflect quantifier-free formulas
({prf:ref}`prop-satisfaction-isomorphism`), so $N\models\theta[\bar a]$. Hence
$\forall\bar x\,\theta(\bar x)$ holds in $N$. The inclusion of a substructure is an
embedding.
:::

(sec-dense-linear-orders)=
## Dense linear orders without endpoints

:::{prf:definition} Dense linear orders without endpoints
:label: def-dense-linear-order-theory

Let $(P,\le)$ be a linearly ordered set. The order is *dense* if for all $x<y$ in
$P$ there is $z\in P$ with $x<z<y$. It is *without endpoints* if it has no greatest
and no least element, that is, if for every $x\in P$ there are $y,z\in P$ with $y<x<z$.
The *theory of dense linear orders without endpoints* $\mathrm{DLO}$ is the
$L_\le$-theory that consists of the axioms of $\mathrm{LO}$ and of the sentences

$$
\forall x\,\exists y\,\neg\,y\le x,\qquad
\forall x\,\exists y\,\neg\,x\le y,\qquad
\forall x\,\forall y\,(x<y\to\exists z\,(x<z\wedge z<y)).
$$

Elsewhere $<$ is taken instead of $\le$ as the symbol of the
language; in a linear order, $x\le y$ is equivalent to $\neg\,y<x$, so this changes
neither the models nor the isomorphisms. The sets $\mathbb{Q}$ and $\mathbb{R}$ with the
usual order are dense linear orders without endpoints, and so is the empty set.
:::

:::{prf:proposition}
:label: prop-models-of-dlo

Let $L$ be a language that contains the symbol $\le$, and let $M$ be an $L$-structure.
The structure $M$ is a model of $\mathrm{DLO}$ if and only if $\le^M$ is a dense linear
order without endpoints on the set $M$.
:::

:::{prf:proof}
By {prf:ref}`prop-models-of-order-theories`, $M$ is a model of $\mathrm{LO}$
if and only if $\le^M$ is a linear order. Suppose that this is the case. For
$a,b\in M$, $a<b$ holds if and only if $b\le^Ma$ fails, because $a\le^Mb$ or
$b\le^Ma$. So the first of the three further axioms holds in $M$ if and only if for
every $a\in M$ there is $b\in M$ with $a<b$, the second if and only if for every
$a\in M$ there is $b\in M$ with $b<a$, and the third if and only if the order is
dense.
:::

:::{prf:lemma}
:label: lem-point-between-finite-sets

Let $(Q,\le)$ be a nonempty dense linear order without endpoints, and let
$A,B\subseteq Q$ be finite sets with $a<b$ for all $a\in A$ and $b\in B$. There is
$q\in Q$ with $a<q$ for all $a\in A$ and $q<b$ for all $b\in B$.
:::

:::{prf:proof}
If $A$ and $B$ are nonempty, let $a_0$ be the greatest element of $A$ and $b_0$ the
least element of $B$. Then $a_0<b_0$, and by density there is $q$ with $a_0<q<b_0$.
If $A\neq\emptyset$ and $B=\emptyset$, there is $q>a_0$, as $Q$ has no greatest
element. If $A=\emptyset$ and $B\neq\emptyset$, there is $q<b_0$, as $Q$ has no least
element. If both are empty, any $q\in Q$ will do, and $Q$ is not empty.
:::

:::{prf:lemma}
:label: lem-one-point-extension-orders

Let $P$ be a linearly ordered set, $S\subseteq P$ a finite subset, and $p\in P$, and
let $Q$ be a nonempty dense linear order without endpoints. Every strictly increasing
map $f\colon S\to Q$ extends to a strictly increasing map $g\colon S\cup\{p\}\to Q$.
:::

:::{prf:proof}
If $p\in S$, let $g=f$. Suppose that $p\notin S$. Let $A=\{f(s):s\in S,\;s<p\}$ and
$B=\{f(s):s\in S,\;p<s\}$. If $s<p$ and $p<t$ with $s,t\in S$, then $s<t$ and so
$f(s)<f(t)$. By {prf:ref}`lem-point-between-finite-sets` there is $q\in Q$ with
$a<q$ for all $a\in A$ and $q<b$ for all $b\in B$. Let $g$ extend $f$ with $g(p)=q$.
For $s\in S$, $s<p$ implies $g(s)<g(p)$ and $p<s$ implies $g(p)<g(s)$, by the choice
of $q$. So $g$ is strictly increasing.
:::

:::{prf:theorem} Cantor's theorem on dense orders
:label: thm-cantor-dense-orders

Any two nonempty countable dense linear orders without endpoints are isomorphic. In
particular, every nonempty countable dense linear order without endpoints is isomorphic
to $(\mathbb{Q},\le)$.
:::

:::{prf:proof}
Let $P$ and $Q$ be nonempty countable dense linear orders without endpoints. Let
$p_0,p_1,\dots$ be a sequence that contains every element of $P$ and $q_0,q_1,\dots$
a sequence that contains every element of $Q$; repetitions are allowed. We construct
finite sets $\emptyset=S_0\subseteq S_1\subseteq\cdots$ of elements of $P$ and
strictly increasing maps $f_n\colon S_n\to Q$ such that $f_{n+1}$ extends $f_n$,
$p_n\in S_{2n+1}$, and $q_n\in f_{2n+2}(S_{2n+2})$ for every $n$.

Let $f_0$ be the empty map. Given $f_{2n}$,
{prf:ref}`lem-one-point-extension-orders` gives a strictly increasing extension
$f_{2n+1}\colon S_{2n}\cup\{p_n\}\to Q$ of $f_{2n}$. Given $f_{2n+1}$, its inverse is
a strictly increasing map from the finite subset $f_{2n+1}(S_{2n+1})$ of $Q$ to $P$.
Since $P$ is a nonempty dense linear order without endpoints, the same lemma gives a
strictly increasing extension $g$ of the inverse to $f_{2n+1}(S_{2n+1})\cup\{q_n\}$.
Let $f_{2n+2}$ be the inverse of $g$. It is a strictly increasing map that extends
$f_{2n+1}$, its domain is finite and $q_n$ is one of its values.

Let $f=\bigcup_nf_n$. Any two elements of the domain of $f$ lie in some $S_n$, so $f$ is
well defined and strictly increasing. Its domain contains every $p_n$ and its image
contains every $q_n$. So $f\colon P\to Q$ is an isomorphism. The second statement is the
case $Q=\mathbb{Q}$.
:::

:::{prf:theorem}
:label: thm-countable-orders-embed-dense

Let $P$ be a countable linearly ordered set and $Q$ a dense linear order with at
least two elements, with or without endpoints. There is a strictly increasing map
$P\to Q$. In particular, every countable linearly ordered set is isomorphic to a
subset of $\mathbb{Q}$.
:::

:::{prf:proof}
Choose $x<y$ in $Q$ and let $I=\{q\in Q:x<q<y\}$, with the order of $Q$. The set $I$
is nonempty, as $Q$ is dense. It is dense, since an element of $Q$ between two
elements of $I$ lies in $I$. It has no greatest element: for $q\in I$ there is
$r\in Q$ with $q<r<y$, and $r\in I$. In the same way, an element between $x$ and $q$
shows that $q$ is not the least element of $I$. So $I$ is a nonempty dense linear
order without endpoints.

If $P$ is empty, the empty map is strictly increasing. Otherwise let $p_0,p_1,\dots$
be a sequence that contains every element of $P$. By
{prf:ref}`lem-one-point-extension-orders`, applied successively to $p_0,p_1,\dots$,
there are strictly increasing maps $f_n\colon\{p_0,\dots,p_{n-1}\}\to I$, with $f_0$
the empty map, such that $f_{n+1}$ extends $f_n$. Their union is a map
$f\colon P\to I\subseteq Q$. Any two elements of $P$ lie in the domain of some $f_n$,
so $f$ is strictly increasing. It is an isomorphism from $P$ to its image.
:::

(sec-dense-linear-orders-completeness)=
## Completeness and uncountable models

:::{prf:theorem} Completeness of $\mathrm{DLO}$
:label: thm-dlo-complete

Let $\mathrm{DLO}$ be the theory of dense linear orders without endpoints.

1. Every nonempty model of $\mathrm{DLO}$ is infinite.
1. The theory $\mathrm{DLO}$ is $\aleph_0$-categorical.
1. The theory $\mathrm{DLO}$ is complete.
1. Any two nonempty dense linear orders without endpoints are elementarily
   equivalent. For example, $(\mathbb{Q},\le)$ and $(\mathbb{R},\le)$ satisfy the same
   sentences of the language of orders.
:::

:::{prf:proof}
(1) A nonempty finite linearly ordered set has a greatest element, and a model of
$\mathrm{DLO}$ has none. (2) Two models of $\mathrm{DLO}$ of cardinality $\aleph_0$
are nonempty countable dense linear orders without endpoints
({prf:ref}`prop-models-of-dlo`). They are isomorphic as ordered sets by
{prf:ref}`thm-cantor-dense-orders`, hence as $L_\le$-structures. (3)
$\mathrm{DLO}$ has the nonempty model $\mathbb{Q}$, its nonempty models are infinite
by (1), its language has one symbol, and it is $\aleph_0$-categorical by (2). So it
is complete by {prf:ref}`thm-vaught-test`, with $\kappa=\aleph_0$. (4) Let $M$ and
$N$ be nonempty models of $\mathrm{DLO}$ and $\varphi$ a sentence. By (3), either
$\mathrm{DLO}\models\varphi$, and $\varphi$ holds in $M$ and in $N$, or
$\mathrm{DLO}\models\neg\varphi$, and $\varphi$ fails in both.
:::

:::{prf:example}
:label: ex-dlo-not-continuum-categorical

The theory $\mathrm{DLO}$ is not categorical in the cardinality of $\mathbb{R}$. The
ordered set $\mathbb{R}\setminus\{0\}$ has the same cardinality as $\mathbb{R}$, and
it is a dense linear order without endpoints: between two of its elements there are
infinitely many real numbers. In $\mathbb{R}$ every nonempty set with an upper bound
has a least upper bound. In $\mathbb{R}\setminus\{0\}$ the set of negative numbers
has upper bounds, the positive numbers, but no least one. So $\mathbb{R}$ and
$\mathbb{R}\setminus\{0\}$ are not isomorphic, although they satisfy the same
sentences of the language of orders by {prf:ref}`thm-dlo-complete`(4). For every
uncountable cardinal $\kappa$ there are $2^\kappa$ dense linear orders of cardinality
$\kappa$, no two of them isomorphic. The
theory of algebraically closed fields of a fixed characteristic shows the opposite
behaviour: it is categorical in all uncountable cardinals, compare
{prf:ref}`thm-acf-categorical`.
:::

:::{prf:remark} Names of the methods
:label: rem-categoricity-history

The proof of {prf:ref}`thm-cantor-dense-orders` is the model of the method of back and forth: a
finite isomorphism is extended by one point at a time, and the points are taken alternately from the two orders, so that the union of the finite maps is defined everywhere and is surjective. If the
points are taken from one order only, the union is an embedding. {prf:ref}`thm-vaught-test` is also called Vaught's test.
:::

% history

In 1895 Cantor proved that every countably infinite dense linear order without
endpoints is isomorphic to the order of the rational numbers
(§9, pp. 504–506 of {cite}`Cantor1895`). He took the points of one order in turn and
chose for each the first point in an enumeration of the other order that respected
all earlier comparisons. He proved separately by induction that every point of the
second order occurred.

Hodges attributes the back-and-forth argument to Huntington and Hausdorff
(p. 128 of {cite}`Hodges1993`). Huntington's account appeared in July 1905. Citing
Cantor, he alternated between the two enumerations, skipping points already
paired (§45, p. 178 of {cite}`Huntington1905`). His rule for finding the
next partner assumes that the first $n$ points of one enumeration are paired
with the first $n$ of the other. The earlier choices need not have this property. For the
history of the argument Hodges refers to Plotkin (p. 128 of {cite}`Hodges1993`).
The proof of {prf:ref}`thm-cantor-dense-orders` uses all the pairs already chosen
to determine the interval in which the next partner must lie. Hausdorff also
used the method in his treatise of 1914 {cite:p}`Hausdorff1914`.

A system of axioms was called categorical by Veblen in 1904, in a paper on the axioms of
geometry, if all its models are isomorphic ({cite}`Veblen1904`; p. 650 of {cite}`Hodges1993`). A
first-order theory with infinite models never has this property. Langford proved in 1926 that
every first-order sentence about dense orders can be proved or refuted from the axioms, once it
is settled whether there are a first and a last element {cite:p}`Langford1926`. The proof
reduces the number of variables of the sentence step by step. It gives the completeness of
$\mathrm{DLO}$ in {prf:ref}`thm-dlo-complete`, without the use of countable models.

Categoricity in a cardinal was introduced in 1954 by Łoś {cite:p}`Los1954Categoricity` and by
Vaught ({cite}`Vaught1954`; p. 650 of {cite}`Hodges1993`). Both pointed out
{prf:ref}`thm-vaught-test` (p. 315, footnote 17 of {cite}`Vaught1961`; p. 319 of
{cite}`Hodges1993`). Łoś also asked whether a theory in a countable language that is categorical
in one uncountable cardinal is categorical in all of them. Morley proved this in 1965
({cite}`Morley1965`; p. 650 of {cite}`Hodges1993`).

The part on categoricity follows Marker (Section 2.2 of {cite}`Marker2002`); Tent and Ziegler
call the theorem of Łoś and Vaught Vaught's test (Theorem 2.3.4 of {cite}`TentZiegler2012`).
Hodges requires of a theory that is categorical in $\kappa$ that it has a model of cardinality
$\kappa$ (p. 43 of {cite}`Hodges1993`). The theorem on countable dense orders is taken from Jech
(Theorem 4.3 of {cite}`Jech2003`), and the deduction that $\mathrm{DLO}$ is complete from Marker
(Theorem 2.4.1 of {cite}`Marker2002`).

% formalisation-note

The statements on this page are formalised in Mathlib, in the files
`Mathlib/ModelTheory/Order.lean`, `Mathlib/ModelTheory/Complexity.lean`,
and `Mathlib/ModelTheory/Satisfiability.lean`, all by Aaron Anderson, and, for the
theorems on countable orders, in the file
`Mathlib/Order/CountableDenseLinearOrder.lean`, by David Wärn.
{prf:ref}`ex-categorical-not-complete`
and {prf:ref}`ex-dlo-not-continuum-categorical` are not in Mathlib.
