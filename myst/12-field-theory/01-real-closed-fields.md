(sec-real-closed)=
# Real closed fields

A real closed field is a real field with no proper real algebraic extension.
Such a field has a unique ordering, its positive elements are the squares, and
adjoining a square root of $-1$ makes it algebraically closed; polynomials
over it behave as real polynomials do, with the intermediate value property,
Rolle's theorem, and Sturm's count of roots. Every ordered field has a real
closure, unique up to a unique isomorphism, and the Tarski–Seidenberg
principle transfers elementary statements between real closed fields. The theory
answers Hilbert's 17th problem: a polynomial that is nowhere negative is a sum of squares of
rational functions.

:::{prf:definition} Real closed field
:label: def-real-closed

A *real closed field* is a real field with no real algebraic extension
other than itself.
:::

:::{prf:theorem}
:label: thm-real-closed-characterisations

For a field $F$ the following are equivalent:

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
closed field of complex Puiseux series.
:::

:::{prf:proposition} Intermediate values
:label: prop-ivt

Let $R$ be a real closed field, $f\in R[X]$, and $a<b$ in $R$. If
$f(a)f(b)<0$, then $f$ has a root in $]a,b[$. If $f(a)=f(b)=0$, then $f'$ has
a root in $]a,b[$; hence there
is $c\in\,]a,b[$ with $f(b)-f(a)=(b-a)f'(c)$, and $f$ is strictly increasing on
$[a,b]$ if $f'>0$ on $]a,b[$.
:::

:::{prf:proof}
By {prf:ref}`thm-real-closed-characterisations`, the irreducible factors
of $f$ are linear or of the form $(X-c)^2+d^2$, which never changes sign. If
$f(a)$ and $f(b)$ have opposite signs, so do $g(a)$ and $g(b)$ for some linear
factor $g$, whose root lies in $]a,b[$.
:::

:::{prf:theorem} Sturm's theorem
:label: thm-sturm

Let $R$ be a real closed field and $f\in R[X]$. The *Sturm sequence* of
$f$ is $f_0=f$, $f_1=f'$, and $f_i=f_{i-1}q_i-f_{i-2}$ with
$\deg f_i<\deg f_{i-1}$, until $f_k$ is a greatest common divisor of $f$ and
$f'$. If $a<b$ are not roots of $f$, then the number of roots of $f$ in
$]a,b[$ is $v(a)-v(b)$, where $v(x)$ is the number of sign changes in the
sequence $f_0(x),\dots,f_k(x)$.
:::

:::{prf:definition} Real closure
:label: def-real-closure

A *real closure* of an ordered field $(F,<)$ is a real closed algebraic
extension of $F$ whose ordering extends that of $F$.
:::

:::{prf:theorem}
:label: thm-real-closure

Every ordered field has a real closure, and between two real closures of the
same ordered field there is a unique isomorphism over $F$. If $R$ is a real closure of
$(F,<)$ and $R'$ is a real closed field containing $F$ whose ordering extends
that of $F$, there is a unique homomorphism $R\to R'$ over $F$.
:::

:::{prf:example}
:label: ex-real-closures

The real closure of $\mathbb{Q}$ is the field of real algebraic numbers. The
real closure of $\mathbb{R}(X)$ with the ordering $0_+$ of
{prf:ref}`ex-orderings-rx` is the field of real Puiseux series that are
algebraic over $\mathbb{R}(X)$.
:::

:::{prf:proposition}
:label: prop-extending-orderings

Let $(F,<)$ be an ordered field and $F(a)$ a finite extension with minimal
polynomial $f$ of $a$. The orderings of $F(a)$ extending that of $F$
correspond to the roots of $f$ in the real closure of $(F,<)$, and their
number is congruent to $[F(a):F]$ modulo $2$.
:::

:::{prf:theorem} Tarski–Seidenberg principle
:label: thm-tarski-seidenberg

For polynomials $f_1(X,Y),\dots,f_s(X,Y)$ with integer coefficients, in a
variable $X$ and variables $Y=(Y_1,\dots,Y_n)$, and a choice of signs
$\epsilon_i\in\{-1,0,1\}$, there is a boolean combination $B(Y)$ of
polynomial equations and inequalities with integer coefficients such that,
for every real closed field $R$ and every $y\in R^n$, the system of sign
conditions $\operatorname{sign}f_i(X,y)=\epsilon_i$ has a solution $x\in R$ if
and only if $B(y)$ holds in $R$.
:::

:::{prf:theorem} Hilbert's 17th problem
:label: thm-hilbert-17

Let $R$ be a real closed field and $f\in R[X_1,\dots,X_n]$. If $f(x)\geq0$
for every $x\in R^n$, then $f$ is a sum of squares in the field of rational
functions $R(X_1,\dots,X_n)$.
:::

:::{prf:proof}
If $f$ is not a sum of squares, {prf:ref}`prop-cone-intersection`
gives an ordering of $R(X_1,\dots,X_n)$ in which $f<0$. In a real closure $K$
of this ordered field, $-f$ has a non-zero square root, so there is an
$R$-algebra homomorphism $R[X_1,\dots,X_n][T]/(fT^2+1)\to K$; the Artin–Lang
homomorphism theorem, which follows from the Tarski–Seidenberg principle, then gives
one into $R$, that is, a point of $R^n$ where $f<0$.
:::

% history

Sturm announced a way of counting the real roots of a polynomial in 1829 and published the proof
in 1835 {cite:p}`Sturm1835`. Real closed fields are due to Artin and Schreier, in a paper of
1927 {cite:p}`ArtinSchreier1927`. They showed that such a field has only one ordering, that its
polynomials of odd degree have roots, and that it becomes algebraically closed when a square
root of $-1$ is adjoined. They also proved that an ordered field has a real closure, unique up
to a unique isomorphism, with Sturm's theorem as the main tool for the uniqueness.

The aim of the theory was a question of Hilbert, who had proved in 1893 that a polynomial in two
variables that is nowhere negative is a sum of squares of rational functions
{cite:p}`Hilbert1893`, and in 1900 asked for the same in any number of variables, as the
seventeenth problem of the address in Paris {cite:p}`Hilbert1900`. Artin answered it in the
paper that follows the one with Schreier {cite:p}`Artin1927`. Artin's proof went from an
ordering of the field of rational functions to a point by specialization, an argument that Lang
replaced in 1953 by one with real places {cite:p}`Lang1953`. Tarski's decision method for the
elementary algebra of the real numbers was announced in 1931 and published in 1948
{cite:p}`Tarski1948`; Seidenberg gave another in 1954 {cite:p}`Seidenberg1954`. In 1955 A.
Robinson derived the solution of Hilbert's problem from the logical properties of real closed
fields that follow from this method {cite:p}`Robinson1955`.

The text follows the book of Bochnak, Coste, and Roy {cite:p}`BochnakCosteRoy1998`. Their proof
of {prf:ref}`thm-hilbert-17` is in essence that of Robinson: the Artin–Lang homomorphism theorem
is deduced from the Tarski–Seidenberg principle, and they took the idea of the proof of the
principle from Hörmander (Bibliographic Notes of Chapters 1 and 4, Section 6.6 of
{cite}`BochnakCosteRoy1998`).
