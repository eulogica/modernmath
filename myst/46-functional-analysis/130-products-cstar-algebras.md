(sec-products-cstar-algebras)=
# Products and direct sums of C*-algebras

The bounded families in a family of C*-algebras form a C*-algebra, the product of the family, and the families that tend to zero form an
ideal of the product, the direct sum. This page treats these two algebras: the homomorphisms into the product, the spectrum and the
functional calculus in the product, and the quotient of the product by the direct sum. The basic facts are proved for all normed algebras.

This page contains the following statements.

* {prf:ref}`def-product-normed-algebras`: products and direct sums.
* {prf:ref}`prop-product-normed-algebras`: products are normed algebras.
* {prf:ref}`prop-product-cstar-algebras`: products of C*-algebras.
* {prf:ref}`ex-bounded-families-algebra`: families in one algebra.
* {prf:ref}`prop-product-cstar-universal`: the universal property of the product.
* {prf:ref}`thm-product-spectrum`: invertible elements and the spectrum.
* {prf:ref}`ex-product-spectrum`: two examples on the spectrum.
* {prf:ref}`prop-product-functional-calculus`: positive elements and the functional calculus.
* {prf:ref}`thm-product-modulo-sum`: the quotient of the product by the direct sum.

Throughout, the scalar field $\mathbb{F}$ of normed algebras is $\mathbb{R}$ or $\mathbb{C}$, C*-algebras are complex, and algebras need
not have a unit. On this page $\prod_{i\in I}A_i$ always denotes the algebra of bounded families of the following definition.

:::{prf:definition} Products and direct sums
:label: def-product-normed-algebras

Let $(A_i)_{i\in I}$ be a family of normed algebras over $\mathbb{F}$. The *product* $\prod_{i\in I}A_i$ is the $\ell^\infty$-sum of
the normed spaces $A_i$, that is, the space of all families $a=(a_i)$ with $a_i\in A_i$ and

$$
\|a\|=\sup_{i\in I}\|a_i\|<\infty,
$$

with the multiplication $ab=(a_ib_i)_{i\in I}$. The *direct sum* $\bigoplus_{i\in I}A_i$ is the $c_0$-sum of the normed spaces $A_i$,
that is, the set of all $a\in\prod_{i\in I}A_i$ such that $\{i\in I:\|a_i\|\geq\varepsilon\}$ is finite for every $\varepsilon>0$. If the
$A_i$ are C*-algebras, the product has the involution $a^*=(a_i^*)_{i\in I}$. The projections $\pi_i$ and the embeddings $\iota_i$ are
those of {prf:ref}`prop-lp-sum-norm`.
:::

If $I$ is finite, the product and the direct sum are equal, and they consist of all families. For infinite $I$ the product is in general
smaller than the product of the algebras $A_i$ without norms.

:::{prf:proposition} Products of normed algebras
:label: prop-product-normed-algebras

Let $(A_i)_{i\in I}$ be a family of normed algebras over $\mathbb{F}$, and let $A=\prod_{i\in I}A_i$.

1. $A$ is a normed algebra. It is a Banach algebra if and only if every $A_i$ is a Banach algebra, and it is commutative if and only if
   every $A_i$ is commutative.
1. $\bigoplus_{i\in I}A_i$ is a closed ideal of $A$. It is the closure of the set of the families with finite support.
1. If every $A_i$ has a unit $1_i$ and $\sup_i\|1_i\|<\infty$, then $(1_i)_{i\in I}$ is the unit of $A$.
1. If $A_i\neq0$ for infinitely many $i$, then $\bigoplus_{i\in I}A_i$ has no unit.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-lp-sum-holder` for the multiplications of the $A_i$ and $p=q=r=\infty$, products of elements of $A$ belong to $A$,
and $\|ab\|\leq\|a\|\,\|b\|$. The algebraic rules hold in every coordinate. The claim on completeness is
{prf:ref}`thm-lp-sum-complete`. If $A$ is commutative, then so is every $A_i$, because $\iota_i(u)\iota_i(v)=\iota_i(uv)$ for
$u,v\in A_i$.

(2) If $a$ or $b$ belongs to the direct sum, then so does $ab$, because $\|a_ib_i\|\leq\|a\|\,\|b_i\|$ and $\|a_ib_i\|\leq\|a_i\|\,\|b\|$.
The other claims are {prf:ref}`thm-lp-sum-complete` and {prf:ref}`prop-lp-sum-finite-support`(3). (3) is clear.

(4) Let $e$ be a unit of the direct sum. Then $e_iu=u=ue_i$ for all $u\in A_i$. So $e_i$ is a unit of $A_i$, and if $A_i\neq0$, then
$0<\|e_i\|\leq\|e_i\|^2$ and $\|e_i\|\geq1$. This is possible for only finitely many $i$.
:::

:::{prf:proposition} Products of C*-algebras
:label: prop-product-cstar-algebras

Let $(A_i)_{i\in I}$ be a family of C*-algebras. Then $\prod_{i\in I}A_i$ and $\bigoplus_{i\in I}A_i$ are C*-algebras. The maps $\pi_i$
and $\iota_i$ are $*$-homomorphisms. If every $A_i$ has a unit, so does $\prod_{i\in I}A_i$.
:::

:::{prf:proof}
Let $a\in\prod_{i\in I}A_i$. Since the involutions of the $A_i$ are isometric, $a^*$ belongs to the product, and
$\|a^*a\|=\sup_i\|a_i^*a_i\|=\sup_i\|a_i\|^2=\|a\|^2$. So the product is a C*-algebra by {prf:ref}`prop-product-normed-algebras`.
The direct sum is a closed subalgebra of it that is closed under the involution, hence a C*-algebra ({prf:ref}`ex-cstar-algebras`(2)).
The units of C*-algebras have norm at most $1$, so the last claim follows from {prf:ref}`prop-product-normed-algebras`(3). The rest
is clear.
:::

:::{prf:example} Families in one algebra
:label: ex-bounded-families-algebra

Let $E$ be a normed space and $I$ a set with the discrete topology. Every map from $I$ to $E$ is continuous. So $\ell^\infty(I,E)$ is the
space of the bounded continuous functions from $I$ to $E$ with the supremum norm, and $c_0(I,E)$ is the subspace of the functions that
vanish at infinity. If $A$ is a normed algebra, a Banach algebra, or a C*-algebra, then so is $\ell^\infty(I,A)$ with the pointwise
operations. In particular $\ell^\infty(I)$ is a commutative C*-algebra with unit for complex scalars, and $c_0(I)$ is a closed ideal of
it.
:::

:::{prf:proposition} Universal property
:label: prop-product-cstar-universal

Let $(A_i)_{i\in I}$ be a family of C*-algebras, let $B$ be a C*-algebra, and let $\varphi_i\colon B\to A_i$ be a $*$-homomorphism for
every $i\in I$. There is a unique $*$-homomorphism $\varphi\colon B\to\prod_{i\in I}A_i$ with $\pi_i\varphi=\varphi_i$ for all $i\in I$.
If for every $b\in B$ with $b\neq0$ there is $i\in I$ with $\varphi_i(b)\neq0$, then $\varphi$ is isometric, that is,
$\|b\|=\sup_i\|\varphi_i(b)\|$ for all $b\in B$.
:::

:::{prf:proof}
Let $\varphi(b)=(\varphi_i(b))_{i\in I}$. By {prf:ref}`thm-homomorphisms` we have $\|\varphi_i(b)\|\leq\|b\|$ for all $i$, so
$\varphi(b)$ belongs to the product. Clearly $\varphi$ is a $*$-homomorphism, and it is the only one with the given coordinates. Under the
last assumption $\varphi$ is injective, and injective $*$-homomorphisms of C*-algebras are isometric by the same theorem.
:::

:::{prf:theorem} Invertible elements and the spectrum
:label: thm-product-spectrum

Let $(A_i)_{i\in I}$ be a family of complex Banach algebras $A_i\neq0$ with units of norm $1$, let $A=\prod_{i\in I}A_i$, and let
$a\in A$.

1. $a$ is invertible in $A$ if and only if every $a_i$ is invertible in $A_i$ and $\sup_i\|a_i^{-1}\|<\infty$. Then
   $a^{-1}=(a_i^{-1})_{i\in I}$.
1. $\sigma(a)$ contains the closure of $\bigcup_{i\in I}\sigma(a_i)$.
1. If the $A_i$ are C*-algebras and $a$ is normal, then $\sigma(a)$ is the closure of $\bigcup_{i\in I}\sigma(a_i)$.
:::

:::{prf:proof}
(1) If $a$ has the inverse $b$ in $A$, then $b_i$ is the inverse of $a_i$, and $\|b_i\|\leq\|b\|$. Conversely, under the two conditions
the family $(a_i^{-1})$ belongs to $A$, and it is the inverse of $a$. (2) By (1), applied to $a-\lambda1$, the set $\sigma(a)$ contains
every $\sigma(a_i)$. It is closed by {prf:ref}`thm-spectrum-compact`.

(3) Let $\lambda\in\mathbb{C}$ have distance $\delta>0$ from $\bigcup_i\sigma(a_i)$. Every $a_i$ is normal. By
{prf:ref}`cor-functional-calculus` and {prf:ref}`prop-functional-calculus-rules` the element $a_i-\lambda1$ is invertible, its
inverse is $f_i(a_i)$ for the function $f_i(\mu)=(\mu-\lambda)^{-1}$ on $\sigma(a_i)$, and
$\|(a_i-\lambda1)^{-1}\|=\max\{|\mu-\lambda|^{-1}:\mu\in\sigma(a_i)\}\leq1/\delta$. So $a-\lambda1$ is invertible by (1), and
$\lambda\notin\sigma(a)$.
:::

For finite $I$ the union of the spectra is closed, and there is equality in (2) for every $a$ by (1). This is also a case of
{prf:ref}`prop-spectrum-products`.

:::{prf:example} The spectrum in infinite products
:label: ex-product-spectrum

1. The element $a=(1/n)_{n\geq1}$ of $\ell^\infty=\prod_{n\geq1}\mathbb{C}$ is self-adjoint and has the spectrum
   $\{0\}\cup\{1/n:n\geq1\}$. So the union of the spectra of the coordinates need not be closed.
1. Let $e_1,e_2,\dots$ be the standard basis of $\ell^2$, and for $n\geq1$ let $S_n\in B(\ell^2)$ be the operator with $S_ne_k=e_{k+1}$
   for $k\leq n$ and $S_ne_k=0$ for $k>n$. Let $T_n=1-S_n$. Then $\|T_n\|\leq2$ and $\sigma(T_n)=\{1\}$ for all $n$, but the element
   $T=(T_n)_{n\geq1}$ of $\prod_{n\geq1}B(\ell^2)$ is not invertible. So $0\in\sigma(T)$, and in {prf:ref}`thm-product-spectrum`(3) the
   assumption that $a$ is normal cannot be omitted.
:::

:::{prf:proof}
(1) is {prf:ref}`thm-product-spectrum`(3). (2) We have $\|S_n\|=1$ and $S_n^{n+1}=0$. For $\lambda\neq0$ the element $\lambda1-S_n$ has
the inverse $\sum_{k=0}^n\lambda^{-k-1}S_n^k$, and $S_n$ is not invertible. So $\sigma(S_n)=\{0\}$ and $\sigma(T_n)=\{1\}$. Moreover
$T_n^{-1}=\sum_{k=0}^nS_n^k$ and $T_n^{-1}e_1=e_1+e_2+\dots+e_{n+1}$. So $\|T_n^{-1}\|\geq\sqrt{n+1}$, and $T$ is not invertible by
{prf:ref}`thm-product-spectrum`(1).
:::

:::{prf:proposition} Positive elements and functional calculus
:label: prop-product-functional-calculus

Let $(A_i)_{i\in I}$ be a family of C*-algebras, let $A=\prod_{i\in I}A_i$, and let $a\in A$.

1. $a$ is self-adjoint, or normal, or a projection, if and only if every $a_i$ has the same property. If the $A_i$ have units, the same
   holds for unitary elements.
1. $a$ is positive if and only if every $a_i$ is positive.
1. Let the $A_i$ have units, and let $a$ be normal. Then $\sigma(a_i)\subseteq\sigma(a)$ for all $i\in I$, and $f(a)=(f(a_i))_{i\in I}$
   for every $f\in C(\sigma(a))$.
:::

:::{prf:proof}
(1) These properties are defined by equations, and equations hold in $A$ if and only if they hold in all coordinates. (2) If $a$ is
positive, let $b=a^{1/2}$ ({prf:ref}`cor-square-root`). Then $a_i=b_i^*b_i$ is positive by {prf:ref}`thm-astar-a-positive`.
Conversely let every $a_i$ be positive, and let $b_i=a_i^{1/2}$. Since $\|b_i\|^2=\|b_i^*b_i\|=\|a_i\|$, the family $b=(b_i)$ belongs to
$A$. So $a=b^*b$ is positive. (3) We apply {prf:ref}`prop-functional-calculus-homomorphisms`(2) to the $*$-homomorphisms $\pi_i$.
:::

:::{prf:theorem} The product modulo the direct sum
:label: thm-product-modulo-sum

For a family $x=(x_i)_{i\in I}$ in normed spaces let

$$
\limsup_{i\in I}\|x_i\|=\inf\Bigl\{\sup_{i\in I\setminus F}\|x_i\|:F\subseteq I\text{ finite}\Bigr\}.
$$

1. Let $(E_i)_{i\in I}$ be a family of normed spaces and $x$ an element of its $\ell^\infty$-sum. The distance from $x$ to the
   $c_0$-sum of $(E_i)_{i\in I}$ is $\limsup_{i\in I}\|x_i\|$.
1. Let $(A_i)_{i\in I}$ be a family of C*-algebras. The quotient of $\prod_{i\in I}A_i$ by the ideal $\bigoplus_{i\in I}A_i$ is a
   C*-algebra, and the norm of the class of $a\in\prod_{i\in I}A_i$ is $\limsup_{i\in I}\|a_i\|$.
:::

:::{prf:proof}
(1) For a finite set $F\subseteq I$ the family $x_F$ that agrees with $x$ on $F$ and is $0$ outside $F$ belongs to the $c_0$-sum, and
$\|x-x_F\|_\infty=\sup_{i\in I\setminus F}\|x_i\|$. So the distance is at most the upper limit. Conversely let $y$ be in the $c_0$-sum and
$\varepsilon>0$, and let $F=\{i\in I:\|y_i\|\geq\varepsilon\}$. Then $\|x_i\|\leq\|x_i-y_i\|+\|y_i\|\leq\|x-y\|_\infty+\varepsilon$ for
all $i\in I\setminus F$. So $\limsup_{i\in I}\|x_i\|\leq\|x-y\|_\infty+\varepsilon$.

(2) The quotient is a C*-algebra by {prf:ref}`thm-quotients-cs` and {prf:ref}`prop-product-normed-algebras`(2). Its norm is the
distance to the direct sum, which is computed in (1).
:::

For $I=\mathbb{N}$ this is the usual upper limit of the sequence $(\|x_n\|)$. The class of $a$ in the quotient describes the behaviour of
the elements $a_n$ for large $n$. So statements on approximate relations between elements of C*-algebras can be proved by exact relations
in the quotient.

% history

The definitions follow Blackadar (II.8.1 of {cite}`Blackadar2006`). There the quotient of
$\prod_{i\in I}A_i$ by $\bigoplus_{i\in I}A_i$ is described as an analogue of the Calkin algebra (II.8.1.3 of {cite}`Blackadar2006`), and it is
used to prove that an element that almost commutes with a normal element also almost commutes with its continuous functions
(II.8.1.4 of {cite}`Blackadar2006`). The formula for the spectrum of a normal element in {prf:ref}`thm-product-spectrum`(3) and the operators of
{prf:ref}`ex-product-spectrum`(2) are not in the book. They are in the author's revised version of the book, a manuscript of 8 February 2017
(I.2.6.17 and II.8.1.4 of {cite}`Blackadar2017`).

% formalisation-note

In `Mathlib/Analysis/Normed/Lp/lpSpace.lean` by Heather Macbeth and Jireh Loreaux the product of a family of normed rings, normed
algebras, or C*-algebras is the space `lp` with exponent $\infty$. The identification with the bounded continuous functions on a
discrete space is in `Mathlib/Analysis/Normed/Lp/LpEquiv.lean` by Jireh Loreaux. The other results are formalised in Tau Ceti by
the Tau Ceti contributors. The direct sum as a closed ideal of the product, and the norm of the quotient, are in
`VanishingAtInfinity.lean` and `C0Ideal.lean` in the folder `TauCeti/Analysis/Normed/Lp`, and the case of C*-algebras is in
`BoundedProduct.lean` and `C0DirectSum.lean` in the folder `TauCeti/Analysis/CStarAlgebra`. The results on the spectrum and on
the functional calculus in a product were not found in Mathlib or in Tau Ceti.
