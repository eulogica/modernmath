(sec-sobolev-inequalities)=
# Sobolev inequalities

A function in $W^{1,p}(\mathbb{R}^n)$ with $p<n$ is integrable to a power greater than $p$. More precisely, for $n\ge2$ and $1\le p<n$ there is a constant $C$ such that
$$
\|u\|_{p^*}\le C\,\|\nabla u\|_p\qquad\text{with}\qquad\frac1{p^*}=\frac1p-\frac1n
$$
for all test functions $u$ on $\mathbb{R}^n$. In contrast to the constant of the Poincaré inequality ({prf:ref}`thm-poincare-inequality`), the constant $C$ does not depend on the support of $u$. The inequality is the source of the embeddings of Sobolev spaces
into the spaces $L^q$. The case $p>n$, in which the functions are continuous, is treated on [](#sec-morrey-inequality), and finer results for $p=n$ are on [](#sec-trudinger-inequality).

This page contains:

* the exponent $p^*$ ({prf:ref}`def-sobolev-conjugate-exponent`) and the reasons why no other exponent is possible ({prf:ref}`prop-sobolev-scaling` and {prf:ref}`ex-sobolev-exponent-optimal`);
* the Gagliardo–Nirenberg–Sobolev inequality ({prf:ref}`thm-gagliardo-nirenberg-sobolev`), which rests on an inequality for products of functions that each omit one variable ({prf:ref}`lem-products-omitting-variables`);
* inequalities that bound a norm of $u$ by a product of powers of norms of $u$ and $\nabla u$ ({prf:ref}`thm-gagliardo-nirenberg-interpolation`), among them Ladyzhenskaya's inequality ({prf:ref}`cor-ladyzhenskaya-inequality`);
* the embeddings into $L^q$ ({prf:ref}`cor-sobolev-embeddings`), their compactness for $q<p^*$ ({prf:ref}`thm-sobolev-compact-embeddings`), and the lack of compactness for $q=p^*$ and on some unbounded sets ({prf:ref}`prop-sobolev-embeddings-not-compact`).

**Conventions.** The conventions are those of [](#sec-sobolev-spaces). In addition, $|E|$ is the Lebesgue measure of a measurable set $E\subseteq\mathbb{R}^n$. We assume $n\ge2$, because no $p$ satisfies $1\le p<n$ if $n=1$; functions of one
variable are treated in {prf:ref}`thm-sobolev-one-variable`. The set $\Omega$ is arbitrary unless something else is said, and it can be $\mathbb{R}^n$; recall that $W^{1,p}_0(\mathbb{R}^n)=W^{1,p}(\mathbb{R}^n)$ for $1\le p<\infty$
({prf:ref}`prop-sobolev-zero-boundary`). As usual, $1/q=0$ for $q=\infty$.

## The Sobolev inequality

:::{prf:definition} Sobolev conjugate exponent
:label: def-sobolev-conjugate-exponent

Let $1\le p<n$. The *Sobolev conjugate exponent* of $p$ is
$$
p^*=\frac{np}{n-p},\qquad\text{so that}\qquad\frac1{p^*}=\frac1p-\frac1n\quad\text{and}\quad p<p^*<\infty.
$$
:::

The exponent $p^*$ depends on $n$. For $p=1$ it is $n/(n-1)$, and it tends to $\infty$ as $p$ tends to $n$. It is the only exponent for which an inequality between the norms of $u$ and $\nabla u$ can hold on the whole space:

:::{prf:proposition} Scaling
:label: prop-sobolev-scaling

Let $1\le p<\infty$, $1\le q\le\infty$, and suppose that there is a constant $C$ with $\|u\|_q\le C\|\nabla u\|_p$ for all test functions $u$ on $\mathbb{R}^n$. Then $1/q=1/p-1/n$. So $p\le n$, and $q=p^*$ if $p<n$.
:::

:::{prf:proof}
Let $u\ne0$ be a test function, and for $\lambda>0$ let $u_\lambda(x)=u(\lambda x)$. The substitution $y=\lambda x$ gives $\|u_\lambda\|_q=\lambda^{-n/q}\|u\|_q$ and $\|\nabla u_\lambda\|_p=\lambda^{1-n/p}\|\nabla u\|_p$. So
$\|u\|_q\le C\lambda^{1-n/p+n/q}\|\nabla u\|_p$ for all $\lambda>0$. If the exponent $1-n/p+n/q$ were not $0$, the right-hand side would tend to $0$ for $\lambda\to0$ or for $\lambda\to\infty$, and then $u=0$. Hence $1/q=1/p-1/n$. As $1/q\ge0$, we have $p\le n$.
:::

On bounded sets the norms in $L^q$ with $q<p^*$ are bounded by the norm in $L^{p^*}$, but larger exponents are excluded there too:

:::{prf:example} The exponent cannot be raised
:label: ex-sobolev-exponent-optimal

Let $1\le p<n$ and $p^*<q\le\infty$, let $B$ be the open unit ball of $\mathbb{R}^n$, and let $\zeta$ be a test function on $B$ that is equal to $1$ near $0$. As $n/q<n/p^*=n/p-1$, there is a number $a>0$ with $n/q\le a<n/p-1$. Then $a<n-1$ and
$(a+1)p<n$, so $|x|^{-a}$ belongs to $W^{1,p}(B)$ by {prf:ref}`ex-weak-derivatives`(3). The function $u(x)=\zeta(x)|x|^{-a}$ belongs to $W^{1,p}(B)$ too, and it vanishes outside a compact subset of $B$, so it belongs to $W^{1,p}_0(B)$
({prf:ref}`prop-weak-derivative-properties`(3) and {prf:ref}`prop-sobolev-zero-boundary`(2)). But $u\notin L^q(B)$, because $aq\ge n$ if $q<\infty$ and because $u$ is unbounded if $q=\infty$.
:::

The proof of the Sobolev inequality begins with the case $p=1$. Along each line parallel to an axis a test function is bounded by the integral of a partial derivative, and this bound does not depend on the coordinate along that line. The following lemma combines these $n$ bounds. For $x\in\mathbb{R}^n$ and
$1\le i\le n$ let $\hat x_i\in\mathbb{R}^{n-1}$ be the point that is obtained from $x$ by omitting the $i$-th coordinate.

:::{prf:lemma} Products of functions that omit one variable
:label: lem-products-omitting-variables

Let $f_1,\dots,f_n\colon\mathbb{R}^{n-1}\to[0,\infty)$ be measurable functions. Then
$$
\int_{\mathbb{R}^n}\prod_{i=1}^nf_i(\hat x_i)\,dx\le\prod_{i=1}^n\Bigl(\int_{\mathbb{R}^{n-1}}f_i(y)^{n-1}\,dy\Bigr)^{1/(n-1)},
$$
where $0\cdot\infty=0$ on the right-hand side.
:::

:::{prf:proof}
We use induction on $n$. For $n=2$ the left-hand side is $\iint f_1(x_2)f_2(x_1)\,dx_1dx_2$, and both sides are equal. Suppose that the inequality holds for some $n\ge2$, and let $f_1,\dots,f_{n+1}$ be measurable functions $\mathbb{R}^n\to[0,\infty)$. If one of the integrals
$\int f_i^n\,dy$ is $0$, then $f_i=0$ almost everywhere, and both sides vanish. So we may assume that all of them are positive, and also that they are finite. Let $n'=n/(n-1)$.

We write the points of $\mathbb{R}^{n+1}$ as $(x,t)$ with $x\in\mathbb{R}^n$ and $t\in\mathbb{R}$. The function $f_{n+1}$ depends only on $x$, and the function $f_i$ with $i\le n$ depends on $(\hat x_i,t)$. For almost all $t$ Hölder's inequality ({prf:ref}`thm-lp-spaces`(1)) with the exponents $n$ and $n'$ gives
$$
\int_{\mathbb{R}^n}f_{n+1}(x)\prod_{i=1}^nf_i(\hat x_i,t)\,dx\le\|f_{n+1}\|_n\Bigl(\int_{\mathbb{R}^n}\prod_{i=1}^nf_i(\hat x_i,t)^{n'}\,dx\Bigr)^{1/n'}.
$$
The inductive hypothesis for the functions $f_i(\cdot,t)^{n'}$ bounds the last integral by the product of the numbers $\bigl(\int_{\mathbb{R}^{n-1}}f_i(y,t)^n\,dy\bigr)^{1/(n-1)}$, because $n'(n-1)=n$. As $1/n'=(n-1)/n$, the right-hand side of the display is at most
$\|f_{n+1}\|_n\prod_{i=1}^ng_i(t)$ with $g_i(t)=\bigl(\int_{\mathbb{R}^{n-1}}f_i(y,t)^n\,dy\bigr)^{1/n}$. We integrate over $t$ and apply Hölder's inequality to the $n$ functions $g_1,\dots,g_n$ with all exponents equal to $n$; the inequality for several functions follows by induction from the one for two. Since $\int_{\mathbb{R}}g_i(t)^n\,dt=\|f_i\|_n^n$, this gives the inequality for $n+1$.
:::

:::{prf:theorem} Gagliardo–Nirenberg–Sobolev inequality
:label: thm-gagliardo-nirenberg-sobolev

Let $1\le p<n$. Every $u\in W^{1,p}_0(\Omega)$ belongs to $L^{p^*}(\Omega)$, and
$$
\|u\|_{p^*}\le S\,\|\nabla u\|_p\qquad\text{with}\qquad S=\frac{(n-1)\,p}{2\sqrt n\,(n-p)}.
$$
In particular this holds for all $u\in W^{1,p}(\mathbb{R}^n)$.
:::

:::{prf:proof}
*Step 1: $p=1$, for a continuously differentiable function $u$ on $\mathbb{R}^n$ with compact support.* For $1\le i\le n$ let $F_i(\hat x_i)=\int_{\mathbb{R}}|\partial_iu(x)|\,dx_i$. The number $u(x)$ is the integral of $\partial_iu$ along the line through $x$ in the direction of the
$i$-th axis from $-\infty$ to $x$, and it is also the negative of the integral from $x$ to $\infty$. So $2|u(x)|\le F_i(\hat x_i)$. We multiply these $n$ inequalities, take the power $1/(n-1)$, and obtain
$$
|u(x)|^{n/(n-1)}\le\prod_{i=1}^n\bigl(\tfrac12F_i(\hat x_i)\bigr)^{1/(n-1)}.
$$
{prf:ref}`lem-products-omitting-variables` with $f_i=(\frac12F_i)^{1/(n-1)}$ gives $\int|u|^{n/(n-1)}\,dx\le\prod_i\bigl(\frac12\|\partial_iu\|_1\bigr)^{1/(n-1)}$. We take the power $(n-1)/n$ and use the inequality between the geometric and the arithmetic mean:
$$
\|u\|_{n/(n-1)}\le\frac12\prod_{i=1}^n\|\partial_iu\|_1^{1/n}\le\frac1{2n}\sum_{i=1}^n\|\partial_iu\|_1\le\frac1{2\sqrt n}\,\|\nabla u\|_1,
$$
because $\sum_i|\partial_iu|\le\sqrt n\,|\nabla u|$ by the Cauchy–Schwarz inequality.

*Step 2: $1<p<n$, for a test function $u\ne0$ on $\Omega$.* Let $\gamma=(n-1)p/(n-p)$. As $\gamma>1$, the function $|u|^\gamma$ is continuously differentiable with $|\nabla|u|^\gamma|=\gamma|u|^{\gamma-1}|\nabla u|$. Step 1 and Hölder's inequality give
$$
\begin{aligned}
\Bigl(\int|u|^{\gamma n/(n-1)}\,dx\Bigr)^{(n-1)/n}&\le\frac\gamma{2\sqrt n}\int|u|^{\gamma-1}|\nabla u|\,dx\\
&\le\frac\gamma{2\sqrt n}\Bigl(\int|u|^{(\gamma-1)p'}\,dx\Bigr)^{1/p'}\|\nabla u\|_p.
\end{aligned}
$$
Here $\gamma n/(n-1)=np/(n-p)=p^*$. Also $\gamma-1=n(p-1)/(n-p)$, so $(\gamma-1)p'=p^*$. As $u\ne0$, the integral of $|u|^{p^*}$ is positive and finite, and we can divide by its power $1/p'$. Since $(n-1)/n-1/p'=1/p-1/n=1/p^*$, the result is $\|u\|_{p^*}\le S\|\nabla u\|_p$.

*Step 3: the general case.* Let $u\in W^{1,p}_0(\Omega)$, and let $(u_k)$ be a sequence of test functions on $\Omega$ that converges to $u$ in $W^{1,p}(\Omega)$. The first two steps, applied to $u_k-u_l$, show that $(u_k)$ is a Cauchy sequence in $L^{p^*}(\Omega)$. Its limit is $u$, because a
subsequence of $(u_k)$ converges to $u$ almost everywhere. So the inequality for $u_k$ gives the one for $u$ in the limit. The last claim follows from $W^{1,p}_0(\mathbb{R}^n)=W^{1,p}(\mathbb{R}^n)$ ({prf:ref}`prop-sobolev-zero-boundary`(3)).
:::

Without the condition on the boundary values the inequality can fail: a constant function other than $0$ on a bounded set has gradient zero.

## Interpolation inequalities

:::{prf:theorem} Gagliardo–Nirenberg interpolation inequality
:label: thm-gagliardo-nirenberg-interpolation

1. Let $1\le p<n$, $1\le r\le\infty$, $0\le\theta\le1$, and let $q$ be given by $\frac1q=\frac\theta{p^*}+\frac{1-\theta}r$. For all $u\in W^{1,p}_0(\Omega)\cap L^r(\Omega)$ we have $u\in L^q(\Omega)$ and
   $$
   \|u\|_q\le S^\theta\,\|\nabla u\|_p^\theta\,\|u\|_r^{1-\theta},
   $$
   where $S$ is the constant of {prf:ref}`thm-gagliardo-nirenberg-sobolev`.
1. Let $n\le r\le q<\infty$. There is a constant $C$ that depends only on $n$ and $q$ such that all $u\in W^{1,n}_0(\Omega)$ belong to $L^r(\Omega)$ and $L^q(\Omega)$ and satisfy
   $$
   \|u\|_q\le C\,\|\nabla u\|_n^{1-r/q}\,\|u\|_r^{r/q}.
   $$
   If $u$ is a test function on $\Omega$, this inequality holds for $1\le r\le q<\infty$.

:::

:::{prf:proof}
(1) By Hölder's inequality $\|u\|_q\le\|u\|_{p^*}^\theta\|u\|_r^{1-\theta}$, and {prf:ref}`thm-gagliardo-nirenberg-sobolev` bounds the first factor.

(2) Let $u\ne0$ be a test function on $\Omega$, let $n'=n/(n-1)$ and $G=\|\nabla u\|_n$, and let $\Phi(s)=\int|u|^s\,dx$ for $s\ge1$. For $s\ge1$ let $\sigma=1+s/n'$. The function $|u|^\sigma$ is continuously differentiable with compact support, so it belongs to $W^{1,1}(\mathbb{R}^n)$ ({prf:ref}`prop-weak-derivative-properties`(2)).
{prf:ref}`thm-gagliardo-nirenberg-sobolev` with $p=1$ and Hölder's inequality with the exponents $n'$ and $n$ give
$$
\Phi(\sigma n')^{1/n'}=\bigl\||u|^\sigma\bigr\|_{n'}\le\frac\sigma{2\sqrt n}\int|u|^{s/n'}|\nabla u|\,dx\le\frac\sigma{2\sqrt n}\,\Phi(s)^{1/n'}\,G.
$$
As $\sigma n'=s+n'$, we get $\Phi(s+n')\le\bigl(A(s+n')G\bigr)^{n'}\Phi(s)$ with $A=1/(2n'\sqrt n)$. By induction on $k$,
$$
\Phi(r+kn')\le\bigl(A(r+kn')G\bigr)^{kn'}\Phi(r)\qquad\text{for all integers }k\ge0.
$$
Let $1\le r\le q<\infty$. There are an integer $k\ge0$ and a number $t\in[0,1)$ such that $q=(1-t)q_0+tq_1$ with $q_0=r+kn'$ and $q_1=q_0+n'$. Hölder's inequality gives $\Phi(q)\le\Phi(q_0)^{1-t}\Phi(q_1)^t$. We insert the bounds for $q_0$ and $q_1$. As $A q_0G\le Aq_1G$ and
$(1-t)(q_0-r)+t(q_1-r)=q-r$, this shows that $\Phi(q)\le(Aq_1G)^{q-r}\Phi(r)$. Now $q_1\le q+n'$, so we obtain the claim for $u$ with $C=\max(1,A(q+n'))$ by taking the power $1/q$.

Let $u\in W^{1,n}_0(\Omega)$, and let $(u_k)$ be a sequence of test functions on $\Omega$ that converges to $u$ in $W^{1,n}(\Omega)$. For $n\le s<\infty$ the inequality with the exponents $n$ and $s$, applied to $u_k-u_l$, shows that $(u_k)$ is a Cauchy sequence in $L^s(\Omega)$, so $u_k\to u$ in $L^s(\Omega)$.
For $n\le r\le q<\infty$ this holds for $s=r$ and for $s=q$, and the inequality for $u_k$ gives the one for $u$ in the limit.
:::

:::{prf:corollary} Ladyzhenskaya's inequality
:label: cor-ladyzhenskaya-inequality

1. Let $n=2$. Every $u\in W^{1,2}_0(\Omega)$ belongs to $L^4(\Omega)$, and $\|u\|_4^2\le\|u\|_2\,\|\nabla u\|_2$.
1. Let $n=3$ and $C=(2/\sqrt3)^{3/4}$. Every $u\in W^{1,2}_0(\Omega)$ belongs to $L^4(\Omega)$, and $\|u\|_4\le C\,\|u\|_2^{1/4}\,\|\nabla u\|_2^{3/4}$.

:::

:::{prf:proof}
(1) Let $u$ be a test function on $\Omega$. {prf:ref}`thm-gagliardo-nirenberg-sobolev` with $n=2$ and $p=1$, applied to $u^2$, gives $\|u\|_4^2=\|u^2\|_2\le\frac1{2\sqrt2}\|2u\nabla u\|_1\le\frac1{\sqrt2}\|u\|_2\|\nabla u\|_2$. This is the claim, even with the factor $1/\sqrt2$. For the general case let
$(u_k)$ be a sequence of test functions that converges to $u$ in $W^{1,2}(\Omega)$. By {prf:ref}`thm-gagliardo-nirenberg-interpolation`(2) it converges to $u$ in $L^4(\Omega)$ too, and the inequality for $u_k$ gives the one for $u$.

(2) This is {prf:ref}`thm-gagliardo-nirenberg-interpolation`(1) with $p=r=2$, $p^*=6$, and $\theta=3/4$, because $\frac{3/4}6+\frac{1/4}2=\frac14$ and $S=2/\sqrt3$.
:::

## Embeddings and compactness

:::{prf:corollary} Sobolev embeddings into $L^q$
:label: cor-sobolev-embeddings

1. Let $1\le p<n$ and $p\le q\le p^*$, or let $p=n$ and $n\le q<\infty$. Then $W^{1,p}_0(\Omega)\subseteq L^q(\Omega)$, and there is a constant $C$ that depends only on $n$, $p$, and $q$ such that $\|u\|_q\le C\|u\|_{1,p}$ for all $u\in W^{1,p}_0(\Omega)$. In particular
   $W^{1,p}(\mathbb{R}^n)\subseteq L^q(\mathbb{R}^n)$.
1. Let $|\Omega|<\infty$, $1\le p<n$, and $1\le q\le p^*$. Then $\|u\|_q\le S\,|\Omega|^{1/q-1/p^*}\,\|\nabla u\|_p$ for all $u\in W^{1,p}_0(\Omega)$, where $S$ is the constant of {prf:ref}`thm-gagliardo-nirenberg-sobolev`.
1. Let $p$ and $q$ be as in *(1)*, and let $\Omega'$ be an open set whose closure is a compact subset of $\Omega$. There is a constant $C$ such that the restriction to $\Omega'$ of every $u\in W^{1,p}(\Omega)$ belongs to $L^q(\Omega')$, with norm at most $C\|u\|_{1,p}$.

:::

:::{prf:proof}
(1) We apply {prf:ref}`thm-gagliardo-nirenberg-interpolation` with $r=p$. If $p<n$, there is $\theta\in[0,1]$ with $\frac1q=\frac\theta{p^*}+\frac{1-\theta}p$. In both cases $\|u\|_q$ is at most a constant times a product $\|\nabla u\|_p^\theta\|u\|_p^{1-\theta}$ with $0\le\theta\le1$, and
$\|\nabla u\|_p$ and $\|u\|_p$ are at most $\|u\|_{1,p}$. For $\Omega=\mathbb{R}^n$ we use that $W^{1,p}_0(\mathbb{R}^n)=W^{1,p}(\mathbb{R}^n)$.

(2) By Hölder's inequality $\|u\|_q\le|\Omega|^{1/q-1/p^*}\|u\|_{p^*}$, and {prf:ref}`thm-gagliardo-nirenberg-sobolev` applies.

(3) Let $\zeta$ be a test function on $\Omega$ that is equal to $1$ on $\Omega'$ and satisfies $0\le\zeta\le1$. For $u\in W^{1,p}(\Omega)$ the function $\zeta u$ belongs to $W^{1,p}(\Omega)$ with $\nabla(\zeta u)=\zeta\nabla u+u\nabla\zeta$, and it vanishes outside the support of $\zeta$. So it belongs to
$W^{1,p}_0(\Omega)$ ({prf:ref}`prop-weak-derivative-properties`(3) and {prf:ref}`prop-sobolev-zero-boundary`(2)), and its norm in $W^{1,p}(\Omega)$ is at most $(2+\sup|\nabla\zeta|)\|u\|_{1,p}$. Now (1) applies to $\zeta u$, which is equal to $u$ on $\Omega'$.
:::

:::{prf:theorem} Compact embeddings into $L^q$
:label: thm-sobolev-compact-embeddings

Let $\Omega$ be bounded, and let $1\le p<n$ and $1\le q<p^*$, or let $p=n$ and $1\le q<\infty$. The inclusion of $W^{1,p}_0(\Omega)$ in $L^q(\Omega)$ is a compact operator.
:::

:::{prf:proof}
Let $m=p^*$ if $p<n$, and let $m$ be a real number with $m>q$ and $m\ge n$ if $p=n$. Let $(u_k)$ be a bounded sequence in $W^{1,p}_0(\Omega)$. By {prf:ref}`thm-rellich-kondrachov` a subsequence $(u_{k_j})$ converges in $L^p(\Omega)$, and hence in $L^1(\Omega)$, because $\Omega$ has finite measure. By
{prf:ref}`cor-sobolev-embeddings`(1) the sequence is bounded in $L^m(\Omega)$. As $1\le q<m$, there is $\theta\in[0,1)$ with $\frac1q=(1-\theta)+\frac\theta m$, and Hölder's inequality gives $\|u_{k_i}-u_{k_j}\|_q\le\|u_{k_i}-u_{k_j}\|_1^{1-\theta}\,\|u_{k_i}-u_{k_j}\|_m^\theta$. The first factor tends to $0$ as
$i,j\to\infty$, and the second one is bounded. So $(u_{k_j})$ is a Cauchy sequence in $L^q(\Omega)$.
Hence every sequence in the image of the unit ball has a Cauchy subsequence. So this image is totally bounded ({prf:ref}`thm-totally-bounded-criteria`), and its closure in the complete space $L^q(\Omega)$ is compact ({prf:ref}`cor-compact-closure-complete`).
:::

:::{prf:proposition} Embeddings that are not compact
:label: prop-sobolev-embeddings-not-compact

1. Let $1\le p<n$. The inclusion of $W^{1,p}_0(\Omega)$ in $L^{p^*}(\Omega)$, which is given by {prf:ref}`thm-gagliardo-nirenberg-sobolev`, is not a compact operator.
1. Let $1\le p<\infty$ and $1\le q\le\infty$, and suppose that $\Omega$ contains infinitely many pairwise disjoint open balls of the same radius. Then there are a bounded sequence $(u_k)$ in $W^{1,p}_0(\Omega)$ and a number $c>0$ such that $u_k\in L^q(\Omega)$ and $\|u_k-u_l\|_q\ge c$ for all $k\ne l$. So the inclusion of
   $W^{1,p}_0(\Omega)$ in $L^q(\Omega)$ is not a compact operator when it is defined, and in particular $W^{1,p}(\mathbb{R}^n)$ is not compactly embedded in $L^p(\mathbb{R}^n)$.

:::

:::{prf:proof}
(1) Let $B$ be an open ball of centre $a$ and radius $r$ that is contained in $\Omega$, and let $\varphi\ne0$ be a test function on $\mathbb{R}^n$ that vanishes outside a compact subset of the open ball of centre $0$ and radius $r$. For $k\ge1$ the function $u_k(x)=k^{n/p-1}\varphi(k(x-a))$ is a test function on
$B$. The substitution $y=k(x-a)$ gives
$$
\|\nabla u_k\|_p=\|\nabla\varphi\|_p,\qquad\|u_k\|_p=\tfrac1k\|\varphi\|_p,\qquad\|u_k\|_{p^*}=\|\varphi\|_{p^*},
$$
because $n/p^*=n/p-1$. So $(u_k)$ is bounded in $W^{1,p}_0(\Omega)$. If a subsequence converged in $L^{p^*}(\Omega)$, its limit would be $0$, since $u_k\to0$ in $L^p(\Omega)$ and so a further subsequence converges to $0$ almost everywhere. But the norms $\|u_k\|_{p^*}$ do not tend to $0$.

(2) Let $r$ be the radius of the balls and $c_1,c_2,\dots$ their centres, and let $\varphi$ be as in (1). The functions $u_k(x)=\varphi(x-c_k)$ are test functions on $\Omega$ with the same norm in $W^{1,p}(\Omega)$. For $k\ne l$ the functions $u_k$ and $u_l$ vanish on each other's supports, so $\|u_k-u_l\|_q\ge\|u_k\|_q=\|\varphi\|_q$. Hence $(u_k)$
has no subsequence that converges in $L^q(\Omega)$. The last claim follows from $W^{1,p}_0(\mathbb{R}^n)=W^{1,p}(\mathbb{R}^n)$ ({prf:ref}`prop-sobolev-zero-boundary`(3)).
:::

% history

In 1938 Sobolev proved that functions on $\mathbb{R}^n$ whose derivatives up to the order $l$ are
integrable to a power $p>1$ on every bounded region, with $lp<n$, are integrable on every bounded
region to the power $q$ given by $1/q=1/p-l/n$ {cite:p}`Sobolev1938`. He represented a function by
integrals of its derivatives against powers of the distance, and estimated these by a
generalisation of an integral inequality of F. Riesz. For $p=1$ his method gave only the exponents
below the limiting one, and he remarked that examples show that the exponent cannot be raised.

The limiting exponent for $p=1$ was reached twenty years later by Gagliardo and by Nirenberg, with
a more elementary method: it integrates along lines parallel to the axes, and combines the
resulting bounds by Hölder's inequality. In 1949 Loomis and Whitney had bounded the volume of an open set by the volumes of its
projections along the axes, which is the case of indicator functions in {prf:ref}`lem-products-omitting-variables` (Theorem 1, p.
961 of {cite}`LoomisWhitney1949`). Gagliardo proved in 1958 an inequality for products of
functions of fewer variables that contains {prf:ref}`lem-products-omitting-variables`, and he
deduced from it embeddings for all $p\ge1$ on bounded open sets with a cone property
{cite:p}`Gagliardo1958`. For $p>1$ he named Sobolev, Kondrachov, and Il'in as those who had proved
such results before. Nirenberg gave the inequalities of
{prf:ref}`thm-gagliardo-nirenberg-interpolation` in lectures published in 1959, in a general form
that involves derivatives of any order; he reported that he had presented them at Edinburgh in
August 1958 and had learnt there that Gagliardo had proved almost equivalent results
{cite:p}`Nirenberg1959`. Ladyzhenskaya used the inequality $\int u^4\,dx\le2\int
u^2\,dx\int|\nabla u|^2\,dx$ for functions of two variables with compact support in a note of 1958
on the solution in the large of the boundary value problem for the Navier–Stokes equations in two
space variables {cite:p}`Ladyzhenskaya1958`.

The proof of {prf:ref}`thm-gagliardo-nirenberg-sobolev` follows the books of Brezis
{cite:p}`Brezis2011` and of Gilbarg and Trudinger {cite:p}`GilbargTrudinger2001`, who use the
method of Gagliardo and Nirenberg. The constant $S$ is half of the constant of Gilbarg and
Trudinger, because both directions of each line are used, and it is not the best possible one; the
best constant is given in the lecture notes of Hunter {cite:p}`Hunter2014`. Brezis and Hunter
prove the compact embeddings by a criterion for compactness in $L^q$, and the proof given here
uses interpolation and the theorem of Rellich and Kondrachov.

% formalisation-note

The inequality of {prf:ref}`thm-gagliardo-nirenberg-sobolev` for continuously differentiable functions with compact support is formalised in Mathlib, in `Mathlib/Analysis/FunctionalSpaces/SobolevInequality.lean`, by Floris van Doorn and Heather Macbeth, together with a form of {prf:ref}`lem-products-omitting-variables`. The
inequalities for Sobolev functions, their consequences for sets of finite measure and for compact subsets, and the failure of compactness are formalised in Tau Ceti, in the folder `TauCeti/Analysis/Sobolev`: in `Embedding.lean` and `W1p/SobolevEmbedding.lean`, in the folders `GagliardoNirenberg` and `Ladyzhenskaya`, in
`Wkp/Concentration.lean`, and in `W1p/DisjointBalls.lean`. The file `LipschitzDomain/RellichKondrachov.lean` of this folder contains compact embeddings of $W^{1,p}(\Omega)$ for bounded Lipschitz domains $\Omega$. These files are by the Tau Ceti contributors. The interpolation inequality is formalised there for $p=r=2$ only. The scaling
argument in the form given here and {prf:ref}`ex-sobolev-exponent-optimal` are not formalised in these libraries.
