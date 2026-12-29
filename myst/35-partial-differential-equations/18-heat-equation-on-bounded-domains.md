(sec-heat-equation-bounded-domains)=
# The heat equation on bounded domains

The heat equation $\partial_tu=\Delta u$ on a bounded open set $\Omega$ describes the temperature in a body whose initial temperature is given and whose surface is kept at the temperature zero. For every square integrable initial temperature there is exactly one weak solution. Its expansion in the eigenfunctions $\varphi_k$ of the Laplacian shows that each coefficient decays like $e^{-\lambda_kt}$ with the eigenvalue $\lambda_k$. So the solution becomes smooth at once, it tends to zero like $e^{-\lambda_1t}$, and its shape approaches that of the first eigenfunction. The solution is an integral of the initial temperature against a heat kernel, which is positive, symmetric, and not greater than the heat kernel of the whole space. If the body is insulated instead, the total heat is preserved, and the temperature tends to its mean value. Two solutions that agree at some time agree at all earlier times, although the equation cannot be solved backwards in general.

This page contains:

* weak solutions ({prf:ref}`def-weak-solution-heat-equation`), existence, uniqueness, and the expansion in eigenfunctions ({prf:ref}`thm-dirichlet-heat-existence`), and solutions with initial values in $H^1_0(\Omega)$ ({prf:ref}`prop-dirichlet-heat-strong-solutions`);
* classical solutions ({prf:ref}`prop-classical-heat-solutions-weak`), and the maximum principle and comparison with other sets ({prf:ref}`thm-dirichlet-heat-maximum-principle`);
* the heat kernel of $\Omega$ ({prf:ref}`thm-dirichlet-heat-kernel`) and a lower bound for all eigenvalues ({prf:ref}`cor-dirichlet-eigenvalues-lower-bound`);
* smoothness inside, up to the boundary, and up to the initial time ({prf:ref}`thm-dirichlet-heat-smoothing`);
* the behaviour for large times ({prf:ref}`thm-dirichlet-heat-decay`), and the insulated body ({prf:ref}`thm-neumann-heat-equation`);
* backward uniqueness ({prf:ref}`thm-heat-backward-uniqueness`), and the interval ({prf:ref}`ex-heat-equation-interval`).

**Conventions.** The conventions of [](#sec-eigenvalues-of-the-laplacian) are in force. So functions are real-valued, $\Omega\subseteq\mathbb{R}^n$ is a bounded open set that is not empty, $\langle u,v\rangle=\int_\Omega uv\,dx$ and $\|u\|$ are the inner product and the norm of $L^2(\Omega)$, and $(\varphi_k)$ is an orthonormal basis of eigenfunctions for the Dirichlet eigenvalues $0<\lambda_1\le\lambda_2\le\cdots$ of $-\Delta$ on $\Omega$, as in {prf:ref}`thm-dirichlet-eigenfunction-basis`. The space $H^1_0(\Omega)$ has the inner product $\int_\Omega\nabla u\cdot\nabla v\,dx$, and its dual space $H^{-1}(\Omega)$ has the dual norm, which we write $\|\cdot\|_{-1}$. We use the inclusions $H^1_0(\Omega)\subset L^2(\Omega)\subset H^{-1}(\Omega)$ of {prf:ref}`ex-gelfand-triple-dirichlet` and write $\langle g,v\rangle$ for the value of $g\in H^{-1}(\Omega)$ at $v\in H^1_0(\Omega)$. The functional $-\Delta u\in H^{-1}(\Omega)$ of $u\in H^1_0(\Omega)$ is $v\mapsto\int_\Omega\nabla u\cdot\nabla v\,dx$. A function in the space $\mathcal{W}(0,T;H^1_0(\Omega))$ of {prf:ref}`def-energy-space` is always replaced by the continuous function $[0,T]\to L^2(\Omega)$ of {prf:ref}`thm-energy-space`(4), and $u'$ is its weak derivative with respect to the time. The heat kernel on $\mathbb{R}^n$ is $h_t$ ({prf:ref}`def-heat-kernel`). Functions on $\Omega$ are extended by $0$ to $\mathbb{R}^n$ where this is needed.

## Weak solutions

:::{prf:definition} Weak solution of the heat equation
:label: def-weak-solution-heat-equation

Let $0<T<\infty$, $u_0\in L^2(\Omega)$, and $f\in L^2(0,T;H^{-1}(\Omega))$. A *weak solution* of the problem
$$
\partial_tu-\Delta u=f\ \text{ in }\Omega\times(0,T),\qquad u=0\ \text{ on }\partial\Omega\times(0,T),\qquad u(\cdot,0)=u_0
$$
is a function $u\in\mathcal{W}(0,T;H^1_0(\Omega))$ with $u(0)=u_0$ and, for almost every $t\in(0,T)$,
$$
\langle u'(t),v\rangle+\int_\Omega\nabla u(t)\cdot\nabla v\,dx=\langle f(t),v\rangle\qquad\text{for all }v\in H^1_0(\Omega).
$$

Let $\Omega$ be a bounded Lipschitz domain. A *weak solution* of the problem
$$
\partial_tu-\Delta u=0\ \text{ in }\Omega\times(0,T),\qquad\nabla u\cdot\nu=0\ \text{ on }\partial\Omega\times(0,T),\qquad u(\cdot,0)=u_0
$$
is a function $u\in\mathcal{W}(0,T;H^1(\Omega))$ with $u(0)=u_0$ that satisfies the same equation with $f=0$ for all $v\in H^1(\Omega)$.
:::

The first equation says that $u'-\Delta u=f$ in $H^{-1}(\Omega)$ for almost every $t$. The restriction of a weak solution to a shorter interval is a weak solution. A function on $[0,\infty)$ is called a weak solution if it is one on $[0,T]$ for every $T$. If nothing else is said, a weak solution is one of the first problem.

:::{prf:theorem} Existence, uniqueness, and expansion
:label: thm-dirichlet-heat-existence

Let $0<T<\infty$, $u_0\in L^2(\Omega)$, and $f\in L^2(0,T;H^{-1}(\Omega))$. Let $c_k=\langle u_0,\varphi_k\rangle$ and $f_k(t)=\langle f(t),\varphi_k\rangle$.

1. There is exactly one weak solution $u$ for the data $u_0$ and $f$. It is
   $$
   u(t)=\sum_{k=1}^\infty u_k(t)\,\varphi_k,\qquad u_k(t)=e^{-\lambda_kt}c_k+\int_0^te^{-\lambda_k(t-s)}f_k(s)\,ds,
   $$
   and the series converges in $\mathcal{W}(0,T;H^1_0(\Omega))$, and in $L^2(\Omega)$ uniformly for $t\in[0,T]$.
1. For $0\le s\le t\le T$ we have
   $$
   \tfrac12\|u(t)\|^2+\int_s^t\|\nabla u(r)\|^2\,dr=\tfrac12\|u(s)\|^2+\int_s^t\langle f(r),u(r)\rangle\,dr.
   $$
   In particular $\|u(t)\|^2+\int_0^t\|\nabla u(r)\|^2\,dr\le\|u_0\|^2+\int_0^t\|f(r)\|_{-1}^2\,dr$.
1. Let $S$ be the semigroup on $L^2(\Omega)$ of {prf:ref}`ex-dirichlet-heat-semigroup`. The weak solution for $f=0$ is
   $$
   u(t)=S(t)u_0=\sum_{k=1}^\infty e^{-\lambda_kt}c_k\,\varphi_k,
   $$
   and $\|S(t)\|=e^{-\lambda_1t}$. For $f\in L^2(0,T;L^2(\Omega))$ the weak solution is $u(t)=S(t)u_0+\int_0^tS(t-s)f(s)\,ds$.

:::

:::{prf:proof}
(1) *Expansions in $H^{-1}(\Omega)$.* The functions $\lambda_k^{-1/2}\varphi_k$ form an orthonormal basis of $H^1_0(\Omega)$. Let $g\in H^{-1}(\Omega)$. By the Riesz–Fréchet representation theorem ({prf:ref}`thm-riesz-frechet`) there is $w\in H^1_0(\Omega)$ with $\langle g,v\rangle=\int_\Omega\nabla w\cdot\nabla v\,dx$ for all $v\in H^1_0(\Omega)$ and $\|\nabla w\|=\|g\|_{-1}$. So
$$
\|g\|_{-1}^2=\sum_{k=1}^\infty\frac{\langle g,\varphi_k\rangle^2}{\lambda_k},\qquad\Bigl\|g-\sum_{k\le m}\langle g,\varphi_k\rangle\,\varphi_k\Bigr\|_{-1}^2=\sum_{k>m}\frac{\langle g,\varphi_k\rangle^2}{\lambda_k},
$$
where the second formula is the first one for another functional.

*Existence.* The function $u_k$ is absolutely continuous with $u_k'=-\lambda_ku_k+f_k$ almost everywhere and $u_k(0)=c_k$. So $(u_k^2)'=-2\lambda_ku_k^2+2f_ku_k\le-\lambda_ku_k^2+\lambda_k^{-1}f_k^2$, and
$$
u_k(t)^2+\lambda_k\int_0^tu_k(s)^2\,ds\le c_k^2+\frac1{\lambda_k}\int_0^tf_k(s)^2\,ds.
$$
The sum of the right-hand sides over $k$ is $\|u_0\|^2+\int_0^t\|f(s)\|_{-1}^2\,ds<\infty$. Let $w_m=\sum_{k\le m}u_k\varphi_k$ and $F_m=\sum_{k\le m}f_k\varphi_k$. Since $-\Delta\varphi_k=\lambda_k\varphi_k$, we have $w_m'-\Delta w_m=F_m$, and $w_m$ belongs to $\mathcal{W}(0,T;H^1_0(\Omega))$. For $m<l$ the inequality gives
$$
\sup_{0\le t\le T}\|w_l(t)-w_m(t)\|^2+\int_0^T\|\nabla(w_l-w_m)\|^2\,dt\le2\sum_{k=m+1}^l\Bigl(c_k^2+\frac1{\lambda_k}\int_0^Tf_k(s)^2\,ds\Bigr).
$$
So $(w_m)$ is a Cauchy sequence in $L^2(0,T;H^1_0(\Omega))$, and uniformly on $[0,T]$ as functions with values in $L^2(\Omega)$. By the second formula above and dominated convergence $F_m\to f$ in $L^2(0,T;H^{-1}(\Omega))$. As $\|\Delta v\|_{-1}=\|\nabla v\|$ for $v\in H^1_0(\Omega)$, the functions $w_m'=\Delta w_m+F_m$ form a Cauchy sequence in $L^2(0,T;H^{-1}(\Omega))$. So $(w_m)$ converges in the Banach space $\mathcal{W}(0,T;H^1_0(\Omega))$ ({prf:ref}`thm-energy-space`(1)) to a function $u$ with $u'-\Delta u=f$, and $u(0)=\lim_mw_m(0)=u_0$.

*Uniqueness.* The difference $w$ of two weak solutions is a weak solution for the data $0$. By {prf:ref}`thm-energy-space`(5) we have $\|w(t)\|^2=2\int_0^t\langle w',w\rangle\,dr=-2\int_0^t\|\nabla w\|^2\,dr\le0$.

(2) By {prf:ref}`thm-energy-space`(5) $\frac12\|u(t)\|^2-\frac12\|u(s)\|^2=\int_s^t\langle u',u\rangle\,dr$, and $\langle u',u\rangle=\langle f,u\rangle-\|\nabla u\|^2$ almost everywhere. The estimate follows from $\langle f,u\rangle\le\frac12\|f\|_{-1}^2+\frac12\|\nabla u\|^2$.

(3) The formula for $f=0$ with the series is (1). Let $A$ be the generator of $S$. By {prf:ref}`ex-dirichlet-heat-semigroup` we have $\varphi_k\in D(A)$ and $A\varphi_k=-\lambda_k\varphi_k$. So $t\mapsto e^{-\lambda_kt}\varphi_k$ is a classical solution of $v'=Av$, and $S(t)\varphi_k=e^{-\lambda_kt}\varphi_k$ ({prf:ref}`thm-cauchy-problem-semigroup`(2)). As $S(t)$ is bounded and linear, $S(t)u_0=\sum_ke^{-\lambda_kt}c_k\varphi_k$. Hence $\|S(t)u_0\|^2=\sum_ke^{-2\lambda_kt}c_k^2\le e^{-2\lambda_1t}\|u_0\|^2$, with equality for $u_0=\varphi_1$. For $f\in L^2(0,T;L^2(\Omega))$ the integral $\int_0^tS(t-s)f(s)\,ds$ exists ({prf:ref}`thm-inhomogeneous-cauchy-problem`), and its coefficient $\int_0^t\langle S(t-s)f(s),\varphi_k\rangle\,ds$ is $\int_0^te^{-\lambda_k(t-s)}f_k(s)\,ds$ ({prf:ref}`prop-bochner-integral-properties`(1)).
:::

From now on $S$ is the semigroup in {prf:ref}`thm-dirichlet-heat-existence`(3), and $S_U$ is the corresponding semigroup for a bounded open set $U$, where this is needed.

:::{prf:proposition} Initial values in $H^1_0$
:label: prop-dirichlet-heat-strong-solutions

Let $u_0\in H^1_0(\Omega)$ and $f\in L^2(0,T;L^2(\Omega))$. The weak solution $u$ is a continuous function $[0,T]\to H^1_0(\Omega)$, its weak derivative $u'$ belongs to $L^2(0,T;L^2(\Omega))$, and for almost every $t$ the weak Laplacian $\Delta u(t)$ belongs to $L^2(\Omega)$ with $u'(t)=\Delta u(t)+f(t)$. For $0\le s\le t\le T$ we have
$$
\tfrac12\|\nabla u(t)\|^2+\int_s^t\|u'(r)\|^2\,dr=\tfrac12\|\nabla u(s)\|^2+\int_s^t\langle f(r),u'(r)\rangle\,dr.
$$
In particular $\|\nabla u(t)\|^2+\int_0^t\|u'(r)\|^2\,dr\le\|\nabla u_0\|^2+\int_0^t\|f(r)\|^2\,dr$, and $t\mapsto\|\nabla u(t)\|^2$ is absolutely continuous with the derivative $-2\langle\Delta u(t),u'(t)\rangle$ almost everywhere.
:::

:::{prf:proof}
We use the notation of {prf:ref}`thm-dirichlet-heat-existence` and its proof. Now $\sum_k\lambda_kc_k^2=\|\nabla u_0\|^2$ and $\sum_k\int_0^Tf_k^2\,ds=\int_0^T\|f\|^2\,ds$. We multiply $u_k'=-\lambda_ku_k+f_k$ by $u_k'$ and integrate:
$$
\int_s^t(u_k')^2\,dr+\tfrac12\lambda_ku_k(t)^2=\tfrac12\lambda_ku_k(s)^2+\int_s^tf_ku_k'\,dr.
$$
Since $f_ku_k'\le\frac12f_k^2+\frac12(u_k')^2$, this gives $\lambda_ku_k(t)^2+\int_0^t(u_k')^2\,dr\le\lambda_kc_k^2+\int_0^tf_k^2\,dr$. The sum of the right-hand sides over $k$ is finite. So the partial sums $w_m$ converge uniformly on $[0,T]$ as functions with values in $H^1_0(\Omega)$, and their derivatives converge in $L^2(0,T;L^2(\Omega))$. The limits are $u$ and $u'$. The identity is the sum of the identities for the numbers $k$. As $\Delta u=u'-f$ in $H^{-1}(\Omega)$ for almost every $t$, we have $\Delta u(t)\in L^2(\Omega)$. The last claim follows from $\langle f,u'\rangle-\|u'\|^2=-\langle\Delta u,u'\rangle$.
:::

Weak solutions generalise classical ones, for every bounded open set.

:::{prf:proposition} Classical solutions are weak solutions
:label: prop-classical-heat-solutions-weak

Let $u\in C^{2,1}(\Omega_T)$ be continuous on $\overline\Omega\times[0,T]$ with $u=0$ on $\partial\Omega\times[0,T]$, and let the function $f=\partial_tu-\Delta u$ be bounded on $\Omega_T$. Then $t\mapsto u(\cdot,t)$ is the weak solution for the data $u(\cdot,0)$ and $f$.
:::

:::{prf:proof}
*Step 1: $\nabla u$ is square integrable.* For $\delta>0$ let $G(r)=r-\delta$ for $r>\delta$, $G(r)=0$ for $|r|\le\delta$, and $G(r)=r+\delta$ for $r<-\delta$, and let $\Gamma(r)=\int_0^rG(\varrho)\,d\varrho$. Then $0\le\Gamma(r)\le\frac12r^2$ and $|G(r)|\le|r|$. Let $0<s<T$. The set of the points $(x,t)\in\overline\Omega\times[s,T]$ with $|u(x,t)|\ge\delta$ is compact and contained in $\Omega\times[s,T]$. Outside this set $G(u)=0$ and $\Gamma(u)=0$. So the function $t\mapsto\int_\Omega\Gamma(u(x,t))\,dx$ is continuously differentiable on $[s,T]$ with the derivative $\int_\Omega G(u)\,\partial_tu\,dx$. The function $G(u(\cdot,t))$ is Lipschitz continuous with compact support in $\Omega$, and $\nabla G(u)=1_{\{|u|>\delta\}}\nabla u$ almost everywhere ({prf:ref}`thm-piecewise-chain-rule`). Integration by parts gives
$$
\int_\Omega G(u)\,\partial_tu\,dx=\int_\Omega G(u)\,(\Delta u+f)\,dx=-\int_{\{|u|>\delta\}}|\nabla u|^2\,dx+\int_\Omega fG(u)\,dx.
$$
We integrate over $[s,T]$ and get
$$
\int_s^T\int_{\{|u|>\delta\}}|\nabla u|^2\,dx\,dt\le\frac12\int_\Omega u(x,s)^2\,dx+\int_{\Omega_T}|fu|\,dx\,dt.
$$
The right-hand side is bounded by a number that does not depend on $\delta$ and $s$. We let $\delta\to0$ and $s\to0$. Since $\nabla u(\cdot,t)=0$ almost everywhere on the set $\{u(\cdot,t)=0\}$ ({prf:ref}`prop-positive-part-gradient`), the integral of $|\nabla u|^2$ over $\Omega_T$ is finite.

*Step 2: $u\in L^2(0,T;H^1_0(\Omega))$.* For almost every $t$ we have $\nabla u(\cdot,t)\in L^2(\Omega)$, and then $G(u(\cdot,t))\to u(\cdot,t)$ in $H^1(\Omega)$ as $\delta\to0$. The functions $G(u(\cdot,t))$ have compact support in $\Omega$, so they belong to $H^1_0(\Omega)$ ({prf:ref}`prop-sobolev-zero-boundary`(2)), and so does $u(\cdot,t)$. For a test function $v$ on $\Omega$ the function $t\mapsto\int_\Omega\nabla u(x,t)\cdot\nabla v(x)\,dx=-\int_\Omega u(x,t)\,\Delta v(x)\,dx$ is continuous. The test functions are dense in the separable space $H^1_0(\Omega)$, so $t\mapsto u(\cdot,t)$ is a strongly measurable function with values in $H^1_0(\Omega)$ by the Pettis measurability theorem ({prf:ref}`thm-pettis-measurability`).

*Step 3: the equation.* Let $g(t)=\Delta u(\cdot,t)+f(\cdot,t)$ as an element of $H^{-1}(\Omega)$ for almost every $t$. By Step 2 we have $g\in L^2(0,T;H^{-1}(\Omega))$. For a test function $v$ on $\Omega$ the function $t\mapsto\langle u(\cdot,t),v\rangle$ is continuous on $[0,T]$ and continuously differentiable on $(0,T]$ with the derivative $\int_\Omega(\Delta u+f)\,v\,dx=\langle g(t),v\rangle$. So $\langle g,v\rangle$ is its weak derivative on $(0,T)$. By density this holds for all $v\in H^1_0(\Omega)$, because both functions depend continuously on $v$ as elements of $L^2(0,T)$. So $u\in\mathcal{W}(0,T;H^1_0(\Omega))$ and $u'=g$ ({prf:ref}`thm-energy-space`(2)). Since $u$ is uniformly continuous, $t\mapsto u(\cdot,t)$ is continuous as a function with values in $L^2(\Omega)$, and $u(0)=u(\cdot,0)$.
:::

## Maximum principle and heat kernel

:::{prf:theorem} Maximum principle for weak solutions
:label: thm-dirichlet-heat-maximum-principle

Let $u$ be the weak solution for $u_0\in L^2(\Omega)$ and $f\in L^2(0,T;L^2(\Omega))$. Inequalities between functions on $\Omega$ hold almost everywhere.

1. If $u_0\le m$ and $f(t)\le F$ for almost every $t$ with numbers $m,F\ge0$, then $u(t)\le m+tF$ for all $t\in[0,T]$.
1. If $u_0\ge0$ and $f(t)\ge0$ for almost every $t$, then $u(t)\ge0$ for all $t\in[0,T]$. If $|u_0|\le m$ and $|f|\le F$, then $|u(t)|\le m+tF$.
1. Let $U\subseteq\Omega$ be open and not empty, and let $u_0\ge0$. Then $S_U(t)(u_0|_U)\le S(t)u_0$ on $U$ for all $t\ge0$.
1. For all $t>0$ we have $|S(t)u_0|\le h_t*|u_0|$ on $\Omega$.

:::

:::{prf:proof}
*A formula.* Let $U\subseteq\Omega$ be open, and let $v\in L^2(0,T;L^2(U))$ have a weak derivative $v'\in L^2(0,T;L^2(U))$. We take $v$ as a continuous function $[0,T]\to L^2(U)$. The function $\psi(t)=\frac12\int_U(v(t)^+)^2\,dx$ is absolutely continuous, and
$$
\psi'(t)=\int_Uv'(t)\,v(t)^+\,dx\qquad\text{for almost every }t.
$$
Indeed the function $r\mapsto\frac12(r^+)^2$ has the derivative $r^+$, which is Lipschitz continuous with the constant $1$. So $\bigl|\frac12(b^+)^2-\frac12(a^+)^2-a^+(b-a)\bigr|\le\frac12(b-a)^2$ for real $a,b$, and
$$
\Bigl|\psi(t)-\psi(s)-\int_Uv(s)^+\,(v(t)-v(s))\,dx\Bigr|\le\tfrac12\|v(t)-v(s)\|^2.
$$
By {prf:ref}`thm-weak-time-derivative-primitive` we have $\|v(t)-v(s)\|\le|\int_s^t\|v'(r)\|\,dr|$, so $\psi$ is absolutely continuous, and $v$ is differentiable in $L^2(U)$ with the derivative $v'(s)$ at almost every $s$. At these $s$ the formula follows.

(1) First let $u_0\in H^1_0(\Omega)$, so that $u'\in L^2(0,T;L^2(\Omega))$ ({prf:ref}`prop-dirichlet-heat-strong-solutions`). Let $v(t)=u(t)-m-tF$. Then $v(t)^+=(u(t)-(m+tF))^+$ belongs to $H^1_0(\Omega)$ for almost every $t$ ({prf:ref}`prop-truncation-zero-boundary`(1)), and $\nabla v^+=1_{\{v>0\}}\nabla u$. The formula and the equation for $u$ give
$$
\psi'(t)=\int_\Omega(u'-F)\,v^+\,dx=\int_\Omega(f-F)\,v^+\,dx-\int_\Omega|\nabla v^+|^2\,dx\le0.
$$
As $\psi(0)=0$ and $\psi\ge0$, we get $\psi=0$. For general $u_0$ let $g_j\in H^1_0(\Omega)$ with $g_j\to u_0$ in $L^2(\Omega)$ ({prf:ref}`lem-mollification`(4)). The functions $\min(g_j,m)=g_j-(g_j-m)^+$ belong to $H^1_0(\Omega)$ and tend to $\min(u_0,m)=u_0$ in $L^2(\Omega)$. By {prf:ref}`thm-dirichlet-heat-existence`(2) the weak solutions with these initial values and the same $f$ converge to $u(t)$ in $L^2(\Omega)$ for every $t$.

(2) The first claim is (1) for $-u$ and $m=F=0$, and the second one is (1) for $u$ and $-u$.

(3) First let $u_0\in H^1_0(U)$ with $u_0\ge0$, extended by $0$ to $\Omega$. Let $u(t)=S(t)u_0$, $w(t)=S_U(t)u_0$, and $v=w-u$ on $U$. By (2) we have $u,w\ge0$. For every $t$ the function $v(t)$ belongs to $H^1(U)$ and $0\le v(t)^+\le w(t)$, so $v(t)^+\in H^1_0(U)$ by {prf:ref}`prop-truncation-zero-boundary`(2). Its extension by $0$ belongs to $H^1_0(\Omega)$. So we can use $v(t)^+$ in the equations for $w$ and for $u$, and the formula gives
$$
\psi'(t)=\int_U(w'-u')\,v^+\,dx=-\int_U\nabla(w-u)\cdot\nabla v^+\,dx=-\int_U|\nabla v^+|^2\,dx\le0.
$$
Hence $v^+=0$. For general $u_0\ge0$ let $g_j$ be test functions on $U$ with $g_j\to u_0|_U$ in $L^2(U)$. The functions $g_j^+\in H^1_0(U)$ have the same limit. So $S_U(t)(u_0|_U)\le S(t)(1_Uu_0)\le S(t)u_0$ on $U$, where the last step is (2) for $u_0-1_Uu_0\ge0$.

(4) As $-|u_0|\le u_0\le|u_0|$, we have $|S(t)u_0|\le S(t)|u_0|$ by (2). So let $u_0\ge0$. The operators $S(t)$ and $g\mapsto h_t*g$ are bounded on $L^2$ ({prf:ref}`prop-young-convolution`). The functions in $H^1_0(\Omega)$ that are not negative are dense in the set of the functions $u_0\ge0$ in $L^2(\Omega)$, by the argument in (3), and the test functions that are not negative are dense among them ({prf:ref}`prop-truncation-zero-boundary`(3)). So we may assume that $u_0\ge0$ is a test function. Let $w(\cdot,t)=h_t*u_0$ for $t>0$ and $w(\cdot,0)=u_0$. This is a classical solution, $w\ge0$, and we have $\partial^\alpha w=h_t*\partial^\alpha u_0$ and $\partial_tw=h_t*\Delta u_0$. By {prf:ref}`thm-heat-equation-continuous-data`, applied to the derivatives of $u_0$, these functions are bounded and continuous on $\mathbb{R}^n\times[0,\infty)$. So $w$ is a continuously differentiable function $[0,T]\to L^2(\Omega)$ with $w'=\Delta w$. Let $u(t)=S(t)u_0$ and $v=u-w$ on $\Omega$. Then $v(t)\in H^1(\Omega)$ and $0\le v(t)^+\le u(t)$, so $v(t)^+\in H^1_0(\Omega)$ as in (3). We have $\int_\Omega\Delta w\,\varphi\,dx=-\int_\Omega\nabla w\cdot\nabla\varphi\,dx$ for all test functions $\varphi$ on $\Omega$, and so for all $\varphi\in H^1_0(\Omega)$. So again $\psi'=-\int_\Omega|\nabla v^+|^2\,dx\le0$, $\psi(0)=0$, and $u\le w$.
:::

:::{prf:theorem} Heat kernel of a bounded set
:label: thm-dirichlet-heat-kernel

For $t>0$ and $x,y\in\Omega$ let
$$
p_\Omega(t,x,y)=\sum_{k=1}^\infty e^{-\lambda_kt}\,\varphi_k(x)\,\varphi_k(y).
$$

1. We have $\sum_ke^{-\lambda_kt}\varphi_k(x)^2\le(4\pi t)^{-n/2}$ for all $x\in\Omega$ and $t>0$. The series for $p_\Omega$ converges absolutely, and for every $\varepsilon>0$ uniformly on $[\varepsilon,\infty)\times\Omega\times\Omega$. The function $p_\Omega$ is infinitely differentiable, and its derivatives are the sums of the derivatives of the terms. For fixed $y$ it is a classical solution of the heat equation in $(x,t)$.
1. For all $u_0\in L^2(\Omega)$ and $t>0$ we have $S(t)u_0(x)=\int_\Omega p_\Omega(t,x,y)\,u_0(y)\,dy$ for almost every $x\in\Omega$.
1. The function $p_\Omega$ is symmetric, that is, $p_\Omega(t,x,y)=p_\Omega(t,y,x)$. For $s,t>0$ we have $p_\Omega(s+t,x,y)=\int_\Omega p_\Omega(s,x,z)\,p_\Omega(t,z,y)\,dz$.
1. We have $0\le p_\Omega(t,x,y)\le h_t(x-y)$, and $\int_\Omega p_\Omega(t,x,y)\,dy\le1$. If $U\subseteq\Omega$ is open and not empty, then $p_U\le p_\Omega$ on $U\times U$. If $\Omega$ is connected, then $p_\Omega>0$.
1. We have $\displaystyle\sum_{k=1}^\infty e^{-\lambda_kt}=\int_\Omega p_\Omega(t,x,x)\,dx\le\frac{|\Omega|}{(4\pi t)^{n/2}}$ for all $t>0$.

:::

:::{prf:proof}
(1) Let $g=\sum_{k\le m}g_k\varphi_k$ with numbers $g_k$. Then $S(t)g=\sum_{k\le m}e^{-\lambda_kt}g_k\varphi_k$ is a continuous function on $\Omega$, and so is $h_t*|g|$. So the inequality in {prf:ref}`thm-dirichlet-heat-maximum-principle`(4) holds at every point, and by the Cauchy–Schwarz inequality
$$
\begin{aligned}
|S(t)g(x)|&\le\int_\Omega h_t(x-y)\,|g(y)|\,dy\le\|h_t\|_2\,\|g\|,\\
\|h_t\|_2^2&=\int_{\mathbb{R}^n}h_t(y)\,h_t(-y)\,dy=h_{2t}(0)=(8\pi t)^{-n/2}.
\end{aligned}
$$
Let $x\in\Omega$ and $g_k=e^{-\lambda_kt}\varphi_k(x)$. Then $S(t)g(x)=\sum_{k\le m}e^{-2\lambda_kt}\varphi_k(x)^2=\|g\|^2$, and so $\|g\|\le\|h_t\|_2$, that is, $\sum_{k\le m}e^{-2\lambda_kt}\varphi_k(x)^2\le(8\pi t)^{-n/2}$. For $m\to\infty$ and $\frac t2$ in the place of $t$ this is the first claim.

Let $t\ge\varepsilon$. For $k>m$ we have $e^{-\lambda_kt}\le e^{-\lambda_m\varepsilon/2}\,e^{-\lambda_k\varepsilon/2}$. So the Cauchy–Schwarz inequality and the first claim for the time $\frac\varepsilon2$ give
$$
\sum_{k>m}e^{-\lambda_kt}\,|\varphi_k(x)\,\varphi_k(y)|\le e^{-\lambda_m\varepsilon/2}\,(2\pi\varepsilon)^{-n/2}.
$$
This is the uniform convergence. The functions $e^{-2\lambda_ks}\varphi_k(x)\varphi_k(y)$ of $((x,y),s)$ are classical solutions of the heat equation on $(\Omega\times\Omega)\times(0,\infty)$, because the Laplacian with respect to $(x,y)$ gives the factor $-2\lambda_k$. The series of these functions converges locally uniformly. By the estimates of {prf:ref}`thm-heat-equation-interior-estimates` for differences of partial sums, the series of the derivatives of any order converge locally uniformly too. The same holds for fixed $y$ and the functions $e^{-\lambda_kt}\varphi_k(x)\varphi_k(y)$ of $(x,t)$, which are classical solutions.

(2) The series converges uniformly in $y$, and $\Omega$ has finite measure. So the integral is $\sum_ke^{-\lambda_kt}\langle u_0,\varphi_k\rangle\varphi_k(x)$ for every $x$. This series converges to $S(t)u_0$ in $L^2(\Omega)$ ({prf:ref}`thm-dirichlet-heat-existence`(3)), and a subsequence of the partial sums converges almost everywhere.

(3) The symmetry is clear. The two series in the integral converge uniformly in $z$, so the integral is $\sum_{j,k}e^{-\lambda_js-\lambda_kt}\varphi_j(x)\varphi_k(y)\langle\varphi_j,\varphi_k\rangle=p_\Omega(s+t,x,y)$.

(4) Let $u_0\ge0$ be a continuous function with compact support in $\Omega$. By (2) and {prf:ref}`thm-dirichlet-heat-maximum-principle` we have
$$
0\le\int_\Omega p_\Omega(t,x,y)\,u_0(y)\,dy\le\int_\Omega h_t(x-y)\,u_0(y)\,dy
$$
for almost every $x$, and for all $x$ by continuity. As $u_0$ is arbitrary, and $p_\Omega$ and $h_t$ are continuous in $y$, the inequalities for $p_\Omega$ follow. The integral over $y$ is at most $\int h_t(x-y)\,dy=1$. The inequality $p_U\le p_\Omega$ follows from {prf:ref}`thm-dirichlet-heat-maximum-principle`(3) in the same way.

Let $\Omega$ be connected and $y\in\Omega$. Suppose that $p_\Omega(t_0,x_0,y)=0$ for some $t_0>0$ and $x_0\in\Omega$. The function $(x,t)\mapsto-p_\Omega(t,x,y)$ on $\Omega\times(0,t_0]$ is a classical solution of the heat equation, it is at most $0$, and it is $0$ at $(x_0,t_0)$. By {prf:ref}`thm-parabolic-strong-maximum-principle` it is $0$ on $\Omega\times(0,t_0]$. But $p_\Omega(t_0,y,y)\ge e^{-\lambda_1t_0}\varphi_1(y)^2>0$, because $\varphi_1$ has no zeros ({prf:ref}`thm-first-dirichlet-eigenvalue`(2)). This is a contradiction.

(5) We integrate the series for $p_\Omega(t,x,x)$, whose terms are not negative, and use $\|\varphi_k\|=1$ and (1).
:::

:::{prf:corollary} Lower bound for all eigenvalues
:label: cor-dirichlet-eigenvalues-lower-bound

For all $k\ge1$ we have
$$
\lambda_k(\Omega)\ge\frac{2\pi n}e\,\Bigl(\frac k{|\Omega|}\Bigr)^{2/n}.
$$
:::

:::{prf:proof}
Since $\lambda_j\le\lambda_k$ for $j\le k$, {prf:ref}`thm-dirichlet-heat-kernel`(5) gives $k\,e^{-\lambda_kt}\le|\Omega|\,(4\pi t)^{-n/2}$ for all $t>0$. For $t=\frac n{2\lambda_k}$ this is $k\le|\Omega|\,\bigl(\frac{e\lambda_k}{2\pi n}\bigr)^{n/2}$.
:::

For example, $\lambda_k$ grows like $k^2$ for an interval ({prf:ref}`ex-dirichlet-eigenvalues-boxes-balls`), so the exponent is the right one for $n=1$.

## Smoothness

:::{prf:theorem} Smoothing and smoothness up to the boundary
:label: thm-dirichlet-heat-smoothing

Let $u_0\in L^2(\Omega)$ and $u(t)=S(t)u_0$.

1. As a function with values in $H^1_0(\Omega)$, $u$ is infinitely differentiable on $(0,\infty)$. For $j\ge0$ and $t>0$ the derivative $u^{(j)}(t)$ is $\Delta^ju(t)=\sum_k(-\lambda_k)^je^{-\lambda_kt}\langle u_0,\varphi_k\rangle\varphi_k$, and
   $$
   \|u^{(j)}(t)\|\le\Bigl(\frac j{et}\Bigr)^j\|u_0\|\quad(j\ge1),\qquad\|\nabla u(t)\|\le\frac{\|u_0\|}{\sqrt{2et}}.
   $$
1. The functions $u(t)$ for $t>0$ are equal almost everywhere to functions $u(\cdot,t)$ such that $u(x,t)$ is an infinitely differentiable function on $\Omega\times(0,\infty)$ and a classical solution of the heat equation, and $|u(x,t)|\le(8\pi t)^{-n/4}\|u_0\|$.
1. If $\Omega$ has a boundary of class $C^\infty$, then all derivatives of $u$ with respect to $x$ and $t$ extend to continuous functions on $\overline\Omega\times(0,\infty)$, and $u=0$ on $\partial\Omega\times(0,\infty)$.
1. Let $\Omega$ have a boundary of class $C^\infty$, and let $u_0$ be infinitely differentiable on $\Omega$ such that all its derivatives extend to continuous functions on $\overline\Omega$. All derivatives of $u$ extend to continuous functions on $\overline\Omega\times[0,\infty)$ if and only if $\Delta^ju_0=0$ on $\partial\Omega$ for all $j\ge0$.
1. Let $\Omega$ have a boundary of class $C^\infty$, and let $u_0$ be a continuous function on $\overline\Omega$ with $u_0=0$ on $\partial\Omega$. Then $u$ extends to a continuous function on $\overline\Omega\times[0,\infty)$ with $u(\cdot,0)=u_0$ and $u=0$ on $\partial\Omega\times[0,\infty)$.

:::

:::{prf:proof}
Let $c_k=\langle u_0,\varphi_k\rangle$.

(1) For $\varepsilon>0$ and $j\ge0$ the series $\sum_k\lambda_k^{2j+1}e^{-2\lambda_k\varepsilon}c_k^2$ converges, because $\lambda^{2j+1}e^{-2\lambda\varepsilon}$ is bounded for $\lambda>0$. So the series of the derivatives $\sum_k(-\lambda_k)^je^{-\lambda_kt}c_k\varphi_k$ converge in $H^1_0(\Omega)$ uniformly for $t\ge\varepsilon$ ({prf:ref}`thm-dirichlet-eigenfunction-basis`(3)). Hence $u$ is infinitely differentiable, and its derivatives are these sums. The estimates follow from $\max_{\lambda>0}\lambda^je^{-\lambda t}=(\frac j{et})^j$ and $\max_{\lambda>0}\lambda e^{-2\lambda t}=\frac1{2et}$.

(2) By the Cauchy–Schwarz inequality and {prf:ref}`thm-dirichlet-heat-kernel`(1) for the time $2t$ we have
$$
\sum_{k>m}e^{-\lambda_kt}|c_k\varphi_k(x)|\le\Bigl(\sum_{k>m}c_k^2\Bigr)^{1/2}(8\pi t)^{-n/4}.
$$
So the series $\sum_ke^{-\lambda_kt}c_k\varphi_k(x)$ converges uniformly on $\Omega\times[\varepsilon,\infty)$ for every $\varepsilon>0$. Its terms are classical solutions of the heat equation. By {prf:ref}`thm-heat-equation-interior-estimates`, applied to differences of partial sums, the series of the derivatives converge locally uniformly on $\Omega\times(0,\infty)$.

(3) *An estimate.* For every $j\ge0$ there are $i\ge0$ and $C$ such that every $w$ in the span of the functions $\varphi_k$ satisfies
$$
\sup_\Omega|\partial^\alpha w|\le C\sum_{l=0}^i\|\Delta^lw\|\qquad\text{for }|\alpha|\le j.
$$
Indeed the functions $\Delta^lw$ belong to the span too. {prf:ref}`thm-global-regularity` for $-\Delta$ and $g=0$ gives $\|w\|_{2l+2,2}\le C_l(\|w\|+\|\Delta w\|_{2l,2})$, and so $\|w\|_{2i,2}\le C_i'\sum_{l\le i}\|\Delta^lw\|$ by induction on $i$. For large $i$ the left-hand side bounds the derivatives up to the order $j$ by {prf:ref}`thm-sobolev-embeddings-higher-order`(3).

We apply this to the differences of the partial sums of $\sum_k(-\lambda_k)^re^{-\lambda_kt}c_k\varphi_k$ for $t\ge\varepsilon$. Here $\|\Delta^l(\cdot)\|^2$ is a partial sum of $\sum_k\lambda_k^{2l+2r}e^{-2\lambda_kt}c_k^2$, which converges uniformly for $t\ge\varepsilon$. So all derivatives of the series for $u$ converge uniformly on $\Omega\times[\varepsilon,\infty)$. By {prf:ref}`prop-dirichlet-eigenfunctions-regular`(3) the derivatives of $\varphi_k$ extend continuously to $\overline\Omega$, and $\varphi_k=0$ on $\partial\Omega$. This proves (3).

(4) Let $\Delta^ju_0=0$ on $\partial\Omega$ for all $j$. By {prf:ref}`prop-classical-solutions-zero` $\Delta^ju_0\in H^1_0(\Omega)$ is a weak solution of $-\Delta v=-\Delta^{j+1}u_0$, so $\langle\Delta^{j+1}u_0,\varphi_k\rangle=-\int_\Omega\nabla\Delta^ju_0\cdot\nabla\varphi_k\,dx=-\lambda_k\langle\Delta^ju_0,\varphi_k\rangle$. Hence $\langle\Delta^ju_0,\varphi_k\rangle=(-\lambda_k)^jc_k$, and $\sum_k\lambda_k^{2j}c_k^2<\infty$ for all $j$. So the argument in (3) works with uniform convergence for $t\ge0$.

Conversely, let all derivatives of $u$ extend to continuous functions on $\overline\Omega\times[0,\infty)$. Let $j\ge0$, and let $v$ be the extension of $\Delta^ju$. For $t>0$ we have $\Delta^ju=u^{(j)}=S(t/2)u^{(j)}(t/2)$, so $v=0$ on $\partial\Omega\times(0,\infty)$ by (3), and on $\partial\Omega\times\{0\}$ by continuity. For $t\to0$ the functions $u(\cdot,t)$ converge uniformly on $\Omega$ together with all derivatives with respect to $x$, and they converge to $u_0$ in $L^2(\Omega)$. So $v(\cdot,0)=\Delta^ju_0$, and $\Delta^ju_0=0$ on $\partial\Omega$.

(5) For $\delta>0$ the function that is $u_0-\delta$ where $u_0>\delta$, $u_0+\delta$ where $u_0<-\delta$, and $0$ elsewhere is continuous with compact support in $\Omega$. By mollification there are test functions $g_i$ on $\Omega$ that converge to $u_0$ uniformly. By (4) the functions $S(t)g_i$ give continuous functions $u_i$ on $\overline\Omega\times[0,\infty)$ with $u_i(\cdot,0)=g_i$ and $u_i=0$ on $\partial\Omega\times[0,\infty)$. By {prf:ref}`thm-dirichlet-heat-maximum-principle`(2) we have $|u_i-u_l|\le\sup_\Omega|g_i-g_l|$. So $u_i$ converges uniformly to a continuous function. It is equal to $u$, because $S(t)g_i\to S(t)u_0$ in $L^2(\Omega)$.
:::

Let the boundary be smooth, and let $u_0$ be continuous on $\overline\Omega$ with $u_0=0$ on $\partial\Omega$. By (5) and {prf:ref}`prop-classical-heat-solutions-weak` there is exactly one classical solution that is continuous on $\overline\Omega\times[0,\infty)$, has the initial values $u_0$, and vanishes on the boundary, and it is the weak solution.

## Large times

:::{prf:theorem} Exponential decay
:label: thm-dirichlet-heat-decay

Let $u_0\in L^2(\Omega)$. Values at points refer to the functions in {prf:ref}`thm-dirichlet-heat-smoothing`(2).

1. For $0<\tau\le t$ we have $\sup_\Omega|S(t)u_0|\le(8\pi\tau)^{-n/4}\,e^{-\lambda_1(t-\tau)}\,\|u_0\|$. There is a constant $C$ that depends only on $\Omega$ such that $\sup_\Omega|S(t)u_0|\le C\,e^{-\lambda_1t}\,\|u_0\|_\infty$ for all $t>0$ and all bounded $u_0$.
1. Let $\Omega$ be connected, and let $c_1=\langle u_0,\varphi_1\rangle$. For $t\ge1$ we have
   $$
   \sup_\Omega\bigl|e^{\lambda_1t}\,S(t)u_0-c_1\varphi_1\bigr|\le(8\pi)^{-n/4}\,e^{\lambda_2}\,e^{-(\lambda_2-\lambda_1)t}\,\|u_0\|,
   $$
   and $\lambda_1<\lambda_2$. If $u_0\ge0$ does not vanish almost everywhere, then $c_1\varphi_1>0$ on $\Omega$.
1. Let $f\in L^2(\Omega)$ be independent of the time, and let $w\in H^1_0(\Omega)$ be the weak solution of $-\Delta w=f$. The weak solution $u$ for the data $u_0$ and $f$ satisfies $\|u(t)-w\|\le e^{-\lambda_1t}\,\|u_0-w\|$ for all $t\ge0$.

:::

:::{prf:proof}
(1) We have $S(t)u_0=S(\tau)S(t-\tau)u_0$, so the first claim follows from {prf:ref}`thm-dirichlet-heat-smoothing`(2) and $\|S(t-\tau)\|=e^{-\lambda_1(t-\tau)}$. For $t\ge1$ it implies the second one, with $\tau=1$ and $\|u_0\|\le|\Omega|^{1/2}\|u_0\|_\infty$. For $t<1$ we have $|S(t)u_0|\le\|u_0\|_\infty\le e^{\lambda_1}e^{-\lambda_1t}\|u_0\|_\infty$ by {prf:ref}`thm-dirichlet-heat-maximum-principle`(2).

(2) We have $\lambda_1<\lambda_2$ by {prf:ref}`thm-first-dirichlet-eigenvalue`(2). The function $g=u_0-c_1\varphi_1$ is orthogonal to $\varphi_1$. So $\|S(t-1)g\|\le e^{-\lambda_2(t-1)}\|g\|$ by the expansion, and $\sup_\Omega|S(t)g|\le(8\pi)^{-n/4}e^{-\lambda_2(t-1)}\|u_0\|$ by {prf:ref}`thm-dirichlet-heat-smoothing`(2) for the time $1$. As $S(t)g=S(t)u_0-e^{-\lambda_1t}c_1\varphi_1$, the estimate follows. The function $\varphi_1$ has a constant sign and no zeros, so $c_1\varphi_1(x)=\int_\Omega u_0(y)\,\varphi_1(y)\,\varphi_1(x)\,dy>0$ if $u_0\ge0$ does not vanish almost everywhere.

(3) The solution $w$ exists by {prf:ref}`cor-poisson-equation`. The function $u-w$ is a weak solution for the initial value $u_0-w$ and $f=0$, so it is $S(t)(u_0-w)$.
:::

:::{prf:theorem} The heat equation with an insulated boundary
:label: thm-neumann-heat-equation

Let $\Omega$ be a bounded Lipschitz domain, let $0=\mu_1\le\mu_2\le\cdots$ be its Neumann eigenvalues, and let $(\psi_k)$ be an orthonormal basis of eigenfunctions as in {prf:ref}`prop-neumann-eigenvalues`(1). Let $u_0\in L^2(\Omega)$.

1. There is exactly one weak solution $u$ on $[0,\infty)$ of the heat equation with $\nabla u\cdot\nu=0$ on the boundary and $u(0)=u_0$. It is $u(t)=\sum_ke^{-\mu_kt}\langle u_0,\psi_k\rangle\,\psi_k$.
1. We have $\int_\Omega u(t)\,dx=\int_\Omega u_0\,dx$ for all $t$. If $\Omega$ is connected and $m$ is the mean value of $u_0$, then $\mu_2>0$ and $\|u(t)-m\|\le e^{-\mu_2t}\,\|u_0-m\|$ for all $t\ge0$.
1. If $a\le u_0\le b$ almost everywhere with real numbers $a$ and $b$, then $a\le u(t)\le b$ almost everywhere for all $t\ge0$.

:::

:::{prf:proof}
(1) A function $u$ is a weak solution if and only if $w(t)=e^{-t}u(t)$ satisfies $w(0)=u_0$ and $\langle w'(t),v\rangle+\int_\Omega(\nabla w(t)\cdot\nabla v+w(t)v)\,dx=0$ for all $v\in H^1(\Omega)$ and almost every $t$. The integral is the inner product of $H^1(\Omega)$, and the functions $(1+\mu_k)^{-1/2}\psi_k$ form an orthonormal basis of this space, by the proof of {prf:ref}`prop-neumann-eigenvalues`(1). So the proof of {prf:ref}`thm-dirichlet-heat-existence`(1) for $f=0$ applies with $H^1(\Omega)$, $\psi_k$, and $1+\mu_k$ in the place of $H^1_0(\Omega)$, $\varphi_k$, and $\lambda_k$. It gives $w(t)=\sum_ke^{-(1+\mu_k)t}\langle u_0,\psi_k\rangle\psi_k$.

(2) The constant function $1$ is orthogonal to the $\psi_k$ with $\mu_k>0$, because eigenfunctions for different eigenvalues are orthogonal. So $\int_\Omega u(t)\,dx=\sum_ke^{-\mu_kt}\langle u_0,\psi_k\rangle\langle\psi_k,1\rangle$ does not depend on $t$. If $\Omega$ is connected, then $\mu_2>0$ and $\psi_1$ is constant. So the first term of the series is $m$, and $\|u(t)-m\|^2=\sum_{k\ge2}e^{-2\mu_kt}\langle u_0,\psi_k\rangle^2\le e^{-2\mu_2t}\|u_0-m\|^2$.

(3) First let $u_0\in H^1(\Omega)$. The proof of {prf:ref}`prop-dirichlet-heat-strong-solutions` for $w$ shows that $w'$, and so $u'$, belongs to $L^2(0,T;L^2(\Omega))$ for every $T$. The function $v=u-b$ satisfies $v(t)^+\in H^1(\Omega)$ and $\nabla v^+=1_{\{v>0\}}\nabla u$. So the formula in the proof of {prf:ref}`thm-dirichlet-heat-maximum-principle` gives $\psi'=\int_\Omega u'v^+\,dx=-\int_\Omega|\nabla v^+|^2\,dx\le0$ for $\psi(t)=\frac12\|v(t)^+\|^2$. As $\psi(0)=0$, we get $u\le b$. For general $u_0$ let $g_j$ be test functions with $g_j\to u_0$ in $L^2(\Omega)$. The functions $\min(g_j,b)$ belong to $H^1(\Omega)$ and tend to $u_0$, and the solutions for a fixed $t$ depend continuously on $u_0$ in $L^2(\Omega)$. The inequality $a\le u$ is the same for $-u$.
:::

## Backward uniqueness

:::{prf:theorem} Backward uniqueness
:label: thm-heat-backward-uniqueness

Let $0<T<\infty$.

1. For $u_0\in L^2(\Omega)$ and $0\le t\le T$ we have $\|S(t)u_0\|\le\|u_0\|^{1-t/T}\,\|S(T)u_0\|^{t/T}$, where $0^0=1$. In particular $S(T)u_0=0$ only for $u_0=0$.
1. Let $u$ be the weak solution for some $u_0\in L^2(\Omega)$ and $f\in L^2(0,T;L^2(\Omega))$, and suppose that $\|f(t)\|\le K\,\|\nabla u(t)\|$ for almost every $t$ with a constant $K$. If $u(T)=0$, then $u(t)=0$ for all $t\in[0,T]$.

:::

:::{prf:proof}
(1) Let $c_k=\langle u_0,\varphi_k\rangle$ and $\theta=\frac tT$. For $0<\theta<1$ Hölder's inequality for sums ({prf:ref}`thm-hoelder-inequality-integrals`) with the exponents $\frac1{1-\theta}$ and $\frac1\theta$ gives
$$
\|S(t)u_0\|^2=\sum_{k=1}^\infty(c_k^2)^{1-\theta}\,(e^{-2\lambda_kT}c_k^2)^\theta\le\|u_0\|^{2(1-\theta)}\,\|S(T)u_0\|^{2\theta}.
$$
If $S(T)u_0=0$, then $e^{-\lambda_kT}c_k=0$ for all $k$, and $u_0=0$.

(2) Suppose that $u(t_0)\ne0$ for some $t_0\in[0,T)$. Since $u$ is continuous with values in $L^2(\Omega)$, and $u(t)\in H^1_0(\Omega)$ for almost every $t$, we may assume that $u(t_0)\in H^1_0(\Omega)$. Let $t_1\in(t_0,T]$ be the smallest number with $u(t_1)=0$. By {prf:ref}`prop-dirichlet-heat-strong-solutions`, applied from the time $t_0$ on, the functions $\|u\|^2$ and $\|\nabla u\|^2$ are absolutely continuous on $[t_0,t_1]$ with the derivatives $2\langle u,u'\rangle$ and $-2\langle\Delta u,u'\rangle$, where $u'=\Delta u+f$. So on $[t_0,t_1)$ the quotient $\Lambda=\|\nabla u\|^2/\|u\|^2$ is locally absolutely continuous. Since $\langle-\Delta u,u\rangle=\|\nabla u\|^2$, the function $e=-\Delta u-\Lambda u$ is orthogonal to $u$, and almost everywhere
$$
\Lambda'=\frac{2\langle-\Delta u,u'\rangle-2\Lambda\langle u,u'\rangle}{\|u\|^2}=\frac{2\langle e,u'\rangle}{\|u\|^2}=\frac{2\langle e,f-e\rangle}{\|u\|^2}\le\frac{\|f\|^2}{2\|u\|^2}\le\frac{K^2}2\,\Lambda.
$$
Here we used $u'=-e-\Lambda u+f$ and $\langle e,f\rangle\le\|e\|^2+\frac14\|f\|^2$. Hence $\Lambda(t)\le\Lambda(t_0)\,e^{K^2(t-t_0)/2}$, so $\Lambda$ is bounded on $[t_0,t_1)$. Moreover
$$
\bigl(\log\|u\|^2\bigr)'=\frac{2\langle u,\Delta u+f\rangle}{\|u\|^2}\ge-2\Lambda-\frac{2\|f\|}{\|u\|}\ge-2\Lambda-2K\Lambda^{1/2}.
$$
So $\log\|u(t)\|^2$ is bounded below on $[t_0,t_1)$. This contradicts $\|u(t)\|\to\|u(t_1)\|=0$ for $t\to t_1$.
:::

Since $\|v\|\le\lambda_1^{-1/2}\|\nabla v\|$ for $v\in H^1_0(\Omega)$ ({prf:ref}`cor-poincare-optimal-constant`), item (2) covers the equation $\partial_tu=\Delta u+b\cdot\nabla u+cu$ with bounded measurable coefficients. It also covers the difference $u=v-w$ of two solutions of $\partial_tv=\Delta v+F(x,t,v)$ with a function $F$ that is Lipschitz continuous in $v$ with a fixed constant. If $v(T)=w(T)$, then $v=w$ at all times in $[0,T]$.

:::{prf:example} The interval
:label: ex-heat-equation-interval

Let $n=1$ and $\Omega=(0,\pi)$. By {prf:ref}`ex-dirichlet-eigenvalues-boxes-balls` the eigenvalues are $\lambda_k=k^2$, with the eigenfunctions $\varphi_k(x)=\sqrt{2/\pi}\,\sin(kx)$.

1. The heat kernel has two expansions, one for large and one for small times: for $x,y\in(0,\pi)$ and $t>0$ we have
   $$
   \frac2\pi\sum_{k=1}^\infty e^{-k^2t}\sin(kx)\sin(ky)=\sum_{m\in\mathbb{Z}}\bigl(h_t(x-y-2\pi m)-h_t(x+y-2\pi m)\bigr).
   $$
1. For $u_0=1$ the solution is
   $$
   u(x,t)=\frac4\pi\sum_{k\text{ odd}}\frac{e^{-k^2t}\sin(kx)}k.
   $$
   All its derivatives extend continuously to $[0,\pi]\times(0,\infty)$, but $u$ is not the restriction of a continuous function on $[0,\pi]\times[0,\infty)$, because $u(0,t)=0$ for $t>0$ and $u_0=1$.
1. Not every function is the value of a solution at a positive time. There is $u_0\in L^2(0,\pi)$ with $S(T)u_0=g$ if and only if $\sum_ke^{2k^2T}\langle g,\varphi_k\rangle^2<\infty$. For $g=1$ this is false for all $T>0$.

:::

:::{prf:proof}
(1) Let $u_0$ be a test function on $(0,\pi)$. We extend it to an odd function on $(-\pi,\pi)$, and then to a function $\tilde u_0$ on $\mathbb{R}$ with the period $2\pi$. This function is infinitely differentiable and bounded. By {prf:ref}`thm-heat-equation-continuous-data` $w(x,t)=\int_{\mathbb{R}}h_t(x-y)\,\tilde u_0(y)\,dy$ is a classical solution of the heat equation with the continuous initial values $\tilde u_0$. It is odd in $x$ and has the period $2\pi$, so $w(0,t)=w(\pi,t)=0$. By {prf:ref}`prop-classical-heat-solutions-weak` its restriction to $(0,\pi)$ is the weak solution $S(t)u_0$. The integral over $\mathbb{R}$ is the sum of the integrals over the intervals $(2\pi m-\pi,2\pi m+\pi)$, so
$$
w(x,t)=\int_0^\pi\sum_{m\in\mathbb{Z}}\bigl(h_t(x-y-2\pi m)-h_t(x+y-2\pi m)\bigr)\,u_0(y)\,dy.
$$
The series converges uniformly for $y\in[0,\pi]$. By {prf:ref}`thm-dirichlet-heat-kernel`(2) the integral is equal to $\int_0^\pi p_\Omega(t,x,y)\,u_0(y)\,dy$, first for almost every $x$ and then for all $x$ by continuity. As $u_0$ is arbitrary, and both kernels are continuous in $y$, they are equal.

(2) We have $\int_0^\pi\sin(kx)\,dx=\frac2k$ for odd $k$ and $0$ for even $k$. So the formula is {prf:ref}`thm-dirichlet-heat-existence`(3). The other claims follow from {prf:ref}`thm-dirichlet-heat-smoothing`(3).

(3) The coefficients of $S(T)u_0$ are $e^{-k^2T}\langle u_0,\varphi_k\rangle$. For $g=1$ and odd $k$ we have $\langle g,\varphi_k\rangle^2=\frac8{\pi k^2}$.
:::

% history

Fourier solved the heat equation for bounded bodies, such as a rod or a cube, by trigonometric
series in a monograph of 1807. Narasimhan describes this work, its reception by Lagrange and
Laplace, and the later step to infinite bodies {cite:p}`Narasimhan2010`.

The existence and uniqueness theorem for weak solutions, for equations with coefficients that
depend on the time, is stated in the book of Brezis with the name of J.-L. Lions
{cite:p}`Brezis2011`. The book treats the heat equation on sets with a smooth boundary by the
theorem of Hille and Yosida, with the energy identities, the compatibility conditions, and the
maximum principle by truncation. Han derives the smoothness of solutions on an interval, up to the
boundary and the initial time, directly from the sine series {cite:p}`Han2011`. The estimates in
the norms of $L^p$, the comparison of the solution on an arbitrary domain with the solution on the
whole space, and the exponential decay are collected in an appendix of the book of Quittner and
Souplet {cite:p}`QuittnerSouplet2019`. The expansion of the heat kernel in eigenfunctions and its
monotone dependence on the set are in the survey of Grebenkov and Nguyen, who note that the
monotonicity can fail for the insulated boundary {cite:p}`GrebenkovNguyen2013`.

Kotschwar writes that the technique with the energy quotient and logarithmic convexity in the
proof of backward uniqueness goes back to Agmon and Nirenberg, a few years after a method of Lees
and Protter with weighted estimates, and that several authors have simplified and extended it
{cite:p}`Kotschwar2016`. The proof given here follows Ghisi, Gobbino, and Haraux, who use the
quotient to classify the decay rates of the solutions of semilinear equations
{cite:p}`GhisiGobbinoHaraux2015`.

% formalisation-note

Existence, uniqueness, and the energy identity for weak solutions with the boundary values zero are formalised in Tau Ceti (by the Tau Ceti contributors), for uniformly elliptic operators with coefficients that depend on $x$ and $t$, in the file `DirichletProblem.lean` of the folder `TauCeti/Analysis/PDE/Parabolic`. The expansion in eigenfunctions is in `Semigroup.lean` in the same folder, and the one for an interval is in `SineSeries.lean`. Theorems on evolution equations in abstract Hilbert spaces, which apply to the insulated boundary too, are in `SolutionOperator.lean`, `Autonomous.lean`, and `TimeRegularity.lean` there. The maximum principle is in `MaximumPrinciple/Parabolic/WeakSolution.lean` in `TauCeti/Analysis/PDE`. The heat kernel of a bounded set, the smoothness of the solutions, and backward uniqueness were not found in Tau Ceti or Mathlib at the commits linked here.
