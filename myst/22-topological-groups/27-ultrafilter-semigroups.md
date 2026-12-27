(sec-ultrafilter-semigroups)=
# Semigroups of ultrafilters

The ultrafilters on a semigroup form a semigroup themselves: a set belongs to the product of
two ultrafilters $p$ and $q$ if, for $p$-almost all elements $x$ and then for $q$-almost all
elements $y$, it contains $xy$. For example, the product of the principal ultrafilters at $x$ and at
$y$ is the principal ultrafilter at $xy$, so the new semigroup contains the given one. In the
topology of the space of ultrafilters ({prf:ref}`def-ultrafilter-space`) it is compact, and
multiplication by a fixed ultrafilter on the right is continuous. Such a semigroup contains an
idempotent, that is, an element $e$ with $ee=e$. Idempotent ultrafilters are not visible in the
given semigroup, and they are the main tool in the proof of [Hindman's theorem](#sec-hindman-theorem).

This page contains the following statements.

* {prf:ref}`thm-compact-semigroup-idempotent`: a compact Hausdorff semigroup in which the
  product is continuous in the left factor contains an idempotent.
* {prf:ref}`cor-compact-subsemigroup-idempotent`: the same for compact subsemigroups.
* {prf:ref}`def-ultrafilter-product`: the product of two ultrafilters.
* {prf:ref}`prop-ultrafilter-semigroup`: the product is associative and continuous in
  the left factor.
* {prf:ref}`prop-ultrafilter-product-unique`: the product is determined by its
  continuity and by the products of principal ultrafilters.
* {prf:ref}`cor-idempotent-ultrafilter`: every nonempty semigroup has an idempotent
  ultrafilter.
* {prf:ref}`ex-positive-integer-ultrafilters`: for the sum of positive integers, an
  idempotent ultrafilter contains the multiples of every integer, and the sum of ultrafilters
  is not commutative.

A *semigroup* is a set with an associative operation. Another convention for the product of
ultrafilters exchanges the roles of the two factors, and then multiplication by a fixed ultrafilter on the
left is continuous. {prf:ref}`thm-compact-semigroup-idempotent` and its corollary are also called the
Ellis–Numakura lemma. Compact semigroups in which the product is continuous in the left factor
are also used in [topological dynamics](#sec-semigroup).

:::{prf:theorem} Idempotents in compact semigroups
:label: thm-compact-semigroup-idempotent

Let $S$ be a nonempty semigroup with a compact Hausdorff topology in which the map
$p\mapsto pq$ is continuous for every $q\in S$. Then $S$ contains an idempotent.
:::

:::{prf:proof}
Let $\mathcal{A}$ be the set of the nonempty closed sets $A\subseteq S$ such that $yz\in A$ for all
$y,z\in A$. It contains $S$. The intersection of a nonempty chain of elements of $\mathcal{A}$ is
closed under products, it is a closed set, and it is nonempty because $S$ is compact
({prf:ref}`thm-compact-criteria`). By Zorn's lemma ({prf:ref}`thm-zorn-lemma`), applied to
$\mathcal{A}$ with the reverse inclusion, there is a set $A\in\mathcal{A}$ that contains no other
element of $\mathcal{A}$.

Let $x\in A$. The set $Ax=\{yx:y\in A\}$ is the image of the compact set $A$ under a continuous map,
so it is compact ({prf:ref}`prop-compact-sets`) and therefore closed
({prf:ref}`thm-compact-sets-hausdorff`). It is nonempty and contained in $A$, and
$(yx)(zx)=(yxz)x\in Ax$ for all $y,z\in A$. Hence $Ax\in\mathcal{A}$ and $Ax=A$. So the set
$B=\{y\in A:yx=x\}$ is nonempty. It is closed, because it is the intersection of $A$ with the inverse
image of the closed set $\{x\}$ under a continuous map ({prf:ref}`thm-continuity-criteria`), and
$(yz)x=y(zx)=yx=x$ for all $y,z\in B$. Hence $B\in\mathcal{A}$ and $B=A$. So $x\in B$, that is,
$xx=x$.
:::

:::{prf:corollary} Idempotents in compact subsemigroups
:label: cor-compact-subsemigroup-idempotent

Let $S$ be a semigroup with a Hausdorff topology in which the map $p\mapsto pq$ is continuous for
every $q\in S$. Let $T\subseteq S$ be a nonempty compact set such that $pq\in T$ for all $p,q\in T$.
Then $T$ contains an idempotent.
:::

:::{prf:proof}
The set $T$ is a semigroup. As a subspace of $S$ it is a compact Hausdorff space
({prf:ref}`prop-compact-sets` and {prf:ref}`prop-hausdorff-permanence`), and the map
$p\mapsto pq$ from $T$ to $T$ is continuous for every $q\in T$ ({prf:ref}`prop-subspace-maps`).
So {prf:ref}`thm-compact-semigroup-idempotent` applies to $T$.
:::

:::{prf:definition} Product of ultrafilters
:label: def-ultrafilter-product

Let $S$ be a semigroup. For $x\in S$ and $A\subseteq S$ let

$$
x^{-1}A=\{y\in S:xy\in A\};
$$

the element $x$ need not have an inverse. The *product* of two ultrafilters $p$ and $q$ on $S$
is

$$
p\cdot q=\bigl\{A\subseteq S:\{x\in S:x^{-1}A\in q\}\in p\bigr\}.
$$

If the operation of $S$ is written as an addition, we write
$-x+A$ for $x^{-1}A$ and $p+q$ for the product, which is then called the *sum* of $p$ and $q$.
:::

:::{prf:proposition} The semigroup of ultrafilters
:label: prop-ultrafilter-semigroup

Let $S$ be a semigroup.

1. Let $p$ and $q$ be ultrafilters on $S$. Then $p\cdot q$ is an ultrafilter on $S$. A property of
   the elements of $S$ holds for $p\cdot q$-almost all elements if and only if, for $p$-almost all $x$, it
   holds for $xy$ for $q$-almost all $y$.
1. The product of ultrafilters is associative. So $\operatorname{Ult}(S)$ is a semigroup.
1. For every ultrafilter $q$ on $S$ the map $p\mapsto p\cdot q$ from $\operatorname{Ult}(S)$ to itself is
   continuous. So $\operatorname{Ult}(S)$ is a compact right
   topological semigroup, and its topology is Hausdorff.
1. Let $x\in S$ and let $q$ be an ultrafilter on $S$. The product $\pi_S(x)\cdot q$ of the principal
   ultrafilter at $x$ with $q$ is the image of $q$ under the map $y\mapsto xy$. In particular
   $\pi_S(x)\cdot\pi_S(y)=\pi_S(xy)$ for all $x,y\in S$, and the map $q\mapsto\pi_S(x)\cdot q$ from
   $\operatorname{Ult}(S)$ to itself is continuous for every $x\in S$.
:::

:::{prf:proof}
(1) For $A\subseteq S$ let $A_q=\{x\in S:x^{-1}A\in q\}$, so that $A\in p\cdot q$ means $A_q\in p$. For all
$x\in S$ and $A,B\subseteq S$ we have $x^{-1}S=S$, $x^{-1}(A\cap B)=x^{-1}A\cap x^{-1}B$, and
$x^{-1}(S\setminus A)=S\setminus x^{-1}A$. Since $q$ is an ultrafilter, it follows that $S_q=S$,
$(A\cap B)_q=A_q\cap B_q$, and $(S\setminus A)_q=S\setminus A_q$
({prf:ref}`prop-ultrafilter-properties`). Since $p$ is an ultrafilter, $S\in p\cdot q$; the set
$A\cap B$ belongs to $p\cdot q$ if and only if both $A$ and $B$ do; and exactly one of $A$ and
$S\setminus A$ belongs to $p\cdot q$. So $p\cdot q$ is an ultrafilter; if $A\in p\cdot q$ and
$A\subseteq B$, then $B\in p\cdot q$, because $A=A\cap B$. For the last assertion let $A$ be the set of the
elements that have the property.

(2) Let $p$, $q$, and $r$ be ultrafilters on $S$ and $A\subseteq S$. By (1), used twice, $A$ belongs to
$(p\cdot q)\cdot r$ if and only if for $p$-almost all $x$, for $q$-almost all $y$, and for $r$-almost
all $z$ we have $(xy)z\in A$, and $A$ belongs to $p\cdot(q\cdot r)$ if and only if the same holds with
$x(yz)\in A$.

(3) Let $A\subseteq S$. With the notation of (1), the inverse image of $\widehat{A}$ under $p\mapsto p\cdot q$ is
$\widehat{A_q}$, which is open. The sets $\widehat{A}$ form a base of the topology of
$\operatorname{Ult}(S)$, so the map is continuous ({prf:ref}`thm-continuity-criteria`). The space
$\operatorname{Ult}(S)$ is a compact Hausdorff space by {prf:ref}`thm-ultrafilter-space-compact`.

(4) A set $A\subseteq S$ belongs to $\pi_S(x)\cdot q$ if and only if $x\in A_q$, that is, if and only if
$x^{-1}A\in q$, and $x^{-1}A$ is the inverse image of $A$ under the map $y\mapsto xy$. So
$\pi_S(x)\cdot q$ is the image of $q$ under this map. The image of the principal ultrafilter at $y$ is the
principal ultrafilter at $xy$ ({prf:ref}`prop-ultrafilter-images`). The inverse image of
$\widehat{A}$ under $q\mapsto\pi_S(x)\cdot q$ is the open set $\widehat{x^{-1}A}$.
:::

:::{prf:proposition} Uniqueness of the product
:label: prop-ultrafilter-product-unique

Let $S$ be a semigroup, and let $*$ be a binary operation on $\operatorname{Ult}(S)$ such that
$\pi_S(x)*\pi_S(y)=\pi_S(xy)$ for all $x,y\in S$, the map $p\mapsto p*q$ is continuous for every
$q\in\operatorname{Ult}(S)$, and the map $q\mapsto\pi_S(x)*q$ is continuous for every $x\in S$. Then
$p*q=p\cdot q$ for all $p,q\in\operatorname{Ult}(S)$.
:::

:::{prf:proof}
The set $\pi_S(S)$ is dense in $\operatorname{Ult}(S)$ ({prf:ref}`prop-ultrafilter-space`), which is a
Hausdorff space. So two continuous maps from $\operatorname{Ult}(S)$ to itself are equal if they agree on
$\pi_S(S)$ ({prf:ref}`prop-closed-conditions-dense`). By
{prf:ref}`prop-ultrafilter-semigroup` this applies, for every $x\in S$, to the maps
$q\mapsto\pi_S(x)*q$ and $q\mapsto\pi_S(x)\cdot q$. Then it applies, for every
$q\in\operatorname{Ult}(S)$, to the maps $p\mapsto p*q$ and $p\mapsto p\cdot q$.
:::

:::{prf:corollary} Idempotent ultrafilters
:label: cor-idempotent-ultrafilter

Let $S$ be a semigroup. An ultrafilter $p$ on $S$ is *idempotent* if $p\cdot p=p$.

1. Let $T\subseteq\operatorname{Ult}(S)$ be a nonempty closed set such that $p\cdot q\in T$ for all
   $p,q\in T$. Then $T$ contains an idempotent ultrafilter. In particular there is an idempotent
   ultrafilter on $S$ if $S$ is nonempty.
1. An ultrafilter $p$ on $S$ is idempotent if and only if $\{x\in S:x^{-1}A\in p\}\in p$ for every
   $A\in p$.
:::

:::{prf:proof}
(1) A closed subset of the compact space $\operatorname{Ult}(S)$ is compact
({prf:ref}`prop-compact-sets`), so {prf:ref}`cor-compact-subsemigroup-idempotent` applies to $T$ by
{prf:ref}`prop-ultrafilter-semigroup`. If $S$ is nonempty, we may take
$T=\operatorname{Ult}(S)$, which contains the principal ultrafilters.

(2) The condition says that $p\subseteq p\cdot p$. Since $p$ is a maximal proper filter
({prf:ref}`prop-ultrafilter-properties`) and $p\cdot p$ is a proper filter, this is equivalent to
$p=p\cdot p$.
:::

:::{prf:example} Ultrafilters on the positive integers
:label: ex-positive-integer-ultrafilters

Let $S$ be the semigroup of the positive integers with addition.

1. Let $p$ be an idempotent ultrafilter on $S$. The sum of the principal ultrafilter at $n$ with
   itself is the principal ultrafilter at $2n$, so $p$ is nonprincipal. For every $k\geq1$ the set of the
   multiples of $k$ belongs to $p$. Indeed $S$ is the union of the $k$ residue classes modulo $k$, so one
   of them, say the class $R$ of $r$, belongs to $p$. If $x\in R$, then $x+y$ belongs to the class $R'$ of
   $2r$ for every $y\in R$. So $R\subseteq-x+R'$ for every $x\in R$, hence $R'\in p+p=p$. Different
   classes are disjoint, so $R'=R$, that is, $k$ divides $2r-r=r$.
1. The sum of ultrafilters on $S$ is not commutative. Let $X=\{2^a:a\text{ even}\}$ and
   $Y=\{2^b:b\text{ odd}\}$, and let $p$ and $q$ be nonprincipal ultrafilters on $S$ with $X\in p$ and
   $Y\in q$. They exist by the ultrafilter lemma ({prf:ref}`lem-ultrafilter-lemma`), because the sets
   $X\setminus F$ with $F$ finite have the finite intersection property, and so have the sets
   $Y\setminus F$. Let $A$ be the set of the numbers $2^a+2^b$ with $a$ even, $b$ odd, and $a<b$, and let
   $B$ be the set of those with $a$ even, $b$ odd, and $b<a$. By the uniqueness of binary expansions
   $A\cap B=\emptyset$. For every $x\in X$ the set $-x+A$ contains all but finitely many elements of
   $Y$, so it belongs to $q$, and hence $A\in p+q$. In the same way $B\in q+p$. So $p+q\neq q+p$.
:::

% history

Idempotents in compact semigroups were first found for semigroups whose product is continuous as a map of two
variables, by Numakura in 1952 (Lemma 4, p. 103 of {cite}`Numakura1952`) and by Wallace. The first proof that uses continuity in
one factor only seems to be that of Ellis, in a paper of 1958 on distal transformation groups
(Lemma 1 of {cite}`Ellis1958`). This is the account that Hindman and Strauss give in the notes to the second
chapter of their book (Section 2.6 of {cite}`HindmanStrauss2012`).

The space of ultrafilters on a set $S$ is the Stone–Čech compactification of the discrete space $S$, and is
often written $\beta S$. Hindman and Strauss report that Day was the first to extend the operation of a
semigroup $S$ to $\beta S$, implicitly, with methods of Arens, and that Civin and Yood seem to have been the first
to state it. They regarded $\beta S$ as a subspace of the dual of a space of functions. For groups, the extension
to $\beta S$ as a space of ultrafilters is in the lectures of Ellis on topological dynamics of 1969
(Chapter 8 of {cite}`Ellis1969`, Section 4.6 of {cite}`HindmanStrauss2012`).

The text follows the book of Hindman and Strauss (Chapters 2 and 4 of {cite}`HindmanStrauss2012`).

% formalisation-note

The theorem on idempotents and its version for compact subsemigroups are formalised in Mathlib, in the
file `Mathlib/Topology/Algebra/Semigroup.lean`, and the product of ultrafilters in the file
`Mathlib/Combinatorics/Hindman.lean`, both by David Wärn. Both files have versions for
additive semigroups. {prf:ref}`prop-ultrafilter-product-unique` and
{prf:ref}`ex-positive-integer-ultrafilters` are not in Mathlib.
