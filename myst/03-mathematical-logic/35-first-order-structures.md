(sec-first-order-structures)=
# First-order languages and structures

A first-order language is a list of symbols for functions and relations, and a
structure for the language is a set on which these symbols are interpreted. Groups,
rings, ordered sets, and graphs are structures for suitable languages, and the notions
of homomorphism, substructure, generated substructure, and quotient can be set up once
for all of them. This page defines languages and structures
({prf:ref}`def-first-order-language` and {prf:ref}`def-first-order-structure` and
{prf:ref}`ex-first-order-structures`), homomorphisms, embeddings, and isomorphisms
({prf:ref}`def-structure-homomorphism`,
{prf:ref}`prop-structure-homomorphisms-basic`
and {prf:ref}`prop-transport-of-structure`), also for the empty language
({prf:ref}`prop-empty-language-structures`), and substructures
({prf:ref}`def-substructure` and {prf:ref}`prop-substructure-lattice`),
with their behaviour under homomorphisms
({prf:ref}`prop-substructures-and-homomorphisms`). A set $A$ generates a
substructure with at most $\max(|A|,|L|,\aleph_0)$ elements
({prf:ref}`thm-generated-substructure-cardinality`); finitely and countably
generated structures are the subject of
{prf:ref}`def-finitely-generated-structure` and
{prf:ref}`prop-finitely-generated-structures`. The last part treats changes of
language, in particular the addition of constants for the elements of a structure
({prf:ref}`def-language-expansion` and
{prf:ref}`prop-language-expansion-basic`), and quotients by congruences
({prf:ref}`def-structure-congruence` and
{prf:ref}`prop-quotient-structure`).

For a set $M$ and $n\in\mathbb{N}$, $M^n$ is the set of $n$-tuples $\bar a=(a_1,\dots,a_n)$ of
elements of $M$; the set $M^0$ has one element, the empty tuple, also when $M$ is empty. For a
map $h\colon M\to N$ and $\bar a\in M^n$, $h(\bar a)=(h(a_1),\dots,h(a_n))\in N^n$. Structures
may be empty; elsewhere they are often required to be nonempty. Relation symbols of arity $0$
are allowed; elsewhere they are often excluded. A structure and its underlying set are denoted
by the same letter.

(sec-structures-definitions)=
## Definitions and examples

:::{prf:definition} First-order language
:label: def-first-order-language

A *first-order language* $L$ consists of a set of *function symbols* and a set
of *relation symbols*, where every symbol has an *arity* in $\mathbb{N}$. No
symbol is both a function symbol and a relation symbol. A symbol of arity $n$ is also
called *$n$-ary*. The function symbols of arity $0$ are the *constant symbols*,
or *constants*, of $L$. A language without function symbols is *relational*;
in particular it has no constants. A language without relation symbols is
*algebraic*. The language without symbols is the *empty language*. The
cardinality $|L|$ of $L$ is the cardinality of the set of all symbols of $L$.

Elsewhere a language in this sense is also called a signature, the
constants are listed separately from the function symbols, or $|L|$ denotes the
maximum of $\aleph_0$ and the number of symbols.
:::

:::{prf:definition} Structure
:label: def-first-order-structure

Let $L$ be a first-order language. An *$L$-structure* $M$ consists of a set, again
denoted by $M$, the *underlying set*, together with a map $f^M\colon M^n\to M$ for
every function symbol $f$ of $L$ of arity $n$, and a subset $R^M\subseteq M^n$ for every
relation symbol $R$ of $L$ of arity $n$. The maps $f^M$ and the sets $R^M$ are the
*interpretations* of the symbols in $M$. One writes $R^M(\bar a)$, or says that
$R^M$ holds of $\bar a$, if $\bar a\in R^M$. The interpretation of a constant $c$ is
identified with its value at the empty tuple, an element $c^M\in M$. The underlying set
may be empty; it is nonempty as soon as $L$ has a constant. The cardinality $|M|$ of $M$
is the cardinality of the underlying set.
:::

:::{prf:example} Sets, graphs, ordered sets, groups
:label: ex-first-order-structures

Structures for the empty language are sets. Let $L$ be the language with one binary
relation symbol $E$. A graph, given by a set $V$ of vertices and a symmetric irreflexive
adjacency relation on $V$, is an $L$-structure, with $E$ interpreted by adjacency. A
partially ordered set is an $L$-structure, with $E$ interpreted by the order; one then
writes $\leq$ for $E$. Groups are structures for the language with a binary function
symbol for the product, a unary function symbol for the inverse, and a constant for the
identity; not every structure for this language is a group.

Every nonempty set $M$ carries an $L$-structure for every language $L$: fix $m\in M$, let
every function symbol be interpreted by the constant map with value $m$, and every
relation symbol of arity $n$ by the whole set $M^n$.
:::

(sec-structure-homomorphisms)=
## Homomorphisms, embeddings, and isomorphisms

:::{prf:definition} Homomorphism, embedding, isomorphism
:label: def-structure-homomorphism

Let $L$ be a first-order language, let $M$ and $N$ be $L$-structures, and let
$h\colon M\to N$ be a map between the underlying sets.

1. The map $h$ is a *homomorphism* if, for every $n\in\mathbb{N}$, every
   $n$-ary function symbol $f$, every $n$-ary relation symbol $R$, and every
   $\bar a\in M^n$,
   $$
   h\bigl(f^M(\bar a)\bigr)=f^N\bigl(h(\bar a)\bigr)
   \qquad\text{and}\qquad
   R^M(\bar a)\ \Rightarrow\ R^N\bigl(h(\bar a)\bigr).
   $$
   For a constant $c$ the first condition reads $h(c^M)=c^N$.
1. The map $h$ is an *embedding* if it is an injective homomorphism that reflects
   relations: $R^M(\bar a)$ holds if and only if $R^N(h(\bar a))$ holds, for every relation
   symbol $R$ of arity $n$ and every $\bar a\in M^n$.
1. The map $h$ is an *isomorphism* if it is a surjective embedding. If there is
   an isomorphism $M\to N$, the structures $M$ and $N$ are *isomorphic*, written
   $M\cong N$. An *automorphism* of $M$ is an isomorphism $M\to M$.
:::

:::{prf:proposition} Basic properties of homomorphisms
:label: prop-structure-homomorphisms-basic

Let $L$ be a first-order language and let $M$, $N$, and $P$ be $L$-structures.

1. The identity map of $M$ is an automorphism of $M$. If $g\colon M\to N$ and
   $h\colon N\to P$ are homomorphisms, so is $h\circ g$; if both are embeddings, so is
   $h\circ g$; if both are isomorphisms, so is $h\circ g$.
1. If $h\colon M\to N$ is an isomorphism, then $h^{-1}\colon N\to M$ is an
   isomorphism. Hence isomorphism is an equivalence relation on every set of
   $L$-structures, and the automorphisms of $M$ form a group under composition.
1. If $L$ has no relation symbols, every injective homomorphism $M\to N$ is an
   embedding and every bijective homomorphism $M\to N$ is an isomorphism.

:::

:::{prf:proof}
(1) The identity preserves and reflects everything. Let $g\colon M\to N$ and
$h\colon N\to P$ be homomorphisms. For an $n$-ary function symbol $f$ and $\bar a\in M^n$,
$$
h\bigl(g(f^M(\bar a))\bigr)=h\bigl(f^N(g(\bar a))\bigr)=f^P\bigl(h(g(\bar a))\bigr).
$$
For an $n$-ary relation symbol $R$, $R^M(\bar a)$ implies $R^N(g(\bar a))$, which implies
$R^P(h(g(\bar a)))$, and both implications are equivalences if $g$ and $h$ are
embeddings. The composite of injective maps is injective, and the composite of
surjective maps is surjective.

(2) Let $h$ be an isomorphism, and let $\bar b\in N^n$ and $\bar a=h^{-1}(\bar b)$, so
that $h(\bar a)=\bar b$. For an $n$-ary function symbol $f$,
$h(f^M(\bar a))=f^N(\bar b)$, so $h^{-1}(f^N(\bar b))=f^M(h^{-1}(\bar b))$. For an
$n$-ary relation symbol $R$, $R^N(\bar b)$ holds if and only if $R^M(h^{-1}(\bar b))$
holds, since $h$ preserves and reflects $R$. The map $h^{-1}$ is bijective, so it is an
isomorphism. Reflexivity and transitivity of isomorphism, and the closure of the
automorphisms under composition, are part (1); composition of maps is associative.

(3) Without relation symbols the condition on relations in the definition of an
embedding is empty.
:::

:::{prf:proposition} Transport of structure
:label: prop-transport-of-structure

Let $L$ be a first-order language, $M$ an $L$-structure, $X$ a set, and $e\colon M\to X$ a
bijection. The interpretations
$$
f^X(\bar x)=e\bigl(f^M(e^{-1}(\bar x))\bigr)
\qquad\text{and}\qquad
R^X(\bar x)\ \Leftrightarrow\ R^M\bigl(e^{-1}(\bar x)\bigr),
$$
for $n$-ary symbols $f$ and $R$ and $\bar x\in X^n$, make $X$ an $L$-structure, and $e$ is
an isomorphism from $M$ to $X$.
:::

:::{prf:proof}
For $\bar a\in M^n$, the formulas at $\bar x=e(\bar a)$ say that
$f^X(e(\bar a))=e(f^M(\bar a))$ and that $R^X(e(\bar a))$ holds if and only if
$R^M(\bar a)$ holds. So the bijection $e$ is an isomorphism. It is an isomorphism for no
other $L$-structure on $X$, since every tuple in $X^n$ has the form $e(\bar a)$.
:::

:::{prf:proposition} The empty language
:label: prop-empty-language-structures

Let $L$ be the empty language and let $M$ and $N$ be sets, regarded as $L$-structures.

1. There is an embedding $M\to N$ of $L$-structures if and only if $|M|\leq|N|$.
1. $M$ and $N$ are isomorphic as $L$-structures if and only if $|M|=|N|$.
:::

:::{prf:proof}
Since $L$ has no symbols, every map $M\to N$ is a homomorphism, the embeddings are the
injective maps, and the isomorphisms are the bijections. An injection $M\to N$ exists if
and only if $|M|\leq|N|$, and a bijection exists if and only if $|M|=|N|$.
:::

(sec-substructures)=
## Substructures

:::{prf:definition} Substructure
:label: def-substructure

Let $L$ be a first-order language and $M$ an $L$-structure. A subset $S\subseteq M$ is
*closed* under the functions of $M$ if $f^M(\bar a)\in S$ for every
$n\in\mathbb{N}$, every $n$-ary function symbol $f$ of $L$, and every $\bar a\in S^n$; in
particular $S$ contains $c^M$ for every constant $c$. A *substructure* of $M$ is a
subset $S$ of $M$ that is closed under the functions of $M$, with the $L$-structure given
by
$$
f^S(\bar a)=f^M(\bar a)\qquad\text{and}\qquad R^S=R^M\cap S^n .
$$
This is the only $L$-structure on $S$ for which the inclusion map $S\to M$ is an
embedding, and a subset of $M$ that is not closed carries no such structure. If $S$ is a substructure of $M$, one writes $S\leq M$,
and $M$ is called an *extension* of $S$. The empty set is a substructure of $M$ if
and only if $L$ has no constants.
:::

:::{prf:proposition} Operations on substructures
:label: prop-substructure-lattice

Let $L$ be a first-order language and let $M$ and $N$ be $L$-structures.

1. The intersection of every family of substructures of $M$ is a substructure of $M$,
   where the intersection of the empty family is $M$. Hence the substructures of $M$,
   ordered by inclusion, form a complete lattice in which infima are intersections.
1. For every $A\subseteq M$ there is a smallest substructure $\langle A\rangle$ of $M$
   that contains $A$, the substructure *generated* by $A$. For every substructure $S$
   of $M$, $\langle A\rangle\subseteq S$ if and only if $A\subseteq S$. In particular
   $\langle S\rangle=S$, and $A\subseteq B$ implies
   $\langle A\rangle\subseteq\langle B\rangle$.
1. For every family $(A_i)_{i\in I}$ of subsets of $M$,
   $\bigl\langle\bigcup_{i\in I}A_i\bigr\rangle$ is the supremum of the substructures
   $\langle A_i\rangle$. In particular the supremum of a family $(S_i)_{i\in I}$ of
   substructures is $\bigl\langle\bigcup_{i\in I}S_i\bigr\rangle$.
1. If $(S_i)_{i\in I}$ is a nonempty family of substructures of $M$ that is
   *directed*, that is, for all $i,j\in I$ there is $k\in I$ with
   $S_i\cup S_j\subseteq S_k$, then $\bigcup_{i\in I}S_i$ is a substructure of $M$.
1. If $L$ is relational, every subset of $M$ is a substructure, and
   $\langle A\rangle=A$ for every $A\subseteq M$.
1. Let $h\colon M\to N$ be a homomorphism. If $S$ is a substructure of $M$, then
   $h(S)$ is a substructure of $N$; if $T$ is a substructure of $N$, then $h^{-1}(T)$ is a
   substructure of $M$. For every $A\subseteq M$,
   $h(\langle A\rangle)=\langle h(A)\rangle$.
:::

:::{prf:proof}
(1) Let $(S_i)_{i\in I}$ be a family of substructures and $S$ its intersection. If
$\bar a\in S^n$ and $f$ is an $n$-ary function symbol, then $f^M(\bar a)\in S_i$ for
every $i$, so $f^M(\bar a)\in S$. The intersection is the largest substructure contained
in every $S_i$. A partially ordered set in which every family has an infimum is a
complete lattice, the supremum of a family being the infimum of its upper bounds.

(2) Let $\langle A\rangle$ be the intersection of all substructures of $M$ that contain
$A$. It is a substructure by (1), and it contains $A$. If $A\subseteq S$ for a
substructure $S$, then $S$ is one of the intersected substructures, so
$\langle A\rangle\subseteq S$; the converse holds because $A\subseteq\langle A\rangle$.
Taking $A=S$ gives $\langle S\rangle=S$. If $A\subseteq B$, then
$A\subseteq\langle B\rangle$, so $\langle A\rangle\subseteq\langle B\rangle$.

(3) By (2), a substructure $S$ contains $\langle\bigcup_iA_i\rangle$ if and only if it
contains $\bigcup_iA_i$, that is, if and only if it contains every $A_i$, that is, if and
only if it contains every $\langle A_i\rangle$. So
$\langle\bigcup_iA_i\rangle$ is the least upper bound of the $\langle A_i\rangle$. For
$A_i=S_i$ this is the second statement, since $\langle S_i\rangle=S_i$.

(4) Let $S=\bigcup_iS_i$, let $f$ be an $n$-ary function symbol, and
$\bar a=(a_1,\dots,a_n)\in S^n$. Choose $i_1,\dots,i_n\in I$ with $a_j\in S_{i_j}$. Since
$I$ is nonempty and the family is directed, induction on $n$ gives $k\in I$ with
$S_{i_1}\cup\dots\cup S_{i_n}\subseteq S_k$; for $n=0$ any $k\in I$ will do. So
$f^M(\bar a)\in S_k\subseteq S$.

(5) If $L$ has no function symbols, the condition on a closed subset is empty, so $A$ is
the smallest substructure that contains $A$.

(6) Let $f$ be an $n$-ary function symbol. If $\bar b\in h(S)^n$, choose $\bar a\in S^n$
with $h(\bar a)=\bar b$; then $f^N(\bar b)=h(f^M(\bar a))\in h(S)$. If
$\bar a\in h^{-1}(T)^n$, then $h(f^M(\bar a))=f^N(h(\bar a))\in T$, so
$f^M(\bar a)\in h^{-1}(T)$. Now let $A\subseteq M$. The substructure
$h(\langle A\rangle)$ contains $h(A)$, so it contains $\langle h(A)\rangle$ by (2). The
substructure $h^{-1}(\langle h(A)\rangle)$ contains $A$, so it contains
$\langle A\rangle$, that is, $h(\langle A\rangle)\subseteq\langle h(A)\rangle$.
:::

:::{prf:proposition} Homomorphisms and substructures
:label: prop-substructures-and-homomorphisms

Let $L$ be a first-order language, let $M$ and $N$ be $L$-structures, and let
$h\colon M\to N$ be a homomorphism.

1. If $g\colon M\to N$ is a homomorphism, then $\{x\in M:g(x)=h(x)\}$ is a
   substructure of $M$. Hence two homomorphisms $M\to N$ that agree on a set $A\subseteq M$
   agree on $\langle A\rangle$.
1. If $S\leq M$, the restriction of $h$ to $S$ is a homomorphism $S\to N$. If
   $T\leq N$ and $h(M)\subseteq T$, then $h$ is a homomorphism $M\to T$. If $h$ is an
   embedding, so are these maps.
1. If $h$ is an embedding and $S\leq M$, then $h$ restricts to an isomorphism
   $S\to h(S)$. In particular $M$ is isomorphic to the substructure $h(M)$ of $N$.
1. If $h$ is injective, then $h^{-1}(h(S))=S$ for every $S\leq M$. If $h$ is
   surjective, then $h(h^{-1}(T))=T$ for every $T\leq N$.
:::

:::{prf:proof}
(1) Let $E=\{x\in M:g(x)=h(x)\}$, let $f$ be an $n$-ary function symbol, and
$\bar a\in E^n$. Since $g(\bar a)=h(\bar a)$,
$g(f^M(\bar a))=f^N(g(\bar a))=f^N(h(\bar a))=h(f^M(\bar a))$, so $f^M(\bar a)\in E$. If
$A\subseteq E$, then $\langle A\rangle\subseteq E$ by
{prf:ref}`prop-substructure-lattice`(2).

(2) The restriction of $h$ to $S$ is the composite of the inclusion $S\to M$, which is an
embedding, and $h$, so {prf:ref}`prop-structure-homomorphisms-basic`(1) applies.
Let $h(M)\subseteq T\leq N$. The functions of $T$ are the restrictions of those of $N$,
and for $\bar a\in M^n$ the tuple $h(\bar a)$ lies in $T^n$, so $R^T(h(\bar a))$ holds if
and only if $R^N(h(\bar a))$ holds. The conditions on a homomorphism or an embedding are
therefore the same for $M\to T$ as for $M\to N$.

(3) By {prf:ref}`prop-substructure-lattice`(6), $h(S)$ is a substructure of $N$.
By (2), applied twice, $h$ restricts to an embedding $S\to h(S)$, which is surjective.

(4) These equalities hold for arbitrary subsets $S\subseteq M$ and $T\subseteq N$.
:::

:::{prf:theorem} Generated substructures
:label: thm-generated-substructure-cardinality

Let $L$ be a first-order language, $M$ an $L$-structure, and $A\subseteq M$. Let $F$ be
the set of function symbols of $L$. The substructure generated by $A$ satisfies
$$
|\langle A\rangle|\leq\max(|A|,|F|,\aleph_0)\leq\max(|A|,|L|,\aleph_0).
$$
In particular $\langle A\rangle$ is countable if $A$ is countable and $L$ has only
countably many function symbols.
:::

:::{prf:proof}
Let $\kappa=\max(|A|,|F|,\aleph_0)$. Define $A_0=A$ and
$$
A_{k+1}=A_k\cup\{f^M(\bar a):n\in\mathbb{N},\ f\in F\text{ of arity }n,\ \bar a\in A_k^n\}
$$
for $k\in\mathbb{N}$, and let $S=\bigcup_{k\in\mathbb{N}}A_k$. The set $S$ is closed under
the functions of $M$: if $f$ is an $n$-ary function symbol and $\bar a\in S^n$, then,
since the sets $A_k$ increase and $\bar a$ has finitely many entries, $\bar a\in A_k^n$
for some $k$, and $f^M(\bar a)\in A_{k+1}$. So $S$ is a substructure that contains $A$,
and $\langle A\rangle\subseteq S$ by {prf:ref}`prop-substructure-lattice`(2). (The
two sets are equal, since every substructure that contains $A$ contains all $A_k$, by
induction on $k$.)

It remains to show that $|S|\leq\kappa$. First, $|A_k|\leq\kappa$ for every $k$, by
induction on $k$. This holds for $k=0$. If $|A_k|\leq\kappa$, then the set of finite
sequences of elements of $A_k$ has cardinality at most $\max(|A_k|,\aleph_0)\leq\kappa$ by
{prf:ref}`thm-finite-sequences-cardinality` (if $A_k$ is empty, the empty sequence is
the only one), so there are at most
$|F|\cdot\kappa\leq\kappa\cdot\kappa=\kappa$ pairs $(f,\bar a)$ with $f\in F$ and $\bar a$
a tuple of elements of $A_k$ whose length is the arity of $f$. Therefore
$|A_{k+1}|\leq\kappa+\kappa=\kappa$, by {prf:ref}`thm-cardinal-absorption`. By the same
theorem, the union $S$ of the countably many sets $A_k$ has cardinality at most $\kappa$.
:::

:::{prf:definition} Finitely generated structure
:label: def-finitely-generated-structure

Let $L$ be a first-order language and $M$ an $L$-structure. A substructure $S$ of $M$ is
*finitely generated* if $S=\langle A\rangle$ for a finite set $A\subseteq M$, and
*countably generated* if $S=\langle A\rangle$ for a countable set $A\subseteq M$. The
structure $M$ is finitely generated, or countably generated, if it is so as a substructure
of itself. A substructure $S$ of $M$ is finitely generated as a substructure of $M$ if and
only if it is finitely generated as a structure: the sets $A$ in question are subsets of
$S$, and the substructures of $S$ are the substructures of $M$ contained in $S$, so $A$
generates the same substructure in $S$ and in $M$. The same holds for countably
generated substructures.
:::

:::{prf:proposition} Finite generation
:label: prop-finitely-generated-structures

Let $L$ be a first-order language and let $M$ and $N$ be $L$-structures.

1. If $S$ and $T$ are finitely generated substructures of $M$, then
   $\langle S\cup T\rangle$ is finitely generated. If $S$ and $T$ are countably generated, so
   is $\langle S\cup T\rangle$.
1. Let $h\colon M\to N$ be a homomorphism and $S\leq M$. If $S$ is finitely generated,
   so is $h(S)$; if $S$ is countably generated, so is $h(S)$. If $h$ is an embedding, the
   converses hold. In particular, if $M\cong N$, then $M$ is finitely generated if and only
   if $N$ is, and $M$ is countably generated if and only if $N$ is.
1. Every finite substructure of $M$ is finitely generated, and every countable
   substructure of $M$ is countably generated. If $L$ is relational, a substructure of $M$ is
   finitely generated if and only if it is finite.
1. Every finitely generated substructure is countably generated. If $L$ has only
   countably many function symbols, a substructure of $M$ is countably generated if and only
   if it is countable.
1. If $M$ is finitely generated and $N$ is countable, then the set of homomorphisms
   $M\to N$ is countable, and so is the set of embeddings $M\to N$.
1. If $M$ is countable, then $M$ has only countably many finitely generated
   substructures.
:::

:::{prf:proof}
(1) Let $S=\langle A\rangle$ and $T=\langle B\rangle$. By
{prf:ref}`prop-substructure-lattice`(3), both $\langle S\cup T\rangle$ and
$\langle A\cup B\rangle$ are the supremum of $S$ and $T$, so they are equal. If $A$ and
$B$ are finite, or countable, so is $A\cup B$.

(2) If $S=\langle A\rangle$, then $h(S)=\langle h(A)\rangle$ by
{prf:ref}`prop-substructure-lattice`(6), and $h(A)$ is finite, or countable, if
$A$ is. Let $h$ be an embedding, and let $h(S)=\langle B\rangle$ with $B$ finite, or
countable. Since $B\subseteq h(S)$ and $h$ is injective, $B=h(A)$ for
$A=h^{-1}(B)\subseteq S$, and $A$ is finite, or countable. Now
$h(\langle A\rangle)=\langle B\rangle=h(S)$, so $\langle A\rangle=S$ by the injectivity of
$h$. If $h$ is an isomorphism, then $h(M)=N$, and the last statement is the case $S=M$.

(3) For every substructure $S$, $S=\langle S\rangle$. If $L$ is relational and $A$ is
finite, then $\langle A\rangle=A$ is finite, by
{prf:ref}`prop-substructure-lattice`(5).

(4) A finite set is countable. If $L$ has only countably many function symbols and $A$ is
countable, then $\langle A\rangle$ is countable by
{prf:ref}`thm-generated-substructure-cardinality`; the converse is part (3).

(5) Let $M=\langle A\rangle$ with $A$ finite. By
{prf:ref}`prop-substructures-and-homomorphisms`(1), a homomorphism $h\colon M\to N$
is determined by its restriction to $A$. So the set of homomorphisms injects into the set
of maps $A\to N$, which is countable because it is in bijection with the finite power
$N^{|A|}$ of a countable set ({prf:ref}`prop-countable-sets`). The embeddings form
a subset of the set of homomorphisms.

(6) The map $A\mapsto\langle A\rangle$ from the set of finite subsets of $M$ to the set of
finitely generated substructures is surjective. A countable set $M$ has only countably
many finite subsets, since each of them is the set of entries of a finite sequence, and
the set of finite sequences is a countable union of the countable sets $M^n$
({prf:ref}`prop-countable-sets`).
:::

(sec-structure-expansions-quotients)=
## Expansions and quotients

:::{prf:definition} Language maps, reducts, expansions, parameters
:label: def-language-expansion

Let $L$ and $L'$ be first-order languages. A *language map*
$\varphi\colon L\to L'$ assigns to every function symbol $f$ of $L$ a function symbol
$\varphi(f)$ of $L'$ of the same arity, and to every relation symbol $R$ of $L$ a relation
symbol $\varphi(R)$ of $L'$ of the same arity. It is *injective* if distinct symbols
have distinct images. If every symbol of $L$ is a symbol of $L'$ of the same kind and
arity, one writes $L\subseteq L'$, and the inclusion is an injective language map.

Let $\varphi\colon L\to L'$ be a language map and $M'$ an $L'$-structure. The
*reduct* of $M'$ along $\varphi$ is the $L$-structure $M$ with the same underlying
set and with $f^M=\varphi(f)^{M'}$ and $R^M=\varphi(R)^{M'}$ for all symbols $f$ and $R$
of $L$. If $L\subseteq L'$, it is written $M'|L$. An *expansion* of an $L$-structure
$M$ along $\varphi$ is an $L'$-structure whose reduct along $\varphi$ is $M$. A map that
is a homomorphism, an embedding, or an isomorphism of $L'$-structures is one of their
reducts, since every symbol of $L$ is interpreted in the reduct by the interpretation of
a symbol of $L'$.

If $\psi\colon L'\to L''$ is a second language map, the *composite*
$\psi\circ\varphi\colon L\to L''$, which sends every symbol $s$ of $L$ to
$\psi(\varphi(s))$, is a language map. The reduct of an $L''$-structure along
$\psi\circ\varphi$ is the reduct along $\varphi$ of its reduct along $\psi$. An
*equivalence* of $L$ and $L'$ is a language map $L\to L'$ that is bijective on the
function symbols and on the relation symbols. Its inverse is then a language map
$L'\to L$.

The *sum* $L\sqcup L'$ is the language whose symbols are those of the disjoint union
of the two languages, with their arities. The two inclusions are injective language maps.
If $M$ is at the same time an $L$-structure and an $L'$-structure, with the same
underlying set, then the interpretations together make it an $(L\sqcup L')$-structure, an
expansion of both.

Let $A$ be a set. The language $L(A)$ is obtained from $L$ by adding a new constant symbol
for every $a\in A$; this constant is again denoted by $a$. Let $M$ be an $L$-structure. A
map $g\colon A\to M$ determines the expansion $(M,g)$ of $M$ to an $L(A)$-structure in
which the constant $a$ is interpreted by $g(a)$, and every expansion of $M$ to $L(A)$ is
of this form. If $A\subseteq M$ and $g$ is the inclusion, this expansion is written $M_A$:
in $M_A$ every constant $a\in A$ denotes the element $a$. The elements of $A$ are then
called *parameters*. A language map $\varphi\colon L\to L'$ extends to the language
map $L(A)\to L'(A)$ that sends every constant $a\in A$ to itself.
:::

:::{prf:proposition} Expansions and parameters
:label: prop-language-expansion-basic

Let $L$ and $L'$ be first-order languages, $\varphi\colon L\to L'$ a language map, and $M$
an $L$-structure.

1. If $\varphi$ is injective and $M$ is nonempty, then $M$ has an expansion along
   $\varphi$.
1. If $M'$ is an expansion of $M$ along $\varphi$, then every substructure of $M'$ is a
   substructure of $M$.
1. $|L\sqcup L'|=|L|+|L'|$, and $|L(A)|=|L|+|A|$ for every set $A$.
1. Let $A\subseteq M$. The substructures of $M_A$ are the substructures of $M$ that
   contain $A$. For every $B\subseteq M$, the substructure of $M_A$ generated by $B$ is the
   substructure $\langle A\cup B\rangle$ of $M$ generated by $A\cup B$.
1. Let $A\subseteq M$, let $N$ be an $L$-structure, and $h\colon M\to N$ an embedding of
   $L$-structures. The map $h$ is an embedding of $L(A)$-structures from $M_A$ to
   $(N,h|_A)$.
:::

:::{prf:proof}
(1) Fix $m\in M$. Interpret a function symbol of $L'$ of the form $\varphi(f)$ by $f^M$
and a relation symbol of the form $\varphi(R)$ by $R^M$; this is well defined because
$\varphi$ is injective. Interpret every other function symbol of $L'$ by the constant map
with value $m$, and every other relation symbol by the empty set. The reduct along
$\varphi$ is $M$.

(2) A subset that is closed under $g^{M'}$ for every function symbol $g$ of $L'$ is closed
under $\varphi(f)^{M'}=f^M$ for every function symbol $f$ of $L$.

(3) The set of symbols of $L\sqcup L'$ is the disjoint union of the two sets of symbols,
and the set of symbols of $L(A)$ is the disjoint union of the set of symbols of $L$ and a
set in bijection with $A$.

(4) A subset $S$ of $M$ is closed under the functions of $M_A$ if and only if it is closed
under the functions of $M$ and contains the interpretation $a$ of every constant $a\in A$.
Hence the substructures of $M_A$ that contain $B$ are the substructures of $M$ that
contain $A\cup B$, and the smallest of them is $\langle A\cup B\rangle$ by
{prf:ref}`prop-substructure-lattice`(2).

(5) The conditions for the symbols of $L$ hold by hypothesis. The constant $a\in A$ is
interpreted by $a$ in $M_A$ and by $h(a)$ in $(N,h|_A)$, so $h$ preserves it. There are no
new relation symbols.
:::

:::{prf:definition} Congruence, quotient structure
:label: def-structure-congruence

Let $L$ be a first-order language, $M$ an $L$-structure, and $\sim$ an equivalence relation
on $M$. For $\bar a,\bar b\in M^n$ write $\bar a\sim\bar b$ if $a_i\sim b_i$ for
$1\leq i\leq n$. The relation $\sim$ is a *congruence* of $M$ if for every
$n\in\mathbb{N}$, all $n$-ary symbols $f$ and $R$ of $L$, and all $\bar a,\bar b\in M^n$
with $\bar a\sim\bar b$,
$$
f^M(\bar a)\sim f^M(\bar b)\qquad\text{and}\qquad
R^M(\bar a)\ \Leftrightarrow\ R^M(\bar b).
$$
The *quotient structure* $M/{\sim}$ of $M$ by a congruence $\sim$ is the set of
equivalence classes $[a]$ of elements $a\in M$, with the interpretations
$$
f^{M/{\sim}}\bigl([a_1],\dots,[a_n]\bigr)=\bigl[f^M(\bar a)\bigr]
\qquad\text{and}\qquad
R^{M/{\sim}}\bigl([a_1],\dots,[a_n]\bigr)\ \Leftrightarrow\ R^M(\bar a),
$$
which do not depend on the choice of the representatives
(see also {prf:ref}`prop-quotient-structure`).
:::

:::{prf:proposition} Quotient structures
:label: prop-quotient-structure

Let $L$ be a first-order language, $M$ an $L$-structure, and $\sim$ a congruence of $M$.
The interpretations of the symbols of $L$ in the quotient structure $M/{\sim}$ are well
defined. The quotient map $\pi\colon M\to M/{\sim}$, $\pi(a)=[a]$, is a surjective
homomorphism, and $R^{M/{\sim}}(\pi(\bar a))$ holds if and only if $R^M(\bar a)$ holds,
for every $n$-ary relation symbol $R$ and every $\bar a\in M^n$.
:::

:::{prf:proof}
An element of $(M/{\sim})^n$ has the form $([a_1],\dots,[a_n])$ with $\bar a\in M^n$. If
also $[a_i]=[b_i]$ for all $i$, then $\bar a\sim\bar b$, so
$[f^M(\bar a)]=[f^M(\bar b)]$, and $R^M(\bar a)$ holds if and only if $R^M(\bar b)$ holds.
So the interpretations do not depend on the choice of representatives. Their definition
says that $f^{M/{\sim}}(\pi(\bar a))=\pi(f^M(\bar a))$ and that $R^{M/{\sim}}(\pi(\bar a))$
is equivalent to $R^M(\bar a)$. The map $\pi$ is surjective by the definition of the
quotient set.
:::

% history

Hodges, on whose historical notes this account rests, dates the study of structures from
Schröder, after a long prehistory (p. 21 of {cite}`Hodges1993`). The third volume of Schröder's
lectures on the algebra of logic, of 1895, is devoted to relations on a domain of elements
{cite:p}`Schroeder1895`. For sets with operations Birkhoff gave a general definition in 1935
{cite:p}`Birkhoff1935`. An abstract algebra is there a set with a class of operations, which may
take infinitely many arguments and need not be defined everywhere. The paper shows that the
subalgebras of an algebra form a lattice, and that, when the operations have finitely many
arguments, the congruences form a sublattice of the lattice of all equivalence relations on the
algebra (Theorems 2 and 24 of {cite}`Birkhoff1935`). {prf:ref}`def-structure-congruence` extends
these congruences to languages with relation symbols.

Languages with an arbitrary set of symbols occur in a paper of Mal'cev of 1936, which treats
systems of first-order sentences of any cardinality {cite:p}`Malcev1936`. Constants that name
the elements of a structure became a standard tool through the work of Robinson on the
metamathematics of algebra, which began with a thesis of 1949, published in 1951
{cite:p}`RobinsonA1951`; for this use of constants see p. 22 of {cite}`Hodges1993`. In 1957
Tarski and Vaught worked with relational systems, which consist of a nonempty set and a sequence
of relations of finite rank on it. Operations and distinguished elements are treated as
relations, and the subsystems are the substructures (Section 1 of {cite}`TarskiVaught1957`).

The text follows the first chapter of the book of Hodges {cite:p}`Hodges1993`, where structures
may be empty, as here. There a language is called a signature, the constants are listed
separately, and $|L|$ is the maximum of $\aleph_0$ and the number of symbols. Marker
{cite:p}`Marker2002` and Tent and Ziegler {cite:p}`TentZiegler2012` require structures to be
nonempty, and none of the three books admits relation symbols of arity $0$. The behaviour of
substructures under homomorphisms and the bound for generated substructures are also in the
first chapter of Tent and Ziegler (Lemma 1.1.7 and Corollary 1.2.7 of {cite}`TentZiegler2012`).

% formalisation-note

The statements on this page are formalised in Mathlib, in the files
`Mathlib/ModelTheory/Basic.lean` and `Mathlib/ModelTheory/LanguageMap.lean` (by Aaron Anderson,
Jesse Michael Han, and Floris van Doorn), `Mathlib/ModelTheory/Substructures.lean` (by Aaron
Anderson and Gabin Kolly), and `Mathlib/ModelTheory/Bundled.lean`,
`Mathlib/ModelTheory/FinitelyGenerated.lean`, and `Mathlib/ModelTheory/Quotients.lean` (by Aaron
Anderson). As the reference for `Basic.lean` Mathlib names the work of Han and van Doorn, who
set up languages and structures in this way (Section 2 of {cite}`HanVanDoorn2019`).
