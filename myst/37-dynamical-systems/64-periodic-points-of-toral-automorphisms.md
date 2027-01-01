(sec-periodic-points-of-toral-automorphisms)=
# Periodic points of toral automorphisms

A periodic point of a toral automorphism is a point of the torus that returns to its place after finitely many steps. If no eigenvalue of
the integer matrix $A$ of the automorphism is a root of unity, these are the points with rational coordinates, and exactly $|\det(1-A^n)|$
points return after $n\geq1$ steps.

For example, the matrix with the rows $(2,1)$ and $(1,1)$ gives the cat map of the two-dimensional torus. It has $1$ fixed point, $5$ points
that return after two steps, $16$ that return after three steps, and $45$ that return after four steps. The numbers grow like the powers of
$\frac{3+\sqrt5}2$, the eigenvalue of the matrix outside the unit disc. The cat map is also expansive: there is a distance $r>0$ such that
any two different points are at some time, in the past or in the future, further apart than $r$. The reason is that no eigenvalue of the
matrix has absolute value $1$. Toral automorphisms with this property are called hyperbolic.

This page contains, as its main results, the number of the periodic points of a toral endomorphism
({prf:ref}`thm-number-of-periodic-points-of-toral-endomorphisms`); the theorem that the periodic points of a toral automorphism with only
finitely many periodic points of each period $n\geq1$ are the points of finite order, which are the points with rational coordinates
({prf:ref}`thm-periodic-points-of-toral-automorphisms`); the zeta function of a toral endomorphism whose matrix has no root of unity as an
eigenvalue, which is a rational function ({prf:ref}`thm-zeta-function-of-toral-endomorphisms`); and the expansiveness of the toral
endomorphisms all of whose eigenvalues lie outside the closed unit disc ({prf:ref}`thm-expanding-toral-endomorphisms`) and of the hyperbolic
toral automorphisms ({prf:ref}`thm-hyperbolic-toral-automorphisms-are-expansive`).

It also contains the description of the periodic points as a kernel ({prf:ref}`prop-periodic-points-as-a-kernel`); the orders of periodic
points ({prf:ref}`prop-order-of-periodic-points`) and the orbits of the points of finite order
({prf:ref}`prop-orbits-of-points-of-finite-order`), which are periodic points of every toral automorphism
({prf:ref}`cor-points-of-finite-order-and-toral-automorphisms`); the density of the periodic points
({prf:ref}`cor-density-of-periodic-points-of-toral-endomorphisms`); the signs of the determinants $\det(1-A^n)$
({prf:ref}`lem-signs-of-determinants`); the signed zeta function ({prf:ref}`def-signed-zeta-function`) as a rational function
({prf:ref}`prop-signed-zeta-function`) and in dimension $2$ ({prf:ref}`prop-signed-zeta-function-in-dimension-two`), with the zeta function
in dimension $2$ ({prf:ref}`cor-zeta-function-in-dimension-two`); lemmas on real matrices, on the splitting of the space by the eigenvalues
({prf:ref}`lem-splitting-by-the-eigenvalues`), on the growth of the powers ({prf:ref}`lem-growth-of-powers`), and on bounded orbits
({prf:ref}`lem-bounded-orbits-of-matrices`) and their existence ({prf:ref}`lem-existence-of-bounded-orbits`), and a lemma on small orbits in
the torus ({prf:ref}`lem-small-orbits-in-the-torus`); the definition of hyperbolic toral automorphisms
({prf:ref}`def-hyperbolic-toral-automorphism`) and the eigenvalues of expansive toral maps
({prf:ref}`prop-eigenvalues-of-expansive-toral-maps`); the classes of periodic points modulo the image of $1-A$
({prf:ref}`def-class-of-a-periodic-point`), with their rules ({prf:ref}`prop-rules-for-classes-of-periodic-points`), their equidistribution
({prf:ref}`thm-equidistribution-of-classes`), and the signed zeta function with classes ({prf:ref}`thm-zeta-function-with-classes`); and
examples ({prf:ref}`ex-periodic-points-of-the-cat-map` and {prf:ref}`ex-periodic-points-of-toral-endomorphisms`). The entropy of toral
endomorphisms is the topic of [](#sec-entropy-of-toral-endomorphisms).

**Conventions.** The notation is that of [](#sec-toral-endomorphisms): the torus $\mathbb{T}^d$ with $d\in\mathbb{N}$, the projection
$\pi\colon\mathbb{R}^d\to\mathbb{T}^d$, the function $\|u\|$ on $\mathbb{T}^d$ and the maximum norm $\|x\|$ on $\mathbb{R}^d$, and the toral
endomorphism $T_A$ of a matrix $A\in M_d(\mathbb{Z})$. The torus carries the metric $(u,v)\mapsto\|u-v\|$. For $M\in M_d(\mathbb{R})$ let
$\|M\|$ be the maximum of $\|Mx\|$ for $\|x\|\leq1$. The eigenvalues of a real matrix, and of an endomorphism of a real vector space of
finite dimension, are the complex zeros of its characteristic polynomial. If we say *with multiplicities*, each of them is repeated
according to its multiplicity as a zero. Empty products are $1$, and empty sums are $0$. Periodic points and the sets $\mathrm{Per}_n(f)$
and $\mathrm{Per}(f)$ are as in {prf:ref}`def-periodic-point`. So a periodic point of period $n$ satisfies $f^n(u)=u$, and $n$ need not be
the minimal period.

(sec-pt-periodic-points)=
## Periodic points

:::{prf:proposition} Periodic points as a kernel
:label: prop-periodic-points-as-a-kernel

Let $A\in M_d(\mathbb{Z})$ and $n\in\mathbb{N}$. The set $\mathrm{Per}_n(T_A)$ is the kernel of the toral endomorphism $T_{1-A^n}$.
:::

:::{prf:proof}
By {prf:ref}`prop-rules-for-toral-endomorphisms`(2) and (3) we have $u-T_A^n(u)=u-T_{A^n}(u)=T_{1-A^n}(u)$ for every $u\in\mathbb{T}^d$.
:::

:::{prf:theorem} Number of periodic points
:label: thm-number-of-periodic-points-of-toral-endomorphisms

Let $A\in M_d(\mathbb{Z})$ and $n\in\mathbb{N}$. The toral endomorphism $T_A$ has only finitely many periodic points of period $n$ if and
only if $\det(1-A^n)\neq0$, and in this case it has exactly $|\det(1-A^n)|$ of them.
:::

:::{prf:proof}
This is {prf:ref}`cor-number-of-points-in-the-kernel` for the matrix $1-A^n$, by {prf:ref}`prop-periodic-points-as-a-kernel`.
:::

If $\det(1-A^n)\neq0$, then $\mathrm{Per}_n(T_A)$ is isomorphic to $\mathbb{Z}^d/(1-A^n)\mathbb{Z}^d$ by
{prf:ref}`thm-kernel-of-a-toral-endomorphism`. If $\mu_1,\dots,\mu_d$ are the eigenvalues of $A$ with multiplicities, then

$$
\det(1-A^n)=\prod_{i=1}^d(1-\mu_i^n),
$$

as one sees from an upper triangular matrix that is similar to $A$ over $\mathbb{C}$. So $T_A$ has only finitely many periodic points of
each period $n\geq1$ if and only if no eigenvalue of $A$ is a root of unity. If $\det A\neq0$, this means that $T_A$ is ergodic for the Haar
measure $\lambda$ with $\lambda(\mathbb{T}^d)=1$ ({prf:ref}`thm-ergodic-toral-endomorphisms`).

:::{prf:proposition} Orders of periodic points
:label: prop-order-of-periodic-points

Let $A\in M_d(\mathbb{Z})$ and $n\in\mathbb{N}$, and let $u\in\mathbb{T}^d$ with $T_A^n(u)=u$. Then $\det(1-A^n)\,u=0$. So if
$\det(1-A^n)\neq0$, then $u$ has a finite order in the group $\mathbb{T}^d$, and this order divides $|\det(1-A^n)|$.
:::

:::{prf:proof}
Let $C=1-A^n$, and let $\operatorname{adj}(C)\in M_d(\mathbb{Z})$ be the adjugate matrix, so that $\operatorname{adj}(C)\,C=\det(C)\,1$
({prf:ref}`thm-adjugate-inverse`). By {prf:ref}`prop-periodic-points-as-a-kernel` we have $T_C(u)=0$, and so
$\det(C)\,u=T_{\operatorname{adj}(C)}(T_C(u))=0$.
:::

Conversely, a point of finite order need not be a periodic point, but its orbit is finite.

:::{prf:proposition} Orbits of the points of finite order
:label: prop-orbits-of-points-of-finite-order

Let $A\in M_d(\mathbb{Z})$, and let $u\in\mathbb{T}^d$ be an element of finite order $N$.

1. The set $\{T_A^k(u):k\in\mathbb{N}\}$ is finite.
1. If $N$ and $\det A$ are coprime, then $u$ is a periodic point of $T_A$.
:::

:::{prf:proof}
Let $E=\{v\in\mathbb{T}^d:Nv=0\}$. This set has $N^d$ elements ({prf:ref}`prop-circle-torsion`(2)). It contains $u$, and $T_A$ maps it into
itself, because $T_A$ is a homomorphism. This proves (1). Let $N$ and $\det A$ be coprime. There is an integer $c$ with $c\det A\equiv1$
modulo $N$. If $v\in E$ and $T_A(v)=0$, then $\det(A)\,v=T_{\operatorname{adj}(A)}(T_A(v))=0$ by {prf:ref}`thm-adjugate-inverse`, and so
$v=c\det(A)\,v=0$. Hence $T_A$ is injective on the finite set $E$, and all points of $E$ are periodic points by
{prf:ref}`prop-periodic-finite`(3).
:::

:::{prf:corollary} Points of finite order and toral automorphisms
:label: cor-points-of-finite-order-and-toral-automorphisms

Let $A\in M_d(\mathbb{Z})$ with $\det A=1$ or $\det A=-1$. Every element of finite order of $\mathbb{T}^d$ is a periodic point of $T_A$.
:::

:::{prf:proof}
Every integer is coprime to $\det A$, and {prf:ref}`prop-orbits-of-points-of-finite-order`(2) applies.
:::

:::{prf:theorem} Periodic points of toral automorphisms
:label: thm-periodic-points-of-toral-automorphisms

Let $A\in M_d(\mathbb{Z})$ with $\det A=1$ or $\det A=-1$, and let $\det(1-A^n)\neq0$ for every $n\geq1$. A point $u\in\mathbb{T}^d$ is a
periodic point of $T_A$ if and only if it has finite order.
:::

:::{prf:proof}
Combine {prf:ref}`prop-order-of-periodic-points` and {prf:ref}`cor-points-of-finite-order-and-toral-automorphisms`.
:::

The points of finite order are the points $\pi(x)$ with $x\in\mathbb{Q}^d$, because an element of $\mathbb{T}^d$ has finite order if and
only if its coordinates have ({prf:ref}`prop-circle-torsion`(1)). The hypothesis $\det(1-A^n)\neq0$ says that $0$ is nondegenerate as a
point of period $n$ of the linear map $A$ ({prf:ref}`def-nondegenerate-fixed-point`).

By {prf:ref}`cor-ergodicity-and-determinants` the hypotheses say that $T_A$ is a toral automorphism that is ergodic for the Haar measure.
Both of them are needed. If $A$ is the identity matrix and $d\geq1$, all points are periodic points. For the map $u\mapsto2u$ of
$\mathbb{T}$ the point $\frac12+\mathbb{Z}$ has order $2$, but it is not a periodic point, because its image $0$ is a fixed point. The
periodic points of this map are the points of odd order ({prf:ref}`thm-periodic-points-of-the-doubling-map`(2)).

:::{prf:corollary} Density of the periodic points
:label: cor-density-of-periodic-points-of-toral-endomorphisms

Let $A\in M_d(\mathbb{Z})$. The periodic points of $T_A$ are dense in $\mathbb{T}^d$ if and only if $\det A\neq0$.
:::

:::{prf:proof}
Let $\det A\neq0$, and let $q$ be a prime number that does not divide $\det A$. The points $x\in\mathbb{R}^d$ such that
$q^kx\in\mathbb{Z}^d$ for some $k\in\mathbb{N}$ are dense in $\mathbb{R}^d$. So their images $\pi(x)$ are dense in $\mathbb{T}^d$. The order
of $\pi(x)$ divides $q^k$, and so $\pi(x)$ is a periodic point by {prf:ref}`prop-orbits-of-points-of-finite-order`(2). Conversely, a
periodic point $u=T_A^n(u)$ with $n\geq1$ lies in the image of $T_A$. This image is compact, and hence closed. If $\det A=0$, it is not
equal to $\mathbb{T}^d$ by {prf:ref}`prop-surjective-toral-endomorphisms`, and so the periodic points are not dense.
:::

If no eigenvalue of $A$ has absolute value $1$, then the number of the periodic points of period $n$ has an exponential growth rate:

$$
\lim_{n\to\infty}\frac1n\log|\det(1-A^n)|=\sum_{|\mu_i|>1}\log|\mu_i| ,
$$

where $\mu_1,\dots,\mu_d$ are the eigenvalues of $A$ with multiplicities. For if $|\mu|<1$, then $\log|1-\mu^n|\to0$, and if $|\mu|>1$, then
$\frac1n\log|1-\mu^n|=\log|\mu|+\frac1n\log|1-\mu^{-n}|\to\log|\mu|$. The limit is the topological entropy of $T_A$ (see
{prf:ref}`cor-entropy-and-periodic-points-of-toral-endomorphisms`(2)).

(sec-pt-zeta)=
## The zeta function

The number of the periodic points of period $n$ is the absolute value of $\det(1-A^n)$, if this determinant is not $0$. The determinants
themselves are combinations of traces of powers of matrices, and so the zeta function that is formed with them is a rational function. The
absolute values differ from them by signs, which depend on $n$ in a simple way.

:::{prf:lemma} Signs of the determinants
:label: lem-signs-of-determinants

Let $A\in M_d(\mathbb{R})$. Let $a$ be the number of the real eigenvalues $\mu>1$ of $A$, and $b$ the number of the real eigenvalues
$\mu<-1$, both with multiplicities. For every $n\geq1$

$$
|\det(1-A^n)|=\varepsilon\,\delta^n\det(1-A^n)\qquad\text{with}\qquad\varepsilon=(-1)^{a+b},\quad\delta=(-1)^b .
$$
:::

:::{prf:proof}
Let $\mu_1,\dots,\mu_d$ be the eigenvalues of $A$ with multiplicities. The matrix $A$ is similar over $\mathbb{C}$ to an upper triangular
matrix with these diagonal entries ({prf:ref}`thm-triangularisable-endomorphisms`), and so $\det(1-A^n)=\prod_i(1-\mu_i^n)$. We may assume
that this is not $0$. The eigenvalues that are not real come in pairs $\mu,\overline\mu$ with equal multiplicities, and such a pair gives
the factor $|1-\mu^n|^2>0$. A real eigenvalue in $[-1,1]$ gives a positive factor, and a real eigenvalue $\mu>1$ a negative one. For
$\mu<-1$ the factor $1-\mu^n$ is positive if $n$ is odd and negative if $n$ is even. So the sign of the determinant is
$(-1)^a=\varepsilon\delta$ if $n$ is odd and $(-1)^{a+b}=\varepsilon$ if $n$ is even. In both cases it is $\varepsilon\delta^n$.
:::

The derivative of $T_A^n$ at every point of the torus is the matrix $A^n$, and the sign of $\det(1-A^n)$ is the index of each fixed point of
$T_A^n$, if this determinant is not $0$. For maps of $\mathbb{R}^d$ the index is defined in {prf:ref}`def-fixed-point-index`, and this is
{prf:ref}`thm-properties-of-the-fixed-point-index`(3). If every point of $\mathrm{Per}_n(T_A)$ is counted with this sign, then the result is
$\det(1-A^n)$ by {prf:ref}`thm-number-of-periodic-points-of-toral-endomorphisms`. The numbers $\det(1-A^n)$ are also defined if $T_A^n$ has
infinitely many fixed points, and for matrices over any field.

:::{prf:definition} Signed zeta function
:label: def-signed-zeta-function

Let $K$ be a field of characteristic $0$, and let $A\in M_d(K)$. The *signed zeta function* of $A$ is the formal power series

$$
Z_A(z)=\exp\Bigl(\sum_{n\geq1}\frac{\det(1-A^n)}n\,z^n\Bigr)\in K[[z]],
$$

where $\exp(h)=\sum_{k\geq0}\frac{h^k}{k!}$ for a power series $h$ without constant term.
:::

For $0\leq k\leq d$ let $\Lambda^kA$ be the matrix of the $k$th exterior power of the map $x\mapsto Ax$ of $K^d$. Its entries are the
$k$-minors of $A$ ({prf:ref}`prop-minors-exterior-power`(1)). In particular $\Lambda^0A=(1)$, $\Lambda^1A=A$, and $\Lambda^dA=(\det A)$.

:::{prf:proposition} The signed zeta function as a rational function
:label: prop-signed-zeta-function

Let $K$ be a field of characteristic $0$, and let $A\in M_d(K)$. Then
$\det(1-A^n)=\sum_{k=0}^d(-1)^k\operatorname{tr}\bigl((\Lambda^kA)^n\bigr)$ for every $n\geq1$, and

$$
Z_A(z)=\prod_{k=0}^d\det(1-z\Lambda^kA)^{(-1)^{k+1}} .
$$
:::

:::{prf:proof}
Let $B\in M_d(K)$. The value of the characteristic polynomial of $B$ at $1$ is $\det(1-B)=\sum_k(-1)^ks_k(B)$, where $s_k(B)$ is the sum of
the principal $k$-minors of $B$ ({prf:ref}`prop-characteristic-polynomial`(1)). This sum is the trace of $\Lambda^kB$. For $B=A^n$ we have
$\Lambda^k(A^n)=(\Lambda^kA)^n$, since exterior powers of maps respect composition, and this gives the first formula. For formal power
series $g$ and $h$ without constant term $\exp(g+h)=\exp(g)\exp(h)$. So

$$
Z_A(z)=\prod_{k=0}^d\exp\Bigl(\sum_{n\geq1}\frac{\operatorname{tr}\bigl((\Lambda^kA)^n\bigr)}n\,z^n\Bigr)^{(-1)^k} ,
$$

and by {prf:ref}`lem-traces-of-powers-and-determinant` the factor for $k$ is $\det(1-z\Lambda^kA)^{-(-1)^k}$.
:::

:::{prf:theorem} Zeta function of a toral endomorphism
:label: thm-zeta-function-of-toral-endomorphisms

Let $A\in M_d(\mathbb{Z})$ be a matrix that has no root of unity as an eigenvalue, and let $\varepsilon,\delta\in\{1,-1\}$ be the signs of
{prf:ref}`lem-signs-of-determinants`. The zeta function of $T_A$ is the rational function

$$
\zeta_{T_A}(z)=Z_A(\delta z)^{\varepsilon}=\prod_{k=0}^d\det(1-\delta z\Lambda^kA)^{\varepsilon(-1)^{k+1}} .
$$
:::

:::{prf:proof}
By {prf:ref}`lem-fixed-vectors-of-powers-of-integer-matrices` we have $\det(1-A^n)\neq0$ for every $n\geq1$. So by
{prf:ref}`thm-number-of-periodic-points-of-toral-endomorphisms` and {prf:ref}`lem-signs-of-determinants` the map $T_A$ has
$|\det(1-A^n)|=\varepsilon\delta^n\det(1-A^n)$ periodic points of period $n$, and the zeta function is defined. It is

$$
\exp\Bigl(\varepsilon\sum_{n\geq1}\frac{\det(1-A^n)}n\,(\delta z)^n\Bigr)=Z_A(\delta z)^\varepsilon .
$$

The product is that of {prf:ref}`prop-signed-zeta-function`.
:::

In dimension $1$ the map $u\mapsto mu$ with $|m|\geq2$ has the zeta function $\frac{1-z}{1-mz}$ if $m>0$ and $\frac{1+z}{1+mz}$ if $m<0$. In
dimension $2$ only the determinant and the trace of $A$ enter.

:::{prf:proposition} The signed zeta function in dimension two
:label: prop-signed-zeta-function-in-dimension-two

Let $K$ be a field of characteristic $0$, and let $A\in M_2(K)$.

1. We have

   $$
   Z_A(z)\,(1-z)\,(1-\det(A)\,z)=1-\operatorname{tr}(A)\,z+\det(A)\,z^2 .
   $$

1. If $\det A=1$, then

   $$
   Z_A(z)=1+\det(1-A)\sum_{n\geq1}n\,z^n .
   $$
:::

:::{prf:proof}
(1) This is {prf:ref}`prop-signed-zeta-function` with $\Lambda^0A=(1)$, $\Lambda^1A=A$, and $\Lambda^2A=(\det A)$. (2) Let
$\tau=\operatorname{tr}A$. Then $\det(1-A)=2-\tau$ by {prf:ref}`prop-characteristic-polynomial`(1), and $1-\tau z+z^2=(1-z)^2+(2-\tau)z$. So
$Z_A(z)=1+(2-\tau)\frac z{(1-z)^2}$, and $\frac z{(1-z)^2}=\sum_{n\geq1}nz^n$.
:::

In (2) the matrix $A$ enters only through the number $\det(1-A)$. If $1$ is an eigenvalue of $A$, then $Z_A(z)=1$.

:::{prf:corollary} Zeta function in dimension two
:label: cor-zeta-function-in-dimension-two

Let $A\in M_2(\mathbb{Z})$ with $\det A=1$ or $\det A=-1$, and let no eigenvalue of $A$ have absolute value $1$. Then
$\operatorname{tr}A\neq0$. Let $\sigma\in\{1,-1\}$ be the sign of $\operatorname{tr}A$. The zeta function of $T_A$ is

$$
\zeta_{T_A}(z)=\frac{(1-\sigma z)(1-\sigma\det(A)\,z)}{1-|\operatorname{tr}A|\,z+\det(A)\,z^2} .
$$
:::

:::{prf:proof}
By {prf:ref}`prop-automorphisms-of-the-two-dimensional-torus` the trace is not $0$. The product of the two eigenvalues is $\pm1$, and so
exactly one of them, $\mu$, has an absolute value greater than $1$. It is real, since a complex conjugate pair has equal absolute values.
The other eigenvalue has an absolute value less than $1$, and so $\mu$ has the sign of the trace. In {prf:ref}`lem-signs-of-determinants` we
get $a+b=1$, $\varepsilon=-1$, and $\delta=\sigma$. By {prf:ref}`thm-zeta-function-of-toral-endomorphisms` the zeta function is
$Z_A(\sigma z)^{-1}$, and the formula follows from {prf:ref}`prop-signed-zeta-function-in-dimension-two`(1), because
$\sigma\operatorname{tr}A=|\operatorname{tr}A|$.
:::

(sec-pt-matrices)=
## Matrices with eigenvalues inside and outside the unit disc

The following lemmas on linear maps are used below for the expansiveness, and on [](#sec-entropy-of-toral-endomorphisms) for the entropy.

:::{prf:lemma} Splitting by the eigenvalues
:label: lem-splitting-by-the-eigenvalues

Let $M\in M_d(\mathbb{R})$. There are linear subspaces $S$ and $U$ of $\mathbb{R}^d$ with $\mathbb{R}^d=S\oplus U$, $MS\subseteq S$, and
$MU\subseteq U$ such that the eigenvalues with multiplicities of the restriction of $M$ to $S$ are the eigenvalues $\mu$ of $M$ with
$|\mu|\leq1$, and those of the restriction to $U$ are the eigenvalues $\mu$ of $M$ with $|\mu|>1$.
:::

:::{prf:proof}
The eigenvalues that are not real come in complex conjugate pairs with equal multiplicities and equal absolute values. So $\chi_M=gh$ with
monic polynomials $g,h\in\mathbb{R}[t]$, where the zeros of $g$ are the eigenvalues with $|\mu|\leq1$ and those of $h$ are the others. The
polynomials $g$ and $h$ are coprime. Let $S=\ker g(M)$ and $U=\ker h(M)$. By the Cayley–Hamilton theorem ({prf:ref}`thm-cayley-hamilton`)
and {prf:ref}`prop-kernels-of-coprime-polynomials` the space $\mathbb{R}^d$ is the direct sum of $S$ and $U$, and both are invariant under
$M$. The minimal polynomial of the restriction of $M$ to $S$ divides $g$. By {prf:ref}`prop-minimal-polynomial-endomorphism`(2) the
characteristic polynomial $g'$ of this restriction has the same irreducible factors as the minimal polynomial. So all complex zeros of $g'$
are zeros of $g$. In the same way all zeros of the characteristic polynomial $h'$ of the restriction to $U$ are zeros of $h$. By
{prf:ref}`prop-characteristic-polynomial`(3) we have $g'h'=\chi_M=gh$, and so $g'=g$ and $h'=h$.
:::

The next lemma is an upper bound for the powers. Their exact order of growth is given by {prf:ref}`thm-growth-of-matrix-powers`.

:::{prf:lemma} Growth of the powers
:label: lem-growth-of-powers

Let $E$ be a real normed space of finite dimension, let $f\colon E\to E$ be linear, and let $\varrho>0$ be a number such that
$|\mu|<\varrho$ for every eigenvalue $\mu$ of $f$. There is a constant $C>0$ with $\|f^n(x)\|\leq C\varrho^n\|x\|$ for all $n\in\mathbb{N}$
and $x\in E$.
:::

:::{prf:proof}
By a choice of a basis we may assume that $E=\mathbb{R}^k$, and by {prf:ref}`thm-finite-dimensional-norms` that the norm is the maximum
norm. The case $k=0$ is trivial. Let $k\geq1$, and let $M$ be the matrix of $f$. The matrices in $M_k(\mathbb{C})$ with the operator norm of
the maximum norm on $\mathbb{C}^k$ form a Banach algebra, and the spectrum of $M$ in it is the set of the eigenvalues of $M$. So the Gelfand
radius of $M$ is the largest absolute value of an eigenvalue ({prf:ref}`thm-spectral-radius-gelfand-radius`), and it is less than $\varrho$.
By {prf:ref}`thm-gelfand-radius-limit`(2) there is a constant $C$ with $\|M^n\|\leq C\varrho^n$ for all $n\geq1$, and we may take $C\geq1$,
so that the inequality also holds for $n=0$.
:::

:::{prf:lemma} Bounded orbits
:label: lem-bounded-orbits-of-matrices

Let $M\in M_d(\mathbb{R})$.

1. Let $|\mu|>1$ for every eigenvalue $\mu$ of $M$. If $x\in\mathbb{R}^d$ and the set $\{M^nx:n\in\mathbb{N}\}$ is bounded, then $x=0$.
1. Let $M$ be invertible and without eigenvalues of absolute value $1$. If $x\in\mathbb{R}^d$ and the set $\{M^nx:n\in\mathbb{Z}\}$ is
   bounded, then $x=0$.
:::

:::{prf:proof}
(1) The same statement holds for a linear map $f$ of a real vector space $E$ of finite dimension into itself, and we prove it in this form.
The number $0$ is not an eigenvalue, and so $f$ is bijective. The eigenvalues of $f^{-1}$ are the inverses of those of $f$. So there is
$\varrho<1$ that is greater than all their absolute values, and by {prf:ref}`lem-growth-of-powers`
$\|x\|=\|f^{-n}(f^n(x))\|\leq C\varrho^n\|f^n(x)\|$ for a norm on $E$ and all $n\in\mathbb{N}$. If the elements $f^n(x)$ are bounded, the
right-hand side tends to $0$.

(2) Let $\mathbb{R}^d=S\oplus U$ be the splitting of {prf:ref}`lem-splitting-by-the-eigenvalues`, and let $x=y+z$ with $y\in S$ and
$z\in U$. The projections onto $S$ and $U$ are linear, hence continuous, and they commute with $M$. So the sets $\{M^ny:n\in\mathbb{Z}\}$
and $\{M^nz:n\in\mathbb{Z}\}$ are bounded. By (1) for the restriction of $M$ to $U$ we have $z=0$. The restriction of $M$ to $S$ has only
eigenvalues $\mu$ with $0<|\mu|<1$, and (1) for its inverse gives $y=0$.
:::

:::{prf:lemma} Existence of bounded orbits
:label: lem-existence-of-bounded-orbits

Let $M\in M_d(\mathbb{R})$ have an eigenvalue $\mu$ with $|\mu|\leq1$. There is $x\neq0$ in $\mathbb{R}^d$ for which the set
$\{M^nx:n\in\mathbb{N}\}$ is bounded. If $M$ is invertible and $|\mu|=1$, then there is $x\neq0$ in $\mathbb{R}^d$ for which the set
$\{M^nx:n\in\mathbb{Z}\}$ is bounded.
:::

:::{prf:proof}
There is $w\in\mathbb{C}^d$ with $w\neq0$ and $Mw=\mu w$ ({prf:ref}`thm-eigenvalues-as-zeros`(1)). If the real part of $w$ is $0$, we
replace $w$ by $iw$. So we may assume that the real part $x$ of $w$ is not $0$. The vector $M^nx$ is the real part of $\mu^nw$. So its
coordinates are bounded by $|\mu|^n\max_j|w_j|$, for $n\in\mathbb{N}$, and also for negative $n$ if $M$ is invertible.
:::

The next lemma connects the torus with these linear maps: an orbit in the torus that stays small is the image of an orbit of the matrix that
stays small.

:::{prf:lemma} Small orbits in the torus
:label: lem-small-orbits-in-the-torus

Let $A\in M_d(\mathbb{Z})$, let $r\geq0$ with $\|A\|\,r\leq\frac12$, let $n\in\mathbb{N}$, and let $u\in\mathbb{T}^d$ with
$\|T_A^k(u)\|\leq r$ for $0\leq k\leq n$. If $x\in\mathbb{R}^d$ with $\pi(x)=u$ and $\|x\|=\|u\|$, then $\|A^kx\|=\|T_A^k(u)\|\leq r$ for
$0\leq k\leq n$.
:::

:::{prf:proof}
We use induction on $k$. For $k=0$ this is the choice of $x$. Let the claim hold for some $k<n$. Then
$\|A^{k+1}x\|\leq\|A\|\,\|A^kx\|\leq\|A\|\,r\leq\frac12$. By {prf:ref}`prop-properties-of-the-torus`(2) this implies
$\|A^{k+1}x\|=\|\pi(A^{k+1}x)\|=\|T_A^{k+1}(u)\|\leq r$.
:::

(sec-pt-expansive)=
## Expansive toral maps

Two points of the torus whose orbits stay close to each other differ by a point whose orbit stays small. By the preceding lemmas the
eigenvalues of the matrix decide whether there is such a point other than $0$.

:::{prf:definition} Hyperbolic toral automorphism
:label: def-hyperbolic-toral-automorphism

A real square matrix is *hyperbolic* if none of its eigenvalues has absolute value $1$. A *hyperbolic toral automorphism* is a map $T_A$ for
a hyperbolic matrix $A\in M_d(\mathbb{Z})$ with $\det A=1$ or $\det A=-1$.
:::

A hyperbolic toral automorphism is ergodic for the Haar measure ({prf:ref}`thm-ergodic-toral-endomorphisms`). For $d\leq1$ the only one is
the map of the torus with one point. For $d=2$ the hyperbolic toral automorphisms are the ergodic ones
({prf:ref}`prop-automorphisms-of-the-two-dimensional-torus`), and for $d=4$ there are ergodic toral automorphisms that are not hyperbolic
({prf:ref}`ex-ergodic-automorphism-with-unit-eigenvalues`). For $d\geq1$ the hyperbolic toral automorphisms are the toral automorphisms that
are Anosov diffeomorphisms ({prf:ref}`thm-hyperbolic-toral-automorphisms-are-anosov`).

:::{prf:theorem} Expanding toral endomorphisms
:label: thm-expanding-toral-endomorphisms

Let $A\in M_d(\mathbb{Z})$, and let $|\mu|>1$ for every eigenvalue $\mu$ of $A$. Then the toral endomorphism $T_A$ is positively expansive.
:::

:::{prf:proof}
Choose $r>0$ with $\|A\|\,r\leq\frac12$. Let $u,v\in\mathbb{T}^d$ with $\|T_A^k(u)-T_A^k(v)\|\leq r$ for every $k\in\mathbb{N}$, and let
$w=u-v$. Then $\|T_A^k(w)\|\leq r$ for every $k$. By {prf:ref}`prop-properties-of-the-torus`(2) there is $x\in\mathbb{R}^d$ with $\pi(x)=w$
and $\|x\|=\|w\|$, and by {prf:ref}`lem-small-orbits-in-the-torus` we have $\|A^kx\|\leq r$ for every $k$. So $x=0$ by
{prf:ref}`lem-bounded-orbits-of-matrices`(1), and $u=v$. Hence $r$ is an expansive constant, and $T_A$ is positively expansive by
{prf:ref}`prop-expansive-constants`(1).
:::

:::{prf:theorem} Hyperbolic toral automorphisms are expansive
:label: thm-hyperbolic-toral-automorphisms-are-expansive

Every hyperbolic toral automorphism is expansive.
:::

:::{prf:proof}
Let $T_A$ be such a map. The matrix $A^{-1}$ has integer entries, and $T_A^{-1}=T_{A^{-1}}$ ({prf:ref}`prop-toral-automorphisms`). Choose
$r>0$ with $\|A\|\,r\leq\frac12$ and $\|A^{-1}\|\,r\leq\frac12$. Let $u,v\in\mathbb{T}^d$ with $\|T_A^k(u)-T_A^k(v)\|\leq r$ for every
$k\in\mathbb{Z}$, let $w=u-v$, and let $x\in\mathbb{R}^d$ with $\pi(x)=w$ and $\|x\|=\|w\|$. By {prf:ref}`lem-small-orbits-in-the-torus` for
$A$ and for $A^{-1}$ we have $\|A^kx\|\leq r$ for every $k\in\mathbb{Z}$. So $x=0$ by {prf:ref}`lem-bounded-orbits-of-matrices`(2), and
$u=v$. Hence $r$ is an expansive constant, and $T_A$ is expansive by {prf:ref}`prop-expansive-constants`(1).
:::

The conditions on the eigenvalues are also necessary.

:::{prf:proposition} Eigenvalues of expansive toral maps
:label: prop-eigenvalues-of-expansive-toral-maps

Let $A\in M_d(\mathbb{Z})$.

1. If $T_A$ is positively expansive, then $|\mu|>1$ for every eigenvalue $\mu$ of $A$.
1. If $T_A$ is bijective and expansive, then $T_A$ is a hyperbolic toral automorphism.
:::

:::{prf:proof}
If the conclusion of (1) does not hold, then by {prf:ref}`lem-existence-of-bounded-orbits` there are $x\neq0$ in $\mathbb{R}^d$ and $c>0$
with $\|A^nx\|\leq c$ for every $n\in\mathbb{N}$. In (2) we have $\det A=\pm1$ by {prf:ref}`prop-toral-automorphisms`, and if $A$ is not
hyperbolic, there are such $x$ and $c$ with $\|A^nx\|\leq c$ for every $n\in\mathbb{Z}$. Let $r>0$, choose $t>0$ with
$tc\leq\min(r,\frac12)$, and let $u=\pi(tx)$. Since $0<\|tx\|\leq\frac12$, we have $u\neq0$. For all these $n$ we have
$\|T_A^n(u)-T_A^n(0)\|=\|\pi(tA^nx)\|\leq tc\leq r$. So $T_A$ is not positively expansive in (1), or not expansive in (2), with the constant
$r$. Since $r$ is arbitrary, the claims follow from {prf:ref}`prop-expansive-constants`(1).
:::

So a toral automorphism is expansive if and only if it is hyperbolic. In particular the circle has no expansive automorphisms. For every
$d\geq2$ the torus $\mathbb{T}^d$ has some: the polynomial $t^3-t-1$ has one real zero $\mu>1$ and two complex conjugate zeros of absolute
value $\mu^{-1/2}<1$, and so one can take a block diagonal matrix whose blocks are copies of its companion matrix and of the matrix of the
cat map. By {prf:ref}`cor-expansive-actions-on-compact-spaces` expansiveness does not depend on the metric that is chosen on the torus.

(sec-pt-classes)=
## Classes of periodic points

The periodic points of period $n$ correspond to the elements of $\mathbb{Z}^d/(1-A^n)\mathbb{Z}^d$. Since $1-A^n$ is a multiple of $1-A$,
each of them also has a class in the group $\mathbb{Z}^d/(1-A)\mathbb{Z}^d$, which does not depend on $n$. All points of an orbit have the
same class.

:::{prf:definition} Class of a periodic point
:label: def-class-of-a-periodic-point

Let $A\in M_d(\mathbb{Z})$, let $n\geq1$ with $\det(1-A^n)\neq0$, and let $u\in\mathrm{Per}_n(T_A)$. Choose $x\in\mathbb{R}^d$ with
$\pi(x)=u$. The *class* of $u$ at the period $n$ is the element

$$
\tau_n(u)=(1-A^n)x+(1-A)\mathbb{Z}^d\ \in\ \mathbb{Z}^d/(1-A)\mathbb{Z}^d .
$$
:::

The vector $(1-A^n)x$ has integer coordinates, because $\pi((1-A^n)x)=T_{1-A^n}(u)=0$ by {prf:ref}`prop-periodic-points-as-a-kernel`. If $x$
is replaced by $x+w$ with $w\in\mathbb{Z}^d$, then the vector changes by $(1-A^n)w=(1-A)(1+A+\dots+A^{n-1})w\in(1-A)\mathbb{Z}^d$. So the
class is well defined. This does not use the condition $\det(1-A^n)\neq0$, and neither do the proofs of (2) and (3) in the next proposition.
The condition is needed for the surjectivity in (1) and for the number of points in {prf:ref}`thm-equidistribution-of-classes`. Without it
the set $\mathrm{Per}_n(T_A)$ is infinite, and there may be elements of the group that are not the class of a point: for the identity matrix
and $d\geq1$ all points have class $0$, while the group is $\mathbb{Z}^d$.

:::{prf:proposition} Rules for the classes
:label: prop-rules-for-classes-of-periodic-points

Let $A\in M_d(\mathbb{Z})$, and let $n\geq1$ with $\det(1-A^n)\neq0$.

1. The map $\tau_n\colon\mathrm{Per}_n(T_A)\to\mathbb{Z}^d/(1-A)\mathbb{Z}^d$ is a surjective homomorphism.
1. We have $\tau_n(T_A(u))=\tau_n(u)$ for every $u\in\mathrm{Per}_n(T_A)$.
1. Let $k\geq1$ with $\det(1-A^{nk})\neq0$. Then $\tau_{nk}(u)=k\,\tau_n(u)$ for every $u\in\mathrm{Per}_n(T_A)$.
:::

:::{prf:proof}
Let $u=\pi(x)$ and $v=(1-A^n)x$. (1) The map is a homomorphism, because $v$ depends linearly on $x$. For every $v\in\mathbb{Z}^d$ the point
$\pi((1-A^n)^{-1}v)$ lies in $\mathrm{Per}_n(T_A)$ and has the class of $v$. (2) We have $T_A(u)=\pi(Ax)$ and $(1-A^n)Ax=Av=v-(1-A)v$. (3)
We have $(1-A^{nk})x=(1+A^n+\dots+A^{n(k-1)})v$. Each vector $A^jv$ with $j\in\mathbb{N}$ differs from $v$ by an element of
$(1-A)\mathbb{Z}^d$, since $1-A^j$ is a multiple of $1-A$. So the class of the sum is $k$ times the class of $v$.
:::

:::{prf:theorem} Equidistribution of the classes
:label: thm-equidistribution-of-classes

Let $A\in M_d(\mathbb{Z})$, and let $n\geq1$ with $\det(1-A^n)\neq0$. For every $c\in\mathbb{Z}^d/(1-A)\mathbb{Z}^d$ there are exactly
$|\det(1+A+\dots+A^{n-1})|$ points $u\in\mathrm{Per}_n(T_A)$ with $\tau_n(u)=c$.
:::

:::{prf:proof}
Let $S=1+A+\dots+A^{n-1}$. Then $1-A^n=S(1-A)$, and so $\det(1-A^n)=\det(S)\det(1-A)$. In particular $\det(1-A)\neq0$, and the group
$\mathbb{Z}^d/(1-A)\mathbb{Z}^d$ has $|\det(1-A)|$ elements ({prf:ref}`thm-quotients-by-submodules-of-full-rank`(2) and (4)). By
{prf:ref}`prop-rules-for-classes-of-periodic-points`(1) the points with a given class form a coset of the kernel of $\tau_n$. So all classes
have the same number of points, and by {prf:ref}`thm-number-of-periodic-points-of-toral-endomorphisms` this number is
$|\det(1-A^n)|/|\det(1-A)|=|\det S|$.
:::

So for every function $f$ on $\mathbb{Z}^d/(1-A)\mathbb{Z}^d$ with values in an abelian group the sum of the elements $f(\tau_n(u))$ over
all $u\in\mathrm{Per}_n(T_A)$ is $|\det(1+A+\dots+A^{n-1})|$ times the sum of all values of $f$.

The classes can be recorded in the zeta function. Let $C$ be a finite abelian group, and let $\mathbb{Q}[C]$ be its group ring, with the
basis of the elements $[c]$ for $c\in C$ and the multiplication $[c][c']=[c+c']$.

:::{prf:theorem} Signed zeta function with classes
:label: thm-zeta-function-with-classes

Let $A\in M_d(\mathbb{Z})$ with $\det(1-A^n)\neq0$ for every $n\geq1$, and let $s_n\in\{1,-1\}$ be the sign of $\det(1-A^n)$. Let
$C=\mathbb{Z}^d/(1-A)\mathbb{Z}^d$ and $P=\frac1{|C|}\sum_{c\in C}[c]\in\mathbb{Q}[C]$. In the ring of the formal power series over
$\mathbb{Q}[C]$

$$
\exp\Bigl(\sum_{n\geq1}\ \sum_{u\in\mathrm{Per}_n(T_A)}\frac{s_n}n\,[\tau_n(u)]\,z^n\Bigr)=1+P\,\bigl(Z_A(z)-1\bigr) .
$$

So for $n\geq1$ and $c\in C$ the coefficient of $[c]\,z^n$ is the coefficient of $z^n$ in $Z_A(z)$, divided by $|\det(1-A)|$.
:::

:::{prf:proof}
We have $|C|=|\det(1-A)|$ ({prf:ref}`thm-quotients-by-submodules-of-full-rank`(4)). By {prf:ref}`thm-equidistribution-of-classes`

$$
\begin{aligned}
\sum_{u\in\mathrm{Per}_n(T_A)}s_n\,[\tau_n(u)]&=s_n\,|\det(1+A+\dots+A^{n-1})|\,|C|\,P\\
&=s_n\,|\det(1-A^n)|\,P=\det(1-A^n)\,P .
\end{aligned}
$$

So the series in the exponential function is $Ph$ with $h=\sum_{n\geq1}\frac1n\det(1-A^n)z^n$. Since $[c]P=P$ for every $c\in C$, we have
$P^2=P$, and so $\exp(Ph)=1+P\sum_{k\geq1}\frac{h^k}{k!}=1+P(\exp(h)-1)$.
:::

The double sum can be ordered by the periodic orbits. Let $O$ be an orbit with $m$ points and the class $c_O=\tau_m(u)$ for $u\in O$. Its
points belong to $\mathrm{Per}_n(T_A)$ if and only if $n=mk$ with $k\geq1$, and then their class is $kc_O$ by
{prf:ref}`prop-rules-for-classes-of-periodic-points`(3). So $O$ contributes $\sum_{k\geq1}\frac{s_{mk}}k\,[kc_O]\,z^{mk}$.

(sec-pt-examples)=
## Examples

:::{prf:example} Periodic points of the cat map
:label: ex-periodic-points-of-the-cat-map

Let $T_P$ be the cat map $(u,v)\mapsto(2u+v,u+v)$ of $\mathbb{T}^2$.

1. For $n\geq1$ we have $\det(1-P^n)=2-\operatorname{tr}(P^n)<0$, and $T_P$ has exactly $\operatorname{tr}(P^n)-2$ periodic points of period
   $n$. For $n=1,2,3,4$ these are $1$, $5$, $16$, and $45$ points.
1. The point $0$ is the only fixed point of $T_P$. The four other points $u$ with $T_P^2(u)=u$ are the points $\pi(\frac j5,\frac{2j}5)$
   with $j=1,2,3,4$. They have minimal period $2$.
1. The zeta function of $T_P$ is $\frac{(1-z)^2}{1-3z+z^2}$, and the signed zeta function of $P$ is $1-\sum_{n\geq1}nz^n$.
1. The periodic points of $T_P$ are the points of finite order, that is, the points with rational coordinates. The map $T_P$ is expansive,
   but not positively expansive.
:::

:::{prf:proof}
By {prf:ref}`ex-cat-map` the matrix $P$ has determinant $1$, trace $3$, and the eigenvalues $\mu=\frac{3+\sqrt5}2$ and $\mu^{-1}$.

(1) For a matrix $B$ with $2$ rows and $\det B=1$ we have $\det(1-B)=2-\operatorname{tr}B$ ({prf:ref}`prop-characteristic-polynomial`(1)).
For $B=P^n$ the trace is $\mu^n+\mu^{-n}>2$. The numbers $t_n=\mu^n+\mu^{-n}$ satisfy $t_{n+1}=3t_n-t_{n-1}$, and so they are
$2,3,7,18,47,\dots$ for $n=0,1,2,3,4,\dots$. The number of the periodic points is that of
{prf:ref}`thm-number-of-periodic-points-of-toral-endomorphisms`.

(2) The matrix $1-P^2$ has the rows $(-4,-3)$ and $(-3,-1)$, and it maps the vector $(\frac15,\frac25)$ to $(-2,-1)$. So the five multiples
of $\pi(\frac15,\frac25)$ are the five points in the kernel of $T_{1-P^2}$. Only $0$ is a fixed point, since there is only one. The minimal
period of the others is $2$ by {prf:ref}`thm-minimal-period`(2).

(3) This is {prf:ref}`cor-zeta-function-in-dimension-two` with $\sigma=1$, and {prf:ref}`prop-signed-zeta-function-in-dimension-two`(2) with
$\det(1-P)=-1$.

(4) By (1) we have $\det(1-P^n)\neq0$ for every $n\geq1$, and {prf:ref}`thm-periodic-points-of-toral-automorphisms` applies. The points of
finite order are the points with rational coordinates by {prf:ref}`prop-circle-torsion`(1). The map is expansive by
{prf:ref}`thm-hyperbolic-toral-automorphisms-are-expansive`. It is not positively expansive, because $0<\mu^{-1}<1$
({prf:ref}`prop-eigenvalues-of-expansive-toral-maps`(1)).
:::

:::{prf:example} Periodic points of toral endomorphisms
:label: ex-periodic-points-of-toral-endomorphisms

1. Let $d\geq1$, and let $m$ be an integer with $|m|\geq2$. The map $u\mapsto mu$ of $\mathbb{T}^d$ has $|m^n-1|^d$ periodic points of
   period $n\geq1$, and it is positively expansive.
1. The fixed points of the toral automorphism $(u,v)\mapsto(u+v,v)$ of $\mathbb{T}^2$ are the infinitely many points $(u,0)$, and it is not
   expansive.
1. The point $(0,\frac12+\mathbb{Z})$ is a fixed point of the map $(u,v)\mapsto(2u,3v)$, although its order $2$ divides the determinant $6$
   of the matrix. The point $(\frac12+\mathbb{Z},0)$ has the same order, but it is not a periodic point.
1. The ergodic toral automorphism of $\mathbb{T}^4$ in {prf:ref}`ex-ergodic-automorphism-with-unit-eigenvalues` has only finitely many
   periodic points of each period $n\geq1$, but it is not expansive.
:::

:::{prf:proof}
(1) The matrix is $A=m1$, and $\det(1-A^n)=(1-m^n)^d$. The only eigenvalue is $m$, with multiplicity $d$. So the claims follow from
{prf:ref}`thm-number-of-periodic-points-of-toral-endomorphisms` and {prf:ref}`thm-expanding-toral-endomorphisms`.

(2) The equation $(u+v,v)=(u,v)$ means that $v=0$. The only eigenvalue of the matrix is $1$, and so the map is not expansive by
{prf:ref}`prop-eigenvalues-of-expansive-toral-maps`(2).

(3) We have $3\cdot\frac12=\frac12+1$ and $2\cdot\frac12=1$. So the second point is mapped to the fixed point $0$.

(4) The first claim follows from {prf:ref}`cor-ergodicity-and-determinants` and
{prf:ref}`thm-number-of-periodic-points-of-toral-endomorphisms`, and the second one from
{prf:ref}`prop-eigenvalues-of-expansive-toral-maps`(2), because the matrix has eigenvalues of absolute value $1$.
:::

% history

The zeta function of {prf:ref}`def-dynamical-zeta-function` goes back to a paper of Artin and Mazur of 1965, which counts the isolated
periodic points of a map (pp. 3 and 5 of the Russian translation of {cite}`ArtinMazur1965`). Smale's survey of 1967 uses it for
diffeomorphisms with only finitely many periodic points of each period (p. 764 of {cite}`Smale1967`). The survey takes the diffeomorphisms
of the torus $\mathbb{T}^n$ given by hyperbolic matrices in $GL(n,\mathbb{Z})$ as the simplest examples of Anosov diffeomorphisms, says that
their periodic points are dense, and counts them with the trace formula of Lefschetz (pp. 757–758 of {cite}`Smale1967`). The two-dimensional
example had been communicated to Smale by Thom (p. 764 of {cite}`Smale1967`). For these diffeomorphisms Smale gives the zeta function in
which every fixed point of an iterate is counted with its index. It is the product of {prf:ref}`prop-signed-zeta-function`, written with the
eigenvalues. The zeta function itself is obtained from it by a change of the sign of the variable or by taking the inverse, where this is
necessary (Propositions 4.14 and 4.15, pp. 768–769 of {cite}`Smale1967`). For every integer matrix the product formula of
{prf:ref}`prop-signed-zeta-function` is a proposition of Baake, Lau, and Paskunas (Proposition 1 of {cite}`BaakeLauPaskunas2010`).

Baake, Roberts, and Weiss have the zeta function of {prf:ref}`cor-zeta-function-in-dimension-two` for hyperbolic matrices in
$GL(2,\mathbb{Z})$, as a generalisation of a result of a paper of Degli Esposti and Isola {cite:p}`DegliEspostiIsola1995`, which we have not
seen (Introduction and Proposition 1 of {cite}`BaakeRobertsWeiss2008`). Baake, Lau, and Paskunas call the formula of
{prf:ref}`thm-zeta-function-of-toral-endomorphisms` well known for integer matrices without roots of unity among their eigenvalues, with
references to Smale and to a monograph of Fel'shtyn (pp. 2 and 5 of {cite}`BaakeLauPaskunas2010`). The monograph proves the corresponding
formula for the Nielsen zeta function of a continuous map of a nilmanifold into itself, if the Reidemeister numbers of all iterates are
finite (Theorem 45 of {cite}`Felshtyn1996`). Baake, Lau, and Paskunas give an elementary proof, by the signs of the determinants and the
traces of the exterior powers, which is also the proof on this page. They count isolated fixed points and show that with this convention the
formula holds for every integer matrix, also if there are roots of unity among the eigenvalues (Theorem 1 of {cite}`BaakeLauPaskunas2010`).
The two papers and the monograph are cited in the versions that their authors have posted.

Eisenberg proved in 1966 that an automorphism of a real or complex vector space of finite dimension is expansive if and only if no
eigenvalue has absolute value $1$ (Theorem 1, p. 307 of {cite}`Eisenberg1966Automorphisms`), and in a second paper that for $n>1$ the
expansive automorphisms of the $n$-dimensional torus are those given by the matrices with this property (Theorem 4, p. 319 of
{cite}`Eisenberg1966`). This paper mentions an earlier result of Reddy on matrices with $n$ distinct real eigenvalues different from $1$ (p.
318 of {cite}`Eisenberg1966`); Reddy's paper we have not seen {cite:p}`Reddy1965`. {prf:ref}`thm-expanding-toral-endomorphisms` is not
stated there, but it follows at once from two results of the paper. A continuous endomorphism of a topological group $G$ that maps a
discrete normal subgroup $H$ into itself is positively expansive if and only if the induced endomorphism of $G/H$ is (Corollary to Theorem
2, p. 317 of {cite}`Eisenberg1966`), and an automorphism of a real vector space of finite dimension is positively expansive if and only if
all its complex eigenvalues have an absolute value greater than $1$ (Lemma 2, p. 319 of {cite}`Eisenberg1966`). For an integer $k$ with
$|k|\geq2$ Eisenberg also proved that the map $x\mapsto x^k$ of a compact connected group is positively expansive if and only if the group
is a torus (Theorem 6, p. 320 of {cite}`Eisenberg1966`). The book of Walters has the criterion for the automorphisms of tori, with the
sketch of a proof (Section 5.6, Example (2), pp. 143–144 of {cite}`Walters1982`).

That the periodic points of an ergodic toral automorphism are the points with rational coordinates is a theorem in the book of Walters,
which adds that the points with rational coordinates are periodic points of every toral automorphism, so that its periodic points are dense
(Theorem 5.11 and its proof, pp. 129–130 of {cite}`Walters1982`). The book also counts the points in the kernel of a surjective toral
endomorphism by the determinant, and in this way the periodic points of an expansive toral automorphism (proof of Theorem 8.18, p. 205 of
{cite}`Walters1982`). The proofs of {prf:ref}`prop-order-of-periodic-points` and {prf:ref}`prop-orbits-of-points-of-finite-order` on this
page also give statements on endomorphisms.

% formalisation-note

The formalisation links on this page point to Tau Ceti (by the Tau Ceti contributors). The periodic points, their number, and their orders
are in `TauCeti/Dynamics/PeriodicPts/ToralEndomorphism.lean`. The file `TauCeti/Dynamics/TorusAutomorphism.lean` treats invertible integer
matrices on a power of a circle of any length, with the signed count of the periodic points and the signed zeta function in dimension $2$.
For matrices over a field the signed zeta function is contained in two files of the directory `TauCeti/LinearAlgebra`:
`ExteriorPower/Trace.lean` has the formula with the traces of the exterior powers, and `Matrix/Charpoly/Zeta.lean` has the product formula
for exponentials of alternating sums of traces, and the case of matrices with two rows. The expansive toral maps are in
`TauCeti/Dynamics/Expansive/Toral.lean`, and the definition of expansive maps is in `TauCeti/Dynamics/Expansive.lean` (the author named
there is Claude). The lemmas on real matrices are in `TauCeti/LinearAlgebra/Charpoly/SpectralSplit.lean` and in the files
`SpectralPower.lean` and `BoundedOrbit.lean` of the directory `TauCeti/Analysis/Normed/Operator`. The signs of the determinants in
{prf:ref}`lem-signs-of-determinants` are in `TauCeti/LinearAlgebra/Matrix/Charpoly/DetSign.lean`. The files `Basic.lean` and `Zeta.lean` of
the directory `TauCeti/Dynamics/TorusAutomorphism/Torsion` have the classes of the periodic points. The zeta function with classes is given
there for invertible integer matrices, as the exponential of a sum over the periodic orbits in a Novikov ring. The cat map is in
`TauCeti/Dynamics/CatMap.lean`, some of its periodic points are in `TauCeti/Examples/Dynamics/PeriodicPts/ToralEndomorphism.lean`, and that
it is not positively expansive is in `TauCeti/Examples/Dynamics/Expansive/Toral.lean`. These files do not contain the zeta function of a
toral endomorphism without signs, the necessity of the conditions on the eigenvalues in {prf:ref}`prop-eigenvalues-of-expansive-toral-maps`
in general, and the density of the periodic points.
