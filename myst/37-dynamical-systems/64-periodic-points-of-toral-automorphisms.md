(sec-periodic-points-of-toral-automorphisms)=
# Periodic points and entropy of toral automorphisms

A square matrix $A$ with integer entries acts on the torus $\mathbb{R}^d/\mathbb{Z}^d$, and the points that return to their place after $n$
steps form a subgroup. If the number $|\det(1-A^n)|$ is not zero, it is the number of these points. For example, the matrix with the rows
$(2,1)$ and $(1,1)$ gives the cat map of the two-dimensional torus. It has $1$ fixed point, $5$ points that return after two steps, $16$
that return after three steps, and $45$ that return after four steps. The numbers grow like the powers of $\frac{3+\sqrt5}2$, the eigenvalue
of the matrix outside the unit disc, and the topological entropy of the map is the logarithm of this eigenvalue.

This page contains, as its main results, the number of the periodic points of a toral endomorphism
({prf:ref}`thm-number-of-periodic-points-of-toral-endomorphisms`); the theorem that the periodic points of a toral automorphism with only
finitely many periodic points of each period are the points with rational coordinates
({prf:ref}`thm-periodic-points-of-toral-automorphisms`); the zeta function, which is a rational function
({prf:ref}`thm-zeta-function-of-toral-endomorphisms`); the expansiveness of the toral endomorphisms all of whose eigenvalues lie outside the
closed unit disc ({prf:ref}`thm-expanding-toral-endomorphisms`) and of the hyperbolic toral automorphisms
({prf:ref}`thm-hyperbolic-toral-automorphisms-are-expansive`); and the theorem that the topological entropy is the sum of the logarithms of
the absolute values of the eigenvalues outside the unit disc ({prf:ref}`thm-spectral-bound-for-the-entropy` and
{prf:ref}`thm-entropy-of-toral-endomorphisms`).

It also contains the description of the periodic points as a kernel ({prf:ref}`prop-periodic-points-as-a-kernel`); the orders of periodic
points and the orbits of the points of finite order ({prf:ref}`prop-order-of-periodic-points` and
{prf:ref}`prop-orbits-of-points-of-finite-order`); the density of the periodic points
({prf:ref}`cor-density-of-periodic-points-of-toral-endomorphisms`) and the growth of their number
({prf:ref}`prop-growth-of-the-number-of-periodic-points`); the signs of the determinants $\det(1-A^n)$
({prf:ref}`lem-signs-of-determinants`) and the signed zeta function ({prf:ref}`def-signed-zeta-function`,
{prf:ref}`prop-signed-zeta-function` and {prf:ref}`prop-signed-zeta-function-in-dimension-two`), with the zeta function in dimension $2$
({prf:ref}`cor-zeta-function-in-dimension-two`); the classes of periodic points modulo the image of $1-A$
({prf:ref}`def-class-of-a-periodic-point` and {prf:ref}`prop-rules-for-classes-of-periodic-points`), their equidistribution
({prf:ref}`thm-equidistribution-of-classes`), and the zeta function with classes ({prf:ref}`thm-zeta-function-with-classes`); lemmas on real
matrices, on their powers and orbits, and on small orbits in the torus ({prf:ref}`lem-splitting-by-the-eigenvalues`,
{prf:ref}`lem-growth-of-powers`, {prf:ref}`lem-bounded-orbits-of-matrices`, and {prf:ref}`lem-small-orbits-in-the-torus`); the definition of
hyperbolic toral automorphisms ({prf:ref}`def-hyperbolic-toral-automorphism`) and the eigenvalues of expansive toral maps
({prf:ref}`prop-eigenvalues-of-expansive-toral-maps`); Bowen balls of endomorphisms of groups
({prf:ref}`prop-bowen-balls-of-endomorphisms`), of matrices ({prf:ref}`lem-volumes-of-bowen-balls-of-matrices`), and of the torus
({prf:ref}`prop-bowen-balls-of-the-torus`), with the entropy as the rate at which their measure decreases
({prf:ref}`prop-nets-covers-and-bowen-balls` and {prf:ref}`prop-entropy-by-bowen-balls`); the relation between the entropy and the periodic
points ({prf:ref}`cor-entropy-and-periodic-points-of-toral-endomorphisms`); and examples ({prf:ref}`ex-periodic-points-of-the-cat-map` and
{prf:ref}`ex-periodic-points-of-toral-endomorphisms`).

**Conventions.** The notation is that of [](#sec-toral-endomorphisms): the torus $\mathbb{T}^d$ with $d\in\mathbb{N}$, the projection
$\pi\colon\mathbb{R}^d\to\mathbb{T}^d$, the function $\|u\|$ on $\mathbb{T}^d$ and the maximum norm $\|x\|$ on $\mathbb{R}^d$, the Haar
measure $\lambda$ with $\lambda(\mathbb{T}^d)=1$, and the toral endomorphism $T_A$ of a matrix $A\in M_d(\mathbb{Z})$. The torus carries the
metric $(u,v)\mapsto\|u-v\|$. For $M\in M_d(\mathbb{R})$ let $\|M\|$ be the maximum of $\|Mx\|$ for $\|x\|\leq1$. The eigenvalues of a real
matrix, and of an endomorphism of a real vector space of finite dimension, are the complex zeros of its characteristic polynomial. If we say
*with multiplicities*, each of them is repeated according to its multiplicity as a zero. Empty products are $1$, and empty sums are $0$. The
volume $\operatorname{vol}(B)$ of a Borel set $B\subseteq\mathbb{R}^d$ is its Lebesgue measure. Periodic points and the sets
$\mathrm{Per}_n(f)$ and $\mathrm{Per}(f)$ are as in {prf:ref}`def-periodic-point`. So a periodic point of period $n$ satisfies $f^n(u)=u$,
and $n$ need not be the minimal period.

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
measure ({prf:ref}`thm-ergodic-toral-endomorphisms`).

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

The points of finite order of $\mathbb{T}^d$ are the points $\pi(x)$ with $x\in\mathbb{Q}^d$ ({prf:ref}`prop-circle-torsion`(1)).

:::{prf:proposition} Orbits of the points of finite order
:label: prop-orbits-of-points-of-finite-order

Let $A\in M_d(\mathbb{Z})$, and let $u\in\mathbb{T}^d$ be an element of the finite order $N$.

1. The set $\{T_A^k(u):k\in\mathbb{N}\}$ is finite.
1. If $N$ and $\det A$ are coprime, then $u$ is a periodic point of $T_A$. In particular every element of finite order is a periodic point
   of $T_A$ if $\det A=1$ or $\det A=-1$.
:::

:::{prf:proof}
Let $E=\{v\in\mathbb{T}^d:Nv=0\}$. This set has $N^d$ elements ({prf:ref}`prop-circle-torsion`(2)). It contains $u$, and $T_A$ maps it into
itself, because $T_A$ is a homomorphism. This proves (1). Let $N$ and $\det A$ be coprime. There is an integer $c$ with $c\det A\equiv1$
modulo $N$. If $v\in E$ and $T_A(v)=0$, then $\det(A)\,v=T_{\operatorname{adj}(A)}(T_A(v))=0$ by {prf:ref}`thm-adjugate-inverse`, and so
$v=c\det(A)\,v=0$. Hence $T_A$ is injective on the finite set $E$, and all points of $E$ are periodic points by
{prf:ref}`prop-periodic-finite`(3).
:::

:::{prf:theorem} Periodic points of toral automorphisms
:label: thm-periodic-points-of-toral-automorphisms

Let $A\in M_d(\mathbb{Z})$ with $\det A=1$ or $\det A=-1$, and let $\det(1-A^n)\neq0$ for every $n\geq1$. A point $u\in\mathbb{T}^d$ is a
periodic point of $T_A$ if and only if it has finite order, that is, if and only if $u=\pi(x)$ for some $x\in\mathbb{Q}^d$.
:::

:::{prf:proof}
Periodic points have finite order by {prf:ref}`prop-order-of-periodic-points`, and elements of finite order are periodic points by
{prf:ref}`prop-orbits-of-points-of-finite-order`(2). The second description of the elements of finite order is
{prf:ref}`prop-circle-torsion`(1), applied to the coordinates.
:::

By {prf:ref}`cor-ergodicity-and-determinants` the hypotheses say that $T_A$ is a toral automorphism that is ergodic for the Haar measure.
Both of them are needed. If $A$ is the identity matrix and $d\geq1$, all points are periodic points. For the map $u\mapsto2u$ of
$\mathbb{T}$ the point $\frac12+\mathbb{Z}$ has the order $2$, but it is not a periodic point, because its image $0$ is a fixed point.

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

:::{prf:proposition} Growth of the number of periodic points
:label: prop-growth-of-the-number-of-periodic-points

Let $A\in M_d(\mathbb{Z})$ be a matrix without eigenvalues of absolute value $1$, and let $\mu_1,\dots,\mu_d$ be its eigenvalues with
multiplicities. Then $\det(1-A^n)\neq0$ for every $n\geq1$, and

$$
\lim_{n\to\infty}\frac1n\log|\det(1-A^n)|=\sum_{|\mu_i|>1}\log|\mu_i| .
$$
:::

:::{prf:proof}
The matrix $A$ is similar over $\mathbb{C}$ to an upper triangular matrix with the diagonal entries $\mu_1,\dots,\mu_d$
({prf:ref}`thm-triangularisable-endomorphisms`), and so $\det(1-A^n)=\prod_i(1-\mu_i^n)$. No factor is $0$. If $|\mu_i|<1$, then
$\log|1-\mu_i^n|\to0$. If $|\mu_i|>1$, then $\frac1n\log|1-\mu_i^n|=\log|\mu_i|+\frac1n\log|1-\mu_i^{-n}|$, and the last term tends to $0$.
:::

If there are eigenvalues of absolute value $1$ that are not roots of unity, the numbers $|1-\mu_i^n|$ can be small, and the argument does
not apply.

(sec-pt-zeta)=
## The zeta function

The number of the periodic points of period $n$ is the absolute value of $\det(1-A^n)$, and this determinant can be negative. Its sign
depends on $n$ in a simple way.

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
$T_A^n$, if this determinant is not $0$. If every point of $\mathrm{Per}_n(T_A)$ is counted with this sign, then the result is $\det(1-A^n)$
by {prf:ref}`thm-number-of-periodic-points-of-toral-endomorphisms`. These numbers are also defined if $\det(1-A^n)=0$, and they are
combinations of traces.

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
By {prf:ref}`lem-finite-orbits-of-integer-matrices`(1) we have $\det(1-A^n)\neq0$ for every $n\geq1$. So by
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

Let $A\in M_2(\mathbb{Z})$ with $\det A=1$ or $\det A=-1$, and let no eigenvalue of $A$ have the absolute value $1$. Then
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
class is well defined.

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

(sec-pt-matrices)=
## Matrices with eigenvalues inside and outside the unit disc

The following lemmas on linear maps are used for the expansiveness and for the entropy.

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

:::{prf:lemma} Growth of the powers
:label: lem-growth-of-powers

Let $E$ be a real normed space of finite dimension, let $f\colon E\to E$ be linear, and let $\varrho>0$ be a number such that
$|\mu|<\varrho$ for every eigenvalue $\mu$ of $f$. There is a constant $C\geq1$ with $\|f^n(x)\|\leq C\varrho^n\|x\|$ for all
$n\in\mathbb{N}$ and $x\in E$.
:::

:::{prf:proof}
By a choice of a basis we may assume that $E=\mathbb{R}^k$, and by {prf:ref}`thm-finite-dimensional-norms` that the norm is the maximum
norm. The case $k=0$ is trivial. Let $k\geq1$, and let $M$ be the matrix of $f$. The matrices in $M_k(\mathbb{C})$ with the operator norm of
the maximum norm on $\mathbb{C}^k$ form a Banach algebra, and the spectrum of $M$ in it is the set of the eigenvalues of $M$. So the Gelfand
radius of $M$ is the largest absolute value of an eigenvalue ({prf:ref}`thm-spectral-radius-gelfand-radius`), and it is less than $\varrho$.
By {prf:ref}`thm-gelfand-radius-limit`(2) there is a constant $C$ with $\|M^n\|\leq C\varrho^n$ for all $n\geq1$, and we may take $C\geq1$,
so that it also holds for $n=0$.
:::

:::{prf:lemma} Bounded orbits
:label: lem-bounded-orbits-of-matrices

Let $M\in M_d(\mathbb{R})$.

1. Let $|\mu|>1$ for every eigenvalue $\mu$ of $M$. If $x\in\mathbb{R}^d$ and the set $\{M^nx:n\in\mathbb{N}\}$ is bounded, then $x=0$.
1. Let $M$ be invertible and without eigenvalues of absolute value $1$. If $x\in\mathbb{R}^d$ and the set $\{M^nx:n\in\mathbb{Z}\}$ is
   bounded, then $x=0$.
1. Let $M$ have an eigenvalue $\mu$ with $|\mu|\leq1$. There is $x\neq0$ in $\mathbb{R}^d$ for which $\{M^nx:n\in\mathbb{N}\}$ is bounded.
   If $M$ is invertible and $|\mu|=1$, then there is $x\neq0$ for which $\{M^nx:n\in\mathbb{Z}\}$ is bounded.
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

(3) There is $w\in\mathbb{C}^d$ with $w\neq0$ and $Mw=\mu w$. If the real part of $w$ is $0$, we replace $w$ by $iw$. So we may assume that
the real part $x$ of $w$ is not $0$. The vector $M^nx$ is the real part of $\mu^nw$. So its coordinates are bounded by $|\mu|^n\max_j|w_j|$,
for $n\in\mathbb{N}$, and also for negative $n$ if $M$ is invertible.
:::

A small orbit in the torus can be lifted to an orbit of the matrix.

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

:::{prf:definition} Hyperbolic toral automorphism
:label: def-hyperbolic-toral-automorphism

A real square matrix is *hyperbolic* if none of its eigenvalues has the absolute value $1$. A *hyperbolic toral automorphism* is a map $T_A$
for a hyperbolic matrix $A\in M_d(\mathbb{Z})$ with $\det A=1$ or $\det A=-1$.
:::

A hyperbolic toral automorphism is ergodic for the Haar measure ({prf:ref}`thm-ergodic-toral-endomorphisms`). For $d\leq1$ the only one is
the map of the torus with one point. For $d=2$ the hyperbolic toral automorphisms are the ergodic ones
({prf:ref}`prop-automorphisms-of-the-two-dimensional-torus`), and for $d=4$ there are ergodic toral automorphisms that are not hyperbolic
({prf:ref}`ex-ergodic-automorphism-with-unit-eigenvalues`).

:::{prf:theorem} Expanding toral endomorphisms
:label: thm-expanding-toral-endomorphisms

Let $A\in M_d(\mathbb{Z})$, and let $|\mu|>1$ for every eigenvalue $\mu$ of $A$. Then the toral endomorphism $T_A$ is positively expansive.
:::

:::{prf:proof}
Choose $r>0$ with $\|A\|\,r\leq\frac12$. Let $u,v\in\mathbb{T}^d$ with $\|T_A^k(u)-T_A^k(v)\|\leq r$ for every $k\in\mathbb{N}$, and let
$w=u-v$. Then $\|T_A^k(w)\|\leq r$ for every $k$. By {prf:ref}`prop-properties-of-the-torus`(2) there is $x\in\mathbb{R}^d$ with $\pi(x)=w$
and $\|x\|=\|w\|$, and by {prf:ref}`lem-small-orbits-in-the-torus` we have $\|A^kx\|\leq r$ for every $k$. So $x=0$ by
{prf:ref}`lem-bounded-orbits-of-matrices`(1), and $u=v$. Hence $T_A$ is positively expansive with the constant $r$, and it is positively
expansive by {prf:ref}`prop-expansive-constants`(1).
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
$u=v$. Hence $T_A$ is expansive with the constant $r$.
:::

The conditions on the eigenvalues are also necessary.

:::{prf:proposition} Eigenvalues of expansive toral maps
:label: prop-eigenvalues-of-expansive-toral-maps

Let $A\in M_d(\mathbb{Z})$.

1. If $T_A$ is positively expansive, then $|\mu|>1$ for every eigenvalue $\mu$ of $A$.
1. If $T_A$ is bijective and expansive, then $T_A$ is a hyperbolic toral automorphism.
:::

:::{prf:proof}
If the conclusion of (1) does not hold, then by {prf:ref}`lem-bounded-orbits-of-matrices`(3) there are $x\neq0$ in $\mathbb{R}^d$ and $c>0$
with $\|A^nx\|\leq c$ for every $n\in\mathbb{N}$. In (2) we have $\det A=\pm1$ by {prf:ref}`prop-toral-automorphisms`, and if $A$ is not
hyperbolic, there are such $x$ and $c$ with $\|A^nx\|\leq c$ for every $n\in\mathbb{Z}$. Let $r>0$, choose $t>0$ with
$tc\leq\min(r,\frac12)$, and let $u=\pi(tx)$. Since $0<\|tx\|\leq\frac12$, we have $u\neq0$. For all these $n$ we have
$\|T_A^n(u)-T_A^n(0)\|=\|\pi(tA^nx)\|\leq tc\leq r$. So $T_A$ is not positively expansive in (1), or not expansive in (2), with the constant
$r$. Since $r$ is arbitrary, the claims follow from {prf:ref}`prop-expansive-constants`(1).
:::

So a toral automorphism is expansive if and only if it is hyperbolic. In particular the circle has no expansive automorphisms. For every
$d\geq2$ the torus $\mathbb{T}^d$ has some: the polynomial $t^3-t-1$ has one real zero $\mu>1$ and two complex conjugate zeros of absolute
value $\mu^{-1/2}<1$, and so one can take a block diagonal matrix whose blocks are its companion matrix and the matrix of the cat map. By
{prf:ref}`cor-expansive-actions-on-compact-spaces` expansiveness does not depend on the metric that is chosen on the torus.

(sec-pt-bowen-balls)=
## Bowen balls

The points that stay close to a given point during the first $n$ steps form a Bowen ball. For an endomorphism of a group all Bowen balls
with the same radius and the same $n$ are translates of each other. So they have the same measure for an invariant measure, and their number
in a covering of the group is determined by this measure.

:::{prf:proposition} Bowen balls of endomorphisms
:label: prop-bowen-balls-of-endomorphisms

Let $G$ be a topological group with the identity element $e$ whose topology is induced by a metric $\varrho$ with
$\varrho(gx,gy)=\varrho(x,y)$ for all $g,x,y\in G$. Let $T\colon G\to G$ be a homomorphism, let $r>0$ and $n\in\mathbb{N}$, and for $x\in G$
let

$$
D_n(x,r)=\{y\in G:\varrho(T^k(x),T^k(y))<r\text{ for }0\leq k<n\}.
$$

Then $D_n(x,r)=x\,D_n(e,r)$ for every $x\in G$. If $T$ is continuous and $\mu$ is a left invariant Borel measure on $G$, then the sets
$D_n(x,r)$ with $x\in G$ are open and have the same measure.
:::

:::{prf:proof}
For $y\in G$ and $k\in\mathbb{N}$

$$
\varrho(T^k(x),T^k(y))=\varrho(e,T^k(x)^{-1}T^k(y))=\varrho(e,T^k(x^{-1}y)) .
$$

So $y\in D_n(x,r)$ if and only if $x^{-1}y\in D_n(e,r)$. If $T$ is continuous, then $D_n(x,r)$ is an intersection of finitely many open
sets, and $\mu(D_n(x,r))=\mu(x\,D_n(e,r))=\mu(D_n(e,r))$.
:::

In the notation of {prf:ref}`def-dynamical-entourage` the set $D_n(x,r)$ is $U^T_n(x)$ for the entourage $U_r=\{(x,y):\varrho(x,y)<r\}$.

:::{prf:proposition} Nets, covers, and Bowen balls
:label: prop-nets-covers-and-bowen-balls

Let $G$, $\varrho$, and $D_n(x,r)$ be as in {prf:ref}`prop-bowen-balls-of-endomorphisms`, let $T\colon G\to G$ be a continuous homomorphism,
and let $\mu$ be a left invariant Borel measure on $G$ with $\mu(G)=1$. For $r>0$ let $U_r=\{(x,y)\in G\times G:\varrho(x,y)<r\}$. For all
$n\in\mathbb{N}$ and $r>0$

$$
\begin{gathered}
\mathrm{net}_n(T,G,U_r)\leq\frac1{\mu(D_n(e,r))},\\
\mathrm{cov}_n(T,G,U_{2r})\leq\frac1{\mu(D_n(e,r))}\leq\mathrm{cov}_n(T,G,U_r),
\end{gathered}
$$

where $\frac10=\infty$.
:::

:::{prf:proof}
Let $c=\mu(D_n(e,r))$. This is the measure of $D_n(x,r)$ for every $x\in G$. If $s$ is a finite $(U_r,n)$-dynamical net, then the sets
$D_n(x,r)$ with $x\in s$ are pairwise disjoint, and so $|s|\,c\leq1$. This is the first inequality. By the triangle inequality
$U_r\circ U_r\subseteq U_{2r}$. So

$$
\mathrm{cov}_n(T,G,U_{2r})\leq\mathrm{cov}_n(T,G,U_r\circ U_r)\leq\mathrm{net}_n(T,G,U_r)
$$

by {prf:ref}`prop-cover-numbers`(1) and {prf:ref}`prop-covers-nets`(2). If $s$ is a finite $(U_r,n)$-dynamical cover of $G$, then for every
$x\in G$ there is $y\in s$ with $x\in D_n(y,r)$. So $G$ is the union of the sets $D_n(y,r)$ with $y\in s$, and $1\leq|s|\,c$. This is the
last inequality.
:::

:::{prf:proposition} Entropy by Bowen balls
:label: prop-entropy-by-bowen-balls

Under the hypotheses of {prf:ref}`prop-nets-covers-and-bowen-balls`, and for the uniformity of the metric $\varrho$, the topological entropy
of $T$ is

$$
h(T,G)=\sup_{r>0}\ \limsup_{n\to\infty}\Bigl(-\frac1n\log\mu(D_n(e,r))\Bigr) .
$$

The upper limit does not increase if $r$ is replaced by a larger number.
:::

:::{prf:proof}
Let $b(r)$ be the upper limit. If $r\leq r'$, then $D_n(e,r)\subseteq D_n(e,r')$, and so $b(r)\geq b(r')$. By
{prf:ref}`prop-nets-covers-and-bowen-balls` we have $h_{\mathrm{net}}(T,G,U_r)\leq b(r)\leq h_{\mathrm{cov}}(T,G,U_r)$. The sets $U_r$ form
a fundamental system of entourages ({prf:ref}`prop-metric-balls`(5)). So $h(T,G)$ is the supremum of the numbers $h_{\mathrm{cov}}(T,G,U_r)$
by {prf:ref}`prop-entropy-basic`(4). It is also the supremum of the numbers $h_{\mathrm{net}}(T,G,U_r)$ by {prf:ref}`thm-entropy-nets`,
since $h_{\mathrm{net}}(T,G,U)\leq h_{\mathrm{net}}(T,G,U_r)$ for $U_r\subseteq U$ ({prf:ref}`prop-cover-numbers`(1)).
:::

For linear maps the volumes of the Bowen balls can be computed up to subexponential factors.

:::{prf:lemma} Volumes of Bowen balls of a matrix
:label: lem-volumes-of-bowen-balls-of-matrices

Let $M\in M_d(\mathbb{R})$, let $D$ be the product of the absolute values $|\mu|>1$ of the eigenvalues of $M$ outside the closed unit disc,
with multiplicities, and let $r>0$. For $n\in\mathbb{N}$ let

$$
B_n=\{x\in\mathbb{R}^d:\|M^kx\|<r\text{ for }0\leq k<n\}.
$$

For every $\varrho>1$ there are constants $c>0$ and $C>0$ with $c\,(\varrho D)^{-n}\leq\operatorname{vol}(B_n)\leq C\,D^{-n}$ for all
$n\geq1$. So $\frac1n\log\operatorname{vol}(B_n)\to-\log D$ for $n\to\infty$.
:::

:::{prf:proof}
Let $d\geq1$; for $d=0$ all volumes are $1$, and $D=1$. Let $\mathbb{R}^d=S\oplus U$ be the splitting of
{prf:ref}`lem-splitting-by-the-eigenvalues`, and let $f$ and $g$ be the restrictions of $M$ to $S$ and to $U$. Then $g$ is bijective, and
$|\det g|=D$ by {prf:ref}`cor-trace-determinant-eigenvalues`. A basis of $S$ and a basis of $U$ form a basis of $\mathbb{R}^d$. In the
coordinates of these bases Lebesgue measure on $\mathbb{R}^d$ is a multiple of the product of the Lebesgue measures on the coordinates of
$S$ and of $U$ ({prf:ref}`prop-haar-measures-on-vector-spaces`(1)). So there are Haar measures $\mu_S$ and $\mu_U$ on $S$ and $U$ with
$\operatorname{vol}(\{y+z:y\in V,z\in W\})=\mu_S(V)\,\mu_U(W)$ for all Borel sets $V\subseteq S$ and $W\subseteq U$, where the measure of a
space of dimension $0$ is a multiple of the unit mass at its point. The projections onto $S$ and $U$ are continuous. So there is
$\kappa\geq1$ with $\|y\|\leq\kappa\|y+z\|$ and $\|z\|\leq\kappa\|y+z\|$ for all $y\in S$ and $z\in U$.

If $n\geq1$ and $x=y+z\in B_n$ with $y\in S$ and $z\in U$, then $\|y\|<\kappa r$ and $\|g^{n-1}(z)\|<\kappa r$, because $g^{n-1}(z)$ is the
component of $M^{n-1}x$ in $U$. So $\operatorname{vol}(B_n)\leq\mu_S(V)\,\mu_U(g^{-(n-1)}(W))=\mu_S(V)\,\mu_U(W)\,D^{-(n-1)}$ with the balls
$V=\{y\in S:\|y\|<\kappa r\}$ and $W=\{z\in U:\|z\|<\kappa r\}$ ({prf:ref}`prop-haar-measures-on-vector-spaces`(2)). This is the upper
bound.

Let $\varrho>1$ and $\varrho_0=\varrho^{1/d}>1$. All eigenvalues of $f$ have an absolute value less than $\varrho_0$, and those of $g^{-1}$
have an absolute value less than $1$. By {prf:ref}`lem-growth-of-powers` there is $C_0\geq1$ with $\|f^k(y)\|\leq C_0\varrho_0^k\|y\|$ and
$\|g^{-k}(z)\|\leq C_0\|z\|$ for all $k\in\mathbb{N}$, $y\in S$, and $z\in U$. Let $\eta=\frac r{2C_0}$, and let $V$ and $W$ now be the open
balls of radius $\eta$ in $S$ and $U$ with the centre $0$. Let $n\geq1$, $y\in\varrho_0^{-n}V$, and $z\in g^{-n}(W)$. For $0\leq k<n$ we
have $\|f^k(y)\|<C_0\varrho_0^{k-n}\eta\leq\frac r2$ and $\|g^k(z)\|=\|g^{-(n-k)}(g^n(z))\|<C_0\eta=\frac r2$. So $\|M^k(y+z)\|<r$, and
$y+z\in B_n$. Hence

$$
\begin{aligned}
\operatorname{vol}(B_n)&\geq\mu_S(\varrho_0^{-n}V)\,\mu_U(g^{-n}(W))=\varrho_0^{-n\dim S}\,D^{-n}\,\mu_S(V)\,\mu_U(W)\\
&\geq(\varrho D)^{-n}\,\mu_S(V)\,\mu_U(W) .
\end{aligned}
$$

The last claim follows, because $\varrho>1$ is arbitrary.
:::

:::{prf:proposition} Bowen balls of the torus
:label: prop-bowen-balls-of-the-torus

Let $A\in M_d(\mathbb{Z})$, let $0<r\leq\frac12$ and $n\geq1$, and let

$$
\begin{aligned}
B_n&=\{x\in\mathbb{R}^d:\|A^kx\|<r\text{ for }0\leq k<n\},\\
D_n&=\{u\in\mathbb{T}^d:\|T_A^k(u)\|<r\text{ for }0\leq k<n\}.
\end{aligned}
$$

Then $\operatorname{vol}(B_n)\leq\lambda(D_n)$. If moreover $\|A\|\,r\leq\frac12$, then $\operatorname{vol}(B_n)=\lambda(D_n)$.
:::

:::{prf:proof}
Let $Q=\prod_j(-\frac12,\frac12]$. By {prf:ref}`prop-properties-of-the-torus`(3) we have
$\lambda(D_n)=\operatorname{vol}(Q\cap\pi^{-1}(D_n))$. Let $x\in B_n$. Then $\|x\|<r\leq\frac12$, and so $x\in Q$. Moreover
$\|T_A^k(\pi(x))\|=\|\pi(A^kx)\|\leq\|A^kx\|<r$ for $0\leq k<n$, and so $\pi(x)\in D_n$. Hence $B_n\subseteq Q\cap\pi^{-1}(D_n)$, and the
inequality follows.

Let $\|A\|\,r\leq\frac12$, and let $x\in Q$ with $u=\pi(x)\in D_n$. Then $\|x\|\leq\frac12$, and so $\|x\|=\|u\|$
({prf:ref}`prop-properties-of-the-torus`(2)). By {prf:ref}`lem-small-orbits-in-the-torus` $\|A^kx\|=\|T_A^k(u)\|<r$ for $0\leq k<n$. So
$x\in B_n$, and $B_n=Q\cap\pi^{-1}(D_n)$.
:::

(sec-pt-entropy)=
## Entropy

:::{prf:theorem} Spectral bound for the entropy
:label: thm-spectral-bound-for-the-entropy

Let $A\in M_d(\mathbb{Z})$, and let $\mu_1,\dots,\mu_d$ be the eigenvalues of $A$ with multiplicities. The topological entropy of $T_A$
satisfies

$$
h(T_A,\mathbb{T}^d)\leq\sum_{|\mu_i|>1}\log|\mu_i| .
$$
:::

:::{prf:proof}
The metric $\|u-v\|$ of $\mathbb{T}^d$ is invariant under translations and induces the topology
({prf:ref}`prop-properties-of-the-torus`(2)), and $\lambda$ is an invariant Borel measure with $\lambda(\mathbb{T}^d)=1$. So
{prf:ref}`prop-entropy-by-bowen-balls` applies to $T_A$, and it is enough to consider radii $r\leq\frac12$. For such $r$ and $n\geq1$ let
$B_n$ and $D_n$ be as in {prf:ref}`prop-bowen-balls-of-the-torus`. Then

$$
-\frac1n\log\lambda(D_n)\leq-\frac1n\log\operatorname{vol}(B_n) ,
$$

and by {prf:ref}`lem-volumes-of-bowen-balls-of-matrices` the right-hand side converges to $\sum_{|\mu_i|>1}\log|\mu_i|$ for $n\to\infty$.
:::

:::{prf:theorem} Entropy of toral endomorphisms
:label: thm-entropy-of-toral-endomorphisms

Let $A\in M_d(\mathbb{Z})$, and let $\mu_1,\dots,\mu_d$ be the eigenvalues of $A$ with multiplicities. The topological entropy of $T_A$ is

$$
h(T_A,\mathbb{T}^d)=\sum_{|\mu_i|>1}\log|\mu_i| .
$$
:::

:::{prf:proof}
The inequality $\leq$ is {prf:ref}`thm-spectral-bound-for-the-entropy`. Choose $r>0$ with $r\leq\frac12$ and $\|A\|\,r\leq\frac12$, and let
$B_n$ and $D_n$ be as in {prf:ref}`prop-bowen-balls-of-the-torus`. Then $\lambda(D_n)=\operatorname{vol}(B_n)$ for every $n\geq1$. So
$-\frac1n\log\lambda(D_n)$ converges to $\sum_{|\mu_i|>1}\log|\mu_i|$ by {prf:ref}`lem-volumes-of-bowen-balls-of-matrices`, and by
{prf:ref}`prop-entropy-by-bowen-balls`, applied to $T_A$, $\lambda$, and the metric $\|u-v\|$, this limit is at most $h(T_A,\mathbb{T}^d)$.
:::

No condition on the determinant is needed. If all eigenvalues have an absolute value of at most $1$, the entropy is $0$, although the powers
of $A$ need not be bounded, as for the map $(u,v)\mapsto(u+v,v)$.

:::{prf:corollary} Entropy and periodic points
:label: cor-entropy-and-periodic-points-of-toral-endomorphisms

Let $A\in M_d(\mathbb{Z})$.

1. If $d\geq1$ and $T_A$ is ergodic for the Haar measure, then $h(T_A,\mathbb{T}^d)>0$.
1. If no eigenvalue of $A$ has the absolute value $1$, and if $p_n$ is the number of the points $u\in\mathbb{T}^d$ with $T_A^n(u)=u$, then
   $\frac1n\log p_n\to h(T_A,\mathbb{T}^d)$ for $n\to\infty$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-eigenvalue-outside-the-unit-disc` the matrix $A$ has an eigenvalue outside the closed unit disc, and
{prf:ref}`thm-entropy-of-toral-endomorphisms` applies. (2) By {prf:ref}`thm-number-of-periodic-points-of-toral-endomorphisms` we have
$p_n=|\det(1-A^n)|$, and the claim follows from {prf:ref}`prop-growth-of-the-number-of-periodic-points` and
{prf:ref}`thm-entropy-of-toral-endomorphisms`.
:::

(sec-pt-examples)=
## Examples

:::{prf:example} Periodic points of the cat map
:label: ex-periodic-points-of-the-cat-map

Let $T_P$ be the cat map $(u,v)\mapsto(2u+v,u+v)$ of $\mathbb{T}^2$.

1. For $n\geq1$ we have $\det(1-P^n)=2-\operatorname{tr}(P^n)<0$, and $T_P$ has exactly $\operatorname{tr}(P^n)-2$ periodic points of period
   $n$. For $n=1,2,3,4$ these are $1$, $5$, $16$, and $45$ points.
1. The point $0$ is the only fixed point of $T_P$. The four other points $u$ with $T_P^2(u)=u$ are the points $\pi(\frac j5,\frac{2j}5)$
   with $j=1,2,3,4$. They have the minimal period $2$.
1. The zeta function of $T_P$ is $\frac{(1-z)^2}{1-3z+z^2}$, and the signed zeta function of $P$ is $1-\sum_{n\geq1}nz^n$.
1. The periodic points of $T_P$ are the points with rational coordinates. The map $T_P$ is expansive, and its topological entropy is
   $\log\frac{3+\sqrt5}2$.
:::

:::{prf:proof}
By {prf:ref}`ex-cat-map` the matrix $P$ has the determinant $1$, the trace $3$, and the eigenvalues $\mu=\frac{3+\sqrt5}2$ and $\mu^{-1}$.

(1) For a matrix $B$ with $2$ rows and $\det B=1$ we have $\det(1-B)=2-\operatorname{tr}B$ ({prf:ref}`prop-characteristic-polynomial`(1)).
For $B=P^n$ the trace is $\mu^n+\mu^{-n}>2$. The numbers $t_n=\mu^n+\mu^{-n}$ satisfy $t_{n+1}=3t_n-t_{n-1}$, and so they are
$2,3,7,18,47,\dots$ for $n=0,1,2,3,4,\dots$. The number of the periodic points is that of
{prf:ref}`thm-number-of-periodic-points-of-toral-endomorphisms`.

(2) The matrix $1-P^2$ has the rows $(-4,-3)$ and $(-3,-1)$, and it maps the vector $(\frac15,\frac25)$ to $(-2,-1)$. So the five multiples
of $\pi(\frac15,\frac25)$ are the five points in the kernel of $T_{1-P^2}$. Only $0$ is a fixed point, since there is only one. The minimal
period of the others is $2$ by {prf:ref}`thm-minimal-period`(2).

(3) This is {prf:ref}`cor-zeta-function-in-dimension-two` with $\sigma=1$, and {prf:ref}`prop-signed-zeta-function-in-dimension-two`(2) with
$\det(1-P)=-1$.

(4) By (1) we have $\det(1-P^n)\neq0$ for every $n\geq1$, and {prf:ref}`thm-periodic-points-of-toral-automorphisms` applies. The other
claims are {prf:ref}`thm-hyperbolic-toral-automorphisms-are-expansive` and {prf:ref}`thm-entropy-of-toral-endomorphisms`.
:::

:::{prf:example} Periodic points of toral endomorphisms
:label: ex-periodic-points-of-toral-endomorphisms

1. Let $d\geq1$, and let $m$ be an integer with $|m|\geq2$. The map $u\mapsto mu$ of $\mathbb{T}^d$ has $|m^n-1|^d$ periodic points of
   period $n\geq1$. It is positively expansive, and its topological entropy is $d\log|m|$.
1. The fixed points of the toral automorphism $(u,v)\mapsto(u+v,v)$ of $\mathbb{T}^2$ are the infinitely many points $(u,0)$. Its
   topological entropy is $0$, and it is not expansive.
1. The point $(0,\frac12+\mathbb{Z})$ is a fixed point of the map $(u,v)\mapsto(2u,3v)$, although its order $2$ divides the determinant $6$
   of the matrix. The point $(\frac12+\mathbb{Z},0)$ has the same order, but it is not a periodic point.
1. The ergodic toral automorphism of $\mathbb{T}^4$ in {prf:ref}`ex-ergodic-automorphism-with-unit-eigenvalues` has only finitely many
   periodic points of each period $n\geq1$, but it is not expansive. Its topological entropy is $\log\mu$, where $\mu>1$ is the larger
   solution of $\mu+\mu^{-1}=\frac{1+\sqrt{13}}2$.
:::

:::{prf:proof}
(1) The matrix is $A=m1$, and $\det(1-A^n)=(1-m^n)^d$. The only eigenvalue is $m$, with the multiplicity $d$. So the claims follow from
{prf:ref}`thm-number-of-periodic-points-of-toral-endomorphisms`, {prf:ref}`thm-expanding-toral-endomorphisms`, and
{prf:ref}`thm-entropy-of-toral-endomorphisms`.

(2) The equation $(u+v,v)=(u,v)$ means that $v=0$. The only eigenvalue of the matrix is $1$. So the entropy is $0$ by
{prf:ref}`thm-entropy-of-toral-endomorphisms`, and the map is not expansive by {prf:ref}`prop-eigenvalues-of-expansive-toral-maps`(2).

(3) We have $3\cdot\frac12=\frac12+1$ and $2\cdot\frac12=1$. So the second point is mapped to the fixed point $0$.

(4) The first claim follows from {prf:ref}`cor-ergodicity-and-determinants` and
{prf:ref}`thm-number-of-periodic-points-of-toral-endomorphisms`, and the second one from
{prf:ref}`prop-eigenvalues-of-expansive-toral-maps`(2). By the proof of {prf:ref}`ex-ergodic-automorphism-with-unit-eigenvalues` the matrix
has the eigenvalues $\mu$ and $\mu^{-1}$, which are the solutions of the equation, and two eigenvalues of absolute value $1$. So the entropy
is $\log\mu$ by {prf:ref}`thm-entropy-of-toral-endomorphisms`.
:::

% history

In a survey of 1967 Smale takes the diffeomorphisms of the torus $\mathbb{T}^n$ given by hyperbolic matrices in $GL(n,\mathbb{Z})$ as the
simplest examples of Anosov diffeomorphisms. The survey says that their periodic points are dense, and counts them with the trace formula of
Lefschetz (pp. 757–758 of {cite}`Smale1967`). According to Smale, Thom had communicated the two-dimensional example (p. 763 of
{cite}`Smale1967`). For the zeta function in which every fixed point of an iterate is counted with its index, Smale gives the product of
{prf:ref}`prop-signed-zeta-function`, written with the eigenvalues, and obtains the zeta function itself from it by a change of the sign of
the variable or by taking the inverse, where this is necessary (Propositions 4.14 and 4.15, pp. 768–769 of {cite}`Smale1967`). Baake,
Roberts, and Weiss have the zeta function of {prf:ref}`cor-zeta-function-in-dimension-two` for hyperbolic matrices in $GL(2,\mathbb{Z})$
(Proposition 1 of {cite}`BaakeRobertsWeiss2008`). Baake, Lau, and Paskunas proved {prf:ref}`thm-zeta-function-of-toral-endomorphisms`. They
count isolated fixed points and show that with this convention the formula holds for every integer matrix, also if there are roots of unity
among the eigenvalues (Theorem 1 of {cite}`BaakeLauPaskunas2010`).

That the periodic points of an ergodic toral automorphism are the points with rational coordinates is a theorem in the book of Walters,
which remarks that the points with rational coordinates are periodic points of every toral automorphism (Theorem 5.11 and its proof, pp.
129–130 of {cite}`Walters1982`). The proofs of {prf:ref}`prop-order-of-periodic-points` and {prf:ref}`prop-orbits-of-points-of-finite-order`
on this page also give statements on endomorphisms.

Eisenberg proved in 1966 that an automorphism of a real or complex vector space of finite dimension is expansive if and only if no
eigenvalue has the absolute value $1$ (Theorem 1, p. 307 of {cite}`Eisenberg1966Automorphisms`), and in a second paper that for $n>1$ the
expansive automorphisms of the $n$-dimensional torus are those given by the matrices with this property (Theorem 4, p. 319 of
{cite}`Eisenberg1966`). There Eisenberg mentions an earlier result of Reddy on matrices with $n$ distinct real eigenvalues (p. 318 of
{cite}`Eisenberg1966`). The book of Walters has the criterion for tori of every dimension, with the sketch of a proof (Section 5.6, Example
(2), pp. 143–144 of {cite}`Walters1982`).

Arnold and Avez attribute the formula for the entropy to Sinai in the case of the ergodic automorphisms of the two-dimensional torus with
the determinant $1$. They state it for an ergodic automorphism of a torus of any dimension whose matrix has distinct eigenvalues, with a
reference to Genis and to a correction by Abramov (Example 12.29, p. 43 of {cite}`ArnoldAvez1968`). In these statements the entropy is that
of the Haar measure. Bowen introduced in 1971 the topological entropy of a uniformly continuous map of a metric space. The paper proves that
it is the rate at which the measure of the sets of points with nearby orbits decreases, if there is a measure for which these sets have
comparable measures for all centres (Proposition 7, p. 405 of {cite}`Bowen1971`). For an endomorphism of a Lie group it deduces that the
entropy is the sum of the logarithms of the absolute values of the eigenvalues of the derivative at the identity outside the unit disc
(Corollary 16, p. 409 of {cite}`Bowen1971`). It calls the formula for tori well known (p. 402 of {cite}`Bowen1971`). Walters has it for
affine maps of the torus with a surjective linear part (Theorem 8.15, p. 203 of {cite}`Walters1982`). The proof of
{prf:ref}`thm-entropy-of-toral-endomorphisms` follows this method.

Walters also shows that the entropy of an expansive toral automorphism is the exponential growth rate of the number of its periodic points,
and adds that this holds for every ergodic toral automorphism, with a more delicate proof (Theorem 8.18, p. 205 of {cite}`Walters1982`).
Lind explains the difficulty for an ergodic toral automorphism that has eigenvalues of absolute value $1$. The existence of the limit is
equivalent to a theorem of Gelfond, by which for such an eigenvalue $\mu$ and $\varepsilon>0$ the inequality $|\mu^k-1|<e^{-\varepsilon k}$
has only finitely many solutions $k$ (p. 55 of {cite}`Lind1982`).

% formalisation-note

The formalisation links on this page point to Tau Ceti (by the Tau Ceti contributors). The periodic points, their number, and their orders
are in `TauCeti/Dynamics/PeriodicPts/ToralEndomorphism.lean`. The file `TauCeti/Dynamics/TorusAutomorphism.lean` treats invertible integer
matrices on a power of a circle of any length, with the signed count of the periodic points and the signed zeta function in dimension $2$.
The files `Basic.lean` and `Zeta.lean` of the directory `TauCeti/Dynamics/TorusAutomorphism/Torsion` have the classes of the periodic
points. The zeta function with classes is given there for invertible integer matrices, as a product over the periodic orbits in a Novikov
ring. The expansive toral maps are in `TauCeti/Dynamics/Expansive/Toral.lean`, and the lemmas on real matrices in
`TauCeti/LinearAlgebra/Charpoly/SpectralSplit.lean` and in the files `SpectralPower.lean` and `BoundedOrbit.lean` of the directory
`TauCeti/Analysis/Normed/Operator`. In the directory `TauCeti/Dynamics/TopologicalEntropy` the file `AdditiveBowen.lean` treats the Bowen
balls of an endomorphism of a commutative group, `LinearBowenVolume.lean` has the lower bound for the volumes of the Bowen balls of a
matrix, and `ToralEndomorphism.lean` and `ToralEndomorphism/Spectral.lean` have the comparison of the volumes and the upper bound for the
entropy. The cat map is in `TauCeti/Dynamics/CatMap.lean`, and some of its periodic points are in
`TauCeti/Examples/Dynamics/PeriodicPts/ToralEndomorphism.lean`. The signed zeta function of a matrix with two rows is in
`TauCeti/LinearAlgebra/Matrix/Charpoly/Zeta.lean`. These files do not contain the zeta function of a toral endomorphism without signs, the
lower bound for the entropy, the necessity of the conditions on the eigenvalues in {prf:ref}`prop-eigenvalues-of-expansive-toral-maps`, and
the statements on the density of the periodic points and on the growth of their number.
