(sec-real-closed)=
# Real closed fields

A real closed field is a real field with no proper real algebraic extension.
Such a field has a unique ordering, its positive elements are the squares, and
adjoining a square root of $-1$ makes it algebraically closed; polynomials
over it behave as real polynomials do, with the intermediate value property,
Rolle's theorem and Sturm's count of roots. Every ordered field has a real
closure, unique up to a unique isomorphism, and the Tarski–Seidenberg
principle transfers elementary statements between real closed fields. Artin
used this theory to solve Hilbert's 17th problem.

:::{prf:definition} Real closed field
:label: def-real-closed

A *real closed field* is a real field with no real algebraic extension
other than itself (Definition 1.2.1 of {cite}`BochnakCosteRoy1998`).
:::

:::{prf:theorem}
:label: thm-real-closed-characterisations

For a field $F$ the following are equivalent
(Theorem 1.2.2 of {cite}`BochnakCosteRoy1998`):

1. $F$ is real closed;
1. $F$ has a unique ordering, whose positive cone is the set of squares,
   and every polynomial of odd degree over $F$ has a root in $F$;
1. $F[i]=F[X]/(X^2+1)$ is an algebraically closed field.
:::

:::{prf:example}
:label: ex-real-closed-fields

The field $\mathbb{R}$ is real closed, and so is the field of real algebraic
numbers. The field of Puiseux series $\sum_{i\geq k}a_iX^{i/q}$ with real
coefficients is real closed, since adjoining $i$ gives the algebraically
closed field of complex Puiseux series
(Example 1.2.3 of {cite}`BochnakCosteRoy1998`).
:::

:::{prf:proposition} Intermediate values
:label: prop-ivt

Let $R$ be a real closed field, $f\in R[X]$ and $a<b$ in $R$. If
$f(a)f(b)<0$, then $f$ has a root in $]a,b[$
(Proposition 1.2.4 of {cite}`BochnakCosteRoy1998`). If $f(a)=f(b)=0$, then $f'$ has
a root in $]a,b[$ (Proposition 1.2.5 of {cite}`BochnakCosteRoy1998`); hence there
is $c\in\,]a,b[$ with $f(b)-f(a)=(b-a)f'(c)$, and $f$ is strictly increasing on
$[a,b]$ if $f'>0$ on $]a,b[$ (Corollaries 1.2.6
and 1.2.7 of {cite}`BochnakCosteRoy1998`).
:::

:::{prf:proof}
By {prf:ref}`thm-real-closed-characterisations`, the irreducible factors
of $f$ are linear or of the form $(X-c)^2+d^2$, which never changes sign. If
$f(a)$ and $f(b)$ have opposite signs, so do $g(a)$ and $g(b)$ for some linear
factor $g$, whose root lies in $]a,b[$
(Proposition 1.2.4 of {cite}`BochnakCosteRoy1998`).
:::

:::{prf:theorem} Sturm's theorem
:label: thm-sturm

Let $R$ be a real closed field and $f\in R[X]$. The *Sturm sequence* of
$f$ is $f_0=f$, $f_1=f'$ and $f_i=f_{i-1}q_i-f_{i-2}$ with
$\deg f_i<\deg f_{i-1}$, until $f_k$ is a greatest common divisor of $f$ and
$f'$. If $a<b$ are not roots of $f$, then the number of roots of $f$ in
$]a,b[$ is $v(a)-v(b)$, where $v(x)$ is the number of sign changes in the
sequence $f_0(x),\dots,f_k(x)$
(Definition 1.2.8 and Corollary 1.2.10 of {cite}`BochnakCosteRoy1998`).
:::

:::{prf:definition} Real closure
:label: def-real-closure

A *real closure* of an ordered field $(F,<)$ is a real closed algebraic
extension of $F$ whose ordering extends that of $F$
(Definition 1.3.1 of {cite}`BochnakCosteRoy1998`).
:::

:::{prf:theorem}
:label: thm-real-closure

Every ordered field has a real closure, and between two real closures of the
same ordered field there is a unique isomorphism over $F$
(Theorem 1.3.2 of {cite}`BochnakCosteRoy1998`). If $R$ is a real closure of
$(F,<)$ and $R'$ is a real closed field containing $F$ whose ordering extends
that of $F$, there is a unique homomorphism $R\to R'$ over $F$
(Proposition 1.3.4 of {cite}`BochnakCosteRoy1998`).
:::

:::{prf:example}
:label: ex-real-closures

The real closure of $\mathbb{Q}$ is the field of real algebraic numbers. The
real closure of $\mathbb{R}(X)$ with the ordering $0_+$ of
{prf:ref}`ex-orderings-rx` is the field of real Puiseux series that are
algebraic over $\mathbb{R}(X)$ (Example 1.3.6 of {cite}`BochnakCosteRoy1998`).
:::

:::{prf:proposition}
:label: prop-extending-orderings

Let $(F,<)$ be an ordered field and $F(a)$ a finite extension with minimal
polynomial $f$ of $a$. The orderings of $F(a)$ extending that of $F$
correspond to the roots of $f$ in the real closure of $(F,<)$, and their
number is congruent to $[F(a):F]$ modulo $2$
(Proposition 1.3.7 of {cite}`BochnakCosteRoy1998`).
:::

:::{prf:theorem} Tarski–Seidenberg principle
:label: thm-tarski-seidenberg

For polynomials $f_1(X,Y),\dots,f_s(X,Y)$ with integer coefficients, in a
variable $X$ and variables $Y=(Y_1,\dots,Y_n)$, and a choice of signs
$\epsilon_i\in\{-1,0,1\}$, there is a boolean combination $B(Y)$ of
polynomial equations and inequalities with integer coefficients such that,
for every real closed field $R$ and every $y\in R^n$, the system of sign
conditions $\operatorname{sign}f_i(X,y)=\epsilon_i$ has a solution $x\in R$ if
and only if $B(y)$ holds in $R$ (Theorem 1.4.2 of {cite}`BochnakCosteRoy1998`).
:::

:::{prf:theorem} Artin's solution of Hilbert's 17th problem
:label: thm-hilbert-17

Let $R$ be a real closed field and $f\in R[X_1,\dots,X_n]$. If $f(x)\geq0$
for every $x\in R^n$, then $f$ is a sum of squares in the field of rational
functions $R(X_1,\dots,X_n)$ (Theorem 6.1.1 of {cite}`BochnakCosteRoy1998`).
Bochnak, Coste and Roy attribute the solution to Artin
(Section 6.1 of {cite}`BochnakCosteRoy1998`).
:::

:::{prf:proof}
If $f$ is not a sum of squares, {prf:ref}`prop-cone-intersection`
gives an ordering of $R(X_1,\dots,X_n)$ in which $f<0$. In a real closure $K$
of this ordered field, $-f$ has a non-zero square root, so there is an
$R$-algebra homomorphism $R[X_1,\dots,X_n][T]/(fT^2+1)\to K$; the Artin–Lang
homomorphism theorem (Theorem 4.1.2 of {cite}`BochnakCosteRoy1998`), which
Bochnak, Coste and Roy derive from the Tarski–Seidenberg principle, then gives
one into $R$, that is, a point of $R^n$ where $f<0$
(Theorem 6.1.1 of {cite}`BochnakCosteRoy1998`).
:::
