(sec-spectra-in-algebras)=
# Spectra in algebras over a field

The spectrum of an element is defined in every algebra with unit over a field. Many of its properties need neither a norm nor the complex
numbers: the identities for the resolvent, the behaviour under translations, inverses, homomorphisms, and products, and the comparison of
the spectra of $ab$ and $ba$. The spectral mapping theorem for polynomials needs an algebraically closed field. That the spectrum is not
empty is a different matter. It holds for algebras of finite dimension over an algebraically closed field, by linear algebra, and for
complex Banach algebras, by complex analysis; it fails for the field of rational functions.

This page contains the following statements.

* {prf:ref}`def-algebra-spectrum`: resolvent set, spectrum, and resolvent.
* {prf:ref}`lem-resolvent-identities`: the resolvent identities.
* {prf:ref}`prop-spectrum-translations`: spectra of translates, multiples, and inverses.
* {prf:ref}`prop-spectrum-product-commutation`: the spectra of $ab$ and $ba$ differ at most by $0$.
* {prf:ref}`ex-spectrum-shifts`: the two shifts, for which the spectra do differ.
* {prf:ref}`prop-spectrum-homomorphisms`: spectra under homomorphisms and in subalgebras.
* {prf:ref}`prop-spectrum-products`: spectra in products.
* {prf:ref}`ex-algebra-spectra`: algebras of functions and field extensions.
* {prf:ref}`thm-algebra-spectral-mapping`: the spectral mapping theorem for polynomials.
* {prf:ref}`cor-algebraic-spectrum`: spectra of idempotent and nilpotent elements.
* {prf:ref}`thm-finite-dimensional-spectrum`: spectra in algebras of finite dimension.

Throughout, $K$ is a field. Algebras over $K$ are associative, and a homomorphism of algebras with unit is called unital if it maps the
unit to the unit. The unit of an algebra is written $1$, and the algebra $\{0\}$, in which $1=0$, is allowed unless it is excluded. For
$\mu\in K$ and a set $S\subseteq K$ we write $\mu+S=\{\mu+\lambda:\lambda\in S\}$ and $\mu S=\{\mu\lambda:\lambda\in S\}$.

:::{prf:definition} Spectrum and resolvent in an algebra
:label: def-algebra-spectrum

Let $A$ be an algebra with unit over $K$, and let $a\in A$. The *resolvent set* of $a$ is the set $\rho(a)$ of the $\lambda\in K$
such that $\lambda1-a$ is invertible in $A$. The *spectrum* of $a$ is its complement

$$
\sigma(a)=\{\lambda\in K:\lambda1-a\text{ is not invertible in }A\},
$$

and the *resolvent* of $a$ is the function $R_a\colon\rho(a)\to A$ given by $R_a(\lambda)=(\lambda1-a)^{-1}$. When the algebra has to
be named, we write $\sigma_A(a)$.
:::

:::{prf:lemma} Resolvent identities
:label: lem-resolvent-identities

Let $a$ and $b$ be elements of an algebra with unit over $K$.

1. If $\lambda\in\rho(a)\cap\rho(b)$, then $R_a(\lambda)-R_b(\lambda)=R_a(\lambda)(a-b)R_b(\lambda)$.
1. If $\lambda,\mu\in\rho(a)$, then $R_a(\lambda)-R_a(\mu)=(\mu-\lambda)R_a(\lambda)R_a(\mu)$. In particular $R_a(\lambda)$ and
   $R_a(\mu)$ commute.
:::

:::{prf:proof}
If $x$ and $y$ are invertible, then $x^{-1}-y^{-1}=x^{-1}(y-x)y^{-1}$. For $x=\lambda1-a$ and $y=\lambda1-b$ we have $y-x=a-b$, which
gives the first identity. For $x=\lambda1-a$ and $y=\mu1-a$ we have $y-x=(\mu-\lambda)1$, which gives the second. If $\lambda\neq\mu$,
exchanging $\lambda$ and $\mu$ in the second identity changes the sign of the left side and of the factor $\mu-\lambda$, so
$R_a(\lambda)R_a(\mu)=R_a(\mu)R_a(\lambda)$.
:::

:::{prf:proposition} Translates, multiples, and inverses
:label: prop-spectrum-translations

Let $A\neq\{0\}$ be an algebra with unit over $K$, let $a\in A$, and let $\mu\in K$.

1. $\sigma(\mu1)=\{\mu\}$ and $\sigma(\mu1+a)=\mu+\sigma(a)$.
1. If $\mu\neq0$ or $\sigma(a)\neq\emptyset$, then $\sigma(\mu a)=\mu\,\sigma(a)$.
1. The element $a$ is invertible if and only if $0\notin\sigma(a)$. In this case $\sigma(a^{-1})=\{\lambda^{-1}:\lambda\in\sigma(a)\}$.
:::

:::{prf:proof}
A multiple $\lambda1$ of the unit is invertible if $\lambda\neq0$, and $0$ is not invertible because $A\neq\{0\}$. Hence $\lambda1-\mu1$
is invertible if and only if $\lambda\neq\mu$. The second formula in (1) follows from $\lambda1-(\mu1+a)=(\lambda-\mu)1-a$. For
$\mu\neq0$, the formula in (2) follows from $\mu\lambda1-\mu a=\mu(\lambda1-a)$; for $\mu=0$, both sides are $\{0\}$ when
$\sigma(a)\neq\emptyset$. The first claim of (3) holds because $a$ is invertible if and only if $0\cdot1-a=-a$ is. If $a$ is invertible,
then $0$ belongs neither to $\sigma(a)$ nor to $\sigma(a^{-1})$, and for $\lambda\neq0$ the identity
$\lambda^{-1}1-a^{-1}=-\lambda^{-1}a^{-1}(\lambda1-a)$ shows that $\lambda^{-1}1-a^{-1}$ is invertible if and only if $\lambda1-a$ is.
:::

:::{prf:proposition} The spectra of $ab$ and $ba$
:label: prop-spectrum-product-commutation

If $a$ and $b$ are elements of an algebra with unit over $K$, then $\sigma(ab)\setminus\{0\}=\sigma(ba)\setminus\{0\}$.
:::

:::{prf:proof}
Suppose that $1-ab$ is invertible, with inverse $c$. Then $(1-ab)c=1=c(1-ab)$ gives

$$
(1-ba)(1+bca)=1-ba+b(1-ab)ca=1
$$

and

$$
(1+bca)(1-ba)=1-ba+bc(1-ab)a=1,
$$

so $1-ba$ is invertible. For $\lambda\neq0$ we have $\lambda1-ab=\lambda(1-(\lambda^{-1}a)b)$ and
$\lambda1-ba=\lambda(1-b(\lambda^{-1}a))$. Hence $\lambda1-ba$ is invertible whenever $\lambda1-ab$ is, and the converse follows by
exchanging $a$ and $b$.
:::

:::{prf:example} The shifts
:label: ex-spectrum-shifts

Let $V$ be a vector space over $K$ with basis $e_0,e_1,e_2,\dots$, and let $A$ be the algebra of the linear maps of $V$ to itself. Define
$S,T\in A$ by $Se_n=e_{n+1}$, $Te_0=0$, and $Te_{n+1}=e_n$. Then $TS=1$, so $\sigma(TS)=\{1\}$ by
{prf:ref}`prop-spectrum-translations`. The map $ST$ is not injective, since $STe_0=0$, so $0\in\sigma(ST)$, and
{prf:ref}`prop-spectrum-product-commutation` gives $\sigma(ST)=\{0,1\}$. So the exception made for $0$ in that proposition is
necessary.
:::

:::{prf:proposition} Homomorphisms and subalgebras
:label: prop-spectrum-homomorphisms

Let $\varphi\colon A\to B$ be a unital homomorphism between algebras with unit over $K$, and let $a\in A$.

1. $\sigma_B(\varphi(a))\subseteq\sigma_A(a)$, with equality if $\varphi$ is bijective. In particular $\sigma_A(uau^{-1})=\sigma_A(a)$
   for every invertible $u\in A$.
1. If $A$ is a subalgebra of $B$ that contains the unit of $B$, then $\sigma_B(a)\subseteq\sigma_A(a)$.
1. If $B=K$, then $\varphi(a)\in\sigma_A(a)$.
:::

:::{prf:proof}
If $\lambda1-a$ has the inverse $b$ in $A$, then $\varphi(b)$ is the inverse of $\varphi(\lambda1-a)=\lambda1-\varphi(a)$ in $B$. This
proves the inclusion in (1). If $\varphi$ is bijective, the inclusion for $\varphi^{-1}$ gives the equality, and it applies to the
automorphism $x\mapsto uxu^{-1}$ of $A$. Statement (2) is (1) for the inclusion map. In (3), the element $\varphi(a)1-a$ is mapped to $0$
by $\varphi$, and $0$ is not invertible in $K$, so $\varphi(a)1-a$ is not invertible in $A$.
:::

:::{prf:proposition} Products
:label: prop-spectrum-products

Let $(A_i)_{i\in I}$ be a family of algebras with unit over $K$. For every element $a=(a_i)_{i\in I}$ of the product algebra
$\prod_{i\in I}A_i$,

$$
\sigma(a)=\bigcup_{i\in I}\sigma(a_i).
$$
:::

:::{prf:proof}
The operations of the product are defined coordinate by coordinate, so an element of it is invertible if and only if all its coordinates
are. Apply this to $\lambda1-a=(\lambda1-a_i)_{i\in I}$.
:::

:::{prf:example} Functions and field extensions
:label: ex-algebra-spectra

Let $X$ be a set. In the algebra $K^X$ of all functions $X\to K$, with the pointwise operations, the spectrum of $f$ is its range $f(X)$,
by {prf:ref}`prop-spectrum-products` and {prf:ref}`prop-spectrum-translations`. So every subset of $K$ is the spectrum of an element of
some algebra over $K$.

Let $L$ be a field that contains $K$, regarded as an algebra over $K$. The spectrum of $a\in L$ is $\{a\}$ if $a\in K$, and it is empty if
$a\notin K$, because then $\lambda-a\neq0$ for every $\lambda\in K$. For instance, the element $t$ of the field $K(t)$ of rational
functions has empty spectrum.
:::

:::{prf:theorem} Spectral mapping theorem for polynomials
:label: thm-algebra-spectral-mapping

Let $A$ be an algebra with unit over $K$, let $a\in A$, and let $p\in K[t]$ be a polynomial. Then

$$
p(\sigma(a))\subseteq\sigma(p(a)).
$$

If $K$ is algebraically closed, and $p$ is not constant or $\sigma(a)\neq\emptyset$, then $\sigma(p(a))=p(\sigma(a))$.
:::

:::{prf:proof}
Let $\lambda\in K$. The polynomial $p(\lambda)-p(t)$ vanishes at $\lambda$, so it is $(\lambda-t)q(t)$ for some $q\in K[t]$, and
$p(\lambda)1-p(a)=(\lambda1-a)q(a)$, where the two factors commute. If $p(\lambda)1-p(a)$ has the inverse $b$, then $b$ commutes with
$\lambda1-a$, because $p(\lambda)1-p(a)$ does, and $q(a)b$ is an inverse of $\lambda1-a$. Hence $\lambda\in\sigma(a)$ implies
$p(\lambda)\in\sigma(p(a))$.

Now let $K$ be algebraically closed. If $p$ is constant and $\sigma(a)\neq\emptyset$, then $A\neq\{0\}$, and both sides are the set of the
value of $p$, by {prf:ref}`prop-spectrum-translations`. Suppose that $p$ is not constant, and let $\mu\in\sigma(p(a))$. Write
$p(t)-\mu=c(t-\beta_1)\dotsm(t-\beta_n)$ with $c\neq0$ and $n\geq1$. Then $p(a)-\mu1=c(a-\beta_11)\dotsm(a-\beta_n1)$ is not invertible,
so $a-\beta_i1$ is not invertible for some $i$. Thus $\beta_i\in\sigma(a)$, and $p(\beta_i)=\mu$.
:::

:::{prf:corollary} Algebraic elements
:label: cor-algebraic-spectrum

Let $A$ be an algebra with unit over $K$, and let $a\in A$. If $q(a)=0$ for a non-zero polynomial $q\in K[t]$, then $\sigma(a)$ is
contained in the finite set of the zeros of $q$ in $K$. In particular $\sigma(a)\subseteq\{0,1\}$ if $a^2=a$, and
$\sigma(a)\subseteq\{0\}$ if $a$ is nilpotent.
:::

:::{prf:proof}
If $\sigma(a)$ is not empty, then $A\neq\{0\}$. By {prf:ref}`thm-algebra-spectral-mapping` and
{prf:ref}`prop-spectrum-translations`, $q(\sigma(a))\subseteq\sigma(q(a))=\sigma(0)=\{0\}$. The last claim is the case of the
polynomials $t^2-t$ and $t^n$.
:::

:::{prf:theorem} Algebras of finite dimension
:label: thm-finite-dimensional-spectrum

Let $K$ be algebraically closed, and let $A\neq\{0\}$ be an algebra with unit of finite dimension over $K$. Then the spectrum of every
$a\in A$ is not empty.
:::

:::{prf:proof}
The powers $1,a,a^2,\dots$ are linearly dependent, so $q(a)=0$ for some non-zero $q\in K[t]$. The polynomial $q$ is not constant, because
$c1\neq0$ for $c\neq0$. Write $q(t)=c(t-\beta_1)\dotsm(t-\beta_n)$ with $c\neq0$ and $n\geq1$. Since $c(a-\beta_11)\dotsm(a-\beta_n1)=0$
is not invertible, one of the factors $a-\beta_i1$ is not invertible, and then $\beta_i\in\sigma(a)$.
:::

By {prf:ref}`cor-algebraic-spectrum`, the spectrum of an element of an algebra of finite dimension is also finite, over every field.

% history

The history of the word spectrum is told on [](#sec-banach-algebras). For complete normed algebras, Nagumo worked in 1936 with the
resolvent in the form $R_\lambda$ defined by $(1+\lambda a)(1+\lambda R_\lambda)=1$, and proved that it depends analytically on $\lambda$
and satisfies $R_\lambda-R_\mu=(\lambda-\mu)R_\lambda R_\mu$, the form that the second identity of {prf:ref}`lem-resolvent-identities`
takes for it, and that this identity characterises resolvents (Hilfssätze 14 and 16 of {cite}`Nagumo1936`). In 1949 Kaplansky used the spectrum
in normed algebras, with real or complex scalars, that need not be complete or have a unit (Section 3 of {cite}`Kaplansky1949Normed`).

Dales treats the spectrum in arbitrary complex algebras (Sections 1.5 and 1.6 of {cite}`Dales2000`). This is the source given for the results
above, whose proofs do not depend on the choice of the field.

% formalisation-note

The definitions and results of this page are formalised in Mathlib, in the files `Mathlib/Algebra/Algebra/Spectrum/Basic.lean` and
`Mathlib/FieldTheory/IsAlgClosed/Spectrum.lean` by Jireh Loreaux, and `Mathlib/Algebra/Algebra/Spectrum/Pi.lean` by Frédéric
Dupuis. Mathlib defines the spectrum over an arbitrary commutative semiring of scalars, and gives the resolvent the value $0$ outside the
resolvent set.
