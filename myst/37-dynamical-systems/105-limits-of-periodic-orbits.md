(sec-limits-of-periodic-orbits)=
# Limits of periodic orbits and lower bounds for periods

If periodic points of a flow of the real line on a Hausdorff space converge to a point, and if positive periods of these points converge to
a real number, then the limit point is periodic, and the limit of the periods is one of its periods. If the periods tend to zero, then the
limit point is a rest point. So the positive periods of all points near a point that is not a rest point have a common positive lower bound.

For Lipschitz vector fields there is a lower bound that does not depend on the place. If a vector field on a Hilbert space is Lipschitz with
the constant $K>0$, then every positive period of an integral curve that is not constant is at least $\frac{2\pi}K$. For example, the field
$v(z)=iKz$ on the complex plane is Lipschitz with the constant $K$, and all its integral curves except the constant one have the minimal
period $\frac{2\pi}K$.

The minimal period can jump when periodic orbits converge, because nearby orbits may run several times along the limit orbit before they
close up. Let periodic points of a flow on a Hausdorff space converge to a point that is not a rest point. If their minimal periods converge
to a real number, then this number is a multiple of the minimal period of the limit point by a positive integer.

This page contains, as its main results, for flows on Hausdorff spaces the lower bound for the periods near a compact set without rest
points ({prf:ref}`thm-periods-near-compact-sets`) and the theorem that the minimal period is lower semicontinuous, if it is given the value
$\infty$ at the points that are not periodic, and that a finite limit of the minimal periods of periodic points that converge to a point
other than a rest point is a multiple of the minimal period of this point ({prf:ref}`thm-semicontinuity-of-the-minimal-period`); the theorem
that in a locally path-connected and semilocally simply connected space limits of contractible periodic orbits are contractible, if the
periods converge to a positive period of the limit point ({prf:ref}`thm-limits-of-contractible-periodic-orbits`); Yorke's theorem on the
periods of Lipschitz fields in inner product spaces ({prf:ref}`thm-yorke`) and the corresponding theorem with the constant $6$ in normed
spaces ({prf:ref}`thm-periods-in-normed-spaces`); and the theorem that for a smooth vector field on a manifold and a compact set there is a
number $T_0>0$ such that the integral curves through the set with a positive period of at most $T_0$ are constant
({prf:ref}`thm-short-periods-on-manifolds`).

It also contains the theorems on limits of periodic points in Hausdorff spaces, for periods that converge to a real number
({prf:ref}`thm-limits-of-periodic-points`) and for positive periods that converge to zero
({prf:ref}`thm-limits-of-points-with-short-periods`); the lower bound for the periods near a point of a Hausdorff space that is not a rest
point ({prf:ref}`thm-periods-near-a-moving-point`) and the lemma that leads from points to compact sets
({prf:ref}`lem-lower-bounds-on-compact-sets`); a criterion for rest points in compact Hausdorff spaces, by which every flow on a closed disc
of the plane has one ({prf:ref}`cor-rest-points-from-fixed-points-of-time-maps`); a flow on a compact $T_1$ space, which shows that the
Hausdorff axiom is needed in these statements on flows ({prf:ref}`ex-short-periods-in-a-compact-t1-space`); semilocally simply connected
spaces ({prf:ref}`def-semilocally-simply-connected-space`) and the homotopy of nearby loops
({prf:ref}`prop-nearby-loops-are-freely-homotopic`); a lemma on curves in an inner product space whose directions vary little
({prf:ref}`lem-directions-in-a-half-space`); an integral inequality for periodic curves in normed spaces
({prf:ref}`prop-mean-distances-on-a-periodic-curve`); the periods of the flow of a Lipschitz field
({prf:ref}`cor-periods-of-lipschitz-flows`); and examples, which show that the constant $6$ is attained
({prf:ref}`ex-optimal-constant-in-normed-spaces`) and how periods behave near a limit ({prf:ref}`ex-periods-of-nearby-orbits`).

**Conventions.** Flows are flows of $\mathbb{R}$ unless the times are named, as on [](#sec-periodic-orbits-of-flows). Periods, periodic
points, the minimal period $p_\varphi(x)$, and periodic orbits are those of {prf:ref}`def-periods-of-a-flow`. In particular a rest point is
periodic and has the minimal period $0$. Limits of a family $(x_i)_{i\in I}$ along a filter on $I$ are those of
{prf:ref}`def-filter-convergence`. For the filter of the subsets of $\mathbb{N}$ with a finite complement they are the limits of sequences.
The projection $\pi_p\colon\mathbb{R}\to\mathbb{T}_p=\mathbb{R}/p\mathbb{Z}$ is that of {prf:ref}`def-circle-group`. The derivative of a
curve on an interval $[a,b]$ is one-sided at the end points. Compact spaces need not be Hausdorff spaces.

(sec-lp-limits)=
## Limits of periodic points

The condition $\varphi_t(x)=x$ passes to limits of the time $t$ and of the point $x$, because the flow is continuous and limits in a
Hausdorff space are unique.

:::{prf:theorem} Limits of periodic points
:label: thm-limits-of-periodic-points

Let $\varphi$ be a flow of $\mathbb{R}$ on a Hausdorff space $X$, let $\mathcal{F}$ be a proper filter on a set $I$, and let
$(x_i)_{i\in I}$ be a family of points of $X$ and $(T_i)_{i\in I}$ a family of real numbers with $x_i\to x\in X$ and $T_i\to T\in\mathbb{R}$
along $\mathcal{F}$. If the set of the $i\in I$ with $\varphi_{T_i}(x_i)=x_i$ belongs to $\mathcal{F}$, then $\varphi_T(x)=x$.
:::

:::{prf:proof}
Since $\varphi$ is continuous at $(T,x)$, we have $\varphi_{T_i}(x_i)\to\varphi_T(x)$ along $\mathcal{F}$. On a set of $\mathcal{F}$ the
family $\varphi_{T_i}(x_i)$ is equal to the family $x_i$, which converges to $x$. So $\varphi_T(x)=x$ ({prf:ref}`prop-unique-limits`(1)).
:::

In other words, the set of the pairs $(t,x)$ with $\varphi_t(x)=x$ is closed in $\mathbb{R}\times X$. For a flow of any topological monoid
$T$ on a Hausdorff space this set is closed in $T\times X$, because it is the set on which two continuous maps to $X$ agree
({prf:ref}`prop-coincidence-set`(1)).

A point that is not a rest point is moved by some time map $\varphi_s$, and at all times near $s$ all points near it are moved as well. A
point with a very short period has multiples of this period near $s$. So the periods near the given point cannot be arbitrarily short.

:::{prf:theorem} Periods near a point that is not a rest point
:label: thm-periods-near-a-moving-point

Let $\varphi$ be a flow of $\mathbb{R}$ on a Hausdorff space $X$, and let $x\in X$ be a point that is not a rest point. Then there are a
neighbourhood $U$ of $x$ and a number $\varepsilon>0$ such that every positive period of every point of $U$ is at least $\varepsilon$.
:::

:::{prf:proof}
There is $s\in\mathbb{R}$ with $\varphi_s(x)\neq x$. The set of the pairs $(t,y)$ with $\varphi_t(y)\neq y$ is open in $\mathbb{R}\times X$
({prf:ref}`prop-coincidence-set`(1)). So there are a neighbourhood $U$ of $x$ and $\varepsilon>0$ with $\varphi_t(y)\neq y$ for all $y\in U$
and all $t$ with $|t-s|<\varepsilon$. Suppose that a point $y\in U$ has a period $T$ with $0<T<\varepsilon$. Let $n$ be the greatest integer
with $nT\leq s$. Then $nT$ is a period of $y$ ({prf:ref}`prop-group-of-periods`(1)), and $|nT-s|<T<\varepsilon$. This is a contradiction.
:::

A positive lower bound near every point of a compact set gives one for the whole set. The next lemma says this for arbitrary sets of
positive numbers.

:::{prf:lemma} Lower bounds on compact sets
:label: lem-lower-bounds-on-compact-sets

Let $X$ be a topological space, let $K\subseteq X$ be compact, and for every $y\in X$ let $P(y)$ be a set of positive real numbers. Suppose
that every $x\in K$ has a neighbourhood $U_x$ for which there is $\varepsilon_x>0$ with $P(y)\subseteq[\varepsilon_x,\infty)$ for all
$y\in U_x$. Then there are an open set $V\supseteq K$ and $\varepsilon>0$ with $P(y)\subseteq[\varepsilon,\infty)$ for all $y\in V$.
:::

:::{prf:proof}
We may assume that the sets $U_x$ are open. Finitely many of them, say $U_{x_1},\dots,U_{x_n}$, cover $K$. Let $V$ be their union, and let
$\varepsilon$ be the least of the numbers $1,\varepsilon_{x_1},\dots,\varepsilon_{x_n}$.
:::

:::{prf:theorem} Periods near a compact set without rest points
:label: thm-periods-near-compact-sets

Let $\varphi$ be a flow of $\mathbb{R}$ on a Hausdorff space $X$, and let $K\subseteq X$ be a compact set that contains no rest point.

1. There are an open set $V\supseteq K$ and $\varepsilon>0$ such that every positive period of every point of $V$ is at least $\varepsilon$.
1. There is $\varepsilon>0$ such that every closed orbit of $\varphi$ whose support meets $K$ has a period of at least $\varepsilon$. In
   particular, if $X$ is compact and $\varphi$ has no rest points, then the periods of all closed orbits of $\varphi$ have a positive lower
   bound.
:::

:::{prf:proof}
(1) Let $P(y)$ be the set of the positive periods of $y$. By {prf:ref}`thm-periods-near-a-moving-point` the hypothesis of
{prf:ref}`lem-lower-bounds-on-compact-sets` holds.

(2) The period of a closed orbit is a positive period of every point of its support. So (1) gives the first claim, and the second one is the
case $K=X$.
:::

So points with arbitrarily short positive periods cannot come arbitrarily close to a point that is not a rest point. For limits along a
filter this is the next theorem.

:::{prf:theorem} Limits of points with short periods
:label: thm-limits-of-points-with-short-periods

Let $\varphi$ be a flow of $\mathbb{R}$ on a Hausdorff space $X$, let $\mathcal{F}$ be a proper filter on a set $I$, and let
$(x_i)_{i\in I}$ be a family of points of $X$ with $x_i\to x\in X$ along $\mathcal{F}$. Let $(T_i)_{i\in I}$ be a family of real numbers
with $T_i\to0$ along $\mathcal{F}$. If the set of the $i\in I$ for which $T_i>0$ and $\varphi_{T_i}(x_i)=x_i$ belongs to $\mathcal{F}$, then
$x$ is a rest point.
:::

:::{prf:proof}
Suppose that $x$ is not a rest point, and let $U$ and $\varepsilon$ be as in {prf:ref}`thm-periods-near-a-moving-point`. The set of the
$i\in I$ with $x_i\in U$ and $T_i<\varepsilon$ belongs to $\mathcal{F}$. It meets the set of the $i$ for which $T_i$ is a positive period of
$x_i$. This contradicts the choice of $\varepsilon$.
:::

So a flow on a compact Hausdorff space has a rest point if time maps for arbitrarily short positive times have fixed points. This also holds
for semiflows.

:::{prf:corollary} Rest points from fixed points of the time maps
:label: cor-rest-points-from-fixed-points-of-time-maps

Let $\varphi$ be a flow of $\mathbb{R}$ or a semiflow on a compact Hausdorff space $X$. Suppose that for every $\varepsilon>0$ there is a
time $t$ with $0<t<\varepsilon$ for which the map $\varphi_t$ has a fixed point. Then $\varphi$ has a rest point. In particular every flow
of $\mathbb{R}$ and every semiflow on the closed unit disc of the plane has a rest point.
:::

:::{prf:proof}
For $n\geq1$ let $0<t_n<\frac1n$ and $\varphi_{t_n}(x_n)=x_n$. The sequence $(x_n)$ has a cluster point $x\in X$
({prf:ref}`prop-compact-cluster-points`(1)). Let $t\geq0$, and let $m_n$ be the greatest integer with $m_nt_n\leq t$. Then
$\varphi_{m_nt_n}(x_n)=(\varphi_{t_n})^{m_n}(x_n)=x_n$ and $m_nt_n\to t$. So $(t,x)$ is a cluster point of the sequence of the pairs
$(m_nt_n,x_n)$, which belong to the closed set of the pairs $(s,y)\in[0,\infty)\times X$ with $\varphi_s(y)=y$
({prf:ref}`prop-coincidence-set`(1)). Hence $\varphi_t(x)=x$. For a flow of $\mathbb{R}$ this also holds for $t<0$
({prf:ref}`prop-flow-orbits`(3)). Every continuous map of the closed unit disc into itself has a fixed point by {prf:ref}`thm-brouwer-disc`.
:::

(sec-lp-semicontinuity)=
## Semicontinuity of the minimal period

When the minimal periods of different points are compared, a point that is not periodic should count as a point with the minimal period
$\infty$, and not $0$. With this change the minimal period can only jump down at a limit.

:::{prf:theorem} Semicontinuity of the minimal period
:label: thm-semicontinuity-of-the-minimal-period

Let $\varphi$ be a flow of $\mathbb{R}$ on a Hausdorff space $X$. For $x\in X$ let $r(x)=p_\varphi(x)$ if $x$ is periodic, and $r(x)=\infty$
otherwise.

1. The function $r\colon X\to[0,\infty]$ is lower semicontinuous. So for every $c\geq0$ the set of the periodic points $x$ with
   $p_\varphi(x)\leq c$ is closed.
1. Let $\mathcal{F}$ be a proper filter on a set $I$, and let $(x_i)_{i\in I}$ be a family of periodic points that are not rest points, with
   $x_i\to x\in X$ and $p_\varphi(x_i)\to T\in\mathbb{R}$ along $\mathcal{F}$. If $x$ is not a rest point, then $T=m\,p_\varphi(x)$ with an
   integer $m\geq1$.
:::

:::{prf:proof}
(1) Let $c\geq0$, and let $x$ belong to the closure of the set $R=\{y\in X:r(y)\leq c\}$. We show that $r(x)\leq c$. This is clear if $x$ is
a rest point. Otherwise let $U$ and $\varepsilon$ be as in {prf:ref}`thm-periods-near-a-moving-point`. Every $y\in R\cap U$ has positive
periods, which are at least $\varepsilon$. So $r(y)=p_\varphi(y)\geq\varepsilon$ is a period of $y$ by
{prf:ref}`thm-minimal-period-of-a-flow`. Hence $R\cap U$ is contained in the set $A$ of the points $y$ that have a period in
$[\varepsilon,c]$. The set $A$ is the projection to $X$ of a closed subset of $[\varepsilon,c]\times X$
({prf:ref}`prop-coincidence-set`(1)), and so it is closed ({prf:ref}`thm-closed-projection`). Since $x$ belongs to the closure of $R\cap U$,
it belongs to $A$, and $r(x)\leq c$. So the sets $\{r\leq c\}$ are closed, and $r$ is lower semicontinuous
({prf:ref}`prop-semicontinuity-criteria`(1)).

(2) The numbers $p_\varphi(x_i)$ are positive periods of the points $x_i$ ({prf:ref}`thm-minimal-period-of-a-flow`). So $T\geq0$, and $T$ is
a period of $x$ by {prf:ref}`thm-limits-of-periodic-points`. If $T=0$, then $x$ is a rest point by
{prf:ref}`thm-limits-of-points-with-short-periods`. So $T>0$, and $T$ is a multiple of $p_\varphi(x)$ by
{prf:ref}`thm-minimal-period-of-a-flow`(1).
:::

Every integer $m\geq1$ occurs in (2), and $r$ need not be continuous ({prf:ref}`ex-periods-of-nearby-orbits`(2)).

In the statements on flows of this and of the preceding subsection the Hausdorff axiom cannot be weakened to the $T_1$ axiom, not even for
compact spaces. This is shown by a flow on circles that become shorter and shorter, and that converge to each point of a longer circle.

:::{prf:example} Short periods in a compact $T_1$ space
:label: ex-short-periods-in-a-compact-t1-space

Let $X$ be the disjoint union of the circle $C=\mathbb{T}_1$ and of the circles $C_n=\mathbb{T}_{1/n}$ with $n\geq1$. Let a set
$U\subseteq X$ be open if $U\cap C$ is open in $C$, if $U\cap C_n$ is open in $C_n$ for all $n\geq1$, and if $C_n\subseteq U$ for all but
finitely many $n$ in the case that $U\cap C$ is not empty. For $t\in\mathbb{R}$ let $\varphi_t\colon X\to X$ be the map with
$\varphi_t(\theta)=\theta+\pi_1(t)$ for $\theta\in C$ and $\varphi_t(\theta)=\theta+\pi_{1/n}(t)$ for $\theta\in C_n$.

1. These open sets form a topology on $X$, and $X$ is a compact $T_1$ space. The maps $\varphi_t$ form a flow $\varphi$ of $\mathbb{R}$ on
   $X$.
1. The points of $C$ have the minimal period $1$, and the points of $C_n$ have the minimal period $\frac1n$. So $\varphi$ has no rest
   points. If $c_n\in C_n$ for all $n\geq1$, then the sequence $(c_n)$ converges to every point of $C$.
1. In {prf:ref}`thm-limits-of-periodic-points`, {prf:ref}`thm-periods-near-a-moving-point`, and
   {prf:ref}`thm-limits-of-points-with-short-periods`, in {prf:ref}`cor-rest-points-from-fixed-points-of-time-maps`, and in both items of
   {prf:ref}`thm-periods-near-compact-sets` and {prf:ref}`thm-semicontinuity-of-the-minimal-period` the Hausdorff axiom cannot be weakened
   to the $T_1$ axiom: for $\varphi$ the conclusions are false.
:::

:::{prf:proof}
(1) If the union of a family of open sets meets $C$, then one of the sets does, and so the union contains all but finitely many of the
circles $C_n$. If the intersection of two open sets meets $C$, then both sets do, and each of them contains all but finitely many of the
circles $C_n$. So we have a topology. The complement of a point is open, because points are closed in the circles. So $X$ is a $T_1$ space
({prf:ref}`thm-t1-criteria`). Let an open cover of $X$ be given. Finitely many of its sets cover the circle $C$, which is compact
({prf:ref}`thm-circle-topology`(2)), and they contain all but finitely many of the circles $C_n$. Each of the remaining circles is compact
as well. So finitely many sets of the cover cover $X$.

The equations $\varphi_0=\mathrm{id}$ and $\varphi_{s+t}=\varphi_s\circ\varphi_t$ are clear. We show that $(t,y)\mapsto\varphi_t(y)$ is
continuous. The set $C_n$ is open in $X$, its subspace topology is that of the circle $\mathbb{T}_{1/n}$, and
$(t,\theta)\mapsto\theta+\pi_{1/n}(t)$ is continuous on $\mathbb{R}\times C_n$. Now let $t\in\mathbb{R}$ and $\theta\in C$, and let $W$ be
an open set that contains $\varphi_t(\theta)$. There are $\delta>0$ and a finite set $F$ of integers such that $W$ contains the arc
$\theta+\pi_1((t-\delta,t+\delta))$ and the circles $C_n$ with $n\notin F$. Let $V$ be the union of the arc
$\theta+\pi_1((-\frac\delta2,\frac\delta2))$ and of these circles $C_n$. This is an open set that contains $\theta$. For
$|t'-t|<\frac\delta2$ the map $\varphi_{t'}$ takes the smaller arc into the larger one, and each circle $C_n$ into itself. So
$\varphi_{t'}(V)\subseteq W$.

(2) For $q>0$ and $\theta\in\mathbb{T}_q$ we have $\theta+\pi_q(t)=\theta$ if and only if $t\in q\mathbb{Z}$. An open set that contains a
point of $C$ contains all but finitely many of the points $c_n$.

(3) Let $\theta\in C$, and let $c_n\in C_n$ for all $n\geq1$. By (2) we have $c_n\to\theta$, the point $\theta$ is not a rest point, its
periods are the integers, and the periods of $c_n$ are the integral multiples of $\frac1n$.

The numbers $T_n=\frac1n\lfloor\frac n2\rfloor$ are periods of the points $c_n$ and converge to $\frac12$, which is not a period of
$\theta$. So the conclusion of {prf:ref}`thm-limits-of-periodic-points` is false. The numbers $\frac1n$ are positive periods of the points
$c_n$ and converge to $0$, but $\theta$ is not a rest point. So the conclusion of {prf:ref}`thm-limits-of-points-with-short-periods` is
false, and there is no positive lower bound for the positive periods of the points of a neighbourhood of $\theta$. This is the opposite of
the conclusion of {prf:ref}`thm-periods-near-a-moving-point`, and of that of {prf:ref}`thm-periods-near-compact-sets`(1) for $K=\{\theta\}$.
The pairs $(C_n,\frac1n)$ are closed orbits ({prf:ref}`def-closed-orbit-of-a-flow`). So the conclusion of
{prf:ref}`thm-periods-near-compact-sets`(2) is false for $K=X$. The map $\varphi_{1/n}$ has the fixed point $c_n$, but $\varphi$ has no rest
point, in contrast to {prf:ref}`cor-rest-points-from-fixed-points-of-time-maps`.

The function $r$ of {prf:ref}`thm-semicontinuity-of-the-minimal-period` has the values $r(c_n)=\frac1n$ and $r(\theta)=1$. So $\theta$
belongs to the closure of the set $\{r\leq\frac12\}$, but not to this set, and $r$ is not lower semicontinuous
({prf:ref}`prop-semicontinuity-criteria`(1)). The minimal periods of the points $c_n$ converge to $0$, which is not the product of
$p_\varphi(\theta)=1$ and an integer $m\geq1$. So item (2) of the theorem is false as well.
:::

(sec-lp-contractible)=
## Limits of contractible periodic orbits

A periodic orbit is contractible if the map of the circle that runs through it is null-homotopic. This property passes to the limit if loops
that are close to each other are freely homotopic. They are so in locally path-connected spaces in which all sufficiently small loops can be
contracted.

:::{prf:definition} Semilocally simply connected space
:label: def-semilocally-simply-connected-space

A topological space $X$ is *semilocally simply connected* if every point $x\in X$ has a neighbourhood $U$ such that every loop at $x$ whose
image is contained in $U$ is homotopic in $X$ to the constant path at $x$.
:::

The homotopy may leave the neighbourhood $U$.

:::{prf:proposition} Nearby loops are freely homotopic
:label: prop-nearby-loops-are-freely-homotopic

Let $X$ be a topological space that is locally path-connected and semilocally simply connected.

1. Every loop $c\colon[0,1]\to X$ has a neighbourhood $N$ in $C_c([0,1],X)$ such that every loop in $N$ is freely homotopic to $c$ in $X$.
1. Let $\varphi$ be a flow of $\mathbb{R}$ on $X$, let $\mathcal{F}$ be a proper filter on a set $I$, and let $x_i\to x\in X$ and
   $T_i\to T\in\mathbb{R}$ along $\mathcal{F}$. Suppose that $\varphi_T(x)=x$, and that $\varphi_{T_i}(x_i)=x_i$ for all $i$ in a set of
   $\mathcal{F}$. Then the loops $s\mapsto\varphi_{sT_i}(x_i)$ and $s\mapsto\varphi_{sT}(x)$ are freely homotopic in $X$ for all $i$ in a
   set of $\mathcal{F}$.
:::

:::{prf:proof}
We write $[\alpha]$ for the class of a path $\alpha$ under homotopies of paths, $\overline\alpha$ for the reverse path, and
$[\alpha][\beta]$ for the class of the concatenation $\alpha\cdot\beta$. By {prf:ref}`prop-path-homotopy-operations` and
{prf:ref}`prop-path-homotopy-laws` this product is well defined and associative, and $[\overline\alpha]$ is inverse to $[\alpha]$.

(1) *Small sets.* Let $y\in X$, and let $U$ be a neighbourhood of $y$ as in {prf:ref}`def-semilocally-simply-connected-space`. There is a
path-connected open set $W$ with $y\in W\subseteq U$ ({prf:ref}`prop-locally-path-connected-criteria`). Every loop $\delta$ in $W$, at any
point $w\in W$, is homotopic in $X$ to a constant path. Indeed, let $\beta$ be a path in $W$ from $y$ to $w$. Then
$[\beta][\delta][\overline\beta]$ is the class of a loop at $y$ in $W$, and so it is the class of the constant path. Hence $[\delta]$ is the
class of a constant path as well. It follows that two paths in $W$ with the same end points are homotopic in $X$.

*The neighbourhood.* The inverse images under $c$ of such sets $W$ form an open cover of $[0,1]$. So there are numbers
$0=t_0<t_1<\dots<t_n=1$ and sets $W_1,\dots,W_n$ of this kind with $c([t_{k-1},t_k])\subseteq W_k$ for $1\leq k\leq n$
({prf:ref}`thm-lebesgue-number`). For $0<k<n$ let $V_k\subseteq W_k\cap W_{k+1}$ be a path-connected open set with $c(t_k)\in V_k$. Let
$V_0=V_n\subseteq W_1\cap W_n$ be a path-connected open set with $c(0)=c(1)\in V_0$. Let $N$ be the set of the maps $d\in C([0,1],X)$ with
$d([t_{k-1},t_k])\subseteq W_k$ for $1\leq k\leq n$ and $d(t_k)\in V_k$ for $0\leq k\leq n$. It is open and contains $c$.

*The homotopy.* Let $d\in N$ be a loop. For $0\leq k\leq n$ choose a path $\alpha_k$ in $V_k$ from $c(t_k)$ to $d(t_k)$, with
$\alpha_n=\alpha_0$. For $1\leq k\leq n$ let $c_k$ and $d_k$ be the paths $s\mapsto c(t_{k-1}+s(t_k-t_{k-1}))$ and
$s\mapsto d(t_{k-1}+s(t_k-t_{k-1}))$. The paths $c_k\cdot\alpha_k$ and $\alpha_{k-1}\cdot d_k$ lie in $W_k$ and have the same end points. So
$[c_k]=[\alpha_{k-1}][d_k][\overline{\alpha_k}]$. Since $[c]=[c_1]\cdots[c_n]$ and $[d]=[d_1]\cdots[d_n]$
({prf:ref}`prop-path-homotopy-operations`(4)), we obtain $[c]=[\alpha_0][d][\overline{\alpha_0}]$.

For $t\in[0,1]$ let $\alpha^t$ be the path $s\mapsto\alpha_0(t+(1-t)s)$ from $\alpha_0(t)$ to $d(0)$. The loops
$(\alpha^t\cdot d)\cdot\overline{\alpha^t}$ form a free homotopy from $(\alpha_0\cdot d)\cdot\overline{\alpha_0}$ to a loop that is
homotopic to $d$ as a path. So $c$ is freely homotopic to $d$.

(2) The map $\mathbb{R}\times X\to C_c([0,1],X)$ that sends $(S,y)$ to $s\mapsto\varphi_{sS}(y)$ is continuous
({prf:ref}`thm-compact-open-curry`(1)). So the maps $s\mapsto\varphi_{sT_i}(x_i)$ converge along $\mathcal{F}$ to the loop
$s\mapsto\varphi_{sT}(x)$, and they are loops for all $i$ in a set of $\mathcal{F}$. Now apply (1).
:::

So in a space of this kind a limit of loops that can be contracted can be contracted as well. For periodic orbits this gives the next
theorem.

:::{prf:theorem} Limits of contractible periodic orbits
:label: thm-limits-of-contractible-periodic-orbits

Let $\varphi$ be a flow of $\mathbb{R}$ on a topological space $X$. For $y\in X$ and $S>0$ with $\varphi_S(y)=y$ let
$c_{S,y}\colon\mathbb{T}_S\to X$ be the continuous map with $c_{S,y}(\pi_S(t))=\varphi_t(y)$ for all $t\in\mathbb{R}$
({prf:ref}`prop-periodic-maps`(1)). Let $\mathcal{F}$ be a proper filter on a set $I$, and let $x_i\to x\in X$ and $T_i\to T>0$ along
$\mathcal{F}$, with $\varphi_T(x)=x$. Suppose that $T_i>0$ and $\varphi_{T_i}(x_i)=x_i$ for all $i$ in a set of $\mathcal{F}$.

1. Let $X$ be locally path-connected and semilocally simply connected, and let $j\colon X\to Y$ be a continuous map to a topological space.
   If $j\circ c_{T_i,x_i}$ is null-homotopic for all $i$ in a set of $\mathcal{F}$, then $j\circ c_{T,x}$ is null-homotopic.
1. Let $X$ be strongly locally contractible, let $U\subseteq X$ be an open invariant set, and let $U\subseteq W\subseteq X$. Let $x\in U$,
   and let $x_i\in U$ for all $i$ in a set of $\mathcal{F}$. If $c_{T_i,x_i}$ is null-homotopic as a map to $W$ for all $i$ in a set of
   $\mathcal{F}$, then $c_{T,x}$ is null-homotopic as a map to $W$.
:::

:::{prf:proof}
Let $S>0$, and let $q\colon[0,1]\to\mathbb{T}_S$ be the map $q(s)=\pi_S(sS)$. It is a quotient map that identifies $0$ and $1$ and no other
points ({prf:ref}`thm-circle-topology`(4)), and so $q\times\mathrm{id}_{[0,1]}$ is a quotient map as well
({prf:ref}`thm-quotient-map-product`(1)). Hence the homotopies between two continuous maps $f,g\colon\mathbb{T}_S\to Z$ correspond to the
free homotopies between the loops $f\circ q$ and $g\circ q$. In particular $f$ is null-homotopic if and only if $f\circ q$ is freely
homotopic to a constant loop.

(1) The loops that belong in this way to $c_{T_i,x_i}$ and $c_{T,x}$ are $s\mapsto\varphi_{sT_i}(x_i)$ and $s\mapsto\varphi_{sT}(x)$. Since
$\mathcal{F}$ is proper, there is an index $i$ for which they are freely homotopic in $X$
({prf:ref}`prop-nearby-loops-are-freely-homotopic`(2)) and $j\circ c_{T_i,x_i}$ is null-homotopic. After composition with $j$ the loop of
$c_{T,x}$ is freely homotopic to the loop of $c_{T_i,x_i}$, and so to a constant loop.

(2) The open subspace $U$ is strongly locally contractible, and hence locally path-connected ({prf:ref}`prop-locally-contractible-spaces`(1)
and (2)). Every point of $U$ has a contractible neighbourhood in $U$, and a loop in it is homotopic there to a constant path, because
contractible spaces are simply connected ({prf:ref}`prop-simply-connected-permanence`(2) and
{prf:ref}`thm-simply-connected-characterisations`). So $U$ is semilocally simply connected. We replace the points $x_i\notin U$ by $x$, and
apply (1) to the restriction of $\varphi$ to $U$ and to the inclusion $U\to W$.
:::

In (2) the flow need not map $W$ into itself. Every smooth manifold is strongly locally contractible, because every point has arbitrarily
small neighbourhoods that are homeomorphic to a ball.

It is enough in (2) that $X$ is locally contractible. Then the open subspace $U$ is locally contractible, and hence locally path-connected
({prf:ref}`prop-locally-contractible-spaces`(1) and (2)). Every $y\in U$ has a neighbourhood $V\subseteq U$ for which the inclusion $V\to U$
is null-homotopic. This inclusion induces the trivial homomorphism $\pi_1(V,y)\to\pi_1(U,y)$ ({prf:ref}`thm-fundamental-group-homotopy`(1)),
and so every loop at $y$ in $V$ is homotopic in $U$ to the constant path. So $U$ is semilocally simply connected, and the rest of the proof
does not change.

In (1), and in {prf:ref}`prop-nearby-loops-are-freely-homotopic`, the assumption that $X$ is locally path-connected cannot be left out. For
example, let $X\subseteq\mathbb{C}\times\mathbb{R}$ be the union of the circle $\{|z|=1\}\times\{0\}$ and of the discs
$\{|z|\leq1\}\times\{\frac1n\}$ with $n\geq1$, and let $\varphi_t(z,s)=(e^{it}z,s)$. The second coordinate of a path in $X$ is constant,
because it has its values in the set $\{0,1,\frac12,\frac13,\dots\}$, which contains no interval with more than one point. So a path that
begins in the circle stays in the circle, and a path that begins in one of the discs stays in this disc. Hence $X$ is semilocally simply
connected: small arcs of the circle and the discs can be contracted. The points $x_n=(1,\frac1n)$ converge to $x=(1,0)$, and $2\pi$ is a
period of all these points. The map $c_{2\pi,x_n}$ is null-homotopic, since the disc is convex. But $c_{2\pi,x}$ is not null-homotopic. In a
homotopy from $c_{2\pi,x}$ to a constant map all points would move along paths that begin in the circle, and so they would stay there. But
the loop $s\mapsto e^{2\pi is}$ has the winding number $1$ about $0$, and it is not freely homotopic to a constant loop in
$\mathbb{C}\setminus\{0\}$ ({prf:ref}`prop-winding-number-properties`(1) and (3)).

(sec-lp-inner-product-spaces)=
## Lipschitz fields in inner product spaces

Let $x'(t)=v(x(t))$ with a map $v$ that is Lipschitz with the constant $K$. If $x$ moves by a short distance, then its velocity changes by
at most $K$ times this distance. So the direction of the velocity turns at most with the angular velocity $K$. But the direction of the
velocity of a closed curve has to turn by at least $2\pi$ in all, since otherwise all velocities lie in an open half-space, and the curve
cannot return to its starting point. The next lemma provides this half-space. The angle $\angle(u,w)\in[0,\pi]$ of two vectors $u,w\neq0$ of
a real inner product space is that of {prf:ref}`def-euclidean-angle`.

:::{prf:lemma} Directions in an open half-space
:label: lem-directions-in-a-half-space

Let $V$ be a real inner product space, let $a<b$ and $\kappa\geq0$ be real numbers with $\kappa(b-a)<2\pi$, and let
$u\colon[a,b]\to V\setminus\{0\}$ be a map with

$$
\angle(u(s),u(t))\leq\kappa|s-t|\quad\text{for all }s,t\in[a,b],\qquad\text{and}\qquad\angle(u(a),u(b))=0 .
$$

Then there is a vector $e\in V$ with $\langle u(t),e\rangle>0$ for all $t\in[a,b]$.
:::

:::{prf:proof}
Let $m=\frac{a+b}2$, and let $e=e_1+e_2$ with the unit vectors $e_1=\frac{u(a)}{\|u(a)\|}=\frac{u(b)}{\|u(b)\|}$ and
$e_2=\frac{u(m)}{\|u(m)\|}$ ({prf:ref}`prop-euclidean-angle-properties`(3)). Let $t\in[a,b]$, let $\alpha=\angle(u(t),e_1)$ and
$\beta=\angle(u(t),e_2)$, and let $a'=a$ if $t\leq m$ and $a'=b$ if $t>m$. Then $\alpha\leq\kappa|t-a'|$ and $\beta\leq\kappa|t-m|$, and so
$\alpha+\beta\leq\kappa|m-a'|=\frac12\kappa(b-a)<\pi$. Hence

$$
\langle u(t),e\rangle=\|u(t)\|(\cos\alpha+\cos\beta)=2\|u(t)\|\cos\frac{\alpha+\beta}2\cos\frac{\alpha-\beta}2>0,
$$

because $\frac{\alpha+\beta}2$ and $\frac{|\alpha-\beta|}2$ are less than $\frac\pi2$.
:::

:::{prf:theorem} Yorke's theorem
:label: thm-yorke

Let $V$ be a real inner product space, let $a<b$ and $K\geq0$ be real numbers, and let $x\colon[a,b]\to V$ be a differentiable curve with
$x(a)=x(b)$ and $x'(t)=v(x(t))$ for all $t\in[a,b]$, where $v\colon x([a,b])\to V$ is a map that is Lipschitz with the constant $K$. If $x$
is not constant, then

$$
K\,(b-a)\geq2\pi .
$$
:::

:::{prf:proof}
Let $x$ be not constant. We have $\|x'(s)-x'(t)\|\leq K\|x(s)-x(t)\|$ for all $s,t\in[a,b]$. In particular $x'$ is continuous.

*The velocity does not vanish.* Suppose that $x'(t_0)=0$ for some $t_0\in[a,b]$. Then $\|x'(t)\|\leq K\|x(t)-x(t_0)\|$ for all $t$.
Grönwall's inequality ({prf:ref}`thm-gronwall`), applied to $x-x(t_0)$ on $[t_0,b]$ and to $t\mapsto x(-t)-x(t_0)$ on $[-t_0,-a]$, gives
$x(t)=x(t_0)$ for all $t$. This is excluded.

*The direction turns slowly.* Let $\kappa>K$ and $s\in[a,b]$. For $w\neq0$ and $u\neq0$ the number $\|u\|\sin\angle(u,w)$ is the distance
from $u$ to the line $\mathbb{R}w$, since its square is $\|u\|^2-\frac{\langle u,w\rangle^2}{\|w\|^2}$
({prf:ref}`prop-euclidean-angle-properties`(2)). So it is at most $\|u-w\|$, and

$$
\|x'(s)\|\sin\angle(x'(s),x'(t))\leq\|x'(s)-x'(t)\|\leq K\|x(s)-x(t)\|
$$

for all $t\in[a,b]$. As $t\to s$, the angle $\angle(x'(s),x'(t))$ tends to $0$, because $x'$ is continuous and does not vanish, and
$\frac{\|x(s)-x(t)\|}{|s-t|}$ tends to $\|x'(s)\|>0$. Moreover $\frac{\sin\vartheta}\vartheta$ tends to $1$ as $\vartheta\to0$. Since
$\kappa>K$, there is $\delta>0$ with $\angle(x'(s),x'(t))\leq\kappa|s-t|$ for all $t\in[a,b]$ with $|s-t|<\delta$.

We claim that $\angle(x'(s),x'(t))\leq\kappa(t-s)$ for all $s\leq t$ in $[a,b]$. For a given $s$ let $t_1$ be the supremum of the numbers
$t'\in[s,b]$ such that the inequality holds for all $t\in[s,t']$. By continuity it holds for $t=t_1$. If $t_1<b$, then for $t>t_1$ close to
$t_1$ the triangle inequality for angles ({prf:ref}`prop-angle-addition`) and the first part of this step for $t_1$ in place of $s$ give

$$
\angle(x'(s),x'(t))\leq\angle(x'(s),x'(t_1))+\angle(x'(t_1),x'(t))\leq\kappa(t_1-s)+\kappa(t-t_1),
$$

in contradiction to the choice of $t_1$. So $t_1=b$.

*Conclusion.* Suppose that $K(b-a)<2\pi$, and choose $\kappa>K$ with $\kappa(b-a)<2\pi$. Since $x(a)=x(b)$, we have $x'(a)=x'(b)$. By
{prf:ref}`lem-directions-in-a-half-space` for $u=x'$ there is $e\in V$ with $\langle x'(t),e\rangle>0$ for all $t\in[a,b]$. Then the
function $t\mapsto\langle x(t),e\rangle$ is strictly increasing on $[a,b]$ ({prf:ref}`thm-derivative-monotone`(2)), in contradiction to
$x(a)=x(b)$.
:::

The map $v$ is needed only on the curve itself, and it need not be differentiable. The constant $2\pi$ is the best possible, as the field
$v(z)=iKz$ on the plane shows ({prf:ref}`ex-periods-of-nearby-orbits`(1)).

(sec-lp-normed-spaces)=
## Lipschitz fields in normed spaces

In a general normed space there are no angles. A comparison of the mean distance of two points of a periodic curve with the mean distance of
two of its velocities takes their place, and it gives a bound with the constant $6$ instead of $2\pi$.

:::{prf:proposition} Mean distances on a periodic curve
:label: prop-mean-distances-on-a-periodic-curve

Let $E$ be a real normed space, let $T>0$, and let $x\colon\mathbb{R}\to E$ be a continuously differentiable curve with $x(t+T)=x(t)$ for
all $t\in\mathbb{R}$. Then

$$
\int_0^T\int_0^T\|x(s)-x(t)\|\,ds\,dt\leq\frac T6\int_0^T\int_0^T\|x'(s)-x'(t)\|\,ds\,dt .
$$
:::

:::{prf:proof}
Let $y=x'$, let $0<h<T$, and let $s\in\mathbb{R}$. We show that

$$
\|x(s+h)-x(s)\|\leq\frac{h(T-h)}T\int_0^1\|y(s+h\theta)-y(s-(T-h)\theta)\|\,d\theta .
$$

Let $f$ be a continuous linear functional on $E$ with $\|f\|\leq1$ and $f(x(s+h)-x(s))=\|x(s+h)-x(s)\|$
({prf:ref}`cor-norming-functionals`). By the fundamental theorem of calculus ({prf:ref}`thm-second-fundamental-theorem-of-calculus`(1))

$$
f(x(s+h)-x(s))=h\int_0^1f(y(s+h\theta))\,d\theta .
$$

Since $x(s+h)=x(s-(T-h))$, we also have

$$
f(x(s+h)-x(s))=-(T-h)\int_0^1f(y(s-(T-h)\theta))\,d\theta .
$$

We multiply the first equation by $\frac{T-h}T$ and the second one by $\frac hT$, and add them. This gives the claim, since
$|f(z)|\leq\|z\|$ for all $z\in E$.

For $0\leq r\leq T$ let $\Phi(r)=\int_0^T\|x(s+r)-x(s)\|\,ds$ and $\Psi(r)=\int_0^T\|y(s+r)-y(s)\|\,ds$. For given $\theta$ the points
$s+h\theta$ and $s-(T-h)\theta$ differ by $T\theta$. So the integral of $\|y(s+h\theta)-y(s-(T-h)\theta)\|$ over a period of $s$ is
$\Psi(T\theta)$. We integrate the inequality over $s\in[0,T]$ and exchange the integrals ({prf:ref}`thm-tonelli`):

$$
\Phi(h)\leq\frac{h(T-h)}T\int_0^1\Psi(T\theta)\,d\theta=\frac{h(T-h)}{T^2}\int_0^T\Psi(r)\,dr .
$$

Because of the periodicity the integrals of $\Phi$ and $\Psi$ over $[0,T]$ are the two double integrals in the proposition. Since
$\int_0^Th(T-h)\,dh=\frac{T^3}6$, an integration over $h$ gives the assertion.
:::

:::{prf:theorem} Periods of Lipschitz fields in normed spaces
:label: thm-periods-in-normed-spaces

Let $E$ be a real normed space, let $a<b$ and $K\geq0$ be real numbers, and let $x\colon[a,b]\to E$ be a differentiable curve with
$x(a)=x(b)$ and $x'(t)=v(x(t))$ for all $t\in[a,b]$, where $v\colon x([a,b])\to E$ is a map that is Lipschitz with the constant $K$. If $x$
is not constant, then

$$
K\,(b-a)\geq6 .
$$
:::

:::{prf:proof}
Let $T=b-a$. We have $x(a)=x(b)$ and $x'(a)=v(x(a))=v(x(b))=x'(b)$, and $x'=v\circ x$ is continuous. So $x$ is the restriction of a
continuously differentiable curve on $\mathbb{R}$ with the period $T$, which we also denote by $x$, and $\|x'(s)-x'(t)\|\leq K\|x(s)-x(t)\|$
for all $s,t\in\mathbb{R}$. Let $J=\int_0^T\int_0^T\|x(s)-x(t)\|\,ds\,dt$. By {prf:ref}`prop-mean-distances-on-a-periodic-curve` we have
$J\leq\frac{KT}6J$. Since $x$ is continuous and not constant, $J>0$. So $KT\geq6$.
:::

There is no greater constant than $6$ for which the theorem holds in all normed spaces. In the next example the field is defined only on the
curve, as in the theorem.

:::{prf:example} A periodic curve for which the constant $6$ is attained
:label: ex-optimal-constant-in-normed-spaces

Let $E$ be the real Banach space $L^1([0,1]\times[0,1])$. For $\sigma\in\mathbb{R}$ let $\{\sigma\}=\sigma-\lfloor\sigma\rfloor$ be the
fractional part. For $0<\alpha<1$ let

$$
f(\sigma,\alpha)=\begin{cases}1-\alpha&\text{if }\{\sigma\}<\alpha,\\-\alpha&\text{if }\{\sigma\}\geq\alpha,\end{cases}
\qquad g(\sigma,\alpha)=\min(\{\sigma\},\alpha)-\{\sigma\}\,\alpha .
$$

For $t\in\mathbb{R}$ let $x(t)$ and $y(t)$ be the elements $(\sigma,\alpha)\mapsto g(\sigma+t,\alpha)$ and
$(\sigma,\alpha)\mapsto f(\sigma+t,\alpha)$ of $E$.

1. The curve $x\colon\mathbb{R}\to E$ is differentiable, $x'(t)=y(t)$, and $x(t+1)=x(t)$ for all $t\in\mathbb{R}$.
1. For $s,t\in\mathbb{R}$ and $h=\{s-t\}$ we have $\|x(s)-x(t)\|=\frac13h(1-h)$ and $\|x'(s)-x'(t)\|=2h(1-h)$.

So $x$ is injective on $[0,1)$, and there is a map $v\colon x(\mathbb{R})\to E$ with $x'(t)=v(x(t))$ for all $t\in\mathbb{R}$ and
$\|v(p)-v(q)\|=6\|p-q\|$ for all $p,q\in x(\mathbb{R})$. For the curve $x$ on $[0,1]$ and $K=6$ there is equality in
{prf:ref}`thm-periods-in-normed-spaces`.
:::

:::{prf:proof}
*Distances of the values of $y$.* The functions $f$ and $g$ have the period $1$ in $\sigma$. So $\|y(s)-y(t)\|$ and $\|x(s)-x(t)\|$ depend
only on $h$ ({prf:ref}`prop-integrals-of-periodic-functions`(1)), and we may assume that $t=0$ and $s=h$ with $0\leq h<1$. For given
$\alpha$ let $A\subseteq\mathbb{T}_1$ be the arc $\pi_1([0,\alpha))$. The number $f(\sigma+h,\alpha)-f(\sigma,\alpha)$ is $\pm1$ if exactly
one of the points $\pi_1(\sigma+h)$ and $\pi_1(\sigma)$ belongs to $A$, and $0$ otherwise. If two arcs of the length $\alpha$ in a circle of
the length $1$ arise from each other by a rotation by $h$, then the set of the points of the one that do not belong to the other has the
measure $\min(\alpha,1-\alpha,h,1-h)$. So the first case holds on a subset of $[0,1]$ of the measure $2\min(\alpha,1-\alpha,h,1-h)$. An
integration over $\alpha$ gives

$$
\|y(h)-y(0)\|=\int_0^12\min(\alpha,1-\alpha,h,1-h)\,d\alpha=2h(1-h) .
$$

*The derivative.* The function $\sigma\mapsto g(\sigma,\alpha)$ is continuous, also at the integers, and $f(\sigma,\alpha)$ is its
derivative except at the points of $\mathbb{Z}$ and $\alpha+\mathbb{Z}$. So
$g(\sigma+t+h,\alpha)-g(\sigma+t,\alpha)=\int_0^hf(\sigma+t+r,\alpha)\,dr$. For $0<|h|<1$ this gives

$$
\Bigl\|\frac{x(t+h)-x(t)}h-y(t)\Bigr\|\leq\frac1{|h|}\Bigl|\int_0^h\|y(t+r)-y(t)\|\,dr\Bigr|\leq2|h| ,
$$

and (1) follows.

*Distances of the values of $x$.* Let again $t=0$ and $s=h$ with $0<h<1$. For all $\sigma$ and $\alpha$ the integrals of
$f(\sigma+h\theta,\alpha)$ and of $f(\sigma-(1-h)\theta,\alpha)$ over $\theta\in[0,1]$ are $\frac1hD$ and $-\frac1{1-h}D$, where
$D=g(\sigma+h,\alpha)-g(\sigma,\alpha)$. Hence

$$
D=h(1-h)\int_0^1\bigl(f(\sigma+h\theta,\alpha)-f(\sigma-(1-h)\theta,\alpha)\bigr)\,d\theta .
$$

We claim that for almost all $(\sigma,\alpha)$ the integrand does not change its sign. The points $\pi_1(\sigma+h\theta)$ and
$\pi_1(\sigma-(1-h)\theta)$ both begin at $\pi_1(\sigma)$ and end at $\pi_1(\sigma+h)$ as $\theta$ goes from $0$ to $1$. They run once
through the two arcs into which these two points divide the circle. Suppose that $\pi_1(\sigma)$ and $\pi_1(\sigma+h)$ are different from
the two end points $\pi_1(0)$ and $\pi_1(\alpha)$ of $A$. If one of the two arcs contains both end points of $A$, then the point that runs
through the other arc stays in $A$ or stays outside of $A$, and the claim is clear. If each of the two arcs contains one end point of $A$,
then each of the two points enters or leaves $A$ exactly once, and both do the same. So the integrand is $0$ except between the two times at
which this happens, and there it is constant. This proves the claim. Hence $|D|$ is the integral of the absolute value of the integrand,
multiplied by $h(1-h)$. The points $\sigma+h\theta$ and $\sigma-(1-h)\theta$ differ by $\theta$. So an integration over $\sigma$ and
$\alpha$ and the first step give

$$
\|x(h)-x(0)\|=h(1-h)\int_0^1\|y(\theta)-y(0)\|\,d\theta=2h(1-h)\int_0^1\theta(1-\theta)\,d\theta ,
$$

and this is $\frac13h(1-h)$.
:::

(sec-lp-vector-fields)=
## Flows of vector fields

:::{prf:corollary} Periods of the flow of a Lipschitz field
:label: cor-periods-of-lipschitz-flows

Let $v$ be a vector field on a real Banach space $E$ that is Lipschitz with the constant $K$, and let $\varphi$ be its flow. If $x\in E$ is
a periodic point that is not a rest point, then $K\,p_\varphi(x)\geq6$. If $E$ is a Hilbert space, then $K\,p_\varphi(x)\geq2\pi$.
:::

:::{prf:proof}
By {prf:ref}`thm-minimal-period-of-a-flow` the number $p=p_\varphi(x)$ is a positive period of $x$. The curve $t\mapsto\varphi_t(x)$ on
$[0,p]$ is an integral curve of $v$ with equal values at the end points, and it is not constant. So the claims follow from
{prf:ref}`thm-periods-in-normed-spaces` and {prf:ref}`thm-yorke`.
:::

In particular a constant field, for which $K=0$, has no periodic orbits. On a manifold there is no Lipschitz constant without a choice of a
metric. But every point has a neighbourhood on which a smooth field is Lipschitz in the coordinates of a chart, and this gives a lower bound
for the periods near every point, also near a rest point.

:::{prf:theorem} Short periods on manifolds
:label: thm-short-periods-on-manifolds

Let $X$ be a vector field on a smooth manifold $M$, and let $K\subseteq M$ be compact. There is a number $T_0>0$ with the following
property. If $c\colon\mathbb{R}\to M$ is an integral curve of $X$ with $c(0)\in K$, and if $c(t+T)=c(t)$ for all $t\in\mathbb{R}$ and some
$T$ with $0<T\leq T_0$, then $c$ is constant.
:::

:::{prf:proof}
For $y\in M$ let $P(y)$ be the set of the numbers $T>0$ for which there is an integral curve $c\colon\mathbb{R}\to M$ of $X$ that starts at
$y$, has the period $T$, and is not constant. By {prf:ref}`lem-lower-bounds-on-compact-sets` it is enough to find for every $q\in M$ a
neighbourhood $N$ of $q$ and $\varepsilon>0$ with $P(y)\subseteq[\varepsilon,\infty)$ for all $y\in N$. If the lemma gives the lower bound
$\varepsilon$ near $K$, then $T_0=\frac\varepsilon2$ has the property.

Let $\psi\colon W\to\psi(W)\subseteq\mathbb{R}^n$ be a chart at $q$, let $z_0=\psi(q)$, and let
$w=X_\psi\circ\psi^{-1}\colon\psi(W)\to\mathbb{R}^n$, which is a smooth map ({prf:ref}`prop-vector-field-components`(2)). There is $\rho>0$
such that the closed ball with the centre $z_0$ and the radius $2\rho$ is contained in $\psi(W)$. On this compact ball $\|w\|$ and $\|Dw\|$
are bounded by a number $L\geq1$. So $w$ is Lipschitz with the constant $L$ on the open ball $B=B(z_0,2\rho)$
({prf:ref}`cor-zero-derivative`(1)). Let $N=\psi^{-1}(B(z_0,\rho))$, and let $\varepsilon>0$ with $L\varepsilon<\frac\rho2$ and
$L\varepsilon<2\pi$.

Let $c\colon\mathbb{R}\to M$ be an integral curve of $X$ with $c(0)\in N$ and with a period $T$, where $0<T<\varepsilon$. We show that $c$
is constant. Let $t_1$ be the supremum of the numbers $t'\in[0,T]$ with $c([0,t'])\subseteq\psi^{-1}(B)$. The curve $\psi\circ c$ has the
velocity $w(\psi(c(t)))$ as long as $c(t)\in W$. So for $0\leq t<t_1$ we have $\|\psi(c(t))-\psi(c(0))\|\leq Lt<\frac\rho2$, and
$\psi(c(t))$ belongs to the closed ball $B'$ with the centre $z_0$ and the radius $\frac{3\rho}2$. The set $\psi^{-1}(B')$ is compact, and
hence closed in $M$. So $c(t_1)\in\psi^{-1}(B')\subseteq\psi^{-1}(B)$, also if $t_1=0$. Since $\psi^{-1}(B)$ is open in $M$, this is a
contradiction if $t_1<T$. So $c([0,T])\subseteq\psi^{-1}(B)$. The curve $x=\psi\circ c$ on $[0,T]$ satisfies $x(0)=x(T)$ and
$x'(t)=w(x(t))$, and $LT<2\pi$. By {prf:ref}`thm-yorke` it is constant. So $c$ is constant.
:::

So the minimal periods of the periodic orbits of a complete vector field that meet a given compact set have a positive lower bound. If the
manifold is compact, then this holds for all periodic orbits. In contrast to {prf:ref}`thm-periods-near-compact-sets` the compact set may
contain rest points. For flows whose generator is only continuous this fails ({prf:ref}`ex-periods-of-nearby-orbits`(3)).

:::{prf:example} Periods of nearby orbits
:label: ex-periods-of-nearby-orbits

1. Let $K>0$. The field $v(z)=iKz$ on $\mathbb{C}$ is Lipschitz with the constant $K$, and its flow is $\varphi_t(z)=e^{iKt}z$. Every point
   $z\neq0$ has the minimal period $\frac{2\pi}K$. So there is equality in {prf:ref}`thm-yorke`. The points $\frac1n$ with $n\geq1$ converge
   to the rest point $0$. So the assumption in {prf:ref}`thm-semicontinuity-of-the-minimal-period`(2) that $x$ is not a rest point cannot be
   left out.
1. Let $m\geq1$ be an integer, and let $\varphi_t(\pi_1(s),z)=(\pi_1(s+t),e^{2\pi it/m}z)$ on $\mathbb{T}_1\times\mathbb{C}$. The points
   $(\theta,0)$ have the minimal period $1$, and the points $(\theta,z)$ with $z\neq0$ have the minimal period $m$. So in
   {prf:ref}`thm-semicontinuity-of-the-minimal-period`(2) every integer $m\geq1$ occurs, and the function $r$ is not continuous if $m\geq2$.
1. Let $\varphi_t(0)=0$, and let $\varphi_t(z)=e^{it/\sqrt{|z|}}z$ for $z\in\mathbb{C}\setminus\{0\}$. This is a flow on $\mathbb{C}$. Its
   generator is the field $v$ with $v(0)=0$ and $v(z)=\frac{iz}{\sqrt{|z|}}$ for $z\neq0$, which is continuous but not Lipschitz. A point
   $z\neq0$ has the minimal period $2\pi\sqrt{|z|}$, which tends to $0$ as $z\to0$.
:::

:::{prf:proof}
(1) The plane $\mathbb{C}$ is a real Hilbert space with the inner product $\operatorname{Re}(z\overline w)$. We have $|v(z)-v(w)|=K|z-w|$,
and $\frac d{dt}e^{iKt}z=iKe^{iKt}z$. For $z\neq0$ we have $e^{iKt}z=z$ if and only if $t\in\frac{2\pi}K\mathbb{Z}$.

(2) The flow is the product of the flow of the rotations of $\mathbb{T}_1$, for which every point has the periods $\mathbb{Z}$, and the flow
$z\mapsto e^{2\pi it/m}z$, for which a point $z\neq0$ has the periods $m\mathbb{Z}$ and $0$ has the periods $\mathbb{R}$. So the claim on
the periods follows from {prf:ref}`prop-periods-under-maps-and-changes-of-time`(4).

(3) We have $|\varphi_t(z)|=|z|$. So $\varphi$ is continuous at the points $(t,0)$, and at the other points this is clear. The equations of
a flow follow because $|z|$ does not change. For $z\neq0$ the derivative of $t\mapsto\varphi_t(z)$ at $0$ is $\frac{iz}{\sqrt{|z|}}$. Its
absolute value is $\sqrt{|z|}$. So $v$ is continuous at $0$, and $\frac{|v(z)-v(0)|}{|z|}=\frac1{\sqrt{|z|}}$ is unbounded. The last claim
holds because $e^{it/\sqrt{|z|}}=1$ if and only if $t\in2\pi\sqrt{|z|}\,\mathbb{Z}$.
:::

% history

The lower bounds for the periods of Lipschitz fields go back to a paper of Yorke of 1969. We have not seen this paper, nor those of Lasota,
Busenberg, Fisher, and Martelli that are named below, and report on them after works that quote them. For the Euclidean norm on
$\mathbb{R}^n$ Yorke proved that the period $T$ of a periodic solution of $x'=f(x)$ that is not constant satisfies $TL\geq2\pi$, if $f$ is
Lipschitz with the constant $L$ {cite:p}`Yorke1969`. A paper of Ronto of 2000 states this theorem, and adds that Yorke refers to an
unpublished result of Sibuya with the bound $TL\geq2$, and that he shows with the equation of the linear oscillator that $2\pi$ is the best
constant (p. 2 of {cite}`Ronto2000`). In 1971 Lasota and Yorke extended the theorem to Hilbert spaces {cite:p}`LasotaYorke1971`, as Ronto
(p. 2 of {cite}`Ronto2000`) and Nieuwenhuis, Robinson, and Steinerberger (Section 1 of {cite}`NieuwenhuisRobinsonSteinerberger2014`) report.

For arbitrary Banach spaces Lasota and Yorke obtained the bound $TL\geq4$. The constant $4$ was improved to $\frac92$ by Busenberg and
Martelli, in a paper that appeared in 1987 {cite:p}`BusenbergMartelli1987`, and to $6$ by Busenberg, Fisher, and Martelli in 1986
{cite:p}`BusenbergFisherMartelli1986`. The paper of 1986 also contains a second proof for Hilbert spaces, by means of Wirtinger's
inequality. In 1989 the same three authors gave an example of a differential equation on a periodic orbit of period $1$ in the space $L^1$
of the unit square, with the Lipschitz constant $6$ {cite:p}`BusenbergFisherMartelli1989`. All this is reported by Nieuwenhuis, Robinson,
and Steinerberger (Section 1 of {cite}`NieuwenhuisRobinsonSteinerberger2014`). The proof with Wirtinger's inequality is written out in a
paper of Robinson and Vidal-López of 2013 (Theorem 2.2 of {cite}`RobinsonVidalLopez2013`), who credit the extension to Hilbert spaces to the
paper of 1986 and do not mention Lasota and Yorke (Section 1 of {cite}`RobinsonVidalLopez2013`). The orbit in
{prf:ref}`ex-optimal-constant-in-normed-spaces` has the same space, the same period, and the same constant as the example of 1989. Whether
the two agree is not known to us.

In a preprint of 2025 Parker and Goluskin report that Yorke's argument uses Fenchel's theorem, by which the total curvature of a smooth
closed curve is at least $2\pi$, and a bound for the curvature by the Lipschitz constant (pp. 1–2 of {cite}`ParkerGoluskin2025`). The proof
of {prf:ref}`thm-yorke` above is in the same spirit. {prf:ref}`lem-directions-in-a-half-space` takes the place of Fenchel's theorem, and
says in effect that a closed curve on the unit sphere that is shorter than $2\pi$ lies in an open half-space. The proof of
{prf:ref}`prop-mean-distances-on-a-periodic-curve` and its application in {prf:ref}`thm-periods-in-normed-spaces` follow the paper of
Nieuwenhuis, Robinson, and Steinerberger of 2014, who attribute the argument to Busenberg, Fisher, and Martelli (Section 2 of
{cite}`NieuwenhuisRobinsonSteinerberger2014`). They show in addition that the inequality $TL\geq6$ is strict in every strictly convex Banach
space (Theorem 2.1 and Lemma 2.2 of {cite}`NieuwenhuisRobinsonSteinerberger2014`). In 2014 they asked whether equality is possible in a
Banach space of finite dimension (Section 1 of {cite}`NieuwenhuisRobinsonSteinerberger2014`). This paper and that of Robinson and
Vidal-López are cited in the versions on arXiv.

The argument by which the limit of periodic points with periods that tend to zero is a rest point is used in Teschl's textbook for the flow
of a differentiable vector field. With Brouwer's theorem it is shown there that a nonempty compact set that is homeomorphic to a closed
ball, and is mapped into itself by the flow for positive times, contains a fixed point (Lemma 6.8, p. 195 of {cite}`Teschl2012`).
{prf:ref}`cor-rest-points-from-fixed-points-of-time-maps` is the same argument. The condition on small loops in
{prf:ref}`def-semilocally-simply-connected-space` is found in Hatcher's textbook, as a necessary condition for the existence of a simply
connected covering space (p. 63 of {cite}`Hatcher2002`). The statements on limits of periodic points, on the periods near compact sets, on
contractible periodic orbits, and on short periods on manifolds follow Tau Ceti, a library for the proof assistant Lean.

% formalisation-note

The formalisation links on this page point to Tau Ceti (by the Tau Ceti contributors). The limits of periodic points and of contractible
periodic orbits are in `Periodic/Limit.lean`, and the lower bounds near points and compact sets are in `PeriodBound.lean`, both in the
directory `TauCeti/Dynamics/Flow`. The definition of semilocally simply connected spaces is in the file `Basic.lean` of the directory
`TauCeti/AlgebraicTopology/SemilocallySimplyConnected`. The chains of open sets in the proof of
{prf:ref}`prop-nearby-loops-are-freely-homotopic` are in `TauCeti/Topology/Homotopy/TubeNeighborhood.lean`, and that every path in a space
as in this proposition has such a chain is in `On.lean` beside `Basic.lean`. The free homotopy of nearby loops is not stated there in
general. The case in which one of the two loops is null-homotopic is in `On.lean`, for loops that depend continuously on a parameter.
Yorke's theorem is in Tau Ceti for inner product spaces of finite dimension (`TauCeti/Analysis/ODE/Yorke.lean`), and it is proved there by
Wirtinger's inequality. This contains {prf:ref}`cor-periods-of-lipschitz-flows` for Hilbert spaces of finite dimension. For other normed
spaces of finite dimension the file has a positive constant that depends on the norm, in place of $6$.
{prf:ref}`thm-short-periods-on-manifolds` is in `TauCeti/Geometry/Manifold/Flow/ShortPeriod.lean`, for fields of class $C^1$. The criterion
for rest points, the semicontinuity of the minimal period, the inequality for mean distances, and the theorem with the constant $6$ are not
formalised there.
