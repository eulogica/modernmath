(sec-metric-spaces)=
# Metric spaces

A pseudometric assigns to any two points of a set a distance in $[0,\infty)$ ({prf:ref}`def-metric-space`), and it defines a topology, whose open sets are the unions of open
balls ({prf:ref}`def-metric-topology`). This page treats balls, convergence, and continuity ({prf:ref}`prop-metric-balls` and {prf:ref}`prop-metric-convergence`), the distance
to a set ({prf:ref}`prop-distance-to-set`), and the pseudometrics on subsets, separation quotients, finite products, and sums. Pseudometric spaces are perfectly normal
({prf:ref}`thm-metric-perfectly-normal`) and paracompact ({prf:ref}`thm-stone-paracompact`), and for them separability, second countability, and the Lindelöf property are
equivalent ({prf:ref}`thm-separable-metric-spaces`).

The results are stated for pseudometrics where this is possible; they hold in particular for metrics. In a pseudometric space two different points can have distance $0$, and then they
have the same neighbourhoods. We write $B(x,r)$ for open balls and $B[x,r]$ for closed balls. Topological spaces whose topology comes from a metric, and products of infinitely many metric
spaces, are not studied here.

(sec-metric-balls)=
## Balls, convergence, and continuity

:::{prf:definition} Pseudometric, metric
:label: def-metric-space

Let $X$ be a set. A *pseudometric* on $X$ is a map $d\colon X\times X\to[0,\infty)$ such that
$$
d(x,x)=0,\qquad d(x,y)=d(y,x),\qquad d(x,z)\le d(x,y)+d(y,z)
$$
for all $x,y,z\in X$. The third condition is the *triangle inequality*. A *metric* on $X$ is a pseudometric with $d(x,y)>0$ for all $x\ne y$. A *pseudometric space* is a set with a
pseudometric, a *metric space* is a set with a metric, and $d(x,y)$ is the *distance* between $x$ and $y$. An *extended pseudometric* on $X$ is a map $d\colon X\times X\to[0,\infty]$ that satisfies the three conditions, and it is an *extended metric* if
$d(x,y)>0$ for all $x\ne y$.
:::

:::{prf:definition} Balls, topology of a pseudometric
:label: def-metric-topology

Let $d$ be a pseudometric, or an extended pseudometric, on a set $X$. For $x\in X$ and $r\in\mathbb{R}$ the sets
$$
\begin{aligned}
B(x,r)&=\{y\in X:d(x,y)<r\},\\
B[x,r]&=\{y\in X:d(x,y)\le r\},\\
S(x,r)&=\{y\in X:d(x,y)=r\}
\end{aligned}
$$
are the *open ball*, the *closed ball*, and the *sphere* with centre $x$ and radius $r$. The *topology of $d$* is the topology on $X$ in which a set $U$ is open if and only if for every
$x\in U$ there is $r>0$ with $B(x,r)\subseteq U$. A pseudometric space carries the topology of its pseudometric.
:::

:::{prf:proposition} Balls
:label: prop-metric-balls

Let $X$ be a pseudometric space, $x,y\in X$, and $r,s\in\mathbb{R}$.

1. If $d(x,y)+s\le r$, then $B(y,s)\subseteq B(x,r)$ and $B[y,s]\subseteq B[x,r]$. In particular, if $y\in B(x,r)$, then $B(y,r-d(x,y))\subseteq B(x,r)$. So open balls are open sets.
1. The sets $B(x,r)$ with $r>0$ form a fundamental system of neighbourhoods of $x$, and so do the sets $B(x,\frac1n)$ with $n\ge1$ and the sets $B[x,r]$ with $r>0$. In particular the open
   balls form a base of the topology, and $X$ is first countable.
1. Closed balls and spheres are closed sets. So $\overline{B(x,r)}\subseteq B[x,r]$, $\partial B(x,r)\subseteq S(x,r)$, and $\partial B[x,r]\subseteq S(x,r)$.
1. If $r+s\le d(x,y)$, then $B(x,r)\cap B(y,s)=\emptyset$; if $r+s<d(x,y)$, then $B[x,r]\cap B[y,s]=\emptyset$. Moreover $B[x,r]=\bigcap_{t>r}B(x,t)$ and $X=\bigcup_{n\in\mathbb{N}}B(x,n)$.
1. The sets $\{(a,b)\in X\times X:d(a,b)<\varepsilon\}$ with $\varepsilon>0$ form a fundamental system of entourages of a uniformity on $X$, the *uniformity of $d$*. Its topology is the topology of $d$.

:::

:::{prf:proof}
(1) If $d(y,z)<s$, then $d(x,z)\le d(x,y)+d(y,z)<d(x,y)+s\le r$. The second inclusion is proved in the same way. If $y\in B(x,r)$, take $s=r-d(x,y)>0$.

(2) By (1) the sets $B(x,r)$ with $r>0$ are open, and they contain $x$. By definition every open set that contains $x$ contains one of them. For $r>0$ choose $n>\frac1r$; then
$B(x,\frac1n)\subseteq B(x,r)$, and $B[x,\frac r2]\subseteq B(x,r)\subseteq B[x,r]$. This proves the first claim, and the second one follows.

(3) Let $y\notin B[x,r]$ and $s=d(x,y)-r>0$. If $z\in B(y,s)$, then $d(x,z)\ge d(x,y)-d(y,z)>r$. So $B(y,s)$ is disjoint from $B[x,r]$, and $B[x,r]$ is closed. The set
$S(x,r)=B[x,r]\setminus B(x,r)$ is closed too. As $B(x,r)$ is open and $B[x,r]$ is closed, we have $\partial B(x,r)=\overline{B(x,r)}\setminus B(x,r)\subseteq S(x,r)$ and
$\partial B[x,r]=B[x,r]\setminus\operatorname{int}(B[x,r])\subseteq B[x,r]\setminus B(x,r)$.

(4) If $z$ lies in the two open balls, then $d(x,y)\le d(x,z)+d(z,y)<r+s$; if $z$ lies in the two closed balls, then $d(x,y)\le r+s$. The other claims are clear.

(5) Let $V_\varepsilon$ be the set for $\varepsilon$. It contains the diagonal, it is equal to $V_\varepsilon^{-1}$, $V_\varepsilon\cap V_\delta=V_{\min(\varepsilon,\delta)}$, and
$V_{\varepsilon/2}\circ V_{\varepsilon/2}\subseteq V_\varepsilon$ by the triangle inequality. So the sets that contain some $V_\varepsilon$ form a uniformity. Its topology has the neighbourhoods
$V_\varepsilon(x)=B(x,\varepsilon)$ of $x$ as a fundamental system, and the claim follows from (2).
:::

:::{prf:proposition} Convergence and continuity
:label: prop-metric-convergence

Let $X$ and $Y$ be pseudometric spaces.

1. Let $f\colon I\to X$ be a map of a set $I$ with a filter $\mathcal{F}$. Then $f$ converges to
   $x\in X$ along $\mathcal{F}$ if and only if $\{i\in I:d(f(i),x)<\varepsilon\}\in\mathcal{F}$
   for every
   $\varepsilon>0$. In particular a sequence $(x_n)$ in $X$ converges to $x$ if and only if
   $d(x_n,x)\to0$.
1. Let $A\subseteq X$ and $x\in X$. Then $x\in\overline{A}$ if and only if for every
   $\varepsilon>0$ there is $a\in A$ with $d(x,a)<\varepsilon$, and if and only if some sequence
   in $A$ converges to $x$. So $A$ is dense in $X$ if and only if for every $x\in X$ and every
   $\varepsilon>0$ there is $a\in A$ with $d(x,a)<\varepsilon$.
1. A map $f\colon X\to Y$ is continuous at $x\in X$ if and only if for every $\varepsilon>0$ there
   is $\delta>0$ such that $d(f(x),f(x'))<\varepsilon$ for all $x'\in X$ with $d(x,x')<\delta$.
   This is the case if and only if $(f(x_n))$ converges to $f(x)$ for every sequence $(x_n)$ in
   $X$ that converges to $x$.
1. A map $f\colon X\to Y$ is uniformly continuous, for the uniformities of the pseudometrics, if
   and only if for every $\varepsilon>0$ there is $\delta>0$ such that $d(f(x),f(x'))<\varepsilon$
   for all
   $x,x'\in X$ with $d(x,x')<\delta$.
1. Two pseudometrics on a set have the same topology if and only if the same sequences converge to
   the same points for both.

:::

:::{prf:proof}
By {prf:ref}`prop-metric-balls` the balls $B(x,\varepsilon)$ with $\varepsilon>0$ form a fundamental system of neighbourhoods of $x$, and the sets $\{(a,b):d(a,b)<\varepsilon\}$ form a
fundamental system of entourages. This proves (1), (4), and the first equivalences of (2) and (3).

(2) If $x\in\overline{A}$, choose $a_n\in A$ with $d(x,a_n)<\frac1{n+1}$; then $(a_n)$ converges to $x$. The converse is clear.

(3) If $f$ is continuous at $x$ and $(x_n)$ converges to $x$, then $(f(x_n))$ converges to $f(x)$. If $f$ is not continuous at $x$, there is $\varepsilon>0$ such that for every $n$ there is $x_n$ with
$d(x,x_n)<\frac1{n+1}$ and $d(f(x),f(x_n))\ge\varepsilon$. Then $(x_n)$ converges to $x$ and $(f(x_n))$ does not converge to $f(x)$.

(5) By (2) the convergent sequences and their limits determine the closures of all sets.
:::

:::{prf:proposition} The distance as a function
:label: prop-distance-function

Let $X$ be a pseudometric space.

1. For all $x,x',y,y'\in X$ we have $|d(x,y)-d(x',y)|\le d(x,x')$ and
   $|d(x,y)-d(x',y')|\le d(x,x')+d(y,y')$. For all $x_0,\dots,x_n\in X$ we have
   $d(x_0,x_n)\le\sum_{i=0}^{n-1}d(x_i,x_{i+1})$.
1. The map $d\colon X\times X\to\mathbb{R}$ is continuous, and even uniformly continuous. So
   $d(x_n,y_n)\to d(x,y)$ for sequences $x_n\to x$ and $y_n\to y$ in $X$.
1. Let $T$ be a topological space. A map $f\colon T\to X$ is continuous if and only if the
   function $(s,t)\mapsto d(f(s),f(t))$ is continuous on $T\times T$, and if and only if the
   function $t\mapsto d(f(t),x)$ is continuous on $T$ for every $x\in X$. So the topology of
   $d$ is the coarsest topology on $X$ for which all the functions $y\mapsto d(y,x)$ with
   $x\in X$ are continuous.

:::

:::{prf:proof}
(1) By the triangle inequality $d(x,y)\le d(x,x')+d(x',y)$ and $d(x',y)\le d(x',x)+d(x,y)$. This is the first inequality. The second one follows, because
$|d(x,y)-d(x',y')|\le|d(x,y)-d(x',y)|+|d(x',y)-d(x',y')|$, and the last one follows by induction on $n$.

(2) If $d(x,x')<\frac\varepsilon2$ and $d(y,y')<\frac\varepsilon2$, then $|d(x,y)-d(x',y')|<\varepsilon$ by (1).

(3) If $f$ is continuous, then so is $(s,t)\mapsto(f(s),f(t))$ ({prf:ref}`prop-product-continuity`), and $(s,t)\mapsto d(f(s),f(t))$ is continuous by (2)
({prf:ref}`prop-continuous-composition`). In the same way $t\mapsto d(f(t),x)$ is continuous for every $x\in X$. Suppose that one of the two conditions holds, and let $t_0\in T$ and $x=f(t_0)$. In
both cases $t\mapsto d(f(t),x)$ is continuous, with the value $0$ at $t_0$. So $f^{-1}(B(x,\varepsilon))$ is a neighbourhood of $t_0$ for every $\varepsilon>0$, and $f$ is continuous at $t_0$. For the last claim,
let $\mathcal{T}$ be a topology on $X$ for which all these functions are continuous. The identity map from $(X,\mathcal{T})$ to $X$ with the topology of $d$ is continuous by the second criterion.
:::

(sec-distance-to-set)=
## Distance to a set and normality

:::{prf:definition} Distance to a set
:label: def-distance-to-set

Let $X$ be a pseudometric space, $x\in X$, and $A\subseteq X$ a nonempty set. The *distance of $x$ to $A$* is

$$
d(x,A)=\inf\{d(x,a):a\in A\}
$$
:::

:::{prf:proposition} Distance to a set
:label: prop-distance-to-set

Let $X$ be a pseudometric space, $A\subseteq X$ a nonempty set, and $x,y\in X$.

1. We have $|d(x,A)-d(y,A)|\le d(x,y)$. In particular the function $x\mapsto d(x,A)$ is continuous on $X$.
1. We have $\overline{A}=\{x\in X:d(x,A)=0\}$ and $d(x,\overline{A})=d(x,A)$.
1. The ball $B(x,d(x,A))$ is disjoint from $A$.

:::

:::{prf:proof}
(1) For $a\in A$ we have $d(x,A)\le d(x,a)\le d(x,y)+d(y,a)$. So $d(x,A)\le d(x,y)+d(y,A)$, and in the same way $d(y,A)\le d(x,y)+d(x,A)$. The continuity follows from
{prf:ref}`prop-metric-convergence`(3).

(2) The first claim is {prf:ref}`prop-metric-convergence`(2). As $A\subseteq\overline{A}$, we have $d(x,\overline{A})\le d(x,A)$. For $b\in\overline{A}$ we have $d(b,A)=0$, so
$d(x,A)\le d(x,b)$ by (1). Hence $d(x,A)\le d(x,\overline{A})$.

(3) If $a\in A$, then $d(x,a)\ge d(x,A)$.
:::

:::{prf:theorem} Pseudometric spaces are perfectly normal
:label: thm-metric-perfectly-normal

Let $X$ be a pseudometric space.

1. If $A$ and $B$ are disjoint closed subsets of $X$, there is a continuous function $f\colon X\to[0,1]$ with $A=f^{-1}(0)$ and $B=f^{-1}(1)$. In particular $X$ is perfectly normal.
1. Two points $x,y\in X$ are inseparable if and only if $d(x,y)=0$. The following are equivalent: $d$ is a metric; $X$ is a $T_0$ space; $X$ is a Hausdorff space; $X$ is a $T_6$ space.

:::

:::{prf:proof}
(1) If $A$ and $B$ are not empty, let $f(x)=d(x,A)/(d(x,A)+d(x,B))$. The denominator is not $0$, because no point lies in $\overline{A}\cap\overline{B}=A\cap B$, and $f$ has the required
properties by {prf:ref}`prop-distance-to-set`. If $A\ne\emptyset$ and $B=\emptyset$, let $f(x)=\frac12\min(1,d(x,A))$; if $A=\emptyset$ and $B\ne\emptyset$, let
$f(x)=1-\frac12\min(1,d(x,B))$; and if both sets are empty, let $f$ be constant with value $\frac12$. The open sets $f^{-1}([0,\frac12))$ and $f^{-1}((\frac12,1])$ are disjoint and contain $A$ and $B$, so $X$ is
normal. As $A$ is the intersection of the open sets $f^{-1}([0,\frac1n))$ with $n\ge1$, it is a $G_\delta$ set.

(2) By {prf:ref}`prop-metric-convergence`(2) we have $\overline{\{y\}}=\{x:d(x,y)=0\}$. So $x$ and $y$ lie in the closures of each other if and only if $d(x,y)=0$, and $X$ is a $T_0$ space if and
only if $d$ is a metric. If $d$ is a metric, $X$ is a perfectly normal $T_0$ space by (1), that is, a $T_6$ space, and it is a Hausdorff space, because the balls $B(x,r)$ and $B(y,r)$ with $r=\frac12d(x,y)$
are disjoint for $x\ne y$ ({prf:ref}`prop-metric-balls`(4)). Hausdorff spaces are $T_0$ spaces ({prf:ref}`prop-hausdorff-hierarchy`).
:::

(sec-metric-constructions)=
## Quotients, subspaces, and products

:::{prf:proposition} Metric identification
:label: prop-metric-identification

Let $X$ be a pseudometric space and $\pi\colon X\to X_0$ its separation quotient. There is exactly one map $d_0\colon X_0\times X_0\to[0,\infty)$ with $d_0(\pi(x),\pi(y))=d(x,y)$ for all $x,y\in X$. It is a
metric, and its topology is the topology of $X_0$.
:::

:::{prf:proof}
If $\pi(x)=\pi(x')$ and $\pi(y)=\pi(y')$, then $d(x,x')=d(y,y')=0$ by {prf:ref}`thm-metric-perfectly-normal`(2), and $d(x,y)=d(x',y')$ by {prf:ref}`prop-distance-function`(1). So $d_0$ is well
defined, and it is unique because $\pi$ is surjective. It is clearly a pseudometric, and if $d_0(\pi(x),\pi(y))=0$, then $x$ and $y$ are inseparable and $\pi(x)=\pi(y)$. The inverse images under $\pi$
of the open balls of $d_0$ are the open balls of $X$, and $\pi(B(x,r))$ is the open ball with centre $\pi(x)$ and radius $r$. As $\pi$ is continuous, open, and surjective
({prf:ref}`thm-separation-quotient`(1)), a set $V\subseteq X_0$ is open in $X_0$ if and only if $\pi^{-1}(V)$ is open, and this is the case if and only if $V$ is open for $d_0$.
:::

:::{prf:proposition} Induced pseudometrics
:label: prop-induced-pseudometric

Let $X$ be a pseudometric space, $S$ a set, and $f\colon S\to X$ a map.

1. The map $(s,t)\mapsto d(f(s),f(t))$ is a pseudometric on $S$, and its topology is the topology induced by $f$. If $X$ is a metric space and $f$ is injective, it is a metric.
1. If $S$ is a topological space and $f$ is an inducing map, the topology of $S$ is the topology of this pseudometric. In particular the restriction of $d$ to $A\times A$, for a set $A\subseteq X$, is a pseudometric whose
   topology is the subspace topology of $A$.

Subsets of pseudometric spaces carry the restricted pseudometric.
:::

:::{prf:proof}
(1) The conditions of {prf:ref}`def-metric-space` for the new map follow from those for $d$. Its open ball with centre $s$ and radius $r$ is $f^{-1}(B(f(s),r))$. So the sets $f^{-1}(B(f(s),r))$ with $r>0$ form
a fundamental system of neighbourhoods of $s$ for this pseudometric, and also for the topology induced by $f$.

(2) This follows from (1), for the second claim with the inclusion map $A\to X$.
:::

:::{prf:proposition} Finite products
:label: prop-finite-product-metric

Let $(X_i)_{i\in I}$ be a finite nonempty family of pseudometric spaces and $X=\prod_{i\in I}X_i$.

1. The map $d(x,y)=\max_{i\in I}d(x_i,y_i)$ is a pseudometric on $X$, and its topology is the product topology. It is a metric if every $X_i$ is a metric space. For $x\in X$ and $r\in\mathbb{R}$ we have
   $B(x,r)=\prod_{i\in I}B(x_i,r)$ and $B[x,r]=\prod_{i\in I}B[x_i,r]$.
1. The map $d_2(x,y)=\bigl(\sum_{i\in I}d(x_i,y_i)^2\bigr)^{1/2}$ is a pseudometric on $X$ with $d\le d_2\le|I|^{1/2}d$. So its topology is the product topology, and it is a metric if every $X_i$ is a metric space.

Finite products of pseudometric spaces carry the pseudometric of (1), unless something else is said.
:::

:::{prf:proof}
(1) For $x,y,z\in X$ and $i\in I$ we have $d(x_i,z_i)\le d(x_i,y_i)+d(y_i,z_i)\le d(x,y)+d(y,z)$. The other conditions, and the formulas for the balls, are clear. By {prf:ref}`prop-metric-balls` the
sets $\prod_{i\in I}B(x_i,r)$ with $r>0$ form a fundamental system of neighbourhoods of $x$ for $d$. They also form one for the product topology, because $I$ is finite: if $r_i>0$ for every $i\in I$ and
$r=\min_{i\in I}r_i$, then $\prod_{i\in I}B(x_i,r)\subseteq\prod_{i\in I}B(x_i,r_i)$.

(2) The triangle inequality for $d_2$ follows from the triangle inequalities of the $X_i$ and from that of the Euclidean norm on $\mathbb{R}^I$:

$$
d_2(x,z)\le\Bigl(\sum_{i\in I}\bigl(d(x_i,y_i)+d(y_i,z_i)\bigr)^2\Bigr)^{1/2}\le d_2(x,y)+d_2(y,z).
$$

The inequalities between $d$ and $d_2$ are clear. So the same sequences converge to the same points for both, and the topologies are equal ({prf:ref}`prop-metric-convergence`(5)).
:::

:::{prf:proposition} Extended pseudometrics
:label: prop-extended-pseudometrics

Let $d$ be an extended pseudometric on a set $X$.

1. The map $(x,y)\mapsto\min(1,d(x,y))$ is a pseudometric on $X$, and its topology is the topology
   of $d$. It is a metric if $d$ is an extended metric.
1. The relation $d(x,y)<\infty$ is an equivalence relation on $X$. Its classes are open and
   closed, and $d$ is a pseudometric on each of them. So $X$ is the sum of its classes.
1. Let $(X_i)_{i\in I}$ be a family of pairwise disjoint pseudometric spaces. The map on
   $\bigcup_{i\in I}X_i$ that is equal to the pseudometric of $X_i$ on $X_i\times X_i$ for every
   $i\in I$, and equal to $\infty$ at
   $(x,y)$ if $x$ and $y$ lie in different spaces, is an extended pseudometric. Its topology is
   the sum topology.

:::

:::{prf:proof}
(1) For $x,y,z\in X$ we have $\min(1,d(x,z))\le\min(1,d(x,y)+d(y,z))\le\min(1,d(x,y))+\min(1,d(y,z))$. For $r\le1$ the open balls of radius $r$ for the two maps are equal, so the topologies are equal.

(2) By the triangle inequality the relation is transitive. The class of $x$ contains $B(y,1)$ for each of its points $y$, so it is open. The complement of a class is a union of classes, so the classes are closed.

(3) The triangle inequality $d(x,z)\le d(x,y)+d(y,z)$ is clear if $x$, $y$, and $z$ lie in the same space, and otherwise the right-hand side is $\infty$. For $x\in X_i$ and $r\in\mathbb{R}$ the open ball with centre
$x$ and radius $r$ is that of $X_i$. So a set $U$ is open if and only if $U\cap X_i$ is open in $X_i$ for every $i\in I$.
:::

(sec-metric-separability)=
## Separability and paracompactness

:::{prf:proposition} Uniformly discrete sets
:label: prop-uniformly-discrete

Let $X$ be a pseudometric space, $\varepsilon>0$, and $A\subseteq X$ a set with $d(a,b)\ge\varepsilon$ for all distinct $a,b\in A$. Then the subspace topology of $A$ is discrete. If $X$ is a metric space, $A$ is a closed subset
of $X$. So, if $S$ is a discrete space and $f\colon S\to X$ is a map to a metric space with $d(f(s),f(t))\ge\varepsilon$ for all $s\ne t$, then $f$ is a closed embedding.
:::

:::{prf:proof}
For $a\in A$ we have $B(a,\varepsilon)\cap A=\{a\}$, so $A$ is discrete. Let $X$ be a metric space and $x\in\overline{A}$. There is $a\in A$ with $d(x,a)<\frac\varepsilon2$. If $b\in A$ satisfies
$d(x,b)<\frac\varepsilon2$, then $d(a,b)<\varepsilon$ and $b=a$. So $d(x,a)<\delta$ for every $\delta\in(0,\frac\varepsilon2)$ ({prf:ref}`prop-metric-convergence`(2)), $d(x,a)=0$, and $x=a\in A$. The last claim
follows, because $f$ is injective, all subsets of $f(S)$ are closed in $X$ by the claim for sets, and $f(S)$ is discrete.
:::

:::{prf:example}
:label: ex-metric-spaces

1. The map $d(x,y)=|x-y|$ is a metric on $\mathbb{R}$, with $B(x,r)=(x-r,x+r)$ and $B[x,r]=[x-r,x+r]$ for $r>0$. Its topology is the usual topology of $\mathbb{R}$. By {prf:ref}`prop-finite-product-metric` the
   Euclidean metric $d_2$ and the metric $\max_i|x_i-y_i|$ on $\mathbb{R}^n$ both define the product topology.
1. On every set $X$ there is the *discrete metric*, with $d(x,y)=1$ for all $x\ne y$. Its topology is the discrete topology. If $X$ has at least two points and $x\in X$, then
   $\overline{B(x,1)}=\{x\}$ is different from $B[x,1]=X$.
1. The metric $|x-y|$ on $\{\frac1n:n\ge1\}$ also defines the discrete topology, although different points can have arbitrarily small distances.
1. The pseudometric that is $0$ everywhere defines the indiscrete topology.

:::

:::{prf:theorem} Separable pseudometric spaces
:label: thm-separable-metric-spaces

For a pseudometric space $X$ the following are equivalent:

1. $X$ is second countable;
1. $X$ is a Lindelöf space;
1. $X$ is separable;
1. every family of pairwise disjoint nonempty open subsets of $X$ is countable;
1. for every $\varepsilon>0$, every set $A\subseteq X$ with $d(a,b)\ge\varepsilon$ for all distinct $a,b\in A$ is countable;
1. for every $\varepsilon>0$ there is a countable set $C\subseteq X$ with $X=\bigcup_{c\in C}B(c,\varepsilon)$.

In particular every subspace of a separable pseudometric space is separable, and a subset of a pseudometric space is a separable set if and
only if it is a separable subspace.
:::

:::{prf:proof}
(1)$\Rightarrow$(2) is {prf:ref}`thm-second-countable-lindelof`, and (2)$\Rightarrow$(6) follows from the open cover of $X$ by all balls of radius $\varepsilon$.

(6)$\Rightarrow$(3) Let $C_n$ be such a set for $\varepsilon=\frac1n$. Then $\bigcup_{n\ge1}C_n$ is countable, and it is dense by {prf:ref}`prop-metric-convergence`(2).

(3)$\Rightarrow$(1) Let $D$ be a countable dense set. We show that the countable set of the balls $B(c,\frac1n)$ with $c\in D$ and $n\ge1$ is a base. Let $U$ be open and $x\in U$. There is $n\ge1$ with
$B(x,\frac2n)\subseteq U$, and there is $c\in D$ with $d(x,c)<\frac1n$. Then $x\in B(c,\frac1n)\subseteq B(x,\frac2n)\subseteq U$.

(3)$\Rightarrow$(4) is {prf:ref}`prop-separable-spaces`(5). (4)$\Rightarrow$(5) The balls $B(a,\frac\varepsilon2)$ with $a\in A$ are pairwise disjoint ({prf:ref}`prop-metric-balls`(4)).

(5)$\Rightarrow$(6) By Zorn's lemma there is a maximal set $C\subseteq X$ with $d(a,b)\ge\varepsilon$ for all distinct $a,b\in C$. It is countable. If a point $x$ were in no ball $B(c,\varepsilon)$ with $c\in C$, the set
$C\cup\{x\}$ would contradict the maximality of $C$.

Subspaces of second countable spaces are second countable ({prf:ref}`prop-second-countable`(3)), so the claim on subspaces follows from the equivalence of (1) and (3). If a set $A\subseteq X$ is separable, it is contained in $\overline{C}$ for a
countable set $C\subseteq X$. The subspace $\overline{C}$ is separable, and so is its subspace $A$. The converse is {prf:ref}`prop-separable-sets`(1).
:::

:::{prf:theorem} Stone's theorem
:label: thm-stone-paracompact

Every pseudometric space is paracompact.
:::

:::{prf:proof}
Let $(U_i)_{i\in I}$ be an open cover of a pseudometric space $X$. We choose a well-ordering of $I$, and for $x\in X$ we denote by $i(x)$ the least $i\in I$ with $x\in U_i$. By recursion on $n\in\mathbb{N}$ we define sets
$D_{n,i}$ for $i\in I$: the set $D_{n,i}$ is the union of the balls $B(x,2^{-n})$ over all points $x\in X$ with

- (a) $i(x)=i$,
- (b) $B(x,3\cdot2^{-n})\subseteq U_i$,
- (c) $x\notin D_{m,j}$ for all $m<n$ and all $j\in I$.

The sets $D_{n,i}$ are open, and $D_{n,i}\subseteq U_i$ by (b).

They cover $X$: let $x\in X$ and choose $n$ with $B(x,3\cdot2^{-n})\subseteq U_{i(x)}$. Then either $x\in D_{m,j}$ for some $m<n$ and $j\in I$, or $x$ satisfies (a), (b), and (c) for $i=i(x)$ and $x\in D_{n,i(x)}$.

The family $(D_{n,i})$ is locally finite: let $x\in X$. There are $n$, $i$, and $k$ with $B(x,2^{-k})\subseteq D_{n,i}$. Let $W=B(x,2^{-n-k-1})$. We show that $W$ is disjoint from $D_{m,j}$ for all $m>n+k$ and $j\in I$, and that for every
$m\le n+k$ it meets $D_{m,j}$ for at most one $j\in I$.

Let $m>n+k$ and let $y$ satisfy (a), (b), and (c) for $m$ and $j$. As $m>n$, we have $y\notin D_{n,i}$ by (c), so $d(x,y)\ge2^{-k}$. As $2^{-n-k-1}+2^{-m}\le2^{-n-k}\le2^{-k}$, the balls $W$ and $B(y,2^{-m})$ are disjoint
({prf:ref}`prop-metric-balls`(4)). So $W\cap D_{m,j}=\emptyset$.

Let $m\le n+k$, let $p\in D_{m,j}$, and $q\in D_{m,j'}$ with $j<j'$. There are $y$ and $z$ with $p\in B(y,2^{-m})$, $q\in B(z,2^{-m})$, $i(y)=j$, $i(z)=j'$, and $B(y,3\cdot2^{-m})\subseteq U_j$. As $i(z)>j$, we have $z\notin U_j$, so
$d(y,z)\ge3\cdot2^{-m}$ and $d(p,q)>2^{-m}\ge2^{-n-k}$. But any two points of $W$ have a distance less than $2^{-n-k}$. So $p$ and $q$ do not both lie in $W$.
:::

% history

Metric spaces were introduced by Fréchet, in the thesis of 1906 on the functional calculus.
Fréchet first considered classes of abstract elements with a *voisinage*, a number assigned to
any two elements for which a weaker condition takes the place of the triangle inequality (no. 27
of {cite}`Frechet1906`), and then those with an *écart*, which is zero only for identical
elements and satisfies the triangle inequality (no. 49 of {cite}`Frechet1906`). According to
Engelking they were the first abstract spaces to which results on the line and on Euclidean
spaces were successfully extended (notes to Section 4.1 of {cite}`Engelking1989`). The name is
due to Hausdorff, whose book of 1914 states the axioms for the distance, and derives from the
balls of a metric space the axioms on which the general theory of topological spaces is founded
there (pp. 211–214 of {cite}`Hausdorff1914`). Hausdorff also considered spaces in which only
some pairs of points have a distance. They fall into pairwise disjoint metric spaces, as in
{prf:ref}`prop-extended-pseudometrics`(2) (p. 285 of {cite}`Hausdorff1914`).

The equivalences of {prf:ref}`thm-separable-metric-spaces` were found in 1914 as well, for
metric spaces. Engelking credits Gross with the equivalence of separability and the Lindelöf
property, and Hausdorff with that of separability and the second axiom of countability (notes to
Section 4.1 of {cite}`Engelking1989`). {prf:ref}`thm-stone-paracompact` was proved by A. H.
Stone in 1948, for metrizable spaces (Corollary 1 to Theorem 1 of {cite}`StoneAH1948`); it
answered a question of Dieudonné, whose paper of 1944 introduced paracompact spaces and settled
the case of a countable base {cite:p}`Dieudonne1944`. The short proof in the text was found by
M. E. Rudin in 1969 ({cite}`RudinME1969`; notes to Section 4.4 of {cite}`Engelking1989`).

The text follows the first section of the fourth chapter of Engelking's book
{cite:p}`Engelking1989`, which treats metrics. The first four conditions of
{prf:ref}`thm-separable-metric-spaces` are compared there in Corollary 4.1.16. The statements
are given here for pseudometrics, which Kelley (Chapter 6 of {cite}`Kelley1975`) and Willard
{cite:p}`Willard1970` treat, and for distances that may be infinite, as in Mathlib. The first
criterion of {prf:ref}`prop-distance-function`(3) is stated by Cornulier and de la Harpe for
metrics and the identity map (Remark 2.A.8(2) of {cite}`CornulierHarpe2016`).

% formalisation-note

The statements are formalised in Mathlib, in the files of the folders `Topology/MetricSpace` and `Topology/EMetricSpace`. The basic files are by Jeremy Avigad, Robert Y. Lewis,
Johannes Hölzl, Mario Carneiro, and Sébastien Gouëzel, and the file `Paracompact.lean` of the second folder is by Yury Kudryashov.
