(sec-schwartz-kernel-theorem)=
# Tensor products and the Schwartz kernel theorem

If $X$ and $Y$ are open subsets of Euclidean spaces, a distribution $k$ on $X\times Y$ defines a continuous linear operator from the test functions on $Y$ to the distributions on $X$. The Schwartz kernel theorem says that every such operator is obtained in this way from exactly one distribution $k$, which is called its kernel. No theorem of this kind holds for functions as kernels: the kernel of the identity is a distribution supported on the diagonal.

For example, let $\theta$ be a test function on $\mathbb{R}$. The operator $\psi\mapsto\theta*\psi$ has the kernel $\theta(x-y)$, and it maps test functions to test functions. The operator $\psi\mapsto\psi'$ has a kernel too, which one can write as $\delta'(x-y)$. In this way integral operators and differential operators are special cases of one notion.

This page first shows that a distribution can be applied to functions that depend on parameters. This gives the approximation of distributions by smooth functions and the tensor product of two distributions. The proof of the kernel theorem uses the Fourier inversion theorem for test functions on $X\times Y$.

This page contains the following statements.

* {prf:ref}`lem-distribution-under-integral`: families of test functions that depend continuously on a parameter, and their integrals.
* {prf:ref}`thm-distributions-with-parameter`: application of a distribution in one of two variables.
* {prf:ref}`def-convolution-distribution-test-function`: the convolution of a distribution with a test function.
* {prf:ref}`thm-regularisation-distributions`: regularisation, and density of the test functions in the space of distributions.
* {prf:ref}`thm-density-products-test-functions`: density of the sums of products of test functions.
* {prf:ref}`thm-tensor-product-distributions`: the tensor product of two distributions.
* {prf:ref}`prop-tensor-product-distributions`: derivatives and supports of tensor products.
* {prf:ref}`lem-separately-continuous-test-functions`: separately continuous bilinear forms on test functions.
* {prf:ref}`thm-schwartz-kernel`: the Schwartz kernel theorem.
* {prf:ref}`prop-kernel-operators`: transposed operators, supports, and integral operators.
* {prf:ref}`ex-distribution-kernels`: kernels of some operators.

**Conventions.** The conventions of [](#sec-test-functions), [](#sec-distributions), and [](#sec-supports-of-distributions) are in force, but on this page all functions and distributions are complex-valued, that is, $\mathbb{F}=\mathbb{C}$. Statements for real-valued functions follow by {prf:ref}`prop-real-complex-distributions`. The sets $X\subseteq\mathbb{R}^n$ and $Y\subseteq\mathbb{R}^d$ are open, where $n,d\ge1$. For functions $\varphi$ on $X$ and $\psi$ on $Y$ let $(\varphi\otimes\psi)(x,y)=\varphi(x)\,\psi(y)$. For $\varphi\in\mathcal{D}(X)$ and $\psi\in\mathcal{D}(Y)$ this is a test function on $X\times Y$ with $\|\varphi\otimes\psi\|_{C^N}\le\|\varphi\|_{C^N}\|\psi\|_{C^N}$. The derivatives with respect to the variables in $X$ and $Y$ are $\partial_x^\alpha$ and $\partial_y^\beta$. The Fourier transform is normalised as on [](#sec-fourier-tempered-distributions), and $e_\xi(x)=e^{ix\cdot\xi}$. A function is locally integrable on an open set if it is integrable on the compact subsets. We write $\tilde\theta(x)=\theta(-x)$.

## Test functions that depend on parameters

:::{prf:lemma} Families of test functions
:label: lem-distribution-under-integral

Let $K\subseteq Y$ be compact.

1. Let $T$ be a metric space, and let $G_t\in\mathcal{D}_K$ for $t\in T$, such that $(t,y)\mapsto\partial^\alpha G_t(y)$ is continuous on $T\times\mathbb{R}^d$ for every multi-index $\alpha$. Then $t\mapsto G_t$ is a continuous map $T\to\mathcal{D}_K$.
1. Let $p\ge1$, let $t\mapsto G_t$ be a continuous map $\mathbb{R}^p\to\mathcal{D}_K$, and let $\int_{\mathbb{R}^p}\|G_t\|_{C^N}\,dt<\infty$ for all $N$. The function $g(y)=\int_{\mathbb{R}^p}G_t(y)\,dt$ belongs to $\mathcal{D}_K$. For every distribution $v$ on $Y$ the function $t\mapsto v(G_t)$ is continuous and integrable, and
   $$
   v(g)=\int_{\mathbb{R}^p}v(G_t)\,dt.
   $$

:::

:::{prf:proof}
(1) Let $t_0\in T$, let $\alpha$ be a multi-index, and let $\varepsilon>0$. Every $y\in K$ has a neighbourhood $V_y$, and $t_0$ has a neighbourhood $U_y$, such that $|\partial^\alpha G_t(z)-\partial^\alpha G_{t_0}(y)|\le\varepsilon$ for $t\in U_y$ and $z\in V_y$. Finitely many of the sets $V_y$ cover $K$. Let $U$ be the intersection of the corresponding sets $U_y$. Then $|\partial^\alpha G_t(z)-\partial^\alpha G_{t_0}(z)|\le2\varepsilon$ for $t\in U$ and all $z\in K$.

(2) For every $N$ the map $t\mapsto G_t$ is a continuous map of $\mathbb{R}^p$ into the Banach space $\mathcal{D}^N_K$ ({prf:ref}`prop-functions-supported-in-compact`). Its range is separable, so it is strongly measurable ({prf:ref}`thm-pettis-measurability`), and by {prf:ref}`thm-bochner-integrability`(2) it is Bochner integrable. Let $g_N\in\mathcal{D}^N_K$ be its integral. For $y\in K$ the functional $\varphi\mapsto\varphi(y)$ is bounded on $\mathcal{D}^N_K$, so $g_N(y)=\int G_t(y)\,dt=g(y)$ ({prf:ref}`prop-bochner-integral-properties`(1)). Hence $g=g_N$ for all $N$, and $g\in\mathcal{D}_K$. By {prf:ref}`thm-distribution-seminorms`(1) there are $N$ and $C$ with $|v(\varphi)|\le C\,\|\varphi\|_{C^N}$ for $\varphi\in\mathcal{D}_K$. By the Hahn–Banach theorem ({prf:ref}`thm-hahn-banach`) the restriction of $v$ to $\mathcal{D}_K$ extends to a bounded functional $V$ on $\mathcal{D}^N_K$. {prf:ref}`prop-bochner-integral-properties`(1) for $V$ gives $v(g)=V(g_N)=\int V(G_t)\,dt=\int v(G_t)\,dt$.
:::

:::{prf:theorem} Distributions applied in one variable
:label: thm-distributions-with-parameter

Let $v$ be a distribution on $Y$.

1. Let $\Phi$ be a smooth function on $X\times Y$ such that every point of $X$ has a neighbourhood $U$ and a compact set $K\subseteq Y$ with $\operatorname{supp}\Phi(x,\cdot)\subseteq K$ for all $x\in U$. Then the function $x\mapsto v(\Phi(x,\cdot))$ on $X$ is smooth. Its derivative $\partial^\alpha$ is $x\mapsto v(\partial_x^\alpha\Phi(x,\cdot))$, for every multi-index $\alpha$.
1. For $\Phi\in\mathcal{D}(X\times Y)$ let $(v_y\Phi)(x)=v(\Phi(x,\cdot))$. Then $v_y\Phi\in\mathcal{D}(X)$, the support of $v_y\Phi$ is contained in the projection of $\operatorname{supp}\Phi$ to $X$, and $\Phi\mapsto v_y\Phi$ is a continuous linear map $\mathcal{D}(X\times Y)\to\mathcal{D}(X)$.

:::

:::{prf:proof}
(1) Let $f(x)=v(\Phi(x,\cdot))$, let $x_0\in X$, and let $U$ and $K$ be as in the statement for $x_0$, where $U$ is an open ball. By {prf:ref}`lem-distribution-under-integral`(1) $x\mapsto\Phi(x,\cdot)$ is a continuous map $U\to\mathcal{D}_K$, so $f$ is continuous on $U$. For $h\in\mathbb{R}$ near $0$ let
$$
G_h(y)=\int_0^1\partial_{x_i}\Phi(x_0+she_i,y)\,ds.
$$
We can differentiate under the integral sign with respect to $y$ ({prf:ref}`thm-integrals-with-parameter`). So $G_h\in\mathcal{D}_K$, and the derivatives of $G_h(y)$ with respect to $y$ are continuous functions of $(h,y)$. Moreover $G_h=h^{-1}\bigl(\Phi(x_0+he_i,\cdot)-\Phi(x_0,\cdot)\bigr)$ for $h\ne0$. By {prf:ref}`lem-distribution-under-integral`(1) $G_h\to G_0=\partial_{x_i}\Phi(x_0,\cdot)$ in $\mathcal{D}_K$ for $h\to0$. We apply $v$ and get $\partial_if(x_0)=v(\partial_{x_i}\Phi(x_0,\cdot))$. The function $\partial_{x_i}\Phi$ satisfies the hypotheses too. So the partial derivatives of $f$ are continuous, and by induction $f$ is smooth with the derivatives in the statement.

(2) If $x$ does not belong to the projection of $\operatorname{supp}\Phi$, then $\Phi(x,\cdot)=0$. By (1) $v_y\Phi\in\mathcal{D}(X)$. Every compact subset of $X\times Y$ is contained in a set $K\times L$ with compact sets $K\subseteq X$ and $L\subseteq Y$. There are $N$ and $C$ with $|v(\psi)|\le C\,\|\psi\|_{C^N}$ for $\psi\in\mathcal{D}_L$. For $\Phi\in\mathcal{D}_{K\times L}$ and $k\ge0$ we have $v_y\Phi\in\mathcal{D}_K$ and $\|v_y\Phi\|_{C^k}\le C\,\|\Phi\|_{C^{N+k}}$ by (1). So the map is continuous ({prf:ref}`thm-continuity-test-functions`(4)).
:::

For a distribution $u$ on $X$ and $\Phi\in\mathcal{D}(X\times Y)$ the test function $(u_x\Phi)(y)=u(\Phi(\cdot,y))$ on $Y$ is defined in the same way.

## Regularisation

:::{prf:definition} Convolution with a test function
:label: def-convolution-distribution-test-function

Let $u$ be a distribution on $X$ and $\theta$ a test function on $\mathbb{R}^n$. Let $X_\theta$ be the open set of the points $x\in\mathbb{R}^n$ with $x-\operatorname{supp}\theta\subseteq X$. The *convolution* $\theta*u$ is the function on $X_\theta$ with
$$
(\theta*u)(x)=u(\theta(x-\cdot)),
$$
where $\theta(x-\cdot)$ is the test function $y\mapsto\theta(x-y)$ on $X$.
:::

The set $X_\theta$ is open because $\operatorname{supp}\theta$ is compact. If $u$ is a locally integrable function $f$, then $(\theta*u)(x)=\int\theta(x-y)f(y)\,dy$. For the functions $\varrho_\varepsilon$ the set $X_{\varrho_\varepsilon}$ contains all $x\in X$ whose distance from the complement of $X$ is greater than $\varepsilon$.

:::{prf:theorem} Regularisation of distributions
:label: thm-regularisation-distributions

Let $u$ be a distribution on $X$ and $\theta$ a test function on $\mathbb{R}^n$.

1. The function $\theta*u$ is smooth on $X_\theta$, and $\partial^\alpha(\theta*u)=(\partial^\alpha\theta)*u=\theta*(\partial^\alpha u)$ on $X_\theta$ for every multi-index $\alpha$.
1. For every test function $\varphi$ on $X_\theta$ we have $\tilde\theta*\varphi\in\mathcal{D}(X)$ and $\int(\theta*u)\,\varphi\,dx=u(\tilde\theta*\varphi)$.
1. Let $X'$ be a bounded open set whose closure is contained in $X$. For small $\varepsilon>0$ the smooth function $\varrho_\varepsilon*u$ is defined on $X'$, and $\varrho_\varepsilon*u\to u|_{X'}$ in $\mathcal{D}'(X')$ for $\varepsilon\to0$.
1. There is a sequence of test functions on $X$ that converges to $u$ in $\mathcal{D}'(X)$. So $\mathcal{D}(X)$ is dense in $\mathcal{D}'(X)$.

:::

:::{prf:proof}
(1) The function $\Phi(x,y)=\theta(x-y)$ on $X_\theta\times X$ satisfies the hypotheses of {prf:ref}`thm-distributions-with-parameter`(1). In fact, if $B\subseteq X_\theta$ is a compact ball, then $\operatorname{supp}\Phi(x,\cdot)$ is contained in the compact set $B-\operatorname{supp}\theta\subseteq X$ for $x\in B$. So $\theta*u$ is smooth with the derivatives $u((\partial^\alpha\theta)(x-\cdot))$. The derivative of order $\alpha$ of $y\mapsto\theta(x-y)$ is $(-1)^{|\alpha|}(\partial^\alpha\theta)(x-y)$, and this gives $\theta*(\partial^\alpha u)=(\partial^\alpha\theta)*u$.

(2) We have $(\tilde\theta*\varphi)(y)=\int\theta(x-y)\,\varphi(x)\,dx$. We apply {prf:ref}`lem-distribution-under-integral` to the functions $G_x(y)=\varphi(x)\,\theta(x-y)$ with $x\in\mathbb{R}^n$. Their supports are contained in the compact set $\operatorname{supp}\varphi-\operatorname{supp}\theta\subseteq X$, and $G_x=0$ for $x\notin\operatorname{supp}\varphi$. So $\tilde\theta*\varphi\in\mathcal{D}(X)$, and $u(\tilde\theta*\varphi)=\int\varphi(x)\,u(\theta(x-\cdot))\,dx$.

(3) The closure of $X'$ is compact, so it has a positive distance $r$ from the complement of $X$, or $X=\mathbb{R}^n$. Hence $X'\subseteq X_{\varrho_\varepsilon}$ for $\varepsilon<r$. Let $\varphi\in\mathcal{D}(X')$. The function $\tilde\varrho$ has the properties required of $\varrho$, so $\tilde\varrho_\varepsilon*\varphi\to\varphi$ in $\mathcal{D}(X)$ by {prf:ref}`thm-regularisation-test-functions`. By (2) $\int(\varrho_\varepsilon*u)\,\varphi\,dx\to u(\varphi)$. For every sequence $\varepsilon_j\to0$ we get convergence in $\mathcal{D}'(X')$ by {prf:ref}`thm-sequences-distributions`(2).

(4) Let $K_1\subseteq K_2\subseteq\cdots$ be an exhaustion of $X$ by compact sets ({prf:ref}`thm-locally-compact-sigma-compact`). For every $j\ge1$ let $\chi_j\in\mathcal{D}(X)$ be equal to $1$ on a neighbourhood of $K_j$, and let $0<\varepsilon_j\le1/j$ be such that $\varrho_{\varepsilon_j}*u$ is defined on a neighbourhood of $\operatorname{supp}\chi_j$. The functions $f_j=\chi_j\,(\varrho_{\varepsilon_j}*u)$ are test functions on $X$. Let $\varphi\in\mathcal{D}(X)$. For large $j$ we have $\operatorname{supp}\varphi\subseteq K_j$, and then $\int f_j\varphi\,dx=\int(\varrho_{\varepsilon_j}*u)\varphi\,dx=u(\tilde\varrho_{\varepsilon_j}*\varphi)\to u(\varphi)$ as in (3). By {prf:ref}`thm-sequences-distributions`(2) $f_j\to u$ in $\mathcal{D}'(X)$.
:::

## Tensor products

:::{prf:theorem} Density of products
:label: thm-density-products-test-functions

A distribution on $X\times Y$ that vanishes at $\varphi\otimes\psi$ for all $\varphi\in\mathcal{D}(X)$ and $\psi\in\mathcal{D}(Y)$ is equal to $0$. The linear span of these functions is dense in $\mathcal{D}(X\times Y)$.
:::

:::{prf:proof}
Let $w$ be a distribution on $X\times Y$ that vanishes at all these functions, and let $\Phi\in\mathcal{D}(X\times Y)$. Let $\chi\in\mathcal{D}(X)$ and $\zeta\in\mathcal{D}(Y)$ be equal to $1$ on the projections of $\operatorname{supp}\Phi$ to $X$ and to $Y$ ({prf:ref}`thm-decomposition-test-functions`(3)). The Fourier transform $\widehat\Phi$ is a rapidly decreasing function on $\mathbb{R}^n\times\mathbb{R}^d$. By {prf:ref}`thm-fourier-inversion`
$$
\Phi(x,y)=(2\pi)^{-(n+d)/2}\int_{\mathbb{R}^{n+d}}\widehat\Phi(\xi,\eta)\;\chi(x)\,e^{ix\cdot\xi}\;\zeta(y)\,e^{iy\cdot\eta}\,d\xi\,d\eta .
$$
The integrand is a function $G_{(\xi,\eta)}$ of $(x,y)$ with support in $\operatorname{supp}\chi\times\operatorname{supp}\zeta$, and $\|G_{(\xi,\eta)}\|_{C^N}\le C\,(1+|\xi|+|\eta|)^N\,|\widehat\Phi(\xi,\eta)|$ with a number $C$ that depends on $N$. So the hypotheses of {prf:ref}`lem-distribution-under-integral` are satisfied, and
$$
w(\Phi)=(2\pi)^{-(n+d)/2}\int_{\mathbb{R}^{n+d}}\widehat\Phi(\xi,\eta)\;w\bigl(\chi e_\xi\otimes\zeta e_\eta\bigr)\,d\xi\,d\eta=0.
$$
If the linear span $S$ of the products were not dense, there would be a continuous linear functional on $\mathcal{D}(X\times Y)$ that is $0$ on $S$ and not $0$, by {prf:ref}`thm-locally-convex-hahn-banach` for the sum of the closure of $S$ and a line.
:::

:::{prf:theorem} Tensor product of distributions
:label: thm-tensor-product-distributions

Let $u$ be a distribution on $X$ and $v$ a distribution on $Y$. There is exactly one distribution $u\otimes v$ on $X\times Y$ with
$$
(u\otimes v)(\varphi\otimes\psi)=u(\varphi)\,v(\psi)\qquad(\varphi\in\mathcal{D}(X),\ \psi\in\mathcal{D}(Y)).
$$
It is called the *tensor product* of $u$ and $v$. For every $\Phi\in\mathcal{D}(X\times Y)$ we have $(u\otimes v)(\Phi)=u(v_y\Phi)=v(u_x\Phi)$.
:::

:::{prf:proof}
By {prf:ref}`thm-density-products-test-functions` there is at most one such distribution. By {prf:ref}`thm-distributions-with-parameter`(2) the functionals $\Phi\mapsto u(v_y\Phi)$ and $\Phi\mapsto v(u_x\Phi)$ are distributions on $X\times Y$. For $\Phi=\varphi\otimes\psi$ we have $v_y\Phi=v(\psi)\,\varphi$ and $u_x\Phi=u(\varphi)\,\psi$, so both have the value $u(\varphi)\,v(\psi)$. Therefore they are equal, and they are the distribution $u\otimes v$.
:::

:::{prf:proposition} Properties of the tensor product
:label: prop-tensor-product-distributions

Let $u$ be a distribution on $X$ and $v$ a distribution on $Y$.

1. The tensor product $u\otimes v$ is linear in $u$ and in $v$. For multi-indices $\alpha,\beta$ and smooth functions $a$ on $X$ and $b$ on $Y$ we have
   $$
   \partial_x^\alpha\partial_y^\beta(u\otimes v)=(\partial^\alpha u)\otimes(\partial^\beta v),\qquad(a\otimes b)(u\otimes v)=(au)\otimes(bv).
   $$
1. We have $\operatorname{supp}(u\otimes v)=\operatorname{supp}u\times\operatorname{supp}v$.
1. If $u$ and $v$ are locally integrable functions $f$ and $g$, then $u\otimes v$ is the function $f\otimes g$. For $a\in X$ and $b\in Y$ we have $\delta_a\otimes\delta_b=\delta_{(a,b)}$.

:::

:::{prf:proof}
(1) In each case both sides are distributions on $X\times Y$ that have the same values at the functions $\varphi\otimes\psi$. For example the left-hand side of the first formula has the value $(-1)^{|\alpha|+|\beta|}u(\partial^\alpha\varphi)\,v(\partial^\beta\psi)$. So they are equal by {prf:ref}`thm-density-products-test-functions`.

(2) The distribution $u\otimes v$ vanishes on $(X\setminus\operatorname{supp}u)\times Y$ and on $X\times(Y\setminus\operatorname{supp}v)$, because its restrictions to these products of open sets vanish at all products of test functions. So its support is contained in $\operatorname{supp}u\times\operatorname{supp}v$. Conversely, let $x\in\operatorname{supp}u$ and $y\in\operatorname{supp}v$, and let $U$ and $V$ be open neighbourhoods of $x$ and $y$. There are $\varphi\in\mathcal{D}(U)$ with $u(\varphi)\ne0$ and $\psi\in\mathcal{D}(V)$ with $v(\psi)\ne0$. As $(u\otimes v)(\varphi\otimes\psi)\ne0$, the distribution $u\otimes v$ does not vanish on $U\times V$.

(3) The function $f\otimes g$ is integrable on products of compact sets, so it is locally integrable, and by {prf:ref}`thm-fubini` $\int(f\otimes g)(\varphi\otimes\psi)\,dx\,dy=u(\varphi)\,v(\psi)$. The last claim is clear.
:::

## The kernel theorem

:::{prf:lemma} Separately continuous bilinear forms
:label: lem-separately-continuous-test-functions

Let $B\colon\mathcal{D}(X)\times\mathcal{D}(Y)\to\mathbb{C}$ be a bilinear form that is *separately continuous*, that is, continuous in each variable when the other variable is fixed. For all compact sets $K\subseteq X$ and $L\subseteq Y$ there are $N$ and $C$ with
$$
|B(\varphi,\psi)|\le C\,\|\varphi\|_{C^N}\|\psi\|_{C^N}\qquad(\varphi\in\mathcal{D}_K,\ \psi\in\mathcal{D}_L).
$$
:::

:::{prf:proof}
For $k\ge1$ let $A_k$ be the set of the $\varphi\in\mathcal{D}_K$ with $|B(\varphi,\psi)|\le k\,\|\psi\|_{C^k}$ for all $\psi\in\mathcal{D}_L$. As $B$ is continuous in the first variable, $A_k$ is closed. It is convex, and $-A_k=A_k$. As $B$ is continuous in the second variable, every $\varphi\in\mathcal{D}_K$ belongs to some $A_k$ ({prf:ref}`thm-continuity-test-functions`(4)). The space $\mathcal{D}_K$ is completely metrizable ({prf:ref}`prop-functions-supported-in-compact`). By the Baire category theorem ({prf:ref}`thm-baire-category`) some $A_k$ contains a nonempty open set $U$. Then $\frac12U-\frac12U$ is a neighbourhood of $0$ that is contained in $A_k$. So there are $N\ge k$ and $r>0$ such that $\varphi\in A_k$ for all $\varphi\in\mathcal{D}_K$ with $\|\varphi\|_{C^N}\le r$. Therefore $|B(\varphi,\psi)|\le\frac kr\,\|\varphi\|_{C^N}\|\psi\|_{C^k}$ for $\varphi\in\mathcal{D}_K$ and $\psi\in\mathcal{D}_L$.
:::

:::{prf:theorem} Schwartz kernel theorem
:label: thm-schwartz-kernel

1. For every separately continuous bilinear form $B\colon\mathcal{D}(X)\times\mathcal{D}(Y)\to\mathbb{C}$ there is exactly one distribution $k$ on $X\times Y$ with
   $$
   B(\varphi,\psi)=k(\varphi\otimes\psi)\qquad(\varphi\in\mathcal{D}(X),\ \psi\in\mathcal{D}(Y)).
   $$
1. For every distribution $k$ on $X\times Y$ the formula $(T_k\psi)(\varphi)=k(\varphi\otimes\psi)$ defines a continuous linear map $T_k\colon\mathcal{D}(Y)\to\mathcal{D}'(X)$. The map $k\mapsto T_k$ is a linear bijection of $\mathcal{D}'(X\times Y)$ onto the space of all continuous linear maps $\mathcal{D}(Y)\to\mathcal{D}'(X)$.

The distribution $k$ is called the *kernel* of $B$ and of $T_k$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-density-products-test-functions` $k$ is unique. The same theorem holds for all open subsets of $X$ and $Y$. We show first that $k$ exists on small sets, and then we glue.

Let $X_1\subseteq X$ and $Y_1\subseteq Y$ be open sets whose closures are compact subsets of $X$ and of $Y$. Let $\chi\in\mathcal{D}(X)$ and $\zeta\in\mathcal{D}(Y)$ be equal to $1$ on $X_1$ and on $Y_1$, and let $K=\operatorname{supp}\chi$ and $L=\operatorname{supp}\zeta$. Let $N$ and $C$ be the numbers of {prf:ref}`lem-separately-continuous-test-functions`, and let $b(\xi,\eta)=B(\chi e_\xi,\zeta e_\eta)$ for $\xi\in\mathbb{R}^n$ and $\eta\in\mathbb{R}^d$. By {prf:ref}`lem-distribution-under-integral`(1) $\chi e_\xi$ depends continuously on $\xi$ in $\mathcal{D}_K$, and similarly $\zeta e_\eta$, so $b$ is continuous by the estimate for $B$. By the Leibniz rule $\|\chi e_\xi\|_{C^N}\le C'(1+|\xi|)^N$, and hence
$$
|b(\xi,\eta)|\le C''\,(1+|\xi|)^N(1+|\eta|)^N.
$$
For $\Phi\in\mathcal{D}(X_1\times Y_1)$ let
$$
k_1(\Phi)=(2\pi)^{-(n+d)/2}\int_{\mathbb{R}^n\times\mathbb{R}^d}\widehat\Phi(\xi,\eta)\,b(\xi,\eta)\,d\xi\,d\eta.
$$
Let $J$ be an integer with $2J>2N+n+d$, and let $M\subseteq X_1\times Y_1$ be compact. For $\Phi\in\mathcal{D}_M$ the function $(1+|\xi|^2+|\eta|^2)^J\,\widehat\Phi$ is the Fourier transform of $(1-\Delta)^J\Phi$ ({prf:ref}`prop-fourier-schwartz`), where $\Delta$ is the Laplace operator of $\mathbb{R}^{n+d}$. By {prf:ref}`prop-fourier-rules`(1) it is bounded by the integral of $|(1-\Delta)^J\Phi|$, and so by $C_M\,\|\Phi\|_{C^{2J}}$. As $(1+|\xi|)^N(1+|\eta|)^N(1+|\xi|^2+|\eta|^2)^{-J}$ is integrable, $|k_1(\Phi)|\le C_M'\,\|\Phi\|_{C^{2J}}$ for $\Phi\in\mathcal{D}_M$. So $k_1$ is a distribution on $X_1\times Y_1$.

Let $\varphi\in\mathcal{D}(X_1)$ and $\psi\in\mathcal{D}(Y_1)$. The Fourier transform of $\varphi\otimes\psi$ is $\widehat\varphi\otimes\widehat\psi$. The functions $G_\eta=(2\pi)^{-d/2}\,\widehat\psi(\eta)\,\zeta e_\eta$ satisfy the hypotheses of {prf:ref}`lem-distribution-under-integral`(2), because $\widehat\psi$ is rapidly decreasing, and by {prf:ref}`thm-fourier-inversion` their integral is $\zeta\psi=\psi$. We apply the lemma to the distribution $B(\chi e_\xi,\cdot)$ on $Y$, and then in the same way to $B(\cdot,\psi)$ on $X$. With Fubini's theorem we get
$$
k_1(\varphi\otimes\psi)=(2\pi)^{-n/2}\int_{\mathbb{R}^n}\widehat\varphi(\xi)\,B(\chi e_\xi,\psi)\,d\xi=B(\varphi,\psi).
$$

Let $K_1\subseteq K_2\subseteq\cdots$ and $L_1\subseteq L_2\subseteq\cdots$ be exhaustions of $X$ and $Y$ by compact sets ({prf:ref}`thm-locally-compact-sigma-compact`), with the interiors $X_j$ and $Y_j$. The sets $X_j\times Y_j$ form an increasing open cover of $X\times Y$. On each of them there is a distribution $k_j$ with $k_j(\varphi\otimes\psi)=B(\varphi,\psi)$ for $\varphi\in\mathcal{D}(X_j)$ and $\psi\in\mathcal{D}(Y_j)$. By uniqueness $k_{j+1}$ is equal to $k_j$ on $X_j\times Y_j$. By {prf:ref}`thm-gluing-distributions`(3) there is a distribution $k$ on $X\times Y$ whose restriction to $X_j\times Y_j$ is $k_j$ for all $j$. It satisfies the equation in (1).

(2) Let $k$ be a distribution on $X\times Y$, and let $K\subseteq X$ and $L\subseteq Y$ be compact. There are $N$ and $C$ with $|k(\Phi)|\le C\,\|\Phi\|_{C^N}$ for $\Phi\in\mathcal{D}_{K\times L}$, and so $|k(\varphi\otimes\psi)|\le C\,\|\varphi\|_{C^N}\|\psi\|_{C^N}$ for $\varphi\in\mathcal{D}_K$ and $\psi\in\mathcal{D}_L$. Therefore $T_k\psi$ is a distribution for every $\psi\in\mathcal{D}(Y)$. Let $A\subseteq\mathcal{D}(X)$ be bounded. By {prf:ref}`thm-topology-test-functions`(3) $A$ is a bounded subset of $\mathcal{D}_K$ for a compact set $K\subseteq X$. For this $K$ the estimate gives
$$
\sup_{\varphi\in A}|(T_k\psi)(\varphi)|\le C\,\sup_{\varphi\in A}\|\varphi\|_{C^N}\,\|\psi\|_{C^N}\qquad(\psi\in\mathcal{D}_L).
$$
By {prf:ref}`prop-s-topology`(1) and {prf:ref}`thm-continuity-test-functions`(4) $T_k$ is a continuous linear map $\mathcal{D}(Y)\to\mathcal{D}'(X)$. The map $k\mapsto T_k$ is linear, and it is injective by {prf:ref}`thm-density-products-test-functions`. Let $T\colon\mathcal{D}(Y)\to\mathcal{D}'(X)$ be linear and continuous. The bilinear form $B(\varphi,\psi)=(T\psi)(\varphi)$ is continuous in $\varphi$, because $T\psi$ is a distribution, and it is continuous in $\psi$, because the evaluation at $\varphi$ is continuous on $\mathcal{D}'(X)$. By (1) there is $k$ with $T=T_k$.
:::

The proof of (2) uses only that $\psi\mapsto(T\psi)(\varphi)$ is continuous for every $\varphi\in\mathcal{D}(X)$. So a linear map $\mathcal{D}(Y)\to\mathcal{D}'(X)$ with this property is continuous for the topology of uniform convergence on bounded sets.

:::{prf:proposition} Operators defined by kernels
:label: prop-kernel-operators

Let $k$ be a distribution on $X\times Y$ and $\psi\in\mathcal{D}(Y)$.

1. Let ${}^tk$ be the distribution on $Y\times X$ with ${}^tk(\Psi)=k((x,y)\mapsto\Psi(y,x))$. Then $(T_{{}^tk}\varphi)(\psi)=(T_k\psi)(\varphi)$ for all $\varphi\in\mathcal{D}(X)$.
1. If $x\in\operatorname{supp}T_k\psi$, there is $y\in\operatorname{supp}\psi$ with $(x,y)\in\operatorname{supp}k$.
1. Let $k$ be a locally integrable function $\kappa$ on $X\times Y$. For almost every $x\in X$ the function $y\mapsto\kappa(x,y)\,\psi(y)$ is integrable on $Y$, and $T_k\psi$ is the locally integrable function $x\mapsto\int_Y\kappa(x,y)\,\psi(y)\,dy$.

:::

:::{prf:proof}
(1) Both sides are equal to $k(\varphi\otimes\psi)$.

(2) Let $x\in X$ be a point such that the compact set $\{x\}\times\operatorname{supp}\psi$ does not meet $\operatorname{supp}k$. By the tube lemma ({prf:ref}`thm-tube-lemma`) there is an open neighbourhood $U$ of $x$ such that $U\times\operatorname{supp}\psi$ does not meet $\operatorname{supp}k$. For $\varphi\in\mathcal{D}(U)$ the support of $\varphi\otimes\psi$ is disjoint from $\operatorname{supp}k$, so $(T_k\psi)(\varphi)=0$ ({prf:ref}`prop-support-distribution`(1)). Hence $x\notin\operatorname{supp}T_k\psi$.

(3) Let $K\subseteq X$ be compact. The function $\kappa(x,y)\,\psi(y)$ is integrable on $K\times Y$. By {prf:ref}`thm-fubini` its integral over $y$ exists for almost every $x\in K$ and is an integrable function on $K$. The space $X$ is a countable union of compact sets. For $\varphi\in\mathcal{D}(X)$ the same theorem gives $k(\varphi\otimes\psi)=\int_X\varphi(x)\int_Y\kappa(x,y)\,\psi(y)\,dy\,dx$.
:::

:::{prf:example} Kernels of some operators
:label: ex-distribution-kernels

1. The inclusion $\mathcal{D}(X)\to\mathcal{D}'(X)$, which maps a test function to the distribution that it defines, has the kernel $k(\Phi)=\int_X\Phi(x,x)\,dx$ on $X\times X$. If $X\ne\emptyset$, the support of $k$ is the diagonal of $X\times X$. This is a null set, so $k$ is not a function by {prf:ref}`prop-support-distribution`(3). More generally, for a smooth function $a$ on $X$ the differential operator $\psi\mapsto a\,\partial^\alpha\psi$ has the kernel $k(\Phi)=\int_Xa(x)\,(\partial_y^\alpha\Phi)(x,x)\,dx$.
1. Let $u\in\mathcal{D}'(X)$ and $v\in\mathcal{D}'(Y)$. The operator $\psi\mapsto v(\psi)\,u$ of rank at most $1$ has the kernel $u\otimes v$.
1. Let $\theta$ be a test function on $\mathbb{R}^n$. The operator $\psi\mapsto\theta*\psi$ on $\mathcal{D}(\mathbb{R}^n)$ has the kernel $\kappa(x,y)=\theta(x-y)$, by {prf:ref}`prop-kernel-operators`(3).

:::

% history

The approximation of functionals by functions with a mollifier is already in Sobolev's paper of
1936, for functionals on the functions of class $C^s$ with bounded support (pp. 59–61 of
{cite}`Sobolev1936`). Schwartz described the regularisation of a distribution, the tensor product
with Fubini's rule, and the convolution in 1945, without proofs (pp. 67–72 of
{cite}`Schwartz1945`). Rudin's book also shows that the operators $\theta\mapsto\theta*u$ on
$\mathcal{D}(\mathbb{R}^n)$ are the continuous linear maps into the continuous functions that
commute with translations (Theorem 6.33 of {cite}`Rudin1991`).

The kernel theorem is due to Schwartz. He states it, for separately continuous bilinear maps and
for continuous linear maps, in the text of a talk of March 1950 at the Bourbaki seminar (Theorem 1,
p. 178 of {cite}`Schwartz1950Kodaira`). The printed text has additions of 1958, and one of its
notes says that the proof is in his paper of 1954–55 on differentiable functions with values in
vector spaces. The theorem for linear maps is also Theorem 2 of a talk that he gave in his own
seminar in February 1954 {cite:p}`Schwartz1954Noyaux`. Gask mentions a much simpler proof of
Ehrenpreis of 1956. Gask's own proof of 1960 uses expansions in Fourier series, and it also shows
that $k\mapsto T_k$ is a homeomorphism for the topologies of uniform convergence on bounded sets
(pp. 327–332 of {cite}`Gask1960`). The proof given here follows the same idea, with the Fourier
inversion formula instead of Fourier series. Duistermaat and Kolk prove the theorem for linear maps
in this way (Theorem 15.2, pp. 224–226 of {cite}`DuistermaatKolk2010`). Treves deduces the theorem
from the theory of nuclear spaces (Chapter 51 of {cite}`Treves1967`).

% formalisation-note

Most results of this page are formalised in Tau Ceti by the Tau Ceti contributors, in the files `Regularization.lean` and `TensorProduct.lean` and in the folder `SchwartzKernel` of `TauCeti/Analysis/Distribution`. There $\mathbb{R}^n$ and $\mathbb{R}^d$ are replaced by real normed or inner product spaces of finite dimension, and test functions are real-valued or complex-valued. The density of $\mathcal{D}(X)$ in $\mathcal{D}'(X)$, in {prf:ref}`thm-regularisation-distributions`(4), was not found there.
