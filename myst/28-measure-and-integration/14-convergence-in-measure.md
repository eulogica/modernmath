(sec-convergence-in-measure)=
# Convergence in measure

A sequence of measurable functions converges in measure to a function $f$ if, for every $\varepsilon>0$, the measure of the set on which
the $n$-th function differs from $f$ by at least $\varepsilon$ tends to $0$. This kind of convergence is weaker than convergence almost
everywhere on spaces of finite measure, and weaker than convergence in the mean of any order. It is nevertheless strong enough for the
theorems on limits of integrals, and unlike convergence almost everywhere it is the convergence for a metric. The link with convergence
almost everywhere is made by two classical theorems: on a set of finite measure a sequence that converges almost everywhere converges
uniformly outside a set of small measure, and a sequence that converges in measure has a subsequence that converges almost everywhere.

This page contains, as its main results, Egorov's theorem ({prf:ref}`thm-egorov`), Riesz's theorem on subsequences
({prf:ref}`thm-subsequences-in-measure`), and the completeness theorem for convergence in measure
({prf:ref}`thm-cauchy-in-measure`).

It also contains the definition ({prf:ref}`def-convergence-in-measure`) with first rules
({prf:ref}`prop-rules-for-convergence-in-measure`); a criterion for convergence almost everywhere
({prf:ref}`lem-fast-convergence-in-measure`); continuous maps ({prf:ref}`cor-continuous-maps-and-convergence-in-measure`); Fatou's
lemma and dominated convergence for sequences that converge in measure ({prf:ref}`prop-limits-of-integrals-in-measure`); the space
of all measurable functions ({prf:ref}`def-space-of-measurable-functions`) and its metric
({prf:ref}`thm-metric-of-convergence-in-measure`); and examples that separate the kinds of convergence
({prf:ref}`ex-kinds-of-convergence`).

**Conventions.** On this page $(X,\mathcal{A},\mu)$ is a measure space, $E$ is a metric space with the metric $d$, and all
functions $X\to E$ are assumed to be strongly measurable ({prf:ref}`def-strongly-measurable-map`). For $E=\mathbb{R}$ and
$E=\mathbb{C}$, and for every separable $E$, these are the measurable functions. If $f$ and $g$ are such functions, then the function
$d(f,g)\colon x\mapsto d(f(x),g(x))$ is measurable. The notions and results of this page do not change if countably many of the functions
are changed on a set of measure zero, so they apply to functions that are only almost everywhere strongly measurable. The letter
$\mathbb{K}$ stands for $\mathbb{R}$ or $\mathbb{C}$.

(sec-cm-definition)=
## Definition and first rules

:::{prf:definition} Convergence in measure
:label: def-convergence-in-measure

Let $f$ and $f_1,f_2,\dots$ be strongly measurable functions $X\to E$.

1. The sequence $(f_n)$ *converges in measure* to $f$ if $\mu(\{d(f_n,f)\geq\varepsilon\})\to0$ as $n\to\infty$ for every
   $\varepsilon>0$.
1. It *converges locally in measure* to $f$ if $\mu(A\cap\{d(f_n,f)\geq\varepsilon\})\to0$ as $n\to\infty$ for every
   $\varepsilon>0$ and every measurable set $A\subseteq X$ of finite measure.
1. It is a *Cauchy sequence in measure* if for every $\varepsilon>0$ there is $n_0$ such that
   $\mu(\{d(f_m,f_n)\geq\varepsilon\})\leq\varepsilon$ for all $m,n\geq n_0$.
:::

If $\mu(X)=1$, convergence in measure is called *convergence in probability*. Uniform convergence implies convergence in measure, and
convergence in measure implies local convergence in measure. If $\mu$ is finite, the last two are the same.

:::{prf:proposition} Rules for convergence in measure
:label: prop-rules-for-convergence-in-measure

Let $f,f'$ and $f_1,f_2,\dots$ be strongly measurable functions $X\to E$, let $F$ be a metric space, and let $g$ and $g_1,g_2,\dots$ be
strongly measurable functions $X\to F$.

1. If $f_n\to f$ and $f_n\to f'$ in measure, then $f=f'$ almost everywhere. If $\mu$ is $\sigma$-finite, the same holds for local
   convergence in measure.
1. We have $f_n\to f$ and $g_n\to g$ in measure if and only if $(f_n,g_n)\to(f,g)$ in measure, for the metric on $E\times F$ that is
   the maximum of the two metrics.
1. If $\Phi\colon E\to F$ is uniformly continuous and $f_n\to f$ in measure, then $\Phi\circ f_n\to\Phi\circ f$ in measure. In
   particular, if $E$ is a normed space over $\mathbb{K}$, $f_n\to f$ and $h_n\to h$ in measure for functions with values in $E$, and
   $a,b\in\mathbb{K}$, then $af_n+bh_n\to af+bh$ in measure.

Items (2) and (3) hold also for local convergence in measure.
:::

:::{prf:proof}
(1) For every $n$ and every $\varepsilon>0$ the set $\{d(f,f')\geq\varepsilon\}$ is contained in the union of
$\{d(f_n,f)\geq\varepsilon/2\}$ and $\{d(f_n,f')\geq\varepsilon/2\}$. So its measure is $0$ if the convergence is in measure. The set
$\{f\neq f'\}$ is the union of these sets for $\varepsilon=1,\frac12,\frac13,\dots$. If $\mu$ is $\sigma$-finite and the convergence is
local, the same argument on each set of a countable cover of $X$ by sets of finite measure gives the claim.

(2) The functions $(f_n,g_n)$ and $(f,g)$ are strongly measurable by {prf:ref}`prop-rules-for-strongly-measurable-maps`(3). The set
of the points where their distance is at least $\varepsilon$ is the union of $\{d(f_n,f)\geq\varepsilon\}$ and
$\{d(g_n,g)\geq\varepsilon\}$.

(3) For $\varepsilon>0$ there is $\delta>0$ such that $d(y,y')<\delta$ implies $d(\Phi(y),\Phi(y'))<\varepsilon$ for all $y,y'\in E$. Then
$\{d(\Phi\circ f_n,\Phi\circ f)\geq\varepsilon\}$ is contained in $\{d(f_n,f)\geq\delta\}$. The map $(y,z)\mapsto ay+bz$ from $E\times E$
to $E$ is uniformly continuous, so the second claim follows from the first one and (2).

The proofs of (2) and (3) apply to the intersections of the sets with a set $A$ of finite measure.
:::

(sec-cm-almost-everywhere)=
## Convergence almost everywhere

:::{prf:theorem} Egorov's theorem
:label: thm-egorov

Let $f$ and $f_1,f_2,\dots$ be strongly measurable functions $X\to E$.

1. Let $A\subseteq X$ be a measurable set of finite measure such that $f_n(x)\to f(x)$ for almost every $x\in A$. For every $\eta>0$
   there is a measurable set $B\subseteq A$ with $\mu(A\setminus B)<\eta$ on which $f_n\to f$ uniformly.
1. Let $\mu$ be $\sigma$-finite, and let $f_n\to f$ almost everywhere on $X$. There are measurable sets
   $B_1\subseteq B_2\subseteq\cdots$ with $\mu(X\setminus\bigcup_kB_k)=0$ such that $f_n\to f$ uniformly on $B_k$ for every $k$.
:::

:::{prf:proof}
(1) For $k,m\geq1$ let

$$
A_{k,m}=\{x\in A:d(f_n(x),f(x))<1/k\text{ for every }n\geq m\}.
$$

These sets are measurable, and for fixed $k$ they increase with $m$. Their union for fixed $k$ contains every point of $A$ at which the
sequence converges to $f$, so that its complement in $A$ has measure zero. Since $\mu(A)<\infty$, there is a number $m_k$ with
$\mu(A\setminus A_{k,m_k})<2^{-k}\eta$. Let $B=\bigcap_kA_{k,m_k}$. Then $\mu(A\setminus B)<\sum_k2^{-k}\eta=\eta$. If $x\in B$ and
$n\geq m_k$, then $d(f_n(x),f(x))<1/k$, and $m_k$ does not depend on $x$.

(2) Let $X$ be the union of the measurable sets $X_1\subseteq X_2\subseteq\cdots$ of finite measure. By (1) there are measurable sets
$C_k\subseteq X_k$ with $\mu(X_k\setminus C_k)<2^{-k}$ on which the convergence is uniform. It is uniform on $B_k=C_1\cup\dots\cup C_k$.
Let $C$ be the union of all $C_k$. For every $m$ the set $X_m\setminus C$ is contained in $X_k\setminus C_k$ for every $k\geq m$, and so
it has measure zero. Hence $\mu(X\setminus C)=0$.
:::

:::{prf:lemma} Fast convergence in measure
:label: lem-fast-convergence-in-measure

Let $f$ and $f_1,f_2,\dots$ be strongly measurable functions $X\to E$, and let $\varepsilon_1,\varepsilon_2,\dots$ be positive numbers
with $\varepsilon_n\to0$. If $\sum_n\mu(\{d(f_n,f)\geq\varepsilon_n\})<\infty$, then $f_n\to f$ almost everywhere.
:::

:::{prf:proof}
By {prf:ref}`lem-finite-membership` almost every point $x$ belongs to only finitely many of the sets $\{d(f_n,f)\geq\varepsilon_n\}$. For
such $x$ we have $d(f_n(x),f(x))<\varepsilon_n$ for all large $n$.
:::

:::{prf:theorem} Riesz's theorem on subsequences
:label: thm-subsequences-in-measure

Let $f$ and $f_1,f_2,\dots$ be strongly measurable functions $X\to E$.

1. If $f_n\to f$ almost everywhere, then $f_n\to f$ locally in measure. So if $\mu$ is finite, then $f_n\to f$ in measure.
1. If $f_n\to f$ in measure, then a subsequence of $(f_n)$ converges to $f$ almost everywhere. If $\mu$ is $\sigma$-finite, the same
   holds if $f_n\to f$ locally in measure.
1. Let $\mu$ be $\sigma$-finite. Then $f_n\to f$ locally in measure if and only if every subsequence of $(f_n)$ has a subsequence that
   converges to $f$ almost everywhere.
:::

:::{prf:proof}
(1) Let $A$ be a measurable set of finite measure, let $\varepsilon>0$ and $\eta>0$, and let $B\subseteq A$ be the set of
{prf:ref}`thm-egorov`(1). For all large $n$ we have $d(f_n,f)<\varepsilon$ on $B$, and hence
$\mu(A\cap\{d(f_n,f)\geq\varepsilon\})\leq\mu(A\setminus B)<\eta$.

(2) In the first case there are numbers $n_1<n_2<\cdots$ with $\mu(\{d(f_{n_k},f)\geq2^{-k}\})\leq2^{-k}$, and the subsequence $(f_{n_k})$
converges to $f$ almost everywhere by {prf:ref}`lem-fast-convergence-in-measure`. In the second case let $X$ be the union of the
measurable sets $X_1\subseteq X_2\subseteq\cdots$ of finite measure, and choose $n_1<n_2<\cdots$ with
$\mu(X_k\cap\{d(f_{n_k},f)\geq2^{-k}\})\leq2^{-k}$. For every $m$ the lemma, applied to the measure space $X_m$ and the functions
$f_{n_k}$ with $k\geq m$, shows that $f_{n_k}\to f$ almost everywhere on $X_m$.

(3) If $f_n\to f$ locally in measure, then every subsequence has this property too, and (2) applies to it. Conversely, suppose that
$(f_n)$ does not converge to $f$ locally in measure. Then there are a set $A$ of finite measure, numbers $\varepsilon,\eta>0$, and a
subsequence $(f_{n_k})$ with $\mu(A\cap\{d(f_{n_k},f)\geq\varepsilon\})\geq\eta$ for every $k$. By (1) no subsequence of $(f_{n_k})$
converges to $f$ almost everywhere.
:::

:::{prf:corollary} Continuous maps
:label: cor-continuous-maps-and-convergence-in-measure

Let $\Phi\colon E\to F$ be a continuous map between metric spaces, and let $f$ and $f_1,f_2,\dots$ be strongly measurable functions
$X\to E$. If $f_n\to f$ locally in measure, then $\Phi\circ f_n\to\Phi\circ f$ locally in measure. In particular, if $f_n\to f$ and
$g_n\to g$ locally in measure for functions with values in $\mathbb{K}$, then $f_ng_n\to fg$ locally in measure.
:::

:::{prf:proof}
It is enough to consider the restrictions of the functions to a set $A$ of finite measure. There we use
{prf:ref}`thm-subsequences-in-measure`(3). Every subsequence of $(f_n)$ has a subsequence $(f_{n_k})$ that converges to $f$ almost
everywhere on $A$, and then $\Phi\circ f_{n_k}\to\Phi\circ f$ almost everywhere on $A$. The second claim follows from the first one for
the map $(y,z)\mapsto yz$, with {prf:ref}`prop-rules-for-convergence-in-measure`(2).
:::

:::{prf:theorem} Completeness for convergence in measure
:label: thm-cauchy-in-measure

Let $E$ be complete, and let $f_1,f_2,\dots$ be strongly measurable functions $X\to E$. Then $(f_n)$ converges in measure to a strongly
measurable function if and only if it is a Cauchy sequence in measure. The limit is unique up to equality almost everywhere.
:::

:::{prf:proof}
The uniqueness is {prf:ref}`prop-rules-for-convergence-in-measure`(1). If $f_n\to f$ in measure, then $(f_n)$ is a Cauchy sequence
in measure, because $\{d(f_m,f_n)\geq\varepsilon\}$ is contained in the union of $\{d(f_m,f)\geq\varepsilon/2\}$ and
$\{d(f_n,f)\geq\varepsilon/2\}$.

Let $(f_n)$ be a Cauchy sequence in measure. We may assume that $X$ is not empty. There are numbers $n_1<n_2<\cdots$ with

$$
\mu(\{d(f_m,f_n)\geq2^{-k}\})\leq2^{-k}\qquad\text{for all }m,n\geq n_k.
$$

Let $F_k$ be the union of the sets $\{d(f_{n_j},f_{n_{j+1}})\geq2^{-j}\}$ with $j\geq k$. Then $\mu(F_k)\leq2^{1-k}$. If $x\notin F_k$ and
$j\geq i\geq k$, then

$$
d(f_{n_i}(x),f_{n_j}(x))<\sum_{l\geq i}2^{-l}=2^{1-i}.
$$

So the sequence $(f_{n_j}(x))_j$ converges for every $x\notin F_k$, and it converges outside the set $\bigcap_kF_k$, which has measure
zero. By {prf:ref}`prop-coincidence-and-convergence-sets`(2) the set $C$ of the points at which it converges is measurable, and its
limit is a strongly measurable function on $C$. Let $f$ be this limit on $C$ and a constant outside $C$. Then $f$ is strongly measurable
by {prf:ref}`prop-rules-for-strongly-measurable-maps`(4), and $d(f_{n_k}(x),f(x))\leq2^{1-k}$ for $x\notin F_k$. If $n\geq n_k$,
then the set $\{d(f_n,f)\geq2^{2-k}\}$ is contained in $\{d(f_n,f_{n_k})\geq2^{-k}\}\cup F_k$, since $2^{-k}+2^{1-k}<2^{2-k}$. So its
measure is at most $2^{-k}+2^{1-k}<2^{2-k}$. This holds for every $k$, and hence $f_n\to f$ in measure.
:::

(sec-cm-integrals)=
## Limits of integrals

:::{prf:proposition} Integrals and convergence in measure
:label: prop-limits-of-integrals-in-measure

Let $E$ be a normed space, and let $f$ and $f_1,f_2,\dots$ be strongly measurable functions $X\to E$.

1. Let $p>0$. If $\int\|f_n-f\|^p\,d\mu\to0$, then $f_n\to f$ in measure. If $\sum_n\int\|f_n-f\|^p\,d\mu<\infty$, then $f_n\to f$ also
   almost everywhere.
1. (Fatou's lemma) Suppose that $f_n\to f$ in measure, or that $\mu$ is $\sigma$-finite and $f_n\to f$ locally in measure. Then

   $$
   \int\|f\|\,d\mu\leq\liminf_{n\to\infty}\int\|f_n\|\,d\mu.
   $$

1. (Dominated convergence) Suppose in addition to the assumptions of (2) that there is a measurable function $g\colon X\to[0,\infty]$
   with $\int g\,d\mu<\infty$ and $\|f_n\|\leq g$ almost everywhere for every $n$. Then $\int\|f_n-f\|\,d\mu\to0$. If $E=\mathbb{K}$, then
   $f$ and all $f_n$ are integrable, and $\int f_n\,d\mu\to\int f\,d\mu$.
:::

:::{prf:proof}
(1) By Markov's inequality ({prf:ref}`prop-markov-inequality`) we have
$\mu(\{\|f_n-f\|\geq\varepsilon\})\leq\varepsilon^{-p}\int\|f_n-f\|^p\,d\mu$ for every $\varepsilon>0$. This proves the first claim. In
the second case $\int\sum_n\|f_n-f\|^p\,d\mu=\sum_n\int\|f_n-f\|^p\,d\mu<\infty$ by {prf:ref}`cor-integration-of-series`. So
$\sum_n\|f_n(x)-f(x)\|^p$ is finite for almost every $x$, and then $f_n(x)\to f(x)$.

(2) There is a subsequence $(f_{n_k})$ for which $\int\|f_{n_k}\|\,d\mu$ converges to the right-hand side. By
{prf:ref}`thm-subsequences-in-measure`(2) we may assume, after passing to a further subsequence, that $f_{n_k}\to f$ almost everywhere.
Then $\|f_{n_k}\|\to\|f\|$ almost everywhere, and the claim follows from {prf:ref}`thm-fatou`(1).

(3) Suppose that $\int\|f_n-f\|\,d\mu$ does not converge to $0$. Then there are $\delta>0$ and a subsequence with
$\int\|f_{n_k}-f\|\,d\mu\geq\delta$ for every $k$, and as in (2) we may assume that $f_{n_k}\to f$ almost everywhere. Then $\|f\|\leq g$
and $\|f_{n_k}-f\|\leq2g$ almost everywhere, and $g$ is finite almost everywhere. So $\int\|f_{n_k}-f\|\,d\mu\to0$ by
{prf:ref}`thm-dominated-convergence`, a contradiction. For $E=\mathbb{K}$ the last claim follows from
$|\int f_n\,d\mu-\int f\,d\mu|\leq\int|f_n-f|\,d\mu$ ({prf:ref}`prop-rules-for-integrable-functions`).
:::

(sec-cm-space)=
## The space of measurable functions

:::{prf:definition} The space of measurable functions
:label: def-space-of-measurable-functions

The set $L^0(\mu;E)$ consists of the classes of strongly measurable functions $X\to E$, where two functions are in the same class if they
are equal almost everywhere. We write $L^0(\mu)$ for $L^0(\mu;\mathbb{K})$. If $\nu$ is a finite measure on $\mathcal{A}$ that has the
same null sets as $\mu$, then we put

$$
\rho_\nu(f,g)=\int\min(1,d(f,g))\,d\nu\qquad(f,g\in L^0(\mu;E)).
$$
:::

The number $\rho_\nu(f,g)$ depends only on the classes of $f$ and $g$. If $\mu$ is $\sigma$-finite, then there is a finite measure $\nu$
with the same null sets by {prf:ref}`prop-strictly-positive-integrable-function`, and if $\mu$ is finite, one can take $\nu=\mu$.

:::{prf:theorem} The metric of convergence in measure
:label: thm-metric-of-convergence-in-measure

Let $\mu$ be $\sigma$-finite, let $E$ be a nonempty metric space, and let $\nu$ be a finite measure on $\mathcal{A}$ with the same null
sets as $\mu$.

1. The function $\rho_\nu$ is a metric on $L^0(\mu;E)$. A sequence $(f_n)$ converges to $f$ for this metric if and only if $f_n\to f$
   locally in measure for $\mu$. In particular the topology of $L^0(\mu;E)$ does not depend on $\nu$.
1. If $E$ is complete, then $L^0(\mu;E)$ is complete for the metric $\rho_\nu$.
1. The classes of the simple maps are dense in $L^0(\mu;E)$.
1. If $E$ is a normed space over $\mathbb{K}$, then $L^0(\mu;E)$ is a topological vector space over $\mathbb{K}$.
:::

:::{prf:proof}
(1) The function $\min(1,d)$ is a metric on $E$. So $\rho_\nu$ is symmetric and satisfies the triangle inequality, and it has finite
values because $\nu$ is finite. By {prf:ref}`prop-markov-inequality`(2) we have $\rho_\nu(f,g)=0$ if and only if $d(f,g)=0$ almost
everywhere, for $\nu$ or equivalently for $\mu$. This means that $f$ and $g$ are in the same class.

Let $\rho_\nu(f_n,f)\to0$. Every subsequence of $(f_n)$ has a subsequence $(f_{n_k})$ with $\sum_k\rho_\nu(f_{n_k},f)<\infty$. Then
$\sum_k\min(1,d(f_{n_k},f))$ has a finite integral for $\nu$, so it is finite almost everywhere, and $f_{n_k}\to f$ almost everywhere. By
{prf:ref}`thm-subsequences-in-measure`(3) we have $f_n\to f$ locally in measure for $\mu$. Conversely, let $f_n\to f$ locally in
measure for $\mu$, and suppose that there are $\delta>0$ and a subsequence with $\rho_\nu(f_{n_k},f)\geq\delta$ for every $k$. By the same
theorem we may assume that $f_{n_k}\to f$ almost everywhere. Then $\rho_\nu(f_{n_k},f)\to0$ by dominated convergence for the finite
measure $\nu$ ({prf:ref}`thm-dominated-convergence`), a contradiction.

(2) Let $(f_n)$ be a Cauchy sequence for $\rho_\nu$. For $0<\varepsilon\leq1$ Markov's inequality gives
$\nu(\{d(f_m,f_n)\geq\varepsilon\})\leq\varepsilon^{-1}\rho_\nu(f_m,f_n)$, so $(f_n)$ is a Cauchy sequence in measure for $\nu$. By
{prf:ref}`thm-cauchy-in-measure` there is $f\in L^0(\mu;E)$ with $f_n\to f$ in measure for $\nu$. By (1), applied to $\nu$ in place of
$\mu$, we have $\rho_\nu(f_n,f)\to0$.

(3) A strongly measurable function $f$ is the limit of simple maps $f_n$ at every point, and $\rho_\nu(f_n,f)\to0$ by dominated
convergence.

(4) Let $f_n\to f$ and $g_n\to g$ in $L^0(\mu;E)$ and $c_n\to c$ in $\mathbb{K}$. Every sequence of indices has a subsequence along which
$f_n\to f$ and $g_n\to g$ almost everywhere, and along it $c_nf_n+g_n\to cf+g$ almost everywhere. So $c_nf_n+g_n\to cf+g$ in $L^0(\mu;E)$
by (1) and {prf:ref}`thm-subsequences-in-measure`(3). Since the topologies are given by metrics, this shows that addition and
multiplication by scalars are continuous.
:::

:::{prf:example} Kinds of convergence
:label: ex-kinds-of-convergence

We consider Lebesgue measure on intervals of $\mathbb{R}$.

1. On $[0,1)$ let $f_n$ be the indicator function of $[j2^{-k},(j+1)2^{-k})$ if $n=2^k+j$ with $k\geq0$ and $0\leq j<2^k$. Then
   $\int f_n\,d\mu=2^{-k}\to0$, so $f_n\to0$ in measure. But at every point infinitely many $f_n$ have the value $1$, and infinitely many
   have the value $0$. So the sequence converges at no point.
1. On $[0,\infty)$ the functions $1_{[n,\infty)}$ converge to $0$ at every point, and hence locally in measure, but not in measure. If
   $B$ is a measurable set whose complement has finite measure, then $B$ meets $[n,\infty)$ for every $n$, so the convergence is not
   uniform on $B$. Hence the assumption $\mu(A)<\infty$ in {prf:ref}`thm-egorov`(1) cannot be omitted.
1. On $[0,1)$ the functions $x\mapsto x^n$ converge to $0$ at every point. They converge uniformly on $[0,1-\eta]$ for every
   $\eta\in(0,1)$, but on no set $B$ with $\mu(B)=1$, since such a set contains points arbitrarily close to $1$. So one cannot take
   $\eta=0$ in {prf:ref}`thm-egorov`(1).
1. On $[0,\infty)$ the functions $f_n(x)=x+\frac1n$ converge uniformly, and so in measure, to $f(x)=x$. But $f_n^2-f^2\geq1$ on
   $[\frac n2,\infty)$, so $f_n^2$ does not converge to $f^2$ in measure. Hence
   {prf:ref}`cor-continuous-maps-and-convergence-in-measure` does not hold for convergence in measure in place of local convergence in
   measure.
:::

There is no topology on the set of measurable functions $[0,1)\to\mathbb{R}$ whose convergent sequences are the sequences that converge
almost everywhere, with the same limits. For let $(f_n)$ be the sequence in {prf:ref}`ex-kinds-of-convergence`(1). Every subsequence of
it has a subsequence that converges to $0$ almost everywhere. In such a topology $(f_n)$ would therefore converge to $0$, because a
sequence in a topological space converges to a point if every subsequence has a subsequence that converges to the point.

% history

Riesz introduced convergence in measure in a note of 1909, for functions on the line {cite:p}`Riesz1909Suites`. He recalls that Lebesgue had
observed, in his lectures on trigonometric series, that convergence almost everywhere implies convergence in measure, and he adds that the
proof given there needs a correction. The note contains the theorem on subsequences, the completeness theorem, the extension of Fatou's
lemma, and the consequence that a sequence with $\int|f_m-f_n|^p\to0$ has a limit in the mean of order $p$, for every $p>0$. Egorov's
theorem is in a note of 1911 on sequences of functions on an interval {cite:p}`Egoroff1911`. A year earlier Severini had stated the same
conclusion for convergent series of orthogonal functions: they converge uniformly outside a set of arbitrarily small measure
(pp. 1–2 of {cite}`Severini1910`). Riesz returned to the theorem in 1922, and remarked that it follows from the first principles of Lebesgue's
theory (p. 18 of {cite}`Riesz1922Egoroff`).

The text follows Section 3.1 of the book of Cohn {cite:p}`Cohn2013`, with values in a metric space as in the book of Kallenberg
{cite:p}`Kallenberg2021`. Fremlin treats the topology of local convergence in measure for arbitrary measures, where it is metrizable if and
only if the measure is $\sigma$-finite (245E of {cite}`Fremlin2003`). That convergence almost everywhere does not come from a topology is shown
in the same way in an exercise of Cohn, for semimetrics (Exercise 3.2.15 of {cite}`Cohn2013`).

% formalisation-note

The formalisation links on this page point to Mathlib. Egorov's theorem is in `Mathlib/MeasureTheory/Function/Egorov.lean` (by
Kexing Ying), and convergence in measure is in `Mathlib/MeasureTheory/Function/ConvergenceInMeasure.lean` (by Rémy Degenne and
Kexing Ying), where the sequence may be replaced by a family indexed by a filter. The classes of functions for equality almost everywhere
are in `Mathlib/MeasureTheory/Function/AEEqFun.lean` (by Johannes Hölzl and Zhouhang Zhou).
