(sec-sobolev-spaces-higher-order)=
# Sobolev spaces of higher order

The Sobolev space $W^{k,p}(\Omega)$ of an open set $\Omega\subseteq\mathbb{R}^n$ consists of the functions in $L^p(\Omega)$ whose partial derivatives of all orders up to $k$ are also functions in $L^p(\Omega)$. The derivatives are understood in the weak sense, through $k$-fold integration by parts. For $k=1$ these are
the spaces of [](#sec-sobolev-spaces). Spaces of higher order are needed for differential equations of higher order, and also for equations of second order, whose solutions have second derivatives in $L^p$ under suitable conditions.

This page contains:

* weak derivatives of higher order ({prf:ref}`def-weak-derivative-higher-order`) and their properties ({prf:ref}`prop-higher-weak-derivative-properties`);
* the spaces $W^{k,p}(\Omega)$ ({prf:ref}`def-sobolev-space-higher-order`), their completeness and reflexivity ({prf:ref}`thm-sobolev-higher-order-banach`), and products and compositions with smooth maps ({prf:ref}`prop-sobolev-smooth-multiplication` and {prf:ref}`prop-sobolev-change-of-variables`);
* the spaces $W^{k,p}_0(\Omega)$, in which the derivatives of orders less than $k$ vanish on the boundary ({prf:ref}`def-sobolev-zero-higher-order`), with the Poincaré inequality of higher order ({prf:ref}`cor-poincare-higher-order`);
* the Meyers–Serrin theorem ({prf:ref}`thm-meyers-serrin`): for $p<\infty$ every function in $W^{k,p}(\Omega)$ is a limit of functions in $W^{k,p}(\Omega)$ that are infinitely differentiable on $\Omega$, and on bounded Lipschitz domains they can be chosen smooth up to the boundary ({prf:ref}`thm-density-smooth-lipschitz-higher-order`). This fails for $p=\infty$ ({prf:ref}`prop-sobolev-infinity-not-separable`).

**Conventions.** The conventions of [](#sec-sobolev-spaces) are in force, together with the functions $\varrho_\varepsilon$ fixed there. A *multi-index* is an element $\alpha=(\alpha_1,\dots,\alpha_n)$ of $\mathbb{N}^n$, where $0\in\mathbb{N}$. Its *order* is
$|\alpha|=\alpha_1+\dots+\alpha_n$, and we write
$$
\alpha!=\alpha_1!\cdots\alpha_n!,\qquad x^\alpha=x_1^{\alpha_1}\cdots x_n^{\alpha_n}\quad(x\in\mathbb{R}^n),\qquad\partial^\alpha=\partial_1^{\alpha_1}\cdots\partial_n^{\alpha_n}.
$$
We write $\beta\le\alpha$ if $\beta_i\le\alpha_i$ for all $i$, and then $\binom\alpha\beta=\frac{\alpha!}{\beta!\,(\alpha-\beta)!}$. The multi-index with $i$-th coordinate $1$ and all others $0$ is denoted by $e_i$, like the $i$-th coordinate vector. The letters $j$, $k$, and $m$ denote integers that are at least $0$.

## Weak derivatives of higher order

:::{prf:definition} Weak derivative of higher order
:label: def-weak-derivative-higher-order

Let $u$ be a locally integrable function on $\Omega$, and let $\alpha$ be a multi-index. A locally integrable function $g$ on $\Omega$ is the $\alpha$-th *weak derivative* of $u$, written $g=\partial^\alpha u$, if
$$
\int_\Omega u\,\partial^\alpha\varphi\,dx=(-1)^{|\alpha|}\int_\Omega g\,\varphi\,dx\qquad\text{for all }\varphi\in C_c^\infty(\Omega).
$$
If $u$ has weak derivatives $\partial^\alpha u$ on $\Omega$ for all multi-indices $\alpha$ with $|\alpha|\le k$, we say that $u$ is $k$ *times weakly differentiable* on $\Omega$.
:::

We have $\partial^0u=u$, and $\partial^{e_i}u$ is the $i$-th weak partial derivative $\partial_iu$ of {prf:ref}`def-weak-derivative`. For $x\in\Omega$ with $\operatorname{dist}(x,\mathbb{R}^n\setminus\Omega)>\varepsilon$ the function $y\mapsto\varrho_\varepsilon(x-y)$ is a test function on
$\Omega$. So for a locally integrable function $u$ on $\Omega$ the mollification
$$
(\varrho_\varepsilon*u)(x)=\int_\Omega\varrho_\varepsilon(x-y)\,u(y)\,dy
$$
is defined on the open set $\Omega_\varepsilon=\{x\in\Omega:\operatorname{dist}(x,\mathbb{R}^n\setminus\Omega)>\varepsilon\}$, which is $\mathbb{R}^n$ if $\Omega=\mathbb{R}^n$.

:::{prf:proposition} Properties of weak derivatives of higher order
:label: prop-higher-weak-derivative-properties

Let $u$ be a locally integrable function on $\Omega$.

1. The function $u$ has at most one $\alpha$-th weak derivative, up to equality almost everywhere. If $u$ and $v$ have $\alpha$-th weak derivatives and $a,b\in\mathbb{R}$, then $\partial^\alpha(au+bv)=a\,\partial^\alpha u+b\,\partial^\alpha v$. The restriction of $\partial^\alpha u$ to an open subset $\Omega'$ of $\Omega$ is
   the $\alpha$-th weak derivative of the restriction of $u$.
1. Let $u$ have an $\alpha$-th weak derivative, and let $\beta$ be a multi-index. The function $\partial^\alpha u$ has a $\beta$-th weak derivative if and only if $u$ has an $(\alpha+\beta)$-th weak derivative, and then $\partial^\beta(\partial^\alpha u)=\partial^{\alpha+\beta}u$.
1. If $u$ is $k$ times continuously differentiable on $\Omega$ and $|\alpha|\le k$, the derivative $\partial^\alpha u$ in the classical sense is the $\alpha$-th weak derivative of $u$.
1. If $u$ is $k$ times weakly differentiable and $\zeta\colon\Omega\to\mathbb{R}$ is infinitely differentiable, then $\zeta u$ is $k$ times weakly differentiable, and for $|\alpha|\le k$ the *Leibniz rule* holds:
   $$
   \partial^\alpha(\zeta u)=\sum_{\beta\le\alpha}\binom\alpha\beta\,\partial^\beta\zeta\;\partial^{\alpha-\beta}u.
   $$
1. Let $(u_j)$ be a sequence of locally integrable functions on $\Omega$ with $\alpha$-th weak derivatives, and let $g$ be a locally integrable function on $\Omega$, such that $\int_K|u_j-u|\,dx\to0$ and $\int_K|\partial^\alpha u_j-g|\,dx\to0$ for every compact set $K\subseteq\Omega$. Then $g=\partial^\alpha u$.
1. The function $\varrho_\varepsilon*u$ is infinitely differentiable on $\Omega_\varepsilon$. If $u$ has an $\alpha$-th weak derivative, then $\partial^\alpha(\varrho_\varepsilon*u)=\varrho_\varepsilon*\partial^\alpha u$ on $\Omega_\varepsilon$.
1. Let $u$ be $k$ times weakly differentiable, and for every $|\alpha|\le k$ let $\partial^\alpha u$ be equal almost everywhere to a continuous function $g_\alpha$ on $\Omega$. Then $g_0$ is $k$ times continuously differentiable, and $\partial^\alpha g_0=g_\alpha$ for $|\alpha|\le k$.

:::

:::{prf:proof}
(1) If $g$ and $h$ are $\alpha$-th weak derivatives of $u$, then $\int_\Omega(g-h)\varphi\,dx=0$ for all test functions $\varphi$, so $g=h$ almost everywhere by {prf:ref}`lem-fundamental-lemma-calculus-variations`. The other claims are clear from the definition, because test functions on $\Omega'$ are test functions on
$\Omega$.

(2) Let $\varphi$ be a test function on $\Omega$. Then $\partial^\beta\varphi$ is one too, so
$$
\int_\Omega\partial^\alpha u\;\partial^\beta\varphi\,dx=(-1)^{|\alpha|}\int_\Omega u\,\partial^{\alpha+\beta}\varphi\,dx.
$$
Hence a locally integrable function $g$ satisfies $\int_\Omega\partial^\alpha u\,\partial^\beta\varphi\,dx=(-1)^{|\beta|}\int_\Omega g\varphi\,dx$ for all $\varphi$ if and only if it satisfies $\int_\Omega u\,\partial^{\alpha+\beta}\varphi\,dx=(-1)^{|\alpha+\beta|}\int_\Omega g\varphi\,dx$ for all $\varphi$.

(3) This follows from {prf:ref}`prop-weak-derivative-properties`(2) and from (2), by induction on $|\alpha|$.

(4) We use induction on $|\alpha|$. For $\alpha=0$ there is nothing to prove. Let the formula hold for $\alpha$, where $|\alpha|<k$. By (2) the functions $\partial^{\alpha-\beta}u$ are weakly differentiable, so {prf:ref}`prop-weak-derivative-properties`(3) and (2) give
$$
\partial_i\bigl(\partial^\beta\zeta\;\partial^{\alpha-\beta}u\bigr)=\partial^{\beta+e_i}\zeta\;\partial^{\alpha-\beta}u+\partial^\beta\zeta\;\partial^{\alpha+e_i-\beta}u.
$$
We multiply by $\binom\alpha\beta$, sum over $\beta\le\alpha$, and collect the terms with the same derivative of $\zeta$. As $\binom\alpha{\beta-e_i}+\binom\alpha\beta=\binom{\alpha+e_i}\beta$, where binomial coefficients that are not defined count as $0$, this is the formula for $\alpha+e_i$ by (2).

(5) Let $\varphi$ be a test function with support $K$. As $\varphi$ and $\partial^\alpha\varphi$ are bounded and vanish outside $K$, both sides of $\int u_j\,\partial^\alpha\varphi\,dx=(-1)^{|\alpha|}\int\partial^\alpha u_j\,\varphi\,dx$ converge, and the limits give
$\int u\,\partial^\alpha\varphi\,dx=(-1)^{|\alpha|}\int g\varphi\,dx$.

(6) Every point of $\Omega_\varepsilon$ has a neighbourhood $U$ for which there is a compact set $K\subseteq\Omega$ such that $\varrho_\varepsilon(x-\cdot)$ vanishes outside $K$ for all $x\in U$. As $u$ is integrable over $K$, we can differentiate under the integral sign, as often as we like. The $\alpha$-th
derivative of the test function $y\mapsto\varrho_\varepsilon(x-y)$ is $y\mapsto(-1)^{|\alpha|}(\partial^\alpha\varrho_\varepsilon)(x-y)$. So
$$
\partial^\alpha(\varrho_\varepsilon*u)(x)=\int_\Omega(\partial^\alpha\varrho_\varepsilon)(x-y)\,u(y)\,dy=\int_\Omega\varrho_\varepsilon(x-y)\,\partial^\alpha u(y)\,dy.
$$

(7) Let $B$ be an open ball whose closure is contained in $\Omega$. The functions $g_\alpha$ are uniformly continuous on a compact neighbourhood of $\overline B$ in $\Omega$, and $|(\varrho_\varepsilon*g_\alpha)(x)-g_\alpha(x)|\le\sup_{|z|\le\varepsilon}|g_\alpha(x-z)-g_\alpha(x)|$. So for $\varepsilon\to0$ the smooth functions
$\varrho_\varepsilon*u$ converge to $g_0$ uniformly on $B$, and by (6) their derivatives $\partial^\alpha(\varrho_\varepsilon*u)=\varrho_\varepsilon*g_\alpha$ converge to $g_\alpha$ uniformly on $B$ for all $|\alpha|\le k$. Hence $g_0$ is $k$ times continuously differentiable on $B$ with the derivatives $g_\alpha$.
:::

:::{prf:example} A mixed derivative without first derivatives
:label: ex-mixed-weak-derivative

Let $n=2$, let $h(t)=1$ for $t>0$ and $h(t)=0$ for $t\le0$, and let $u(x)=h(x_1)+h(x_2)$. For every test function $\varphi$ on $\mathbb{R}^2$ we have $\int h(x_1)\,\partial_1\partial_2\varphi\,dx=0$, as one sees by integrating first over $x_2$, and $\int h(x_2)\,\partial_1\partial_2\varphi\,dx=0$ by integrating first over $x_1$. So
$\partial^{(1,1)}u=0$. But neither $\partial_1u$ nor $\partial_2u$ exists. By symmetry it is enough to consider $\partial_1u$. If $g$ were this derivative, then
$$
\int_{\mathbb{R}^2}g\varphi\,dx=-\int_{\mathbb{R}}\int_0^\infty\partial_1\varphi\,dx_1\,dx_2-\int_0^\infty\int_{\mathbb{R}}\partial_1\varphi\,dx_1\,dx_2=\int_{\mathbb{R}}\varphi(0,x_2)\,dx_2
$$
for all test functions $\varphi$. So $g=0$ almost everywhere outside the line $x_1=0$ by {prf:ref}`lem-fundamental-lemma-calculus-variations`, and the integral on the right is $0$ for all $\varphi$, which is false. A weak derivative of order $2$ can therefore exist when those of order $1$ do not, and for this reason {prf:ref}`def-weak-derivative-higher-order`
does not define the derivatives of higher order by iteration.
:::

## The spaces $W^{k,p}(\Omega)$

:::{prf:definition} Sobolev space of higher order
:label: def-sobolev-space-higher-order

Let $k\ge0$ and $1\le p\le\infty$. The *Sobolev space* $W^{k,p}(\Omega)$ is the vector space of all $u\in L^p(\Omega)$ that are $k$ times weakly differentiable on $\Omega$ with $\partial^\alpha u\in L^p(\Omega)$ for all $|\alpha|\le k$, with the norm
$$
\|u\|_{k,p}=\Bigl\|\Bigl(\sum_{|\alpha|\le k}|\partial^\alpha u|^2\Bigr)^{1/2}\Bigr\|_p.
$$
For $0\le j\le k$ we define a seminorm on $W^{k,p}(\Omega)$ by
$$
|u|_{j,p}=\Bigl\|\Bigl(\sum_{|\alpha|=j}|\partial^\alpha u|^2\Bigr)^{1/2}\Bigr\|_p.
$$
We write $H^k(\Omega)=W^{k,2}(\Omega)$. The norm of $H^k(\Omega)$ comes from the inner product $\langle u,v\rangle_{H^k}=\sum_{|\alpha|\le k}\int_\Omega\partial^\alpha u\,\partial^\alpha v\,dx$.
:::

So $W^{0,p}(\Omega)=L^p(\Omega)$, and $W^{1,p}(\Omega)$ is the space of {prf:ref}`def-sobolev-space` with the same norm, where $|u|_{1,p}=\|\nabla u\|_p$. For $u\in W^{k,p}(\Omega)$ and $|\alpha|=j\le k$ we have
$$
\|\partial^\alpha u\|_p\le|u|_{j,p}\le\sum_{|\beta|=j}\|\partial^\beta u\|_p\qquad\text{and}\qquad\max_{j\le k}|u|_{j,p}\le\|u\|_{k,p}\le\sum_{j\le k}|u|_{j,p}.
$$
Hence the norm is equivalent to $\sum_{|\alpha|\le k}\|\partial^\alpha u\|_p$. If $\Omega$ is a bounded Lipschitz domain, it is also equivalent to $\|u\|_p+|u|_{k,p}$ ({prf:ref}`thm-interpolation-lipschitz-domains`).

:::{prf:proposition} Reduction to lower order
:label: prop-sobolev-higher-order-recursion

Let $k\ge0$ and $1\le p\le\infty$. A function $u$ on $\Omega$ belongs to $W^{k+1,p}(\Omega)$ if and only if it belongs to $W^{1,p}(\Omega)$ and $\partial_iu\in W^{k,p}(\Omega)$ for $i=1,\dots,n$. In this case $\partial^\alpha(\partial_iu)=\partial^{\alpha+e_i}u$ for $|\alpha|\le k$, and
$$
\|\partial_iu\|_{k,p}\le\|u\|_{k+1,p}\le\|u\|_p+\sum_{i=1}^n\|\partial_iu\|_{k,p}.
$$
More generally, if $u\in W^{k,p}(\Omega)$ and $|\alpha|\le k$, then $\partial^\alpha u\in W^{k-|\alpha|,p}(\Omega)$ and $\|\partial^\alpha u\|_{k-|\alpha|,p}\le\|u\|_{k,p}$.
:::

:::{prf:proof}
Let $u\in W^{1,p}(\Omega)$. By {prf:ref}`prop-higher-weak-derivative-properties`(2) the function $\partial_iu$ has an $\alpha$-th weak derivative if and only if $u$ has an $(\alpha+e_i)$-th weak derivative, and then the two are equal. Every multi-index of order between $1$ and $k+1$ is of the form $\alpha+e_i$ with
$|\alpha|\le k$. This proves the equivalence. For $u\in W^{k,p}(\Omega)$ and $|\alpha|\le k$ the derivatives $\partial^\beta(\partial^\alpha u)=\partial^{\alpha+\beta}u$ with $|\beta|\le k-|\alpha|$ are among the derivatives of $u$ of order at most $k$, and different $\beta$ give different ones. So
$\|\partial^\alpha u\|_{k-|\alpha|,p}\le\|u\|_{k,p}$. The sum of the squares of the derivatives of $u$ of order at most $k+1$ is at most $|u|^2+\sum_i\sum_{|\alpha|\le k}|\partial^\alpha\partial_iu|^2$, and the square root of a sum is at most the sum of the square roots. This gives the remaining inequality.
:::

:::{prf:theorem} Completeness, separability, and reflexivity in higher order
:label: thm-sobolev-higher-order-banach

The Sobolev space $W^{k,p}(\Omega)$ is a Banach space for $1\le p\le\infty$, it is separable for $1\le p<\infty$, and it is reflexive for $1<p<\infty$. The space $H^k(\Omega)$ is a separable Hilbert space.
:::

:::{prf:proof}
Let $N$ be the number of multi-indices of order at most $k$. The space $L^p(\Omega;\mathbb{R}^N)$ is isomorphic to the space $L^p(\Omega\times\{1,\dots,N\})$ for the product of Lebesgue measure and counting measure, because all norms on $\mathbb{R}^N$ are equivalent. So it is a Banach space, separable for $p<\infty$, and
reflexive for $1<p<\infty$ ({prf:ref}`ex-reflexive-spaces`). The map $u\mapsto(\partial^\alpha u)_{|\alpha|\le k}$ is a linear isometry of $W^{k,p}(\Omega)$ onto a subspace of it. This subspace is closed: if $\partial^\alpha u_j\to g_\alpha$ in $L^p(\Omega)$ for all $|\alpha|\le k$, these sequences converge in $L^1(K)$ for every compact set
$K\subseteq\Omega$ by Hölder's inequality, so $g_\alpha=\partial^\alpha g_0$ by {prf:ref}`prop-higher-weak-derivative-properties`(5). Closed subspaces of Banach spaces are Banach spaces, subsets of separable metric spaces are separable ({prf:ref}`thm-separable-metric-spaces`), and closed subspaces of reflexive spaces are
reflexive ({prf:ref}`prop-reflexive-permanence`).
:::

:::{prf:proposition} Products with smooth functions
:label: prop-sobolev-smooth-multiplication

Let $1\le p\le\infty$, and let $\zeta\colon\Omega\to\mathbb{R}$ be an infinitely differentiable function such that $M=\max_{|\beta|\le k}\sup_\Omega|\partial^\beta\zeta|$ is finite. If $u\in W^{k,p}(\Omega)$, then $\zeta u\in W^{k,p}(\Omega)$ and
$$
\|\zeta u\|_{k,p}\le C\,M\,\|u\|_{k,p}
$$
with a constant $C$ that depends only on $n$ and $k$.
:::

:::{prf:proof}
By the Leibniz rule ({prf:ref}`prop-higher-weak-derivative-properties`(4)) the function $\zeta u$ is $k$ times weakly differentiable, and $\|\partial^\alpha(\zeta u)\|_p\le M\sum_{\beta\le\alpha}\binom\alpha\beta\|\partial^{\alpha-\beta}u\|_p\le2^kM\,\|u\|_{k,p}$ for $|\alpha|\le k$. We sum over $\alpha$.
:::

:::{prf:proposition} Change of variables
:label: prop-sobolev-change-of-variables

Let $k\ge1$ and $1\le p\le\infty$. Let $U$ and $V$ be non-empty open subsets of $\mathbb{R}^n$, and let $\Phi\colon U\to V$ be a bijection such that $\Phi$ and $\Phi^{-1}$ are $k$ times continuously differentiable and the partial derivatives of orders $1,\dots,k$ of their components are bounded. Then $u\mapsto u\circ\Phi$ is an
isomorphism of the Banach space $W^{k,p}(V)$ onto $W^{k,p}(U)$, and the derivatives of $u\circ\Phi$ of orders at most $k$ are given by the chain rule, with weak derivatives of $u$.
:::

:::{prf:proof}
By the change of variables formula for integrals ({prf:ref}`cor-change-of-variables-for-diffeomorphisms`) $\int_{\Phi^{-1}(A)}|f\circ\Phi|\,dx=\int_A|f|\,|\det D\Phi^{-1}|\,dy$ for every measurable set $A\subseteq V$ and every measurable function $f$ on $V$. The determinant is bounded, so there is a constant $c$ with $\|f\circ\Phi\|_{L^p(\Phi^{-1}(A))}\le c\,\|f\|_{L^p(A)}$ for all $f$ and $A$ and
$1\le p\le\infty$; for $p=\infty$ this holds because $\Phi^{-1}$ maps null sets to null sets.

For a $k$ times continuously differentiable function $u$ on $V$ and $|\alpha|\le k$ the chain rule gives
$$
\partial^\alpha(u\circ\Phi)=\sum_{|\beta|\le|\alpha|}P_{\alpha,\beta}\cdot(\partial^\beta u)\circ\Phi,
$$
where the functions $P_{\alpha,\beta}$ are polynomials in the partial derivatives of orders $1,\dots,k$ of the components of $\Phi$. So they are bounded and continuous, and they do not depend on $u$. We show that the formula holds for $u\in W^{k,p}(V)$ with weak derivatives. Let $K\subseteq U$ be compact. Then $\Phi(K)$ is compact, and
for small $\varepsilon$ the smooth functions $u_\varepsilon=\varrho_\varepsilon*u$ are defined on a neighbourhood of $\Phi(K)$. For $\varepsilon\to0$ we have $\partial^\beta u_\varepsilon=\varrho_\varepsilon*\partial^\beta u\to\partial^\beta u$ in $L^1(\Phi(K))$ for $|\beta|\le k$, by
{prf:ref}`prop-higher-weak-derivative-properties`(6) and by {prf:ref}`lem-mollification`(3), applied to the functions $\partial^\beta u$ on a compact neighbourhood of $\Phi(K)$ in $V$, extended by zero. So $(\partial^\beta u_\varepsilon)\circ\Phi\to(\partial^\beta u)\circ\Phi$ in $L^1(K)$, and the formula for $u$ follows from
{prf:ref}`prop-higher-weak-derivative-properties`(5), applied to the interior of $K$ for a sequence of such sets $K$ whose interiors exhaust $U$.

Hence $u\circ\Phi\in W^{k,p}(U)$, and $\|u\circ\Phi\|_{k,p}\le C\,\|u\|_{k,p}$ with a constant $C$ that does not depend on $u$. The same holds for $\Phi^{-1}$, so the map has a bounded inverse.
:::

## Boundary values zero

:::{prf:definition} Functions with boundary values zero, higher order
:label: def-sobolev-zero-higher-order

Let $1\le p<\infty$. The space $W^{k,p}_0(\Omega)$ is the closure of $C_c^\infty(\Omega)$ in $W^{k,p}(\Omega)$. We write $H^k_0(\Omega)=W^{k,2}_0(\Omega)$.
:::

For $k=1$ this is the space of {prf:ref}`def-sobolev-zero-boundary`, and $W^{0,p}_0(\Omega)=L^p(\Omega)$ by {prf:ref}`lem-mollification`(4). By definition $\|\cdot\|_{j,p}\le\|\cdot\|_{k,p}$ for $j\le k$, so $W^{k,p}_0(\Omega)\subseteq W^{j,p}_0(\Omega)$. Roughly, the functions in $W^{k,p}_0(\Omega)$ vanish on the boundary together with their derivatives of
orders less than $k$, by (2) in the following proposition.

:::{prf:proposition} Properties of $W^{k,p}_0(\Omega)$
:label: prop-sobolev-zero-higher-order

Let $1\le p<\infty$.

1. Let $u\in W^{k,p}_0(\Omega)$, and let $\overline v$ denote the extension of a function $v$ on $\Omega$ by zero to $\mathbb{R}^n$. Then $\overline u\in W^{k,p}(\mathbb{R}^n)$, and $\partial^\alpha\overline u=\overline{\partial^\alpha u}$ for $|\alpha|\le k$. In particular $\|\overline u\|_{k,p}=\|u\|_{k,p}$.
1. If $u\in W^{k,p}_0(\Omega)$ and $|\alpha|\le k$, then $\partial^\alpha u\in W^{k-|\alpha|,p}_0(\Omega)$.
1. If $u\in W^{k,p}(\Omega)$ vanishes almost everywhere outside a compact subset of $\Omega$, then $u\in W^{k,p}_0(\Omega)$. In particular $\zeta u\in W^{k,p}_0(\Omega)$ for all $u\in W^{k,p}(\Omega)$ and $\zeta\in C_c^\infty(\Omega)$.
1. $W^{k,p}_0(\mathbb{R}^n)=W^{k,p}(\mathbb{R}^n)$.

:::

:::{prf:proof}
(1) This is clear for test functions. Let $(\varphi_j)$ be a sequence of test functions on $\Omega$ that converges to $u$ in $W^{k,p}(\Omega)$. For $|\alpha|\le k$ the extensions of $\partial^\alpha\varphi_j$ by zero converge to $\overline{\partial^\alpha u}$ in $L^p(\mathbb{R}^n)$, so $\partial^\alpha\overline u=\overline{\partial^\alpha u}$ by
{prf:ref}`prop-higher-weak-derivative-properties`(5).

(2) If test functions $\varphi_j$ converge to $u$ in $W^{k,p}(\Omega)$, the test functions $\partial^\alpha\varphi_j$ converge to $\partial^\alpha u$ in $W^{k-|\alpha|,p}(\Omega)$ ({prf:ref}`prop-sobolev-higher-order-recursion`).

(3) Let $u$ vanish almost everywhere outside the compact set $K\subseteq\Omega$. Then so do its derivatives $\partial^\alpha u$ with $|\alpha|\le k$, by {prf:ref}`prop-higher-weak-derivative-properties`(1) for the open set $\Omega\setminus K$. By {prf:ref}`lem-smooth-partition-of-unity` there is a test function $\zeta$ on $\Omega$
that is equal to $1$ on a neighbourhood of $K$. For a test function $\varphi$ on $\mathbb{R}^n$ we have
$$
\int_{\mathbb{R}^n}\overline u\,\partial^\alpha\varphi\,dx=\int_\Omega u\,\partial^\alpha(\zeta\varphi)\,dx=(-1)^{|\alpha|}\int_\Omega\partial^\alpha u\;\zeta\varphi\,dx=(-1)^{|\alpha|}\int_{\mathbb{R}^n}\overline{\partial^\alpha u}\;\varphi\,dx.
$$
So $\overline u\in W^{k,p}(\mathbb{R}^n)$ with $\partial^\alpha\overline u=\overline{\partial^\alpha u}$. If $\varepsilon$ is less than the distance from $K$ to $\mathbb{R}^n\setminus\Omega$, the function $\varrho_\varepsilon*\overline u$ is a test function on $\Omega$, by {prf:ref}`lem-mollification`(1). For $\varepsilon\to0$ its derivatives
$\varrho_\varepsilon*\partial^\alpha\overline u$ converge to $\partial^\alpha\overline u$ in $L^p(\mathbb{R}^n)$ for $|\alpha|\le k$ ({prf:ref}`lem-mollification`(3) and {prf:ref}`prop-higher-weak-derivative-properties`(6)). Hence $u\in W^{k,p}_0(\Omega)$. For $u\in W^{k,p}(\Omega)$ and a test function $\zeta$ on $\Omega$ the
function $\zeta u$ belongs to $W^{k,p}(\Omega)$ by {prf:ref}`prop-sobolev-smooth-multiplication`, and it vanishes outside the support of $\zeta$.

(4) Let $u\in W^{k,p}(\mathbb{R}^n)$, let $\zeta$ be a test function on $\mathbb{R}^n$ with $0\le\zeta\le1$ and $\zeta(x)=1$ for $|x|\le1$, and let $\zeta_j(x)=\zeta(x/j)$ for $j\ge1$. By the Leibniz rule
$$
\partial^\alpha(\zeta_ju)-\zeta_j\,\partial^\alpha u=\sum_{0\ne\beta\le\alpha}\binom\alpha\beta\,\partial^\beta\zeta_j\;\partial^{\alpha-\beta}u\qquad(|\alpha|\le k),
$$
and $|\partial^\beta\zeta_j|\le j^{-|\beta|}\sup|\partial^\beta\zeta|$. So the right-hand side converges to $0$ in $L^p(\mathbb{R}^n)$, and $\zeta_j\,\partial^\alpha u\to\partial^\alpha u$ by dominated convergence. Hence $\zeta_ju\to u$ in $W^{k,p}(\mathbb{R}^n)$. The functions $\zeta_ju$ belong to the closed subspace $W^{k,p}_0(\mathbb{R}^n)$ by (3).
:::

:::{prf:corollary} Poincaré inequality of higher order
:label: cor-poincare-higher-order

Let $1\le p<\infty$, and let $\Omega$ lie between two parallel hyperplanes at distance $d>0$. There is a constant $C$ that depends only on $n$ and $k$ such that
$$
|u|_{j,p}\le C\,d^{k-j}\,|u|_{k,p}\qquad\text{for all }u\in W^{k,p}_0(\Omega)\text{ and }0\le j\le k.
$$
So $|u|_{k,p}$ is an equivalent norm on $W^{k,p}_0(\Omega)$.
:::

:::{prf:proof}
Let $j<k$ and $|\alpha|=j$. By {prf:ref}`prop-sobolev-zero-higher-order`(2) we have $\partial^\alpha u\in W^{k-j,p}_0(\Omega)\subseteq W^{1,p}_0(\Omega)$, so {prf:ref}`thm-poincare-inequality` gives $\|\partial^\alpha u\|_p\le d\,\|\nabla\partial^\alpha u\|_p\le d\,|u|_{j+1,p}$. We sum over the multi-indices $\alpha$ of order $j$ and get
$|u|_{j,p}\le N_j\,d\,|u|_{j+1,p}$, where $N_j$ is their number. The claim follows by applying this for $j,j+1,\dots,k-1$.
:::

:::{prf:example} Vanishing of the function alone
:label: ex-sobolev-zero-second-order

In general $W^{2,p}_0(\Omega)$ is smaller than $W^{2,p}(\Omega)\cap W^{1,p}_0(\Omega)$. Let $\Omega=(0,1)$, $1\le p<\infty$, and $u(x)=x(1-x)$. As $u$ is smooth with bounded derivatives, $u\in W^{2,p}(0,1)$. For $0<\varepsilon<\frac14$ let $u_\varepsilon=\max(u-\varepsilon,0)$. This function vanishes outside a compact subset of $(0,1)$. It is weakly
differentiable, and its derivative is equal to $u'$ where $u>\varepsilon$ and to $0$ elsewhere, by {prf:ref}`thm-sobolev-one-variable`(1). So $u_\varepsilon\in W^{1,p}_0(0,1)$ by {prf:ref}`prop-sobolev-zero-boundary`(2), and $u_\varepsilon\to u$ in $W^{1,p}(0,1)$ for $\varepsilon\to0$ by dominated convergence. Hence $u\in W^{1,p}_0(0,1)$.

But $u\notin W^{2,p}_0(0,1)$. Otherwise the extension of $u'$ by zero to $\mathbb{R}$ would belong to $W^{1,p}(\mathbb{R})$ by {prf:ref}`prop-sobolev-zero-higher-order`(1) and (2), so it would be equal almost everywhere to a continuous function ({prf:ref}`thm-sobolev-one-variable`(2)). This is not the case, because $u'(x)=1-2x$ tends to $1$ for $x\to0$.
:::

## Approximation by smooth functions

:::{prf:theorem} Meyers–Serrin theorem
:label: thm-meyers-serrin

Let $1\le p<\infty$ and $u\in W^{k,p}(\Omega)$. For every $\varepsilon>0$ there is an infinitely differentiable function $v$ on $\Omega$ with $v\in W^{k,p}(\Omega)$, $\|u-v\|_{k,p}\le\varepsilon$, and $u-v\in W^{k,p}_0(\Omega)$. In particular $C^\infty(\Omega)\cap W^{k,p}(\Omega)$ is dense in $W^{k,p}(\Omega)$.
:::

:::{prf:proof}
For $j\ge1$ let $\Omega_j$ be the set of the points $x\in\Omega$ with $|x|<j$ and $\operatorname{dist}(x,\mathbb{R}^n\setminus\Omega)>1/j$, and let $\Omega_0=\Omega_{-1}=\emptyset$. These sets are open, their closures are compact, $\overline{\Omega_j}\subseteq\Omega_{j+1}$, and their union is $\Omega$. Hence the compact sets $K_j=\overline{\Omega_j}\setminus\Omega_{j-1}$
with $j\ge1$ cover $\Omega$, and $K_j$ is contained in the open set $N_j=\Omega_{j+1}\setminus\overline{\Omega_{j-2}}$. By {prf:ref}`lem-smooth-partition-of-unity` there is a test function $\eta_j$ on $N_j$ with values in $[0,1]$ that is equal to $1$ on $K_j$. As $N_j\cap\Omega_i=\emptyset$ for $j\ge i+2$, only finitely many of the functions $\eta_j$ are not
identically zero on $\Omega_i$. So $\eta=\sum_j\eta_j$ is an infinitely differentiable function on $\Omega$ with $\eta\ge1$. The functions $\zeta_j=\eta_j/\eta$ are test functions on $N_j$ with $\sum_j\zeta_j=1$ on $\Omega$.

The function $\zeta_ju$ belongs to $W^{k,p}_0(N_j)$ ({prf:ref}`prop-sobolev-zero-higher-order`(3)). So there is a test function $v_j$ on $N_j$ with $\|\zeta_ju-v_j\|_{k,p}\le2^{-j}\varepsilon$. On every set $\Omega_i$ only finitely many of the functions $v_j$ do not vanish, so $v=\sum_jv_j$ is infinitely differentiable on $\Omega$. The functions
$\zeta_ju-v_j$ belong to $W^{k,p}_0(\Omega)$, and the sum of their norms is at most $\varepsilon$. As $W^{k,p}_0(\Omega)$ is complete, the series $\sum_j(\zeta_ju-v_j)$ converges in $W^{k,p}_0(\Omega)$ to a function $w$ with $\|w\|_{k,p}\le\varepsilon$. On $\Omega_i$ this is a finite sum with the value $u-v$. Hence $w=u-v$ almost everywhere, and $v=u-w\in W^{k,p}(\Omega)$.
:::

The function $v$ need not be bounded on $\Omega$ or extend continuously to the boundary. On bounded Lipschitz domains ({prf:ref}`def-lipschitz-domain`) one can approximate with functions that are smooth up to the boundary. For $k=1$ this is {prf:ref}`cor-density-smooth-functions-lipschitz`.

:::{prf:theorem} Density of functions smooth up to the boundary, higher order
:label: thm-density-smooth-lipschitz-higher-order

Let $\Omega$ be a bounded Lipschitz domain and $1\le p<\infty$. The restrictions to $\Omega$ of the test functions on $\mathbb{R}^n$ are dense in $W^{k,p}(\Omega)$.
:::

:::{prf:proof}
For $k=0$ this is {prf:ref}`lem-mollification`(4). Let $k\ge1$. The cylinders $C_1,\dots,C_m$ of finitely many Lipschitz charts of $\Omega$ cover $\partial\Omega$ ({prf:ref}`prop-lipschitz-domain-properties`(4)). Let $C_0=\Omega$. By {prf:ref}`lem-smooth-partition-of-unity` there are test functions $\zeta_i$ on $C_i$ for $0\le i\le m$ with $\sum_i\zeta_i=1$ on $\overline\Omega$. Let $u\in W^{k,p}(\Omega)$. Then
$\zeta_0u\in W^{k,p}_0(\Omega)$ by {prf:ref}`prop-sobolev-zero-higher-order`(3), so this function is a limit of test functions on $\Omega$. It remains to approximate $\zeta_iu$ for $1\le i\le m$. A composition with a rigid motion maps test functions to test functions, and it is an isomorphism between Sobolev spaces by
{prf:ref}`prop-sobolev-change-of-variables`. So we can assume that the rigid motion of the chart is the identity. This means that $\Omega\cap Z=\{x\in Z:x_n>\gamma(x')\}$, where $Z$ is the cylinder of the chart, $\gamma\colon\mathbb{R}^{n-1}\to\mathbb{R}$ is $K$-Lipschitz, and $x=(x',x_n)$. The function $\zeta_i$ vanishes outside a compact set $L\subseteq Z$.

Let $G=\{x\in\mathbb{R}^n:x_n>\gamma(x')\}$. Then $G\cap Z=\Omega\cap Z$. Let $w$ be the function on $G$ that is equal to $\zeta_iu$ on $G\cap Z$ and to $0$ elsewhere. As in the proof of {prf:ref}`prop-sobolev-zero-higher-order`(3), a test function on $Z$ that is equal to $1$ on a neighbourhood of $L$ shows that $w\in W^{k,p}(G)$. For $\delta>0$ let
$w_\delta(x)=w(x+\delta e_n)$. This function belongs to $W^{k,p}(G_\delta)$ for $G_\delta=\{x:x_n>\gamma(x')-\delta\}$. We have $\partial^\alpha w_\delta\to\partial^\alpha w$ in $L^p(G)$ for $\delta\to0$ and $|\alpha|\le k$, because $f(\cdot+\delta e_n)\to f$ in $L^p(\mathbb{R}^n)$ for every $f\in L^p(\mathbb{R}^n)$. This is clear for test functions, and these are dense by {prf:ref}`lem-mollification`(4).

Now fix $\delta$, and let $c=\delta/(1+K)$. If $x\in\overline G$ and $|z|<c$, then
$$
x_n-z_n\ge\gamma(x')-|z|\ge\gamma(x'-z')-(K+1)|z|>\gamma(x'-z')-\delta,
$$
so $x-z\in G_\delta$. Hence for $\varepsilon<c/2$ the function $\varrho_\varepsilon*w_\delta$ is defined and infinitely differentiable on the open set $N$ of the points whose distance from $G$ is less than $c/2$. For $\varepsilon\to0$ its derivatives $\varrho_\varepsilon*\partial^\alpha w_\delta$ converge to $\partial^\alpha w_\delta$ in $L^p(G)$ for $|\alpha|\le k$, as we see from
{prf:ref}`lem-mollification`(3) for the extension of $\partial^\alpha w_\delta$ by zero. The function $\varrho_\varepsilon*w_\delta$ vanishes at the points whose distance from $L$ is greater than $\delta+\varepsilon$. For small $\delta$ and $\varepsilon$ the other points form a compact subset $L'$ of $Z$. Let $\theta$ be a test function on $N\cap Z$ that is equal to $1$ on the compact set $\overline G\cap L'$. Then
$\psi=\theta\cdot(\varrho_\varepsilon*w_\delta)$ is a test function on $\mathbb{R}^n$ that vanishes outside $Z$ and is equal to $\varrho_\varepsilon*w_\delta$ on $G$. So if we choose first $\delta$ and then $\varepsilon$ small enough, $\psi$ is as close to $w$ in $W^{k,p}(G)$ as we like. As $\psi$ and $\zeta_iu$ vanish on $\Omega\setminus Z$, and $\Omega\cap Z=G\cap Z$, the norm of $\psi-\zeta_iu$ in $W^{k,p}(\Omega)$ is
at most the norm of $\psi-w$ in $W^{k,p}(G)$.
:::

For $p=\infty$ smooth functions are not dense.

:::{prf:proposition} The case $p=\infty$
:label: prop-sobolev-infinity-not-separable

The Banach space $W^{k,\infty}(\Omega)$ is not separable, and the functions in $W^{k,\infty}(\Omega)$ that are $k$ times continuously differentiable on $\Omega$ are not dense in it.
:::

:::{prf:proof}
After a translation we can assume that $\Omega$ contains the cube $Q=[-r,r]^n$ for some $r>0$. Let $\zeta$ be a test function on $\Omega$ that is equal to $1$ on $Q$ ({prf:ref}`lem-smooth-partition-of-unity`). For $|t|<r$ let $f_t(x)=(x_1-t)^k/k!$ if $x_1>t$, and $f_t(x)=0$ if $x_1\le t$. This function is $k-1$ times continuously differentiable if $k\ge1$, and its derivatives of orders less than $k$
are $\partial_1^jf_t(x)=(x_1-t)^{k-j}/(k-j)!$ for $x_1>t$ and $0$ otherwise. Let $\chi_t(x)=1$ for $x_1>t$ and $\chi_t(x)=0$ for $x_1\le t$. For $k=0$ we have $f_t=\chi_t$. For $k\ge1$ we integrate by parts in $x_1$ on the half-line $x_1>t$ and see that $\partial_1^{k-1}f_t$ is weakly differentiable, that $\partial_1^kf_t=\chi_t$, and that the other weak derivatives of order $k$ vanish. On a bounded neighbourhood
of the support of $\zeta$ all these functions are bounded. So $u_t=\zeta f_t$ belongs to $W^{k,\infty}(\Omega)$, and $\partial_1^ku_t=\chi_t$ on the interior of $Q$.

If $s<t$, then $\partial_1^k(u_s-u_t)=1$ on the set of the points $x$ in the interior of $Q$ with $s<x_1<t$, which has positive measure. Hence $\|u_s-u_t\|_{k,\infty}\ge1$. The open balls of radius $\frac12$ with the centres $u_t$ are pairwise disjoint. There are uncountably many of them, so $W^{k,\infty}(\Omega)$ is not separable.

Let $v\in W^{k,\infty}(\Omega)$ be $k$ times continuously differentiable, and let $c=\partial_1^kv(0)$. Near $0$ the function $\partial_1^kv$ is close to $c$, and $\partial_1^ku_0$ takes the values $0$ and $1$ on sets of positive measure in every neighbourhood of $0$. So $\|u_0-v\|_{k,\infty}\ge\max(|c|,|1-c|)\ge\frac12$.
:::

% history

Weak derivatives of higher order and the spaces $W^{k,p}(\Omega)$ are treated here as in the book
of Gilbarg and Trudinger, who follow the custom of naming the spaces after Sobolev, although
various notions of spaces of weakly differentiable functions were used before his work
{cite:p}`GilbargTrudinger2001`. Brezis defines the spaces by induction on the order, through the
first derivatives, and remarks that the definition with multi-indices is equivalent; he also
points out the difference between $W^{m,p}_0(\Omega)$ and $W^{m,p}(\Omega)\cap W^{1,p}_0(\Omega)$
{cite:p}`Brezis2011`. The lecture notes of Hunter prove the density of the test functions in
$W^{k,p}(\mathbb{R}^n)$ with mollifiers and cut-off functions, as is done here
{cite:p}`Hunter2014`.

Deny and Lions proved in 1954 that, among the distributions on a connected open set whose first
derivatives belong to $L^p$, the infinitely differentiable functions are dense for the seminorm
given by the first derivatives. No regularity of the open set is assumed, and their proof uses a
partition of unity in which each function meets only its two neighbours and a regularisation of
each piece {cite:p}`DenyLions1954`. The density of the smooth functions in $W^{k,p}(\Omega)$ is
attributed to Meyers and Serrin by Gilbarg and Trudinger, whose proof is of the same kind
{cite:p}`GilbargTrudinger2001`. Behzadan and Holst collected the properties of $W^{k,p}(\Omega)$
on arbitrary open sets, among them extension by zero, products with smooth functions, and changes
of variables, in a study of Sobolev spaces on compact manifolds {cite:p}`BehzadanHolst2022`.

% formalisation-note

The definitions and most of the results of this page are formalised in Tau Ceti, in the folder `TauCeti/Analysis/Sobolev`, by the Tau Ceti contributors. Weak derivatives of higher order are in `WeakDeriv/Iterated.lean`, and the density theorem for Lipschitz domains is in `LipschitzDomain/Wkp/Density.lean`. The other files are in the folder `Wkp`: the space $W^{k,p}(\Omega)$
is in `Basic.lean`, the space $W^{k,p}_0(\Omega)$ in `Zero.lean`, extension by zero in `Extension.lean`, changes of variables in `ChangeOfVariables.lean`, the Meyers–Serrin theorem in `MeyersSerrin.lean`, and the case $p=\infty$ in `Nonseparable.lean`. There the weak derivatives of order $j$ of a function are the values of one weak derivative
whose values are $j$-linear forms, all derivatives of lower order are part of the definition, and the norm of $W^{k,p}(\Omega)$ is an equivalent one.
