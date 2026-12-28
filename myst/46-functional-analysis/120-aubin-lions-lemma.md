---
description: "The Aubin–Lions lemma: bounded approximate solutions of an evolution equation whose time derivatives are bounded in a larger space have a strongly convergent subsequence."
---

(sec-aubin-lions)=
# The Aubin–Lions lemma

Let $\Omega\subset\mathbb{R}^n$ be a bounded open set. Approximate solutions $u_k$ of an equation that contains the time are often bounded in a space such as $L^2(0,T;H^1_0(\Omega))$. Then a subsequence converges weakly, and this is enough for the linear terms of the equation, but in general not for the nonlinear ones: from $u_k\rightharpoonup u$ one cannot conclude that $u_k^2$ converges to $u^2$. The Rellich–Kondrachov theorem does not help directly, because it gives compactness in the variable $x\in\Omega$ only, and the functions $u_k$ can oscillate in the time. The Aubin–Lions lemma says that a bound for the time derivatives, in a possibly much larger space such as $L^1(0,T;H^{-1}(\Omega))$, excludes these oscillations. The approximate solutions then have a subsequence that converges in the norm of $L^2(0,T;L^2(\Omega))$. The bound for the derivatives usually comes from the equation itself.

This page contains:

* an inequality for a compact inclusion ({prf:ref}`lem-compact-inclusion-inequality`);
* a characterisation of the compact subsets of $L^p(a,b;X)$ ({prf:ref}`thm-compactness-bochner-lp`), and a criterion in which the increments in time are measured in a larger space ({prf:ref}`thm-compactness-translations`);
* the Aubin–Lions lemma ({prf:ref}`thm-aubin-lions`), with its forms for Gelfand triples ({prf:ref}`cor-aubin-lions-gelfand`), for functions on bounded open sets ({prf:ref}`cor-aubin-lions-bounded-domains`), and for functions on $\mathbb{R}^n$ ({prf:ref}`thm-aubin-lions-whole-space`);
* examples that show that the hypotheses are needed ({prf:ref}`ex-aubin-lions-hypotheses`).

**Conventions.** The conventions of [](#sec-bochner-integral) and [](#sec-weak-time-derivatives) are in force. In particular $-\infty<a<b<\infty$. Throughout, $X_0\subset X\subset X_1$ are continuous inclusions of real Banach spaces, and the inclusion of $X_0$ in $X$ is a compact operator: every bounded sequence in $X_0$ has a subsequence that converges in $X$. A function with values in $X_0$ is also regarded as a function with values in $X$ and in $X_1$. For a function $f$ on $(a,b)$ and $0<h<b-a$ the function $f(\cdot+h)-f$ is defined on $(a,b-h)$. A subset of a metric space is *relatively compact* if its closure is compact. In a complete metric space this holds if and only if the subset is totally bounded ({prf:ref}`cor-compact-closure-complete`), and also if and only if every sequence in it has a convergent subsequence ({prf:ref}`thm-totally-bounded-criteria`).

## An inequality for compact inclusions

:::{prf:lemma} Inequality for compact inclusions
:label: lem-compact-inclusion-inequality

For every $\varepsilon>0$ there is a constant $C_\varepsilon$ with the following properties.

1. $\|x\|_X\le\varepsilon\,\|x\|_{X_0}+C_\varepsilon\,\|x\|_{X_1}$ for all $x\in X_0$.
1. $\|u\|_{L^p(a,b;X)}\le\varepsilon\,\|u\|_{L^p(a,b;X_0)}+C_\varepsilon\,\|u\|_{L^p(a,b;X_1)}$ for all real numbers $a<b$, all $1\le p\le\infty$, and all $u\in L^p(a,b;X_0)$.

:::

:::{prf:proof}
Suppose that there is no constant $C_\varepsilon$ for which (1) holds. Then for every $k\ge1$ there is $x_k\in X_0$ with $\|x_k\|_X>\varepsilon\|x_k\|_{X_0}+k\|x_k\|_{X_1}$. As $x_k\ne0$, we may assume that $\|x_k\|_{X_0}=1$. Because the inclusion of $X_0$ in $X$ is compact, we may also assume that $(x_k)$ converges in $X$ to an element $x$. The numbers $\|x_k\|_X$ are bounded, and $\|x_k\|_{X_1}<\frac1k\|x_k\|_X$, so $x_k\to0$ in $X_1$. But $x_k\to x$ in $X_1$ too, because the inclusion of $X$ in $X_1$ is continuous. Hence $x=0$. On the other hand $\|x_k\|_X>\varepsilon$ for all $k$, so $\|x\|_X\ge\varepsilon$, a contradiction.

For (2) we apply (1) to $x=u(t)$ for almost every $t$ and use Minkowski's inequality ({prf:ref}`thm-lp-spaces`). So every constant for which (1) holds also satisfies (2).
:::

## Compact subsets of $L^p(a,b;X)$

The first theorem of this subsection concerns only the space $X$, which can be any Banach space.

:::{prf:theorem} Compact subsets of $L^p(a,b;X)$
:label: thm-compactness-bochner-lp

Let $1\le p<\infty$. A set $\mathcal{F}\subseteq L^p(a,b;X)$ is relatively compact if and only if

- (i) for all $a\le t_1<t_2\le b$ the set $\bigl\{\int_{t_1}^{t_2}f(t)\,dt:f\in\mathcal{F}\bigr\}$ is relatively compact in $X$, and
- (ii) $\sup_{f\in\mathcal{F}}\|f(\cdot+h)-f\|_{L^p(a,b-h;X)}\to0$ as $h\to0$, $h>0$.

:::

:::{prf:proof}
Let $\mathcal{F}$ be relatively compact. By {prf:ref}`thm-bochner-integrability` and Hölder's inequality the map $f\mapsto\int_{t_1}^{t_2}f\,dt$ is a bounded operator $L^p(a,b;X)\to X$, so it maps $\mathcal{F}$ to a relatively compact set. This proves (i). A single function $g\in L^p(a,b;X)$, extended by $0$ to $\mathbb{R}$, satisfies $\|g(\cdot+h)-g\|_{L^p(a,b-h;X)}\to0$ by {prf:ref}`prop-bochner-mollification`(2). Let $\varepsilon>0$. As $\mathcal{F}$ is totally bounded, there are $g_1,\dots,g_m\in\mathcal{F}$ such that every $f\in\mathcal{F}$ satisfies $\|f-g_i\|_p\le\varepsilon$ for some $i$. Then $\|f(\cdot+h)-f\|_{L^p(a,b-h;X)}\le2\varepsilon+\|g_i(\cdot+h)-g_i\|_{L^p(a,b-h;X)}$, and this is at most $3\varepsilon$ for all $f\in\mathcal{F}$ if $h$ is small.

Conversely assume (i) and (ii). Let $N\ge2$, $\delta=\frac{b-a}N$, and $I_j=(a+(j-1)\delta,a+j\delta)$ for $1\le j\le N$. For $f\in L^p(a,b;X)$ let $P_Nf$ be the function whose value on $I_j$ is the mean $\frac1\delta\int_{I_j}f(s)\,ds$. For $t\in I_j$ the norm inequality for the integral and Hölder's inequality give
$$
\|f(t)-P_Nf(t)\|^p=\Bigl\|\frac1\delta\int_{I_j}(f(t)-f(s))\,ds\Bigr\|^p\le\frac1\delta\int_{I_j}\|f(t)-f(s)\|^p\,ds.
$$
We integrate over $t\in I_j$ and take the sum over $j$. Two points of the same interval $I_j$ have a distance less than $\delta$, and the integrand is symmetric in $s$ and $t$. So with $h=|t-s|$
$$
\|f-P_Nf\|_p^p\le\frac2\delta\int_0^\delta\int_a^{b-h}\|f(t+h)-f(t)\|^p\,dt\,dh\le2\sup_{0<h\le\delta}\|f(\cdot+h)-f\|_{L^p(a,b-h;X)}^p.
$$
By (ii) for every $\varepsilon>0$ there is $N$ with $\|f-P_Nf\|_p\le\varepsilon$ for all $f\in\mathcal{F}$. By (i) there are compact sets $K_1,\dots,K_N\subseteq X$ such that the value of $P_Nf$ on $I_j$ belongs to $K_j$ for every $f\in\mathcal{F}$ and every $j$. The map that assigns to $(x_1,\dots,x_N)\in X^N$ the function $\sum_j1_{I_j}x_j$ is continuous from $X^N$ to $L^p(a,b;X)$, so it maps $K_1\times\dots\times K_N$ to a compact set, and this set contains $P_N(\mathcal{F})$. So $P_N(\mathcal{F})$ is covered by finitely many balls of radius $\varepsilon$, and the balls of radius $2\varepsilon$ with the same centres cover $\mathcal{F}$. Hence $\mathcal{F}$ is totally bounded. As $L^p(a,b;X)$ is complete ({prf:ref}`thm-bochner-lp`(1)), $\mathcal{F}$ is relatively compact ({prf:ref}`cor-compact-closure-complete`).
:::

:::{prf:theorem} Compactness with increments in a larger space
:label: thm-compactness-translations

Let $1\le p<\infty$, and let $\mathcal{F}$ be a bounded subset of $L^p(a,b;X_0)$ with
$$
\sup_{f\in\mathcal{F}}\|f(\cdot+h)-f\|_{L^p(a,b-h;X_1)}\to0\qquad\text{as }h\to0,\ h>0.
$$
Then $\mathcal{F}$ is relatively compact in $L^p(a,b;X)$.
:::

:::{prf:proof}
Let $M=\sup_{f\in\mathcal{F}}\|f\|_{L^p(a,b;X_0)}$. We check the conditions of {prf:ref}`thm-compactness-bochner-lp`. For $a\le t_1<t_2\le b$ and $f\in\mathcal{F}$ the integral $\int_{t_1}^{t_2}f\,dt$ is the same in $X_0$ and in $X$ ({prf:ref}`prop-bochner-integral-properties`(1)), and its norm in $X_0$ is at most $(b-a)^{1-1/p}M$ by {prf:ref}`thm-bochner-integrability` and Hölder's inequality. As the inclusion of $X_0$ in $X$ is compact, (i) holds. Let $\varepsilon>0$. By {prf:ref}`lem-compact-inclusion-inequality`(2), applied on the interval $(a,b-h)$, we have for all $f\in\mathcal{F}$
$$
\|f(\cdot+h)-f\|_{L^p(a,b-h;X)}\le2M\varepsilon+C_\varepsilon\,\|f(\cdot+h)-f\|_{L^p(a,b-h;X_1)}.
$$
The constant $C_\varepsilon$ does not depend on $h$ and $f$. So the upper limit of the supremum in (ii) for $h\to0$ is at most $2M\varepsilon$. As $\varepsilon$ is arbitrary, (ii) holds.
:::

## The Aubin–Lions lemma

:::{prf:theorem} Aubin–Lions lemma
:label: thm-aubin-lions

Let $\mathcal{F}$ be a set of functions $u\in L^1(a,b;X_0)$ that have, as functions with values in $X_1$, a weak derivative $u'\in L^1(a,b;X_1)$.

1. Let $1\le p<\infty$, let $\mathcal{F}$ be bounded in $L^p(a,b;X_0)$, and let $\{u':u\in\mathcal{F}\}$ be bounded in $L^1(a,b;X_1)$. Then $\mathcal{F}$ is relatively compact in $L^p(a,b;X)$. So every sequence in $\mathcal{F}$ has a subsequence that converges in $L^p(a,b;X)$.
1. Let $\mathcal{F}$ be bounded in $L^\infty(a,b;X_0)$, and let $\{u':u\in\mathcal{F}\}$ be bounded in $L^r(a,b;X_1)$ for some $r>1$. Then every $u\in\mathcal{F}$ is equal almost everywhere to a continuous function $[a,b]\to X$, and $\mathcal{F}$ is relatively compact in the space $C([a,b];X)$ with the maximum norm.

:::

:::{prf:proof}
(1) Let $M'=\sup_{u\in\mathcal{F}}\|u'\|_{L^1(a,b;X_1)}$, $u\in\mathcal{F}$, and $0<h<b-a$. By {prf:ref}`thm-weak-time-derivative-primitive` $\|u(t+h)-u(t)\|_{X_1}\le\int_t^{t+h}\|u'(s)\|_{X_1}\,ds$ for almost every $t\in(a,b-h)$, and the right-hand side is at most $M'$. So
$$
\int_a^{b-h}\|u(t+h)-u(t)\|_{X_1}^p\,dt\le(M')^{p-1}\int_a^{b-h}\int_t^{t+h}\|u'(s)\|_{X_1}\,ds\,dt\le h\,(M')^p,
$$
because every $s$ belongs to $(t,t+h)$ for a set of numbers $t$ of measure at most $h$. This converges to $0$ uniformly on $\mathcal{F}$ as $h\to0$, and the claim follows from {prf:ref}`thm-compactness-translations`.

(2) Let $M=\sup_{u\in\mathcal{F}}\|u\|_{L^\infty(a,b;X_0)}$ and $M'=\sup_{u\in\mathcal{F}}\|u'\|_{L^r(a,b;X_1)}$. We may assume that $r<\infty$. For $\delta\ge0$ let
$$
\omega(\delta)=\inf_{\varepsilon>0}\bigl(2M\varepsilon+C_\varepsilon M'\delta^{1-1/r}\bigr)
$$
with the constants of {prf:ref}`lem-compact-inclusion-inequality`. This function is nondecreasing, $\omega(\delta)\to0$ as $\delta\to0$, and $\limsup_k\omega(\delta_k)\le\omega(\delta)$ if $\delta_k\to\delta$, because $\omega$ is an infimum of continuous functions.

Let $u\in\mathcal{F}$, and let $\tilde u\colon[a,b]\to X_1$ be its continuous representative for the space $X_1$. There is a set $N\subseteq(a,b)$ of measure zero such that $\tilde u(t)=u(t)\in X_0$ and $\|u(t)\|_{X_0}\le M$ for all $t\in(a,b)\setminus N$. For $s,t\in(a,b)\setminus N$ we apply {prf:ref}`lem-compact-inclusion-inequality`(1) to $u(t)-u(s)$ and {prf:ref}`prop-vector-sobolev-interval`(1), and get
$$
\|u(t)-u(s)\|_X\le\omega(|t-s|).
$$
So the restriction of $u$ to the dense subset $(a,b)\setminus N$ of $[a,b]$ is uniformly continuous as a function with values in $X$, and it extends to a continuous function $\hat u\colon[a,b]\to X$, which is equal to $u$ almost everywhere. The inequality $\|\hat u(t)-\hat u(s)\|_X\le\omega(|t-s|)$ holds for all $s,t\in[a,b]$ by the property of the upper limit of $\omega$. Let $K$ be the closure in $X$ of the ball of radius $M$ about $0$ in $X_0$. This set is compact, and $\hat u(t)\in K$ for all $t\in[a,b]$ by continuity. So the set of the functions $\hat u$ with $u\in\mathcal{F}$ is equicontinuous, and all their values belong to $K$. By the Arzelà–Ascoli theorem ({prf:ref}`thm-arzela-ascoli`(2)) its closure in $C([a,b];X)$ is compact.
:::

In item (1) the exponent of the derivatives is the weakest one: as $(a,b)$ is bounded, the hypothesis holds in particular if the derivatives are bounded in $L^r(a,b;X_1)$ for some $r\ge1$.

:::{prf:corollary} Gelfand triples
:label: cor-aubin-lions-gelfand

Let $V\subset H\subset V^*$ be a Gelfand triple such that the inclusion of $V$ in $H$ is a compact operator.

1. The inclusion of $\mathcal{W}(a,b;V)$ in $L^2(a,b;H)$ is a compact operator. So every bounded sequence in $\mathcal{W}(a,b;V)$ has a subsequence $(u_k)$ that converges in $L^2(a,b;H)$ to a function $u$, and for which $u_k(t)\to u(t)$ in $H$ for almost every $t\in(a,b)$.
1. If $V$ is a Hilbert space, the subsequence in (1) can be chosen such that moreover $u\in\mathcal{W}(a,b;V)$, $u_k\rightharpoonup u$ weakly in $L^2(a,b;V)$, $u_k'\rightharpoonup u'$ weakly in $L^2(a,b;V^*)$, and $u_k(t)\rightharpoonup u(t)$ weakly in $H$ for every $t\in[a,b]$.

:::

:::{prf:proof}
(1) We apply {prf:ref}`thm-aubin-lions`(1) with $X_0=V$, $X=H$, $X_1=V^*$, and $p=2$. The inclusion of $H$ in $V^*$ is continuous by {prf:ref}`prop-gelfand-triple`(1), and a bounded set in $L^2(a,b;V^*)$ is bounded in $L^1(a,b;V^*)$. The last claim follows from {prf:ref}`thm-bochner-lp`(1).

(2) By {prf:ref}`thm-energy-space`(1) $\mathcal{W}(a,b;V)$ is a Hilbert space, so it is reflexive ({prf:ref}`ex-reflexive-spaces`), and a further subsequence converges weakly in $\mathcal{W}(a,b;V)$ to an element $w$ ({prf:ref}`thm-eberlein-smulian`). Bounded operators preserve weak convergence. So $u_k\rightharpoonup w$ in $L^2(a,b;H)$, and therefore $w=u$. The maps $v\mapsto v$, $v\mapsto v'$, and $v\mapsto v(t)$ are bounded operators from $\mathcal{W}(a,b;V)$ to $L^2(a,b;V)$, to $L^2(a,b;V^*)$, and to $H$, the last one by {prf:ref}`thm-energy-space`(4). This gives the other claims.
:::

:::{prf:corollary} Functions on bounded open sets
:label: cor-aubin-lions-bounded-domains

Let $\Omega\subseteq\mathbb{R}^n$ be a bounded open set and $1\le p<\infty$.

1. Let $(u_k)$ be a bounded sequence in $L^p(a,b;H^1_0(\Omega))$ whose elements have, as functions with values in $H^{-1}(\Omega)$, weak derivatives that are bounded in $L^1(a,b;H^{-1}(\Omega))$. Then a subsequence of $(u_k)$ converges in $L^p(a,b;L^2(\Omega))$. For $p=2$ it converges in $L^2((a,b)\times\Omega)$.
1. If $\Omega$ is a bounded Lipschitz domain, the same holds if $H^1_0(\Omega)$ is replaced by $H^1(\Omega)$ and $H^{-1}(\Omega)$ by the dual space of $H^1(\Omega)$.

:::

:::{prf:proof}
(1) We apply {prf:ref}`thm-aubin-lions`(1) to the spaces $H^1_0(\Omega)\subset L^2(\Omega)\subset H^{-1}(\Omega)$ of {prf:ref}`ex-gelfand-triple-dirichlet`. The first inclusion is compact by {prf:ref}`thm-rellich-kondrachov`. For $p=2$ the space $L^2(a,b;L^2(\Omega))$ is $L^2((a,b)\times\Omega)$ by {prf:ref}`thm-bochner-lp`(5).

(2) The space $H^1(\Omega)$ contains the test functions, so it is dense in $L^2(\Omega)$ ({prf:ref}`lem-mollification`(4)), and $H^1(\Omega)\subset L^2(\Omega)\subset H^1(\Omega)^*$ is a Gelfand triple. The first inclusion is compact by {prf:ref}`thm-rellich-kondrachov-lipschitz`.
:::

On $\mathbb{R}^n$ the inclusion of $H^1$ in $L^2$ is not compact, but we get convergence on every bounded set. We recall that $H^1(\mathbb{R}^n)=H^1_0(\mathbb{R}^n)$ ({prf:ref}`prop-sobolev-zero-boundary`(3)), so $H^{-1}(\mathbb{R}^n)$ is the dual space of $H^1(\mathbb{R}^n)$. For a function $u$ with values in $L^2(\mathbb{R}^n)$ we write $u(t,x)$ for the value of $u(t)$ at $x$.

:::{prf:theorem} Local convergence on $\mathbb{R}^n$
:label: thm-aubin-lions-whole-space

Let $1\le p<\infty$, and let $(u_k)$ be a bounded sequence in $L^p(a,b;H^1(\mathbb{R}^n))$ whose elements have, as functions with values in $H^{-1}(\mathbb{R}^n)$, weak derivatives that are bounded in $L^1(a,b;H^{-1}(\mathbb{R}^n))$. Then there are a subsequence $(u_{k_j})$ and a function $u\in L^p(a,b;L^2(\mathbb{R}^n))$ such that
$$
\int_a^b\Bigl(\int_B|u_{k_j}(t,x)-u(t,x)|^2\,dx\Bigr)^{p/2}dt\to0\qquad\text{for every bounded measurable set }B\subseteq\mathbb{R}^n.
$$
:::

:::{prf:proof}
For $m\ge1$ let $B_m$ be the open ball of radius $m$ about $0$, and let $\chi_m\colon\mathbb{R}^n\to[0,1]$ be a test function that is $1$ on $B_m$ and vanishes outside a compact subset of $B_{2m}$. By {prf:ref}`prop-weak-derivative-properties`(3) and {prf:ref}`prop-sobolev-zero-boundary`(2) the map $v\mapsto\chi_mv$ is a bounded operator $H^1(\mathbb{R}^n)\to H^1_0(B_{2m})$. For $w\in H^1_0(B_{2m})$ let $\bar w\in H^1(\mathbb{R}^n)$ be its extension by $0$ ({prf:ref}`prop-sobolev-zero-boundary`(1)). Then $w\mapsto\chi_m\bar w$ is a bounded operator $H^1_0(B_{2m})\to H^1(\mathbb{R}^n)$, and we denote its adjoint by $A_m\colon H^{-1}(\mathbb{R}^n)\to H^{-1}(B_{2m})$. For $v\in H^1(\mathbb{R}^n)$ and $w\in H^1_0(B_{2m})$ we have
$$
\int_{B_{2m}}\chi_mv\,w\,dx=\int_{\mathbb{R}^n}v\,\chi_m\bar w\,dx.
$$
So $A_m$ maps the functional that belongs to $v$ to the one that belongs to $\chi_mv$. We apply $A_m$ to the formula in {prf:ref}`def-weak-time-derivative` and see that $\chi_mu_k$ has, as a function with values in $H^{-1}(B_{2m})$, the weak derivative $A_mu_k'$. For fixed $m$ the functions $\chi_mu_k$ are therefore bounded in $L^p(a,b;H^1_0(B_{2m}))$, and their derivatives are bounded in $L^1(a,b;H^{-1}(B_{2m}))$. By {prf:ref}`cor-aubin-lions-bounded-domains`(1) a subsequence of $(\chi_mu_k)_k$ converges in $L^p(a,b;L^2(B_{2m}))$. As $\chi_m=1$ on $B_m$, the restrictions to $B_m$ of the corresponding functions $u_k$ converge in $L^p(a,b;L^2(B_m))$.

We choose such subsequences successively for $m=1,2,\dots$, each one a subsequence of the one before. The diagonal sequence $(u_{k_j})$ has the property that for every $m$ the restrictions to $B_m$ converge in $L^p(a,b;L^2(B_m))$ to a function $w_m$. The restriction of $w_{m+1}(t)$ to $B_m$ is $w_m(t)$ for almost every $t$. So for almost every $t$ there is a measurable function $u(t)$ on $\mathbb{R}^n$ whose restriction to $B_m$ is $w_m(t)$ for every $m$. Let $M$ be a bound for the norms of the functions $u_k$ in $L^p(a,b;L^2(\mathbb{R}^n))$. Then $\int_a^b\|u(t)\|_{L^2(B_m)}^p\,dt\le M^p$ for all $m$, and by monotone convergence $\int_a^b\|u(t)\|_{L^2(\mathbb{R}^n)}^p\,dt\le M^p$. In particular $u(t)\in L^2(\mathbb{R}^n)$ for almost every $t$. The functions $t\mapsto1_{B_m}u(t)$ are strongly measurable with values in $L^2(\mathbb{R}^n)$, and they converge to $u(t)$ almost everywhere, so $u$ is strongly measurable ({prf:ref}`prop-strongly-measurable-operations`(1)). Hence $u\in L^p(a,b;L^2(\mathbb{R}^n))$. A bounded set $B$ is contained in some $B_m$, and the claim follows.
:::

:::{prf:example} The hypotheses are needed
:label: ex-aubin-lions-hypotheses

1. *A bound for the derivatives.* Let $x_0\ne0$ be an element of $X_0$ and $u_k(t)=\sin(kt)\,x_0$. This sequence is bounded in $L^\infty(a,b;X_0)$, but no subsequence converges in $L^p(a,b;X)$ for any $p\ge1$. Otherwise a subsequence of the functions $\sin(kt)$ would converge almost everywhere to a function $f$ ({prf:ref}`thm-bochner-lp`(1)), and by dominated convergence also in $L^2(a,b)$. But $\int_a^b\sin(kt)\,\varphi(t)\,dt\to0$ for every $\varphi\in C_c^\infty(a,b)$, as one sees by partial integration, so $f=0$, while $\int_a^b\sin^2(kt)\,dt\to\frac{b-a}2$.
1. *A compact inclusion.* Let $w\ne0$ be an element of $H^1(\mathbb{R}^n)$, let $e_1$ be the first unit vector, and let $u_k(t)(x)=w(x-ke_1)$ for all $t$. These functions do not depend on the time, so $u_k'=0$, and they are bounded in $L^\infty(a,b;H^1(\mathbb{R}^n))$. In the sense of {prf:ref}`thm-aubin-lions-whole-space` they converge to $0$, but no subsequence converges in $L^p(a,b;L^2(\mathbb{R}^n))$, because $\|u_k(t)\|_2=\|w\|_2$ for all $t$ and $k$.
1. *The exponent $r>1$ in {prf:ref}`thm-aubin-lions`(2).* Let $(a,b)=(0,1)$, let $x_0\ne0$ be an element of $X_0$, and let $u_k(t)=\min(1,kt)\,x_0$. These functions are bounded in $L^\infty(0,1;X_0)$, and $\int_0^1\|u_k'(t)\|_{X_1}\,dt=\|x_0\|_{X_1}$ for all $k$. For $t=0$ we have $u_k(0)=0$, and for $t>0$ we have $u_k(t)\to x_0$. So no subsequence converges uniformly on $[0,1]$.

:::

% history

Hanche-Olsen and Holden report that Aubin proved a theorem of this kind in 1963, and that the
first proof of the inequality of {prf:ref}`lem-compact-inclusion-inequality` is in a book of J.-L.
Lions of 1961 {cite:p}`HancheOlsenHolden2024`. Brezis states the inequality as a lemma of J.-L.
Lions {cite:p}`Brezis2011`. Some authors call it Ehrling's lemma. Hanche-Olsen and Holden find in
the paper of Ehrling of 1954 similar estimates for the norms of concrete Sobolev spaces that do
not have the properties required in the lemma, and conclude that the name does not seem justified.
According to Chen, Jüngel, and Liu the theorem of 1963 was the first result on the compact
embedding of spaces of functions with values in a Banach space {cite:p}`ChenJungelLiu2014`.
Dubinskiĭ extended it in 1965 to nonlinear sets in the place of the space $X_0$, and Barrett
and Süli later corrected an oversight in his theorem.

Chen, Jüngel, and Liu write that Simon removed unnecessary assumptions on the spaces, and they
attribute to him the condition on the increments in time in the place of the bound for the
derivatives {cite:p}`ChenJungelLiu2014`. Hanche-Olsen and Holden attribute the characterisation of
the compact subsets of $L^p(a,b;X)$ at least to Aubin and Simon, and they prove its analogue for
functions on $\mathbb{R}^d$ in the same way as the Kolmogorov–Riesz theorem
{cite:p}`HancheOlsenHolden2024`.

Arendt, Dier, Laasri, and Ouhabaz use the theorem for the triple $V\subset H\subset V^*$ on the
way to the solution of a quasilinear heat equation, which they obtain from Schauder's fixed point
theorem {cite:p}`ArendtDierLaasriOuhabaz2014`. Arendt and Kreuter prove a version for functions of
several variables on a bounded open set with a Lipschitz boundary, after a theorem of Amann for
sets with a smooth boundary {cite:p}`ArendtKreuter2018`.

% formalisation-note

The inequality for compact inclusions is formalised in Tau Ceti by the Tau Ceti contributors, in the folder `TauCeti/Analysis/Normed/Operator/Compact`, and the Aubin–Lions lemma in the folder `TauCeti/Analysis/Sobolev/AubinLions`. There the statements are about sequences, the inclusions are arbitrary bounded operators of which the first is compact and the second is injective, and the derivatives are bounded in $L^r$ with $r>1$. The case $X=X_1$ is also formalised for $1\le p\le\infty$ as the compactness of an operator, in the folder `GraphStep` of `TauCeti/Analysis/Sobolev`.
