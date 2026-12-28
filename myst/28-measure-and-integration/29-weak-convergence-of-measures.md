---
description: "Finite Borel measures converge weakly when the integrals of all bounded continuous functions converge. This is the convergence used in limit theorems of probability."
---

(sec-weak-convergence-of-measures)=
# Weak convergence of measures

Finite Borel measures $\mu_i$ on a topological space converge weakly to a finite Borel measure $\mu$ if the integrals $\int f\,d\mu_i$
converge to $\int f\,d\mu$ for every bounded continuous function $f$. The measures of single sets need not converge: the point masses at
the points $\frac1n$ converge weakly to the point mass at $0$, but the measures of the set $\{0\}$ do not. Weak convergence is convergence
in a topology on the set of all finite Borel measures, and it is the notion of convergence that is used in the limit theorems of
probability theory.

This page contains, as its main results, the portmanteau theorem, which describes weak convergence by the measures of closed sets, of open
sets, and of sets with a null frontier ({prf:ref}`thm-portmanteau`); the theorems that weak convergence is preserved by maps that are
continuous almost everywhere ({prf:ref}`thm-mapping-weak-convergence`) and by finite products
({prf:ref}`thm-products-weak-convergence`); and the theorem that the point masses embed a Tychonoff space in its space of probability
measures ({prf:ref}`thm-point-mass-embedding`).

It also contains the definition and the basic properties of the weak topology ({prf:ref}`def-weak-topology-on-measures` and
{prf:ref}`prop-weak-topology-on-measures`); the uniqueness of limits ({prf:ref}`thm-weak-limits-unique`); a criterion for weak
convergence by a $\pi$-system ({prf:ref}`thm-pi-system-weak-convergence`); images under continuous maps
({prf:ref}`prop-images-weak-topology`); and a theorem on algebras of continuous functions whose integrals determine a measure
({prf:ref}`thm-separating-subalgebras`).

**Conventions.** On this page $X$ is a topological space, and all measures on $X$ are Borel measures. We write $\mathcal{M}(X)$
for the set of the finite Borel measures on $X$ and $\mathcal{P}(X)$ for the set of the Borel probability measures on $X$. The space
$C_b(X,\mathbb{K})$ of the bounded continuous functions $X\to\mathbb{K}$ is as in {prf:ref}`def-bounded-continuous-maps`, and
$C_b(X,[0,\infty))$ is the set of the bounded continuous functions $X\to[0,\infty)$. Nets and their limits are as in
{prf:ref}`def-filter-convergence`. For a net $(a_i)_{i\in I}$ of real numbers we put $\limsup_ia_i=\inf_j\sup_{i\geq j}a_i$ and
$\liminf_ia_i=\sup_j\inf_{i\geq j}a_i$. A sequence is a net, and a reader who is interested only in sequences may read every net on this
page as a sequence. The frontier of $A\subseteq X$ is $\partial A$. Metrizable spaces are perfectly normal, so the results on perfectly
normal spaces hold for them.

(sec-wm-topology)=
## The weak topology

:::{prf:definition} Weak topology on spaces of measures
:label: def-weak-topology-on-measures

The *weak topology* on $\mathcal{M}(X)$ is the coarsest topology for which the function

$$
\mathcal{M}(X)\to\mathbb{R},\qquad\mu\mapsto\int f\,d\mu,
$$

is continuous for every $f\in C_b(X,\mathbb{R})$. The set $\mathcal{P}(X)$ carries the topology induced by $\mathcal{M}(X)$. A net
$(\mu_i)$ in $\mathcal{M}(X)$ *converges weakly* to $\mu\in\mathcal{M}(X)$ if it converges to $\mu$ in the weak topology. We write
$\mu_i\to\mu$.
:::

The integral is defined because a bounded continuous function is measurable for the Borel sets and is integrable for every finite Borel
measure. The next proposition says that weak convergence means the convergence of all these integrals.

:::{prf:proposition} Properties of the weak topology
:label: prop-weak-topology-on-measures

Let $\mu\in\mathcal{M}(X)$, and let $(\mu_i)$ be a net in $\mathcal{M}(X)$.

1. The following are equivalent: $\mu_i\to\mu$; $\int f\,d\mu_i\to\int f\,d\mu$ for every $f\in C_b(X,\mathbb{R})$;
   $\int f\,d\mu_i\to\int f\,d\mu$ for every $f\in C_b(X,[0,\infty))$; and $\int f\,d\mu_i\to\int f\,d\mu$ for every
   $f\in C_b(X,\mathbb{C})$.
1. Let $T$ be a topological space. A map $t\mapsto\nu_t$ from $T$ to $\mathcal{M}(X)$ is continuous if and only if the function
   $t\mapsto\int f\,d\nu_t$ is continuous for every $f\in C_b(X,\mathbb{R})$. The same holds for $\mathcal{P}(X)$.
1. The function $\mu\mapsto\mu(X)$ on $\mathcal{M}(X)$ is continuous, and so are the maps $(\mu,\nu)\mapsto\mu+\nu$ from
   $\mathcal{M}(X)\times\mathcal{M}(X)$ to $\mathcal{M}(X)$ and $(c,\mu)\mapsto c\mu$ from $[0,\infty)\times\mathcal{M}(X)$ to
   $\mathcal{M}(X)$. If $\mu_i(X)\to0$, then $\mu_i\to0$.
1. Let $\mu\neq0$. Then $\mu_i\to\mu$ if and only if $\mu_i(X)\to\mu(X)$ and the probability measures $\mu_i(X)^{-1}\mu_i$, which are
   defined for all large $i$ by the first condition, converge weakly to $\mu(X)^{-1}\mu$.
1. The weak topology is induced by the weak* topology of the dual of the Banach space $C_b(X,\mathbb{R})$ under the map that assigns to
   $\mu$ the functional $f\mapsto\int f\,d\mu$.
:::

:::{prf:proof}
(1) A net converges to a point in an initial topology if and only if its images under all the maps converge, because the finite
intersections of the sets $\{\nu:|\int f\,d\nu-\int f\,d\mu|<\varepsilon\}$ form a fundamental system of neighbourhoods of $\mu$. This is
the first equivalence. A function $f\in C_b(X,\mathbb{R})$ is the difference of $\max(f,0)$ and $\max(-f,0)$, which belong to
$C_b(X,[0,\infty))$, and the real part and the imaginary part of a function in $C_b(X,\mathbb{C})$ belong to $C_b(X,\mathbb{R})$. So the
other equivalences follow from the linearity of the integral.

(2) This is the universal property of initial topologies ({prf:ref}`prop-initial-topologies`(2)).

(3) The number $\mu(X)$ is the integral of the constant function $1$. We have $\int f\,d(\mu+\nu)=\int f\,d\mu+\int f\,d\nu$ and
$\int f\,d(c\mu)=c\int f\,d\mu$, and the sum and the product of two numbers depend continuously on them. So the second claim follows from
(2). If $\mu_i(X)\to0$, then $|\int f\,d\mu_i|\leq\sup_X|f|\cdot\mu_i(X)\to0$ for every $f\in C_b(X,\mathbb{R})$.

(4) If $\mu_i\to\mu$, then $\mu_i(X)\to\mu(X)>0$ by (3), so $\mu_i(X)>0$ for all large $i$, and $\mu_i(X)^{-1}\to\mu(X)^{-1}$. The claim
on the normalised measures follows from (3). Conversely, (3) shows that $\mu_i=\mu_i(X)\cdot\mu_i(X)^{-1}\mu_i$ converges to
$\mu(X)\cdot\mu(X)^{-1}\mu=\mu$.

(5) The functional is linear, and it is bounded, because $|\int f\,d\mu|\leq\mu(X)\sup_X|f|$. The weak* topology is the coarsest topology
for which the evaluations at all $f\in C_b(X,\mathbb{R})$ are continuous, and the claim follows from
{prf:ref}`prop-initial-topologies`(4), applied to the family of these evaluations.
:::

If $X$ is compact, then $C_b(X,\mathbb{R})$ is the space $C(X,\mathbb{R})$ of all continuous functions. Without a hypothesis on $X$ there
may be few continuous functions, and different measures may have the same integrals. In a perfectly normal space a finite measure is
determined by the integrals of the bounded continuous functions ({prf:ref}`thm-measures-determined-by-continuous-functions`).

:::{prf:theorem} Uniqueness of weak limits
:label: thm-weak-limits-unique

Let $X$ be a perfectly normal space, for example a metrizable space. Then $\mathcal{M}(X)$ and $\mathcal{P}(X)$ are Hausdorff spaces. In
particular a net in $\mathcal{M}(X)$ converges weakly to at most one measure.
:::

:::{prf:proof}
Let $\mu$ and $\nu$ be different finite measures. By {prf:ref}`thm-measures-determined-by-continuous-functions`(1) there is
$f\in C_b(X,\mathbb{R})$ with $\int f\,d\mu\neq\int f\,d\nu$. The inverse images of disjoint neighbourhoods of these two numbers under the
continuous function $\varrho\mapsto\int f\,d\varrho$ are disjoint neighbourhoods of $\mu$ and $\nu$. So $\mathcal{M}(X)$ is a Hausdorff
space, and so is its subspace $\mathcal{P}(X)$.
:::

(sec-wm-portmanteau)=
## The portmanteau theorem

:::{prf:theorem} Portmanteau theorem
:label: thm-portmanteau

Let $X$ be a perfectly normal space, for example a metrizable space, let $\mu\in\mathcal{M}(X)$, and let $(\mu_i)$ be a net in
$\mathcal{M}(X)$ with $\mu_i(X)\to\mu(X)$. For instance, let $\mu$ and all the $\mu_i$ be probability measures. The following are
equivalent:

- (a) $\mu_i\to\mu$;
- (b) $\limsup_i\mu_i(F)\leq\mu(F)$ for every closed set $F\subseteq X$;
- (c) $\liminf_i\mu_i(G)\geq\mu(G)$ for every open set $G\subseteq X$;
- (d) $\mu_i(A)\to\mu(A)$ for every Borel set $A\subseteq X$ with $\mu(\partial A)=0$.

If $d$ is a metric that defines the topology of $X$, then these conditions are also equivalent to the following one:

- (e) $\int f\,d\mu_i\to\int f\,d\mu$ for every bounded Lipschitz function $f\colon X\to\mathbb{R}$ for the metric $d$.

In every topological space $X$ the conditions (b) and (c) are equivalent, and they imply (a) and (d).
:::

:::{prf:proof}
The conditions (b) and (c) are equivalent, because $\mu_i(X\setminus F)=\mu_i(X)-\mu_i(F)$ and $\mu_i(X)\to\mu(X)$.

(b) and (c) imply (d). Let $\mu(\partial A)=0$. The interior $A^\circ$ and the closure $\overline{A}$ have the same measure $\mu(A)$, and

$$
\mu(A^\circ)\leq\liminf_i\mu_i(A^\circ)\leq\liminf_i\mu_i(A)\leq\limsup_i\mu_i(A)\leq\limsup_i\mu_i(\overline{A})\leq\mu(\overline{A}).
$$

(c) implies (a). Let $f\in C_b(X,\mathbb{R})$. The convergence of the integrals of $f$ is equivalent to the convergence of the integrals
of $af+b$ for real numbers $a\neq0$ and $b$, because $\mu_i(X)\to\mu(X)$. So we may assume that $0<f<1$. For $k\geq1$ we have

$$
\frac1k\sum_{j=1}^k1_{\{f>j/k\}}\leq f\leq\frac1k+\frac1k\sum_{j=1}^k1_{\{f>j/k\}},
$$

because the sum has the value $m$ at a point $x$ with $\frac mk<f(x)\leq\frac{m+1}k$. The sets $\{f>j/k\}$ are open, and (c) gives

$$
\begin{gathered}
\liminf_i\int f\,d\mu_i\geq\frac1k\sum_{j=1}^k\liminf_i\mu_i(\{f>j/k\})\\
\geq\frac1k\sum_{j=1}^k\mu(\{f>j/k\})\geq\int f\,d\mu-\frac{\mu(X)}k.
\end{gathered}
$$

So $\liminf_i\int f\,d\mu_i\geq\int f\,d\mu$. The same holds for $1-f$, and therefore $\limsup_i\int f\,d\mu_i\leq\int f\,d\mu$.

So far $X$ was an arbitrary topological space. Now let $X$ be perfectly normal, let $F\subseteq X$ be closed, and let $f\colon X\to[0,1]$
be a continuous function with $F=f^{-1}(0)$ ({prf:ref}`thm-perfectly-normal-zero-sets`).

(a) implies (b). The functions $g_n=(1-f)^n$ satisfy $1_F\leq g_n\leq1$ and converge pointwise to $1_F$. So

$$
\limsup_i\mu_i(F)\leq\lim_i\int g_n\,d\mu_i=\int g_n\,d\mu
$$

for every $n$, and $\int g_n\,d\mu\to\mu(F)$ for $n\to\infty$ by the dominated convergence theorem.

(d) implies (b). For $0<r<1$ the set $F_r=\{f\leq r\}$ is closed, and $\{f<r\}$ is an open subset of $F_r$. So
$\partial F_r\subseteq\{f=r\}$. The sets $\{f=r\}$ are disjoint, and $\mu$ is finite, so $\mu(\{f=r\})>0$ for at most countably many
numbers $r$. Hence there are $r_1>r_2>\cdots$ with $r_n\to0$ and $\mu(\partial F_{r_n})=0$. By (d),

$$
\limsup_i\mu_i(F)\leq\lim_i\mu_i(F_{r_n})=\mu(F_{r_n}),
$$

and $\mu(F_{r_n})\to\mu(F)$, because $F$ is the intersection of the decreasing sequence of the sets $F_{r_n}$.

It is clear that (a) implies (e). (e) implies (b): we may assume that $F\neq\emptyset$. Then the functions $g_n(x)=\max(0,1-n\,d(x,F))$
are bounded and Lipschitz ({prf:ref}`prop-distance-to-set`), they satisfy $1_F\leq g_n\leq1$, and they converge pointwise to $1_F$,
because $F$ is closed. We conclude as in the proof that (a) implies (b).
:::

If $A$ is open and closed, then its frontier is empty, so $\mu_i\to\mu$ implies $\mu_i(A)\to\mu(A)$. In general the inequalities in (b)
and (c) are strict, and the condition on the frontier in (d) cannot be omitted.

:::{prf:example} Point masses and Riemann sums
:label: ex-weak-convergence

1. On $\mathbb{R}$ we have $\delta_{1/n}\to\delta_0$. But $\delta_{1/n}(\{0\})=0$ for every $n$, while $\delta_0(\{0\})=1$, and
   $\delta_{1/n}((0,\infty))=1$, while $\delta_0((0,\infty))=0$.
1. On $[0,1]$ let $\mu_n=\frac1n\sum_{k=1}^n\delta_{k/n}$, and let $\lambda$ be Lebesgue measure. Then $\mu_n\to\lambda$. But
   $\mu_n([0,1]\cap\mathbb{Q})=1$ for every $n$, while $\lambda([0,1]\cap\mathbb{Q})=0$.
:::

:::{prf:proof}
(1) For a continuous function $f$ we have $\int f\,d\delta_{1/n}=f(\frac1n)\to f(0)=\int f\,d\delta_0$.

(2) For a continuous function $f$ on $[0,1]$ the integral $\int f\,d\mu_n=\frac1n\sum_{k=1}^nf(\frac kn)$ differs from $\int f\,d\lambda$
by at most the supremum of $|f(s)-f(t)|$ for $|s-t|\leq\frac1n$. This supremum tends to $0$, because $f$ is uniformly continuous. The set
$[0,1]\cap\mathbb{Q}$ is countable, so it is a null set for $\lambda$.
:::

It is often enough to test the convergence on a system of simple sets, such as intervals.

:::{prf:theorem} Criterion by a $\pi$-system
:label: thm-pi-system-weak-convergence

Let $X$ be a second countable space, let $\mu\in\mathcal{P}(X)$, and let $(\mu_i)$ be a net in $\mathcal{P}(X)$. Let $\mathcal{S}$ be a
$\pi$-system of Borel sets such that for every open set $U\subseteq X$ and every $x\in U$ there is $S\in\mathcal{S}$ with
$x\in S^\circ\subseteq S\subseteq U$, where $S^\circ$ is the interior of $S$. If $\mu_i(S)\to\mu(S)$ for every $S\in\mathcal{S}$, then
$\mu_i\to\mu$.
:::

:::{prf:proof}
Let $S_1,\dots,S_m\in\mathcal{S}$. By the inclusion–exclusion formula $\mu_i(S_1\cup\dots\cup S_m)$ is a sum of numbers
$\pm\mu_i(S_{j_1}\cap\dots\cap S_{j_k})$, and the intersections are empty or belong to $\mathcal{S}$. So
$\mu_i(S_1\cup\dots\cup S_m)\to\mu(S_1\cup\dots\cup S_m)$.

Let $G\subseteq X$ be open, and let $r<\mu(G)$. For every $x\in G$ we choose $S_x\in\mathcal{S}$ with
$x\in S_x^\circ\subseteq S_x\subseteq G$. By Lindelöf's theorem countably many of the open sets $S_x^\circ$ cover $G$
({prf:ref}`thm-second-countable-lindelof`). So there is a finite union $T\subseteq G$ of the sets $S_x$ with $\mu(T)>r$, and

$$
\liminf_i\mu_i(G)\geq\lim_i\mu_i(T)=\mu(T)>r.
$$

So the condition (c) of {prf:ref}`thm-portmanteau` holds, and it implies that $\mu_i\to\mu$ in every topological space.
:::

(sec-wm-images)=
## Images and products

:::{prf:proposition} Images under continuous maps
:label: prop-images-weak-topology

Let $X$ and $Y$ be topological spaces, and let $h\colon X\to Y$ be a continuous map.

1. The map $\mathcal{M}(X)\to\mathcal{M}(Y)$, $\mu\mapsto h_{*}\mu$, is continuous, and so is its restriction
   $\mathcal{P}(X)\to\mathcal{P}(Y)$.
1. Let $h$ be a closed embedding, and let $Y$ be normal. Then the map $\mathcal{M}(X)\to\mathcal{M}(Y)$, $\mu\mapsto h_{*}\mu$, is an
   embedding.
:::

:::{prf:proof}
(1) For $g\in C_b(Y,\mathbb{R})$ we have $\int g\,d(h_{*}\mu)=\int g\circ h\,d\mu$ and $g\circ h\in C_b(X,\mathbb{R})$. So the claim
follows from {prf:ref}`prop-weak-topology-on-measures`(2).

(2) If $A\subseteq X$ is a Borel set, then $h(A)$ is a Borel set in $Y$, because $h$ is a homeomorphism onto a closed set, and
$h_{*}\mu(h(A))=\mu(A)$. So the map is injective. By Tietze's extension theorem every $f\in C_b(X,\mathbb{R})$ has the form $g\circ h$
with $g\in C_b(Y,\mathbb{R})$ ({prf:ref}`thm-tietze-extension`). So the functions $\mu\mapsto\int f\,d\mu$ with
$f\in C_b(X,\mathbb{R})$ are the functions $\mu\mapsto\int g\,d(h_{*}\mu)$ with $g\in C_b(Y,\mathbb{R})$, and the weak topology on
$\mathcal{M}(X)$ is induced by the map ({prf:ref}`prop-initial-topologies`(4)).
:::

A map may have points of discontinuity, as long as they form a null set for the limit.

:::{prf:theorem} Mapping theorem
:label: thm-mapping-weak-convergence

Let $X$ and $Y$ be metrizable spaces, let $h\colon X\to Y$ be a Borel measurable map, and let $D$ be the set of the points of $X$ at which
$h$ is not continuous. Let $\mu\in\mathcal{P}(X)$ with $\mu(D)=0$. If $(\mu_i)$ is a net in $\mathcal{P}(X)$ with $\mu_i\to\mu$, then
$h_{*}\mu_i\to h_{*}\mu$.
:::

:::{prf:proof}
Let $d$ be a metric that defines the topology of $Y$. The set $D$ is a Borel set: $X\setminus D$ is the intersection of the open sets
$U_n$, where $x\in U_n$ if $x$ has a neighbourhood $V$ with $d(h(y),h(z))<\frac1n$ for all $y,z\in V$.

Let $F\subseteq Y$ be closed. If $x$ belongs to the closure of $h^{-1}(F)$ and $h$ is continuous at $x$, then $h(x)$ belongs to the
closure of $F$, that is, $x\in h^{-1}(F)$. So $\overline{h^{-1}(F)}\subseteq h^{-1}(F)\cup D$, and {prf:ref}`thm-portmanteau` gives

$$
\begin{gathered}
\limsup_ih_{*}\mu_i(F)\leq\limsup_i\mu_i\big(\overline{h^{-1}(F)}\big)\leq\mu\big(\overline{h^{-1}(F)}\big)\\
\leq\mu(h^{-1}(F))+\mu(D)=h_{*}\mu(F).
\end{gathered}
$$

So $h_{*}\mu_i\to h_{*}\mu$, again by {prf:ref}`thm-portmanteau`.
:::

:::{prf:theorem} Products of weakly convergent measures
:label: thm-products-weak-convergence

Let $X_1,\dots,X_n$ be second countable metrizable spaces, and let $X=X_1\times\dots\times X_n$. The map

$$
\mathcal{P}(X_1)\times\dots\times\mathcal{P}(X_n)\to\mathcal{P}(X),\qquad(\mu_1,\dots,\mu_n)\mapsto\mu_1\otimes\dots\otimes\mu_n,
$$

is continuous. Moreover, a net $(\mu_{1,i}\otimes\dots\otimes\mu_{n,i})_i$ of such products converges weakly to
$\mu_1\otimes\dots\otimes\mu_n$ if and only if $\mu_{k,i}\to\mu_k$ for every $k$.
:::

:::{prf:proof}
The product $\sigma$-algebra is the $\sigma$-algebra of the Borel sets of $X$ ({prf:ref}`prop-borel-sets-of-products`), so the
products are Borel measures on $X$, and $X$ is second countable.

Let $\mu_{k,i}\to\mu_k$ for every $k$. Let $\mathcal{S}$ be the set of the products $A_1\times\dots\times A_n$ of Borel sets
$A_k\subseteq X_k$ with $\mu_k(\partial A_k)=0$. It is a $\pi$-system, because $\partial(A\cap B)\subseteq\partial A\cup\partial B$. Let
$d_k$ be a metric that defines the topology of $X_k$, let $U\subseteq X$ be open, and let $x=(x_1,\dots,x_n)\in U$. There is
$\varepsilon>0$ such that the product of the balls $B(x_k,\varepsilon)$ is contained in $U$. The frontier of $B(x_k,r)$ is contained in
the set $\{y:d_k(x_k,y)=r\}$. These sets are disjoint for different $r$, so there is $r_k\in(0,\varepsilon)$ with
$\mu_k(\partial B(x_k,r_k))=0$. The product of the balls $B(x_k,r_k)$ is open, and it is a member of $\mathcal{S}$ that contains $x$ and
is contained in $U$. For $A_1\times\dots\times A_n\in\mathcal{S}$ {prf:ref}`thm-portmanteau` gives

$$
\prod_{k=1}^n\mu_{k,i}(A_k)\to\prod_{k=1}^n\mu_k(A_k).
$$

So the products converge weakly by {prf:ref}`thm-pi-system-weak-convergence`. This also proves that the map is continuous.

Conversely, the image of $\mu_1\otimes\dots\otimes\mu_n$ under the projection to $X_k$ is $\mu_k$, because the other factors are
probability measures. So if the products converge, then $\mu_{k,i}\to\mu_k$ by {prf:ref}`prop-images-weak-topology`(1).
:::

(sec-wm-point-masses)=
## Point masses and separating algebras

:::{prf:theorem} Embedding by point masses
:label: thm-point-mass-embedding

Let $X$ be a topological space. The map $X\to\mathcal{P}(X)$, $x\mapsto\delta_x$, is continuous. If $X$ is a Tychonoff space, it is an
embedding, that is, a homeomorphism onto the subspace $\{\delta_x:x\in X\}$ of $\mathcal{P}(X)$.
:::

:::{prf:proof}
We have $\int f\,d\delta_x=f(x)$ for $f\in C_b(X,\mathbb{R})$. So the map is continuous by
{prf:ref}`prop-weak-topology-on-measures`(2). Let $X$ be a Tychonoff space. If $x\neq y$, there is a continuous function
$f\colon X\to[0,1]$ with $f(x)\neq f(y)$ ({prf:ref}`prop-completely-regular`(2)), and so $\delta_x\neq\delta_y$. Let $U\subseteq X$
be an open neighbourhood of $x$. There is a continuous function $f\colon X\to[0,1]$ with $f(x)=0$ and $f(y)=1$ for every
$y\in X\setminus U$. The set $W=\{\mu\in\mathcal{P}(X):\int f\,d\mu<1\}$ is an open neighbourhood of $\delta_x$, and $\delta_y\in W$
implies $y\in U$. So the inverse map $\delta_x\mapsto x$ is continuous.
:::

A finite measure on a separable complete metric space is determined by the integrals of far fewer functions than all bounded continuous
ones. The next theorem is used for the functions $x\mapsto e^{i\langle x,t\rangle}$.

:::{prf:theorem} Subalgebras that separate points separate measures
:label: thm-separating-subalgebras

Let $X$ be a Polish space, and let $\mathcal{A}\subseteq C_b(X,\mathbb{K})$ be a subalgebra that contains the constant functions and
separates the points of $X$. If $\mathbb{K}=\mathbb{C}$, suppose also that $\overline{g}\in\mathcal{A}$ for every $g\in\mathcal{A}$. Let
$\mu$ and $\nu$ be finite Borel measures on $X$ with

$$
\int g\,d\mu=\int g\,d\nu\qquad\text{for every }g\in\mathcal{A}.
$$

Then $\mu=\nu$.
:::

:::{prf:proof}
Let $\mathcal{A}_0$ be the set of the functions in $\mathcal{A}$ with real values. If $\mathbb{K}=\mathbb{C}$, the real part and the
imaginary part of a function in $\mathcal{A}$ belong to $\mathcal{A}_0$. So $\mathcal{A}_0$ is a real algebra that contains the constant
functions and separates the points of $X$. By {prf:ref}`thm-measures-determined-by-continuous-functions`(1) it is enough to show that
$\int f\,d\mu=\int f\,d\nu$ for every $f\in C_b(X,\mathbb{R})$.

For $\varepsilon>0$ let $\varphi_\varepsilon(t)=te^{-\varepsilon t^2}$ for $t\in\mathbb{R}$. We have
$|\varphi_\varepsilon(t)|\leq\varepsilon^{-1/2}$, because $se^{-s^2}\leq1$ for $s\geq0$, and $|\varphi_\varepsilon'(t)|\leq1$, because
$|1-2s|e^{-s}\leq1$ for $s\geq0$. So $\varphi_\varepsilon$ is Lipschitz with the constant $1$.

If $g\in\mathcal{A}_0$, then $\int\varphi_\varepsilon(g)\,d\mu=\int\varphi_\varepsilon(g)\,d\nu$. Indeed, the functions
$g\,(1-\frac{\varepsilon g^2}n)^n$ belong to $\mathcal{A}_0$, they converge to $\varphi_\varepsilon(g)$ pointwise, and they are bounded by
$\sup_X|g|$ if $n\geq\varepsilon\sup_X|g|^2$. The claim follows from the dominated convergence theorem.

Now let $f\in C_b(X,\mathbb{R})$ and $\varepsilon>0$. There is a compact set $K\subseteq X$ with $\mu(X\setminus K)\leq\varepsilon$ and
$\nu(X\setminus K)\leq\varepsilon$ ({prf:ref}`thm-tightness-polish`). By the Stone–Weierstrass theorem there is $g\in\mathcal{A}_0$
with $|f-g|\leq\varepsilon$ on $K$ ({prf:ref}`thm-stone-weierstrass`). For $\varrho=\mu$ and $\varrho=\nu$ we get

$$
\Big|\int\varphi_\varepsilon(f)\,d\varrho-\int\varphi_\varepsilon(g)\,d\varrho\Big|\leq\int_K|f-g|\,d\varrho
+2\varepsilon^{-1/2}\varrho(X\setminus K)\leq\varepsilon\varrho(X)+2\varepsilon^{1/2}.
$$

So $|\int\varphi_\varepsilon(f)\,d\mu-\int\varphi_\varepsilon(f)\,d\nu|\leq\varepsilon(\mu(X)+\nu(X))+4\varepsilon^{1/2}$. For
$\varepsilon\to0$ the functions $\varphi_\varepsilon(f)$ converge pointwise to $f$, and they are bounded by $\sup_X|f|$. Hence
$\int f\,d\mu=\int f\,d\nu$.
:::

% history

Alexandroff studied the weak convergence of set functions in the last part of a paper that appeared in 1943. He considers bounded,
regular, and finitely additive functions on the algebra generated by the closed sets of an abstract space, and he calls a sequence of them
weakly convergent if the integrals of every bounded continuous function converge (pp. 169–170 of {cite}`Alexandroff1943`). For functions
without negative values he characterises this convergence by the inequalities for open sets and for closed sets, together with the
convergence of the total masses, and by the convergence on the open sets whose frontier is a null set (Theorems 2 and 3,
pp. 180–182 of {cite}`Alexandroff1943`). Kallenberg credits the portmanteau theorem to him (Theorem 5.25, p. 116 of {cite}`Kallenberg2021`).

Prokhorov based the limit theorems for stochastic processes on the weak convergence of finite measures on separable complete metric
spaces. His paper of 1956 contains the criterion of {prf:ref}`thm-pi-system-weak-convergence` (Theorem 1.9,
p. 186 of {cite}`Prokhorov1956`), the theorem that weak convergence is preserved by real functions that are continuous almost everywhere for the
limit (Theorem 1.8, p. 185 of {cite}`Prokhorov1956`), and a theorem on a sequence of continuous maps that converges uniformly on every compact
set (Theorem 1.10, p. 186 of {cite}`Prokhorov1956`). According to Kallenberg, Mann and Wald had proved the mapping theorem for a single
function in 1943 (p. 857 of {cite}`Kallenberg2021`).

The text follows Billingsley (Section 2 of {cite}`Billingsley1999`), who treats sequences of probability measures on metric spaces, and
Mathlib, where the results are stated for limits along filters. The proof of the portmanteau theorem here works for nets, because it uses
finite sums in place of an integral over the values of the function. Cohn proves the portmanteau theorem for sequences of probability
measures on $\mathbb{R}^d$ (Proposition 10.3.2 of {cite}`Cohn2013`). Fremlin calls a topology that is defined by the measures of open sets the
narrow topology, and he compares it with the weak* topology (437J and 437K of {cite}`Fremlin2003Vol4`). The proof of
{prf:ref}`thm-separating-subalgebras` is the one in Mathlib.

% formalisation-note

The formalisation links on this page point to Mathlib, to the directory `Mathlib/MeasureTheory/Measure`: the files
`FiniteMeasure.lean`, `ProbabilityMeasure.lean`, `Portmanteau.lean`, `DiracProba.lean`, and
`FiniteMeasureProd.lean` (by Kalle Kytölä), `FiniteMeasurePi.lean` (by Sébastien Gouëzel), and
`FiniteMeasureExt.lean` (by Jakob Stiefel).
