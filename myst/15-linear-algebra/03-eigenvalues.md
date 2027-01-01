(sec-eigenvalues)=
# Eigenvalues and the characteristic polynomial

An eigenvector of a linear map from a vector space to itself is a nonzero vector that the map multiplies by a scalar; this scalar is the
corresponding eigenvalue. On a finite-dimensional space the eigenvalues are the zeros, in the field of scalars, of the characteristic
polynomial, which is computed as a determinant. For example, the matrix with rows $(2,1)$ and $(1,2)$ has the characteristic polynomial
$(t-2)^2-1=(t-1)(t-3)$ and the eigenvectors $(1,-1)$ and $(1,1)$, for the eigenvalues $1$ and $3$.

This page contains the trace ({prf:ref}`def-matrix-trace` and {prf:ref}`prop-trace-of-a-product`); the characteristic polynomial of
a matrix over a commutative ring and of an endomorphism ({prf:ref}`def-characteristic-polynomial-endomorphism`), with its coefficients and rules for its
computation ({prf:ref}`prop-characteristic-polynomial`); the Cayley–Hamilton theorem ({prf:ref}`thm-cayley-hamilton`); the characteristic
polynomials of $AB$ and $BA$ ({prf:ref}`prop-characteristic-polynomials-of-products`); eigenvalues, eigenvectors, and eigenspaces
({prf:ref}`def-eigenvalue`), with the independence of eigenvectors ({prf:ref}`thm-independence-of-eigenvectors`); the minimal polynomial of
an endomorphism ({prf:ref}`def-minimal-polynomial-endomorphism` and {prf:ref}`prop-minimal-polynomial-endomorphism`); the description of the
eigenvalues as the zeros of the characteristic and of the minimal polynomial, and their existence over algebraically closed fields
({prf:ref}`thm-eigenvalues-as-zeros`); the trace and the determinant in terms of the eigenvalues
({prf:ref}`cor-trace-determinant-eigenvalues`); nilpotent endomorphisms ({prf:ref}`prop-nilpotent-endomorphisms`); and examples
({prf:ref}`ex-eigenvalue-examples`).

**Conventions.** On this page $R$ is a commutative ring with unit element, $K$ is a field, and $m,n\geq0$ are integers. Matrices, their
determinants, bases of modules, and the matrix of an endomorphism are as on the page Determinants ({prf:ref}`def-determinant`
and {prf:ref}`def-determinant-endomorphism`). If $p=\sum_kc_kt^k$ is a polynomial with coefficients in $R$ and $f$ is an endomorphism of a module, then
$p(f)=\sum_kc_kf^k$, where $f^0$ is the identity, and $p(A)$ is defined in the same way for a square matrix $A$. For fixed $f$ the map
$p\mapsto p(f)$ respects sums and products, and the endomorphisms $p(f)$ commute with each other. The scalar $\lambda$ also denotes the
endomorphism $v\mapsto\lambda v$. A polynomial is *monic* if its leading coefficient is $1$.

:::{prf:definition} Trace of a matrix
:label: def-matrix-trace

The *trace* of a matrix $A=(a_{ij})\in M_n(R)$ is $\operatorname{tr}A=a_{11}+a_{22}+\dots+a_{nn}$.
:::

:::{prf:proposition} Trace of a product
:label: prop-trace-of-a-product

If $A\in M_{m,n}(R)$ and $B\in M_{n,m}(R)$, then $\operatorname{tr}(AB)=\operatorname{tr}(BA)$. In particular
$\operatorname{tr}(P^{-1}AP)=\operatorname{tr}A$ for $A\in M_n(R)$ and every invertible $P\in M_n(R)$.
:::

:::{prf:proof}
Both traces are equal to $\sum_{i=1}^m\sum_{j=1}^na_{ij}b_{ji}$. For the second statement apply this to $P^{-1}A$ and $P$.
:::

For the derivative of the determinant of a curve of endomorphisms see {prf:ref}`lem-derivative-of-the-determinant`.

:::{prf:definition} Characteristic polynomial
:label: def-characteristic-polynomial-endomorphism

The *characteristic polynomial* of a matrix $A\in M_n(R)$ is the determinant
$$
\chi_A=\det(t\,1_n-A)\in R[t]
$$
of a matrix with entries in the polynomial ring $R[t]$. Let $M$ be a module over $R$ with a finite basis, let $f$ be an endomorphism of $M$,
and let $A$ be its matrix with respect to a basis. The *characteristic polynomial* of $f$ is $\chi_f=\chi_A$, and the *trace* of $f$ is
$\operatorname{tr}f=\operatorname{tr}A$. They do not depend on the basis. If $R\neq0$, another basis has $n$ elements too by
{prf:ref}`prop-bases-of-free-modules`(1), and the matrix of $f$ with respect to it is $P^{-1}AP$ with an invertible matrix $P$. As
$t\,1_n-P^{-1}AP=P^{-1}(t\,1_n-A)P$, {prf:ref}`thm-determinant-product` and {prf:ref}`prop-trace-of-a-product` apply. For $R=0$ all
characteristic polynomials and all traces are equal.
:::

:::{prf:proposition} Coefficients and computation of the characteristic polynomial
:label: prop-characteristic-polynomial

Let $A\in M_n(R)$.

1. We have $\chi_A=\sum_{k=0}^n(-1)^ks_k(A)\,t^{n-k}$, where $s_k(A)$ is the sum of the principal $k$-minors of $A$. In particular
   $\chi_A$ is monic of degree $n$ if $R\neq0$, its constant term is $(-1)^n\det A$, and the coefficient of $t^{n-1}$ is
   $-\operatorname{tr}A$ if $n\geq1$.
1. The transposed matrix $A^{\mathsf T}$ has the characteristic polynomial $\chi_A$. If $\varphi\colon R\to S$ is a homomorphism of
   commutative rings, then $\chi_{\varphi(A)}$ arises from $\chi_A$ by application of $\varphi$ to the coefficients.
1. If $A=\begin{pmatrix}B&C\\0&D\end{pmatrix}$ or $A=\begin{pmatrix}B&0\\C&D\end{pmatrix}$ with square matrices $B$ and $D$, then
   $\chi_A=\chi_B\chi_D$. If $a_{ij}=0$ for all $i>j$, then $\chi_A=(t-a_{11})\cdots(t-a_{nn})$.
1. Let $f$ be an endomorphism of a finite-dimensional vector space $V$ and let $U$ be a subspace with $f(U)\subseteq U$. Then
   $\chi_f=\chi_{f|_U}\chi_{\bar f}$, where $\bar f$ is the endomorphism of $V/U$ given by $f$.
:::

:::{prf:proof}
(1) Let $v_1,\dots,v_n$ be the columns of $A$. The $j$-th column of $t\,1_n-A$ is $te_j-v_j$. As the determinant is linear in each column,
$$
\chi_A=\sum_{J\subseteq\{1,\dots,n\}}t^{n-|J|}(-1)^{|J|}\det A^{(J)},
$$
where $A^{(J)}$ has the $j$-th column $v_j$ for $j\in J$ and $e_j$ for $j\notin J$. If we permute the rows and the columns of $A^{(J)}$ in
the same way, so that the indices in $J$ come first, in their order, the determinant is multiplied by the square of a sign, and the matrix becomes

$$
\begin{pmatrix}A_J&0\\ {}*&1_{n-|J|}\end{pmatrix},
$$

where $A_J$ consists of the entries $a_{ij}$ with $i,j\in J$. So $\det A^{(J)}=\det A_J$ by {prf:ref}`prop-determinant-rules`(3). For
$k=0$, $k=1$, and $k=n$ the sum $s_k(A)$ is $1$, $\operatorname{tr}A$, and $\det A$.

(2) and (3) follow from {prf:ref}`prop-determinant-transpose` and {prf:ref}`prop-determinant-rules`, applied to $t\,1_n-A$
over $R[t]$. (4) In a basis of $V$ that extends a basis of $U$ ({prf:ref}`thm-existence-of-bases`) the matrix of $f$ has the first form
in (3), where $B$ is the matrix of $f|_U$ and $D$ is the matrix of $\bar f$.
:::

:::{prf:theorem} Cayley–Hamilton theorem
:label: thm-cayley-hamilton

For every matrix $A\in M_n(R)$ we have $\chi_A(A)=0$. For every endomorphism $f$ of a module over $R$ with a finite basis we have $\chi_f(f)=0$.
:::

:::{prf:proof}
The second statement follows from the first, since the matrix of $p(f)$ is $p(A)$ if $A$ is the matrix of $f$. Let
$B=\operatorname{adj}(t\,1_n-A)$. We sort its entries by the powers of $t$ and write $B=\sum_{k=0}^dt^kB_k$ with $B_k\in M_n(R)$, and
$\chi_A=\sum_{k=0}^{d+1}c_kt^k$, where $d$ is large enough. By {prf:ref}`thm-adjugate-inverse` over the ring $R[t]$ we have
$(t\,1_n-A)B=\chi_A\,1_n$. The coefficients of $t^k$ on both sides are
$$
B_{k-1}-AB_k=c_k1_n\qquad(0\leq k\leq d+1),
$$
where $B_{-1}=B_{d+1}=0$. We multiply this equation by $A^k$ from the left and add. This gives
$$
\chi_A(A)=\sum_{k=0}^{d+1}\bigl(A^kB_{k-1}-A^{k+1}B_k\bigr)=A^0B_{-1}-A^{d+2}B_{d+1}=0.
$$
:::

:::{prf:proposition} Characteristic polynomials of $AB$ and $BA$
:label: prop-characteristic-polynomials-of-products

Let $A\in M_{m,n}(R)$ and $B\in M_{n,m}(R)$. Then
$$
t^n\chi_{AB}=t^m\chi_{BA}\qquad\text{and}\qquad\det(1_m+AB)=\det(1_n+BA).
$$
In particular $\chi_{AB}=\chi_{BA}$ if $m=n$.
:::

:::{prf:proof}
Over $R[t]$ we have

$$
\begin{aligned}
\begin{pmatrix}t\,1_m&A\\B&1_n\end{pmatrix}\begin{pmatrix}1_m&0\\-B&1_n\end{pmatrix}&=\begin{pmatrix}t\,1_m-AB&A\\0&1_n\end{pmatrix},\\
\begin{pmatrix}1_m&0\\-B&t\,1_n\end{pmatrix}\begin{pmatrix}t\,1_m&A\\B&1_n\end{pmatrix}&=\begin{pmatrix}t\,1_m&A\\0&t\,1_n-BA\end{pmatrix}.
\end{aligned}
$$
Let $d$ be the determinant of the matrix that occurs in both products. By {prf:ref}`thm-determinant-product` and
{prf:ref}`prop-determinant-rules` the first equation gives $d=\chi_{AB}$, and the second gives $t^nd=t^m\chi_{BA}$. For $m=n$ we can
cancel the power of $t$. For $t=1$ we get $\det(1_m-AB)=\det(1_n-BA)$, and we replace $A$ by $-A$.
:::

:::{prf:definition} Eigenvalues, eigenvectors, and eigenspaces
:label: def-eigenvalue

Let $V$ be a vector space over $K$, of any dimension, let $f$ be an endomorphism of $V$, and let $\lambda\in K$. The *eigenspace* of
$f$ for $\lambda$ is the subspace
$$
E_\lambda(f)=\ker(f-\lambda)=\{v\in V: f(v)=\lambda v\}.
$$
The scalar $\lambda$ is an *eigenvalue* of $f$ if $E_\lambda(f)\neq\{0\}$, and then the vectors $v\neq0$ in $E_\lambda(f)$ are the
*eigenvectors* of $f$ for $\lambda$. The eigenvalues and eigenvectors of a matrix $A\in M_n(K)$ are those of the endomorphism
$x\mapsto Ax$ of $K^n$.
:::

:::{prf:theorem} Independence of eigenvectors
:label: thm-independence-of-eigenvectors

Let $f$ be an endomorphism of a vector space $V$ over $K$, and let $\lambda_1,\dots,\lambda_k\in K$ be distinct. If $v_i\in E_{\lambda_i}(f)$ for
$i=1,\dots,k$ and $v_1+\dots+v_k=0$, then $v_1=\dots=v_k=0$. In particular eigenvectors for distinct eigenvalues are linearly independent, and if
$V$ has finite dimension $n$, then $f$ has at most $n$ eigenvalues.
:::

:::{prf:proof}
By induction on $k$; for $k\leq1$ there is nothing to prove. If we apply $f-\lambda_k$ to $v_1+\dots+v_k=0$, we get
$\sum_{i<k}(\lambda_i-\lambda_k)v_i=0$. The summands are in $E_{\lambda_i}(f)$, so they are zero by the induction hypothesis, and $v_i=0$
for $i<k$ since $\lambda_i\neq\lambda_k$. Then also $v_k=0$. If $v_1,\dots,v_k$ are eigenvectors and $\sum_ic_iv_i=0$, then every $c_iv_i$
is $0$, and $c_i=0$. So $k\leq n$ by {prf:ref}`prop-dimension-of-subspaces`(1).
:::

:::{prf:definition} Minimal polynomial of an endomorphism
:label: def-minimal-polynomial-endomorphism

Let $f$ be an endomorphism of a vector space over $K$ for which there is a polynomial $p\neq0$ in $K[t]$ with $p(f)=0$. The
*minimal polynomial* $\mu_f$ of $f$ is the monic polynomial of the smallest degree with $\mu_f(f)=0$. It is unique, since the
difference of two such polynomials has a smaller degree. It exists for every endomorphism of a space of finite dimension $n$. For the
endomorphisms of the space form a vector space that is isomorphic to $M_n(K)$ and has the dimension $n^2$
({prf:ref}`ex-vector-space-examples`), so the $n^2+1$ endomorphisms $1,f,\dots,f^{n^2}$ are linearly dependent
({prf:ref}`prop-dimension-of-subspaces`(1)).
:::

Let $L$ be an extension of $K$, and let $a\in L$ be algebraic over $K$. The minimal polynomial of $a$ over $K$
({prf:ref}`def-minimal-polynomial`) is the minimal polynomial of the endomorphism $f\colon x\mapsto ax$ of the vector space $L$ over $K$,
because $p(f)$ is the map $x\mapsto p(a)x$ for every $p\in K[t]$.

:::{prf:proposition} Properties of the minimal polynomial of an endomorphism
:label: prop-minimal-polynomial-endomorphism

Let $f$ be an endomorphism of a vector space $V$ over $K$ that has a minimal polynomial, and let $p\in K[t]$.

1. We have $p(f)=0$ if and only if $\mu_f$ divides $p$.
1. If $V$ has finite dimension $n$, then $\mu_f$ divides $\chi_f$, and $\chi_f$ divides $\mu_f^n$. So $\mu_f$ and $\chi_f$ have the same
   irreducible factors, and the degree of $\mu_f$ is at most $n$.
:::

:::{prf:proof}
(1) Division with remainder gives $p=q\mu_f+r$, where $r=0$ or $r$ has a smaller degree than $\mu_f$. Then $p(f)=r(f)$. If this is $0$, then
$r=0$, since otherwise a multiple of $r$ would be a monic polynomial of smaller degree that is zero at $f$.

(2) By the Cayley–Hamilton theorem ({prf:ref}`thm-cayley-hamilton`) and (1) $\mu_f$ divides $\chi_f$. Let $A$ be the matrix of $f$ with
respect to a basis, and let $\mu_f=\sum_kc_kt^k$. As $\mu_f(A)=0$,
$$
\mu_f\,1_n=\sum_kc_k\bigl(t^k1_n-A^k\bigr)=(t\,1_n-A)\,C,\qquad C=\sum_{k\geq1}c_k\sum_{i=0}^{k-1}t^iA^{k-1-i}.
$$
The determinants of both sides are $\mu_f^n=\chi_f\det C$. An irreducible factor of $\chi_f$ divides $\mu_f^n$, and hence $\mu_f$. The
degree of $\chi_f$ is $n$.
:::

:::{prf:theorem} Eigenvalues as zeros of the characteristic and of the minimal polynomial
:label: thm-eigenvalues-as-zeros

Let $f$ be an endomorphism of a finite-dimensional vector space $V$ over $K$.

1. For $\lambda\in K$ the following are equivalent: $\lambda$ is an eigenvalue of $f$; $f-\lambda$ is not bijective; $\chi_f(\lambda)=0$;
   $\mu_f(\lambda)=0$.
1. If $K$ is algebraically closed and $V\neq\{0\}$, then $f$ has an eigenvalue.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-determinant-rules`(2), for the homomorphism $K[t]\to K$ with $t\mapsto\lambda$, we have
$\chi_f(\lambda)=\det(\lambda-f)$. By {prf:ref}`prop-determinant-endomorphism`(3) this is zero if and only if $f-\lambda$ is not
bijective, and if and only if it is not injective, that is, $\lambda$ is an eigenvalue. If $f(v)=\lambda v$ with $v\neq0$, then
$0=\mu_f(f)(v)=\mu_f(\lambda)v$, so $\mu_f(\lambda)=0$. If $\mu_f(\lambda)=0$, then $\chi_f(\lambda)=0$ by
{prf:ref}`prop-minimal-polynomial-endomorphism`(2).

(2) By {prf:ref}`prop-characteristic-polynomial`(1) the degree of $\chi_f$ is $\dim V\geq1$, so $\chi_f$ has a zero in $K$.
:::

:::{prf:corollary} Trace, determinant, and eigenvalues
:label: cor-trace-determinant-eigenvalues

Let $M$ be a module over $R$ with a finite basis, let $f$ be an endomorphism of $M$, and suppose that $\chi_f=(t-\lambda_1)\cdots(t-\lambda_n)$ with
$\lambda_1,\dots,\lambda_n\in R$. Then
$$
\operatorname{tr}f=\lambda_1+\dots+\lambda_n\qquad\text{and}\qquad\det f=\lambda_1\cdots\lambda_n.
$$
If $R$ is an algebraically closed field, $\chi_f$ has this form, and the $\lambda_i$ are the eigenvalues of $f$, each repeated according to
its multiplicity as a zero of $\chi_f$.
:::

:::{prf:proof}
Compare the coefficient of $t^{n-1}$, for $n\geq1$, and the constant term with those in {prf:ref}`prop-characteristic-polynomial`(1).
The last statement is {prf:ref}`thm-eigenvalues-as-zeros`(1).
:::

:::{prf:proposition} Nilpotent endomorphisms
:label: prop-nilpotent-endomorphisms

Let $f$ be an endomorphism of a vector space $V$ over $K$ of finite dimension $n$. The following are equivalent:

1. $f$ is *nilpotent*, that is, $f^k=0$ for some $k\geq1$;
1. $f^n=0$;
1. $\chi_f=t^n$;
1. for every $v\in V$ there is $k\geq1$ with $f^k(v)=0$.

In this case $\operatorname{tr}f=0$, and $0$ is the only eigenvalue of $f$ if $n\geq1$.
:::

:::{prf:proof}
If $f^k=0$, then $\mu_f$ divides $t^k$, so $t$ is the only irreducible factor that $\mu_f$ and $\chi_f$ can have
({prf:ref}`prop-minimal-polynomial-endomorphism`), and $\chi_f$ is monic of degree $n$; hence (1) implies (3). By the
Cayley–Hamilton theorem (3) implies (2). If $f^n=0$, then $f^{n+1}=0$; so (2) implies (1), also for $n=0$. Clearly (1) implies (4). If (4)
holds, then for a basis $b_1,\dots,b_n$ of $V$ and $k\geq1$ large enough $f^k(b_i)=0$ for every $i$, so $f^k=0$. The last statements follow
from (3), by {prf:ref}`prop-characteristic-polynomial`(1) and {prf:ref}`thm-eigenvalues-as-zeros`(1).
:::

:::{prf:example} Endomorphisms without eigenvalues
:label: ex-eigenvalue-examples

Let $A\in M_2(\mathbb{R})$ be the matrix with rows $(0,-1)$ and $(1,0)$, which describes the rotation of the plane by a right angle. Its
characteristic polynomial is $t^2+1$. So $A$ has no eigenvalue in $\mathbb{R}$, and as a matrix over $\mathbb{C}$ it has the eigenvalues $i$
and $-i$, with the eigenvectors $(1,-i)$ and $(1,i)$.

{prf:ref}`thm-eigenvalues-as-zeros` and {prf:ref}`prop-nilpotent-endomorphisms` do not hold in general for spaces of infinite
dimension. On the space $K[t]$ of polynomials the multiplication by $t$ has no eigenvalue, whatever the field $K$ is, since
$(t-\lambda)p=0$ implies $p=0$. For every polynomial $q\neq0$ the endomorphism $q(t)$ is the multiplication by $q$ and is not zero, so there
is no minimal polynomial. The endomorphism $p\mapsto(p-p(0))/t$ satisfies (4) of {prf:ref}`prop-nilpotent-endomorphisms` and is not nilpotent.
:::

For a bounded operator on a complex Banach space the eigenvalues form the point spectrum, a part of the spectrum
({prf:ref}`def-operator-spectrum`).

% history

The equation $\chi_A(t)=0$ is called the characteristic equation of the matrix $A$. For the
matrices of quadratic forms in three variables Cauchy showed in 1826 that it is not changed by a
change of rectangular coordinates (pp. 241–245 of {cite}`Cauchy1826`). Cayley stated the theorem
that a matrix satisfies its characteristic equation in his memoir of 1858. He gave the computation
for matrices of order $2$, reported that he had verified the case of order $3$, and wrote that he
had not thought it necessary to undertake a formal proof in the general case (Articles 21–23 of
{cite}`Cayley1858`). A special case had been proved by Hamilton in 1853 (p. 297 of
{cite}`Axler2024`). The general theorem was proved by Frobenius in 1878 (p. 13 of
{cite}`Frobenius1878`); in 1896 he gave the credit for it to Cayley, who had published it without
a general proof (p. 605 of {cite}`Frobenius1896Matrizen`).

The page follows Section 3 of Chapter XIV of the book of Lang {cite:p}`Lang2002`, where the
Cayley–Hamilton theorem is proved over commutative rings by means of the adjugate; the comparison of
$AB$ and $BA$ is Exercise 3 of the same chapter. Axler {cite:p}`Axler2024` proves the existence of
eigenvalues without determinants, which come only in his last chapter; his results are for vector
spaces over the real and the complex numbers.
The characteristic polynomial and the Cayley–Hamilton theorem over a field are also in the book of
Knapp (Chapter V of {cite}`Knapp2016a`), which is freely available.

% formalisation-note

The formalisation links to Mathlib on this page point to the directory `Mathlib/LinearAlgebra`, except for the minimal polynomial,
which is in `Mathlib/FieldTheory/Minpoly` (by Chris Hughes, Johan Commelin, and Riccardo Brasca), and its existence, which is in
`Mathlib/RingTheory/IntegralClosure` (by Kenny Lau). The characteristic polynomial is in `Matrix/Charpoly` (by Kim
Morrison, Aaron Anderson, Jalex Stark, Slava Naprienko, and others) for matrices and in `Charpoly` (by Riccardo Brasca) for
endomorphisms, and the trace is in `Matrix/Trace` and `Trace` (by Johannes Hölzl, Patrick Massot, Casper Putz, Anne Baanen,
and Antoine Labelle). The formula for $\det(1+AB)$ is in `Matrix/SchurComplement` (by Alexander Bentkamp, Eric Wieser, Jeremy
Avigad, and Johan Commelin). Eigenvalues and eigenspaces are in `Eigenspace` (by Alexander Bentkamp, Lawrence Wu, Johan Commelin, and
others), and two statements on dimensions in `Dimension/Finite` (by Mario Carneiro, Johannes Hölzl, Sander Dahmen, and Kim
Morrison) and `FiniteDimensional/Lemmas` (by Chris Hughes). In Mathlib the eigenspaces are defined for endomorphisms of modules
over a commutative ring, as a case of the generalised eigenspaces. Some statements were not found in Mathlib, but they are in Tau Ceti, in
the directory `TauCeti/LinearAlgebra` (by the Tau Ceti contributors): the characteristic polynomial on a stable subspace and on the quotient
by it, in `Charpoly/Quotient.lean`; the statement that the characteristic and the minimal polynomial have the same zeros, in
`Charpoly/CoprimeFactor.lean`; a divisibility from which it follows that the characteristic polynomial divides a power of the
minimal polynomial, in `Charpoly/Aeval/Comp.lean`; and the trace and the determinant for a factorisation over any commutative ring, in `Charpoly/Trace.lean` and
`Eigenspace/DiagonalBasis.lean`. The rotation by a right angle is an example there, in the folder
`TauCeti/Examples/Algebra/AlgebraicGroup/Solvable` (by the same authors).
