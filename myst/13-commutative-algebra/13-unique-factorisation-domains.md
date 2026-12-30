(sec-unique-factorisation-domains)=
# Unique factorisation domains

A unique factorisation domain is an integral domain in which every nonzero element that is not invertible is a product of irreducible
elements, and these factors are unique up to their order and up to invertible factors. The ring $\mathbb{Z}$ of the integers and the
polynomial rings over a field are unique factorisation domains. The ring $\mathbb{Z}[\sqrt{-5}\,]$ is not one, because
$2\cdot3=(1+\sqrt{-5})(1-\sqrt{-5})$ and all four factors are irreducible. In a unique factorisation domain the irreducible elements are
the elements that generate a nonzero prime ideal, and so questions on factors become questions on prime ideals.

This page contains irreducible and prime elements ({prf:ref}`def-irreducible-and-prime-elements`,
{prf:ref}`prop-irreducible-and-prime-elements`); the definition of unique factorisation domains
({prf:ref}`def-unique-factorisation-domain`) and their characterisation by prime elements ({prf:ref}`thm-ufd-prime-elements`);
principal ideal domains with Bézout's identity ({prf:ref}`prop-factorisation-in-pids`) and greatest common divisors in general
({prf:ref}`prop-gcd-in-ufds`); primitive polynomials ({prf:ref}`def-content-of-a-polynomial`), Gauss's lemma
({prf:ref}`lem-gauss-lemma-polynomials`), and factors over the field of fractions ({prf:ref}`thm-factors-over-the-fraction-field`); the
theorem that a polynomial ring over a unique factorisation domain is a unique factorisation domain
({prf:ref}`thm-polynomial-rings-over-ufds`); Eisenstein's criterion ({prf:ref}`prop-eisenstein-criterion`) and rational roots
({prf:ref}`prop-rational-roots`); Kaplansky's criterion ({prf:ref}`thm-kaplansky-ufd-criterion`) and the criterion by prime ideals
of height one ({prf:ref}`thm-ufd-height-one-primes`); Nagata's lemma on rings of fractions ({prf:ref}`thm-nagata-ufd`); and
examples ({prf:ref}`ex-rings-that-are-not-factorial`).

**Conventions.** On this page $A$ is an integral domain, that is, a commutative ring with $1\neq0$ and without zero divisors, and
$K$ is its field of fractions. An element $a$ *divides* $b$, written $a\mid b$, if $b=ac$ for some $c\in A$, that is, if
$(b)\subseteq(a)$. Principal ideal domains may be fields. The degree of a nonzero polynomial $f$ is $\deg f$, and
$\deg(fg)=\deg f+\deg g$ over an integral domain. So $A[X]$ is an integral domain, and its invertible elements are those of $A$. We
regard $A[X]$ as a subring of $K[X]$. An empty product is $1$.

(sec-irreducible-and-prime-elements)=
## Irreducible and prime elements

:::{prf:definition} Irreducible and prime elements
:label: def-irreducible-and-prime-elements

Let $A$ be an integral domain.

1. Two elements $a,b\in A$ are *associated* if $a\mid b$ and $b\mid a$, that is, if $(a)=(b)$.
1. An element $c$ of $A$ is *irreducible* if it is neither zero nor invertible and if $c=ab$, with $a,b\in A$, implies that $a$
   or $b$ is invertible.
1. An element $p$ of $A$ is a *prime element*, or *prime*, if it is neither zero nor invertible and if $p\mid ab$, with
   $a,b\in A$, implies that $p\mid a$ or $p\mid b$.
1. A *greatest common divisor* of $a,b\in A$ is an element $d$ that divides $a$ and $b$ and is divisible by every common divisor
   of $a$ and $b$. A *least common multiple* of $a$ and $b$ is an element $m$ that is divisible by $a$ and $b$ and divides every common
   multiple of $a$ and $b$. In the same way one defines them for finitely many elements. The elements $a$ and $b$ are *relatively prime*
   if $1$ is a greatest common divisor of them, that is, if all their common divisors are invertible.
:::

The elements $a$ and $b$ are associated if and only if $b=ua$ with an invertible $u$. For if $b=ua$ and $a=vb$, then $a=vua$, so $a=0=b$ or
$vu=1$. An element that is associated with an irreducible or prime element is itself irreducible or prime. Greatest common divisors and
least common multiples need not exist. If they exist, they are determined up to association. In $\mathbb{Z}$ the greatest common divisor
that is not negative is the one of {prf:ref}`def-greatest-common-divisor`.

:::{prf:proposition} Prime elements and products
:label: prop-irreducible-and-prime-elements

Let $A$ be an integral domain.

1. A nonzero element $p$ is prime if and only if $(p)$ is a prime ideal. An element $c$ that is neither zero nor invertible is
   irreducible if and only if $(c)$ is maximal among the principal ideals different from $A$.
1. Every prime element is irreducible.
1. Let $p_1,\dots,p_m$ be prime elements and $q_1,\dots,q_n$ irreducible elements such that $p_1\cdots p_m$ and $q_1\cdots q_n$ are
   associated. Then $m=n$ and, after a change of the order of the $q_j$, the elements $p_i$ and $q_i$ are associated for all $i$.
1. Let $p_1,\dots,p_m$ be prime elements. If $ab$ is associated with $p_1\cdots p_m$, then there is a subset $I$ of
   $\{1,\dots,m\}$ such that $a$ is associated with $\prod_{i\in I}p_i$, and $b$ with $\prod_{i\notin I}p_i$.
:::

:::{prf:proof}
(1) The first statement repeats the definitions, since $p\mid a$ means $a\in(p)$. Let $c$ be neither zero nor invertible. If $c$ is
irreducible and $(c)\subseteq(a)\neq A$, then $c=ab$, where $a$ is not invertible. So $b$ is invertible and $(c)=(a)$. Conversely, let
$(c)$ be maximal among the principal ideals different from $A$, and let $c=ab$ with $a$ not invertible. Then $(c)\subseteq(a)\neq A$, so
$(a)=(c)$ and $a=cv$ for some $v\in A$. So $c=cvb$, and $vb=1$ because $c\neq0$.

(2) Let $p=ab$ be prime. Then $p\mid a$, say, and $a=pc$. So $p=pcb$ and $cb=1$.

(3) We use induction on $m$. If $m=0$, then $q_1\cdots q_n$ is invertible, so $n=0$, because a factor of an invertible element is
invertible. Let $m\geq1$. Then $p_m$ divides $q_1\cdots q_n$, so $n\geq1$ and $p_m$ divides some $q_j$; we may assume that $j=n$. Let
$q_n=p_mu$. As $q_n$ is irreducible and $p_m$ is not invertible, $u$ is invertible. After cancelling $p_m$ we see that
$p_1\cdots p_{m-1}$ and $q_1\cdots q_{n-1}$ are associated, and the induction hypothesis applies.

(4) We use induction on $m$. If $m=0$, then $a$ and $b$ are invertible. If $m\geq1$, then $p_m$ divides $a$ or $b$, say $a=p_ma'$. After
cancelling $p_m$ we see that $a'b$ is associated with $p_1\cdots p_{m-1}$. By the induction hypothesis $a'$ is associated with
$\prod_{i\in I'}p_i$ and $b$ with the product of the other $p_i$ with $i<m$, for some subset $I'$ of $\{1,\dots,m-1\}$. Then
$I=I'\cup\{m\}$ has the property for $a$ and $b$.
:::

(sec-unique-factorisation)=
## Unique factorisation

:::{prf:definition} Unique factorisation domain
:label: def-unique-factorisation-domain

An integral domain $A$ is a *unique factorisation domain*, or a *factorial ring*, if it has the following two properties.

1. Every element of $A$ that is neither zero nor invertible is a product of finitely many irreducible elements.
1. If $p_1\cdots p_m=q_1\cdots q_n$ with irreducible elements $p_i$ and $q_j$, then $m=n$ and, after a change of the order of the
   $q_j$, the elements $p_i$ and $q_i$ are associated for all $i$.
:::

Every field is a unique factorisation domain. The following theorem shows that the unique factorisation domains are the integral domains in
which every nonzero element that is not invertible is a product of elements that generate prime ideals. On some pages, for example in the
section on Dedekind domains ([](#sec-dedekind-domains)), this is the definition.

:::{prf:theorem} Characterisation by prime elements
:label: thm-ufd-prime-elements

For an integral domain $A$ the following are equivalent.

1. $A$ is a unique factorisation domain.
1. Every element of $A$ that is neither zero nor invertible is a product of prime elements.
1. Every irreducible element of $A$ is prime, and $A$ satisfies the ascending chain condition for principal ideals: for every sequence
   $(a_1)\subseteq(a_2)\subseteq\cdots$ of principal ideals there is $n$ with $(a_k)=(a_n)$ for all $k\geq n$.
1. Every irreducible element of $A$ is prime, and every element that is neither zero nor invertible is a product of irreducible
   elements.

So in a unique factorisation domain the irreducible elements are the prime elements.
:::

:::{prf:proof}
(1)$\Rightarrow$(3). Let $c$ be irreducible, and let $ab=cd$ with $a,b\in A$. If $a=0$ or $b=0$, then $c$ divides one of them, and if $a$ is
invertible, then $b=ca^{-1}d$; likewise for $b$. Otherwise $d\neq0$, and $a$ and $b$ are products of irreducible elements. Together these give a
factorisation of $ab$. The product $cd$ has a factorisation in which $c$ or an element associated with $c$ occurs. So $c$ is associated with one
of the irreducible factors of $a$ or of $b$, by the uniqueness, and $c\mid a$ or $c\mid b$. For the chain condition let $\ell(a)$, for a nonzero
$a$, be the number of the irreducible factors in a factorisation of $a$, and let $\ell(a)=0$ if $a$ is invertible. By the uniqueness this is well
defined, and $\ell(ab)=\ell(a)+\ell(b)$. Now let $(a_1)\subseteq(a_2)\subseteq\cdots$. If all $a_n$ are $0$, there is nothing to prove, and
otherwise we may leave out the first members and assume that $a_1\neq0$. Since $a_{n+1}$ divides $a_n$, we have $\ell(a_{n+1})\leq\ell(a_n)$,
with equality only if the quotient is invertible, that is, if $(a_{n+1})=(a_n)$. A decreasing sequence of natural numbers becomes constant.

(3)$\Rightarrow$(4). Let $B$ be the set of the elements that are neither zero nor invertible and are not products of irreducible elements.
Let $a\in B$. Then $a$ is not irreducible, so $a=bc$, where neither $b$ nor $c$ is invertible. One of them is in $B$, since otherwise $a$
would be a product of irreducible elements. If this is $b$, then $(a)\subsetneq(b)$, because $c$ is not invertible, and similarly for $c$. So
if $B$ is not empty, there is a sequence in $B$ that generates a strictly increasing chain of principal ideals. This contradicts (3).

(4)$\Rightarrow$(2) is clear.

(2)$\Rightarrow$(1). Let $c$ be irreducible. By (2) it is a product of prime elements $p_1,\dots,p_m$, where $m\geq1$. As $p_1$ is not
invertible, $p_2\cdots p_m$ is invertible, so $m=1$ and $c$ is prime. So the irreducible elements are the prime elements, by
{prf:ref}`prop-irreducible-and-prime-elements`(2). Now the first property of unique factorisation domains is (2), and the second is
{prf:ref}`prop-irreducible-and-prime-elements`(3).
:::

Noetherian domains satisfy the chain condition in (3). So in a Noetherian domain every element that is neither zero nor invertible is a
product of irreducible elements, and only the uniqueness of the factors can fail.

:::{prf:proposition} Principal ideal domains
:label: prop-factorisation-in-pids

1. Let $k$ be a field. Every nonzero ideal of $k[X]$ is generated by any of its nonzero elements of smallest degree. So $k[X]$ is a
   principal ideal domain.
1. Every principal ideal domain $A$ is a unique factorisation domain, and an irreducible element of $A$ generates a maximal ideal.
1. (Bézout's identity) Let $A$ be a principal ideal domain and $a_1,\dots,a_n\in A$. An element $d$ is a greatest common divisor of
   $a_1,\dots,a_n$ if and only if $(d)=(a_1,\dots,a_n)$. So greatest common divisors exist, and each of them has the form
   $d=r_1a_1+\cdots+r_na_n$ with $r_1,\dots,r_n\in A$.
:::

:::{prf:proof}
(1) Let $I$ be a nonzero ideal, and let $g\in I$ be nonzero of smallest degree $m$. Let $f\in I$. If $f$ is not a multiple of $g$, let $r$
be a polynomial of smallest degree in $\{f-qg:q\in k[X]\}$. It is nonzero and in $I$, so $\deg r\geq m$. If $\alpha$ and $\beta$ are the
leading coefficients of $r$ and $g$, then $r-\alpha\beta^{-1}X^{\deg r-m}g$ is $0$ or has a smaller degree than $r$. Both are impossible.

(2) Let $(a_1)\subseteq(a_2)\subseteq\cdots$ be an ascending chain. The union of these ideals is an ideal $(b)$. We have $b\in(a_n)$ for
some $n$, and then $(a_k)=(b)$ for all $k\geq n$. Let $c$ be irreducible. By {prf:ref}`prop-irreducible-and-prime-elements`(1) the
ideal $(c)$ is maximal among the principal ideals different from $A$, and these are all ideals different from $A$. So $(c)$ is a maximal
ideal. Then it is prime ({prf:ref}`prop-prime-ideal-quotients`(1)), and $c$ is a prime element. So $A$ is a unique factorisation
domain by {prf:ref}`thm-ufd-prime-elements`.

(3) Let $(a_1,\dots,a_n)=(e)$. Then $e$ divides all $a_i$. If $c$ divides all $a_i$, then $(e)\subseteq(c)$, so $c\mid e$. So $e$ is a
greatest common divisor, and the others are the elements associated with $e$, that is, the generators of $(e)$.
:::

Item (2) is also in {prf:ref}`prop-dedekind-principal`, which adds that a Dedekind domain that is a unique factorisation domain is
a principal ideal domain. The ring $\mathbb{Z}$ is a principal ideal domain, and for it item (2) gives the fundamental theorem of
arithmetic ({prf:ref}`thm-fundamental-theorem-arithmetic`).

:::{prf:proposition} Greatest common divisors
:label: prop-gcd-in-ufds

Let $A$ be an integral domain.

1. Let $A$ be a unique factorisation domain, and let $a=u\,p_1^{\alpha_1}\cdots p_r^{\alpha_r}$ and
   $b=v\,p_1^{\beta_1}\cdots p_r^{\beta_r}$, where $u$ and $v$ are invertible, $p_1,\dots,p_r$ are prime elements no two of which are associated,
   and $\alpha_i,\beta_i\geq0$. Then $a\mid b$ if and only if $\alpha_i\leq\beta_i$ for all $i$. The elements
   $$
   \prod_{i=1}^rp_i^{\min(\alpha_i,\beta_i)}\qquad\text{and}\qquad\prod_{i=1}^rp_i^{\max(\alpha_i,\beta_i)}
   $$
   are a greatest common divisor and a least common multiple of $a$ and $b$. So any two elements of $A$, and any finitely many, have a
   greatest common divisor and a least common multiple.
1. Suppose that any two elements of $A$ have a greatest common divisor. If $d$ is a greatest common divisor of $a$ and $b$, then $cd$
   is one of $ca$ and $cb$, for every $c\in A$. If $a\mid bc$, and $a$ and $b$ are relatively prime, then $a\mid c$.
1. Under the assumption of (2), every element of $K$ is a fraction $a/b$ with relatively prime $a,b\in A$ and $b\neq0$. If $a/b=a'/b'$ are
   two such fractions, then $a'=ua$ and $b'=ub$ with an invertible $u\in A$.
1. $A$ is a unique factorisation domain if and only if any two elements of $A$ have a greatest common divisor and $A$ satisfies the
   ascending chain condition for principal ideals.
:::

:::{prf:proof}
(1) If $\alpha_i\leq\beta_i$ for all $i$, then $a\mid b$. If $a\mid b$, then by {prf:ref}`prop-irreducible-and-prime-elements`(4) $a$ is
associated with a product of some of the factors of $b$, that is, with $p_1^{\gamma_1}\cdots p_r^{\gamma_r}$, where $\gamma_i\leq\beta_i$. By
{prf:ref}`prop-irreducible-and-prime-elements`(3) we have $\gamma_i=\alpha_i$, since the $p_i$ are not associated with each other.
In the same way every divisor of $a$ is associated with some $p_1^{\gamma_1}\cdots p_r^{\gamma_r}$, and it is a common divisor of $a$ and
$b$ if and only if $\gamma_i\leq\min(\alpha_i,\beta_i)$ for all $i$. This is the statement on the greatest common divisor. Let $m$ be the
second product. It is a common multiple. Every nonzero common multiple $c$ of $a$ and $b$ is
$w\,p_1^{\gamma_1}\cdots p_r^{\gamma_r}q_1\cdots q_s$, where $w$ is invertible, and the $q_j$ are prime elements that are not associated with
any $p_i$. By the first statement, for the family of the $p_i$ and the different $q_j$, we have $\gamma_i\geq\max(\alpha_i,\beta_i)$, so
$m\mid c$. Two nonzero elements can be written with the same prime elements $p_i$ if some exponents are $0$. If $a=0$, then $b$ is a greatest
common divisor and $0$ is a least common multiple of $a$ and $b$. For more than two elements we use induction: if $d$ is a greatest common
divisor of $a_1,\dots,a_{n-1}$, then a greatest common divisor of $d$ and $a_n$ is one of $a_1,\dots,a_n$, and similarly for least common
multiples.

(2) If $c=0$ or $a=b=0$, the first statement is clear. Otherwise let $e$ be a greatest common divisor of $ca$ and $cb$. As $cd$ is a common
divisor of them, $e=cdx$ for some $x\in A$. Since $cdx$ divides $ca$ and $cb$, the element $dx$ divides $a$ and $b$, so $dx\mid d$. As
$d\neq0$, $x$ is invertible. So $cd$ is associated with $e$. If $a$ and $b$ are relatively prime and $a\mid bc$, then $c$ is a greatest common
divisor of $ca$ and $cb$, and $a$ is a common divisor of them. So $a\mid c$.

(3) Let $x=a_1/b_1$ with $a_1,b_1\in A$ and $b_1\neq0$, and let $d$ be a greatest common divisor of $a_1$ and $b_1$. Let $a_1=da$ and
$b_1=db$. If $e$ is a greatest common divisor of $a$ and $b$, then $de$ is one of $a_1$ and $b_1$ by (2), so $e$ is invertible, and
$x=a/b$. If $a/b=a'/b'$ are two such fractions, then $ab'=a'b$. So $b\mid ab'$ and $b\mid b'$ by (2). In the same way $b'\mid b$. So $b'=ub$ with
an invertible $u$, and $a'=ua$.

(4) A unique factorisation domain has the two properties by (1) and {prf:ref}`thm-ufd-prime-elements`. Conversely, suppose that $A$
has them. Let $p$ be irreducible, let $p\mid ab$, and suppose that $p$ does not divide $a$. A common divisor of $p$ and $a$ is invertible or
associated with $p$, and the second is impossible. So $p$ and $a$ are relatively prime, and $p\mid b$ by (2). So $p$ is prime, and $A$ is a
unique factorisation domain by {prf:ref}`thm-ufd-prime-elements`.
:::

(sec-polynomials-over-ufds)=
## Polynomials over a unique factorisation domain

:::{prf:definition} Primitive polynomials and content
:label: def-content-of-a-polynomial

Let $A$ be an integral domain. A polynomial $f\in A[X]$ is *primitive* if the invertible elements are the only elements of $A$ that
divide all coefficients of $f$. Let $A$ be a unique factorisation domain. A *content* $c(f)$ of a polynomial $f\in A[X]$ is a greatest
common divisor of its coefficients.
:::

The content is determined up to association. If $f$ is nonzero, then $f=c(f)f_1$, and $f_1$ is primitive: by
{prf:ref}`prop-gcd-in-ufds`(2) and induction on the number of the coefficients, $c(f)$ times a greatest common divisor of the
coefficients of $f_1$ is a greatest common divisor of those of $f$. A polynomial over a unique factorisation domain is primitive if and only
if its content is invertible. Monic polynomials are primitive over every integral domain. For $a\in A$ the element $a\,c(f)$ is a content of $af$.

:::{prf:lemma} Gauss's lemma
:label: lem-gauss-lemma-polynomials

Let $A$ be an integral domain.

1. If $p$ is a prime element of $A$, then $p$ is a prime element of $A[X]$. So if $p$ divides all coefficients of a product $fg$ of
   polynomials, then $p$ divides all coefficients of $f$ or all coefficients of $g$.
1. If $A$ is a unique factorisation domain and $f,g\in A[X]$ are primitive, then $fg$ is primitive.
1. If $A$ is a unique factorisation domain and $f,g\in A[X]$, then $c(f)c(g)$ is a content of $fg$.
:::

:::{prf:proof}
(1) The reduction of the coefficients modulo $p$ is a surjective homomorphism $A[X]\to(A/(p))[X]$, and its kernel is the ideal of
$A[X]$ generated by $p$. As $A/(p)$ is an integral domain ({prf:ref}`prop-prime-ideal-quotients`(1)), so is $(A/(p))[X]$. So $p$
generates a nonzero prime ideal of $A[X]$.

(2) Suppose that an element $a$ that is not invertible divides all coefficients of $fg$. Then $a\neq0$, because $f$ and $g$ are nonzero, and
so $a$ is divisible by a prime element $p$. By (1) $p$ divides all coefficients of $f$ or of $g$, and one of them is not primitive.

(3) This is clear if $f=0$ or $g=0$. Otherwise let $f=c(f)f_1$ and $g=c(g)g_1$ with primitive $f_1$ and $g_1$. Then
$fg=c(f)c(g)f_1g_1$, and $1$ is a content of $f_1g_1$ by (2).
:::

:::{prf:theorem} Factors over the field of fractions
:label: thm-factors-over-the-fraction-field

Let $A$ be a unique factorisation domain with field of fractions $K$, and let $f\in A[X]$ be nonzero.

1. If $f=gh$ with $g,h\in K[X]$, then there is a nonzero $\lambda\in K$ such that $\lambda g$ and $\lambda^{-1}h$ are in $A[X]$. If
   $f$, $g$, and $h$ are monic, then $g$ and $h$ are in $A[X]$.
1. If $f$ is primitive and $g\in A[X]$ is divisible by $f$ in $K[X]$, then $g$ is divisible by $f$ in $A[X]$.
1. If $f$ is primitive and $\deg f\geq1$, then $f$ is irreducible in $A[X]$ if and only if it is irreducible in $K[X]$.
:::

:::{prf:proof}
Every nonzero $g\in K[X]$ is $\alpha g_1$ with a nonzero $\alpha\in K$ and a primitive $g_1\in A[X]$: multiply $g$ by a common denominator of
its coefficients, and divide the product by its content.

(1) Let $g=\alpha g_1$ and $h=\beta h_1$ in this way, and let $\alpha\beta=a/b$ with relatively prime $a,b\in A$
({prf:ref}`prop-gcd-in-ufds`(3)). Then $bf=ag_1h_1$. By {prf:ref}`lem-gauss-lemma-polynomials` $a$ is a content of the right-hand
side, and $b\,c(f)$ is one of the left-hand side. So $b$ divides $a$, and $b$ is invertible. So $\alpha\beta\in A$, and with
$\lambda=\alpha^{-1}$ we have $\lambda g=g_1$ and $\lambda^{-1}h=\alpha\beta h_1$ in $A[X]$. If $f$, $g$, and $h$ are monic, then the leading
coefficients $\lambda$ and $\lambda^{-1}$ of $\lambda g$ and $\lambda^{-1}h$ are in $A$. So $\lambda$ is invertible in $A$, and $g,h\in A[X]$.

(2) We may assume that $g\neq0$. Let $g=f\cdot\alpha h_1$ with a nonzero $\alpha\in K$ and a primitive $h_1\in A[X]$, and let $\alpha=a/b$ with
relatively prime $a,b\in A$. Then $bg=afh_1$. As before, $a$ is a content of the right-hand side by {prf:ref}`lem-gauss-lemma-polynomials`,
and $b$ divides $a$. So $\alpha\in A$, and $f$ divides $g$ in $A[X]$.

(3) Let $f$ be irreducible in $K[X]$, and let $f=gh$ in $A[X]$. One factor, say $g$, is invertible in $K[X]$, so it is a constant in $A$. It
divides all coefficients of $f$, and $f$ is primitive, so $g$ is invertible in $A$. As $\deg f\geq1$, $f$ is not invertible in $A[X]$, so it
is irreducible there. Conversely, let $f$ be irreducible in $A[X]$, and let $f=gh$ in $K[X]$. Let $\lambda$ be as in (1). Then
$\lambda g$ or $\lambda^{-1}h$ is invertible in $A[X]$. So $g$ or $h$ is a nonzero constant, that is, invertible in $K[X]$.
:::

:::{prf:theorem} Polynomial rings
:label: thm-polynomial-rings-over-ufds

Let $A$ be a unique factorisation domain with field of fractions $K$.

1. $A[X]$ is a unique factorisation domain. Its prime elements are the prime elements of $A$ and the primitive polynomials of positive
   degree that are irreducible in $K[X]$.
1. For every set $I$ the polynomial ring $A[X_i:i\in I]$ is a unique factorisation domain. In particular
   $\mathbb{Z}[X_1,\dots,X_n]$ and $k[X_1,\dots,X_n]$, for a field $k$, are unique factorisation domains.
:::

:::{prf:proof}
(1) Prime elements of $A$ are prime in $A[X]$ by {prf:ref}`lem-gauss-lemma-polynomials`(1). Let $f$ be a primitive polynomial of positive
degree that is irreducible in $K[X]$. It is a prime element of $K[X]$ by {prf:ref}`prop-factorisation-in-pids`. If $f$ divides $gh$ in
$A[X]$, then it divides $g$ or $h$ in $K[X]$, and so also in $A[X]$, by {prf:ref}`thm-factors-over-the-fraction-field`(2). So $f$ is a
prime element of $A[X]$.

We show that every nonzero $f\in A[X]$ that is not invertible is a product of elements of these two kinds. We have $f=c(f)f_1$ with a
primitive $f_1$. The content is invertible or a product of prime elements of $A$. So we may assume that $f$ is primitive, and we use
induction on $\deg f$. If $\deg f=0$, then $f$ is invertible. Let $\deg f\geq1$. If $f$ is irreducible in $K[X]$, there is nothing to
prove. Otherwise $f=gh$ with $g,h\in A[X]$ of smaller degree than $f$, by {prf:ref}`thm-factors-over-the-fraction-field`(1). As $f$ is
primitive, $g$ and $h$ are primitive, and the induction hypothesis applies to them. An invertible factor can be joined to one of the
others. So $A[X]$ is a unique factorisation domain by {prf:ref}`thm-ufd-prime-elements`. If $p$ is a prime element of $A[X]$, then by
{prf:ref}`prop-irreducible-and-prime-elements`(3) it is associated with one of the factors that we found, and it is of the same
kind.

(2) For finite $I$ this follows from (1) by induction. Let $I$ be infinite, and for a subset $F$ of $I$ let $A_F=A[X_i:i\in F]$. Let $f$ be
a nonzero element of $A_I$ that is not invertible. It is in $A_F$ for some finite set $F$, and there it is a product of prime elements. So
by {prf:ref}`thm-ufd-prime-elements` it is enough to show that a prime element $p$ of $A_F$ is a prime element of $A_I$. It is not
invertible there, since the invertible elements of $A_I$ are those of $A$. Let $gh=pq$ with $g,h,q\in A_I$. There is a finite set
$F'\supseteq F$ such that $g,h,q\in A_{F'}$. The ring $A_{F'}$ is a polynomial ring in finitely many variables over $A_F$, so $p$ is a
prime element of $A_{F'}$, by {prf:ref}`lem-gauss-lemma-polynomials`(1), applied once for each of these variables. So $p$ divides $g$ or $h$.
:::

The ring $\mathbb{Z}[X]$ is not a principal ideal domain, because the ideal $(2,X)$ is not principal: a generator would divide $2$ and $X$,
so it would be $1$ or $-1$, but the constant terms of the elements of this ideal are even. So unique factorisation domains need not be
principal ideal domains.

:::{prf:proposition} Eisenstein's criterion
:label: prop-eisenstein-criterion

Let $A$ be an integral domain with field of fractions $K$, and let $f=a_nX^n+\cdots+a_1X+a_0$ be in $A[X]$, with $n\geq1$. Suppose that there is a
prime ideal $\mathfrak{p}$ of $A$ such that
$$
a_n\notin\mathfrak{p},\qquad a_i\in\mathfrak{p}\ \text{ for }0\leq i<n,\qquad a_0\notin\mathfrak{p}^2.
$$

1. The polynomial $f$ is not a product of two polynomials of positive degree in $A[X]$. If $f$ is primitive, for example if $f$ is
   monic, then $f$ is irreducible in $A[X]$.
1. If $A$ is a unique factorisation domain, then $f$ is irreducible in $K[X]$.
:::

:::{prf:proof}
(1) Let $f=gh$ with $g,h\in A[X]$ of the degrees $r$ and $s$, so that $r+s=n$, and suppose that $r,s\geq1$. We denote the reduction of the
coefficients modulo $\mathfrak{p}$ by a bar. Then $\overline g\,\overline h=\overline{a_n}X^n$ in $(A/\mathfrak{p})[X]$, and $A/\mathfrak{p}$ is
an integral domain ({prf:ref}`prop-prime-ideal-quotients`(1)). The degrees of $\overline g$ and $\overline h$ are at most $r$ and $s$,
and their sum is $n$, so they are $r$ and $s$. The term of lowest degree in the product is the product of the terms of lowest degree of
$\overline g$ and $\overline h$. As the product has only one term, the lowest degrees add up to $n$, so they are $r$ and $s$ too. So
$\overline g$ and $\overline h$ have the constant terms $0$. Then the constant terms of $g$ and $h$ are in $\mathfrak{p}$, and their product
$a_0$ is in $\mathfrak{p}^2$, a contradiction. If $f$ is primitive and $f=gh$ in $A[X]$, then one factor is a constant. It divides all
coefficients of $f$, so it is invertible. As $n\geq1$, $f$ is not invertible.

(2) If $f=gh$ with $g,h\in K[X]$ of positive degree, then by {prf:ref}`thm-factors-over-the-fraction-field`(1) $f$ is also a product of
two polynomials of positive degree in $A[X]$. This contradicts (1).
:::

For example, $X^n-p$ is irreducible in $\mathbb{Q}[X]$ for every prime number $p$ and every $n\geq1$. Let $\Phi=X^{p-1}+\cdots+X+1$. Then
$X\Phi(X+1)=(X+1)^p-1$, so
$$
\Phi(X+1)=X^{p-1}+\binom p{p-1}X^{p-2}+\cdots+\binom p2X+p.
$$
The binomial coefficients $\binom pi$ with $0<i<p$ are divisible by $p$. So $\Phi(X+1)$ is irreducible in $\mathbb{Q}[X]$, and so is $\Phi$.

:::{prf:proposition} Rational roots
:label: prop-rational-roots

Let $A$ be a unique factorisation domain with field of fractions $K$, and let $f=a_nX^n+\cdots+a_1X+a_0$ be in $A[X]$, with $a_n\neq0$. Let
$x\in K$ be a root of $f$, and let $x=a/b$ with relatively prime $a,b\in A$. Then $a$ divides $a_0$ and $b$ divides $a_n$. In particular, if $f$
is monic, then every root of $f$ in $K$ is in $A$ and divides $a_0$.
:::

:::{prf:proof}
If we multiply $f(a/b)=0$ by $b^n$, we get
$$
a_na^n+a_{n-1}a^{n-1}b+\cdots+a_1ab^{n-1}+a_0b^n=0.
$$
So $a$ divides $a_0b^n$, and $b$ divides $a_na^n$. As $a$ and $b$ are relatively prime, we can remove the factors $b$ from $a_0b^n$ one after
the other, by {prf:ref}`prop-gcd-in-ufds`(2), and get $a\mid a_0$. In the same way $b\mid a_n$. If $a_n=1$, then $b$ is invertible, and
$x=ab^{-1}$ is in $A$ and divides $a_0$.
:::

The last statement says again that a unique factorisation domain is integrally closed ({prf:ref}`prop-integrally-closed-domains`). For
example, a root of $X^n-m$ in $\mathbb{Q}$, where $m$ is an integer, is an integer. So $\sqrt m$ is irrational if $m$ is not the square of an
integer.

(sec-ufds-and-prime-ideals)=
## Prime ideals and rings of fractions

:::{prf:theorem} Kaplansky's criterion
:label: thm-kaplansky-ufd-criterion

An integral domain $A$ is a unique factorisation domain if and only if every nonzero prime ideal of $A$ contains a prime element.
:::

:::{prf:proof}
Let $A$ be a unique factorisation domain, and let $\mathfrak{p}$ be a nonzero prime ideal. A nonzero element of $\mathfrak{p}$ is not
invertible, so it is a product of prime elements by {prf:ref}`thm-ufd-prime-elements`. As $\mathfrak{p}$ is prime, it contains one of
them.

Conversely, suppose that every nonzero prime ideal contains a prime element. Let $S$ be the set of the products $up_1\cdots p_m$ with an
invertible $u$, $m\geq0$, and prime elements $p_1,\dots,p_m$. This is a multiplicative set, and by
{prf:ref}`prop-irreducible-and-prime-elements`(4) every divisor of an element of $S$ is in $S$. By {prf:ref}`thm-ufd-prime-elements` it
is enough to show that every nonzero element of $A$ is in $S$. Let $a\in A$ be nonzero and suppose that $a\notin S$. Then no multiple of $a$ is
in $S$, that is, $(a)\cap S=\varnothing$. By {prf:ref}`thm-prime-disjoint-from-multiplicative-set` there is a prime ideal $\mathfrak{p}$ that
contains $a$ and is disjoint from $S$. It is nonzero, so it contains a prime element. This element is in $S$, a contradiction.
:::

:::{prf:theorem} Prime ideals of height one
:label: thm-ufd-height-one-primes

In a unique factorisation domain every prime ideal of height one is principal. A Noetherian integral domain is a unique factorisation domain
if and only if each of its prime ideals of height one is principal.
:::

:::{prf:proof}
Let $A$ be a unique factorisation domain and $\mathfrak{p}$ a prime ideal of height one. By {prf:ref}`thm-kaplansky-ufd-criterion` it
contains a prime element $p$. The ideals $0\subsetneq(p)\subseteq\mathfrak{p}$ are prime and the height is one, so $\mathfrak{p}=(p)$.

Now let $A$ be Noetherian, and suppose that the prime ideals of height one are principal. Let $\mathfrak{p}$ be a nonzero prime ideal, and let
$a\in\mathfrak{p}$ be nonzero. By {prf:ref}`prop-minimal-primes`(1) $\mathfrak{p}$ contains a prime ideal $\mathfrak{q}$ that is minimal
over $(a)$. Its height is at most one by Krull's principal ideal theorem ({prf:ref}`thm-krull-principal-ideal-theorem`), and it is not
zero, because $0\subsetneq\mathfrak{q}$. So $\mathfrak{q}=(p)$ for some $p$, and $p$ is a prime element in $\mathfrak{p}$. By
{prf:ref}`thm-kaplansky-ufd-criterion` $A$ is a unique factorisation domain.
:::

:::{prf:theorem} Nagata's lemma
:label: thm-nagata-ufd

Let $A$ be an integral domain and $S$ a multiplicative set in $A$ with $0\notin S$.

1. If $A$ is a unique factorisation domain, then so is $S^{-1}A$.
1. Suppose that every element of $S$ is invertible or a product of prime elements, and that $A$ satisfies the ascending chain
   condition for principal ideals, for example that $A$ is Noetherian. If $S^{-1}A$ is a unique factorisation domain, then so is $A$.
:::

:::{prf:proof}
Since $0\notin S$, we may regard $A$ as a subring of $S^{-1}A$, and $S^{-1}A$ as a subring of $K$
({prf:ref}`thm-localisation-universal-property`).

(1) Let $x=a/s$ be nonzero and not invertible in $S^{-1}A$. Then $a$ is nonzero and not invertible, so $a=p_1\cdots p_m$ with prime elements
$p_i$ of $A$. If $(p_i)\cap S\neq\varnothing$, then $p_i$ is invertible in $S^{-1}A$, and otherwise it is a prime element of $S^{-1}A$, by
{prf:ref}`thm-primes-of-a-localisation`. So $x$ is a product of an invertible element and of prime elements, and there is at least one
prime factor, because $x$ is not invertible. So $S^{-1}A$ is a unique factorisation domain by {prf:ref}`thm-ufd-prime-elements`.

(2) By {prf:ref}`thm-ufd-prime-elements` it is enough to show that every irreducible element $a$ of $A$ is prime. If $a$ is divisible by a
prime element $p$, then $a$ is associated with $p$, since $a$ is irreducible, and so $a$ is prime. Now suppose that no prime element of $A$
divides $a$.

We first show that $sx\in(a)$, with $s\in S$ and $x\in A$, implies $x\in(a)$. This is clear if $s$ is invertible. Otherwise
$s=p_1\cdots p_m$ with prime elements $p_i$. Let $sx=ay$. Then $p_1$ divides $ay$ and not $a$, so $p_1$ divides $y$. After cancelling $p_1$, we
have $p_2\cdots p_mx\in(a)$, and we can go on in this way until we get $x\in(a)$. So $aS^{-1}A\cap A=(a)$. In particular $a$ is not
invertible in $S^{-1}A$.

Next we show that $a$ is irreducible in $S^{-1}A$. Let $a=(b/s)(c/t)$ with $b,c\in A$ and $s,t\in S$. Then $sta=bc$. The element $st\in S$ is
invertible or a product of prime elements. Each of these divides $b$ or $c$, and we can cancel them one after the other. So $a=b'c'$, where
$b=b's'$ and $c=c't'$, and $s't'=st$. As $a$ is irreducible, $b'$ or $c'$ is invertible in $A$. The elements $s'$ and $t'$
are invertible in $S^{-1}A$, because they divide $st$. So $b/s$ or $c/t$ is invertible in $S^{-1}A$.

As $S^{-1}A$ is a unique factorisation domain, $a$ is a prime element of it. So $aS^{-1}A$ is a prime ideal, and so is its intersection with
$A$ ({prf:ref}`prop-prime-ideal-quotients`(3)). This is $(a)$, so $a$ is a prime element of $A$.
:::

:::{prf:example} Rings with and without unique factorisation
:label: ex-rings-that-are-not-factorial

1. In $\mathbb{Z}[\sqrt{-5}\,]$ the elements $2$, $3$, $1+\sqrt{-5}$, and $1-\sqrt{-5}$ are irreducible, no two of them are associated, and
   none of them is prime. So $6=2\cdot3=(1+\sqrt{-5})(1-\sqrt{-5})$ has two essentially different factorisations, and $\mathbb{Z}[\sqrt{-5}\,]$ is
   not a unique factorisation domain.
1. Let $k$ be a field, let $n\geq1$, and let $g\in k[Z_1,\dots,Z_n]$ be irreducible. Then
   $$
   k[X,Y,Z_1,\dots,Z_n]/(XY-g)
   $$
   is a unique factorisation domain.
1. Let $k$ be a field. The ring $B=k[X,Y,Z,W]/(XY-ZW)$ is a Noetherian integral domain and not a unique factorisation domain. The classes
   $x$, $y$, $z$, and $w$ of the variables are irreducible and not prime, and $(x,z)$ is a prime ideal of height one that is not principal.
:::

:::{prf:proof}
(1) The norm $N(a+b\sqrt{-5})=a^2+5b^2$ is multiplicative, because it is the product of the number and its complex conjugate. So an element
of norm $1$ is invertible, and conversely an invertible element has norm $1$, so it is $1$ or $-1$. The norms of the four elements are $4$,
$9$, $6$, and $6$. If one of them were a product of two elements that are not invertible, then one factor would have the norm $2$ or $3$. But
$a^2+5b^2$ takes neither of these values. So the four elements are irreducible, and no two of them are associated. If one of them were prime,
it would divide one of the two factors in the other factorisation of $6$, and it would be associated with this irreducible element.

(2) Let $C=k[X,Z_1,\dots,Z_n]$. As a polynomial in $Y$ over $C$, $XY-g$ has degree one. It is primitive, because $X$ is a prime element of
$C$ and does not divide $g$. A polynomial of degree one is irreducible over a field, so $XY-g$ is a prime element of $C[Y]$ by
{prf:ref}`thm-polynomial-rings-over-ufds`(1). So the ring $B$ of (2) is an integral domain. It is Noetherian by
{prf:ref}`cor-noetherian-permanence`(3). Let $x$ and $y$ be the classes of $X$ and $Y$. Then $x\neq0$, since $XY-g$ does not divide $X$,
and
$$
B/(x)\cong k[Y,Z_1,\dots,Z_n]/(g)\cong(k[Z_1,\dots,Z_n]/(g))[Y]
$$
is an integral domain, since $g$ is a prime element. So $x$ is a prime element of $B$. Let $S=\{1,x,x^2,\dots\}$. The homomorphism
$C[Y]\to C_X$ over $C$ that takes $Y$ to $g/X$ takes $XY-g$ to $0$ and $X$ to an invertible element. So it gives a homomorphism
$S^{-1}B\to C_X$. The homomorphism $C_X\to S^{-1}B$ that takes the variables to their classes is its inverse, because $y=g/x$ in $S^{-1}B$; here
$g$ also denotes the class of $g$. So $S^{-1}B\cong C_X$ is a unique factorisation domain, by {prf:ref}`thm-polynomial-rings-over-ufds` and
{prf:ref}`thm-nagata-ufd`(1), and $B$ is one by {prf:ref}`thm-nagata-ufd`(2).

(3) As in (2), with $ZW$ in place of $g$, the polynomial $XY-ZW$ is a prime element, and $B$ is a Noetherian integral domain. As $XY-ZW$ is
homogeneous of degree $2$, $B$ is the direct sum of the subspaces $B_d$ of the classes of the homogeneous polynomials of degree $d$. We have
$B_0=k$, and $x,y,z,w$ is a basis of $B_1$. If the product of two elements $a,b\in B$ is nonzero and in one $B_d$, then the same holds for
$a$ and for $b$, as one sees from the products of their components of highest and of lowest degree. So if $1=ab$, then $a,b\in B_0$, and the
invertible elements of $B$ are the nonzero elements of $k$. If $x=ab$, then $a$ or $b$ is in $B_0$, so it is invertible. So $x$ is
irreducible. The quotient $B/(x)\cong k[Y,Z,W]/(ZW)$ has zero divisors, so $x$ is not prime. For $y$, $z$, and $w$ one argues in the same way.

The ideal $(x,z)$ is prime, because $B/(x,z)\cong k[Y,W]$. A prime ideal that contains $x$ contains $xy=zw$, and so $z$ or $w$. If it is contained
in $(x,z)$, it does not contain $w$, so it is $(x,z)$. So $(x,z)$ is minimal over $(x)$, and it has height one by
{prf:ref}`thm-krull-principal-ideal-theorem`. If it were generated by an element $p$, then $p$ would divide the irreducible elements $x$
and $z$ and would be associated with both. So $x=uz$ with $u\in k$, but $x$ and $z$ are linearly independent.
:::

The polynomial $Z_1Z_2+Z_3^2$ has degree one in $Z_1$ and is primitive over $k[Z_2,Z_3]$, so it is irreducible. By (2)
$k[X,Y,Z_1,Z_2,Z_3]/(XY-Z_1Z_2-Z_3^2)$ is a unique factorisation domain. So the ring of (3) gets unique factorisation if the square of a new
variable is subtracted from the polynomial $XY-ZW$.

% history

Gauss proved in the *Disquisitiones arithmeticae* that a product of two monic polynomials with
rational coefficients cannot have only integer coefficients if some coefficient of the two factors
is not an integer (Article 42, p. 37 of {cite}`Gauss1801`). Cox says that this is what is now
called Gauss's lemma, and describes how Gauss used it for the irreducibility of the polynomial
$X^{p-1}+\cdots+X+1$ for a prime number $p$ (p. 2 of {cite}`Cox2009Eisenstein`). Eisenstein
published the criterion of {prf:ref}`prop-eisenstein-criterion` in 1850, for monic polynomials
with coefficients in $\mathbb{Z}$ or in $\mathbb{Z}[\sqrt{-1}\,]$ and a prime number or a prime
element of the second ring, and applied it to the same polynomial after the substitution $X=Z+1$
(pp. 166–167 of {cite}`Eisenstein1850Lemniscate`). Schönemann had proved in 1846 that, for a prime
number $p$ and an integer $a$, the polynomial $(X-a)^n+pF(X)$ is irreducible modulo $p^2$ if $X-a$
does not divide $F$ modulo $p$. With $a=0$ this contains the criterion for monic polynomials over
$\mathbb{Z}$, and with $a=1$ he applied it to $X^{p-1}+\cdots+X+1$ (§ 61, p. 100 of
{cite}`Schoenemann1846Moduln`). Cox describes the two papers and the complaint of Schönemann that
he had not been mentioned (pp. 9–10 and 16–17 of {cite}`Cox2009Eisenstein`).

Nagata published {prf:ref}`thm-nagata-ufd`(2) for Noetherian rings in 1957 and proved it with
prime ideals of height one (Lemmas 1 and 2, pp. 143–144 of {cite}`Nagata1957Factorization`). With
it he gave a short proof of the known fact that the ring $k[X_1,\dots,X_n]/(X_1^2+\cdots+X_n^2)$
is a unique factorisation domain if $n\geq5$ and $k$ is a field whose characteristic is not $2$. A
step of this proof is a theorem that contains {prf:ref}`ex-rings-that-are-not-factorial`(2)
(Theorem 1, p. 143 of {cite}`Nagata1957Factorization`).

The definitions, the theorem on principal ideal domains, and the results on polynomials follow the
books of Hungerford (Sections III.3 and III.6, pp. 135–141 and 157–165 of {cite}`Hungerford1980`)
and Knapp (Chapter VIII, Sections 4 and 5 of {cite}`Knapp2016a`), with that of Rotman for Gauss's
lemma (Lemmas A-3.131 and A-3.132, pp. 108–109 of {cite}`Rotman2015`) and that of Bandini, Gianni,
and Sbarra for greatest common divisors (Section 1.6, pp. 18–19 of
{cite}`BandiniGianniSbarra2024`). The criterion by prime ideals of height one and Nagata's lemma
are in the book of Matsumura, together with a criterion by least common multiples and chains of
principal ideals (Theorems 20.1, 20.2, and 20.5, pp. 161–164 of {cite}`Matsumura1986`), and in the
Stacks Project (Tags 0AFT and 0AFU of {cite}`StacksProject`).
{prf:ref}`thm-kaplansky-ufd-criterion` is an exercise with hints in the book of Warner (Exercise
37.3, p. 368 of {cite}`Warner1993`). The lecture notes of Clark contain the criterion by greatest
common divisors, Eisenstein's criterion for prime ideals of an integral domain,
{prf:ref}`thm-kaplansky-ufd-criterion`, which they attribute to Kaplansky, and Nagata's lemma
without the assumption that the ring is Noetherian (Chapter 15, pp. 307–322 and 341–343 of
{cite}`Clark2025Commutative`). They have not been refereed.

% formalisation-note

The formalisation links to Mathlib on this page point to files on divisibility, `Mathlib/Algebra/Group/Irreducible/Defs.lean` (by Johannes
Hölzl, Jens Wagemaker, and Yaël Dillies), `Mathlib/Algebra/Prime/Defs.lean`, `Mathlib/Algebra/GroupWithZero/Associated.lean`, and
`Mathlib/Algebra/GCDMonoid/Basic.lean` (by Johannes Hölzl and Jens Wagemaker), `Mathlib/Algebra/Divisibility/Units.lean` (by Jeremy Avigad,
Leonardo de Moura, Floris van Doorn, Amelia Livingston, Yury Kudryashov, Neil Strickland, and Aaron Anderson), `Mathlib/RingTheory/Prime.lean`
(by Chris Hughes), `Mathlib/RingTheory/ChainOfDivisors.lean` (by Anne Baanen and Paul Lezeau), and `Mathlib/RingTheory/Ideal/Maximal.lean` (by
Kenny Lau, Chris Hughes, and Mario Carneiro); on unique factorisation, in the directory `Mathlib/RingTheory/UniqueFactorizationDomain`,
`Defs.lean`, `Basic.lean`, `Ideal.lean`, `Multiplicity.lean`, and `GCDMonoid.lean` (by Johannes Hölzl, Jens Wagemaker, and Aaron Anderson),
and `Kaplansky.lean` (by Riccardo Brasca and Emilie Uthaiwat); `Mathlib/RingTheory/PrincipalIdealDomain.lean` (by Chris Hughes and Morenikeji
Neri); on polynomials, in the directory `Mathlib/RingTheory/Polynomial`, `Content.lean` and `GaussLemma.lean` (by Aaron Anderson),
`Basic.lean` and `UniqueFactorization.lean` (by Kenny Lau), `Eisenstein/Criterion.lean` (by Chris Hughes and Antoine Chambert-Loir), and
`RationalRoot.lean` (by Anne Baanen); and on prime ideals of height one and rings of fractions, `Mathlib/RingTheory/Ideal/UFD.lean` (by Yongle
Hu), `Mathlib/GroupTheory/MonoidLocalization/UniqueFactorization.lean` (by Yongle Hu and Junyan Xu), and
`Mathlib/RingTheory/Localization/NumDen.lean` (by Kenny Lau, Mario Carneiro, Johan Commelin, Amelia Livingston, and Anne Baanen). Mathlib
defines unique factorisation for a commutative monoid with zero in which nonzero elements can be cancelled, `UniqueFactorizationMonoid`:
strict divisibility is well founded, and an element is irreducible if and only if it is prime. For the multiplicative monoid of an integral
domain this is condition (3) of {prf:ref}`thm-ufd-prime-elements`, and the equivalence with (2) and with the definition of this page is proved
in `Basic.lean`. The lemma of {prf:ref}`thm-nagata-ufd`(2) is there for the powers of one prime element of a Noetherian domain; a version for
a general multiplicative set was not found in Mathlib at this commit. The link to Tau Ceti (by the Tau Ceti contributors) points to
`TauCeti/NumberTheory/NumberField/WorkedExamples/SqrtNegFive/ClassNumber.lean`, on the ring $\mathbb{Z}[\sqrt{-5}\,]$.
