(sec-bochner-integral)=
# The Bochner integral

The Bochner integral extends the Lebesgue integral to functions with values in a Banach space $X$. It is defined for the functions that are limits almost everywhere of simple functions, and such a function is integrable exactly when its norm is an integrable function. With the integral one defines the spaces $L^p(\mu;X)$, which have most of the properties of the spaces $L^p(\mu)$. They are used for equations that contain the time: a function of the time $t$ and of a point $x\in\Omega$ is regarded as a function of $t$ whose values are functions on $\Omega$ ([](#sec-weak-time-derivatives) and [](#sec-aubin-lions)).

This page contains:

* strongly and weakly measurable functions ({prf:ref}`def-strongly-measurable`), their comparison ({prf:ref}`thm-pettis-measurability`) with an example ({prf:ref}`ex-weakly-not-strongly-measurable`), and the operations that preserve strong measurability ({prf:ref}`prop-strongly-measurable-operations`);
* the integral ({prf:ref}`def-bochner-integral`), the characterisation of the integrable functions ({prf:ref}`thm-bochner-integrability`), and the rules for the integral, among them dominated convergence ({prf:ref}`prop-bochner-integral-properties`), and the exchange of the integral with closed operators ({prf:ref}`thm-bochner-closed-operators`);
* the spaces $L^p(\mu;X)$ ({prf:ref}`def-bochner-lp` and {prf:ref}`thm-bochner-lp`);
* translations and mollification ({prf:ref}`prop-bochner-mollification`), and the Lebesgue differentiation theorem ({prf:ref}`thm-bochner-lebesgue-points`).

**Conventions.** Throughout, $(S,\mathcal{S},\mu)$ is a $\sigma$-finite measure space, and $X$, $Y$, and $Z$ are real Banach spaces. A complex Banach space can be regarded as a real one, and then the integral commutes with the multiplication by $i$ ({prf:ref}`prop-bochner-integral-properties`(1)). We write $\langle x^*,x\rangle$ for the value of $x^*\in X^*$ at $x\in X$. A set $D\subseteq X^*$ *separates the points* of $X$ if for every $x\ne0$ in $X$ there is $x^*\in D$ with $\langle x^*,x\rangle\ne0$. The whole space $X^*$ has this property ({prf:ref}`cor-norming-functionals`). For $A\subseteq S$ the function $1_A$ is $1$ on $A$ and $0$ on $S\setminus A$. Functions that are equal almost everywhere are identified, and a function that is defined almost everywhere is extended by $0$. Accordingly, a real-valued function on $S$ is called measurable if it is equal almost everywhere to a function that is measurable for $\mathcal{S}$. For $1\le p\le\infty$ the number $p'$ is the conjugate exponent, $\frac1p+\frac1{p'}=1$. We fix sets $S_1\subseteq S_2\subseteq\cdots$ in $\mathcal{S}$ of finite measure whose union is $S$. An open set $\Omega\subseteq\mathbb{R}^n$ carries Lebesgue measure, and the test functions on $\Omega$, the space $C_c^\infty(\Omega)$, and the functions $\varrho_\varepsilon$ are those of [](#sec-sobolev-spaces). The derivatives of a function with values in $X$ are limits of difference quotients in the norm of $X$, and *infinitely differentiable* is meant in this sense.

## Strongly measurable functions

:::{prf:definition} Strongly and weakly measurable functions
:label: def-strongly-measurable

A function $g\colon S\to X$ is *simple* if there are $x_1,\dots,x_m\in X$ and sets $A_1,\dots,A_m\in\mathcal{S}$ of finite measure with $g=\sum_{i=1}^m1_{A_i}x_i$. Let $f\colon S\to X$ be a function.

1. $f$ is *strongly measurable* if there is a sequence $(g_k)$ of simple functions such that $g_k(s)\to f(s)$ for almost every $s\in S$.
1. $f$ is *weakly measurable* if for every $x^*\in X^*$ the function $s\mapsto\langle x^*,f(s)\rangle$ is measurable.
1. $f$ is *almost separably valued* if there are a set $N\subseteq S$ of measure zero and a separable closed subspace $E$ of $X$ such that $f(s)\in E$ for all $s\in S\setminus N$.

:::

:::{prf:theorem} Pettis measurability theorem
:label: thm-pettis-measurability

Let $D\subseteq X^*$ be a nonempty set of functionals of norm at most $1$ such that $\|x\|=\sup_{x^*\in D}|\langle x^*,x\rangle|$ for every $x\in X$, for instance the unit ball of $X^*$. For a function $f\colon S\to X$ the following are equivalent:

- (a) $f$ is strongly measurable;
- (b) $f$ is almost separably valued and weakly measurable;
- (c) $f$ is almost separably valued, and $s\mapsto\langle x^*,f(s)\rangle$ is measurable for every $x^*\in D$.

In this case the function $s\mapsto\|f(s)\|$ is measurable, and there are simple functions $g_1,g_2,\dots$ with $g_k(s)\to f(s)$, $\|g_k(s)\|\le2\|f(s)\|$, and $\|g_k(s)-f(s)\|\le\|f(s)\|$ for almost every $s\in S$ and all $k$.
:::

:::{prf:proof}
The unit ball of $X^*$ is a possible choice of $D$ by {prf:ref}`cor-norming-functionals`.

Assume (a), and let $(g_k)$ be a sequence of simple functions that converges to $f$ outside a set $N$ of measure zero. The functions $g_k$ have together only countably many values. Let $E$ be the closed linear span of these values. It is separable, and $f(s)\in E$ for $s\notin N$. For $x^*\in X^*$ the function $\langle x^*,f\rangle$ is the limit almost everywhere of the measurable functions $\langle x^*,g_k\rangle$, so it is measurable. This proves (b), and (c) follows from (b).

Assume (c), and let $N$ and $E$ be as in {prf:ref}`def-strongly-measurable`(3). Let $(x_j)_{j\ge1}$ be a dense sequence in $E$ with $x_1=0$. For $j,m\ge1$ we choose $d_{jm}\in D$ with $|\langle d_{jm},x_j\rangle|\ge\|x_j\|-\frac1m$. For $x\in E$ we have
$$
|\langle d_{jm},x\rangle|\ge|\langle d_{jm},x_j\rangle|-\|x-x_j\|\ge\|x_j\|-\tfrac1m-\|x-x_j\|\ge\|x\|-\tfrac1m-2\|x-x_j\|.
$$
Since $(x_j)$ is dense in $E$, this gives $\|x\|=\sup_{j,m}|\langle d_{jm},x\rangle|$ for all $x\in E$. So for every $i$ the function $h_i(s)=\|f(s)-x_i\|$ is outside $N$ the supremum of the countably many measurable functions $|\langle d_{jm},f(s)\rangle-\langle d_{jm},x_i\rangle|$, and therefore it is measurable. For $i=1$ this is the function $\|f(s)\|$. We change the functions $h_i$ on a set of measure zero, which we add to $N$, so that they are measurable for $\mathcal{S}$, and we take $N\in\mathcal{S}$.

Let $k\ge1$. For $s\in S_k\setminus N$ let $g_k(s)=x_j$, where $j\le k$ is the smallest index with $h_j(s)=\min_{i\le k}h_i(s)$, and let $g_k(s)=0$ for all other $s$. Then $g_k$ is a simple function. For $s\in S_k\setminus N$ we have $\|g_k(s)-f(s)\|=\min_{i\le k}h_i(s)\le h_1(s)=\|f(s)\|$, and for $s\notin S_k\cup N$ we have $\|g_k(s)-f(s)\|=\|f(s)\|$. So $\|g_k(s)-f(s)\|\le\|f(s)\|$ and $\|g_k(s)\|\le2\|f(s)\|$ for all $s\notin N$. Every $s\notin N$ belongs to $S_k$ for all large $k$, and $\min_{i\le k}h_i(s)\to0$ for $k\to\infty$ because $(x_j)$ is dense in $E$. So $g_k(s)\to f(s)$. This proves (a) and the last claim.
:::

If $X$ is separable, the strongly measurable functions are therefore the same as the weakly measurable ones.

:::{prf:proposition} Operations with strongly measurable functions
:label: prop-strongly-measurable-operations

1. If $f_1,f_2,\dots$ are strongly measurable functions $S\to X$ and $f_k(s)\to f(s)$ for almost every $s\in S$, then $f$ is strongly measurable.
1. Let $f\colon S\to X$ and $g\colon S\to Y$ be strongly measurable, and let $\Phi\colon X\times Y\to Z$ be continuous. Then $s\mapsto\Phi(f(s),g(s))$ is strongly measurable.
1. A continuous function from an open set $\Omega\subseteq\mathbb{R}^n$ to $X$ is strongly measurable.
1. Let $D\subseteq X^*$ separate the points of $X$, and let $f,g\colon S\to X$ be strongly measurable functions such that for every $x^*\in D$ we have $\langle x^*,f(s)\rangle=\langle x^*,g(s)\rangle$ for almost every $s\in S$. Then $f=g$ almost everywhere.

:::

So sums of strongly measurable functions, their products with measurable real-valued functions, their images under bounded operators, and the function $\langle g,f\rangle$ for strongly measurable $f\colon S\to X$ and $g\colon S\to X^*$ are strongly measurable. In (4) the exceptional set may depend on $x^*$.

:::{prf:proof}
(1) For every $k$ let $f_k(s)\in E_k$ for $s\notin N_k$, where $N_k$ has measure zero and $E_k$ is a separable closed subspace. The closed linear span of $\bigcup_kE_k$ is separable, and it contains $f(s)$ for almost every $s$. For $x^*\in X^*$ the function $\langle x^*,f\rangle$ is the limit almost everywhere of the measurable functions $\langle x^*,f_k\rangle$. So $f$ is strongly measurable by {prf:ref}`thm-pettis-measurability`.

(2) Let $(f_k)$ and $(g_k)$ be sequences of simple functions that converge to $f$ and to $g$ almost everywhere. The function $h_k(s)=\Phi(f_k(s),g_k(s))$ takes finitely many values, each on a set in $\mathcal{S}$. So $h_k$ is the pointwise limit of the simple functions $1_{S_m}h_k$ for $m\to\infty$, and it is strongly measurable. By continuity $h_k(s)\to\Phi(f(s),g(s))$ for almost every $s$, and the claim follows from (1).

(3) Let $f\colon\Omega\to X$ be continuous. The image of a countable dense subset of $\Omega$ is dense in $f(\Omega)$, so $f(\Omega)$ is contained in a separable closed subspace. For $x^*\in X^*$ the function $\langle x^*,f\rangle$ is continuous. So the claim follows from {prf:ref}`thm-pettis-measurability`.

(4) By (2) the function $h=f-g$ is strongly measurable. By {prf:ref}`thm-pettis-measurability` there is a separable closed subspace $E$ with $h(s)\in E$ for almost every $s$. The open sets $\{x\in E:\langle x^*,x\rangle\ne0\}$ with $x^*\in D$ cover $E\setminus\{0\}$. Every open cover of a separable metric space has a countable subcover. If $E=\{0\}$, there is nothing to prove. Otherwise there are $x_1^*,x_2^*,\ldots\in D$ such that every $x\ne0$ in $E$ satisfies $\langle x_i^*,x\rangle\ne0$ for some $i$. For almost every $s$ we have $h(s)\in E$ and $\langle x_i^*,h(s)\rangle=0$ for all $i$, and therefore $h(s)=0$.
:::

:::{prf:example} Weakly measurable functions that are not strongly measurable
:label: ex-weakly-not-strongly-measurable

Both functions are defined on $(0,1)$ with Lebesgue measure.

1. Let $X=\ell^2((0,1))$ be the Hilbert space with an orthonormal basis $(e_t)_{0<t<1}$, and let $f(t)=e_t$. For $x\in X$ we have $\langle x,e_t\rangle=0$ for all but countably many $t$. So $f$ is weakly measurable, and $\langle x,f\rangle=0$ almost everywhere for every $x\in X$, but $f(t)\ne0$ for every $t$. Hence $f$ is not strongly measurable by {prf:ref}`prop-strongly-measurable-operations`(4).
1. Let $f(t)=1_{(0,t)}$. As a function with values in $L^p(0,1)$ for $1\le p<\infty$ it is continuous, because $\|f(t)-f(s)\|_p=|t-s|^{1/p}$, and so it is strongly measurable. As a function with values in $L^\infty(0,1)$ it is not strongly measurable: we have $\|f(t)-f(s)\|_\infty=1$ for $s\ne t$, a set of positive measure is uncountable, and a separable space contains no uncountable set of points with mutual distances $1$. So $f$ is not almost separably valued. But $f$ is weakly measurable. For $x^*\in L^\infty(0,1)^*$ and $0<t_0<\dots<t_m<1$ let $\sigma_i=\pm1$ be the sign of $\langle x^*,f(t_i)-f(t_{i-1})\rangle$. Then
   $$
   \sum_{i=1}^m|\langle x^*,f(t_i)-f(t_{i-1})\rangle|=\Bigl\langle x^*,\sum_{i=1}^m\sigma_i\,1_{[t_{i-1},t_i)}\Bigr\rangle\le\|x^*\|.
   $$
   So the function $\langle x^*,f\rangle$ has bounded variation, and it is measurable.

:::

## The integral

:::{prf:definition} Bochner integral
:label: def-bochner-integral

The integral of a simple function $g=\sum_{i=1}^m1_{A_i}x_i$ is $\int_Sg\,d\mu=\sum_{i=1}^m\mu(A_i)\,x_i\in X$. A strongly measurable function $f\colon S\to X$ is *Bochner integrable* if there is a sequence $(g_k)$ of simple functions with
$$
\int_S\|f-g_k\|\,d\mu\to0,\qquad\text{and then}\qquad\int_Sf\,d\mu=\lim_{k\to\infty}\int_Sg_k\,d\mu
$$
is its *Bochner integral*. The functions $\|f-g_k\|$ are measurable by {prf:ref}`thm-pettis-measurability`. For $A\in\mathcal{S}$ let $\int_Af\,d\mu=\int_S1_Af\,d\mu$.
:::

The next theorem shows that the integral of a simple function does not depend on the way in which the function is written, and that the limit exists and does not depend on the sequence.

:::{prf:theorem} Bochner integrable functions
:label: thm-bochner-integrability

1. The Bochner integral is well defined. The Bochner integrable functions $S\to X$ form a vector space, and the integral is linear on it.
1. A strongly measurable function $f\colon S\to X$ is Bochner integrable if and only if $\int_S\|f\|\,d\mu<\infty$. In this case
   $$
   \Bigl\|\int_Sf\,d\mu\Bigr\|\le\int_S\|f\|\,d\mu.
   $$

:::

:::{prf:proof}
Let $g=\sum_i1_{A_i}x_i$ be a simple function. For every $x^*\in X^*$ the linearity of the integral of real-valued functions gives
$$
\Bigl\langle x^*,\sum_i\mu(A_i)\,x_i\Bigr\rangle=\int_S\langle x^*,g\rangle\,d\mu.
$$
The right-hand side depends only on $g$, and $X^*$ separates the points of $X$. So $\int_Sg\,d\mu$ depends only on $g$, and it is linear in $g$. We choose $x^*$ of norm at most $1$ with $\langle x^*,\int_Sg\,d\mu\rangle=\|\int_Sg\,d\mu\|$ ({prf:ref}`cor-norming-functionals`), and get $\|\int_Sg\,d\mu\|\le\int_S\|g\|\,d\mu$.

Let $f$ be strongly measurable, and let $(g_k)$ be simple functions with $\int_S\|f-g_k\|\,d\mu\to0$. Then
$$
\Bigl\|\int_Sg_k\,d\mu-\int_Sg_l\,d\mu\Bigr\|\le\int_S\|g_k-g_l\|\,d\mu\le\int_S\|f-g_k\|\,d\mu+\int_S\|f-g_l\|\,d\mu.
$$
So the integrals of the functions $g_k$ form a Cauchy sequence in $X$, and the limit exists. If $(g_k')$ is another such sequence, the same estimate with $g_k'$ in the place of $g_l$ shows that the limits agree. If $(g_k)$ and $(g_k')$ are such sequences for $f$ and $f'$, then $(ag_k+bg_k')$ is one for $af+bf'$. This proves (1). For large $k$ we have $\int_S\|f\|\,d\mu\le\int_S\|f-g_k\|\,d\mu+\int_S\|g_k\|\,d\mu<\infty$, and the inequality in (2) follows from the one for $g_k$ in the limit, because $\int_S\|g_k\|\,d\mu\to\int_S\|f\|\,d\mu$.

Conversely let $f$ be strongly measurable with $\int_S\|f\|\,d\mu<\infty$. By {prf:ref}`thm-pettis-measurability` there are simple functions $g_k$ with $g_k\to f$ and $\|f-g_k\|\le\|f\|$ almost everywhere. By dominated convergence $\int_S\|f-g_k\|\,d\mu\to0$. So $f$ is Bochner integrable.
:::

:::{prf:proposition} Properties of the Bochner integral
:label: prop-bochner-integral-properties

Let $f\colon S\to X$ be Bochner integrable.

1. If $T\colon X\to Y$ is a bounded operator, then $Tf$ is Bochner integrable, and $\int_STf\,d\mu=T\int_Sf\,d\mu$. In particular $\langle x^*,\int_Sf\,d\mu\rangle=\int_S\langle x^*,f\rangle\,d\mu$ for all $x^*\in X^*$, and $\int_Sf\,d\mu$ is the only element of $X$ with this property.
1. (Dominated convergence) Let $f_1,f_2,\dots$ be strongly measurable functions $S\to X$ and $f_k(s)\to h(s)$ for almost every $s$, and let $g$ be an integrable real-valued function with $\|f_k\|\le g$ almost everywhere for all $k$. Then $h$ is Bochner integrable, $\int_S\|f_k-h\|\,d\mu\to0$, and $\int_Sf_k\,d\mu\to\int_Sh\,d\mu$.
1. (Means) Let $A\in\mathcal{S}$ with $0<\mu(A)<\infty$, and let $C\subseteq X$ be a closed convex set with $f(s)\in C$ for almost every $s\in A$. Then $\frac1{\mu(A)}\int_Af\,d\mu\in C$.
1. If $S$ is the disjoint union of sets $A_1,A_2,\dots$ in $\mathcal{S}$, then $\int_Sf\,d\mu=\sum_{i=1}^\infty\int_{A_i}f\,d\mu$, and the series converges absolutely.
1. If $\int_Af\,d\mu=0$ for all $A\in\mathcal{S}$ of finite measure, then $f=0$ almost everywhere.

:::

:::{prf:proof}
(1) Let $(g_k)$ be simple functions with $\int_S\|f-g_k\|\,d\mu\to0$. Then $Tf$ is strongly measurable, $Tg_k$ is simple with $\int_STg_k\,d\mu=T\int_Sg_k\,d\mu$, and $\int_S\|Tf-Tg_k\|\,d\mu\le\|T\|\int_S\|f-g_k\|\,d\mu\to0$. The claim follows in the limit. The last claim holds because $X^*$ separates the points of $X$.

(2) The function $h$ is strongly measurable by {prf:ref}`prop-strongly-measurable-operations`(1), and $\|h\|\le g$ almost everywhere. So $h$ and all $f_k$ are Bochner integrable by {prf:ref}`thm-bochner-integrability`. As $\|f_k-h\|\le2g$ almost everywhere, $\int_S\|f_k-h\|\,d\mu\to0$ by dominated convergence for real-valued functions. The last claim follows from the inequality of {prf:ref}`thm-bochner-integrability`.

(3) Let $x$ be the mean, and suppose that $x\notin C$. The set $C$ is not empty because $\mu(A)>0$. By {prf:ref}`thm-separation`(2) there are $x^*\in X^*$, $\alpha\in\mathbb{R}$, and $\varepsilon>0$ with $\langle x^*,y\rangle\le\alpha-\varepsilon$ for all $y\in C$ and $\langle x^*,x\rangle\ge\alpha+\varepsilon$. But by (1) $\langle x^*,x\rangle=\frac1{\mu(A)}\int_A\langle x^*,f\rangle\,d\mu\le\alpha-\varepsilon$, a contradiction.

(4) We have $\sum_i\|\int_{A_i}f\,d\mu\|\le\sum_i\int_{A_i}\|f\|\,d\mu=\int_S\|f\|\,d\mu$. The functions $f_k=\sum_{i=1}^k1_{A_i}f$ converge to $f$ pointwise, and $\|f_k\|\le\|f\|$. So the claim follows from (2).

(5) Let $x^*\in X^*$. By (1) $\int_A\langle x^*,f\rangle\,d\mu=0$ for all $A\in\mathcal{S}$ of finite measure, so $\langle x^*,f\rangle=0$ almost everywhere. The claim follows from {prf:ref}`prop-strongly-measurable-operations`(4).
:::

:::{prf:theorem} Bochner integral and closed operators
:label: thm-bochner-closed-operators

Let $T\colon D(T)\to Y$ be a linear operator on a linear subspace $D(T)$ of $X$ whose graph $G=\{(x,Tx):x\in D(T)\}$ is closed in $X\times Y$. Let $f\colon S\to X$ be Bochner integrable with $f(s)\in D(T)$ for almost every $s$, and let $Tf$ be Bochner integrable. Then
$$
\int_Sf\,d\mu\in D(T)\qquad\text{and}\qquad T\int_Sf\,d\mu=\int_STf\,d\mu.
$$
:::

:::{prf:proof}
The space $X\times Y$ with the norm $\|x\|+\|y\|$ is a Banach space. The function $F(s)=(f(s),Tf(s))$ with values in $X\times Y$ is strongly measurable ({prf:ref}`prop-strongly-measurable-operations`(2)), and $\int_S\|F\|\,d\mu=\int_S\|f\|\,d\mu+\int_S\|Tf\|\,d\mu<\infty$. So $F$ is Bochner integrable ({prf:ref}`thm-bochner-integrability`). We apply {prf:ref}`prop-bochner-integral-properties`(1) to the projections of $X\times Y$ to $X$ and $Y$ and get $\int_SF\,d\mu=(\int_Sf\,d\mu,\int_STf\,d\mu)$. We have to show that this element belongs to $G$.

If it does not, then by {prf:ref}`thm-separation`(2) there are a functional $\ell$ on $X\times Y$ and $\beta\in\mathbb{R}$ with $\ell\le\beta$ on $G$ and $\ell(\int_SF\,d\mu)>\beta$. As $G$ is a linear subspace, $\ell=0$ on $G$ and $\beta\ge0$. But $\ell(\int_SF\,d\mu)=\int_S\ell(F)\,d\mu=0$, because $F(s)\in G$ for almost every $s$. This is a contradiction.
:::

## The spaces $L^p(\mu;X)$

:::{prf:definition} Lebesgue spaces of functions with values in a Banach space
:label: def-bochner-lp

Let $1\le p\le\infty$. The space $L^p(\mu;X)$ consists of the strongly measurable functions $f\colon S\to X$ for which $s\mapsto\|f(s)\|$ belongs to $L^p(\mu)$, with the norm $\|f\|_p=\bigl\|\,\|f(\cdot)\|\,\bigr\|_{L^p(\mu)}$. For an open set $\Omega\subseteq\mathbb{R}^n$ with Lebesgue measure we write $L^p(\Omega;X)$, and $L^p(a,b;X)$ for $\Omega=(a,b)$. A strongly measurable function $f\colon\Omega\to X$ is *locally integrable* if $1_Kf\in L^1(\Omega;X)$ for every compact set $K\subseteq\Omega$.
:::

By {prf:ref}`thm-bochner-integrability` the elements of $L^1(\mu;X)$ are the Bochner integrable functions. For $X=\mathbb{R}$ we have $L^p(\mu;X)=L^p(\mu)$.

:::{prf:theorem} Properties of the spaces $L^p(\mu;X)$
:label: thm-bochner-lp

Let $1\le p\le\infty$.

1. $L^p(\mu;X)$ is a Banach space. Every convergent sequence in it has a subsequence that converges almost everywhere to the same limit.
1. Let $p<\infty$, and let $\mathcal{D}\subseteq L^p(\mu)$ be a set whose linear span is dense in $L^p(\mu)$. The finite sums $\sum_i\varphi_ix_i$ with $\varphi_i\in\mathcal{D}$ and $x_i\in X$ are dense in $L^p(\mu;X)$. In particular the simple functions are dense in $L^p(\mu;X)$, and for an open set $\Omega\subseteq\mathbb{R}^n$ the finite sums $\sum_i\varphi_ix_i$ with test functions $\varphi_i$ on $\Omega$ are dense in $L^p(\Omega;X)$.
1. (Hölder's inequality) Let $f\in L^p(\mu;X)$ and $g\in L^{p'}(\mu;X^*)$. Then $\langle g,f\rangle$ is integrable, and $\int_S|\langle g,f\rangle|\,d\mu\le\|g\|_{p'}\,\|f\|_p$.
1. If $H$ is a real Hilbert space, then $L^2(\mu;H)$ is a Hilbert space with the inner product $\int_S\langle f,g\rangle_H\,d\mu$.
1. Let $p<\infty$, and let $(T,\mathcal{T},\nu)$ be a second $\sigma$-finite measure space. If $F\in L^p(\mu\otimes\nu)$, then $F(s,\cdot)\in L^p(\nu)$ for almost every $s\in S$, and the map $F\mapsto(s\mapsto F(s,\cdot))$ is an isometric isomorphism of $L^p(\mu\otimes\nu)$ onto $L^p(\mu;L^p(\nu))$.

:::

:::{prf:proof}
(1) The triangle inequality follows from the one in $X$ and from Minkowski's inequality ({prf:ref}`thm-lp-spaces`). Let $(f_k)$ be a Cauchy sequence. It is enough to find a convergent subsequence, so we may assume that $\|f_{k+1}-f_k\|_p\le2^{-k}$ for all $k\ge1$. Let $g=\sum_{k\ge1}\|f_{k+1}(\cdot)-f_k(\cdot)\|$. By Minkowski's inequality and monotone convergence $\|g\|_p\le1$. So $g(s)<\infty$ for almost every $s$, and for these $s$ the sequence $(f_k(s))$ is a Cauchy sequence in $X$. Let $f(s)$ be its limit. The function $f$ is strongly measurable ({prf:ref}`prop-strongly-measurable-operations`(1)), and $\|f(s)-f_k(s)\|\le\sum_{j\ge k}\|f_{j+1}(s)-f_j(s)\|$ for almost every $s$. So $\|f-f_k\|_p\le2^{1-k}$. This proves that $L^p(\mu;X)$ is complete. The second claim follows, because the subsequence that we have chosen converges almost everywhere.

(2) Let $f\in L^p(\mu;X)$. By {prf:ref}`thm-pettis-measurability` there are simple functions $g_k$ with $g_k\to f$ and $\|g_k-f\|\le\|f\|$ almost everywhere. By dominated convergence $\|g_k-f\|_p\to0$. So the simple functions are dense. Let $A\in\mathcal{S}$ have finite measure, and let $x\in X$. For $\varphi\in L^p(\mu)$ we have $\|1_Ax-\varphi x\|_p=\|1_A-\varphi\|_p\,\|x\|$, and this is as small as we wish for suitable $\varphi$ in the linear span of $\mathcal{D}$. So the sums in the claim approximate every simple function. For the last claim we use that the test functions are dense in $L^p(\Omega)$ ({prf:ref}`lem-mollification`(4)).

(3) The function $\langle g,f\rangle$ is measurable by {prf:ref}`prop-strongly-measurable-operations`(2), and $|\langle g,f\rangle|\le\|g\|\,\|f\|$. The claim follows from Hölder's inequality for real-valued functions.

(4) The integral exists by the argument of (3), and it is an inner product with $\int_S\langle f,f\rangle_H\,d\mu=\|f\|_2^2$. The space is complete by (1).

(5) The first claim follows from Tonelli's theorem, which also gives
$$
\int_S\|F(s,\cdot)\|_{L^p(\nu)}^p\,d\mu(s)=\|F\|_{L^p(\mu\otimes\nu)}^p.
$$
We write $JF$ for the map $s\mapsto F(s,\cdot)$. If $F=\sum_ic_i1_{A_i\times B_i}$ is a finite sum with $c_i\in\mathbb{R}$ and sets $A_i\in\mathcal{S}$ and $B_i\in\mathcal{T}$ of finite measure, then $JF=\sum_i1_{A_i}c_i1_{B_i}$ is a simple function with values in $L^p(\nu)$. These functions $F$ are dense in $L^p(\mu\otimes\nu)$, because every set of finite measure in the product $\sigma$-algebra can be approximated in measure by finite unions of such sets $A_i\times B_i$. For a general $F$ we choose a sequence $(F_k)$ of them that converges to $F$. By the formula, applied to $F_k-F$, the functions $s\mapsto\|F_k(s,\cdot)-F(s,\cdot)\|_{L^p(\nu)}$ converge to $0$ in $L^p(\mu)$, so a subsequence converges to $0$ almost everywhere. Hence $JF$ is the limit almost everywhere of simple functions, that is, it is strongly measurable, and the formula shows that $J$ is a linear isometry into $L^p(\mu;L^p(\nu))$. Its image is closed. It contains the sums $\sum_i1_{A_i}x_i$ where $x_i$ is a simple function in $L^p(\nu)$. These are dense in $L^p(\mu;L^p(\nu))$, because the simple functions are dense in $L^p(\nu)$ and $\|1_{A}x-1_{A}y\|_p=\mu(A)^{1/p}\,\|x-y\|$. So $J$ is surjective.
:::

For $p=\infty$ item (5) is false: for the function $F(s,t)=1_{\{t<s\}}$ in $L^\infty((0,1)\times(0,1))$ the map $s\mapsto F(s,\cdot)$ is not strongly measurable as a function with values in $L^\infty(0,1)$ ({prf:ref}`ex-weakly-not-strongly-measurable`(2)).

## Functions on open sets

For a locally integrable function $f\colon\mathbb{R}^n\to X$ and $\varepsilon>0$ let
$$
(\varrho_\varepsilon*f)(x)=\int_{\mathbb{R}^n}\varrho_\varepsilon(x-y)\,f(y)\,dy\qquad(x\in\mathbb{R}^n).
$$

:::{prf:proposition} Translations and mollification
:label: prop-bochner-mollification

Let $1\le p\le\infty$ and $f\in L^p(\mathbb{R}^n;X)$.

1. The function $\varrho_\varepsilon*f\colon\mathbb{R}^n\to X$ is infinitely differentiable, $\partial_i(\varrho_\varepsilon*f)=(\partial_i\varrho_\varepsilon)*f$ for all $i$, and $\|\varrho_\varepsilon*f\|_p\le\|f\|_p$.
1. If $p<\infty$, then $\|f(\cdot+h)-f\|_p\to0$ as $h\to0$ in $\mathbb{R}^n$, and $\|\varrho_\varepsilon*f-f\|_p\to0$ as $\varepsilon\to0$.
1. Let $\Omega\subseteq\mathbb{R}^n$ be open, and let $u\colon\Omega\to X$ be locally integrable with $\int_\Omega\varphi u\,dx=0$ for all $\varphi\in C_c^\infty(\Omega)$. Then $u=0$ almost everywhere.

:::

:::{prf:proof}
(1) By Hölder's inequality $f$ is locally integrable. Let $\psi$ be a test function on $\mathbb{R}^n$ that vanishes outside the ball of radius $R$ about $0$. For $x,h\in\mathbb{R}^n$ with $|h|\le1$ we have
$$
\|(\psi*f)(x+h)-(\psi*f)(x)\|\le\sup_{y\in\mathbb{R}^n}|\psi(y+h)-\psi(y)|\int_{|x-y|\le R+1}\|f(y)\|\,dy.
$$
So $\psi*f$ is continuous. For $0<|h|\le1$, now with $h\in\mathbb{R}$, the function $\frac1h(\psi(\cdot+he_i)-\psi)-\partial_i\psi$ is bounded by $|h|\sup|\partial_i^2\psi|$, and it vanishes outside the ball of radius $R+1$. The same estimate gives
$$
\Bigl\|\frac{(\psi*f)(x+he_i)-(\psi*f)(x)}h-((\partial_i\psi)*f)(x)\Bigr\|\le|h|\sup|\partial_i^2\psi|\int_{|x-y|\le R+1}\|f(y)\|\,dy.
$$
So $\partial_i(\psi*f)=(\partial_i\psi)*f$. Since $\partial_i\psi$ is a test function, we can repeat this argument, and $\psi*f$ is infinitely differentiable. By {prf:ref}`thm-bochner-integrability` $\|(\varrho_\varepsilon*f)(x)\|\le(\varrho_\varepsilon*\|f\|)(x)$ for all $x$. So the inequality for the norms follows from {prf:ref}`lem-mollification`(2).

(2) Let first $f=\sum_i\varphi_ix_i$ be a finite sum with test functions $\varphi_i$ and $x_i\in X$. The functions $\varphi_i$ are uniformly continuous with compact support, so $\|\varphi_i(\cdot+h)-\varphi_i\|_p\to0$ as $h\to0$, and $\|\varrho_\varepsilon*\varphi_i-\varphi_i\|_p\to0$ as $\varepsilon\to0$ by {prf:ref}`lem-mollification`(3). As $\varrho_\varepsilon*f=\sum_i(\varrho_\varepsilon*\varphi_i)x_i$, both claims hold for $f$. Let now $f\in L^p(\mathbb{R}^n;X)$ and $\delta>0$. By {prf:ref}`thm-bochner-lp`(2) there is a sum $g$ of this form with $\|f-g\|_p\le\delta$. Then $\|f(\cdot+h)-f\|_p\le2\delta+\|g(\cdot+h)-g\|_p$, and by (1) $\|\varrho_\varepsilon*f-f\|_p\le2\delta+\|\varrho_\varepsilon*g-g\|_p$. This proves (2).

(3) Let $x^*\in X^*$. The function $\langle x^*,u\rangle$ is locally integrable on $\Omega$, and $\int_\Omega\varphi\,\langle x^*,u\rangle\,dx=0$ for all test functions $\varphi$ by {prf:ref}`prop-bochner-integral-properties`(1). So $\langle x^*,u\rangle=0$ almost everywhere ({prf:ref}`lem-fundamental-lemma-calculus-variations`), and the claim follows from {prf:ref}`prop-strongly-measurable-operations`(4).
:::

:::{prf:theorem} Lebesgue differentiation theorem
:label: thm-bochner-lebesgue-points

Let $\Omega\subseteq\mathbb{R}^n$ be open, and let $f\colon\Omega\to X$ be locally integrable. For almost every $x\in\Omega$ we have
$$
\lim_{r\to0}\frac1{|B_r(x)|}\int_{B_r(x)}\|f(y)-f(x)\|\,dy=0,
$$
where $|B_r(x)|$ is the measure of the ball of radius $r$ about $x$. In particular the means of $f$ over the balls $B_r(x)$ converge to $f(x)$ for almost every $x\in\Omega$.
:::

:::{prf:proof}
By {prf:ref}`thm-pettis-measurability` there are a set $N\subseteq\Omega$ of measure zero and a separable closed subspace $E$ of $X$ with $f(x)\in E$ for $x\notin N$. Let $(x_j)$ be a dense sequence in $E$. For every $j$ the real-valued function $\|f(\cdot)-x_j\|$ is locally integrable. By the Lebesgue differentiation theorem for real-valued functions ({prf:ref}`cor-differentiation-along-balls`(1)) there is a set $N_j$ of measure zero such that
$$
\lim_{r\to0}\frac1{|B_r(x)|}\int_{B_r(x)}\|f(y)-x_j\|\,dy=\|f(x)-x_j\|\qquad\text{for }x\in\Omega\setminus N_j.
$$
Let $x\in\Omega$ belong neither to $N$ nor to any $N_j$. As $\|f(y)-f(x)\|\le\|f(y)-x_j\|+\|f(x)-x_j\|$, the upper limit of the means of $\|f(\cdot)-f(x)\|$ over the balls $B_r(x)$ is at most $2\|f(x)-x_j\|$ for every $j$. The infimum of these numbers over $j$ is $0$. The last claim follows from the inequality of {prf:ref}`thm-bochner-integrability`.
:::

% history

Bochner introduced the integral in 1933, for functions on subsets of $\mathbb{R}^k$ with values in
a complete normed space over the complex numbers {cite:p}`Bochner1933`. He calls a function
integrable if it is measurable in the sense of {prf:ref}`def-strongly-measurable` and its norm is
integrable, and proves the theorems of dominated convergence, of Fubini, and on the
differentiation of the integral. He also defines the classes $L^p$ and shows that they do not have
all properties of the classes of real-valued functions: there is a function in $L^2$ with values
in $\ell^1$ for which the squares of the norms of the Fourier coefficients have an infinite sum.

Diestel and Uhl name a paper of Dunford of 1935 as a second origin of the integral
{cite:p}`DiestelUhl1977`. They find the measurability theorem in a paper of Pettis of 1938 and
regard it as the most basic theorem of their chapter on integration, because most of the other
properties follow from those of the Lebesgue integral and from the definition of measurability.
For the theorem on closed operators, which they name after Hille, they refer to the book of Hille
and Phillips of 1957.

Diestel and Uhl treat finite measures only {cite:p}`DiestelUhl1977`. Hanche-Olsen and Holden state
the measurability theorem for $\sigma$-finite measures and remark that this case follows easily
from that of finite measures, which Pettis considered {cite:p}`HancheOlsenHolden2024`. Van Neerven proves the measurability
theorem for the functions that are limits of simple functions at every point, for which no measure is needed, and characterises
the Bochner integrable functions on an arbitrary measure space (Theorems 1.47 and 4.19, and Proposition 1.51 of
{cite}`vanNeerven2022`). The book of Hytönen, van Neerven, Veraar,
and Weis proves the measurability theorem and the theorem on closed operators for arbitrary measure spaces. Its notes trace the
first to Pettis and the second to Hille and Phillips (Theorems 1.1.6, 1.1.20, and 1.2.4, pp. 5, 10, and 15, and the notes, pp. 59
and 61 of {cite}`HytonenNeervenVeraarWeis2016`). Arendt and Kreuter use the spaces of Bochner integrable functions
to define Sobolev spaces of functions with
values in a Banach space {cite:p}`ArendtKreuter2018`.

% formalisation-note

The integral and the spaces $L^p(\mu;X)$ are formalised in Mathlib, in the folder
`Mathlib/MeasureTheory`: strongly measurable functions and the spaces in the folder
`Function`, by Rémy Degenne and Sébastien Gouëzel, and the integral in the folder
`Integral/Bochner`, by Zhouhang Zhou, Yury Kudryashov, Sébastien Gouëzel, and Rémy Degenne.
The differentiation theorem is in the folder `Covering`, by Sébastien Gouëzel, and its
version for doubling measures is by Oliver Nash. There a function is called strongly
measurable if it is a pointwise limit of functions with finitely many values, and the limits
almost everywhere of such functions, which are used on this page, are the almost everywhere
strongly measurable functions. The criterion with functionals is formalised in Tau Ceti by
the Tau Ceti contributors, in the folder `TauCeti/MeasureTheory/Function`, and the theorem
on closed operators by Emiel Lorist and the Tau Ceti contributors, in the folder
`TauCeti/MeasureTheory/Integral`. The density of the functions $\varphi(s)x$ and the
differentiation theorem for open balls are linked to Tau Ceti too, to
`TauCeti/MeasureTheory/Function/Lp/DenseSpan.lean`,
`TauCeti/MeasureTheory/Covering/DensityTheorem.lean`, and
`TauCeti/MeasureTheory/Covering/MovingBall.lean`.
