(sec-distributions)=
# Distributions

A distribution on an open subset of $\mathbb{R}^n$ is a continuous linear functional on the space of the test functions. Every locally integrable function $f$ defines a distribution, the functional $\varphi\mapsto\int f\varphi\,dx$, and so does every measure that is finite on the compact sets. Integration by parts moves derivatives from $f$ to the test function. In this way every distribution has derivatives of all orders, and these are again distributions.

For example, let $H$ be the function on $\mathbb{R}$ with $H(x)=1$ for $x>0$ and $H(x)=0$ for $x\le0$. For every test function $\varphi$ we have $-\int H\varphi'\,dx=\varphi(0)$. So the derivative of $H$ is the functional $\delta(\varphi)=\varphi(0)$, which is a measure, but not a function. The next derivative $\delta'(\varphi)=-\varphi'(0)$ is not even a measure.

This page contains the following statements.

* {prf:ref}`def-distribution`: distributions, their order, and the topology of the space $\mathcal{D}'(\Omega)$.
* {prf:ref}`thm-distribution-seminorms`: estimates by norms, and distributions of finite order.
* {prf:ref}`prop-real-complex-distributions`: real and complex distributions.
* {prf:ref}`thm-locally-integrable-distributions`: locally integrable functions as distributions.
* {prf:ref}`ex-dirac-distribution`: values and derivatives at a point, and a distribution of infinite order.
* {prf:ref}`thm-distributions-order-zero`: distributions of order $0$ and measures.
* {prf:ref}`def-operations-distributions`: derivatives, and products with smooth functions.
* {prf:ref}`prop-operations-distributions`: the Leibniz rule, continuity, and weak derivatives.
* {prf:ref}`ex-derivatives-distributions`: functions with jumps, and products with $\delta$ and $\delta'$.
* {prf:ref}`thm-sequences-distributions`: uniform estimates for families of distributions, and limits of sequences.
* {prf:ref}`thm-vanishing-derivatives-distributions`: distributions whose first derivatives are $0$.
* {prf:ref}`prop-distributions-interval`: linear equations of first order, primitives, and monotone functions on an interval.

**Conventions.** The conventions of [](#sec-test-functions) are in force. So $\Omega\subseteq\mathbb{R}^n$ is open, $\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$, functions have values in $\mathbb{F}$, and $\|\varphi\|_{C^N}$ is the maximum of the numbers $\sup|\partial^\alpha\varphi|$ with $|\alpha|\le N$. The letters $k$ and $N$ denote integers that are at least $0$. Integrals without a measure and null sets refer to Lebesgue measure. A measurable function on $\Omega$ is locally integrable if it is integrable on every compact subset of $\Omega$. Weak derivatives are defined on [](#sec-sobolev-spaces-higher-order) for real functions, and for complex functions we use the same definition.

## Definition and estimates

:::{prf:definition} Distributions
:label: def-distribution

A *distribution* on $\Omega$ is a continuous linear functional $u\colon\mathcal{D}(\Omega)\to\mathbb{F}$. The vector space of the distributions on $\Omega$ is $\mathcal{D}'(\Omega)$. It has the topology of uniform convergence on the bounded subsets of $\mathcal{D}(\Omega)$, so it is the strong dual of $\mathcal{D}(\Omega)$.

A distribution $u$ has *order at most* $k$ if for every compact set $K\subseteq\Omega$ there is a number $C$ with $|u(\varphi)|\le C\,\|\varphi\|_{C^k}$ for all $\varphi\in\mathcal{D}_K$. The *order* of $u$ is the least such $k$, and it is $\infty$ if there is no such $k$.
:::

Bounded sets are described in {prf:ref}`thm-topology-test-functions`(3). As $\mathcal{D}(\Omega)$ is a Montel space, the topology of $\mathcal{D}'(\Omega)$ is also the topology of uniform convergence on the compact subsets of $\mathcal{D}(\Omega)$ ({prf:ref}`prop-montel-compact-convergence`). A sequence of distributions converges in this topology if and only if it converges at every test function ({prf:ref}`thm-sequences-distributions`).

:::{prf:theorem} Estimates and extension
:label: thm-distribution-seminorms

1. For a linear functional $u\colon\mathcal{D}(\Omega)\to\mathbb{F}$ the following are equivalent:
   1. $u$ is a distribution;
   1. $u(\varphi_j)\to0$ for every sequence $(\varphi_j)$ that converges to $0$ in $\mathcal{D}(\Omega)$;
   1. for every compact set $K\subseteq\Omega$ there are $N$ and $C$ with $|u(\varphi)|\le C\,\|\varphi\|_{C^N}$ for all $\varphi\in\mathcal{D}_K$.
1. A distribution $u$ on $\Omega$ has order at most $k$ if and only if it is the restriction of a continuous linear functional on $\mathcal{D}^k(\Omega)$. This functional is unique.

:::

:::{prf:proof}
(1) This is {prf:ref}`thm-continuity-test-functions`(4) for $G=\mathbb{F}$, because by {prf:ref}`thm-topology-test-functions`(4) a sequence converges to $0$ in $\mathcal{D}(\Omega)$ if and only if it converges to $0$ in one of the spaces $\mathcal{D}_K$.

(2) A continuous linear functional on $\mathcal{D}^k(\Omega)$ satisfies the estimate with $\|\cdot\|_{C^k}$ on every $\mathcal{D}^k_K$ by {prf:ref}`thm-continuity-test-functions`(4). So its restriction to $\mathcal{D}(\Omega)$ is a distribution of order at most $k$, and it is determined by the restriction, because $\mathcal{D}(\Omega)$ is dense in $\mathcal{D}^k(\Omega)$ ({prf:ref}`thm-regularisation-test-functions`).

Conversely, let $u$ have order at most $k$. Let $K\subseteq\Omega$ be compact, and let $\varepsilon_0>0$ be such that $L=\{x:\operatorname{dist}(x,K)\le\varepsilon_0\}\subseteq\Omega$. There is $C$ with $|u(\psi)|\le C\,\|\psi\|_{C^k}$ for $\psi\in\mathcal{D}_L$. Let $\varphi\in\mathcal{D}^k_K$. By {prf:ref}`thm-regularisation-test-functions` the functions $\varrho_\varepsilon*\varphi$ with $0<\varepsilon\le\varepsilon_0$ belong to $\mathcal{D}_L$ and converge to $\varphi$ for the norm $\|\cdot\|_{C^k}$. Hence the limit $\tilde u(\varphi)=\lim_{\varepsilon\to0}u(\varrho_\varepsilon*\varphi)$ exists, and $|\tilde u(\varphi)|\le C\,\|\varphi\|_{C^k}$. The functional $\tilde u$ is linear on $\mathcal{D}^k(\Omega)$. By these estimates it is continuous, and it extends $u$, because $u$ is continuous.
:::

:::{prf:proposition} Real and complex distributions
:label: prop-real-complex-distributions

Let $\mathcal{D}(\Omega;\mathbb{R})$ and $\mathcal{D}(\Omega;\mathbb{C})$ be the spaces of the real-valued and of the complex-valued test functions on $\Omega$.

1. For every continuous $\mathbb{R}$-linear map $v\colon\mathcal{D}(\Omega;\mathbb{R})\to\mathbb{C}$ there is exactly one distribution $u\colon\mathcal{D}(\Omega;\mathbb{C})\to\mathbb{C}$ that extends $v$, namely
   $$
   u(\varphi)=v(\operatorname{Re}\varphi)+i\,v(\operatorname{Im}\varphi).
   $$
   Every distribution on $\mathcal{D}(\Omega;\mathbb{C})$ is obtained in this way.
1. For every distribution $u$ on $\mathcal{D}(\Omega;\mathbb{C})$ there are unique distributions $u_1$ and $u_2$ on $\mathcal{D}(\Omega;\mathbb{C})$ with $u=u_1+iu_2$ that have real values on $\mathcal{D}(\Omega;\mathbb{R})$. The distribution $u$ has order at most $k$ if and only if $u_1$ and $u_2$ have order at most $k$.

:::

:::{prf:proof}
We have $\|\operatorname{Re}\varphi\|_{C^N}\le\|\varphi\|_{C^N}\le\|\operatorname{Re}\varphi\|_{C^N}+\|\operatorname{Im}\varphi\|_{C^N}$, and $\|\operatorname{Im}\varphi\|_{C^N}\le\|\varphi\|_{C^N}$.

(1) A complex linear functional $u$ that extends $v$ is given by the formula. Conversely, the formula defines an $\mathbb{R}$-linear map with $u(i\varphi)=-v(\operatorname{Im}\varphi)+i\,v(\operatorname{Re}\varphi)=i\,u(\varphi)$. By {prf:ref}`thm-continuity-test-functions`(4) for the real vector space $\mathbb{C}$ the map $v$ satisfies $|v(\psi)|\le C\,\|\psi\|_{C^N}$ on the real-valued functions in $\mathcal{D}_K$, and therefore $|u(\varphi)|\le2C\,\|\varphi\|_{C^N}$ on $\mathcal{D}_K$. So $u$ is a distribution. The restriction of a distribution on $\mathcal{D}(\Omega;\mathbb{C})$ to the real-valued test functions satisfies the same estimates, so it is continuous.

(2) Let $v$ be the restriction of $u$ to $\mathcal{D}(\Omega;\mathbb{R})$. The distributions $u_1$ and $u_2$ must extend $\operatorname{Re}v$ and $\operatorname{Im}v$. By (1) there is exactly one such pair. The estimates in the proof of (1) hold with the same $N$, and this shows the last claim.
:::

So for $\mathbb{F}=\mathbb{C}$ a distribution is determined by its values at the real-valued test functions, and these may be arbitrary complex numbers. The pairing $u(\varphi)$ is linear in $\varphi$, and it does not involve a complex conjugation.

## Functions and measures as distributions

:::{prf:theorem} Locally integrable functions as distributions
:label: thm-locally-integrable-distributions

For a locally integrable function $f$ on $\Omega$ let
$$
u_f(\varphi)=\int_\Omega f\varphi\,dx\qquad(\varphi\in\mathcal{D}(\Omega)).
$$

1. The functional $u_f$ is a distribution of order $0$ on $\Omega$.
1. Two locally integrable functions $f$ and $g$ on $\Omega$ satisfy $u_f=u_g$ if and only if $f=g$ almost everywhere.
1. Let $f$ and $f_1,f_2,\dots$ be locally integrable functions on $\Omega$ with $\int_K|f_j-f|\,dx\to0$ for every compact set $K\subseteq\Omega$. Then $u_{f_j}\to u_f$ in $\mathcal{D}'(\Omega)$.

:::

:::{prf:proof}
(1) For $\varphi\in\mathcal{D}_K$ we have $|u_f(\varphi)|\le\|\varphi\|_{C^0}\int_K|f|\,dx$.

(2) Let $u_f=u_g$. By {prf:ref}`lem-fundamental-lemma-calculus-variations`, for the real and the imaginary part of $f-g$ and real-valued test functions, $f=g$ almost everywhere. The converse is clear.

(3) Let $B$ be a bounded subset of $\mathcal{D}(\Omega)$. By {prf:ref}`thm-topology-test-functions`(3) there are a compact set $K\subseteq\Omega$ and a number $M$ with $B\subseteq\mathcal{D}_K$ and $\|\varphi\|_{C^0}\le M$ for $\varphi\in B$. So $|u_{f_j}(\varphi)-u_f(\varphi)|\le M\int_K|f_j-f|\,dx$ for $\varphi\in B$, and the right-hand side tends to $0$.
:::

By (2) we can identify $f$ with the distribution $u_f$. We say that a distribution $u$ *is a function* $f$, or that it is smooth, continuous, or constant, if $u=u_f$ for a function $f$ of this kind.

:::{prf:example} Values and derivatives at a point
:label: ex-dirac-distribution

Let $a\in\Omega$.

1. The *Dirac distribution* $\delta_a(\varphi)=\varphi(a)$ has order $0$. It is not a locally integrable function. For if $\delta_a=u_f$, then $\int f\varphi\,dx=0$ for all test functions $\varphi$ on $\Omega\setminus\{a\}$, so $f=0$ almost everywhere by {prf:ref}`thm-locally-integrable-distributions`(2). But then $\varphi(a)=0$ for all $\varphi\in\mathcal{D}(\Omega)$, which is false.
1. For a multi-index $\alpha$ the distribution $\varphi\mapsto\partial^\alpha\varphi(a)$ has order $|\alpha|$. The order is at most $|\alpha|$. To see that it is not smaller, let $\psi$ be a test function on $\mathbb{R}^n$ that is equal to $x^\alpha/\alpha!$ in a neighbourhood of $0$. For small $\varepsilon>0$ let $\varphi_\varepsilon(x)=\varepsilon^{|\alpha|}\,\psi((x-a)/\varepsilon)$. These functions belong to one space $\mathcal{D}_K$ with $K\subseteq\Omega$, and $\partial^\alpha\varphi_\varepsilon(a)=1$. But for $k<|\alpha|$ and $\varepsilon\le1$ we have $\|\varphi_\varepsilon\|_{C^k}\le\varepsilon^{|\alpha|-k}\,\|\psi\|_{C^k}$, and this tends to $0$ with $\varepsilon$.
1. Let $\Omega=(0,\infty)\subset\mathbb{R}$. The formula $u(\varphi)=\sum_{j=1}^\infty\varphi^{(j)}(1/j)$ defines a distribution on $\Omega$, because a compact subset of $\Omega$ contains only finitely many of the points $1/j$. Its order is infinite. For given $k$ we consider test functions with support in a small neighbourhood of $1/(k+1)$, on which $u(\varphi)=\varphi^{(k+1)}(1/(k+1))$, and (2) shows that the order of $u$ is not at most $k$.

:::

:::{prf:theorem} Distributions of order zero and measures
:label: thm-distributions-order-zero

Let $\mathcal{M}_+(\Omega)$ be the set of the Borel measures on $\Omega$ that are finite on the compact subsets of $\Omega$. For $\mu\in\mathcal{M}_+(\Omega)$ let $u_\mu(\varphi)=\int_\Omega\varphi\,d\mu$.

1. For $\mu\in\mathcal{M}_+(\Omega)$ the functional $u_\mu$ is a distribution of order $0$, and $\mu$ is determined by $u_\mu$.
1. Let $\mathbb{F}=\mathbb{R}$. A distribution $u$ on $\Omega$ has order $0$ if and only if $u=u_\mu-u_\nu$ with $\mu,\nu\in\mathcal{M}_+(\Omega)$.
1. Let $\mathbb{F}=\mathbb{C}$. A distribution $u$ on $\Omega$ has order $0$ if and only if $u=u_{\mu_1}-u_{\mu_2}+i\,(u_{\mu_3}-u_{\mu_4})$ with $\mu_1,\dots,\mu_4\in\mathcal{M}_+(\Omega)$.

:::

:::{prf:proof}
(1) For $\varphi\in\mathcal{D}_K$ we have $|u_\mu(\varphi)|\le\mu(K)\,\|\varphi\|_{C^0}$. The same formula defines a continuous linear functional on $\mathcal{D}^0(\Omega)=C_c(\Omega)$. Let $u_\mu=u_\nu$ with $\nu\in\mathcal{M}_+(\Omega)$. Since $\mathcal{D}(\Omega)$ is dense in $\mathcal{D}^0(\Omega)$ ({prf:ref}`thm-regularisation-test-functions`), $\int f\,d\mu=\int f\,d\nu$ for all $f\in C_c(\Omega)$. The space $\Omega$ has a countable base, so $\mu=\nu$ by {prf:ref}`cor-regular-measure-same-integrals`.

(2) By (1) the condition is sufficient. Let $u$ have order $0$. By {prf:ref}`thm-distribution-seminorms`(2) it extends to a continuous linear functional on $C_c(\Omega)$, which we also denote by $u$. For $f\in C_c(\Omega)$ with $f\ge0$ let
$$
I(f)=\sup\{u(g):g\in C_c(\Omega),\ 0\le g\le f\}.
$$
This number is finite, because all these functions $g$ have their support in $K=\operatorname{supp}f$ and satisfy $|u(g)|\le C_K\,\|f\|_{C^0}$. We have $I(f)\ge0$, $I(f)\ge u(f)$, and $I(cf)=c\,I(f)$ for $c\ge0$. Let $f_1,f_2\in C_c(\Omega)$ be nonnegative. Clearly $I(f_1+f_2)\ge I(f_1)+I(f_2)$. If $0\le g\le f_1+f_2$, let $g_1=\min(g,f_1)$ and $g_2=g-g_1$. Then $0\le g_1\le f_1$ and $0\le g_2\le f_2$, so $u(g)=u(g_1)+u(g_2)\le I(f_1)+I(f_2)$. Hence $I$ is additive on the nonnegative functions. If $f=f_1-f_2=h_1-h_2$ with nonnegative $f_i,h_i\in C_c(\Omega)$, then $f_1+h_2=h_1+f_2$, and so $I(f_1)-I(f_2)=I(h_1)-I(h_2)$. Therefore $I(f)=I(f_1)-I(f_2)$ is a well-defined linear functional on $C_c(\Omega)$. The functionals $I$ and $I-u$ are positive. By {prf:ref}`thm-riesz-markov-kakutani` there are regular Borel measures $\mu$ and $\nu$ on $\Omega$ with $I(f)=\int f\,d\mu$ and $I(f)-u(f)=\int f\,d\nu$ for all $f\in C_c(\Omega)$. They are finite on the compact sets, and $u=u_\mu-u_\nu$.

(3) This follows from (2) and {prf:ref}`prop-real-complex-distributions`(2).
:::

## Derivatives and products

:::{prf:definition} Derivatives and products of distributions
:label: def-operations-distributions

Let $u\in\mathcal{D}'(\Omega)$, let $\alpha$ be a multi-index, and let $a\colon\Omega\to\mathbb{F}$ be smooth. The *derivative* $\partial^\alpha u$ and the *product* $au$ are the distributions on $\Omega$ with
$$
(\partial^\alpha u)(\varphi)=(-1)^{|\alpha|}\,u(\partial^\alpha\varphi),\qquad(au)(\varphi)=u(a\varphi)\qquad(\varphi\in\mathcal{D}(\Omega)).
$$
:::

These functionals are continuous by {prf:ref}`prop-operations-test-functions`(3) and (4). In dimension one we write $u'$, $u''$, and $u^{(k)}$ for the derivatives.

:::{prf:proposition} Rules for derivatives and products
:label: prop-operations-distributions

Let $u\in\mathcal{D}'(\Omega)$, let $\alpha$ and $\beta$ be multi-indices, and let $a,b\colon\Omega\to\mathbb{F}$ be smooth.

1. We have $\partial^\alpha(\partial^\beta u)=\partial^{\alpha+\beta}u$ and $a(bu)=(ab)u$. If $u$ has order at most $k$, then $\partial^\alpha u$ has order at most $k+|\alpha|$, and $au$ has order at most $k$.
1. The maps $u\mapsto\partial^\alpha u$ and $u\mapsto au$ are continuous linear maps of $\mathcal{D}'(\Omega)$ into itself.
1. (Leibniz rule) We have
   $$
   \partial^\alpha(au)=\sum_{\beta\le\alpha}\binom\alpha\beta\,\partial^\beta a\;\partial^{\alpha-\beta}u.
   $$
1. Let $f$ and $g$ be locally integrable functions on $\Omega$. Then $\partial^\alpha u_f=u_g$ if and only if $g$ is the $\alpha$-th weak derivative of $f$ on $\Omega$. In particular $\partial^\alpha u_f=u_{\partial^\alpha f}$ if $f$ is of class $C^{|\alpha|}$. Moreover $a\,u_f=u_{af}$.

:::

:::{prf:proof}
(1) The first claims hold because partial derivatives of test functions commute and because $a(b\varphi)=(ab)\varphi$. The others follow from $\|\partial^\alpha\varphi\|_{C^k}\le\|\varphi\|_{C^{k+|\alpha|}}$ and from $\|a\varphi\|_{C^k}\le C\,\|\varphi\|_{C^k}$ for $\varphi\in\mathcal{D}_K$, where $C$ depends on $a$, $K$, and $k$.

(2) Let $B\subseteq\mathcal{D}(\Omega)$ be bounded. The sets $\partial^\alpha B$ and $aB$ are bounded, because they are images of $B$ under continuous linear maps ({prf:ref}`prop-tvs-bounded-sets`(4)). As $\sup_{\varphi\in B}|(\partial^\alpha u)(\varphi)|=\sup_{\psi\in\partial^\alpha B}|u(\psi)|$, and similarly for $au$, the claim follows from {prf:ref}`prop-s-topology`(1).

(3) For $\alpha=e_i$ we have $a\,\partial_i\varphi=\partial_i(a\varphi)-(\partial_ia)\varphi$, and hence $-u(a\,\partial_i\varphi)=(\partial_iu)(a\varphi)+u((\partial_ia)\varphi)$, that is, $\partial_i(au)=a\,\partial_iu+(\partial_ia)u$. The general formula follows from this one by induction on $|\alpha|$, exactly as for smooth functions.

(4) By {prf:ref}`thm-locally-integrable-distributions` the equation $\partial^\alpha u_f=u_g$ means that $(-1)^{|\alpha|}\int f\,\partial^\alpha\varphi\,dx=\int g\varphi\,dx$ for all test functions $\varphi$. This is the definition of the weak derivative, and real-valued test functions suffice by {prf:ref}`prop-real-complex-distributions`(1). The second claim follows from {prf:ref}`prop-higher-weak-derivative-properties`(3), and the third is clear.
:::

:::{prf:example} Jumps, and products with $\delta$
:label: ex-derivatives-distributions

Let $\Omega=\mathbb{R}$, and let $\delta=\delta_0$.

1. Let $a\in\mathbb{R}$, and let $f$ be a function that is continuously differentiable on $\mathbb{R}\setminus\{a\}$, such that $f'$ is integrable on every bounded subset of $\mathbb{R}\setminus\{a\}$. Then the one-sided limits $f(a+)$ and $f(a-)$ exist, and
   $$
   (u_f)'=u_{f'}+\bigl(f(a+)-f(a-)\bigr)\,\delta_a.
   $$
   In fact integration by parts on $(-\infty,a)$ and on $(a,\infty)$ gives $-\int f\varphi'\,dx=\int f'\varphi\,dx-f(a-)\varphi(a)+f(a+)\varphi(a)$. So the function $H$ of the introduction has the derivative $\delta$. The function $|x|$ has the derivative $\operatorname{sgn}(x)$, and its second derivative is $2\delta$.
1. For a smooth function $a$ on $\mathbb{R}$ we have
   $$
   a\,\delta=a(0)\,\delta,\qquad a\,\delta'=a(0)\,\delta'-a'(0)\,\delta,
   $$
   because $\delta(a\varphi)=a(0)\varphi(0)$ and $\delta'(a\varphi)=-(a\varphi)'(0)=-a(0)\varphi'(0)-a'(0)\varphi(0)$. In particular $x\,\delta=0$ and $x\,\delta'=-\delta$.

:::

## Sequences of distributions

:::{prf:theorem} Families and sequences of distributions
:label: thm-sequences-distributions

1. Let $\mathcal{A}\subseteq\mathcal{D}'(\Omega)$ be a set of distributions with $\sup_{u\in\mathcal{A}}|u(\varphi)|<\infty$ for every $\varphi\in\mathcal{D}(\Omega)$. For every compact set $K\subseteq\Omega$ there are $N$ and $C$ such that $|u(\varphi)|\le C\,\|\varphi\|_{C^N}$ for all $u\in\mathcal{A}$ and all $\varphi\in\mathcal{D}_K$.
1. Let $(u_j)$ be a sequence in $\mathcal{D}'(\Omega)$ such that the limit $u(\varphi)=\lim_{j\to\infty}u_j(\varphi)$ exists for every $\varphi\in\mathcal{D}(\Omega)$. Then $u$ is a distribution, and $u_j\to u$ in $\mathcal{D}'(\Omega)$. Moreover $\partial^\alpha u_j\to\partial^\alpha u$ for every multi-index $\alpha$, and $au_j\to au$ for every smooth function $a$ on $\Omega$.
1. If $u_j\to u$ in $\mathcal{D}'(\Omega)$ and $\varphi_j\to\varphi$ in $\mathcal{D}(\Omega)$, then $u_j(\varphi_j)\to u(\varphi)$.

:::

:::{prf:proof}
(1) The space $\mathcal{D}_K$ is a Fréchet space ({prf:ref}`prop-functions-supported-in-compact`), so it is barrelled ({prf:ref}`thm-baire-barrelled`). By {prf:ref}`thm-barrelled-banach-steinhaus` the restrictions of the members of $\mathcal{A}$ to $\mathcal{D}_K$ are equicontinuous. So there are $N$ and $r>0$ such that $|u(\varphi)|\le1$ for all $u\in\mathcal{A}$ and all $\varphi\in\mathcal{D}_K$ with $\|\varphi\|_{C^N}\le r$, and we can take $C=1/r$.

(2) The functional $u$ is linear. A convergent sequence of numbers is bounded, so (1) applies to the set of all $u_j$, and in the limit $|u(\varphi)|\le C\,\|\varphi\|_{C^N}$ for $\varphi\in\mathcal{D}_K$. Hence $u$ is a distribution. Let $B\subseteq\mathcal{D}(\Omega)$ be bounded, and let $\varepsilon>0$. By {prf:ref}`thm-topology-test-functions`(3) $B$ is a bounded subset of some $\mathcal{D}_K$. Let $N$ and $C$ be as in (1) for this $K$. By {prf:ref}`thm-bounded-sets-smooth-functions`(3) the closure of $B$ in $\mathcal{D}_K$ is compact. So there are $\psi_1,\dots,\psi_r\in\mathcal{D}_K$ such that every $\varphi\in B$ satisfies $C\,\|\varphi-\psi_i\|_{C^N}\le\varepsilon$ for some $i$. For large $j$ we have $|u_j(\psi_i)-u(\psi_i)|\le\varepsilon$ for $i=1,\dots,r$, and then
$$
|u_j(\varphi)-u(\varphi)|\le|u_j(\varphi-\psi_i)|+|u_j(\psi_i)-u(\psi_i)|+|u(\psi_i-\varphi)|\le3\varepsilon
$$
for all $\varphi\in B$. So $u_j\to u$ in $\mathcal{D}'(\Omega)$ ({prf:ref}`prop-s-topology`(2)). The other claims follow from {prf:ref}`prop-operations-distributions`(2).

(3) By {prf:ref}`thm-topology-test-functions`(4) all $\varphi_j$ and $\varphi$ belong to one space $\mathcal{D}_K$, and $\varphi_j\to\varphi$ there. With $N$ and $C$ from (1) for the set of all $u_j$ we have $|u_j(\varphi_j)-u(\varphi)|\le C\,\|\varphi_j-\varphi\|_{C^N}+|u_j(\varphi)-u(\varphi)|\to0$.
:::

For example, if a sequence of locally integrable functions converges in $\mathcal{D}'(\Omega)$ to a function, then all its derivatives converge to the derivatives of the limit. The functions $j^{-1}\sin(j^2x)$ on $\mathbb{R}$ converge to $0$ uniformly. Therefore their derivatives $j\cos(j^2x)$ converge to $0$ in $\mathcal{D}'(\mathbb{R})$, although they are unbounded at every point.

## Distributions with given derivatives

:::{prf:theorem} Distributions with vanishing derivatives
:label: thm-vanishing-derivatives-distributions

Let $\Omega$ be connected and not empty, and let $u\in\mathcal{D}'(\Omega)$. The derivatives $\partial_1u,\dots,\partial_nu$ are all equal to $0$ if and only if $u$ is a constant function, that is, there is $c\in\mathbb{F}$ with $u(\varphi)=c\int_\Omega\varphi\,dx$ for all $\varphi\in\mathcal{D}(\Omega)$. The number $c$ is unique.
:::

:::{prf:proof}
A constant function has the derivatives $0$ ({prf:ref}`prop-operations-distributions`(4)), and $c$ is unique because there is a test function on $\Omega$ with integral $1$. Let $\partial_iu=0$ for all $i$.

First let $Q=(a_1,b_1)\times\dots\times(a_n,b_n)$ be an open box with $Q\subseteq\Omega$. We show that there is a number $c_Q$ with $u(\varphi)=c_Q\int\varphi\,dx$ for all $\varphi\in\mathcal{D}(Q)$. For every $i$ let $\theta_i$ be a test function on the interval $(a_i,b_i)$ with integral $1$. Let $\varphi\in\mathcal{D}(Q)$, and let $\varphi_0=\varphi$. For $i=1,\dots,n$ let
$$
\begin{aligned}
\varphi_i(x)&=\theta_i(x_i)\int_{a_i}^{b_i}\varphi_{i-1}(x_1,\dots,x_{i-1},t,x_{i+1},\dots,x_n)\,dt,\\
\psi_i(x)&=\int_{a_i}^{x_i}(\varphi_{i-1}-\varphi_i)(x_1,\dots,x_{i-1},t,x_{i+1},\dots,x_n)\,dt.
\end{aligned}
$$
We can differentiate under the integral signs ({prf:ref}`thm-integrals-with-parameter`), so these functions are smooth, and the support of $\varphi_i$ is a compact subset of $Q$. The integral of $\varphi_{i-1}-\varphi_i$ over the variable $x_i$ is $0$. Therefore $\psi_i$ vanishes also for $x_i$ near $b_i$, and $\psi_i\in\mathcal{D}(Q)$. As $\partial_i\psi_i=\varphi_{i-1}-\varphi_i$, we have $u(\varphi_{i-1})-u(\varphi_i)=u(\partial_i\psi_i)=-(\partial_iu)(\psi_i)=0$. Hence $u(\varphi)=u(\varphi_n)$. By construction $\varphi_n(x)=\theta_1(x_1)\cdots\theta_n(x_n)\int\varphi\,dx$. This proves the claim, where $c_Q$ is the value of $u$ at the function $\theta_1(x_1)\cdots\theta_n(x_n)$.

Let $Q$ and $Q'$ be two such boxes with $Q\cap Q'\ne\emptyset$. The intersection is a box, and there is a test function on it with integral $1$. So $c_Q=c_{Q'}$. Therefore a function $c$ on $\Omega$ is well defined by $c(x)=c_Q$ for $x\in Q$. It is locally constant, and as $\Omega$ is connected, it is constant. Finally let $\varphi\in\mathcal{D}(\Omega)$. By {prf:ref}`thm-decomposition-test-functions` $\varphi$ is a finite sum of test functions $\chi_k\varphi$ such that every $\operatorname{supp}(\chi_k\varphi)$ is contained in an open box $Q_k\subseteq\Omega$. Hence $u(\varphi)=\sum_kc\int\chi_k\varphi\,dx=c\int\varphi\,dx$.
:::

:::{prf:proposition} Distributions on an interval
:label: prop-distributions-interval

Let $I\subseteq\mathbb{R}$ be an open interval that is not empty, and let $u\in\mathcal{D}'(I)$.

1. Let $a\colon I\to\mathbb{F}$ be smooth, and let $A$ be a function on $I$ with $A'=a$. Then $u'=au$ if and only if $u$ is the function $c\,e^A$ for some $c\in\mathbb{F}$.
1. Let $g$ be a locally integrable function on $I$, and let $x_0\in I$. Then $u'=u_g$ if and only if there is $c\in\mathbb{F}$ such that $u$ is the function $f(x)=c+\int_{x_0}^xg(t)\,dt$. In particular, if the derivative of $u$ is a continuous function $g$, then $u$ is a continuously differentiable function $f$ with $f'=g$.
1. Let $\mathbb{F}=\mathbb{R}$, and let $f\colon I\to\mathbb{R}$ be continuous. Then $f$ is increasing, that is, $f(x)\le f(y)$ for $x\le y$, if and only if $\int_If\varphi'\,dx\le0$ for every test function $\varphi$ on $I$ with $\varphi\ge0$.

:::

:::{prf:proof}
(1) By the Leibniz rule ({prf:ref}`prop-operations-distributions`(3)) $(e^{-A}u)'=e^{-A}(u'-au)$. The product with $e^{-A}$ is injective, because $e^A(e^{-A}u)=u$. So $u'=au$ if and only if $(e^{-A}u)'=0$, and by {prf:ref}`thm-vanishing-derivatives-distributions` this means that $e^{-A}u$ is a constant function $c$, that is, $u=c\,e^A$.

(2) Let $f$ be a function of this form, and let $\varphi\in\mathcal{D}(I)$ have its support in $[s,t]\subset I$. Then $f(x)=f(s)+\int_s^xg(y)\,dy$. As $\int\varphi'\,dx=0$, Fubini's theorem ({prf:ref}`thm-fubini`) gives
$$
\begin{aligned}
-\int_If\varphi'\,dx&=-\int_s^t\int_s^xg(y)\,dy\,\varphi'(x)\,dx\\
&=-\int_s^tg(y)\int_y^t\varphi'(x)\,dx\,dy=\int_s^tg(y)\,\varphi(y)\,dy.
\end{aligned}
$$
So $(u_f)'=u_g$. If $u'=u_g$, then $(u-u_f)'=0$, and by {prf:ref}`thm-vanishing-derivatives-distributions` $u-u_f$ is a constant function. If $g$ is continuous, then $f$ is continuously differentiable with $f'=g$ by the fundamental theorem of calculus.

(3) Let $f$ be increasing, and let $\varphi\ge0$ be a test function on $I$. For $h>0$ small enough
$$
-\int_If(x)\,\frac{\varphi(x+h)-\varphi(x)}h\,dx=\int_I\frac{f(x)-f(x-h)}h\,\varphi(x)\,dx\ge0,
$$
where $f(x-h)$ is only needed for $x$ in the support of $\varphi$. For $h\to0$ the left-hand side tends to $-\int f\varphi'\,dx$. Conversely, let the condition hold, and let $J$ be a bounded open interval whose closure is contained in $I$. For small $\varepsilon>0$ and $x\in J$ the function $\varphi(y)=\varrho_\varepsilon(x-y)$ is a nonnegative test function on $I$, and $f_\varepsilon(x)=\int f(y)\,\varrho_\varepsilon(x-y)\,dy$ satisfies
$$
f_\varepsilon'(x)=\int_If(y)\,(\varrho_\varepsilon)'(x-y)\,dy=-\int_If\varphi'\,dy\ge0
$$
({prf:ref}`lem-mollification`(1)). For $x\in J$ and small $\varepsilon$ only the values of $f$ on a compact interval $J'\subset I$ enter, so the lemma is applied to the function that is $f$ on $J'$ and $0$ elsewhere. So $f_\varepsilon$ is increasing on $J$ ({prf:ref}`thm-derivative-monotone`). As $f$ is continuous, $f_\varepsilon\to f$ on $J$, and hence $f$ is increasing on $J$.
:::

% history

In his paper of 1936 on the Cauchy problem for hyperbolic equations Sobolev considered
sequentially continuous linear functionals on the functions of class $C^s$ with bounded support,
for a fixed number $s$. He defined their derivatives and their products with functions by means of
adjoint operations, and he looked for solutions of the equation in the space of these functionals
(Chapter II, pp. 58–64 of {cite}`Sobolev1936`).

Schwartz defined distributions in 1945 as the functionals on the infinitely differentiable
functions with compact support that satisfy condition (b) of
{prf:ref}`thm-distribution-seminorms`(1). The paper is a survey without complete proofs. It starts
from the measures as linear functionals on continuous functions, and it contains the derivative of
a distribution, the formula for functions with jumps, the product with a smooth function, the
equation $x\,\delta'=-\delta$, and the theorem that a distribution with vanishing first
derivatives is a constant function (pp. 58–67 of {cite}`Schwartz1945`). It also proposes the
topology of uniform convergence on the sets of test functions with supports in one compact set and
with bounds for every derivative, and it stresses that differentiation is continuous for this
topology (§5, p. 71 of {cite}`Schwartz1945`). Rudin uses the weaker topology of pointwise
convergence on $\mathcal{D}'(\Omega)$ (Section 6.16 of {cite}`Rudin1991`). By
{prf:ref}`thm-sequences-distributions` it has the same convergent sequences as the strong
topology. Treves deduces this from the fact that $\mathcal{D}(\Omega)$ is a Montel space
(Corollary 2 of Proposition 34.6 of {cite}`Treves1967`).

% formalisation-note

Distributions are defined in Mathlib, in the file `Mathlib/Analysis/Distribution/Distribution.lean`, by Anatole Dedecker and Luigi Massacci. There a distribution of order at most $k$ is by definition a continuous linear map on the space $\mathcal{D}^k(\Omega)$ of real-valued functions, with values in a real topological vector space $F$, and the topology is the one of uniform convergence on compact sets. For $F=\mathbb{C}$ this corresponds to the complex distributions of this page by {prf:ref}`prop-real-complex-distributions`, which is formalised in Tau Ceti. The same file contains the distributions of functions and measures, and derivatives. The estimates, the distributions of order $0$, products with smooth functions, families of distributions, and distributions with vanishing derivatives are formalised in Tau Ceti by the Tau Ceti contributors, in the folder `TauCeti/Analysis/Distribution`. Parts of {prf:ref}`prop-distributions-interval` are in the file `DuBoisReymond.lean` of that folder.
