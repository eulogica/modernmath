---
description: "A reproducing kernel Hilbert space is a Hilbert space of functions on which every evaluation at a point is continuous. Its kernel recovers each function."
---

(sec-reproducing-kernels)=
# Reproducing kernel Hilbert spaces

A reproducing kernel Hilbert space is a Hilbert space of functions on a set $X$, with values
in a Hilbert space $V$, on which every evaluation $f\mapsto f(x)$ is continuous
({prf:ref}`def-reproducing-kernel-hilbert-space`). The adjoints of the evaluations are
its kernel functions, and the operators $K(x,y)$ on $V$ that they define form its
reproducing kernel ({prf:ref}`def-rkhs-kernel`), which gives back every element of the
space through the inner product ({prf:ref}`prop-rkhs-reproducing`); the Hilbert sum
$\ell^2(X,V)$ is an example, with the kernel $K(x,y)=0$ for $x\neq y$ and $K(x,x)$ the
identity ({prf:ref}`ex-rkhs-ell2`). The kernel bounds the values of the functions and
controls uniform convergence and continuity ({prf:ref}`prop-rkhs-kernel-norms`
and {prf:ref}`prop-rkhs-uniform-convergence` and {prf:ref}`thm-rkhs-continuous-kernel`). The
kernel functions span a dense subspace ({prf:ref}`prop-rkhs-kernel-functions-dense`),
and a minimiser of a regularised problem that sees a function only through its values at
given points lies in the closed span of the kernel functions at these points, the
representer theorem ({prf:ref}`thm-representer`). The reproducing kernel of a
reproducing kernel Hilbert space is positive semidefinite
({prf:ref}`def-positive-semidefinite-kernel`,
{prf:ref}`prop-positive-semidefinite-kernel-forms`, and
{prf:ref}`thm-rkhs-kernel`); it determines the space
({prf:ref}`prop-rkhs-same-kernel`), and every positive semidefinite kernel is the
reproducing kernel of a reproducing kernel Hilbert space, the theorem known as the
Moore–Aronszajn theorem ({prf:ref}`thm-moore-aronszajn`). The page ends with the
kernels of closed subspaces ({prf:ref}`prop-rkhs-closed-subspace`), the kernels of
rank one and the bound they give for the norm of an element
({prf:ref}`def-rank-one-kernel` and {prf:ref}`prop-rank-one-kernel`), and the
sum of two reproducing kernel Hilbert spaces, whose kernel is the sum of their kernels
({prf:ref}`def-rkhs-sum`, {prf:ref}`thm-rkhs-sum`, and
{prf:ref}`cor-rkhs-kernel-sum`).

The conventions of the area hold ([](#sec-about-functional-analysis)): the scalar
field $\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$, $B(V,H)$ is the space of bounded linear
maps from $V$ to $H$ with the operator norm, and $B(V)=B(V,V)$. Inner products are linear
in the first variable ({prf:ref}`def-hilbert-space`), and for Hilbert spaces $H$ and
$V$ and $T\in B(H,V)$, the Hilbert adjoint $T^*\in B(V,H)$ is the operator with
$\langle Tf,v\rangle=\langle f,T^*v\rangle$ ({prf:ref}`def-hilbert-adjoint`). For a
set $X$ and a vector space $V$, $V^X$ is the vector space of all functions $X\to V$, with
the pointwise operations. Kernels are vector-valued: the functions take values in a Hilbert
space $V$ and the kernel in $B(V)$; for $V=\mathbb{F}$ one recovers scalar kernels
$K\colon X\times X\to\mathbb{F}$.

(sec-reproducing-property)=
## The reproducing property

:::{prf:definition} Reproducing kernel Hilbert space
:label: def-reproducing-kernel-hilbert-space

Let $X$ be a set and $V$ a Hilbert space over $\mathbb{F}$. A *reproducing kernel
Hilbert space* on $X$ with values in $V$ is a Hilbert space $H$ over $\mathbb{F}$ together
with an injective linear map $H\to V^X$ such that, for every $x\in X$, the
*evaluation* $\operatorname{ev}_x\colon H\to V$, which sends $f\in H$ to the value
$f(x)$ at $x$ of the function that the map assigns to $f$, is continuous, that is,
$\operatorname{ev}_x\in B(H,V)$. Each $f\in H$ is identified with its function: thus
$(f+g)(x)=f(x)+g(x)$ and $(\lambda f)(x)=\lambda f(x)$, and $f=g$ as soon as $f(x)=g(x)$
for all $x\in X$. Equivalently, a reproducing kernel Hilbert space on $X$ with values in
$V$ is a linear subspace of $V^X$ with an inner product for which it is a Hilbert space and
every evaluation is continuous. When $V=\mathbb{F}$ the space is *scalar-valued*.
:::

:::{prf:definition} Kernel functions and reproducing kernel
:label: def-rkhs-kernel

Let $H$ be a reproducing kernel Hilbert space on a set $X$ with values in a Hilbert space
$V$. For $x\in X$, the *kernel function* of $H$ at $x$ is the Hilbert adjoint
$k_x=\operatorname{ev}_x^*\in B(V,H)$ of the evaluation at $x$
({prf:ref}`def-hilbert-adjoint`); thus $k_x$ is the operator with
$\langle f,k_xv\rangle=\langle f(x),v\rangle$ for all $f\in H$ and $v\in V$. The
*reproducing kernel* of $H$ is the function $K_H\colon X\times X\to B(V)$,
$$
K_H(x,y)=k_x^*k_y=\operatorname{ev}_x\operatorname{ev}_y^*,
$$
where $k_x^*=\operatorname{ev}_x^{**}=\operatorname{ev}_x$
({prf:ref}`prop-hilbert-adjoint`). When several spaces occur, the kernel functions
of $H$ are written $k^H_x$. In the scalar-valued case an operator $T\in B(\mathbb{F},H)$ is
determined by the vector $T1$, and $k_x$ is identified with the vector $k_x1\in H$: then
$f(x)=\langle f,k_x\rangle$ for $f\in H$, and $K_H(x,y)\in B(\mathbb{F})=\mathbb{F}$ is the
number $\langle k_y,k_x\rangle$, the value at $x$ of the function $k_y$.
:::

:::{prf:proposition} Reproducing property
:label: prop-rkhs-reproducing

Let $H$ be a reproducing kernel Hilbert space on a set $X$ with values in a Hilbert space
$V$, with kernel functions $k_x$ and reproducing kernel $K_H$. For $x,y\in X$, $v,w\in V$,
and $f\in H$:

1. $\langle f,k_xv\rangle=\langle f(x),v\rangle$ and $k_x^*f=f(x)$;
1. $(k_yv)(x)=K_H(x,y)v$, so that $k_yv$ is the function $x\mapsto K_H(x,y)v$;
1. $\langle K_H(x,y)v,w\rangle=\langle k_yv,k_xw\rangle$.
:::

:::{prf:proof}
(1) The first identity is the definition of the adjoint $k_x=\operatorname{ev}_x^*$. Since
$T^{**}=T$ for every bounded operator $T$ between Hilbert spaces
({prf:ref}`prop-hilbert-adjoint`), $k_x^*=\operatorname{ev}_x$, that is,
$k_x^*f=f(x)$.
(2) By (1), $(k_yv)(x)=k_x^*(k_yv)=(k_x^*k_y)v=K_H(x,y)v$.
(3) By the definition of the adjoint of $k_x$,
$\langle K_H(x,y)v,w\rangle=\langle k_x^*k_yv,w\rangle=\langle k_yv,k_xw\rangle$.
:::

:::{prf:example} The Hilbert sum $\ell^2(X,V)$
:label: ex-rkhs-ell2

Let $X$ be a set and $V$ a Hilbert space, and let $\ell^2(X,V)$ be the Hilbert sum of the
family $(V)_{x\in X}$ ({prf:ref}`def-hilbert-sum`): the space of functions
$f\colon X\to V$ with $\sum_{x\in X}\|f(x)\|^2<\infty$, with the inner product
$\langle f,g\rangle=\sum_{x\in X}\langle f(x),g(x)\rangle$. It is a Hilbert space
({prf:ref}`prop-hilbert-sum`), and with the inclusion
$\ell^2(X,V)\subseteq V^X$ it is a reproducing kernel Hilbert space on $X$ with values in
$V$, since $\|f(x)\|\leq\|f\|$. For $x\in X$ and $v\in V$, let $\delta_xv$ be the function
equal to $v$ at $x$ and to $0$ elsewhere. It lies in $\ell^2(X,V)$ and
$\langle f,\delta_xv\rangle=\langle f(x),v\rangle$ for every $f$, so $k_xv=\delta_xv$
({prf:ref}`def-rkhs-kernel`). By {prf:ref}`prop-rkhs-reproducing`(2),
$K(y,x)v=(\delta_xv)(y)$: the reproducing kernel is given by $K(x,x)=I$, the identity
operator of $V$, and $K(x,y)=0$ for $x\neq y$. For $V=\mathbb{F}$ this is the space
$\ell^2(X)$ of {prf:ref}`ex-sequence-spaces`, with the kernel $K(x,x)=1$ and $K(x,y)=0$
for $x\neq y$.
:::

(sec-representer-theorem)=
## Convergence, continuity, and the representer theorem

:::{prf:proposition} Norms of kernels
:label: prop-rkhs-kernel-norms

Let $H$ be a reproducing kernel Hilbert space on a set $X$ with values in a Hilbert space
$V$, with kernel functions $k_x$ and reproducing kernel $K_H$. For $x,y\in X$ and $f\in H$:

1. $\|K_H(x,x)\|=\|k_x\|^2$, that is, $\|k_x\|=\|K_H(x,x)\|^{1/2}$;
1. $\|k_x-k_y\|^2=\|K_H(x,x)-K_H(y,x)-K_H(x,y)+K_H(y,y)\|$;
1. $\|K_H(x,y)\|\leq\|K_H(x,x)\|^{1/2}\|K_H(y,y)\|^{1/2}$, equivalently
   $\|K_H(x,y)\|^2\leq\|K_H(x,x)\|\,\|K_H(y,y)\|$;
1. $\|f(x)\|\leq\|f\|\,\|K_H(x,x)\|^{1/2}$.
:::

:::{prf:proof}
For bounded operators $S$ and $T$ that can be composed, $\|STu\|\leq\|S\|\,\|T\|\,\|u\|$
for every $u$, so $\|ST\|\leq\|S\|\,\|T\|$ ({prf:ref}`def-operator-norm`). By
{prf:ref}`prop-hilbert-adjoint`, $\|T^*\|=\|T\|$ and $\|T^*T\|=\|T\|^2$ for every
bounded operator $T$ between Hilbert spaces; and the adjoint is additive, since
$\langle(S-T)u,w\rangle=\langle u,S^*w-T^*w\rangle$.
(1) $K_H(x,x)=k_x^*k_x$, so $\|K_H(x,x)\|=\|k_x\|^2$.
(2) The norm of
$$
\begin{aligned}
(k_x-k_y)^*(k_x-k_y)&=k_x^*k_x-k_x^*k_y-k_y^*k_x+k_y^*k_y\\
&=K_H(x,x)-K_H(x,y)-K_H(y,x)+K_H(y,y)
\end{aligned}
$$
is $\|k_x-k_y\|^2$.
(3) $\|K_H(x,y)\|=\|k_x^*k_y\|\leq\|k_x^*\|\,\|k_y\|=\|k_x\|\,\|k_y\|$, which is the first
inequality by (1); squaring gives the second.
(4) By {prf:ref}`prop-rkhs-reproducing`(1), $f(x)=k_x^*f$, so
$\|f(x)\|\leq\|k_x^*\|\,\|f\|=\|k_x\|\,\|f\|$, which is the claim by (1).
:::

:::{prf:proposition} Uniform convergence
:label: prop-rkhs-uniform-convergence

Let $H$ be a reproducing kernel Hilbert space on a set $X$ with values in a Hilbert space
$V$, with kernel functions $k_x$. Let $S\subseteq X$ and $C\geq0$ with $\|k_x\|\leq C$ for
all $x\in S$, equivalently $\|K_H(x,x)\|\leq C^2$ for all $x\in S$
({prf:ref}`prop-rkhs-kernel-norms`(1)). If a net $(f_i)_{i\in I}$ in $H$ converges
in norm to $f\in H$, then $f_i\to f$ uniformly on $S$, that is,
$\sup_{x\in S}\|f_i(x)-f(x)\|\to0$. In particular, if $\|k_x\|\leq C$ for all $x\in X$,
convergence in $H$ implies uniform convergence on $X$.
:::

:::{prf:proof}
For $x\in S$, $f_i(x)-f(x)=(f_i-f)(x)$, so by {prf:ref}`prop-rkhs-kernel-norms`(1)
and (4), $\|f_i(x)-f(x)\|\leq\|f_i-f\|\,\|k_x\|\leq C\|f_i-f\|$. Hence
$\sup_{x\in S}\|f_i(x)-f(x)\|\leq C\|f_i-f\|$, which tends to $0$. The last assertion is
the case $S=X$.
:::

:::{prf:theorem} Continuous kernels
:label: thm-rkhs-continuous-kernel

Let $H$ be a reproducing kernel Hilbert space on a topological space $X$ with values in a
Hilbert space $V$, with kernel functions $k_x$ and reproducing kernel $K_H$. Give $B(V)$,
$B(V,H)$, and $B(H,V)$ their norm topologies and $X\times X$ the product topology. The
following are equivalent:

1. the map $K_H\colon X\times X\to B(V)$ is continuous;
1. the map $X\to B(V,H)$, $x\mapsto k_x$, is continuous;
1. the map $X\to B(H,V)$, $x\mapsto\operatorname{ev}_x$, is continuous.

If they hold, every $f\in H$ is a continuous function $X\to V$.
:::

:::{prf:proof}
(1)$\Rightarrow$(2) Let $x\in X$. By {prf:ref}`prop-rkhs-kernel-norms`(2),
$\|k_y-k_x\|^2=\|K_H(y,y)-K_H(x,y)-K_H(y,x)+K_H(x,x)\|$ for $y\in X$. The map
$y\mapsto K_H(y,y)-K_H(x,y)-K_H(y,x)+K_H(x,x)$ is continuous, as $K_H$ is and the maps
$y\mapsto(y,y)$, $y\mapsto(x,y)$, and $y\mapsto(y,x)$ are, and it vanishes at $y=x$. Hence
$\|k_y-k_x\|\to0$ as $y\to x$.
(2)$\Rightarrow$(3) By {prf:ref}`prop-rkhs-reproducing`(1),
$\operatorname{ev}_y=k_y^*$ for every $y$, and
$\|k_y^*-k_x^*\|=\|(k_y-k_x)^*\|=\|k_y-k_x\|$ by {prf:ref}`prop-hilbert-adjoint`
(the adjoint is additive, as $\langle(S-T)u,w\rangle=\langle u,S^*w-T^*w\rangle$).
(3)$\Rightarrow$(1) By {prf:ref}`def-rkhs-kernel`,
$K_H(x,y)=\operatorname{ev}_x\operatorname{ev}_y^*$. For $(x,y),(x',y')\in X\times X$,
$$
\operatorname{ev}_{x'}\operatorname{ev}_{y'}^*-\operatorname{ev}_x\operatorname{ev}_y^*=
(\operatorname{ev}_{x'}-\operatorname{ev}_x)\operatorname{ev}_{y'}^*+
\operatorname{ev}_x(\operatorname{ev}_{y'}-\operatorname{ev}_y)^*,
$$
so, as $\|ST\|\leq\|S\|\,\|T\|$ and $\|T^*\|=\|T\|$,
$$
\|K_H(x',y')-K_H(x,y)\|\leq\|\operatorname{ev}_{x'}-\operatorname{ev}_x\|\,
\|\operatorname{ev}_{y'}\|+\|\operatorname{ev}_x\|\,\|\operatorname{ev}_{y'}-\operatorname{ev}_y\|.
$$
As $(x',y')\to(x,y)$, $\operatorname{ev}_{x'}\to\operatorname{ev}_x$ and
$\operatorname{ev}_{y'}\to\operatorname{ev}_y$ in norm, so $\|\operatorname{ev}_{y'}\|$
stays bounded and the right side tends to $0$.
Finally, under (3),
$\|f(y)-f(x)\|=\|(\operatorname{ev}_y-\operatorname{ev}_x)f\|\leq
\|\operatorname{ev}_y-\operatorname{ev}_x\|\,\|f\|$, which tends to $0$ as $y\to x$.
:::

:::{prf:proposition} Density of the kernel functions
:label: prop-rkhs-kernel-functions-dense

Let $H$ be a reproducing kernel Hilbert space on a set $X$ with values in a Hilbert space
$V$, with kernel functions $k_x$.

1. Let $(x_i)_{i\in I}$ be a family of points of $X$ and $f\in H$ with
   $\langle f,k_{x_i}v\rangle=0$ for all $i\in I$ and $v\in V$. Then $f(x_i)=0$ for every
   $i\in I$.
1. The linear span of the elements $k_xv$, for $x\in X$ and $v\in V$, is dense in $H$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-rkhs-reproducing`(1),
$\|f(x_i)\|^2=\langle f(x_i),f(x_i)\rangle=\langle f,k_{x_i}f(x_i)\rangle=0$.
(2) Let $D$ be the span. If $f\in D^\perp$, then (1), applied to the family of all points
of $X$, gives $f(x)=0$ for every $x\in X$, so $f=0$. Thus $D^\perp=\{0\}$, and the closure
of $D$ is $D^{\perp\perp}=\{0\}^\perp=H$ ({prf:ref}`prop-orthogonal-complement`).
:::

:::{prf:theorem} Representer theorem
:label: thm-representer

Let $H$ be a reproducing kernel Hilbert space on a set $X$ with values in a Hilbert space
$V$, with kernel functions $k_x$. Let $(x_i)_{i\in I}$ be a family of points of $X$, let
$L\colon V^I\to\mathbb{R}$ be a function, let $\Omega\colon\mathbb{R}\to\mathbb{R}$ be a
function that is strictly increasing on $[0,\infty)$, and let $M$ be the closure of the
linear span of the elements $k_{x_i}v$, for $i\in I$ and $v\in V$. If $f\in H$ satisfies
$$
L\bigl((f(x_i))_{i\in I}\bigr)+\Omega(\|f\|)\leq L\bigl((p(x_i))_{i\in I}\bigr)+\Omega(\|p\|)
$$
for every $p\in H$, then $f\in M$.
:::

:::{prf:proof}
The set $M$ is a closed subspace; let $P$ be the orthogonal projection onto $M$
({prf:ref}`thm-closed-convex-projection`), so that $Pf\in M$ and $f-Pf\perp M$. In
particular $\langle f-Pf,k_{x_i}v\rangle=0$ for all $i\in I$ and $v\in V$, so
$(f-Pf)(x_i)=0$ by {prf:ref}`prop-rkhs-kernel-functions-dense`(1), that is,
$(Pf)(x_i)=f(x_i)$ for every $i$. The hypothesis for $p=Pf$ therefore gives
$\Omega(\|f\|)\leq\Omega(\|Pf\|)$. Since $\Omega$ is strictly increasing on $[0,\infty)$,
it follows that $\|f\|\leq\|Pf\|$. As $\langle Pf,f-Pf\rangle=0$, expanding the inner
product gives $\|f\|^2=\|Pf\|^2+\|f-Pf\|^2$. Hence $\|f-Pf\|=0$ and $f=Pf\in M$.
:::

(sec-moore-aronszajn)=
## Positive semidefinite kernels and the Moore–Aronszajn theorem

:::{prf:definition} Positive semidefinite kernel
:label: def-positive-semidefinite-kernel

Let $X$ be a set and $V$ a Hilbert space over $\mathbb{F}$. A *kernel* on $X$ with
values in $B(V)$ is a function $K\colon X\times X\to B(V)$. It is *Hermitian* if
$K(y,x)=K(x,y)^*$ for all $x,y\in X$, and *positive semidefinite* if it is Hermitian
and
$$
\sum_{i,j=1}^n\langle K(x_i,x_j)v_j,v_i\rangle\geq0
$$
for all $n\geq1$, $x_1,\dots,x_n\in X$, and $v_1,\dots,v_n\in V$. For a Hermitian kernel this
sum is a real number: its complex conjugate is
$\sum_{i,j}\langle v_i,K(x_i,x_j)v_j\rangle=\sum_{i,j}\langle K(x_j,x_i)v_i,v_j\rangle$, the
same sum with $i$ and $j$ exchanged. Sums of kernels and products of kernels with scalars
are taken pointwise. In the scalar case $V=\mathbb{F}$, a kernel is a function
$K\colon X\times X\to\mathbb{F}$, and it is positive semidefinite if and only if every
matrix $(K(x_i,x_j))_{i,j=1}^n$, for $x_1,\dots,x_n\in X$, is Hermitian and positive
semidefinite.
:::

:::{prf:proposition} Positive semidefiniteness
:label: prop-positive-semidefinite-kernel-forms

Let $X$ be a set, $V$ a Hilbert space, and $K$ a Hermitian kernel on $X$ with values in
$B(V)$. The following are equivalent:

1. for all $n\geq1$, $x_1,\dots,x_n\in X$, and $T_1,\dots,T_n\in B(V)$, the operator
   $A=\sum_{i,j=1}^nT_i^*K(x_i,x_j)T_j$ is positive ({prf:ref}`def-positive-operator`),
   that is, $A=A^*$ and $\langle Au,u\rangle\geq0$ for all $u\in V$;
1. $K$ is positive semidefinite;
1. for all $n\geq1$, $x_1,\dots,x_n\in X$, $v_1,\dots,v_n\in V$, and
   $c_1,\dots,c_n\in\mathbb{F}$,
   $\operatorname{Re}\sum_{i,j=1}^n\overline{c_i}c_j\langle K(x_i,x_j)v_j,v_i\rangle\geq0$.
:::

:::{prf:proof}
(1)$\Rightarrow$(2) Let $x_1,\dots,x_n\in X$ and $v_1,\dots,v_n\in V$. If $V=\{0\}$ the sum
is $0$. Otherwise choose $e\in V$ with $\|e\|=1$, and let $T_i\in B(V)$ be the operator
$T_iu=\langle u,e\rangle v_i$, which is bounded by the Cauchy–Schwarz inequality
({prf:ref}`prop-cauchy-schwarz`). Then $T_ie=v_i$, and for $A$ as in (1),
$0\leq\langle Ae,e\rangle=\sum_{i,j}\langle K(x_i,x_j)T_je,T_ie\rangle=
\sum_{i,j}\langle K(x_i,x_j)v_j,v_i\rangle$.
(2)$\Rightarrow$(3) Since
$\overline{c_i}c_j\langle K(x_i,x_j)v_j,v_i\rangle=\langle K(x_i,x_j)(c_jv_j),c_iv_i\rangle$,
the sum in (3) is the sum of {prf:ref}`def-positive-semidefinite-kernel` for the
vectors $c_1v_1,\dots,c_nv_n$, a nonnegative real number.
(3)$\Rightarrow$(1) Let $A=\sum_{i,j}T_i^*K(x_i,x_j)T_j$. By
{prf:ref}`prop-hilbert-adjoint` and as $K$ is Hermitian,
$A^*=\sum_{i,j}T_j^*K(x_i,x_j)^*T_i=\sum_{i,j}T_j^*K(x_j,x_i)T_i=A$ (the adjoint is
additive, as $\langle(S+T)u,w\rangle=\langle u,S^*w+T^*w\rangle$). For $u\in V$,
$\langle Au,u\rangle=\sum_{i,j}\langle K(x_i,x_j)T_ju,T_iu\rangle$, which is real since
$A=A^*$, and nonnegative by (3) for the vectors $v_i=T_iu$ and the scalars $c_i=1$.
:::

:::{prf:theorem} The kernel of a reproducing kernel Hilbert space
:label: thm-rkhs-kernel

The reproducing kernel $K_H$ of a reproducing kernel Hilbert space $H$ on a set $X$ with
values in a Hilbert space $V$ is positive semidefinite.
:::

:::{prf:proof}
Let $k_x$ be the kernel functions of $H$. By {prf:ref}`prop-hilbert-adjoint`,
$K_H(y,x)^*=(k_y^*k_x)^*=k_x^*k_y^{**}=k_x^*k_y=K_H(x,y)$, so $K_H$ is Hermitian. For
$x_1,\dots,x_n\in X$ and $v_1,\dots,v_n\in V$, {prf:ref}`prop-rkhs-reproducing`(3)
gives
$$
\sum_{i,j=1}^n\langle K_H(x_i,x_j)v_j,v_i\rangle=\sum_{i,j=1}^n\langle k_{x_j}v_j,k_{x_i}v_i\rangle=
\Bigl\|\sum_{j=1}^nk_{x_j}v_j\Bigr\|^2\geq0.
$$
:::

:::{prf:proposition} A kernel determines its space
:label: prop-rkhs-same-kernel

Let $H$ and $H'$ be reproducing kernel Hilbert spaces on a set $X$ with values in a Hilbert
space $V$, with the same reproducing kernel, $K_H=K_{H'}$. There is a unique linear isometry
$U$ of $H$ onto $H'$ with $(Uf)(x)=f(x)$ for all $f\in H$ and $x\in X$, and
$Uk^H_xv=k^{H'}_xv$ for all $x\in X$ and $v\in V$. Thus $H$ and $H'$ consist of the same
functions, with the same norm.
:::

:::{prf:proof}
Write $K=K_H=K_{H'}$. The isometry $U$ is unique, as an element of $H'$ is determined by its
function. By {prf:ref}`prop-rkhs-reproducing`(2), for $y\in X$ and $w\in V$ the
elements $k^H_yw$ of $H$ and $k^{H'}_yw$ of $H'$ are the same function $x\mapsto K(x,y)w$.
Let $D\subseteq H$ and $D'\subseteq H'$ be the linear spans of these elements; the function
of $\sum_jk^H_{y_j}w_j$ is that of $\sum_jk^{H'}_{y_j}w_j$, so $D$ and $D'$ consist of the
same functions. Let $U_0\colon D\to D'$ send $g$ to the element of $D'$ with the same
function; it is linear and bijective. By {prf:ref}`prop-rkhs-reproducing`(3), for
$g=\sum_jk^H_{y_j}w_j$ and $h=\sum_ik^H_{x_i}v_i$,
$$
\langle g,h\rangle=\sum_{i,j}\langle k^H_{y_j}w_j,k^H_{x_i}v_i\rangle=
\sum_{i,j}\langle K(x_i,y_j)w_j,v_i\rangle=\langle U_0g,U_0h\rangle,
$$
so $U_0$ preserves inner products and norms.

Let $f\in H$. By {prf:ref}`prop-rkhs-kernel-functions-dense`(2) there are
$g_n\in D$ with $g_n\to f$. Since $\|U_0g_n-U_0g_m\|=\|g_n-g_m\|$, the sequence $(U_0g_n)$
is Cauchy in $H'$ and converges to some $f'\in H'$. The evaluations are continuous on $H$ and
on $H'$, so $f'(x)=\lim_n(U_0g_n)(x)=\lim_ng_n(x)=f(x)$ for every $x\in X$, and
$\|f'\|=\lim_n\|U_0g_n\|=\lim_n\|g_n\|=\|f\|$. Thus the function of every $f\in H$ is the
function of an element $Uf=f'$ of $H'$, with $\|Uf\|=\|f\|$. The map $U$ is linear, as
$U(af+bg)$ and $aUf+bUg$ have the same function $af+bg$. Exchanging $H$ and $H'$ shows that
the function of every element of $H'$ is that of an element of $H$, so $U$ is onto.
Finally $Uk^H_xv=k^{H'}_xv$, as both have the function $y\mapsto K(y,x)v$.
:::

:::{prf:theorem} Moore–Aronszajn theorem
:label: thm-moore-aronszajn

Let $X$ be a set, $V$ a Hilbert space over $\mathbb{F}$, and $K$ a positive semidefinite
kernel on $X$ with values in $B(V)$. There is a reproducing kernel Hilbert space $H(K)$ on
$X$ with values in $V$ whose reproducing kernel is $K$. It is unique: every reproducing
kernel Hilbert space on $X$ with values in $V$ whose reproducing kernel is $K$ is mapped onto
$H(K)$ by a linear isometry that preserves functions
({prf:ref}`prop-rkhs-same-kernel`). The kernel functions of $H(K)$ are given by
$k_xv=K(\cdot,x)v$, the function $y\mapsto K(y,x)v$; they span a dense subspace of $H(K)$,
and $\langle K(\cdot,y)w,K(\cdot,x)v\rangle=\langle K(x,y)w,v\rangle$ for $x,y\in X$ and
$v,w\in V$.
:::

:::{prf:proof}
*A space of functions with an inner product.* For $x\in X$ and $v\in V$ let
$g_{x,v}\in V^X$ be the function $y\mapsto K(y,x)v$, and let $H_0\subseteq V^X$ be the
linear span of these functions. As $cg_{x,v}=g_{x,cv}$, every element of $H_0$ is a finite
sum of functions $g_{x,v}$. For $f=\sum_{i=1}^mg_{x_i,v_i}$ and $g=\sum_{j=1}^ng_{y_j,w_j}$
in $H_0$, the Hermitian property of $K$ gives
$$
\begin{aligned}
\sum_{j=1}^n\langle f(y_j),w_j\rangle
&=\sum_{i=1}^m\sum_{j=1}^n\langle K(y_j,x_i)v_i,w_j\rangle\\
&=\sum_{i=1}^m\sum_{j=1}^n\langle v_i,K(x_i,y_j)w_j\rangle=\sum_{i=1}^m\langle v_i,g(x_i)\rangle.
\end{aligned}
$$
The left side depends only on the function $f$ and on the chosen sum for $g$, the right side
only on the chosen sum for $f$ and on the function $g$. So, given two sums for $f$ and two
for $g$, changing first the sum for $g$ (which leaves the right side unchanged) and then the
sum for $f$ (which leaves the left side unchanged) does not change the value: the common
value, written $\langle f,g\rangle_0$, depends only on $f$ and $g$. The left side is linear
in $f$, and the complex conjugate of the right side is $\sum_i\langle g(x_i),v_i\rangle$,
which is $\langle g,f\rangle_0$ by the left side with $f$ and $g$ exchanged. With $g=f$, the
left side is $\sum_{i,j}\langle K(x_j,x_i)v_i,v_j\rangle\geq0$, as $K$ is positive
semidefinite. With $g=g_{y,w}$ it gives the reproducing identity
$$
\langle f,g_{y,w}\rangle_0=\langle f(y),w\rangle\qquad(f\in H_0,\ y\in X,\ w\in V),
$$
and in particular
$\langle g_{x,v},g_{x,v}\rangle_0=\langle K(x,x)v,v\rangle\leq\|K(x,x)\|\,\|v\|^2$, by the
Cauchy–Schwarz inequality in $V$ ({prf:ref}`prop-cauchy-schwarz`). Suppose that
$\langle f,f\rangle_0=0$, let $y\in X$, $w\in V$, $a=\langle f,g_{y,w}\rangle_0$, and $s>0$.
Then
$$
0\leq\langle f-sag_{y,w},f-sag_{y,w}\rangle_0=s^2|a|^2\langle g_{y,w},g_{y,w}\rangle_0-2s|a|^2;
$$
dividing by $s$ and letting $s\to0$ gives $a=0$, that is, $\langle f(y),w\rangle=0$ by the
reproducing identity. As $y$ and $w$ are arbitrary, $f=0$. So $\langle\cdot,\cdot\rangle_0$
is an inner product on
$H_0$; write $\|\cdot\|_0$ for its norm.

*A completion of $H_0$.* For $h\in H_0$ let $\iota(h)\in H_0^{**}=B(H_0^*,\mathbb{F})$
be the functional $\varphi\mapsto\varphi(h)$. The map $\iota$ is linear and
$\|\iota(h)\|\leq\|h\|_0$; for $h\neq0$ the functional
$\varphi=\langle\cdot,h\rangle_0/\|h\|_0$ has norm at most $1$, by
{prf:ref}`prop-cauchy-schwarz`, and $\varphi(h)=\|h\|_0$, so
$\|\iota(h)\|=\|h\|_0$. The space $H_0^{**}$ is a Banach space
({prf:ref}`prop-operator-space-complete`), so the closure $\widehat H$ of
$\iota(H_0)$ in it is a Banach space ({prf:ref}`def-normed-space`). The norm of $H_0$
satisfies the parallelogram law ({prf:ref}`prop-parallelogram-law`), hence so does the
norm of $\iota(H_0)$, and, as both sides of the law are continuous, so does the norm of
$\widehat H$. By {prf:ref}`thm-jordan-von-neumann` the norm of $\widehat H$ comes from an
inner product, so $\widehat H$ is a Hilbert space in which $\iota(H_0)$ is dense; and $\iota$
preserves inner products, since in $H_0$ and in $\widehat H$ the inner product is given by
the norm through the polarization identities ({prf:ref}`prop-polarization`).

*The elements of $\widehat H$ as functions.* Let $h\in\widehat H$ and $x\in X$. The map
$v\mapsto\langle\iota(g_{x,v}),h\rangle$ is linear, as $v\mapsto g_{x,v}$ is, and bounded,
since $|\langle\iota(g_{x,v}),h\rangle|\leq\|g_{x,v}\|_0\,\|h\|\leq
\|K(x,x)\|^{1/2}\|v\|\,\|h\|$ by {prf:ref}`prop-cauchy-schwarz`. By
{prf:ref}`thm-riesz-frechet` there is a unique $\hat h(x)\in V$ with
$\langle\iota(g_{x,v}),h\rangle=\langle v,\hat h(x)\rangle$ for all $v\in V$, that is,
with the defining identity
$$
\langle h,\iota(g_{x,v})\rangle=\langle\hat h(x),v\rangle\qquad(v\in V).
$$
By this uniqueness, and as the left side of the defining identity is linear in $h$,
$\hat h(x)$ depends linearly on $h$; and the defining identity with $v=\hat h(x)$ gives
$\|\hat h(x)\|^2\leq\|h\|\,\|K(x,x)\|^{1/2}\|\hat h(x)\|$, so
$\|\hat h(x)\|\leq\|K(x,x)\|^{1/2}\|h\|$. Thus $h\mapsto\hat h$ is a linear map
$\widehat H\to V^X$ whose evaluations are bounded. It is injective: if $\hat h=0$, then by
the defining identity $h$ is orthogonal to every $\iota(g_{x,v})$, hence to $\iota(H_0)$,
and choosing $h_n\in\iota(H_0)$ with $h_n\to h$ gives
$\|h\|^2=\lim_n\langle h,h_n\rangle=0$, as
$|\langle h,h\rangle-\langle h,h_n\rangle|\leq\|h\|\,\|h-h_n\|$. So $\widehat H$, with
the map $h\mapsto\hat h$, is a reproducing kernel Hilbert space on $X$ with values in $V$
({prf:ref}`def-reproducing-kernel-hilbert-space`); call it $H(K)$. For $f\in H_0$, the
defining identity and the reproducing identity in $H_0$ give
$\langle\widehat{\iota(f)}(x),v\rangle=\langle\iota(f),\iota(g_{x,v})\rangle=
\langle f,g_{x,v}\rangle_0=\langle f(x),v\rangle$ for all $v$, so the function of
$\iota(f)$ is $f$.

*The kernel of $H(K)$.* By the defining identity, the kernel function $k_x$ of $H(K)$
at $x$ is the operator $v\mapsto\iota(g_{x,v})$ ({prf:ref}`def-rkhs-kernel`), and the
function of
$\iota(g_{x,v})$ is $g_{x,v}=K(\cdot,x)v$. By {prf:ref}`prop-rkhs-reproducing`(2),
the reproducing kernel of $H(K)$ is given by $K_{H(K)}(y,x)v=(k_xv)(y)=K(y,x)v$, so
$K_{H(K)}=K$. The uniqueness is {prf:ref}`prop-rkhs-same-kernel`. The kernel
functions span a dense subspace by {prf:ref}`prop-rkhs-kernel-functions-dense`(2),
and $\langle k_yw,k_xv\rangle=\langle K(x,y)w,v\rangle$ by
{prf:ref}`prop-rkhs-reproducing`(3).
:::

(sec-rkhs-subspaces-sums)=
## Subspaces, rank-one kernels, and sums

:::{prf:proposition} Closed subspaces
:label: prop-rkhs-closed-subspace

Let $H$ be a reproducing kernel Hilbert space on a set $X$ with values in a Hilbert space
$V$, and let $M\subseteq H$ be a closed subspace, with orthogonal projection $P_M$
({prf:ref}`thm-closed-convex-projection`).

1. The space $M$, with the restriction of the map $H\to V^X$, is a reproducing kernel
   Hilbert space on $X$ with values in $V$.
1. Its kernel functions are given by $k^M_xv=P_Mk^H_xv$ for $x\in X$ and $v\in V$.
1. Its reproducing kernel is given by $K_M(x,y)=(k^H_x)^*P_Mk^H_y$ for $x,y\in X$.
1. The orthogonal complement $M^\perp$ is a closed subspace, and $K_{M^\perp}=K_H-K_M$.
:::

:::{prf:proof}
(1) $M$ is a Hilbert space, as a closed subspace of a Hilbert space
({prf:ref}`ex-hilbert-spaces`); the restriction of an injective linear map is injective,
and the evaluations restricted to $M$ are continuous.
(2) For $f\in M$, $P_Mf=f$ by the characterisation of
{prf:ref}`thm-closed-convex-projection`, and $P_M$ is self-adjoint
({prf:ref}`prop-orthogonal-projection`), so by
{prf:ref}`prop-rkhs-reproducing`(1),
$\langle f,P_Mk^H_xv\rangle=\langle P_Mf,k^H_xv\rangle=\langle f,k^H_xv\rangle=
\langle f(x),v\rangle$. As $P_Mk^H_xv\in M$, it is $k^M_xv$
({prf:ref}`def-rkhs-kernel`).
(3) By {prf:ref}`prop-rkhs-reproducing`(2) and (1), for $M$ and for $H$,
$K_M(x,y)v=(k^M_yv)(x)=(P_Mk^H_yv)(x)=(k^H_x)^*P_Mk^H_yv$.
(4) The set $M^\perp=\{u:\langle u,m\rangle=0\text{ for all }m\in M\}$
({prf:ref}`def-orthonormal-basis`) is a closed subspace, as the inner product is
continuous. For $u\in H$, $u-P_Mu\in M^\perp$, and $u-(u-P_Mu)=P_Mu\in M$ is orthogonal to
$M^\perp$, so $P_{M^\perp}u=u-P_Mu$ by {prf:ref}`thm-closed-convex-projection`. By (3),
for $M$ and for $M^\perp$,
$K_M(x,y)+K_{M^\perp}(x,y)=(k^H_x)^*(P_M+P_{M^\perp})k^H_y=(k^H_x)^*k^H_y=K_H(x,y)$.
:::

:::{prf:definition} Kernel of rank one
:label: def-rank-one-kernel

Let $X$ be a set, $V$ a Hilbert space, and $\varphi\colon X\to V$ a function. The kernel
$K_\varphi$ on $X$ with values in $B(V)$ is given by
$K_\varphi(x,y)v=\langle v,\varphi(y)\rangle\varphi(x)$ for $x,y\in X$ and $v\in V$; each
operator $K_\varphi(x,y)$ is bounded, with norm at most $\|\varphi(x)\|\,\|\varphi(y)\|$ by
the Cauchy–Schwarz inequality ({prf:ref}`prop-cauchy-schwarz`), and has rank at most
one.
:::

:::{prf:proposition} Kernels of rank one
:label: prop-rank-one-kernel

1. Let $X$ be a set, $V$ a Hilbert space, and $\varphi\colon X\to V$ a function. The
   kernel $K_\varphi$ is positive semidefinite.
1. Let $H$ be a reproducing kernel Hilbert space on a set $X$ with values in a Hilbert
   space $V$, and $f\in H$ with $f\neq0$. The one-dimensional subspace $\mathbb{F}f$ of $H$
   is closed, and its reproducing kernel, as a reproducing kernel Hilbert space
   ({prf:ref}`prop-rkhs-closed-subspace`), is $\|f\|^{-2}K_f$.
1. Let $H$ be a reproducing kernel Hilbert space on a set $X$ with values in a Hilbert
   space $V$, and $f\in H$. The kernel $\|f\|^2K_H-K_f$ is positive semidefinite.
:::

:::{prf:proof}
(1) For $x,y\in X$ and $v,w\in V$,
$\langle K_\varphi(x,y)v,w\rangle=\langle v,\varphi(y)\rangle\langle\varphi(x),w\rangle=
\langle v,K_\varphi(y,x)w\rangle$, so $K_\varphi(x,y)^*=K_\varphi(y,x)$. For
$x_1,\dots,x_n\in X$ and $v_1,\dots,v_n\in V$, with
$c=\sum_j\langle v_j,\varphi(x_j)\rangle$,
$$
\sum_{i,j=1}^n\langle K_\varphi(x_i,x_j)v_j,v_i\rangle=
\sum_{i,j=1}^n\langle v_j,\varphi(x_j)\rangle\langle\varphi(x_i),v_i\rangle=
c\overline{c}=|c|^2\geq0.
$$
(2) Let $M=\mathbb{F}f$. If $a_nf\to u$ in $H$, then
$a_n=\langle a_nf,f\rangle/\|f\|^2\to\langle u,f\rangle/\|f\|^2=a$ and $u=af$; so $M$ is
closed. Its orthogonal projection is $P_Mu=\|f\|^{-2}\langle u,f\rangle f$, since this lies
in $M$ and $u-P_Mu\perp f$ ({prf:ref}`thm-closed-convex-projection`). By
{prf:ref}`prop-rkhs-closed-subspace`(3) and {prf:ref}`prop-rkhs-reproducing`(1),
$$
K_M(x,y)v=k_x^*P_Mk_yv=\|f\|^{-2}\langle k_yv,f\rangle\,k_x^*f=
\|f\|^{-2}\langle v,f(y)\rangle f(x),
$$
as $\langle k_yv,f\rangle=\overline{\langle f,k_yv\rangle}=\overline{\langle f(y),v\rangle}=
\langle v,f(y)\rangle$.
(3) If $f=0$ the kernel is $0$, which is positive semidefinite. Otherwise let
$M=\mathbb{F}f$. By
{prf:ref}`prop-rkhs-closed-subspace`(4) and (2),
$\|f\|^2K_H-K_f=\|f\|^2(K_H-K_M)=\|f\|^2K_{M^\perp}$. The kernel $K_{M^\perp}$ of the
reproducing kernel Hilbert space $M^\perp$ ({prf:ref}`prop-rkhs-closed-subspace`(1)
and (4)) is positive semidefinite by {prf:ref}`thm-rkhs-kernel`, and so is its product
with the nonnegative number $\|f\|^2$.
:::

:::{prf:definition} Sum of two reproducing kernel Hilbert spaces
:label: def-rkhs-sum

Let $H$ and $H'$ be reproducing kernel Hilbert spaces on a set $X$ with values in a Hilbert
space $V$, and let $H\oplus_2H'$ be their Hilbert sum ({prf:ref}`def-hilbert-sum`),
with the inner product $\langle(f,g),(f',g')\rangle=\langle f,f'\rangle+\langle g,g'\rangle$.
Let $\Gamma\colon H\oplus_2H'\to V^X$ be the linear map $\Gamma(f,g)=f+g$, the sum of the
functions, and $N=\ker\Gamma=\{(f,g):f(x)+g(x)=0\text{ for all }x\in X\}$. The subspace $N$
is closed, as the intersection over $x\in X$ of the kernels of the bounded linear maps
$(f,g)\mapsto f(x)+g(x)$. The *sum* $H+H'$ is the quotient space $(H\oplus_2H')/N$ with
the quotient norm ({prf:ref}`prop-quotient-space`), together with the linear map
$(H\oplus_2H')/N\to V^X$, $(f,g)+N\mapsto f+g$, which is well defined and injective because
$N=\ker\Gamma$.
:::

:::{prf:theorem} Sum of reproducing kernel Hilbert spaces
:label: thm-rkhs-sum

Let $H$ and $H'$ be reproducing kernel Hilbert spaces on a set $X$ with values in a Hilbert
space $V$, with $N$ and $H+H'$ as in {prf:ref}`def-rkhs-sum`, and let
$Q\colon H\oplus_2H'\to H+H'$ be the quotient map.

1. The restriction of $Q$ to $N^\perp$ is a linear isometry of $N^\perp$ onto $H+H'$;
   its inverse $\Pi\colon H+H'\to H\oplus_2H'$ is a linear isometry onto $N^\perp$ with
   $Q\Pi c=c$ for every $c\in H+H'$. The quotient norm of $H+H'$ comes from the inner product
   $\langle c,c'\rangle=\langle\Pi c,\Pi c'\rangle$, for which $H+H'$ is a reproducing kernel
   Hilbert space on $X$ with values in $V$.
1. For every $f\in H+H'$ there are $f_1\in H$ and $f_2\in H'$ with $f=f_1+f_2$ and
   $\|f\|^2=\|f_1\|^2+\|f_2\|^2$, namely $(f_1,f_2)=\Pi f$; and
   $\|f\|^2\leq\|g_1\|^2+\|g_2\|^2$ whenever $f=g_1+g_2$ with $g_1\in H$ and $g_2\in H'$.
1. For $x\in X$ and $v\in V$, the pair $(k^H_xv,k^{H'}_xv)$ lies in $N^\perp$, the kernel
   function of $H+H'$ is given by $k^{H+H'}_xv=Q(k^H_xv,k^{H'}_xv)$, so that
   $\Pi k^{H+H'}_xv=(k^H_xv,k^{H'}_xv)$, and
   $\|k^{H+H'}_xv\|^2=\|k^H_xv\|^2+\|k^{H'}_xv\|^2$.
1. $K_{H+H'}=K_H+K_{H'}$.
:::

:::{prf:proof}
Write $E=H\oplus_2H'$, a Hilbert space ({prf:ref}`prop-hilbert-sum`).
(1) As $N$ is closed, $E=N\oplus N^\perp$ ({prf:ref}`prop-orthogonal-complement`):
every $e\in E$ is $e=n+z$ with $n\in N$ and $z\in N^\perp$, and then $Qe=Qz$, so $Q$ maps
$N^\perp$ onto $E/N$. For $z\in N^\perp$ and $n\in N$,
$\|z-n\|^2=\|z\|^2+\|n\|^2\geq\|z\|^2$, so the quotient norm of $Qz$ is
$\inf_{n\in N}\|z-n\|=\|z\|$ ({prf:ref}`prop-quotient-space`). Hence the restriction
of $Q$ to $N^\perp$ is a linear isometry onto $E/N$, injective as it preserves norms, and its
inverse $\Pi$ is a linear isometry onto $N^\perp$ ({prf:ref}`def-equivalent-norms`)
with $Q\Pi c=c$. The form $\langle c,c'\rangle=\langle\Pi c,\Pi c'\rangle$ is an inner
product, as $\Pi$ is linear and injective, and its norm is $\|\Pi c\|=\|c\|$; the space
$E/N$ is complete ({prf:ref}`prop-quotient-space`), hence a Hilbert space. Its map to
$V^X$ is injective ({prf:ref}`def-rkhs-sum`), and if $\Pi c=(f,g)$, the function of
$c=Q(f,g)$ is $f+g$, so
$\|c(x)\|\leq\|\operatorname{ev}_x\|\,\|f\|+\|\operatorname{ev}'_x\|\,\|g\|\leq
(\|\operatorname{ev}_x\|+\|\operatorname{ev}'_x\|)\|c\|$, where $\operatorname{ev}_x$ and
$\operatorname{ev}'_x$ are the evaluations of $H$ and $H'$ at $x$, since $\|f\|$ and $\|g\|$
are at most $\|\Pi c\|=\|c\|$. So the evaluations of $H+H'$ are continuous, and $H+H'$ is a
reproducing kernel Hilbert space.
(2) Let $(f_1,f_2)=\Pi f$. As $Q\Pi f=f$, the function of $f$ is $f_1+f_2$, and
$\|f\|^2=\|\Pi f\|^2=\|f_1\|^2+\|f_2\|^2$. If also $f=g_1+g_2$, then
$(g_1,g_2)-(f_1,f_2)\in N$, so $Q(g_1,g_2)=f$, and $\|f\|\leq\|(g_1,g_2)\|$ by the definition
of the quotient norm, that is, $\|f\|^2\leq\|g_1\|^2+\|g_2\|^2$.
(3) Let $z=(k^H_xv,k^{H'}_xv)$. For $(f,g)\in N$, {prf:ref}`prop-rkhs-reproducing`(1)
gives $\langle(f,g),z\rangle=\langle f(x),v\rangle+\langle g(x),v\rangle=
\langle f(x)+g(x),v\rangle=0$, so $z\in N^\perp$ and $\Pi Qz=z$. For $c\in H+H'$ with
$\Pi c=(f,g)$, $\langle c,Qz\rangle=\langle\Pi c,z\rangle=\langle f(x)+g(x),v\rangle=
\langle c(x),v\rangle$. Hence $Qz=k^{H+H'}_xv$ ({prf:ref}`def-rkhs-kernel`),
$\Pi k^{H+H'}_xv=z$, and $\|k^{H+H'}_xv\|^2=\|z\|^2=\|k^H_xv\|^2+\|k^{H'}_xv\|^2$.
(4) By {prf:ref}`prop-rkhs-reproducing`(2) and item (3) above,
$K_{H+H'}(y,x)v=(k^{H+H'}_xv)(y)=(k^H_xv)(y)+(k^{H'}_xv)(y)=K_H(y,x)v+K_{H'}(y,x)v$ for
$x,y\in X$ and $v\in V$.
:::

:::{prf:corollary} Sum of kernels
:label: cor-rkhs-kernel-sum

Let $X$ be a set, $V$ a Hilbert space, and $K$, $K'$ positive semidefinite kernels on $X$
with values in $B(V)$. The kernel $K+K'$ is positive semidefinite, and there is a linear
isometry of $H(K+K')$ onto $H(K)+H(K')$ that preserves functions. Hence a function
$f\colon X\to V$ lies in $H(K+K')$ if and only if $f=f_1+f_2$ with $f_1\in H(K)$ and
$f_2\in H(K')$, and then
$$
\|f\|^2=\min\bigl\{\|f_1\|^2+\|f_2\|^2:f=f_1+f_2,\ f_1\in H(K),\ f_2\in H(K')\bigr\}.
$$
:::

:::{prf:proof}
For $x,y\in X$, $(K+K')(y,x)=K(x,y)^*+K'(x,y)^*=(K+K')(x,y)^*$, and every sum
$\sum_{i,j}\langle(K+K')(x_i,x_j)v_j,v_i\rangle$ is the sum of the corresponding sums for $K$
and $K'$, so $K+K'$ is positive semidefinite. By {prf:ref}`thm-rkhs-sum`(4) the reproducing
kernel of $H(K)+H(K')$ is $K+K'$, and {prf:ref}`prop-rkhs-same-kernel` gives a linear
isometry of $H(K+K')$ onto $H(K)+H(K')$ that preserves functions. The elements of
$H(K)+H(K')$ are the functions $f_1+f_2$ with $f_1\in H(K)$ and $f_2\in H(K')$
({prf:ref}`def-rkhs-sum`), and {prf:ref}`thm-rkhs-sum`(2) gives the formula for the
norm, the minimum being attained.
:::

% history

The early history of reproducing kernels is told in the introduction of a paper of Aronszajn of
1950 (pp. 338–342 of {cite}`Aronszajn1950`), which the first two paragraphs follow. It
distinguishes two lines of work. The first starts from a kernel. Mercer found in 1909 that the
inequalities of {prf:ref}`def-positive-semidefinite-kernel` single out the kernels of the
positive definite integral operators among the continuous kernels. In the second and third
decades of the century Moore studied kernels with this property on an abstract set, under the
name of positive Hermitian matrices, and proved that each of them belongs to a class of
functions that forms a Hilbert space in which the kernel has the reproducing property. Bochner's
positive definite functions, introduced for the theory of Fourier transforms, belong to the same
line.

The second line starts from a class of functions. Zaremba, in the first decade of the century,
was the first to introduce, in a particular case, the kernel of a class of functions and to
state its reproducing property, in work on boundary value problems for harmonic and biharmonic
functions. In the third decade Bergman introduced the kernels of classes of harmonic and of
analytic functions, under the name of kernel functions. Aronszajn based a general theory on the
reproducing property, in a paper written in 1942 and 1943 and in the one of 1950, and stressed
that a reproducing kernel always satisfies Moore's inequalities; those who followed one line
seem not to have noticed the connection with the other. {prf:ref}`thm-moore-aronszajn` is named
after Moore and Aronszajn; in the book of Paulsen and Raghupathi it is Moore's theorem (Theorem
2.14 of {cite}`PaulsenRaghupathi2016`). The kernels of closed subspaces and of sums are in
Aronszajn's paper (Part I, §§2 and 6 of {cite}`Aronszajn1950`).

Schölkopf, Herbrich, and Smola proved the representer theorem in 2001 for an arbitrary strictly
increasing function of the norm (Theorem 1 of {cite}`ScholkopfHerbrichSmola2001`). They
attribute its original form to Kimeldorf and Wahba, who treated spline functions in 1971
{cite:p}`KimeldorfWahba1971`.

The text treats functions with values in a Hilbert space, for which the values of the kernel are
operators. It follows the book of Paulsen and Raghupathi, which treats scalar functions first
and the general case in its sixth chapter {cite:p}`PaulsenRaghupathi2016`. Micchelli and Pontil
treat functions with values in a real Hilbert space, for the theory of learning
{cite:p}`MicchelliPontil2005`; Carmeli, De Vito, and Toigo study when the functions of the space
are measurable, integrable, or continuous {cite:p}`CarmeliDeVitoToigo2006`. In these works a
reproducing kernel Hilbert space is a space of functions; in
{prf:ref}`def-reproducing-kernel-hilbert-space` it is a Hilbert space with an injective linear
map to the functions, which is the same up to an isometric isomorphism.

% formalisation-note

The statements on this page, except {prf:ref}`ex-rkhs-ell2`, are formalised in
Mathlib, in the files `Mathlib/Analysis/InnerProductSpace/Reproducing.lean` (by
Hampus Nyberg and Yaël Dillies) and
`Mathlib/Analysis/InnerProductSpace/Reproducing/Operations.lean` (by Tjeerd Jan
Heeringa). Mathlib's inner product is linear in the second variable, so that its
$\langle x,y\rangle$ is the $\langle y,x\rangle$ of this page: its reproducing property
$\langle k_xv,f\rangle=\langle v,f(x)\rangle$ is the identity
$\langle f,k_xv\rangle=\langle f(x),v\rangle$ of {prf:ref}`prop-rkhs-reproducing`. A kernel
is there a matrix indexed by $X$ with entries in $B(V)$, and its positive semidefiniteness
is defined through the order of positive operators on $B(V)$, which
{prf:ref}`prop-positive-semidefinite-kernel-forms` relates to the definition used
here.
