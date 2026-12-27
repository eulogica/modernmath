(sec-finite-fields)=
# Finite fields

A finite field is a field with finitely many elements. The number of its elements is a power $p^n$ of a prime number $p$, where $n\geq1$, and
for each such power there is exactly one field with $p^n$ elements up to isomorphism.

For example, let $\mathbb{F}_2=\mathbb{Z}/2\mathbb{Z}$. The polynomial $X^2+X+1$ has degree $2$ and no root in $\mathbb{F}_2$, so it is
irreducible. Hence $\mathbb{F}_2[X]/(X^2+X+1)$ is a field with the four elements $0$, $1$, $a$, and $a+1$, where $a$ is the class of $X$ and
$a^2=a+1$. The map $x\mapsto x^2$ is an automorphism of this field that exchanges $a$ and $a+1$.

This page contains the following statements.

* {prf:ref}`thm-finite-multiplicative-subgroups`: finite groups of nonzero elements of a field are cyclic.
* {prf:ref}`thm-finite-field-order`: the number of elements of a finite field, and the Frobenius homomorphism.
* {prf:ref}`thm-finite-field-existence`: existence and uniqueness of finite fields.
* {prf:ref}`thm-finite-field-galois-group`: the finite extensions of a finite field are Galois extensions with a cyclic group.
* {prf:ref}`thm-finite-field-subfields`: the subfields of a finite field, and the homomorphisms between finite fields.
* {prf:ref}`thm-irreducible-polynomials-finite-fields`: irreducible polynomials over a finite field.
* {prf:ref}`lem-finite-field-power-sums`: sums of powers.
* {prf:ref}`thm-chevalley-warning`: the Chevalley–Warning theorem, on the number of common zeros of polynomials.
* {prf:ref}`ex-frobenius-not-closed`: the algebraic closure of a finite field.

Fields are commutative, and the multiplicative group of the nonzero elements of a field $K$ is denoted by $K^*$. For a prime number $p$ we write
$\mathbb{F}_p=\mathbb{Z}/p\mathbb{Z}$. The notation for extensions is that of [](#sec-algebraic-extensions).

:::{prf:theorem} Finite groups of nonzero elements
:label: thm-finite-multiplicative-subgroups

Let $K$ be a field. Every finite subgroup of $K^*$ is cyclic. In particular the multiplicative group of a finite field is cyclic.
:::

:::{prf:proof}
Let $\varphi(d)$ be the number of elements of order $d$ in a cyclic group of order $d$. In a cyclic group of order $n$ the elements $x$ with $x^d=1$ form a cyclic subgroup of
order $d$, for each divisor $d$ of $n$. So there are exactly $\varphi(d)$ elements of order $d$, and $\sum_{d\mid n}\varphi(d)=n$.

Let $G$ be a subgroup of $K^*$ of order $n$, and let $\psi(d)$ be the number of its elements of order $d$. Suppose that $G$ has an element $a$ of order $d$. The $d$ elements of the
subgroup $\langle a\rangle$ are roots of $X^d-1$. This polynomial has at most $d$ roots in $K$. So all elements of order $d$ of $G$ belong to $\langle a\rangle$, and
$\psi(d)=\varphi(d)$. Hence $\psi(d)\leq\varphi(d)$ for each divisor $d$ of $n$. By {prf:ref}`thm-lagrange`(3) the order of every element of $G$ divides $n$. So

$$
n=\sum_{d\mid n}\psi(d)\leq\sum_{d\mid n}\varphi(d)=n.
$$

So $\psi(n)=\varphi(n)\geq1$, and $G$ has an element of order $n$.
:::

:::{prf:theorem} Number of elements and Frobenius homomorphism
:label: thm-finite-field-order

Let $K$ be a finite field with $q$ elements.

1. The characteristic of $K$ is a prime number $p$, and $q=p^n$, where $n=[K:\mathbb{F}_p]$.
1. We have $x^q=x$ for all $x\in K$, and $X^q-X=\prod_{a\in K}(X-a)$ in $K[X]$.
1. Let $L/K$ be an extension. Then $x\mapsto x^q$ is a $K$-homomorphism $L\to L$, which is called the *Frobenius homomorphism* of $L$ over $K$. Moreover
   $K=\{x\in L:x^q=x\}$. If $L/K$ is algebraic, then the Frobenius homomorphism is a $K$-automorphism of $L$.
:::

:::{prf:proof}
(1) The kernel of the homomorphism $\mathbb{Z}\to K$ is a prime ideal, and it is not $0$, because $K$ is finite. So it is $p\mathbb{Z}$ for a prime number $p$, and $K$ is an
extension of $\mathbb{F}_p$. The degree $n$ of this extension is finite. By means of a basis we see that $K$ has $p^n$ elements.

(2) The group $K^*$ has order $q-1$. So $x^{q-1}=1$ for $x\in K^*$ by {prf:ref}`thm-lagrange`(3), and $x^q=x$ for all $x\in K$. So the $q$ elements of $K$ are roots of
the monic polynomial $X^q-X$ of degree $q$, and the second claim follows.

(3) In a field of characteristic $p$ we have $(x+y)^p=x^p+y^p$, because $p$ divides the binomial coefficients $\binom pi$ for $0<i<p$. We apply this $n$ times and obtain
$(x+y)^q=x^q+y^q$. So the map is a homomorphism of rings. By (2) it is the identity on $K$. The equation $x^q=x$ has at most $q$ solutions in $L$, so its solutions are the
elements of $K$. The last claim follows from {prf:ref}`prop-algebraic-subrings`(2).
:::

:::{prf:theorem} Existence and uniqueness of finite fields
:label: thm-finite-field-existence

Let $p$ be a prime number, let $n\geq1$, and let $q=p^n$. There is a field with $q$ elements. A field has $q$ elements if and only if it is a splitting field of $X^q-X$ over
$\mathbb{F}_p$. So any two fields with $q$ elements are isomorphic.
:::

:::{prf:proof}
Let $f=X^q-X\in\mathbb{F}_p[X]$. By {prf:ref}`thm-splitting-field`(1) there is a splitting field $L$ of $f$ over $\mathbb{F}_p$. We show that every such field $L$ has $q$
elements. If $(X-a)^2$ divided $f$ in $L[X]$ for some $a\in L$, then $a$ would be a root of the derivative $f'=qX^{q-1}-1=-1$, which is impossible. So $f$ has $q$ different
roots in $L$. Let $R$ be the set of these roots. As in the proof of {prf:ref}`thm-finite-field-order`(3), the map $x\mapsto x^q$ is a homomorphism $L\to L$. So $R$ is a
subfield of $L$, and it contains $\mathbb{F}_p$. Since $L$ is generated by $R$ over $\mathbb{F}_p$, we obtain $L=R$.

Conversely let $K$ be a field with $q$ elements. By {prf:ref}`thm-finite-field-order`(1) its characteristic is $p$, and by part (2) of the same theorem $f=\prod_{a\in K}(X-a)$. So
$K$ is a splitting field of $f$ over $\mathbb{F}_p$. The last claim follows from {prf:ref}`thm-splitting-field`(2).
:::

The field with $q$ elements is denoted by $\mathbb{F}_q$. It is determined only up to isomorphism.

:::{prf:theorem} Finite extensions of finite fields
:label: thm-finite-field-galois-group

Let $K$ be a finite field with $q$ elements, let $L/K$ be a finite extension of degree $n$, and let $\varphi\colon L\to L$, $\varphi(x)=x^q$.

1. Let $b\in L$ be an element of degree $d$ over $K$. The minimal polynomial of $b$ over $K$ is

   $$
   (X-b)(X-b^q)(X-b^{q^2})\cdots(X-b^{q^{d-1}}),
   $$

   and its roots $b,b^q,\dots,b^{q^{d-1}}$ are different from each other.
1. If $a$ generates the group $L^*$, then $L=K(a)$.
1. The extension $L/K$ is Galois, and $\operatorname{Gal}(L/K)$ is a cyclic group of order $n$ that is generated by $\varphi$.
:::

:::{prf:proof}
By {prf:ref}`thm-finite-field-order`(3) $\varphi$ is a $K$-automorphism of $L$, and its fixed points are the elements of $K$. We have $\varphi^i(x)=x^{q^i}$. The field $L$
has $q^n$ elements, so $\varphi^n$ is the identity by {prf:ref}`thm-finite-field-order`(2).

(1) Let $e\geq1$ be the least number with $\varphi^e(b)=b$. Then $b,\varphi(b),\dots,\varphi^{e-1}(b)$ are different: if $\varphi^i(b)=\varphi^j(b)$ with $0\leq i<j<e$, then
$\varphi^{j-i}(b)=b$, which contradicts the choice of $e$. Let $g=\prod_{i=0}^{e-1}(X-\varphi^i(b))$. The automorphism $\varphi$ permutes the factors of $g$. So the coefficients of $g$ are
fixed by $\varphi$, and $g\in K[X]$. Let $m$ be the minimal polynomial of $b$ over $K$. Then $m$ divides $g$ by {prf:ref}`prop-minimal-polynomial`(1). On the other hand
$m(\varphi^i(b))=\varphi^i(m(b))=0$ for all $i$, and the roots $\varphi^i(b)$ of $g$ are different. So $g$ divides $m$. Hence $m=g$ and $e=d$.

(2) By {prf:ref}`thm-finite-multiplicative-subgroups` the group $L^*$ is cyclic. Every nonzero element of $L$ is a power of the generator $a$. So $L=K(a)$.

(3) By (1) the minimal polynomial over $K$ of each element of $L$ is a product of different linear factors in $L[X]$. So it splits over $L$, and it is separable by
{prf:ref}`prop-separable-polynomials`(1). Hence $L/K$ is normal and separable. Let $a$ be a generator of $L^*$. By (2) its
degree over $K$ is $n$, so by (1) the elements $\varphi^i(a)$ with $0\leq i<n$ are different. Hence $\varphi$ has order $n$. By (2) and
{prf:ref}`prop-simple-extension-homomorphisms` there are at most $n$ different $K$-automorphisms of $L$. So all of them are powers of $\varphi$.
:::

:::{prf:theorem} Subfields and homomorphisms
:label: thm-finite-field-subfields

Let $K$ be a finite field with $q$ elements, and let $L/K$ be a finite extension of degree $n$.

1. If $E$ is an intermediate field of $L/K$, then $[E:K]$ divides $n$. For each divisor $d$ of $n$ there is exactly one intermediate field $E_d$ with $[E_d:K]=d$, namely
   $E_d=\{x\in L:x^{q^d}=x\}$. For divisors $d$ and $e$ of $n$ we have $E_d\subseteq E_e$ if and only if $d$ divides $e$.
1. Let $M/K$ be an extension of degree $m$. There is a $K$-homomorphism $M\to L$ if and only if $m$ divides $n$. In this case there are exactly $m$ such homomorphisms, and $M$ is
   $K$-isomorphic to $E_m$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-tower-law` the degree $d=[E:K]$ divides $n$. The field $E$ has $q^d$ elements, so $E=\{x\in L:x^{q^d}=x\}$ by {prf:ref}`thm-finite-field-order`(3), applied to $L/E$. So
there is at most one intermediate field of degree $d$. Conversely let $d$ be a divisor of $n$, and let $E_d=\{x\in L:x^{q^d}=x\}$. This is an intermediate field, because it is the set of the
fixed points of a power of the Frobenius homomorphism. Its nonzero elements are the elements $x\in L^*$ with $x^{q^d-1}=1$. The number $q^d-1$ divides $q^n-1$, because $d$ divides $n$. The
group $L^*$ is cyclic of order $q^n-1$ by {prf:ref}`thm-finite-multiplicative-subgroups`. So there are $q^d-1$ such elements, and $E_d$ has $q^d$ elements. Hence $[E_d:K]=d$. If
$E_d\subseteq E_e$, then $d$ divides $e$ by {prf:ref}`thm-tower-law`. If $d$ divides $e$, then $E_e$ has a subfield of degree $d$ over $K$, and by uniqueness this is $E_d$.

(2) The image of a $K$-homomorphism $M\to L$ is an intermediate field of degree $m$. So $m$ divides $n$, and the image is $E_m$. Conversely let $m$ divide $n$. The fields $M$ and $E_m$ have $q^m$
elements. By {prf:ref}`thm-finite-field-order`(2) both are splitting fields of $X^{q^m}-X$ over $K$. So there is a $K$-isomorphism $\psi\colon M\to E_m$ by {prf:ref}`thm-splitting-field`(2). The
$K$-homomorphisms $M\to L$ are the maps $\psi\alpha$, where $\alpha$ is a $K$-automorphism of $M$. By {prf:ref}`thm-finite-field-galois-group`(3) there are $m$ of them.
:::

:::{prf:theorem} Irreducible polynomials
:label: thm-irreducible-polynomials-finite-fields

Let $K$ be a finite field with $q$ elements, and let $n\geq1$.

1. An irreducible polynomial $f\in K[X]$ of degree $d$ divides $X^{q^n}-X$ if and only if $d$ divides $n$.
1. The polynomial $X^{q^n}-X$ is the product of all monic irreducible polynomials in $K[X]$ whose degree divides $n$.
1. Let $N_d$ be the number of monic irreducible polynomials of degree $d$ in $K[X]$. Then

   $$
   q^n=\sum_{d\mid n}d\,N_d\qquad\text{and}\qquad N_n=\frac1n\sum_{d\mid n}\mu\Bigl(\frac nd\Bigr)q^d,
   $$

   where $\mu$ is the Möbius function. In particular $N_n\geq1$.
1. A polynomial $f\in K[X]$ of degree $n$ is irreducible if and only if $f$ divides $X^{q^n}-X$, and for each prime divisor $r$ of $n$ the polynomials $f$ and $X^{q^{n/r}}-X$ have no common divisor
   of positive degree.
:::

:::{prf:proof}
There is an extension $L/K$ of degree $n$. Indeed let $q=p^k$ with a prime number $p$, and let $L$ be a field with $p^{kn}$ elements ({prf:ref}`thm-finite-field-existence`). By
{prf:ref}`thm-finite-field-subfields`(1), applied to $L/\mathbb{F}_p$, it has a subfield with $q$ elements. This subfield is isomorphic to $K$ by {prf:ref}`thm-finite-field-existence`, and
$L$ has degree $n$ over it. By {prf:ref}`thm-finite-field-order`(2) $X^{q^n}-X=\prod_{a\in L}(X-a)$.

(1) If $f$ divides $X^{q^n}-X$, then $f$ has a root $a\in L$. The minimal polynomial of $a$ over $K$ is $f$ divided by its leading coefficient. So $a$ has degree $d$ over $K$, and $d$ divides $n$ by
{prf:ref}`thm-finite-extensions`(1). Conversely let $d$ divide $n$. The extension $K[X]/(f)$ of $K$ has degree $d$ and contains a root of $f$ by {prf:ref}`thm-adjoining-root`(1). By
{prf:ref}`thm-finite-field-subfields`(2) it has a $K$-homomorphism into $L$. So $f$ has a root $a$ in $L$. Since $a$ is a root of $X^{q^n}-X$, this polynomial is divisible by the minimal polynomial of
$a$, and hence by $f$.

(2) The polynomial $X^{q^n}-X$ is monic, and it has no multiple roots in $L$. So it is a product of different monic irreducible polynomials in $K[X]$. By (1) they are those whose degree divides $n$.

(3) The first equation follows from (2) if we compare the degrees. The second one follows by Möbius inversion ({prf:ref}`ex-moebius-inversion`). The first equation also shows that $d\,N_d\leq q^d$ for
all $d\geq1$, and so

$$
n\,N_n=q^n-\sum_{d\mid n,\,d<n}d\,N_d\geq q^n-\sum_{d=0}^{n-1}q^d=q^n-\frac{q^n-1}{q-1}\geq1.
$$

(4) Let $f$ be irreducible. By (1) $f$ divides $X^{q^n}-X$, and $f$ does not divide $X^{q^{n/r}}-X$, because $n$ does not divide $\frac nr$. So the second condition holds. Conversely let the two conditions
hold, and let $g$ be an irreducible factor of $f$, of degree $d$. Then $g$ divides $X^{q^n}-X$, and $d$ divides $n$ by (1). Suppose that $d<n$. Then $d$ divides $\frac nr$ for some prime divisor $r$ of
$n$. By (1) $g$ divides $X^{q^{n/r}}-X$, which contradicts the second condition. So $d=n$, and $f$ is the product of $g$ and a constant.
:::

:::{prf:lemma} Sums of powers
:label: lem-finite-field-power-sums

Let $K$ be a finite field with $q$ elements, and let $i\geq0$ be an integer. Then $\sum_{x\in K}x^i=-1$ if $i\geq1$ and $q-1$ divides $i$. Otherwise $\sum_{x\in K}x^i=0$. Here $0^0=1$.
:::

:::{prf:proof}
Let $S$ be the sum. For $i=0$ it is $q\cdot1=0$. Let $i\geq1$. If $q-1$ divides $i$, then $x^i=1$ for each $x\in K^*$, and $S=(q-1)\cdot1=-1$. Suppose that $q-1$ does not divide $i$. By
{prf:ref}`thm-finite-multiplicative-subgroups` there is a generator $a$ of $K^*$, and $a^i\neq1$. The map $x\mapsto ax$ is a permutation of $K$. So $S=\sum_x(ax)^i=a^iS$, and $S=0$.
:::

:::{prf:theorem} Chevalley–Warning theorem
:label: thm-chevalley-warning

Let $K$ be a finite field of characteristic $p$, and let $f_1,\dots,f_r\in K[X_1,\dots,X_n]$ be nonzero polynomials with $\deg f_1+\dots+\deg f_r<n$. Then the number of the points $x\in K^n$ with
$f_1(x)=\dots=f_r(x)=0$ is divisible by $p$. In particular, if the polynomials $f_1,\dots,f_r$ have no constant term, then they have a common zero that is different from $(0,\dots,0)$.
:::

:::{prf:proof}
Let $q$ be the number of elements of $K$, let $N$ be the number of common zeros, and let

$$
P=\prod_{j=1}^r\bigl(1-f_j^{\,q-1}\bigr).
$$

Let $x\in K^n$. If $f_j(x)\neq0$, then $f_j(x)^{q-1}=1$. So $P(x)=1$ if $x$ is a common zero, and $P(x)=0$ otherwise. Hence $N\cdot1=\sum_{x\in K^n}P(x)$ in $K$. The degree of $P$ is at most
$(q-1)(\deg f_1+\dots+\deg f_r)<(q-1)n$. So $P$ is a linear combination of monomials $X_1^{u_1}\cdots X_n^{u_n}$ with $u_1+\dots+u_n<(q-1)n$. For such a monomial there is an index $k$ with $u_k<q-1$, and

$$
\sum_{x\in K^n}x_1^{u_1}\cdots x_n^{u_n}=\prod_{i=1}^n\,\sum_{y\in K}y^{u_i}=0,
$$

because the factor for $i=k$ is $0$ by {prf:ref}`lem-finite-field-power-sums`. So $N\cdot1=0$ in $K$, and $p$ divides $N$. If the polynomials have no constant term, then $(0,\dots,0)$ is a common zero. So $N\geq1$, and
hence $N\geq p\geq2$.
:::

:::{prf:example} Algebraic closure of a finite field
:label: ex-frobenius-not-closed

Let $C$ be an algebraic closure of $\mathbb{F}_p$, and let $\varphi\colon C\to C$, $\varphi(x)=x^p$. This is an automorphism of $C$, and its fixed points are the elements of $\mathbb{F}_p$
({prf:ref}`thm-finite-field-order`).

1. For each $n\geq1$ the field $C$ has exactly one subfield $C_n$ with $p^n$ elements, namely $C_n=\{x\in C:x^{p^n}=x\}$. Indeed the splitting field of $X^{p^n}-X$ in $C$ has $p^n$ elements by
   {prf:ref}`thm-finite-field-existence`, and a subfield with $p^n$ elements consists of the roots of this polynomial. Every element of $C$ generates a finite field, so $C$ is the union of the fields $C_n$.
1. Not every automorphism of $C$ is a power of $\varphi$. To see this, let $E$ be the union of the fields $C_{2^k}$ with $k\geq0$. These fields form an increasing sequence by
   {prf:ref}`thm-finite-field-subfields`, so $E$ is a field. It does not contain $C_3$, because $C_3$ is generated by one element and is not contained in any $C_{2^k}$. Let $b\in C$ with $b\notin E$. The minimal polynomial of
   $b$ over $E$ divides the one over $\mathbb{F}_p$, which has no multiple roots by {prf:ref}`thm-finite-field-galois-group`(1). So it has a root $b'\neq b$ in $C$. The extension $C/E$ is normal, because every
   polynomial splits over $C$. By {prf:ref}`cor-conjugate-elements` there is an $E$-automorphism $\sigma$ of $C$ with $\sigma(b)=b'$. Suppose that $\sigma=\varphi^m$ with $m\in\mathbb{Z}$. Then $\varphi^m$ is the
   identity on $C_{2^k}$ for all $k$. By {prf:ref}`thm-finite-field-galois-group`(3) $2^k$ divides $m$ for all $k$. So $m=0$, which contradicts $\sigma(b)\neq b$.
1. So the subgroup generated by $\varphi$ and the group of all automorphisms of $C$ have the same fixed field $\mathbb{F}_p$, although they are different. For infinite Galois extensions the intermediate fields correspond
   only to the closed subgroups of the Galois group ({prf:ref}`thm-galois-profinite`).
:::

% history

Galois introduced the imaginary roots of an irreducible congruence modulo a prime number $p$. He
considered the $p^\nu$ expressions that are obtained from such a root when the congruence has
degree $\nu$. He stated that they are the roots of the congruence $x^{p^\nu}\equiv x$, that all of
them except $0$ are powers of one of them, and that the roots of the given congruence are obtained
from one root $x$ as $x,x^p,\dots,x^{p^{\nu-1}}$ (pp. 15–17 of {cite}`Galois1897`).

The book of Dickson begins with a systematic theory of finite fields in the abstract form (§§ 9–27
of {cite}`Dickson1901`). It credits Moore with the first proof that a finite field is determined up
to isomorphism by the number of its elements (§ 18 of {cite}`Dickson1901`), and Steinitz refers for
this to the congress in Chicago in 1893 (§ 15, p. 246 of {cite}`Steinitz1910`). Dickson also
determines the number of irreducible polynomials of a given degree. He derives it from a formula for
the product of these polynomials, which he attributes to Dedekind if the coefficients are taken
modulo a prime number (§ 27 of {cite}`Dickson1901`).

Steinitz derived the existence and the uniqueness of finite fields from the theorem on splitting fields, as on this
page, and he determined the subfields (§ 15, Theorems 1 to 5 of {cite}`Steinitz1910`). According
to Lang, the theorem on the common zeros of polynomials without constant term is due to Chevalley,
and the argument for the number of zeros is due to Warning (Chapter IV, Exercise 7 of
{cite}`Lang2002`). For the other results see also the book of Lang (Chapter V, Section 5 of
{cite}`Lang2002`) and the Stacks Project (Tag 09HY of {cite}`StacksProject`).
Finite fields are also treated in the books of Milne (Chapter 4 of {cite}`Milne2022`) and Knapp
(Chapter IX of {cite}`Knapp2016a`), which are freely available.

% formalisation-note

The sums of powers, the number of elements, and the Frobenius automorphism are treated in Mathlib in
`Mathlib/FieldTheory/Finite/Basic.lean` by Chris Hughes, Joey van Langen, and Casper Putz. The existence and the uniqueness are in `Mathlib/FieldTheory/Finite/GaloisField.lean` by Aaron Anderson, Alex J.
Best, Johan Commelin, Eric Rodriguez, and Ruben Van de Velde, and the irreducible polynomials in `Mathlib/FieldTheory/Finite/Extension.lean` by Kenny Lau and Kevin Buzzard. The Chevalley–Warning
theorem is in `Mathlib/FieldTheory/ChevalleyWarning.lean` by Johan Commelin.
Some claims of this page were not found in Mathlib, but they are in Tau Ceti, in files by the Tau Ceti contributors. The description of $K$ as the set of solutions of $x^q=x$ in an extension is in Mathlib if $q$ is a prime number, and in general in
`TauCeti/FieldTheory/Finite/FrobeniusFixed.lean`. The roots of the minimal polynomial in {prf:ref}`thm-finite-field-galois-group`(1) are in `TauCeti/FieldTheory/Finite/Minpoly/Orbit.lean`. The subfields with a
given number of elements are treated in `TauCeti/Algebra/CharP/Frobenius/Fixed.lean` and, for the fields in {prf:ref}`ex-frobenius-not-closed`, in
`TauCeti/FieldTheory/Finite/SepClosedSubfield.lean`. The irreducible factors of $X^{q^n}-X$ are in `TauCeti/FieldTheory/Finite/Irreducible.lean`, and the number of irreducible polynomials of a given degree is in
`TauCeti/FieldTheory/Finite/Irreducible/Count.lean`.
