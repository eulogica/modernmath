(sec-holder-continuity-boundary)=
# Hölder continuity up to the boundary

Weak solutions of elliptic equations in divergence form are Hölder continuous in the interior, even if the coefficients are only bounded and measurable ({prf:ref}`thm-holder-right-hand-side`). This page treats their behaviour at the boundary for the Dirichlet problem. If the boundary values are Hölder continuous, and if near each boundary point the complement of the open set fills at least a fixed part of every small ball, then the solution is Hölder continuous up to the boundary. The boundary itself need not be the graph of a function. For example, let
$u$ be the harmonic function $r^{\pi/\omega}\sin(\pi\vartheta/\omega)$ on the sector $0<\vartheta<\omega$ of the plane, in polar coordinates. It vanishes on the two sides of the sector, and near the corner it is Hölder continuous with the exponent $\pi/\omega$ if $\omega\ge\pi$, and with no larger exponent.

The proof reduces the boundary to the interior. The part of the solution that lies above the boundary values is extended by zero to a full ball. The extension satisfies the same Caccioppoli inequality as a solution, and it vanishes on a fixed part of the ball. So its supremum drops by a fixed factor when the radius is divided by eight.

This page contains:

* the exterior density condition ({prf:ref}`def-exterior-density`), which holds for convex sets and for bounded Lipschitz domains ({prf:ref}`prop-exterior-density-examples`);
* the reduction of the supremum at a boundary point ({prf:ref}`lem-boundary-oscillation`);
* continuity at a boundary point ({prf:ref}`thm-boundary-continuity`), and Hölder continuity up to the boundary ({prf:ref}`thm-global-holder-dirichlet`);
* the solution of the Dirichlet problem for all continuous boundary values ({prf:ref}`thm-dirichlet-continuous-data`);
* examples on the exponent and on the condition at the boundary ({prf:ref}`ex-sector-exponent` and {prf:ref}`ex-punctured-ball-boundary-values`).

**Conventions.** The conventions of [](#sec-maximum-principle-weak-solutions) and [](#sec-holder-continuity-weak-solutions) are in force. So $\Omega\subseteq\mathbb{R}^n$ is open and not empty, and $L$ is a uniformly elliptic operator in divergence form on $\Omega$ with coefficients $A$, $b$, and $c$ and constants $\lambda$, $\Lambda$, $\beta$, and $\gamma$. We write $B_r(x)$ for the open ball with centre $x$ and radius $r$, and $\omega_n$ for the volume of the unit ball. A
function on $\Omega$ that is equal almost everywhere to a continuous function is identified with it. In proofs $C$ denotes a constant that depends only on the quantities named in the statement, and that may change from one inequality to the next.

## The exterior density condition

:::{prf:definition} Exterior density condition
:label: def-exterior-density

Let $0<\theta\le1$ and $R_1>0$. The set $\Omega$ satisfies the *exterior density condition* at a point $z\in\partial\Omega$ with the constants $\theta$ and $R_1$ if
$$
|B_s(z)\setminus\Omega|\ge\theta\,|B_s(z)|\qquad\text{for }0<s\le R_1.
$$
It satisfies the condition *uniformly* if there are constants $\theta$ and $R_1$ that serve for all points $z\in\partial\Omega$.
:::

:::{prf:proposition} Cones, convex sets, and Lipschitz domains
:label: prop-exterior-density-examples

The exterior density condition holds in the following cases.

1. Let $z\in\partial\Omega$, let $V\subseteq\mathbb{R}^n$ be an open set with $tV\subseteq V$ for all $t>0$, and let $V\ne\emptyset$. If $(z+V)\cap B_{R_1}(z)$ does not meet $\Omega$, then $\Omega$ satisfies the exterior density condition at $z$ with the constants $\theta=|V\cap B_1(0)|/\omega_n$ and $R_1$.
1. If $\Omega$ is convex and $\Omega\ne\mathbb{R}^n$, it satisfies the condition uniformly with $\theta=\frac12$ and every $R_1>0$.
1. If $\Omega$ is a bounded Lipschitz domain, it satisfies the condition uniformly.

:::

:::{prf:proof}
(1) For $0<s\le R_1$ the set $B_s(z)\setminus\Omega$ contains $z+s(V\cap B_1(0))$, whose measure is $s^n|V\cap B_1(0)|$.

(2) Let $z\in\partial\Omega$. As $\Omega$ is open and convex and $z\notin\Omega$, there is a vector $\nu\ne0$ with $x\cdot\nu<z\cdot\nu$ for all $x\in\Omega$ ({prf:ref}`thm-locally-convex-separation`). So (1) applies to the half-space $V=\{v:v\cdot\nu>0\}$.

(3) Let $a\in\partial\Omega$, and let $T$, $K$, $\gamma$, $r$, and $h$ form a Lipschitz chart at $a$, with $K>0$. Let $U$ be the image under $T$ of the set of the points with $|x'|<\frac r2$ and $|x_n|<h$. A point of $\partial\Omega\cap U$ has the form $z=T(y)$ with $y=(y',\gamma(y'))$, and $|\gamma(y')|\le K|y'|<\frac h2$. For $s=\min(\frac r2,\frac h2)$ the ball $B_s(y)$ is contained in the set $Z$ of {prf:ref}`def-lipschitz-domain`. The points $x$ of this
ball with $x_n-\gamma(y')<-K|x'-y'|$ satisfy $x_n<\gamma(x')$, so $T(x)\notin\Omega$. By (1), with the image of the cone $\{x:x_n<-K|x'|\}$ under the linear part of $T$, the condition holds at $z$ with constants that depend only on the chart. As $\partial\Omega$ is compact, it is covered by finitely many of the sets $U$.
:::

A ball without its centre does not satisfy the condition at the centre, because the complement has measure zero near this point.

## The reduction of the supremum at the boundary

:::{prf:lemma} Oscillation at a boundary point
:label: lem-boundary-oscillation

Let $q>\max(n,2)$ and $0<\theta\le1$. There are a number $\delta\in(0,1)$ that depends only on $n$, $\theta$, and $\Lambda/\lambda$ and a constant $C$ that depends only on $n$, $q$, and $\Lambda/\lambda$ such that the following holds. Let $|\Omega|<\infty$ and $c=0$, let $f\in L^{q/2}(\Omega)$ and $F\in L^q(\Omega;\mathbb{R}^n)$, let $g\in H^1(\Omega)$ be bounded, and let $u$ be a bounded weak solution of $Lu=f+\operatorname{div}F$ in $\Omega$, $u=g$ on $\partial\Omega$. Let $z\in\partial\Omega$ and $t\in\mathbb{R}$, and for $r>0$ let $\Omega_r=\Omega\cap B_r(z)$,
$$
\begin{aligned}
\Phi(r)&=\operatorname*{ess\,sup}_{\Omega_r}|u-t|,\qquad G(r)=\operatorname*{ess\,sup}_{\Omega_r}|g-t|,\\
K(r)&=\frac1\lambda\Bigl(r^{2-2n/q}\,\|f\|_{L^{q/2}(\Omega_r)}+r^{1-n/q}\,\|F\|_{L^q(\Omega_r)}\Bigr).
\end{aligned}
$$
If $\varrho>0$ satisfies $\beta\varrho\le\lambda$ and $|B_{\varrho/4}(z)\setminus\Omega|\ge\theta\,|B_{\varrho/4}(z)|$, then
$$
\Phi(\varrho/8)\le(1-\delta)\,\Phi(\varrho)+G(\varrho)+C\,K(\varrho).
$$
:::

:::{prf:proof}
As $c=0$, we can replace $u$ and $g$ by $u-t$ and $g-t$. So let $t=0$. We write $D=\Omega_\varrho$ and $B=B_\varrho(z)$. Let $w\in H^1_0(D)$ be the weak solution of $Lw=f+\operatorname{div}F$ in $D$ ({prf:ref}`thm-dirichlet-problem-nonnegative`). As $|D|\le\omega_n\varrho^n$, {prf:ref}`thm-weak-supremum-bound`(2) gives $|w|\le m$ with $m=CK(\varrho)$. The function $v=u-w\in H^1(D)$ satisfies $a_L(v,\varphi)=0$ for all $\varphi\in H^1_0(D)$. Let $k=G(\varrho)$. Then $|v|\le\Phi(\varrho)+m$ and $g\le k$ on $D$.

Let $\zeta$ be a test function on $B$, and let $l\ge k$. We show that $\zeta(v-l)^+$ and $\zeta^2(v-l)^+$ belong to $H^1_0(D)$. Extended by zero to $\Omega$, the function $w$ belongs to $H^1_0(\Omega)$. So $h=(u-g-w)^+$ belongs to $H^1_0(\Omega)$ ({prf:ref}`prop-truncation-zero-boundary`(1)). If test functions $\varphi_j$ on $\Omega$ converge to $h$ in $H^1(\Omega)$, then $\zeta\varphi_j$ and $\zeta^2\varphi_j$ are test functions on $D$, and they converge to $\zeta h$ and $\zeta^2h$ in $H^1(D)$. So these functions belong to $H^1_0(D)$, and the same holds for $|\zeta|h$ by {prf:ref}`prop-truncation-zero-boundary`(1). On $D$ we have $0\le(v-l)^+\le(v-g)^+=h$, and the claim follows from {prf:ref}`prop-truncation-zero-boundary`(2).

Let $V=(v-k)^+$ on $D$ and $V=0$ on $B\setminus D$. By the claim and {prf:ref}`prop-sobolev-zero-boundary`(1) the function $\zeta V$ belongs to $H^1(\mathbb{R}^n)$ for all test functions $\zeta$ on $B$. So $V$ is weakly differentiable on $B$, its gradient is $\nabla(v-k)^+$ on $D$ and $0$ on $B\setminus D$, and $V\in H^1(B)$. For $l\ge k$ we use the function $\zeta^2(v-l)^+$ in the equation for $v$, and the computation in the proof of {prf:ref}`prop-weak-subsolutions-de-giorgi` gives
$$
\int_D\zeta^2\,|\nabla(v-l)^+|^2\,dx\le\mu\int_D|\nabla\zeta|^2\bigl((v-l)^+\bigr)^2\,dx+\nu\int_D\zeta^2\bigl((v-l)^+\bigr)^2\,dx
$$
with $\mu=8\Lambda^2/\lambda^2$ and $\nu=2\beta^2/\lambda^2$. As $(v-l)^+=(V-(l-k))^+$ on $D$, this means that $V$ satisfies Caccioppoli's inequality above every level $l'\ge0$ on $B$ with the constants $\mu$ and $\nu$.

Let $M=\max(\Phi(\varrho)+m-k,0)$. Then $0\le V\le M$, and $V=0$ on $B_{\varrho/4}(z)\setminus\Omega$. We apply {prf:ref}`prop-reduction-of-supremum` on the open set $B$ to the function $V$ and the ball $B_R(z)$ with $R=\frac\varrho4$, with the level $0$, the bound $M$, and $T=3+\mu$. There is a number $\delta$ that depends only on $n$, $\theta$, and $\Lambda/\lambda$ with $V\le(1-\delta)M$ on $B_{\varrho/8}(z)$. Hence on $\Omega_{\varrho/8}$
$$
\begin{aligned}
u\le v+m\le k+V+m&\le k+(1-\delta)\max\bigl(\Phi(\varrho)+m-k,0\bigr)+m\\
&\le(1-\delta)\,\Phi(\varrho)+k+2m.
\end{aligned}
$$
The function $-u$ is a weak solution for the data $-f$, $-F$, and $-g$, and so it satisfies the same inequality.
:::

## Continuity up to the boundary

:::{prf:theorem} Continuity at a boundary point
:label: thm-boundary-continuity

Let $|\Omega|<\infty$, $c\ge0$, and $q>\max(n,2)$, let $f\in L^{q/2}(\Omega)$ and $F\in L^q(\Omega;\mathbb{R}^n)$, let $g\in H^1(\Omega)$ be bounded, and let $u$ be the weak solution of $Lu=f+\operatorname{div}F$ in $\Omega$, $u=g$ on $\partial\Omega$. Let $\Omega$ satisfy the exterior density condition at the point $z\in\partial\Omega$, and let $g$ be continuous on $\Omega$ with $g(x)\to t$ for $x\to z$. Then $u(x)\to t$ for $x\to z$.
:::

:::{prf:proof}
By {prf:ref}`thm-weak-supremum-bound`(2) the function $u$ is bounded, and by {prf:ref}`thm-holder-right-hand-side` it is continuous on $\Omega$. It is a weak solution of the equation $-\operatorname{div}(A\nabla u)+b\cdot\nabla u=f_0+\operatorname{div}F$ with $f_0=f-cu\in L^{q/2}(\Omega)$. So {prf:ref}`lem-boundary-oscillation` gives, for all small $\varrho$ and with a fixed $\delta\in(0,1)$,
$$
\Phi(\varrho/8)\le(1-\delta)\,\Phi(\varrho)+G(\varrho)+C\,K(\varrho).
$$
The function $\Phi$ is bounded and nondecreasing, so it has a limit $\Phi_0\ge0$ for $\varrho\to0$. The numbers $G(\varrho)$ and $K(\varrho)$ tend to $0$. Hence $\Phi_0\le(1-\delta)\Phi_0$, and so $\Phi_0=0$.
:::

:::{prf:theorem} Hölder continuity up to the boundary
:label: thm-global-holder-dirichlet

Let $|\Omega|<\infty$, and let $\Omega$ satisfy the exterior density condition uniformly with the constants $\theta$ and $R_1$. Let $c\ge0$, $q>\max(n,2)$, $f\in L^{q/2}(\Omega)$, and $F\in L^q(\Omega;\mathbb{R}^n)$. Let $g\in H^1(\Omega)$ be bounded with $|g|\le N_0$ and $\kappa$-Hölder with the constant $N_1$, where $0<\kappa\le1$. Let $u$ be the weak solution of $Lu=f+\operatorname{div}F$ in $\Omega$, $u=g$ on $\partial\Omega$. Then $u$ has a continuous extension to $\overline\Omega$ that is equal to the continuous extension of $g$ on $\partial\Omega$, and
$$
|u(x)-u(y)|\le C\,\Bigl(N_0+N_1+\frac1\lambda\bigl(\|f\|_{q/2}+\|F\|_q\bigr)\Bigr)\,|x-y|^\alpha\qquad\text{for all }x,y\in\overline\Omega.
$$
Here $\alpha\in(0,1)$ depends only on $n$, $q$, $\kappa$, $\theta$, and $\Lambda/\lambda$, and $C$ depends only on these numbers and on $R_1$, $|\Omega|$, $\beta/\lambda$, and $\gamma/\lambda$.
:::

:::{prf:proof}
Let $N$ be the number in the bracket. By {prf:ref}`thm-weak-supremum-bound`(2) $|u|\le CN$, and as in the proof of {prf:ref}`thm-boundary-continuity` $u$ is a weak solution of $-\operatorname{div}(A\nabla u)+b\cdot\nabla u=f_0+\operatorname{div}F$ with $f_0=f-cu$. Here $\frac1\lambda\|f_0\|_{q/2}\le CN$. Let $R_0\le\min(1,R_1)$ be the largest number with $\beta R_0\le\lambda$ and $\gamma R_0^2\le\lambda$, and let $\kappa_0=\min(\kappa,1-\frac nq)$.

*Boundary points.* For $z\in\partial\Omega$ let $\Phi_z$ be the function $\Phi$ of {prf:ref}`lem-boundary-oscillation` with $t=g(z)$. The functions $G$ and $K$ of the lemma satisfy $G(\varrho)\le N\varrho^\kappa$ and $K(\varrho)\le CN\varrho^{1-n/q}$ for $\varrho\le1$. So there is a constant $C_1$ with
$$
\Phi_z(\varrho/8)\le(1-\delta)\,\Phi_z(\varrho)+C_1N\varrho^{\kappa_0}\qquad\text{for }0<\varrho\le R_0.
$$
Let $\alpha_1$ be given by $8^{-\alpha_1}=1-\delta$, let $\alpha_2$ be the exponent of {prf:ref}`thm-holder-right-hand-side`, and let $\alpha=\frac12\min(\kappa_0,\alpha_1,\alpha_2)$. We choose a constant $C_2$ with $\Phi_z(R_0)\le C_2N$ for all $z$ and $C_2(1-8^{\alpha-\alpha_1})\ge8^\alpha C_1$. Then $\Phi_z(8^{-j}R_0)\le C_2N\,8^{-\alpha j}$ for all $j\ge0$. For if this holds for $j$, then
$$
\begin{aligned}
\Phi_z(8^{-j-1}R_0)&\le8^{-\alpha_1}\,C_2N\,8^{-\alpha j}+C_1N\,8^{-\kappa_0j}\\
&\le8^{-\alpha(j+1)}\bigl(8^{\alpha-\alpha_1}C_2+8^\alpha C_1\bigr)N\le C_2N\,8^{-\alpha(j+1)}.
\end{aligned}
$$
As $\Phi_z$ is nondecreasing, it follows that

$$
\Phi_z(r)\le CNr^\alpha\qquad\text{for all }z\in\partial\Omega\text{ and }0<r\le R_0.
$$ (eq-oscillation-boundary-points)

*Interior points.* Let $x\in\Omega$, let $d$ be the distance of $x$ from $\partial\Omega$, let $z\in\partial\Omega$ with $|x-z|=d$, and let $R=\min(d,\frac12R_0)$. Then $B_R(x)\subseteq\Omega$. The function $u-g(z)$ solves the same equation as $u$ on this ball. So by {prf:ref}`thm-holder-right-hand-side`, for $0<r\le\frac R2$,

$$
\operatorname{osc}_{B_r(x)}u\le C\,\Bigl(\frac rR\Bigr)^{\alpha_2}\Bigl(\sup_{B_R(x)}|u-g(z)|+NR^{\kappa_0}\Bigr)\le C\,\Bigl(\frac rR\Bigr)^\alpha NR^\alpha=CNr^\alpha.
$$ (eq-oscillation-interior-points)

For the second inequality note that $B_R(x)\subseteq B_{2d}(z)$ and use {eq}`eq-oscillation-boundary-points` if $d\le\frac12R_0$. Otherwise $R=\frac12R_0$, and the supremum is at most $CN$.

*The estimate.* Let $x,y\in\Omega$ and $s=|x-y|>0$, and let $d$, $z$, and $R$ be as before. If $s<\frac R4$, we use {eq}`eq-oscillation-interior-points` with $r=2s$. If $s\ge\frac R4$ and $R=\frac12R_0$, or if $6s>R_0$, then $|u(x)-u(y)|\le CN\le CNs^\alpha$. In the remaining case $d=R\le4s$ and $6s\le R_0$, the points $x$ and $y$ lie in $B_{6s}(z)$, and {eq}`eq-oscillation-boundary-points` gives $|u(x)-u(y)|\le2\Phi_z(6s)\le CNs^\alpha$.

So $u$ is uniformly continuous on $\Omega$ and has a continuous extension to $\overline\Omega$, for which the estimate holds too. By {eq}`eq-oscillation-boundary-points` its value at $z\in\partial\Omega$ is $g(z)$.
:::

By {prf:ref}`prop-exterior-density-examples` the theorem applies to bounded convex open sets and to bounded Lipschitz domains.

## Continuous boundary values

A continuous function on $\partial\Omega$ need not be the restriction of a function in $H^1(\Omega)$ that is continuous on $\overline\Omega$. So the Dirichlet problem with these boundary values need not have a weak solution in $H^1(\Omega)$. We say that a function $u$ on $\Omega$ is a *local weak solution* of $Lu=\ell$ if for every open set $D$ whose closure is compact and contained in $\Omega$ the restriction of $u$ to $D$ belongs to $H^1(D)$ and is a weak solution of $Lu=\ell$ in $D$.

:::{prf:theorem} Dirichlet problem with continuous boundary values
:label: thm-dirichlet-continuous-data

Let $\Omega$ be bounded, and let it satisfy the exterior density condition at every point of $\partial\Omega$. Let $c\ge0$, $q>\max(n,2)$, $f\in L^{q/2}(\Omega)$, and $F\in L^q(\Omega;\mathbb{R}^n)$. For every continuous function $\varphi$ on $\partial\Omega$ there is exactly one continuous function $u$ on $\overline\Omega$ that is a local weak solution of $Lu=f+\operatorname{div}F$ in $\Omega$ and is equal to $\varphi$ on $\partial\Omega$.
:::

:::{prf:proof}
*Existence.* By {prf:ref}`thm-tietze-extension` and {prf:ref}`thm-stone-weierstrass` the function $\varphi$ has a continuous extension $g$ to $\overline\Omega$, and there are polynomials $g_j$ that converge to $g$ uniformly on $\overline\Omega$. Let $u_j$ be the weak solution of $Lu_j=f+\operatorname{div}F$ in $\Omega$, $u_j=g_j$ on $\partial\Omega$ ({prf:ref}`thm-dirichlet-problem-nonnegative`). By {prf:ref}`thm-holder-right-hand-side` and {prf:ref}`thm-boundary-continuity` it is continuous on $\overline\Omega$, with $u_j=g_j$ on $\partial\Omega$. The difference $u_i-u_j$
is the weak solution with right-hand side $0$ and the boundary values $g_i-g_j$. So $|u_i-u_j|\le\sup_\Omega|g_i-g_j|$ by {prf:ref}`thm-weak-supremum-bound`(2). Hence the functions $u_j$ converge uniformly on $\overline\Omega$ to a continuous function $u$ with $u=\varphi$ on $\partial\Omega$. Let $D$ be an open set whose closure is compact and contained in $\Omega$, and let $\zeta$ be a test function on $\Omega$ that is $1$ on $D$. By {prf:ref}`prop-caccioppoli-inequality` for $u_i-u_j$ the gradients $\nabla u_j$ form a Cauchy sequence in $L^2(D)$. So $u_j\to u$ in $H^1(D)$, and $u$ is a
weak solution of $Lu=f+\operatorname{div}F$ in $D$.

*Uniqueness.* Let $v$ be the difference of two such functions. It is continuous on $\overline\Omega$, vanishes on $\partial\Omega$, and is a local weak solution of $Lv=0$. Let $\varepsilon>0$. The set of the points with $v\ge\varepsilon$ is a compact subset of $\Omega$, so it is contained in an open set $D$ whose closure is compact and contained in $\Omega$. The function $(v-\varepsilon)^+$ vanishes outside a compact subset of $D$, so it belongs to $H^1_0(D)$ ({prf:ref}`prop-sobolev-zero-boundary`(2)). This means that $v\le\varepsilon$ on $\partial D$. By {prf:ref}`thm-weak-maximum-principle-divergence`
$v\le\varepsilon$ on $D$, and so on $\Omega$. The same holds for $-v$. Hence $v=0$.
:::

## Examples

:::{prf:example} Sectors and the slit disc
:label: ex-sector-exponent

Let $\pi<\omega\le2\pi$, and let $\Omega$ be the set of the points $(r\cos\vartheta,r\sin\vartheta)$ of the plane with $0<r<1$ and $0<\vartheta<\omega$. For $\omega=2\pi$ this is the slit disc, that is, the open unit disc without the points $(x_1,0)$ with $x_1\ge0$. The function
$$
u=r^{\pi/\omega}\sin\frac{\pi\vartheta}\omega
$$
is harmonic in $\Omega$, since it is the imaginary part of a branch of $z^{\pi/\omega}$, and it vanishes for $\vartheta=0$ and $\vartheta=\omega$. We have $|\nabla u|=\frac\pi\omega r^{\pi/\omega-1}$, and so $u\in H^1(\Omega)$. Let $\eta$ be an infinitely differentiable function on the plane with values in $[0,1]$ that is $0$ for $r\le\frac14$ and $1$ for $r\ge\frac12$, and let $g=\eta u$. Extended by $0$ to the unit disc, it is continuous and piecewise continuously differentiable with a bounded gradient, so it is Lipschitz continuous. The function $h=u-g$ is continuous on $\overline\Omega$ and vanishes on $\partial\Omega$. For $\varepsilon>0$ the function $(h-\varepsilon)^+$ vanishes outside a compact subset of $\Omega$, and for $\varepsilon\to0$ it converges to $h$ in $H^1(\Omega)$. So $h\in H^1_0(\Omega)$ ({prf:ref}`prop-positive-part-gradient` and {prf:ref}`prop-sobolev-zero-boundary`(2)). Thus $u$ is
the weak solution of $-\Delta u=0$ in $\Omega$, $u=g$ on $\partial\Omega$.

On the ray $\vartheta=\frac\omega2$ we have $u=r^{\pi/\omega}$, and $u$ tends to $0$ at the origin. So $u$ is not Hölder continuous near the origin with an exponent larger than $\frac\pi\omega<1$, although the operator has constant coefficients and $g$ is Lipschitz continuous. For $\omega<2\pi$ the set $\Omega$ is a bounded Lipschitz domain. So an exponent larger than $\frac12$ does not serve in {prf:ref}`thm-global-holder-dirichlet` for all bounded Lipschitz domains, even for the Laplace operator. For $\omega=2\pi$ the exterior density condition does not hold at the points of the slit, but $u$ is Hölder continuous with the
exponent $\frac12$ all the same.
:::

:::{prf:example} A ball without its centre
:label: ex-punctured-ball-boundary-values

The condition at the point $z$ in {prf:ref}`thm-boundary-continuity` cannot be omitted. Let $n\ge2$ and $\Omega=B_1(0)\setminus\{0\}$, and let $g$ be a test function on $B_1(0)$ with $g(0)=1$. For $j\ge2$ let $\psi_j(x)$ be $0$ for $|x|\le j^{-2}$, $1$ for $|x|\ge j^{-1}$, and $\log(j^2|x|)/\log j$ in between. This is a Lipschitz continuous function, and
$$
\int|\nabla\psi_j|^2\,dx=\frac{n\,\omega_n}{(\log j)^2}\int_{j^{-2}}^{j^{-1}}r^{n-3}\,dr\le\frac{n\,\omega_n}{(\log j)^2}\int_{j^{-2}}^{j^{-1}}\frac{dr}r=\frac{n\,\omega_n}{\log j}.
$$
The functions $\psi_jg$ vanish outside compact subsets of $\Omega$, and they converge to $g$ in $H^1(\Omega)$. So $g\in H^1_0(\Omega)$. The weak solution of $-\Delta u=0$ in $\Omega$, $u=g$ on $\partial\Omega$, is therefore $u=0$, and it does not tend to $g(0)=1$ at the boundary point $0$.
:::

% history

In the paper of 1958 on the continuity of solutions of parabolic and elliptic equations Nash calls
a boundary point regular if every small ball about it has at least a fixed fraction of its volume
outside the region. An appendix states that the solutions of the Dirichlet problem are continuous
up to the boundary if the boundary values are continuous and all boundary points are regular, and
that they are Hölder continuous if the boundary values are {cite:p}`Nash1958`. Detailed proofs are
not given there.

In 1963 Littman, Stampacchia, and Weinberger constructed a solution for all continuous boundary
functions and an arbitrary bounded domain. It need not take the prescribed value at every boundary
point. They proved that the points where it always does are the same for all operators with
bounded measurable coefficients, and so the same as for the Laplace operator
{cite:p}`LittmanStampacchiaWeinberger1963`. In 1965 Stampacchia treated equations with terms of
lower order and gave a Hölder estimate up to the boundary for the boundary values zero
{cite:p}`Stampacchia1965`. Trudinger proved estimates at the boundary for equations that are not
uniformly elliptic {cite:p}`Trudinger1973`. The book of Gilbarg and Trudinger derives the
continuity at the boundary from a weak Harnack inequality at the boundary, for open sets with
exterior cones, and remarks that a condition on the density of the complement is enough
{cite:p}`GilbargTrudinger2001`.

% formalisation-note

The results are formalised in Tau Ceti (by the Tau Ceti contributors), in the folder `TauCeti/Analysis/PDE/Regularity`. Its subfolder `Boundary` has the reduction of the supremum at a boundary point (`Oscillation.lean` and `Divergence.lean`) and the Hölder continuity up to the boundary (`ScalarDivergence.lean` and `GeneralData.lean`). The example of the slit disc is in `SlitDisc.lean`. The exterior density condition of Lipschitz domains is in `TauCeti/Analysis/Sobolev/LipschitzDomain`. {prf:ref}`thm-dirichlet-continuous-data` and {prf:ref}`ex-punctured-ball-boundary-values` are not formalised.
