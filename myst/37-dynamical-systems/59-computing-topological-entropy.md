(sec-computing-topological-entropy)=
# Computing topological entropy

The topological entropy of a continuous map of a compact metric space, that is, the exponential growth rate of the number of its
distinguishable orbit segments, can be computed by open covers and by sets of points that span or separate the orbit segments. If the map is
an expansive homeomorphism, then one fixed precision is enough. If the map has a Lipschitz constant $K\geq1$ and the upper metric dimension
of the space is finite, then the entropy is at most the product of this dimension and $\log K$. Much of this holds also for maps that need
not be continuous, on spaces that need not be compact, and for the entropy on a subset.

For example, a rotation of the circle preserves all distances. So the number of its orbit segments of length $n\geq1$ that can be told apart
with a given precision does not depend on $n$, and its entropy is $0$. The map $x\mapsto2x$ of the real line doubles all distances. In order
to know the first $n$ points of the orbit of every $x\in[0,1]$ up to a given error, one needs a number of orbits that grows like $2^n$. So
the entropy of this map on the interval $[0,1]$ is $\log2$. This value depends on the metric: for another metric with the same topology it
is $0$ ({prf:ref}`ex-entropy-depends-on-the-metric`).

This page contains, as its main results, the formulas for the entropy on a pseudometric space as a limit over small radii
({prf:ref}`thm-entropy-over-small-radii`) and by spanning and separated sets ({prf:ref}`thm-entropy-by-spanning-and-separated-sets`); the
equality of the entropy by open covers with the entropy by dynamical covers on compact spaces ({prf:ref}`thm-entropy-by-open-covers`); the
computation of the entropy at one scale ({prf:ref}`thm-entropy-at-one-scale`), which applies to expansive homeomorphisms and to positively
expansive continuous maps of compact metric spaces and shows that their entropy is finite ({prf:ref}`thm-entropy-of-expansive-maps`); the
entropy $0$ of maps whose iterates are uniformly equicontinuous, on nonempty totally bounded sets
({prf:ref}`thm-entropy-of-equicontinuous-iterates`); and the bound for Lipschitz maps by the Lipschitz constant and the covering numbers of
an invariant set ({prf:ref}`thm-entropy-of-lipschitz-maps`).

It also contains a lemma on growth rates along sequences ({prf:ref}`lem-growth-rates-along-sequences`); the entropy $0$ on nonempty sets
whose minimal dynamical covers have bounded cardinalities ({prf:ref}`prop-entropy-of-bounded-covers`), in particular on sets with one point
({prf:ref}`cor-entropy-of-a-point`), of maps that do not increase distances, on nonempty totally bounded sets
({prf:ref}`cor-entropy-of-nonexpansive-maps`), and of monotone maps of nonempty bounded sets of real numbers
({prf:ref}`prop-entropy-of-monotone-maps`); the entropy $+\infty$ of every map on a set that is not totally bounded
({prf:ref}`prop-entropy-on-sets-that-are-not-totally-bounded`); the dynamical pseudometrics ({prf:ref}`def-dynamical-pseudometric` and
{prf:ref}`prop-dynamical-pseudometrics`), the formula for the entropy by the nets of a fundamental system of entourages
({prf:ref}`prop-nets-and-fundamental-systems`), and the definition of spanning and separated sets
({prf:ref}`def-spanning-and-separated-sets`); the definition of the entropy by open covers ({prf:ref}`def-open-cover-entropy`), the rules
for the numbers of sets in joined covers ({prf:ref}`prop-numbers-of-joined-covers` and {prf:ref}`prop-refinements-and-limits`), their
comparison with dynamical covers ({prf:ref}`prop-open-covers-and-entourages`), and the topological invariance of the entropy on compact
spaces ({prf:ref}`cor-topological-invariance-of-entropy`); the comparison of dynamical nets by windows of times
({prf:ref}`prop-nets-and-windows`); the entropy of the expansive maps named above as a limit of the numbers of spanning and of separated
sets with one radius ({prf:ref}`cor-entropy-of-expansive-maps-by-spanning-sets`), and the bound that the entropy of an expansive map gives
for the growth of the number of its periodic points ({prf:ref}`prop-periodic-points-and-entropy`); the bound for maps whose distances grow
at most exponentially ({prf:ref}`prop-entropy-and-exponential-bounds`); and the bounds for Lipschitz maps by the upper metric dimension
({prf:ref}`cor-entropy-and-metric-dimension`) and on bounded sets in $\mathbb{R}^m$
({prf:ref}`cor-entropy-of-lipschitz-maps-in-euclidean-spaces`).

**Conventions.** The definition of the entropy by dynamical covers and nets in uniform spaces and its first properties are taken from
[](#sec-topological-entropy), with the notation used there: the relations $U^{-1}$, $U\circ V$, and $U^T_n$, the numbers
$\mathrm{cov}_n(T,F,U)$ and $\mathrm{net}_n(T,F,U)$ in $\mathbb{N}\cup\{\infty\}$, the growth rates $h_{\mathrm{cov}}$ and
$h_{\mathrm{net}}$ with upper limits and $h^-_{\mathrm{cov}}$ and $h^-_{\mathrm{net}}$ with lower limits, and the entropies $h(T,F)$ and
$h^-(T,F)$, all with values in $[-\infty,+\infty]$. The number $h(T,X)$ is the topological entropy of $T\colon X\to X$. As on that page,
$\mathbb{N}=\{0,1,2,\dots\}$, $T^0$ is the identity, $\log0=-\infty$, $\log\infty=+\infty$, and $c\cdot(\pm\infty)=\pm\infty$ for real
numbers $c>0$. Uniform spaces and compact spaces need not be Hausdorff spaces, and maps need not be continuous unless this is said. A
pseudometric space carries the uniformity of its pseudometric ({prf:ref}`prop-metric-balls`(5)). For $t\geq0$ let $\log^+t=\max(0,\log t)$,
so that $\log^+0=0$.

(sec-entropy-and-bounded-covers)=
## Growth rates and bounded covers

The entropy is a supremum of growth rates of nondecreasing sequences. Such a growth rate can be read off along a sequence of times that
grows linearly.

:::{prf:lemma} Growth rates along sequences
:label: lem-growth-rates-along-sequences

Let $(a_m)_{m\in\mathbb{N}}$ be a nondecreasing sequence in $[0,+\infty]$, let $0<c<+\infty$, and let $(m_n)_{n\in\mathbb{N}}$ be a sequence
in $\mathbb{N}$ such that $\frac{m_n}n$ converges to $c$ for $n\to\infty$. Then

$$
\begin{aligned}
\limsup_{n\to\infty}\frac1n\log a_{m_n}&=c\,\limsup_{m\to\infty}\frac1m\log a_m,\\
\liminf_{n\to\infty}\frac1n\log a_{m_n}&=c\,\liminf_{m\to\infty}\frac1m\log a_m .
\end{aligned}
$$
:::

:::{prf:proof}
Since $c>0$, the sequence $(m_n)$ tends to $\infty$. If $a_m=0$ for all $m$, then all four limits are $-\infty$. If $a_m=+\infty$ for some
$m$, then the same holds for all larger numbers $m$, and all four limits are $+\infty$. In the remaining case all $a_m$ are finite, and
there is $m_*\geq1$ with $a_m>0$ for $m\geq m_*$. For these $m$ let $b_m=\frac1m\log a_m$. From $b_m\geq\frac1m\log a_{m_*}$ it follows that
the upper limit $A$ and the lower limit $B$ of the sequence $(b_m)$ satisfy $0\leq B\leq A\leq+\infty$. For large $n$ we have
$\frac1n\log a_{m_n}=\frac{m_n}n\,b_{m_n}$. The first factor tends to $c$, and $m_n$ tends to $\infty$. So the upper limit of these numbers
is at most $cA$, and their lower limit is at least $cB$.

Let $\delta>0$. For $m\in\mathbb{N}$ let $p(m)$ be the least integer with $p(m)\geq\frac{(1+\delta)m}c$. For $m\to\infty$ we have
$\frac{p(m)}m\to\frac{1+\delta}c$, and so

$$
\frac{m_{p(m)}}m=\frac{m_{p(m)}}{p(m)}\cdot\frac{p(m)}m\to1+\delta .
$$

Hence $m_{p(m)}\geq m$ for large $m$, and then $\frac1{p(m)}\log a_{m_{p(m)}}\geq\frac m{p(m)}\,b_m$. If $m$ runs through a sequence along
which $b_m$ tends to $A$, then the right-hand side tends to $\frac{cA}{1+\delta}$. So the first upper limit in the lemma is at least
$\frac{cA}{1+\delta}$. In the same way let $q(m)$ be the largest integer with $q(m)\leq\frac m{(1+\delta)c}$. Then $\frac{m_{q(m)}}m$ tends
to $\frac1{1+\delta}$. So for large $m$ we have $m_{q(m)}\leq m$ and $\frac1{q(m)}\log a_{m_{q(m)}}\leq\frac m{q(m)}\,b_m$. If $b_m$ tends
to $B$ along a sequence, then the right-hand side tends to $(1+\delta)cB$ along this sequence, and the first lower limit in the lemma is at
most $(1+\delta)cB$. Since $\delta$ is arbitrary, the two equalities follow.
:::

For example, the sequence $(a_{n+N})_{n\in\mathbb{N}}$ has the same growth rates as the sequence $(a_n)_{n\in\mathbb{N}}$, and the growth
rates of $(a_{kn})_{n\in\mathbb{N}}$ are $k$ times those of $(a_n)_{n\in\mathbb{N}}$ if $k\geq1$.

If the orbits of a map do not separate, then on a totally bounded set dynamical covers of a bounded size suffice for all times.

:::{prf:proposition} Bounded covers
:label: prop-entropy-of-bounded-covers

Let $X$ be a uniform space, let $T\colon X\to X$ be a map, and let $F\subseteq X$ be nonempty. If for every entourage $U$ of $X$ there is
$b\in\mathbb{N}$ with $\mathrm{cov}_n(T,F,U)\leq b$ for all $n\in\mathbb{N}$, then $h(T,F)=0$.
:::

:::{prf:proof}
Let $U$ be an entourage, and let $b\geq1$ be a number with $\mathrm{cov}_n(T,F,U)\leq b$ for all $n$. Then
$h_{\mathrm{cov}}(T,F,U)\leq\lim_{n\to\infty}\frac1n\log b=0$. Hence $h(T,F)\leq0$. Since $F$ is not empty, $h(T,F)\geq0$ by
{prf:ref}`prop-entropy-basic`(1).
:::

In this case $h^-(T,F)=0$ as well, because $0\leq h^-(T,F)\leq h(T,F)$ by {prf:ref}`prop-entropy-basic`(1).

:::{prf:corollary} Entropy on one point
:label: cor-entropy-of-a-point

Let $X$ be a uniform space, let $T\colon X\to X$ be a map, and let $x\in X$. Then $h(T,\{x\})=h^-(T,\{x\})=0$.
:::

:::{prf:proof}
Every entourage $U$ contains the diagonal, and so does $U^T_n$ ({prf:ref}`prop-dynamical-entourage`(3)). So $\{x\}$ is a $(U,n)$-dynamical
cover of $\{x\}$ for every $n$, and $\mathrm{cov}_n(T,\{x\},U)\leq1$. By {prf:ref}`prop-entropy-of-bounded-covers` we get $h(T,\{x\})=0$,
and $0\leq h^-(T,\{x\})\leq h(T,\{x\})$ by {prf:ref}`prop-entropy-basic`(1).
:::

By {prf:ref}`prop-entropy-basic`(3) the entropy is $0$ on every nonempty finite set. The entropy on an infinite set is in general not
determined by the entropies on its points: if $T$ is continuous and $F$ is a countable dense subset of $X$, then $h(T,F)=h(T,X)$ by
{prf:ref}`thm-entropy-closure`, and this number can be positive.

:::{prf:theorem} Uniformly equicontinuous iterates
:label: thm-entropy-of-equicontinuous-iterates

Let $X$ be a uniform space, and let $T\colon X\to X$ be a map such that the family $(T^n)_{n\in\mathbb{N}}$ is uniformly equicontinuous. Let
$F\subseteq X$ be nonempty and totally bounded. Then $h(T,F)=h^-(T,F)=0$.
:::

:::{prf:proof}
Let $U$ be an entourage. Then $U^{-1}$ is an entourage too, and there is an entourage $V$ with $(T^n(x),T^n(y))\in U^{-1}$ for all
$n\in\mathbb{N}$ and $(x,y)\in V$. Since $F$ is totally bounded, there is a finite set $G\subseteq X$ such that for every $y\in F$ there is
$x\in G$ with $(x,y)\in V$. For these points $(T^k(y),T^k(x))\in U$ for all $k\in\mathbb{N}$, and so $(y,x)\in U^T_n$ for all $n$. Hence $G$
is a $(U,n)$-dynamical cover of $F$, and $\mathrm{cov}_n(T,F,U)\leq|G|$ for all $n$. By {prf:ref}`prop-entropy-of-bounded-covers` we get
$h(T,F)=0$, and $h^-(T,F)=0$ follows from {prf:ref}`prop-entropy-basic`(1).
:::

The set $F$ has to be totally bounded here. On a set that is not totally bounded every map has infinite entropy, because already the points
themselves cannot be described up to a small error by finitely many points.

:::{prf:proposition} Sets that are not totally bounded
:label: prop-entropy-on-sets-that-are-not-totally-bounded

Let $X$ be a uniform space, let $T\colon X\to X$ be a map, and let $F\subseteq X$ be a set that is not totally bounded. Then
$h(T,F)=h^-(T,F)=+\infty$.
:::

:::{prf:proof}
There is an entourage $V$ of $X$ such that for every finite set $G\subseteq X$ some point of $F$ belongs to none of the sets
$V(y)=\{x:(y,x)\in V\}$ with $y\in G$. Then $U=V^{-1}$ is an entourage. Let $n\geq1$, and suppose that $G$ is a finite $(U,n)$-dynamical
cover of $F$. For every $x\in F$ there is $y\in G$ with $(x,y)\in U^T_n\subseteq U$, and so $x\in V(y)$. This contradicts the choice of $V$.
Hence $\mathrm{cov}_n(T,F,U)=\infty$ for all $n\geq1$, and $h_{\mathrm{cov}}(T,F,U)=h^-_{\mathrm{cov}}(T,F,U)=+\infty$.
:::

So for a nonempty set $F$ and a map whose iterates are uniformly equicontinuous the entropy on $F$ is $0$ if $F$ is totally bounded, and it
is $+\infty$ if $F$ is not. For example, the identity map of an infinite set with the discrete uniformity has the entropy $+\infty$. On a
space that is not totally bounded, such as the real line with the metric $|x-y|$, the number $h(T,X)$ is $+\infty$ for every map $T$. There
only the entropies on totally bounded subsets say something about the map. For a uniformly continuous map of a metric space the supremum of
the entropies on the compact subsets is the Bowen entropy ({prf:ref}`prop-entropy-metric`).

:::{prf:corollary} Maps that do not increase distances
:label: cor-entropy-of-nonexpansive-maps

1. Let $X$ be a pseudometric space, let $T\colon X\to X$ be a $1$-Lipschitz map, and let $F\subseteq X$ be nonempty and totally bounded.
   Then $h(T,F)=0$. In particular $h(T,X)=0$ if $X$ is nonempty and compact, for example if $T$ is an isometric map of such a space.
1. If $F$ is a nonempty totally bounded set in a uniform space $X$, then $h(\mathrm{id}_X,F)=0$.
1. Let $p>0$, and let the circle $\mathbb{R}/p\mathbb{Z}$ carry the metric $d(x+p\mathbb{Z},y+p\mathbb{Z})=\min_{k\in\mathbb{Z}}|x-y+kp|$.
   For every $a\in\mathbb{R}/p\mathbb{Z}$ the rotation $x\mapsto x+a$ of $\mathbb{R}/p\mathbb{Z}$ has the topological entropy $0$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-lipschitz-maps`(2) all iterates $T^n$ are $1$-Lipschitz. So for every $\varepsilon>0$ we have
$d(T^n(x),T^n(y))<\varepsilon$ for all $n$ if $d(x,y)<\varepsilon$, and the family of the iterates is uniformly equicontinuous
({prf:ref}`prop-metric-balls`(5)). A set is totally bounded for the pseudometric if and only if it is totally bounded for its uniformity, by
the same proposition. Hence $h(T,F)=0$ by {prf:ref}`thm-entropy-of-equicontinuous-iterates`. Compact pseudometric spaces are totally bounded
({prf:ref}`prop-totally-bounded-sets`(3)), and isometric maps are $1$-Lipschitz.

(2) All iterates of the identity are equal to the identity, so that they form a uniformly equicontinuous family, and
{prf:ref}`thm-entropy-of-equicontinuous-iterates` applies.

(3) For $N\geq1$ every point of the circle has a distance of at most $\frac pN$ from one of the points $\frac{jp}N+p\mathbb{Z}$ with
$0\leq j<N$. So the circle is totally bounded. The rotation is isometric, and the claim follows from (1).
:::

A monotone map of a bounded interval can move some points apart, but it keeps or reverses the order of the points. This is enough for the
entropy to be $0$, and the map need not be continuous.

:::{prf:proposition} Monotone maps
:label: prop-entropy-of-monotone-maps

Let $J$ be a nonempty bounded subset of $\mathbb{R}$ with the metric $|x-y|$, for example a bounded interval, and let $T\colon J\to J$ be a
map that is nondecreasing or nonincreasing. Then $h(T,J)=0$.
:::

:::{prf:proof}
Call a set $A\subseteq J$ convex in $J$ if it contains every point of $J$ that lies between two points of $A$. The maps $T^k$ with
$k\in\mathbb{N}$ are monotone. So the inverse image under $T^k$ of a set that is convex in $J$ is convex in $J$.

Let $\varepsilon>0$. Since $J$ is bounded, there is a partition of $J$ into nonempty sets $I_1,\dots,I_q$ that are convex in $J$ and have
diameters less than $\varepsilon$. Let $n\geq1$. For $0\leq k<n$ the nonempty sets among $(T^k)^{-1}(I_1),\dots,(T^k)^{-1}(I_q)$ form a
partition $\mathcal{P}_k$ of $J$ into at most $q$ sets that are convex in $J$. The members of $\mathcal{P}_k$ lie one after the other in the
order of $J$, say $A_1,\dots,A_r$ from left to right. The sets $A_1\cup\dots\cup A_i$ with $1\leq i<r$ are initial segments of $J$, and
there are at most $q-1$ of them. Two points of $J$ belong to the same member of $\mathcal{P}_k$ if and only if every one of these segments
contains both points or none of them. For $k=0,\dots,n-1$ together we get at most $n(q-1)$ initial segments. Any two initial segments are
comparable by inclusion. So these segments $D_1\subsetneq\dots\subsetneq D_s$ divide $J$ into the $s+1$ sets $D_1$, $D_{i+1}\setminus D_i$
for $1\leq i<s$, and $J\setminus D_s$ (into the one set $J$ if $s=0$), and two points of the same one of these sets belong to the same
member of $\mathcal{P}_k$ for every $k<n$.

Choose a point in each of these sets that is not empty, and let $G$ be the set of the chosen points. It has at most $n(q-1)+1$ elements. For
every $x\in J$ there is $y\in G$ such that $T^k(x)$ and $T^k(y)$ belong to the same set $I_j$, and hence $|T^k(x)-T^k(y)|<\varepsilon$, for
every $k<n$. So $\mathrm{cov}_n(T,J,U)\leq n(q-1)+1$ for the entourage $U=\{(x,y):|x-y|<\varepsilon\}$, and
$h_{\mathrm{cov}}(T,J,U)\leq\lim_{n\to\infty}\frac1n\log(n(q-1)+1)=0$. As these entourages form a fundamental system, $h(T,J)\leq0$ by
{prf:ref}`prop-entropy-basic`(4), and $h(T,J)\geq0$ by {prf:ref}`prop-entropy-basic`(1).
:::

In particular the entropy of every homeomorphism of a compact interval onto itself is $0$, because such a map is strictly monotone
({prf:ref}`thm-injective-continuous-order`).

(sec-entropy-and-metrics)=
## Dynamical metrics

On a pseudometric space the dynamical entourages are given by pseudometrics, which take the largest distance of two orbit segments.

:::{prf:definition} Dynamical pseudometric
:label: def-dynamical-pseudometric

Let $X$ be a pseudometric space with the pseudometric $d$, and let $T\colon X\to X$ be a map. For $n\in\mathbb{N}$ and $x,y\in X$ let

$$
d^T_n(x,y)=\max_{0\leq k<n}d(T^k(x),T^k(y))\quad\text{if }n\geq1,\qquad\text{and}\qquad d^T_0(x,y)=0 .
$$
:::

:::{prf:proposition} Dynamical pseudometrics
:label: prop-dynamical-pseudometrics

Let $X$ be a pseudometric space with the pseudometric $d$, let $T\colon X\to X$ be a map, and let $n\in\mathbb{N}$.

1. The function $d^T_n$ is a pseudometric on $X$, and $d^T_1=d$. If $m\leq n$, then $d^T_m\leq d^T_n$. For all $x,y\in X$ we have
   $d^T_{n+1}(x,y)=\max\bigl(d(x,y),d^T_n(T(x),T(y))\bigr)$.
1. For $\varepsilon>0$ and $U=\{(x,y):d(x,y)<\varepsilon\}$ we have $U^T_n=\{(x,y):d^T_n(x,y)<\varepsilon\}$. For $\varepsilon\geq0$ and
   $\overline U=\{(x,y):d(x,y)\leq\varepsilon\}$ we have $\overline U^T_n=\{(x,y):d^T_n(x,y)\leq\varepsilon\}$.
:::

:::{prf:proof}
(1) The function $(x,y)\mapsto d(T^k(x),T^k(y))$ is a pseudometric for every $k$, and so is the maximum of finitely many pseudometrics. The
other claims follow from the definition, the last one because the numbers $1,\dots,n$ are the numbers $k+1$ with $0\leq k<n$, and
$T^{k+1}(x)=T^k(T(x))$.

(2) The maximum of finitely many numbers is less than $\varepsilon$, or at most $\varepsilon$, if and only if each of them is. For $n=0$
both sets in each equation are equal to $X\times X$.
:::

The balls of these pseudometrics are often called Bowen balls. If $d$ is a metric and $n\geq1$, then $d^T_n$ is a metric, because
$d^T_n\geq d$. If $T$ is continuous and $n\geq1$, then $d^T_n$ has the topology of $d$: every ball of $d^T_n$ with the centre $x$ and the
radius $\varepsilon$ is contained in the ball of $d$ with the same centre and radius, and it is the intersection of the neighbourhoods
$\{y:d(T^k(x),T^k(y))<\varepsilon\}$ of $x$ with $0\leq k<n$.

By {prf:ref}`prop-entropy-basic`(4) the entropy is the supremum of the growth rates of the numbers of covers for the members of a
fundamental system of entourages. The same holds for nets.

:::{prf:proposition} Nets and fundamental systems of entourages
:label: prop-nets-and-fundamental-systems

Let $X$ be a uniform space, let $T\colon X\to X$ be a map, let $F\subseteq X$, and let $\mathcal{B}$ be a fundamental system of entourages
of $X$. Then

$$
h(T,F)=\sup_{U\in\mathcal{B}}h_{\mathrm{net}}(T,F,U)\qquad\text{and}\qquad h^-(T,F)=\sup_{U\in\mathcal{B}}h^-_{\mathrm{net}}(T,F,U).
$$
:::

:::{prf:proof}
By {prf:ref}`thm-entropy-nets` the numbers $h(T,F)$ and $h^-(T,F)$ are the suprema over all entourages $U$ of $X$, and so they are at least
the suprema over $\mathcal{B}$. Conversely, every entourage $U$ contains some $V\in\mathcal{B}$. By {prf:ref}`prop-cover-numbers`(1) we have
$\mathrm{net}_n(T,F,U)\leq\mathrm{net}_n(T,F,V)$ for all $n\in\mathbb{N}$. Hence $h_{\mathrm{net}}(T,F,U)\leq h_{\mathrm{net}}(T,F,V)$ and
$h^-_{\mathrm{net}}(T,F,U)\leq h^-_{\mathrm{net}}(T,F,V)$.
:::

In a pseudometric space it is enough to consider the entourages given by one parameter, the radius of a ball, and the entropy is the limit
of their growth rates if the radius tends to $0$. It does not matter whether the balls are open or closed, or whether one counts covers or
nets.

:::{prf:theorem} Entropy over small radii
:label: thm-entropy-over-small-radii

Let $X$ be a pseudometric space, let $T\colon X\to X$ be a map, and let $F\subseteq X$. For $\varepsilon>0$ let
$U_\varepsilon=\{(x,y):d(x,y)<\varepsilon\}$ and $\overline U_\varepsilon=\{(x,y):d(x,y)\leq\varepsilon\}$. Then

$$
\begin{aligned}
h(T,F)&=\lim_{\varepsilon\to0}h_{\mathrm{cov}}(T,F,U_\varepsilon)=\lim_{\varepsilon\to0}h_{\mathrm{cov}}(T,F,\overline U_\varepsilon)\\
&=\lim_{\varepsilon\to0}h_{\mathrm{net}}(T,F,U_\varepsilon)=\lim_{\varepsilon\to0}h_{\mathrm{net}}(T,F,\overline U_\varepsilon),
\end{aligned}
$$

and $h^-(T,F)$ is the limit for $\varepsilon\to0$ of each of the numbers $h^-_{\mathrm{cov}}(T,F,U_\varepsilon)$,
$h^-_{\mathrm{cov}}(T,F,\overline U_\varepsilon)$, $h^-_{\mathrm{net}}(T,F,U_\varepsilon)$, and
$h^-_{\mathrm{net}}(T,F,\overline U_\varepsilon)$.
:::

:::{prf:proof}
By {prf:ref}`prop-cover-numbers`(1) the numbers $\mathrm{cov}_n(T,F,U)$ and $\mathrm{net}_n(T,F,U)$, and hence all their growth rates, do
not decrease if $U$ is replaced by a smaller relation. So each of the eight numbers is a nonincreasing function of $\varepsilon$, and its
limit for $\varepsilon\to0$ exists and is its supremum over all $\varepsilon>0$. The sets $U_\varepsilon$ form a fundamental system of
entourages ({prf:ref}`prop-metric-balls`(5)), and so do the sets $\overline U_\varepsilon$, because
$U_\varepsilon\subseteq\overline U_\varepsilon\subseteq U_{2\varepsilon}$. So the claims follow from {prf:ref}`prop-entropy-basic`(4) for
the covers and from {prf:ref}`prop-nets-and-fundamental-systems` for the nets.
:::

The nets in this theorem are sets of points whose balls for $d^T_n$ are pairwise disjoint. Usually one counts instead points that have large
distances from each other. The resulting numbers are packing numbers.

:::{prf:definition} Spanning and separated sets
:label: def-spanning-and-separated-sets

Let $X$ be a pseudometric space with the pseudometric $d$, let $T\colon X\to X$ be a map, and let $F\subseteq X$, $n\in\mathbb{N}$, and
$\varepsilon>0$. A set $G\subseteq X$ *$(n,\varepsilon)$-spans* $F$ if for every $x\in F$ there is $y\in G$ with
$d^T_n(x,y)\leq\varepsilon$. A set $E\subseteq X$ is *$(n,\varepsilon)$-separated* if $d^T_n(x,y)>\varepsilon$ for all $x,y\in E$ with
$x\neq y$. Let $r_n(\varepsilon,F)$ be the least number of elements of a set that $(n,\varepsilon)$-spans $F$, and let $s_n(\varepsilon,F)$
be the supremum of the numbers of elements of the $(n,\varepsilon)$-separated subsets of $F$, both in $\mathbb{N}\cup\{\infty\}$. So for the
pseudometric $d^T_n$ the number $r_n(\varepsilon,F)$ is the external covering number $N^{\mathrm{ext}}_\varepsilon(F)$, and
$s_n(\varepsilon,F)$ is the packing number $M_\varepsilon(F)$.
:::

By {prf:ref}`prop-dynamical-pseudometrics`(2) we have $r_n(\varepsilon,F)=\mathrm{cov}_n(T,F,\overline U_\varepsilon)$ for
$\overline U_\varepsilon=\{(x,y):d(x,y)\leq\varepsilon\}$. For compact sets these are the numbers in the definition of the Bowen entropy
({prf:ref}`prop-entropy-metric`).

:::{prf:theorem} Entropy by spanning and by separated sets
:label: thm-entropy-by-spanning-and-separated-sets

Let $X$ be a pseudometric space, let $T\colon X\to X$ be a map, and let $F\subseteq X$. Then

$$
h(T,F)=\lim_{\varepsilon\to0}\limsup_{n\to\infty}\frac1n\log r_n(\varepsilon,F)
=\lim_{\varepsilon\to0}\limsup_{n\to\infty}\frac1n\log s_n(\varepsilon,F).
$$

With lower limits for $n\to\infty$ in place of the upper limits, the two numbers on the right are equal to $h^-(T,F)$.
:::

:::{prf:proof}
Since $r_n(\varepsilon,F)=\mathrm{cov}_n(T,F,\overline U_\varepsilon)$ by {prf:ref}`prop-dynamical-pseudometrics`(2), the claims on the
numbers $r_n(\varepsilon,F)$ are contained in {prf:ref}`thm-entropy-over-small-radii`. {prf:ref}`thm-covering-packing`, applied to the
pseudometric $d^T_n$, gives

$$
s_n(2\varepsilon,F)\leq r_n(\varepsilon,F)\leq s_n(\varepsilon,F).
$$

Let $\overline r(\varepsilon)$ and $\overline s(\varepsilon)$ be the upper limits of $\frac1n\log r_n(\varepsilon,F)$ and
$\frac1n\log s_n(\varepsilon,F)$ for $n\to\infty$. Then $\overline s(2\varepsilon)\leq\overline r(\varepsilon)\leq\overline s(\varepsilon)$.
Both are nonincreasing functions of $\varepsilon$, and so they have the same limit for $\varepsilon\to0$. The same argument applies to the
lower limits.
:::

If $T(F)\subseteq F$, then upper and lower limits lead to the same number, because $h^-(T,F)=h(T,F)$ by {prf:ref}`thm-entropy-inf-sup`.

The entropy depends only on the uniformity of the pseudometric. Two metrics with the same topology can have different uniformities, and then
the entropies can differ.

:::{prf:example} Dependence on the metric
:label: ex-entropy-depends-on-the-metric

Let $T(x)=2x$ for $x\in\mathbb{R}$, and let $F=[0,1]$.

1. For the metric $|x-y|$ on $\mathbb{R}$ we have $h(T,F)=\log2$ and $h(T^{-1},F)=0$.
1. The metric $|\arctan(x)-\arctan(y)|$ on $\mathbb{R}$ has the same topology, and for it $h(T,F)=0$.
:::

:::{prf:proof}
(1) Let $n\geq1$. Since $|T^k(x)-T^k(y)|=2^k|x-y|$, the dynamical pseudometric is $2^{n-1}|x-y|$. So $r_n(\varepsilon,F)$ is the external
covering number of $[0,1]$ for the metric $|x-y|$ and the radius $2^{1-n}\varepsilon$. By {prf:ref}`ex-covering-numbers`(1) it is the least
integer that is not less than $\frac{2^{n-2}}\varepsilon$. Hence $\frac1n\log r_n(\varepsilon,F)$ tends to $\log2$ for every
$\varepsilon>0$, and $h(T,F)=\log2$ by {prf:ref}`thm-entropy-by-spanning-and-separated-sets`. The map $T^{-1}(x)=\frac x2$ is $1$-Lipschitz,
and the compact set $F$ is totally bounded ({prf:ref}`prop-totally-bounded-sets`(3)). So $h(T^{-1},F)=0$ by
{prf:ref}`cor-entropy-of-nonexpansive-maps`(1).

(2) The map $\arctan$ is a homeomorphism of $\mathbb{R}$ onto the bounded interval $J=(-\frac\pi2,\frac\pi2)$. So the second metric has the
topology of $\mathbb{R}$, and $\tan\colon J\to\mathbb{R}$ is isometric for it and for the metric $|x-y|$ on $J$. The map
$R=\arctan\circ T\circ\tan$ of $J$ is increasing, and $\tan\circ R=T\circ\tan$. By {prf:ref}`cor-entropy-semiconjugacy`(1) and
{prf:ref}`prop-entropy-of-monotone-maps` we get $h(T,\mathbb{R})\leq h(R,J)=0$. So $h(T,F)=0$ by {prf:ref}`prop-entropy-basic`(1) and (2).
:::

(sec-entropy-and-open-covers)=
## Open covers

On a compact space the entropy can be computed without a uniformity. An open cover takes the place of an entourage, and two orbit segments
count as close to each other if they visit the same members of the cover at the same times.

:::{prf:definition} Entropy by open covers
:label: def-open-cover-entropy

Let $X$ be a set, and let $T\colon X\to X$ be a map. A *cover* of $X$ is a set $\mathcal{U}$ of subsets of $X$ whose union is $X$. Let
$N(\mathcal{U})\in\mathbb{N}\cup\{\infty\}$ be the least number of elements of a finite set $\mathcal{V}\subseteq\mathcal{U}$ whose union is
$X$, with $N(\mathcal{U})=\infty$ if there is no such set. For $n\geq1$ let $\mathcal{U}^T_n$ be the set of all sets

$$
\bigcap_{0\leq k<n}(T^k)^{-1}(W_k)=\{x\in X:T^k(x)\in W_k\text{ for }0\leq k<n\}
$$

with $W_0,\dots,W_{n-1}\in\mathcal{U}$, and let $\mathcal{U}^T_0=\{X\}$. These sets are covers of $X$, because every $T^k(x)$ belongs to
some member of $\mathcal{U}$.

Let $X$ be a topological space. A cover of $X$ is an *open cover* if its members are open. For an open cover $\mathcal{U}$ let

$$
h_{\mathrm{open}}(T,\mathcal{U})=\limsup_{n\to\infty}\frac1n\log N(\mathcal{U}^T_n)\in[-\infty,+\infty].
$$

The *entropy by open covers* $h_{\mathrm{open}}(T)$ of $T$ is the supremum of the numbers $h_{\mathrm{open}}(T,\mathcal{U})$ over all open
covers $\mathcal{U}$ of $X$.
:::

The *join* of two covers $\mathcal{U}$ and $\mathcal{V}$ is the cover $\mathcal{U}\vee\mathcal{V}$ that consists of the sets $U\cap V$ with
$U\in\mathcal{U}$ and $V\in\mathcal{V}$. For $n\geq1$ the cover $\mathcal{U}^T_n$ is the join of the covers
$\{(T^k)^{-1}(W):W\in\mathcal{U}\}$ with $0\leq k<n$. Its members are open if $\mathcal{U}$ is an open cover and $T$ is continuous, but the
next statements do not need this.

:::{prf:proposition} Numbers of sets in joined covers
:label: prop-numbers-of-joined-covers

Let $X$ be a set, let $T\colon X\to X$ be a map, let $\mathcal{U}$ be a cover of $X$, and let $n\in\mathbb{N}$.

1. We have $N(\mathcal{U}^T_n)=0$ if and only if $X=\emptyset$. If $X\neq\emptyset$, then $N(\mathcal{U}^T_0)=1$, and $N(\mathcal{U}^T_n)=1$
   if $X\in\mathcal{U}$.
1. If $m\leq n$, then $N(\mathcal{U}^T_m)\leq N(\mathcal{U}^T_n)$. If $\mathcal{V}$ is a cover of $X$ with
   $\mathcal{U}\subseteq\mathcal{V}$, then $N(\mathcal{V}^T_n)\leq N(\mathcal{U}^T_n)$.
1. If $\mathcal{U}$ is finite and has $q$ elements, then $N(\mathcal{U}^T_n)\leq q^n$.
1. If $X$ is a compact space and $\mathcal{U}$ is an open cover, then $N(\mathcal{U}^T_n)<\infty$.
:::

:::{prf:proof}
(1) The union of no sets is empty. If $X\in\mathcal{U}$, then $X\in\mathcal{U}^T_n$.

(2) Let $m\leq n$. Every member of $\mathcal{U}^T_n$ is contained in a member of $\mathcal{U}^T_m$, which is obtained by leaving out the
conditions for $k\geq m$. So if finitely many members of $\mathcal{U}^T_n$ cover $X$, then at most as many members of $\mathcal{U}^T_m$
cover $X$. The second claim holds because $\mathcal{U}^T_n\subseteq\mathcal{V}^T_n$.

(3) There are at most $q^n$ sequences $(W_0,\dots,W_{n-1})$ of members of $\mathcal{U}$.

(4) Since $X$ is compact, a finite subset $\mathcal{U}_0$ of $\mathcal{U}$ is a cover of $X$. By (2) and (3) we have
$N(\mathcal{U}^T_n)\leq N((\mathcal{U}_0)^T_n)<\infty$.
:::

The upper limit in the definition of $h_{\mathrm{open}}(T,\mathcal{U})$ is a limit if the numbers are finite.

:::{prf:proposition} Refinements and limits
:label: prop-refinements-and-limits

Let $X$ be a set, let $T\colon X\to X$ be a map, let $\mathcal{U}$ and $\mathcal{V}$ be covers of $X$, and let $m,n\in\mathbb{N}$.

1. If every member of $\mathcal{U}$ is contained in a member of $\mathcal{V}$, then $N(\mathcal{V}^T_n)\leq N(\mathcal{U}^T_n)$.
1. We have $N(\mathcal{U}^T_{m+n})\leq N(\mathcal{U}^T_m)\,N(\mathcal{U}^T_n)$, where $0\cdot\infty=0$.
1. If $N(\mathcal{U})<\infty$, then the numbers $\frac1n\log N(\mathcal{U}^T_n)$ converge for $n\to\infty$, and their limit is their infimum
   over all $n\geq1$. In particular $h_{\mathrm{open}}(T,\mathcal{U})\leq\log N(\mathcal{U})$ if $X$ is a compact space and $\mathcal{U}$ is
   an open cover.
:::

:::{prf:proof}
(1) If $W_k\subseteq W_k'$ with $W_k\in\mathcal{U}$ and $W_k'\in\mathcal{V}$ for $0\leq k<n$, then
$\bigcap_{k<n}(T^k)^{-1}(W_k)\subseteq\bigcap_{k<n}(T^k)^{-1}(W_k')$. So every member of $\mathcal{U}^T_n$ is contained in a member of
$\mathcal{V}^T_n$.

(2) If $X=\emptyset$, then all three numbers are $0$. Otherwise none of them is $0$ by {prf:ref}`prop-numbers-of-joined-covers`(1), and we
may assume that the two numbers on the right are finite. Let $\mathcal{A}\subseteq\mathcal{U}^T_m$ and $\mathcal{B}\subseteq\mathcal{U}^T_n$
be finite covers of $X$ with the least possible numbers of elements. The sets $A\cap(T^m)^{-1}(B)$ with $A\in\mathcal{A}$ and
$B\in\mathcal{B}$ belong to $\mathcal{U}^T_{m+n}$, their union is $X$, and there are at most $|\mathcal{A}|\cdot|\mathcal{B}|$ of them.

(3) If $X=\emptyset$, then all these numbers are $-\infty$. Otherwise let $a_n=N(\mathcal{U}^T_n)$ for $n\geq1$. Then $a_n\geq1$, and
$a_{m+n}\leq a_ma_n$ by (2). As $\mathcal{U}^T_1=\mathcal{U}$, it follows that $a_n\leq N(\mathcal{U})^n<\infty$. By {prf:ref}`lem-fekete`
the sequence $(a_n^{1/n})_{n\geq1}$ converges to its infimum, which is at least $1$. Take logarithms. For $n=1$ this gives the bound
$\log N(\mathcal{U})$, and $N(\mathcal{U})<\infty$ if $X$ is compact and $\mathcal{U}$ is an open cover.
:::

A cover by large sets needs few of them, and a cover by small sets determines the points up to a small error. So the numbers for covers and
the numbers for relations can be compared in both directions.

:::{prf:proposition} Covers and relations
:label: prop-open-covers-and-entourages

Let $X$ be a set, let $T\colon X\to X$ be a map, let $\mathcal{U}$ be a cover of $X$, let $V$ be a relation on $X$, and let
$n\in\mathbb{N}$.

1. If for every $y\in X$ the set $\{x\in X:(x,y)\in V\}$ is contained in a member of $\mathcal{U}$, then
   $N(\mathcal{U}^T_n)\leq\mathrm{cov}_n(T,X,V)$.
1. If $W\times W\subseteq V$ for every $W\in\mathcal{U}$, then $\mathrm{cov}_n(T,X,V)\leq N(\mathcal{U}^T_n)$.
:::

:::{prf:proof}
(1) For $y\in X$ let $W(y)$ be a member of $\mathcal{U}$ that contains $\{x:(x,y)\in V\}$. Let $s$ be a finite $(V,n)$-dynamical cover of
$X$. For $y\in s$ let $A_y=\{x\in X:T^k(x)\in W(T^k(y))\text{ for }0\leq k<n\}$. This set belongs to $\mathcal{U}^T_n$. If $x\in X$, then
there is $y\in s$ with $(T^k(x),T^k(y))\in V$ for $0\leq k<n$, and so $x\in A_y$. Hence the sets $A_y$ with $y\in s$ cover $X$.

(2) Let $\mathcal{A}\subseteq\mathcal{U}^T_n$ be a finite cover of $X$. Choose a point $z_A$ in every nonempty $A\in\mathcal{A}$. Let
$x\in X$, let $A\in\mathcal{A}$ be a set that contains $x$, and let $W_0,\dots,W_{n-1}$ be members of $\mathcal{U}$ with
$A=\bigcap_{k<n}(T^k)^{-1}(W_k)$. For $0\leq k<n$ the points $T^k(x)$ and $T^k(z_A)$ belong to $W_k$, and so $(T^k(x),T^k(z_A))\in V$. Hence
the points $z_A$ form a $(V,n)$-dynamical cover of $X$ with at most $|\mathcal{A}|$ elements.
:::

:::{prf:theorem} Topological entropy by open covers
:label: thm-entropy-by-open-covers

Let $X$ be a uniform space, and let $T\colon X\to X$ be a map.

1. We have $h(T,X)\leq h_{\mathrm{open}}(T)$.
1. If $X$ is compact, then $h_{\mathrm{open}}(T)=h(T,X)$.
:::

:::{prf:proof}
(1) Let $U$ be an entourage. By {prf:ref}`prop-entourage-bases`(2) and {prf:ref}`prop-uniform-topology`(3) there is an open and symmetric
entourage $V$ with $V\circ V\subseteq U$. Let $\mathcal{U}$ be the set of all sets $V(x)=\{y:(x,y)\in V\}$ with $x\in X$. They are open, as
the inverse images of $V$ under the continuous maps $y\mapsto(x,y)$ ({prf:ref}`prop-product-sections`), and $x\in V(x)$. So $\mathcal{U}$ is
an open cover of $X$. If $a,b\in V(x)$, then $(a,x)$ and $(x,b)$ belong to the symmetric relation $V$, and so $(a,b)\in U$. Hence
$\mathrm{cov}_n(T,X,U)\leq N(\mathcal{U}^T_n)$ for all $n$ by {prf:ref}`prop-open-covers-and-entourages`(2), and
$h_{\mathrm{cov}}(T,X,U)\leq h_{\mathrm{open}}(T,\mathcal{U})\leq h_{\mathrm{open}}(T)$. Take the supremum over $U$.

(2) Let $\mathcal{U}$ be an open cover of $X$. By {prf:ref}`thm-lebesgue-uniform` there is an entourage $V$ such that for every $y\in X$ the
set $V(y)=\{x:(x,y)\in V^{-1}\}$ is contained in a member of $\mathcal{U}$. The relation $V^{-1}$ is an entourage. By
{prf:ref}`prop-open-covers-and-entourages`(1) we have $N(\mathcal{U}^T_n)\leq\mathrm{cov}_n(T,X,V^{-1})$ for all $n$. So
$h_{\mathrm{open}}(T,\mathcal{U})\leq h_{\mathrm{cov}}(T,X,V^{-1})\leq h(T,X)$. Take the supremum over $\mathcal{U}$, and use (1).
:::

On a space $X$ that is not compact the entropy by open covers is $+\infty$ for every map $T$. Indeed, $X$ has an open cover $\mathcal{U}$
without a finite subcover. So $N(\mathcal{U}^T_1)=\infty$, and $N(\mathcal{U}^T_n)=\infty$ for all $n\geq1$ by
{prf:ref}`prop-numbers-of-joined-covers`(2). By contrast, the identity map of the interval $(0,1)$ with the metric $|x-y|$ has the
topological entropy $h(\mathrm{id},(0,1))=0$ ({prf:ref}`cor-entropy-of-nonexpansive-maps`(2)).

The number $h_{\mathrm{open}}(T)$ is defined by the map $T$ and the topology of $X$ alone. So on compact spaces the topological entropy is
an invariant of topological conjugacy. This holds for the entropy on subsets as well.

:::{prf:corollary} Topological invariance
:label: cor-topological-invariance-of-entropy

Let $X$ and $Y$ be compact uniform spaces, let $S\colon X\to X$ and $R\colon Y\to Y$ be maps, and let $\varphi\colon X\to Y$ be a
homeomorphism with $\varphi\circ S=R\circ\varphi$. Then $h(R,\varphi(F))=h(S,F)$ and $h^-(R,\varphi(F))=h^-(S,F)$ for every $F\subseteq X$.
:::

:::{prf:proof}
By {prf:ref}`thm-heine-cantor`(1) the maps $\varphi$ and $\varphi^{-1}$ are uniformly continuous, and
$\varphi^{-1}\circ R=S\circ\varphi^{-1}$. So {prf:ref}`cor-entropy-semiconjugacy`(1), applied to $\varphi$ and to $\varphi^{-1}$, gives both
inequalities.
:::

With $\varphi=\mathrm{id}_X$ this says that all metrics that induce the topology of a compact metrizable space give the same entropy. By
{prf:ref}`ex-entropy-depends-on-the-metric` this fails on spaces that are not compact.

(sec-entropy-at-one-scale)=
## Finite windows and expansive maps

The entropy is a supremum over all entourages, but for some maps one entourage $V$ suffices. This happens if points that are not close to
each other are separated by $V$ within a bounded time. Then every net for a finer entourage gives a net for $V$ and a slightly longer time,
and the additional time does not change the growth rate.

:::{prf:proposition} Nets and windows of times
:label: prop-nets-and-windows

Let $X$ be a set, let $U$ and $V$ be relations on $X$, and let $n,N\in\mathbb{N}$.

1. Let $T\colon X\to X$ be a map such that $(x,y)\in U$ for all $x,y\in X$ with $(T^i(x),T^i(y))\in V$ for $0\leq i\leq N$. Then
   $\mathrm{net}_n(T,F,U)\leq\mathrm{net}_{n+N}(T,F,V)$ for every $F\subseteq X$.
1. Let $T\colon X\to X$ be a bijective map such that $(x,y)\in U$ for all $x,y\in X$ with $(T^i(x),T^i(y))\in V$ for $-N\leq i\leq N$. Then
   $\mathrm{net}_n(T,X,U)\leq\mathrm{net}_{n+2N}(T,X,V)$.
:::

:::{prf:proof}
(1) Let $x,z\in X$ with $(x,z)\in V^T_{n+N}$, and let $0\leq j<n$. For $0\leq i\leq N$ we have $i+j<n+N$, and so
$(T^i(T^j(x)),T^i(T^j(z)))\in V$. Hence $(T^j(x),T^j(z))\in U$. This shows that $V^T_{n+N}\subseteq U^T_n$. So every finite
$(U,n)$-dynamical net in $F$ is a $(V,n+N)$-dynamical net in $F$.

(2) Let $s$ be a finite $(U,n)$-dynamical net in $X$. We show that $T^{-N}(s)$ is a $(V,n+2N)$-dynamical net. It has as many elements as
$s$. Let $x\in s$, and let $z\in X$ with $(T^{-N}(x),z)\in V^T_{n+2N}$. Put $w=T^N(z)$. For $0\leq j<n$ and $-N\leq i\leq N$ we have
$0\leq i+j+N<n+2N$, and so the pair

$$
\bigl(T^{i+j+N}(T^{-N}(x)),T^{i+j+N}(z)\bigr)=\bigl(T^i(T^j(x)),T^i(T^j(w))\bigr)
$$

belongs to $V$. Hence $(T^j(x),T^j(w))\in U$ for $0\leq j<n$, that is, $(x,T^N(z))\in U^T_n$. So if $z$ belongs to the sets
$V^T_{n+2N}(T^{-N}(x))$ and $V^T_{n+2N}(T^{-N}(x'))$ with $x,x'\in s$, then $T^N(z)$ belongs to $U^T_n(x)$ and to $U^T_n(x')$, and $x=x'$.
:::

:::{prf:theorem} Entropy at one scale
:label: thm-entropy-at-one-scale

Let $X$ be a uniform space, let $T\colon X\to X$ be a map, let $F\subseteq X$, and let $V$ be an entourage of $X$. Suppose that $X$ has a
fundamental system $\mathcal{B}$ of entourages such that for every $U\in\mathcal{B}$ there is $N\in\mathbb{N}$ with
$\mathrm{net}_n(T,F,U)\leq\mathrm{net}_{n+N}(T,F,V)$ for all $n\in\mathbb{N}$.

1. We have $h(T,F)=h_{\mathrm{net}}(T,F,V)$.
1. If $F$ is compact and $T(F)\subseteq F$, then $h(T,F)<+\infty$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-entropy-nets` we have $h_{\mathrm{net}}(T,F,V)\leq h(T,F)$. Conversely, let $U\in\mathcal{B}$, and let $N$ be the
number that belongs to $U$ by assumption. The numbers $\mathrm{net}_n(T,F,V)$ do not decrease with $n$ ({prf:ref}`prop-cover-numbers`(1)).
So by {prf:ref}`lem-growth-rates-along-sequences`, applied to $m_n=n+N$, we have

$$
h_{\mathrm{net}}(T,F,U)\leq\limsup_{n\to\infty}\frac1n\log\mathrm{net}_{n+N}(T,F,V)=h_{\mathrm{net}}(T,F,V).
$$

Take the supremum over $U\in\mathcal{B}$. It is $h(T,F)$ by {prf:ref}`prop-nets-and-fundamental-systems`.

(2) By {prf:ref}`prop-covers-nets`(1) and {prf:ref}`prop-entropy-compact`(2) we have
$h_{\mathrm{net}}(T,F,V)\leq h_{\mathrm{cov}}(T,F,V)<+\infty$.
:::

The cover entropy of $V$ has the same value, because $h_{\mathrm{net}}(T,F,V)\leq h_{\mathrm{cov}}(T,F,V)\leq h(T,F)$. For an expansive
homeomorphism of a compact metric space, and for a positively expansive continuous map of such a space, the hypothesis of the theorem holds
if $V$ is given by a radius that is at most an expansive constant of the map.

:::{prf:theorem} Entropy of expansive maps
:label: thm-entropy-of-expansive-maps

Let $X$ be a compact metric space, let $\delta>0$, and let $T$ be a homeomorphism of $X$ onto itself that is expansive with the constant
$\delta$, or a continuous map of $X$ into itself that is positively expansive with the constant $\delta$. Then $h(T,X)<+\infty$, and for
every $\varepsilon$ with $0<\varepsilon\leq\delta$ we have

$$
h(T,X)=h_{\mathrm{net}}(T,X,\overline U_\varepsilon)\qquad\text{with}\qquad\overline U_\varepsilon=\{(x,y):d(x,y)\leq\varepsilon\}.
$$
:::

:::{prf:proof}
By {prf:ref}`prop-expansive-constants`(2) the map $T$ is expansive, or positively expansive, with the constant $\varepsilon$. Let $\eta>0$,
and let $U=\{(x,y):d(x,y)<\eta\}$. By {prf:ref}`cor-finite-windows-for-maps` there is $N\in\mathbb{N}$ such that $(x,y)\in U$ for all
$x,y\in X$ with $d(T^i(x),T^i(y))\leq\varepsilon$ for $-N\leq i\leq N$ in the first case, and for $0\leq i\leq N$ in the second case. So
$\mathrm{net}_n(T,X,U)\leq\mathrm{net}_{n+2N}(T,X,\overline U_\varepsilon)$ for all $n$ in the first case, and
$\mathrm{net}_n(T,X,U)\leq\mathrm{net}_{n+N}(T,X,\overline U_\varepsilon)$ in the second case, by {prf:ref}`prop-nets-and-windows`. The sets
$U$ with $\eta>0$ form a fundamental system of entourages ({prf:ref}`prop-metric-balls`(5)). So both claims follow from
{prf:ref}`thm-entropy-at-one-scale`, applied to $F=X$ and $V=\overline U_\varepsilon$.
:::

So a homeomorphism of a compact metric space with infinite entropy is not expansive. For the maps of the theorem the growth rate at the
scale $\varepsilon$ is a limit, and it can be computed by spanning and by separated sets as well.

:::{prf:corollary} Spanning and separated sets with one radius
:label: cor-entropy-of-expansive-maps-by-spanning-sets

Let $X$ be a compact metric space, let $0<\varepsilon\leq\delta$, and let $T$ be a homeomorphism of $X$ onto itself that is expansive with
the constant $\delta$, or a continuous map of $X$ into itself that is positively expansive with the constant $\delta$. Then

$$
h(T,X)=\lim_{n\to\infty}\frac1n\log r_n(\varepsilon,X)=\lim_{n\to\infty}\frac1n\log s_n(\varepsilon,X).
$$
:::

:::{prf:proof}
Let $\overline U_\varepsilon=\{(x,y):d(x,y)\leq\varepsilon\}$. The map $T$ is expansive, or positively expansive, with the constant
$\varepsilon$ ({prf:ref}`prop-expansive-constants`(2)). So by {prf:ref}`cor-finite-windows-for-maps` and {prf:ref}`prop-nets-and-windows`
there is for every $\eta>0$ a number $M\in\mathbb{N}$ such that $\mathrm{net}_n(T,X,U)\leq\mathrm{net}_{n+M}(T,X,\overline U_\varepsilon)$
for all $n$, where $U=\{(x,y):d(x,y)<\eta\}$. By {prf:ref}`lem-growth-rates-along-sequences` and {prf:ref}`prop-cover-numbers`(1) we get
$h^-_{\mathrm{net}}(T,X,U)\leq h^-_{\mathrm{net}}(T,X,\overline U_\varepsilon)$. These sets $U$ form a fundamental system of entourages
({prf:ref}`prop-metric-balls`(5)). So $h^-(T,X)\leq h^-_{\mathrm{net}}(T,X,\overline U_\varepsilon)$ by
{prf:ref}`prop-nets-and-fundamental-systems`. By {prf:ref}`thm-entropy-inf-sup` the left-hand side is $h(T,X)$.

By {prf:ref}`prop-covers-nets`(1), {prf:ref}`prop-dynamical-pseudometrics`(2), and {prf:ref}`thm-covering-packing` for the metric $d^T_n$ we
have

$$
\mathrm{net}_n(T,X,\overline U_\varepsilon)\leq r_n(\varepsilon,X)\leq s_n(\varepsilon,X)\leq r_n(\tfrac\varepsilon2,X)
=\mathrm{cov}_n(T,X,\overline U_{\varepsilon/2}).
$$

Divide the logarithms by $n$. By the first part the lower limit of the first term is at least $h(T,X)$, and the upper limit of the last term
is $h_{\mathrm{cov}}(T,X,\overline U_{\varepsilon/2})\leq h(T,X)$. So the terms in between converge to $h(T,X)$.
:::

An expansive map separates its periodic points from each other. So the growth rate of their number in a set is at most the entropy on this
set. For this the space need not be compact, and the map need not be continuous.

:::{prf:proposition} Periodic points and entropy
:label: prop-periodic-points-and-entropy

Let $X$ be a metric space, let $\delta>0$, and let $T\colon X\to X$ be a map that is positively expansive with the constant $\delta$, or a
bijective map that is expansive with the constant $\delta$. Let $F\subseteq X$, and for $n\geq1$ let $p_n(F)\in\mathbb{N}\cup\{\infty\}$ be
the number of the points $x\in F$ with $T^n(x)=x$. Then $p_n(F)\leq s_n(\delta,F)$ for all $n\geq1$, and

$$
\limsup_{n\to\infty}\frac1n\log p_n(F)\leq h(T,F).
$$
:::

:::{prf:proof}
Let $x$ and $y$ be different points of $F$ with $T^n(x)=x$ and $T^n(y)=y$. There is $k\in\mathbb{N}$, or $k\in\mathbb{Z}$ if $T$ is
expansive, with $d(T^k(x),T^k(y))>\delta$. Let $r$ be the remainder of $k$ modulo $n$. Then $T^k(x)=T^r(x)$ and $T^k(y)=T^r(y)$. Since
$0\leq r<n$, we get $d^T_n(x,y)>\delta$. So the points $x\in F$ with $T^n(x)=x$ form an $(n,\delta)$-separated set, and
$p_n(F)\leq s_n(\delta,F)$. The upper limit of $\frac1n\log s_n(\varepsilon,F)$ for $n\to\infty$ is a nonincreasing function of
$\varepsilon$. So for $\varepsilon=\delta$ it is at most its limit for $\varepsilon\to0$, which is $h(T,F)$ by
{prf:ref}`thm-entropy-by-spanning-and-separated-sets`.
:::

For $F=X$ this is a bound for the number of all points $x$ with $T^n(x)=x$. It says something only if $X$ is totally bounded, since
otherwise $h(T,X)=+\infty$ ({prf:ref}`prop-entropy-on-sets-that-are-not-totally-bounded`). The inequality can be strict. The map
$x\mapsto2x$ of $\mathbb{R}$ is expansive for the metric $|x-y|$ ({prf:ref}`ex-expansive-maps`(2)), and its only periodic point is $0$. So
for $F=[0,1]$ we have $p_n(F)=1$ for all $n$, and the left-hand side is $0$, but $h(T,F)=\log2$ by
{prf:ref}`ex-entropy-depends-on-the-metric`(1). For a toral endomorphism whose matrix has no eigenvalue of absolute value $1$ the numbers
$\frac1n\log p_n(X)$ converge to the entropy ({prf:ref}`cor-entropy-and-periodic-points-of-toral-endomorphisms`(2)).

(sec-entropy-and-lipschitz-maps)=
## Lipschitz maps

A $K$-Lipschitz map with $K\geq1$ increases a distance in $k$ steps at most by the factor $K^k$. So two points whose distance is at most
$K^{-n}\varepsilon$ have orbit segments of length $n$ that stay $\varepsilon$-close, and the growth of the covering numbers of a set for
small radii gives a bound for the entropy on it.

:::{prf:proposition} Exponential bounds for distances
:label: prop-entropy-and-exponential-bounds

Let $X$ be a pseudometric space, let $T\colon X\to X$ be a map, let $F\subseteq X$, and let $L\geq1$ be a number such that
$d(T^k(x),T^k(y))\leq L^kd(x,y)$ for all $x,y\in F$ and $k\in\mathbb{N}$. Suppose that there are real numbers $C,D\geq0$ such that
$N_\varepsilon(F)\leq C\varepsilon^{-D}$ for all $\varepsilon$ with $0<\varepsilon\leq1$. Then $h(T,F)\leq D\log L$.
:::

:::{prf:proof}
If $F$ is empty, then $h(T,F)=-\infty$ ({prf:ref}`prop-entropy-basic`(1)). So let $F$ be nonempty. Then $C>0$, since $N_1(F)\geq1$. Let
$0<\varepsilon\leq1$ and $n\in\mathbb{N}$, and put $\varepsilon'=L^{-n}\varepsilon$, so that $0<\varepsilon'\leq1$. There is an
$\varepsilon'$-net $G\subseteq F$ for $F$ with $N_{\varepsilon'}(F)$ elements. Let $x\in F$, and let $y\in G$ with $d(x,y)\leq\varepsilon'$.
For $0\leq k<n$ we have $d(T^k(x),T^k(y))\leq L^kd(x,y)\leq L^n\varepsilon'=\varepsilon$. So $G$ is a
$(\overline U_\varepsilon,n)$-dynamical cover of $F$ for $\overline U_\varepsilon=\{(x,y):d(x,y)\leq\varepsilon\}$, and

$$
\mathrm{cov}_n(T,F,\overline U_\varepsilon)\leq N_{\varepsilon'}(F)\leq C(L^{-n}\varepsilon)^{-D}=C\varepsilon^{-D}L^{nD}.
$$

Hence $h_{\mathrm{cov}}(T,F,\overline U_\varepsilon)\leq D\log L$. This holds for all $\varepsilon$ with $0<\varepsilon\leq1$, and
{prf:ref}`thm-entropy-over-small-radii` gives the claim.
:::

:::{prf:theorem} Entropy of Lipschitz maps
:label: thm-entropy-of-lipschitz-maps

Let $X$ be a pseudometric space, let $T\colon X\to X$ be a map, let $F\subseteq X$ with $T(F)\subseteq F$, and let $K\geq0$ be a number such
that $T$ is $K$-Lipschitz on $F$. Suppose that there are real numbers $C,D\geq0$ such that $N_\varepsilon(F)\leq C\varepsilon^{-D}$ for all
$\varepsilon$ with $0<\varepsilon\leq1$. Then $h(T,F)\leq D\,\log^+K$.
:::

:::{prf:proof}
The restriction of $T$ to $F$ is a $K$-Lipschitz map of $F$ into itself. By {prf:ref}`prop-lipschitz-maps`(2) we have
$d(T^k(x),T^k(y))\leq K^kd(x,y)\leq L^kd(x,y)$ for $L=\max(1,K)$ and for all $x,y\in F$ and $k\in\mathbb{N}$. Since $\log L=\log^+K$, the
claim follows from {prf:ref}`prop-entropy-and-exponential-bounds`.
:::

For given $D$ there is a number $C$ as in the hypothesis if and only if $F$ is bounded and has the covering exponent $D$ with some constant
({prf:ref}`def-covering-exponent`). Indeed, a set with $N_1(F)<\infty$ is bounded, we have $N_\varepsilon(F)\leq N_1(F)$ for
$\varepsilon\geq1$, and $N_\varepsilon(F)\leq1$ if $\varepsilon$ is at least the diameter of $F$ ({prf:ref}`prop-covering-numbers`(1) and
(2)). For a nonempty set $F$ the infimum of the exponents $D$ that are possible here is the upper metric dimension of $F$
([](#sec-covering-numbers)), which is also called the upper box dimension. If the map is Lipschitz on the whole space, then the set $F$ need
not be invariant.

:::{prf:corollary} Entropy and metric dimension
:label: cor-entropy-and-metric-dimension

Let $X$ be a pseudometric space, let $K\geq0$, and let $T\colon X\to X$ be a $K$-Lipschitz map. Let $F\subseteq X$ be a nonempty set for
which the number

$$
b=\limsup_{\varepsilon\to0}\frac{\log N_\varepsilon(F)}{\log\frac1\varepsilon}\in[0,+\infty]
$$

is finite. Then $h(T,F)\leq b\,\log^+K$.
:::

:::{prf:proof}
Let $D>b$. There is $\varepsilon_0$ with $0<\varepsilon_0<1$ and $N_\varepsilon(F)\leq\varepsilon^{-D}$ for
$0<\varepsilon\leq\varepsilon_0$. For $\varepsilon_0\leq\varepsilon\leq1$ we have $N_\varepsilon(F)\leq N_{\varepsilon_0}(F)$ by
{prf:ref}`prop-covering-numbers`(2). So $N_\varepsilon(F)\leq C\varepsilon^{-D}$ for $0<\varepsilon\leq1$ with
$C=\max(1,N_{\varepsilon_0}(F))$. For $L=\max(1,K)$ we have $d(T^k(x),T^k(y))\leq L^kd(x,y)$ for all $x,y\in X$ and $k\in\mathbb{N}$ by
{prf:ref}`prop-lipschitz-maps`(2). So $h(T,F)\leq D\log L=D\log^+K$ by {prf:ref}`prop-entropy-and-exponential-bounds`. This holds for every
$D>b$.
:::

By {prf:ref}`ex-entropy-depends-on-the-metric`(1) the bound is attained for the map $x\mapsto2x$ of $\mathbb{R}$ and the interval $[0,1]$,
where $K=2$ and $b=1$.

:::{prf:corollary} Bounded sets in Euclidean spaces
:label: cor-entropy-of-lipschitz-maps-in-euclidean-spaces

Let $m\geq1$, let $\mathbb{R}^m$ carry the metric of a norm, let $F\subseteq\mathbb{R}^m$ be nonempty and bounded, and let $K\geq0$. If
$T\colon F\to F$ is a $K$-Lipschitz map, then $h(T,F)\leq m\,\log^+K$. In particular the entropy of $T$ is finite.
:::

:::{prf:proof}
Let $\|\cdot\|$ be the norm. By {prf:ref}`thm-finite-dimensional-norms` it is equivalent to the maximum norm. So there are $c>0$ and
$\rho>0$ with $\|x\|\leq c\max_i|x_i|$ for all $x\in\mathbb{R}^m$ and $F\subseteq[-\rho,\rho]^m$. Let $0<\varepsilon\leq1$, and let $q$ be
the least integer with $q\geq\frac{2c\rho}\varepsilon$. Divide $[-\rho,\rho]^m$ into $q^m$ cubes with sides of length
$\frac{2\rho}q\leq\frac\varepsilon c$. Two points of the same cube have a distance of at most $\varepsilon$ for $\|\cdot\|$. Choose a point
of $F$ in every cube that meets $F$. These points form an $\varepsilon$-net for $F$, and so

$$
N_\varepsilon(F)\leq q^m\leq\Bigl(\frac{2c\rho}\varepsilon+1\Bigr)^m\leq(2c\rho+1)^m\varepsilon^{-m}.
$$

Now {prf:ref}`thm-entropy-of-lipschitz-maps` applies to the space $F$, to $C=(2c\rho+1)^m$, and to $D=m$.
:::

% history

Adler, Konheim, and McAndrew introduced topological entropy in 1965, for continuous maps of compact spaces and by means of open covers. They
take the least number of sets in a subcover, join a cover with its inverse images under the powers of the map, and show that the growth rate
of the numbers for the joined covers is a limit (Definitions 1 to 3 and Property 8, pp. 309–310 of {cite}`AdlerKonheimMcAndrew1965`). They
prove that the entropy is an invariant of topological conjugacy (Theorem 1, p. 311 of {cite}`AdlerKonheimMcAndrew1965`), and they find the
entropy $0$ for the isometries of a compact metric space onto itself, for the homeomorphisms of such a space whose powers are
equicontinuous, and for the homeomorphisms of the circle (Examples 1, 1a, and 2, pp. 314–315 of {cite}`AdlerKonheimMcAndrew1965`). Walters's
book deduces the case of the homeomorphisms of a compact interval from the case of the circle (Theorem 7.14 and Corollary 7.14.1, pp.
179–181 of {cite}`Walters1982`). For continuous piecewise monotone maps of a closed subset of an interval into itself, Misiurewicz and
Szlenk announced in 1977 and proved in 1980 that the entropy is the growth rate of the numbers $c_n$, where $c_n$ is the least number of
intervals that cover the set and on each of which the $n$th iterate is monotone (Theorem 1, p. 302 of {cite}`MisiurewiczSzlenk1977`),
(Theorem 1, p. 48 of {cite}`MisiurewiczSzlenk1980`). For a continuous monotone map all these numbers are $1$, and so the entropy is $0$.

In 1970 Dinaburg expressed the entropy of a homeomorphism of a compact metric space through the metrics $d^T_n$ and their
$\varepsilon$-entropy, and credited the idea to Kolmogorov, who had not published it (Theorem 1, p. 19 of {cite}`Dinaburg1970`). The proof
appeared in 1971 (Theorem 1.2, p. 344 of {cite}`Dinaburg1971`). In the same year Bowen defined the entropy of a uniformly continuous map of
a metric space, compact or not, as the supremum of its entropies on the compact subsets, which are computed by spanning or by separated
sets. This number is the Bowen entropy ({prf:ref}`prop-entropy-metric`). On a space that is not compact it can be less than the entropy on
the whole space, which this page writes as $h(T,X)$. Bowen compared the numbers of spanning and of separated sets, showed that uniformly
equivalent metrics give the same Bowen entropy, and noted that on a compact metric space it is the entropy by open covers (Lemma 1,
Definition 2, Proposition 3, and the remark after it, pp. 402–403 of {cite}`Bowen1971`). Hood carried this over to uniform spaces in 1974
and stated the agreement with open covers for compact uniform spaces (Section 2, pp. 633–635 of {cite}`Hood1974`). Walters's book proves the
agreement for continuous maps of compact metric spaces (Theorems 7.7 and 7.8, pp. 173–174 of {cite}`Walters1982`). It also shows how the
Bowen entropy depends on the metric: for the map $x\mapsto2x$ of $(0,\infty)$ it is at least $\log2$ for the usual metric, and it is $0$ for
another metric with the same topology, for which the map is an isometry (Remark 15, p. 171 of {cite}`Walters1982`). The statements for
arbitrary maps and for arbitrary subsets of uniform spaces have the form that they have in Tau Ceti.

In 1968 Conze treated the expansive homeomorphisms and the positively expansive continuous maps of a compact metric space. On the model of
the generating partitions of ergodic theory he introduced generators: open covers whose images under the powers of the homeomorphism, or
whose inverse images under the iterates of the map, separate the points. He stated without proof that there is a generator if and only if
the homeomorphism is expansive or the map is positively expansive, respectively (Definition 2 and Proposition, pp. A149–A150 of
{cite}`Conze1968`). He proved that an open cover gives the entropy alone if the diameters of its successive joins tend to $0$, and he
deduced that the entropy of these maps is finite and not less than the upper growth rate of the number of fixed points of the $n$th iterate
(Lemma and Theorem, pp. A150–A151 of {cite}`Conze1968`). This is {prf:ref}`prop-periodic-points-and-entropy` for $F=X$ and for continuous
maps of compact metric spaces. Bowen and Walters ascribe the inequality for expansive homeomorphisms to Conze, among others (p. 180 of
{cite}`BowenWalters1972`), and Walters's book proves it (Theorem 8.16, p. 203 of {cite}`Walters1982`).

In 1969 Keynes and Robertson characterised the expansive homeomorphisms of compact Hausdorff spaces by the existence of a generator, an open
cover whose images under the powers of the homeomorphism separate the points (Definition 2.4, p. 52, and Theorem 3.2, p. 55 of
{cite}`KeynesRobertson1969`). They proved that the entropy is given by this cover alone (Theorem 2.6, p. 53 of {cite}`KeynesRobertson1969`),
and so is finite (p. 56 of {cite}`KeynesRobertson1969`), and they noted that positively expansive continuous maps can be treated in the same
way, with the nonnegative powers (p. 58 of {cite}`KeynesRobertson1969`). Walters's book credits the characterisation to Reddy as well
(Theorem 5.22, p. 139 of {cite}`Walters1982`). That the entropy of an expansive homeomorphism of a compact metric space is found at one
fixed radius is credited by Bowen to Keynes and Robertson (pp. 323 and 328 of {cite}`Bowen1972EntropyExpansive`). Bowen called a continuous
map of a compact metric space entropy-expansive if there is $\varepsilon>0$ such that the entropy is $0$ on every set of points whose orbits
stay $\varepsilon$-close to a given orbit, and showed in 1972 that the entropy of such a map is the growth rate of the numbers
$r_n(\varepsilon,X)$ for this $\varepsilon$ (Theorem 2.4, p. 327 of {cite}`Bowen1972EntropyExpansive`). Walters's book treats expansive
homeomorphisms of compact metric spaces with generators, obtains the entropy from spanning and from separated sets whose radius is less than
a quarter of an expansive constant, and concludes that it is finite (Theorem 7.11 and Corollary 7.11.1, p. 177 of {cite}`Walters1982`).

Bounds by the dimension and the expansion of a map are known since 1965 for the entropy with respect to an invariant measure. In that year
Kushnirenko showed that a diffeomorphism of a compact $n$-dimensional Riemannian manifold that preserves the normalised Riemannian measure
has finite entropy, at most $n$ times the logarithm of a bound for the factor by which it enlarges $(n-1)$-dimensional areas (Theorem 1, p.
37 of {cite}`Kushnirenko1965`). Katok and Stepin wrote in 1967 that this was the first upper bound for the entropy of such maps (Section 12,
p. 100 of {cite}`KatokStepin1967`). As Dinaburg reports in a paper on maps of compact spaces, Krzyżewski proved in 1968 that the topological
entropy of a homeomorphism of a smooth manifold that satisfies a Lipschitz condition is finite {cite:p}`Krzyzewski1968`, (p. 338 of
{cite}`Dinaburg1971`); this note we have not seen. Bowen showed in 1971 that the Bowen entropy of a differentiable map $T$ of an
$m$-dimensional Riemannian manifold, compact or not, is at most $\max(0,m\log\sup_x\|dT_x\|)$. For the proof compact sets are spanned by the
images of grids whose mesh decreases exponentially with the length of the orbit segments (Proposition 12, pp. 407–408 of {cite}`Bowen1971`).
{prf:ref}`prop-entropy-and-exponential-bounds` rests on the same idea, with covering numbers in place of grids. The bound by the upper box
dimension, for Lipschitz maps of compact metric spaces, is in the textbook of Katok and Hasselblatt (Theorem 3.2.9, p. 124 of
{cite}`KatokHasselblatt1995`); an article of Sun ascribes it to Kushnirenko (Section 5, remark after Corollary 5.2 of {cite}`Sun2012`).

% formalisation-note

The formalisation links on this page point to Tau Ceti, in the directory `TauCeti/Dynamics` (by the Tau Ceti contributors; the author named
in the headers of `Equicontinuous.lean`, `Lipschitz.lean`, and `Metric.lean` is Claude), and to Mathlib for the growth rates and for the
nets of a fundamental system of entourages. Mathlib defines the topological entropy by dynamical covers and nets in uniform spaces, in the
directory `Mathlib/Dynamics/TopologicalEntropy` (by Damien Thomine and Pietro Monticone); it has neither the versions for metrics nor the
definition by open covers. The suprema of the net entropies are in `NetEntropy.lean` there. The growth rates along sequences are in
`Mathlib/Analysis/Asymptotics/ExpGrowth.lean` (by Damien Thomine). In Tau Ceti bounded covers and points are in
`TopologicalEntropy/Basic.lean`, equicontinuous iterates, $1$-Lipschitz maps, the identity, and rotations in `Entropy/Equicontinuous.lean`,
the dynamical pseudometrics in `TopologicalEntropy/DynamicalDistance.lean`, the limits over small radii in
`Entropy/Topological/Metric.lean`, open covers in `Entropy/Topological/OpenCover.lean`, windows of times and the entropy at one scale in
`TopologicalEntropy/Window.lean`, expansive maps in `Expansive/Entropy.lean`, and the bound for Lipschitz maps in `Entropy/Lipschitz.lean`.
There separated sets are sets of points whose dynamical balls are pairwise disjoint. Separated sets in the sense of
{prf:ref}`def-spanning-and-separated-sets`, sets that are not totally bounded, monotone maps, the dependence on the metric, refinements of
covers and the limits for joined covers, the topological invariance, the corollary on expansive maps by spanning sets, periodic points, maps
whose distances grow at most exponentially, and the bounds by the metric dimension and in $\mathbb{R}^m$ are not in these files. The
inequality from which {prf:ref}`cor-topological-invariance-of-entropy` follows is in Mathlib, and it is linked at
{prf:ref}`cor-entropy-semiconjugacy`.
