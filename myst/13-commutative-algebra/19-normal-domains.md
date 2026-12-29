(sec-normal-domains)=
# Normal domains

An integral domain is normal if it contains every element of its field of fractions that is a root of a monic polynomial with coefficients in the
ring. Unique factorisation domains are normal, and so is the ring $k[X,Y,Z]/(XY-Z^2)$ over a field $k$, which is not a unique factorisation
domain. The ring $k[T^2,T^3]$ is not normal: the quotient $T=T^3/T^2$ is a root of $X^2-T^2$.

This page contains normal rings and their decomposition into normal domains ({prf:ref}`def-normal-ring` and
{prf:ref}`prop-normal-rings`); monic factors of polynomials over a normal domain ({prf:ref}`lem-monic-factors`) and the normality of
polynomial rings ({prf:ref}`prop-normality-of-polynomial-rings`); normality after the adjunction of a square root
({prf:ref}`prop-normality-of-square-root-extensions`) and of rings of invariants ({prf:ref}`prop-subrings-of-normal-domains`); the
criterion for normality in terms of prime ideals of height one ({prf:ref}`thm-normality-and-height-one-primes`) and the description of a
Noetherian normal domain as an intersection of discrete valuation rings ({prf:ref}`cor-intersection-over-height-one-primes`); the
normalisation of an integral domain and its conductor ({prf:ref}`def-normalisation-and-conductor` and
{prf:ref}`prop-normalisation`); the finiteness of integral closures in separable extensions
({prf:ref}`thm-finiteness-of-integral-closure-separable`) and over finitely generated algebras
({prf:ref}`thm-finiteness-of-normalisation`); the set of the prime ideals at which a ring is normal
({prf:ref}`prop-conductor-and-normal-locus`) and the Grauert–Remmert criterion ({prf:ref}`thm-grauert-remmert-criterion`); and
examples ({prf:ref}`ex-normalisation-of-curves-and-surfaces` and {prf:ref}`ex-quadratic-cone`).

**Conventions.** Rings on this page are commutative with $1$, and $k$ is a field. Integral elements, integral closures, and integrally
closed domains are those of {prf:ref}`def-integral-element`. Dimension and height are those of {prf:ref}`def-ring-krull-dimension`
and {prf:ref}`def-height-of-a-prime-ideal`. If $A$ is an integral domain with field of fractions $K$, we regard the localisations $S^{-1}A$ with
$0\notin S$ as subrings of $K$.

(sec-normal-rings)=
## Normal rings

:::{prf:definition} Normal ring
:label: def-normal-ring

A commutative ring $A$ is *normal* if $A_{\mathfrak{p}}$ is an integrally closed domain for every prime ideal $\mathfrak{p}$ of $A$. A
*normal domain* is an integral domain that is a normal ring. By {prf:ref}`prop-integrally-closed-domains`(2) and (3) an integral
domain is normal if and only if it is integrally closed in its field of fractions.
:::

:::{prf:proposition} Decomposition of normal rings
:label: prop-normal-rings

1. Let $A$ be a normal ring. Then $0$ is the only nilpotent element of $A$, and every prime ideal of $A$ contains exactly one minimal prime ideal.
1. Let $A_1,\dots,A_r$ be commutative rings. The ring $A_1\times\dots\times A_r$ is normal if and only if $A_1,\dots,A_r$ are normal.
1. Let $A$ be a Noetherian normal ring, and let $\mathfrak{p}_1,\dots,\mathfrak{p}_r$ be its minimal prime ideals. Then the rings
   $A/\mathfrak{p}_i$ are normal domains, and the canonical homomorphism $A\to A/\mathfrak{p}_1\times\dots\times A/\mathfrak{p}_r$ is an
   isomorphism.
:::

:::{prf:proof}
(1) A nilpotent element of $A$ has the image $0$ in every integral domain $A_{\mathfrak{p}}$, so it is $0$ by
{prf:ref}`prop-local-membership`. The prime ideals of $A$ that are contained in $\mathfrak{p}$ correspond to the prime ideals of
$A_{\mathfrak{p}}$ ({prf:ref}`thm-primes-of-a-localisation`), and the integral domain $A_{\mathfrak{p}}$ has the only minimal prime ideal $0$.

(2) Let $A=A_1\times\dots\times A_r$, and let $e_i$ be the element with the component $1$ at $i$ and $0$ elsewhere. Let $\mathfrak{q}$ be a prime
ideal of $A$. Since $e_1+\dots+e_r=1$ and $e_ie_j=0$ for $i\neq j$, there is exactly one $i$ with $e_i\notin\mathfrak{q}$. So $\mathfrak{q}$ is
the preimage of a prime ideal $\mathfrak{q}_i$ of $A_i$ under the projection $A\to A_i$, and every prime ideal of every $A_i$ gives such a
$\mathfrak{q}$. The kernel of the projection is annihilated by $e_i\notin\mathfrak{q}$. So $A_{\mathfrak{q}}\cong(A_i)_{\mathfrak{q}_i}$, and the
claim follows.

(3) There are only finitely many minimal prime ideals by {prf:ref}`thm-finitely-many-minimal-primes`(2). If
$\mathfrak{p}_i+\mathfrak{p}_j\neq A$ for some $i\neq j$, then a maximal ideal that contains $\mathfrak{p}_i+\mathfrak{p}_j$ contains two minimal
prime ideals, against (1). By (1) and {prf:ref}`prop-minimal-primes`(2) we have $\mathfrak{p}_1\cap\dots\cap\mathfrak{p}_r=0$. So the
homomorphism is an isomorphism by {prf:ref}`thm-chinese-remainder` if $r\geq1$. If $r=0$, then $A=0$, and there is nothing to prove. The rings
$A/\mathfrak{p}_i$ are normal by (2).
:::

For example, the ring $k[X,Y]/(XY)$ has no nilpotent elements except $0$, but it is not normal, because the maximal ideal generated by the
classes of $X$ and $Y$ contains the two minimal prime ideals that these classes generate.

:::{prf:lemma} Monic factors
:label: lem-monic-factors

1. Let $A$ be a subring of an integral domain $B$, and let $C$ be the integral closure of $A$ in $B$. If $g,h\in B[X]$ are monic polynomials
   with $gh\in C[X]$, then $g,h\in C[X]$.
1. Let $A$ be a normal domain with field of fractions $K$, and let $f\in A[X]$ be a monic polynomial. Then all monic polynomials in $K[X]$
   that divide $f$ in $K[X]$ are in $A[X]$, and $f$ is irreducible in $A[X]$ if and only if it is irreducible in $K[X]$.
:::

:::{prf:proof}
(1) Let $E$ be an extension of the field of fractions of $B$ over which $gh$ is a product of linear factors. The roots of $g$ in $E$ are roots of
the monic polynomial $gh$, so they are integral over $C$, and also over $A$ ({prf:ref}`cor-integral-closure-is-a-ring`(3)). The coefficients
of $g$ are sums of products of these roots, up to the sign. So they are integral over $A$ ({prf:ref}`cor-integral-closure-is-a-ring`(2)).
They are in $B$, hence in $C$. The same holds for $h$.

(2) Let $f=gh$ in $K[X]$ with $g$ monic. Then $h$ is monic too, and $g,h\in A[X]$ by (1) with $B=K$ and $C=A$. If $f$ is a product of two
polynomials of positive degree in $K[X]$, then we can take them monic, and $f$ is reducible in $A[X]$. Conversely, let $f=gh$ in $A[X]$, where
$g$ and $h$ are not units of $A[X]$. The leading coefficients of $g$ and $h$ have the product $1$, so they are units of $A$. Therefore $g$ and
$h$ have positive degrees, and $f$ is reducible in $K[X]$. Finally, if $f$ has degree $0$, then $f=1$ is irreducible in neither ring.
:::

:::{prf:proposition} Polynomial rings over normal rings
:label: prop-normality-of-polynomial-rings

Let $n\geq1$.

1. Let $A$ be a subring of an integral domain $B$, and let $C$ be the integral closure of $A$ in $B$. Then $C[X_1,\dots,X_n]$ is the integral
   closure of $A[X_1,\dots,X_n]$ in $B[X_1,\dots,X_n]$.
1. An integral domain $A$ is normal if and only if $A[X_1,\dots,X_n]$ is normal.
1. If $A$ is a normal ring, then $A[X_1,\dots,X_n]$ is a normal ring.
:::

:::{prf:proof}
(1) By induction it is enough to treat the case $n=1$. The elements of $C$ and $X$ are integral over $A[X]$, so $C[X]$ is integral over $A[X]$ by
{prf:ref}`cor-integral-closure-is-a-ring`(2). Conversely let $f\in B[X]$ be integral over $A[X]$, and let
$$
f^m+g_1f^{m-1}+\dots+g_m=0,\qquad m\geq1,\quad g_1,\dots,g_m\in A[X].
$$
Put $G(Y)=Y^m+g_1Y^{m-1}+\dots+g_m$, a polynomial in $Y$ with coefficients in $A[X]$. Let $r\geq1$ be an integer that is greater than the degrees
of $f,g_1,\dots,g_m$. The element $X^r-f$ of $B[X]$ divides $G(X^r)-G(f)=G(X^r)$. So there is an $h\in B[X]$ with
$$
(X^r-f)h=G(X^r)=X^{rm}+g_1X^{r(m-1)}+\dots+g_m .
$$
For $i\geq1$ the degree of $g_iX^{r(m-i)}$ is less than $r+r(m-i)\leq rm$. So $G(X^r)$ is a monic polynomial in $A[X]$. The polynomial $X^r-f$ is
monic by the choice of $r$, and therefore $h$ is monic. By {prf:ref}`lem-monic-factors`(1) we have $X^r-f\in C[X]$, and hence $f\in C[X]$.

(2) Let $K$ be the field of fractions of $A$. Let $A$ be normal. By (1) the ring $A[X_1,\dots,X_n]$ is integrally closed in $K[X_1,\dots,X_n]$.
The latter ring is a unique factorisation domain ({prf:ref}`thm-polynomial-rings-over-ufds`), so it is integrally closed in the common field
of fractions $K(X_1,\dots,X_n)$ of both rings by {prf:ref}`prop-integrally-closed-domains`(1). An element of $K(X_1,\dots,X_n)$ that is
integral over $A[X_1,\dots,X_n]$ is therefore in $K[X_1,\dots,X_n]$ and then in $A[X_1,\dots,X_n]$. Conversely, let $A[X_1,\dots,X_n]$ be normal.
An element of $K$ that is integral over $A$ is in $K\cap A[X_1,\dots,X_n]=A$.

(3) Let $P=A[X_1,\dots,X_n]$, let $\mathfrak{Q}$ be a prime ideal of $P$, and let $\mathfrak{q}=\mathfrak{Q}\cap A$. The elements of
$A\setminus\mathfrak{q}$ are not in $\mathfrak{Q}$, so $P_{\mathfrak{Q}}$ is a localisation of $A_{\mathfrak{q}}[X_1,\dots,X_n]$ at a prime
ideal. The latter ring is a normal domain by (2), so $P_{\mathfrak{Q}}$ is an integrally closed domain by
{prf:ref}`prop-integrally-closed-domains`(2).
:::

:::{prf:proposition} Adjunction of a square root
:label: prop-normality-of-square-root-extensions

Let $A$ be a unique factorisation domain in which $2$ is a unit, and let $f\in A$ be an element that is not the square of an element of $A$ and
not divisible by the square of a prime element. Then $A[Z]/(Z^2-f)$ is a normal domain. It is the integral closure of $A$ in a quadratic
extension of the field of fractions of $A$.
:::

:::{prf:proof}
Let $K$ be the field of fractions of $A$. An element of $K$ whose square is $f$ is integral over $A$, so it is in $A$ by
{prf:ref}`prop-integrally-closed-domains`(1). So $f$ is not a square in $K$, the polynomial $Z^2-f$ is irreducible in $K[Z]$, and
$L=K[Z]/(Z^2-f)$ is a field with the basis $1,z$ over $K$, where $z$ is the class of $Z$. The ring $B=A[Z]/(Z^2-f)$ is a free $A$-module with the
basis $1,Z$. So we can regard it as the subring $A+Az$ of $L$. Its field of fractions is $L$, and it is integral over $A$.

Let $x=a+bz$ with $a,b\in K$ be integral over $A$. We show that $a,b\in A$. If $b=0$, then $x=a\in A$, since $A$ is integrally closed. Let
$b\neq0$. The minimal polynomial of $x$ over $K$ is $X^2-2aX+a^2-b^2f$. By {prf:ref}`prop-integral-minimal-polynomial`(1) we have
$2a\in A$ and $a^2-b^2f\in A$. So $a\in A$, because $2$ is a unit, and $b^2f\in A$. Write $b=c/d$ with $c,d\in A$ that have no common prime
divisor. Then $d^2$ divides $c^2f$. If a prime element $p$ divided $d$, then $p^2$ would divide $c^2f$, and it would divide $f$ because $p$ does
not divide $c$; this is excluded. So $d$ is a unit, and $b\in A$. Hence $B$ is the integral closure of $A$ in $L$. By
{prf:ref}`cor-integral-closure-is-a-ring`(3) it is integrally closed in $L$.
:::

For instance, let $\operatorname{char}(k)\neq2$, and let $f\in k[X]$ be a polynomial of positive degree without multiple factors. Then
$k[X,Y]/(Y^2-f)$ is a normal domain. Its dimension is $1$, so it is a Dedekind domain ({prf:ref}`def-dedekind-domain`).

:::{prf:proposition} Subrings of normal domains
:label: prop-subrings-of-normal-domains

Let $B$ be a normal domain, and let $A$ be a subring of $B$ with field of fractions $K$, a subfield of the field of fractions of $B$.

1. If $B\cap K=A$, then $A$ is normal.
1. If $aB\cap A=aA$ for all $a\in A$, then $B\cap K=A$. This holds in particular if $B=A\oplus M$ for a sub-$A$-module $M$ of $B$.
1. If $A=B^G$ is the ring of the invariants of a group $G$ of automorphisms of the ring $B$, then $B\cap K=A$. So $B^G$ is normal.
:::

:::{prf:proof}
(1) An element of $K$ that is integral over $A$ is integral over $B$, so it is in $B\cap K=A$.

(2) Let $b\in B\cap K$, and write $b=c/a$ with $a,c\in A$ and $a\neq0$. Then $c=ab\in aB\cap A=aA$, so $b\in A$. Let $B=A\oplus M$, let $a\in A$,
and let $ab\in A$ with $b=b_0+m$, where $b_0\in A$ and $m\in M$. Then $ab-ab_0=am$ is in $A\cap M=0$. So $ab=ab_0\in aA$.

(3) Let $b=c/a$ be in $B\cap K$ with $a,c\in B^G$ and $a\neq0$. For $\sigma\in G$ we have $a\sigma(b)=\sigma(ab)=\sigma(c)=c=ab$, and hence
$\sigma(b)=b$.
:::

(sec-normality-and-height-one)=
## Prime ideals of height one

The next theorem says that the normality of a Noetherian integral domain is visible at the prime ideals of height one, as soon as principal
ideals have no associated prime ideals of greater height. In dimension one the second condition always holds, and the theorem reduces to the
description of Dedekind domains by their localisations ({prf:ref}`thm-dedekind-localisation`).

:::{prf:theorem} Normality and prime ideals of height one
:label: thm-normality-and-height-one-primes

Let $A$ be a Noetherian integral domain. The following are equivalent.

1. $A$ is normal.
1. For every nonzero $a\in A$ and every prime ideal $\mathfrak{p}$ that is associated to $A/aA$, the ideal $\mathfrak{p}A_{\mathfrak{p}}$ is
   generated by one element.
1. For every prime ideal $\mathfrak{p}$ of height one, $A_{\mathfrak{p}}$ is a discrete valuation ring, and for every nonzero $a\in A$ all
   prime ideals that are associated to $A/aA$ have height one.
:::

:::{prf:proof}
Let $K$ be the field of fractions of $A$.

(1)$\Rightarrow$(2). Let $\mathfrak{p}=\{c\in A:cb\in aA\}$ with $a,b\in A$ and $a\neq0$. Let $\mathfrak{m}=\mathfrak{p}A_{\mathfrak{p}}$ be the
maximal ideal of $A_{\mathfrak{p}}$. Put $x=b/a\in K$. Then $x\mathfrak{p}\subseteq A$, and so $x\mathfrak{m}\subseteq A_{\mathfrak{p}}$. We have
$x\notin A_{\mathfrak{p}}$: otherwise $sx\in A$ for some $s\in A\setminus\mathfrak{p}$, so that $sb\in aA$ and $s\in\mathfrak{p}$. The set
$x\mathfrak{m}$ is an ideal of $A_{\mathfrak{p}}$. Suppose that $x\mathfrak{m}\subseteq\mathfrak{m}$. Then $\mathfrak{m}$ is a module over
$A_{\mathfrak{p}}[x]\subseteq K$. It is finitely generated over $A_{\mathfrak{p}}$, and it is faithful, since it contains $a\neq0$. By
{prf:ref}`thm-integral-finite-criterion` the element $x$ is integral over $A_{\mathfrak{p}}$, and so $x\in A_{\mathfrak{p}}$, a contradiction.
Therefore $x\mathfrak{m}=A_{\mathfrak{p}}$. So $x^{-1}\in\mathfrak{m}$ and $\mathfrak{m}=x^{-1}A_{\mathfrak{p}}$.

(2)$\Rightarrow$(3). Let $\mathfrak{p}$ be associated to $A/aA$ with $a\neq0$. Then $a\in\mathfrak{p}$, so $\mathfrak{p}A_{\mathfrak{p}}\neq0$.
This ideal is generated by one element. By {prf:ref}`thm-discrete-valuation-rings` the ring $A_{\mathfrak{p}}$ is a discrete valuation ring,
and it has only one nonzero prime ideal. So $\mathfrak{p}$ has height one. Conversely, let $\mathfrak{p}$ be a prime ideal of height one, and let
$a\in\mathfrak{p}$ be nonzero. Then $\mathfrak{p}$ is minimal over $aA$, so it is associated to $A/aA$ by
{prf:ref}`prop-minimal-primes-are-associated`, and $A_{\mathfrak{p}}$ is a discrete valuation ring by what we have proved.

(3)$\Rightarrow$(1). We first show that an element $x\in K$ with $x\in A_{\mathfrak{p}}$ for all prime ideals $\mathfrak{p}$ of height one is in
$A$. Let $x=b/a$ with $a,b\in A$ and $a\neq0$, and suppose that $b\notin aA$. By {prf:ref}`prop-associated-primes`(1) and (3) the
submodule of $A/aA$ that is generated by the class of $b$ has an associated prime ideal $\mathfrak{p}$, which is also associated to $A/aA$. So
$\mathfrak{p}$ has height one, and $\mathfrak{p}=\{c\in A:ceb\in aA\}$ for some $e\in A$. Since $x\in A_{\mathfrak{p}}$, there is an
$s\in A\setminus\mathfrak{p}$ with $sx\in A$, that is, $sb\in aA$. Then $seb\in aA$ and $s\in\mathfrak{p}$, a contradiction.

Now let $x\in K$ be integral over $A$. For every prime ideal $\mathfrak{p}$ of height one, $x$ is integral over the discrete valuation ring
$A_{\mathfrak{p}}$, which is integrally closed ({prf:ref}`thm-discrete-valuation-rings`). So $x\in A_{\mathfrak{p}}$ for all these
$\mathfrak{p}$, and $x\in A$.
:::

:::{prf:corollary} Intersection of the localisations at prime ideals of height one
:label: cor-intersection-over-height-one-primes

Let $A$ be a Noetherian normal domain with field of fractions $K$.

1. We have $A=\bigcap_{\mathfrak{p}}A_{\mathfrak{p}}$, where $\mathfrak{p}$ runs through the prime ideals of height one. The rings
   $A_{\mathfrak{p}}$ are discrete valuation rings. If $A=K$, then there are no such $\mathfrak{p}$, and the intersection is $K$.
1. Let $I$ be an ideal of $A$ that is not contained in a prime ideal of height one, and let $x\in K$. If $I^nx\subseteq A$ for some $n\geq0$,
   then $x\in A$.
:::

:::{prf:proof}
(1) This was shown in the proof of (3)$\Rightarrow$(1) in {prf:ref}`thm-normality-and-height-one-primes`, and condition (3) holds.

(2) Let $\mathfrak{p}$ be a prime ideal of height one, and choose $s\in I\setminus\mathfrak{p}$. Then $s^nx\in A$ and $s^n\notin\mathfrak{p}$, so
$x\in A_{\mathfrak{p}}$. By (1) we have $x\in A$.
:::

Part (2) has a geometric meaning. A function on the spectrum of $A$ that is defined outside a closed subset, all of whose points correspond to
prime ideals of height at least two, extends to the whole spectrum.

(sec-normalisation)=
## Normalisation

:::{prf:definition} Normalisation and conductor
:label: def-normalisation-and-conductor

Let $A$ be an integral domain with field of fractions $K$. The *normalisation* $\overline{A}$ of $A$ is the integral closure of $A$ in $K$.
The *conductor* of $A$ is the set $\mathfrak{c}=\{a\in A:a\overline{A}\subseteq A\}$.
:::

:::{prf:proposition} Properties of the normalisation
:label: prop-normalisation

Let $A$ be an integral domain with field of fractions $K$ and normalisation $\overline{A}$.

1. The ring $\overline{A}$ is a normal domain with field of fractions $K$. It is integral over $A$, and $\dim\overline{A}=\dim A$. Moreover
   $A$ is normal if and only if $\overline{A}=A$.
1. If $S$ is a multiplicative set in $A$ with $0\notin S$, then $S^{-1}\overline{A}$ is the normalisation of $S^{-1}A$.
1. Let $\varphi\colon A\to B$ be an injective homomorphism into a normal domain $B$. Then there is a unique homomorphism $\overline{A}\to B$
   that extends $\varphi$, and it is injective.
:::

:::{prf:proof}
(1) By {prf:ref}`cor-integral-closure-is-a-ring` the set $\overline{A}$ is a subring of $K$ that contains $A$, and it is integrally closed
in $K$. Its field of fractions is $K$. The dimensions agree by {prf:ref}`cor-integral-chains`.

(2) This is {prf:ref}`prop-integral-quotients-fractions`(2), since $S^{-1}K=K$.

(3) Let $L$ be the field of fractions of $B$. Since $\varphi$ is injective, it extends to a homomorphism $\psi\colon K\to L$ of fields. If
$x\in\overline{A}$, then $\psi(x)$ is integral over $\varphi(A)$, hence over $B$, and so $\psi(x)\in B$. So $\psi$ restricts to an injective
homomorphism $\overline{A}\to B$. Let $\psi'\colon\overline{A}\to B$ be an arbitrary homomorphism that extends $\varphi$, and let
$x=c/a\in\overline{A}$ with $a,c\in A$ and $a\neq0$. Then $\varphi(a)\psi'(x)=\varphi(c)$ and $\varphi(a)\neq0$. So
$\psi'(x)=\varphi(c)/\varphi(a)=\psi(x)$.
:::

The normalisation need not be a finitely generated module over $A$, even if $A$ is Noetherian. The next two theorems give the cases that are used
most often.

:::{prf:theorem} Integral closure in a separable extension
:label: thm-finiteness-of-integral-closure-separable

Let $A$ be a normal domain with field of fractions $K$, let $L/K$ be a finite separable extension of degree $n$, and let $B$ be the integral
closure of $A$ in $L$.

1. There is an element $\theta\in B$ with $L=K(\theta)$. Let $\theta_1,\dots,\theta_n$ be the roots of the minimal polynomial of $\theta$ over
   $K$ in a splitting field, and let $d=\prod_{i<j}(\theta_i-\theta_j)^2$. Then $d$ is a nonzero element of $A$, and
   $$
   dB\subseteq A[\theta]=A+A\theta+\dots+A\theta^{n-1}.
   $$
1. If $A$ is Noetherian, then $B$ is a finitely generated $A$-module and a Noetherian normal domain.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-primitive-element` there is an element $\eta$ with $L=K(\eta)$. Multiplying an equation
$\eta^m+c_1\eta^{m-1}+\dots+c_m=0$ with $c_i\in K$ by $a^m$, where $a\in A$ is a nonzero common denominator of the $c_i$, we see that
$\theta=a\eta$ is integral over $A$. Also $L=K(\theta)$. The minimal polynomial $h$ of $\theta$ has coefficients in $A$ by
{prf:ref}`prop-integral-minimal-polynomial`(1), and it has degree $n$. So $A[\theta]=A+A\theta+\dots+A\theta^{n-1}$.

Let $E$ be a splitting field of $h$ over $K$. Since $h$ is separable, the roots $\theta_1,\dots,\theta_n$ are different, and $d\neq0$. The
extension $E/K$ is Galois by {prf:ref}`thm-galois-characterisations`(2), and the automorphisms of $E$ over $K$ permute the $\theta_i$. So they
fix $d$, and $d\in K$. The $\theta_i$ are integral over $A$, so $d$ is integral over $A$, and $d\in A$.

For every $i$ there is a homomorphism $\sigma_i\colon L\to E$ over $K$ with $\sigma_i(\theta)=\theta_i$
({prf:ref}`thm-simple-algebraic-extension`). Let $b\in B$, and write $b=c_0+c_1\theta+\dots+c_{n-1}\theta^{n-1}$ with $c_j\in K$. Then
$$
\sigma_i(b)=\sum_{j=0}^{n-1}c_j\theta_i^j\qquad(i=1,\dots,n).
$$
This is a system of linear equations for $c_0,\dots,c_{n-1}$. By {prf:ref}`prop-vandermonde-determinant` the determinant $\delta$ of the
matrix $(\theta_i^j)$ is the product of the differences $\theta_j-\theta_i$ with $i<j$. So $\delta^2=d$. By Cramer's rule
({prf:ref}`thm-cramers-rule`) $\delta c_j$ is the determinant of a matrix whose entries are powers of the $\theta_i$ and the elements
$\sigma_i(b)$. All of them are integral over $A$, so $\delta c_j$ is integral over $A$, and $dc_j=\delta\cdot\delta c_j$ is integral over $A$ as
well. Since $dc_j\in K$, we have $dc_j\in A$. Hence $db\in A[\theta]$.

(2) By (1) the $A$-module $B\cong dB$ is isomorphic to a submodule of the finitely generated $A$-module $A[\theta]$, so it is finitely generated
by {prf:ref}`prop-chain-conditions`(1) and (4). By {prf:ref}`cor-noetherian-permanence`(3) the ring $B$ is Noetherian. It is
integrally closed in $L$ by {prf:ref}`cor-integral-closure-is-a-ring`(3), and $L$ is its field of fractions, since every element of $L$
becomes integral over $A$ after multiplication by a nonzero element of $A$, as in (1).
:::

:::{prf:theorem} Finiteness of the normalisation
:label: thm-finiteness-of-normalisation

Let $A$ be a finitely generated $k$-algebra that is an integral domain, let $K$ be its field of fractions, and let $L$ be a finite extension of
$K$. Then the integral closure $B$ of $A$ in $L$ is a finitely generated $A$-module. So $B$ is a finitely generated $k$-algebra and a normal
domain with $\dim B=\dim A$. In particular this holds for the normalisation of $A$.
:::

:::{prf:proof}
By {prf:ref}`thm-noether-normalisation` there are algebraically independent elements $y_1,\dots,y_d$ of $A$ over $k$ such that $A$ is a
finitely generated module over $P=k[y_1,\dots,y_d]$. Let $Q=k(y_1,\dots,y_d)$ be the field of fractions of $P$. The ring $A$ is integral over
$P$. So $K$ is generated over $Q$ by finitely many algebraic elements, and $K$ and $L$ are finite extensions of $Q$. By
{prf:ref}`cor-integral-closure-is-a-ring`(3) the ring $B$ is the integral closure of $P$ in $L$. It is enough to show that $B$ is a finitely
generated $P$-module. The ring $P$ is Noetherian and a unique factorisation domain, so it is a Noetherian normal domain. If $L/Q$ is separable,
then the claim is {prf:ref}`thm-finiteness-of-integral-closure-separable`(2). This covers the case of characteristic $0$.

Let $p>0$ be the characteristic of $k$. Let $L=Q(e_1,\dots,e_s)$ with $s\geq1$, and let $\Omega$ be an algebraic closure of $L$. By
{prf:ref}`prop-separable-polynomials`(3) there is for every $j$ a power $q_j$ of $p$ such that $e_j^{q_j}$ is separable over $Q$. Let $q$
be the largest of the $q_j$. Then $e_j^q$ is a power of $e_j^{q_j}$, so it is separable over $Q$ too ({prf:ref}`thm-separable-generation`(1)).
Let $h_j\in Q[X]$ be its minimal polynomial.

The coefficients of the polynomials $h_j$ are quotients of polynomials in $y_1,\dots,y_d$ with coefficients in $k$. Let $k'\subseteq\Omega$ be
the extension of $k$ that is generated by the $q$-th roots of all the coefficients in $k$ that occur in the numerators and denominators. It is a
finite extension of $k$, and $a^q\in k$ for all $a\in k'$, because $a\mapsto a^q$ is a homomorphism. Let $z_i\in\Omega$ be the element with
$z_i^q=y_i$. The elements $z_1,\dots,z_d$ are algebraically independent over $k'$. Indeed let $\sum_ma_mz^m=0$ be a relation with $a_m\in k'$,
where $m$ runs through a finite set of multi-indices. Then $\sum_ma_m^qy^m=0$, so all $a_m^q$ are $0$, and so are the $a_m$. Hence
$P'=k'[z_1,\dots,z_d]$ is a polynomial ring over a field, and like $P$ it is a Noetherian normal domain. Let $Q'=k'(z_1,\dots,z_d)\supseteq Q$ be
its field of fractions.

For $a_m\in k$ with $q$-th roots $a_m'\in k'$ we have $\sum_ma_my^m=\bigl(\sum_ma_m'z^m\bigr)^q$. So all coefficients of $h_j$ are $q$-th powers
of elements of $Q'$. Let $h_j'\in Q'[X]$ be the monic polynomial whose coefficients are these $q$-th roots. Then $h_j(X^q)=h_j'(X)^q$, and
therefore $h_j'(e_j)^q=h_j(e_j^q)=0$ and $h_j'(e_j)=0$. The polynomial $h_j'$ has no multiple root in $\Omega$: from $h_j'=(X-\beta)^2g$ with
$g\in\Omega[X]$ we would get $h_j=(X-\beta^q)^2g_1$, where $g_1$ arises from $g$ by taking the $q$-th powers of the coefficients, but $h_j$ is
separable. So $e_j$ is separable over $Q'$. By {prf:ref}`thm-separable-generation`(1) the field $L'=Q'(e_1,\dots,e_s)$ is a finite separable
extension of $Q'$.

By {prf:ref}`thm-finiteness-of-integral-closure-separable`(2) the integral closure $B'$ of $P'$ in $L'$ is a finitely generated $P'$-module.
The ring $P'$ is a finitely generated $P$-module: it is generated by the products $cz_1^{i_1}\cdots z_d^{i_d}$, where $c$ runs through a basis of
$k'$ over $k$ and $0\leq i_1,\dots,i_d<q$. So $B'$ is a finitely generated $P$-module. We have $L=Q(e_1,\dots,e_s)\subseteq L'$, and the elements
of $B$ are integral over $P\subseteq P'$. So $B$ is a submodule of $B'$, and it is finitely generated because $P$ is Noetherian.

Generators of the $A$-module $B$ together with generators of the $k$-algebra $A$ generate the $k$-algebra $B$. The ring $B$ is integrally closed
in $L$ ({prf:ref}`cor-integral-closure-is-a-ring`(3)). Every element of $L$ is algebraic over $K$, so it is in $B$ after multiplication by a
nonzero element of $A$, and $L$ is the field of fractions of $B$. So $B$ is a normal domain. The dimensions agree by
{prf:ref}`cor-integral-chains`.
:::

(sec-conductor-and-normal-locus)=
## Conductor and normal locus

:::{prf:proposition} Conductor and normal locus
:label: prop-conductor-and-normal-locus

Let $A$ be an integral domain with normalisation $\overline{A}$ and conductor $\mathfrak{c}$.

1. $\mathfrak{c}$ is an ideal of $\overline{A}$ that is contained in $A$, and it contains all ideals of $\overline{A}$ that are contained in $A$.
1. If $\overline{A}$ is a finitely generated $A$-module, then $\mathfrak{c}\neq0$, and for every prime ideal $\mathfrak{p}$ of $A$ the ring
   $A_{\mathfrak{p}}$ is normal if and only if $\mathfrak{c}\not\subseteq\mathfrak{p}$. So the prime ideals $\mathfrak{p}$ for which
   $A_{\mathfrak{p}}$ is normal form a nonempty open subset of the spectrum of $A$.
1. If $A$ is Noetherian and $\mathfrak{c}\neq0$, then $\overline{A}$ is a finitely generated $A$-module.
:::

:::{prf:proof}
(1) Let $a\in\mathfrak{c}$ and $b\in\overline{A}$. Then $ab\in A$ and $ab\overline{A}\subseteq a\overline{A}\subseteq A$, so $ab\in\mathfrak{c}$.
Sums of elements of $\mathfrak{c}$ are in $\mathfrak{c}$. If $J$ is an ideal of $\overline{A}$ with $J\subseteq A$ and $a\in J$, then
$a\overline{A}\subseteq J\subseteq A$, so $a\in\mathfrak{c}$.

(2) Let $\overline{A}=Ab_1+\dots+Ab_r$. A nonzero common denominator of $b_1,\dots,b_r$ is in $\mathfrak{c}$. By
{prf:ref}`prop-normalisation` the ring $A_{\mathfrak{p}}$ is normal if and only if it contains $\overline{A}$. If there is an
$s\in\mathfrak{c}\setminus\mathfrak{p}$, then $\overline{A}\subseteq s^{-1}A\subseteq A_{\mathfrak{p}}$. Conversely, if
$\overline{A}\subseteq A_{\mathfrak{p}}$, then there are $s_i\in A\setminus\mathfrak{p}$ with $s_ib_i\in A$, and $s_1\cdots s_r$ is in
$\mathfrak{c}$ but not in $\mathfrak{p}$. The prime ideals that do not contain $\mathfrak{c}$ form an open set, which contains the ideal $0$.

(3) Let $s\in\mathfrak{c}$ be nonzero. Then $\overline{A}$ is contained in the $A$-module $s^{-1}A\cong A$, which is Noetherian.
:::

By {prf:ref}`thm-finiteness-of-normalisation` the hypothesis of part (2) holds for finitely generated algebras over a field. The next theorem
tests normality with one ideal, without knowledge of the normalisation.

:::{prf:theorem} Grauert–Remmert criterion
:label: thm-grauert-remmert-criterion

Let $A$ be a Noetherian integral domain with field of fractions $K$ and normalisation $\overline{A}$, and let $J\neq0$ be an ideal of $A$ with
$\sqrt{J}=J$ that is contained in every prime ideal $\mathfrak{p}$ of $A$ for which $A_{\mathfrak{p}}$ is not normal. Then
$$
A\subseteq\{x\in K:xJ\subseteq J\}\subseteq\overline{A},
$$
and $A$ is normal if and only if $\{x\in K:xJ\subseteq J\}=A$.
:::

:::{prf:proof}
Let $R=\{x\in K:xJ\subseteq J\}$. Clearly $A\subseteq R$. If $x\in R$, then $J$ is a module over $A[x]$. It is finitely generated over $A$, and
it is faithful because it contains a nonzero element of the field $K$. So $x$ is integral over $A$ by
{prf:ref}`thm-integral-finite-criterion`. This proves the inclusions. If $A$ is normal, then $\overline{A}=A$ and $R=A$.

Suppose that $A$ is not normal, and let $x\in\overline{A}\setminus A$. Let $I=\{a\in A:ax\in A\}$. If $\mathfrak{p}$ is a prime ideal that does
not contain $J$, then $A_{\mathfrak{p}}$ is normal, so $x\in A_{\mathfrak{p}}$, and $\mathfrak{p}$ does not contain $I$. Therefore every prime
ideal that contains $I$ contains $J$, and $J\subseteq\sqrt{I}$ by {prf:ref}`thm-radical-intersection-of-primes`. By
{prf:ref}`prop-power-of-the-radical` there is an $m\geq1$ with $J^m\subseteq I$, that is, $J^mx\subseteq A$. We take the smallest such
$m$. Since $J^0x=Ax\not\subseteq A$, there is in all cases an element $c\in J^{m-1}$ with $y=cx\notin A$. We have $yJ\subseteq J^mx\subseteq A$,
and $y\in\overline{A}$.

We claim that $yJ\subseteq J$. Let $a\in J$. Let $y^n+c_1y^{n-1}+\dots+c_n=0$ with $n\geq1$ and $c_i\in A$. Multiplying by $a^n$, we get
$$
(ay)^n=-\bigl(c_1a(ay)^{n-1}+c_2a^2(ay)^{n-2}+\dots+c_na^n\bigr).
$$
Here $ay\in A$, so the right side is in $J$. Hence $ay\in\sqrt{J}=J$. So $y\in R\setminus A$.
:::

(sec-examples-of-normalisations)=
## Examples

:::{prf:example} Two plane cubics and the Whitney umbrella
:label: ex-normalisation-of-curves-and-surfaces

In all three cases the normalisation is a polynomial ring, which is a normal domain by {prf:ref}`prop-integrally-closed-domains`(1), and
$\mathfrak{c}$ is the conductor.

(1) *The cuspidal cubic.* Let $A=k[T^2,T^3]\cong k[X,Y]/(Y^2-X^3)$. The element $T=T^3/T^2$ is integral over $A$, so $\overline{A}=k[T]$.
The ring $A$ consists of the polynomials without a term of degree one. So $T^2k[T]\subseteq A$. If $f$ and $Tf$ are in $A$, then $f$ has no term
of degree one and no constant term. Hence $\mathfrak{c}=T^2k[T]$. This is the maximal ideal of $A$ that is generated by $T^2$ and $T^3$, and it
is the only prime ideal $\mathfrak{p}$ for which $A_{\mathfrak{p}}$ is not normal.

(2) *The nodal cubic.* Let $\operatorname{char}(k)\neq2$, and let $A=k[x,y]\subseteq k[T]$ with $x=T^2-1$ and $y=Tx$. Then $y^2=x^2(x+1)$.
The ring $k[X,Y]/(Y^2-X^2(X+1))$ is a free $k[X]$-module with the basis $1,Y$. It is isomorphic to $A$, because $1$ and $Tx$ are linearly
independent over $k[x]=k[T^2]$. The element $T=y/x$ is integral over $A$, since $T^2=x+1$. So $\overline{A}=k[T]$. From $k[T]=k[x]+Tk[x]$ we get
$xk[T]=xk[x]+yk[x]$ and $A=k+xk[T]$. So $A$ consists of the polynomials $f$ with $f(1)=f(-1)$. If $f$ and $Tf$ are in $A$, then $f(1)=f(-1)=0$.
Hence $\mathfrak{c}=(T^2-1)k[T]$, the maximal ideal of $A$ that is generated by $x$ and $y$. Here $A/\mathfrak{c}\cong k$ and
$\overline{A}/\mathfrak{c}\cong k\times k$: two maximal ideals of $\overline{A}$ lie over the singular point of the curve.

(3) *The Whitney umbrella.* Let $A=k[x,y,z]\subseteq k[S,T]$ with $x=ST$, $y=S$, and $z=T^2$. As in (2) we see that
$A\cong k[X,Y,Z]/(X^2-Y^2Z)$, and that $A$ consists of the polynomials $g+Th$ with $g\in k[S,T^2]$ and $h\in Sk[S,T^2]$. The element $T=x/y$ is
integral over $A$, since $T^2=z$. So $\overline{A}=k[S,T]$. If $f=g+Th$ and $Tf=T^2h+Tg$ are in $A$, then $S$ divides $h$ and $g$. Hence
$\mathfrak{c}=Sk[S,T]$, and this is the ideal of $A$ that is generated by $x$ and $y$. So $A_{\mathfrak{p}}$ is not normal exactly for the prime
ideals $\mathfrak{p}$ that contain $\mathfrak{c}$, and $A/\mathfrak{c}\cong k[Z]$ has dimension one: the surface is not normal along the line
$x=y=0$. The inclusion $A/\mathfrak{c}\to\overline{A}/\mathfrak{c}$ is the inclusion $k[T^2]\to k[T]$.
:::

:::{prf:example} The quadratic cone
:label: ex-quadratic-cone

The ring $A=k[X,Y,Z]/(XY-Z^2)$ is a normal domain, but it is not a unique factorisation domain. It is a free $k[X,Y]$-module with the basis
$1,Z$. So the homomorphism $A\to k[U,V]$ with $X\mapsto U^2$, $Y\mapsto V^2$, and $Z\mapsto UV$ is injective, because $1$ and $UV$ are linearly
independent over $k[U^2,V^2]$. Its image is the ring $A'$ of the polynomials in which only monomials of even degree occur. The polynomials with
only monomials of odd degree form an $A'$-module $M$, and $k[U,V]=A'\oplus M$. So $A'$ is normal by
{prf:ref}`prop-subrings-of-normal-domains`. If the characteristic of $k$ is not $2$, then $A'$ is the ring of the invariants of the
automorphism with $U\mapsto-U$ and $V\mapsto-V$.

The element $U^2$ is irreducible in $A'$: in $k[U,V]$ its only divisors are the products of $1$, $U$, and $U^2$ with nonzero constants, and
$U\notin A'$. It divides $(UV)^2=U^2V^2$ in $A'$ but not $UV$, so it does not generate a prime ideal. So $A'$ is not a unique factorisation
domain.

The ideal $\mathfrak{p}$ of $A$ that is generated by the classes $x$ and $z$ of $X$ and $Z$ is a prime ideal with $A/\mathfrak{p}\cong k[Y]$, and
it has height one by {prf:ref}`thm-krull-principal-ideal-theorem`, because it is minimal over $xA$: a prime ideal that contains $x$ contains
$z^2=xy$ and $z$. The discrete valuation ring $A_{\mathfrak{p}}$ has the maximal ideal $zA_{\mathfrak{p}}$, since $x=z^2/y$. So $x$ has the value
$2$ for the corresponding valuation.
:::

% history

The word *normal* is used in different ways. Matsumura calls a ring normal if all its
localisations at prime ideals are integrally closed domains, and he refers to Serre and
Grothendieck for this usage (p. 64 of {cite}`Matsumura1986`). The definition of an integrally
closed domain and its history are on [](#sec-integral-extensions).

{prf:ref}`thm-normality-and-height-one-primes` is the case of integral domains of a theorem that
is named after Serre: a Noetherian ring is normal if and only if it satisfies the condition
$(R_1)$ on prime ideals of height at most one and the condition $(S_2)$ on depth (Theorem 23.8,
pp. 183–184 of {cite}`Matsumura1986`). For integral domains the condition $(S_2)$ means that the
prime ideals associated to nonzero principal ideals have height one (p. 183 of
{cite}`Matsumura1986`).

The proof that integral closures in separable extensions are finitely generated uses the trace in
the books of Atiyah and Macdonald and of Liu (Proposition 5.17, p. 64 of
{cite}`AtiyahMacdonald1969`; Proposition 4.1.25, p. 121 of {cite}`Liu2002`). The proof on this
page, with the determinant of Vandermonde, follows the book of Greuel and Pfister (Lemma 3.5.12,
pp. 241–242 of {cite}`GreuelPfister2008`). The reduction of the general case to separable
extensions by the adjunction of $q$-th roots is in the book of Liu (Lemma 4.1.26, p. 121 of
{cite}`Liu2002`). Greuel and Pfister attribute to Nagata the discovery that the normalisation of a
Noetherian integral domain need not be a finitely generated module (Remark 3.5.11, pp. 240–241 of
{cite}`GreuelPfister2008`).

The criterion of Grauert and Remmert is the basis of an algorithm for the normalisation of
finitely generated algebras. According to the preface of the book of Greuel and Pfister, de Jong
rediscovered the criterion (p. XI of {cite}`GreuelPfister2008`). If $J$ is as in
{prf:ref}`thm-grauert-remmert-criterion` and $A$ is not normal, then the ring $\{x\in
K:xJ\subseteq J\}$ is a larger ring between $A$ and its normalisation, and the process is repeated
with this ring; it ends if the normalisation is a finitely generated $A$-module (Section 3.6, pp.
244–249 of {cite}`GreuelPfister2008`). The normality of the quadratic cone and of similar quadrics
is an exercise in the book of Hartshorne (Exercises I.3.17 and II.6.4, pp. 23 and 147 of
{cite}`Hartshorne1977`), and the cone and the nodal cubic are the first examples in the section on
normal varieties in the book of Shafarevich (Chapter 2, Section 5.1, p. 124 of
{cite}`Shafarevich2013`).

% formalisation-note

The formalisation links on this page point to files of Mathlib and Tau Ceti. In Mathlib, the directory `Mathlib/RingTheory`
contains `Polynomial/GaussLemma.lean` (by Aaron Anderson) and `Polynomial/IsIntegral.lean` (by Andrew Yang), on monic factors and
polynomial rings; `IntegralClosure/Algebra/Basic.lean` (by Kenny Lau), `IntegralClosure/IntegrallyClosed.lean` (by Anne Baanen),
and `Localization/Integral.lean` (by Kenny Lau, Mario Carneiro, Johan Commelin, Amelia Livingston, and Anne Baanen), on integral
closures; and `DedekindDomain/IntegralClosure.lean` (by Kenji Nakagawa, Anne Baanen, and Filippo A. E. Nuccio) and
`Discriminant.lean` (by Riccardo Brasca), on separable extensions. The file `Mathlib/FieldTheory/PrimitiveElement.lean` is by
Thomas Browning and Patrick Lutz, and `Mathlib/Algebra/QuadraticAlgebra/Integral.lean` is by Xavier Roblot.

The files by the Tau Ceti contributors are mostly in the directory `TauCeti/RingTheory`, in particular
`SerreCondition/Normal.lean`, with the criterion of Serre for Noetherian rings; `Japanese.lean` and `UniversallyJapanese.lean`, on
the finiteness of integral closures; and `Conductor.lean` and `IntegralOrder/Basic.lean`, on the conductor. In
`TauCeti/AlgebraicGeometry`, the files `IrreducibleOfConnectedDomainStalk.lean` and `Scheme/Normal.lean` are on normal schemes,
and `TauCeti/Algebra/Bialgebra/ComoduleAlgebra/IntegrallyClosed.lean` is on the normality of rings of invariants. The
decomposition of a Noetherian normal ring into a product of normal domains, the universal property of the normalisation, and the
criterion of Grauert and Remmert were not found in Mathlib or Tau Ceti at these commits.
