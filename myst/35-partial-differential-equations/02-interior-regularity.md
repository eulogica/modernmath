(sec-interior-regularity)=
# Interior regularity of weak solutions

A weak solution of an elliptic equation of second order has, by definition, only weak derivatives of first order. If the coefficients and the right-hand side are regular, the solution is more regular than this. If the right-hand side is in $L^2$ and the coefficients of the terms of second order are Lipschitz functions, the solution has weak second derivatives that are locally in $L^2$. If all data are
infinitely differentiable, so is the solution. No condition on the values at the boundary is needed, and the estimates hold at a positive distance from the boundary. The regularity up to the boundary is the subject of [](#sec-boundary-regularity).

This page contains:

* weak solutions without boundary condition ({prf:ref}`def-weak-solution-equation`) and Caccioppoli's inequality ({prf:ref}`prop-caccioppoli-inequality` and {prf:ref}`cor-interior-gradient-estimate`);
* the existence and the estimate of the second derivatives ({prf:ref}`thm-interior-h2-regularity`), which rest on an estimate for difference quotients ({prf:ref}`lem-elliptic-difference-quotients`);
* the derivatives of higher order ({prf:ref}`thm-interior-higher-regularity`) and the smoothness of the solutions ({prf:ref}`cor-smooth-weak-solutions`);
* a solution without weak second derivatives for a coefficient with a jump ({prf:ref}`ex-transmission-no-second-derivatives`).

**Conventions.** The conventions of [](#sec-dirichlet-problem), [](#sec-sobolev-spaces-higher-order), and [](#sec-difference-quotients) are in force. So $\Omega\subseteq\mathbb{R}^n$ is open and not empty, $L$ is a uniformly elliptic operator in divergence form on $\Omega$ with coefficients $A=(a_{ij})$, $b$, and $c$ and constants $\lambda$, $\Lambda$, $\beta$, and $\gamma$, and $a_L$ is its bilinear form.
The norm of $H^k(\Omega)=W^{k,2}(\Omega)$ is $\|\cdot\|_{k,2}$. For $\omega\subseteq\mathbb{R}^n$ and $x\in\mathbb{R}^n$ let $\operatorname{dist}(x,\omega)$ be the distance, with $\operatorname{dist}(\omega,\emptyset)=\infty$. The letter $C$ denotes constants that may change from line to line.

For every set $\omega\subseteq\mathbb{R}^n$ and $s>0$ there is an infinitely differentiable function $\zeta$ on $\mathbb{R}^n$ with $0\le\zeta\le1$, with $\zeta(x)=1$ for $\operatorname{dist}(x,\omega)<s/4$ and $\zeta(x)=0$ for $\operatorname{dist}(x,\omega)>\frac34s$, and with $|\nabla\zeta|\le C_0/s$, where $C_0$ depends only on $n$. We can take
$\zeta=\varrho_{s/4}*1_E$ for $E=\{x:\operatorname{dist}(x,\omega)\le s/2\}$ ({prf:ref}`lem-mollification`). We call $\zeta$ a *cut-off function* for $\omega$ of width $s$. If $\omega$ is bounded, $\zeta$ is a test function.

## Weak solutions and Caccioppoli's inequality

:::{prf:definition} Weak solution of an elliptic equation
:label: def-weak-solution-equation

Let $f\in L^2(\Omega)$. A function $u\in H^1(\Omega)$ is a *weak solution* of the equation $Lu=f$ in $\Omega$ if
$$
a_L(u,v)=\int_\Omega fv\,dx\qquad\text{for all }v\in H^1_0(\Omega).
$$
:::

It is enough to require this for all test functions $v$ on $\Omega$ ({prf:ref}`prop-weak-classical-solutions`(1) with $g=u$). So the restriction of $u$ to a non-empty open subset $\Omega'$ of $\Omega$ is a weak solution of $Lu=f$ in $\Omega'$. The weak solutions of the Dirichlet problem of {prf:ref}`def-weak-solution-dirichlet` with the right-hand side $f$ and the boundary values $g$ are
the weak solutions $u$ of $Lu=f$ with $u-g\in H^1_0(\Omega)$.

:::{prf:proposition} Caccioppoli's inequality
:label: prop-caccioppoli-inequality

Let $f\in L^2(\Omega)$, and let $u\in H^1(\Omega)$ be a weak solution of $Lu=f$ in $\Omega$. Let $\zeta$ be a bounded and infinitely differentiable function on $\Omega$ with bounded gradient such that $\zeta^2u\in H^1_0(\Omega)$; this holds for example for all test functions $\zeta$ on $\Omega$. Then
$$
\int_\Omega\zeta^2\,|\nabla u|^2\,dx\le\frac{8\Lambda^2}{\lambda^2}\int_\Omega|\nabla\zeta|^2\,u^2\,dx+\Bigl(\frac{2\beta^2}{\lambda^2}+\frac{2\gamma}\lambda\Bigr)\int_\Omega\zeta^2u^2\,dx+\frac2\lambda\int_\Omega\zeta^2\,|fu|\,dx.
$$
:::

:::{prf:proof}
If $\zeta$ is a test function on $\Omega$, then $\zeta^2u\in H^1_0(\Omega)$ by {prf:ref}`prop-sobolev-zero-boundary`(2). We use $v=\zeta^2u$ in the equation. As $\nabla v=\zeta^2\nabla u+2\zeta u\nabla\zeta$ ({prf:ref}`prop-weak-derivative-properties`(3)), this gives
$$
\int_\Omega\zeta^2A\nabla u\cdot\nabla u\,dx=\int_\Omega\bigl(\zeta^2fu-2\zeta u\,A\nabla u\cdot\nabla\zeta-\zeta^2u\,b\cdot\nabla u-\zeta^2cu^2\bigr)\,dx.
$$
Let $X=\|\zeta\nabla u\|_2$, $Y=\|u\nabla\zeta\|_2$, and $Z=\|\zeta u\|_2$. By ellipticity and the Cauchy–Schwarz inequality
$$
\begin{aligned}
\lambda X^2&\le\int_\Omega\zeta^2|fu|\,dx+2\Lambda XY+\beta XZ+\gamma Z^2\\
&\le\int_\Omega\zeta^2|fu|\,dx+\frac\lambda2X^2+\frac{4\Lambda^2}\lambda Y^2+\Bigl(\frac{\beta^2}\lambda+\gamma\Bigr)Z^2,
\end{aligned}
$$
because $2\Lambda XY\le\frac\lambda4X^2+\frac{4\Lambda^2}\lambda Y^2$ and $\beta XZ\le\frac\lambda4X^2+\frac{\beta^2}\lambda Z^2$. We subtract $\frac\lambda2X^2$ and multiply by $2/\lambda$.
:::

:::{prf:corollary} Interior estimate of the gradient
:label: cor-interior-gradient-estimate

Let $f\in L^2(\Omega)$, and let $u\in H^1(\Omega)$ be a weak solution of $Lu=f$ in $\Omega$. Let $0<\delta\le1$, and let $\omega$ be an open subset of $\Omega$ with $\operatorname{dist}(\omega,\mathbb{R}^n\setminus\Omega)\ge\delta$. Then
$$
\|\nabla u\|_{L^2(\omega)}\le\frac C\delta\,\bigl(\|u\|_2+\|f\|_2\bigr)
$$
with a constant $C$ that depends only on $n$, $\lambda$, $\Lambda$, $\beta$, and $\gamma$.
:::

:::{prf:proof}
We may assume that $\omega$ is bounded, because the constant is the same for all sets $\omega\cap B(0,j)$ with $j\ge1$. Let $\zeta$ be a cut-off function for $\omega$ of width $\delta$. It is a test function on $\Omega$ with $|\nabla\zeta|\le C_0/\delta$. As $2|fu|\le f^2+u^2$ and $\delta\le1$, the claim follows from {prf:ref}`prop-caccioppoli-inequality`.
:::

## Second derivatives

The second derivatives are found by means of difference quotients $D_i^hu$ ({prf:ref}`def-difference-quotient`). We state the main estimate in a form that applies in the interior and also at a flat piece of the boundary.

:::{prf:lemma} Difference quotients of weak solutions
:label: lem-elliptic-difference-quotients

Let $A$ be uniformly elliptic on $\Omega$ with constants $\lambda$ and $\Lambda$, let $1\le i\le n$, and let the functions $a_{jl}$ have $i$-th weak partial derivatives with $|\partial_iA(x)\xi|\le K|\xi|$ for all $\xi\in\mathbb{R}^n$ and almost every $x\in\Omega$. Let $g\in L^2(\Omega)$, and let $u\in H^1(\Omega)$ satisfy
$$
\int_\Omega A\nabla u\cdot\nabla v\,dx=\int_\Omega gv\,dx\qquad\text{for all }v\in H^1_0(\Omega).
$$
Let $h\ne0$ be a real number, and let $\zeta\colon\Omega\to[0,1]$ be infinitely differentiable with $|\nabla\zeta|\le m$, such that $\zeta$ vanishes on a neighbourhood of $\Omega\setminus\Omega^{he_i}$ in $\Omega$. Let $w=\zeta^2D_i^hu$ on $\Omega^{he_i}$ and $w=0$ on the rest of $\mathbb{R}^n$. Suppose that the restrictions of $w$ and $D_i^{-h}w$ to $\Omega$ belong to $H^1_0(\Omega)$. Then
$$
\|\zeta\,D_i^h\nabla u\|_{L^2(\Omega^{he_i})}\le C\,\bigl(\|g\|_2+(K+m)\,\|\nabla u\|_2\bigr)
$$
with a constant $C$ that depends only on $\lambda$ and $\Lambda$.
:::

:::{prf:proof}
We write $D=D_i^h$. By {prf:ref}`prop-difference-quotient-rules`(3) $\nabla Du=D\nabla u$ on $\Omega^{he_i}$, so $\nabla w=\zeta^2D\nabla u+2\zeta\,(Du)\,\nabla\zeta$ on $\Omega^{he_i}$ ({prf:ref}`prop-weak-derivative-properties`(3)). By {prf:ref}`prop-sobolev-zero-boundary`(1) $w\in H^1(\mathbb{R}^n)$, and $\nabla w=0$ almost everywhere outside $\Omega^{he_i}$. We use the function $v=-D_i^{-h}w$ in the equation. By
{prf:ref}`prop-difference-quotient-rules`(3) $\nabla v=-D_i^{-h}\nabla w$, and by summation by parts and the product rule ({prf:ref}`prop-difference-quotient-rules`(2) and (1))
$$
\begin{aligned}
\int_\Omega gv\,dx=\int_\Omega A\nabla u\cdot\nabla v\,dx&=\int_{\Omega^{he_i}}D(A\nabla u)\cdot\nabla w\,dx\\
&=\int_{\Omega^{he_i}}\bigl(A(x+he_i)\,D\nabla u+(DA)\nabla u\bigr)\cdot\nabla w\,dx.
\end{aligned}
$$
Let
$$
X=\|\zeta\,D\nabla u\|_{L^2(\Omega^{he_i})},\quad Y=\|(Du)\,\nabla\zeta\|_{L^2(\Omega^{he_i})},\quad\text{and}\quad N=\|g\|_2+K\,\|\nabla u\|_2.
$$
By {prf:ref}`thm-difference-quotient-bound`(1) we have $Y\le m\,\|\nabla u\|_2$ and $\|v\|_2\le\|\partial_iw\|_2\le\|\nabla w\|_2$. By {prf:ref}`lem-weak-derivative-increments` $(DA)(x)\xi=\int_0^1\partial_iA(x+the_i)\xi\,dt$ for almost every $x\in\Omega^{he_i}$ and all $\xi$, so $|(DA)\nabla u|\le K|\nabla u|$. Finally $\|\nabla w\|_2\le X+2Y$, because $0\le\zeta\le1$. As $A(x+he_i)$ satisfies the
conditions of ellipticity for almost every $x\in\Omega^{he_i}$, we obtain
$$
\lambda X^2\le\int_{\Omega^{he_i}}\zeta^2A(x+he_i)D\nabla u\cdot D\nabla u\,dx\le N\,(X+2Y)+2\Lambda XY.
$$
Now $NX\le\frac\lambda4X^2+\frac1\lambda N^2$, $2NY\le\frac1\lambda N^2+\lambda Y^2$, and $2\Lambda XY\le\frac\lambda4X^2+\frac{4\Lambda^2}\lambda Y^2$. So $\frac\lambda2X^2\le\frac2\lambda N^2+\bigl(\lambda+\frac{4\Lambda^2}\lambda\bigr)Y^2$, and the claim follows.
:::

:::{prf:theorem} Second derivatives in the interior
:label: thm-interior-h2-regularity

Let $a_{ij}\in W^{1,\infty}(\Omega)$ for all $i,j$, and let $K$ be a number with $|\partial_lA(x)\xi|\le K|\xi|$ for all $l$, all $\xi\in\mathbb{R}^n$, and almost every $x\in\Omega$. Let $f\in L^2(\Omega)$, and let $u\in H^1(\Omega)$ be a weak solution of $Lu=f$ in $\Omega$. Let $0<\delta\le1$, and let $\omega\subseteq\Omega$ be a non-empty open set with
$\operatorname{dist}(\omega,\mathbb{R}^n\setminus\Omega)\ge\delta$. Then $u\in H^2(\omega)$, and
$$
\|u\|_{H^2(\omega)}\le\frac C{\delta^2}\,\bigl(\|u\|_{L^2(\Omega)}+\|f\|_{L^2(\Omega)}\bigr)
$$
with a constant $C$ that depends only on $n$, $\lambda$, $\Lambda$, $\beta$, $\gamma$, and $K$. Moreover
$$
-\sum_{i,j=1}^na_{ij}\,\partial_i\partial_ju-\sum_{i,j=1}^n(\partial_ia_{ij})\,\partial_ju+b\cdot\nabla u+cu=f\qquad\text{almost everywhere on }\Omega.
$$
:::

:::{prf:proof}
We may assume that $\omega$ is bounded, because the constant is the same for all sets $\omega\cap B(0,j)$ with $j\ge1$. Let $N=\{x:\operatorname{dist}(x,\omega)<\delta/2\}$. Then $N\subseteq\Omega$ and $\operatorname{dist}(N,\mathbb{R}^n\setminus\Omega)\ge\delta/2$. The function $g=f-b\cdot\nabla u-cu$ belongs to $L^2(\Omega)$, and $\int_NA\nabla u\cdot\nabla v\,dx=\int_Ngv\,dx$ for all $v\in H^1_0(N)$. By
{prf:ref}`cor-interior-gradient-estimate`
$$
\|\nabla u\|_{L^2(N)}+\|g\|_{L^2(N)}\le\frac C\delta\,\bigl(\|u\|_{L^2(\Omega)}+\|f\|_{L^2(\Omega)}\bigr).
$$

Let $\zeta$ be a cut-off function for $\omega$ of width $\delta/2$. It vanishes outside $\{x:\operatorname{dist}(x,\omega)\le\frac38\delta\}$. Let $1\le i\le n$ and $0<|h|<\delta/8$. Then $\{x:\operatorname{dist}(x,\omega)<\frac\delta2-|h|\}$ is contained in $N^{he_i}$, so $\zeta$ vanishes on a neighbourhood of $N\setminus N^{he_i}$. The function $w$ of {prf:ref}`lem-elliptic-difference-quotients` for the set
$N$ belongs to $H^1(\mathbb{R}^n)$ and vanishes outside the support of $\zeta$. The function $D_i^{-h}w$ vanishes outside the union of the support of $\zeta$ and its translate by $he_i$. Both sets are compact subsets of $N$, so the restrictions of $w$ and $D_i^{-h}w$ to $N$ belong to $H^1_0(N)$ ({prf:ref}`prop-sobolev-zero-boundary`(2)). As $\zeta=1$ on $\omega$, the lemma gives
$$
\begin{aligned}
\|D_i^h\nabla u\|_{L^2(\omega)}&\le C\,\Bigl(\|g\|_{L^2(N)}+\Bigl(K+\frac{2C_0}\delta\Bigr)\|\nabla u\|_{L^2(N)}\Bigr)\\
&\le\frac C{\delta^2}\,\bigl(\|u\|_{L^2(\Omega)}+\|f\|_{L^2(\Omega)}\bigr).
\end{aligned}
$$
This holds for all $h$ with $0<|h|<\delta/8$. By {prf:ref}`thm-difference-quotient-criterion` for the functions $\partial_ju$ on $\omega$ these have weak partial derivatives $\partial_i\partial_ju$ with the same bound. So $u\in H^2(\omega)$ with the estimate as claimed ({prf:ref}`prop-higher-weak-derivative-properties`(2)).

By {prf:ref}`prop-bounded-derivative-multiplication`(1) $a_{ij}\,\partial_ju$ has the weak derivative $a_{ij}\,\partial_i\partial_ju+(\partial_ia_{ij})\,\partial_ju$ on $\omega$. So for the difference $F$ of the two sides of the equation we have $\int_\omega F\varphi\,dx=a_L(u,\varphi)-\int_\Omega f\varphi\,dx=0$ for all test functions $\varphi$ on $\omega$, and $F=0$ almost everywhere on $\omega$
({prf:ref}`lem-fundamental-lemma-calculus-variations`). Countably many sets $\omega$ cover $\Omega$.
:::

If $\Omega=\mathbb{R}^n$, we can take $\omega=\mathbb{R}^n$ and $\delta=1$. Then the theorem says that $u\in H^2(\mathbb{R}^n)$.

## Derivatives of higher order

:::{prf:theorem} Higher regularity in the interior
:label: thm-interior-higher-regularity

Let $k\ge0$, let $a_{ij}\in W^{k+1,\infty}(\Omega)$ and $b_i,c\in W^{k,\infty}(\Omega)$ with norms at most $M$, and let $f\in H^k(\Omega)$. Let $u\in H^1(\Omega)$ be a weak solution of $Lu=f$ in $\Omega$. Let $0<\delta\le1$, and let $\omega\subseteq\Omega$ be a non-empty open set with $\operatorname{dist}(\omega,\mathbb{R}^n\setminus\Omega)\ge\delta$. Then $u\in H^{k+2}(\omega)$, and
$$
\|u\|_{H^{k+2}(\omega)}\le C\,\bigl(\|u\|_{L^2(\Omega)}+\|f\|_{H^k(\Omega)}\bigr)
$$
with a constant $C$ that depends only on $n$, $k$, $\lambda$, $M$, and $\delta$.
:::

:::{prf:proof}
The numbers $\Lambda$, $\beta$, $\gamma$, and $K$ can be bounded by $M$ and $n$. So the case $k=0$ is {prf:ref}`thm-interior-h2-regularity`. Let $k\ge1$, and let the theorem hold for $k-1$. Let $N=\{x:\operatorname{dist}(x,\omega)<\delta/2\}$. Then $\operatorname{dist}(N,\mathbb{R}^n\setminus\Omega)\ge\delta/2$ and $\operatorname{dist}(\omega,\mathbb{R}^n\setminus N)\ge\delta/2$. By the theorem for $k-1$ we have
$u\in H^{k+1}(N)$ with
$$
\|u\|_{H^{k+1}(N)}\le C\,\bigl(\|u\|_{L^2(\Omega)}+\|f\|_{H^{k-1}(\Omega)}\bigr).
$$

*The equation for a derivative.* Let $1\le i\le n$ and $g=f-b\cdot\nabla u-cu$. By {prf:ref}`prop-bounded-derivative-multiplication`(2) the functions $g$ and $(\partial_iA)\nabla u$ belong to $H^k(N)$. So
$$
F_i=\partial_ig+\operatorname{div}\bigl((\partial_iA)\nabla u\bigr)
$$
belongs to $H^{k-1}(N)$ ({prf:ref}`prop-sobolev-higher-order-recursion`), with $\|F_i\|_{H^{k-1}(N)}\le C\,(\|f\|_{H^k(\Omega)}+\|u\|_{H^{k+1}(N)})$. For a test function $\varphi$ on $N$ we use $\partial_i\varphi$ in the equation for $u$. As $\partial_i(A\nabla u)=A\nabla\partial_iu+(\partial_iA)\nabla u$ ({prf:ref}`prop-bounded-derivative-multiplication`(1) and {prf:ref}`prop-higher-weak-derivative-properties`(2)), we get
$$
\begin{aligned}
-\int_N\partial_ig\,\varphi\,dx&=\int_Ng\,\partial_i\varphi\,dx=\int_NA\nabla u\cdot\nabla\partial_i\varphi\,dx\\
&=-\int_NA\nabla\partial_iu\cdot\nabla\varphi\,dx+\int_N\operatorname{div}\bigl((\partial_iA)\nabla u\bigr)\,\varphi\,dx.
\end{aligned}
$$
So $\partial_iu\in H^1(N)$ is a weak solution of $-\operatorname{div}(A\nabla\partial_iu)=F_i$ in $N$.

By the theorem for $k-1$, applied to this equation, $\partial_iu\in H^{k+1}(\omega)$ and
$$
\|\partial_iu\|_{H^{k+1}(\omega)}\le C\,\bigl(\|\partial_iu\|_{L^2(N)}+\|F_i\|_{H^{k-1}(N)}\bigr)\le C\,\bigl(\|u\|_{L^2(\Omega)}+\|f\|_{H^k(\Omega)}\bigr).
$$
This holds for all $i$, so the claim follows from {prf:ref}`prop-sobolev-higher-order-recursion`.
:::

:::{prf:corollary} Smoothness of weak solutions
:label: cor-smooth-weak-solutions

Let the functions $a_{ij}$, $b_i$, $c$, and $f$ be infinitely differentiable on $\Omega$, with $f\in L^2(\Omega)$, and let $u\in H^1(\Omega)$ be a weak solution of $Lu=f$ in $\Omega$. Then $u$ is equal almost everywhere to an infinitely differentiable function on $\Omega$.
:::

:::{prf:proof}
Let $\omega\Subset\Omega$ be a non-empty open set, and let $\omega'\Subset\Omega$ be an open set that contains the closure of $\omega$. On $\omega'$ the functions $a_{ij}$, $b_i$, $c$, and $f$ and all their derivatives are bounded. So {prf:ref}`thm-interior-higher-regularity` for the set $\omega'$ in the place of $\Omega$ shows that $u\in H^k(\omega)$ for all $k$, and $u$ is equal almost everywhere on $\omega$ to an infinitely differentiable function
({prf:ref}`prop-sobolev-interior-continuity`). Two continuous functions that are equal almost everywhere on an open set are equal on it. So the functions for the different sets $\omega$ fit together to a function on $\Omega$.
:::

For a classical solution finitely many derivatives of the data are enough. If $a_{ij}\in W^{k+1,\infty}(\Omega)$, $b_i,c\in W^{k,\infty}(\Omega)$, and $f\in H^k(\Omega)$ for an integer $k>n/2$, then $u\in H^{k+2}(\omega)$ for all open sets $\omega\Subset\Omega$, and $u$ is equal almost everywhere to a twice continuously differentiable function on $\Omega$ ({prf:ref}`prop-sobolev-interior-continuity`).

The function in {prf:ref}`cor-smooth-weak-solutions` satisfies the equation at every point of $\Omega$ ({prf:ref}`prop-weak-classical-solutions`(2)). In particular, if $u\in H^1(\Omega)$ satisfies $\int_\Omega\nabla u\cdot\nabla\varphi\,dx=0$ for all test functions $\varphi$ on $\Omega$, then $u$ is equal almost everywhere to an infinitely differentiable function with $\Delta u=0$ on $\Omega$. So the weak solutions of the Laplace equation that Dirichlet's principle
gives ({prf:ref}`thm-dirichlet-principle`) are harmonic functions in the classical sense.

:::{prf:example} A coefficient with a jump
:label: ex-transmission-no-second-derivatives

In {prf:ref}`thm-interior-h2-regularity` it is not enough that the functions $a_{ij}$ are bounded. Let $n=1$ and $\Omega=(-1,1)$, let $a(x)=1$ for $x>0$ and $a(x)=2$ for $x\le0$, and let $u(x)=x$ for $x>0$ and $u(x)=x/2$ for $x\le0$. Then $u\in H^1(\Omega)$ and $au'=1$, so $u$ is a weak solution of $-(au')'=0$ in $\Omega$. But $u\notin H^2(\omega)$ for every open interval $\omega\subseteq\Omega$ that contains $0$.
Otherwise $u'$ would have a weak derivative on $\omega$. This would vanish almost everywhere, because $u'$ is constant on both sides of $0$, so $u'$ would be constant almost everywhere on $\omega$ by {prf:ref}`cor-zero-weak-gradient`. The same function of the first coordinate gives an example on every bounded open set in $\mathbb{R}^n$ that meets the hyperplane $x_1=0$.
:::

% history

Gilbarg and Trudinger name Friedrichs, Browder, Lax, and Nirenberg among the authors who proved
the differentiability of higher order for weak solutions {cite:p}`GilbargTrudinger2001`. In
lectures given in 1958 and published in 1959 Nirenberg gave a self-contained proof of a result
that he calls well known: the weak solutions of elliptic equations of any order with infinitely
differentiable coefficients and right-hand side are infinitely differentiable. His proof uses
difference quotients of periodic functions, and he says that it is based essentially on a proof of
Lax {cite:p}`Nirenberg1959`.

The theorems on this page and the order of the proof are those of the book of Gilbarg and
Trudinger. They treat operators with a further term $\operatorname{div}(bu)$, they state the
estimates with the norm of $u$ in $W^{1,2}$, and they leave it as an exercise to replace this norm
by that of $L^2$ {cite:p}`GilbargTrudinger2001`. Brezis proves the regularity for the equation
$-\Delta u+u=f$ with the same method and remarks that it holds for general elliptic operators of
second order {cite:p}`Brezis2011`.

% formalisation-note

Most results of this page are formalised in Tau Ceti by the Tau Ceti contributors, in the folder `TauCeti/Analysis/PDE`. Caccioppoli's inequality with the terms of lower order is in `Caccioppoli/LowerOrder.lean`, and the estimates of the gradient and of the second derivatives, with constants that depend on $\delta$ as on this page, are in `Regularity/Interior/Estimate.lean`. The regularity of higher order is in
`Regularity/HigherOrder.lean` and `Regularity/Interior/HigherOrderEstimate.lean`, the smoothness of the solutions in `Regularity/Smooth.lean`, and the example in `Regularity/JumpCoefficient.lean`.
