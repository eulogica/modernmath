(sec-sobolev-embeddings-higher-order)=
# Embeddings of Sobolev spaces of higher order

Derivatives in $L^p$ can be exchanged for a larger exponent. A function in $W^{m,p}(\mathbb{R}^n)$ belongs to $L^q(\mathbb{R}^n)$ with $\frac1q=\frac1p-\frac mn$ if the right-hand side is positive, and it is continuous if the right-hand side is negative. For $m=1$ these are the inequalities of [](#sec-sobolev-inequalities) and [](#sec-morrey-inequality), and the
general case follows by applying them repeatedly to the derivatives. In the limiting case $mp=n$ the function belongs to $L^q$ for all finite $q\ge p$. It is continuous for $p=1$, but it can be unbounded for $p>1$.

This page contains:

* the Sobolev inequality of higher order ({prf:ref}`thm-sobolev-inequality-higher-order`), and the embeddings of $W^{k,p}(\Omega)$ into $W^{j,q}(\Omega)$ and into spaces of functions with Hölder continuous derivatives ({prf:ref}`thm-sobolev-embeddings-higher-order`);
* the limiting case ({prf:ref}`thm-critical-embedding-order-n` and {prf:ref}`ex-critical-embedding-fails`), and the regularity of the functions with sufficiently many weak derivatives on an arbitrary open set ({prf:ref}`prop-sobolev-interior-continuity`);
* compact embeddings ({prf:ref}`thm-compact-embeddings-higher-order`);
* inequalities that bound the derivatives of intermediate orders by those of the highest order and the function itself ({prf:ref}`thm-interpolation-zero-boundary-higher-order` and {prf:ref}`thm-interpolation-lipschitz-domains`), with a lemma on compact operators ({prf:ref}`lem-compact-operator-interpolation`);
* products of functions in $W^{k,p}(\Omega)$ for $kp>n$ ({prf:ref}`thm-sobolev-algebra`).

**Conventions.** The conventions are those of [](#sec-sobolev-spaces) and [](#sec-sobolev-spaces-higher-order). Lipschitz domains are defined in {prf:ref}`def-lipschitz-domain`. For $p=\infty$ we read $n/p$ and $\frac1p$ as $0$, and the condition $mp>n$ as true for $m\ge1$.

## Embeddings

:::{prf:theorem} Sobolev inequality of higher order
:label: thm-sobolev-inequality-higher-order

Let $m\ge1$ and $1\le p<\infty$ with $mp<n$, and let $q=\frac{np}{n-mp}$, so that $\frac1q=\frac1p-\frac mn$. There is a constant $C$ that depends only on $n$, $m$, and $p$ such that
$$
\|u\|_q\le C\,|u|_{m,p}\qquad\text{for all }u\in W^{m,p}_0(\Omega).
$$
In particular this holds for all $u\in W^{m,p}(\mathbb{R}^n)$.
:::

:::{prf:proof}
We use induction on $m$. For $m=1$ this is {prf:ref}`thm-gagliardo-nirenberg-sobolev`. Let $m\ge2$, and let $u$ be a test function on $\Omega$. For $\frac1r=\frac1p-\frac{m-1}n$ the claim for $m-1$ gives $\|\partial_iu\|_r\le C\,|\partial_iu|_{m-1,p}\le C\,|u|_{m,p}$ for all $i$. As $\frac1r=\frac1q+\frac1n>\frac1n$, we have $r<n$ and $r^*=q$. So
$$
\|u\|_q\le S\,\|\nabla u\|_r\le S\sum_{i=1}^n\|\partial_iu\|_r\le nSC\,|u|_{m,p}
$$
by {prf:ref}`thm-gagliardo-nirenberg-sobolev`. If $u\in W^{m,p}_0(\Omega)$ is the limit of a sequence of test functions in $W^{m,p}(\Omega)$, this sequence is a Cauchy sequence in $L^q(\Omega)$ by the inequality, so it converges there. The limit is $u$, because the sequence converges to $u$ in $L^p(\Omega)$, and the inequality holds for $u$. For $\Omega=\mathbb{R}^n$ we use that
$W^{m,p}_0(\mathbb{R}^n)=W^{m,p}(\mathbb{R}^n)$ ({prf:ref}`prop-sobolev-zero-higher-order`(4)).
:::

:::{prf:theorem} Embeddings of higher order
:label: thm-sobolev-embeddings-higher-order

Let $\Omega$ be $\mathbb{R}^n$ or a bounded Lipschitz domain, let $0\le j<k$ and $m=k-j$, and let $1\le p\le\infty$.

1. If $mp<n$ and $p\le q\le\frac{np}{n-mp}$, then $W^{k,p}(\Omega)\subseteq W^{j,q}(\Omega)$, and there is a constant $C$ with $\|u\|_{j,q}\le C\,\|u\|_{k,p}$ for all $u\in W^{k,p}(\Omega)$.
1. If $mp=n$ and $p\le q<\infty$, the same holds.
1. Let $mp>n$, and let $0<\alpha\le1$ be such that $\alpha\le m-n/p$. If $\alpha=1$, suppose moreover that $p=\infty$ or $(m-1)p\ne n$. There is a constant $C$ such that every $u\in W^{k,p}(\Omega)$ is equal almost everywhere to a $j$ times continuously differentiable function on $\Omega$, which we denote by $u$ too, with
   $$
   |\partial^\beta u(x)|\le C\,\|u\|_{k,p}\qquad\text{and}\qquad|\partial^\beta u(x)-\partial^\beta u(y)|\le C\,\|u\|_{k,p}\,|x-y|^\alpha
   $$
   for all $|\beta|\le j$ and $x,y\in\Omega$. If $\Omega=\mathbb{R}^n$ and $p<\infty$, then $\partial^\beta u(x)\to0$ for $|x|\to\infty$ and $|\beta|\le j$.

The constants depend only on $\Omega$, $j$, $k$, $p$, and on $q$ or $\alpha$.
:::

:::{prf:proof}
For $|\beta|\le j$ and $u\in W^{k,p}(\Omega)$ we have $\partial^\beta u\in W^{m,p}(\Omega)$ with norm at most $\|u\|_{k,p}$ ({prf:ref}`prop-sobolev-higher-order-recursion`). So in (1) and (2) we can assume that $j=0$. Let $v\in W^{m,p}(\Omega)$. All constants $C$ in this proof are independent of $v$. If $l\ge1$ and $1\le r<n$, then
$$
\|w\|_{l-1,r^*}\le C\,\|w\|_{l,r}\qquad\text{for all }w\in W^{l,r}(\Omega),\text{ where }\tfrac1{r^*}=\tfrac1r-\tfrac1n,
$$
as we see from the embedding of $W^{1,r}(\Omega)$ in $L^{r^*}(\Omega)$ for the derivatives of $w$ of orders less than $l$ ({prf:ref}`cor-sobolev-embeddings`(1) for $\Omega=\mathbb{R}^n$ and {prf:ref}`thm-sobolev-embeddings-lipschitz`(1) for bounded Lipschitz domains). For $0\le i\le m$ let $\frac1{p_i}=\frac1p-\frac in$.

(1) For $i<m$ we have $\frac1{p_i}\ge\frac1p-\frac{m-1}n>\frac1n$, so $p_i<n$ and $p_{i+1}=p_i^*$. We apply the inequality $m$ times and get $\|v\|_{p_m}\le C\,\|v\|_{m,p}$, where $p_m=\frac{np}{n-mp}$. For $p\le q\le p_m$ Hölder's inequality gives $\|v\|_q\le\max(\|v\|_p,\|v\|_{p_m})$.

(2) If $n=1$ and $\Omega=\mathbb{R}$, then $m=p=1$, and $|v(x)|\le2\,\|v\|_{1,1}$ for almost all $x$ by {prf:ref}`thm-sobolev-one-variable`(3) with $\ell=1$. As $v\in L^1(\mathbb{R})$, this proves the claim. In the other cases $p_{m-1}=n$, and $p_i<n$ for $i<m-1$. We apply the inequality $m-1$ times and get $\|v\|_{1,n}\le C\,\|v\|_{m,p}$. So $\|v\|_q\le C\,\|v\|_{m,p}$ for $n\le q<\infty$ by the embeddings of $W^{1,n}(\Omega)$ in {prf:ref}`cor-sobolev-embeddings`(1) and {prf:ref}`thm-sobolev-embeddings-lipschitz`(1). As $v\in L^p(\Omega)$ and $p\le n$,
this holds for $p\le q\le n$ too, by Hölder's inequality.

(3) We first show, by induction on $m$, that $v$ is equal almost everywhere to a continuous function for which the two inequalities hold with $\beta=0$. Let $r=\frac n{1-\alpha}$, and $r=\infty$ for $\alpha=1$. Then $n<r\le\infty$ and $\alpha=1-n/r$.

Let $p\ge r$. As $v\in W^{1,p}(\Omega)$ and $p>n$, {prf:ref}`thm-morrey-inequality`(3) and {prf:ref}`thm-sobolev-embeddings-lipschitz`(2) give a continuous representative of $v$ that is bounded by $C\,\|v\|_{1,p}$ and satisfies $|v(x)-v(y)|\le C\,\|v\|_{1,p}\,|x-y|^{1-n/p}$. Here $1-n/p\ge\alpha$, so the second inequality holds for $|x-y|\le1$, and for
$|x-y|>1$ it follows from the bound for $|v|$.

Let $p<r$. From $1-n/r=\alpha\le m-n/p$ we get
$$
\frac1r\ge\frac1p-\frac{m-1}n.
$$
As $\frac1r<\frac1p$, it follows that $m\ge2$. We claim that $\|w\|_r\le C\,\|w\|_{m-1,p}$ for all $w\in W^{m-1,p}(\Omega)$. If $(m-1)p<n$, this is (1). If $(m-1)p=n$, then $\alpha<1$ by assumption, so $r<\infty$, and the claim is (2). If $(m-1)p>n$, the functions $w$ are bounded by $C\,\|w\|_{m-1,p}$ by the induction hypothesis, and as
$w\in L^p(\Omega)$ and $p<r\le\infty$, the claim follows. We apply the claim to $v$ and to $\partial_1v,\dots,\partial_nv$, and we get $v\in W^{1,r}(\Omega)$ with $\|v\|_{1,r}\le C\,\|v\|_{m,p}$. As $r>n$, {prf:ref}`thm-morrey-inequality`(3) and {prf:ref}`thm-sobolev-embeddings-lipschitz`(2) for the exponent $r$ give the inequalities for $v$, with $\alpha=1-n/r$.

If $\Omega=\mathbb{R}^n$ and $p<\infty$, the continuous representative of $v$ tends to $0$ at infinity. To see this we choose $\alpha<1$. Then $v$ belongs to $W^{1,p}(\mathbb{R}^n)$ with $n<p<\infty$, or to $W^{1,r}(\mathbb{R}^n)$ with $n<r<\infty$, and {prf:ref}`thm-morrey-inequality`(3) applies.

For general $j$ we apply this to $v=\partial^\beta u$ for all $|\beta|\le j$. These functions are equal almost everywhere to continuous functions $g_\beta$. By {prf:ref}`prop-higher-weak-derivative-properties`(7) the function $g_0$ is $j$ times continuously differentiable with $\partial^\beta g_0=g_\beta$.
:::

If $\Omega$ is bounded, (1) and (2) hold also for $1\le q<p$, because then $\|\cdot\|_q\le|\Omega|^{1/q-1/p}\|\cdot\|_p$. If $\Omega$ is any open set and $p<\infty$, the theorem for $\mathbb{R}^n$ applies to the functions in $W^{k,p}_0(\Omega)$, extended by zero ({prf:ref}`prop-sobolev-zero-higher-order`(1)). In (3) the difference
$m-n/p$ can be greater than $1$. Then $\alpha=1$ is allowed, and the derivatives of order at most $j$ are Lipschitz functions.

## The limiting case

:::{prf:theorem} Functions with $n$ derivatives in $L^1$
:label: thm-critical-embedding-order-n

Every $u\in W^{n,1}(\mathbb{R}^n)$ is equal almost everywhere to a continuous function, which we denote by $u$ too, with $u(x)\to0$ for $|x|\to\infty$ and
$$
|u(x)|\le\int_{\mathbb{R}^n}|\partial_1\partial_2\cdots\partial_nu|\,dy\qquad\text{for all }x\in\mathbb{R}^n.
$$
If $k\ge n$, every $u\in W^{k,1}(\mathbb{R}^n)$ is equal almost everywhere to a $k-n$ times continuously differentiable function whose derivatives of orders at most $k-n$ are bounded by $\|u\|_{k,1}$ and tend to $0$ at infinity.
:::

:::{prf:proof}
Let $\varphi$ be a test function on $\mathbb{R}^n$. By integrating over one variable after the other we get
$$
\varphi(x)=\int_{-\infty}^{x_1}\cdots\int_{-\infty}^{x_n}\partial_1\cdots\partial_n\varphi(y)\,dy_n\cdots dy_1,\quad\text{so}\quad\sup|\varphi|\le\|\partial_1\cdots\partial_n\varphi\|_1.
$$
Let $(\varphi_i)$ be a sequence of test functions that converges to $u$ in $W^{n,1}(\mathbb{R}^n)$ ({prf:ref}`prop-sobolev-zero-higher-order`(4)). By the inequality for $\varphi_i-\varphi_l$ it is a Cauchy sequence for uniform convergence. Its uniform limit is continuous, tends to $0$ at infinity, and is equal to $u$ almost everywhere, because
$\varphi_i\to u$ in $L^1(\mathbb{R}^n)$. The inequality for $\varphi_i$ gives the one for $u$.

Let $u\in W^{k,1}(\mathbb{R}^n)$ with $k\ge n$. For $|\beta|\le k-n$ we have $\partial^\beta u\in W^{n,1}(\mathbb{R}^n)$ ({prf:ref}`prop-sobolev-higher-order-recursion`), and the first part applies to this function. The claim follows from {prf:ref}`prop-higher-weak-derivative-properties`(7).
:::

:::{prf:example} Unbounded functions in the limiting case
:label: ex-critical-embedding-fails

Let $m\ge1$ and $1<p<\infty$ with $mp=n$. Then $m<n$, so $n\ge2$. Let $f(x)=\log(1/|x|)$ for $0<|x|<1/e$, let $\zeta$ be a test function on the ball $|x|<1/e$ that is equal to $1$ near $0$, and let $u=\zeta\log f$, with the value $0$ for $|x|\ge1/e$. This function is unbounded near $0$, and we show that it belongs to $W^{m,p}(\mathbb{R}^n)$.

For $|\alpha|\ge1$ the derivative $\partial^\alpha f$ is homogeneous of degree $-|\alpha|$, so $|\partial^\alpha f|\le C\,|x|^{-|\alpha|}$. By the chain rule $\partial^\alpha(\log f)$ is a linear combination of products $f^{-i}\,\partial^{\alpha^1}f\cdots\partial^{\alpha^i}f$ with $i\ge1$ and $\alpha^1+\dots+\alpha^i=\alpha$, where all $|\alpha^l|\ge1$. As $f>1$, this gives
$$
|\partial^\alpha(\log f)(x)|\le\frac{C}{|x|^{|\alpha|}\log(1/|x|)}\qquad\text{for all }|\alpha|\ge1.
$$
For $|\alpha|\le m$ the $p$-th power of the right-hand side is integrable near $0$, because $|\alpha|p\le mp=n$ and
$$
\int_0^{1/e}\frac{dr}{r\,(\log(1/r))^p}=\int_1^\infty\frac{ds}{s^p}<\infty.
$$
So $u$ and its classical derivatives of orders at most $m$ on $\mathbb{R}^n\setminus\{0\}$ belong to $L^p$. They are the weak derivatives of $u$ on $\mathbb{R}^n$: if we integrate $\partial^\alpha u\,\partial_i\varphi$ with $|\alpha|\le m-1$ and a test function $\varphi$ by parts on the set $|x|>\delta$, the boundary terms are at most a constant times
$\delta^{n-1}(\delta^{-(m-1)}+\log\log(1/\delta))$, and this tends to $0$ for $\delta\to0$, because $m\le n-1$. The claim follows by {prf:ref}`prop-higher-weak-derivative-properties`(2).

Hence for $p>1$ the case $q=\infty$ is excluded in {prf:ref}`thm-sobolev-embeddings-higher-order`(2) for good reason. The exception for $\alpha=1$ in (3) is needed for $p>1$ as well. The function $v(x)=x_1u(x)$ belongs to $W^{m+1,p}(\mathbb{R}^n)$, by the same estimates, but $\partial_1v=u+x_1\,\partial_1u$ is unbounded near $0$, because $|x_1\,\partial_1u|$ is bounded there. So $v$ is
not equal almost everywhere to a Lipschitz function. For $p=1$ and $\Omega=\mathbb{R}^n$ neither restriction is needed, by {prf:ref}`thm-critical-embedding-order-n`.
:::

For $kp>n$ the functions in $W^{k,p}(\Omega)$ need not be bounded if $\Omega$ is an arbitrary open set, but they are continuous on $\Omega$.

:::{prf:proposition} Classical derivatives in the interior
:label: prop-sobolev-interior-continuity

Let $1\le p\le\infty$, $u\in W^{k,p}(\Omega)$, and $j\ge0$. If $k-j>n/p$, or if $p=1$ and $k-j\ge n$, then $u$ is equal almost everywhere to a $j$ times continuously differentiable function on $\Omega$. If $u\in W^{k,p}(\Omega)$ for all $k\ge0$, then $u$ is equal almost everywhere to an infinitely differentiable function on $\Omega$.
:::

:::{prf:proof}
Let $B$ be an open ball whose closure is contained in $\Omega$, and let $\zeta$ be a test function on $\Omega$ that is equal to $1$ on $B$ ({prf:ref}`lem-smooth-partition-of-unity`). If $p=\infty$, we choose a real number $q$ with $k-j>n/q$; as $\zeta u$ has compact support, it belongs to $W^{k,q}(\Omega)$. So we can assume that $p<\infty$. By
{prf:ref}`prop-sobolev-zero-higher-order`(3) and (1) we have $\zeta u\in W^{k,p}_0(\Omega)$, and the extension of $\zeta u$ by zero belongs to $W^{k,p}(\mathbb{R}^n)$. By {prf:ref}`thm-sobolev-embeddings-higher-order`(3) or {prf:ref}`thm-critical-embedding-order-n` it is equal almost everywhere to a $j$ times continuously differentiable function. Hence $u$ is equal
almost everywhere on $B$ to a $j$ times continuously differentiable function $g_B$. For two such balls $B$ and $B'$ the continuous functions $g_B$ and $g_{B'}$ agree almost everywhere on $B\cap B'$, so they agree everywhere there. So the functions $g_B$ define a $j$ times continuously differentiable function on $\Omega$ that is equal to $u$ almost everywhere. It does not depend on
$j$, because $u$ has at most one continuous representative. This proves the last claim.
:::

## Compactness

:::{prf:theorem} Compact embeddings of higher order
:label: thm-compact-embeddings-higher-order

Let $\Omega$ be a bounded Lipschitz domain, let $0\le j<k$ and $m=k-j$, and let $1\le p\le\infty$.

1. If $mp<n$ and $1\le q<\frac{np}{n-mp}$, or if $mp\ge n$ and $1\le q<\infty$, the inclusion of $W^{k,p}(\Omega)$ in $W^{j,q}(\Omega)$ is a compact operator.
1. If $mp>n$, every bounded sequence in $W^{k,p}(\Omega)$ has a subsequence whose derivatives of orders at most $j$ converge uniformly on $\Omega$. So the inclusion of $W^{k,p}(\Omega)$ in $W^{j,\infty}(\Omega)$ is a compact operator.

In particular the inclusion of $W^{k,p}(\Omega)$ in $W^{k-1,p}(\Omega)$ is a compact operator for $1\le p\le\infty$. If $p<\infty$, all this holds for $W^{k,p}_0(\Omega)$ in the place of $W^{k,p}(\Omega)$ if $\Omega$ is any bounded open set.
:::

:::{prf:proof}
(1) If the inclusion of $W^{m,p}(\Omega)$ in $L^q(\Omega)$ is compact, a bounded sequence $(u_i)$ in $W^{k,p}(\Omega)$ has a subsequence for which all $(\partial^\beta u_i)$ with $|\beta|\le j$ converge in $L^q(\Omega)$, because these sequences are bounded in $W^{m,p}(\Omega)$ ({prf:ref}`prop-sobolev-higher-order-recursion`). So the subsequence is a Cauchy sequence in the
Banach space $W^{j,q}(\Omega)$. Hence we can assume that $j=0$.

For $m=1$ this is {prf:ref}`thm-rellich-kondrachov-lipschitz`(1). Let $m\ge2$. We show that $W^{m,p}(\Omega)$ is continuously included in $W^{1,s}(\Omega)$ for some $s$ such that the inclusion of $W^{1,s}(\Omega)$ in $L^q(\Omega)$ is compact by {prf:ref}`thm-rellich-kondrachov-lipschitz`(1). If $(m-1)p<n$, let $\frac1s=\frac1p-\frac{m-1}n$, and apply
{prf:ref}`thm-sobolev-embeddings-higher-order`(1). Then either $mp<n$, $s<n$, and $q<\frac{np}{n-mp}=s^*$, or $mp\ge n$ and $s\ge n$. If $(m-1)p\ge n$ and $p<\infty$, let $s=\max(n,p)$, and apply {prf:ref}`thm-sobolev-embeddings-higher-order`(2) or (3); in the case of (3) the functions in $W^{m-1,p}(\Omega)$ are bounded and belong to $L^p(\Omega)$, so they belong to $L^s(\Omega)$. If $p=\infty$, let $s=\infty$.

(2) Let $(u_i)$ be a bounded sequence in $W^{k,p}(\Omega)$. By {prf:ref}`thm-sobolev-embeddings-higher-order`(3) for some $\alpha<1$ the functions $\partial^\beta u_i$ with $|\beta|\le j$ are uniformly bounded, and they are Hölder continuous with the exponent $\alpha$ and a common constant. So they extend to continuous functions on the compact set $\overline\Omega$, and these are
equicontinuous. By {prf:ref}`cor-arzela-ascoli-sequences` there is a subsequence for which all of them converge uniformly.

For the inclusion of $W^{k,p}(\Omega)$ in $W^{k-1,p}(\Omega)$ we have $m=1$ and $q=p$. If $p<n$, then $p<\frac{np}{n-p}$, and (1) applies. If $n\le p<\infty$, (1) applies as well, and for $p=\infty$ we use (2).

Let $\Omega$ be any bounded open set and $p<\infty$. Let $B$ be an open ball that contains $\Omega$, which is a Lipschitz domain ({prf:ref}`ex-lipschitz-domains`(2)). The extension by zero is a linear isometry of $W^{k,p}_0(\Omega)$ into $W^{k,p}(B)$ ({prf:ref}`prop-sobolev-zero-higher-order`(1)). We compose it with the inclusions for $B$ and the restriction to $\Omega$.
:::

## Derivatives of intermediate orders

A compact operator that is followed by an injective one satisfies an inequality of the following kind.

:::{prf:lemma} Interpolation by compactness
:label: lem-compact-operator-interpolation

Let $X$, $Y$, and $Z$ be Banach spaces, let $T\colon X\to Y$ be a compact operator, and let $S\colon Y\to Z$ be an injective bounded operator. For every $\varepsilon>0$ there is a constant $C$ such that
$$
\|Tx\|\le\varepsilon\,\|x\|+C\,\|STx\|\qquad\text{for all }x\in X.
$$
:::

:::{prf:proof}
Suppose that this is false for some $\varepsilon>0$. Then for every $i\ge1$ there is $x_i\in X$ with $\|Tx_i\|>\varepsilon\,\|x_i\|+i\,\|STx_i\|$. In particular $Tx_i\ne0$, and we can assume that $\|Tx_i\|=1$. Then $\|x_i\|<1/\varepsilon$ and $\|STx_i\|<1/i$. As $T$ is compact, a subsequence of $(Tx_i)$ converges to some $y\in Y$. We have $\|y\|=1$, and
$Sy=\lim STx_i=0$, so $y=0$ because $S$ is injective, a contradiction.
:::

:::{prf:theorem} Intermediate derivatives of functions with boundary values zero
:label: thm-interpolation-zero-boundary-higher-order

Let $1\le p<\infty$ and $0<j<k$. There is a constant $C$ that depends only on $n$ and $k$ such that for all $u\in W^{k,p}_0(\Omega)$ and all $\varepsilon>0$
$$
|u|_{j,p}\le C\,|u|_{k,p}^{j/k}\,\|u\|_p^{1-j/k}\qquad\text{and}\qquad|u|_{j,p}\le\varepsilon\,|u|_{k,p}+C\,\varepsilon^{-j/(k-j)}\,\|u\|_p.
$$
In particular this holds for all $u\in W^{k,p}(\mathbb{R}^n)$.
:::

:::{prf:proof}
All terms are continuous in $u$ for the norm of $W^{k,p}(\Omega)$, so we can assume that $u$ is a test function, extended by zero to $\mathbb{R}^n$. Let $v$ be a test function on $\mathbb{R}^n$, $1\le i\le n$, and $\delta>0$. By Taylor's formula with integral remainder
$$
v(x+\delta e_i)-v(x)=\delta\,\partial_iv(x)+\int_0^\delta(\delta-s)\,\partial_i^2v(x+se_i)\,ds.
$$
We divide by $\delta$ and take norms in $L^p(\mathbb{R}^n)$. As translations preserve the norm, Minkowski's inequality for integrals gives
$$
\|\partial_iv\|_p\le\frac2\delta\,\|v\|_p+\frac\delta2\,\|\partial_i^2v\|_p.
$$
If $v\ne0$, then $\partial_i^2v\ne0$, because $v$ has compact support. So we can choose $\delta=2\,\|v\|_p^{1/2}\,\|\partial_i^2v\|_p^{-1/2}$, and we get
$$
\|\partial_iv\|_p\le2\,\|v\|_p^{1/2}\,\|\partial_i^2v\|_p^{1/2}.
$$

Let $a_l=|u|_{l,p}$ for $0\le l\le k$. Every multi-index of order $l$ with $1\le l\le k-1$ is of the form $\beta+e_i$ with $|\beta|=l-1$, and the last inequality for $v=\partial^\beta u$ gives $\|\partial^{\beta+e_i}u\|_p\le2\,(a_{l-1}a_{l+1})^{1/2}$. We sum over the multi-indices of order $l$. So there is a constant $c\ge1$ that depends only on $n$ and $k$ with
$$
a_l\le c\,(a_{l-1}\,a_{l+1})^{1/2}\qquad(1\le l\le k-1).
$$
If $u\ne0$, all $a_l$ are positive, again because $u$ has compact support. The numbers $b_l=c^{l^2}a_l$ satisfy $b_l\le(b_{l-1}b_{l+1})^{1/2}$, because $\frac12\bigl((l-1)^2+(l+1)^2\bigr)=l^2+1$. This says that $l\mapsto\log b_l$ is convex on $\{0,\dots,k\}$, so $b_j\le b_0^{1-j/k}\,b_k^{j/k}$. Hence $a_j\le c^{jk-j^2}\,a_0^{1-j/k}\,a_k^{j/k}$, which is the first
inequality.

Let $\theta=j/k$, and let $C$ be the constant of the first inequality. By the inequality $s^\theta t^{1-\theta}\le s+t$ for $s,t\ge0$ we have
$$
C\,a_k^\theta\,a_0^{1-\theta}=(\varepsilon a_k)^\theta\,\bigl(C^{1/(1-\theta)}\,\varepsilon^{-\theta/(1-\theta)}\,a_0\bigr)^{1-\theta}\le\varepsilon\,a_k+C^{1/(1-\theta)}\,\varepsilon^{-\theta/(1-\theta)}\,a_0,
$$
and $\theta/(1-\theta)=j/(k-j)$. As $C=c^{jk-j^2}\ge1$, the constant $C^{1/(1-\theta)}$ serves for both inequalities. For $\Omega=\mathbb{R}^n$ we use {prf:ref}`prop-sobolev-zero-higher-order`(4).
:::

:::{prf:theorem} Intermediate derivatives on Lipschitz domains
:label: thm-interpolation-lipschitz-domains

Let $\Omega$ be a bounded Lipschitz domain, let $1\le p\le\infty$, and let $k\ge1$. For every $\varepsilon>0$ there is a constant $C$ such that
$$
\|u\|_{k-1,p}\le\varepsilon\,|u|_{k,p}+C\,\|u\|_p\qquad\text{for all }u\in W^{k,p}(\Omega).
$$
So $\|u\|_p+|u|_{k,p}$ is an equivalent norm on $W^{k,p}(\Omega)$.
:::

:::{prf:proof}
We can assume that $\varepsilon\le1$. By {prf:ref}`thm-compact-embeddings-higher-order` the inclusion of $W^{k,p}(\Omega)$ in $W^{k-1,p}(\Omega)$ is compact, and the inclusion of $W^{k-1,p}(\Omega)$ in $L^p(\Omega)$ is injective and bounded. So {prf:ref}`lem-compact-operator-interpolation` gives a constant $C$ such that
$$
\|u\|_{k-1,p}\le\frac\varepsilon2\,\|u\|_{k,p}+C\,\|u\|_p\le\frac12\,\|u\|_{k-1,p}+\frac\varepsilon2\,|u|_{k,p}+C\,\|u\|_p.
$$
We subtract $\frac12\|u\|_{k-1,p}$ and multiply by $2$. The last claim follows from $\|u\|_{k,p}\le\|u\|_{k-1,p}+|u|_{k,p}$.
:::

## Products

:::{prf:theorem} Products of Sobolev functions
:label: thm-sobolev-algebra

Let $\Omega$ be $\mathbb{R}^n$ or a bounded Lipschitz domain, and let $1\le p<\infty$ and $kp>n$. There is a constant $C$ such that for all $u,v\in W^{k,p}(\Omega)$ the product $uv$ belongs to $W^{k,p}(\Omega)$, with
$$
\|uv\|_{k,p}\le C\,\|u\|_{k,p}\,\|v\|_{k,p}\quad\text{and}\quad\partial^\alpha(uv)=\sum_{\beta\le\alpha}\binom\alpha\beta\,\partial^\beta u\;\partial^{\alpha-\beta}v\quad(|\alpha|\le k).
$$
:::

:::{prf:proof}
We first show that there is a constant $C$ with
$$
\|\partial^\beta u\;\partial^\gamma v\|_p\le C\,\|u\|_{k,p}\,\|v\|_{k,p}\qquad\text{for all }u,v\in W^{k,p}(\Omega)\text{ and }|\beta|+|\gamma|\le k.
$$
Let $a=|\beta|$ and $b=|\gamma|$. Then $\partial^\beta u\in W^{k-a,p}(\Omega)$ and $\partial^\gamma v\in W^{k-b,p}(\Omega)$, with norms at most $\|u\|_{k,p}$ and $\|v\|_{k,p}$ ({prf:ref}`prop-sobolev-higher-order-recursion`). If $(k-a)p>n$, then $\partial^\beta u$ is bounded by $C\,\|u\|_{k,p}$ ({prf:ref}`thm-sobolev-embeddings-higher-order`(3)), and the claim follows. The case
$(k-b)p>n$ is the same. Suppose that $(k-a)p\le n$ and $(k-b)p\le n$. Then $a,b\ge1$, and as $a+b\le k$, we have $a,b<k$. Let
$$
A=\frac1p-\frac{k-a}n\ge0,\qquad B=\frac1p-\frac{k-b}n\ge0,\qquad s=\frac12\Bigl(\frac1p-A-B\Bigr).
$$
From $a+b\le k$ and $kp>n$ we get $A+B=\frac2p-\frac{2k-a-b}n\le\frac2p-\frac kn<\frac1p$, so $s>0$. Let $\frac1q=A+s$ and $\frac1r=B+s$. Then $\frac1q+\frac1r=\frac1p$, so $p\le q<\infty$ and $p\le r<\infty$. As $\frac1q>A$ and $\frac1r>B$, {prf:ref}`thm-sobolev-embeddings-higher-order`(1) and (2) give $\|\partial^\beta u\|_q\le C\,\|u\|_{k,p}$ and
$\|\partial^\gamma v\|_r\le C\,\|v\|_{k,p}$. The claim follows by Hölder's inequality.

If $u$ and $v$ are infinitely differentiable on $\Omega$, the formula for $\partial^\alpha(uv)$ is the classical Leibniz rule, and the claim gives the inequality for the norms. For general $u$ and $v$ the Meyers–Serrin theorem ({prf:ref}`thm-meyers-serrin`) gives sequences $(u_i)$ and $(v_i)$ of infinitely differentiable functions that converge to $u$ and $v$ in $W^{k,p}(\Omega)$. By the claim
$\partial^\beta u_i\,\partial^{\alpha-\beta}v_i\to\partial^\beta u\,\partial^{\alpha-\beta}v$ in $L^p(\Omega)$ for $\beta\le\alpha$ and $|\alpha|\le k$. So {prf:ref}`prop-higher-weak-derivative-properties`(5) gives the formula for $uv$, and the inequality follows.
:::

So $W^{k,p}(\Omega)$ is a commutative algebra for $kp>n$, and $C\,\|\cdot\|_{k,p}$ is an equivalent norm on it that is submultiplicative.

% history

Sobolev's paper of 1938 treats derivatives of any order $l$ from the start: functions on
$\mathbb{R}^n$ whose derivatives up to the order $l$ are integrable to a power $p>1$ on bounded
regions, with $lp<n$, are integrable there to the power $q$ with $1/q=1/p-l/n$
{cite:p}`Sobolev1938`. The derivation by repeated application of the inequalities of first order
is that of the books of Gilbarg and Trudinger {cite:p}`GilbargTrudinger2001` and of Brezis
{cite:p}`Brezis2011`. Nirenberg stated in his lectures, published in 1959, inequalities between
the norms of the derivatives of order $j$, those of order $m$, and the function itself, for all
exponents for which they are possible on $\mathbb{R}^n$ up to two exceptional cases, and he
reported that Gagliardo had proved almost equivalent results {cite:p}`Nirenberg1959`. The first
inequality of {prf:ref}`thm-interpolation-zero-boundary-higher-order` is the case of equal
exponents.

Ehrling proved in 1954 inequalities between integrals of squares of the derivatives of functions
that are smooth up to the boundary of a domain, among them one like that of
{prf:ref}`thm-interpolation-lipschitz-domains`, and he used them in the study of eigenvalue
problems for elliptic operators of higher order {cite:p}`Ehrling1954`. Brezis gives
{prf:ref}`lem-compact-operator-interpolation` as an exercise, with the title *A lemma of J.-L.
Lions* {cite:p}`Brezis2011`.

Behzadan and Holst examined in 2021 under which conditions the product of two functions in Sobolev
spaces belongs to a third one, for derivatives of integer and of fractional order. They pointed
out that multiplication theorems of Zolesio of 1977 had been cited in slightly greater generality
than they were proved, and they gave a counterexample for derivatives of fractional order
{cite:p}`BehzadanHolst2021`.

% formalisation-note

Most of the results of this page are formalised, at least in part, in Tau Ceti by the Tau Ceti contributors. The embeddings and the compactness for bounded Lipschitz domains are in the folder `LipschitzDomain/Wkp` of `TauCeti/Analysis/Sobolev`. Other results are in its folder `Wkp`: the inequality of {prf:ref}`thm-sobolev-inequality-higher-order` is in `SobolevEmbedding.lean`, the
limiting case in `CriticalEmbedding.lean`, continuous derivatives in `ContDiffRepresentative.lean`, the inequality for the gradient and the second derivatives in `Interpolation.lean`, and the products on $\mathbb{R}^n$ in `Algebra.lean`. The Hölder embeddings on $\mathbb{R}^n$ for $1<p<\infty$ are derived from those of the Bessel potential spaces, in `BesselPotential/Holder.lean`.
{prf:ref}`lem-compact-operator-interpolation` is in the file `Ehrling.lean` of the folder `TauCeti/Analysis/Normed/Operator/Compact`, where it carries the name of Ehrling.
