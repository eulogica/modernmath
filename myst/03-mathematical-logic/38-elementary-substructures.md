(sec-elementary-substructures)=
# Elementary substructures and the Löwenheim–Skolem theorems

A map between structures is elementary if it preserves and reflects the truth of every
first-order formula, and a substructure is elementary if its inclusion map is. The elements of
an elementary substructure therefore have the same first-order properties in the substructure as
in the large structure. The Löwenheim–Skolem theorems say that an infinite structure has
elementary substructures and elementary extensions of every infinite cardinality that the size
of the language allows, so that a first-order theory cannot control the cardinality of its
infinite models. This page defines elementary embeddings ({prf:ref}`def-elementary-map` and
{prf:ref}`prop-elementary-embeddings-basic`) and elementary substructures
({prf:ref}`def-elementary-substructure`, {prf:ref}`prop-elementary-substructures-basic` and
{prf:ref}`prop-elementary-extensions`, and {prf:ref}`ex-elementary-substructures`). The
Tarski–Vaught test recognises them by looking only at the large structure
({prf:ref}`thm-tarski-vaught`). Unions of directed families of elementary substructures are
treated in {prf:ref}`thm-elementary-directed-unions`. The elementary diagram of a structure is a
theory whose models are the targets of elementary embeddings ({prf:ref}`def-elementary-diagram`
and {prf:ref}`lem-elementary-diagram`). Skolem functions ({prf:ref}`def-skolem-functions`,
{prf:ref}`prop-skolem-expansion`, and {prf:ref}`rem-skolemisation`) lead to the downward
Löwenheim–Skolem theorem ({prf:ref}`thm-downward-lowenheim-skolem` and
{prf:ref}`cor-small-elementary-substructure`), and the compactness theorem leads to the upward
theorem ({prf:ref}`thm-upward-lowenheim-skolem`). Together they give
{prf:ref}`cor-lowenheim-skolem-any-cardinal` and {prf:ref}`cor-lowenheim-skolem-theories` on the
possible cardinalities of models, with consequences in
{prf:ref}`rem-lowenheim-skolem-consequences` and special cases in
{prf:ref}`rem-lowenheim-skolem-history`.

Languages, structures, formulas, and satisfaction are those of
[](#sec-first-order-structures) and [](#sec-first-order-formulas).
Structures may be empty, and constants are function symbols of arity $0$. The
cardinality $|L|$ of a language is the number of its symbols and may be finite. For a
map $h\colon M\to N$ and a tuple $\bar a=(a_1,\dots,a_n)$ of elements of $M$,
$h(\bar a)=(h(a_1),\dots,h(a_n))$. If $\bar a\in M^n$ and $b\in M$, then
$(\bar a,b)\in M^{n+1}$ is the tuple $\bar a$ followed by $b$.

(sec-elementary-embeddings)=
## Elementary embeddings and the Tarski–Vaught test

:::{prf:definition} Elementary embedding
:label: def-elementary-map

Let $L$ be a first-order language and let $M$ and $N$ be $L$-structures. A map
$h\colon M\to N$ is an *elementary embedding*, or an *elementary map*, if,
for every $n\in\mathbb{N}$, every $L$-formula $\varphi(x_1,\dots,x_n)$, and every
$\bar a\in M^n$,
$$
M\models\varphi[\bar a]\quad\Longleftrightarrow\quad N\models\varphi[h(\bar a)].
$$
It suffices that the implication from left to right holds for all formulas, because
$M\not\models\varphi[\bar a]$ means $M\models\neg\varphi[\bar a]$
({prf:ref}`prop-satisfaction-basic`(2)).
:::

:::{prf:proposition} Properties of elementary embeddings
:label: prop-elementary-embeddings-basic

Let $L$ be a first-order language and let $M$, $N$, and $P$ be $L$-structures.

1. Every elementary embedding $M\to N$ is an embedding; in particular it is
   injective.
1. Every isomorphism $M\to N$ is an elementary embedding. If $h\colon M\to N$ and
   $g\colon N\to P$ are elementary embeddings, so is $g\circ h$.
1. If there is an elementary embedding $M\to N$, then $M\equiv N$, and for every
   $L$-theory $T$, $M$ is a model of $T$ if and only if $N$ is a model of $T$.
1. Let $h\colon M\to N$ be an elementary embedding and $A\subseteq M$. The map $h$
   is an elementary embedding of $L(A)$-structures from $M_A$ to the expansion $(N,h|_A)$
   of $N$, in which every constant $a\in A$ is interpreted by $h(a)$.
:::

:::{prf:proof}
(1) The defining condition for atomic formulas says that $h$ is an embedding, by
{prf:ref}`lem-homomorphisms-atomic-formulas`(2).

(2) The first statement is {prf:ref}`prop-satisfaction-isomorphism`(1). If $h$
and $g$ are elementary, then $M\models\varphi[\bar a]$ is equivalent to
$N\models\varphi[h(\bar a)]$, and this is equivalent to
$P\models\varphi[g(h(\bar a))]$.

(3) For $n=0$ the defining condition says that the same sentences hold in $M$ and in
$N$, so $M\equiv N$. Elementarily equivalent structures are models of the same theories
by {prf:ref}`prop-models-of-theories`(4).

(4) Let $\psi(y_1,\dots,y_m)$ be an $L(A)$-formula and $\bar b\in M^m$. By
{prf:ref}`prop-satisfaction-expansion`(4) there are an $L$-formula
$\varphi(x_1,\dots,x_n,y_1,\dots,y_m)$ and $\bar a\in A^n$ such that $\psi$ is
$\varphi(\bar a,\bar y)$. By {prf:ref}`prop-satisfaction-expansion`(3), $\bar b$
satisfies $\psi$ in $M_A$ if and only if $M\models\varphi[\bar a,\bar b]$, and
$h(\bar b)$ satisfies $\psi$ in $(N,h|_A)$ if and only if
$N\models\varphi[h(\bar a),h(\bar b)]$. These conditions are equivalent because $h$ is
elementary.
:::

:::{prf:definition} Elementary substructure
:label: def-elementary-substructure

Let $L$ be a first-order language, $N$ an $L$-structure, and $M$ a substructure of $N$.
If the inclusion map $M\to N$ is an elementary embedding, then $M$ is an
*elementary substructure* of $N$, and $N$ is an *elementary extension* of
$M$; this is written $M\preceq N$. Explicitly, $M\preceq N$ if and only if
$$
M\models\varphi[\bar a]\quad\Longleftrightarrow\quad N\models\varphi[\bar a]
$$
for every $n\in\mathbb{N}$, every $L$-formula $\varphi(x_1,\dots,x_n)$, and every
$\bar a\in M^n$.
:::

:::{prf:proposition} Elementary substructures
:label: prop-elementary-substructures-basic

Let $L$ be a first-order language and $N$ an $L$-structure. The structure $N$ is an
elementary substructure of itself. If $M\preceq N$, then $M\equiv N$; for every
$L$-theory $T$, $M$ is a model of $T$ if and only if $N$ is a model of $T$; and $M$ is
nonempty if and only if $N$ is nonempty.
:::

:::{prf:proof}
The identity of $N$ is an isomorphism, hence an elementary embedding by
{prf:ref}`prop-elementary-embeddings-basic`(2). If $M\preceq N$, then
$M\equiv N$, and $M$ and $N$ are models of the same theories, by
{prf:ref}`prop-elementary-embeddings-basic`(3), applied to the inclusion map.
The last statement is {prf:ref}`ex-cardinality-sentences`(2).
:::

:::{prf:proposition} Elementary embeddings and extensions
:label: prop-elementary-extensions

Let $L$ be a first-order language and let $M$, $N$, and $P$ be $L$-structures.

1. If $M\preceq N$ and $N\preceq P$, then $M\preceq P$.
1. If $M\preceq P$, $N\preceq P$, and $M\subseteq N$, then $M\preceq N$.
1. A map $h\colon M\to N$ is an elementary embedding if and only if its image $h(M)$
   is an elementary substructure of $N$ and $h$ is an isomorphism from $M$ to $h(M)$.
1. If $h\colon M\to N$ is an elementary embedding, there are an elementary extension
   $N'$ of $M$ and an isomorphism $g\colon N\to N'$ with $g(h(a))=a$ for every $a\in M$.
:::

:::{prf:proof}
(1) The inclusion $M\to P$ is the composite of the inclusions $M\to N$ and $N\to P$, so
this is part of {prf:ref}`prop-elementary-embeddings-basic`(2).

(2) The set $M$ is closed under the functions of $P$, whose restrictions to $N$ are the
functions of $N$, so $M$ is a substructure of $N$. For an $L$-formula
$\varphi(x_1,\dots,x_n)$ and $\bar a\in M^n$, $M\models\varphi[\bar a]$ and
$N\models\varphi[\bar a]$ are both equivalent to $P\models\varphi[\bar a]$.

(3) Let $h$ be an elementary embedding. It is an embedding by
{prf:ref}`prop-elementary-embeddings-basic`(1), so $h(M)$ is a substructure of
$N$ and $h$ is an isomorphism $M\to h(M)$, by
{prf:ref}`prop-substructures-and-homomorphisms`(3). Every tuple of elements of
$h(M)$ has the form $h(\bar a)$ with $\bar a\in M^n$. For an $L$-formula
$\varphi(x_1,\dots,x_n)$, $h(M)\models\varphi[h(\bar a)]$ is equivalent to
$M\models\varphi[\bar a]$ by {prf:ref}`prop-satisfaction-isomorphism`(1), and
this is equivalent to $N\models\varphi[h(\bar a)]$. So $h(M)\preceq N$. Conversely, if
$h$ is an isomorphism onto an elementary substructure of $N$, then it is the composite
of two elementary embeddings, the isomorphism $M\to h(M)$ and the inclusion
$h(M)\to N$.

(4) Choose a set $X$ that is disjoint from $M$ and a bijection
$e\colon N\setminus h(M)\to X$. Let $N'=M\cup X$ and let $g\colon N\to N'$ be the map
with $g(h(a))=a$ for $a\in M$ and $g(b)=e(b)$ for $b\in N\setminus h(M)$. It is well
defined and bijective because $h$ is injective. By
{prf:ref}`prop-transport-of-structure` the set $N'$ has an $L$-structure for
which $g$ is an isomorphism. The inclusion $M\to N'$ is $g\circ h$, hence an elementary
embedding by {prf:ref}`prop-elementary-embeddings-basic`(2). In particular it is
an embedding, so the structure of $M$ is the one that $M$ has as a substructure of $N'$
({prf:ref}`def-substructure`), and $M\preceq N'$.
:::

:::{prf:theorem} Tarski–Vaught test
:label: thm-tarski-vaught

Let $L$ be a first-order language.

1. Let $M$ and $N$ be $L$-structures. An embedding $h\colon M\to N$ is an elementary
   embedding if and only if the following condition is satisfied: for every
   $n\in\mathbb{N}$, every $L$-formula $\varphi(x_1,\dots,x_n,y)$, every $\bar a\in M^n$,
   and every $c\in N$ with $N\models\varphi[h(\bar a),c]$ there is $b\in M$ with
   $N\models\varphi[h(\bar a),h(b)]$.
1. Let $S$ be a substructure of an $L$-structure $N$. Then $S\preceq N$ if and only
   if, for every $n\in\mathbb{N}$, every $L$-formula $\varphi(x_1,\dots,x_n,y)$, every
   $\bar a\in S^n$, and every $c\in N$ with $N\models\varphi[\bar a,c]$, there is $b\in S$
   with $N\models\varphi[\bar a,b]$.
1. Let $N$ be an $L$-structure and $A$ a subset of $N$. The set $A$ is the
   underlying set of an elementary substructure of $N$ if and only if
   $A\cap D\neq\emptyset$ for every nonempty $A$-definable subset $D$ of $N$.

:::

:::{prf:proof}
(1) Let $h$ be elementary and $N\models\varphi[h(\bar a),c]$. By
{prf:ref}`prop-satisfaction-basic`(2),
$N\models(\exists y\,\varphi)[h(\bar a)]$, so $M\models(\exists y\,\varphi)[\bar a]$,
and there is $b\in M$ with $M\models\varphi[\bar a,b]$. Hence
$N\models\varphi[h(\bar a),h(b)]$.

Conversely, suppose that the condition is satisfied. The proof is by induction on the
$L$-formula $\varphi$ that, for every assignment $a$ in $M$ whose domain contains the
free variables of $\varphi$, $M\models\varphi[a]$ if and only if
$N\models\varphi[h\circ a]$. For atomic formulas this is
{prf:ref}`lem-homomorphisms-atomic-formulas`(2), the formula $\bot$ holds neither in
$M$ nor in $N$, and the statements for $\varphi$ and $\psi$ give that for
$\varphi\to\psi$. Now let the statement be true for $\varphi$, and let $a$ be an
assignment in $M$ whose domain contains the free variables of $\forall x\,\varphi$. For
$b\in M$, $h\circ(a(x/b))=(h\circ a)(x/h(b))$, so the induction hypothesis says that
$$
M\models\varphi[a(x/b)]\quad\Longleftrightarrow\quad
N\models\varphi[(h\circ a)(x/h(b))].
$$
If $N\models(\forall x\,\varphi)[h\circ a]$, then the right side is true for all
$b\in M$, and $M\models(\forall x\,\varphi)[a]$. If
$N\not\models(\forall x\,\varphi)[h\circ a]$, there is $c\in N$ with
$N\models\neg\varphi[(h\circ a)(x/c)]$. Let $x_1,\dots,x_n$ be the free variables of
$\varphi$ other than $x$, and let $\bar a=(a(x_1),\dots,a(x_n))$. By
{prf:ref}`prop-satisfaction-basic`(1), $\neg\varphi$, as a formula
$\varphi'(x_1,\dots,x_n,x)$, satisfies $N\models\varphi'[h(\bar a),c]$. By the
condition there is $b\in M$ with $N\models\varphi'[h(\bar a),h(b)]$, that is,
$N\not\models\varphi[(h\circ a)(x/h(b))]$. So $M\not\models\varphi[a(x/b)]$, and
$M\not\models(\forall x\,\varphi)[a]$.

(2) This is (1) for the inclusion map $S\to N$.

(3) For an $L$-formula $\varphi(x_1,\dots,x_n,y)$ and $\bar a\in A^n$, the set
$\{b\in N:N\models\varphi[\bar a,b]\}$ is $A$-definable, since it is defined by the
$L(A)$-formula $\varphi(\bar a,y)$. Every $A$-definable subset of $N$ has this form.
Both statements are contained in {prf:ref}`prop-satisfaction-expansion`(3)
and (4).

Let $A$ be the underlying set of an elementary substructure of $N$, and let
$D=\{b\in N:N\models\varphi[\bar a,b]\}$ be nonempty, with $\bar a\in A^n$. By (2)
there is $b\in A$ with $N\models\varphi[\bar a,b]$, so $b\in A\cap D$.

Conversely, let $A$ meet every nonempty $A$-definable subset of $N$. If $f$ is an
$n$-ary function symbol and $\bar a\in A^n$, then $\{f^N(\bar a)\}$ is defined by the
formula $y=f(\bar a)$, so it meets $A$, that is, $f^N(\bar a)\in A$. Hence $A$ is a
substructure of $N$. If $\varphi(x_1,\dots,x_n,y)$ is an $L$-formula, $\bar a\in A^n$,
$c\in N$, and $N\models\varphi[\bar a,c]$, then $D=\{b\in N:N\models\varphi[\bar a,b]\}$
is nonempty and $A$-definable, so there is $b\in A\cap D$. By (2), $A\preceq N$.
:::

:::{prf:example} Substructures that are elementary or not
:label: ex-elementary-substructures

(1) Let $L$ have one binary relation symbol $<$, and let $N$ be the set $\mathbb{N}$
with its usual strict order. The set $M=\{1,2,3,\dots\}$ is a substructure of $N$, and
$n\mapsto n+1$ is an isomorphism $N\to M$, so $M\equiv N$. But $M$ is not an elementary
substructure of $N$: the formula $\exists y\,(y<x)$ is satisfied by $1$ in $N$ and not
in $M$.

(2) Let $S$ be a substructure of an $L$-structure $N$ with the following property: for
all $n\in\mathbb{N}$, $\bar a\in S^n$, and $c\in N$ there is an automorphism $\alpha$ of
$N$ with $\alpha(\bar a)=\bar a$ and $\alpha(c)\in S$. Then $S\preceq N$. Indeed, if $N\models\varphi[\bar a,c]$, then
$N\models\varphi[\bar a,\alpha(c)]$ by
{prf:ref}`prop-satisfaction-isomorphism`(1), and
{prf:ref}`thm-tarski-vaught`(2) applies.

(3) Let $L$ be the empty language and let $S$ be an infinite subset of a set $N$. Given
$\bar a\in S^n$ and $c\in N$, let $\alpha$ be the identity if $c\in S$; otherwise
choose $d\in S$ different from $a_1,\dots,a_n$ and let $\alpha$ interchange $c$ and $d$
and fix all other elements. By (2), $S\preceq N$.
:::

(sec-elementary-unions-diagrams)=
## Unions and diagrams

:::{prf:theorem} Unions of elementary families
:label: thm-elementary-directed-unions

Let $L$ be a first-order language and $I$ a nonempty partially ordered set that is
directed, that is, for all $i,j\in I$ there is $k\in I$ with $i\leq k$ and $j\leq k$.
Let $(M_i)_{i\in I}$ be a family of $L$-structures such that $M_i\preceq M_j$ whenever
$i\leq j$. The union $M=\bigcup_{i\in I}M_i$ of the underlying sets has exactly one
$L$-structure for which every $M_i$ is a substructure of $M$, and for this structure
$M_i\preceq M$ for every $i\in I$.
:::

:::{prf:proof}
Let $f$ and $R$ be $n$-ary symbols and $\bar a\in M^n$. Since $I$ is nonempty and
directed, there is $i\in I$ with $\bar a\in M_i^n$. If also $\bar a\in M_j^n$, choose
$k\in I$ with $i,j\leq k$. As $M_i$ and $M_j$ are substructures of $M_k$,
$f^{M_i}(\bar a)=f^{M_k}(\bar a)=f^{M_j}(\bar a)$, and $R^{M_i}(\bar a)$,
$R^{M_k}(\bar a)$, and $R^{M_j}(\bar a)$ are equivalent. So
$f^M(\bar a)=f^{M_i}(\bar a)$, and $R^M(\bar a)$ if and only if $R^{M_i}(\bar a)$,
defines an $L$-structure on $M$. Every $M_i$ is a substructure of it, and it is the
only structure with this property.

The following statement is proved by induction on the $L$-formula $\varphi$: for every
$i\in I$ and every assignment $a$ in $M_i$ whose domain contains the free variables of
$\varphi$, $M_i\models\varphi[a]$ if and only if $M\models\varphi[a]$. For atomic
formulas this is {prf:ref}`lem-homomorphisms-atomic-formulas`(2) for the inclusion
$M_i\to M$. The cases of $\bot$ and $\varphi\to\psi$ are immediate. Let the statement
be true for $\varphi$, and let $a$ be an assignment in $M_i$ whose domain contains the
free variables of $\forall x\,\varphi$. If $M\models(\forall x\,\varphi)[a]$, then
$M\models\varphi[a(x/b)]$ for all $b\in M_i$, so $M_i\models\varphi[a(x/b)]$ for all
$b\in M_i$, and $M_i\models(\forall x\,\varphi)[a]$. If
$M\not\models(\forall x\,\varphi)[a]$, there is $b\in M$ with
$M\not\models\varphi[a(x/b)]$. Since $I$ is directed there is $k\geq i$ with
$b\in M_k$. By the induction hypothesis for $M_k$, $M_k\not\models\varphi[a(x/b)]$, so
$M_k\not\models(\forall x\,\varphi)[a]$. As $M_i\preceq M_k$,
$M_i\not\models(\forall x\,\varphi)[a]$.
:::

:::{prf:definition} Elementary diagram
:label: def-elementary-diagram

Let $L$ be a first-order language and $M$ an $L$-structure. Let $L(M)$ be the language
obtained from $L$ by adding a constant for every element of $M$, and let $M_M$ be the
$L(M)$-structure that expands $M$ and in which every constant $a\in M$ is interpreted
by the element $a$. The *elementary diagram* of $M$ is the $L(M)$-theory
$\mathrm{Th}(M_M)$ of all $L(M)$-sentences that hold in $M_M$. Elsewhere only the elements of a
set that generates $M$ are named.
:::

:::{prf:lemma} Elementary diagram lemma
:label: lem-elementary-diagram

Let $L$ be a first-order language, let $M$ and $N$ be $L$-structures, and let
$h\colon M\to N$ be a map. The $L(M)$-structure $(N,h)$, which expands $N$ and in which
every constant $a\in M$ is interpreted by $h(a)$, is a model of the elementary diagram
$\mathrm{Th}(M_M)$ if and only if $h$ is an elementary embedding. In particular, if
$N'$ is a model of the elementary diagram of $M$, then $a\mapsto a^{N'}$ is an
elementary embedding from $M$ to the reduct $N'|L$.
:::

:::{prf:proof}
Let $(N,h)$ be a model of $\mathrm{Th}(M_M)$. By
{prf:ref}`prop-models-of-theories`(3), the same $L(M)$-sentences hold in $M_M$
and in $(N,h)$. Let $\varphi(x_1,\dots,x_n)$ be an $L$-formula and $\bar a\in M^n$. By
{prf:ref}`prop-satisfaction-expansion`(3), $M\models\varphi[\bar a]$ if and only
if $M_M\models\varphi(\bar a)$, and $N\models\varphi[h(\bar a)]$ if and only if
$(N,h)\models\varphi(\bar a)$. As $\varphi(\bar a)$ is an $L(M)$-sentence, these
conditions are equivalent, and $h$ is elementary.

Conversely, let $h$ be elementary. By
{prf:ref}`prop-elementary-embeddings-basic`(4) with $A=M$, $h$ is an elementary
embedding from $M_M$ to $(N,h)$, so $(N,h)$ is a model of $\mathrm{Th}(M_M)$ by
{prf:ref}`prop-elementary-embeddings-basic`(3).

An $L(M)$-structure $N'$ is $(N,h)$ for its reduct $N$ to $L$ and the map $h$ with
$h(a)=a^{N'}$, so the last statement is a special case.
:::

(sec-skolem-functions)=
## Skolem functions

:::{prf:definition} Skolem functions
:label: def-skolem-functions

Let $L$ be a first-order language and $M$ a nonempty $L$-structure. A *Skolem
function* in $M$ for an $L$-formula $\varphi(x_1,\dots,x_n,y)$ is a map
$s\colon M^n\to M$ such that, for every $\bar a\in M^n$,
$$
M\models\varphi[\bar a,b]\text{ for some }b\in M\quad\Longrightarrow\quad
M\models\varphi[\bar a,s(\bar a)].
$$

Fix distinct variables $v_0,v_1,v_2,\dots$. The language $L^{\mathrm{Sk}}$ is obtained
from $L$ by adding, for every $n\in\mathbb{N}$ and every $L$-formula $\varphi$ whose
free and bound variables belong to $\{v_0,v_1,\dots\}$ and whose free variables are
among $v_0,\dots,v_n$, a new $n$-ary function symbol $s_{n,\varphi}$. A *Skolem
expansion* of $M$ is an expansion $M'$ of $M$ to $L^{\mathrm{Sk}}$ in which every
symbol $s_{n,\varphi}$ is interpreted by a Skolem function in $M$ for the formula
$\varphi(v_0,\dots,v_{n-1},v_n)$, with $v_n$ in the place of $y$. For $n=0$ this is an
element of $M$ that satisfies $\varphi(v_0)$ if there is one.
:::

:::{prf:proposition} Skolem expansions
:label: prop-skolem-expansion

Let $L$ be a first-order language and $M$ a nonempty $L$-structure.

1. The structure $M$ has a Skolem expansion.
1. The language $L^{\mathrm{Sk}}$ has at most $\max(|L|,\aleph_0)$ function symbols.
1. If $M'$ is a Skolem expansion of $M$, then every substructure of $M'$ is the
   underlying set of an elementary substructure of $M$.
:::

:::{prf:proof}
(1) For every formula $\varphi(x_1,\dots,x_n,y)$ there is a Skolem function in $M$: fix
$m\in M$, let $s(\bar a)$ be an element $b$ with $M\models\varphi[\bar a,b]$ if there
is one, chosen by the axiom of choice, and let $s(\bar a)=m$ if there is none.

(2) Let $\kappa=\max(|L|,\aleph_0)$. By {prf:ref}`thm-number-of-formulas`(3) there
are at most $\kappa$ formulas with variables in $\{v_0,v_1,\dots\}$. So the set of the
symbols $s_{n,\varphi}$ is the union, over $n\in\mathbb{N}$, of sets of cardinality at
most $\kappa$, and its cardinality is at most $\kappa$ by
{prf:ref}`thm-cardinal-absorption`(3). By part (2) of the same theorem the set of
all function symbols of $L^{\mathrm{Sk}}$ has at most $\kappa$ elements.

(3) Let $S$ be a substructure of $M'$. By
{prf:ref}`prop-language-expansion-basic`(2) it is a substructure of $M$. Let
$\varphi(x_1,\dots,x_n,y)$ be an $L$-formula, $\bar a\in S^n$, and $c\in M$ with
$M\models\varphi[\bar a,c]$. Let $\varphi(v_0,\dots,v_n)$ be obtained from $\varphi$ by
substituting $v_0,\dots,v_{n-1}$ for $x_1,\dots,x_n$ and $v_n$ for $y$, after renaming
bound variables if necessary, and let $\psi$ be obtained from $\varphi(v_0,\dots,v_n)$
by renaming the bound variables so that they belong to $\{v_0,v_1,\dots\}$, which is
possible by {prf:ref}`thm-number-of-formulas`(2). By
{prf:ref}`lem-renaming-bound-variables`, $M\models\psi[\bar a,b]$ if and only if
$M\models\varphi[\bar a,b]$, for every $b\in M$. In particular
$M\models\psi[\bar a,c]$, so $M\models\psi[\bar a,b]$ for $b=s_{n,\psi}^{M'}(\bar a)$,
because $s_{n,\psi}$ is interpreted by a Skolem function. Hence
$M\models\varphi[\bar a,b]$, and $b\in S$, because $S$ is closed under the functions of
$M'$. By {prf:ref}`thm-tarski-vaught`(2), $S\preceq M$.
:::

:::{prf:remark} Theories with Skolem functions
:label: rem-skolemisation

The symbols of $L^{\mathrm{Sk}}$ take care of the $L$-formulas only. The construction
can be repeated with $L^{\mathrm{Sk}}$ in the place of $L$, and after countably many
steps one obtains a language in which every formula has a Skolem function that is given
by a symbol or a term of the language itself. For the proof of the downward Löwenheim–Skolem theorem
one step is enough.
:::

(sec-lowenheim-skolem)=
## The Löwenheim–Skolem theorems

:::{prf:theorem} Downward Löwenheim–Skolem theorem
:label: thm-downward-lowenheim-skolem

Let $L$ be a first-order language, $M$ an $L$-structure, $A$ a subset of $M$, and
$\kappa$ an infinite cardinal with
$$
|A|\leq\kappa,\qquad |L|\leq\kappa\qquad\text{and}\qquad \kappa\leq|M|.
$$
There is an elementary substructure $S$ of $M$ with $A\subseteq S$ and $|S|=\kappa$.
:::

:::{prf:proof}
Since $\kappa\leq|M|$, there is a subset $B$ of $M$ with $|B|=\kappa$. Let
$A'=A\cup B$. By {prf:ref}`thm-cardinal-absorption`, $|A'|\leq\kappa+\kappa=\kappa$.
The structure $M$ is nonempty because $\kappa$ is infinite, so it has a Skolem
expansion $M'$, by {prf:ref}`prop-skolem-expansion`(1). Let $S$ be the
substructure of $M'$ generated by $A'$
({prf:ref}`prop-substructure-lattice`(2)). By
{prf:ref}`prop-skolem-expansion`(3), $S$ is an elementary substructure of $M$,
and it contains $A$. By {prf:ref}`thm-generated-substructure-cardinality`, $|S|$ is
at most the maximum of $|A'|$, $\aleph_0$, and the number of function symbols of
$L^{\mathrm{Sk}}$, and this maximum is at most $\kappa$ by
{prf:ref}`prop-skolem-expansion`(2). Finally $\kappa=|B|\leq|S|$ because
$B\subseteq S$. So $|S|=\kappa$ by {prf:ref}`thm-schroeder-bernstein`.
:::

:::{prf:corollary} Small elementary substructures
:label: cor-small-elementary-substructure

Let $L$ be a first-order language.

1. Let $M$ be an $L$-structure and $A\subseteq M$. There is an elementary
   substructure $S$ of $M$ with $A\subseteq S$ and $|S|\leq\max(|A|,|L|,\aleph_0)$.
1. Every satisfiable $L$-theory has a nonempty model of cardinality at most
   $\max(|L|,\aleph_0)$. In particular, if $L$ is countable, every satisfiable $L$-theory
   has a nonempty countable model.

:::

:::{prf:proof}
(1) Let $\kappa=\max(|A|,|L|,\aleph_0)$. If $\kappa\leq|M|$,
{prf:ref}`thm-downward-lowenheim-skolem` gives an elementary substructure of
cardinality $\kappa$ that contains $A$. Otherwise $|M|<\kappa$, by
{prf:ref}`thm-cardinal-comparability`, and $S=M$ has the properties required.

(2) Let $M$ be a nonempty model of the theory. By (1) with $A=\emptyset$ there is
$S\preceq M$ with $|S|\leq\max(|L|,\aleph_0)$. By
{prf:ref}`prop-elementary-substructures-basic`, $S$ is nonempty and a model of
the theory.
:::

:::{prf:theorem} Upward Löwenheim–Skolem theorem
:label: thm-upward-lowenheim-skolem

Let $L$ be a first-order language, $M$ an infinite $L$-structure, and $\kappa$ a
cardinal with $\kappa\geq|M|$ and $\kappa\geq|L|$. There are an $L$-structure $N$ of
cardinality $\kappa$ and an elementary embedding $M\to N$. In other words, $M$ has an
elementary extension of cardinality $\kappa$.
:::

:::{prf:proof}
The elementary diagram $\mathrm{Th}(M_M)$ is an $L(M)$-theory with the infinite model $M_M$. By
{prf:ref}`thm-large-models`, which is a consequence of the compactness theorem, it
has a model $N_0$ with $|N_0|\geq\kappa$. The language $L(M)$ has cardinality
$|L|+|M|\leq\kappa$, by {prf:ref}`prop-language-expansion-basic`(3) and
{prf:ref}`thm-cardinal-absorption`, where $\kappa$ is infinite because
$\kappa\geq|M|$. So {prf:ref}`thm-downward-lowenheim-skolem`, applied to the
$L(M)$-structure $N_0$ and the empty set, gives an elementary substructure $N'$ of
$N_0$ of cardinality $\kappa$. By
{prf:ref}`prop-elementary-substructures-basic`, $N'$ is a model of
$\mathrm{Th}(M_M)$. By {prf:ref}`lem-elementary-diagram` the map $a\mapsto a^{N'}$ is
an elementary embedding from $M$ to the reduct $N$ of $N'$ to $L$, and
$|N|=|N'|=\kappa$. The reformulation follows from
{prf:ref}`prop-elementary-extensions`(4).
:::

:::{prf:corollary} Structures of given cardinality
:label: cor-lowenheim-skolem-any-cardinal

Let $L$ be a first-order language, $M$ an infinite $L$-structure, and $\kappa$ a
cardinal with $\kappa\geq\max(|L|,\aleph_0)$. There is an $L$-structure $N$ of
cardinality $\kappa$ such that there is an elementary embedding $N\to M$ or an
elementary embedding $M\to N$. In both cases $N\equiv M$.
:::

:::{prf:proof}
By {prf:ref}`thm-cardinal-comparability`, $\kappa\leq|M|$ or $|M|\leq\kappa$. In the
first case {prf:ref}`thm-downward-lowenheim-skolem` with $A=\emptyset$ gives an
elementary substructure $N$ of $M$ with $|N|=\kappa$, and the inclusion $N\to M$ is an
elementary embedding. In the second case {prf:ref}`thm-upward-lowenheim-skolem`
applies. In both cases $N\equiv M$ by
{prf:ref}`prop-elementary-embeddings-basic`(3).
:::

:::{prf:corollary} Löwenheim–Skolem theorem for theories
:label: cor-lowenheim-skolem-theories

Let $L$ be a first-order language and $T$ an $L$-theory that has an infinite model. For
every cardinal $\kappa\geq\max(|L|,\aleph_0)$, $T$ has a model of cardinality $\kappa$.
:::

:::{prf:proof}
Let $M$ be an infinite model of $T$. By
{prf:ref}`cor-lowenheim-skolem-any-cardinal` there is an $L$-structure $N$ of
cardinality $\kappa$ with $N\equiv M$, and $N$ is a model of $T$ by
{prf:ref}`prop-models-of-theories`(4).
:::

:::{prf:remark} Consequences
:label: rem-lowenheim-skolem-consequences

An infinite structure $M$ is never determined up to isomorphism by its theory: for
every cardinal $\kappa>|M|$ with $\kappa\geq|L|$ there is a structure of cardinality
$\kappa$ that is elementarily equivalent to $M$
({prf:ref}`cor-lowenheim-skolem-any-cardinal`), and it is not isomorphic to $M$.

Let $L$ be the language with one binary relation symbol $\in$. If the axioms of set
theory have a model, they have a countable model $M$, by
{prf:ref}`cor-small-elementary-substructure`(2). The sentence that says that the
set of the real numbers is uncountable follows from the axioms, so it holds in $M$,
although the element of $M$ that satisfies the definition of this set has only
countably many elements in $M$. This is not a contradiction: the sentence says that
there is no enumeration of the set among the elements of $M$. This situation is called Skolem's paradox.
:::

:::{prf:remark} Special cases
:label: rem-lowenheim-skolem-history

The following special cases are contained in
{prf:ref}`cor-small-elementary-substructure`(2). A single
sentence that has a nonempty model has a nonempty countable one, and so has every satisfiable theory
in a countable language.
{prf:ref}`thm-downward-lowenheim-skolem` and {prf:ref}`thm-upward-lowenheim-skolem` say more: the
new structure is an elementary substructure or an elementary extension of the given one. For a
substructure this is seen with the
criterion of {prf:ref}`thm-tarski-vaught`(2). Chains of
elementary extensions can be continued through their unions, by
{prf:ref}`thm-elementary-directed-unions`.
:::

% history

Löwenheim proved in 1915, in the language of the calculus of relatives, that a sentence which
has a model has a countable one {cite:p}`Loewenheim1915`. In 1920 Skolem gave a simpler proof
and extended the result to countable sets of sentences (Theorem 2, pp. 6–7, and Theorem 3, p. 11
of {cite}`Skolem1920`). The functions that
bear Skolem's name come from this paper (p. 128 of {cite}`Hodges1993`). Two years later, in a
lecture on the foundations of set theory, Skolem gave a proof without the axiom of choice, and
pointed out that an axiom system for set theory has countable models if it has any; this is the
paradox of {prf:ref}`rem-lowenheim-skolem-consequences` ({cite}`Skolem1923`; p. 128 of
{cite}`Hodges1993`). Mal'cev admitted sets of sentences of any cardinality in 1936. For an
infinite set of sentences, every model contains a model whose cardinality is at most that of the
set, and every infinite model has a proper extension that is again a model {cite:p}`Malcev1936`.

Tarski knew in 1928 that a theory with an infinite model has an uncountable one (p. 318 of
{cite}`Hodges1993`). The proof was long and stayed unpublished (p. 94 of
{cite}`TarskiVaught1957`). Later Henkin and Robinson proved independently that an infinite
structure has elementarily equivalent extensions of larger cardinality ({cite}`RobinsonA1951`;
p. 94 of {cite}`TarskiVaught1957`).

Elementary substructures and extensions were defined by Tarski and Vaught in 1957, under the
name of arithmetical extensions; Robinson had given examples before (p. 84 of
{cite}`Hodges1993`). The notion and most of the general results are Tarski's, and had been
discussed in a seminar at Berkeley in 1952–53 (p. 82 of {cite}`TarskiVaught1957`). Their paper
has the criterion of {prf:ref}`thm-tarski-vaught`(2), the theorem on directed unions, the
comparison of structures with constants for all elements, which is the content of
{prf:ref}`lem-elementary-diagram`, and both Löwenheim–Skolem theorems in the form for elementary
substructures and extensions that is given here (Theorems 1.9, 1.10, 1.11, 2.1, and 2.2 of
{cite}`TarskiVaught1957`). It proves the downward theorem by closing a set under witnesses for
formulas, without Skolem functions. The results are written out for structures with one ternary
relation (p. 84 of {cite}`TarskiVaught1957`), and the theorem on unions is stated for nonempty
families in which any two structures have a common elementary extension that belongs to the
family (Theorem 1.9, p. 86 of {cite}`TarskiVaught1957`). Both Löwenheim–Skolem theorems extend
with the same proofs to structures with at most countably many relations. The authors add that
the downward theorem holds for larger languages of cardinality at most $\kappa$, and that they
do not know this for the upward theorem in every case (p. 95 of {cite}`TarskiVaught1957`). The
first two parts of {prf:ref}`ex-elementary-substructures` are also there; the criterion by
automorphisms is due to Vaught (p. 91 and Theorem 3.1 of {cite}`TarskiVaught1957`).

The text follows Hodges {cite:p}`Hodges1993`, in particular in the use of Skolem functions, and
the second chapter of Tent and Ziegler {cite:p}`TentZiegler2012`; Marker's book treats the same
theorems (Section 2.3 of {cite}`Marker2002`). The elementary diagram of Hodges names only the
elements of a generating set (p. 56 of {cite}`Hodges1993`). Robinson's complete diagram consists
only of the atomic sentences that hold in $M$ and the negations of those that do not (6.6.4, p.
74 of {cite}`RobinsonA1951`).

% formalisation-note

The statements on this page are formalised in Mathlib, in the files
`Mathlib/ModelTheory/ElementaryMaps.lean`,
`Mathlib/ModelTheory/ElementarySubstructures.lean`,
`Mathlib/ModelTheory/Skolem.lean`, and
`Mathlib/ModelTheory/Satisfiability.lean` (by Aaron Anderson).
{prf:ref}`prop-elementary-extensions`,
{prf:ref}`ex-elementary-substructures`, {prf:ref}`thm-elementary-directed-unions`,
and the remarks are not in Mathlib.
