(sec-heat-equation)=
# The heat equation on Euclidean space

The heat equation $\partial_tu=\Delta u$ describes how a temperature $u(x,t)$ spreads in a homogeneous body. On $\mathbb{R}^n$ the solution with the initial values $u_0$ is the convolution of $u_0$ with the heat kernel, a Gaussian function whose width grows like $\sqrt t$. The formula shows the main properties of the equation. The solution is infinitely differentiable for $t>0$, however irregular $u_0$ is. It preserves order and the total heat, and it feels a change of $u_0$ at once everywhere. For large times it decays with a rate that depends only on the integrability of $u_0$, and it looks more and more like a multiple of the heat kernel. The equation cannot be solved backwards in time in a stable way. Without a bound on the growth at infinity the initial values do not determine the solution.

This page contains:

* classical solutions and the heat kernel ({prf:ref}`def-heat-equation-solution` and {prf:ref}`def-heat-kernel`, {prf:ref}`prop-heat-kernel`);
* the initial value problem for initial values of Gaussian growth ({prf:ref}`thm-heat-equation-continuous-data`) and for initial values in $L^p$ ({prf:ref}`thm-heat-equation-integrable-data`);
* order and total heat ({prf:ref}`prop-heat-equation-order-mass`), smoothing and decay ({prf:ref}`thm-heat-equation-smoothing`), the energy identities ({prf:ref}`prop-heat-equation-energy`), and the behaviour for large times ({prf:ref}`thm-heat-equation-long-time`);
* the inhomogeneous equation ({prf:ref}`thm-inhomogeneous-heat-equation`) and interior estimates for the derivatives of any solution ({prf:ref}`thm-heat-equation-interior-estimates`);
* solutions $u\ne0$ with the initial values zero ({prf:ref}`ex-tychonoff-heat-equation`), and the backward equation ({prf:ref}`ex-backward-heat-equation`).

**Conventions.** Throughout, $n\ge1$, and functions are real-valued unless something else is said. Points of $\mathbb{R}^n\times\mathbb{R}$ are written $(x,t)$, and $\nabla$, $\Delta$, and $\partial^\alpha$ for multi-indices $\alpha$ refer to the variable $x$. We write $\|\cdot\|_p$ for the norm of $L^p(\mathbb{R}^n)$, and $p'$ for the conjugate exponent of $p$. For a function $u$ on $\mathbb{R}^n\times(0,T)$ we write $u(t)$ for the function $x\mapsto u(x,t)$. The convolution is the one of {prf:ref}`prop-young-convolution`. The letters $C$, $C'$, and so on stand for constants that may change from line to line.

## The heat kernel

:::{prf:definition} Classical solution of the heat equation
:label: def-heat-equation-solution

Let $D\subseteq\mathbb{R}^n\times\mathbb{R}$ be open. The set $C^{2,1}(D)$ consists of the continuous functions $u$ on $D$ whose derivatives $\partial_iu$, $\partial_i\partial_ju$, and $\partial_tu$ exist and are continuous on $D$. A *classical solution* of the heat equation on $D$ is a function $u\in C^{2,1}(D)$ with $\partial_tu=\Delta u$.
:::

:::{prf:definition} Heat kernel
:label: def-heat-kernel

The *heat kernel* on $\mathbb{R}^n$ is the family of functions
$$
h_t(x)=(4\pi t)^{-n/2}\,e^{-|x|^2/(4t)}\qquad(x\in\mathbb{R}^n,\ t>0).
$$
:::

These are the functions of [](#sec-strongly-continuous-semigroups), where it is shown that $S(t)f=h_t*f$ defines the heat semigroup on $L^p(\mathbb{R}^n)$ for $1\le p<\infty$ ({prf:ref}`prop-heat-semigroup`).

:::{prf:proposition} Properties of the heat kernel
:label: prop-heat-kernel

1. The function $(x,t)\mapsto h_t(x)$ is infinitely differentiable, positive, and a classical solution of the heat equation on $\mathbb{R}^n\times(0,\infty)$.
1. We have $\int_{\mathbb{R}^n}h_t\,dx=1$ and $\widehat{h_t}(\xi)=(2\pi)^{-n/2}e^{-t|\xi|^2}$ for all $t>0$, and $h_s*h_t=h_{s+t}$ for $s,t>0$.
1. We have $h_t(x)=t^{-n/2}\,h_1(x/\sqrt t)$. For all multi-indices $\alpha$ and $1\le r\le\infty$
   $$
   \|\partial^\alpha h_t\|_r=t^{-\frac n2(1-\frac1r)-\frac{|\alpha|}2}\,\|\partial^\alpha h_1\|_r<\infty,\qquad\|h_t\|_r\le(4\pi t)^{-\frac n2(1-\frac1r)}.
   $$
1. Let $k\ge0$, let $\alpha$ be a multi-index, and let $\varepsilon>0$. There is a constant $C$ that depends only on $n$, $k$, $\alpha$, and $\varepsilon$ such that
   $$
   |\partial_t^k\partial^\alpha h_t(x)|\le C\,t^{-k-\frac{|\alpha|}2}\,h_{(1+\varepsilon)t}(x)\qquad\text{for all }x\in\mathbb{R}^n,\ t>0.
   $$

:::

:::{prf:proof}
(1) We have $\partial_th_t=\bigl(-\frac n{2t}+\frac{|x|^2}{4t^2}\bigr)h_t$, $\partial_ih_t=-\frac{x_i}{2t}h_t$, and $\partial_i^2h_t=\bigl(-\frac1{2t}+\frac{x_i^2}{4t^2}\bigr)h_t$. The sum of the last functions over $i$ is $\partial_th_t$.

(2) The Fourier transform is given by {prf:ref}`lem-fourier-gaussian`, and its value at $0$ gives the integral. The last formula is shown in the proof of {prf:ref}`prop-heat-semigroup` almost everywhere, and both sides are continuous.

(3) The first formula is clear, and it gives $\partial^\alpha h_t(x)=t^{-(n+|\alpha|)/2}(\partial^\alpha h_1)(x/\sqrt t)$. The second one follows by a change of variables. It is finite, because $\partial^\alpha h_1$ is the product of a polynomial and $h_1$. Since $\int h_t\,dx=1$ and $h_t\le(4\pi t)^{-n/2}$, we have $\|h_t\|_r^r\le(4\pi t)^{-\frac n2(r-1)}$ for $r<\infty$.

(4) By (1) we have $\partial_t^kh_t=\Delta^kh_t$. So it is enough to consider $k=0$, with $|\alpha|+2k$ in the place of $|\alpha|$. For a polynomial $P$ the function $|P(x)|\,e^{-|x|^2/4+|x|^2/(4(1+\varepsilon))}$ is bounded. So $|\partial^\alpha h_1|\le C\,h_{1+\varepsilon}$. The formula for $\partial^\alpha h_t$ in the proof of (3) gives $|\partial^\alpha h_t(x)|\le Ct^{-(n+|\alpha|)/2}\,h_{1+\varepsilon}(x/\sqrt t)=Ct^{-|\alpha|/2}\,h_{(1+\varepsilon)t}(x)$.
:::

## The initial value problem

:::{prf:theorem} Initial values of Gaussian growth
:label: thm-heat-equation-continuous-data

Let $u_0$ be a measurable function on $\mathbb{R}^n$ with $|u_0(y)|\le M\,e^{A|y|^2}$ for all $y$, where $M,A\ge0$. Let $T=\frac1{4A}$, and $T=\infty$ if $A=0$. For $x\in\mathbb{R}^n$ and $0<t<T$ let
$$
u(x,t)=\int_{\mathbb{R}^n}h_t(x-y)\,u_0(y)\,dy.
$$

1. The integral converges absolutely. The function $u$ is infinitely differentiable on $\mathbb{R}^n\times(0,T)$, all its derivatives can be computed under the integral sign, and $\partial_tu=\Delta u$.
1. If $u_0$ is continuous at $x_0$, then $u(x,t)\to u_0(x_0)$ as $(x,t)\to(x_0,0)$ with $t>0$. In particular, if $u_0$ is continuous, then $u$ and the values $u(x,0)=u_0(x)$ form a continuous function on $\mathbb{R}^n\times[0,T)$.
1. For all $x\in\mathbb{R}^n$ and $0<t<T$ we have
   $$
   |u(x,t)|\le M\,(1-4At)^{-n/2}\,\exp\Bigl(\frac{A|x|^2}{1-4At}\Bigr),
   $$
   with equality for $u_0(y)=M\,e^{A|y|^2}$.

:::

:::{prf:proof}
(3) Let $\beta=1-4At>0$. Then
$$
-\frac{|x-y|^2}{4t}+A|y|^2=-\frac\beta{4t}\,\Bigl|y-\frac x\beta\Bigr|^2+\frac{A|x|^2}\beta.
$$
So $\int h_t(x-y)\,e^{A|y|^2}\,dy=(4\pi t)^{-n/2}\,(4\pi t/\beta)^{n/2}\,e^{A|x|^2/\beta}=\beta^{-n/2}\,e^{A|x|^2/\beta}$. This proves (3) and the absolute convergence.

(1) Let $R>0$ and $0<a<b<T$. We choose $\varepsilon>0$ such that $c=\frac1{4(1+\varepsilon)b}>A$. By {prf:ref}`prop-heat-kernel`(4) for all $k$ and $\alpha$ there is a constant $C$ with $|\partial_t^k\partial^\alpha h_t(x-y)|\le C\,e^{-c|x-y|^2}$ for $a\le t\le b$. For $|x|\le R$ we have
$$
e^{-c|x-y|^2}\,|u_0(y)|\le M\,e^{2cR|y|-(c-A)|y|^2}.
$$
The right-hand side is an integrable function of $y$ that does not depend on $x$ and $t$. So all derivatives of $u$ exist, they are continuous, and they can be computed under the integral sign ({prf:ref}`thm-integrals-with-parameter`). Since $\partial_th_t=\Delta h_t$, we get $\partial_tu=\Delta u$.

(2) Let $\eta>0$. There is $\delta\in(0,1)$ with $|u_0(y)-u_0(x_0)|\le\eta$ for $|y-x_0|<2\delta$. Let $|x-x_0|<\delta$. As the integral of $h_t$ is $1$, we have
$$
u(x,t)-u_0(x_0)=\int_{\mathbb{R}^n}h_t(z)\,\bigl(u_0(x-z)-u_0(x_0)\bigr)\,dz.
$$
The part over $|z|<\delta$ is at most $\eta$ in absolute value. For all $z$ we have $|u_0(x-z)-u_0(x_0)|\le C\,e^{2A|z|^2}$, where $C$ does not depend on $x$ and $z$, because $|x-z|^2\le2|x|^2+2|z|^2$. So the part over $|z|\ge\delta$ is at most
$$
C\int_{|z|\ge\delta}h_t(z)\,e^{2A|z|^2}\,dz=C\int_{|y|\ge\delta/\sqrt t}h_1(y)\,e^{2At|y|^2}\,dy.
$$
For $16At\le1$ the integrand is at most $h_1(y)\,e^{|y|^2/8}$, which is integrable. So this part tends to $0$ as $t\to0$, uniformly for $|x-x_0|<\delta$ ({prf:ref}`thm-dominated-convergence`).
:::

For $A>0$ the solution with the initial values $e^{A|y|^2}$ tends to infinity at every point as $t\to\frac1{4A}$. So the time $T$ cannot be replaced by a larger one. If $u_0$ is bounded and continuous, then $|u|\le\sup|u_0|$, and among the bounded functions that are continuous on $\mathbb{R}^n\times[0,\infty)$ the solution is unique, by the results of [](#sec-parabolic-maximum-principle).

:::{prf:theorem} Initial values in $L^p$
:label: thm-heat-equation-integrable-data

Let $1\le p\le\infty$, let $u_0\in L^p(\mathbb{R}^n)$, and let $u(x,t)=(h_t*u_0)(x)$ for $x\in\mathbb{R}^n$ and $t>0$.

1. The function $u$ is infinitely differentiable on $\mathbb{R}^n\times(0,\infty)$, all its derivatives can be computed under the integral sign, and $\partial_tu=\Delta u$. We have $\|u(t)\|_p\le\|u_0\|_p$ for all $t>0$.
1. If $p<\infty$, then $\|u(t)-u_0\|_p\to0$ as $t\to0$. For $p=\infty$ this holds if and only if $u_0$ is equal almost everywhere to a bounded uniformly continuous function.
1. We have $u(x,t)\to u_0(x)$ as $t\to0$ for almost every $x$.

:::

:::{prf:proof}
(1) Let $R>0$ and $0<a<b<\infty$. For $|x|\le R$ and $a\le t\le b$ all derivatives satisfy $|\partial_t^k\partial^\alpha h_t(x-y)|\le C\,e^{-c|x-y|^2}\le C'\,e^{-c|y|^2/2}$ with $c>0$, by {prf:ref}`prop-heat-kernel`(4) and $|x-y|^2\ge\frac12|y|^2-|x|^2$. The product of the last function with $|u_0|$ is integrable by Hölder's inequality. So {prf:ref}`thm-integrals-with-parameter` applies as before. The inequality is $\|h_t*u_0\|_p\le\|h_t\|_1\|u_0\|_p$ ({prf:ref}`prop-young-convolution`).

(2) For $p<\infty$ this is the strong continuity in {prf:ref}`prop-heat-semigroup`. Let $p=\infty$. If $u_0$ is bounded and uniformly continuous, then
$$
|u(x,t)-u_0(x)|\le\int_{\mathbb{R}^n}h_1(z)\,|u_0(x-\sqrt t\,z)-u_0(x)|\,dz
$$
tends to $0$ uniformly in $x$. Conversely, $u(t)$ is bounded and uniformly continuous for $t>0$, because $|\nabla u(t)|\le\|\nabla h_t\|_1\|u_0\|_\infty$. So a limit of $u(t)$ in $L^\infty(\mathbb{R}^n)$ for $t\to0$ is the uniform limit of bounded uniformly continuous functions.

(3) Almost every $x\in\mathbb{R}^n$ has the property that $r^{-n}\int_{|z|<r}|u_0(x-z)-u_0(x)|\,dz\to0$ as $r\to0$ ({prf:ref}`cor-differentiation-along-balls`). Let $x$ be such a point, and write $g(z)=|u_0(x-z)-u_0(x)|$. Let $\eta>0$, and choose $\delta>0$ with $\int_{|z|<r}g\,dz\le\eta r^n$ for $r\le\delta$. Let $q_t(r)$ be the value of $h_t$ on the sphere of radius $r$. It is a decreasing function of $r$ with limit $0$, and $h_t(z)=\int_{|z|}^\infty(-q_t'(r))\,dr$. By Tonelli's theorem
$$
\begin{aligned}
\int_{|z|<\delta}h_t\,g\,dz&=\int_0^\infty(-q_t'(r))\int_{|z|<\min(r,\delta)}g\,dz\,dr\\
&\le\eta\int_0^\infty(-q_t'(r))\,r^n\,dr=\frac\eta{|B(0,1)|},
\end{aligned}
$$
since the last integral is $n\int_0^\infty q_t(r)\,r^{n-1}\,dr$, and $\int h_t\,dz=1$. By Hölder's inequality the integral over $|z|\ge\delta$ is at most $\|1_{\{|z|\ge\delta\}}h_t\|_{p'}\|u_0\|_p+|u_0(x)|\int_{|z|\ge\delta}h_t\,dz$. It tends to $0$ as $t\to0$, because for $|z|\ge\delta$ we have $h_t(z)\le e^{-\delta^2/(8t)}\,2^{n/2}\,h_{2t}(z)$, and $\|h_{2t}\|_{p'}\le(8\pi t)^{-n/2}+1$. So $\limsup_{t\to0}|u(x,t)-u_0(x)|\le\eta/|B(0,1)|$ for every $\eta>0$.
:::

For $p<\infty$ the function $t\mapsto u(t)$ is also the mild solution of the abstract Cauchy problem for the generator of the heat semigroup ({prf:ref}`thm-cauchy-problem-semigroup` and {prf:ref}`prop-heat-semigroup-generator`).

## Order, smoothing, and decay

:::{prf:proposition} Order and total heat
:label: prop-heat-equation-order-mass

Let $1\le p\le\infty$, let $u_0\in L^p(\mathbb{R}^n)$, and let $u(t)=h_t*u_0$ for $t>0$.

1. If $u_0\ge0$ almost everywhere and $u_0\ne0$, then $u(x,t)>0$ for all $x\in\mathbb{R}^n$ and $t>0$.
1. If $a\le u_0\le b$ almost everywhere with constants $a$ and $b$, then $a\le u\le b$.
1. Let $p=1$. Then $\int_{\mathbb{R}^n}u(x,t)\,dx=\int_{\mathbb{R}^n}u_0\,dx$ for all $t>0$, and
   $$
   \|u(t)\|_1=\|u_0\|_1-2\int_{\mathbb{R}^n}\min\bigl(h_t*u_0^+,\,h_t*u_0^-\bigr)\,dx.
   $$
   So $\|u(t)\|_1=\|u_0\|_1$ holds for one $t>0$ if and only if $u_0\ge0$ almost everywhere or $u_0\le0$ almost everywhere, and then it holds for all $t$.

:::

:::{prf:proof}
(1), (2) These follow from $h_t>0$ and $\int h_t\,dx=1$.

(3) The first formula is Fubini's theorem. For $v=h_t*u_0^+$ and $w=h_t*u_0^-$ we have $|v-w|=v+w-2\min(v,w)$, and $\int(v+w)\,dx=\|u_0\|_1$ by the first formula. If neither $u_0^+$ nor $u_0^-$ is $0$ almost everywhere, $\min(v,w)$ is positive everywhere by (1).
:::

By (1) a solution whose initial values vanish outside a small ball is positive everywhere for every $t>0$. In this sense heat has an infinite speed in this model.

:::{prf:theorem} Smoothing and decay
:label: thm-heat-equation-smoothing

Let $1\le p\le q\le\infty$, let $u_0\in L^p(\mathbb{R}^n)$, and let $u(t)=h_t*u_0$ for $t>0$. Then
$$
\|u(t)\|_q\le(4\pi t)^{-\frac n2\left(\frac1p-\frac1q\right)}\,\|u_0\|_p.
$$
For all $k\ge0$ and all multi-indices $\alpha$ there is a constant $C$ that depends only on $n$, $k$, and $\alpha$ such that
$$
\|\partial_t^k\partial^\alpha u(t)\|_q\le C\,t^{-\frac n2\left(\frac1p-\frac1q\right)-k-\frac{|\alpha|}2}\,\|u_0\|_p\qquad\text{for all }t>0.
$$
No other power of $t$ is possible in these inequalities.
:::

:::{prf:proof}
Let $r\in[1,\infty]$ with $1-\frac1r=\frac1p-\frac1q$. By {prf:ref}`prop-young-convolution` we have $\|u(t)\|_q\le\|h_t\|_r\|u_0\|_p$, and the first inequality follows from {prf:ref}`prop-heat-kernel`(3). The derivatives of $u$ are the convolutions of $u_0$ with the derivatives of $h_t$. By {prf:ref}`prop-heat-kernel`(4) with $\varepsilon=1$ we get $\|\partial_t^k\partial^\alpha h_t\|_r\le C\,t^{-k-|\alpha|/2}\,\|h_{2t}\|_r$, and this gives the second inequality with a constant that does not depend on $p$ and $q$.

Let $u_0=h_1$. Then $u(t)=h_{t+1}$, and for $\lambda>0$ the initial values $u_0^\lambda(x)=u_0(\lambda x)$ have the solution $u^\lambda(x,t)=u(\lambda x,\lambda^2t)$. So the quotient of $\|\partial_t^k\partial^\alpha u^\lambda(\lambda^{-2})\|_q$ and $\|u_0^\lambda\|_p$ is $\lambda^{2k+|\alpha|-n/q+n/p}$ times the quotient for $\lambda=1$ at the time $1$, which is not $0$. With $t=\lambda^{-2}$ this is a multiple of the power of $t$ in the theorem. Hence a bound with another power of $t$ fails for $t\to0$ or for $t\to\infty$.
:::

:::{prf:proposition} Energy identities
:label: prop-heat-equation-energy

Let $u_0\in L^2(\mathbb{R}^n)$ and $u(t)=h_t*u_0$ for $t>0$, and let $u(0)=u_0$.

1. For all $t>0$ we have
   $$
   \|u(t)\|_2^2+2\int_0^t\|\nabla u(s)\|_2^2\,ds=\|u_0\|_2^2\qquad\text{and}\qquad\|\nabla u(t)\|_2\le\frac{\|u_0\|_2}{\sqrt{2et}}.
   $$
1. If $u_0\in H^1(\mathbb{R}^n)$, then for all $t>0$ we have
   $$
   \|\nabla u(t)\|_2^2+2\int_0^t\|\partial_su(s)\|_2^2\,ds=\|\nabla u_0\|_2^2.
   $$
1. $\|u(t)\|_2\to0$ as $t\to\infty$.

:::

:::{prf:proof}
By {prf:ref}`prop-heat-kernel`(2) and {prf:ref}`prop-fourier-rules`(3) we have $\widehat{u(t)}(\xi)=e^{-t|\xi|^2}\,\widehat{u_0}(\xi)$ if $u_0$ is also integrable, and then for all $u_0\in L^2(\mathbb{R}^n)$, because both sides depend continuously on $u_0$ in $L^2$. The derivatives of $u(t)$ belong to $L^2(\mathbb{R}^n)$ by {prf:ref}`thm-heat-equation-smoothing`, and they are weak derivatives too. So $\partial_ju(t)$ has the Fourier transform $i\xi_j\,\widehat{u(t)}$, and $\partial_tu(t)=\Delta u(t)$ has the Fourier transform $-|\xi|^2\,\widehat{u(t)}$ ({prf:ref}`thm-fourier-tempered`(2) and (3)). So Plancherel's theorem ({prf:ref}`thm-fourier-plancherel`) and Tonelli's theorem give
$$
\begin{aligned}
2\int_0^t\|\nabla u(s)\|_2^2\,ds&=\int_{\mathbb{R}^n}|\widehat{u_0}|^2\int_0^t2|\xi|^2e^{-2s|\xi|^2}\,ds\,d\xi\\
&=\int_{\mathbb{R}^n}\bigl(1-e^{-2t|\xi|^2}\bigr)|\widehat{u_0}|^2\,d\xi=\|u_0\|_2^2-\|u(t)\|_2^2.
\end{aligned}
$$
The inequality in (1) follows from $\|\nabla u(t)\|_2^2=\int|\xi|^2e^{-2t|\xi|^2}|\widehat{u_0}|^2\,d\xi$ and $re^{-2tr}\le\frac1{2et}$ for $r\ge0$. In (2) the same computation is done with $|\xi|^2|\widehat{u_0}|^2$ in the place of $|\widehat{u_0}|^2$. For $u_0\in H^1(\mathbb{R}^n)$ this function is integrable, and its integral is $\|\nabla u_0\|_2^2$, by {prf:ref}`thm-fourier-tempered`(2) and (3) and Plancherel's theorem. (3) follows from $\|u(t)\|_2^2=\int e^{-2t|\xi|^2}|\widehat{u_0}|^2\,d\xi$ by dominated convergence.
:::

:::{prf:theorem} Behaviour for large times
:label: thm-heat-equation-long-time

Let $u_0\in L^1(\mathbb{R}^n)$, let $m=\int_{\mathbb{R}^n}u_0\,dx$, and let $u(t)=h_t*u_0$ for $t>0$.

1. For $1\le q\le\infty$ we have $t^{\frac n2(1-\frac1q)}\,\|u(t)-m\,h_t\|_q\to0$ as $t\to\infty$. In particular $\|u(t)\|_1\to|m|$.
1. If $\int_{\mathbb{R}^n}|y|\,|u_0(y)|\,dy<\infty$, there is a constant $C$ that depends only on $n$ such that for $1\le q\le\infty$ and all $t>0$
   $$
   \|u(t)-m\,h_t\|_q\le C\,t^{-\frac12-\frac n2(1-\frac1q)}\int_{\mathbb{R}^n}|y|\,|u_0(y)|\,dy.
   $$
1. Let $1<p<\infty$ and $v_0\in L^p(\mathbb{R}^n)$. Then $\|h_t*v_0\|_p\to0$ as $t\to\infty$.

:::

:::{prf:proof}
For $z\in\mathbb{R}^n$ and $q\in\{1,\infty\}$ let $\omega_q(z)=\|h_1(\cdot-z)-h_1\|_q$. This function is bounded. Since $h_1(x-z)-h_1(x)=-\int_0^1z\cdot\nabla h_1(x-\theta z)\,d\theta$, we have $\omega_q(z)\le|z|\,\|\nabla h_1\|_q$. By the scaling in {prf:ref}`prop-heat-kernel`(3) we have $\|h_t(\cdot-y)-h_t\|_q=t^{-\frac n2(1-\frac1q)}\,\omega_q(y/\sqrt t)$. Now
$$
u(x,t)-m\,h_t(x)=\int_{\mathbb{R}^n}\bigl(h_t(x-y)-h_t(x)\bigr)\,u_0(y)\,dy,
$$
so for $q=\infty$, and for $q=1$ by Fubini's theorem,
$$
t^{\frac n2(1-\frac1q)}\,\|u(t)-m\,h_t\|_q\le\int_{\mathbb{R}^n}\omega_q(y/\sqrt t)\,|u_0(y)|\,dy.
$$
For these two values of $q$ the claims (1) and (2) follow, by dominated convergence and by the bound for $\omega_q$. For the other values of $q$ they follow from $\|g\|_q\le\|g\|_1^{1/q}\,\|g\|_\infty^{1-1/q}$. The last claim of (1) is the case $q=1$, because $\|m\,h_t\|_1=|m|$.

(3) Let $\varepsilon>0$, and let $v$ be a test function with $\|v_0-v\|_p<\varepsilon$ ({prf:ref}`lem-mollification`(4)). By {prf:ref}`thm-heat-equation-smoothing` we have
$$
\|h_t*v_0\|_p\le\|v_0-v\|_p+\|h_t*v\|_p\le\varepsilon+(4\pi t)^{-\frac n2(1-\frac1p)}\,\|v\|_1,
$$
and the last term tends to $0$.
:::

In (3) the exponents $1$ and $\infty$ have to be excluded: for $p=1$ the norm tends to $|m|$, and constant functions do not change.

## The inhomogeneous equation

:::{prf:theorem} Inhomogeneous heat equation
:label: thm-inhomogeneous-heat-equation

Let $0<T\le\infty$, and let $f$ be a bounded continuous function on $\mathbb{R}^n\times(0,T)$. Suppose that there are $\gamma\in(0,1]$ and $H\ge0$ with
$$
|f(x,t)-f(y,t)|\le H\,|x-y|^\gamma\qquad\text{for all }x,y\in\mathbb{R}^n\text{ and }0<t<T.
$$
Let
$$
w(x,t)=\int_0^t\int_{\mathbb{R}^n}h_{t-s}(x-y)\,f(y,s)\,dy\,ds.
$$

1. We have $w\in C^{2,1}(\mathbb{R}^n\times(0,T))$ and $\partial_tw=\Delta w+f$.
1. We have $|w(x,t)|\le t\,\sup|f|$ and $|\nabla w(x,t)|\le2\sqrt{t/\pi}\,\sup|f|$.
1. Let $u_0$ be a bounded continuous function on $\mathbb{R}^n$, and let $u(t)=h_t*u_0+w(t)$ for $0<t<T$ and $u(0)=u_0$. Then $u$ is continuous on $\mathbb{R}^n\times[0,T)$, it belongs to $C^{2,1}(\mathbb{R}^n\times(0,T))$, and
   $$
   \partial_tu=\Delta u+f\ \text{ on }\mathbb{R}^n\times(0,T),\qquad u(\cdot,0)=u_0.
   $$

:::

:::{prf:proof}
For $0<s<t<T$ let
$$
g(x,t,s)=\int_{\mathbb{R}^n}h_{t-s}(x-y)\,f(y,s)\,dy.
$$
By {prf:ref}`thm-heat-equation-continuous-data` this is a smooth function of $(x,t)$, and with $y=x-\sqrt{t-s}\,z$ its derivatives are
$$
\partial^\alpha g(x,t,s)=(t-s)^{-|\alpha|/2}\int_{\mathbb{R}^n}(\partial^\alpha h_1)(z)\,f\bigl(x-\sqrt{t-s}\,z,\,s\bigr)\,dz,\qquad\partial_tg=\Delta g.
$$
These are continuous functions of $(x,t,s)$, by dominated convergence, and $|\partial^\alpha g|\le(t-s)^{-|\alpha|/2}\,\|\partial^\alpha h_1\|_1\sup|f|$. The integral of $\partial_i\partial_jh_1$ over $\mathbb{R}^n$ is $0$. So we may subtract $f(x,s)$ from the values of $f$ in the formula for $\partial_i\partial_jg$, and get
$$
|\partial_i\partial_jg(x,t,s)|\le H\,(t-s)^{\frac\gamma2-1}\int_{\mathbb{R}^n}|\partial_i\partial_jh_1(z)|\,|z|^\gamma\,dz.
$$

(1) For $\delta>0$ and $\delta<t<T$ let $w_\delta(x,t)=\int_0^{t-\delta}g(x,t,s)\,ds$. The derivatives $\partial_iw_\delta$ and $\partial_i\partial_jw_\delta$ are the integrals of $\partial_ig$ and $\partial_i\partial_jg$, they are continuous, and
$$
\partial_tw_\delta(x,t)=g(x,t,t-\delta)+\int_0^{t-\delta}\partial_tg(x,t,s)\,ds=g(x,t,t-\delta)+\Delta w_\delta(x,t).
$$
By the bounds for the derivatives of $g$, which are integrable in $s$ up to $s=t$, the functions $w_\delta$, $\partial_iw_\delta$, and $\partial_i\partial_jw_\delta$ converge uniformly on $\mathbb{R}^n\times(t_0,T)$ for every $t_0>0$ as $\delta\to0$, and $w_\delta\to w$. Moreover $g(x,t,t-\delta)=\int h_1(z)\,f(x-\sqrt\delta\,z,t-\delta)\,dz$ converges to $f(x,t)$, uniformly on compact subsets of $\mathbb{R}^n\times(0,T)$, because $f$ is continuous and bounded. So $\partial_tw_\delta$ converges too, uniformly on these sets. Hence $w\in C^{2,1}$, the derivatives of $w$ are the limits, and $\partial_tw=f+\Delta w$.

(2) The first bound holds because $|g|\le\sup|f|$. For the second one let $e$ be a unit vector. We have $|e\cdot\nabla w|\le\sup|f|\int_0^t(t-s)^{-1/2}\,ds\;\|e\cdot\nabla h_1\|_1$. The integral over $s$ is $2\sqrt t$, and
$$
\|e\cdot\nabla h_1\|_1=\int_{-\infty}^\infty\frac{|r|}2\,(4\pi)^{-1/2}\,e^{-r^2/4}\,dr=\frac1{\sqrt\pi}.
$$

(3) By {prf:ref}`thm-heat-equation-continuous-data` the function $h_t*u_0$ is a classical solution of the heat equation with the continuous initial values $u_0$. By (2) we have $w(t)\to0$ uniformly as $t\to0$. So the claim follows from (1).
:::

For $f$ with values in $L^p(\mathbb{R}^n)$ the same formula gives the mild solution of the abstract Cauchy problem ({prf:ref}`thm-inhomogeneous-cauchy-problem`), and no Hölder condition is needed.

## Interior estimates

:::{prf:theorem} Interior estimates and analyticity
:label: thm-heat-equation-interior-estimates

There is a constant $C\ge1$ that depends only on $n$ such that the following holds. Let $R>0$ and $(x_0,t_0)\in\mathbb{R}^n\times\mathbb{R}$, and let $Q=B(x_0,R)\times(t_0-R^2,t_0)$. Let $u$ be a continuous function on $Q$ that is a classical solution of the heat equation on the set of the points $(x,t)$ of $Q$ with $t\ne t_1$, where $t_1$ is a number. For instance, $u$ can be a classical solution on $Q$. Then $u$ is infinitely differentiable, it is a classical solution on $Q$, and
$$
|\partial_t^k\partial^\alpha u(x,t)|\le C^{1+|\alpha|+2k}\,(|\alpha|+2k)!\,\frac M{R^{|\alpha|+2k}},\qquad M=\frac1{R^{n+2}}\int_Q|u(y,s)|\,dy\,ds,
$$
for all $k\ge0$, all multi-indices $\alpha$, $|x-x_0|<\frac R8$, and $t_0-\frac{R^2}{16}<t<t_0$. If $|u|\le K$ on $Q$, then $M\le|B(0,1)|\,K$.

In particular every classical solution $u$ on an open subset of $\mathbb{R}^n\times\mathbb{R}$ is infinitely differentiable, and it is a real analytic function of $x$ for fixed $t$.
:::

:::{prf:proof}
The change of variables $u(x_0+Rx,t_0+R^2t)$ reduces the claim to the case $(x_0,t_0)=(0,0)$ and $R=1$. So let $Q=B(0,1)\times(-1,0)$. We choose a smooth function $\chi$ on $\mathbb{R}^n\times\mathbb{R}$, of the form $\chi(y,s)=a(y)\,b(s)$ with values in $[0,1]$, such that $a$ has compact support in $B(0,1)$, $a=1$ on $B(0,\frac12)$, $b(s)=0$ for $s\le-\frac34$, and $b(s)=1$ for $s\ge-\frac14$.

*A formula for $u$.* Let $v=\chi u$, extended by $0$ to a continuous function on $\mathbb{R}^n\times(-1,0)$. Let $-1<t<0$ and $x\in\mathbb{R}^n$. For $-1<s<t$ let $k_s(y)=h_{t-s}(x-y)$ and
$$
J(s)=\int_{\mathbb{R}^n}k_s(y)\,v(y,s)\,dy.
$$
The function $J$ is continuous, and $J(s)=0$ for $s\le-\frac34$. For $s\ne t_1$ we differentiate under the integral sign, use $\partial_sk_s=-\Delta k_s$ and $\partial_su=\Delta u$, and integrate by parts in $y$. So
$$
\begin{aligned}
J'(s)&=\int_{\mathbb{R}^n}\bigl(-\chi\,\Delta k_s+k_s\,\partial_s\chi+\Delta(k_s\chi)\bigr)u\,dy\\
&=\int_{\mathbb{R}^n}\bigl(k_s\,(\partial_s\chi+\Delta\chi)+2\nabla k_s\cdot\nabla\chi\bigr)u\,dy.
\end{aligned}
$$
The last integral is a bounded function of $s\in(-1,t-\delta)$ for every $\delta>0$. Hence $J(t-\delta)=\int_{-1}^{t-\delta}J'(s)\,ds$. For $s\to t$ we have $J(s)=\int h_1(z)\,v(x-\sqrt{t-s}\,z,s)\,dz\to v(x,t)$, because $v$ is continuous, and bounded near the time $t$. Now let $|x|<\frac14$ and $-\frac1{16}<t<0$. Then $\chi(x,t)=1$. If a derivative of $\chi$ does not vanish at $(y,s)$, then $|y|\ge\frac12$ or $s\le-\frac14$. So $|x-y|\ge\frac14$ or $t-s\ge\frac3{16}$ wherever the integrand is not $0$, and the integrand is bounded up to $s=t$. We get
$$
\begin{aligned}
u(x,t)=\int_{-1}^t\int_{B(0,1)}\Bigl(&h_{t-s}(x-y)\,(\partial_s\chi+\Delta\chi)(y,s)\\
&-2(\nabla h_{t-s})(x-y)\cdot\nabla\chi(y,s)\Bigr)\,u(y,s)\,dy\,ds.
\end{aligned}
$$

*Smoothness.* The function that is $h_\tau(z)$ for $\tau>0$ and $0$ for $\tau\le0$ is infinitely differentiable on $\mathbb{R}^n\times\mathbb{R}$ without the point $(0,0)$, because by {prf:ref}`prop-heat-kernel`(4) all derivatives of $h_\tau(z)$ tend to $0$ for $\tau\to0$, uniformly for $|z|\ge\varrho>0$. So for $t<t'<0$ we can integrate over $-1<s<t'$ in the formula for $u$, and the integrand has bounded derivatives of all orders with respect to $(x,t)$. Hence $u$ is infinitely differentiable for $|x|<\frac14$ and $-\frac1{16}<t<0$. Every point of $Q$ belongs to such a set for a smaller cylinder in the place of $Q$, so $u$ is infinitely differentiable on $Q$. By continuity $\partial_tu=\Delta u$ holds for $t=t_1$ too.

*Estimates.* We may assume that $M<\infty$. For $z\in\mathbb{C}^n$ let $h_\tau(z)=(4\pi\tau)^{-n/2}\exp\bigl(-\frac1{4\tau}(z_1^2+\dots+z_n^2)\bigr)$. We replace $x$ in the formula by $x+i\eta$ with $\eta\in\mathbb{R}^n$ and $|\eta|<\frac18$. Let $\tau=t-s\in(0,1)$. The real part of $\sum_j(x_j-y_j+i\eta_j)^2$ is $|x-y|^2-|\eta|^2$. Where the integrand is not $0$, there are two cases. If $|x-y|\ge\frac14$, then
$$
|h_\tau(x-y+i\eta)|\le(4\pi\tau)^{-n/2}\,e^{-3/(256\tau)},
$$
since $|x-y|^2-|\eta|^2\ge\frac1{16}-\frac1{64}=\frac3{64}$. If $\tau\ge\frac3{16}$, then $|h_\tau(x-y+i\eta)|\le(4\pi\tau)^{-n/2}\,e^{|\eta|^2/(4\tau)}$ is bounded. The gradient of $h_\tau$ at $z$ is $-\frac z{2\tau}\,h_\tau(z)$. So the integrand is at most $C_1|u(y,s)|$ in absolute value, where $C_1$ depends only on $n$ and $\chi$, and the integral is at most $C_1M$. By {prf:ref}`thm-integrals-with-parameter` the integral is a continuous function of $z=x+i\eta$ that is holomorphic in every variable $z_j$. So it is a holomorphic extension of $u(\cdot,t)$ to the set of these $z$ ({prf:ref}`thm-osgood-lemma`), and its absolute value there is at most $C_1M$. For $|x|<\frac18$ this set contains the polydisc with the centre $x$ and all radii $r=\frac1{8\sqrt n}$. So $|\partial^\beta u(x,t)|\le\beta!\,C_1M\,r^{-|\beta|}$ for all multi-indices $\beta$ ({prf:ref}`thm-cauchy-inequalities-polydisc`). Finally $\partial_t^k\partial^\alpha u=\Delta^k\partial^\alpha u$ is a sum of $n^k$ derivatives $\partial^\beta u$ with $|\beta|=|\alpha|+2k$. This gives the estimate with a suitable constant $C$. The Taylor series of $u(\cdot,t)$ at $x$ is the one of its holomorphic extension, so $u(\cdot,t)$ is real analytic.

The last claims follow, because every point of an open set $D$ has the form $(x_0,t)$ with $t_0-\frac{R^2}{16}<t<t_0$ for a cylinder $B(x_0,R)\times(t_0-R^2,t_0)$ whose closure is contained in $D$.
:::

The estimates allow $(2k)!$ for $k$ derivatives in $t$, and the next example shows that solutions need not be analytic in $t$.

## Two examples

:::{prf:example} Solutions with initial values zero
:label: ex-tychonoff-heat-equation

Let $\beta>1$, and let $a(t)=\exp(-t^{-\beta})$ for $t>0$. For $x\in\mathbb{R}$ and $t>0$ let
$$
u(x,t)=\sum_{k=0}^\infty a^{(k)}(t)\,\frac{x^{2k}}{(2k)!}.
$$
We also set $u(x,t)=0$ for $t\le0$. Then $u$ is infinitely differentiable on $\mathbb{R}\times\mathbb{R}$ and $\partial_tu=\partial_x^2u$, but $u\ne0$.

1. The function $a$ extends to a holomorphic function of $z$ in the half-plane $\operatorname{Re}z>0$. As $z^{-\beta}\to1$ for $z\to1$, there is $\theta\in(0,1)$, which depends only on $\beta$, with $\operatorname{Re}z^{-\beta}\ge\frac12t^{-\beta}$ for $|z-t|\le\theta t$ and all $t>0$. Cauchy's estimates ({prf:ref}`thm-cauchy-estimates`) give
   $$
   |a^{(k)}(t)|\le\frac{k!}{(\theta t)^k}\,\exp\bigl(-\tfrac12t^{-\beta}\bigr)\qquad\text{for }k\ge0,\ t>0.
   $$
1. As $(2k)!\ge(k!)^2$, the series converges, and
   $$
   |u(x,t)|\le\exp\Bigl(\frac{x^2}{\theta t}-\frac1{2t^\beta}\Bigr)\qquad\text{for }x\in\mathbb{R},\ t>0.
   $$
   In the same way the series of the derivatives of the terms with respect to $t$, and of their derivatives with respect to $x$ of the first and second order, converge uniformly on compact subsets of $\mathbb{R}\times(0,\infty)$. So we can differentiate term by term, and both $\partial_tu$ and $\partial_x^2u$ are equal to $\sum_ka^{(k+1)}(t)\,x^{2k}/(2k)!$. Hence $u$ is a classical solution on $\mathbb{R}\times(0,\infty)$.
1. Since $\beta>1$, the bound in (2) tends to $0$ as $t\to0$, uniformly for $|x|\le r$. So $u$ is continuous on $\mathbb{R}\times\mathbb{R}$, and it is a classical solution on the set where $t\ne0$. By {prf:ref}`thm-heat-equation-interior-estimates` it is an infinitely differentiable solution on $\mathbb{R}\times\mathbb{R}$. We have $u(0,t)=a(t)\ne0$ for $t>0$. The function $t\mapsto u(0,t)$ is not analytic at $t=0$.
1. The maximum over $t>0$ of the exponent in (2) is a multiple of $|x|^{2\beta/(\beta-1)}$. So there is a constant $C$ with $|u(x,t)|\le\exp\bigl(C|x|^{2+\frac2{\beta-1}}\bigr)$ for all $(x,t)$. By the choice of $\beta$ the exponent of $|x|$ can be made as close to $2$ as we like.

:::

As a function of $x_1$ and $t$ this is a solution on $\mathbb{R}^n\times\mathbb{R}$. By {prf:ref}`thm-heat-equation-growth-uniqueness` there is no such solution with $|u(x,t)|\le M\,e^{A|x|^2}$.

:::{prf:example} The backward heat equation
:label: ex-backward-heat-equation

Let $T>0$. In the backward problem the values $u(\cdot,T)=g$ are given, and a solution of the heat equation for $0<t<T$ is sought.

1. For $m\ge1$ let $v_m(x,t)=e^{-m}\,e^{m^2(T-t)}\sin(mx)$ on $\mathbb{R}\times[0,T]$. These are solutions of the heat equation. For $m\to\infty$ the final values $v_m(x,T)=e^{-m}\sin(mx)$ and all their derivatives tend to $0$ uniformly, but the maximum $e^{m^2T-m}$ of $|v_m(\cdot,0)|$ tends to infinity. So the solution does not depend continuously on the final values.
1. Let $u$ be a bounded classical solution on $\mathbb{R}^n\times(0,T)$ that extends continuously to the final values $g$ at $t=T$. By {prf:ref}`thm-heat-equation-interior-estimates` with $R^2=T$ there are constants $C$ and $M$ with $|\partial^\alpha u(x,t)|\le C^{1+|\alpha|}\,|\alpha|!\,M\,T^{-|\alpha|/2}$ for all $x$, all $\alpha$, and all $t<T$ close to $T$. So the functions $u(\cdot,t)$ converge to $g$ with all derivatives, uniformly on compact sets, $g$ satisfies the same bounds, and $g$ is real analytic. For other final values, for instance for a test function $g\ne0$, there is no such solution.
1. Let $g\in L^2(\mathbb{R}^n)$. Since $u(T)=h_T*u_0$ has the Fourier transform $e^{-T|\xi|^2}\,\widehat{u_0}$, there is $u_0\in L^2(\mathbb{R}^n)$ with $h_T*u_0=g$ if and only if $e^{T|\xi|^2}\,\widehat g\in L^2(\mathbb{R}^n)$, and then $u_0$ is unique. These functions $g$ are dense in $L^2(\mathbb{R}^n)$, because they include all $g$ for which $\widehat g$ vanishes outside a bounded set.

:::

% history

The heat equation was formulated by Fourier in a memoir of 1807. Narasimhan describes how the
solution on the line by an integral came about {cite:p}`Narasimhan2010`. Laplace met the same
equation in 1809, in a question of probability, and gave its solution as an integral of the
initial values against $e^{-z^2}$. Fourier used integrals of this kind in his prize essay of 1811
for the conduction of heat along an infinite line, and in his book of 1822 he credited Laplace
with the formula.

In 1935 Tychonoff proved that a solution on $\mathbb{R}^n$ that grows at most like $e^{A|x|^2}$ is
determined by its initial values, as Lin reports {cite:p}`Lin2011`. Yang, Zeng, and Zhang
attribute the example of a solution with the initial values zero to him as well. It shows that the
bound for the growth is almost the best possible. They construct solutions that are nowhere
analytic in $t$ {cite:p}`YangZengZhang2024`. They also mention an example of Kowalevsky of 1875,
of a solution with analytic initial values that is not analytic in $t$ at $t=0$.

The theorems on classical solutions follow the book of Han, which treats the initial value
problem, the interior estimates, and the example of Tychonoff {cite:p}`Han2011`. The proof of the
interior estimates given here differs from the one there. It extends the solution to complex
values of $x$, where Cauchy's inequalities apply. The estimates in the norms of $L^p$ and the
comparison with the heat kernel for large times are standard tools in the study of nonlinear heat
equations. They are collected in an appendix of the book of Quittner and Souplet
{cite:p}`QuittnerSouplet2019`. The energy identities are in the book of Brezis, for open sets with
a bounded smooth boundary {cite:p}`Brezis2011`.

% formalisation-note

The heat kernel and its properties are formalised in Tau Ceti (by the Tau Ceti contributors), in `TauCeti/Analysis/PDE/HeatKernel/Basic.lean` and in other files of this folder. They contain the initial value problem for bounded functions and for functions in $L^p$ with $p<\infty$, the estimates of the derivatives, and, in the folder `DuhamelPotential`, the inhomogeneous equation. The inhomogeneous equation with given initial values is also in the folder `TauCeti/Analysis/PDE/Parabolic/Holder`. That the backward equation on an interval admits no bound for the solution by its data is in `TauCeti/Analysis/PDE/Parabolic/SeparatedSolution.lean`. The behaviour for large times, the interior estimates, and the solutions with the initial values zero were not found in Tau Ceti or Mathlib at the commits linked here.
