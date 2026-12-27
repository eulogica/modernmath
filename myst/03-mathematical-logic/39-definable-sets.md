---
description: "Definable sets in first-order logic: the operations that preserve definability, the role of parameters and automorphisms, the number of definable sets, and functions with a definable graph."
---
(sec-definable-sets)=
# Definable sets

A formula with free variables $x_1,\dots,x_n$ defines a subset of $M^n$ in every
structure $M$ for its language, the set of the tuples that satisfy it. The sets that
arise in this way, when elements of a set $A\subseteq M$ of parameters may occur in the
formula, are the $A$-definable sets ({prf:ref}`def-definable-set` and
{prf:ref}`ex-definable-sets`); they are the sets that the language can describe, and
much of model theory studies how complicated they are. This page collects the
operations under which they are closed. After the dependence on the parameters and the
language ({prf:ref}`prop-definable-parameters`) come the Boolean operations
({prf:ref}`prop-definable-sets-boolean-algebra`), the changes of variables
({prf:ref}`prop-definable-substitution`), points and diagonals
({prf:ref}`prop-definable-points`), and the projections
({prf:ref}`thm-definable-projection`), which correspond to quantifiers. Two criteria
show that a set is not definable: definable sets are invariant under automorphisms
({prf:ref}`prop-definable-automorphisms` and
{prf:ref}`ex-definable-pure-set`), and there are few of them
({prf:ref}`prop-number-of-definable-sets`). The last section treats functions with
a definable graph ({prf:ref}`def-definable-function` and
{prf:ref}`prop-definable-map-graph` and {prf:ref}`prop-definable-functions`), with
the images of definable sets ({prf:ref}`cor-definable-images`), and the functions
given by terms ({prf:ref}`def-term-definable-function` and
{prf:ref}`prop-term-definable-functions`). The last result is that the zero sets
of finitely many polynomials over a field are definable
({prf:ref}`prop-polynomial-zero-sets-definable`).

Throughout, $L$ is a first-order language and $M$ is an $L$-structure, which may be
empty. For a set $I$, $M^I$ is the set of the families $b=(b_i)_{i\in I}$ of elements of
$M$, and $M^n$ is $M^I$ for $I=\{1,\dots,n\}$. To $I$ belongs a family $(x_i)_{i\in I}$
of distinct variables, and $M\models\varphi[b]$ means that $\varphi$ holds in $M$ when
each $x_i$ has the value $b_i$. The set $I$ may be infinite; a formula contains only
finitely many of the $x_i$. For $A\subseteq M$ the language $L(A)$ has a constant for
every element of $A$, and $M_A$ is $M$ as an $L(A)$-structure in which the constant $a$
denotes $a$ ({prf:ref}`def-language-expansion`). For disjoint sets $I$ and $J$, an
element of $M^{I\cup J}$ is written $(b,c)$ with $b\in M^I$ and $c\in M^J$, and $I\sqcup J$
is the disjoint union of any two sets.

(sec-definability-parameters)=
## Definition, examples, and parameters

:::{prf:definition} Definable set
:label: def-definable-set

Let $M$ be an $L$-structure, $A\subseteq M$, and $I$ a set. A subset $D$ of $M^I$ is
*$A$-definable*, or *definable over $A$*, if there is an $L(A)$-formula
$\varphi$, with free variables among $(x_i)_{i\in I}$, such that
$$
D=\{b\in M^I:M_A\models\varphi[b]\}.
$$
One says that $\varphi$ *defines* $D$, and the elements of $A$ are the
*parameters*. The set $D$ is *definable* if it is $M$-definable, and
*definable without parameters* if it is $\emptyset$-definable. For
$I=\{1,\dots,n\}$ this defines the $A$-definable subsets of $M^n$, and for $n=1$ those of
$M$.
:::

:::{prf:example}
:label: ex-definable-sets

(1) For a relation symbol $R$ of $L$ of arity $n$, the set $R^M\subseteq M^n$ is
$\emptyset$-definable, by the formula $R(x_1,\dots,x_n)$.

(2) In the field $\mathbb{R}$, as a structure in the language of rings
({prf:ref}`def-language-of-rings`), the set $\{(a,b):a<b\}$ is
$\emptyset$-definable, by the formula
$\exists z\,(\neg(z=0)\wedge x_2=x_1+z\cdot z)$, since the squares of the nonzero real
numbers are the positive real numbers.

(3) In the ring $\mathbb{Z}$ the set $\mathbb{N}$ is $\emptyset$-definable, by the
formula $\exists z_1\exists z_2\exists z_3\exists z_4\,
(x_1=z_1z_1+z_2z_2+z_3z_3+z_4z_4)$, by Lagrange's theorem that every natural number is a
sum of four squares.

(4) In the ring $F[X]$ of polynomials over a field $F$, the set $F$ of the constant
polynomials is $\emptyset$-definable, by the formula
$x_1=0\vee\exists y\,(x_1\cdot y=1)$, since the units of $F[X]$ are the nonzero constants.
:::

:::{prf:proposition} Parameters and language
:label: prop-definable-parameters

Let $M$ be an $L$-structure, $A\subseteq M$, $I$ a set, and $D\subseteq M^I$.

1. The set $D$ is $\emptyset$-definable if and only if $D=\{b:M\models\varphi[b]\}$
   for an $L$-formula $\varphi$ with free variables among $(x_i)_{i\in I}$.
1. Let $(y_a)_{a\in A}$ be distinct variables different from the $x_i$. The set $D$ is
   $A$-definable if and only if there is an $L$-formula $\psi$ with free variables among
   the $x_i$ and the $y_a$, such that $D$ is the set of the $b\in M^I$ for which $\psi$
   holds in $M$ when each $x_i$ has the value $b_i$ and each $y_a$ the value $a$.
1. The set $D$ is $A$-definable in the $L$-structure $M$ if and only if it is
   $\emptyset$-definable in the $L(A)$-structure $M_A$.
1. If $D$ is $A$-definable and $A\subseteq B\subseteq M$, then $D$ is $B$-definable.
1. The set $D$ is $A$-definable if and only if it is $A_0$-definable for some finite
   subset $A_0$ of $A$.
1. If $L\subseteq L'$ and $M'$ is an expansion of $M$ to an $L'$-structure, then every
   subset of $M^I$ that is $A$-definable in $M$ is $A$-definable in $M'$.
:::

:::{prf:proof}
(1) and (3) The language $L(\emptyset)$ is $L$, and $L(A)(\emptyset)$ is $L(A)$.

(2) Let $\psi$ be given. Replacing every free occurrence of $y_a$ by the constant $a$
gives an $L(A)$-formula $\varphi$ with free variables among the $x_i$, and
$M_A\models\varphi[b]$ if and only if $\psi$ holds in $M$ at the values $b_i$ and $a$, by
{prf:ref}`prop-satisfaction-expansion`(3). Conversely, let $\varphi$ be an
$L(A)$-formula that defines $D$. By {prf:ref}`lem-renaming-bound-variables`(1) its bound
variables may be renamed, so we may assume that none of the $y_a$ occurs in $\varphi$. If
$\psi$ is obtained by replacing every constant $a\in A$ in $\varphi$ by $y_a$, then $\varphi$
arises from $\psi$ as before.

(4) An $L(A)$-formula is an $L(B)$-formula, and $M_A$ is a reduct of $M_B$. So the
formula defines the same set in both, by {prf:ref}`prop-satisfaction-expansion`(1).

(5) An $L(A)$-formula contains finitely many constants, so it is an $L(A_0)$-formula for
a finite subset $A_0$ of $A$, and it defines the same set in $M_{A_0}$ and in $M_A$ by
the argument of (4). The converse is (4).

(6) An $L(A)$-formula is an $L'(A)$-formula, and $M_A$ is a reduct of $M'_A$. Apply
{prf:ref}`prop-satisfaction-expansion`(1) again.
:::

(sec-definable-sets-operations)=
## Operations on definable sets

:::{prf:proposition} Boolean operations
:label: prop-definable-sets-boolean-algebra

Let $M$ be an $L$-structure, $A\subseteq M$, and $I$ a set.

1. The sets $\emptyset$ and $M^I$ are $A$-definable subsets of $M^I$. If
   $D,E\subseteq M^I$ are $A$-definable, so are $D\cap E$, $D\cup E$, $M^I\setminus D$,
   $D\setminus E$, and $(M^I\setminus D)\cup E$.
1. The intersection and the union of finitely many $A$-definable subsets of $M^I$ are
   $A$-definable, where the intersection of no subsets is $M^I$.
1. With the operations $\cap$, $\cup$, and $D\mapsto M^I\setminus D$, the set of the
   $A$-definable subsets of $M^I$ is a Boolean algebra.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-satisfaction-basic`(2), the formulas $\bot$ and $\top$
define $\emptyset$ and $M^I$. If $\varphi$ and $\psi$ define $D$ and $E$, then
$\varphi\wedge\psi$, $\varphi\vee\psi$, $\neg\varphi$, $\varphi\wedge\neg\psi$, and
$\varphi\to\psi$ define the five sets, in this order. (2) follows from (1) by induction
on the number of sets. (3) By (1) the $A$-definable subsets form a subalgebra of the
Boolean algebra of all subsets of $M^I$.
:::

:::{prf:proposition} Change of variables
:label: prop-definable-substitution

Let $M$ be an $L$-structure, $A\subseteq M$, and $f\colon I\to J$ a map of sets. For
$c\in M^J$ write $c\circ f=(c_{f(i)})_{i\in I}\in M^I$.

1. If $D\subseteq M^I$ is $A$-definable, so is
   $\{c\in M^J:c\circ f\in D\}\subseteq M^J$.
1. If $f$ is bijective and $E\subseteq M^J$ is $A$-definable, so is
   $\{c\circ f:c\in E\}\subseteq M^I$.

In particular, if $D\subseteq M^I$ is $A$-definable, so is
$D\times M^J\subseteq M^{I\sqcup J}$.
:::

:::{prf:proof}
(1) Let $\varphi$ define $D$. Rename the bound variables of $\varphi$, so that they are
different from the variables $(x_j)_{j\in J}$, and then replace every free occurrence of
$x_i$ by $x_{f(i)}$. The formula $\psi$ obtained holds at $c\in M^J$ if and only if
$\varphi$ holds at $c\circ f$, by {prf:ref}`lem-renaming-bound-variables`(1) and
{prf:ref}`prop-satisfaction-basic`(4), so $\psi$ defines the set in question. (2) is
(1) for the map $f^{-1}\colon J\to I$, since for $b\in M^I$ we have $b\circ f^{-1}\in E$ if and only
if $b=c\circ f$ for some $c\in E$. The last statement is (1) for the inclusion
$I\to I\sqcup J$.
:::

:::{prf:proposition} Points and diagonals
:label: prop-definable-points

Let $M$ be an $L$-structure and $A\subseteq M$.

1. For $a\in A$ the subset $\{a\}$ of $M$ is $A$-definable. Every finite subset of $A$
   and its complement in $M$ are $A$-definable, and every finite subset of $M$ is
   definable.
1. For every set $I$ and all $i,j\in I$, the set $\{b\in M^I:b_i=b_j\}$ is
   $A$-definable; in particular the diagonal $\{(b,b):b\in M\}\subseteq M^2$ is
   $A$-definable.
:::

:::{prf:proof}
(1) The formula $x_1=a$ defines $\{a\}$. A finite subset of $A$ is the union of finitely
many sets of this form, so {prf:ref}`prop-definable-sets-boolean-algebra` applies.
For the last statement take $A=M$. (2) The formula $x_i=x_j$ defines the set.
:::

:::{prf:theorem} Projections
:label: thm-definable-projection

Let $M$ be an $L$-structure, $A\subseteq M$, and let $I$ and $J$ be sets.

1. If $J$ is finite and $D\subseteq M^{I\sqcup J}$ is $A$-definable, then the sets
   $$
   \{b\in M^I:(b,c)\in D\text{ for some }c\in M^J\}\quad\text{and}\quad
   \{b\in M^I:(b,c)\in D\text{ for all }c\in M^J\}
   $$
   are $A$-definable. The first one is the image of $D$ under the projection
   $M^{I\sqcup J}\to M^I$.
1. If $I$ and $J$ are finite, $f\colon I\to J$ is a map, and $E\subseteq M^J$ is
   $A$-definable, then $\{c\circ f:c\in E\}\subseteq M^I$ is $A$-definable.

:::

:::{prf:proof}
(1) Let $\varphi$ define $D$, and let $J=\{j_1,\dots,j_n\}$. The formulas
$\exists x_{j_1}\dots\exists x_{j_n}\,\varphi$ and
$\forall x_{j_1}\dots\forall x_{j_n}\,\varphi$ have free variables among
$(x_i)_{i\in I}$, and they define the two sets by
{prf:ref}`prop-satisfaction-basic`(2) and the definition of satisfaction
({prf:ref}`def-satisfaction`).

(2) The set
$$
D=\{(b,c)\in M^{I\sqcup J}:c\in E\text{ and }b_i=c_{f(i)}\text{ for all }i\in I\}
$$
is the intersection of the preimage of $E$ under the projection to $M^J$ with the
finitely many sets $\{(b,c):b_i=c_{f(i)}\}$, $i\in I$. It is $A$-definable by
{prf:ref}`prop-definable-substitution`(1), {prf:ref}`prop-definable-points`(2),
and {prf:ref}`prop-definable-sets-boolean-algebra`(2). Its image under the projection to $M^I$
is $\{c\circ f:c\in E\}$, so (1) applies.
:::

(sec-definable-sets-automorphisms)=
## Automorphisms and counting

:::{prf:proposition} Automorphisms
:label: prop-definable-automorphisms

Let $M$ be an $L$-structure, $A\subseteq M$, $I$ a set, and $D\subseteq M^I$ an
$A$-definable set. If $\sigma$ is an automorphism of $M$ with $\sigma(a)=a$ for all
$a\in A$, then $\sigma(D)=D$, where $\sigma(b)=(\sigma(b_i))_{i\in I}$ for $b\in M^I$.
:::

:::{prf:proof}
As $\sigma$ fixes the elements of $A$, it is an automorphism of the $L(A)$-structure
$M_A$. Let the $L(A)$-formula $\varphi$ define $D$. By
{prf:ref}`prop-satisfaction-isomorphism`(1), $M_A\models\varphi[b]$ if and only if
$M_A\models\varphi[\sigma(b)]$, that is, $b\in D$ if and only if $\sigma(b)\in D$, for
$b\in M^I$. Since $\sigma$ is bijective on $M^I$, $\sigma(D)=D$.
:::

:::{prf:example}
:label: ex-definable-pure-set

Let $L$ be the empty language, so that $M$ is only a set, and let $A\subseteq M$. The
$A$-definable subsets of $M$ are the finite subsets of $A$ and their complements in $M$.
These sets are $A$-definable by {prf:ref}`prop-definable-points`(1). Conversely,
let $D\subseteq M$ be $A$-definable. By
{prf:ref}`prop-definable-parameters`(5) it is $A_0$-definable for a finite
$A_0\subseteq A$. For $b,c\in M\setminus A_0$ the permutation of $M$ that exchanges $b$
and $c$ is an automorphism that fixes the elements of $A_0$, so $b\in D$ if and only if
$c\in D$, by {prf:ref}`prop-definable-automorphisms`. Hence $D$ contains
$M\setminus A_0$ or is disjoint from it, and so $M\setminus D$ or $D$ is a subset of
$A_0$. In the same way, the ordered set
$\mathbb{Q}$ has no $\emptyset$-definable subsets except $\emptyset$ and $\mathbb{Q}$,
since its translations are automorphisms. A further application is that $\mathbb{R}$ is
not a definable subset of the field $\mathbb{C}$.
:::

:::{prf:proposition} Number of definable sets
:label: prop-number-of-definable-sets

Let $M$ be an $L$-structure, $A\subseteq M$, and $n\in\mathbb{N}$.

1. At most $\max(\aleph_0,|L|,|A|)$ subsets of $M^n$ are $A$-definable.
1. If $M$ is infinite and $|L|\leq|M|$, then some subset of $M$ is not definable.
:::

:::{prf:proof}
(1) Let $X=\{x_1,\dots,x_n\}$ and let $V$ be a countably infinite set of variables. By
{prf:ref}`lem-renaming-bound-variables`(1), renaming bound variables does not change the
set that a formula defines. So by {prf:ref}`thm-number-of-formulas`(2) every $A$-definable
subset of $M^n$ is defined by one of at most $\max(n,|L(A)|,\aleph_0)$ $L(A)$-formulas. As
$|L(A)|=|L|+|A|$ by {prf:ref}`prop-language-expansion-basic`(3),
{prf:ref}`thm-cardinal-absorption` gives the bound.

(2) By (1) with $A=M$, at most $|M|$ subsets of $M$ are definable, and $M$ has
$2^{|M|}>|M|$ subsets, by Cantor's theorem ({prf:ref}`thm-cantor-cardinality`).
:::

(sec-definable-functions)=
## Definable functions, terms, and polynomials

:::{prf:definition} Definable function
:label: def-definable-function

Let $M$ be an $L$-structure, $A\subseteq M$, and $I$ a set, and let $I_*=I\cup\{*\}$ for an
element $*\notin I$. A function $f\colon M^I\to M$ is *$A$-definable* if its graph
$\{(b,y)\in M^{I_*}:y=f(b)\}$ is an $A$-definable subset of $M^{I_*}$, where $b\in M^I$ and
$y$ is the coordinate with index $*$. For a set $J$, a map $F\colon M^I\to M^J$ is
*$A$-definable* if all its coordinate functions $F_j\colon M^I\to M$, $j\in J$, are
$A$-definable. As for sets, *definable* means $M$-definable.
:::

:::{prf:proposition} Graph of a definable map
:label: prop-definable-map-graph

Let $M$ be an $L$-structure, $A\subseteq M$, $I$ a set, and $J$ a finite set. A map
$F\colon M^I\to M^J$ is $A$-definable if and only if its graph
$\{(b,c):c=F(b)\}\subseteq M^{I\sqcup J}$ is $A$-definable.
:::

:::{prf:proof}
Let $\Gamma$ be the graph of $F$. If $F$ is $A$-definable, then $\Gamma$ is the
intersection of the finitely many sets $\{(b,c):c_j=F_j(b)\}$, $j\in J$, each of which is
the preimage of the graph of $F_j$ under a change of variables. So $\Gamma$ is
$A$-definable by {prf:ref}`prop-definable-substitution`(1)
and {prf:ref}`prop-definable-sets-boolean-algebra`(2). Conversely, let $\Gamma$ be
$A$-definable and $j\in J$. The graph of $F_j$ is the set of the $(b,y)$ for which there is
$c\in M^J$ with $(b,c)\in\Gamma$ and $c_j=y$. The set of the $(b,y,c)$ with these two
properties is $A$-definable by the same propositions and
{prf:ref}`prop-definable-points`(2), so the graph of $F_j$ is $A$-definable by
{prf:ref}`thm-definable-projection`(1).
:::

:::{prf:proposition} Definable functions
:label: prop-definable-functions

Let $M$ be an $L$-structure, $A\subseteq M$, and let $I$ and $J$ be sets.

1. If $A\subseteq B\subseteq M$, every $A$-definable function $M^I\to M$ is
   $B$-definable. A function $M^I\to M$ is $A$-definable in $M$ if and only if it is
   $\emptyset$-definable in the $L(A)$-structure $M_A$.
1. For $i\in I$ the function $b\mapsto b_i$ from $M^I$ to $M$ is $\emptyset$-definable,
   and for $a\in A$ the constant function $M^I\to M$ with value $a$ is $A$-definable.
1. For a function symbol $f$ of $L$ of arity $n$, $f^M\colon M^n\to M$ is
   $\emptyset$-definable. For an $L$-term $t$ with variables among $(x_i)_{i\in I}$, the
   function $t^M\colon M^I\to M$ is $\emptyset$-definable.
1. If $J$ is finite, $F\colon M^I\to M^J$ is $A$-definable, and $D\subseteq M^J$ is
   $A$-definable, then $F^{-1}(D)\subseteq M^I$ is $A$-definable.
1. If $J$ is finite, and $F\colon M^I\to M^J$ and $g\colon M^J\to M$ are $A$-definable,
   then $g\circ F$ is $A$-definable.
1. If $D\subseteq M^I$, $f\colon M^I\to M$, and $g\colon M^I\to M$ are $A$-definable, then
   so is the function that is equal to $f$ on $D$ and to $g$ on $M^I\setminus D$.
1. If $f,g\colon M^I\to M$ are $A$-definable and $a\in A$, then
   $\{b\in M^I:f(b)=g(b)\}$ and $\{b\in M^I:f(b)=a\}$ are $A$-definable.
:::

:::{prf:proof}
Let $I_*=I\cup\{*\}$, as in {prf:ref}`def-definable-function`.

(1) Apply {prf:ref}`prop-definable-parameters`(4) and (3) to the graphs.

(2) The graphs are defined by the formulas $x_*=x_i$ and $x_*=a$.

(3) The function $f^M$ is $t^M$ for the term $t=f(x_1,\dots,x_n)$, and the graph of $t^M$
is defined by the formula $x_*=t$.

(4) The set
$$
\{(b,c)\in M^{I\sqcup J}:c\in D\text{ and }c_j=F_j(b)\text{ for all }j\in J\}
$$
is an intersection of finitely many sets, the preimage of $D$ and, for each $j\in J$, the
preimage of the graph of $F_j$ under the map $(b,c)\mapsto(b,c_j)$ from $M^{I\sqcup J}$ to
$M^{I_*}$. All these maps are changes of variables, so the set is $A$-definable by
{prf:ref}`prop-definable-substitution`(1)
and {prf:ref}`prop-definable-sets-boolean-algebra`(2). Its image under the projection to $M^I$
is $F^{-1}(D)$, and {prf:ref}`thm-definable-projection`(1) applies.

(5) Let $J_*=J\cup\{*\}$ and let $G\colon M^{I_*}\to M^{J_*}$ be the map
$G(b,y)=(F(b),y)$. Its coordinate functions are $(b,y)\mapsto F_j(b)$ for $j\in J$, whose
graphs are the preimages of the graphs of the $F_j$ under a change of variables, and
$(b,y)\mapsto y$. So $G$ is $A$-definable, by
{prf:ref}`prop-definable-substitution`(1) and by (2) above. The graph of $g\circ F$ is
$G^{-1}(\Gamma)$, where $\Gamma\subseteq M^{J_*}$ is the graph of $g$, and (4) applies,
since $J_*$ is finite.

(6) Let $\Gamma_f$ and $\Gamma_g$ be the graphs of $f$ and $g$, and let
$D_*=\{(b,y)\in M^{I_*}:b\in D\}$, which is $A$-definable by
{prf:ref}`prop-definable-substitution`(1). The graph of the function in question is
$(\Gamma_f\cap D_*)\cup(\Gamma_g\setminus D_*)$, which is $A$-definable by
{prf:ref}`prop-definable-sets-boolean-algebra`(1).

(7) The set $\{b:f(b)=g(b)\}$ is the image of $\Gamma_f\cap\Gamma_g$ under the projection
to $M^I$, so it is $A$-definable by {prf:ref}`thm-definable-projection`(1). The second
set is the case where $g$ is the constant function with value $a$, by (2).
:::

:::{prf:corollary} Images
:label: cor-definable-images

Let $M$ be an $L$-structure, $A\subseteq M$, let $I$ and $J$ be finite sets, and
$F\colon M^I\to M^J$ an $A$-definable map.

1. If $D\subseteq M^I$ is $A$-definable, then $F(D)\subseteq M^J$ is $A$-definable.
1. If $F$ is bijective, then $F^{-1}\colon M^J\to M^I$ is $A$-definable.

:::

:::{prf:proof}
By {prf:ref}`prop-definable-map-graph` the graph $\Gamma\subseteq M^{I\sqcup J}$ of $F$ is
$A$-definable. (1) The set $F(D)$ is the image of $\Gamma\cap(D\times M^J)$ under the
projection to $M^J$, so it is $A$-definable by
{prf:ref}`prop-definable-substitution`
and {prf:ref}`prop-definable-sets-boolean-algebra` and
{prf:ref}`thm-definable-projection`(1). (2) The graph of $F^{-1}$ is the image of
$\Gamma$ under the exchange of $M^I$ and $M^J$, which is a change of variables, so it is
$A$-definable by {prf:ref}`prop-definable-substitution`, and $F^{-1}$ is
$A$-definable by {prf:ref}`prop-definable-map-graph`.
:::

:::{prf:definition} Function given by a term
:label: def-term-definable-function

Let $M$ be an $L$-structure, $A\subseteq M$, and $I$ a set. A function
$f\colon M^I\to M$ is *$A$-term-definable* if there is an $L(A)$-term $t$, with
variables among $(x_i)_{i\in I}$, such that $f(b)$ is the value of $t$ in $M_A$ when each
$x_i$ has the value $b_i$, for all $b\in M^I$; that is, $f=t^{M_A}$.
:::

:::{prf:proposition} Functions given by terms
:label: prop-term-definable-functions

Let $M$ be an $L$-structure, $A\subseteq M$, and let $I$ and $J$ be sets.

1. Every $A$-term-definable function $M^I\to M$ is $A$-definable.
1. If $A\subseteq B\subseteq M$, every $A$-term-definable function is
   $B$-term-definable. If $L\subseteq L'$ and $M'$ is an expansion of $M$ to an
   $L'$-structure, every function that is $A$-term-definable in $M$ is $A$-term-definable
   in $M'$. A function is $A$-term-definable in $M$ if and only if it is
   $\emptyset$-term-definable in $M_A$.
1. For every constant $c$ of $L(A)$, the constant function $M^I\to M$ with value
   $c^{M_A}$ is $A$-term-definable.
1. If $f\colon M^J\to M$ and $g_j\colon M^I\to M$, $j\in J$, are $A$-term-definable,
   so is the function $b\mapsto f\bigl((g_j(b))_{j\in J}\bigr)$ from $M^I$ to $M$.
1. Let $L'$ be a first-order language and let $M'$ be an $L'$-structure with the same
   underlying set as $M$. If the interpretation in $M_A$ of every function symbol of $L(A)$
   is $A$-term-definable in $M'$, then every function $M^I\to M$ that is $A$-term-definable
   in $M$ is $A$-term-definable in $M'$.
:::

:::{prf:proof}
(1) If $f=t^{M_A}$, the graph of $f$ is defined by the $L(A)$-formula $x_*=t$.

(2) An $L(A)$-term is an $L(B)$-term and an $L'(A)$-term, and it has the same value in
$M_A$, in $M_B$, and in $M'_A$, by {prf:ref}`prop-satisfaction-expansion`(1). The
last statement holds because $L(A)(\emptyset)=L(A)$.

(3) The term $c$ gives the function.

For (4) and (5) we use the substitution of terms. Let $s$ be a term with variables among
$(x_j)_{j\in J}$ and let $t_j$, $j\in J$, be terms with variables among
$(x_i)_{i\in I}$. Let $s(t)$ be the term obtained by replacing each $x_j$ in $s$ by
$t_j$. By induction on $s$, the value of $s(t)$ at $b\in M^I$ is the value of $s$ at the
family of the values of the $t_j$ at $b$. For $s=x_j$ this holds by definition, and for
$s=h(s_1,\dots,s_m)$ both values are the value of the function $h$ at the values of the
$s_k(t)$ at $b$.

(4) If $s$ gives $f$ and $t_j$ gives $g_j$, then $s(t)$ gives the composite.

(5) For every function symbol $h$ of $L(A)$ of arity $m$, let $t_h$ be an $L'(A)$-term with
variables among $x_1,\dots,x_m$ that gives $h^{M_A}$. For an $L(A)$-term $t$ define an
$L'(A)$-term $t'$ by recursion: $x_i'=x_i$, and for $t=h(t_1,\dots,t_m)$ the term $t'$ is
obtained from $t_h$ by replacing $x_k$ by $t_k'$. By the substitution property and
induction on $t$, the values of $t$ in $M_A$ and of $t'$ in $M'_A$ are the same.
:::

:::{prf:proposition} Zero sets of polynomials
:label: prop-polynomial-zero-sets-definable

Let $K$ be a field, regarded as a structure in the language of rings, let $I$ be a set, and
$S$ a finite set of polynomials over $K$ in the variables $(X_i)_{i\in I}$, and let
$A\subseteq K$ be the set of the nonzero coefficients of the members of $S$. The set
$\{b\in K^I:p(b)=0\text{ for all }p\in S\}$ is $A$-definable.
:::

:::{prf:proof}
A member $p$ of $S$ is a finite sum of products of a nonzero coefficient $a\in A$ and
finitely many variables. The corresponding sum of products of the constant $a$ and the
variables $x_i$ is a term $t_p$ of the language of rings with constants for the elements of
$A$, where the empty sum is the constant $0$ and the empty product is the constant $1$. Its
value at $b\in K^I$ is $p(b)$. So the formula $t_p=0$ defines $\{b:p(b)=0\}$, and the
intersection of these sets over the finitely many $p\in S$ is $A$-definable by
{prf:ref}`prop-definable-sets-boolean-algebra`(2).
:::

% history

Relations that are defined in a structure by first-order means were first studied by Schröder in
1895, without a formal language (p. 82 of {cite}`Hodges1993`). The third volume of Schröder's
lectures on the algebra of logic treats the calculus of relatives. It forms binary relations
from given ones by intersection, union, complement, composition, the dual of composition, and
conversion (§3, pp. 29–30 of {cite}`Schroeder1895`).

A mathematical definition of definability was given by Tarski in 1931, for sets of real numbers
{cite:p}`Tarski1931`. The paper first analyses the notion for a formal language in which there
are variables of several orders. It then replaces the formulas by the sets of sequences that
satisfy them, and obtains the definable sets from certain initial sets by five operations.
Kuratowski and Tarski used the same translation in a joint paper of that year
{cite:p}`KuratowskiTarski1931`. They proved that the logical operations, applied to conditions
on real numbers that define projective sets, give conditions of the same kind, because negation
corresponds to the complement and the existential quantifier to the projection. For definable
sets in an arbitrary structure this is the content of
{prf:ref}`prop-definable-sets-boolean-algebra` and {prf:ref}`thm-definable-projection`.

The use of symmetries to prove that something cannot be defined is older than these definitions.
In 1901 Padoa gave a method to show that a basic notion of a theory is not definable from the
others (p. 84 of {cite}`Hodges1993`); for one structure it is enough to find a permutation that
preserves the other notions and not the given one, as in
{prf:ref}`prop-definable-automorphisms`.

The definitions and most of the results follow Marker (Sections 1.3 and 1.4 of
{cite}`Marker2002`), where the sets are subsets of $M^n$. The statement on projections is there
part of a characterisation of the definable sets as the smallest family that is closed under
such operations (Proposition 1.3.4 of {cite}`Marker2002`). {prf:ref}`cor-definable-images`
generalises an exercise about functions $M^n\to M$ that are definable with parameters from $M$
(Exercise 1.4.9 of {cite}`Marker2002`). The same notion of an $A$-definable set is used by
Hodges {cite:p}`Hodges1993` and by Tent and Ziegler (p. 9 of {cite}`TentZiegler2012`). In
Hodges's book the invariance under automorphisms and the sets definable in the empty language
are at the start of the second chapter (Lemma 2.1.1 and Theorem 2.1.2 of {cite}`Hodges1993`).

% formalisation-note

The statements on this page are formalised in Mathlib, in the files
`Mathlib/ModelTheory/Definability.lean` (by Aaron Anderson) and
`Mathlib/ModelTheory/Algebra/Ring/Definability.lean` (by Chris Hughes). Not in
Mathlib are {prf:ref}`prop-definable-automorphisms`,
{prf:ref}`prop-number-of-definable-sets`, and {prf:ref}`prop-definable-map-graph`,
{prf:ref}`cor-definable-images`, and the examples.
