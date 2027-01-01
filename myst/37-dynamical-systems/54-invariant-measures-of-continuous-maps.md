(sec-invariant-measures-of-continuous-maps)=
# Invariant measures of continuous maps

A probability measure is invariant under a map if every measurable set has the same measure as its preimage, and every continuous map of a
nonempty compact Hausdorff space into itself has such a measure. The existence statement is the Krylov–Bogolyubov theorem. For example, the
rotations of the circle preserve the normalised arc length, and the map $x\mapsto x^2$ of the interval $[0,1]$ preserves the point masses at
$0$ and at $1$ and their mixtures, but no other probability measure. The translation $x\mapsto x+1$ of the real line has no invariant
probability measure at all. On a compact metrizable space an invariant measure is found as a limit: one distributes the mass one evenly over
the first $n$ points of an orbit, and every cluster point of these measures as $n$ tends to infinity is invariant.

This page contains, as its main results, the theorem that for a continuous map of a metrizable space the averages of probability measures
along the orbits have only invariant cluster points ({prf:ref}`thm-limits-of-orbit-averages`); the Krylov–Bogolyubov theorem, by which a
continuous map of a nonempty compact Hausdorff space into itself has an invariant regular probability measure
({prf:ref}`thm-krylov-bogolyubov`); the theorem that these measures form a compact convex set
({prf:ref}`thm-set-of-regular-invariant-measures`); the formula by which the largest integral of a continuous function for these measures is
the limit of the maxima of its Birkhoff averages ({prf:ref}`thm-maximal-orbit-averages`); and the theorem that a continuous map of a Polish
space into itself has an invariant probability measure if and only if some orbit spends a positive share of the time, in the sense of an
upper limit, in a compact set ({prf:ref}`thm-invariant-measures-on-polish-spaces`).

It also contains the definition of invariant probability measures, orbit averages, and empirical measures
({prf:ref}`def-invariant-probability-measures`); the convexity of the set of the invariant probability measures of a measurable map, and its
measurability if the $\sigma$-algebra is countably generated ({prf:ref}`prop-set-of-invariant-probability-measures`); the closedness of this
set for a continuous map of a metrizable space, and its compactness if the space is compact
({prf:ref}`thm-compactness-of-invariant-probability-measures`); the rules for orbit averages ({prf:ref}`prop-orbit-averages-of-measures`)
and the integrals for their limits ({prf:ref}`lem-integrals-for-limits-of-orbit-averages`); the images of regular measures under continuous
maps ({prf:ref}`prop-regular-measures-and-continuous-maps`) and the invariance of a regular measure in terms of the integrals of the
continuous functions ({prf:ref}`prop-invariance-of-regular-measures`); invariant measures on a compact set that a map sends into itself
({prf:ref}`cor-invariant-measures-on-compact-invariant-sets`); the support of an invariant regular measure
({prf:ref}`prop-support-of-invariant-measures`); the theorem that, for compact Hausdorff spaces, every invariant regular measure of a factor
is the image of an invariant regular measure of the original map ({prf:ref}`thm-invariant-measures-of-factors`); and maps with many, with
few, and with no invariant measures ({prf:ref}`ex-invariant-probability-measures`).

**Conventions.** We have $\mathbb{N}=\{0,1,2,\dots\}$, and $T^n$ is the $n$th iterate of a map $T\colon X\to X$. The set of the probability
measures on a measurable space $X$ is $\mathcal{P}(X)$, with the $\sigma$-algebra of {prf:ref}`def-measurable-space-of-measures`, and
$\delta_x$ is the point mass at $x$. A topological space carries the $\sigma$-algebra of its Borel sets, and then $\mathcal{P}(X)$ consists
of the Borel probability measures on $X$ and carries the weak topology ({prf:ref}`def-weak-topology-on-measures`). Continuous maps are
measurable for the Borel sets. For a compact Hausdorff space $X$ the set of the regular measures in $\mathcal{P}(X)$
({prf:ref}`def-regular-measure`) is $\mathcal{P}^{\mathrm{r}}(X)$. It is the set that is written $P(X)$ in {prf:ref}`def-affine-functions`,
and by {prf:ref}`prop-weak-topology-on-measures`(5) its topology as a subspace of $\mathcal{P}(X)$ is the weak* topology of the dual of
$C(X,\mathbb{R})$, the Banach space of the continuous functions $X\to\mathbb{R}$. If $X$ is a compact metrizable space, then
$\mathcal{P}^{\mathrm{r}}(X)=\mathcal{P}(X)$ by {prf:ref}`thm-regularity-metrizable`(2). Birkhoff averages are written $A_nf$
({prf:ref}`def-birkhoff-sum`). A sequence is a net, and a point is a cluster point of a sequence if each of its neighbourhoods contains the
$n$th term for infinitely many $n$ ({prf:ref}`def-cluster-point`).

(sec-im-set)=
## The set of invariant probability measures

A measure-preserving map is given together with its measure. Here only the map is given, and all probability measures that it preserves are
considered together, as points of the space of the probability measures.

:::{prf:definition} Invariant probability measures and orbit averages
:label: def-invariant-probability-measures

Let $X$ be a measurable space, and let $T\colon X\to X$ be a measurable map.

1. The set of the *invariant probability measures* of $T$ is

   $$
   \mathcal{P}_T(X)=\{\mu\in\mathcal{P}(X):T_{*}\mu=\mu\} .
   $$

1. Let $\mu\in\mathcal{P}(X)$, and let $n\geq1$ be an integer. The $n$th *orbit average* of $\mu$ is the measure

   $$
   A_n^{*}\mu=\frac1n\sum_{k=0}^{n-1}T^k_{*}\mu .
   $$

   For $x\in X$ the measure $A_n^{*}\delta_x=\frac1n\sum_{k=0}^{n-1}\delta_{T^k(x)}$ is the *empirical measure* of the first $n$ points of
   the orbit of $x$.

If $X$ is a compact Hausdorff space and $T$ is continuous, we write
$\mathcal{P}^{\mathrm{r}}_T(X)=\mathcal{P}_T(X)\cap\mathcal{P}^{\mathrm{r}}(X)$ for the set of the regular invariant probability measures.
:::

So $\mathcal{P}_T(X)$ consists of the probability measures that are preserved by $T$. By {prf:ref}`prop-images-of-invariant-measures` a
measurable map $\varphi\colon X\to Y$ with $\varphi\circ T=S\circ\varphi$ for a measurable map $S\colon Y\to Y$ takes the measures in
$\mathcal{P}_T(X)$ to measures in $\mathcal{P}_S(Y)$.

:::{prf:proposition} Convexity and measurability of the set of invariant measures
:label: prop-set-of-invariant-probability-measures

Let $X$ be a measurable space, and let $T\colon X\to X$ be a measurable map.

1. If $\mu,\nu\in\mathcal{P}_T(X)$ and $a,b\geq0$ are real numbers with $a+b=1$, then $a\mu+b\nu\in\mathcal{P}_T(X)$. So $\mathcal{P}_T(X)$
   is a convex subset of the real vector space of the signed measures on $X$.
1. If the $\sigma$-algebra of $X$ is generated by countably many sets, then $\mathcal{P}_T(X)$ is a measurable subset of $\mathcal{P}(X)$.
:::

:::{prf:proof}
(1) This is {prf:ref}`prop-rules-for-measure-preserving-maps`(6).

(2) The finite intersections of the sets in a countable generating family form a countable $\pi$-system $\mathcal{C}$ that generates the
$\sigma$-algebra. By {prf:ref}`thm-uniqueness-of-measures` a measure $\mu\in\mathcal{P}(X)$ is invariant if and only if
$\mu(T^{-1}(C))=\mu(C)$ for every $C\in\mathcal{C}$. For each $C$ the functions $\mu\mapsto\mu(T^{-1}(C))$ and $\mu\mapsto\mu(C)$ on
$\mathcal{P}(X)$ are measurable, and so the set on which they are equal is measurable
({prf:ref}`prop-operations-on-measurable-functions`(2)). The set $\mathcal{P}_T(X)$ is the intersection of these countably many sets.
:::

For a standard Borel space $X$ the hypothesis of (2) holds ({prf:ref}`prop-countably-generated`(3)).

:::{prf:theorem} Closedness and compactness of the set of invariant measures
:label: thm-compactness-of-invariant-probability-measures

Let $X$ be a perfectly normal space, for example a metrizable space, and let $T\colon X\to X$ be continuous. Then $\mathcal{P}_T(X)$ is a
closed subset of $\mathcal{P}(X)$ for the weak topology. If moreover $X$ is a compact Hausdorff space, then $\mathcal{P}_T(X)$ is compact.
:::

:::{prf:proof}
The space $\mathcal{P}(X)$ is a Hausdorff space ({prf:ref}`thm-weak-limits-unique`), and the map $\mu\mapsto T_{*}\mu$ of $\mathcal{P}(X)$
into itself is continuous ({prf:ref}`prop-images-weak-topology`(1)). So the set of the measures $\mu$ with $T_{*}\mu=\mu$ is closed
({prf:ref}`prop-coincidence-set`(1)). If $X$ is compact and Hausdorff, then $\mathcal{P}(X)$ is compact
({prf:ref}`thm-measures-on-compact-spaces`), and so is its closed subset $\mathcal{P}_T(X)$.
:::

If $X$ is a compact metrizable space, then $\mathcal{P}(X)$ is compact and metrizable ({prf:ref}`thm-polish-space-of-measures`(2)), and so
is $\mathcal{P}_T(X)$.

(sec-im-orbit-averages)=
## Orbit averages

:::{prf:proposition} Rules for orbit averages
:label: prop-orbit-averages-of-measures

Let $X$ be a measurable space, let $T\colon X\to X$ be a measurable map, let $\mu\in\mathcal{P}(X)$, let $n\geq1$, and let
$f\colon X\to\mathbb{R}$ be a bounded measurable function.

1. We have $A_n^{*}\mu\in\mathcal{P}(X)$ and

   $$
   \int f\,d(A_n^{*}\mu)=\frac1n\sum_{k=0}^{n-1}\int f\circ T^k\,d\mu=\int A_nf\,d\mu .
   $$

   In particular $\int f\,d(A_n^{*}\delta_x)=A_nf(x)$ for every $x\in X$.
1. We have

   $$
   \Big|\int f\circ T\,d(A_n^{*}\mu)-\int f\,d(A_n^{*}\mu)\Big|=\frac1n\Big|\int(f\circ T^n-f)\,d\mu\Big|\leq\frac2n\sup_{x\in X}|f(x)| .
   $$
:::

:::{prf:proof}
(1) Every measure $T^k_{*}\mu$ is a probability measure, and hence so is $A_n^{*}\mu$. The first equation follows from
$\int f\,d(T^k_{*}\mu)=\int f\circ T^k\,d\mu$ ({prf:ref}`prop-integrable-for-derived-measures`(1) and (3)), since a bounded measurable
function is integrable for every probability measure. The second one is the linearity of the integral, and the last statement is the case
$\mu=\delta_x$.

(2) By (1) the difference on the left is $\int\big(A_n(f\circ T)-A_nf\big)\,d\mu$, and $A_n(f\circ T)-A_nf=\frac1n(f\circ T^n-f)$ by
{prf:ref}`prop-rules-for-birkhoff-sums`(6).
:::

So for large $n$ the measure $A_n^{*}\mu$ is almost invariant, whatever the measure $\mu$ is. In the limit the error disappears.

:::{prf:lemma} Integrals for limits of orbit averages
:label: lem-integrals-for-limits-of-orbit-averages

Let $X$ be a topological space, let $T\colon X\to X$ be continuous, let $\mu_1,\mu_2,\dots$ be measures in $\mathcal{P}(X)$, and let
$\nu\in\mathcal{P}(X)$ be a cluster point of the sequence $(A_n^{*}\mu_n)_{n\geq1}$. Then $\int f\circ T\,d\nu=\int f\,d\nu$ for every
bounded continuous function $f\colon X\to\mathbb{R}$.
:::

:::{prf:proof}
Let $f$ be such a function, and let $\varepsilon>0$. The functions $f$ and $f\circ T$ are bounded and continuous. So the set of the measures
$\varrho\in\mathcal{P}(X)$ with

$$
\Big|\int f\,d\varrho-\int f\,d\nu\Big|<\varepsilon\qquad\text{and}\qquad\Big|\int f\circ T\,d\varrho-\int f\circ T\,d\nu\Big|<\varepsilon
$$

is a neighbourhood of $\nu$, and it contains $A_n^{*}\mu_n$ for arbitrarily large $n$. By {prf:ref}`prop-orbit-averages-of-measures`(2) we
get $\big|\int f\circ T\,d\nu-\int f\,d\nu\big|\leq2\varepsilon+\frac2n\sup|f|$ for these $n$. The number $n$ can be arbitrarily large and
$\varepsilon$ arbitrarily small, and so the left side is $0$.
:::

:::{prf:theorem} Limits of orbit averages are invariant
:label: thm-limits-of-orbit-averages

Let $X$ be a perfectly normal space, for example a metrizable space, let $T\colon X\to X$ be continuous, and let $\mu_1,\mu_2,\dots$ be
measures in $\mathcal{P}(X)$. Every cluster point of the sequence $(A_n^{*}\mu_n)_{n\geq1}$ in $\mathcal{P}(X)$ is invariant under $T$.
:::

:::{prf:proof}
By {prf:ref}`lem-integrals-for-limits-of-orbit-averages` a cluster point $\nu$ satisfies $\int f\circ T\,d\nu=\int f\,d\nu$ for every
bounded continuous function $f\colon X\to[0,\infty)$. So it is invariant by {prf:ref}`prop-invariant-measures-and-integrals`(1).
:::

The measures $\mu_n$ may depend on $n$. In particular, if $x_1,x_2,\dots$ are points of $X$ and the empirical measures
$A_{n_j}^{*}\delta_{x_{n_j}}$ converge weakly to a measure $\nu$ for a sequence $n_1<n_2<\cdots$, then $\nu$ is invariant.

(sec-im-existence)=
## Existence of invariant measures

If a compact Hausdorff space is not metrizable, then a Borel measure on it need not be determined by the integrals of the continuous
functions. For regular measures this difficulty does not arise, and their images under continuous maps are regular again.

:::{prf:proposition} Images of regular measures
:label: prop-regular-measures-and-continuous-maps

Let $\varphi\colon X\to Y$ be a continuous map between Hausdorff spaces, and let $\mu$ be a finite regular Borel measure on $X$. Then the
measure $\varphi_{*}\mu$ on $Y$ is regular.
:::

:::{prf:proof}
Let $B\subseteq Y$ be a Borel set, and let $\varepsilon>0$. By {prf:ref}`prop-regular-measures`(3) the measure $\mu$ is inner regular, and
so there is a compact set $K\subseteq\varphi^{-1}(B)$ with $\mu(K)>\mu(\varphi^{-1}(B))-\varepsilon$. The set $\varphi(K)$ is compact, it is
contained in $B$, and $\varphi_{*}\mu(\varphi(K))\geq\mu(K)>\varphi_{*}\mu(B)-\varepsilon$. So $\varphi_{*}\mu$ is inner regular. It is
finite, and hence regular by the same proposition.
:::

:::{prf:proposition} Invariance of regular measures
:label: prop-invariance-of-regular-measures

Let $X$ be a compact Hausdorff space, let $T\colon X\to X$ be continuous, and let $\mu\in\mathcal{P}^{\mathrm{r}}(X)$. Then $\mu$ is
invariant under $T$ if and only if $\int f\circ T\,d\mu=\int f\,d\mu$ for every continuous function $f\colon X\to\mathbb{R}$.
:::

:::{prf:proof}
We have $\int f\,d(T_{*}\mu)=\int f\circ T\,d\mu$ for every continuous $f$ ({prf:ref}`prop-integrable-for-derived-measures`(1)). The measure
$\mu$ is regular, and so is $T_{*}\mu$ by {prf:ref}`prop-regular-measures-and-continuous-maps`. So they are equal if and only if they give
the same integral to every continuous function, by the uniqueness in {prf:ref}`thm-riesz-markov-kakutani`.
:::

:::{prf:theorem} Krylov–Bogolyubov theorem
:label: thm-krylov-bogolyubov

Let $X$ be a nonempty compact Hausdorff space, and let $T\colon X\to X$ be continuous. There is a regular Borel probability measure on $X$
that is invariant under $T$.
:::

:::{prf:proof}
Let $x\in X$. The space $\mathcal{P}(X)$ is compact ({prf:ref}`thm-measures-on-compact-spaces`), and so the sequence of the empirical
measures $A_n^{*}\delta_x$ has a cluster point $\nu\in\mathcal{P}(X)$ ({prf:ref}`thm-compact-criteria`). By
{prf:ref}`cor-regular-measure-same-integrals` there is a regular Borel measure $\mu$ with $\mu(X)=\nu(X)=1$ and $\int f\,d\mu=\int f\,d\nu$
for every continuous function $f\colon X\to\mathbb{R}$. By {prf:ref}`lem-integrals-for-limits-of-orbit-averages` we have
$\int f\circ T\,d\mu=\int f\,d\mu$ for all these $f$, and so $\mu$ is invariant by {prf:ref}`prop-invariance-of-regular-measures`.
:::

The compactness of $X$ and the continuity of $T$ cannot be omitted ({prf:ref}`ex-invariant-probability-measures`(3) and (4)). But it is
enough that $T$ is continuous on a compact set that it maps into itself. Every family of commuting continuous maps of $X$ has a common
invariant probability measure ({prf:ref}`thm-invariant-measures-of-commuting-maps`).

:::{prf:corollary} Compact sets that are mapped into themselves
:label: cor-invariant-measures-on-compact-invariant-sets

Let $X$ be a Hausdorff space, let $T\colon X\to X$ be a map that is measurable for the Borel sets, and let $K\subseteq X$ be a nonempty
compact set with $T(K)\subseteq K$ such that the restriction of $T$ to $K$ is continuous. There is a regular Borel probability measure $\mu$
on $X$ that is invariant under $T$ and whose support is contained in $K$. It satisfies $\mu(K)=1$.
:::

:::{prf:proof}
By {prf:ref}`thm-krylov-bogolyubov` there is a regular Borel probability measure $\mu_0$ on the compact space $K$ that is invariant under
the restriction of $T$. Let $\mu$ be its image under the inclusion $\iota\colon K\to X$. It is regular
({prf:ref}`prop-regular-measures-and-continuous-maps`), and it is invariant under $T$ by {prf:ref}`prop-images-of-invariant-measures`, since
$\iota\circ T|_K=T\circ\iota$. Moreover $\mu(X\setminus K)=\mu_0(\varnothing)=0$. The set $K$ is closed in $X$
({prf:ref}`thm-compact-sets-hausdorff`(2)). So $X\setminus K$ is an open null set, and no point of it belongs to the support of $\mu$.
:::

:::{prf:theorem} The set of regular invariant measures
:label: thm-set-of-regular-invariant-measures

Let $X$ be a compact Hausdorff space, and let $T\colon X\to X$ be continuous. The set $\mathcal{P}^{\mathrm{r}}_T(X)$ is a compact convex
subset of the dual of $C(X,\mathbb{R})$ with the weak* topology. The map that assigns to $\mu$ the functional $f\mapsto\int f\,d\mu$ is a
bijection from $\mathcal{P}^{\mathrm{r}}_T(X)$ onto the set of the positive linear functionals $I$ on $C(X,\mathbb{R})$ with $I(1)=1$ and
$I(f\circ T)=I(f)$ for every $f\in C(X,\mathbb{R})$. If $X$ is metrizable, then $\mathcal{P}^{\mathrm{r}}_T(X)=\mathcal{P}_T(X)$.
:::

:::{prf:proof}
By the Riesz–Markov–Kakutani theorem ({prf:ref}`thm-riesz-markov-kakutani`) the measures in $\mathcal{P}^{\mathrm{r}}(X)$ correspond to the
positive linear functionals $I$ on $C(X,\mathbb{R})$ with $I(1)=1$, and by {prf:ref}`prop-invariance-of-regular-measures` the measure is
invariant if and only if $I(f\circ T)=I(f)$ for every $f$. This is the statement on the bijection. The set $\mathcal{P}^{\mathrm{r}}(X)$ is
weak* compact and convex ({prf:ref}`def-affine-functions`). The set $\mathcal{P}^{\mathrm{r}}_T(X)$ is a closed subset of it, because for
every $f$ the function $I\mapsto I(f\circ T)-I(f)$ is weak* continuous. The set is convex by
{prf:ref}`prop-set-of-invariant-probability-measures`(1), since it is the intersection of $\mathcal{P}_T(X)$ and the convex set
$\mathcal{P}^{\mathrm{r}}(X)$. If $X$ is metrizable, every measure in $\mathcal{P}(X)$ is regular ({prf:ref}`thm-regularity-metrizable`(2)).
:::

By {prf:ref}`thm-krylov-bogolyubov` the set $\mathcal{P}^{\mathrm{r}}_T(X)$ is not empty if $X$ is not empty.

(sec-im-maxima)=
## Invariant measures and averages of functions

For a continuous map of a nonempty compact Hausdorff space the invariant regular probability measures form a nonempty compact set, and the
integral of a continuous function depends continuously on the measure. So the function has a largest integral for these measures. This
number can be computed without knowing any invariant measure.

:::{prf:theorem} Maxima of the averages of a function
:label: thm-maximal-orbit-averages

Let $X$ be a nonempty compact Hausdorff space, let $T\colon X\to X$ be continuous, and let $f\colon X\to\mathbb{R}$ be a continuous
function. Then the sequence of the numbers $\max_{x\in X}A_nf(x)$ converges as $n\to\infty$, and

$$
\max_{\mu\in\mathcal{P}^{\mathrm{r}}_T(X)}\int f\,d\mu=\lim_{n\to\infty}\,\max_{x\in X}A_nf(x)=\inf_{n\geq1}\,\max_{x\in X}A_nf(x) .
$$

In particular the first maximum exists.
:::

:::{prf:proof}
The function $A_nf$ is continuous, and so its maximum $m_n$ exists. Let $\mu\in\mathcal{P}^{\mathrm{r}}_T(X)$. Then
$\int f\,d\mu=\int A_nf\,d\mu\leq m_n$ for every $n\geq1$ by {prf:ref}`prop-integrals-of-birkhoff-averages`(1). So

$$
\sup_{\mu\in\mathcal{P}^{\mathrm{r}}_T(X)}\int f\,d\mu\leq\inf_{n\geq1}m_n\leq\liminf_{n\to\infty}m_n\leq\limsup_{n\to\infty}m_n .
$$

Let $\beta$ be the last number, which is finite because $|m_n|\leq\sup|f|$. It is enough to find a measure
$\mu\in\mathcal{P}^{\mathrm{r}}_T(X)$ with $\int f\,d\mu=\beta$, since then all these numbers are equal, and the supremum is a maximum. For
every $n\geq1$ let $x_n$ be a point with $A_nf(x_n)=m_n$, and let $n_1<n_2<\cdots$ be integers with $m_{n_j}\to\beta$. The space
$\mathcal{P}(X)$ is compact, and so the measures $A_{n_j}^{*}\delta_{x_{n_j}}$ with $j\geq1$ have a cluster point $\nu\in\mathcal{P}(X)$.
Their integrals $\int f\,d(A_{n_j}^{*}\delta_{x_{n_j}})=m_{n_j}$ converge to $\beta$, and the integral of $f$ depends continuously on the
measure. Hence $\int f\,d\nu=\beta$. Let $\mu$ be the regular Borel measure with the same integrals of continuous functions as $\nu$
({prf:ref}`cor-regular-measure-same-integrals`). The measure $\nu$ is a cluster point of the whole sequence
$(A_n^{*}\delta_{x_n})_{n\geq1}$. So $\mu$ is invariant by {prf:ref}`lem-integrals-for-limits-of-orbit-averages` and
{prf:ref}`prop-invariance-of-regular-measures`, and $\int f\,d\mu=\beta$.
:::

For the function $-f$ the theorem says that the minimum of $\int f\,d\mu$ is the limit of the numbers $\min_{x\in X}A_nf(x)$. So the
averages $A_nf$ converge uniformly to a constant if and only if all invariant regular probability measures give the same integral to $f$;
this is {prf:ref}`thm-averages-with-a-constant-limit`.

(sec-im-factors-polish)=
## Supports, factors, and Polish spaces

A regular measure that is invariant under a continuous map is concentrated on a closed set that the map sends into itself, namely on its
support.

:::{prf:proposition} The support of an invariant measure
:label: prop-support-of-invariant-measures

Let $X$ be a Hausdorff space, let $T\colon X\to X$ be continuous, let $\mu$ be a regular Borel probability measure on $X$ that is invariant
under $T$, and let $S$ be the support of $\mu$.

1. The set $S$ is closed and not empty, and $\mu(S)=1$. If $F\subseteq X$ is a closed set with $\mu(F)=1$, then $S\subseteq F$.
1. We have $T(S)\subseteq S$, and $T(S)$ is dense in $S$. If $X$ is compact, then $T(S)=S$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-self-supporting-sets` for $A=X$ the set $S$ is closed and $\mu(X\setminus S)=0$. So $\mu(S)=1$, and $S$ is not empty.
If $F$ is closed and $\mu(F)=1$, then $X\setminus F$ is an open null set, and so it contains no point of the support.

(2) Let $x\in S$, and let $U$ be an open neighbourhood of $T(x)$. Then $T^{-1}(U)$ is an open neighbourhood of $x$, and
$\mu(U)=\mu(T^{-1}(U))>0$. So $T(x)\in S$. Let $F$ be the closure of $T(S)$. We have $S\subseteq T^{-1}(F)$, and hence
$\mu(F)=\mu(T^{-1}(F))=1$. By (1) the set $S$ is contained in $F$, and so $T(S)$ is dense in $S$. If $X$ is compact, then $T(S)$ is compact
and hence closed.
:::

If $\varphi\circ T=S\circ\varphi$, then $\varphi_{*}$ takes invariant measures of $T$ to invariant measures of $S$. For a continuous map
$\varphi$ of a compact Hausdorff space onto another one, every invariant regular measure of $S$ arises in this way. Orbit averages show this
as well.

:::{prf:theorem} Invariant measures of factors
:label: thm-invariant-measures-of-factors

Let $X$ and $Y$ be compact Hausdorff spaces, let $T\colon X\to X$ and $S\colon Y\to Y$ be continuous, and let $\varphi\colon X\to Y$ be a
continuous surjective map with $\varphi\circ T=S\circ\varphi$. For every measure $\nu\in\mathcal{P}^{\mathrm{r}}_S(Y)$ there is a measure
$\mu\in\mathcal{P}^{\mathrm{r}}_T(X)$ with $\varphi_{*}\mu=\nu$.
:::

:::{prf:proof}
Since there is a probability measure $\nu$ on $Y$, the space $Y$ is not empty, and so $X$ is not empty. First we find a measure
$\mu_0\in\mathcal{P}^{\mathrm{r}}(X)$ with $\varphi_{*}\mu_0=\nu$. By {prf:ref}`prop-regular-measures-and-continuous-maps` and
{prf:ref}`prop-images-weak-topology`(1) the map $\varphi_{*}$ is a continuous map from $\mathcal{P}^{\mathrm{r}}(X)$ to
$\mathcal{P}^{\mathrm{r}}(Y)$, and it preserves convex combinations. So its image is a compact convex subset of
$\mathcal{P}^{\mathrm{r}}(Y)$, and hence it is closed. It contains all point masses, because $\varphi_{*}\delta_x=\delta_{\varphi(x)}$ and
$\varphi$ is surjective. The point masses are the extreme points of $\mathcal{P}^{\mathrm{r}}(Y)$ ({prf:ref}`prop-probability-simplex`), and
so their closed convex hull is $\mathcal{P}^{\mathrm{r}}(Y)$ by the Krein–Milman theorem ({prf:ref}`thm-krein-milman`). Hence the image is
$\mathcal{P}^{\mathrm{r}}(Y)$.

We have $\varphi_{*}T^k_{*}\mu_0=S^k_{*}\varphi_{*}\mu_0=\nu$ for every $k\in\mathbb{N}$, and so $\varphi_{*}(A_n^{*}\mu_0)=\nu$ for every
$n\geq1$. Let $\varrho\in\mathcal{P}(X)$ be a cluster point of the sequence $(A_n^{*}\mu_0)_{n\geq1}$, which exists because $\mathcal{P}(X)$
is compact, and let $\mu$ be the regular Borel measure with the same integrals of continuous functions as $\varrho$. It is invariant under
$T$ by {prf:ref}`lem-integrals-for-limits-of-orbit-averages` and {prf:ref}`prop-invariance-of-regular-measures`. Let
$g\colon Y\to\mathbb{R}$ be continuous. Then $\int g\circ\varphi\,d(A_n^{*}\mu_0)=\int g\,d\nu$ for every $n$, and therefore

$$
\int g\,d(\varphi_{*}\mu)=\int g\circ\varphi\,d\mu=\int g\circ\varphi\,d\varrho=\int g\,d\nu .
$$

The measures $\varphi_{*}\mu$ and $\nu$ are regular, and so they are equal by the uniqueness in {prf:ref}`thm-riesz-markov-kakutani`.
:::

So the continuous map $\varphi_{*}\colon\mathcal{P}^{\mathrm{r}}_T(X)\to\mathcal{P}^{\mathrm{r}}_S(Y)$ is surjective.

On a space that is not compact the mass of the empirical measures can escape to infinity. The next theorem says that this is the only
obstacle.

:::{prf:theorem} Invariant measures on Polish spaces
:label: thm-invariant-measures-on-polish-spaces

Let $X$ be a Polish space, and let $T\colon X\to X$ be continuous. The following are equivalent:

- (a) there is a Borel probability measure on $X$ that is invariant under $T$;
- (b) there are a point $x\in X$ and a compact set $K\subseteq X$ with

  $$
  \limsup_{n\to\infty}\frac1n\big|\{k\in\mathbb{N}:k<n,\ T^k(x)\in K\}\big|>0 .
  $$
:::

:::{prf:proof}
Suppose that (a) holds, and let $\mu$ be such a measure. By {prf:ref}`thm-tightness-polish`(1) there is a compact set $K\subseteq X$ with
$\mu(K)>0$. The averages $A_n1_K$ converge almost everywhere to $h=\mathbb{E}(1_K\mid\mathcal{I}_T)$
({prf:ref}`thm-birkhoff-ergodic-theorem`), and $\int h\,d\mu=\mu(K)>0$. So there is a point $x$ at which they converge to a positive number,
and (b) holds for $x$ and $K$.

Suppose that (b) holds. The idea is to pass to a compact space that contains $X$ and to which $T$ extends. Let $h\colon X\to Q$ be an
embedding in the Hilbert cube $Q=[0,1]^{\mathbb{N}}$ ({prf:ref}`thm-hilbert-cube`). The space $Y=Q^{\mathbb{N}}$ is homeomorphic to $Q$,
because $\mathbb{N}\times\mathbb{N}$ is countable. So it is compact and metrizable. The shift $\sigma\colon Y\to Y$ with
$\sigma((q_k)_{k\in\mathbb{N}})=(q_{k+1})_{k\in\mathbb{N}}$ is continuous. Let

$$
H\colon X\to Y,\qquad H(x)=\big(h(T^k(x))\big)_{k\in\mathbb{N}} .
$$

The map $H$ is continuous and injective, and it is an embedding, because $h^{-1}$ is continuous on $h(X)$ and gives $x$ from the coordinate
$h(x)$ of $H(x)$. Moreover $H\circ T=\sigma\circ H$. The set $Z=H(X)$ is homeomorphic to $X$, and so it is a $G_\delta$ set in $Y$
({prf:ref}`thm-gdelta-polish`), and in particular a Borel set.

Let $x$ and $K$ be as in (b). There are a number $a>0$ and integers $n_1<n_2<\cdots$ with $A_{n_j}1_K(x)\geq a$ for every $j$. For the map
$\sigma$ and the point $z=H(x)$ let $\nu_j=A_{n_j}^{*}\delta_z\in\mathcal{P}(Y)$. Since $\sigma^k(z)=H(T^k(x))$, we have
$\nu_j(H(K))=A_{n_j}1_K(x)\geq a$. The space $\mathcal{P}(Y)$ is compact and metrizable ({prf:ref}`thm-polish-space-of-measures`(2)). So a
subsequence of $(\nu_j)$ converges to a measure $\nu\in\mathcal{P}(Y)$, and $\nu$ is invariant under $\sigma$ by
{prf:ref}`thm-limits-of-orbit-averages`. The set $H(K)$ is compact and hence closed, and so $\nu(H(K))\geq a$ by {prf:ref}`thm-portmanteau`.
In particular $\nu(Z)>0$.

We have $\sigma(Z)\subseteq Z$, that is, $Z\subseteq\sigma^{-1}(Z)$, and both sets have the measure $\nu(Z)$. So they are equal almost
everywhere for $\nu$, and for every Borel set $B\subseteq Y$ we get

$$
\nu(Z\cap\sigma^{-1}(B))=\nu(\sigma^{-1}(Z)\cap\sigma^{-1}(B))=\nu(\sigma^{-1}(Z\cap B))=\nu(Z\cap B) .
$$

Since $H$ is a homeomorphism of $X$ onto the Borel set $Z$, the equation $\mu(A)=\nu(Z)^{-1}\nu(H(A))$ defines a Borel probability measure
$\mu$ on $X$. For a Borel set $A\subseteq X$ we have $H(T^{-1}(A))=Z\cap\sigma^{-1}(H(A))$, and hence $\mu(T^{-1}(A))=\mu(A)$.
:::

The number in (b) is $\limsup_nA_n1_K(x)$, the upper limit of the measures of $K$ for the empirical measures of $x$. If $X$ is compact and
not empty, then (b) holds for $K=X$ and every point $x$. In general the measure $\nu$ in the proof can have mass outside $H(X)$, but its
restriction to $H(X)$ is invariant.

:::{prf:example} Maps with many, few, and no invariant measures
:label: ex-invariant-probability-measures

1. If $T$ is the identity map of a measurable space $X$, then $\mathcal{P}_T(X)=\mathcal{P}(X)$. If $T$ is the constant map with the value
   $c$, then $\mathcal{P}_T(X)=\{\delta_c\}$.
1. Let $T(x)=x^2$ for $x\in[0,1]$. Then $\mathcal{P}_T([0,1])=\{a\delta_0+(1-a)\delta_1:0\leq a\leq1\}$.
1. The map $x\mapsto x+1$ of $\mathbb{R}$ is continuous, but it has no invariant probability measure.
1. Let $T(0)=1$, and let $T(x)=\frac x2$ for $0<x\leq1$. This map of the compact space $[0,1]$ into itself is measurable for the Borel sets,
   but it has no invariant probability measure.
:::

:::{prf:proof}
(1) For the constant map we have $T_{*}\mu=\delta_c$ for every $\mu\in\mathcal{P}(X)$.

(2) Let $\mu$ be invariant. By {prf:ref}`prop-invariant-measures-and-integrals`(1) we have $\int x^2\,d\mu(x)=\int x\,d\mu(x)$. So the
nonnegative function $x-x^2$ has the integral $0$, and it vanishes almost everywhere ({prf:ref}`prop-markov-inequality`(2)). Hence
$\mu(\{0,1\})=1$. Conversely $0$ and $1$ are fixed points, and so $\delta_0$, $\delta_1$, and their convex combinations are invariant.

(3) The interval $[k,k+1)$ is the preimage of $[k+1,k+2)$ for every $k\in\mathbb{Z}$. So all these intervals have the same measure $c$ for
an invariant measure $\mu$, and $\mu(\mathbb{R})=\sum_{k\in\mathbb{Z}}c$ is $0$ or $\infty$.

(4) Let $\mu$ be invariant. No point has the image $0$, and so $\mu(\{0\})=0$. For $k\in\mathbb{N}$ let $J_k=(2^{-k-1},2^{-k}]$. The
preimage of $J_0$ is $\{0\}$, and the preimage of $J_{k+1}$ is $J_k$. So $\mu(J_k)=0$ for every $k$, and $\mu([0,1])=0$.
:::

% history

Kryloff and Bogoliouboff announced the theory in a note of 1936 on the motions of nonlinear mechanics, whose general part is about
one-parameter groups of homeomorphisms of a compact metric space. They form the time averages of an arbitrary normed measure along the
motion and obtain an invariant measure as a limit; they observe that the invariant normed measures form a compact convex set in the space of
all normed measures (pp. 708–709 of {cite}`KryloffBogoliouboff1936`). The note refers to three earlier notes of the authors in the *Comptes
rendus* of Paris, which we have not seen (p. 710 of {cite}`KryloffBogoliouboff1936`). The proofs are in a memoir of 1937: on a compact
metric space every limit of the time averages of a normalised measure is a normalised measure that is invariant under the flow (§ 2, Theorem
I, p. 92 of {cite}`KryloffBogoliouboff1937`).

Single maps, and spaces that are not compact, came next. In 1939 Oxtoby and Ulam observed that the result on compact spaces holds for a
single homeomorphism (pp. 560–561 of {cite}`OxtobyUlam1939`). They proved that a homeomorphism of a complete separable metric space onto
itself has a finite invariant measure if and only if there are a point and a compact set such that the share of the time that the orbit of
the point spends in the compact set has a positive limit, and that a positive upper limit is already sufficient (Theorem 1, p. 561 of
{cite}`OxtobyUlam1939`). This is {prf:ref}`thm-invariant-measures-on-polish-spaces` for homeomorphisms. A paper of Fomin of 1943 is about
continuous flows on a complete separable metric space. It shows that the limits of the averages are invariant, and that a flow has a finite
invariant measure if and only if there is a point whose trajectory spends, for every $\varepsilon>0$, a share of the time greater than
$1-\varepsilon$ in some compact set (Theorems 4 to 6 and the corollary, pp. 102–104 of {cite}`Fomin1943`). Oxtoby's survey of 1952 has the
theorem of 1939 for a homeomorphism of a Borel subset of a complete separable metric space, and it embeds such a system in the shift on a
product of Hilbert cubes ((7.1) and (7.2), p. 128 of {cite}`Oxtoby1952`). The proof of {prf:ref}`thm-invariant-measures-on-polish-spaces`
uses this embedding.

For a continuous map of a compact metrizable space, which need not be invertible, the book of Walters shows that the limits of the averages
are invariant, deduces the existence of an invariant measure, and proves that the set of the invariant measures is compact and convex
(Theorem 6.9, Corollary 6.9.1, and Theorem 6.10, pp. 151–152 of {cite}`Walters1982`). In the book of Eisner, Farkas, Haase, and Nagel the
space is a compact Hausdorff space, and the existence follows from the Markov–Kakutani fixed point theorem (Theorems 10.1 and 10.2, pp.
192–193 of {cite}`EisnerFarkasHaaseNagel2015`); the book also shows that the support of an invariant measure is mapped onto itself (Lemma
10.7, p. 195 of {cite}`EisnerFarkasHaaseNagel2015`).

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. The Krylov–Bogolyubov theorem, for compact Hausdorff spaces and for
compact sets that are mapped into themselves, is in `Mathlib/Dynamics/Ergodic/EmpiricalMeasure.lean` (by Jeremy Parker and Lua Viana Reis).
In the directory `Mathlib/MeasureTheory`, the images of regular measures under continuous maps are in `Measure/Regular.lean` (by Sébastien
Gouëzel, Floris van Doorn, and Yury Kudryashov), and the support of a regular measure is in `Measure/Support.lean` (by Jon Bannon and Jireh
Loreaux). The set of invariant probability measures, its topology, and the averages of an arbitrary probability measure are in the directory
`TauCeti/Dynamics/Ergodic` (by the Tau Ceti contributors), in the files `InvariantProbabilities.lean`, where the author named is Claude,
`InvariantProbabilities/Measurable.lean`, `InvariantProbabilities/Radon.lean`, `EmpiricalMeasure.lean`, and `MeasureOrbitAverage.lean`. The
compact convex space of the regular probability measures on a compact Hausdorff space, and the uniqueness of such a measure with given
integrals of the continuous functions, are in `TauCeti/MeasureTheory/Measure/RadonProbability` (by the Tau Ceti contributors). Where this
page assumes that a space is perfectly normal, the files assume the class `HasOuterApproxClosed`, which says that the indicator function of
every closed set is the pointwise limit of a sequence of continuous functions with values in $[0,1]$ that are equal to $1$ on the set. This
condition is equivalent to perfect normality. {prf:ref}`prop-support-of-invariant-measures`(2) and {prf:ref}`thm-maximal-orbit-averages`,
{prf:ref}`thm-invariant-measures-of-factors`, and {prf:ref}`thm-invariant-measures-on-polish-spaces` are not in these files.
