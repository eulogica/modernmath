(sec-structure-tempered-distributions)=
# Structure of tempered distributions

Tempered distributions are the distributions on $\mathbb{R}^n$ that satisfy a growth condition at infinity, and the Fourier transform is defined for them. Every tempered distribution is a finite sum of derivatives of continuous functions that grow at most like a polynomial. The Fourier transform of a distribution with compact support is a smooth function, and a tempered distribution whose Fourier transform has its support in the origin is a polynomial.

For example, the function $e^x$ on $\mathbb{R}$ grows too fast to define a tempered distribution. The function $e^x\cos(e^x)$ does, because it is the derivative of the bounded function $\sin(e^x)$.

This page contains the following statements.

* {prf:ref}`prop-tempered-as-distributions`: tempered distributions as distributions on $\mathbb{R}^n$.
* {prf:ref}`ex-tempered-growth`: growth of functions and tempered distributions.
* {prf:ref}`thm-fourier-compact-support`: Fourier transforms of distributions with compact support.
* {prf:ref}`def-convolution-tempered`: the convolution of a tempered distribution with a rapidly decreasing function.
* {prf:ref}`thm-convolution-tempered`: the derivatives, the growth, and the Fourier transform of this convolution.
* {prf:ref}`cor-approximation-tempered`: approximation of tempered distributions by test functions.
* {prf:ref}`thm-tempered-spectrum-point`: tempered distributions whose Fourier transform has its support in a point.
* {prf:ref}`ex-tempered-harmonic`: harmonic tempered distributions.
* {prf:ref}`thm-structure-tempered`: tempered distributions as derivatives of continuous functions.

**Conventions.** All functions and distributions are complex-valued, and $n\ge1$. The Schwartz space $\mathcal{S}$ of $\mathbb{R}^n$ with the norms $p_N$, its dual $\mathcal{S}'$ with the topology of pointwise convergence, the operations on $\mathcal{S}'$, functions of temperate growth, and the Fourier transform $\widehat f(\xi)=(2\pi)^{-n/2}\int f(x)\,e^{-ix\cdot\xi}\,dx$ are as on [](#sec-fourier-tempered-distributions). The spaces $\mathcal{D}_K$ and $\mathcal{D}(\mathbb{R}^n)$ and the norms $\|\cdot\|_{C^N}$ are those of [](#sec-test-functions), and the space $\mathcal{D}'(\mathbb{R}^n)$ is that of [](#sec-distributions). We write $u_f$ for the distribution $\varphi\mapsto\int f\varphi\,dx$ of a function $f$, and we say that $u_f$ is the function $f$. Let $\tilde g(x)=g(-x)$ and $e_\xi(x)=e^{ix\cdot\xi}$. We use the inequality
$$
1+|y|^2\le2\,(1+|x|^2)(1+|x-y|^2)\qquad(x,y\in\mathbb{R}^n),
$$
which follows from $|y|^2\le2|x|^2+2|x-y|^2$.

## Tempered distributions among all distributions

:::{prf:proposition} Tempered distributions as distributions
:label: prop-tempered-as-distributions

1. A linear functional $u$ on $\mathcal{S}$ is a tempered distribution if and only if there are $N$ and $C$ with $|u(\varphi)|\le C\,p_N(\varphi)$ for all $\varphi\in\mathcal{S}$.
1. The restriction to $\mathcal{D}(\mathbb{R}^n)$ is an injective linear map $\mathcal{S}'\to\mathcal{D}'(\mathbb{R}^n)$. It commutes with the derivatives $\partial^\alpha$ and with the products with functions of temperate growth. It maps convergent sequences to convergent sequences.
1. A distribution $u$ on $\mathbb{R}^n$ is the restriction of a tempered distribution if and only if there are $N$ and $C$ with $|u(\varphi)|\le C\,p_N(\varphi)$ for all $\varphi\in\mathcal{D}(\mathbb{R}^n)$. Then the order of $u$ is at most $N$.

:::

:::{prf:proof}
(1) This is {prf:ref}`prop-seminorm-continuity`(3), because $p_0\le p_1\le\cdots$.

(2) Let $K\subseteq\mathbb{R}^n$ be compact. There is $C_K$ with $p_N(\varphi)\le C_K\,\|\varphi\|_{C^N}$ for $\varphi\in\mathcal{D}_K$. So by (1) the restriction of a tempered distribution is a distribution, with an estimate by $\|\cdot\|_{C^N}$ for the same $N$ on all compact sets. The restriction is injective because $\mathcal{D}(\mathbb{R}^n)$ is dense in $\mathcal{S}$ ({prf:ref}`prop-schwartz-space`(1)). The operations on $\mathcal{S}'$ and on $\mathcal{D}'(\mathbb{R}^n)$ are defined by the same formulas. If $u_j\to u$ in $\mathcal{S}'$, then $u_j(\varphi)\to u(\varphi)$ for all test functions $\varphi$, and {prf:ref}`thm-sequences-distributions`(2) applies.

(3) By (1) the condition is necessary, and the order was discussed in (2). If the condition holds, then by {prf:ref}`thm-locally-convex-hahn-banach`(1) $u$ extends to a linear functional on $\mathcal{S}$ with the same estimate.
:::

By (2) we identify a tempered distribution with its restriction to $\mathcal{D}(\mathbb{R}^n)$. In particular the support of a tempered distribution is defined ({prf:ref}`def-support-distribution`). A function of temperate growth is a tempered distribution, by {prf:ref}`prop-functions-tempered-distributions`.

:::{prf:example} Growth at infinity
:label: ex-tempered-growth

1. The function $e^x$ on $\mathbb{R}$ is not a tempered distribution. Let $\varphi\ge0$ be a test function with $\varphi\ne0$, and let $\varphi_j(x)=\varphi(x-j)$ for $j\ge1$. Then $\int e^x\varphi_j\,dx=e^j\int e^x\varphi\,dx$, but for every $N$ the numbers $p_N(\varphi_j)$ are bounded by a multiple of $j^{2N}$.
1. The function $f(x)=e^x\cos(e^x)$ on $\mathbb{R}$ is a tempered distribution, because it is the derivative of the bounded function $\sin(e^x)$. Its value at $\varphi\in\mathcal{S}$ is $-\int\sin(e^x)\,\varphi'(x)\,dx$. But $(1+x^2)^{-N}f$ is not integrable for any $N$, so this is not an instance of {prf:ref}`prop-functions-tempered-distributions`.

:::

## Distributions with compact support

:::{prf:theorem} Fourier transform of a distribution with compact support
:label: thm-fourier-compact-support

Let $u$ be a distribution on $\mathbb{R}^n$ with compact support, and let $k$ be its order.

1. There is exactly one tempered distribution whose restriction to $\mathcal{D}(\mathbb{R}^n)$ is $u$. Its value at $\varphi\in\mathcal{S}$ is the number $u(\varphi)$ of {prf:ref}`thm-distributions-compact-support`(2).
1. The Fourier transform of $u$ is the smooth function
   $$
   \widehat u(\xi)=(2\pi)^{-n/2}\,u(e_{-\xi})\qquad(\xi\in\mathbb{R}^n).
   $$
   For every multi-index $\alpha$ we have $\partial^\alpha\widehat u(\xi)=(2\pi)^{-n/2}\,u((-ix)^\alpha e_{-\xi})$, and there is $C_\alpha$ with $|\partial^\alpha\widehat u(\xi)|\le C_\alpha\,(1+|\xi|)^k$ for all $\xi$. In particular $\widehat u$ has temperate growth.

:::

:::{prf:proof}
Let $\chi$ be a test function that is equal to $1$ on a neighbourhood of $\operatorname{supp}u$, and let $K=\operatorname{supp}\chi$. There is $C$ with $|u(\psi)|\le C\,\|\psi\|_{C^k}$ for $\psi\in\mathcal{D}_K$. The extension of $u$ to the smooth functions is $f\mapsto u(\chi f)$.

(1) For $\varphi\in\mathcal{S}$ we have $|u(\chi\varphi)|\le C\,\|\chi\varphi\|_{C^k}\le C'\,p_k(\varphi)$. So $\varphi\mapsto u(\chi\varphi)$ is a tempered distribution that extends $u$, and it is the only one by {prf:ref}`prop-tempered-as-distributions`(2).

(2) The function $\Phi(\xi,x)=\chi(x)\,e^{-ix\cdot\xi}$ on $\mathbb{R}^n\times\mathbb{R}^n$ is smooth, and $\operatorname{supp}\Phi(\xi,\cdot)\subseteq K$ for all $\xi$. By {prf:ref}`thm-distributions-with-parameter`(1) the function $h(\xi)=(2\pi)^{-n/2}\,u(\chi e_{-\xi})$ is smooth, and $\partial^\alpha h(\xi)=(2\pi)^{-n/2}\,u(\chi\,(-ix)^\alpha e_{-\xi})$. By the Leibniz rule $\|\chi\,(-ix)^\alpha e_{-\xi}\|_{C^k}\le C'_\alpha\,(1+|\xi|)^k$, and this gives the estimate. It remains to show that $\widehat u$ is the function $h$. Let $\varphi\in\mathcal{S}$. The functions $G_\xi(x)=(2\pi)^{-n/2}\,\varphi(\xi)\,\chi(x)\,e^{-ix\cdot\xi}$ satisfy the hypotheses of {prf:ref}`lem-distribution-under-integral`, because $\|G_\xi\|_{C^N}$ is bounded by a multiple of $|\varphi(\xi)|\,(1+|\xi|)^N$. Their integral over $\xi$ is $\chi\widehat\varphi$. Therefore
$$
\widehat u(\varphi)=u(\widehat\varphi)=u(\chi\widehat\varphi)=\int_{\mathbb{R}^n}u(G_\xi)\,d\xi=\int_{\mathbb{R}^n}h(\xi)\,\varphi(\xi)\,d\xi.
$$
:::

For example, $\widehat\delta_a(\xi)=(2\pi)^{-n/2}e^{-ia\cdot\xi}$ for $a\in\mathbb{R}^n$, and the Fourier transform of $\partial^\alpha\delta_a$ is $(2\pi)^{-n/2}(i\xi)^\alpha e^{-ia\cdot\xi}$.

## Convolution with rapidly decreasing functions

:::{prf:definition} Convolution of a tempered distribution
:label: def-convolution-tempered

Let $u\in\mathcal{S}'$ and $g\in\mathcal{S}$. The *convolution* $g*u$ is the function on $\mathbb{R}^n$ with $(g*u)(x)=u(g(x-\cdot))$, where $g(x-\cdot)$ is the function $y\mapsto g(x-y)$ in $\mathcal{S}$.
:::

For a test function $g$ this is the convolution of {prf:ref}`def-convolution-distribution-test-function`. If $u$ is a function $f\in L^p$ with $1\le p\le\infty$, then $(g*u)(x)=\int g(x-y)\,f(y)\,dy$.

:::{prf:theorem} Properties of the convolution
:label: thm-convolution-tempered

Let $u\in\mathcal{S}'$ and $g\in\mathcal{S}$, and let $N$ and $C$ be numbers with $|u(\varphi)|\le C\,p_N(\varphi)$ for all $\varphi\in\mathcal{S}$.

1. The function $g*u$ is smooth, and $\partial^\alpha(g*u)=(\partial^\alpha g)*u=g*(\partial^\alpha u)$ for every multi-index $\alpha$. We have $|(g*u)(x)|\le2^N\,C\,p_N(g)\,(1+|x|^2)^N$ for all $x\in\mathbb{R}^n$. In particular $g*u$ has temperate growth.
1. For every $\varphi\in\mathcal{S}$ we have $\tilde g*\varphi\in\mathcal{S}$ and $\int(g*u)\,\varphi\,dx=u(\tilde g*\varphi)$.
1. As tempered distributions, $\widehat{g*u}=(2\pi)^{n/2}\,\widehat g\,\widehat u$.
1. We have $\varrho_\varepsilon*u\to u$ in $\mathcal{S}'$ for $\varepsilon\to0$.

:::

:::{prf:proof}
For $x\in\mathbb{R}^n$ and $g\in\mathcal{S}$ let $g_x(y)=g(x-y)$. By the inequality in the conventions, with $y$ and $x-y$,
$$
p_N(g_x)=\max_{|\beta|\le N}\,\sup_y\,(1+|y|^2)^N\,|(\partial^\beta g)(x-y)|\le2^N\,(1+|x|^2)^N\,p_N(g).
$$

(1) The estimate for $|(g*u)(x)|=|u(g_x)|$ follows. Let $i\in\{1,\dots,n\}$, and let $h\in\mathbb{R}$ with $0<|h|\le1$. By Taylor's formula, $h^{-1}(g_{x+he_i}-g_x)-(\partial_ig)_x$ is $h\int_0^1(1-s)\,(\partial_i^2g)_{x+she_i}\,ds$, and so
$$
\begin{aligned}
p_N\bigl(h^{-1}(g_{x+he_i}-g_x)-(\partial_ig)_x\bigr)&\le|h|\,\sup_{0\le s\le1}p_N\bigl((\partial_i^2g)_{x+she_i}\bigr)\\
&\le|h|\,2^N\,(3+2|x|^2)^N\,p_N(\partial_i^2g).
\end{aligned}
$$
This tends to $0$ with $h$. We apply $u$ and get $\partial_i(g*u)=(\partial_ig)*u$. In the same way $p_N(g_{x'}-g_x)\to0$ for $x'\to x$, so $g*u$ and $(\partial_ig)*u$ are continuous. By induction $g*u$ is smooth, and $\partial^\alpha(g*u)=(\partial^\alpha g)*u$. Since $\partial^\alpha(g_x)=(-1)^{|\alpha|}(\partial^\alpha g)_x$, this is also equal to $g*(\partial^\alpha u)$. By the estimate for $\partial^\alpha g$ in place of $g$ the function $g*u$ has temperate growth.

(2) Let $E_N$ be the space of the functions $f$ of class $C^N$ on $\mathbb{R}^n$ with $p_N(f)<\infty$. With the norm $p_N$ it is a Banach space, by the argument in the proof of {prf:ref}`prop-schwartz-space`(1), and the evaluations at points are bounded functionals on it. The map $F(x)=\varphi(x)\,g_x$ from $\mathbb{R}^n$ to $E_N$ is continuous, as we saw in (1), and
$$
\int_{\mathbb{R}^n}p_N(F(x))\,dx\le2^N\,p_N(g)\int_{\mathbb{R}^n}|\varphi(x)|\,(1+|x|^2)^N\,dx<\infty.
$$
So $F$ is Bochner integrable ({prf:ref}`thm-pettis-measurability` and {prf:ref}`thm-bochner-integrability`). By {prf:ref}`prop-bochner-integral-properties`(1) for the evaluations its integral is the function $y\mapsto\int\varphi(x)\,g(x-y)\,dx$, that is, $\tilde g*\varphi$. This holds for all $N$, so $\tilde g*\varphi\in\mathcal{S}$. Now let $N$ be the number of the theorem. By the Hahn–Banach theorem ({prf:ref}`thm-hahn-banach`) $u$ extends to a bounded functional on $E_N$, and {prf:ref}`prop-bochner-integral-properties`(1) gives $u(\tilde g*\varphi)=\int\varphi(x)\,u(g_x)\,dx$.

(3) Let $\varphi\in\mathcal{S}$. By {prf:ref}`prop-fourier-rules`(3) and {prf:ref}`thm-fourier-inversion`(1) the Fourier transform of $\tilde g*\widehat\varphi$ at $\xi$ is $(2\pi)^{n/2}\,\widehat g(-\xi)\,\varphi(-\xi)$, and this is the value at $\xi$ of $(2\pi)^{n/2}\,\mathcal{F}\mathcal{F}(\widehat g\,\varphi)$. As the Fourier transform is injective on $\mathcal{S}$, $\tilde g*\widehat\varphi=(2\pi)^{n/2}\,\mathcal{F}(\widehat g\,\varphi)$. So by (2)
$$
\widehat{g*u}(\varphi)=\int(g*u)\,\widehat\varphi\,dx=u(\tilde g*\widehat\varphi)=(2\pi)^{n/2}\,\widehat u(\widehat g\,\varphi)=(2\pi)^{n/2}\,(\widehat g\,\widehat u)(\varphi).
$$

(4) We show that for every $N$ there is $C_N$ with
$$
p_N(\tilde\varrho_\varepsilon*\varphi-\varphi)\le C_N\,\varepsilon\,p_{N+1}(\varphi)\qquad(\varphi\in\mathcal{S},\ 0<\varepsilon\le1).
$$
By (2) this implies that $\int(\varrho_\varepsilon*u)\,\varphi\,dx=u(\tilde\varrho_\varepsilon*\varphi)\to u(\varphi)$. For $|\alpha|\le N$ we have
$$
\partial^\alpha(\tilde\varrho_\varepsilon*\varphi)(x)-\partial^\alpha\varphi(x)=\int\varrho_\varepsilon(z)\,\bigl(\partial^\alpha\varphi(x+z)-\partial^\alpha\varphi(x)\bigr)\,dz.
$$
For $|z|\le\varepsilon$ the absolute value of the difference in the integral is at most $\sqrt n\,\varepsilon\,\max_i\sup_{|z|\le\varepsilon}|\partial_i\partial^\alpha\varphi(x+z)|$. We have $|\partial_i\partial^\alpha\varphi(x+z)|\le(1+|x+z|^2)^{-N}\,p_{N+1}(\varphi)$, and $1+|x|^2\le4\,(1+|x+z|^2)$ for $|z|\le1$. So the claim holds with $C_N=4^N\sqrt n$.
:::

:::{prf:corollary} Approximation by test functions
:label: cor-approximation-tempered

Let $u\in\mathcal{S}'$, and let $\chi$ be a test function on $\mathbb{R}^n$ that is equal to $1$ on the unit ball. The functions $f_j(x)=\chi(x/j)\,(\varrho_{1/j}*u)(x)$ with $j\ge1$ are test functions, and $f_j\to u$ in $\mathcal{S}'$ for $j\to\infty$.
:::

:::{prf:proof}
By {prf:ref}`thm-convolution-tempered`(1) $f_j$ is smooth, and its support is compact. Let $\varphi\in\mathcal{S}$ and $\varphi_j(x)=\chi(x/j)\,\varphi(x)$. Then $\varphi_j\to\varphi$ in $\mathcal{S}$, as in the proof of {prf:ref}`prop-schwartz-space`(1). Let $N$ and $C$ be such that $|u(\psi)|\le C\,p_N(\psi)$ for $\psi\in\mathcal{S}$. By {prf:ref}`thm-convolution-tempered`(2) and the estimate in the proof of (4)
$$
\Bigl|\int f_j\varphi\,dx-u(\varphi_j)\Bigr|=|u(\tilde\varrho_{1/j}*\varphi_j-\varphi_j)|\le C\,C_N\,j^{-1}\,p_{N+1}(\varphi_j).
$$
The numbers $p_{N+1}(\varphi_j)$ are bounded, and $u(\varphi_j)\to u(\varphi)$. So $\int f_j\varphi\,dx\to u(\varphi)$.
:::

## Tempered distributions with spectrum in a point

The support of the Fourier transform of a tempered distribution is also called its *spectrum*.

:::{prf:theorem} Polynomials and the spectrum
:label: thm-tempered-spectrum-point

Let $u\in\mathcal{S}'$ and $\xi_0\in\mathbb{R}^n$. Then $\operatorname{supp}\widehat u\subseteq\{\xi_0\}$ if and only if $u$ is a function $p(x)\,e^{ix\cdot\xi_0}$ with a polynomial $p$ with complex coefficients. In particular $\operatorname{supp}\widehat u\subseteq\{0\}$ if and only if $u$ is a polynomial.
:::

:::{prf:proof}
For $\varphi\in\mathcal{S}$ we have $\check\varphi(\xi)=(2\pi)^{-n/2}\int\varphi(x)\,e^{ix\cdot\xi}\,dx$, and we can differentiate under the integral sign ({prf:ref}`thm-integrals-with-parameter`). So the tempered distribution $w=\partial^\alpha\delta_{\xi_0}$ satisfies
$$
\check w(\varphi)=(-1)^{|\alpha|}\,\partial^\alpha\check\varphi(\xi_0)=(2\pi)^{-n/2}\int(-ix)^\alpha\,e^{ix\cdot\xi_0}\,\varphi(x)\,dx .
$$
Hence $\check w$ is the function $(2\pi)^{-n/2}(-ix)^\alpha e_{\xi_0}$. By {prf:ref}`thm-fourier-tempered`(1) the map $w\mapsto\check w$ is the inverse of the Fourier transform on $\mathcal{S}'$. Therefore $u$ is a function $p\,e_{\xi_0}$ with a polynomial $p$ if and only if $\widehat u$ is a linear combination of the distributions $\partial^\alpha\delta_{\xi_0}$. By {prf:ref}`thm-distributions-supported-at-point` and {prf:ref}`prop-tempered-as-distributions`(2) this holds if and only if $\operatorname{supp}\widehat u\subseteq\{\xi_0\}$.
:::

:::{prf:example} Harmonic tempered distributions
:label: ex-tempered-harmonic

Let $u\in\mathcal{S}'$ with $\Delta u=0$, where $\Delta=\partial_1^2+\dots+\partial_n^2$. The Fourier transform of $\Delta u$ is $-|\xi|^2\,\widehat u$ ({prf:ref}`thm-fourier-tempered`(2)). If $\varphi$ is a test function on $\mathbb{R}^n\setminus\{0\}$, then so is $\psi=|\xi|^{-2}\varphi$, and $\widehat u(\varphi)=(|\xi|^2\,\widehat u)(\psi)=0$. So $\operatorname{supp}\widehat u\subseteq\{0\}$, and $u$ is a harmonic polynomial. If $u$ is a bounded function, it follows that $u$ is constant. This is Liouville's theorem for harmonic functions.

The hypothesis that $u$ is tempered is needed. The function $e^{x_1}\cos x_2$ on $\mathbb{R}^2$ is harmonic, and it is not a polynomial.
:::

## The structure theorem

:::{prf:theorem} Structure of tempered distributions
:label: thm-structure-tempered

Let $u\in\mathcal{S}'$.

1. There are integers $K,M\ge0$ and a continuous function $f\in L^2(\mathbb{R}^n)$ with $f(x)\to0$ for $|x|\to\infty$ such that
   $$
   u=(1+|x|^2)^K\,(1-\Delta)^M f .
   $$
1. There are integers $K,M\ge0$ and continuous functions $f_\alpha$ for the multi-indices $\alpha$ with $|\alpha|\le2M$ such that the functions $(1+|x|^2)^{-K}f_\alpha$ are bounded and
   $$
   u=\sum_{|\alpha|\le2M}\partial^\alpha f_\alpha .
   $$

:::

:::{prf:proof}
(1) By {prf:ref}`prop-tempered-as-distributions`(1) there are $K$ and $C$ with $|u(\varphi)|\le C\,p_K(\varphi)$ for all $\varphi\in\mathcal{S}$. The derivatives of $m(x)=(1+|x|^2)^{-K}$ are bounded by multiples of $m$. Let $w=mu$, so that $u=(1+|x|^2)^Kw$. By the Leibniz rule
$$
|w(\varphi)|=|u(m\varphi)|\le C\,p_K(m\varphi)\le C_1\max_{|\alpha|\le K}\sup_x|\partial^\alpha\varphi(x)|\qquad(\varphi\in\mathcal{S}).
$$
Let $M_0$ be an integer with $4M_0>2K+n$. By {prf:ref}`thm-fourier-inversion` and {prf:ref}`prop-fourier-schwartz` $|\partial^\alpha\varphi(x)|\le\int|\xi^\alpha\widehat\varphi(\xi)|\,d\xi$. For $|\alpha|\le K$ the function $\xi^\alpha(1+|\xi|^2)^{-M_0}$ is square integrable, and the Cauchy–Schwarz inequality gives $|w(\varphi)|\le C_2\,\|(1+|\xi|^2)^{M_0}\,\widehat\varphi\|_2$. Now let $\psi\in\mathcal{S}$ and $\theta=(1+|\xi|^2)^{-M_0}\psi$. We apply this estimate to $\varphi=\widehat\theta$. Since $\widehat{\widehat\theta}(\xi)=\theta(-\xi)$, we get
$$
|\widehat w(\theta)|=|w(\widehat\theta)|\le C_2\,\|(1+|\xi|^2)^{M_0}\,\theta\|_2=C_2\,\|\psi\|_2 .
$$
So $\psi\mapsto\widehat w((1+|\xi|^2)^{-M_0}\psi)$ is a linear functional on $\mathcal{S}$ that is bounded for the norm of $L^2$. As $\mathcal{S}$ is dense in $L^2$ ({prf:ref}`prop-schwartz-space`(3)), by the Riesz–Fréchet theorem ({prf:ref}`thm-riesz-frechet`) there is $h\in L^2$ with $\widehat w((1+|\xi|^2)^{-M_0}\psi)=\int h\psi\,d\xi$ for all $\psi\in\mathcal{S}$. In other words, $\widehat w=(1+|\xi|^2)^{M_0}\,h$.

Let $J$ be an integer with $4J>n$, let $M=M_0+J$, and let $h_1=(1+|\xi|^2)^{-J}h$. By the Cauchy–Schwarz inequality $h_1$ is integrable, and it is square integrable. Let $f(x)=(2\pi)^{-n/2}\int h_1(\xi)\,e^{ix\cdot\xi}\,d\xi$. By {prf:ref}`prop-fourier-rules`(1) $f$ is continuous and tends to $0$ at infinity. By the Plancherel theorem ({prf:ref}`thm-fourier-plancherel`) and {prf:ref}`thm-fourier-tempered`(1) $f\in L^2$, and $\widehat f=h_1$. By {prf:ref}`thm-fourier-tempered`(2) the Fourier transform of $(1-\Delta)^Mf$ is $(1+|\xi|^2)^Mh_1=(1+|\xi|^2)^{M_0}h=\widehat w$. Hence $w=(1-\Delta)^Mf$, and $u=(1+|x|^2)^K(1-\Delta)^Mf$.

(2) Let $q(x)=(1+|x|^2)^K$, with $K$, $M$, and $f$ from (1). For every multi-index $\alpha$ and every $\varphi\in\mathcal{S}$ the Leibniz rule for $\partial^\alpha(q\varphi)$ gives
$$
(q\,\partial^\alpha f)(\varphi)=(-1)^{|\alpha|}\int f\,\partial^\alpha(q\varphi)\,dx=\sum_{\beta\le\alpha}\binom\alpha\beta(-1)^{|\alpha|}\int f\,\partial^{\alpha-\beta}q\;\partial^\beta\varphi\,dx,
$$
that is,
$$
q\,\partial^\alpha f=\sum_{\beta\le\alpha}(-1)^{|\alpha-\beta|}\binom\alpha\beta\,\partial^\beta\bigl(f\,\partial^{\alpha-\beta}q\bigr).
$$
The functions $f\,\partial^{\alpha-\beta}q$ are continuous, and they are bounded by multiples of $(1+|x|^2)^K$. As $u$ is a linear combination of the distributions $q\,\partial^\alpha f$ with $|\alpha|\le2M$, this proves the claim.
:::

% history

Schwartz introduced tempered distributions in his paper of 1947–1948 under the name *distributions
sphériques*, because they are the distributions on $\mathbb{R}^n$ that can be extended to a sphere
of dimension $n$, which arises from $\mathbb{R}^n$ by adjoining a point (pp. 10–12 of
{cite}`Schwartz1948`). He names the lectures of Bochner of 1932 as closely related. The paper
contains the criterion of {prf:ref}`prop-tempered-as-distributions`(3), in terms of sequences. It
states without proof that every tempered distribution is a derivative of the product of a
polynomial and a bounded continuous function (p. 12 of {cite}`Schwartz1948`), and that the Fourier
transforms of the distributions with compact support are the entire functions of exponential type
that are of polynomial growth on $\mathbb{R}^n$, in analogy to a theorem of Paley and Wiener (pp.
18–19 of {cite}`Schwartz1948`). The spectrum of a tempered distribution is defined there as the
support of its Fourier transform (p. 22 of {cite}`Schwartz1948`). From the fact that the
polynomials are the distributions with spectrum in the origin, Schwartz deduces that Laplace's
equation has no tempered solutions except the harmonic polynomials, and he also deduces
Liouville's theorem (p. 23 of {cite}`Schwartz1948`).

Reed and Simon prove the structure theorem by means of expansions in Hermite functions (Section
V.3 of {cite}`ReedSimon1980`). Treves proves it by arguments similar to those for the structure of
general distributions (Theorem 25.4 of {cite}`Treves1967`). Duistermaat and Kolk convolve the
distribution with a fundamental solution of a power of $1-\Delta$, and so they write it as
$(1-\Delta)^Mf$ with one continuous function $f$ of at most polynomial growth (Theorem 17.10, pp.
275–276 of {cite}`DuistermaatKolk2010`). Rudin's book has the results on convolutions and on
distributions with compact support, with the measure $(2\pi)^{-n/2}\,dx$ in place of Lebesgue
measure (Chapter 7 of {cite}`Rudin1991`).

% formalisation-note

Tempered distributions are defined in Mathlib, in the file `Mathlib/Analysis/Distribution/TemperedDistribution.lean`, by Moritz Doll. Parts of this page are formalised in Tau Ceti by the Tau Ceti contributors, in the folder `TauCeti/Analysis/Distribution/TemperedDistribution`. There $\mathbb{R}^n$ is replaced by a real inner product space of finite dimension, the Fourier transform has the kernel $e^{-2\pi i\,x\cdot\xi}$ and no factor before the integral, and some of the results hold for distributions with values in a complex normed space. Of {prf:ref}`thm-structure-tempered` only the representation as the product of a power of $1+|x|^2$ and an element of a Sobolev space was found there. Of {prf:ref}`thm-fourier-compact-support` the first part was found, and in the second part the formula for the Fourier transform without its derivatives.
