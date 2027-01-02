(sec-polynomials-in-one-variable)=
# Polynomials in one variable

A polynomial in one variable $X$ over a commutative ring $A$ is an expression $a_0+a_1X+\dots+a_nX^n$ with coefficients in $A$. Polynomials are
added and multiplied by the usual rules, and one can divide by a polynomial whose leading coefficient is invertible, with a remainder of smaller
degree. Every zero $a$ of a polynomial gives a factor $X-a$, so a nonzero polynomial of degree $n$ over an integral domain has at most $n$ zeros.

Take $f=X^3-3X+2$ over the rational numbers. We have $f(1)=0$, and division by $X-1$ gives $f=(X-1)(X^2+X-2)$ without a remainder. The quotient
vanishes at $1$ too, and $X^2+X-2=(X-1)(X+2)$. So $f=(X-1)^2(X+2)$, with the double zero $1$ and the simple zero $-2$. The derivative
$f'=3X^2-3$ tells the two apart, as $f'(1)=0$ and $f'(-2)=9$. Around the point $1$ the same polynomial is $f=3(X-1)^2+(X-1)^3$. Division by
$X^2+1$ gives $f=X(X^2+1)+(2-4X)$, and so $f(i)=2-4i$ for the complex number $i$. Over other rings the count of the zeros can fail: modulo $8$
the polynomial $X^2-1$ has the four zeros $1$, $3$, $5$, and $7$.

This page contains the following statements.

* {prf:ref}`def-polynomial-ring-in-one-variable`: polynomials, the ring $A[X]$, and the degree.
* {prf:ref}`prop-degree-of-sums-and-products`: the degree of sums and products, and the units of $A[X]$.
* {prf:ref}`thm-homomorphisms-from-a-polynomial-ring`: elements can be put in place of $X$.
* {prf:ref}`thm-division-of-polynomials-with-remainder`: division with remainder.
* {prf:ref}`prop-quotient-by-a-monic-polynomial`: the quotient ring by a monic polynomial.
* {prf:ref}`prop-zeros-and-multiplicity`: zeros, linear factors, and multiplicity.
* {prf:ref}`thm-number-of-zeros-of-a-polynomial`: the number of the zeros.
* {prf:ref}`thm-interpolation-over-a-field`: polynomials with given values.
* {prf:ref}`prop-polynomials-and-polynomial-functions`: polynomials and the functions that they define.
* {prf:ref}`def-derivative-of-a-polynomial`: the derivative of a polynomial.
* {prf:ref}`prop-rules-for-derivatives-and-expansion`: rules for the derivative, and the expansion in powers of $X-a$.
* {prf:ref}`thm-multiplicity-and-derivatives`: multiple zeros and the values of the derivatives.
* {prf:ref}`prop-irreducible-polynomials-of-small-degree`: irreducible polynomials of degree at most $3$.
* {prf:ref}`prop-zeros-of-real-polynomials`: zeros and irreducible factors of real polynomials.
* {prf:ref}`ex-polynomials-what-can-fail`: what can fail over other rings.

**Conventions.** On this page $A$ is a commutative ring with an identity element $1\neq0$, and $K$ is a field. Zero divisors, units, and integral
domains are those of {prf:ref}`def-units-zero-divisors-and-fields`; in particular $0$ is not called a zero divisor. For a ring $B$, an
element of $B$, and an integer $n$, the multiple by $n$ is taken in $B$, and $n\neq0$ in $B$ means that $n\cdot1_B\neq0$. We use the
symbol $-\infty$ with $-\infty<n$ and $-\infty+n=-\infty+(-\infty)=-\infty$ for every integer $n$.

(sec-ring-of-polynomials)=
## The ring of polynomials

:::{prf:definition} Polynomials in one variable
:label: def-polynomial-ring-in-one-variable

Let $A$ be a commutative ring with $1\neq0$. A *polynomial* over $A$ in the variable $X$ is a sequence $(a_0,a_1,a_2,\dots)$ of elements of $A$, its *coefficients*, of which only
finitely many are nonzero. It is written as $\sum_ia_iX^i$, or as $a_0+a_1X+\dots+a_nX^n$ if $a_i=0$ for all $i>n$. The sum and the product are
$$
\begin{aligned}
\sum_ia_iX^i+\sum_ib_iX^i&=\sum_i(a_i+b_i)X^i,\\
\Bigl(\sum_ia_iX^i\Bigr)\Bigl(\sum_jb_jX^j\Bigr)&=\sum_k\Bigl(\sum_{i+j=k}a_ib_j\Bigr)X^k.
\end{aligned}
$$
The set of these polynomials is denoted by $A[X]$.

The *degree* $\deg f$ of a nonzero polynomial $f=\sum_ia_iX^i$ is the largest $n$ with $a_n\neq0$. The coefficient $a_n$ is the
*leading coefficient* of $f$, and $f$ is *monic* if $a_n=1$. We set $\deg0=-\infty$. A polynomial is *constant* if its degree is at
most $0$.
:::

By definition two polynomials are equal if and only if they have the same coefficients.

:::{prf:proposition} Degree of sums and products
:label: prop-degree-of-sums-and-products

Let $A$ be a commutative ring with $1\neq0$, and let $f,g\in A[X]$.

1. The set $A[X]$ is a commutative ring with this sum and product. The map that takes $a\in A$ to the constant polynomial $a$ is an injective
   homomorphism, and $A$ is regarded as a subring of $A[X]$.
1. We have $\deg(f+g)\leq\max\{\deg f,\deg g\}$, with equality if $\deg f\neq\deg g$. We have $\deg(fg)\leq\deg f+\deg g$. If $f$ and $g$ are
   nonzero and the product of their leading coefficients is nonzero, then $\deg(fg)=\deg f+\deg g$. This is so if the leading coefficient of $f$ or
   of $g$ is not a zero divisor, for example if $f$ or $g$ is monic.
1. If $A$ is an integral domain, then $A[X]$ is an integral domain, $\deg(fg)=\deg f+\deg g$ for all $f$ and $g$, and the units of $A[X]$ are
   the units of $A$.
:::

:::{prf:proof}
(1) The addition of coefficients gives a commutative group. The product is commutative by its formula, and it is distributive over the sum. The
coefficient of $X^m$ in $(fg)h$ and in $f(gh)$ is the sum of the products $a_ib_jc_k$ with $i+j+k=m$, where $a_i$, $b_j$, and $c_k$ are the
coefficients of $f$, $g$, and $h$. So the product is associative. The constant polynomial $1$ is the identity element. The map from $A$ to $A[X]$
respects sums and products, takes $1$ to $1$, and is injective.

(2) The claims on the sum follow from the definition. If $f=0$ or $g=0$, then $fg=0$. Let $f$ and $g$ have the degrees $m$ and $n$ and the leading
coefficients $a$ and $b$. In the sum $\sum_{i+j=k}a_ib_j$ every term is zero if $k>m+n$, and for $k=m+n$ only the term $ab$ can be nonzero. So
$\deg(fg)\leq m+n$, with equality if $ab\neq0$. If $a$ is not a zero divisor, then $ab\neq0$, since $a$ and $b$ are nonzero. The same is true for
$b$.

(3) The formula for the degree follows from (2), and also holds if $f$ or $g$ is zero. So the product of two nonzero polynomials is
nonzero, and $1\neq0$ in $A[X]$. If $fg=1$, then $\deg f+\deg g=0$, so $f$ and $g$ are constants, and $f$ is a unit of $A$. The units of $A$ are units of
$A[X]$.
:::

:::{prf:theorem} Homomorphisms from a polynomial ring
:label: thm-homomorphisms-from-a-polynomial-ring

Let $\varphi\colon A\to B$ be a homomorphism of commutative rings, and let $b\in B$. There is exactly one homomorphism $\psi\colon A[X]\to B$ with
$\psi(a)=\varphi(a)$ for $a\in A$ and $\psi(X)=b$. It is
$$
\psi\Bigl(\sum_ia_iX^i\Bigr)=\sum_i\varphi(a_i)b^i.
$$
If $A$ is a subring of $B$ and $\varphi$ is the inclusion, then $\psi(f)$ is denoted by $f(b)$ and is the *value* of $f$ at $b$. The element
$b$ is a *zero*, or a *root*, of $f$ in $B$ if $f(b)=0$.
:::

:::{prf:proof}
A homomorphism takes sums to sums and products to products, so it must be given by the formula. The map of the formula respects sums and takes $1$
to $1$. Let $f=\sum_ia_iX^i$ and $g=\sum_jb_jX^j$. Since $B$ is commutative,
$$
\psi(f)\psi(g)=\sum_{i,j}\varphi(a_i)b^i\varphi(b_j)b^j=\sum_k\varphi\Bigl(\sum_{i+j=k}a_ib_j\Bigr)b^k=\psi(fg).
$$
:::

So an identity between polynomials gives an identity between values: if $f=gh+r$ in $A[X]$, then $f(b)=g(b)h(b)+r(b)$ for every $b$ in a
commutative ring that contains $A$. For $B=A[X]$ one can put a polynomial $g$ in place of $X$, and $f(g)$ is the composition of $f$ and $g$. For
a homomorphism $\varphi\colon A\to B$ and $b=X\in B[X]$ the theorem gives the homomorphism $A[X]\to B[X]$ that applies $\varphi$ to the
coefficients. The theorem is the case of a polynomial ring in the theory of free objects; the same proof works for several variables.

(sec-division-of-polynomials)=
## Division with remainder

:::{prf:theorem} Division with remainder
:label: thm-division-of-polynomials-with-remainder

Let $A$ be a commutative ring with $1\neq0$, let $f,g\in A[X]$, and let $g$ be nonzero with an invertible leading coefficient. There are unique polynomials $q,r\in A[X]$ with
$$
f=qg+r\qquad\text{and}\qquad\deg r<\deg g.
$$
If $A$ is a subring of a commutative ring $B$, then $q$ and $r$ are also the quotient and the remainder of the division of $f$ by $g$ in $B[X]$.
:::

:::{prf:proof}
Let $m=\deg g$, and let $c$ be the leading coefficient of $g$.

*Existence.* We use induction on the degree of $f$. If $\deg f<m$, take $q=0$ and $r=f$. Let $n=\deg f\geq m$, and let $a$ be the leading
coefficient of $f$. The polynomials $f$ and $ac^{-1}X^{n-m}g$ have degree $n$ and the leading coefficient $a$. So
$f_1=f-ac^{-1}X^{n-m}g$ has a smaller degree than $f$, and by induction $f_1=q_1g+r$ with $\deg r<m$. Then $f=(ac^{-1}X^{n-m}+q_1)g+r$.

*Uniqueness.* Let $qg+r=q_1g+r_1$ with $\deg r<m$ and $\deg r_1<m$. Then $(q-q_1)g=r_1-r$ has a degree less than $m$. The unit $c$ is not a
zero divisor ({prf:ref}`prop-units-and-zero-divisors`(1)). So if $q-q_1$ were nonzero, then $(q-q_1)g$ would have the degree
$\deg(q-q_1)+m\geq m$ by {prf:ref}`prop-degree-of-sums-and-products`(2). Hence $q=q_1$ and $r=r_1$.

*Larger rings.* The element $c$ is a unit of $B$ as well, and $f=qg+r$ is a division with remainder in $B[X]$. By the uniqueness in $B[X]$
there is no other.
:::

The proof is the usual scheme for the division by hand. The remainder is zero if and only if $g$ divides $f$. So the last claim shows that it makes no
difference whether $g$ divides $f$ in $A[X]$ or in $B[X]$. Over a field one can divide by every nonzero polynomial. This makes $K[X]$ a
Euclidean domain, in which every ideal is generated by one element.

:::{prf:proposition} Quotient by a monic polynomial
:label: prop-quotient-by-a-monic-polynomial

Let $A$ be a commutative ring with $1\neq0$, let $g\in A[X]$ be monic of degree $n\geq1$, and let $x$ be the class of $X$ in the ring $A[X]/(g)$.

1. Every element of $A[X]/(g)$ can be written as $a_0+a_1x+\dots+a_{n-1}x^{n-1}$ with unique $a_0,\dots,a_{n-1}\in A$. In particular
   the map from $A$ to $A[X]/(g)$ is injective, and $x$ is a zero of $g$ in this ring.
1. Let $\varphi\colon A\to B$ be a homomorphism of commutative rings, and let $b\in B$ be a zero of the polynomial that $\varphi$ makes of $g$. There is exactly
   one homomorphism $A[X]/(g)\to B$ that extends $\varphi$ and takes $x$ to $b$.
1. Let $a,d\in A$. Then $A[X]/(X-a)$ is isomorphic to $A$, where $X$ corresponds to $a$, and $A[X]/(X^2-d)$ is isomorphic to the ring
   $A[\sqrt d\,]$ of {prf:ref}`thm-quadratic-extension-of-a-ring`, where $X$ corresponds to $\sqrt d$.
:::

:::{prf:proof}
(1) Two polynomials are in the same class if and only if $g$ divides their difference. By {prf:ref}`thm-division-of-polynomials-with-remainder`
every class contains exactly one polynomial of degree less than $n$, namely the remainder of each of its elements. This is the first claim. The constants have
a degree less than $n$, so different elements of $A$ are in different classes. The value $g(x)$ is the class of $g$, which is $0$.

(2) A homomorphism of this kind, composed with the map from $A[X]$ to $A[X]/(g)$, is the homomorphism $\psi$ of
{prf:ref}`thm-homomorphisms-from-a-polynomial-ring` for $\varphi$ and $b$. So there is at most one. Since $\psi(g)=0$, the map $\psi$ is zero on
the ideal $(g)$, and it induces a homomorphism of $A[X]/(g)$ by the universal property of the quotient ring ({prf:ref}`thm-quotient-ring`).

(3) By (2), with $B=A$ and the identity map, there is a homomorphism from $A[X]/(X-a)$ to $A$ that is the identity on $A$ and takes $x$ to $a$. It is
bijective, since by (1) every element of $A[X]/(X-a)$ is the class of exactly one constant. In the same way (2) gives a homomorphism from
$A[X]/(X^2-d)$ to $A[\sqrt d\,]$ that takes $a_0+a_1x$ to $a_0+a_1\sqrt d$. It is bijective by (1) and the definition of $A[\sqrt d\,]$.
:::

For example $\mathbb{C}$ is isomorphic to $\mathbb{R}[X]/(X^2+1)$. Let $F$ be the ring $A[X]/(X^2+X+1)$ for $A=\mathbb{Z}/2\mathbb{Z}$. It has the four elements $0$, $1$, $x$, and $x+1$.
Here $x(x+1)=x^2+x=-1=1$, so every nonzero element is a unit, and $F$ is a field with four elements. If $K$ is a field and $g\in K[X]$ is irreducible, then
$K[X]/(g)$ is a field in which $g$ has a zero ({prf:ref}`thm-adjoining-root`).

(sec-zeros-and-values-of-polynomials)=
## Zeros and values

:::{prf:proposition} Zeros and multiplicity
:label: prop-zeros-and-multiplicity

Let $A$ be a commutative ring with $1\neq0$, and let $f\in A[X]$ and $a\in A$.

1. The remainder of the division of $f$ by $X-a$ is the constant $f(a)$. So $a$ is a zero of $f$ if and only if $X-a$ divides $f$.
1. Let $f\neq0$. There are a unique integer $m\geq0$ and a unique polynomial $g\in A[X]$ with $f=(X-a)^mg$ and $g(a)\neq0$. The number $m$ is at
   most $\deg f$, and it is the largest integer $k$ for which $(X-a)^k$ divides $f$. It is called the *multiplicity* of $a$ in $f$.

A zero of $f$ is *simple* if its multiplicity is $1$, and *multiple* if its multiplicity is at least $2$.
:::

:::{prf:proof}
(1) We have $f=q(X-a)+r$ with $\deg r<1$, so $r$ is constant. The values at $a$ are $f(a)=q(a)\cdot0+r=r$.

(2) The polynomial $(X-a)^k$ is monic of degree $k$. If $f=(X-a)^kh$, then $\deg f=k+\deg h\geq k$ by {prf:ref}`prop-degree-of-sums-and-products`(2). So there is a
largest integer $m$ such that $(X-a)^m$ divides $f$, and $m\leq\deg f$. Let $f=(X-a)^mg$. If $g(a)$ were $0$, then $X-a$ would divide $g$ by (1), and $(X-a)^{m+1}$ would divide $f$.
So $g(a)\neq0$.

Let also $f=(X-a)^kh$ with $h(a)\neq0$. Then $k\leq m$ and $(X-a)^k\bigl(h-(X-a)^{m-k}g\bigr)=0$. Since $(X-a)^k$ is monic, its product with a nonzero polynomial is nonzero, and so
$h=(X-a)^{m-k}g$. As $h(a)\neq0$, it follows that $k=m$ and $h=g$.
:::

By (2) the multiplicity of $a$ is at least $1$ if and only if $a$ is a zero of $f$.

:::{prf:theorem} Number of zeros
:label: thm-number-of-zeros-of-a-polynomial

Let $A$ be an integral domain, and let $f\in A[X]$ be a nonzero polynomial of degree $n$. Let $a_1,\dots,a_k$ be different elements of $A$ with the
multiplicities $m_1,\dots,m_k$ in $f$. Then
$$
f=(X-a_1)^{m_1}\cdots(X-a_k)^{m_k}\,g
$$
with a polynomial $g\in A[X]$ for which $g(a_i)\neq0$ for $i=1,\dots,k$, and $m_1+\dots+m_k\leq n$. In particular $f$ has at most $n$ zeros in $A$.
:::

:::{prf:proof}
We prove the formula by induction on $k$. It is clear for $k=0$. Let $k\geq1$, and let $f=p\,h$ with $p=(X-a_1)^{m_1}\cdots(X-a_{k-1})^{m_{k-1}}$ and
$h(a_i)\neq0$ for $i<k$. Then $h\neq0$. Let $h=(X-a_k)^lg$ with $g(a_k)\neq0$. So $f=(X-a_k)^l\,pg$. The value of $pg$ at $a_k$ is the product of $g(a_k)$ and
of the powers $(a_k-a_i)^{m_i}$ with $i<k$. It is nonzero, because $A$ is an integral domain. By the uniqueness in
{prf:ref}`prop-zeros-and-multiplicity`(2), $l=m_k$. Moreover $h(a_i)=(a_i-a_k)^{m_k}g(a_i)$ for $i<k$, so $g(a_i)\neq0$.

The degree of $f$ is $m_1+\dots+m_k+\deg g$, and $\deg g\geq0$. Every zero has a multiplicity of at least $1$, so there are at most $n$ zeros.
:::

The theorem can be applied to the zeros of $f$ in every integral domain that contains $A$. For polynomials with integer coefficients modulo a prime
number it is {prf:ref}`prop-polynomial-congruences`.

:::{prf:theorem} Interpolation over a field
:label: thm-interpolation-over-a-field

Let $K$ be a field, let $a_0,\dots,a_n$ be different elements of $K$, and let $b_0,\dots,b_n\in K$. There is exactly one polynomial $f\in K[X]$ of degree at
most $n$ with $f(a_i)=b_i$ for $i=0,\dots,n$, namely
$$
f=\sum_{i=0}^nb_i\prod_{j\neq i}\frac{X-a_j}{a_i-a_j}.
$$
The polynomials in $K[X]$ with these values are the sums of $f$ and a multiple of $(X-a_0)\cdots(X-a_n)$.
:::

:::{prf:proof}
The product with the index $i$ has degree $n$. Its value is $1$ at $a_i$ and $0$ at $a_j$ for $j\neq i$. So $f$ has the given values, and its degree is at most
$n$. Let $h\in K[X]$ be another polynomial with these values. Then $a_0,\dots,a_n$ are zeros of $h-f$. If $h\neq f$, then
{prf:ref}`thm-number-of-zeros-of-a-polynomial` shows that $(X-a_0)\cdots(X-a_n)$ divides $h-f$, and the degree of $h-f$ is at least $n+1$. So the
degree of $h$ is greater than $n$. Conversely a multiple of $(X-a_0)\cdots(X-a_n)$ is zero at all $a_i$.
:::

For example the polynomial of degree at most $2$ over $\mathbb{Q}$ with the values $1$, $0$, $5$ at $0$, $1$, $2$ is
$\frac12(X-1)(X-2)+\frac52X(X-1)=3X^2-4X+1$. For real numbers the theorem is {prf:ref}`thm-lagrange-interpolation`. If also
derivatives are given, one speaks of Hermite interpolation ({prf:ref}`def-hermite-interpolation`).

:::{prf:proposition} Polynomials and polynomial functions
:label: prop-polynomials-and-polynomial-functions

Let $A$ be a commutative ring with $1\neq0$. A polynomial $f\in A[X]$ defines the function $a\mapsto f(a)$ from $A$ to $A$.

1. Let $A$ be an integral domain. If two polynomials of degree at most $n$ have the same values at $n+1$ different elements of $A$, then they are
   equal. So if $A$ is infinite, then different polynomials define different functions.
1. Let $K$ be a finite field with $q$ elements. Every function from $K$ to $K$ is defined by exactly one polynomial of degree less than $q$. Two
   polynomials in $K[X]$ define the same function if and only if $X^q-X$ divides their difference.
:::

:::{prf:proof}
(1) The difference of the two polynomials has degree at most $n$ and $n+1$ zeros. So it is $0$ by {prf:ref}`thm-number-of-zeros-of-a-polynomial`.

(2) The first claim is {prf:ref}`thm-interpolation-over-a-field` for the $q$ elements of $K$. By the same theorem two polynomials define the same function if and only if
$\prod_{a\in K}(X-a)$ divides their difference. This product is $X^q-X$ ({prf:ref}`thm-finite-field-order`(2)).
:::

(sec-derivatives-and-multiple-zeros)=
## Derivatives and multiple zeros

:::{prf:definition} Derivative of a polynomial
:label: def-derivative-of-a-polynomial

Let $A$ be a commutative ring with $1\neq0$. The *derivative* of a polynomial $f=\sum_{i\geq0}a_iX^i$ in $A[X]$ is the polynomial $f'=\sum_{i\geq1}ia_iX^{i-1}$. We set $f^{(0)}=f$ and
$f^{(i+1)}=(f^{(i)})'$.
:::

For $A=\mathbb{R}$ this is the derivative of the function defined by $f$. The definition needs no limits and makes sense over every ring.

:::{prf:proposition} Rules for derivatives, and the expansion at a point
:label: prop-rules-for-derivatives-and-expansion

Let $A$ be a commutative ring with $1\neq0$, and let $f,g\in A[X]$ and $a\in A$.

1. We have $(f+g)'=f'+g'$, $(af)'=af'$, $(fg)'=f'g+fg'$, $(f^m)'=mf^{m-1}f'$ for $m\geq1$, and $f(g)'=f'(g)\,g'$, where $f(g)$ is the
   composition of $f$ and $g$.
1. Let $f=\sum_{j=0}^na_jX^j$. There are unique elements $c_0,\dots,c_n\in A$ with
$$
  f=c_0+c_1(X-a)+\dots+c_n(X-a)^n,\qquad\text{and}\qquad c_i=\sum_{j=i}^n\binom jia_ja^{j-i}.
$$
   We have $c_0=f(a)$, if $n\geq1$ also $c_1=f'(a)$, and $i!\,c_i=f^{(i)}(a)$ for $0\leq i\leq n$.
1. If $f\neq0$, then the multiplicity of $a$ in $f$ is the smallest $i$ with $c_i\neq0$.
:::

:::{prf:proof}
(1) The first two rules are clear. Both sides of the third rule are additive in $f$ and in $g$ and compatible with factors in $A$. So it is enough to
take $f=X^i$ and $g=X^j$, and then both sides are $(i+j)X^{i+j-1}$, or $0$ if $i=j=0$. The rule for $f^m$ follows by induction on $m$. It is the last rule for $f=X^m$,
and the general case follows, since both sides of the last rule are additive in $f$ and compatible with factors in $A$, and both are zero if $f$ is constant.

(2) By {prf:ref}`thm-homomorphisms-from-a-polynomial-ring` there are homomorphisms from $A[X]$ to itself that are the identity on $A$ and take $X$ to $X+a$ and
to $X-a$. They are inverse to each other. So the equation $f=\sum_ic_i(X-a)^i$ is equivalent to $f(X+a)=\sum_ic_iX^i$, which says that the $c_i$ are the coefficients of
$f(X+a)=\sum_ja_j(X+a)^j$. This shows that they exist and are unique, and the binomial formula gives their values. In particular $c_0=f(a)$ and, if $n\geq1$,
$c_1=\sum_jja_ja^{j-1}=f'(a)$. By (1) the derivative of $(X-a)^k$ is $k(X-a)^{k-1}$ for $k\geq1$. So the $i$th derivative of $\sum_kc_k(X-a)^k$ is
$\sum_{k\geq i}k(k-1)\cdots(k-i+1)c_k(X-a)^{k-i}$. Its value at $a$ is $i!\,c_i$.

(3) Since $f\neq0$, some $c_i$ is nonzero. Let $m$ be the smallest such $i$. Then $f=(X-a)^mg$ with $g=\sum_{i=m}^nc_i(X-a)^{i-m}$, and $g(a)=c_m\neq0$.
:::

If all integers $i!$ with $i\leq n$ are invertible in $A$, for example if $A$ contains $\mathbb{Q}$, then $c_i=f^{(i)}(a)/i!$, and (2) is Taylor's formula. It is exact, without an
error term.

:::{prf:theorem} Multiplicity and derivatives
:label: thm-multiplicity-and-derivatives

Let $A$ be a commutative ring with $1\neq0$, let $f\in A[X]$ be nonzero, and let $a\in A$.

1. Let $f(a)=0$. Then $a$ is a simple zero of $f$ if and only if $f'(a)\neq0$.
1. Let $f=(X-a)^mg$ with $g(a)\neq0$, where $m$ is the multiplicity of $a$ in $f$. Then $f^{(i)}(a)=0$ for $i<m$, and $f^{(m)}(a)=m!\,g(a)$.
1. Let $A$ be an integral domain whose characteristic is $0$ or greater than $\deg f$. Then the multiplicity of $a$ in $f$ is the smallest $i\geq0$ with
   $f^{(i)}(a)\neq0$.
:::

:::{prf:proof}
Let $c_0,\dots,c_n$ be the coefficients of the expansion of $f$ at $a$, with $n=\deg f$ ({prf:ref}`prop-rules-for-derivatives-and-expansion`(2)).

(1) We have $c_0=f(a)=0$. By part (3) of the proposition the multiplicity of $a$ is $1$ if and only if $c_1=f'(a)$ is nonzero.

(2) The smallest $i$ with $c_i\neq0$ is $m$. So $f=(X-a)^m\sum_{i\geq m}c_i(X-a)^{i-m}$, and the sum is $g$, because $g$ is unique. Hence $c_m=g(a)$. The claim
follows from $f^{(i)}(a)=i!\,c_i$.

(3) The multiplicity $m$ is at most $\deg f$. So $m!$ is a product of positive integers that are smaller than the characteristic if this is not $0$. Hence $m!\neq0$ in
$A$, and $f^{(m)}(a)=m!\,g(a)\neq0$ by (2), while $f^{(i)}(a)=0$ for $i<m$.
:::

The condition in (3) is needed: in characteristic $p>0$ the polynomial $X^p$ has the zero $0$ with multiplicity $p$, and all its derivatives are zero. Over a field $K$ one can find out
without the zeros whether $f$ has a multiple zero in some larger field: this is the case if and only if there are no $u,v\in K[X]$ with $uf+vf'=1$
({prf:ref}`prop-separable-polynomials`).

(sec-irreducible-polynomials-of-small-degree)=
## Irreducible polynomials

The units of $K[X]$ are the nonzero constants. So a polynomial $f\in K[X]$ is irreducible in the sense of
{prf:ref}`def-irreducible-and-prime-elements` if and only if it is not constant and is not a product of two polynomials of smaller degree. By induction on the
degree every nonconstant polynomial in $K[X]$ is a product of irreducible ones.

:::{prf:proposition} Irreducible polynomials of small degree
:label: prop-irreducible-polynomials-of-small-degree

Let $K$ be a field and $f\in K[X]$.

1. If $\deg f=1$, then $f$ is irreducible. If $\deg f\geq2$ and $f$ is irreducible, then $f$ has no zero in $K$.
1. Let $\deg f$ be $2$ or $3$. Then $f$ is irreducible if and only if it has no zero in $K$.
1. Let $2\neq0$ in $K$, and let $f=aX^2+bX+c$ with $a\neq0$. Then $f$ has a zero in $K$ if and only if there is an $s\in K$ with $s^2=b^2-4ac$. In this case
   $f=a(X-z_1)(X-z_2)$ with $z_1=\frac{-b+s}{2a}$ and $z_2=\frac{-b-s}{2a}$.
:::

:::{prf:proof}
(1) Let $f=gh$. Then $\deg g+\deg h=\deg f$. If this is $1$, then $g$ or $h$ is a nonzero constant. If $\deg f\geq2$ and $f$ has the zero $a$, then $f=(X-a)g$ with
$\deg g\geq1$, so $f$ is not irreducible.

(2) Let $f$ be not irreducible. Then $f=gh$ with $\deg g,\deg h\geq1$ and $\deg g+\deg h\leq3$. So one of the factors has degree $1$. It is $uX+v$ with $u\neq0$, and $-v/u$ is a zero of it and of $f$. The
converse is (1).

(3) If $z\in K$ is a zero of $f$, then $(2az+b)^2=4a(az^2+bz+c)+b^2-4ac=b^2-4ac$. Conversely let $s^2=b^2-4ac$. Then $z_1+z_2=-\frac ba$ and $z_1z_2=\frac{b^2-s^2}{4a^2}=\frac ca$, and so
$a(X-z_1)(X-z_2)=aX^2-a(z_1+z_2)X+az_1z_2=f$.
:::

For example $X^3-2$ is irreducible over $\mathbb{Q}$, because it has no rational zero ({prf:ref}`prop-rational-roots`). The next result is the case of the real numbers. That an irreducible real polynomial has degree at most $2$
is {prf:ref}`cor-real-polynomial-factors`, a consequence of the fundamental theorem of algebra ({prf:ref}`thm-fundamental-theorem-algebra`).

:::{prf:proposition} Zeros and factors of real polynomials
:label: prop-zeros-of-real-polynomials

Let $f\in\mathbb{R}[X]$ be nonzero.

1. A complex number $z$ and its conjugate $\overline z$ have the same multiplicity in $f$.
1. If $\deg f$ is odd, then $f$ has a real zero.
1. The polynomial $f$ is irreducible in $\mathbb{R}[X]$ if and only if it has degree $1$, or $f=aX^2+bX+c$ with $a\neq0$ and $b^2-4ac<0$.
:::

:::{prf:proof}
(1) The map from $\mathbb{C}[X]$ to itself that replaces the coefficients by their conjugates is a homomorphism, and it does not change $f$. We denote it by $g\mapsto\overline g$. If
$f=(X-z)^mg$ with $g(z)\neq0$, then $f=(X-\overline z)^m\,\overline g$, and $\overline g(\overline z)=\overline{g(z)}\neq0$.

(2) By {prf:ref}`cor-real-polynomial-factors` the polynomial $f$ is a product of real polynomials of degree $1$ and $2$. If its degree is odd, then there is a factor of degree $1$, and this factor has a real zero.

(3) By the same corollary an irreducible polynomial in $\mathbb{R}[X]$ has degree $1$ or $2$. Polynomials of degree $1$ are irreducible. By
{prf:ref}`prop-irreducible-polynomials-of-small-degree` the polynomial $aX^2+bX+c$ with $a\neq0$ is irreducible if and only if $b^2-4ac$ is not a square in $\mathbb{R}$, that is, if it is negative.
:::

:::{prf:example} What can fail
:label: ex-polynomials-what-can-fail

1. Over $\mathbb{Z}/4\mathbb{Z}$ we have $(1+2X)^2=1+4X+4X^2=1$. So the degree of a product can be smaller than the sum of the degrees, and a unit of $A[X]$ need not be constant.
1. Over $\mathbb{Z}/8\mathbb{Z}$ the polynomial $X^2-1$ of degree $2$ has the four zeros $1$, $3$, $5$, and $7$, and the two factorisations $(X-1)(X+1)$ and $(X-3)(X+3)$.
1. In $\mathbb{Z}[X]$ there is no division of $X^2$ by $2X$ with a remainder of degree less than $1$, since the coefficient of $X^2$ in every multiple of $2X$ is even. So the
   leading coefficient of the divisor has to be invertible.
1. Over the field $\mathbb{Z}/3\mathbb{Z}$ the nonzero polynomial $X^3-X=X(X-1)(X+1)$ defines the zero function. Its derivative is the constant $3X^2-1=-1$, so its zeros are simple.
1. The polynomial $X^4+1$ has no real zero. But it is not irreducible in $\mathbb{R}[X]$, because $X^4+1=(X^2+1)^2-2X^2=(X^2+\sqrt2X+1)(X^2-\sqrt2X+1)$. So
   {prf:ref}`prop-irreducible-polynomials-of-small-degree`(2) ends with degree $3$.
:::

% history

The bound for the number of the zeros is older than abstract fields. Gauss proved in 1801 that a
congruence of degree $m$ modulo a prime number has at most $m$ solutions (Art. 43 of
{cite}`Gauss1801`). In his dissertation of 1799 he had treated the factorisation of real polynomials
into factors of degree $1$ and $2$ (Articles 2 and 4, pp. 4 and 6–7 of {cite}`Gauss1799`). Cauchy's
*Cours d'analyse* of 1821 proves that a real polynomial of odd degree has a real zero, because its
values at large positive and at large negative numbers have different signs (Chapter X, § 1, p. 330
of {cite}`Cauchy1821`). Dickson's book of 1901 uses Lagrange's interpolation formula to show that
every permutation of a finite field with $q$ elements is given by a polynomial of degree less than
$q$, and that this polynomial is unique (§§ 77 and 78, p. 55 of {cite}`Dickson1901`).

In his paper of 1910 on the theory of fields Steinitz introduces a polynomial as an expression that
is determined by its coefficients, and not as a function. He shows that the degrees are added in a
product, and he recalls that division with remainder is possible in a unique way and that the
greatest common divisor of two polynomials over a field is a combination of them (§ 5, pp. 183–186
of {cite}`Steinitz1910`). The factor $X-a$ and the bound for the number of the zeros follow § 6, p.
192 of {cite}`Steinitz1910`. He defines the derivative by its formula, derives the rules for sums,
products, powers, and compositions (§ 9, pp. 210–212 of {cite}`Steinitz1910`), and studies multiple
zeros also in characteristic $p$ (§ 10, pp. 212–215 of {cite}`Steinitz1910`).

The treatise of Bourbaki develops the theory over an arbitrary commutative ring: the degree of a
product if a leading coefficient is not a zero divisor, division by a polynomial with an
invertible leading coefficient, multiplicities, and Taylor's formula without denominators (Chapter
IV, § 1, nos. 4 to 8, and § 2, nos. 1 to 3, pp. 6–17 of {cite}`Bourbaki1981Algebre`). The text was
also compared with the books of Hungerford (Sections III.5 and III.6, pp. 149–161 of
{cite}`Hungerford1980`), Artin (Sections 11.2 and 11.3, pp. 325–334 of {cite}`Artin2011`), Knapp
(Section I.3, pp. 9–15, and Section IV.5, pp. 148–154 of {cite}`Knapp2016a`), and Rotman (pp.
59–69 of {cite}`Rotman2015`).

% formalisation-note

The formalisation links to Mathlib on this page point to the directory `Mathlib/Algebra/Polynomial`: to the files of its folder `Degree` and to `Basic.lean`,
`Eval/Defs.lean`, `Monomial.lean`, `Div.lean`, `Derivative.lean`, and `FieldDivision.lean` (by Chris Hughes, Johannes Hölzl, Kim Morrison, and Jens Wagemaker),
`RingDivision.lean` and `Roots.lean` (by the same authors and Johan Commelin), `Taylor.lean` and `HasseDeriv.lean` (by Johan Commelin), and
`SpecificDegree.lean` (by Anne Baanen and Alex J. Best). They also point to `Mathlib/RingTheory/AdjoinRoot.lean` (by Mario Carneiro and Chris Hughes),
`Mathlib/RingTheory/Polynomial/Quotient.lean` (by Kenny Lau, David Kurniadi Angdinata, Devon Tuma, and Riccardo Brasca),
`Mathlib/RingTheory/Polynomial/SmallDegreeVieta.lean` (by Qinchuan Zhang), `Mathlib/LinearAlgebra/Lagrange.lean` (by Kenny Lau and Wrenna Robson),
`Mathlib/FieldTheory/Finite/Basic.lean` (by Chris Hughes, Joey van Langen, and Casper Putz), `Mathlib/Algebra/QuadraticDiscriminant.lean` (by Zhouhang Zhou),
`Mathlib/Analysis/Complex/Polynomial/Basic.lean` (by Chris Hughes, Junyan Xu, and Yury Kudryashov), `Mathlib/FieldTheory/IsRealClosed/Basic.lean` (by Artie
Khovanov), and `Mathlib/FieldTheory/IsRealClosed/Real.lean` (by Angus Joshi). In Mathlib a polynomial is a function with finite support from the natural numbers
to the ring of coefficients, and division with remainder is defined for monic divisors over a ring and for all divisors over a field. A degree is a natural
number or the symbol $\bot$, which is the degree of $0$; there is also a version with values in the natural numbers, in which the degree of $0$ is $0$. The
links to Tau Ceti (by the Tau Ceti contributors) point to `TauCeti/Algebra/Polynomial/Taylor.lean`, on the coefficients of an expansion, to
`TauCeti/Algebra/QuadraticAlgebra/AdjoinRoot.lean`, on the quotient by a polynomial of degree $2$, to `TauCeti/FieldTheory/Finite/ProdXSubC.lean`, on the
product of all $X-a$ over a finite field, and to `TauCeti/Algebra/Polynomial/RealClosed/Quadratic.lean`, on irreducible polynomials of degree $2$.
