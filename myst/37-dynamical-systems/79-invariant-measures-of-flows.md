(sec-invariant-measures-of-flows)=
# Invariant measures of flows

A probability measure is invariant under a flow if, for every set and every time, the points that the flow has carried into the set at that
time have the same measure as the set itself. For example, let a point move on a torus along a straight line with constant velocity. The
volume is invariant under this motion. If the components of the velocity are linearly independent over the rational numbers, then the volume
is the only invariant probability measure, every orbit is dense, and every orbit spends in a region with a boundary of volume zero a share
of its time that tends to the volume of the region. The flow is then ergodic for the volume, but it is not weakly mixing.

This page contains, as its main results, the theorem that commuting continuous maps of a nonempty compact Hausdorff space, for example the
time maps of a flow of $\mathbb{R}$, have a common invariant probability measure ({prf:ref}`thm-invariant-measures-of-commuting-maps`); the
theorem that averaging over the unit interval of time turns the probability measures that are invariant under the map of a measurable flow
at the time $1$ into those that are invariant under the flow ({prf:ref}`thm-unit-time-averages`); the characterisation of the ergodic
measures of a flow on a compact Hausdorff space as extreme points ({prf:ref}`thm-ergodic-measures-of-flows`); the characterisation of the
uniquely ergodic flows on compact metrizable spaces by uniform convergence of time averages ({prf:ref}`thm-unique-ergodicity-of-flows`),
with the share of the time that an orbit of such a flow spends in a set ({prf:ref}`cor-time-spent-in-a-set`); and the Kronecker–Weyl theorem
for the linear flows on a torus ({prf:ref}`thm-kronecker-weyl-theorem-for-linear-flows`), with Kronecker's theorem on dense orbits
({prf:ref}`cor-kronecker-theorem-for-linear-flows`).

It also contains the definitions of the invariant probability measures of a flow ({prf:ref}`def-invariant-measures-of-a-flow`) and of the
unit-time average of a measure ({prf:ref}`def-unit-time-average`); the closedness of the set of the invariant probability measures for flows
on perfectly normal spaces, and its compactness if the space is moreover compact and Hausdorff
({prf:ref}`thm-set-of-invariant-measures-of-a-flow`); the definition of the linear flows ({prf:ref}`def-linear-flow`) and their eigenvalues
({prf:ref}`prop-eigenvalues-of-linear-flows`); and examples ({prf:ref}`ex-invariant-measures-of-flows`).

**Conventions.** The conventions on invariant measures of maps are those of [](#sec-invariant-measures-of-continuous-maps): $\mathcal{P}(X)$
is the set of the probability measures on a measurable space $X$, $\mathcal{P}_T(X)$ is the subset of the measures that are invariant under
a map $T$, a topological space carries the $\sigma$-algebra of its Borel sets, and $\mathcal{P}(X)$ then carries the weak topology
({prf:ref}`def-weak-topology-on-measures`). The set of the regular Borel probability measures on a compact Hausdorff space $X$ is
$\mathcal{P}^{\mathrm{r}}(X)$. It is regarded as a subset of the dual of $C(X,\mathbb{R})$ with the weak* topology, where a measure $\mu$ is
identified with the functional $f\mapsto\int f\,d\mu$ ({prf:ref}`thm-set-of-regular-invariant-measures`). On a compact metrizable space all
Borel probability measures are regular. Flows of topological monoids are as on [](#sec-flows-and-semiflows), and measurable flows are as in
{prf:ref}`def-measurable-flow`. A flow of $\mathbb{R}$ on a topological space is a measurable flow
({prf:ref}`prop-continuous-flows-are-measurable`). The torus $\mathbb{T}^d$, the projection $\pi\colon\mathbb{R}^d\to\mathbb{T}^d$, the Haar
measure $\lambda$ on $\mathbb{T}^d$ of total mass $1$, and the characters $e_k$ with $k\in\mathbb{Z}^d$ are as on
[](#sec-toral-endomorphisms).

(sec-imf-set)=
## The set of invariant measures

A measure is invariant under a flow if it is invariant under each of its time maps. So the set of the invariant measures of a flow is an
intersection of the sets that [](#sec-invariant-measures-of-continuous-maps) and [](#sec-ergodic-measures-ergodic-decomposition) study for
single maps, and most of the following theorems rest on their counterparts there.

:::{prf:definition} Invariant measures of a flow
:label: def-invariant-measures-of-a-flow

Let a monoid $M$, written additively, act on a measurable space $X$ by measurable maps $\varphi_t$ with $t\in M$, for example by the time
maps of a measurable flow or of a flow of a topological monoid on a topological space. The set of the *invariant probability measures* of
$\varphi$ is

$$
\mathcal{P}_\varphi(X)=\bigcap_{t\in M}\mathcal{P}_{\varphi_t}(X)=\{\mu\in\mathcal{P}(X):(\varphi_t)_{*}\mu=\mu\text{ for every }t\in M\}.
$$

If $X$ is a compact Hausdorff space and the maps $\varphi_t$ are continuous, then
$\mathcal{P}^{\mathrm{r}}_\varphi(X)=\mathcal{P}_\varphi(X)\cap\mathcal{P}^{\mathrm{r}}(X)$ is the set of the regular invariant probability
measures. The action is *uniquely ergodic* if $\mathcal{P}_\varphi(X)$ has exactly one element.
:::

For a flow of $\mathbb{R}$ it is enough to check small positive times: if $t>0$, then $\varphi_t$ is the $n$th iterate of $\varphi_{t/n}$
for every $n\geq1$, and $\varphi_{-t}=\varphi_t^{-1}$.

:::{prf:theorem} The set of invariant measures of a flow
:label: thm-set-of-invariant-measures-of-a-flow

Let $\varphi$ be a flow of a topological monoid on a perfectly normal space $X$, for example on a metrizable space. The set
$\mathcal{P}_\varphi(X)$ is convex, and it is a closed subset of $\mathcal{P}(X)$ for the weak topology. If moreover $X$ is a compact
Hausdorff space, then $\mathcal{P}_\varphi(X)$ is compact.
:::

:::{prf:proof}
The time maps $\varphi_t$ are continuous ({prf:ref}`prop-time-maps`(1)). So the sets $\mathcal{P}_{\varphi_t}(X)$ are convex
({prf:ref}`prop-set-of-invariant-probability-measures`(1)) and closed, and they are compact if $X$ is compact and Hausdorff
({prf:ref}`thm-compactness-of-invariant-probability-measures`). Their intersection has the same properties.
:::

A measure that is invariant under the single map $\varphi_1$ can be made invariant under the whole flow by an average over one unit of time.

:::{prf:definition} Unit-time average
:label: def-unit-time-average

Let $\varphi$ be a measurable flow on a measurable space $X$, and let $\nu\in\mathcal{P}(X)$. The *unit-time average* of $\nu$ is the
probability measure $\overline\nu$ on $X$ with

$$
\overline\nu(A)=\int_0^1\nu(\varphi_s^{-1}(A))\,ds
$$

for every measurable set $A\subseteq X$.
:::

The integrand is a measurable function of $s$ by {prf:ref}`lem-measures-of-sections`, because the set of the pairs $(s,x)$ with
$\varphi_s(x)\in A$ is measurable. By monotone convergence $\overline\nu$ is a measure, and $\overline\nu(X)=1$.

:::{prf:theorem} Unit-time averages
:label: thm-unit-time-averages

Let $\varphi$ be a measurable flow on a measurable space $X$.

1. For $\nu\in\mathcal{P}(X)$ and every bounded measurable function $f\colon X\to\mathbb{R}$

   $$
   \int f\,d\overline\nu=\int_0^1\int f(\varphi_s(x))\,d\nu(x)\,ds=\int\int_0^1f(\varphi_s(x))\,ds\,d\nu(x).
   $$

1. If $\nu\in\mathcal{P}(X)$ is invariant under the time map $\varphi_1$, then $\overline\nu$ is invariant under the flow. If $\nu$ is
   invariant under the flow, then $\overline\nu=\nu$. So the map $\nu\mapsto\overline\nu$ sends $\mathcal{P}_{\varphi_1}(X)$ onto
   $\mathcal{P}_\varphi(X)$.
1. Let $X$ be a topological space, and let $\varphi$ be a flow of $\mathbb{R}$ in the sense of {prf:ref}`def-topological-flow`. If
   $f\colon X\to\mathbb{R}$ is bounded and continuous, then so is the function $x\mapsto\int_0^1f(\varphi_s(x))\,ds$. The map
   $\nu\mapsto\overline\nu$ of $\mathcal{P}(X)$ into itself is continuous for the weak topology.
:::

:::{prf:proof}
(1) For the indicator function $f=1_A$ the first equation is the definition of $\overline\nu$. So it holds for simple functions, and for a
bounded measurable function because this is a uniform limit of simple functions ({prf:ref}`thm-simple-approximation`). The second equation
is Fubini's theorem ({prf:ref}`thm-fubini`(3)).

(2) Let $\nu$ be invariant under $\varphi_1$, let $A\subseteq X$ be measurable, and let $h(s)=\nu(\varphi_s^{-1}(A))$ for $s\in\mathbb{R}$.
Since $\varphi_{s+1}^{-1}(A)=\varphi_1^{-1}(\varphi_s^{-1}(A))$, the function $h$ has the period $1$. For $t\in\mathbb{R}$ we have
$\varphi_s^{-1}(\varphi_t^{-1}(A))=\varphi_{s+t}^{-1}(A)$, and hence

$$
\overline\nu(\varphi_t^{-1}(A))=\int_0^1h(s+t)\,ds=\int_t^{t+1}h(s)\,ds=\int_0^1h(s)\,ds=\overline\nu(A).
$$

If $\nu$ is invariant under the flow, then $h$ is constant with the value $\nu(A)$, and $\overline\nu(A)=\nu(A)$. Such a measure is also
invariant under $\varphi_1$, and so it is in the image of $\mathcal{P}_{\varphi_1}(X)$.

(3) Let $f\colon X\to\mathbb{R}$ be bounded and continuous, and let $\overline f(x)=\int_0^1f(\varphi_s(x))\,ds$. This function is bounded.
To show that it is continuous, let $x\in X$ and $\varepsilon>0$. The function $(s,y)\mapsto f(\varphi_s(y))$ is continuous. So every
$s\in[0,1]$ has an open neighbourhood $I_s$, and $x$ has an open neighbourhood $V_s$, with $|f(\varphi_r(y))-f(\varphi_s(x))|<\varepsilon$
for all $r\in I_s$ and $y\in V_s$. Finitely many of the sets $I_s$ cover $[0,1]$. Let $V$ be the intersection of the corresponding sets
$V_s$. For $y\in V$ and $r\in[0,1]$ we have $|f(\varphi_r(y))-f(\varphi_r(x))|<2\varepsilon$, and so
$|\overline f(y)-\overline f(x)|\leq2\varepsilon$. By (1) and the continuity of $\overline f$ the function
$\nu\mapsto\int f\,d\overline\nu=\int\overline f\,d\nu$ on $\mathcal{P}(X)$ is continuous for every such $f$, and the claim follows from
{prf:ref}`prop-weak-topology-on-measures`(2).
:::

For a flow of $\mathbb{R}$ on a nonempty compact Hausdorff space the theorem reduces the existence of an invariant measure to the
Krylov–Bogolyubov theorem ({prf:ref}`thm-krylov-bogolyubov`) for the single map $\varphi_1$. The following theorem covers the flows of all
commutative monoids, for example the flows of $\mathbb{R}^k$ and the semiflows.

:::{prf:theorem} Invariant measures of commuting maps
:label: thm-invariant-measures-of-commuting-maps

Let $X$ be a nonempty compact Hausdorff space, and let $\mathcal{S}$ be a set of continuous maps $X\to X$ with $S\circ T=T\circ S$ for all
$S,T\in\mathcal{S}$. There is a regular Borel probability measure on $X$ that is invariant under every map in $\mathcal{S}$. In particular
$\mathcal{P}^{\mathrm{r}}_\varphi(X)\neq\varnothing$ for every flow $\varphi$ of a commutative topological monoid on $X$.
:::

:::{prf:proof}
By {prf:ref}`thm-set-of-regular-invariant-measures`, for the identity map and for $T\in\mathcal{S}$, the sets $\mathcal{P}^{\mathrm{r}}(X)$
and $\mathcal{P}^{\mathrm{r}}_T(X)$ are convex and compact for the weak* topology, which is a Hausdorff topology. We show by induction on
$n$ that

$$
K_n=\mathcal{P}^{\mathrm{r}}_{T_1}(X)\cap\dots\cap\mathcal{P}^{\mathrm{r}}_{T_n}(X)
$$

is not empty for all $T_1,\dots,T_n\in\mathcal{S}$, where $K_0=\mathcal{P}^{\mathrm{r}}(X)$. This set contains the point masses, and
$X\neq\varnothing$. Let $\mu\in K_n$, let $T=T_{n+1}\in\mathcal{S}$, and for $m\geq1$ let $\mu_m=\frac1m\sum_{k=0}^{m-1}T^k_{*}\mu$ be the
orbit averages of $\mu$ under $T$. The measures $T^k_{*}\mu$ are regular ({prf:ref}`prop-regular-measures-and-continuous-maps`), and for
$i\leq n$ we have $(T_i)_{*}T^k_{*}\mu=T^k_{*}(T_i)_{*}\mu=T^k_{*}\mu$, because $T_i$ and $T$ commute. So $\mu_m\in K_n$. Since $K_n$ is
compact, the sequence $(\mu_m)$ has a cluster point $\nu\in K_n$. For every continuous $f\colon X\to\mathbb{R}$
{prf:ref}`prop-orbit-averages-of-measures`(2) gives

$$
\Big|\int f\circ T\,d\mu_m-\int f\,d\mu_m\Big|\leq\frac2m\sup_{x\in X}|f(x)| ,
$$

and hence $\int f\circ T\,d\nu=\int f\,d\nu$. By {prf:ref}`prop-invariance-of-regular-measures` the measure $\nu$ is invariant under $T$,
and so $\nu\in K_{n+1}$.

Thus the closed subsets $\mathcal{P}^{\mathrm{r}}_T(X)$ with $T\in\mathcal{S}$ of the compact space $\mathcal{P}^{\mathrm{r}}(X)$ have the
finite intersection property, and their intersection is not empty. The time maps of a flow of a commutative monoid are continuous and
commute with each other ({prf:ref}`prop-time-maps`(1) and (2)).
:::

Commutativity is necessary: each of the two constant maps of a space with two points into itself preserves only the point mass at its value,
and so the two maps have no common invariant probability measure.

:::{prf:theorem} Ergodic measures of a flow
:label: thm-ergodic-measures-of-flows

Let $\varphi$ be a flow of a topological monoid on a compact Hausdorff space $X$.

1. The set $\mathcal{P}^{\mathrm{r}}_\varphi(X)$ is convex, and it is compact for the weak* topology of the dual of $C(X,\mathbb{R})$. A
   measure in $\mathcal{P}^{\mathrm{r}}_\varphi(X)$ is ergodic for the flow if and only if it is an extreme point of
   $\mathcal{P}^{\mathrm{r}}_\varphi(X)$.
1. The set $\mathcal{P}^{\mathrm{r}}_\varphi(X)$ is the closed convex hull of the set of its ergodic elements. In particular, if $X$ is not
   empty and the monoid is commutative, then there is a regular Borel probability measure on $X$ that is ergodic for the flow.
:::

:::{prf:proof}
(1) The set is the intersection of the sets $\mathcal{P}^{\mathrm{r}}_{\varphi_t}(X)$, which are convex and compact by
{prf:ref}`thm-set-of-regular-invariant-measures`. By {prf:ref}`thm-ergodic-measures-of-actions-are-extreme-points` a measure
$\mu\in\mathcal{P}_\varphi(X)$ is ergodic if and only if it is an extreme point of $\mathcal{P}_\varphi(X)$. So an ergodic measure in
$\mathcal{P}^{\mathrm{r}}_\varphi(X)$ is an extreme point of this smaller set. Let $\mu\in\mathcal{P}^{\mathrm{r}}_\varphi(X)$ not be
ergodic. By {prf:ref}`prop-criteria-for-ergodic-actions`(3) there is a Borel set $A$ with $0<\mu(A)<1$ and
$\mu(\varphi_t^{-1}(A)\mathbin{\triangle}A)=0$ for every $t$. The probability measures $\mu(A)^{-1}\mu|_A$ and
$\mu(X\setminus A)^{-1}\mu|_{X\setminus A}$ are invariant, because
$\mu(A\cap\varphi_t^{-1}(B))=\mu(\varphi_t^{-1}(A)\cap\varphi_t^{-1}(B))=\mu(\varphi_t^{-1}(A\cap B))=\mu(A\cap B)$ for every Borel set $B$,
and similarly for $X\setminus A$. They are regular by {prf:ref}`prop-regular-measures`(4), they are different, and $\mu$ is a proper convex
combination of them. So $\mu$ is not an extreme point of $\mathcal{P}^{\mathrm{r}}_\varphi(X)$.

(2) The first claim is the Krein–Milman theorem ({prf:ref}`thm-krein-milman`) with (1). If $X\neq\varnothing$ and the monoid is commutative,
then the set is not empty by {prf:ref}`thm-invariant-measures-of-commuting-maps`, and so it has an extreme point.
:::

(sec-imf-unique)=
## Uniquely ergodic flows

The following theorem is the counterpart of {prf:ref}`thm-unique-ergodicity-and-uniform-convergence` on single maps.

:::{prf:theorem} Unique ergodicity of flows and uniform convergence
:label: thm-unique-ergodicity-of-flows

Let $\varphi$ be a flow of $\mathbb{R}$ on a nonempty compact metrizable space $X$. The flow is uniquely ergodic if and only if for every
continuous function $f\colon X\to\mathbb{R}$ the averages $\frac1T\int_0^Tf(\varphi_t(x))\,dt$ converge, uniformly for $x\in X$, to a
constant as $T\to\infty$. If the flow is uniquely ergodic and $\mu$ is its invariant probability measure, then this constant is
$\int f\,d\mu$, and $\mu$ is ergodic for the flow.
:::

:::{prf:proof}
All Borel probability measures on $X$ are regular ({prf:ref}`thm-set-of-regular-invariant-measures`, for the identity map), and so
$\mathcal{P}_\varphi(X)=\mathcal{P}^{\mathrm{r}}_\varphi(X)$ is not empty ({prf:ref}`thm-invariant-measures-of-commuting-maps`).

Let the flow be uniquely ergodic with the invariant probability measure $\mu$, let $f\colon X\to\mathbb{R}$ be continuous, and let
$\overline f(x)=\int_0^1f(\varphi_s(x))\,ds$, which is a continuous function ({prf:ref}`thm-unit-time-averages`(3)). If a probability
measure $\nu$ is invariant under $\varphi_1$, then its unit-time average is invariant under the flow ({prf:ref}`thm-unit-time-averages`(2)),
and so it is $\mu$. By {prf:ref}`thm-unit-time-averages`(1) this means that $\int\overline f\,d\nu=\int f\,d\mu$. So
{prf:ref}`thm-averages-with-a-constant-limit` for the map $\varphi_1$ and the function $\overline f$ says that, as the integer $N$ tends to
infinity,

$$
\frac1N\sum_{k=0}^{N-1}\overline f(\varphi_k(x))=\frac1N\int_0^Nf(\varphi_t(x))\,dt\to\int f\,d\mu
$$

uniformly for $x\in X$. For real $T\geq1$ let $N$ be the integer with $N\leq T<N+1$. Then

$$
\begin{aligned}
\Big|\frac1T\int_0^Tf(\varphi_t(x))\,dt-\frac1N\int_0^Nf(\varphi_t(x))\,dt\Big|
&\leq\Big(\frac{T-N}T+\Big(\frac1N-\frac1T\Big)N\Big)\sup|f|\\
&=\frac{2(T-N)}T\,\sup|f|\leq\frac2T\,\sup|f| .
\end{aligned}
$$

So the averages over $[0,T]$ converge uniformly to $\int f\,d\mu$ as $T\to\infty$.

Conversely let the averages of every continuous function $f$ converge uniformly to a constant $c(f)$, and let
$\mu\in\mathcal{P}_\varphi(X)$. By Fubini's theorem

$$
\int f\,d\mu=\frac1T\int_0^T\int f(\varphi_t(x))\,d\mu(x)\,dt=\int\frac1T\int_0^Tf(\varphi_t(x))\,dt\,d\mu(x)
$$

for every $T>0$, and so $\int f\,d\mu=c(f)$. By {prf:ref}`thm-measures-determined-by-continuous-functions`(1) there is only one such measure
$\mu$.

If $\mathcal{P}_\varphi(X)$ has only one element, then this is an extreme point, and it is ergodic by
{prf:ref}`thm-ergodic-measures-of-actions-are-extreme-points`.
:::

:::{prf:corollary} Time spent in a set
:label: cor-time-spent-in-a-set

Let $\varphi$ be a uniquely ergodic flow of $\mathbb{R}$ on a compact metrizable space $X$, let $\mu$ be its invariant probability measure,
and let $A\subseteq X$ be a Borel set with $\mu(\partial A)=0$. For $x\in X$ and $T>0$ let $\ell_T(x)$ be the length of the set
$\{t\in[0,T]:\varphi_t(x)\in A\}$. Then

$$
\frac{\ell_T(x)}T\to\mu(A)\qquad\text{as }T\to\infty,
$$

uniformly for $x\in X$.
:::

:::{prf:proof}
Let $U$ be the interior and $F$ the closure of $A$, so that $\mu(U)=\mu(A)=\mu(F)$, and let $\varepsilon>0$. There is a sequence of
continuous functions $0\leq g_1\leq g_2\leq\cdots$ that converges to $1_U$ at every point, namely $g_m(x)=\min(1,m\varrho(x,X\setminus U))$
for a metric $\varrho$ that defines the topology of $X$ if $U\neq X$, and $g_m=1$ if $U=X$. By monotone convergence
({prf:ref}`thm-integral-monotone-convergence`) there is $m$ with $\int g_m\,d\mu>\mu(U)-\varepsilon$. The same construction for the open set
$X\setminus F$ gives a continuous function $h\geq1_F$ with $\int h\,d\mu<\mu(F)+\varepsilon$. Since $g_m\leq1_A\leq h$, the number
$\ell_T(x)/T$ lies between the averages of $g_m$ and of $h$ over $[0,T]$ along the orbit of $x$. By
{prf:ref}`thm-unique-ergodicity-of-flows` these converge uniformly in $x$ to numbers in the interval between $\mu(A)-\varepsilon$ and
$\mu(A)+\varepsilon$.
:::

For single maps see {prf:ref}`prop-visits-of-uniquely-ergodic-maps`. The condition on the boundary is necessary; for an example see the text
after {prf:ref}`thm-kronecker-weyl-theorem-for-linear-flows`.

If one time map $\varphi_t$ of a flow of $\mathbb{R}$ on a nonempty compact Hausdorff space is uniquely ergodic, then so is the flow,
because $\varnothing\neq\mathcal{P}_\varphi(X)\subseteq\mathcal{P}_{\varphi_t}(X)$. The converse is false, as the first part of
{prf:ref}`ex-invariant-measures-of-flows` shows.

(sec-imf-linear)=
## Linear flows on the torus

On the torus the flows whose orbits are the images of parallel straight lines can be treated completely with Fourier series.

:::{prf:definition} Linear flow
:label: def-linear-flow

Let $d\geq1$ and $v\in\mathbb{R}^d$. The *linear flow* on $\mathbb{T}^d$ with the *velocity* $v$ is the flow of $\mathbb{R}$ with the time
maps

$$
\varphi_t(u)=u+\pi(tv)\qquad(t\in\mathbb{R},\ u\in\mathbb{T}^d).
$$
:::

This is a flow in the sense of {prf:ref}`def-topological-flow`, since $\pi$ is a continuous homomorphism. Its time maps are translations,
and so they preserve the Haar measure $\lambda$.

:::{prf:proposition} Eigenvalues of a linear flow
:label: prop-eigenvalues-of-linear-flows

Let $\varphi$ be the linear flow on $\mathbb{T}^d$ with the velocity $v\in\mathbb{R}^d$, where $d\geq1$.

1. For $k\in\mathbb{Z}^d$ the character $e_k$ is an eigenfunction for the eigenvalue $2\pi\langle k,v\rangle$. A real number is an
   eigenvalue of $\varphi$ if and only if it is of this form.
1. The flow $\varphi$ is not weakly mixing for $\lambda$.
1. For $t\in\mathbb{R}$ the time map $\varphi_t$ is ergodic for $\lambda$ if and only if $t\langle k,v\rangle\notin\mathbb{Z}$ for every
   $k\in\mathbb{Z}^d$ with $k\neq0$.
:::

:::{prf:proof}
(1) We have $e_k(u+\pi(tv))=e^{2\pi i\langle k,v\rangle t}e_k(u)$ by {prf:ref}`prop-rules-for-the-characters-of-the-torus`(1). Let $\kappa$
be an eigenvalue. It has an eigenfunction $f\in L^2(\lambda)$ ({prf:ref}`prop-bounded-eigenfunctions`). If
$\kappa\neq2\pi\langle k,v\rangle$ for every $k$, then $f$ is orthogonal to all characters by
{prf:ref}`prop-eigenvalues-of-a-measurable-flow`(2), and so $f=0$ by {prf:ref}`thm-fourier-series-on-the-torus`. This is a contradiction.

(2) For $k\neq0$ the eigenfunction $e_k$ has the integral $0$ and the modulus $1$ ({prf:ref}`prop-rules-for-the-characters-of-the-torus`),
and so it is not constant almost everywhere. By {prf:ref}`cor-eigenfunctions-of-weakly-mixing-flows` the flow is not weakly mixing.

(3) The map $\varphi_t$ is the affine map $u\mapsto T_I(u)+\pi(tv)$ with the identity matrix $I$. Its determinant is $1$, its only
eigenvalue is $1$, and $e_k(\pi(tv))=e^{2\pi it\langle k,v\rangle}$. So the claim is the case $A=I$ and $b=\pi(tv)$ of
{prf:ref}`thm-ergodic-affine-maps-of-tori`.
:::

:::{prf:theorem} Kronecker–Weyl theorem for linear flows
:label: thm-kronecker-weyl-theorem-for-linear-flows

Let $\varphi$ be the linear flow on $\mathbb{T}^d$ with the velocity $v=(v_1,\dots,v_d)$, where $d\geq1$. The following are equivalent:

- (a) the numbers $v_1,\dots,v_d$ are linearly independent over $\mathbb{Q}$;
- (b) the flow is ergodic for the Haar measure $\lambda$;
- (c) the flow is uniquely ergodic.

If these conditions hold, then $\lambda$ is the only invariant probability measure of $\varphi$, and for every continuous function
$f\colon\mathbb{T}^d\to\mathbb{C}$

$$
\frac1T\int_0^Tf(\varphi_t(u))\,dt\to\int f\,d\lambda\qquad\text{as }T\to\infty,
$$

uniformly for $u\in\mathbb{T}^d$.
:::

:::{prf:proof}
The condition (a) says that $\langle k,v\rangle\neq0$ for every $k\in\mathbb{Z}^d$ with $k\neq0$, since a linear relation over $\mathbb{Q}$
can be multiplied by a common denominator. The measure $\lambda$ is invariant under the flow. So if (c) holds, it is the only invariant
probability measure, and the last claim is {prf:ref}`thm-unique-ergodicity-of-flows` for the real part and the imaginary part of $f$.

(a)$\Rightarrow$(c): For $k\in\mathbb{Z}^d$ with $k\neq0$, $T>0$, and $u\in\mathbb{T}^d$ we have

$$
\Big|\frac1T\int_0^Te_k(u+\pi(tv))\,dt\Big|=\Big|\frac{e_k(u)}T\int_0^Te^{2\pi i\langle k,v\rangle t}\,dt\Big|
=\Big|\frac{e^{2\pi i\langle k,v\rangle T}-1}{2\pi\langle k,v\rangle T}\Big|\leq\frac1{\pi|\langle k,v\rangle|\,T} .
$$

So the averages of $e_k$ converge uniformly to $0$, and those of $e_0=1$ to $1$. The averages of every linear combination of characters
therefore converge uniformly to a constant. The linear combinations form a self-adjoint algebra that separates the points of $\mathbb{T}^d$
and contains the constants, and they are dense in $C(\mathbb{T}^d,\mathbb{C})$ by the Stone–Weierstrass theorem
({prf:ref}`thm-stone-weierstrass-complex`). If $f$ is continuous and $|f-g|\leq\varepsilon$ for such a combination $g$, then the averages of
$f$ and $g$ differ by at most $\varepsilon$. So for large $T$ all averages of $f$ lie in a disc of radius $2\varepsilon$, and hence they
converge uniformly to a constant as well. By {prf:ref}`thm-unique-ergodicity-of-flows` the flow is uniquely ergodic.

(c)$\Rightarrow$(b): By {prf:ref}`thm-unique-ergodicity-of-flows` the only invariant probability measure, which is $\lambda$, is ergodic.

(b)$\Rightarrow$(a): If $\langle k,v\rangle=0$ for some $k\neq0$, then $e_k$ is invariant under the flow and not constant almost everywhere.
By {prf:ref}`thm-invariant-functions-of-ergodic-actions` the flow is not ergodic.
:::

If the conditions of the theorem hold and $A\subseteq\mathbb{T}^d$ is a Borel set whose boundary has the Haar measure $0$, then every orbit
spends in $A$ a share of its time that tends to $\lambda(A)$, uniformly for all starting points, by {prf:ref}`cor-time-spent-in-a-set`. The
condition on the boundary is necessary. If $d\geq2$, then an orbit $A=\{\varphi_t(u):t\in\mathbb{R}\}$ is a union of countably many
segments, so that $\lambda(A)=0$, but the point $u$ spends all the time in $A$.

:::{prf:corollary} Kronecker's theorem for linear flows
:label: cor-kronecker-theorem-for-linear-flows

Let $\varphi$ be the linear flow on $\mathbb{T}^d$ with the velocity $v=(v_1,\dots,v_d)$, where $d\geq1$, and let $u\in\mathbb{T}^d$. The
orbit $\{\varphi_t(u):t\in\mathbb{R}\}$ is dense in $\mathbb{T}^d$ if and only if the numbers $v_1,\dots,v_d$ are linearly independent over
$\mathbb{Q}$.
:::

:::{prf:proof}
Let the numbers be linearly independent over $\mathbb{Q}$, and let $U\subseteq\mathbb{T}^d$ be open and not empty. There is a continuous
function $f\colon\mathbb{T}^d\to[0,1]$ that is not $0$ and vanishes outside $U$ ({prf:ref}`thm-urysohn-lemma`), and $\int f\,d\lambda>0$ by
{prf:ref}`prop-haar-measure-properties`(1). By {prf:ref}`thm-kronecker-weyl-theorem-for-linear-flows` the averages
$\frac1T\int_0^Tf(\varphi_t(u))\,dt$ are positive for large $T$, and so $\varphi_t(u)\in U$ for some $t\geq0$.

Conversely let the numbers be linearly dependent over $\mathbb{Q}$. A linear relation can be multiplied by a common denominator, and so
$\langle k,v\rangle=0$ for some $k\in\mathbb{Z}^d$ with $k\neq0$. The continuous function $e_k$ is constant on the orbit, because
$e_k(\varphi_t(u))=e^{2\pi i\langle k,v\rangle t}e_k(u)$, and it is not constant on $\mathbb{T}^d$
({prf:ref}`prop-rules-for-the-characters-of-the-torus`). So the orbit is not dense.
:::

The condition does not depend on the point $u$. So the orbits of a linear flow are all dense, or none of them is. In the first case the half
orbits $\{\varphi_t(u):t\geq0\}$ are dense as well, as the proof shows.

:::{prf:example} Flows and their invariant measures
:label: ex-invariant-measures-of-flows

1. The flow $\varphi_t(u)=u+\pi(t)$ on $\mathbb{T}$ is uniquely ergodic, with the invariant probability measure $\lambda$. Its time map
   $\varphi_1$ is the identity, so that every probability measure is invariant under $\varphi_1$. The unit-time average of every
   $\nu\in\mathcal{P}(\mathbb{T})$ is $\lambda$.
1. The linear flow on $\mathbb{T}^2$ with the velocity $(1,\sqrt2)$ is uniquely ergodic. Its time map $\varphi_t$ is ergodic for $\lambda$
   if and only if $t$ is not of the form $a+b\sqrt2$ with $a,b\in\mathbb{Q}$.
1. The equation $\varphi_t(x)=\dfrac{x}{x+(1-x)e^t}$ defines a flow of $\mathbb{R}$ on $[0,1]$. Its invariant probability measures are the
   measures $a\delta_0+(1-a)\delta_1$ with $0\leq a\leq1$, and only $\delta_0$ and $\delta_1$ are ergodic for the flow.
:::

:::{prf:proof}
(1) This is the linear flow on $\mathbb{T}^1$ with the velocity $1$, and it is uniquely ergodic by
{prf:ref}`thm-kronecker-weyl-theorem-for-linear-flows`. The unit-time average of $\nu$ is invariant under the flow by
{prf:ref}`thm-unit-time-averages`(2), and so it is $\lambda$.

(2) The numbers $1$ and $\sqrt2$ are linearly independent over $\mathbb{Q}$, and so the flow is uniquely ergodic by
{prf:ref}`thm-kronecker-weyl-theorem-for-linear-flows`. The numbers $a+b\sqrt2$ with $a,b\in\mathbb{Q}$ form a field $K$. By
{prf:ref}`prop-eigenvalues-of-linear-flows`(3) the map $\varphi_t$ is not ergodic if and only if $t(m+n\sqrt2)=j$ for some integers $m$,
$n$, and $j$ with $(m,n)\neq(0,0)$. Then $t=j/(m+n\sqrt2)$ is in $K$. Conversely let $t\in K$. If $t=0$, take $m=1$ and $n=j=0$. If
$t\neq0$, then $\frac1t=c+d\sqrt2$ with $c,d\in\mathbb{Q}$, and for a common denominator $j\geq1$ of $c$ and $d$ the integers $m=jc$ and
$n=jd$ satisfy $t(m+n\sqrt2)=j$.

(3) The denominator is positive, and the map is continuous on $\mathbb{R}\times[0,1]$. For $0<x<1$ the quotient $y(x)=\frac{x}{1-x}$
satisfies $y(\varphi_t(x))=e^{-t}y(x)$. So $\varphi$ is a flow; the maps $\varphi_t$ are strictly increasing, and they fix $0$ and $1$. For
$n\in\mathbb{Z}$ let $x_n=\varphi_n(\frac12)=\frac1{1+e^n}$. The intervals $(x_{n+1},x_n]$ with $n\in\mathbb{Z}$ are pairwise disjoint,
their union is $(0,1)$, and $\varphi_1$ maps $(x_{n+1},x_n]$ onto $(x_{n+2},x_{n+1}]$. If $\mu$ is an invariant probability measure, then
all these intervals have the same measure, which must be $0$. So $\mu(\{0,1\})=1$, and $\mu=a\delta_0+(1-a)\delta_1$ with $a=\mu(\{0\})$.
All these measures are invariant, and the extreme points of their set are $\delta_0$ and $\delta_1$. By
{prf:ref}`thm-ergodic-measures-of-actions-are-extreme-points` these are the ergodic ones.
:::

% history

The linear flows on the torus were studied before there was a theory of invariant measures. Weyl's paper of 1916 on uniform distribution
considers a point that moves uniformly along a straight line in a space whose coordinates are taken modulo one. If there is no homogeneous
linear relation with integral coefficients between the components of the velocity, then the share of the time which the point spends in a
region is, in the limit, the volume of the region (Satz 5, pp. 319–320 of {cite}`Weyl1916`). For the discrete analogue, the multiples of a
vector, Weyl refers to Kronecker's paper of 1884 {cite:p}`Kronecker1884` for the weaker statement that the points are dense (p. 319 of
{cite}`Weyl1916`). Kronecker determines there when the linear equations $\sum_ka_{ik}w_k=\xi_i$ can be solved with integers $w_k$ to any
given accuracy (§§9–12, pp. 78–102 of the reprint of {cite}`Kronecker1884`); the multiples of a vector $u$ belong to the equations
$u_iw+w_i=\xi_i$. In 1932 Hopf showed with Fourier series that the linear flow on the torus of dimension $n$ is ergodic if the components
of the velocity are linearly independent (p. 98 of {cite}`Hopf1932TimeAverage`), and in another note of the same year he gave the linear
flows on the torus of dimension two with an irrational quotient of the velocities as examples of ergodic flows that are not mixing, a remark
that he credits to Poincaré (p. 206 of {cite}`Hopf1932Transitivity`). Von Neumann treated the linear flows on the torus of dimension $n$ in
his paper of the same year. If the components of the velocity are independent, then the numbers $\langle k,v\rangle$ with $k\in\mathbb{Z}^n$
are, up to a normalisation, the eigenvalues, the eigenvalue $0$ is simple, and the flow is ergodic; von Neumann calls the flow well known
and ascribes its discovery to Weyl (pp. 629–630 of {cite}`vonNeumann1932Operatorenmethode`).

The general theory of invariant measures began with flows and not with single maps. Kryloff and Bogoliouboff proved that every limit of the
time averages of a normalised measure under a flow on a compact metric space is invariant (§ 2, Theorem I, p. 92 of
{cite}`KryloffBogoliouboff1937`), and their note of 1936 observes that the invariant measures form a compact convex set (pp. 708–709 of
{cite}`KryloffBogoliouboff1936`) and calls its extreme points transitive (pp. 709–710 of {cite}`KryloffBogoliouboff1936`). The memoir of
1937 also introduces the flows with only one normalised invariant measure, and shows that the time averages of every continuous function
then converge at every point to its integral (§ 2, Theorem XV, p. 107 of {cite}`KryloffBogoliouboff1937`). As an example it gives the flows
on the torus of dimension two with the equations $d\varphi/dt=f_1(\varphi,\theta)$ and $d\theta/dt=f_2(\varphi,\theta)$, if the functions
$f_1$ and $f_2$ are positive and periodic and satisfy a Lipschitz condition, and if the rotation number is irrational (p. 109 of
{cite}`KryloffBogoliouboff1937`). For constant functions these are the linear flows with two positive velocities and an irrational quotient.
The uniform convergence, and the fact that it characterises these systems, are in Oxtoby's survey of 1952, for homeomorphisms ((5.1) to
(5.3), pp. 123–124 of {cite}`Oxtoby1952`). The history for single maps is told on [](#sec-invariant-measures-of-continuous-maps) and
[](#sec-unique-ergodicity).

For a single map the book of Eisner, Farkas, Haase, and Nagel deduces the existence of an invariant measure from the Markov–Kakutani fixed
point theorem on commuting affine maps (Theorems 10.1 and 10.2, pp. 192–193 of {cite}`EisnerFarkasHaaseNagel2015`). The proof of
{prf:ref}`thm-invariant-measures-of-commuting-maps` is the argument of that theorem, written out for the maps $\mu\mapsto T_{*}\mu$.

% formalisation-note

The formalisation links on this page point to Tau Ceti. The set of the invariant probability measures of a flow, its closedness,
compactness, and convexity, and the unit-time averages, with a proof of the existence of an invariant measure for flows of $\mathbb{R}$, are
in `Basic.lean` of the directory `TauCeti/Dynamics/Flow/InvariantProbabilities`, and the ergodic measures as extreme points are in
`Extreme.lean` of the same directory. The linear flows are in `TauCeti/Dynamics/Ergodic/LinearTorusFlow.lean`, with the invariance of the
Haar measure. There the torus may have an infinite set of coordinates in the definition. Kronecker's theorem, by which the orbits of a
linear flow are dense if and only if the components of the velocity are linearly independent over $\mathbb{Q}$, is in
`TauCeti/Analysis/Fourier/Kronecker.lean`, with the convergence of the time averages of a continuous function along every orbit in this
case, and with the values of the characters along an orbit (all by the Tau Ceti contributors). The theorem on commuting maps, the uniform
convergence of the averages, and the ergodicity, the unique ergodicity, and the list of all eigenvalues of the linear flows are not in these
files. An example file, `TauCeti/Examples/Dynamics/Ergodic/TorusFlow.lean`, is on the linear flows on a quotient of $\mathbb{C}$ by a
subgroup. It proves that a character that belongs to an eigenvalue different from $0$ is not constant almost everywhere for any invariant
measure other than $0$. For a closed subgroup and an invariant probability measure it follows that the flow is not weakly mixing
({prf:ref}`cor-eigenfunctions-of-weakly-mixing-flows`).
