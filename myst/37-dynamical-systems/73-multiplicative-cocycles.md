(sec-multiplicative-cocycles)=
# Multiplicative cocycles

A multiplicative cocycle over a map assigns to a point and a number $n$ the product of the values that a given function, for example a
function with matrices as values, takes at the first $n$ points of the orbit of the point. If the function is constant, then these products
are the powers of one matrix, and if its values are positive numbers, then the logarithms of the products are Birkhoff sums. For example,
let $T(x)=\frac1x-\lfloor\frac1x\rfloor$ be the Gauss map, and let $A(x)$ be the matrix with the rows $(\lfloor\frac1x\rfloor,1)$ and
$(1,0)$. If $x$ is irrational, then the entries of the product $A(T^{n-1}(x))\cdots A(T(x))A(x)$ are the numerators and denominators of two
successive convergents of the continued fraction of $x$. The norm of a product of matrices is at most, but in general not equal to, the
product of the norms. So the growth of the products leads to subadditive sequences in the place of Birkhoff sums.

This page contains, as its main results, the existence of the mean growth rate of a linear cocycle of finite dimension with a measurable
generator over a map that preserves a probability measure, if the positive part of the logarithm of the norm of the generator is integrable
({prf:ref}`thm-mean-growth-rate-of-a-linear-cocycle`); the Furstenberg–Kesten theorem, which says that under the same conditions, and if the
map is ergodic, the products grow at this rate at almost every point ({prf:ref}`thm-furstenberg-kesten`), with the upper bound on which its
proof rests ({prf:ref}`thm-upper-bound-for-the-growth-of-a-cocycle`); and the same results for the volumes of every dimension
({prf:ref}`cor-growth-rates-of-volumes`).

It also contains the definition of cocycles ({prf:ref}`def-multiplicative-cocycle`); the cocycle identity ({prf:ref}`prop-cocycle-identity`)
and further rules ({prf:ref}`prop-rules-for-multiplicative-cocycles`); generators that are given almost everywhere
({prf:ref}`prop-generators-outside-null-sets`), generators whose values are invertible almost everywhere
({prf:ref}`cor-almost-everywhere-invertible-cocycles`), and the measurability of the cocycle
({prf:ref}`prop-strong-measurability-of-cocycles`); the norms of the exterior powers of a linear map
({prf:ref}`prop-norms-of-exterior-powers`); the subadditive inequality for the growth of volumes under a linear cocycle
({prf:ref}`prop-subadditivity-of-volume-growth`), the measurability of this growth ({prf:ref}`cor-measurability-of-volume-growth`), and the
case of generators whose values are invertible almost everywhere ({prf:ref}`cor-volume-growth-of-cocycles-with-invertible-values`); and the
cocycle of continued fractions ({prf:ref}`ex-continued-fraction-cocycle`).

**Conventions.** On this page $T\colon X\to X$ is a map, $\mathbb{N}=\{0,1,2,\dots\}$, and $M$ is a monoid, written multiplicatively, with
the unit $1$. If a measure $\mu$ is given, then it is a measure on a $\sigma$-algebra $\mathcal{A}$ on $X$, and $T$ is measurable. The words
nonsingular, invariant, and ergodic have the meaning of {prf:ref}`def-measure-preserving-map` and {prf:ref}`def-ergodic-map`. We put
$\log0=-\infty$ and $\log^+t=\max(\log t,0)$ for $t\in[0,\infty)$.

(sec-cocycles-with-values-in-a-monoid)=
## Cocycles with values in a monoid

:::{prf:definition} Multiplicative cocycle
:label: def-multiplicative-cocycle

Let $A\colon X\to M$ be a function. For $n\in\mathbb{N}$ and $x\in X$ let

$$
A^{(n)}(x)=A(T^{n-1}(x))\cdots A(T(x))\,A(x),\qquad A^{(0)}(x)=1 .
$$

So $A^{(1)}=A$ and $A^{(n+1)}(x)=A(T^n(x))\,A^{(n)}(x)$. The family of the functions $A^{(n)}\colon X\to M$ with $n\in\mathbb{N}$ is the
*cocycle* over $T$ with the *generator* $A$. If $M$ is the monoid of the linear maps of a vector space into itself, then the cocycle is
called *linear*. If the map has to be named, we write $A_T^{(n)}$.
:::

The factor that belongs to the last time stands on the left, as in the composition of maps. The next proposition explains the name: the
products satisfy an identity in which the starting point moves along the orbit. The word cocycle is also used for functions of several
variables on a groupoid ([](#sec-topological-groupoids)), in particular for functions on a product $\Gamma\times X$ that belong to an action
of a group $\Gamma$, and for functions on the pairs of equivalent points of an equivalence relation. Here the map $T$ need not be bijective,
and the values need not be invertible.

:::{prf:proposition} Cocycle identity
:label: prop-cocycle-identity

Let $A\colon X\to M$. For all $m,n\in\mathbb{N}$ and $x\in X$

$$
A^{(m+n)}(x)=A^{(n)}(T^m(x))\,A^{(m)}(x).
$$
:::

:::{prf:proof}
The left-hand side is the product of the factors $A(T^i(x))$ with $i=m+n-1,\dots,0$, in this order. The factors with $i\geq m$ are
$A(T^j(T^m(x)))$ with $j=n-1,\dots,0$, and their product is $A^{(n)}(T^m(x))$. The product of the other ones is $A^{(m)}(x)$.
:::

:::{prf:proposition} Rules for cocycles
:label: prop-rules-for-multiplicative-cocycles

Let $A\colon X\to M$, and let $n\in\mathbb{N}$.

1. If $A$ has the constant value $a$, then $A^{(n)}(x)=a^n$ for every $x\in X$. If $M$ is commutative and is written additively, then
   $A^{(n)}$ is the $n$th Birkhoff sum of $A$.
1. Let $C_0,C_1,C_2,\dots$ be functions $X\to M$ with $C_0=1$ and $C_{m+k}(x)=C_k(T^m(x))\,C_m(x)$ for all $m,k\in\mathbb{N}$ and $x\in X$.
   Then they form the cocycle over $T$ with the generator $C_1$.
1. If $\varphi\colon M\to N$ is a homomorphism of monoids, then $\varphi\circ A^{(n)}=(\varphi\circ A)^{(n)}$.
1. For every $N\in\mathbb{N}$ the function $A^{(N)}$ generates a cocycle over $T^N$, and $(A^{(N)})_{T^N}^{(n)}=A^{(nN)}$.
1. Let $C\colon X\to M$ be a function with invertible values, and let $B(x)=C(T(x))^{-1}A(x)C(x)$. Then
   $B^{(n)}(x)=C(T^n(x))^{-1}A^{(n)}(x)C(x)$ for every $x\in X$.
1. Let $M$ act on a set $V$, and let $F(x,v)=(T(x),A(x)v)$ for $(x,v)\in X\times V$. Then $F^n(x,v)=(T^n(x),A^{(n)}(x)v)$.
:::

:::{prf:proof}
(1) and (3) follow from the definition. (2) The equation for $k=1$ is $C_{m+1}(x)=C_1(T^m(x))\,C_m(x)$, and so $C_m=C_1^{(m)}$ by induction
on $m$. (4) By {prf:ref}`prop-cocycle-identity` we have $A^{((n+1)N)}(x)=A^{(N)}(T^{nN}(x))\,A^{(nN)}(x)$, and the claim follows by
induction on $n$. (5) In the product $B(T^{n-1}(x))\cdots B(x)$ the factors $C(T^i(x))$ and $C(T^i(x))^{-1}$ with $1\leq i\leq n-1$ cancel.
(6) This follows by induction on $n$ from $A^{(n+1)}(x)=A(T^n(x))\,A^{(n)}(x)$.
:::

Two generators $A$ and $B$ as in (5) are called cohomologous. For $M=\mathbb{R}$ with the addition this says that $B-A$ is the coboundary
$C-C\circ T$ (compare {prf:ref}`def-coboundary-of-a-map`). The map $F$ in (6) is called a skew product over $T$ (compare
{prf:ref}`prop-skew-products`).

(sec-cocycles-almost-everywhere)=
## Generators that are defined almost everywhere

If $T$ is nonsingular, then a generator has to be given only almost everywhere.

:::{prf:proposition} Generators and null sets
:label: prop-generators-outside-null-sets

Let $T$ be nonsingular for the measure $\mu$, and let $A,B\colon X\to M$ be functions.

1. If $A=B$ almost everywhere, then almost every $x\in X$ satisfies $A^{(n)}(x)=B^{(n)}(x)$ for every $n\in\mathbb{N}$.
1. Let $S$ be a submonoid of $M$ with $A(x)\in S$ for almost every $x\in X$. Then almost every $x\in X$ satisfies $A^{(n)}(x)\in S$ for
   every $n\in\mathbb{N}$.
:::

:::{prf:proof}
By {prf:ref}`lem-conull-sets-mapped-into-themselves` there is a conull set $X_0$ with $T(X_0)\subseteq X_0$ such that $A(x)=B(x)$, or
$A(x)\in S$, for every $x\in X_0$. For $x\in X_0$ all factors of $A^{(n)}(x)$ are values of $A$ at points of $X_0$.
:::

:::{prf:corollary} Cocycles with invertible values
:label: cor-almost-everywhere-invertible-cocycles

Let $T$ be nonsingular for the measure $\mu$, let $A\colon X\to M$, and let $A(x)$ be invertible for almost every $x\in X$. Then for every
$n\in\mathbb{N}$ the element $A^{(n)}(x)$ is invertible for almost every $x\in X$.
:::

:::{prf:proof}
The invertible elements form a submonoid of $M$, and {prf:ref}`prop-generators-outside-null-sets`(2) applies. It shows that almost every $x$
has the property for all $n$ at once.
:::

Both statements can fail for maps that are not nonsingular. Let $\mu$ be the point mass at $0$ in $X=\{0,1\}$, let $T(0)=T(1)=1$, and let
$A(0)$ be invertible and $A(1)$ not invertible. Then $A$ has invertible values almost everywhere, but $A^{(2)}(0)=A(1)A(0)$ is not
invertible.

:::{prf:proposition} Measurability of cocycles
:label: prop-strong-measurability-of-cocycles

Let $M$ have a metric for which the multiplication $M\times M\to M$ is continuous. Let $T$ be nonsingular for the measure $\mu$, and let
$A\colon X\to M$ be almost everywhere strongly measurable. Then $A^{(n)}$ is almost everywhere strongly measurable for every
$n\in\mathbb{N}$.
:::

:::{prf:proof}
We use induction on $n$. The constant function $A^{(0)}=1$ is strongly measurable. Let $A^{(n)}$ be almost everywhere strongly measurable.
The map $T^n$ is nonsingular ({prf:ref}`prop-nonsingular-maps`(1)), and so $A\circ T^n$ is almost everywhere strongly measurable by
{prf:ref}`prop-rules-for-strongly-measurable-maps`(2) and (6). By parts (3) and (6) of this proposition the same holds for
$(A\circ T^n,A^{(n)})\colon X\to M\times M$, and by (2) and (6) for its composite with the multiplication, which is $A^{(n+1)}$.
:::

(sec-linear-cocycles-volume-growth)=
## Linear cocycles and the growth of volumes

The norm of a linear map is the greatest factor by which it stretches a vector. The norms of its exterior powers play the same part for
areas and volumes, and the norm of the highest one is the absolute value of the determinant.

In the rest of the page, $E$ is a real inner product space of finite dimension $d$, and $\operatorname{End}(E)$ is the algebra of the linear
maps $E\to E$ with the operator norm ({prf:ref}`def-operator-norm`). For $0\leq k\leq d$ the exterior power $\Lambda^k(E)$ carries the inner
product with

$$
\langle x_1\wedge\dots\wedge x_k,\;y_1\wedge\dots\wedge y_k\rangle=\det\big(\langle x_i,y_j\rangle\big)_{1\leq i,j\leq k}
$$

({prf:ref}`prop-bilinear-form-on-exterior-powers`(1), (2), and (5)). If $e_1,\dots,e_d$ is an orthonormal basis of $E$, then the elements
$e_H=e_{i_1}\wedge\dots\wedge e_{i_k}$ for the sets $H=\{i_1<\dots<i_k\}\subseteq\{1,\dots,d\}$ form an orthonormal basis of $\Lambda^k(E)$,
by part (3) of the same proposition and {prf:ref}`thm-exterior-power-basis`. The norm of $x_1\wedge\dots\wedge x_k$ is the volume of the
parallelepiped that is spanned by $x_1,\dots,x_k$ (compare {prf:ref}`prop-volume-in-euclidean-vector-spaces`(3)). For
$B\in\operatorname{End}(E)$ let $\Lambda^k(B)\in\operatorname{End}(\Lambda^k(E))$ be the map with
$\Lambda^k(B)(x_1\wedge\dots\wedge x_k)=B(x_1)\wedge\dots\wedge B(x_k)$ ({prf:ref}`thm-exterior-algebra-universal-property`(2)). For $k=0$
it is the identity of $\Lambda^0(E)=\mathbb{R}$.

:::{prf:proposition} Norms of exterior powers
:label: prop-norms-of-exterior-powers

Let $E$ be a real inner product space of finite dimension $d$, let $\operatorname{End}(E)$ be the algebra of the linear maps $E\to E$ with
the operator norm, and let $0\leq k\leq d$. Let $\Lambda^k(E)$ carry the inner product that is induced by the one of $E$
({prf:ref}`prop-bilinear-form-on-exterior-powers`), and for $B\in\operatorname{End}(E)$ let $\Lambda^k(B)$ be the linear map of
$\Lambda^k(E)$ that is induced by $B$ ({prf:ref}`thm-exterior-algebra-universal-property`(2)). Let $B,C\in\operatorname{End}(E)$, and let
$s_1\geq\dots\geq s_d\geq0$ be the singular values of $B$.

1. We have $\|\Lambda^k(B)\|=s_1s_2\cdots s_k$. In particular $\|\Lambda^k(B)\|\leq\|B\|^k$, with equality for $k\leq1$, and
   $\|\Lambda^d(B)\|=|\det B|$.
1. We have $\|\Lambda^k(BC)\|\leq\|\Lambda^k(B)\|\,\|\Lambda^k(C)\|$.
1. We have $\Lambda^k(B)\neq0$ if and only if $k$ is at most the rank of $B$.
1. The function $\operatorname{End}(E)\to[0,\infty)$, $B\mapsto\|\Lambda^k(B)\|$, is continuous.
:::

:::{prf:proof}
(1) Let $e_1,\dots,e_d$ be an orthonormal basis of $E$ with $B^*Be_i=s_i^2e_i$ ({prf:ref}`thm-finite-dimensional-spectral-theorem`). Then
$\langle Be_i,Be_j\rangle=\langle B^*Be_i,e_j\rangle$ is $s_i^2$ for $i=j$ and $0$ for $i\neq j$. So the vectors $f_i=s_i^{-1}Be_i$ with
$s_i>0$ are orthonormal, and we can extend them to an orthonormal basis $f_1,\dots,f_d$ of $E$ with $Be_i=s_if_i$ for all $i$. Hence
$\Lambda^k(B)e_H=\big(\prod_{i\in H}s_i\big)f_H$ for every set $H$ with $k$ elements. The $e_H$ and the $f_H$ form orthonormal bases of
$\Lambda^k(E)$. So the norm of $\Lambda^k(B)$ is the greatest of the numbers $\prod_{i\in H}s_i$, and this is $s_1\cdots s_k$. For $k=1$ we
obtain $\|B\|=s_1$ if $d\geq1$, and therefore $\|\Lambda^k(B)\|\leq s_1^k=\|B\|^k$ for $k\geq1$. For $k=0$ both sides are $1$. If $d\geq1$,
then $\Lambda^d(B)$ is the multiplication by $\det B$ ({prf:ref}`thm-determinant-top-exterior-power`(2)), and for $d=0$ the determinant is
$1$.

(2) We have $\Lambda^k(BC)=\Lambda^k(B)\Lambda^k(C)$ by {prf:ref}`thm-exterior-algebra-universal-property`(2). (3) By (1) the condition is
$s_k>0$, or $k=0$, and {prf:ref}`prop-singular-values`(2) applies. (4) In the bases above the entries of the matrix of $\Lambda^k(B)$ are
the $k$-minors of the matrix of $B$ if $k\geq1$ ({prf:ref}`prop-minors-exterior-power`(1)). They are polynomials in the entries of $B$. All
norms on a finite-dimensional space are equivalent ({prf:ref}`thm-finite-dimensional-norms`), and so the map $B\mapsto\Lambda^k(B)$ from
$\operatorname{End}(E)$ to $\operatorname{End}(\Lambda^k(E))$ is continuous, for $k=0$ as a constant map. The norm is continuous as well.
:::

By (1), $\|\Lambda^k(B)\|$ is the greatest factor by which $B$ multiplies the volume of a parallelepiped of dimension $k$, and it is
attained for the one that is spanned by $e_1,\dots,e_k$.

:::{prf:proposition} Subadditivity of the growth of volumes
:label: prop-subadditivity-of-volume-growth

Let $E$ be a real inner product space of finite dimension $d$, let $A\colon X\to\operatorname{End}(E)$, and let $0\leq k\leq d$. For all
$m,n\in\mathbb{N}$ and $x\in X$ we have, in $[-\infty,\infty)$,

$$
\log\big\|\Lambda^k(A^{(m+n)}(x))\big\|\leq\log\big\|\Lambda^k(A^{(m)}(x))\big\|+\log\big\|\Lambda^k(A^{(n)}(T^m(x)))\big\| .
$$

For $k=d$ equality holds.
:::

:::{prf:proof}
By {prf:ref}`prop-cocycle-identity` we have $A^{(m+n)}(x)=A^{(n)}(T^m(x))\,A^{(m)}(x)$. The inequality is
{prf:ref}`prop-norms-of-exterior-powers`(2), and for $k=d$ the norms are the absolute values of the determinants, which are multiplicative.
:::

:::{prf:corollary} Measurability of the growth of volumes
:label: cor-measurability-of-volume-growth

Let $E$ be a real inner product space of finite dimension $d$, let $T$ be nonsingular for the measure $\mu$, let
$A\colon X\to\operatorname{End}(E)$ be almost everywhere strongly measurable, and let $0\leq k\leq d$ and $n\in\mathbb{N}$. Then the
function $x\mapsto\log\|\Lambda^k(A^{(n)}(x))\|$ with values in $[-\infty,\infty)$ is equal almost everywhere to a measurable function.
:::

:::{prf:proof}
The multiplication of $\operatorname{End}(E)$ is continuous. So $A^{(n)}$ is almost everywhere strongly measurable by
{prf:ref}`prop-strong-measurability-of-cocycles`, and by {prf:ref}`prop-norms-of-exterior-powers`(4) and
{prf:ref}`prop-rules-for-strongly-measurable-maps`(2) and (6) the function $x\mapsto\|\Lambda^k(A^{(n)}(x))\|$ is equal almost everywhere to
a strongly measurable function, which is measurable by {prf:ref}`thm-strongly-measurable-separable-range`. The function
$\log\colon[0,\infty)\to[-\infty,\infty)$ is measurable.
:::

If the values of the generator are invertible, then the value $-\infty$ occurs only on a null set.

:::{prf:corollary} Growth of volumes for invertible values
:label: cor-volume-growth-of-cocycles-with-invertible-values

Let $E$ be a real inner product space of finite dimension $d$, let $T$ be nonsingular for the measure $\mu$, let
$A\colon X\to\operatorname{End}(E)$ be almost everywhere strongly measurable, let $A(x)$ be invertible for almost every $x\in X$, and let
$0\leq k\leq d$. For $n\in\mathbb{N}$ and $x\in X$ let $u_n(x)=\log\|\Lambda^k(A^{(n)}(x))\|$.

1. For every $n\in\mathbb{N}$ the number $u_n(x)$ is real for almost every $x\in X$, and $u_n$ is equal almost everywhere to a measurable
   function $X\to\mathbb{R}$.
1. For all $m,n\in\mathbb{N}$ almost every $x\in X$ satisfies $u_{m+n}(x)\leq u_m(x)+u_n(T^m(x))$ with real numbers on both sides.
:::

:::{prf:proof}
(1) By {prf:ref}`cor-almost-everywhere-invertible-cocycles` the map $A^{(n)}(x)$ is invertible for almost every $x$. Then its rank is
$d\geq k$, and so $\Lambda^k(A^{(n)}(x))\neq0$ by {prf:ref}`prop-norms-of-exterior-powers`(3). By
{prf:ref}`cor-measurability-of-volume-growth` the function $u_n$ is equal almost everywhere to a measurable function with values in
$[-\infty,\infty)$. This function has the value $-\infty$ only on a null set, where we can replace it by $0$.

(2) The inequality is {prf:ref}`prop-subadditivity-of-volume-growth`. By (1) the left-hand side is real for almost every $x$, and then
neither term on the right-hand side is $-\infty$.
:::

(sec-mean-growth-rates-of-cocycles)=
## Mean growth rates

The functions $\log\|A^{(n)}\|$ can have the value $-\infty$, and their integrals are understood as follows. If a function with values in
$[-\infty,\infty]$ is equal almost everywhere to a measurable function, then its integral is the one of the measurable function. For a
measurable function $u\colon X\to[-\infty,\infty)$ with $\int u^+\,d\mu<\infty$ let
$\int u\,d\mu=\int u^+\,d\mu-\int u^-\,d\mu\in[-\infty,\infty)$. If $v$ is a second function of this kind, then
$\int(u+v)\,d\mu=\int u\,d\mu+\int v\,d\mu$, and $\int u\,d\mu\leq\int v\,d\mu$ if $u\leq v$ almost everywhere, by
{prf:ref}`prop-integral-of-nonnegative-functions`(1) and (3), applied to $(u+v)^++u^-+v^-=(u+v)^-+u^++v^+$ and to $u^+\leq v^+$ and
$v^-\leq u^-$.

If $T$ preserves $\mu$, then the integrals of $\log\|A^{(n)}\|$ form a subadditive sequence, and this gives a mean growth rate.

:::{prf:theorem} Mean growth rate of a linear cocycle
:label: thm-mean-growth-rate-of-a-linear-cocycle

Let $E$ be a real inner product space of finite dimension, let $\mu$ be a probability measure, let $T$ preserve $\mu$, and let
$A\colon X\to\operatorname{End}(E)$ be almost everywhere strongly measurable with $\int\log^+\|A\|\,d\mu<\infty$. Then
$\int\log^+\|A^{(n)}\|\,d\mu<\infty$ for every $n\geq1$, and the limit

$$
L(A)=\lim_{n\to\infty}\frac1n\int\log\|A^{(n)}\|\,d\mu
$$

exists in $[-\infty,\infty)$.
:::

:::{prf:proof}
Let $u_n=\log\|A^{(n)}\|$ for $n\geq1$. It is equal almost everywhere to a measurable function, by
{prf:ref}`cor-measurability-of-volume-growth` for $k=1$ if $d\geq1$, and for $d=0$ it is the constant $-\infty$. Since the operator norm is
submultiplicative, $u_n^+\leq\sum_{j=0}^{n-1}\log^+\|A\circ T^j\|$. By {prf:ref}`prop-invariant-measures-and-integrals`(1) the integral of
this sum is $n\int\log^+\|A\|\,d\mu<\infty$. So the number $I_n=\int u_n\,d\mu\in[-\infty,\infty)$ is defined. For $m,n\geq1$
{prf:ref}`prop-cocycle-identity` gives $u_{m+n}\leq u_m+u_n\circ T^m$, and $\int u_n\circ T^m\,d\mu=I_n$, again by
{prf:ref}`prop-invariant-measures-and-integrals`(1). So $I_{m+n}\leq I_m+I_n$. The numbers $e^{I_n}\in[0,\infty)$, with $e^{-\infty}=0$,
satisfy the assumption of Fekete's lemma ({prf:ref}`lem-fekete`). Hence $e^{I_n/n}$ converges to $\inf_{n\geq1}e^{I_n/n}$, and the claim
follows by taking logarithms.
:::

The proof shows that $L(A)$ is also the infimum of the numbers $\frac1n\int\log\|A^{(n)}\|\,d\mu$ with $n\geq1$.

If $A$ has the constant value $a$ and $d\geq1$, then $L(A)=\lim\frac1n\log\|a^n\|$ is the logarithm of the greatest absolute value of a
complex eigenvalue of $a$ (compare {prf:ref}`prop-spectral-radius`). The limit does not depend on the norm: for another norm on
$\operatorname{End}(E)$ the integrals change by a bounded amount.

If $T$ is ergodic, then the products cannot grow faster than at the mean rate, except at the points of a null set.

:::{prf:theorem} Upper bound for the growth of a linear cocycle
:label: thm-upper-bound-for-the-growth-of-a-cocycle

Let $E$ be a real inner product space of finite dimension, let $\mu$ be a probability measure, let $T$ be ergodic for $\mu$, and let
$A\colon X\to\operatorname{End}(E)$ be almost everywhere strongly measurable with $\int\log^+\|A\|\,d\mu<\infty$. Then

$$
\limsup_{n\to\infty}\frac1n\log\|A^{(n)}(x)\|\leq L(A)\qquad\text{for almost every }x\in X .
$$
:::

:::{prf:proof}
We divide the times $0,\dots,n-1$ into blocks of a fixed length $N$, compare $\log\|A^{(n)}(x)\|$ with the sum of the values of
$\log\|A^{(N)}\|$ at the beginnings of the blocks, and take the mean over the $N$ positions of the blocks. This gives a Birkhoff average.

Let $u_n=\log\|A^{(n)}\|$ and $g=\log^+\|A\|$, let $N\geq1$ and $R\geq0$ be integers, and let $v=\max(u_N,-R)$. The functions $g$ and $v$
are integrable, since $v^+=u_N^+$ and $0\leq v^-\leq R$.

Let $n\geq N$, let $0\leq i<N$, and let $q\in\mathbb{N}$ be the greatest integer with $i+qN\leq n$. We divide the times $0,\dots,n-1$ into
the first $i$ ones, $q$ blocks of $N$ successive times, and the remaining ones, of which there are fewer than $N$. By
{prf:ref}`prop-cocycle-identity` the map $A^{(n)}(x)$ is the product of the maps that belong to these parts, and so

$$
u_n(x)\leq\sum_{l=0}^{N-1}g(T^l(x))+\sum_{j=0}^{q-1}v(T^{i+jN}(x))+\sum_{l=n-N}^{n-1}g(T^l(x)).
$$

We add these inequalities for $i=0,\dots,N-1$. The numbers $i+jN$ with $0\leq i<N$, $j\geq0$, and $i+(j+1)N\leq n$ are the numbers
$0,1,\dots,n-N$, each of them once. Hence

$$
N\,u_n(x)\leq N\sum_{l=0}^{N-1}g(T^l(x))+\sum_{l=0}^{n-N}v(T^l(x))+N\sum_{l=n-N}^{n-1}g(T^l(x)).
$$

We divide by $nN$ and let $n\to\infty$. By {prf:ref}`thm-birkhoff-theorem-for-ergodic-maps` the averages of $g$ and of $v$ converge almost
everywhere to the integrals. So $\frac1lg(T^l(x))\to0$ for almost every $x$ by {prf:ref}`prop-convergence-of-birkhoff-averages`(2), and the
first and the last term tend to $0$. Therefore

$$
\limsup_{n\to\infty}\frac1nu_n(x)\leq\frac1N\int\max(u_N,-R)\,d\mu\qquad\text{for almost every }x .
$$

The exceptional sets for all $N$ and $R$ together form a null set. For $R\to\infty$ the integrals on the right converge to $\int u_N\,d\mu$,
by {prf:ref}`thm-integral-monotone-convergence`(2) for the negative parts. So the upper limit is at most $\frac1N\int u_N\,d\mu$ for every
$N\geq1$, and these numbers converge to $L(A)$ for $N\to\infty$.
:::

In fact the upper limit is a limit, and it is equal to the mean growth rate. For the proof we cut a long piece of an orbit into short
pieces, along which the products grow at most at the rate of the lower limit. The pieces depend on the point, and the times that are left
over are so few that they do not matter in the mean.

:::{prf:theorem} Furstenberg–Kesten theorem
:label: thm-furstenberg-kesten

Let $E$ be a real inner product space of finite dimension, let $\mu$ be a probability measure, let $T$ be ergodic for $\mu$, and let
$A\colon X\to\operatorname{End}(E)$ be almost everywhere strongly measurable with $\int\log^+\|A\|\,d\mu<\infty$. Then

$$
\lim_{n\to\infty}\frac1n\log\|A^{(n)}(x)\|=L(A)\qquad\text{for almost every }x\in X .
$$
:::

:::{prf:proof}
Let $u_n=\log\|A^{(n)}\|$ for $n\geq1$, let $g=\log^+\|A\|$, and let $f(x)=\liminf_{n\to\infty}\frac1nu_n(x)$ for $x\in X$. These functions
are equal almost everywhere to measurable functions, by {prf:ref}`cor-measurability-of-volume-growth` for $k=1$ if $\dim E\geq1$, and for
$\dim E=0$ all the $u_n$ have the constant value $-\infty$. By {prf:ref}`thm-upper-bound-for-the-growth-of-a-cocycle` it is enough to show
that $f\geq L(A)$ almost everywhere. Suppose that this is false. Then there is a real number $c<L(A)$ such that the set $F=\{f<c\}$ has
positive measure.

We first show that $F$ is conull. By {prf:ref}`prop-cocycle-identity` we have $u_{n+1}(x)\leq g(x)+u_n(T(x))$ for $n\geq1$. We divide by $n$
and let $n\to\infty$, and obtain $f(x)\leq f(T(x))$. So $T^{-1}(F)\subseteq F$. By {prf:ref}`prop-subinvariant-sets-of-ergodic-maps` for
case (1) the complement of $F$ is a null set.

For $N\geq1$ let $B_N$ be the set of the points $x\in X$ with $u_l(x)>lc$ for $1\leq l\leq N$. These sets decrease, and $f\geq c$ at every
point of their intersection. So the intersection is a null set, and hence $\mu(B_N)\to0$ for $N\to\infty$. By
{prf:ref}`thm-dominated-convergence` it follows that $\int_{B_N}g\,d\mu\to0$.

Let $x\in X$ and $n\geq N$. We divide the times $0,\dots,n-1$, from left to right, into blocks and single times, as follows. Let $k$ be the
first time that has not been used. If $k\leq n-N$ and $T^k(x)\notin B_N$, then the next block is $k,\dots,k+l-1$ with the least
$l\in\{1,\dots,N\}$ such that $u_l(T^k(x))\leq lc$. Otherwise $k$ is a single time. By {prf:ref}`prop-cocycle-identity` the map $A^{(n)}(x)$
is the product of the maps $A^{(l)}(T^k(x))$ that belong to the blocks and of the maps $A(T^k(x))$ that belong to the single times. Let $m$
be the number of the times that lie in blocks. Then the blocks contribute at most $mc$ to the logarithm of the norm of the product, and a
single time $k$ contributes at most $g(T^k(x))$. A single time $k$ satisfies $T^k(x)\in B_N$ or $k>n-N$. So there are at most
$N+\sum_{k=0}^{n-1}1_{B_N}(T^k(x))$ single times, and their number is $n-m$. Since $mc\leq nc+|c|(n-m)$, we obtain

$$
u_n(x)\leq nc+|c|\Big(N+\sum_{k=0}^{n-1}1_{B_N}(T^k(x))\Big)+\sum_{k=0}^{n-1}(1_{B_N}g)(T^k(x))+\sum_{k=n-N}^{n-1}g(T^k(x)).
$$

We integrate this inequality and divide by $n$. Since $T$ preserves $\mu$, {prf:ref}`prop-invariant-measures-and-integrals`(1) gives

$$
\frac1n\int u_n\,d\mu\leq c+|c|\Big(\frac Nn+\mu(B_N)\Big)+\int_{B_N}g\,d\mu+\frac Nn\int g\,d\mu .
$$

For $n\to\infty$ it follows that $L(A)\leq c+|c|\,\mu(B_N)+\int_{B_N}g\,d\mu$ for every $N\geq1$, and for $N\to\infty$ that $L(A)\leq c$.
This contradicts the choice of $c$.
:::

Both theorems can fail for maps that are not ergodic. Let $T$ be the identity of a space with two points of measure $\frac12$, let
$E=\mathbb{R}$, and let $A$ be the multiplication by $2$ at the first point and by $1$ at the second one. Then $L(A)=\frac12\log2$, but
$\frac1n\log\|A^{(n)}(x)\|=\log2$ at the first point.

The same results hold for the volumes of every dimension.

:::{prf:corollary} Growth rates of volumes
:label: cor-growth-rates-of-volumes

Let $E$ be a real inner product space of finite dimension $d$, let $\mu$ be a probability measure, let $T$ preserve $\mu$, let
$A\colon X\to\operatorname{End}(E)$ be almost everywhere strongly measurable with $\int\log^+\|A\|\,d\mu<\infty$, and let $0\leq k\leq d$.

1. The limit

   $$
   L_k(A)=\lim_{n\to\infty}\frac1n\int\log\|\Lambda^k(A^{(n)})\|\,d\mu
   $$

   exists in $[-\infty,\infty)$. We have $L_0(A)=0$, and $L_k(A)\leq k\,L(A)$ if $k\geq1$.
1. If $T$ is ergodic, then $\frac1n\log\|\Lambda^k(A^{(n)}(x))\|\to L_k(A)$ for almost every $x\in X$.
1. We have $L_d(A)=\int\log|\det A|\,d\mu$. So if $T$ is ergodic, then $\frac1n\log|\det A^{(n)}(x)|\to\int\log|\det A|\,d\mu$ for almost
   every $x\in X$.
:::

:::{prf:proof}
(1) and (2) The map $B\mapsto\Lambda^k(B)$ is a homomorphism of monoids from $\operatorname{End}(E)$ to $\operatorname{End}(\Lambda^k(E))$.
So the maps $\Lambda^k(A^{(n)}(x))$ form the cocycle with the generator $\Lambda^k\circ A$
({prf:ref}`prop-rules-for-multiplicative-cocycles`(3)). This homomorphism is continuous, as shown in the proof of
{prf:ref}`prop-norms-of-exterior-powers`(4). So the generator is almost everywhere strongly measurable by
{prf:ref}`prop-rules-for-strongly-measurable-maps`(2) and (6), and $\log^+\|\Lambda^k(A)\|\leq k\log^+\|A\|$ by
{prf:ref}`prop-norms-of-exterior-powers`(1). So {prf:ref}`thm-mean-growth-rate-of-a-linear-cocycle` and {prf:ref}`thm-furstenberg-kesten`
apply to $\Lambda^k\circ A$. The norm of $\Lambda^0(B)$ is $1$, and $\|\Lambda^k(A^{(n)})\|\leq\|A^{(n)}\|^k$.

(3) Let $f=\log|\det A|$. By {prf:ref}`prop-norms-of-exterior-powers`(1) and the equality in {prf:ref}`prop-subadditivity-of-volume-growth`
we have $\log\|\Lambda^d(A^{(n)}(x))\|=\sum_{j=0}^{n-1}f(T^j(x))$, and so the integral of this function is $n\int f\,d\mu$ by
{prf:ref}`prop-invariant-measures-and-integrals`(1), applied to $f^+$ and to $f^-$. The second claim is (2) for $k=d$.
:::

:::{prf:example} The cocycle of continued fractions
:label: ex-continued-fraction-cocycle

Let $G$ be the Gauss map on $[0,1)$ with the Gauss measure $\gamma$, let $E=\mathbb{R}^2$ with the standard inner product, and let

$$
A(x)=\begin{pmatrix}\lfloor\frac1x\rfloor&1\\1&0\end{pmatrix}\quad\text{for }0<x<1,\qquad A(0)=\begin{pmatrix}1&0\\0&1\end{pmatrix}.
$$

For every irrational number $x\in(0,1)$ and every $n\in\mathbb{N}$

$$
A^{(n)}(x)=\begin{pmatrix}q_n(x)&p_n(x)\\q_{n-1}(x)&p_{n-1}(x)\end{pmatrix},
$$

where $\frac{p_n(x)}{q_n(x)}$ are the convergents of $x$. We have $L_1(A)=\frac{\pi^2}{12\log2}$ and $L_2(A)=0$, and
$\frac1n\log\|A^{(n)}(x)\|\to L_1(A)$ for almost every $x$.
:::

:::{prf:proof}
For $n=0$ the matrix on the right is the unit matrix. By {prf:ref}`prop-gauss-map-and-continued-fractions`(1) the first entry of $A(G^n(x))$
is $a_{n+1}(x)$, and the formula follows by induction from the recursion for the numbers $p_n$ and $q_n$. The greatest entry of $A^{(n)}(x)$
is $q_n(x)$, because $p_n(x)\leq q_n(x)$ by {prf:ref}`prop-cylinders-of-the-gauss-map`(1) for $y=0$ and $q_{n-1}(x)\leq q_n(x)$. The norm of
a matrix with two rows and two columns lies between its greatest entry in absolute value and twice this number. So

$$
\log q_n(x)\leq\log\|A^{(n)}(x)\|\leq\log2+\log q_n(x).
$$

Hence $\frac1n\log\|A^{(n)}(x)\|\to\frac{\pi^2}{12\log2}$ for almost every $x$, by {prf:ref}`thm-levy-constant`.

The function $A$ has only countably many values and is measurable, and so it is strongly measurable
({prf:ref}`thm-strongly-measurable-separable-range`). By the inequality for $n=1$ and the proof of {prf:ref}`thm-khinchin-constant` the
function $\log^+\|A\|$ is integrable for $\gamma$. The map $G$ is ergodic for $\gamma$ ({prf:ref}`thm-ergodicity-of-the-gauss-map`). So
$\frac1n\log\|A^{(n)}(x)\|\to L(A)$ for almost every $x$ by {prf:ref}`thm-furstenberg-kesten`, and since $\|\Lambda^1(B)\|=\|B\|$ for
$B\in\operatorname{End}(E)$, we have $L_1(A)=L(A)=\frac{\pi^2}{12\log2}$. Here it does not matter whether almost every point is meant for
$\gamma$ or for Lebesgue measure ({prf:ref}`prop-null-sets-of-the-gauss-measure`). Finally $|\det A(x)|=1$ for every $x$, and $L_2(A)=0$ by
{prf:ref}`cor-growth-rates-of-volumes`(3).
:::

% history

Furstenberg and Kesten studied the products $X^nX^{n-1}\cdots X^1$ of the matrices of a stationary stochastic process in 1960. In the
language of this page the process is $X^n(x)=A(T^{n-1}(x))$ for a map $T$ that preserves a probability measure. They report that Bellman had
proved, for independent matrices with strictly positive entries and under certain conditions, that the means of the logarithms of the
entries of the product, divided by $n$, converge (p. 457 of {cite}`FurstenbergKesten1960`). Bellman's paper is of 1954 (p. 469 of
{cite}`FurstenbergKesten1960`), and we have not seen it. The first theorem of Furstenberg and Kesten says that the limit $E$ of the numbers
$\frac1n\mathbb{E}\log\|X^n\cdots X^1\|$ exists, and that for a metrically transitive process with $\mathbb{E}\log^+\|X^1\|<\infty$ the
upper limit of $\frac1n\log\|X^n\cdots X^1\|$ is at most $E$ with probability one (Theorem 1, pp. 457–458 of {cite}`FurstenbergKesten1960`).
The proof of {prf:ref}`thm-upper-bound-for-the-growth-of-a-cocycle` follows theirs. Their second theorem says that under the same
assumptions $\frac1n\log\|X^n\cdots X^1\|$ converges to $E$ with probability one (Theorem 2, p. 460 of {cite}`FurstenbergKesten1960`). This
is {prf:ref}`thm-furstenberg-kesten`.

Kingman proved in 1968 that a stationary, subadditive process whose time constant is finite, divided by the time, converges almost surely
and in mean (p. 500 of {cite}`Kingman1968`). The first theorem of his paper contains the convergence in mean and says that the upper limit
is finite almost surely and has the time constant as its mean value (Theorem 1, pp. 501–502 of {cite}`Kingman1968`); he calls the equality
of the lower and the upper limit a much deeper result (p. 502 of {cite}`Kingman1968`). Walters's book states Kingman's theorem for maps that
preserve a probability measure, and deduces from it the convergence of $\frac1n\log\|A^{(n)}(x)\|$ for almost every $x$, if $\log^+\|A\|$ is
integrable and the map need not be ergodic, a result which it credits to Furstenberg and Kesten (Theorem 10.1 and Corollary 10.1.1, pp.
231–232 of {cite}`Walters1982`). Steele gave a short proof of Kingman's theorem in 1989, for maps that preserve a probability measure and
sequences of integrable functions. It divides the times into intervals on which the process is hardly larger than its lower limit permits,
and into a small rest (pp. 94–96 of {cite}`Steele1989`). The proof of the lower bound in {prf:ref}`thm-furstenberg-kesten` uses this
division, but it compares the integrals and not the values at single points.

The growth of the vectors $A^{(n)}(x)v$ is the subject of the multiplicative ergodic theorem of Oseledets. His paper is of 1968, according
to Walters (p. 244 of {cite}`Walters1982`), and we have not seen it. Walters states the theorem for measurable functions $A$ with real
square matrices as values and integrable $\log^+\|A\|$ over a map that preserves a probability measure: for almost every $x$ and every
vector $v$ the numbers $\frac1n\log\|A^{(n)}(x)v\|$ converge in $[-\infty,\infty)$ (Theorem 10.2, p. 233 of {cite}`Walters1982`).

Cornfeld and Sinai use the name multiplicative cocycle for the measurable functions of a time and a point with matrices as values that
satisfy the identity of {prf:ref}`prop-cocycle-identity` (Definition 2.3, p. 16 of {cite}`CornfeldSinai1989`). They state the theorems of
Furstenberg and Kesten and of Oseledets for maps that need not be invertible (pp. 14–15 of {cite}`CornfeldSinai1989`), and describe the
cocycles of an automorphism with values in a group and the notion of cohomologous cocycles, which give isomorphic skew products (pp. 23–24
of {cite}`CornfeldSinai1989`).

% formalisation-note

The formalisation links on this page point to Tau Ceti. The definition of a cocycle over a map, the cocycle identity, and the case of a
constant generator are in `TauCeti/Dynamics/Cocycle/Basic.lean`. The measurability of a cocycle, and the case of values that are invertible
almost everywhere, are in `Measure.lean`, in the same directory, and the measurability and the subadditive inequality for the growth of
volumes are in `VolumeGrowth.lean`. The norms of the exterior powers are in
`TauCeti/Analysis/InnerProductSpace/ExteriorPower/WedgeNorm.lean` (all by the Tau Ceti contributors), for the inner product on the exterior
powers in `Mathlib/Analysis/InnerProductSpace/ExteriorPower.lean` (by Justus Springer). In the Lean code the logarithm of $0$ is $0$. With
this value the subadditive inequality can fail for generators whose values are not invertible, and it is stated there for generators whose
values are invertible almost everywhere ({prf:ref}`cor-volume-growth-of-cocycles-with-invertible-values`).
{prf:ref}`prop-subadditivity-of-volume-growth` holds for every generator, because $\log0=-\infty$ on this page.
{prf:ref}`prop-generators-outside-null-sets` and the results of [](#sec-mean-growth-rates-of-cocycles) have no links.
