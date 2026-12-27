---
description: "Stinespring's theorem dilates completely positive maps of C*-algebras to representations; their multiplicative domains come from equality in the Kadison–Schwarz inequality."
---

(sec-dilations-completely-positive)=
# Dilations and multiplicative domains of completely positive maps

A completely positive map of a C*-algebra into the algebra $B(H)$ of the bounded operators on a Hilbert space has a dilation: by
Stinespring's theorem it is a compression $a\mapsto V^*\pi(a)V$ of a representation $\pi$ of the C*-algebra. If the space of $\pi$ is as
small as possible, then the map determines $\pi$ and $V$ up to exactly one unitary operator, and the commutant of $\pi$ describes all
completely positive maps that lie below the given one. For a completely positive map of norm at most $1$, the elements $a$ such that
equality holds in the Kadison–Schwarz inequality for both $a$ and $a^*$ form a C*-subalgebra, on which the map is multiplicative. It follows
that a positive projection onto a C*-subalgebra is linear over the subalgebra if and only if it is completely positive and has norm at most
$1$. For maps between algebras of matrices, complete positivity amounts to the positivity of a single matrix.

This page contains the following statements.

* {prf:ref}`def-minimal-dilation`: dilations and minimal dilations.
* {prf:ref}`thm-uniqueness-minimal-dilation`: existence, norm, and uniqueness of the minimal dilation.
* {prf:ref}`def-completely-positive-order`: the order of the completely positive maps.
* {prf:ref}`thm-radon-nikodym-completely-positive`: the maps below a given one, and the commutant.
* {prf:ref}`cor-order-interval-identity`: the maps below the identity of $B(H)$.
* {prf:ref}`def-multiplicative-domain`: the multiplicative domain.
* {prf:ref}`thm-multiplicative-domain`: the multiplicative domain is a C*-subalgebra.
* {prf:ref}`cor-bimodule-multiplicative-domain`: linearity over a subalgebra on which the map is multiplicative.
* {prf:ref}`thm-conditional-expectation-positive`: positive projections that are linear over the subalgebra.
* {prf:ref}`prop-trace-conditional-expectation`: the conditional expectation given by the trace of the matrices.
* {prf:ref}`thm-choi-matrix`: completely positive maps between algebras of matrices.
* {prf:ref}`prop-kraus-maps`: maps of the form $a\mapsto\sum_kV_k^*aV_k$.
* {prf:ref}`prop-unitisation-completely-positive`: the extension to the unitisation.

Throughout, $A$ and $B$ are C*-algebras ({prf:ref}`def-cstar-algebra`), and $H$ is a complex Hilbert space, whose inner product is
linear in the first variable. Positive and completely positive maps are those of {prf:ref}`def-completely-positive`, and
$2$-positive maps are those of [](#sec-positive-linear-maps).

:::{prf:definition} Minimal dilation
:label: def-minimal-dilation

Let $u\colon A\to B(H)$ be a linear map. A *dilation* of $u$ is a triple $(K,\pi,V)$, where $K$ is a Hilbert space,
$\pi\colon A\to B(K)$ is a $*$-homomorphism, and $V\colon H\to K$ is a bounded operator, such that

$$
u(a)=V^*\pi(a)V\quad\text{for all }a\in A.
$$

The dilation is *minimal* if the linear span of the vectors $\pi(a)Vx$ with $a\in A$ and $x\in H$ is dense in $K$.
:::

By {prf:ref}`thm-stinespring` a linear map $A\to B(H)$ has a dilation if and only if it is completely positive.

:::{prf:theorem} The minimal dilation
:label: thm-uniqueness-minimal-dilation

Let $u\colon A\to B(H)$ be completely positive, and let $(e_\lambda)$ be an approximate unit of $A$.

1. $u$ has a minimal dilation.
1. Let $(K,\pi,V)$ be a minimal dilation of $u$. Then $\pi$ is non-degenerate, $\|V\|^2=\|u\|$, and for all $x\in H$ we have
   $Vx=\lim_\lambda\pi(e_\lambda)Vx$ and $V^*Vx=\lim_\lambda u(e_\lambda)x$. If $A$ has a unit, then $V^*V=u(1)$.
1. Let $(K,\pi,V)$ and $(K',\pi',V')$ be minimal dilations of $u$. Then there is exactly one unitary operator $U\colon K\to K'$ with
   $UV=V'$ and $U\pi(a)=\pi'(a)U$ for all $a\in A$.

:::

:::{prf:proof}
(1) By {prf:ref}`thm-stinespring` there is a dilation $(L,\rho,W)$ of $u$. Let $K$ be the closed linear span of the vectors
$\rho(a)Wx$, and let $Q\in B(L)$ be the orthogonal projection onto $K$. The space $K$ is invariant under $\rho(A)$. Since $\rho(A)$ contains
the adjoints of its elements, the orthogonal complement of $K$ is invariant too, and so $Q$ commutes with $\rho(A)$. Let $\pi(a)$ be the
restriction of $\rho(a)$ to $K$, and let $V=QW\colon H\to K$. For $a\in A$ and $x\in H$ the vector $\rho(a)Wx$ is in $K$, so

$$
\pi(a)Vx=\rho(a)QWx=Q\rho(a)Wx=\rho(a)Wx.
$$

So $V^*\pi(a)Vx=W^*Q\rho(a)Wx=W^*\rho(a)Wx=u(a)x$, and the dilation $(K,\pi,V)$ is minimal.

(2) For $a\in A$ and $x\in H$ we have $\pi(e_\lambda)\pi(a)Vx=\pi(e_\lambda a)Vx\to\pi(a)Vx$. The operators $\pi(e_\lambda)$ have norm at
most $1$, and the vectors $\pi(a)Vx$ span a dense subspace. So $\pi(e_\lambda)k\to k$ for all $k\in K$. Hence $\pi$ is non-degenerate, and
$k=Vx$ gives $\pi(e_\lambda)Vx\to Vx$ and $u(e_\lambda)x=V^*\pi(e_\lambda)Vx\to V^*Vx$. So $\|V^*Vx\|\leq\|u\|\,\|x\|$, and
$\|V\|^2=\|V^*V\|\leq\|u\|$. Conversely $\|u(a)\|\leq\|V\|^2\|\pi(a)\|\leq\|V\|^2\|a\|$ by {prf:ref}`thm-homomorphisms`, so
$\|u\|\leq\|V\|^2$. If $A$ has a unit, then $e_\lambda=e_\lambda1\to1$, and so $V^*V=u(1)$.

(3) Let $a_1,\dots,a_n\in A$ and $x_1,\dots,x_n\in H$. Then

$$
\Bigl\|\sum_i\pi(a_i)Vx_i\Bigr\|^2=\sum_{i,j}\langle u(a_j^*a_i)x_i,x_j\rangle=\Bigl\|\sum_i\pi'(a_i)V'x_i\Bigr\|^2.
$$

So $\pi(a)Vx\mapsto\pi'(a)V'x$ defines a linear isometry of a dense subspace of $K$ onto a dense subspace of $K'$. Let $U$ be its
extension to a unitary operator $K\to K'$. For $a,b\in A$ and $x\in H$ we have $U\pi(a)\pi(b)Vx=\pi'(ab)V'x=\pi'(a)U\pi(b)Vx$, so
$U\pi(a)=\pi'(a)U$. By (2), $UVx=\lim_\lambda U\pi(e_\lambda)Vx=\lim_\lambda\pi'(e_\lambda)V'x=V'x$. An operator with these two properties
satisfies $U\pi(a)Vx=\pi'(a)V'x$, so it is unique.
:::

:::{prf:definition} The order of the completely positive maps
:label: def-completely-positive-order

Let $u,v\colon A\to B$ be completely positive maps. We write $v\leq u$ if $u-v$ is completely positive. This is a partial order. For if
$w$ and $-w$ are completely positive, then $w(a)\geq0$ and $-w(a)\geq0$ for every $a\geq0$, so $w$ is $0$ on the positive elements, and
$w=0$ by {prf:ref}`lem-four-positive-elements`.
:::

If $(K,\pi,V)$ is a dilation of a completely positive map $u$, then every operator $T$ with $0\leq T\leq1$ that commutes with $\pi(A)$ gives
a completely positive map $V^*T\pi(\cdot)V\leq u$. If the dilation is minimal, every map $v\leq u$ arises in this way from exactly one $T$.
For positive functionals on a commutative C*-algebra this is the statement that a measure below another one has a density with values
between $0$ and $1$.

:::{prf:theorem} Radon–Nikodym theorem for completely positive maps
:label: thm-radon-nikodym-completely-positive

Let $(K,\pi,V)$ be a minimal dilation of a completely positive map $u\colon A\to B(H)$, and let $\pi(A)'$ be the set of all
$T\in B(K)$ with $T\pi(a)=\pi(a)T$ for all $a\in A$. For $T\in\pi(A)'$ let $u_T(a)=V^*T\pi(a)V$.

1. The map $u_T$ is completely positive if and only if $T\geq0$.
1. The map $T\mapsto u_T$ is a bijection of $\{T\in\pi(A)':0\leq T\leq1\}$ onto the set of the completely positive maps $v\leq u$, and
   $S\leq T$ if and only if $u_S\leq u_T$.

:::

:::{prf:proof}
First we note that a linear map $w\colon A\to B(H)$ is completely positive if and only if

$$
\sum_{i,j=1}^n\langle w(a_i^*a_j)x_j,x_i\rangle\geq0\quad\text{for all }n,\ a_1,\dots,a_n\in A,\ x_1,\dots,x_n\in H.
$$ (eq-completely-positive-vectors)

For the matrices $[a_i^*a_j]$ are positive, and every positive element of $M_n(A)$ is a sum of such matrices
({prf:ref}`thm-positive-matrices`). By {prf:ref}`prop-matrix-homomorphisms`, $M_n(B(H))$ acts on $H^n$ isometrically, so the
matrix $[w(a_i^*a_j)]$ is positive if and only if the sum above is $\geq0$ for all $x_1,\dots,x_n$.

(1) Let $a_i\in A$ and $x_i\in H$, and let $\zeta=\sum_j\pi(a_j)Vx_j$. Since $T$ commutes with $\pi(A)$,

$$
\sum_{i,j}\langle u_T(a_i^*a_j)x_j,x_i\rangle=\sum_{i,j}\langle T\pi(a_j)Vx_j,\pi(a_i)Vx_i\rangle=\langle T\zeta,\zeta\rangle.
$$

The vectors $\zeta$ of this form are dense in $K$. So {eq}`eq-completely-positive-vectors` holds for $w=u_T$ if and only if
$\langle T\zeta,\zeta\rangle\geq0$ for all $\zeta\in K$, that is, $T\geq0$.

(2) We have $u_T-u_S=u_{T-S}$, $u_0=0$, and $u_1=u$. So (1) shows that $S\leq T$ if and only if $u_S\leq u_T$. In particular
$0\leq u_T\leq u$ for $0\leq T\leq1$, and the map is injective. Let $v\leq u$ be completely positive, and let $(K',\pi',V')$ be a minimal
dilation of $v$. Condition {eq}`eq-completely-positive-vectors` for $u-v$ gives

$$
\Bigl\|\sum_i\pi'(a_i)V'x_i\Bigr\|^2=\sum_{i,j}\langle v(a_i^*a_j)x_j,x_i\rangle\leq\sum_{i,j}\langle u(a_i^*a_j)x_j,x_i\rangle
=\Bigl\|\sum_i\pi(a_i)Vx_i\Bigr\|^2.
$$

So there is an operator $X\colon K\to K'$ with $\|X\|\leq1$ and $X\pi(a)Vx=\pi'(a)V'x$ for all $a\in A$ and $x\in H$. It satisfies
$X\pi(a)=\pi'(a)X$ for all $a$, and by part (2) of {prf:ref}`thm-uniqueness-minimal-dilation` it satisfies $XV=V'$. Let $T=X^*X$. Then
$0\leq T\leq1$. If we take adjoints in $X\pi(a^*)=\pi'(a^*)X$, we get $\pi(a)X^*=X^*\pi'(a)$, so
$\pi(a)T=X^*\pi'(a)X=T\pi(a)$. Finally

$$
v(a)=V'^*\pi'(a)V'=V^*X^*\pi'(a)XV=V^*X^*X\pi(a)V=u_T(a).
$$
:::

:::{prf:corollary} The maps below the identity
:label: cor-order-interval-identity

Let $H\neq0$, and let $v\colon B(H)\to B(H)$ be a linear map. Then $v$ and $\mathrm{id}-v$ are completely positive if and only if there is
$t\in[0,1]$ with $v(a)=ta$ for all $a\in B(H)$.
:::

:::{prf:proof}
The triple $(H,\mathrm{id},1)$ is a minimal dilation of the identity of $B(H)$. An operator that commutes with all operators of rank one is
a multiple of $1$. So the claim is part (2) of {prf:ref}`thm-radon-nikodym-completely-positive`.
:::

By {prf:ref}`thm-kadison-schwarz` a $2$-positive map $u$ with $\|u\|\leq1$ satisfies $u(a)^*u(a)\leq u(a^*a)$. We now study the elements for
which equality holds.

:::{prf:definition} Multiplicative domain
:label: def-multiplicative-domain

Let $u\colon A\to B$ be a $2$-positive map with $\|u\|\leq1$. The *multiplicative domain* of $u$ is the set

$$
D_u=\{a\in A:u(a^*a)=u(a)^*u(a)\text{ and }u(aa^*)=u(a)u(a)^*\}.
$$
:::

:::{prf:theorem} The multiplicative domain
:label: thm-multiplicative-domain

Let $u\colon A\to B$ be a $2$-positive map with $\|u\|\leq1$, and let $a\in A$.

1. If $u(a^*a)=u(a)^*u(a)$, then $u(xa)=u(x)u(a)$ for all $x\in A$. If $u(aa^*)=u(a)u(a)^*$, then $u(ax)=u(a)u(x)$ for all $x\in A$.
1. We have $a\in D_u$ if and only if $u(ax)=u(a)u(x)$ and $u(xa)=u(x)u(a)$ for all $x\in A$.
1. $D_u$ is a C*-subalgebra of $A$, and the restriction of $u$ to $D_u$ is a $*$-homomorphism. If $C$ is a C*-subalgebra of $A$ and the
   restriction of $u$ to $C$ is a $*$-homomorphism, then $C\subseteq D_u$. In particular, $D_u=A$ if and only if $u$ is a
   $*$-homomorphism.

:::

:::{prf:proof}
(1) We may assume that $B\subseteq B(H)$ ({prf:ref}`thm-gelfand-naimark`). For $x,y\in A$ let $d(x,y)=u(x^*y)-u(x)^*u(y)$. Then
$d(x,x)\geq0$ by {prf:ref}`thm-kadison-schwarz`. So for every $h\in H$ the form $(y,x)\mapsto\langle d(x,y)h,h\rangle$ is linear in $y$,
conjugate-linear in $x$, and positive semidefinite. If $u(a^*a)=u(a)^*u(a)$, then $d(a,a)=0$, and the Cauchy–Schwarz inequality gives

$$
|\langle d(x,a)h,h\rangle|^2\leq\langle d(x,x)h,h\rangle\langle d(a,a)h,h\rangle=0
$$

for all $h\in H$. So $d(x,a)=0$, that is, $u(x^*a)=u(x)^*u(a)$. By {prf:ref}`prop-positive-map-bounded`, $u(x)^*=u(x^*)$, and the
first claim follows. If $u(aa^*)=u(a)u(a)^*$, then the first claim for $a^*$ gives $u(x^*a^*)=u(x^*)u(a^*)$ for all $x$, and the second
claim follows if we take adjoints.

(2) If $a\in D_u$, the equations hold by (1). Conversely we get $a\in D_u$ if we put $x=a^*$.

(3) The definition shows that $a\in D_u$ implies $a^*\in D_u$. By (2), $D_u$ is a linear subspace, and it is closed because $u$ is
continuous. For $a,b\in D_u$ and $x\in A$ we have

$$
u(abx)=u(a)u(bx)=u(a)u(b)u(x)=u(ab)u(x),
$$

and in the same way $u(xab)=u(x)u(ab)$. So $ab\in D_u$, and $u(ab)=u(a)u(b)$. This proves the first sentence. The second one is clear from
the definition, and the third one follows from the other two.
:::

:::{prf:corollary} Linearity over a subalgebra
:label: cor-bimodule-multiplicative-domain

Let $u\colon A\to B$ be a $2$-positive map with $\|u\|\leq1$, and let $C$ be a C*-subalgebra of $A$ such that the restriction of $u$ to $C$
is a $*$-homomorphism. Then

$$
u(cxd)=u(c)u(x)u(d)\quad\text{for all }c,d\in C\text{ and }x\in A.
$$

In particular, if $C$ is also a C*-subalgebra of $B$ and $u(c)=c$ for all $c\in C$, then $u(cxd)=cu(x)d$.
:::

:::{prf:proof}
By part (3) of {prf:ref}`thm-multiplicative-domain`, $C\subseteq D_u$. By part (2), $u(cxd)=u(c)u(xd)=u(c)u(x)u(d)$.
:::

A conditional expectation of $A$ onto a C*-subalgebra $D$ is a projection of norm one ({prf:ref}`def-conditional-expectation`).
The next theorem shows how to recognise one without the norm.

:::{prf:theorem} Positive projections that are linear over the subalgebra
:label: thm-conditional-expectation-positive

Let $D\neq0$ be a C*-subalgebra of $A$, and let $E\colon A\to D$ be a linear map with $E(d)=d$ for all $d\in D$. The following conditions are
equivalent.

1. $E$ is positive, and $E(xd)=E(x)d$ for all $x\in A$ and $d\in D$.
1. $E$ is completely positive, and $\|E\|\leq1$.
1. $E$ is $2$-positive, and $\|E\|\leq1$.

In this case $E$ is a conditional expectation of $A$ onto $D$, and for all $x\in A$ and $c,d\in D$ we have

$$
E(cxd)=cE(x)d\quad\text{and}\quad E(x)^*E(x)\leq E(x^*x).
$$
:::

:::{prf:proof}
(1) implies (2). By {prf:ref}`prop-positive-map-bounded`, $E$ is bounded and $E(x^*)=E(x)^*$. So $E(dx)=dE(x)$ for $d\in D$ and
$x\in A$, if we take adjoints. For $x\in A$ and $y=E(x)$ we get

$$
0\leq E((x-y)^*(x-y))=E(x^*x)-E(x)^*y-y^*E(x)+y^*y=E(x^*x)-E(x)^*E(x).
$$

So $\|E(x)\|^2\leq\|E(x^*x)\|\leq\|E\|\,\|x\|^2$ for all $x$. Hence $\|E\|^2\leq\|E\|$, and $\|E\|\leq1$. Now let $x_1,\dots,x_n\in A$
and $d_1,\dots,d_n\in D$. Then

$$
\sum_{i,j}d_i^*E(x_i^*x_j)d_j=E\Bigl(\Bigl(\sum_ix_id_i\Bigr)^*\Bigl(\sum_jx_jd_j\Bigr)\Bigr)\geq0.
$$

By {prf:ref}`thm-positive-matrices` for the algebra $D$, the matrix $[E(x_i^*x_j)]$ is positive in $M_n(D)$. By the same theorem every
positive element of $M_n(A)$ is a sum of matrices $[x_i^*x_j]$. So $E$ is completely positive.

(2) implies (3), because completely positive maps are $2$-positive. Assume (3). The restriction of $E$ to $D$ is the identity, so $D$ is
contained in the multiplicative domain of $E$ by part (3) of {prf:ref}`thm-multiplicative-domain`, and part (2) of this theorem gives
$E(xd)=E(x)d$ for $x\in A$ and $d\in D$. This is (1).

Let the conditions hold. The inequality was shown above, and $E(cxd)=cE(x)d$ is {prf:ref}`cor-bimodule-multiplicative-domain`. Since
$D\neq0$ and $E(d)=d$ for $d\in D$, the norm of $E$ is $1$.
:::

:::{prf:proposition} The conditional expectation for the trace
:label: prop-trace-conditional-expectation

Let $n\geq1$, let $\mathrm{Tr}$ be the trace on $M_n$, and let $D$ be a C*-subalgebra of $M_n$ that contains the unit matrix. Then there is
exactly one map $E\colon M_n\to D$ with

$$
\mathrm{Tr}(E(x)d)=\mathrm{Tr}(xd)\quad\text{for all }x\in M_n\text{ and }d\in D.
$$

It is a faithful conditional expectation of $M_n$ onto $D$, it is completely positive, and it is the orthogonal projection onto $D$ for the
inner product $\langle x,y\rangle=\mathrm{Tr}(y^*x)$ of $M_n$.
:::

:::{prf:proof}
For the inner product above, the orthogonal projection $E$ of $M_n$ onto $D$ is the only map $M_n\to D$ with
$\mathrm{Tr}(d^*E(x))=\mathrm{Tr}(d^*x)$ for all $x\in M_n$ and $d\in D$. As $D$ contains the adjoints of its elements, this is the equation in the
proposition. So $E$ is unique, linear, and $E(d)=d$ for $d\in D$. For $x\in M_n$ and $c,d\in D$ we have

$$
\mathrm{Tr}(E(x)cd)=\mathrm{Tr}(xcd)=\mathrm{Tr}(E(xc)d),
$$

so $E(xc)=E(x)c$. We show that $E$ is positive. Let $x\geq0$ and $y=E(x)$. For $d\in D$ we have
$\mathrm{Tr}(y^*d)=\overline{\mathrm{Tr}(d^*y)}=\overline{\mathrm{Tr}(d^*x)}=\mathrm{Tr}(xd)=\mathrm{Tr}(yd)$, so $y^*=y$. Let $c=y_-\in D$
be the negative part of $y$ ({prf:ref}`cor-positive-decomposition`). Then

$$
0\leq\mathrm{Tr}(c^{1/2}xc^{1/2})=\mathrm{Tr}(xc)=\mathrm{Tr}(yc)=-\mathrm{Tr}(c^2)\leq0.
$$

So $c=0$ and $y\geq0$. By {prf:ref}`thm-conditional-expectation-positive`, $E$ is a completely positive conditional expectation. If
$E(x^*x)=0$, then $\mathrm{Tr}(x^*x)=\mathrm{Tr}(E(x^*x)1)=0$, and $x=0$. So $E$ is faithful.
:::

For example, let $D$ be the algebra of the diagonal matrices. Then $E$ replaces all entries outside the diagonal by $0$.

Let $e_{ij}$ be the matrix in $M_n$ with the entry $1$ at the place $(i,j)$ and $0$ elsewhere. A linear map $u\colon M_n\to M_m$ is
determined by the matrix

$$
C_u=[u(e_{ij})]\in M_n(M_m)=M_{nm},
$$

which is called the *Choi matrix* of $u$, and every matrix in $M_n(M_m)$ is $C_u$ for exactly one linear map $u$.

:::{prf:theorem} Choi's theorem
:label: thm-choi-matrix

Let $n,m\geq1$, and let $u\colon M_n\to M_m$ be a linear map. The following conditions are equivalent.

1. $u$ is completely positive.
1. The map $u_n\colon M_n(M_n)\to M_n(M_m)$ is positive.
1. The matrix $C_u=[u(e_{ij})]$ is positive.
1. There are $r\leq nm$ and complex $n\times m$ matrices $V_1,\dots,V_r$ with $u(a)=\sum_{k=1}^rV_k^*aV_k$ for all $a\in M_n$.

:::

:::{prf:proof}
(1) implies (2) by definition. Let $e=[e_{ij}]\in M_n(M_n)$. Then $e^*=e$, and the entry of $e^2$ at the place $(i,j)$ is
$\sum_ke_{ik}e_{kj}=ne_{ij}$. So $e=n^{-1}e^*e\geq0$. Since $C_u=u_n(e)$, (2) implies (3).

Assume (3), and let $r$ be the rank of $C_u$. By the spectral theorem for matrices there are columns
$w_1,\dots,w_r\in\mathbb{C}^{nm}$ with $C_u=\sum_kw_kw_k^*$. We divide $w_k$ into $n$ columns $w_k^1,\dots,w_k^n\in\mathbb{C}^m$. Then
$u(e_{ij})=\sum_kw_k^i(w_k^j)^*$. Let $V_k$ be the $n\times m$ matrix whose row with the number $i$ is $(w_k^i)^*$. Then
$V_k^*e_{ij}V_k=w_k^i(w_k^j)^*$, and so $u(a)=\sum_kV_k^*aV_k$ for $a=e_{ij}$, and by linearity for all $a\in M_n$. This is (4).

Finally (4) implies (1), because every map $a\mapsto V_k^*aV_k$ is completely positive ({prf:ref}`ex-completely-positive`), and sums of
completely positive maps are completely positive.
:::

:::{prf:proposition} Properties of the maps $\sum_kV_k^*aV_k$
:label: prop-kraus-maps

Let $V_1,\dots,V_r$ be complex $n\times m$ matrices, and let $u(a)=\sum_kV_k^*aV_k$ for $a\in M_n$ and $u'(b)=\sum_kV_kbV_k^*$ for
$b\in M_m$.

1. We have $\mathrm{Tr}(u(a)b)=\mathrm{Tr}(au'(b))$ for all $a\in M_n$ and $b\in M_m$.
1. The equations $u(1)=1$ and $\sum_kV_k^*V_k=1$ are equivalent, and they hold if and only if $\mathrm{Tr}(u'(b))=\mathrm{Tr}(b)$ for all
   $b\in M_m$.
1. Let $c=[c_{kl}]$ be a complex $s\times r$ matrix with $c^*c=1$, and let $W_k=\sum_lc_{kl}V_l$ for $k=1,\dots,s$. Then
   $u(a)=\sum_kW_k^*aW_k$ for all $a\in M_n$.

:::

:::{prf:proof}
(1) We have $\mathrm{Tr}(V_k^*aV_kb)=\mathrm{Tr}(aV_kbV_k^*)$ for all $k$.

(2) The first claim is clear. By (1) with $a=1$ we have $\mathrm{Tr}(u'(b))=\mathrm{Tr}(u(1)b)$. This is $\mathrm{Tr}(b)$ for all $b$ if and
only if $u(1)=1$.

(3) We have

$$
\sum_kW_k^*aW_k=\sum_{l,l'}\Bigl(\sum_k\overline{c_{kl}}c_{kl'}\Bigr)V_l^*aV_{l'}=\sum_lV_l^*aV_l,
$$

because $c^*c=1$.
:::

:::{prf:proposition} Extension to the unitisation
:label: prop-unitisation-completely-positive

Let $A$ have no unit, let $B$ have a unit, and let $u\colon A\to B$ be a completely positive map with $\|u\|\leq1$. Then there is exactly one
linear map $\widetilde{u}\colon\widetilde{A}\to B$ with $\widetilde{u}(1)=1$ that extends $u$, and $\widetilde{u}$ is completely positive.
:::

:::{prf:proof}
The extension is $\widetilde{u}(a+\lambda1)=u(a)+\lambda1$. By {prf:ref}`thm-gelfand-naimark` we may assume that $B\subseteq B(H)$ and
that the unit of $B$ is the identity of $H$. Let $(K,\pi,V)$ be a minimal dilation of $u$. Then $\|V\|^2=\|u\|\leq1$ by
{prf:ref}`thm-uniqueness-minimal-dilation`, so $R=1-V^*V$ is positive. Let $\widetilde{\pi}(a+\lambda1)=\pi(a)+\lambda1$ and
$\chi(a+\lambda1)=\lambda$. These are $*$-homomorphisms $\widetilde{A}\to B(K)$ and $\widetilde{A}\to\mathbb{C}$, and

$$
\widetilde{u}(x)=V^*\widetilde{\pi}(x)V+R^{1/2}\chi(x)R^{1/2}\quad\text{for all }x\in\widetilde{A}.
$$

By {prf:ref}`ex-completely-positive` both summands are completely positive maps into $B(H)$. So $\widetilde{u}$ is completely positive as
a map into $B(H)$. An element of $M_n(B)$ that is positive in $M_n(B(H))$ is positive in $M_n(B)$, so $\widetilde{u}$ is completely
positive as a map into $B$.
:::

% history

Stinespring's paper proves the existence of a dilation for algebras with unit (Theorem 1 of
{cite}`Stinespring1955`). The uniqueness of the minimal dilation is used by Arveson, who calls
this dilation the canonical expression of the map (Section 1.4 of {cite}`Arveson1969`). In the
same section he introduces the order of the completely positive maps, proves
{prf:ref}`thm-radon-nikodym-completely-positive` for algebras with unit, and describes it as a
kind of Radon–Nikodym theorem. He deduces that the maps $u\neq0$ for which every map $v\leq u$ is
a multiple of $u$ are the maps $V^*\pi(\cdot)V$ with an irreducible representation $\pi$ and
$V\neq0$ (Corollary 1.4.3 of {cite}`Arveson1969`). {prf:ref}`cor-order-interval-identity` is the
case of the identity of $B(H)$.

Paulsen credits the theorem on the multiplicative domain and the corollary on linearity over a
subalgebra to a paper of Choi (Chapter 3, Notes of {cite}`Paulsen2002`) {cite:p}`Choi1974`.
Paulsen's proof applies the Kadison–Schwarz inequality to matrices of size two and uses that the
map is $4$-positive; the proof given here, with the Cauchy–Schwarz inequality for a form, needs
only the inequality itself. Pisier's book states the theorem for completely positive maps of norm
at most $1$, without assuming units (Theorem 5.1 of {cite}`Pisier2020`). The equivalence of
complete positivity with the positivity of the matrix $C_u$ is attributed by Paulsen to Arveson
and Choi, and the form $\sum_kV_k^*aV_k$ to Choi (Chapter 3, Notes, and Chapter 4, Notes of
{cite}`Paulsen2002`) {cite:p}`Choi1975`.

For conditional expectations, Blackadar takes complete positivity, the bound on the norm, and the
linearity over the subalgebra as the definition, and proves the theorem of Tomiyama that every
projection of norm one onto a C*-subalgebra has these properties (II.6.10.1 and II.6.10.2 of
{cite}`Blackadar2006`). Hence the three conditions of
{prf:ref}`thm-conditional-expectation-positive` hold for all conditional expectations in the sense
of {prf:ref}`def-conditional-expectation`. Tomiyama's theorem is not proved here.

% formalisation-note

Completely positive maps are defined in Mathlib by Frédéric Dupuis, in the file `CompletelyPositiveMap.lean` of the folder
`Mathlib/Analysis/CStarAlgebra`. The other results are in the library Tau Ceti, in files by the Tau Ceti contributors. In the folder
`TauCeti/Analysis/CStarAlgebra` the dilations are in the subfolder `Stinespring`, the order, the multiplicative domain, and the
extension to the unitisation in the subfolder `CompletelyPositiveMap`, conditional expectations in the subfolder
`ConditionalExpectation`, and the maps $\sum_kV_k^*aV_k$ in the file `Kraus.lean`. The Choi matrix is in the file
`Choi.lean` of the folder `TauCeti/LinearAlgebra/Matrix`. That a map with a positive Choi matrix is a sum of maps
$a\mapsto V_k^*aV_k$ was not found in either library.
