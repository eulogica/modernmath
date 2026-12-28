(sec-ergodic-measures-ergodic-decomposition)=
# Ergodic measures and the ergodic decomposition

An invariant probability measure of a map is ergodic if every invariant measurable set has measure zero or one, and on a standard Borel
space every invariant probability measure is a mixture of ergodic ones. The second statement is the ergodic decomposition. For example, let
$\mathbb{S}$ be the circle of the complex numbers of absolute value one. The map $(r,u)\mapsto(r,ru)$ of $\mathbb{S}\times\mathbb{S}$
rotates each of the circles $\{r\}\times\mathbb{S}$ by its own angle, and it preserves the product of the normalised arc lengths. This
measure is not ergodic. It is the mixture of the normalised arc lengths of the circles $\{r\}\times\mathbb{S}$, and these are ergodic for
almost every $r$.

This page contains, as its main results, the theorem that the ergodic measures of a measurable map are the extreme points of the set of its
invariant probability measures ({prf:ref}`thm-ergodic-measures-are-extreme-points`); the existence of ergodic measures for continuous maps
of nonempty compact Hausdorff spaces ({prf:ref}`thm-existence-of-ergodic-measures`); and, for a measurable map of a standard Borel space,
the ergodic decomposition of an invariant probability measure by its conditional probabilities given the invariant sets
({prf:ref}`thm-ergodic-decomposition`), the theorem that one decomposition of the space serves for all invariant probability measures at the
same time ({prf:ref}`thm-simultaneous-ergodic-decomposition`), and the theorem that every invariant probability measure is the mixture of
the ergodic ones for exactly one probability measure on their set ({prf:ref}`thm-mixtures-of-ergodic-measures`).

It also contains the ergodic probability measures for which some point has positive measure ({prf:ref}`prop-ergodic-measures-with-atoms`);
ergodic measures for which a given continuous function on a compact Hausdorff space has the largest integral
({prf:ref}`cor-maximising-ergodic-measures`); generic points ({prf:ref}`def-generic-point-for-a-measure`) and the theorem that an invariant
probability measure on a separable metrizable space is ergodic if and only if almost every point is generic for it
({prf:ref}`thm-generic-points-of-ergodic-measures`); the theorem that the invariant probability measures of a continuous map of a compact
metrizable space form a Choquet simplex ({prf:ref}`cor-simplex-of-invariant-measures`); and an example of a map whose ergodic measures do
not form a closed set ({prf:ref}`ex-rotations-by-varying-angles`). Two different ergodic probability measures of a map are mutually
singular; this is {prf:ref}`cor-ergodic-measures-are-mutually-singular`.

**Conventions.** The conventions are those of [](#sec-invariant-measures-of-continuous-maps). In particular $\mathcal{P}(X)$ is the
measurable space of the probability measures on a measurable space $X$, $\mathcal{P}_T(X)$ is the set of the invariant probability measures
of a measurable map $T$, $\mathcal{P}^{\mathrm{r}}_T(X)$ is the set of the regular ones if $T$ is a continuous map of a compact Hausdorff
space, and $A_n^{*}\delta_x$ is the empirical measure of the first $n$ points of the orbit of $x$. Further, $A_nf$ is a Birkhoff average,
$\mathcal{I}_T$ is the $\sigma$-algebra of the measurable sets $A$ with $T^{-1}(A)=A$ ({prf:ref}`def-invariant-sigma-algebra`), and
$\mathbb{E}_\mu(f\mid\mathcal{I}_T)$ is the conditional expectation for the measure $\mu$.

(sec-ed-extreme-points)=
## Ergodic measures as extreme points

The set $\mathcal{P}_T(X)$ is a convex subset of the vector space of the signed measures on $X$
({prf:ref}`prop-set-of-invariant-probability-measures`(1)). Its extreme points are the invariant probability measures that are not proper
mixtures of two different ones.

:::{prf:theorem} Ergodic measures are the extreme points
:label: thm-ergodic-measures-are-extreme-points

Let $X$ be a measurable space, let $T\colon X\to X$ be a measurable map, and let $\mu\in\mathcal{P}_T(X)$. Then $\mu$ is ergodic for $T$ if
and only if $\mu$ is an extreme point of the convex set $\mathcal{P}_T(X)$.
:::

:::{prf:proof}
Let $\mu$ be ergodic, and let $\mu=t\nu_1+(1-t)\nu_2$ with $\nu_1,\nu_2\in\mathcal{P}_T(X)$ and $0<t<1$. A null set of $\mu$ is a null set
of $\nu_1$ and of $\nu_2$. So $\nu_1=\mu$ and $\nu_2=\mu$ by {prf:ref}`thm-invariant-measures-absolutely-continuous-to-ergodic`, and $\mu$
is an extreme point.

Let $\mu$ not be ergodic. By {prf:ref}`thm-ergodicity-and-invariant-sets`(2) there is a measurable set $A$ with $T^{-1}(A)=A$ and
$0<\mu(A)<1$. The map $T$ preserves the restrictions $\mu|_A$ and $\mu|_{X\setminus A}$
({prf:ref}`prop-restriction-and-gluing-of-measure-preserving-maps`(1)), and hence their multiples $\nu_1=\mu(A)^{-1}\mu|_A$ and
$\nu_2=\mu(X\setminus A)^{-1}\mu|_{X\setminus A}$ ({prf:ref}`prop-rules-for-measure-preserving-maps`(6)), which are probability measures. We
have $\mu=\mu(A)\nu_1+(1-\mu(A))\nu_2$, and $\nu_1\neq\nu_2$, because $\nu_1(A)=1$ and $\nu_2(A)=0$. So $\mu$ is not an extreme point.
:::

For actions of semigroups see {prf:ref}`thm-ergodic-measures-of-actions-are-extreme-points`.

The simplest ergodic probability measures belong to periodic orbits. They are the only ergodic probability measures for which some
measurable set with one element has positive measure.

:::{prf:proposition} Ergodic measures and periodic orbits
:label: prop-ergodic-measures-with-atoms

Let $X$ be a measurable space, let $T\colon X\to X$ be a measurable map, and let $x\in X$.

1. If $x$ is a periodic point with the minimal period $p\geq1$, then the empirical measure
   $A_p^{*}\delta_x=\frac1p\sum_{k=0}^{p-1}\delta_{T^k(x)}$ is an ergodic probability measure for $T$. In particular $\delta_x$ is ergodic
   for $T$ if $x$ is a fixed point.
1. Suppose that the set $\{x\}$ is measurable. If $\mu$ is an ergodic probability measure for $T$ with $\mu(\{x\})>0$, then $x$ is a
   periodic point, and $\mu=A_p^{*}\delta_x$ for its minimal period $p$.
:::

:::{prf:proof}
(1) Since $T_{*}\delta_y=\delta_{T(y)}$, the image of $A_p^{*}\delta_x$ under $T$ is $\frac1p\sum_{k=1}^p\delta_{T^k(x)}$, and this is the
same measure because $T^p(x)=x$. Let $A$ be a measurable set with $T^{-1}(A)=A$. If $A$ contains one of the points $T^k(x)$, then it
contains all of them. So its measure is $0$ or $1$, and the measure is ergodic by {prf:ref}`thm-ergodicity-and-invariant-sets`(2).

(2) By the Poincaré recurrence theorem ({prf:ref}`thm-poincare-recurrence`(1)) for the set $\{x\}$, almost every point of this set returns
to it. Since $\mu(\{x\})>0$, this is true of $x$, and so $x$ is a periodic point. Let $p$ be its minimal period. The measure
$\nu=A_p^{*}\delta_x$ is an ergodic probability measure by (1). Suppose that $\mu\neq\nu$. By
{prf:ref}`cor-ergodic-measures-are-mutually-singular` there is a measurable set $N$ with $\mu(N)=0$ and $\nu(X\setminus N)=0$. Since
$\mu(\{x\})>0$, the point $x$ is not in $N$, and hence $\nu(X\setminus N)\geq\frac1p$. This is a contradiction.
:::

For a continuous map of a nonempty compact Hausdorff space the invariant regular probability measures form a nonempty compact convex set. So
this set has extreme points, and there are ergodic measures.

:::{prf:theorem} Existence of ergodic measures
:label: thm-existence-of-ergodic-measures

Let $X$ be a nonempty compact Hausdorff space, and let $T\colon X\to X$ be continuous.

1. A measure in $\mathcal{P}^{\mathrm{r}}_T(X)$ is ergodic for $T$ if and only if it is an extreme point of $\mathcal{P}^{\mathrm{r}}_T(X)$.
1. There is a regular Borel probability measure on $X$ that is ergodic for $T$. The set $\mathcal{P}^{\mathrm{r}}_T(X)$ is the closed convex
   hull of the set of these measures, for the weak* topology of the dual of $C(X,\mathbb{R})$.
:::

:::{prf:proof}
(1) An ergodic measure in $\mathcal{P}^{\mathrm{r}}_T(X)$ is an extreme point of the larger convex set $\mathcal{P}_T(X)$ by
{prf:ref}`thm-ergodic-measures-are-extreme-points`, and so it is an extreme point of $\mathcal{P}^{\mathrm{r}}_T(X)$. Let
$\mu\in\mathcal{P}^{\mathrm{r}}_T(X)$ not be ergodic. As in the proof of that theorem, there is a Borel set $A$ with $0<\mu(A)<1$ such that
$\mu$ is a proper convex combination of the two different invariant probability measures $\mu(A)^{-1}\mu|_A$ and
$\mu(X\setminus A)^{-1}\mu|_{X\setminus A}$. They are regular by {prf:ref}`prop-regular-measures`(4), and so $\mu$ is not an extreme point
of $\mathcal{P}^{\mathrm{r}}_T(X)$.

(2) By {prf:ref}`thm-set-of-regular-invariant-measures` the set $\mathcal{P}^{\mathrm{r}}_T(X)$ is convex and weak* compact. So it is the
closed convex hull of its extreme points by the Krein–Milman theorem ({prf:ref}`thm-krein-milman`), and these are the ergodic measures by
(1). The set is not empty by {prf:ref}`thm-krylov-bogolyubov`, and hence there is an extreme point.
:::

Among the invariant regular probability measures for which a continuous function has its largest integral there is always an ergodic one.

:::{prf:corollary} Ergodic measures with the largest integral
:label: cor-maximising-ergodic-measures

Let $X$ be a nonempty compact Hausdorff space, let $T\colon X\to X$ be continuous, and let $f\colon X\to\mathbb{R}$ be continuous. There is
a measure $\mu\in\mathcal{P}^{\mathrm{r}}_T(X)$ that is ergodic for $T$ with $\int f\,d\mu\geq\int f\,d\nu$ for every
$\nu\in\mathcal{P}^{\mathrm{r}}_T(X)$. It satisfies

$$
\int f\,d\mu=\lim_{n\to\infty}\,\max_{x\in X}A_nf(x) .
$$
:::

:::{prf:proof}
By {prf:ref}`thm-maximal-orbit-averages` the number $\beta=\lim_n\max_xA_nf(x)$ is the maximum of $\int f\,d\nu$ for
$\nu\in\mathcal{P}^{\mathrm{r}}_T(X)$. Let $F$ be the set of the measures $\nu\in\mathcal{P}^{\mathrm{r}}_T(X)$ with $\int f\,d\nu=\beta$.
It is not empty, and it is a weak* closed convex subset of the compact set $\mathcal{P}^{\mathrm{r}}_T(X)$. So it has an extreme point $\mu$
by the Krein–Milman theorem. If $\mu=t\nu_1+(1-t)\nu_2$ with $\nu_1,\nu_2\in\mathcal{P}^{\mathrm{r}}_T(X)$ and $0<t<1$, then
$\int f\,d\nu_1\leq\beta$ and $\int f\,d\nu_2\leq\beta$, and since $\int f\,d\mu=\beta$, both are equal to $\beta$. So $\nu_1,\nu_2\in F$
and $\nu_1=\nu_2=\mu$. Hence $\mu$ is an extreme point of $\mathcal{P}^{\mathrm{r}}_T(X)$, and it is ergodic by
{prf:ref}`thm-existence-of-ergodic-measures`(1).
:::

(sec-ed-generic-points)=
## Generic points

On a separable metrizable space an ergodic measure can be recovered from the orbit of a single point, and almost every point will do.

:::{prf:definition} Generic points
:label: def-generic-point-for-a-measure

Let $X$ be a topological space, let $T\colon X\to X$ be measurable for the Borel sets, and let $\mu$ be a Borel probability measure on $X$.
A point $x\in X$ is *generic* for $\mu$ and $T$ if the empirical measures $A_n^{*}\delta_x$ converge weakly to $\mu$ as $n\to\infty$, that
is, if $A_nf(x)\to\int f\,d\mu$ for every bounded continuous function $f\colon X\to\mathbb{R}$.
:::

The two conditions are the same because $\int f\,d(A_n^{*}\delta_x)=A_nf(x)$ ({prf:ref}`prop-orbit-averages-of-measures`(1)). In a
metrizable space a point is generic for at most one measure ({prf:ref}`thm-weak-limits-unique`).

:::{prf:theorem} Generic points of ergodic measures
:label: thm-generic-points-of-ergodic-measures

Let $X$ be a separable metrizable space, let $T\colon X\to X$ be measurable for the Borel sets, and let $\mu\in\mathcal{P}_T(X)$. Then $\mu$
is ergodic for $T$ if and only if almost every point of $X$ for $\mu$ is generic for $\mu$.
:::

:::{prf:proof}
Let $\mu$ be ergodic. The space $X$ has a countable base ({prf:ref}`thm-separable-metric-spaces`), and the finite intersections of its
members form a countable base $\mathcal{S}$ that is a $\pi$-system. By {prf:ref}`cor-frequency-of-visits` we have
$A_n^{*}\delta_x(S)=A_n1_S(x)\to\mu(S)$ for almost every $x$, for every $S\in\mathcal{S}$. Since $\mathcal{S}$ is countable, this holds for
almost every $x$ and all $S\in\mathcal{S}$ at the same time, and then $A_n^{*}\delta_x\to\mu$ by {prf:ref}`thm-pi-system-weak-convergence`.

Conversely, let almost every point be generic, and let $A$ be a Borel set with $T^{-1}(A)=A$ and $\mu(A)>0$. Let $f\colon X\to[0,\infty)$ be
bounded and continuous. The averages $A_nf$ converge to $\int f\,d\mu$ almost everywhere by hypothesis, and to
$\mathbb{E}_\mu(f\mid\mathcal{I}_T)$ by {prf:ref}`thm-birkhoff-ergodic-theorem`. So this conditional expectation is constant almost
everywhere, and

$$
\int_Af\,d\mu=\int_A\mathbb{E}_\mu(f\mid\mathcal{I}_T)\,d\mu=\mu(A)\int f\,d\mu .
$$

So the measures $\mu(A)^{-1}\mu|_A$ and $\mu$ give the same integral to every such function, and they are equal by
{prf:ref}`thm-measures-determined-by-continuous-functions`(1). Hence $\mu(X\setminus A)=\mu(A)^{-1}\mu|_A(X\setminus A)=0$. By
{prf:ref}`thm-ergodicity-and-invariant-sets`(2) the measure $\mu$ is ergodic.
:::

(sec-ed-decomposition)=
## The ergodic decomposition

Let $X$ be a standard Borel space, let $T\colon X\to X$ be measurable, and let $\mu\in\mathcal{P}_T(X)$. A regular conditional probability
of $\mu$ given $\mathcal{I}_T$ is a map $x\mapsto\mu_x$ from $X$ to $\mathcal{P}(X)$ such that, for every measurable set $A$, the function
$x\mapsto\mu_x(A)$ is measurable for $\mathcal{I}_T$ and equal to $\mathbb{E}_\mu(1_A\mid\mathcal{I}_T)$ almost everywhere
({prf:ref}`def-regular-conditional-distribution`). It exists, and two of them are equal at almost every $x$
({prf:ref}`thm-existence-of-conditional-distributions`(2)). The measures $\mu_x$ are the *ergodic components* of $\mu$. The next theorem
says that $\mu$ is their mixture, and that almost all of them are invariant and ergodic.

:::{prf:theorem} Ergodic decomposition
:label: thm-ergodic-decomposition

Let $X$ be a standard Borel space, let $T\colon X\to X$ be measurable, let $\mu\in\mathcal{P}_T(X)$, and let $x\mapsto\mu_x$ be a regular
conditional probability of $\mu$ given $\mathcal{I}_T$.

1. We have $\mu(A)=\int\mu_x(A)\,d\mu(x)$ for every measurable set $A\subseteq X$. If $V$ is a Banach space and $f\in L^1(\mu;V)$, then
   $\mathbb{E}_\mu(f\mid\mathcal{I}_T)(x)=\int f\,d\mu_x$ for almost every $x\in X$.
1. For almost every $x\in X$ the measure $\mu_x$ is invariant under $T$ and ergodic for $T$.
1. If $\mu$ is ergodic for $T$, then $\mu_x=\mu$ for almost every $x\in X$.
:::

:::{prf:proof}
(1) This is {prf:ref}`prop-conditional-probabilities-on-atoms` and {prf:ref}`thm-conditional-expectations-as-integrals`.

The $\sigma$-algebra of $X$ is generated by countably many sets ({prf:ref}`prop-countably-generated`(3)). Let $\mathcal{C}$ be the countable
set of their finite intersections, a $\pi$-system that generates the $\sigma$-algebra. For a measurable set $A$ let $g_A(x)=\mu_x(A)$. Two
probability measures that agree on $\mathcal{C}$ are equal ({prf:ref}`thm-uniqueness-of-measures`).

(3) If $\mu$ is ergodic, then for every $A\in\mathcal{C}$ we have $\mu_x(A)=\mathbb{E}_\mu(1_A\mid\mathcal{I}_T)(x)=\mu(A)$ for almost every
$x$ ({prf:ref}`thm-mean-ergodic-theorem-for-ergodic-maps`(1)). So almost every $x$ satisfies this for all $A\in\mathcal{C}$, and then
$\mu_x=\mu$.

(2) *Invariance.* Let $A\in\mathcal{C}$. For $G\in\mathcal{I}_T$ we have $1_{T^{-1}(A)}1_G=(1_A1_G)\circ T$, and hence
$\int_G1_{T^{-1}(A)}\,d\mu=\int_G1_A\,d\mu$ by {prf:ref}`prop-invariant-measures-and-integrals`(1). So $1_{T^{-1}(A)}$ and $1_A$ have the
same conditional expectation given $\mathcal{I}_T$, that is, $\mu_x(T^{-1}(A))=\mu_x(A)$ for almost every $x$. Almost every $x$ satisfies
this for all $A\in\mathcal{C}$, and then $T_{*}\mu_x=\mu_x$.

*Two properties of almost every component.* Let $A\in\mathcal{C}$. By {prf:ref}`thm-birkhoff-ergodic-theorem` the set $N_A$ of the points
$y$ for which $A_n1_A(y)$ does not converge to $g_A(y)$ is a null set of $\mu$, and it is measurable by
{prf:ref}`prop-coincidence-and-convergence-sets`. By (1) we have $\int\mu_x(N_A)\,d\mu(x)=\mu(N_A)=0$, and so $\mu_x(N_A)=0$ for almost
every $x$. Moreover, for a rational number $q$ the set $G=\{g_A<q\}$ is in $\mathcal{I}_T$, and so $\mu_x(G)=1_G(x)$ for almost every $x$,
since $1_G$ is its own conditional expectation ({prf:ref}`prop-rules-for-conditional-expectations`(1)). If this holds at $x$ for all
rational $q$, then $\mu_x(\{y:g_A(y)=g_A(x)\})=1$.

*Ergodicity.* Almost every $x$ has the following properties: $\mu_x$ is invariant, and for every $A\in\mathcal{C}$ we have $\mu_x(N_A)=0$
and $\mu_x(\{g_A=g_A(x)\})=1$. Let $x$ be such a point. For every $A\in\mathcal{C}$ the averages $A_n1_A(y)$ then converge to
$g_A(x)=\mu_x(A)$ for $\mu_x$-almost every $y$. By {prf:ref}`thm-birkhoff-ergodic-theorem` for the measure $\mu_x$ they also converge to
$\mathbb{E}_{\mu_x}(1_A\mid\mathcal{I}_T)(y)$. So $\mathbb{E}_{\mu_x}(1_A\mid\mathcal{I}_T)=\mu_x(A)$ almost everywhere for $\mu_x$, for
every $A\in\mathcal{C}$, and $\mu_x$ is ergodic by {prf:ref}`thm-ergodicity-and-averages`.
:::

The converse of (3) follows from (2). Hence $\mu$ is ergodic if and only if its components are equal to $\mu$ at almost every point. The
entropy of $\mu$ is the mean value of the entropies of its components ({prf:ref}`cor-entropy-of-ergodic-components`). For the action of a
countable semigroup or of a Polish group see {prf:ref}`thm-ergodic-decomposition-for-countable-semigroups` and
{prf:ref}`thm-ergodic-decomposition-for-polish-groups`. The components were defined by means of $\mu$. They can nevertheless be chosen for
all invariant probability measures at once, because in a suitable topology the component of almost every point is the limit of the empirical
measures of the point.

:::{prf:theorem} One decomposition for all invariant measures
:label: thm-simultaneous-ergodic-decomposition

Let $X$ be a standard Borel space, and let $T\colon X\to X$ be a measurable map with $\mathcal{P}_T(X)\neq\varnothing$. Let
$\mathcal{E}_T(X)$ be the set of the measures in $\mathcal{P}_T(X)$ that are ergodic for $T$.

1. The set $\mathcal{E}_T(X)$ is a nonempty measurable subset of $\mathcal{P}(X)$.
1. There is a map $\varepsilon\colon X\to\mathcal{E}_T(X)$ that is measurable for the $\sigma$-algebra $\mathcal{I}_T$ on $X$ and that is a
   regular conditional probability of $\mu$ given $\mathcal{I}_T$ for every $\mu\in\mathcal{P}_T(X)$.
1. Every map $\varepsilon$ as in (2) satisfies $e(\{x\in X:\varepsilon(x)=e\})=1$ for every $e\in\mathcal{E}_T(X)$.
:::

:::{prf:proof}
*The limits of the empirical measures.* By {prf:ref}`thm-isomorphism-theorem` the space $X$ is Borel isomorphic to a finite discrete space,
to the compact set $\{0\}\cup\{\frac1n:n\geq1\}$, or to $2^{\mathbb{N}}$. So there is a compact metrizable topology on $X$ whose Borel sets
are the measurable sets. We fix one; the map $T$ need not be continuous for it. Let $D$ be a countable dense subset of $C(X,\mathbb{R})$
({prf:ref}`prop-separability-classical`(3)), and let $X_1$ be the set of the points $x\in X$ for which $A_nf(x)$ converges for every
$f\in D$. By {prf:ref}`prop-convergence-of-birkhoff-averages`(3) we have $T^{-1}(X_1)=X_1$, and $X_1$ is measurable
({prf:ref}`prop-measurability-of-birkhoff-sums`(1) and {prf:ref}`prop-coincidence-and-convergence-sets`(2)).

Let $x\in X_1$. Since $|A_nf(x)-A_ng(x)|\leq\sup|f-g|$, the sequence $A_nf(x)$ is a Cauchy sequence for every $f\in C(X,\mathbb{R})$. Its
limit is a positive linear functional of $f$ with the value $1$ at $f=1$. By {prf:ref}`thm-riesz-markov-kakutani` there is a measure
$\lambda(x)\in\mathcal{P}(X)$ with $A_nf(x)\to\int f\,d\lambda(x)$ for every $f\in C(X,\mathbb{R})$, that is,
$A_n^{*}\delta_x\to\lambda(x)$. The $\sigma$-algebra of $\mathcal{P}(X)$ consists of the Borel sets of the weak topology
({prf:ref}`thm-borel-sets-of-space-of-measures`), and $\mathcal{P}(X)$ is a compact metrizable space
({prf:ref}`thm-polish-space-of-measures`(2)). The maps $x\mapsto A_n^{*}\delta_x$ are measurable, because $x\mapsto A_n1_A(x)$ is a
measurable function for every measurable set $A$ ({prf:ref}`prop-maps-into-space-of-measures`(1)), and so
$\lambda\colon X_1\to\mathcal{P}(X)$ is measurable as a pointwise limit of measurable maps into a compact metric space
({prf:ref}`prop-coincidence-and-convergence-sets`(2)). We have $\lambda(T(x))=\lambda(x)$ for $x\in X_1$ by
{prf:ref}`prop-convergence-of-birkhoff-averages`(3).

*The limits are the components.* Let $\mu\in\mathcal{P}_T(X)$, and let $x\mapsto\mu_x$ be a regular conditional probability of $\mu$ given
$\mathcal{I}_T$. We show that $\mu(X_1)=1$ and that $\lambda(x)=\mu_x$ for $\mu$-almost every $x$. For $f\in D$ and almost every $x$ we have
$A_nf(x)\to\mathbb{E}_\mu(f\mid\mathcal{I}_T)(x)=\int f\,d\mu_x$ by {prf:ref}`thm-birkhoff-ergodic-theorem` and
{prf:ref}`thm-ergodic-decomposition`(1). Since $D$ is countable, almost every $x$ satisfies this for all $f\in D$. Such a point $x$ is in
$X_1$, and the measures $\lambda(x)$ and $\mu_x$ give the same integral to every function in $D$, and hence to every function in
$C(X,\mathbb{R})$. So they are equal ({prf:ref}`thm-measures-determined-by-continuous-functions`(1)). By
{prf:ref}`thm-ergodic-decomposition`(2) it follows that $\lambda(x)\in\mathcal{E}_T(X)$ for $\mu$-almost every $x$. Since $\mathcal{P}_T(X)$
is not empty, $\mathcal{E}_T(X)$ is not empty.

(1) A measure $\nu\in\mathcal{P}_T(X)$ is ergodic if and only if $\nu(\{x\in X_1:\lambda(x)=\nu\})=1$. Indeed, if $\nu$ is ergodic, then
$\lambda(x)=\nu_x=\nu$ for $\nu$-almost every $x$ by the preceding step and {prf:ref}`thm-ergodic-decomposition`(3). Conversely $\lambda(x)$
is ergodic for $\nu$-almost every $x$, and so $\nu$ is ergodic if $\nu=\lambda(x)$ for $\nu$-almost every $x$. The set
$\{(\nu,x)\in\mathcal{P}(X)\times X_1:\nu=\lambda(x)\}$ is measurable, because $\mathcal{P}(X)$ is a separable metric space
({prf:ref}`prop-coincidence-and-convergence-sets`(1)). So $\nu\mapsto\nu(\{x\in X_1:\lambda(x)=\nu\})$ is a measurable function on
$\mathcal{P}(X)$ by {prf:ref}`lem-integrals-against-a-kernel`(1), applied to the kernel $\nu\mapsto\nu$ from $\mathcal{P}(X)$ to $X$. The
set $\mathcal{P}_T(X)$ is measurable as well ({prf:ref}`prop-set-of-invariant-probability-measures`(2)). Hence $\mathcal{E}_T(X)$ is
measurable.

(2) The set $X_2=\{x\in X_1:\lambda(x)\in\mathcal{E}_T(X)\}$ is measurable by (1), and $T^{-1}(X_2)=X_2$. Let $e_0\in\mathcal{E}_T(X)$, and
let $\varepsilon(x)=\lambda(x)$ for $x\in X_2$ and $\varepsilon(x)=e_0$ for $x\in X\setminus X_2$. This map is measurable and
$\varepsilon\circ T=\varepsilon$, and so it is measurable for $\mathcal{I}_T$ by {prf:ref}`prop-functions-measurable-for-invariant-sets`(2).
Let $\mu\in\mathcal{P}_T(X)$. By the preceding step we have $\mu(X_2)=1$ and $\varepsilon(x)=\mu_x$ for $\mu$-almost every $x$. So
$\varepsilon$ is a regular conditional probability of $\mu$ given $\mathcal{I}_T$.

(3) This is {prf:ref}`thm-ergodic-decomposition`(3) for the measure $e$ and its regular conditional probability $\varepsilon$.
:::

By (3) the sets $X_e=\{x\in X:\varepsilon(x)=e\}$ with $e\in\mathcal{E}_T(X)$ form a partition of $X$ into measurable sets with
$T^{-1}(X_e)=X_e$, and $e(X_e)=1$. So the ergodic measures, which are pairwise mutually singular, are concentrated on pairwise disjoint
invariant sets, all at the same time, although there can be uncountably many of them. Such a set $X_e$ is called an ergodic set of $e$. If
$e'\in\mathcal{P}_T(X)$ satisfies $e'(X_e)=1$, then $e'=\int\varepsilon(x)\,de'(x)=e$. So $e$ is the only invariant probability measure on
its set.

The next theorem describes all invariant probability measures. For a probability measure $m$ on the measurable subset $\mathcal{E}_T(X)$ of
$\mathcal{P}(X)$ the mixture $\int e\,dm(e)$ is the measure $A\mapsto\int e(A)\,dm(e)$ on $X$
({prf:ref}`def-integral-of-family-of-measures`).

:::{prf:theorem} Invariant measures are mixtures of ergodic measures
:label: thm-mixtures-of-ergodic-measures

Let $X$ be a standard Borel space, and let $T\colon X\to X$ be a measurable map with $\mathcal{P}_T(X)\neq\varnothing$. The map

$$
m\mapsto\int e\,dm(e)
$$

is a bijection from the set of the probability measures on $\mathcal{E}_T(X)$ onto $\mathcal{P}_T(X)$. Its inverse is
$\mu\mapsto\varepsilon_{*}\mu$, where $\varepsilon\colon X\to\mathcal{E}_T(X)$ is a map as in
{prf:ref}`thm-simultaneous-ergodic-decomposition`(2).
:::

:::{prf:proof}
Let $m$ be a probability measure on $\mathcal{E}_T(X)$. Then $\mu=\int e\,dm(e)$ is a measure
({prf:ref}`thm-integrals-of-families-of-measures`(1)), $\mu(X)=1$, and

$$
\mu(T^{-1}(A))=\int e(T^{-1}(A))\,dm(e)=\int e(A)\,dm(e)=\mu(A)
$$

for every measurable set $A$. So $\mu\in\mathcal{P}_T(X)$. For a measurable set $B\subseteq\mathcal{E}_T(X)$ and $e\in\mathcal{E}_T(X)$ we
have $e(\varepsilon^{-1}(B))=1_B(e)$ by {prf:ref}`thm-simultaneous-ergodic-decomposition`(3), and hence

$$
\varepsilon_{*}\mu(B)=\mu(\varepsilon^{-1}(B))=\int e(\varepsilon^{-1}(B))\,dm(e)=m(B) .
$$

So $\varepsilon_{*}\mu=m$. Conversely let $\mu\in\mathcal{P}_T(X)$ and $m=\varepsilon_{*}\mu$. By
{prf:ref}`prop-integrals-for-derived-measures`(1) and {prf:ref}`thm-ergodic-decomposition`(1), we have
$\int e(A)\,dm(e)=\int\varepsilon(x)(A)\,d\mu(x)=\mu(A)$ for every measurable set $A$, that is, $\int e\,dm(e)=\mu$. So the two maps are
inverse to each other.
:::

In particular a measurable map of a standard Borel space that has an invariant probability measure has an ergodic one, and it has only one
invariant probability measure if it has only one ergodic probability measure. For a continuous map of a compact metrizable space the theorem
says that the invariant probability measures have the geometry of a simplex.

:::{prf:corollary} The simplex of invariant measures
:label: cor-simplex-of-invariant-measures

Let $X$ be a nonempty compact metrizable space, and let $T\colon X\to X$ be continuous. The set $\mathcal{P}_T(X)$, with the weak topology,
is a metrizable Choquet simplex, and its extreme points are the ergodic measures. These form a $G_\delta$ subset of $\mathcal{P}_T(X)$, and
every $\mu\in\mathcal{P}_T(X)$ is the barycentre of exactly one probability measure on $\mathcal{P}_T(X)$ for which the set of the ergodic
measures has measure one.
:::

:::{prf:proof}
By {prf:ref}`thm-set-of-regular-invariant-measures` the set $K=\mathcal{P}_T(X)$ is a compact convex subset of the dual of $C(X,\mathbb{R})$
with the weak* topology. It is not empty ({prf:ref}`thm-krylov-bogolyubov`), and it is metrizable
({prf:ref}`thm-polish-space-of-measures`(2)). Its extreme points are the ergodic measures by
{prf:ref}`thm-ergodic-measures-are-extreme-points`, and they form a $G_\delta$ set $\mathcal{E}$ by {prf:ref}`prop-extreme-points-gdelta`.

Let $m$ be a Borel probability measure on $K$, and let $\mu$ be its barycentre ({prf:ref}`thm-barycentre`(1)). For $f\in C(X,\mathbb{R})$
the function $\nu\mapsto\int f\,d\nu$ on $K$ is continuous and affine, and so $\int f\,d\mu=\int\big(\int f\,d\nu\big)\,dm(\nu)$. This is
the integral of $f$ for the mixture $\int\nu\,dm(\nu)$ ({prf:ref}`thm-integrals-of-families-of-measures`(1)). Hence $\mu=\int\nu\,dm(\nu)$
({prf:ref}`thm-measures-determined-by-continuous-functions`(1)). The space $X$ is Polish, and the $\sigma$-algebra of $\mathcal{P}(X)$
consists of the Borel sets of the weak topology ({prf:ref}`thm-borel-sets-of-space-of-measures`). So by
{prf:ref}`thm-mixtures-of-ergodic-measures` every $\mu\in K$ is the barycentre of exactly one measure $m$ with $m(\mathcal{E})=1$. By
{prf:ref}`thm-choquet-representation` the measures with $m(\mathcal{E})=1$ are the maximal probability measures on $K$. So $K$ is a Choquet
simplex.
:::

The set of the ergodic measures need not be closed: a limit of ergodic measures need not be ergodic. This happens in the following example,
where the ergodic decomposition can be seen directly.

:::{prf:example} Rotations by varying angles
:label: ex-rotations-by-varying-angles

Let $\mathbb{T}=\mathbb{R}/\mathbb{Z}$, let $\lambda$ be the Haar measure on $\mathbb{T}$ with $\lambda(\mathbb{T})=1$, and let
$T\colon\mathbb{T}\times\mathbb{T}\to\mathbb{T}\times\mathbb{T}$ be the continuous map $T(r,u)=(r,u+r)$.

1. For every $r\in\mathbb{T}$ the measure $\delta_r\otimes\lambda$ is invariant under $T$. It is ergodic for $T$ if and only if the rotation
   $R_r$ of $\mathbb{T}$ by $r$ is irrational ({prf:ref}`def-circle-rotation`).
1. The set of the ergodic measures of $T$ is not closed in $\mathcal{P}_T(\mathbb{T}\times\mathbb{T})$ for the weak topology.
1. The measure $\lambda\otimes\lambda$ is invariant under $T$, and it is not ergodic. The map $(r,u)\mapsto\delta_r\otimes\lambda$ is a
   regular conditional probability of $\lambda\otimes\lambda$ given $\mathcal{I}_T$.
:::

:::{prf:proof}
(1) The rotation $R_r$, $u\mapsto u+r$, preserves $\lambda$. The map $\varphi(u)=(r,u)$ takes $\lambda$ to $\delta_r\otimes\lambda$, and
$\varphi\circ R_r=T\circ\varphi$. So $\delta_r\otimes\lambda$ is invariant ({prf:ref}`prop-images-of-invariant-measures`), and it is ergodic
if $R_r$ is ergodic for $\lambda$ ({prf:ref}`prop-factors-of-ergodic-maps`(1)). This is the case if $R_r$ is irrational
({prf:ref}`ex-eigenvalues-on-the-circle`(1)). Otherwise $r$ has finite order ({prf:ref}`prop-circle-torsion`(1)), $R_r$ is not ergodic
({prf:ref}`ex-ergodic-maps`(4)), and there is a Borel set $A$ with $R_r^{-1}(A)=A$ and $0<\lambda(A)<1$
({prf:ref}`thm-ergodicity-and-invariant-sets`(2)). The set $\{r\}\times A$ and its complement have positive measure for
$\delta_r\otimes\lambda$, and $T^{-1}(\{r\}\times A)=\{r\}\times A$. So $\delta_r\otimes\lambda$ is not ergodic.

(2) Let $r_j$ be the class of $\frac{\sqrt2}j$ for $j\geq1$. Then $\delta_{r_j}\otimes\lambda$ is ergodic. For a continuous function $f$ on
$\mathbb{T}\times\mathbb{T}$ we have

$$
\int f\,d(\delta_{r_j}\otimes\lambda)=\int f(r_j,u)\,d\lambda(u)\to\int f(0,u)\,d\lambda(u)=\int f\,d(\delta_0\otimes\lambda)
$$

by dominated convergence. So these measures converge weakly to $\delta_0\otimes\lambda$, which is not ergodic by (1).

(3) The measure is invariant by {prf:ref}`prop-skew-products`. The Borel sets of $\mathbb{T}\times\mathbb{T}$ are the members of the product
$\sigma$-algebra ({prf:ref}`prop-borel-sets-of-products`(2)). Let $\kappa(r,u)=\delta_r\otimes\lambda$. For a Borel set
$C\subseteq\mathbb{T}\times\mathbb{T}$ with the sections $C_r=\{u:(r,u)\in C\}$ we have $\kappa(r,u)(C)=\lambda(C_r)$. This is a measurable
function of $(r,u)$ ({prf:ref}`lem-measures-of-sections`), and it is constant on the orbits of $T$. So it is measurable for $\mathcal{I}_T$
({prf:ref}`prop-functions-measurable-for-invariant-sets`(2)). Let $G\in\mathcal{I}_T$. Then $R_r^{-1}(G_r)=G_r$ for every $r$, and so
$\lambda(G_r)\in\{0,1\}$ if $R_r$ is irrational, by the ergodicity of $R_r$. The classes $r$ of the rational numbers form a countable set,
which is a null set of $\lambda$. For all other $r$ we have $\lambda(G_r\cap C_r)=\lambda(G_r)\lambda(C_r)$. Hence

$$
\begin{aligned}
(\lambda\otimes\lambda)(G\cap C)&=\int\lambda(G_r\cap C_r)\,d\lambda(r)=\int\lambda(G_r)\lambda(C_r)\,d\lambda(r)\\
&=\int_G\kappa(r,u)(C)\,d(\lambda\otimes\lambda)(r,u) .
\end{aligned}
$$

So $\kappa(\cdot)(C)$ is the conditional expectation of $1_C$ given $\mathcal{I}_T$. The set $J\times\mathbb{T}$, where $J$ is the image of
$[0,\frac12)$, is in $\mathcal{I}_T$ and has the measure $\frac12$, and so $\lambda\otimes\lambda$ is not ergodic.
:::

By (1) the measure $\kappa(r,u)$ is ergodic for almost every $(r,u)$, as {prf:ref}`thm-ergodic-decomposition`(2) says, but not for every
$(r,u)$.

% history

Von Neumann decomposed a single invariant measure in 1932, for a flow on a complete separable metric space. If the measure is finite, the
flow, or an equivalent one, is decomposed into ergodic flows on disjoint sets $M(x)$ that depend on a real parameter $x$, and the measure is
the integral of probability measures on these sets (Satz 2, pp. 617–618 of {cite}`vonNeumann1932Operatorenmethode`). The paper adds that the
decomposition could be shown to be essentially unique, but it does not carry this out (p. 618 of {cite}`vonNeumann1932Operatorenmethode`).

Kryloff and Bogoliouboff considered all invariant measures of a flow on a compact metric space at the same time. Their note of 1936 calls
the extreme points of the set of the invariant normed measures transitive, and it announces the results (pp. 709–710 of
{cite}`KryloffBogoliouboff1936`). The proofs are in their memoir of 1937. A point is called quasi-regular there if the time averages of
every continuous function converge along its motion; the limits define an invariant measure that belongs to the point. The regular points,
for which this measure is transitive and gives positive measure to every neighbourhood of the point, form a set of measure one for every
normalised invariant measure (§ 2, Theorem VII, p. 101 of {cite}`KryloffBogoliouboff1937`). They fall into ergodic sets, the classes of the
points with the same measure. Each ergodic set carries exactly one normalised invariant measure, these measures are the transitive ones, and
every invariant measure is the integral of the measures that belong to the regular points (§ 2, Theorems IX, XI, XIII, and XIV, pp. 103–106
of {cite}`KryloffBogoliouboff1937`). This is the content of {prf:ref}`thm-simultaneous-ergodic-decomposition` for these flows.

A paper of Fomin of 1943 extends the theory to continuous flows on complete separable metric spaces. It proves that almost every point for
every invariant measure has a transitive limit measure, and that every invariant measure is the average of these (Theorems 8 to 10, pp.
105–106 of {cite}`Fomin1943`). It also states that the transitive measures are the extreme points, and compares this, for compact spaces,
with the theorem of Krein and Milman (pp. 107–108 of {cite}`Fomin1943`). Oxtoby's survey of 1952 treats homeomorphisms of compact metric
spaces and derives the theory from the representation of functionals by measures and the pointwise ergodic theorem ((2.1) to (2.8), pp.
118–120 of {cite}`Oxtoby1952`). The proof of {prf:ref}`thm-simultaneous-ergodic-decomposition` uses the same idea, with a compact topology
for which the map need not be continuous.

The measurable form came next. Blum and Hanson considered in 1960 a bijective map of a measurable space that is measurable in both
directions. They proved that the ergodic measures are the extreme points of the set of the invariant probability measures. If moreover every
invariant set that is a null set of all ergodic measures is a null set of all invariant ones, then every invariant probability measure is
the average of the ergodic ones for a unique probability measure on their set (Theorem 2, p. 1126, and Theorem 7, p. 1128 of
{cite}`BlumHanson1960`). A note of Varadarajan of 1962 announces the theorem for countable groups that act on a standard Borel space: one
map to the ergodic measures for all invariant probability measures, and the representation of each of these by exactly one measure on the
set of the ergodic ones (Theorems 2 to 4, pp. 347–348 of {cite}`Varadarajan1962`). Varadarajan's paper of 1963 considers a locally compact
group with a countable base that acts on a standard Borel space with an invariant probability measure. It has one decomposition map for all
invariant measures, with disjoint invariant Borel sets that carry the ergodic ones (p. 203 and Theorem 4.2, p. 208 of
{cite}`Varadarajan1963`), and the representation of every invariant measure by a unique measure on the set of the ergodic ones (Theorem 4.4,
p. 211 of {cite}`Varadarajan1963`). For the group of the integers these are the statements of
{prf:ref}`thm-simultaneous-ergodic-decomposition` and {prf:ref}`thm-mixtures-of-ergodic-measures` for a Borel isomorphism. According to this
paper, Farrell had reached results that are close to some of its own (pp. 191–192 of {cite}`Varadarajan1963`); Farrell's paper is of 1962
{cite:p}`Farrell1962`, and we have not seen it. Kallenberg credits to both of them the insight that the $\sigma$-algebra of the invariant
sets is the basis of the decomposition (p. 877 of {cite}`Kallenberg2021`), and proves it for measurable actions of $\mathbb{R}^d$
(Proposition 25.22 and Theorem 25.24, pp. 573–575 of {cite}`Kallenberg2021`). The ergodic decomposition for measurable maps that need not be
bijective is in the lecture notes of Hochman (Theorem 3.8.1, p. 29 of {cite}`Hochman2013`).

For a continuous map of a compact metrizable space the book of Walters shows that the ergodic measures are the extreme points of the set of
the invariant ones, and mentions the unique representation of {prf:ref}`cor-simplex-of-invariant-measures` as a consequence of Choquet's
theorem (Theorem 6.10 and Remark 2 after it, pp. 152–153 of {cite}`Walters1982`). It also has
{prf:ref}`thm-generic-points-of-ergodic-measures` for these maps (Theorem 6.14, p. 156 of {cite}`Walters1982`), and it shows that an
invariant measure which is a sum of multiples of point masses is a finite or countable convex combination of the measures of periodic orbits
(Theorem 6.16, pp. 157–158 of {cite}`Walters1982`). The book of Eisner, Farkas, Haase, and Nagel has the theorem on extreme points for
compact Hausdorff spaces, which is {prf:ref}`thm-existence-of-ergodic-measures`, with a proof by the Koopman operators (Proposition 10.4 and
(10.1), pp. 193–194 of {cite}`EisnerFarkasHaaseNagel2015`). Generic points of a continuous map of a compact metric space are defined in the
book of Furstenberg, with the theorem that almost every point is generic for an ergodic measure (Definition 3.4 and Proposition 3.7, p. 64
of {cite}`Furstenberg1981`).

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. The characterisation of the ergodic measures as extreme points, for
finite measures with a given total mass and for probability measures, is in `Mathlib/Dynamics/Ergodic/Extreme.lean` (by Yury Kudryashov).
The Dirac measure at a fixed point is treated in `TauCeti/Dynamics/Ergodic/InvariantProbabilities/Extreme.lean`, and the ergodic
decomposition of a single invariant measure in `TauCeti/Probability/Ergodic/Decomposition.lean` (both by the Tau Ceti contributors). There
the components are the values of Mathlib's kernel `condExpKernel` for the $\sigma$-algebra of the invariant sets. The existence of ergodic
measures, the measures of periodic orbits with more than one point, generic points, one decomposition for all invariant measures, the
representation by a unique measure on the set of the ergodic ones, and the simplex are not in these files.
