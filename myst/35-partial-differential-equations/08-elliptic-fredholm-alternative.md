(sec-elliptic-fredholm-alternative)=
# The Fredholm alternative for elliptic equations

A square system of linear equations is solvable for every right-hand side if the homogeneous system has only the solution zero. If it has others, the system is solvable exactly for the right-hand sides that are orthogonal to the solutions of the transposed homogeneous system. Linear elliptic boundary value problems on bounded domains behave in the same way, although their unknown is a function: the solutions of the homogeneous problem form a space of finite dimension, the homogeneous adjoint problem has equally many independent solutions, and they give the conditions for solvability. The reason is that such a problem differs from a uniquely solvable one by a compact operator. For example, $-u''-u=f$ has a solution on $(0,\pi)$ with $u(0)=u(\pi)=0$ if and only if $\int_0^\pi f(x)\sin x\,dx=0$. On the whole space the inclusion that makes the operator compact is missing, and the alternative fails.

This page contains:

* the Fredholm alternative for bilinear forms that are coercive up to a compact term ({prf:ref}`thm-form-fredholm-alternative`);
* the homogeneous adjoint problem ({prf:ref}`def-adjoint-boundary-problem`) and the alternative for boundary value problems ({prf:ref}`thm-elliptic-fredholm-alternative`), with the cases of the Dirichlet problem and of the mixed and the Neumann problem ({prf:ref}`cor-dirichlet-fredholm-alternative` and {prf:ref}`cor-neumann-fredholm-alternative`);
* resonance on an interval ({prf:ref}`ex-resonance-interval`);
* operators with constant coefficients and a term of first order ({prf:ref}`prop-constant-drift`), and examples in which the homogeneous problem and its adjoint have different solutions ({prf:ref}`ex-adjoint-kernel-interval` and {prf:ref}`ex-adjoint-kernel-neumann`);
* the equation $-\Delta u=f$ in $H^1(\mathbb{R}^n)$, for which the alternative fails ({prf:ref}`thm-poisson-whole-space-solvability` and {prf:ref}`ex-poisson-indicator-ball`).

**Conventions.** The conventions of [](#sec-sobolev-spaces), [](#sec-dirichlet-problem), and [](#sec-neumann-problem) are in force: the set $\Omega\subseteq\mathbb{R}^n$ is open and not empty, functions are real-valued, and the coefficients of operators are measurable. Throughout, $L$ is a uniformly elliptic operator in divergence form on $\Omega$ with coefficients $A$, $b$, and $c$ and constants $\lambda$, $\Lambda$, $\beta$, and $\gamma$ ({prf:ref}`def-uniformly-elliptic`), so
$$
Lu=-\operatorname{div}(A\nabla u)+b\cdot\nabla u+cu,
$$
and $a_L$ is its bilinear form ({prf:ref}`def-elliptic-form`). No condition is imposed on the sign of $c$. Hilbert spaces are real.

## The alternative for bilinear forms

:::{prf:theorem} Fredholm alternative for bilinear forms
:label: thm-form-fredholm-alternative

Let $V$ and $H$ be Hilbert spaces, and let $J\colon V\to H$ be a compact operator. Let $a$ be a bounded bilinear form on $V$, and let $\alpha>0$ and $\mu\ge0$ be numbers with
$$
a(v,v)\ge\alpha\|v\|^2-\mu\|Jv\|^2\qquad\text{for all }v\in V.
$$
Let $N$ be the space of all $u\in V$ with $a(u,v)=0$ for all $v\in V$, and let $N^*$ be the space of all $w\in V$ with $a(v,w)=0$ for all $v\in V$.

1. The spaces $N$ and $N^*$ have the same finite dimension.
1. For $\ell\in V^*$ there is $u\in V$ with $a(u,v)=\ell(v)$ for all $v\in V$ if and only if $\ell(w)=0$ for all $w\in N^*$. If $u$ is such an element, the others are the elements of $u+N$.
1. If $N=\{0\}$, then for every $\ell\in V^*$ there is exactly one $u\in V$ with $a(u,v)=\ell(v)$ for all $v\in V$. There is a constant $C$ with $\|u\|\le C\|\ell\|$ for all $\ell$.
1. Let $\Sigma$ be the set of all $\kappa\in\mathbb{R}$ for which there is $u\ne0$ in $V$ with $a(u,v)=\kappa\langle Ju,Jv\rangle$ for all $v\in V$. Then $\Sigma\subseteq(-\mu,\infty)$, and $\Sigma$ is finite or consists of the terms of a sequence that tends to $\infty$.

:::

:::{prf:proof}
The bilinear form $a(u,v)+\mu\langle Ju,Jv\rangle$ is bounded and coercive with constant $\alpha$. By {prf:ref}`thm-lax-milgram`(1) there is an isomorphism $B$ of $V$ onto $V$ with
$$
a(u,v)+\mu\langle Ju,Jv\rangle=\langle Bu,v\rangle\qquad\text{for all }u,v\in V.
$$
Let $K=B^{-1}J^*J$, which is compact by {prf:ref}`prop-compact-operator-ideal`, and let $P=B(I-\mu K)=B-\mu J^*J$. Then $a(u,v)=\langle Pu,v\rangle$ for all $u,v\in V$. The operator $I-\mu K$ is a Fredholm operator of index $0$ by {prf:ref}`prop-identity-minus-compact-index`, and so is $P$, because $B$ is an isomorphism ({prf:ref}`thm-index-product`).

(1) We have $N=\ker P$. As $a(v,w)=\langle Pv,w\rangle$, the space $N^*$ is the orthogonal complement of the range $PV$. The range is closed by {prf:ref}`prop-fredholm-closed-range`, so the dimension of $N^*$ is the codimension of $PV$. This is the dimension of $N$, because the index is $0$, and it is finite.

(2) By {prf:ref}`thm-riesz-frechet` there is $z\in V$ with $\ell(v)=\langle v,z\rangle$ for all $v\in V$. So $a(u,v)=\ell(v)$ for all $v\in V$ if and only if $Pu=z$. As $PV$ is closed, it is the orthogonal complement of $N^*$. So such an element $u$ exists if and only if $\ell(w)=\langle w,z\rangle=0$ for all $w\in N^*$. The last claim is clear.

(3) If $N=\{0\}$, then $N^*=\{0\}$ by (1), so $P$ is bijective by (2). Since $PV$ is closed and $P$ is injective, there is $C$ with $\|u\|\le C\|Pu\|$ for all $u\in V$ ({prf:ref}`prop-closed-range-bounded-below`). As $\|z\|=\|\ell\|$, this is the claim.

(4) Let $\kappa\in\Sigma$ and let $u$ be as in the definition of $\Sigma$. For $v=u$ we find $\alpha\|u\|^2\le(\kappa+\mu)\|Ju\|^2$, so $\kappa+\mu>0$. Moreover, the condition on $u$ means that $Bu=(\kappa+\mu)J^*Ju$, that is, $Ku=(\kappa+\mu)^{-1}u$. So $(\kappa+\mu)^{-1}$ is an eigenvalue of the compact operator $K$. By {prf:ref}`thm-compact-operator-spectrum`, or because $V$ is finite-dimensional, $K$ has only finitely many eigenvalues $\rho$ with $\rho\ge r$, for every $r>0$. So $\Sigma$ has only finitely many elements $\kappa$ with $\kappa+\mu\le1/r$.
:::

## Boundary value problems

:::{prf:definition} Homogeneous adjoint problem
:label: def-adjoint-boundary-problem

Let $V$ be a closed linear subspace of $H^1(\Omega)$. We write $N(L,V)$ for the space of all $u\in V$ with $a_L(u,v)=0$ for all $v\in V$, that is, for the space of the weak solutions of the homogeneous problem $Lu=0$ in $V$. The *homogeneous adjoint problem* asks for the functions $w\in V$ with
$$
a_L(v,w)=0\qquad\text{for all }v\in V.
$$
The space of these functions is denoted by $N^*(L,V)$.
:::

If the matrices $A(x)$ are symmetric and $b=0$, the form $a_L$ is symmetric, and $N^*(L,V)=N(L,V)$. In general $a_L(v,w)=\int_\Omega(A^{\mathsf T}\nabla w+wb)\cdot\nabla v\,dx+\int_\Omega cvw\,dx$, so for $V=H^1_0(\Omega)$ the homogeneous adjoint problem is the weak form of
$$
-\operatorname{div}(A^{\mathsf T}\nabla w+wb)+cw=0\ \text{ in }\Omega,\qquad w=0\ \text{ on }\partial\Omega.
$$
If $b$ is constant, the equation is $-\operatorname{div}(A^{\mathsf T}\nabla w)-b\cdot\nabla w+cw=0$.

:::{prf:theorem} Fredholm alternative for elliptic boundary value problems
:label: thm-elliptic-fredholm-alternative

Let $V$ be a closed linear subspace of $H^1(\Omega)$ such that the inclusion of $V$ in $L^2(\Omega)$ is a compact operator.

1. The spaces $N(L,V)$ and $N^*(L,V)$ have the same finite dimension.
1. Let $g\in H^1(\Omega)$ and $\ell\in V^*$. There is a function $u\in g+V$ with
   $$
   a_L(u,v)=\ell(v)\qquad\text{for all }v\in V
   $$
   if and only if $\ell(w)=a_L(g,w)$ for all $w\in N^*(L,V)$. If $u$ is such a function, the others are the functions in $u+N(L,V)$.
1. If $N(L,V)=\{0\}$, there is exactly one such function $u$ for all $g$ and $\ell$. There is a constant $C$ with $\|u\|_{1,2}\le C(\|\ell\|+\|g\|_{1,2})$ for all $g$ and $\ell$.
1. The set of the numbers $\kappa\in\mathbb{R}$ for which there is $u\ne0$ in $V$ with
   $$
   a_L(u,v)=\kappa\int_\Omega uv\,dx\qquad\text{for all }v\in V
   $$
   is bounded below, and it is finite or consists of the terms of a sequence that tends to $\infty$.

:::

:::{prf:proof}
Let $J$ be the inclusion of $V$ in $L^2(\Omega)$. By {prf:ref}`prop-elliptic-form-estimates` the form $a_L$ is bounded on $V$, and
$$
a_L(v,v)\ge\frac\lambda2\|v\|_{1,2}^2-\Bigl(\frac{\beta^2}{2\lambda}+\gamma+\frac\lambda2\Bigr)\|v\|_2^2\qquad\text{for all }v\in V.
$$
So {prf:ref}`thm-form-fredholm-alternative` applies to $a_L$ on $V$, and it gives (1) and (4). A function $u=g+z$ with $z\in V$ has the property in (2) if and only if $a_L(z,v)=\ell(v)-a_L(g,v)$ for all $v\in V$. The right-hand side is a bounded linear functional of $v$ with norm at most $\|\ell\|+(\Lambda+\beta+\gamma)\|g\|_{1,2}$. So (2) and (3) follow from the same parts of {prf:ref}`thm-form-fredholm-alternative`.
:::

By (3), it is enough to prove that the solutions are unique in order to prove that they exist. For $c\ge0$ the solutions of the Dirichlet problem are unique by the maximum principle, and in this way one obtains {prf:ref}`thm-dirichlet-problem-nonnegative`. By (4), applied to $L$, the problem for the operator $L-\kappa$ is uniquely solvable for all real $\kappa$ except for the terms of a sequence.

:::{prf:corollary} Fredholm alternative for the Dirichlet problem
:label: cor-dirichlet-fredholm-alternative

Let $\Omega$ be bounded. Then {prf:ref}`thm-elliptic-fredholm-alternative` holds for $V=H^1_0(\Omega)$. In particular, for $f\in L^2(\Omega)$ the Dirichlet problem
$$
Lu=f\ \text{ in }\Omega,\qquad u=0\ \text{ on }\partial\Omega
$$
has a weak solution if and only if $\int_\Omega fw\,dx=0$ for all $w\in N^*(L,H^1_0(\Omega))$.
:::

:::{prf:proof}
The inclusion of $H^1_0(\Omega)$ in $L^2(\Omega)$ is compact by {prf:ref}`thm-rellich-kondrachov`.
:::

:::{prf:corollary} Fredholm alternative for the mixed and the Neumann problem
:label: cor-neumann-fredholm-alternative

Let $\Omega$ be a bounded Lipschitz domain in $\mathbb{R}^n$ with $n\ge2$, and let $\Gamma\subseteq\partial\Omega$ be a Borel set. Then {prf:ref}`thm-elliptic-fredholm-alternative` holds for $V=H^1_\Gamma(\Omega)$. In particular, for $f\in L^2(\Omega)$, $h\in L^2(\partial\Omega\setminus\Gamma)$, and $g\in H^1(\Omega)$ the mixed problem
$$
Lu=f\ \text{ in }\Omega,\qquad u=g\ \text{ on }\Gamma,\qquad A\nabla u\cdot\nu=h\ \text{ on }\partial\Omega\setminus\Gamma
$$
has a weak solution if and only if
$$
\int_\Omega fw\,dx+\int_{\partial\Omega\setminus\Gamma}h\,Tw\,d\sigma=a_L(g,w)\qquad\text{for all }w\in N^*(L,H^1_\Gamma(\Omega)).
$$
For $\Gamma=\emptyset$ this is the Neumann problem, with $V=H^1(\Omega)$ and $g=0$.
:::

:::{prf:proof}
The space $H^1_\Gamma(\Omega)$ is a closed subspace of $H^1(\Omega)$ by {prf:ref}`prop-sobolev-partial-boundary`(1), and it is equal to $H^1(\Omega)$ for $\Gamma=\emptyset$ by {prf:ref}`prop-sobolev-partial-boundary`(2). The inclusion of $H^1(\Omega)$ in $L^2(\Omega)$ is compact by {prf:ref}`thm-rellich-kondrachov-lipschitz`, and so is its restriction to $H^1_\Gamma(\Omega)$.
:::

For $Lu=-\operatorname{div}(A\nabla u)$, $\Gamma=\emptyset$, and a connected set $\Omega$ both spaces of homogeneous solutions consist of the constant functions, and the corollary gives the condition of compatibility of {prf:ref}`thm-neumann-problem`.

:::{prf:example} Resonance on an interval
:label: ex-resonance-interval

Let $\Omega=(a,b)$ be a bounded interval, $\kappa\in\mathbb{R}$, and $Lu=-u''-\kappa u$. For $k\ge1$ let
$$
\kappa_k=\Bigl(\frac{k\pi}{b-a}\Bigr)^2,\qquad s_k(x)=\sin\frac{k\pi(x-a)}{b-a}.
$$

1. If $u\in H^1_0(a,b)$ is a weak solution of $Lu=0$, the weak derivative of $u'$ is $-\kappa u$. So $u$ is equal to a twice continuously differentiable function on $[a,b]$ with $u''=-\kappa u$ and $u(a)=u(b)=0$. There is such a function $u\ne0$ if and only if $\kappa=\kappa_k$ for some $k\ge1$, and then it is a multiple of $s_k$.
1. If $\kappa$ is none of the numbers $\kappa_k$, then for every $\ell\in H^{-1}(a,b)$ the equation $Lu=\ell$ has exactly one weak solution in $H^1_0(a,b)$. This includes numbers $\kappa>\kappa_1$, for which the form $a_L$ is not coercive on $H^1_0(a,b)$, because $a_L(s_1,s_1)=(\kappa_1-\kappa)\|s_1\|_2^2<0$.
1. Let $\kappa=\kappa_k$ and $f\in L^2(a,b)$. The form $a_L$ is symmetric. So $-u''-\kappa_ku=f$ has a weak solution in $H^1_0(a,b)$ if and only if $\int_a^bf\,s_k\,dx=0$. For $f=s_m$ with $m\ne k$ the weak solutions are the functions $(\kappa_m-\kappa_k)^{-1}s_m+ts_k$ with $t\in\mathbb{R}$.
1. On $(0,\pi)$ we have $\kappa_1=1$ and $s_1(x)=\sin x$. The equation $-u''-u=1$ has no weak solution in $H^1_0(0,\pi)$, because $\int_0^\pi\sin x\,dx=2$. The weak solutions of $-u''-u=\sin2x$ in this space are the functions $\frac13\sin2x+t\sin x$ with $t\in\mathbb{R}$.

:::

## Terms of first order

Let the coefficients of $L$ be constant. A term of first order can be removed by an exponential factor, and the factor for the adjoint problem is the inverse one. The matrix $A+A^{\mathsf T}$ is positive definite, so there is exactly one $q\in\mathbb{R}^n$ with $(A+A^{\mathsf T})q=b$, and $b\cdot q=2\,Aq\cdot q$.

:::{prf:proposition} Constant coefficients
:label: prop-constant-drift

Let $\Omega$ be bounded, and let $A$, $b$, and $c$ be constant. Let $q\in\mathbb{R}^n$ be the vector with $(A+A^{\mathsf T})q=b$, let $e(x)=\exp(q\cdot x)$, and let
$$
Mv=-\operatorname{div}(A\nabla v)+(c+Aq\cdot q)\,v.
$$

1. We have $a_L(ev,e^{-1}\psi)=a_M(v,\psi)$ for all $v,\psi\in H^1(\Omega)$ of which at least one belongs to $H^1_0(\Omega)$.
1. We have $N(L,H^1_0(\Omega))=\{ev:v\in N(M,H^1_0(\Omega))\}$ and $N^*(L,H^1_0(\Omega))=\{e^{-1}\psi:\psi\in N^*(M,H^1_0(\Omega))\}$.
1. For $f\in L^2(\Omega)$ the equation $Lu=f$ has a weak solution in $H^1_0(\Omega)$ if and only if $\int_\Omega f\,e^{-1}\psi\,dx=0$ for all $\psi\in N^*(M,H^1_0(\Omega))$.

:::

:::{prf:proof}
(1) The function $e$ and its derivatives are bounded on $\Omega$, and so are $e^{-1}$ and its derivatives. So multiplication by $e$ is an isomorphism of $H^1(\Omega)$ onto itself that maps $H^1_0(\Omega)$ onto itself. Its inverse is the multiplication by $e^{-1}$. By {prf:ref}`prop-weak-derivative-properties`(3) we have $\nabla(ev)=e(\nabla v+vq)$ and $\nabla(e^{-1}\psi)=e^{-1}(\nabla\psi-\psi q)$, so
$$
\begin{aligned}
A\nabla(ev)\cdot\nabla(e^{-1}\psi)&=A\nabla v\cdot\nabla\psi-(A\nabla v\cdot q)\,\psi+(Aq\cdot\nabla\psi)\,v-(Aq\cdot q)\,v\psi,\\
(b\cdot\nabla(ev))\,e^{-1}\psi&=(b\cdot\nabla v)\,\psi+2\,(Aq\cdot q)\,v\psi.
\end{aligned}
$$
As $b\cdot\nabla v=Aq\cdot\nabla v+A\nabla v\cdot q$, the sum of the two is
$$
A\nabla v\cdot\nabla\psi+(Aq\cdot q)\,v\psi+Aq\cdot(v\nabla\psi+\psi\nabla v).
$$
It remains to show that $\int_\Omega(v\,\partial_i\psi+\psi\,\partial_iv)\,dx=0$ for all $i$. If one of the two functions is a test function on $\Omega$, this is the definition of the weak derivative of the other one. In general it follows because the test functions are dense in $H^1_0(\Omega)$.

(2) This follows from (1), because $\psi\mapsto e^{-1}\psi$ and $v\mapsto ev$ map $H^1_0(\Omega)$ onto itself.

(3) This is {prf:ref}`cor-dirichlet-fredholm-alternative` together with (2).
:::

:::{prf:example} Different solutions of the adjoint problem
:label: ex-adjoint-kernel-interval

Let $\Omega=(0,\pi)$ and $\beta\ne0$, and let $Lu=-u''+2\beta u'-(1+\beta^2)u$. In {prf:ref}`prop-constant-drift` we have $q=\beta$ and $Mv=-v''-v$. By {prf:ref}`ex-resonance-interval` the weak solutions of $Mv=0$ in $H^1_0(0,\pi)$ are the multiples of $\sin x$. So the weak solutions of $Lu=0$ in $H^1_0(0,\pi)$ are the multiples of $e^{\beta x}\sin x$, the solutions of the homogeneous adjoint problem are the multiples of $e^{-\beta x}\sin x$, and $Lu=f$ has a weak solution in $H^1_0(0,\pi)$ if and only if
$$
\int_0^\pi f(x)\,e^{-\beta x}\sin x\,dx=0.
$$
Orthogonality to the solutions of $Lu=0$ is a different condition. Let $f_\pm(x)=e^{\pm\beta x}\cos x$. We have $\int_0^\pi\sin x\cos x\,dx=0$ and
$$
\int_0^\pi e^{\pm2\beta x}\sin x\cos x\,dx=\frac{1-e^{\pm2\beta\pi}}{4(1+\beta^2)}\ne0.
$$
So $Lu=f_+$ has a weak solution, namely $-\frac12xe^{\beta x}\sin x$, although $f_+$ is not orthogonal to $e^{\beta x}\sin x$. The function $f_-$ is orthogonal to $e^{\beta x}\sin x$, but $Lu=f_-$ has no weak solution.
:::

:::{prf:example} The Neumann problem with a term of first order
:label: ex-adjoint-kernel-neumann

Let $\Omega=(0,1)$, $\beta\in\mathbb{R}$, $Lu=-u''+\beta u'$, and $V=H^1(0,1)$. The inclusion of $V$ in $L^2(0,1)$ is compact by {prf:ref}`thm-rellich-kondrachov-lipschitz`, so {prf:ref}`thm-elliptic-fredholm-alternative` applies. A function $w\in V$ solves the homogeneous adjoint problem if and only if
$$
\int_0^1v'\,(w'+\beta w)\,dx=0\qquad\text{for all }v\in H^1(0,1).
$$
Every function in $L^2(0,1)$ is the derivative of some $v\in H^1(0,1)$ ({prf:ref}`thm-sobolev-one-variable`(1)), so this means that $w'=-\beta w$, that is, $w$ is a multiple of $e^{-\beta x}$. Hence $N(L,V)$ also has dimension $1$, and it consists of the constant functions. For $f\in L^2(0,1)$ the equation $-u''+\beta u'=f$ has a weak solution with $u'(0)=u'(1)=0$ if and only if $\int_0^1f(x)\,e^{-\beta x}\,dx=0$. For $\beta\ne0$ this is not the condition $\int_0^1f\,dx=0$, which belongs to the equation $-u''=f$ (compare {prf:ref}`thm-neumann-problem`).
:::

## The whole space

If $\Omega$ is not bounded, uniqueness does not imply existence. We consider the operator $-\Delta$ on $\mathbb{R}^n$. As the test functions are dense in $H^1(\mathbb{R}^n)$, a function $u\in H^1(\mathbb{R}^n)$ satisfies $-\Delta u=f$ weakly for a function $f\in L^2(\mathbb{R}^n)$ if and only if $\int\nabla u\cdot\nabla v\,dx=\int fv\,dx$ for all $v\in H^1(\mathbb{R}^n)$.

:::{prf:theorem} Poisson's equation in $H^1(\mathbb{R}^n)$
:label: thm-poisson-whole-space-solvability

Let $f\in L^2(\mathbb{R}^n)$ vanish almost everywhere outside a bounded set.

1. For every $n$, the only function $u\in H^1(\mathbb{R}^n)$ with $-\Delta u=0$ weakly is $u=0$.
1. Let $n\le4$ and $\int f\,dx\ne0$. Then there is no function $u\in L^2(\mathbb{R}^n)$ with $-\Delta u=f$ weakly.
1. Let $n\ge5$. Then the Newtonian potential $Nf$ belongs to $H^1(\mathbb{R}^n)$, and it is the only function $u\in H^1(\mathbb{R}^n)$ with $-\Delta u=f$ weakly.

:::

:::{prf:proof}
(1) We test the equation with $u$ and find $\nabla u=0$. So $u$ is constant ({prf:ref}`prop-neumann-kernel`(1)), and the only constant function in $L^2(\mathbb{R}^n)$ is $0$.

(2) Let $u\in L^2(\mathbb{R}^n)$ satisfy $-\Delta u=f$ weakly. Let $\psi$ be a test function on $\mathbb{R}^n$ that is equal to $1$ on $B(0,1)$, and let $\psi_R(x)=\psi(x/R)$ for $R\ge1$. Then
$$
\int f\,\psi_R\,dx=-\int u\,\Delta\psi_R\,dx.
$$
As $f$ is integrable, the left-hand side tends to $\int f\,dx$ for $R\to\infty$. The function $\Delta\psi_R$ vanishes on $B(0,R)$, and $\|\Delta\psi_R\|_2=R^{n/2-2}\|\Delta\psi\|_2\le\|\Delta\psi\|_2$ because $n\le4$. So the absolute value of the right-hand side is at most
$$
\|\Delta\psi\|_2\,\Bigl(\int_{\{|x|\ge R\}}|u|^2\,dx\Bigr)^{1/2},
$$
and this tends to $0$. Hence $\int f\,dx=0$.

(3) Let $f$ vanish almost everywhere outside $B(0,R)$. By {prf:ref}`thm-newtonian-potential`(1) we have $-\Delta(Nf)=f$ weakly, and $\nabla(Nf)$ is the convolution of $\nabla G$ with $f$. For $|x|<2R$ the values $Nf(x)$ and $\nabla(Nf)(x)$ do not change if $G$ and $\nabla G$ are replaced by $0$ outside $B(0,3R)$. The functions obtained in this way are integrable by {prf:ref}`lem-newtonian-kernel`(3). So $Nf$ and $\nabla(Nf)$ are square integrable on $B(0,2R)$ by {prf:ref}`prop-young-convolution`. For $|x|\ge2R$ and $|y|<R$ we have $|x-y|\ge|x|/2$. So there is a constant $C$ with
$$
|Nf(x)|\le C|x|^{2-n}\,\|f\|_1\quad\text{and}\quad|\nabla(Nf)(x)|\le C|x|^{1-n}\,\|f\|_1\qquad\text{for }|x|\ge2R.
$$
The function $|x|^{2-n}$ is square integrable on $\{|x|\ge2R\}$ because $2(n-2)>n$, and so is $|x|^{1-n}$. Hence $Nf\in H^1(\mathbb{R}^n)$. Uniqueness follows from (1).
:::

The form $\int\nabla u\cdot\nabla v\,dx$ on $H^1(\mathbb{R}^n)$ is symmetric and satisfies the inequality in {prf:ref}`thm-form-fredholm-alternative` for the inclusion $J$ of $H^1(\mathbb{R}^n)$ in $L^2(\mathbb{R}^n)$, with $\alpha=\mu=1$. The homogeneous problem has only the solution $0$. So the theorem would give a solution for every right-hand side if $J$ were compact.

:::{prf:example} The indicator function of a ball
:label: ex-poisson-indicator-ball

Let $n\ge3$, and let $f$ be the indicator function of the unit ball $B(0,1)$. By {prf:ref}`prop-potential-sphere-ball` its Newtonian potential is
$$
Nf(x)=\frac{|x|^{2-n}}{n(n-2)}\ \text{ for }|x|\ge1,\qquad Nf(x)=\frac1{n(n-2)}+\frac{1-|x|^2}{2n}\ \text{ for }|x|\le1.
$$
For $n\ge5$ this is the only solution of $-\Delta u=f$ in $H^1(\mathbb{R}^n)$. For $n=3$ and $n=4$ the gradient of $Nf$ is square integrable, but $Nf$ is not, and there is no solution in $L^2(\mathbb{R}^n)$.
:::

% history

Fredholm proved the alternative in 1903 for integral equations {cite:p}`Fredholm1903`. The
boundary value problems for the Laplace equation can be reduced to such equations on the boundary,
and in this form Kellogg's book of 1929 treats the Dirichlet and the Neumann problem
{cite:p}`Kellogg1929`.

In 1951 Vishik proved the three theorems of Fredholm for the Dirichlet problem for strongly
elliptic systems of any even order, with boundary values in the sense of Sobolev
{cite:p}`Vishik1951`. The first is the alternative, the second says that the homogeneous problem
and its adjoint have the same finite number of independent solutions, and the third gives the
condition of orthogonality. Vishik also showed that the spectrum is discrete, and wrote that these
properties were known for one equation of second order. In 1953 Gårding solved the Dirichlet
problem for elliptic equations of higher order in a Hilbert space of functions. An inequality for
the bilinear form, which now bears Gårding's name, shows that the problem is uniquely solvable
after a multiple of the unknown function has been added, and the original problem becomes an
equation $g'+Rg'=\tilde g$ with a completely continuous operator $R$, to which the theorems of
Fredholm apply. The paper says that for equations of second order this adds nothing new, and it
refers to Vishik {cite:p}`Garding1953`.

In 1965 Stampacchia proved the alternative for the Dirichlet problem for operators of second order
with discontinuous coefficients. The homogeneous problem and the homogeneous adjoint problem have
solution spaces of the same finite dimension, and the exceptional values of the parameter form a
discrete countable set {cite:p}`Stampacchia1965`. Gilbarg and Trudinger attribute the result to
Ladyzhenskaya and Ural'tseva and to Stampacchia. Their proof is close to the one on this page, and
they deduce from it the existence of solutions for $c\ge0$ by means of the maximum principle
{cite:p}`GilbargTrudinger2001`. Brezis states the alternative for right-hand sides in
$L^2(\Omega)$ {cite:p}`Brezis2011`.

% formalisation-note

The results are formalised in Tau Ceti: the alternative for bilinear forms in `Compatibility.lean` and `Fredholm.lean` of the folder `TauCeti/Analysis/InnerProductSpace/Variational`, and the boundary value problems in the folder `TauCeti/Analysis/PDE`, in `FredholmAlternative.lean` (Dirichlet problem), `FredholmAlternative/Mixed.lean` (mixed problem), `FredholmAlternative/Interval.lean` and `FredholmAlternative/ConstantDrift.lean` (examples on intervals and constant coefficients), and `FredholmAlternative/WholeSpace.lean` (by the Tau Ceti contributors). Tau Ceti proves {prf:ref}`thm-poisson-whole-space-solvability`(2) for functions in $H^1(\mathbb{R}^n)$ with $n\le2$. Part (3) and {prf:ref}`ex-adjoint-kernel-neumann` are not formalised.
