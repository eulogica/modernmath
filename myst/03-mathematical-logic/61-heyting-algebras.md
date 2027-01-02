---
description: "Heyting algebras are lattices with an implication, the algebraic counterpart of intuitionistic propositional logic. The open sets of a space are the main example."
---

(sec-heyting-algebras)=
# Heyting algebras

A Heyting algebra is a lattice with a least element in which, for any two elements $a$
and $b$, there is a largest element $a\Rightarrow b$ whose meet with $a$ lies below $b$.
Heyting algebras are to intuitionistic propositional logic what Boolean algebras are to
classical propositional logic: meet, join, and $\Rightarrow$ interpret conjunction,
disjunction, and implication, and the pseudocomplement $\neg a=a\Rightarrow0$ interprets
negation. The open subsets of a topological space $X$ form a Heyting algebra, in which
$U\Rightarrow V$ is the interior of $(X\setminus U)\cup V$ and $\neg U$ is the interior of
$X\setminus U$. In the real line, for example, the open set $U=\mathbb{R}\setminus\{0\}$
has $\neg U=\emptyset$ and $\neg\neg U=\mathbb{R}$, so that $\neg\neg U\neq U$, and the
open half-line $V=(0,\infty)$ has $V\cup\neg V=\mathbb{R}\setminus\{0\}$: the law of
double negation and the law of excluded middle both fail. Every Heyting algebra is
isomorphic to a subalgebra of such an algebra of open sets.

This page defines lattices and Boolean algebras ({prf:ref}`def-lattice`) and Heyting algebras
({prf:ref}`def-heyting-algebra`). It shows that the implication is determined by the order and
that Heyting algebras are distributive lattices ({prf:ref}`prop-heyting-adjunction`), and it
gives the rules of computation of the implication ({prf:ref}`prop-implication-rules`) and of the
pseudocomplement ({prf:ref}`prop-pseudocomplement-rules`). Heyting algebras can also be defined by identities
alone ({prf:ref}`prop-heyting-identities`). Boolean algebras, bounded chains, and
products of Heyting algebras are Heyting algebras ({prf:ref}`prop-heyting-examples`), and a
Heyting algebra is a Boolean algebra exactly when $a\vee\neg a=1$ for every $a$, or
$\neg\neg a=a$ for every $a$ ({prf:ref}`thm-boolean-heyting`). The complete Heyting algebras are
the frames ({prf:ref}`def-frame` and {prf:ref}`thm-frame-heyting`); among them are the finite
distributive lattices ({prf:ref}`cor-finite-distributive-heyting`) and the lattices of open sets
of topological spaces ({prf:ref}`thm-open-sets-heyting`), and {prf:ref}`ex-heyting-not-boolean`
works out the open sets of $\mathbb{R}$ above. A complete distributive lattice need not be a
Heyting algebra ({prf:ref}`ex-distributive-not-heyting`). After the homomorphisms of Heyting algebras
({prf:ref}`def-heyting-homomorphism`), the page shows that the regular elements, those with
$\neg\neg a=a$ ({prf:ref}`def-regular-element`), form a Boolean algebra, onto which
$a\mapsto\neg\neg a$ is a homomorphism ({prf:ref}`thm-regular-boolean`); for the open sets of a
space they are the regular open sets ({prf:ref}`cor-regular-open-sets`). For a frame this Boolean
algebra is complete ({prf:ref}`thm-regular-elements-frame`). Finally it proves, with
prime filters ({prf:ref}`def-lattice-filter` and {prf:ref}`lem-prime-filter`), that every
Heyting algebra is isomorphic to a subalgebra of the algebra of open sets of a topological space
({prf:ref}`thm-heyting-representation`), and that the homomorphisms to the two-element algebra
correspond to the maximal filters and separate the elements exactly when the algebra is Boolean
({prf:ref}`prop-two-valued-heyting-homomorphisms`). {prf:ref}`rem-heyting-logic` describes the connection
of these algebras with intuitionistic logic.

Partial orders and chains are as in {prf:ref}`def-chain-partial-order`. The least
and the greatest element of a lattice, when they exist, are written $0$ and $1$. For a
topological space $X$, $\mathcal{O}(X)$ is the set of its open subsets, and for
$A\subseteq X$, $\operatorname{int}(A)$ is the interior of $A$, the union of the open sets
contained in $A$, and $\overline{A}$ is its closure, the intersection of the closed sets
that contain $A$. Thus $X\setminus\overline{A}=\operatorname{int}(X\setminus A)$, since an
open set is disjoint from $A$ if and only if its complement is a closed set that contains
$A$.

(sec-heyting-implication)=
## Lattices, implication, and pseudocomplement

:::{prf:definition} Lattice, Boolean algebra
:label: def-lattice

A *lattice* is a partially ordered set $L$ in which any two elements $a,b$ have a
least upper bound $a\vee b$, their *join*, and a greatest lower bound $a\wedge b$,
their *meet*. Equivalently, a lattice is a set with two binary operations $\vee$ and
$\wedge$ that are commutative and associative and satisfy $(a\wedge b)\vee b=b$ and
$a\wedge(a\vee b)=a$; the order is then given by $a\leq b$ if and only if $a\vee b=b$,
that is, $a\wedge b=a$. A lattice is
*bounded* if it has a least element $0$ and a greatest element $1$. It is
*distributive* if $a\wedge(b\vee c)=(a\wedge b)\vee(a\wedge c)$ for all $a,b,c$; then
also $a\vee(b\wedge c)=(a\vee b)\wedge(a\vee c)$ for all $a,b,c$. It is *complete* if every subset $S$ has a
least upper bound $\bigvee S$; then every subset $S$ also has a greatest lower bound
$\bigwedge S$, the least upper bound of the set of lower bounds of $S$. In a bounded
lattice, a *complement* of an element $a$ is an element $b$ with $a\vee b=1$ and
$a\wedge b=0$. A *Boolean algebra* is a bounded distributive lattice in which every
element has a complement. A *lattice
homomorphism* is a map between lattices that preserves the join and the meet of any two
elements; it then preserves the order.
:::

:::{prf:definition} Heyting algebra
:label: def-heyting-algebra

A *Heyting algebra* is a lattice $H$ with a least element $0$ and a binary operation
$\Rightarrow$ on $H$, the *implication*, such that for all $a,b,c\in H$
$$
c\leq a\Rightarrow b\quad\text{if and only if}\quad c\wedge a\leq b.
$$
The *pseudocomplement* of $a\in H$ is $\neg a=a\Rightarrow0$. A *complete
Heyting algebra* is a Heyting algebra that is a complete lattice. A lattice,
with or without a
least element, that has an operation $\Rightarrow$ with this property is also called a relatively
pseudo-complemented lattice, and $a\Rightarrow b$ the pseudo-complement of $a$ relative to
$b$. Heyting algebras are also called pseudo-Boolean algebras.
:::

:::{prf:proposition} Implication and order
:label: prop-heyting-adjunction

Let $H$ be a Heyting algebra and let $a,b\in H$.

1. The element $a\Rightarrow b$ is the largest $c\in H$ with $c\wedge a\leq b$. In
   particular, a lattice with a least element carries at most one operation $\Rightarrow$
   that makes it a Heyting algebra, and $\neg a$ is the largest $c\in H$ with $c\wedge a=0$.
1. The lattice $H$ has a greatest element $1$, equal to $a\Rightarrow a$ for every
   $a\in H$, and $a\Rightarrow b=1$ if and only if $a\leq b$.
1. If a subset $S$ of $H$ has a least upper bound $\bigvee S$, then $a\wedge\bigvee S$
   is the least upper bound of the set $\{a\wedge s:s\in S\}$. In particular,
   $a\wedge(b\vee c)=(a\wedge b)\vee(a\wedge c)$ for all $a,b,c\in H$, and $H$ is a bounded
   distributive lattice.

:::

:::{prf:proof}
(1) Taking $c=a\Rightarrow b$ in the definition gives $(a\Rightarrow b)\wedge a\leq b$, and
every $c$ with $c\wedge a\leq b$ satisfies $c\leq a\Rightarrow b$. So $a\Rightarrow b$ is
the largest element of the set $\{c:c\wedge a\leq b\}$, which depends only on the order;
two operations that make $H$ a Heyting algebra therefore agree. Since $0$ is the least
element, $c\wedge a\leq0$ means $c\wedge a=0$, which gives the assertion on $\neg a$.

(2) For every $c\in H$ we have $c\wedge a\leq a$, so $c\leq a\Rightarrow a$; thus
$a\Rightarrow a$ is the greatest element of $H$. Then $a\Rightarrow b=1$ if and only if
$1\leq a\Rightarrow b$, that is, $1\wedge a\leq b$, that is, $a\leq b$.

(3) For $s\in S$ we have $a\wedge s\leq a\wedge\bigvee S$, so $a\wedge\bigvee S$ is an
upper bound of $\{a\wedge s:s\in S\}$. Let $u$ be another upper bound. For $s\in S$,
$s\wedge a\leq u$, so $s\leq a\Rightarrow u$; hence $\bigvee S\leq a\Rightarrow u$, that
is, $\bigvee S\wedge a\leq u$. The case $S=\{b,c\}$ is the distributive law, and $H$ is
bounded by (2).
:::

:::{prf:proposition} Rules for the implication
:label: prop-implication-rules

Let $H$ be a Heyting algebra and let $a,a',b,b',c\in H$.

1. $b\leq a\Rightarrow b$, $a\wedge(a\Rightarrow b)=a\wedge b$, and
   $(a\Rightarrow b)\wedge b=b$.
1. $1\Rightarrow b=b$, $a\Rightarrow1=1$, and $0\Rightarrow b=1$.
1. $a\Rightarrow(b\wedge c)=(a\Rightarrow b)\wedge(a\Rightarrow c)$ and
   $(a\vee b)\Rightarrow c=(a\Rightarrow c)\wedge(b\Rightarrow c)$.
1. $a\Rightarrow(b\Rightarrow c)=(a\wedge b)\Rightarrow c$.
1. $(a\Rightarrow b)\wedge(b\Rightarrow c)\leq a\Rightarrow c$.
1. If $a'\leq a$ and $b\leq b'$, then $a\Rightarrow b\leq a'\Rightarrow b'$.

:::

:::{prf:proof}
Each equality $x=y$ below is proved by showing that an arbitrary $d\in H$ satisfies
$d\leq x$ if and only if $d\leq y$, with the definition of a Heyting algebra.

(1) From $b\wedge a\leq b$ we get $b\leq a\Rightarrow b$. By
{prf:ref}`prop-heyting-adjunction`(1), $a\wedge(a\Rightarrow b)\leq b$, and also
$a\wedge(a\Rightarrow b)\leq a$, so $a\wedge(a\Rightarrow b)\leq a\wedge b$; conversely
$a\wedge b\leq a$ and $a\wedge b\leq b\leq a\Rightarrow b$. The last equality follows from
$b\leq a\Rightarrow b$.

(2) We have $d\leq1\Rightarrow b$ if and only if $d=d\wedge1\leq b$. Every $d$ satisfies
$d\wedge a\leq1$ and $d\wedge0=0\leq b$, so $d\leq a\Rightarrow1$ and
$d\leq0\Rightarrow b$.

(3) We have $d\leq a\Rightarrow(b\wedge c)$ if and only if $d\wedge a\leq b\wedge c$, that
is, $d\wedge a\leq b$ and $d\wedge a\leq c$, that is, $d\leq a\Rightarrow b$ and
$d\leq a\Rightarrow c$. By {prf:ref}`prop-heyting-adjunction`(3),
$d\wedge(a\vee b)=(d\wedge a)\vee(d\wedge b)$, so $d\leq(a\vee b)\Rightarrow c$ if and only
if $d\wedge a\leq c$ and $d\wedge b\leq c$, that is, $d\leq a\Rightarrow c$ and
$d\leq b\Rightarrow c$.

(4) We have $d\leq a\Rightarrow(b\Rightarrow c)$ if and only if
$d\wedge a\leq b\Rightarrow c$, that is, $d\wedge a\wedge b\leq c$, that is,
$d\leq(a\wedge b)\Rightarrow c$.

(5) Let $d=(a\Rightarrow b)\wedge(b\Rightarrow c)$. By (1),
$d\wedge a\leq(a\wedge(a\Rightarrow b))\wedge(b\Rightarrow c)\leq
b\wedge(b\Rightarrow c)\leq c$, so $d\leq a\Rightarrow c$.

(6) We have $(a\Rightarrow b)\wedge a'\leq(a\Rightarrow b)\wedge a\leq b\leq b'$, so
$a\Rightarrow b\leq a'\Rightarrow b'$.
:::

:::{prf:proposition} Heyting algebras by identities
:label: prop-heyting-identities

Let $L$ be a lattice with a least element $0$ and a greatest element $1$, and let
$\Rightarrow$ be a binary operation on $L$. Then $L$ is a Heyting algebra with the
implication $\Rightarrow$ if and only if the following identities hold for all $a,b,c\in L$:

1. $a\Rightarrow a=1$;
2. $a\wedge(a\Rightarrow b)=a\wedge b$;
3. $b\wedge(a\Rightarrow b)=b$;
4. $a\Rightarrow(b\wedge c)=(a\Rightarrow b)\wedge(a\Rightarrow c)$.

It is not assumed that $L$ is distributive. Since lattices with $0$ and $1$ are defined by identities as
well, Heyting algebras are the sets with operations $\vee$, $\wedge$, $\Rightarrow$ and elements $0$, $1$
that satisfy a certain finite list of identities.
:::

:::{prf:proof}
In a Heyting algebra, (1) is {prf:ref}`prop-heyting-adjunction`(2), and (2), (3), and (4) are
contained in {prf:ref}`prop-implication-rules`(1) and (3).

Conversely, suppose that the identities hold, and let $a,b,c\in L$. If $c\leq a\Rightarrow b$, then
$c\wedge a\leq(a\Rightarrow b)\wedge a=a\wedge b\leq b$ by (2). For the other direction, note first that
$a\Rightarrow x\leq a\Rightarrow y$ whenever $x\leq y$, since then
$a\Rightarrow x=a\Rightarrow(x\wedge y)=(a\Rightarrow x)\wedge(a\Rightarrow y)$ by (4). Moreover, by (4)
and (1), $a\Rightarrow(c\wedge a)=(a\Rightarrow c)\wedge(a\Rightarrow a)=a\Rightarrow c$. So, if
$c\wedge a\leq b$, then, by (3),
$$
c\leq a\Rightarrow c=a\Rightarrow(c\wedge a)\leq a\Rightarrow b.
$$
Hence $c\leq a\Rightarrow b$ if and only if $c\wedge a\leq b$, and $L$ is a Heyting algebra with the
implication $\Rightarrow$.

A set with two operations $\vee$ and $\wedge$ is a lattice if and only if the identities of
{prf:ref}`def-lattice` hold, and then $0$ is its least element and $1$ its greatest element if and only
if $0\wedge a=0$ and $a\wedge1=a$ for every $a$. This gives the last assertion.
:::

:::{prf:proposition} Rules for the pseudocomplement
:label: prop-pseudocomplement-rules

Let $H$ be a Heyting algebra and let $a,b\in H$.

1. $a\wedge\neg a=0$, $\neg0=1$, and $\neg1=0$.
1. If $a\leq b$, then $\neg b\leq\neg a$. Moreover $a\leq\neg\neg a$ and
   $\neg\neg\neg a=\neg a$.
1. $\neg(a\vee b)=\neg a\wedge\neg b$, $\neg a\vee\neg b\leq\neg(a\wedge b)$, and
   $\neg a\vee b\leq a\Rightarrow b$.
1. $\neg\neg(a\wedge b)=\neg\neg a\wedge\neg\neg b$ and
   $\neg\neg(a\Rightarrow b)=\neg\neg a\Rightarrow\neg\neg b$.

:::

:::{prf:proof}
Recall from {prf:ref}`prop-heyting-adjunction`(1) that $c\wedge a=0$ if and only if
$c\leq\neg a$.

(1) By {prf:ref}`prop-implication-rules`(1),
$a\wedge\neg a=a\wedge(a\Rightarrow0)=a\wedge0=0$. By
{prf:ref}`prop-heyting-adjunction`(2), $\neg0=0\Rightarrow0=1$, and by
{prf:ref}`prop-implication-rules`(2), $\neg1=1\Rightarrow0=0$.

(2) If $a\leq b$, then $\neg b=b\Rightarrow0\leq a\Rightarrow0=\neg a$ by
{prf:ref}`prop-implication-rules`(6). From $a\wedge\neg a=0$ we get
$a\leq\neg\neg a$. Applied to $\neg a$, this gives $\neg a\leq\neg\neg\neg a$, and applying
the first assertion to $a\leq\neg\neg a$ gives $\neg\neg\neg a\leq\neg a$.

(3) By {prf:ref}`prop-implication-rules`(3),
$\neg(a\vee b)=(a\vee b)\Rightarrow0=(a\Rightarrow0)\wedge(b\Rightarrow0)$. Since
$a\wedge b\leq a$ and $a\wedge b\leq b$, (2) gives $\neg a\leq\neg(a\wedge b)$ and
$\neg b\leq\neg(a\wedge b)$. Since $\neg a\wedge a=0\leq b$, we have
$\neg a\leq a\Rightarrow b$, and $b\leq a\Rightarrow b$ by
{prf:ref}`prop-implication-rules`(1).

(4) Applying (2) twice, $\neg\neg$ preserves the order, so
$\neg\neg(a\wedge b)\leq\neg\neg a\wedge\neg\neg b$. For the converse, note first that
$x\Rightarrow y\leq\neg y\Rightarrow\neg x$ for all $x,y\in H$, since
$(x\Rightarrow y)\wedge\neg y\wedge x\leq y\wedge\neg y=0$. By
{prf:ref}`prop-implication-rules`(4),
$\neg(a\wedge b)=(a\wedge b)\Rightarrow0=a\Rightarrow(b\Rightarrow0)=a\Rightarrow\neg b$,
and applying the inequality just proved twice, together with (2),
$$
a\Rightarrow\neg b\leq\neg\neg b\Rightarrow\neg a\leq\neg\neg a\Rightarrow\neg\neg\neg b
=\neg\neg a\Rightarrow\neg b.
$$
Hence $\neg\neg a\wedge\neg(a\wedge b)\leq\neg\neg a\wedge(\neg\neg a\Rightarrow\neg b)
\leq\neg b$, so $\neg\neg a\wedge\neg\neg b\wedge\neg(a\wedge b)\leq\neg b\wedge\neg\neg b
=0$ by (1), and therefore $\neg\neg a\wedge\neg\neg b\leq\neg\neg(a\wedge b)$.

For the implication, $(a\Rightarrow b)\wedge a\leq b$ and the first part give
$\neg\neg(a\Rightarrow b)\wedge\neg\neg a=\neg\neg((a\Rightarrow b)\wedge a)\leq\neg\neg b$,
so $\neg\neg(a\Rightarrow b)\leq\neg\neg a\Rightarrow\neg\neg b$. Conversely,
$b\leq a\Rightarrow b$ and $\neg a\leq a\Rightarrow b$ by (3), so (2) gives
$\neg(a\Rightarrow b)\leq\neg b$ and $\neg(a\Rightarrow b)\leq\neg\neg a$. Hence
$(\neg\neg a\Rightarrow\neg\neg b)\wedge\neg(a\Rightarrow b)\leq
(\neg\neg a\Rightarrow\neg\neg b)\wedge\neg\neg a\wedge\neg b\leq\neg\neg b\wedge\neg b=0$,
and therefore $\neg\neg a\Rightarrow\neg\neg b\leq\neg\neg(a\Rightarrow b)$.
:::

(sec-boolean-frames-open-sets)=
## Boolean algebras, frames, and open sets

:::{prf:proposition} Examples of Heyting algebras
:label: prop-heyting-examples

1. Every Boolean algebra $B$ is a Heyting algebra, with $a\Rightarrow b=a'\vee b$,
   where $a'$ is a complement of $a$; then $\neg a=a'$.
1. Every chain $C$ with a least element $0$ and a greatest element $1$ is a Heyting
   algebra, with $a\Rightarrow b=1$ if $a\leq b$ and $a\Rightarrow b=b$ otherwise. Thus
   $\neg0=1$, and $\neg a=0$ for $a\neq0$.
1. The product $\prod_{i\in I}H_i$ of a family of Heyting algebras, ordered
   coordinatewise, is a Heyting algebra, with coordinatewise operations.

:::

:::{prf:proof}
(1) Let $a,b,c\in B$ and let $a'$ be a complement of $a$. If $c\leq a'\vee b$, then
$c\wedge a\leq(a'\vee b)\wedge a=(a'\wedge a)\vee(b\wedge a)=b\wedge a\leq b$. If
$c\wedge a\leq b$, then $c=c\wedge(a\vee a')=(c\wedge a)\vee(c\wedge a')\leq b\vee a'$. So
$a\Rightarrow b=a'\vee b$ makes $B$ a Heyting algebra, and $\neg a=a'\vee0=a'$.

(2) A chain is a lattice in which $a\vee b$ is the larger and $a\wedge b$ the smaller of
$a$ and $b$. Let $a,b,c\in C$. If $a\leq b$, then $c\wedge a\leq a\leq b$ and
$c\leq1=a\Rightarrow b$ for every $c$. Otherwise $b<a$; if $c\leq b$, then
$c\wedge a\leq c\leq b$, and if $b<c$, then $c\wedge a$ is one of $c$ and $a$, both larger
than $b$. So $c\wedge a\leq b$ if and only if $c\leq b=a\Rightarrow b$. The pseudocomplement
$\neg a=a\Rightarrow0$ is $1$ if $a\leq0$, that is, $a=0$, and $0$ otherwise.

(3) In the product, the join, the meet, and the least element are coordinatewise, and for
$a,b,c$ in the product, $c\leq a\Rightarrow b$ means $c_i\leq a_i\Rightarrow b_i$, that is,
$c_i\wedge a_i\leq b_i$, for every $i\in I$, which means $c\wedge a\leq b$.
:::

:::{prf:theorem} Boolean Heyting algebras
:label: thm-boolean-heyting

For a Heyting algebra $H$ the following are equivalent:

1. $H$ is a Boolean algebra, that is, every element of $H$ has a complement;
1. $a\vee\neg a=1$ for every $a\in H$;
1. $\neg\neg a=a$ for every $a\in H$.

In this case $\neg a$ is the only complement of $a$, and $a\Rightarrow b=\neg a\vee b$ for
all $a,b\in H$. Elsewhere a Boolean algebra is defined as a Heyting algebra in which
$a\vee\neg a=1$ for every $a$.
:::

:::{prf:proof}
By {prf:ref}`prop-heyting-adjunction`, $H$ is a bounded distributive lattice, and an
element $c$ satisfies $c\wedge a=0$ if and only if $c\leq\neg a$.

(1) implies (2). Let $a'$ be a complement of $a$. Then $a'\wedge a=0$, so $a'\leq\neg a$,
and $1=a\vee a'\leq a\vee\neg a$.

(2) implies (3). By {prf:ref}`prop-pseudocomplement-rules`(1), applied to $\neg a$,
$\neg\neg a\wedge\neg a=0$, so
$\neg\neg a=\neg\neg a\wedge(a\vee\neg a)=(\neg\neg a\wedge a)\vee(\neg\neg a\wedge\neg a)
=\neg\neg a\wedge a\leq a$. Also $a\leq\neg\neg a$, by
{prf:ref}`prop-pseudocomplement-rules`(2).

(3) implies (1). By {prf:ref}`prop-pseudocomplement-rules`(3) and (1),
$\neg(a\vee\neg a)=\neg a\wedge\neg\neg a=0$, so
$a\vee\neg a=\neg\neg(a\vee\neg a)=\neg0=1$. With $a\wedge\neg a=0$, this says that
$\neg a$ is a complement of $a$.

Suppose now that these conditions hold, and let $a'$ be a complement of $a$. As in the
proof that (1) implies (2), $a'\leq\neg a$, and
$\neg a=\neg a\wedge(a\vee a')=(\neg a\wedge a)\vee(\neg a\wedge a')=\neg a\wedge a'\leq
a'$; so $a'=\neg a$. By {prf:ref}`prop-pseudocomplement-rules`(3),
$\neg a\vee b\leq a\Rightarrow b$, and conversely
$a\Rightarrow b=(a\Rightarrow b)\wedge(a\vee\neg a)=((a\Rightarrow b)\wedge a)\vee
((a\Rightarrow b)\wedge\neg a)\leq b\vee\neg a$.
:::

:::{prf:definition} Frame
:label: def-frame

A *frame* is a complete lattice $L$ that satisfies the infinite distributive law
$$
a\wedge\bigvee_{i\in I}b_i=\bigvee_{i\in I}(a\wedge b_i)
$$
for every $a\in L$ and every family $(b_i)_{i\in I}$ of elements of $L$.
:::

:::{prf:theorem} Frames are complete Heyting algebras
:label: thm-frame-heyting

A complete lattice $L$ is a frame if and only if it is a Heyting algebra for some operation
$\Rightarrow$. In this case $a\Rightarrow b=\bigvee\{c\in L:c\wedge a\leq b\}$ for all
$a,b\in L$.
:::

:::{prf:proof}
If $L$ is a Heyting algebra, {prf:ref}`prop-heyting-adjunction`(3), applied to
the set $\{b_i:i\in I\}$, gives the infinite distributive law, so $L$ is a frame, and by
{prf:ref}`prop-heyting-adjunction`(1) $a\Rightarrow b$ is the largest element of
the set $\{c:c\wedge a\leq b\}$, hence its least upper bound.

Conversely, let $L$ be a frame, with least element $\bigvee\emptyset$, and put
$a\Rightarrow b=\bigvee\{c\in L:c\wedge a\leq b\}$. If $c\wedge a\leq b$, then
$c\leq a\Rightarrow b$. If $c\leq a\Rightarrow b$, then by the infinite distributive law
$$
c\wedge a\leq(a\Rightarrow b)\wedge a=\bigvee\{d\wedge a:d\in L,\ d\wedge a\leq b\}\leq b.
$$
So $L$ is a Heyting algebra.
:::

:::{prf:corollary} Finite distributive lattices
:label: cor-finite-distributive-heyting

Every finite nonempty distributive lattice is a complete Heyting algebra.
:::

:::{prf:proof}
Let $L$ be a finite nonempty distributive lattice. The meet of all the elements of $L$ is a
least element $0$, which is the least upper bound of the empty set, and a nonempty subset
$\{s_1,\dots,s_n\}$ has the least upper bound $s_1\vee\dots\vee s_n$; so $L$ is complete.
For $a\in L$ and a family $(b_i)_{i\in I}$, the set $\{b_i:i\in I\}$ is finite. If it is
empty, both sides of the infinite distributive law are $0$. Otherwise it is a set
$\{s_1,\dots,s_n\}$ and $\{a\wedge b_i:i\in I\}=\{a\wedge s_1,\dots,a\wedge s_n\}$, so the
law says $a\wedge(s_1\vee\dots\vee s_n)=(a\wedge s_1)\vee\dots\vee(a\wedge s_n)$, which
follows from the distributive law by induction on $n$. So $L$ is a frame, and a complete
Heyting algebra by {prf:ref}`thm-frame-heyting`.
:::

:::{prf:example} A complete distributive lattice that is not a Heyting algebra
:label: ex-distributive-not-heyting

{prf:ref}`cor-finite-distributive-heyting` does not extend to infinite lattices, even if they are
complete. Let $L$ be the set whose elements are the finite subsets of $\mathbb{N}$ and $\mathbb{N}$ itself,
ordered by inclusion. The union and the intersection of two elements of $L$ belong to $L$, so $L$ is a
distributive lattice, in which the join is the union and the meet is the intersection, with least element
$\emptyset$ and greatest element $\mathbb{N}$. It is complete: the least upper bound of a subset $S$ of $L$ is
the union of the elements of $S$ if this union is finite, and $\mathbb{N}$ otherwise. But $L$ is not a Heyting
algebra, since there is no largest $c\in L$ with $c\wedge\{0\}=\emptyset$, as there would be by
{prf:ref}`prop-heyting-adjunction`(1). Indeed, such an element $c$ is a finite set with $0\notin c$,
so there is $m\in\mathbb{N}\setminus c$ with $m\neq0$, and $c\cup\{m\}$ is a larger one. So $L$ is not a frame
either, by {prf:ref}`thm-frame-heyting`: the least upper bound of the sets $\{n\}$ with $n\neq0$ is
$\mathbb{N}$, and $\{0\}\wedge\mathbb{N}=\{0\}$, whereas $\{0\}\wedge\{n\}=\emptyset$ for every $n\neq0$.
:::

:::{prf:theorem} Open sets form a complete Heyting algebra
:label: thm-open-sets-heyting

Let $X$ be a topological space. The set $\mathcal{O}(X)$ of open subsets of $X$, ordered
by inclusion, is a frame, and hence a complete Heyting algebra. The join of a family of
open sets is their union, the meet of two open sets is their intersection, and the meet of
a family $(U_i)_{i\in I}$ is $\operatorname{int}(\bigcap_{i\in I}U_i)$, with
$\operatorname{int}(\bigcap_{i\in\emptyset}U_i)=X$. For $U,V\in\mathcal{O}(X)$,

$$
U\Rightarrow V=\operatorname{int}\bigl((X\setminus U)\cup V\bigr),\qquad
\neg U=\operatorname{int}(X\setminus U)=X\setminus\overline{U}.
$$
:::

:::{prf:proof}
A union of open sets is open, and it is the smallest open set that contains each of them,
so it is their least upper bound in $\mathcal{O}(X)$; in particular $\emptyset$ is the
least element. The interior of $\bigcap_{i\in I}U_i$ is open, contained in every $U_i$,
and contains every open set contained in every $U_i$, so it is their greatest lower bound;
for two open sets it is their intersection, which is open. Thus $\mathcal{O}(X)$ is a
complete lattice, and it satisfies the infinite distributive law because
$U\cap\bigcup_{i\in I}V_i=\bigcup_{i\in I}(U\cap V_i)$. By
{prf:ref}`thm-frame-heyting` it is a Heyting algebra, and by
{prf:ref}`prop-heyting-adjunction`(1) $U\Rightarrow V$ is the largest open set $W$
with $W\cap U\subseteq V$, that is, with $W\subseteq(X\setminus U)\cup V$: the interior of
$(X\setminus U)\cup V$. Taking $V=\emptyset$ gives
$\neg U=\operatorname{int}(X\setminus U)$, which is $X\setminus\overline{U}$ by the
conventions of this page.
:::

:::{prf:example} Heyting algebras that are not Boolean
:label: ex-heyting-not-boolean

In $\mathcal{O}(\mathbb{R})$, let $U=\mathbb{R}\setminus\{0\}$ and $V=(0,\infty)$. By
{prf:ref}`thm-open-sets-heyting`, $\neg U=\operatorname{int}(\{0\})=\emptyset$, so
$\neg\neg U=\neg\emptyset=\mathbb{R}\neq U$, and
$\neg V=\operatorname{int}((-\infty,0])=(-\infty,0)$, so
$V\vee\neg V=\mathbb{R}\setminus\{0\}\neq\mathbb{R}$. In the chain $\{0,h,1\}$ with
$0<h<1$, a Heyting algebra by {prf:ref}`prop-heyting-examples`(2), $\neg h=0$, so
$\neg\neg h=1\neq h$ and $h\vee\neg h=h\neq1$. By {prf:ref}`thm-boolean-heyting`,
neither $\mathcal{O}(\mathbb{R})$ nor this chain is a Boolean algebra.
:::

(sec-heyting-regular-elements)=
## Homomorphisms and regular elements

:::{prf:definition} Homomorphism of Heyting algebras
:label: def-heyting-homomorphism

A *homomorphism* of Heyting algebras $f\colon H\to K$ is a lattice homomorphism with
$f(0)=0$ and $f(a\Rightarrow b)=f(a)\Rightarrow f(b)$ for all $a,b\in H$; it then
satisfies $f(1)=f(0\Rightarrow0)=1$ and $f(\neg a)=\neg f(a)$. An *embedding* is an
injective homomorphism. A *Heyting subalgebra* of $K$ is a subset that contains $0$
and is closed under $\wedge$, $\vee$, and $\Rightarrow$; it is a Heyting algebra with the
restricted order and operations, and the image of a homomorphism into $K$ is a Heyting
subalgebra of $K$. A *frame homomorphism* is a map between frames that preserves
finite meets and arbitrary joins; frame homomorphisms need not preserve the implication.
:::

:::{prf:definition} Regular element
:label: def-regular-element

An element $a$ of a Heyting algebra $H$ is *regular* if $\neg\neg a=a$. The set of regular elements of $H$ is written
$\mathrm{Reg}(H)$.
:::

:::{prf:theorem} Regular elements form a Boolean algebra
:label: thm-regular-boolean

Let $H$ be a Heyting algebra.

1. The elements $0$ and $1$ are regular, $\neg a$ is regular for every $a\in H$,
   $a\wedge b$ is regular if $a$ and $b$ are, and $a\Rightarrow b$ is regular if $b$ is.
1. For $a\in H$ and $b\in\mathrm{Reg}(H)$, $\neg\neg a\leq b$ if and only if $a\leq b$:
   the element $\neg\neg a$ is the least regular element above $a$.
1. The set $\mathrm{Reg}(H)$, ordered as $H$, is a Boolean algebra, in which the meet
   of $a$ and $b$ is $a\wedge b$, their join is $\neg\neg(a\vee b)$, the implication is
   $\Rightarrow$, and the complement of $a$ is $\neg a$.
1. The map $r\colon H\to\mathrm{Reg}(H)$, $r(a)=\neg\neg a$, is a surjective
   homomorphism of Heyting algebras.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-pseudocomplement-rules`, $\neg\neg0=\neg1=0$,
$\neg\neg1=\neg0=1$, and $\neg\neg(\neg a)=\neg a$. If $a$ and $b$ are regular, then
$\neg\neg(a\wedge b)=\neg\neg a\wedge\neg\neg b=a\wedge b$. If $b$ is regular, then
$\neg\neg(a\Rightarrow b)=\neg\neg a\Rightarrow\neg\neg b=\neg\neg a\Rightarrow b$, which
is at most $a\Rightarrow b$ by {prf:ref}`prop-implication-rules`(6), since
$a\leq\neg\neg a$; and $a\Rightarrow b\leq\neg\neg(a\Rightarrow b)$.

(2) If $a\leq b$, then $\neg\neg a\leq\neg\neg b=b$, because $\neg\neg$ preserves the
order. If $\neg\neg a\leq b$, then $a\leq\neg\neg a\leq b$.

(3) By (1), $\mathrm{Reg}(H)$ contains $0$ and $1$ and is closed under $\wedge$ and
$\Rightarrow$, so $a\wedge b$ is the meet of $a,b\in\mathrm{Reg}(H)$ in
$\mathrm{Reg}(H)$. The element $\neg\neg(a\vee b)$ is regular by (1) and lies above $a$
and $b$; by (2), every regular $c$ above $a$ and $b$, hence above $a\vee b$, lies above
$\neg\neg(a\vee b)$. So $\mathrm{Reg}(H)$ is a lattice with least element $0$, and the
condition $c\leq a\Rightarrow b$ if and only if $c\wedge a\leq b$ holds for its elements:
it is a Heyting algebra with the implication $\Rightarrow$, in which the pseudocomplement
$a\Rightarrow0$ is $\neg a$. Every element $a$ of it satisfies $\neg\neg a=a$, so by
{prf:ref}`thm-boolean-heyting` it is a Boolean algebra, in which $\neg a$ is the
complement of $a$.

(4) By (1), $r(a)$ is regular, and $r(b)=b$ for regular $b$, so $r$ is surjective. By (1)
and {prf:ref}`prop-pseudocomplement-rules`(4), $r(0)=0$,
$r(a\wedge b)=r(a)\wedge r(b)$, and $r(a\Rightarrow b)=r(a)\Rightarrow r(b)$. By
{prf:ref}`prop-pseudocomplement-rules`(3) and (2),
$\neg(\neg\neg a\vee\neg\neg b)=\neg\neg\neg a\wedge\neg\neg\neg b=\neg a\wedge\neg b
=\neg(a\vee b)$, so the join $\neg\neg(r(a)\vee r(b))$ of $r(a)$ and $r(b)$ in
$\mathrm{Reg}(H)$ is $\neg\neg(a\vee b)=r(a\vee b)$.
:::

:::{prf:corollary} Regular open sets
:label: cor-regular-open-sets

Let $X$ be a topological space. For $U\in\mathcal{O}(X)$,
$\neg\neg U=\operatorname{int}(\overline{U})$. The *regular open* sets of $X$, the
open sets $U$ with $U=\operatorname{int}(\overline{U})$, ordered by inclusion, form a
Boolean algebra, in which the meet of $U$ and $V$ is $U\cap V$, their join is
$\operatorname{int}(\overline{U\cup V})$, and the complement of $U$ is
$X\setminus\overline{U}$.
:::

:::{prf:proof}
By {prf:ref}`thm-open-sets-heyting`, $\neg U=X\setminus\overline{U}$ and
$\neg\neg U=\operatorname{int}(X\setminus\neg U)=\operatorname{int}(\overline{U})$. So
the regular elements of $\mathcal{O}(X)$ are the regular open sets, and
{prf:ref}`thm-regular-boolean`(3) gives the Boolean algebra, with the join
$\neg\neg(U\cup V)=\operatorname{int}(\overline{U\cup V})$ and the complement
$\neg U=X\setminus\overline{U}$.
:::

:::{prf:theorem} Regular elements of a frame
:label: thm-regular-elements-frame

Let $L$ be a frame, and let $(a_i)_{i\in I}$ be a family in $L$.

1. If every $a_i$ is regular, then $\bigwedge_{i\in I}a_i$ is regular.
1. The Boolean algebra $\mathrm{Reg}(L)$ is complete. If every $a_i$ is regular, then the infimum of
   the family in $\mathrm{Reg}(L)$ is its infimum $\bigwedge_{i\in I}a_i$ in $L$, and its supremum in
   $\mathrm{Reg}(L)$ is $\neg\neg\bigvee_{i\in I}a_i$.
1. The map $r\colon L\to\mathrm{Reg}(L)$, $r(a)=\neg\neg a$, preserves suprema:
   $r(\bigvee_{i\in I}a_i)$ is the supremum of the family $(r(a_i))_{i\in I}$ in $\mathrm{Reg}(L)$.
   Moreover, $r(a)=0$ if and only if $a=0$.
1. The regular open sets of a topological space $X$ form a complete Boolean algebra. The infimum of a
   family $(U_i)_{i\in I}$ of regular open sets is $\operatorname{int}(\bigcap_{i\in I}U_i)$, which is
   $X$ for $I=\emptyset$, and its supremum is $\operatorname{int}(\overline{\bigcup_{i\in I}U_i})$.
:::

:::{prf:proof}
A frame is a Heyting algebra by {prf:ref}`thm-frame-heyting`, so $\neg$ and $\mathrm{Reg}(L)$ are
defined.

(1) Let $a=\bigwedge_{i\in I}a_i$. For every $i\in I$, $\neg\neg a\leq\neg\neg a_i=a_i$, because
$\neg\neg$ preserves the order. So $\neg\neg a\leq a$, and $a\leq\neg\neg a$ by
{prf:ref}`prop-pseudocomplement-rules`(2).

(2) By (1), $\bigwedge_{i\in I}a_i$ belongs to $\mathrm{Reg}(L)$, so it is the infimum of the family
there. The element $\neg\neg\bigvee_{i\in I}a_i$ is regular and lies above every $a_i$. A regular
element $c$ that lies above every $a_i$ lies above $\bigvee_{i\in I}a_i$, and hence above
$\neg\neg\bigvee_{i\in I}a_i$ by {prf:ref}`thm-regular-boolean`(2). By
{prf:ref}`thm-regular-boolean`(3), $\mathrm{Reg}(L)$ is a Boolean algebra.

(3) By (2), the supremum of the family $(\neg\neg a_i)_{i\in I}$ in $\mathrm{Reg}(L)$ is
$s=\neg\neg\bigvee_{i\in I}\neg\neg a_i$. As $a_i\leq\neg\neg a_i$ for every $i$,
$\neg\neg\bigvee_{i\in I}a_i\leq s$. Conversely, $\neg\neg\bigvee_{i\in I}a_i$ is a regular element
that lies above every $\neg\neg a_i$, so it lies above $s$. If $\neg\neg a=0$, then
$a\leq\neg\neg a=0$, and $\neg\neg0=0$ by {prf:ref}`thm-regular-boolean`(1).

(4) By {prf:ref}`cor-regular-open-sets`, the regular open sets are the regular elements of the frame
$\mathcal{O}(X)$, and $\neg\neg U=\operatorname{int}(\overline{U})$. In $\mathcal{O}(X)$ the
supremum of a family is its union, and the infimum is the interior of its intersection
({prf:ref}`thm-open-sets-heyting`). So the assertion follows from (2).
:::

(sec-heyting-representation)=
## Prime filters and representation

:::{prf:definition} Filter in a lattice
:label: def-lattice-filter

A *filter* in a lattice $L$ is a nonempty subset $F$ of $L$ such that $a\wedge b\in F$
for all $a,b\in F$, and $b\in F$ whenever $a\in F$ and $a\leq b$. It is *proper* if
$F\neq L$, and *prime* if it is proper and $a\vee b\in F$ implies that $a\in F$ or
$b\in F$. The filters on a set $I$ of
{prf:ref}`def-ultrafilter` are the filters in the lattice of subsets of $I$, ordered
by inclusion.
:::

:::{prf:lemma} Prime filters separate elements
:label: lem-prime-filter

Let $L$ be a distributive lattice and let $a,b\in L$ with $a\not\leq b$. There is a prime
filter $P$ in $L$ with $a\in P$ and $b\notin P$.
:::

:::{prf:proof}
Let $\mathcal{F}$ be the set of filters $F$ in $L$ with $a\in F$ and $b\notin F$. It
contains $\{x\in L:a\leq x\}$, since $a\not\leq b$. The union of a nonempty chain of
elements of $\mathcal{F}$ belongs to $\mathcal{F}$: it is nonempty, closed upwards,
contains $a$ and not $b$, and any two of its elements lie in a common filter of the chain,
which contains their meet. By {prf:ref}`thm-zorn-lemma`(2),
$\mathcal{F}$ has a maximal element $P$. It is proper, since $b\notin P$. Suppose that
$x\vee y\in P$ but $x\notin P$ and $y\notin P$. The set
$P_x=\{z\in L:z\geq p\wedge x\text{ for some }p\in P\}$ is closed upwards, and it is
closed under meets, since $z\geq p\wedge x$ and $z'\geq p'\wedge x$ give
$z\wedge z'\geq(p\wedge p')\wedge x$. It contains $P$, since $p\geq p\wedge x$, and $x$,
since $P$ is nonempty; so it is a filter strictly larger than $P$. It contains $a$, so by
maximality $b\in P_x$, that is, $b\geq p_1\wedge x$ for some $p_1\in P$. In the same way
$b\geq p_2\wedge y$ for some $p_2\in P$. With $p=p_1\wedge p_2\in P$, distributivity gives
$b\geq(p\wedge x)\vee(p\wedge y)=p\wedge(x\vee y)$, which belongs to $P$; hence $b\in P$,
a contradiction. So $P$ is prime.
:::

:::{prf:theorem} Representation of Heyting algebras
:label: thm-heyting-representation

Let $H$ be a Heyting algebra, let $X$ be the set of prime filters in $H$, and for $a\in H$
let $h(a)=\{P\in X:a\in P\}$. The sets $h(a)$, for $a\in H$, form a base of a topology on
$X$, and $h$ is an embedding of Heyting algebras of $H$ into $\mathcal{O}(X)$, with
$a\leq b$ if and only if $h(a)\subseteq h(b)$. In particular, every Heyting algebra is
isomorphic to a Heyting subalgebra of the algebra of open sets of a topological space.
The space $X$ is
compact and $T_0$, which is given here without proof.
:::

:::{prf:proof}
A filter contains $1$, since it is nonempty and closed upwards, so $h(1)=X$. A prime
filter is proper, and a filter that contains $0$ contains every element, so $h(0)=\emptyset$.
A filter contains $a\wedge b$ if and only if it contains $a$ and $b$, so
$h(a\wedge b)=h(a)\cap h(b)$, and a prime filter contains $a\vee b$ if and only if it
contains $a$ or $b$, so $h(a\vee b)=h(a)\cup h(b)$. Since the sets $h(a)$ cover $X$ and
are closed under finite intersections, they form a base of a topology on $X$, whose open
sets are the unions of sets $h(a)$; in particular each $h(a)$ is open.

If $a\leq b$, then $h(a)\subseteq h(b)$, because filters are closed upwards. If
$a\not\leq b$, {prf:ref}`lem-prime-filter`, which applies because $H$ is distributive by
{prf:ref}`prop-heyting-adjunction`(3), gives $P\in h(a)\setminus h(b)$. So
$a\leq b$ if and only if $h(a)\subseteq h(b)$, and $h$ is injective.

It remains to show that $h(a\Rightarrow b)=\operatorname{int}((X\setminus h(a))\cup h(b))$,
which is $h(a)\Rightarrow h(b)$ in $\mathcal{O}(X)$ by
{prf:ref}`thm-open-sets-heyting`. Since $(a\Rightarrow b)\wedge a\leq b$,
$h(a\Rightarrow b)\cap h(a)=h((a\Rightarrow b)\wedge a)\subseteq h(b)$, so the open set
$h(a\Rightarrow b)$ is contained in $(X\setminus h(a))\cup h(b)$, and hence in its
interior. Conversely, let $P$ belong to that interior. There is $c\in H$ with
$P\in h(c)\subseteq(X\setminus h(a))\cup h(b)$. Then
$h(c\wedge a)=h(c)\cap h(a)\subseteq h(b)$, so $c\wedge a\leq b$, that is,
$c\leq a\Rightarrow b$; since $c\in P$, also $a\Rightarrow b\in P$, that is,
$P\in h(a\Rightarrow b)$. So $h$ is a homomorphism of Heyting algebras, and an isomorphism
of $H$ onto its image, which is a Heyting subalgebra of $\mathcal{O}(X)$.
:::

:::{prf:proposition} Homomorphisms to the two-element algebra
:label: prop-two-valued-heyting-homomorphisms

Let $H$ be a Heyting algebra, and let $\{0,1\}$ be the chain with $0<1$, which is a Boolean algebra.

1. For a subset $P$ of $H$ the following are equivalent:
   (a) $P$ is a *maximal filter*, that is, a proper filter that is contained in no other proper filter;
   (b) $P$ is a filter, and for every $a\in H$ either $a\in P$ or $\neg a\in P$, but not both;
   (c) $P=h^{-1}(1)$ for a homomorphism of Heyting algebras $h\colon H\to\{0,1\}$.
2. Every maximal filter in $H$ is prime. If $H$ is a Boolean algebra, every prime filter in $H$ is
   maximal. In a chain $\{0,t,1\}$ with $0<t<1$, the filter $\{1\}$ is prime but not maximal.
3. For every $a\in H$ with $a\neq0$ there is a homomorphism of Heyting algebras $h\colon H\to\{0,1\}$ with
   $h(a)=1$. An element $b$ of $H$ satisfies $h(b)=1$ for every homomorphism of Heyting algebras
   $h\colon H\to\{0,1\}$ if and only if $\neg\neg b=1$.
4. The algebra $H$ is a Boolean algebra if and only if for any two distinct elements $a,b$ of $H$ there is a
   homomorphism of Heyting algebras $h\colon H\to\{0,1\}$ with $h(a)\neq h(b)$.
:::

:::{prf:proof}
A filter contains $1$, and it is proper if and only if it does not contain $0$. In $\{0,1\}$ we have
$\neg0=1$, $\neg1=0$, and $x\Rightarrow y=0$ only for $x=1$ and $y=0$
({prf:ref}`prop-heyting-examples`(2)).

(1) (a) implies (b). Let $P$ be a maximal filter and $a\in H$. Since $a\wedge\neg a=0\notin P$
({prf:ref}`prop-pseudocomplement-rules`(1)), $P$ does not contain both $a$ and $\neg a$. Suppose that
$a\notin P$. The set $\{x\in H:x\geq p\wedge a\text{ for some }p\in P\}$ is a filter that contains $P$ and $a$,
so it is not proper, and there is $p\in P$ with $p\wedge a=0$. Then $p\leq\neg a$, and $\neg a\in P$.

(b) implies (c). Let $h(a)=1$ if $a\in P$ and $h(a)=0$ otherwise. We have $1\in P$, so that
$0=\neg1\notin P$; thus $h(1)=1$ and $h(0)=0$. A filter contains $a\wedge b$ if and only if it contains $a$ and
$b$, so $h$ preserves the meet. If $a\in P$ or $b\in P$, then $a\vee b\in P$. Otherwise $\neg a$ and $\neg b$
belong to $P$, and so does $\neg a\wedge\neg b=\neg(a\vee b)$
({prf:ref}`prop-pseudocomplement-rules`(3)); hence $a\vee b\notin P$. So $h$ preserves the join. For
the implication, recall that $\neg a\leq a\Rightarrow b$ and $b\leq a\Rightarrow b$, by
{prf:ref}`prop-pseudocomplement-rules`(3) and {prf:ref}`prop-implication-rules`(1). If $a\notin P$, then
$\neg a\in P$, so $a\Rightarrow b\in P$; if $b\in P$, then also $a\Rightarrow b\in P$. If $a\in P$ and
$b\notin P$, then $a\Rightarrow b\notin P$, since $a\wedge(a\Rightarrow b)\leq b$. So
$h(a\Rightarrow b)=h(a)\Rightarrow h(b)$ in all cases.

(c) implies (a). The homomorphism $h$ preserves the order and the meet, $h(1)=1$, and $h(0)=0$, so $P=h^{-1}(1)$
is a proper filter. Let $F$ be a filter that contains $P$ and an element $a\notin P$. Then $h(a)=0$, so
$h(\neg a)=\neg h(a)=1$ and $\neg a\in P\subseteq F$. Hence $0=a\wedge\neg a\in F$, and $F$ is not proper.

(2) Let $P=h^{-1}(1)$ be a maximal filter, with $h$ as in (c). If $a\vee b\in P$, then $h(a)\vee h(b)=1$, so
$h(a)=1$ or $h(b)=1$. So $P$ is prime. Let $H$ be a Boolean algebra and $P$ a prime filter in $H$. For every
$a\in H$, $a\vee\neg a=1\in P$ by {prf:ref}`thm-boolean-heyting`, so $P$ contains $a$ or $\neg a$, and not
both, since $a\wedge\neg a=0\notin P$. By (1), $P$ is maximal. In the chain $\{0,t,1\}$, the filter $\{1\}$ is
prime, since a join of two elements different from $1$ is different from $1$, and it is contained in the proper
filter $\{t,1\}$.

(3) Let $a\neq0$. The set of filters in $H$ that contain $a$ but not $0$ contains $\{x\in H:a\leq x\}$, and
the union of a nonempty chain of such filters is such a filter. By {prf:ref}`thm-zorn-lemma`(2), this set
has a maximal element $P$. A proper filter that contains $P$ contains $a$ but not $0$, so it is equal to $P$;
thus $P$ is a maximal filter, and (1) gives $h$ with $h(a)=1$. Let now $b\in H$. If $\neg\neg b=1$, then
$\neg\neg h(b)=h(\neg\neg b)=1$ for every $h$, so $h(b)=1$. If $\neg\neg b\neq1$, then $\neg b\neq0$, since
$\neg0=1$; so there is $h$ with $h(\neg b)=1$, and then $h(b)\neq1$.

(4) For every $a\in H$ and every homomorphism $h\colon H\to\{0,1\}$,
$h(\neg\neg a)=\neg\neg h(a)=h(a)$. So, if the homomorphisms to $\{0,1\}$ separate the elements of $H$, then
$\neg\neg a=a$ for every $a$, and $H$ is a Boolean algebra by {prf:ref}`thm-boolean-heyting`. Conversely, let
$H$ be a Boolean algebra and $a\neq b$. Exchanging $a$ and $b$ if necessary, we may assume that $a\not\leq b$.
Then $a\wedge\neg b\neq0$, since otherwise $a\leq\neg\neg b=b$. By (3) there is $h$ with
$1=h(a\wedge\neg b)=h(a)\wedge\neg h(b)$, that is, $h(a)=1$ and $h(b)=0$.
:::

:::{prf:remark} Intuitionistic logic
:label: rem-heyting-logic

Heyting algebras characterise intuitionistic logic algebraically: a propositional formula is derivable
in the intuitionistic propositional calculus if and only if it takes the value $1$ under every valuation
in every Heyting algebra ({prf:ref}`thm-intuitionistic-completeness`). They are dual to the Brouwerian
algebras. Another instance of the connection with logic is Glivenko's theorem
({prf:ref}`thm-glivenko`): a propositional formula $\alpha$ takes the value $1$ under every valuation in
the two-element Boolean algebra if and only if $\neg\neg\alpha$ is derivable in that calculus.
:::

% history

The algebras are named after Heyting, who published a formal system of intuitionistic logic in
1930 {cite:p}`Heyting1930`. Glivenko had already shown in 1929 that the double negation of every
classically provable formula is provable in intuitionistic propositional logic
{cite:p}`Glivenko1929`. This is {prf:ref}`thm-glivenko`.

The connection with ordered sets and with topology was found in the second half of the 1930s.
Stone extended the representation of Boolean algebras to distributive lattices in 1937, with
prime ideals as the points of a $T_0$-space, and in the same paper represented the
intuitionistic propositional calculus by systems of open sets {cite:p}`Stone1937Lattices`.
Tarski interpreted propositional formulas in 1938 by the operations on open sets in
{prf:ref}`thm-open-sets-heyting`, and showed that for many spaces, among them the real line, the
formulas that always take the value $X$ are those provable in intuitionistic logic
{cite:p}`Tarski1938Topologie`. Ogasawara described the corresponding lattices in 1939 by the
condition of {prf:ref}`def-heyting-algebra` {cite:p}`Ogasawara1939`. McKinsey and Tarski studied
the dual algebras, under the name of Brouwerian algebras, as the algebras of closed elements of
closure algebras {cite:p}`McKinseyTarski1946`. Rasiowa attributes relatively pseudo-complemented
lattices to Birkhoff (pp. 51–52 of {cite}`Rasiowa1974`), the study of regular elements to
McKinsey and Tarski (Exercise IV.7, p. 66 of {cite}`Rasiowa1974`),
{prf:ref}`thm-heyting-representation` to Stone and to McKinsey and Tarski, and its version for
relatively pseudo-complemented lattices to Rasiowa and Sikorski (pp. 57 and 65 of
{cite}`Rasiowa1974`). For Glivenko's theorem Rasiowa names Glivenko and Tarski (Exercise XI.5,
pp. 274–275, and p. 315 of {cite}`Rasiowa1974`).

Erdős and Tarski mention in 1943 as well known that the regular open sets of a topological space
form a complete Boolean algebra ({prf:ref}`thm-regular-elements-frame`(4)), and say that Tarski
first stated this in 1929, in a paper on the foundations of the geometry of solids (p. 325 of
{cite}`ErdosTarski1943`). The paper of 1929 is a summary and does not mention Boolean algebras.
Its axioms make the solids correspond to the regular open sets of Euclidean geometry, and the
relation of part to whole to inclusion (Axioms 2 to 4 of {cite}`Tarski1929Corps`). Givant and
Halmos credit the theorem to MacNeille and to Tarski (p. 66 of {cite}`GivantHalmos2009`).

Complete Heyting algebras returned in the late 1950s as a form of topology without points. The
word frame comes from the seminar of Ehresmann (p. xvi of {cite}`PicadoPultr2012`), where
Bénabou spoke on local lattices {cite:p}`Benabou1959`. Dowker and Papert studied quotients of
frames in 1966 {cite:p}`DowkerPapert1966`.

The text follows Rasiowa's book {cite:p}`Rasiowa1974` for lattices and Heyting algebras, and
Johnstone's book (Section C1.1 of {cite}`Johnstone2002Vol2`) for frames. Rasiowa speaks of
pseudo-Boolean algebras, and mentions the names Heyting algebra and pseudocomplemented lattice
(pp. 52, 62, and 64 of {cite}`Rasiowa1974`). There a Boolean algebra is a pseudo-Boolean algebra
in which $a\vee\neg a=1$ for every $a$, and this is shown to agree with {prf:ref}`def-lattice`
(Theorem VI.1.4, p. 112 of {cite}`Rasiowa1974`). The rules of {prf:ref}`prop-implication-rules`
and {prf:ref}`prop-pseudocomplement-rules` are taken from this book, except the rules for
$0\Rightarrow b$, for monotonicity, and for the double negation. The representation theorem is
Theorem IV.6.7, p. 65 of {cite}`Rasiowa1974`, which also shows that the space is compact and
$T_0$, and derives the result from Theorem IV.3.1, pp. 57–58 of {cite}`Rasiowa1974`. The
algebraic characterisation of intuitionistic logic is the subject of Chapter XI of
{cite}`Rasiowa1974`.

The identities of {prf:ref}`prop-heyting-identities` are those of Mac Lane and Moerdijk (Section I.8,
Proposition 3, p. 54 of {cite}`MacLaneMoerdijk1992`); Blyth gives a set of three
identities, one of which is (2) (pp. 113–114 of {cite}`Blyth2005`). {prf:ref}`ex-distributive-not-heyting` is also in Blyth's book, for the finite subsets
of any infinite set (Example 5.10, pp. 68–69 of {cite}`Blyth2005`). Balbes and Horn state
{prf:ref}`prop-two-valued-heyting-homomorphisms`(1) in 1970, and deduce it from a book of Rasiowa and
Sikorski (Lemma 4.2, p. 555 of {cite}`BalbesHorn1970`).

% formalisation-note

Most statements on this page are formalised in Mathlib: in the files `Basic`,
`Regular`, and `Hom` of the directory `Mathlib/Order/Heyting` (by Yaël
Dillies); `Defs` and `Basic` of `Mathlib/Order/BooleanAlgebra` (by
Johannes Hölzl and Bryan Gin-ge Chen); `CompleteBooleanAlgebra` (by Johannes Hölzl
and Yaël Dillies), `PFilter` (by Mathieu Guay-Paquet), `PrimeIdeal` (by Noam
Atar), and `PrimeSeparator` (by Sam van Gool) of `Mathlib/Order`;
`Order` of `Mathlib/Data/Fintype` (by Peter Nelson and Yaël Dillies); and
`Opens` of `Mathlib/Topology/Sets` (by Johannes Hölzl, Mario Carneiro, and
Floris van Doorn). Lattices are defined in `Lattice` of `Mathlib/Order/Defs`
(by Johannes Hölzl). Mathlib calls the implication `himp` and the pseudocomplement
`compl`, and writes $\bot$ and $\top$ for $0$ and $1$. Its Heyting algebras carry
the greatest element and the pseudocomplement as part of their structure, with the
condition that the pseudocomplement of $a$ is $a\Rightarrow\bot$, and its frames are
complete lattices with the structure of a Heyting algebra. Mathlib also treats co-Heyting
and bi-Heyting algebras, and Heyting algebras without a least element, which this page
does not. Mathlib proves {prf:ref}`thm-regular-boolean` only in part: there,
$a\Rightarrow b$ is regular when both $a$ and $b$ are, and the map $a\mapsto\neg\neg a$ is
not stated to be a homomorphism of Heyting algebras. {prf:ref}`prop-heyting-identities`,
{prf:ref}`prop-two-valued-heyting-homomorphisms`, {prf:ref}`ex-distributive-not-heyting`,
{prf:ref}`ex-heyting-not-boolean`, and {prf:ref}`rem-heyting-logic` are not linked to Mathlib, nor are the frame homomorphisms of
{prf:ref}`def-heyting-homomorphism`; Mathlib does not define Heyting subalgebras.
Mathlib states neither the representation theorem ({prf:ref}`thm-heyting-representation`)
nor {prf:ref}`cor-regular-open-sets`, although its Boolean algebra of regular elements
applies to the open sets of a space. The first three
parts of {prf:ref}`thm-regular-elements-frame` are formalised in Tau Ceti by the Tau Ceti
contributors, in the file `TauCeti/Order/Heyting/Regular.lean`.
