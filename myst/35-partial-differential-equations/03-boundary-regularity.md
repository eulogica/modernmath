(sec-boundary-regularity)=
# Regularity up to the boundary

The weak solution of the Dirichlet problem for an elliptic equation is regular in the interior if the data are regular ([](#sec-interior-regularity)). It is regular up to the boundary if moreover the boundary and the boundary values are regular. For example, if $\Omega$ is a bounded open set with a boundary of class $C^2$, then for every $f\in L^2(\Omega)$ the weak solution of $-\Delta u=f$ in
$\Omega$ with $u=0$ on $\partial\Omega$ belongs to $H^2(\Omega)$. The condition on the boundary cannot be omitted: in a plane sector with an angle greater than $\pi$ there are solutions that do not belong to $H^2$, although $f$ is bounded.

This page contains:

* open sets with a boundary of class $C^k$ ({prf:ref}`def-boundary-class-ck`) and elliptic equations in new coordinates ({prf:ref}`lem-elliptic-change-of-variables`);
* the regularity at a flat piece of the boundary ({prf:ref}`thm-flat-boundary-regularity`) and on bounded sets with a regular boundary ({prf:ref}`thm-global-regularity`);
* the Poisson equation ({prf:ref}`cor-poisson-regularity`) and solutions that are infinitely differentiable up to the boundary ({prf:ref}`cor-smooth-up-to-boundary`);
* the solutions in a sector ({prf:ref}`ex-reentrant-corner`).

**Conventions.** The conventions of [](#sec-interior-regularity) are in force. In particular $L$ is a uniformly elliptic operator in divergence form with coefficients $A=(a_{ij})$, $b$, and $c$, and $C$ denotes constants that may change from line to line. We write $x=(x',x_n)$ with $x'\in\mathbb{R}^{n-1}$, and for $R>0$
$$
B_R=\{x\in\mathbb{R}^n:|x|<R\},\qquad B_R^+=\{x\in B_R:x_n>0\}.
$$
A *diffeomorphism of class* $C^k$ is a bijection $\Phi$ between open subsets of $\mathbb{R}^n$ such that $\Phi$ and $\Phi^{-1}$ are $k$ times continuously differentiable. Its derivative at $x$ is the matrix $D\Phi(x)$, and $B^{\mathsf T}$ is the transpose of a matrix $B$.

## Regular boundaries and new coordinates

:::{prf:definition} Boundary of class $C^k$
:label: def-boundary-class-ck

Let $k\ge1$. An open set $U\subseteq\mathbb{R}^n$ has a *boundary of class* $C^k$ if for every $a\in\partial U$ there are a rigid motion $T$ with $T(0)=a$, numbers $r,h>0$, and a $k$ times continuously differentiable function $\gamma\colon\{x'\in\mathbb{R}^{n-1}:|x'|<r\}\to\mathbb{R}$ with $\gamma(0)=0$ such that
$$
T^{-1}(U)\cap Z=\{x\in Z:x_n>\gamma(x')\}\qquad\text{for }Z=\{x\in\mathbb{R}^n:|x'|<r,\ |x_n|<h\}.
$$
The boundary is of class $C^\infty$ if it is of class $C^k$ for every $k\ge1$.
:::

For $k=1$ this is the definition in {prf:ref}`ex-lipschitz-domains`(3). So an open set with a boundary of class $C^k$ is a Lipschitz domain. The set $\mathbb{R}^n$ has a boundary of class $C^\infty$, because its boundary is empty.

:::{prf:lemma} Flattening a regular boundary
:label: lem-smooth-boundary-flattening

Let $U\subseteq\mathbb{R}^n$ be an open set with a boundary of class $C^k$, and let $a\in\partial U$. There are $R>0$, an open neighbourhood $N$ of $a$, and a diffeomorphism $\Phi\colon B_R\to N$ of class $C^k$ with $\Phi(0)=a$ and $\Phi(B_R^+)=U\cap N$, such that the partial derivatives of $\Phi$ and $\Phi^{-1}$ of orders $1,\dots,k$ are bounded.
:::

:::{prf:proof}
Let $T$, $r$, $h$, and $\gamma$ be as in {prf:ref}`def-boundary-class-ck`. The map $\Psi(x)=(x',x_n+\gamma(x'))$ is a diffeomorphism of class $C^k$ of $\{|x'|<r\}\times\mathbb{R}$ onto itself with the inverse $(x',x_n-\gamma(x'))$. We choose $R<r$ such that $\Psi$ maps the closure of $B_R$ into $Z$, and we let $\Phi=T\circ\Psi$ on $B_R$ and $N=\Phi(B_R)$. For $x\in B_R$ the point $\Psi(x)$ belongs to $T^{-1}(U)$ if and
only if $x_n+\gamma(x')>\gamma(x')$, that is, $x\in B_R^+$. The derivatives are bounded, because the closure of $B_R$ and its image under $\Psi$ are compact subsets of $\{|x'|<r\}\times\mathbb{R}$, and $T$ is a rigid motion.
:::

:::{prf:lemma} Elliptic equations in new coordinates
:label: lem-elliptic-change-of-variables

Let $V$ and $W$ be non-empty open subsets of $\mathbb{R}^n$, and let $\Phi\colon V\to W$ be a diffeomorphism of class $C^1$ such that the partial derivatives of $\Phi$ and $\Phi^{-1}$ are bounded by a number $M_0$. Let $L$ be a uniformly elliptic operator in divergence form on $W$ with coefficients $A$, $b$, and $c$, let $f\in L^2(W)$, and let $u\in H^1(W)$ be a weak solution of $Lu=f$ in $W$. Let $J=|\det D\Phi|$. Then
$\tilde u=u\circ\Phi\in H^1(V)$ is a weak solution of
$$
-\operatorname{div}(\tilde A\nabla\tilde u)+\tilde b\cdot\nabla\tilde u+\tilde c\,\tilde u=\tilde f\qquad\text{in }V,
$$
where
$$
\begin{aligned}
\tilde A&=J\,(D\Phi)^{-1}\,(A\circ\Phi)\,\bigl((D\Phi)^{-1}\bigr)^{\mathsf T},&\tilde b&=J\,(D\Phi)^{-1}\,(b\circ\Phi),\\
\tilde c&=J\,(c\circ\Phi),&\tilde f&=J\,(f\circ\Phi).
\end{aligned}
$$
The matrices $\tilde A$ are uniformly elliptic on $V$ with constants that depend only on $n$, $M_0$, $\lambda$, and $\Lambda$.
:::

:::{prf:proof}
By {prf:ref}`prop-sobolev-change-of-variables` composition with $\Phi$ is an isomorphism of $H^1(W)$ onto $H^1(V)$, and $\nabla\tilde u=(D\Phi)^{\mathsf T}\,\bigl((\nabla u)\circ\Phi\bigr)$. So $(\nabla u)\circ\Phi=B^{\mathsf T}\nabla\tilde u$ with $B=(D\Phi)^{-1}$. Let $\varphi$ be a test function on $V$. Then $v=\varphi\circ\Phi^{-1}$ belongs to $H^1(W)$ and vanishes outside a compact subset of $W$, so $v\in H^1_0(W)$ ({prf:ref}`prop-sobolev-zero-boundary`(2)). By the
change of variables in the integrals ({prf:ref}`cor-change-of-variables-for-diffeomorphisms`)
$$
\begin{aligned}
\int_Wfv\,dy&=\int_VJ\,(f\circ\Phi)\,\varphi\,dx,\\
\int_WA\nabla u\cdot\nabla v\,dy&=\int_VJ\,(A\circ\Phi)\,B^{\mathsf T}\nabla\tilde u\cdot B^{\mathsf T}\nabla\varphi\,dx=\int_V\tilde A\nabla\tilde u\cdot\nabla\varphi\,dx,
\end{aligned}
$$
and the terms with $b$ and $c$ are treated in the same way. So $\tilde u$ is a weak solution, by {prf:ref}`prop-weak-classical-solutions`(1). The matrices $D\Phi$ and $B=(D\Phi^{-1})\circ\Phi$ have norms at most $nM_0$. So $J$ and $1/J$ are bounded, and for $\xi\in\mathbb{R}^n$ we have $|\xi|=|(D\Phi)^{\mathsf T}B^{\mathsf T}\xi|\le nM_0\,|B^{\mathsf T}\xi|$ and
$$
\tilde A\xi\cdot\xi=J\,(A\circ\Phi)B^{\mathsf T}\xi\cdot B^{\mathsf T}\xi\ge J\lambda\,|B^{\mathsf T}\xi|^2\ge\frac{J\lambda}{(nM_0)^2}\,|\xi|^2.
$$
The upper bound is clear.
:::

## A flat piece of the boundary

We say that a function $u\in H^1(B_R^+)$ *vanishes on the flat boundary* of $B_R^+$ if $\eta u\in H^1_0(B_R^+)$ for all $\eta\in C_c^\infty(B_R)$. Here $\eta$ need not vanish on the points of $B_R$ with $x_n=0$.

:::{prf:lemma} Tangential difference quotients
:label: lem-tangential-difference-quotients

Let $0<S<R$, let $u\in H^1(B_R^+)$ vanish on the flat boundary of $B_R^+$, let $1\le i\le n-1$, and let $h\ne0$ be a real number.

1. The restriction of $u$ to $B_S^+$ vanishes on the flat boundary of $B_S^+$.
1. Let $|h|<R-S$, let $w\in H^1_0(B_R^+)$ vanish outside $B_S$, and let $\overline w$ be its extension by zero to $\mathbb{R}^n$. Then the restriction of $\overline w(\cdot+he_i)$ to $B_R^+$ belongs to $H^1_0(B_R^+)$.
1. Let $|h|<\frac12(R-S)$ and $\eta\in C_c^\infty(B_S)$. The function that is equal to $\eta\,D_i^hu$ on $B_S^+$ and to $0$ on the rest of $B_R^+$ belongs to $H^1_0(B_R^+)$.
1. If $u\in H^2(B_R^+)$, then $\partial_iu$ vanishes on the flat boundary of $B_R^+$.

:::

:::{prf:proof}
(1) Let $\eta\in C_c^\infty(B_S)$, and let $(\varphi_j)$ be a sequence of test functions on $B_R^+$ that converges to $\eta u$ in $H^1(B_R^+)$. Let $\chi\in C_c^\infty(B_S)$ be equal to $1$ on the support of $\eta$. The functions $\chi\varphi_j$ are test functions on $B_S^+$, and they converge to $\chi\eta u=\eta u$ in $H^1(B_S^+)$ by the product rule ({prf:ref}`prop-weak-derivative-properties`(3)).

(2) Let $(\varphi_j)$ be a sequence of test functions on $B_R^+$ that converges to $w$ in $H^1(B_R^+)$. Then $\varphi_j(\cdot+he_i)\to\overline w(\cdot+he_i)$ in $H^1(\mathbb{R}^n)$ ({prf:ref}`prop-sobolev-zero-boundary`(1)). The function $\overline w(\cdot+he_i)$ vanishes outside the compact subset $\{|x|\le S+|h|\}$ of $B_R$. Let $\chi\in C_c^\infty(B_R)$ be equal to $1$ on this set. As $i<n$, the support of $\varphi_j(\cdot+he_i)$ is a compact subset of $\{x_n>0\}$. So
$\chi\,\varphi_j(\cdot+he_i)$ is a test function on $B_R^+$, and these functions converge to $\overline w(\cdot+he_i)$ in $H^1(\mathbb{R}^n)$.

(3) For $x\in B_S^+$ the segment from $x$ to $x+he_i$ is contained in $B_R^+$, so $D_i^hu$ is defined on $B_S^+$. The function $\eta(\cdot-he_i)$ belongs to $C_c^\infty(B_{S+|h|})$, and $|h|<R-(S+|h|)$. So $w=\eta(\cdot-he_i)\,u$ belongs to $H^1_0(B_R^+)$ and vanishes outside $B_{S+|h|}$, and by (2) the function $\eta\,u(\cdot+he_i)=w(\cdot+he_i)$, extended by zero, belongs to $H^1_0(B_R^+)$. So does
$\eta\,D_i^hu=\frac1h\bigl(\eta\,u(\cdot+he_i)-\eta u\bigr)$.

(4) Let $\eta\in C_c^\infty(B_R)$, and let $S<R$ be such that $\eta\in C_c^\infty(B_S)$. By {prf:ref}`prop-difference-quotient-rules`(3) and {prf:ref}`thm-difference-quotient-bound`(2) $D_i^hu\to\partial_iu$ and $\partial_jD_i^hu=D_i^h\partial_ju\to\partial_i\partial_ju$ in $L^2(B_S^+)$ for $h\to0$. So the functions in (3) converge to $\eta\,\partial_iu$ in $H^1(B_R^+)$, and $H^1_0(B_R^+)$ is closed.
:::

:::{prf:theorem} Regularity at a flat boundary
:label: thm-flat-boundary-regularity

Let $k\ge0$ and $0<r<R$. Let $L$ be a uniformly elliptic operator in divergence form on $B_R^+$ with $a_{ij}\in W^{k+1,\infty}(B_R^+)$ and $b_i,c\in W^{k,\infty}(B_R^+)$, with norms at most $M$. Let $f\in H^k(B_R^+)$, and let $u\in H^1(B_R^+)$ be a weak solution of $Lu=f$ in $B_R^+$ that vanishes on the flat boundary of $B_R^+$. Then $u\in H^{k+2}(B_r^+)$, and
$$
\|u\|_{H^{k+2}(B_r^+)}\le C\,\bigl(\|u\|_{L^2(B_R^+)}+\|f\|_{H^k(B_R^+)}\bigr)
$$
with a constant $C$ that depends only on $n$, $k$, $\lambda$, $M$, $r$, and $R$.
:::

:::{prf:proof}
Let $E=\|u\|_{L^2(B_R^+)}+\|f\|_{H^k(B_R^+)}$, and let $g=f-b\cdot\nabla u-cu$, so that $\int A\nabla u\cdot\nabla v\,dx=\int gv\,dx$ for all $v\in H^1_0(B_R^+)$.

*The case $k=0$.* We choose $r<s<S<R$, and $\zeta\in C_c^\infty(B_R)$ with $0\le\zeta\le1$ and $\zeta=1$ on $B_S$. As $\zeta^2u\in H^1_0(B_R^+)$, Caccioppoli's inequality ({prf:ref}`prop-caccioppoli-inequality`) gives
$$
\|\nabla u\|_{L^2(B_S^+)}+\|g\|_{L^2(B_S^+)}\le CE.
$$

*Derivatives in tangential directions.* Let $1\le i\le n-1$, and now let $\zeta\in C_c^\infty(B_s)$ with $0\le\zeta\le1$ and $\zeta=1$ on $B_r$. We use {prf:ref}`lem-elliptic-difference-quotients` for the set $B_S^+$. Let $h\ne0$ with $|h|$ so small that the following statements of {prf:ref}`lem-tangential-difference-quotients` apply. The set $(B_S^+)^{he_i}$ contains $B_{S-|h|}^+$, so $\zeta$ vanishes on a neighbourhood of its complement in $B_S^+$. The function
$w=\zeta^2D_i^hu$ belongs to $H^1_0(B_S^+)$ by {prf:ref}`lem-tangential-difference-quotients`(1) and (3), and so does $D_i^{-h}w=\frac1h\bigl(w-w(\cdot-he_i)\bigr)$ by (2). So {prf:ref}`lem-elliptic-difference-quotients` gives
$$
\|D_i^h\nabla u\|_{L^2(B_r^+)}\le C\,\bigl(\|g\|_{L^2(B_S^+)}+\|\nabla u\|_{L^2(B_S^+)}\bigr)\le CE.
$$
By {prf:ref}`thm-difference-quotient-criterion` the functions $\partial_i\partial_ju$ with $1\le j\le n$ exist on $B_r^+$, with norms at most $CE$. The order of the derivatives does not matter ({prf:ref}`prop-higher-weak-derivative-properties`(2)). So $\partial_j\partial_lu\in L^2(B_r^+)$ if $j<n$ or $l<n$.

*The second derivative in the normal direction.* For a test function $\varphi$ on $B_r^+$ the equation says that
$$
\int_{B_r^+}\Bigl(\sum_{l=1}^na_{nl}\,\partial_lu\Bigr)\,\partial_n\varphi\,dx=\int_{B_r^+}\Bigl(g+\sum_{j<n}\sum_{l=1}^n\partial_j(a_{jl}\,\partial_lu)\Bigr)\,\varphi\,dx,
$$
because $a_{jl}\,\partial_lu$ has the weak derivative $a_{jl}\,\partial_j\partial_lu+(\partial_ja_{jl})\,\partial_lu\in L^2(B_r^+)$ for $j<n$ ({prf:ref}`prop-bounded-derivative-multiplication`(1)). So $\sum_la_{nl}\,\partial_lu$ has an $n$-th weak partial derivative in $L^2(B_r^+)$. For $l<n$ the function $a_{nl}\,\partial_lu$ has one too, by the same proposition. So $a_{nn}\,\partial_nu$ has one. As $a_{nn}=Ae_n\cdot e_n\ge\lambda$, we have $1/a_{nn}\in W^{1,\infty}(B_r^+)$ ({prf:ref}`prop-bounded-derivative-multiplication`(3)),
and $\partial_nu=(1/a_{nn})\,a_{nn}\,\partial_nu$ has an $n$-th weak partial derivative in $L^2(B_r^+)$. All these derivatives have norms at most $CE$. So $u\in H^2(B_r^+)$ with the estimate as claimed.

*The case $k\ge1$.* Let the theorem hold for $k-1$, for all operators and radii. Let $r<S<R$. Then $u\in H^{k+1}(B_S^+)$ with $\|u\|_{H^{k+1}(B_S^+)}\le CE$. Let $1\le i\le n-1$. As in the proof of {prf:ref}`thm-interior-higher-regularity` $\partial_iu$ is a weak solution of
$$
-\operatorname{div}(A\nabla\partial_iu)=F_i\ \text{ in }B_S^+,\qquad F_i=\partial_ig+\operatorname{div}\bigl((\partial_iA)\nabla u\bigr),
$$
and $\|F_i\|_{H^{k-1}(B_S^+)}\le CE$. As $u\in H^2(B_S^+)$, the function $\partial_iu$ vanishes on the flat boundary of $B_S^+$ ({prf:ref}`lem-tangential-difference-quotients`(1) and (4)). By the theorem for $k-1$ we have $\partial_iu\in H^{k+1}(B_r^+)$ with a norm of at most $CE$. So $\partial_j\partial_lu\in H^k(B_r^+)$ if $j<n$ or $l<n$. By {prf:ref}`thm-interior-h2-regularity` almost everywhere on $B_r^+$
$$
\partial_n\partial_nu=-\frac1{a_{nn}}\,\Bigl(g+\sum_{(j,l)\ne(n,n)}a_{jl}\,\partial_j\partial_lu+\sum_{j,l=1}^n(\partial_ja_{jl})\,\partial_lu\Bigr).
$$
The functions in the brackets belong to $H^k(B_r^+)$ with norms at most $CE$, and $1/a_{nn}\in W^{k+1,\infty}(B_r^+)$, by {prf:ref}`prop-bounded-derivative-multiplication`(2) and (3). So all second derivatives of $u$ belong to $H^k(B_r^+)$ with norms at most $CE$, and the claim follows from {prf:ref}`prop-sobolev-higher-order-recursion`.
:::

## Bounded sets with a regular boundary

:::{prf:theorem} Regularity up to the boundary
:label: thm-global-regularity

Let $k\ge0$, and let $\Omega$ be bounded with a boundary of class $C^{k+2}$. Let $a_{ij}\in W^{k+1,\infty}(\Omega)$ and $b_i,c\in W^{k,\infty}(\Omega)$ with norms at most $M$, let $f\in H^k(\Omega)$ and $g\in H^{k+2}(\Omega)$, and let $u$ be a weak solution of the Dirichlet problem
$$
Lu=f\ \text{ in }\Omega,\qquad u=g\ \text{ on }\partial\Omega.
$$
Then $u\in H^{k+2}(\Omega)$, and
$$
\|u\|_{k+2,2}\le C\,\bigl(\|u\|_2+\|f\|_{k,2}+\|g\|_{k+2,2}\bigr)
$$
with a constant $C$ that depends only on $\Omega$, $k$, $\lambda$, and $M$.
:::

:::{prf:proof}
*Boundary values zero.* The function $f_0=f+\operatorname{div}(A\nabla g)-b\cdot\nabla g-cg$ belongs to $H^k(\Omega)$ with $\|f_0\|_{k,2}\le\|f\|_{k,2}+C\,\|g\|_{k+2,2}$ ({prf:ref}`prop-bounded-derivative-multiplication`(2)), and $u-g\in H^1_0(\Omega)$ is a weak solution of $L(u-g)=f_0$ in $\Omega$. So we may assume that $g=0$ and $u\in H^1_0(\Omega)$. Let $E=\|u\|_2+\|f\|_{k,2}$.

*At the boundary.* Let $a\in\partial\Omega$, and let $\Phi\colon B_R\to N$ be as in {prf:ref}`lem-smooth-boundary-flattening` for $\Omega$, with a diffeomorphism of class $C^{k+2}$. By {prf:ref}`lem-elliptic-change-of-variables` for $\Phi\colon B_R^+\to\Omega\cap N$ the function $\tilde u=u\circ\Phi$ is a weak solution of an elliptic equation in $B_R^+$. The entries of $D\Phi$ and of $(D\Phi)^{-1}=(D\Phi^{-1})\circ\Phi$ are $k+1$ times continuously differentiable with bounded derivatives, and $J$ is equal to $\det D\Phi$ or to
$-\det D\Phi$ on the connected set $B_R^+$. So by {prf:ref}`prop-sobolev-change-of-variables` and {prf:ref}`prop-bounded-derivative-multiplication`(2) the coefficients of this equation belong to $W^{k+1,\infty}(B_R^+)$ and $W^{k,\infty}(B_R^+)$ as in {prf:ref}`thm-flat-boundary-regularity`, with norms at most $CM$, and $\|\tilde f\|_{H^k(B_R^+)}\le C\,\|f\|_{k,2}$; for functions without derivatives this is the change of variables in the integral.

We show that $\tilde u$ vanishes on the flat boundary of $B_R^+$. Let $\eta\in C_c^\infty(B_R)$, let $\theta=\eta\circ\Phi^{-1}$ on $N$, and let $(\varphi_j)$ be a sequence of test functions on $\Omega$ that converges to $u$ in $H^1(\Omega)$. The function $\theta\varphi_j$ is continuously differentiable on $\Omega\cap N$, and it vanishes outside the intersection of the supports of $\theta$ and $\varphi_j$, which is a compact subset of $\Omega\cap N$. So $(\theta\varphi_j)\circ\Phi$ is a continuously differentiable function on $B_R^+$ that vanishes outside a compact subset,
and it belongs to $H^1_0(B_R^+)$ ({prf:ref}`prop-sobolev-zero-boundary`(2)). As $\theta$ and its first derivatives are bounded, these functions converge to $(\theta u)\circ\Phi=\eta\tilde u$ in $H^1(B_R^+)$.

{prf:ref}`thm-flat-boundary-regularity` with $r=R/2$ shows that $\tilde u\in H^{k+2}(B_{R/2}^+)$ with a norm of at most $CE$. So for the open neighbourhood $N_a=\Phi(B_{R/2})$ of $a$ we have $u\in H^{k+2}(\Omega\cap N_a)$ with a norm of at most $C_aE$ ({prf:ref}`prop-sobolev-change-of-variables`).

*Conclusion.* Finitely many of the sets $N_a$ cover the compact set $\partial\Omega$; let $N_1,\dots,N_m$ be these sets. The compact set $\overline\Omega\setminus(N_1\cup\dots\cup N_m)$ is contained in $\Omega$, so it is contained in the set $N_0=\{x\in\Omega:\operatorname{dist}(x,\mathbb{R}^n\setminus\Omega)>\delta\}$ for some $\delta$ with $0<\delta\le1$. By {prf:ref}`thm-interior-higher-regularity` $u\in H^{k+2}(N_0)$ with a norm of at most $CE$. So $u$ has weak derivatives of all orders up to $k+2$ on each of
the sets $\Omega\cap N_j$ with $0\le j\le m$, which cover $\Omega$. By uniqueness ({prf:ref}`prop-higher-weak-derivative-properties`(1)) they agree on the intersections, so for $|\alpha|\le k+2$ there is a function $g_\alpha\in L^2(\Omega)$ that is equal to $\partial^\alpha u$ on each of these sets, with $\|g_\alpha\|_2\le CE$. It is the $\alpha$-th weak derivative of $u$ on $\Omega$: a test function $\varphi$ on $\Omega$ is the sum of the test functions $\zeta_j\varphi$ on $\Omega\cap N_j$, where $\zeta_0,\dots,\zeta_m$ is a partition of unity for the support of
$\varphi$ as in {prf:ref}`lem-smooth-partition-of-unity`.
:::

If the bilinear form of $L$ is coercive on $H^1_0(\Omega)$, the term $\|u\|_2$ in the estimate can be omitted, because {prf:ref}`thm-dirichlet-problem` bounds it by a multiple of the other two terms. Then $C$ depends also on the constant of coercivity.

:::{prf:corollary} Regularity for the Poisson equation
:label: cor-poisson-regularity

Let $k\ge0$, and let $\Omega$ be bounded and not empty with a boundary of class $C^{k+2}$. The map $u\mapsto-\Delta u$ is an isomorphism of the Banach space $H^{k+2}(\Omega)\cap H^1_0(\Omega)$ onto $H^k(\Omega)$. In particular for every $f\in H^k(\Omega)$ the weak solution $u$ of $-\Delta u=f$ in $\Omega$, $u=0$ on $\partial\Omega$, belongs to $H^{k+2}(\Omega)$, and $\|u\|_{k+2,2}\le C\,\|f\|_{k,2}$ with a constant $C$ that depends only on $\Omega$ and $k$.
:::

:::{prf:proof}
By {prf:ref}`cor-poisson-equation` there is exactly one weak solution $u\in H^1_0(\Omega)$, and $\|u\|_2\le C\|f\|_2$. By {prf:ref}`thm-global-regularity` it belongs to $H^{k+2}(\Omega)$ with the estimate. For $u\in H^{k+2}(\Omega)\cap H^1_0(\Omega)$ the function $f=-\Delta u$ belongs to $H^k(\Omega)$ with $\|f\|_{k,2}\le C\,\|u\|_{k+2,2}$ ({prf:ref}`prop-sobolev-higher-order-recursion`), and $u$ is the weak solution for $f$, because $\int_\Omega\nabla u\cdot\nabla\varphi\,dx=-\int_\Omega\Delta u\,\varphi\,dx$ for all test functions $\varphi$ ({prf:ref}`prop-weak-classical-solutions`(1)). So the map is a bounded
bijection with a bounded inverse. The space $H^{k+2}(\Omega)\cap H^1_0(\Omega)$ is a closed subspace of $H^{k+2}(\Omega)$, which is a Banach space ({prf:ref}`thm-sobolev-higher-order-banach`).
:::

:::{prf:corollary} Smoothness up to the boundary
:label: cor-smooth-up-to-boundary

Let $\Omega$ be bounded with a boundary of class $C^\infty$, and let the functions $a_{ij}$, $b_i$, $c$, $f$, and $g$ be infinitely differentiable on $\Omega$ with bounded derivatives of all orders. Every weak solution of the Dirichlet problem $Lu=f$ in $\Omega$, $u=g$ on $\partial\Omega$, is equal almost everywhere to an infinitely differentiable function on $\Omega$ whose derivatives of all orders extend to continuous functions on $\overline\Omega$. The extension of $u$ is equal to that of $g$ on $\partial\Omega$.
:::

:::{prf:proof}
On the bounded set $\Omega$ the functions $f$ and $g$ belong to $H^k(\Omega)$ for all $k$. So $u\in H^k(\Omega)$ for all $k$ by {prf:ref}`thm-global-regularity`. As $\Omega$ is a bounded Lipschitz domain, {prf:ref}`thm-sobolev-embeddings-higher-order`(3) shows that $u$ is equal almost everywhere to an infinitely differentiable function whose derivatives of all orders are Hölder continuous on $\Omega$, so that they extend continuously to $\overline\Omega$. The same holds for $g$. The trace of $u-g\in H^1_0(\Omega)$ is $0$ ({prf:ref}`thm-trace-kernel`), so the continuous extension of $u-g$ vanishes almost everywhere on $\partial\Omega$ for the surface measure ({prf:ref}`prop-trace-properties`(1)). It vanishes on all of $\partial\Omega$, because every non-empty relatively open subset of $\partial\Omega$ has positive surface measure ({prf:ref}`prop-surface-measure`(2)).
:::

:::{prf:example} A sector with a reentrant corner
:label: ex-reentrant-corner

Let $\pi<\omega<2\pi$, and let $\Omega$ be the plane sector of the points $re^{i\theta}$ with $0<r<1$ and $0<\theta<\omega$, where $\mathbb{R}^2=\mathbb{C}$. This is a bounded Lipschitz domain; near the corner $0$ it is the region above the graph of $t\mapsto-\kappa|t|$ in suitable coordinates, with $\kappa=\cot(\pi-\omega/2)$, near the other two corners it agrees with a bounded convex open set, and near all other points the boundary is smooth ({prf:ref}`ex-lipschitz-domains`). Let $\alpha=\pi/\omega$, so that $\frac12<\alpha<1$, and let $s(re^{i\theta})=r^\alpha\sin(\alpha\theta)$. This is the imaginary part of the holomorphic function $z^\alpha$ on $\Omega$, so $\Delta s=0$. Let $\eta$ be an infinitely differentiable function on $\mathbb{R}^2$ that depends only on $r$, with $\eta=1$ for $r\le\frac13$ and $\eta=0$ for $r\ge\frac23$,
and let $u=\eta s$. Then $u$ is continuous on $\overline\Omega$ and equal to $0$ on $\partial\Omega$, and the function
$$
f=-\Delta u=-2\,\nabla\eta\cdot\nabla s-s\,\Delta\eta
$$
is bounded. By {prf:ref}`prop-classical-solutions-zero` $u$ is the weak solution of $-\Delta u=f$ in $\Omega$, $u=0$ on $\partial\Omega$. But $u\notin H^2(\Omega)$. For $\partial_1\partial_1s$ and $\partial_1\partial_2s$ are the imaginary and the real part of $\alpha(\alpha-1)z^{\alpha-2}$, so for $r<\frac13$ the sum of the squares of these two derivatives of $u$ is $\alpha^2(1-\alpha)^2\,r^{2\alpha-4}$, and
$$
\int_0^{1/3}r^{2\alpha-4}\,r\,dr=\infty,
$$
because $2\alpha-3<-1$. So {prf:ref}`thm-global-regularity` does not hold for all bounded Lipschitz domains.
:::

% history

In lectures given in 1958 and published in 1959 Nirenberg indicates how to prove the
differentiability near the boundary of the solutions of the Dirichlet problem for strongly
elliptic equations of order $2m$. He assumes that the boundary is flat and carries out only the
first step, the derivatives of order $m+1$. With difference quotients in the directions parallel
to the boundary he shows that the derivatives of order $m$ have tangential derivatives in $L^2$,
and he says that this is enough by a lemma of an earlier lecture {cite:p}`Nirenberg1959`.

The theorems on bounded sets are stated in this form, with boundary values in $W^{k+2,2}$, by
Gilbarg and Trudinger, and the proof on this page has the structure of theirs
{cite:p}`GilbargTrudinger2001`. Brezis proves them for the equation $-\Delta u+u=f$ with boundary
values zero, first on the whole space, then on a half-space, and then on open sets with a regular
boundary. He states the analogous theorem for the Neumann problem and remarks that the proof is
the same {cite:p}`Brezis2011`.

% formalisation-note

The main results of this page are formalised in Tau Ceti by the Tau Ceti contributors, in the folder `TauCeti/Analysis/PDE`: the transformation of the equation in `EnergyForm/ChangeOfVariables.lean`, the regularity near a flat piece of the boundary in `Regularity/FlatBoundary.lean` and `Regularity/FlatBoundary/Estimate.lean`, and the regularity on bounded sets, with boundary values zero and, for the derivatives of higher order,
with coefficients that are differentiable in the classical sense, in `Regularity/CurvedBoundary.lean`. The folder `Regularity/Hessian/Dirichlet` has the Dirichlet problem in $W^{2,p}(\Omega)$ for $1<p<\infty$. The file `Regularity/SlitDisc.lean` treats the function $s$ of {prf:ref}`ex-reentrant-corner` for the angle $2\pi$, on the disc without a radius, and determines the exponents $p$ for which it belongs to $W^{1,p}$.
