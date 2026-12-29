(sec-eigenvalues-of-the-laplacian)=
# Eigenvalues of the Laplacian

The eigenvalues of the Laplacian on a bounded open set $\Omega$ with boundary values zero are the numbers $\lambda$ for which the equation $-\Delta u=\lambda u$ has a solution $u\ne0$ that vanishes on the boundary. They form a sequence $0<\lambda_1\le\lambda_2\le\cdots$ that tends to infinity, and the solutions give an orthonormal basis of $L^2(\Omega)$. The eigenvalues are proportional to the squares of the frequencies of a vibrating membrane with a fixed boundary, and they are the rates at which heat leaves a body whose surface is kept at the temperature zero. Each of them is a minimum of maxima of the quotient $\int_\Omega|\nabla u|^2\,dx/\int_\Omega u^2\,dx$. So they can be compared for different sets: a larger set has smaller eigenvalues. The first eigenvalue gives the best constant in Poincaré's inequality, its eigenfunctions have no zeros if $\Omega$ is connected, and it is the threshold for the maximum principle.

This page contains:

* Dirichlet eigenvalues ({prf:ref}`def-dirichlet-eigenvalue`), the basis of eigenfunctions ({prf:ref}`thm-dirichlet-eigenfunction-basis`), and their regularity ({prf:ref}`prop-dirichlet-eigenfunctions-regular`);
* the variational description of the eigenvalues ({prf:ref}`thm-dirichlet-eigenvalues-min-max`) and the best constant in Poincaré's inequality ({prf:ref}`cor-poincare-optimal-constant`);
* the first eigenvalue ({prf:ref}`thm-first-dirichlet-eigenvalue`), the dependence of the eigenvalues on the set ({prf:ref}`prop-dirichlet-eigenvalues-domain`), and boxes and balls ({prf:ref}`ex-dirichlet-eigenvalues-boxes-balls`);
* the maximum principle below the first eigenvalue ({prf:ref}`thm-maximum-principle-first-eigenvalue`) and bounds for the first eigenvalue by a positive function ({prf:ref}`thm-barta-inequality`);
* the number of nodal domains ({prf:ref}`lem-components-positivity-set` and {prf:ref}`thm-courant-nodal-domains`), Neumann eigenvalues ({prf:ref}`prop-neumann-eigenvalues`), and the solution of the Dirichlet problem by eigenfunctions ({prf:ref}`cor-eigenfunction-expansion-dirichlet`).

**Conventions.** The conventions of [](#sec-sobolev-spaces) and [](#sec-dirichlet-problem) are in force, and functions are real-valued. Throughout, $\Omega\subseteq\mathbb{R}^n$ is a bounded open set that is not empty. We write $\langle u,v\rangle=\int_\Omega uv\,dx$ and $\|u\|=\|u\|_2$ for functions in $L^2(\Omega)$, and $H^1(\Omega)=W^{1,2}(\Omega)$ and $H^1_0(\Omega)=W^{1,2}_0(\Omega)$. A function in $H^1_0(\Omega)$ is extended by $0$ to $\mathbb{R}^n$ where this is needed ({prf:ref}`prop-sobolev-zero-boundary`), so $H^1_0(U)\subseteq H^1_0(\Omega)$ for open sets $U\subseteq\Omega$. For $u\ne0$ in $H^1(\Omega)$ the *Rayleigh quotient* is
$$
R(u)=\frac{\|\nabla u\|^2}{\|u\|^2}.
$$

## Eigenvalues and eigenfunctions

:::{prf:definition} Dirichlet eigenvalue
:label: def-dirichlet-eigenvalue

A number $\lambda\in\mathbb{R}$ is a *Dirichlet eigenvalue* of $-\Delta$ on $\Omega$ if there is a function $u\ne0$ in $H^1_0(\Omega)$ with
$$
\int_\Omega\nabla u\cdot\nabla v\,dx=\lambda\int_\Omega uv\,dx\qquad\text{for all }v\in H^1_0(\Omega).
$$
Such a function $u$ is an *eigenfunction* for $\lambda$. The eigenfunctions for $\lambda$ and the function $0$ form the *eigenspace* of $\lambda$, and its dimension is the *multiplicity* of $\lambda$.
:::

In other words, $u$ is a weak solution of $-\Delta u=\lambda u$ in $\Omega$ with $u=0$ on $\partial\Omega$. For $v=u$ we see that $\lambda=R(u)$. Without a further word, an eigenvalue on this page is a Dirichlet eigenvalue of $-\Delta$.

:::{prf:theorem} Basis of eigenfunctions
:label: thm-dirichlet-eigenfunction-basis

There are numbers $0<\lambda_1\le\lambda_2\le\lambda_3\le\cdots$ with $\lambda_k\to\infty$ and an orthonormal basis $(\varphi_k)_{k\ge1}$ of $L^2(\Omega)$ such that $\varphi_k$ is an eigenfunction for $\lambda_k$ for all $k$. For every such basis the following holds.

1. The eigenvalues on $\Omega$ are the numbers $\lambda_k$. The eigenspace of an eigenvalue $\lambda$ is the span of the functions $\varphi_k$ with $\lambda_k=\lambda$. So all multiplicities are finite, and the sequence $(\lambda_k)$ is determined by $\Omega$.
1. The functions $\lambda_k^{-1/2}\varphi_k$ form an orthonormal basis of $H^1_0(\Omega)$ with the inner product $\int_\Omega\nabla u\cdot\nabla v\,dx$.
1. A function $u\in L^2(\Omega)$ with the coefficients $c_k=\langle u,\varphi_k\rangle$ belongs to $H^1_0(\Omega)$ if and only if $\sum_k\lambda_kc_k^2<\infty$. In this case $\|\nabla u\|^2=\sum_k\lambda_kc_k^2$, and the series $\sum_kc_k\varphi_k$ converges to $u$ in $H^1(\Omega)$.

We write $\lambda_k(\Omega)$ for $\lambda_k$.
:::

:::{prf:proof}
For $f\in L^2(\Omega)$ let $Tf\in H^1_0(\Omega)$ be the function with $\int_\Omega\nabla(Tf)\cdot\nabla v\,dx=\langle f,v\rangle$ for all $v\in H^1_0(\Omega)$ ({prf:ref}`cor-poisson-equation`). The operator $T$ on $L^2(\Omega)$ is compact. We have $\langle f,Tg\rangle=\int_\Omega\nabla(Tf)\cdot\nabla(Tg)\,dx$, so $T$ is self-adjoint and $\langle f,Tf\rangle\ge0$. If $Tf=0$, then $f$ is orthogonal to all test functions, and so $f=0$ ({prf:ref}`lem-mollification`(4)). By {prf:ref}`cor-compact-self-adjoint-diagonalisation` there is an orthonormal basis of $L^2(\Omega)$ that consists of eigenvectors of $T$. The eigenvalues are positive, because $T$ is injective and $\langle f,Tf\rangle\ge0$. For every $r>0$ only finitely many vectors of the basis have an eigenvalue at least $r$. So the basis is countable, and as $L^2(\Omega)$ has infinite dimension, we can write it as a sequence $(\varphi_k)$ with $T\varphi_k=\tau_k\varphi_k$ and $\tau_1\ge\tau_2\ge\cdots$, $\tau_k\to0$. For $\tau>0$ and $u\in L^2(\Omega)$ the equation $Tu=\tau u$ means that $u\in H^1_0(\Omega)$ and $\int_\Omega\nabla u\cdot\nabla v\,dx=\tau^{-1}\langle u,v\rangle$ for all $v\in H^1_0(\Omega)$. So $\varphi_k$ is an eigenfunction for $\lambda_k=1/\tau_k$.

(1) Let $u$ be an eigenfunction for $\lambda$. Then $\lambda=R(u)\ge0$. If $\lambda$ were $0$, then $\nabla u=0$, and $u=0$ by Poincaré's inequality ({prf:ref}`thm-poincare-inequality`). The definition with $v=\varphi_k$, and the same for $\varphi_k$ with $v=u$, give $\lambda\langle u,\varphi_k\rangle=\lambda_k\langle u,\varphi_k\rangle$. So $\langle u,\varphi_k\rangle=0$ if $\lambda_k\ne\lambda$, and $u$ belongs to the span of the finitely many $\varphi_k$ with $\lambda_k=\lambda$. Conversely all functions in this span except $0$ are eigenfunctions for $\lambda$.

(2) By {prf:ref}`thm-poincare-inequality` the space $H^1_0(\Omega)$ is a Hilbert space with this inner product, and its norm is equivalent to the norm of $H^1(\Omega)$. We have $\int_\Omega\nabla\varphi_j\cdot\nabla\varphi_k\,dx=\lambda_j\langle\varphi_j,\varphi_k\rangle$, so the functions $\lambda_k^{-1/2}\varphi_k$ are orthonormal. If $v\in H^1_0(\Omega)$ is orthogonal to all of them, then $\lambda_k\langle\varphi_k,v\rangle=0$ for all $k$, and $v=0$. So they form an orthonormal basis ({prf:ref}`thm-orthonormal-basis-characterisation`).

(3) If $u\in H^1_0(\Omega)$, its coefficients in the basis in (2) are $\lambda_k^{-1/2}\int_\Omega\nabla u\cdot\nabla\varphi_k\,dx=\lambda_k^{1/2}c_k$. So $\|\nabla u\|^2=\sum_k\lambda_kc_k^2$, and the series $\sum_k\lambda_k^{1/2}c_k\,\lambda_k^{-1/2}\varphi_k=\sum_kc_k\varphi_k$ converges to $u$ in $H^1(\Omega)$. Conversely, if $\sum_k\lambda_kc_k^2<\infty$, this series converges in $H^1_0(\Omega)$ by (2) and {prf:ref}`thm-orthonormal-sets`(2). Its sum is $u$, because it converges to $u$ in $L^2(\Omega)$.
:::

From now on $(\varphi_k)$ is a basis as in {prf:ref}`thm-dirichlet-eigenfunction-basis`.

:::{prf:proposition} Regularity of eigenfunctions
:label: prop-dirichlet-eigenfunctions-regular

Let $u$ be an eigenfunction for $\lambda$.

1. The function $u$ is equal almost everywhere to a real analytic function on $\Omega$, and this function satisfies $-\Delta u=\lambda u$ at every point of $\Omega$.
1. If $\Omega$ is connected, $u$ does not vanish almost everywhere on a non-empty open subset of $\Omega$.
1. If $\Omega$ has a boundary of class $C^\infty$, all derivatives of the function in item (1) extend continuously to $\overline\Omega$, and the function vanishes on $\partial\Omega$.
1. Conversely, let $w\ne0$ be a continuous function on $\overline\Omega$ that is twice continuously differentiable on $\Omega$, with $-\Delta w=\lambda w$ in $\Omega$ and $w=0$ on $\partial\Omega$. Then $w$ is an eigenfunction for $\lambda$.

:::

:::{prf:proof}
(1) The function $u$ is a weak solution of $Lu=0$ for $Lu=-\Delta u-\lambda u$. So it is equal almost everywhere to an infinitely differentiable function ({prf:ref}`cor-smooth-weak-solutions`), which we denote by $u$ too, and $-\Delta u=\lambda u$ holds at every point ({prf:ref}`prop-weak-classical-solutions`(2)). On the open set $\Omega\times\mathbb{R}$ of $\mathbb{R}^{n+1}$ let $w(x,s)=e^{\sqrt\lambda\,s}u(x)$. Then $\Delta w=e^{\sqrt\lambda\,s}(\Delta u+\lambda u)=0$. So $w$ is harmonic, and it is real analytic by {prf:ref}`thm-harmonic-analytic`. The Taylor series of $w$ at $(x,0)$ with $s=0$ shows that $u$ is real analytic.

(2) If $u=0$ on a non-empty open set $U$, then $w=0$ on $U\times\mathbb{R}$. If $\Omega$ is connected, then so is $\Omega\times\mathbb{R}$, and $w=0$ by {prf:ref}`thm-harmonic-analytic`. This contradicts $u\ne0$.

(3) This is {prf:ref}`cor-smooth-up-to-boundary` for $Lu=-\Delta u-\lambda u$, $f=0$, and $g=0$.

(4) The function $\Delta w=-\lambda w$ is bounded. So $w\in H^1_0(\Omega)$, and $w$ is a weak solution of $-\Delta u=\lambda w$ ({prf:ref}`prop-classical-solutions-zero`).
:::

Eigenfunctions are always replaced by their analytic representatives.

## The variational description

:::{prf:theorem} Minimum-maximum principle
:label: thm-dirichlet-eigenvalues-min-max

Let $k\ge1$.

1. We have $\lambda_k=\min R(u)$, where $u$ runs through the functions $u\ne0$ in $H^1_0(\Omega)$ with $\langle u,\varphi_j\rangle=0$ for $1\le j<k$. The minimum is attained exactly at the eigenfunctions for $\lambda_k$ among these $u$. In particular
   $$
   \lambda_1=\min\{R(u):u\in H^1_0(\Omega),\ u\ne0\},
   $$
   and the minimum is attained exactly at the eigenfunctions for $\lambda_1$.
1. We have
   $$
   \lambda_k=\min_{E}\ \max_{0\ne u\in E}R(u),
   $$
   where $E$ runs through the subspaces of $H^1_0(\Omega)$ of dimension $k$.
1. We have
   $$
   \lambda_k=\max_{F}\ \inf\{R(u):u\in H^1_0(\Omega),\ u\ne0,\ \langle u,f\rangle=0\text{ for all }f\in F\},
   $$
   where $F$ runs through the subspaces of $L^2(\Omega)$ of dimension at most $k-1$.

:::

:::{prf:proof}
For $u\in H^1_0(\Omega)$ and $c_j=\langle u,\varphi_j\rangle$ we have $\|u\|^2=\sum_jc_j^2$ and $\|\nabla u\|^2=\sum_j\lambda_jc_j^2$ by {prf:ref}`thm-dirichlet-eigenfunction-basis`(3).

(1) If $c_j=0$ for $j<k$, then $\|\nabla u\|^2-\lambda_k\|u\|^2=\sum_{j\ge k}(\lambda_j-\lambda_k)c_j^2\ge0$. There is equality if and only if $c_j=0$ whenever $\lambda_j\ne\lambda_k$, that is, if $u$ belongs to the eigenspace of $\lambda_k$. The function $\varphi_k$ is one of these $u$.

(2) On the span of $\varphi_1,\dots,\varphi_k$ we have $\|\nabla u\|^2=\sum_{j\le k}\lambda_jc_j^2\le\lambda_k\|u\|^2$, with equality for $\varphi_k$. Let $E$ be any subspace of $H^1_0(\Omega)$ of dimension $k$. The continuous function $R$ attains a maximum on the unit sphere of $E$. The $k-1$ linear equations $\langle u,\varphi_j\rangle=0$ for $j<k$ have a solution $u\ne0$ in $E$, and $R(u)\ge\lambda_k$ by (1).

(3) For the span $F$ of $\varphi_1,\dots,\varphi_{k-1}$ the infimum is $\lambda_k$ by (1). For any $F$ of dimension at most $k-1$ there is $u\ne0$ in the span of $\varphi_1,\dots,\varphi_k$ that is orthogonal to $F$, and $R(u)\le\lambda_k$.
:::

:::{prf:corollary} Best constant in Poincaré's inequality
:label: cor-poincare-optimal-constant

For all $u\in H^1_0(\Omega)$ we have
$$
\|u\|\le\lambda_1^{-1/2}\,\|\nabla u\|,
$$
with equality if and only if $u=0$ or $u$ is an eigenfunction for $\lambda_1$. If $\Omega$ lies between two parallel hyperplanes with the distance $d$, then $\lambda_1\ge\pi^2/d^2$, and so $\|u\|\le\frac d\pi\|\nabla u\|$.
:::

:::{prf:proof}
The first claim is {prf:ref}`thm-dirichlet-eigenvalues-min-max`(1) for $k=1$. By {prf:ref}`ex-resonance-interval`(1) the first eigenvalue on the interval $(0,d)$ is $\pi^2/d^2$, so
$$
\int_0^dg^2\,dt\le\frac{d^2}{\pi^2}\int_0^d(g')^2\,dt
$$
for all test functions $g$ on $(0,d)$. Let $\Omega$ lie in the set of the points $a+y+te$ with $0<t<d$ and $y\perp e$, where $e$ is a unit vector and $a\in\mathbb{R}^n$, and let $\varphi$ be a test function on $\Omega$, extended by $0$. For every $y\perp e$ the function $g(t)=\varphi(a+y+te)$ is a test function on $(0,d)$ with $|g'(t)|\le|\nabla\varphi(a+y+te)|$. We integrate the inequality for $g$ over $y$ in the hyperplane orthogonal to $e$, and get $\|\varphi\|^2\le(d/\pi)^2\|\nabla\varphi\|^2$ by Fubini's theorem. The test functions are dense in $H^1_0(\Omega)$. So $R(u)\ge\pi^2/d^2$ for all $u\ne0$ in $H^1_0(\Omega)$.
:::

In $L^2(\Omega)$ this improves the constant $d$ of {prf:ref}`thm-poincare-inequality`. The slabs $(0,d)\times(0,\ell)^{n-1}$ with $\ell\to\infty$ show that $\pi^2/d^2$ cannot be replaced by a larger number that depends only on $d$ ({prf:ref}`ex-dirichlet-eigenvalues-boxes-balls`(1)).

## The first eigenvalue and the dependence on the set

:::{prf:theorem} First eigenvalue
:label: thm-first-dirichlet-eigenvalue

1. If $u$ is an eigenfunction for $\lambda_1$, then so is $|u|$.
1. Let $\Omega$ be connected. Then every eigenfunction for $\lambda_1$ is positive on $\Omega$ or negative on $\Omega$, and the multiplicity of $\lambda_1$ is $1$, that is, $\lambda_1<\lambda_2$.
1. Let $\Omega$ be connected. If an eigenfunction for an eigenvalue $\lambda$ satisfies $u\ge0$ on $\Omega$, then $\lambda=\lambda_1$.

:::

:::{prf:proof}
(1) We have $|u|\in H^1_0(\Omega)$ ({prf:ref}`prop-truncation-zero-boundary`(1)) and $|\nabla|u||=|\nabla u|$ almost everywhere ({prf:ref}`prop-positive-part-gradient`). So $R(|u|)=R(u)=\lambda_1$, and $|u|$ is an eigenfunction by {prf:ref}`thm-dirichlet-eigenvalues-min-max`(1).

(2) By (1) and {prf:ref}`prop-dirichlet-eigenfunctions-regular`(1) the continuous function $v=|u|$ is infinitely differentiable, and $-\Delta v=\lambda_1v\ge0$. If $v$ vanished at a point of $\Omega$, then $-v$ would attain its maximum $0$ there. As $-\Delta(-v)\le0$, the strong maximum principle would show that $v$ is constant ({prf:ref}`thm-strong-maximum-principle`), so $u=0$, which is excluded. Hence $u$ has no zero in the connected set $\Omega$, and it has a constant sign. If the multiplicity were greater than $1$, there would be two eigenfunctions $u_1$ and $u_2$ for $\lambda_1$ with $\langle u_1,u_2\rangle=0$. This is impossible, because $u_1u_2$ has a constant sign and no zeros.

(3) Let $\lambda\ne\lambda_1$. Then $\langle u,\varphi_1\rangle=0$ by {prf:ref}`thm-dirichlet-eigenfunction-basis`(1). But $\varphi_1$ has a constant sign and no zeros by (2), $u\ge0$, and $u\ne0$, so the integral of $u\varphi_1$ is not $0$.
:::

If $\Omega$ is the union of two disjoint balls with the same radius, the multiplicity of $\lambda_1$ is $2$, by item (4) of the next proposition.

:::{prf:proposition} Dependence on the set
:label: prop-dirichlet-eigenvalues-domain

Let $U$ and $V$ be bounded non-empty open subsets of $\mathbb{R}^n$, and let $k\ge1$.

1. If $U\subseteq V$, then $\lambda_k(V)\le\lambda_k(U)$.
1. If $U\subseteq V$, $V$ is connected, and $V\setminus U$ has an interior point, then $\lambda_k(V)<\lambda_k(U)$.
1. Let $S(x)=tAx+b$ with $t>0$, an orthogonal matrix $A$, and $b\in\mathbb{R}^n$. Then $\lambda_k(S(U))=t^{-2}\lambda_k(U)$.
1. If $U$ and $V$ are disjoint, then the sequence $(\lambda_j(U\cup V))_j$ is the union of the sequences $(\lambda_j(U))_j$ and $(\lambda_j(V))_j$, arranged in increasing order, with every number as often as it occurs in both of them together.
1. If $U$ is the union of open sets $U_1\subseteq U_2\subseteq\cdots$ that are not empty, then $\lambda_k(U_j)\to\lambda_k(U)$ as $j\to\infty$.

:::

:::{prf:proof}
(1) We have $H^1_0(U)\subseteq H^1_0(V)$, and the extension by $0$ does not change $R(u)$. So the minimum in {prf:ref}`thm-dirichlet-eigenvalues-min-max`(2) is taken over more subspaces for $V$ than for $U$.

(2) Suppose that both numbers are equal to $\lambda$. Let $E\subseteq H^1_0(V)$ be the span of the first $k$ functions of a basis of eigenfunctions on $U$. Then $\dim E=k$, and $R\le\lambda$ on $E\setminus\{0\}$. Let $m$ be the number of $j$ with $\lambda_j(V)<\lambda$. We have $m\le k-1$, so $\lambda_{m+1}(V)=\lambda$. There is $u\ne0$ in $E$ that is orthogonal to the first $m$ functions of a basis of eigenfunctions on $V$. Then $R(u)\ge\lambda$ by {prf:ref}`thm-dirichlet-eigenvalues-min-max`(1) for the index $m+1$, so $R(u)=\lambda$, and $u$ is an eigenfunction on $V$. But $u$ vanishes on the interior of $V\setminus U$. This contradicts {prf:ref}`prop-dirichlet-eigenfunctions-regular`(2).

(3) The map $u\mapsto u\circ S$ is a linear bijection of the test functions on $S(U)$ onto the test functions on $U$. The change of variables gives $\|\nabla(u\circ S)\|^2=t^{2-n}\|\nabla u\|^2$ and $\|u\circ S\|^2=t^{-n}\|u\|^2$. So the map extends to a bijection of $H^1_0(S(U))$ onto $H^1_0(U)$ with $R(u\circ S)=t^2R(u)$, and the claim follows from {prf:ref}`thm-dirichlet-eigenvalues-min-max`(2).

(4) A test function on $U\cup V$ is the sum of a test function on $U$ and one on $V$. The spaces $H^1_0(U)$ and $H^1_0(V)$ are orthogonal in $L^2$ and for $\int\nabla u\cdot\nabla v\,dx$. So $H^1_0(U\cup V)=H^1_0(U)\oplus H^1_0(V)$, and an eigenfunction on $U$ or on $V$ is one on $U\cup V$ for the same eigenvalue. Bases of eigenfunctions on $U$ and on $V$ together form an orthonormal basis of $L^2(U\cup V)$. The claim follows from {prf:ref}`thm-dirichlet-eigenfunction-basis`(1).

(5) By (1) the sequence is decreasing with limit at least $\lambda_k(U)$. Let $\varphi_1,\dots,\varphi_k$ be the first eigenfunctions on $U$, let $\varepsilon>0$, and let $\psi_1,\dots,\psi_k$ be test functions on $U$. For $c\in\mathbb{R}^k$ with $|c|=1$ let $u=\sum_ic_i\varphi_i$ and $v=\sum_ic_i\psi_i$. Then $\|u\|=1$ and $\|\nabla u\|^2\le\lambda_k(U)$. If $\psi_i$ is close enough to $\varphi_i$ in $H^1(U)$ for all $i$, we get $v\ne0$ and $R(v)\le\lambda_k(U)+\varepsilon$ for all these $c$. The supports of $\psi_1,\dots,\psi_k$ lie in a compact subset of $U$, which is contained in $U_j$ for large $j$. So $\lambda_k(U_j)\le\lambda_k(U)+\varepsilon$ by {prf:ref}`thm-dirichlet-eigenvalues-min-max`(2).
:::

In item (2) the set $V$ has to be connected: if $U$ is a ball and $V$ is the union of $U$ and a disjoint smaller ball $B$, then $\lambda_1(V)=\lambda_1(U)$ by (3) and (4).

:::{prf:example} Boxes and balls
:label: ex-dirichlet-eigenvalues-boxes-balls

1. Let $\Omega=(0,a_1)\times\cdots\times(0,a_n)$. For $m=(m_1,\dots,m_n)$ with integers $m_i\ge1$ let
   $$
   s_m(x)=\prod_{i=1}^n\sqrt{\frac2{a_i}}\,\sin\frac{m_i\pi x_i}{a_i},\qquad\kappa_m=\pi^2\sum_{i=1}^n\frac{m_i^2}{a_i^2}.
   $$
   These functions are smooth, they vanish on $\partial\Omega$, and $-\Delta s_m=\kappa_ms_m$. So they are eigenfunctions ({prf:ref}`prop-dirichlet-eigenfunctions-regular`(4)). They form an orthonormal basis of $L^2(\Omega)$. For $n=1$ this follows from {prf:ref}`thm-dirichlet-eigenfunction-basis`, because the eigenfunctions on $(0,a_1)$ are the multiples of the functions $s_m$ by {prf:ref}`ex-resonance-interval`(1). Let $n\ge2$, and let $f\in L^2(\Omega)$ be orthogonal to all $s_m$. We write $x=(x',t)$ and $s_m(x)=s_{m'}(x')\,s_{m_n}(t)$. For fixed $m'$ the function $g(t)=\int f(x',t)\,s_{m'}(x')\,dx'$ belongs to $L^2(0,a_n)$ and is orthogonal to all $s_{m_n}$. So $g(t)=0$ for almost every $t$. As there are countably many $m'$, for almost every $t$ the function $f(\cdot,t)$ is orthogonal to all $s_{m'}$, and it is $0$ by induction. Hence $f=0$. So the eigenvalues on $\Omega$, with their multiplicities, are the numbers $\kappa_m$. The first one is $\pi^2(a_1^{-2}+\dots+a_n^{-2})$.
1. On the square $(0,\pi)^2$ the eigenvalues are the sums $m_1^2+m_2^2$ of two squares of positive integers: $\lambda_1=2$, $\lambda_2=\lambda_3=5$, $\lambda_4=8$. The eigenvalue $50=1+49=49+1=25+25$ has the multiplicity $3$.
1. Let $\Omega$ be the unit disc in $\mathbb{R}^2$, and let
   $$
   J(r)=\sum_{m=0}^\infty\frac{(-1)^m}{(m!)^2}\Bigl(\frac r2\Bigr)^{2m},
   $$
   which is the Bessel function of order $0$. Let $h(t)=\sum_m(-t)^m/(m!)^2=1-t+\frac{t^2}4-\frac{t^3}{36}+\cdots$, so that $J(r)=h(r^2/4)$. For $0\le t\le1$ the absolute values of the terms decrease, and so $h(t)>0$. Moreover $h(2)=-\frac29+\frac1{36}-\frac1{450}+\cdots<0$, because these terms alternate in sign and decrease in absolute value. So $J$ has a least positive zero $j$, and $4<j^2<8$. By {prf:ref}`lem-laplacian-radial`(2) we have $\Delta|x|^{2m}=4m^2|x|^{2m-2}$. So $u(x)=J(j|x|)$ satisfies $-\Delta u=j^2u$. It is positive in the disc and vanishes on the circle. Hence it is an eigenfunction, and $\lambda_1=j^2$ by {prf:ref}`thm-first-dirichlet-eigenvalue`(3). Numerically $j=2.4048\ldots$ and $j^2=5.7831\ldots$ A disc of radius $r$ has the first eigenvalue $j^2/r^2$, and by {prf:ref}`prop-dirichlet-eigenvalues-domain`(1) every bounded open set in the plane that contains it has a first eigenvalue at most $j^2/r^2$.
1. Let $\Omega$ be the unit ball in $\mathbb{R}^3$. The function
   $$
   u(x)=\frac{\sin(\pi|x|)}{|x|}=\sum_{m=0}^\infty\frac{(-1)^m\pi^{2m+1}|x|^{2m}}{(2m+1)!}
   $$
   is smooth and positive in $\Omega$, and it vanishes on the sphere. For $f(r)=\sin(\pi r)/r$ we have $f''+\frac2rf'=\frac1r(rf)''=-\pi^2f$. So $-\Delta u=\pi^2u$, and $\lambda_1=\pi^2$.

:::

## Positive solutions

:::{prf:theorem} Maximum principle below the first eigenvalue
:label: thm-maximum-principle-first-eigenvalue

For $u\in H^1(\Omega)$ and $\lambda\in\mathbb{R}$ we write $-\Delta u-\lambda u\ge0$ if $u$ is a weak supersolution in the sense of {prf:ref}`def-weak-subsolution`, that is, if
$$
\int_\Omega\nabla u\cdot\nabla v\,dx-\lambda\int_\Omega uv\,dx\ge0\qquad\text{for all }v\in H^1_0(\Omega)\text{ with }v\ge0.
$$

1. Let $\lambda\in\mathbb{R}$. We have $\lambda<\lambda_1$ if and only if every $u\in H^1(\Omega)$ with $-\Delta u-\lambda u\ge0$ and $u\ge0$ on $\partial\Omega$ satisfies $u\ge0$ almost everywhere on $\Omega$.
1. Let $\Omega$ be connected and $\lambda<\lambda_1$, and let $u\in H^1(\Omega)$ satisfy $-\Delta u-\lambda u\ge0$ and $u\ge0$ on $\partial\Omega$. Then $u=0$ almost everywhere, or the essential infimum of $u$ over every ball with closure in $\Omega$ is positive.
1. Let $\Omega$ be connected, and let $u\in H^1_0(\Omega)$ satisfy $-\Delta u-\lambda_1u\ge0$. Then $u$ is a multiple of $\varphi_1$.

:::

:::{prf:proof}
(1) Let $\lambda<\lambda_1$, and let $u$ be as in the claim. The condition on the boundary means that $u^-=\max(-u,0)$ belongs to $H^1_0(\Omega)$. We take $v=u^-$. As $\nabla u^-=-1_{\{u<0\}}\nabla u$, we get $-\|\nabla u^-\|^2+\lambda\|u^-\|^2\ge0$. But $\|\nabla u^-\|^2\ge\lambda_1\|u^-\|^2$. So $u^-=0$. Now let $\lambda\ge\lambda_1$. By {prf:ref}`thm-first-dirichlet-eigenvalue`(1) there is an eigenfunction $w\ge0$ for $\lambda_1$. The function $u=-w\in H^1_0(\Omega)$ satisfies
$$
\int_\Omega\nabla u\cdot\nabla v\,dx-\lambda\int_\Omega uv\,dx=(\lambda-\lambda_1)\int_\Omega wv\,dx\ge0
$$
for $v\ge0$, but not $u\ge0$.

(2) By (1) we have $u\ge0$. Let $c=\max(-\lambda,0)$. For $v\in H^1_0(\Omega)$ with $v\ge0$ we have
$$
\int_\Omega\nabla u\cdot\nabla v\,dx+c\int_\Omega uv\,dx\ge(\lambda+c)\int_\Omega uv\,dx\ge0.
$$
So $-u$ is a weak subsolution of the equation $-\Delta w+cw=0$, and $-u\le0$. If the essential infimum of $u$ over some ball with closure in $\Omega$ is $0$, the essential supremum of $-u$ over this ball is $0$, and it is also the essential supremum over $\Omega$. Then $u=0$ almost everywhere by {prf:ref}`thm-strong-maximum-principle-weak`.

(3) By {prf:ref}`thm-first-dirichlet-eigenvalue`(2) we may assume that $\varphi_1>0$ on $\Omega$. Let $\ell(v)=\int_\Omega\nabla u\cdot\nabla v\,dx-\lambda_1\langle u,v\rangle$ for $v\in H^1_0(\Omega)$. Then $\ell(v)\ge0$ for $v\ge0$, and $\ell(\varphi_1)=0$, because $\varphi_1$ is an eigenfunction and $u\in H^1_0(\Omega)$. Let $\varphi$ be a test function on $\Omega$, and let $C$ be so large that $|\varphi|\le C\varphi_1$. It exists, because the continuous function $\varphi_1$ has a positive minimum on the support of $\varphi$. Then $\ell(C\varphi_1\pm\varphi)\ge0$, so $\ell(\varphi)=0$. As the test functions are dense, $\ell=0$, and $u$ is $0$ or an eigenfunction for $\lambda_1$.
:::

:::{prf:theorem} Barta's inequality for the first eigenvalue
:label: thm-barta-inequality

Let $f$ be a twice continuously differentiable function on $\Omega$ with $f>0$.

1. We have
   $$
   \inf_\Omega\frac{-\Delta f}f\le\lambda_1.
   $$
   If $\Omega$ is connected, there is equality if and only if $f$ is an eigenfunction for $\lambda_1$.
1. If $f$ extends to a continuous function on $\overline\Omega$ that vanishes on $\partial\Omega$, then
   $$
   \lambda_1\le\sup_\Omega\frac{-\Delta f}f,
   $$
   with equality if and only if $f$ is an eigenfunction for $\lambda_1$.

:::

:::{prf:proof}
(1) Let $m$ be the infimum. We may assume that $m>-\infty$. Let $\varphi$ be a test function on $\Omega$, and let $\psi=\varphi/f$. The functions $\psi$ and $f\psi^2=\varphi^2/f$ are twice continuously differentiable with compact support, and
$$
|\nabla\varphi|^2=|f\nabla\psi+\psi\nabla f|^2=f^2|\nabla\psi|^2+\nabla f\cdot\nabla(f\psi^2).
$$
By integration by parts $\int_\Omega\nabla f\cdot\nabla(f\psi^2)\,dx=\int_\Omega(-\Delta f)f\psi^2\,dx\ge m\int_\Omega f^2\psi^2\,dx$. So
$$
\|\nabla\varphi\|^2\ge m\|\varphi\|^2+\int_\Omega f^2\,\Bigl|\nabla\frac\varphi f\Bigr|^2\,dx.
$$
The test functions are dense in $H^1_0(\Omega)$, so $R\ge m$ on $H^1_0(\Omega)\setminus\{0\}$, and $\lambda_1\ge m$. If $f$ is an eigenfunction for $\lambda_1$, then $-\Delta f/f=\lambda_1$, and there is equality. Conversely, let $\Omega$ be connected and $m=\lambda_1$, and let $(\psi_j)$ be a sequence of test functions that converges to $\varphi_1$ in $H^1(\Omega)$. The last inequality shows that
$$
\int_\Omega f^2\,\Bigl|\nabla\frac{\psi_j}f\Bigr|^2\,dx\le\|\nabla\psi_j\|^2-\lambda_1\|\psi_j\|^2\to0.
$$
On every compact subset of $\Omega$ the function $f$ has a positive minimum. So $\psi_j/f\to\varphi_1/f$ and $\nabla(\psi_j/f)\to0$ in $L^2$ on compact subsets, and $\varphi_1/f$ has the weak gradient $0$ ({prf:ref}`prop-weak-derivative-properties`(4)). It is constant by {prf:ref}`cor-zero-weak-gradient`, and so $f$ is a multiple of $\varphi_1$.

(2) Let $M$ be the supremum. We may assume that $M<\infty$. For $\varepsilon>0$ let $u_\varepsilon=(f-\varepsilon)^+$. The set where $f\ge\varepsilon$ is a compact subset of $\Omega$. So $u_\varepsilon$ belongs to $H^1_0(\Omega)$ with $\nabla u_\varepsilon=1_{\{f>\varepsilon\}}\nabla f$ ({prf:ref}`thm-truncation-continuous`, applied on a neighbourhood of this set, and {prf:ref}`prop-sobolev-zero-boundary`(2)). By mollification $u_\varepsilon$ is the limit in $H^1(\Omega)$ of test functions with supports in a fixed compact subset of $\Omega$ ({prf:ref}`lem-mollification`). Integration by parts for these test functions gives
$$
\|\nabla u_\varepsilon\|^2=\int_\Omega\nabla f\cdot\nabla u_\varepsilon\,dx=\int_\Omega(-\Delta f)\,u_\varepsilon\,dx\le M\int_\Omega f\,u_\varepsilon\,dx.
$$
So $\lambda_1\|u_\varepsilon\|^2\le M\int_\Omega fu_\varepsilon\,dx$. Since $0\le f-u_\varepsilon\le\varepsilon$ and $f$ is bounded, $\varepsilon\to0$ gives $\lambda_1\|f\|^2\le M\|f\|^2$, and $\lambda_1\le M$. If $f$ is an eigenfunction for $\lambda_1$, there is equality. Conversely, let $M=\lambda_1$. Then $\|\nabla u_\varepsilon\|^2\le\lambda_1\|f\|^2$ for all $\varepsilon$, and $u_\varepsilon\to f$ in $L^2(\Omega)$. By {prf:ref}`prop-sobolev-weak-limits`(2) and {prf:ref}`prop-sobolev-zero-boundary`(4) we get $f\in H^1_0(\Omega)$ and $\|\nabla f\|^2\le\lambda_1\|f\|^2$. So $f$ is an eigenfunction for $\lambda_1$ by {prf:ref}`thm-dirichlet-eigenvalues-min-max`(1).
:::

For example, on the unit disc the function $f(x)=1-|x|^2$ satisfies $-\Delta f/f=4/(1-|x|^2)$, and it is not an eigenfunction. So $\lambda_1>4$. Moreover $\|\nabla f\|^2=2\pi$ and $\|f\|^2=\pi/3$, so $\lambda_1<R(f)=6$. The value is $5.7831\ldots$ ({prf:ref}`ex-dirichlet-eigenvalues-boxes-balls`(3)).

## Nodal domains

The zeros of an eigenfunction divide $\Omega$ into connected open sets. The next lemma prepares a bound for their number.

:::{prf:lemma} Restriction to a component
:label: lem-components-positivity-set

Let $u\in H^1_0(\Omega)$ be continuous on $\Omega$, and let $G$ be a connected component of the open set $\{x\in\Omega:u(x)>0\}$. Then the restriction of $u$ to $G$ belongs to $H^1_0(G)$.
:::

:::{prf:proof}
Let $P$ be the set where $u>0$. The components of $P$ are open, because $\mathbb{R}^n$ is locally connected. So $G$ and $P\setminus G$ are open. Let $(\psi_j)$ be a sequence of test functions on $\Omega$ with $\psi_j\to u$ in $H^1(\Omega)$. By {prf:ref}`thm-truncation-continuous` the functions $w_j=\min(\psi_j^+,u^+)$ converge to $u^+$ in $H^1(\Omega)$. Let $\varepsilon>0$ and $w=(w_j-\varepsilon)^+$. The set $K=\{w_j\ge\varepsilon\}$ is closed in $\Omega$ and contained in the support of $\psi_j$, so it is compact. It is contained in $P$, because $w_j\le u^+$. So $K\cap G$ is compact, because $P\setminus G$ is open. There is a smooth function $\chi\colon\mathbb{R}^n\to[0,1]$ with compact support in $G$ that is equal to $1$ on a neighbourhood of $K\cap G$ ({prf:ref}`thm-decomposition-test-functions`(3)). On $G$ we have $w=\chi w$, so the restriction of $w$ to $G$ belongs to $H^1(G)$ and vanishes outside a compact subset of $G$. Hence it belongs to $H^1_0(G)$ ({prf:ref}`prop-sobolev-zero-boundary`(2)). For $\varepsilon\to0$ the functions $(w_j-\varepsilon)^+$ converge to $w_j$ in $H^1(\Omega)$, because their gradients are $1_{\{w_j>\varepsilon\}}\nabla w_j$ and $\nabla w_j=0$ almost everywhere on $\{w_j=0\}$. For $j\to\infty$ we see that the restriction of $u^+$ to $G$ is a limit of elements of $H^1_0(G)$ in $H^1(G)$. It is the restriction of $u$.
:::

:::{prf:theorem} Courant's bound for the number of nodal domains
:label: thm-courant-nodal-domains

Let $u$ be an eigenfunction for the eigenvalue $\lambda$ on $\Omega$. The *nodal domains* of $u$ are the connected components of the open set $\{x\in\Omega:u(x)\ne0\}$.

1. If $G$ is a nodal domain of $u$, then $\lambda=\lambda_1(G)$, and the restriction of $u$ to $G$ is an eigenfunction for $\lambda_1(G)$.
1. The number of nodal domains of $u$ is at most the number of the indices $j$ with $\lambda_j(\Omega)\le\lambda$.
1. Let $\Omega$ be connected, and let $k$ be the least index with $\lambda_k(\Omega)=\lambda$. Then $u$ has at most $k$ nodal domains. In particular every eigenfunction for $\lambda_2(\Omega)$ has exactly two nodal domains.

:::

:::{prf:proof}
(1) As $u$ is continuous, it has a constant sign on $G$, and $G$ is a component of $\{u>0\}$ or of $\{-u>0\}$. We may assume the first case. By {prf:ref}`lem-components-positivity-set` the restriction $w$ of $u$ to $G$ belongs to $H^1_0(G)$. For $v\in H^1_0(G)\subseteq H^1_0(\Omega)$ we have $\int_G\nabla w\cdot\nabla v\,dx=\int_\Omega\nabla u\cdot\nabla v\,dx=\lambda\int_Gwv\,dx$. So $w$ is a positive eigenfunction for $\lambda$ on the connected set $G$, and $\lambda=\lambda_1(G)$ by {prf:ref}`thm-first-dirichlet-eigenvalue`(3).

(2) Let $u$ have $m$ nodal domains $G_1,\dots,G_m$ or more, and let $U$ be their union. By (1) and {prf:ref}`prop-dirichlet-eigenvalues-domain`(4) at least $m$ of the numbers $\lambda_j(U)$ are at most $\lambda$, so $\lambda_m(U)\le\lambda$. Hence $\lambda_m(\Omega)\le\lambda$ by {prf:ref}`prop-dirichlet-eigenvalues-domain`(1). So $m$ is at most the finite number in the claim.

(3) Suppose that there are more than $k$ nodal domains. Let $U$ be the union of $k$ of them. As in (2) we have $\lambda_k(U)\le\lambda$. The set $\Omega\setminus U$ contains another nodal domain, which is open and not empty. So $\lambda_k(\Omega)<\lambda_k(U)\le\lambda$ by {prf:ref}`prop-dirichlet-eigenvalues-domain`(2), a contradiction. For $\lambda=\lambda_2(\Omega)$ we have $k=2$ by {prf:ref}`thm-first-dirichlet-eigenvalue`(2). If $u$ had only one nodal domain, then $u\ge0$ or $-u\ge0$, and $\lambda=\lambda_1(\Omega)$ by {prf:ref}`thm-first-dirichlet-eigenvalue`(3).
:::

## Comparison with the Neumann problem

The Neumann eigenvalues of $-\Delta$ are defined on [](#sec-neumann-problem): the functions $u$ and $v$ in {prf:ref}`def-dirichlet-eigenvalue` run through $H^1(\Omega)$ in the place of $H^1_0(\Omega)$.

:::{prf:proposition} Neumann eigenvalues
:label: prop-neumann-eigenvalues

Let $\Omega$ be a bounded Lipschitz domain.

1. There are numbers $0=\mu_1\le\mu_2\le\cdots$ with $\mu_k\to\infty$ and an orthonormal basis $(\psi_k)$ of $L^2(\Omega)$ such that $\psi_k$ is a Neumann eigenfunction for $\mu_k$. The Neumann eigenvalues are the numbers $\mu_k$, and the eigenspace of $\mu$ is the span of the functions $\psi_k$ with $\mu_k=\mu$. The number of $k$ with $\mu_k=0$ is the number of the connected components of $\Omega$. {prf:ref}`thm-dirichlet-eigenvalues-min-max` holds for $\mu_k$, $\psi_k$, and $H^1(\Omega)$ in the place of $\lambda_k$, $\varphi_k$, and $H^1_0(\Omega)$. We write $\mu_k(\Omega)$ for $\mu_k$.
1. We have $\mu_k(\Omega)\le\lambda_k(\Omega)$ for all $k$.
1. Let $1<c<\sqrt2$. For small $\delta>0$ the square $Q=(0,1)^2$ contains a rectangle $P$ with the sides $c$ and $\delta$, and $\mu_2(P)\le\pi^2/c^2<\pi^2=\mu_2(Q)$. So Neumann eigenvalues can increase when the set grows.

:::

:::{prf:proof}
(1) For $f\in L^2(\Omega)$ there is exactly one $Sf\in H^1(\Omega)$ with $\int_\Omega\nabla(Sf)\cdot\nabla v\,dx+\langle Sf,v\rangle=\langle f,v\rangle$ for all $v\in H^1(\Omega)$, by the Riesz–Fréchet representation theorem ({prf:ref}`thm-riesz-frechet`) for the Hilbert space $H^1(\Omega)$. The map $S\colon L^2(\Omega)\to H^1(\Omega)$ is bounded, and the inclusion of $H^1(\Omega)$ in $L^2(\Omega)$ is compact ({prf:ref}`thm-rellich-kondrachov-lipschitz`). As in the proof of {prf:ref}`thm-dirichlet-eigenfunction-basis`, $S$ is a compact, self-adjoint, and injective operator on $L^2(\Omega)$ with $\langle f,Sf\rangle=\|\nabla Sf\|^2+\|Sf\|^2$. So there is an orthonormal basis of eigenvectors $\psi_k$ with positive eigenvalues $\tau_k$ that decrease to $0$. The equation $Su=\tau u$ for $u\ne0$ means that $u$ is a Neumann eigenfunction for $\mu=1/\tau-1$. Neumann eigenvalues are not negative, because $\mu=R(u)$. For two eigenfunctions $u$ and $v$ with different eigenvalues we have $\langle u,v\rangle=0$, as before. The eigenspace of $0$ consists of the locally constant functions, and its dimension is the number of the components ({prf:ref}`prop-neumann-kernel`). The functions $(\mu_k+1)^{-1/2}\psi_k$ form an orthonormal basis of $H^1(\Omega)$. So for $u\in H^1(\Omega)$ and $c_k=\langle u,\psi_k\rangle$ we get $\|\nabla u\|^2+\|u\|^2=\sum_k(\mu_k+1)c_k^2$, that is, $\|\nabla u\|^2=\sum_k\mu_kc_k^2$. The proof of {prf:ref}`thm-dirichlet-eigenvalues-min-max` uses only this formula and applies word for word.

(2) In the second item of the minimum-maximum principle the subspaces of $H^1_0(\Omega)$ are among those of $H^1(\Omega)$.

(3) A segment of length $c$ on the diagonal of $Q$, with the centre of $Q$ as its midpoint, is a compact subset of $Q$. So the rectangle $P$ with this segment as its axis and the other side $\delta$ is contained in $Q$ for small $\delta$. Let $s\in(0,c)$ be the coordinate on $P$ in the direction of the segment. The function $u=\cos(\pi s/c)$ is orthogonal to the constant functions on $P$, and $R(u)=\pi^2/c^2$. So $\mu_2(P)\le\pi^2/c^2$ by the first item of the principle. On $Q$ the functions $\cos(m_1\pi x_1)\cos(m_2\pi x_2)$ with integers $m_1,m_2\ge0$ are Neumann eigenfunctions for $\pi^2(m_1^2+m_2^2)$, because their normal derivatives vanish on the sides ({prf:ref}`prop-natural-boundary-condition`). By {prf:ref}`ex-neumann-eigenvalues-interval` and (1) the functions $\cos(m\pi t)$ with $m\ge0$ are orthogonal in $L^2(0,1)$, and the only function in this space that is orthogonal to all of them is $0$. So the same holds for their products on $Q$, by the argument in {prf:ref}`ex-dirichlet-eigenvalues-boxes-balls`(1). Hence the Neumann eigenvalues of $Q$ are the numbers $\pi^2(m_1^2+m_2^2)$, and $\mu_2(Q)=\pi^2$.
:::

If $\Omega$ is connected, then $\mu_1=0$ is a simple eigenvalue, and $\mu_2$ is the number $\mu$ of {prf:ref}`thm-neumann-second-eigenvalue`.

## Expansions in eigenfunctions

:::{prf:corollary} Solution of the Dirichlet problem by eigenfunctions
:label: cor-eigenfunction-expansion-dirichlet

Let $f\in L^2(\Omega)$ and $\lambda\in\mathbb{R}$.

1. Let $u\in L^2(\Omega)$ and $c_k=\langle u,\varphi_k\rangle$. The function $u$ belongs to $H^1_0(\Omega)$ and has a weak Laplacian $\Delta u\in L^2(\Omega)$ if and only if $\sum_k\lambda_k^2c_k^2<\infty$. Then $-\Delta u=\sum_k\lambda_kc_k\varphi_k$ in $L^2(\Omega)$.
1. If $\lambda$ is not an eigenvalue, the equation $-\Delta u-\lambda u=f$ has exactly one weak solution $u\in H^1_0(\Omega)$. It is
   $$
   u=\sum_{k=1}^\infty\frac{\langle f,\varphi_k\rangle}{\lambda_k-\lambda}\,\varphi_k,
   $$
   where the series converges in $H^1(\Omega)$, and $\|u\|\le\|f\|/\min_k|\lambda_k-\lambda|$.
1. If $\lambda$ is an eigenvalue, there is a weak solution in $H^1_0(\Omega)$ if and only if $\langle f,\varphi_k\rangle=0$ for all $k$ with $\lambda_k=\lambda$. The solutions are then the sums of the series in item (2) over the indices with $\lambda_k\ne\lambda$ and of the elements of the eigenspace of $\lambda$.

:::

:::{prf:proof}
(1) Let $u\in H^1_0(\Omega)$ and $h\in L^2(\Omega)$ with $\int_\Omega\nabla u\cdot\nabla v\,dx=\langle h,v\rangle$ for all $v\in H^1_0(\Omega)$, that is, $h=-\Delta u$. For $v=\varphi_k$ we get $\lambda_kc_k=\langle h,\varphi_k\rangle$. So $\sum_k\lambda_k^2c_k^2=\|h\|^2$ and $h=\sum_k\lambda_kc_k\varphi_k$. Conversely, let $\sum_k\lambda_k^2c_k^2<\infty$. Since $\lambda_k\ge\lambda_1>0$, also $\sum_k\lambda_kc_k^2<\infty$, and $u\in H^1_0(\Omega)$. Let $h=\sum_k\lambda_kc_k\varphi_k\in L^2(\Omega)$. For $v\in H^1_0(\Omega)$ {prf:ref}`thm-dirichlet-eigenfunction-basis`(3) gives $\int_\Omega\nabla u\cdot\nabla v\,dx=\sum_k\lambda_kc_k\langle v,\varphi_k\rangle=\langle h,v\rangle$, because the formula for $\|\nabla u\|^2$ determines the inner product.

(2), (3) A function $u\in H^1_0(\Omega)$ is a weak solution if and only if $-\Delta u=\lambda u+f$ as a weak Laplacian. By (1) this holds if and only if $(\lambda_k-\lambda)c_k=\langle f,\varphi_k\rangle$ for all $k$. Indeed these equations imply $\sum_k\lambda_k^2c_k^2<\infty$, since $\lambda_kc_k=\lambda c_k+\langle f,\varphi_k\rangle$. They determine $c_k$ for $\lambda_k\ne\lambda$, and for $\lambda_k=\lambda$ they say that $\langle f,\varphi_k\rangle=0$ and leave $c_k$ free. The numbers $\langle f,\varphi_k\rangle/(\lambda_k-\lambda)$ are square summable, because $|\lambda_k-\lambda|$ has a positive minimum over the indices with $\lambda_k\ne\lambda$. The series converges in $H^1(\Omega)$ by {prf:ref}`thm-dirichlet-eigenfunction-basis`(3), and the estimate for $\|u\|$ follows from $\|u\|^2=\sum_kc_k^2$.
:::

The condition in (3) is the one of {prf:ref}`cor-dirichlet-fredholm-alternative`. The expansion of solutions of the heat equation in eigenfunctions is treated on [](#sec-heat-equation-bounded-domains).

% history

Rayleigh quotients describe the eigenvalues of symmetric matrices, compact operators, and
semibounded operators alike. According to Schmüdgen, the minimum-maximum principle was first
stated by Fischer for spaces of finite dimension, and Courant and Weyl discovered its use for
eigenvalue problems of analysis {cite:p}`Schmudgen2012`. The book of Schmüdgen contains the
principle for semibounded self-adjoint operators, and uses it to prove Weyl's formula for the
asymptotic growth of the Dirichlet eigenvalues. The survey of Grebenkov and Nguyen collects the
basic properties of the eigenvalues for the Dirichlet, Neumann, and Robin conditions, the explicit
eigenfunctions on intervals, boxes, and balls, and the counterexample in
{prf:ref}`prop-neumann-eigenvalues`(3) {cite:p}`GrebenkovNguyen2013`.

The proof of {prf:ref}`thm-dirichlet-eigenfunction-basis` by the compact inverse operator is the
one in the book of Brezis {cite:p}`Brezis2011`. Einsiedler and Ward prove the theorem in the same
way, with a proof of the compactness on the torus, and treat boxes in an exercise
{cite:p}`EinsiedlerWard2017`.

Barta gave the bounds for the first eigenvalue in {prf:ref}`thm-barta-inequality` in 1937, as
Bessa and Montenegro report {cite:p}`BessaMontenegro2007`. They extend the lower bound to
manifolds without a condition on the boundary, with the divergence of a vector field in the place
of the quotient. The proof of the first item given here writes a test function as a product with
$f$.

Bérard and Helffer attribute the bound for the number of nodal domains to a paper of Courant of
1923 {cite:p}`BerardHelffer2018`. They discuss whether the bound also holds for linear
combinations of the first eigenfunctions, a claim made in a footnote of the book of Courant and
Hilbert, and give simple counterexamples.

The relation between the first eigenvalue and the maximum principle is used in the theory of
semilinear elliptic equations. The book of Ambrosetti and Arcoya states it without proof, together
with the simplicity of the first eigenvalue, for equations with a weight function
{cite:p}`AmbrosettiArcoya2011`.

% formalisation-note

The sequence of the Dirichlet eigenvalues with a basis of eigenfunctions, the minimum-maximum principle, the comparison of the eigenvalues of two sets, and the eigenvalues of a box are formalised in Tau Ceti (by the Tau Ceti contributors), in the folder `TauCeti/Analysis/PDE/Spectrum`. The Neumann eigenvalues are in its folder `Mixed`, as a case of problems with the boundary values zero on a part of the boundary. Expansions in eigenvectors and the minimum-maximum principle for forms on abstract Hilbert spaces are in the folder `TauCeti/Analysis/InnerProductSpace/Variational`. The maximum principle for coercive forms and the strong maximum principle for weak solutions, from which a part of {prf:ref}`thm-maximum-principle-first-eigenvalue` follows, are in the folder `MaximumPrinciple` in `TauCeti/Analysis/PDE`. The properties of the first eigenfunction, Barta's inequality, and Courant's theorem were not found in Tau Ceti or Mathlib at the commits linked here.
