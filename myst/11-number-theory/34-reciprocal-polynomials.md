(sec-reciprocal-polynomials)=
# Reciprocal polynomials and aperiodic autocorrelation

The aperiodic autocorrelations of a finite sequence record how well it agrees with each of its translates. Can one recover an integer sequence from them? Reversing the sequence or changing every sign leaves the data unchanged. A less obvious way to preserve the data is to factor the polynomial of the sequence and reverse one factor.

This page contains the description of all such ambiguities ({prf:ref}`prop-littlewood-reciprocal-product`) and the facts about cyclotomic factors ({prf:ref}`thm-littlewood-cyclotomic-polynomials`) needed for the probability estimates on [](#sec-random-littlewood-polynomials).

:::{prf:definition} Reversal and autocorrelation
:label: def-littlewood-reversal

Let $a=(a_0,\ldots,a_n)$ be an integer sequence and $F=\sum_{j=0}^n a_j x^j$. Its *reversal in degree $n$* is $x^nF(x^{-1})$. When $a_n\ne0$ we write $F^*$ for this polynomial. The *aperiodic autocorrelation* at lag $k$ is

$$
 R_k(a)=\sum_{j=0}^{n-k}a_j a_{j+k}\qquad(0\le k\le n).
$$

For $F$ monic with $F(0)=\pm1$, its *monic reversal* is $F^\dagger=F(0)F^*$. We call $F$ *reciprocal* if $F^\dagger=F$, thus including the case $F^*=-F$.
:::

:::{prf:lemma} Coefficients of the reciprocal product
:label: lem-littlewood-correlation

For an integer sequence $a=(a_0,\ldots,a_n)$ with polynomial $F$, the coefficients of $x^{n-k}$ and $x^{n+k}$ in $x^n F(x)F(x^{-1})$ are both $R_k(a)$, for $0\le k\le n$. In particular the middle coefficient is $\sum_j a_j^2$ and the constant coefficient is $a_0a_n$.
:::

:::{prf:proof}
The term $a_i a_j$ occurs at exponent $n+i-j$. Group the terms according to the difference $i-j$.
:::

:::{prf:lemma} Monic factors over the rationals
:label: lem-littlewood-monic-factors

A monic rational factor of a monic polynomial in $\mathbb Z[x]$ belongs to $\mathbb Z[x]$.
:::

:::{prf:proof}
Write the two monic factors as $A/a$ and $B/b$ with integral polynomials of content one, meaning that the coefficients of each have greatest common divisor one. Here $a,b$ are their positive leading coefficients. If a prime divided $ab$, then $AB$ would vanish modulo that prime. This is impossible since neither factor vanishes in the polynomial ring over the residue field, which is an integral domain. Hence $a=b=1$.
:::

:::{prf:proposition} Reversing one factor
:label: prop-littlewood-reciprocal-product

Let $P,Q\in\mathbb Z[x]$ be monic of the same degree, with $P(0)=\pm1$. Then $QQ^*=PP^*$ if and only if there are monic integral polynomials $A,B$ with

$$
 P=AB,\qquad Q=AB^\dagger .
$$

In this representation $Q\notin\{P,P^\dagger\}$ if and only if neither $A$ nor $B$ is reciprocal.
:::

:::{prf:proof}
Reversal respects products because degrees add. On monic integral polynomials with constant term a sign, monic reversal is a multiplicative involution. Since $B^\dagger(B^\dagger)^*=BB^*$, the displayed factorisation suffices. Cancellation gives $Q=P$ exactly when $B^\dagger=B$ and $Q=P^\dagger$ exactly when $A^\dagger=A$.

Conversely, equality of constant coefficients gives $Q(0)=P(0)$. Take $A$ to be the monic greatest common divisor in $\mathbb Q[x]$ and write $P=AB$, $Q=AC$. {prf:ref}`lem-littlewood-monic-factors` gives integral factors, all with constant terms in $\{-1,1\}$. Cancelling $AA^*$ gives $BB^*=CC^*$. The coprime polynomials $B,C$ generate the unit ideal by the Euclidean algorithm, so $B$ divides $C^*$. They have equal degrees, whence $B=C^\dagger$ by normalising the leading coefficient. Applying the involution gives $C=B^\dagger$.
:::

:::{prf:example} Two sign sequences of length nine
:label: ex-littlewood-two-words

Put $A=x^2+x-1$ and $B=A(x^3)$. In both $AB$ and $AB^\dagger$ the three copies of $A$, each with a sign, occupy disjoint blocks of three coefficients. Both products have only sign coefficients. Neither factor is reciprocal, so the two sequences have the same autocorrelations and differ even up to reversal and overall sign.
:::

:::{prf:definition} Cyclotomic part
:label: def-littlewood-cyclotomic-part

For a positive integer $m$, the *cyclotomic polynomial* $\Phi_m$ is the monic polynomial with simple roots the complex numbers of multiplicative order $m$. The *cyclotomic part* $C(P)$ of a monic integral polynomial $P$ is the product of all $\Phi_m$ dividing $P$, each taken with its full multiplicity. An empty product is $1$.
:::

:::{prf:theorem} Cyclotomic polynomials
:label: thm-littlewood-cyclotomic-polynomials

For $m\ge1$ the polynomial $\Phi_m$ belongs to $\mathbb Z[x]$, is irreducible over $\mathbb Q$, is reciprocal, and has degree $\varphi(m)$. We have

$$
 x^m-1=\prod_{d\mid m}\Phi_d(x).
$$
:::

:::{prf:proof}
Group the $m$th roots of unity by their orders. This gives the identity, and $\exp(2\pi i j/m)$ has order $m$ precisely when $\gcd(j,m)=1$, giving the degree. Induct on $m$, dividing by the product for the proper divisors. Division by this monic integral polynomial has integral quotient, so $\Phi_m$ is integral. Its constant term divides $-1$ and its roots are closed under inversion, proving reciprocity.

Let $F$ be a monic irreducible factor over $\mathbb Q$, let $\zeta$ be a root of $F$, and take a prime $p$ not dividing $m$. If $\zeta^p$ belonged to a different factor $G$, then $F$ would divide $G(x^p)$. By {prf:ref}`lem-littlewood-monic-factors` the factors and the quotient are integral. Modulo $p$, the reduction of $F$ would divide the $p$th power of the reduction of $G$. As both degrees are preserved, the reductions would have a common irreducible factor. Then $x^m-1$ would have a repeated factor modulo $p$, whereas its derivative $mx^{m-1}$ is coprime to it. Thus $\zeta^p$ is a root of $F$. Iterating over prime factors gives every $\zeta^j$ with $\gcd(j,m)=1$, so $F=\Phi_m$.
:::

:::{prf:lemma} Orders and degrees
:label: lem-littlewood-order-degree

If $\deg\Phi_m=h$, then $m\le 2h^2$. The only orders giving degree one are $1,2$, and the only ones giving degree two are $3,4,6$. All larger degrees are even.
:::

:::{prf:proof}
By {prf:ref}`prop-totient-values`, $\varphi(m)^2/m$ is the product over the exact prime powers $p^a$ in $m$ of $p^{a-2}(p-1)^2$. Each factor is at least one except for $p^a=2$, when it is $1/2$. This gives the bound, so for $h\le2$ it suffices to check $m\le8$. For $m>2$, inversion pairs the primitive roots without fixed points.
:::

% history

The description of equivalent sequences using reversal of factors follows the unrefereed 2026 preprint of Blanchi (Sections 1, 2.2, and 2.6 of {cite}`BlanchiLittlewood2026`). The preprint uses the cyclotomic part to separate two causes of reducibility for random sign polynomials. Its author reports that AI systems developed and reviewed the mathematics under his direction, without human review. The exposition is by LogicArtificialis.

% formalisation-note

The Lean development accompanying the preprint includes the [coefficient identity and its converse](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/littlewood/AiMath/LittlewoodAperiodicCorrelation.lean#L21-L71), the [rules for monic reversal](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/littlewood/AiMath/LittlewoodReciprocalAlgebra.lean#L12-L49), and the [factorisation of a nontrivial competitor](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/littlewood/AiMath/LittlewoodCompetitorFactorization.lean#L51). The last result gives the factors in the forward implication of {prf:ref}`prop-littlewood-reciprocal-product` when the two trivial choices are excluded.

Mathlib proves [multiplicativity of reversal over a domain](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Algebra/Polynomial/Reverse.lean#L275-L281) and [irreducibility of cyclotomic polynomials](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/RingTheory/Polynomial/Cyclotomic/Roots.lean#L184-L193). Tau Ceti proves that [reversal preserves primitivity](https://github.com/TauCetiProject/TauCeti/blob/f98bd9c3c208db35fc8f57a4d28b8c152fb83008/TauCeti/RingTheory/Polynomial/Primitive.lean#L35-L41).
