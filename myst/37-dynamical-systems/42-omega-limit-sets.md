(sec-omega-limit-sets)=
# Omega-limit sets

The omega-limit set of a point under a flow is the set of the points to which its trajectory comes arbitrarily close at arbitrarily late
times. The alpha-limit set is defined in the same way with times that tend to minus infinity. These sets describe the behaviour of a
trajectory for large times also if the trajectory does not converge. For example, there is a flow on the closed unit disc of the plane in
which the centre is a rest point and the trajectory of every other point inside the unit circle spirals from the centre towards the circle
({prf:ref}`ex-omega-limit-sets`(1)). The omega-limit set of every point other than the centre is the unit circle, although no trajectory
that starts inside the circle reaches it, and the alpha-limit set of every point inside the circle is the centre. More generally, limit sets
are defined for sets in the place of points, and for every filter on the times.

This page contains, as its main results, the properties of the omega-limit set of a trajectory of a flow of the real line or a semiflow on a
Hausdorff space that stays in a compact set from some time on: this set is not empty, compact, connected, and invariant, and it attracts the
trajectory ({prf:ref}`thm-limit-set-of-a-trajectory-in-a-compact-set`); the convergence of such a trajectory to a rest point if its
omega-limit set is contained in a totally disconnected set, for instance in a finite set
({prf:ref}`cor-convergence-to-a-totally-disconnected-set`); the separate statements for limit sets of sets along filters, on compactness and
attraction ({prf:ref}`thm-limit-sets-and-compactness`), on connectedness ({prf:ref}`thm-connected-limit-sets`), on continuous images
({prf:ref}`thm-continuous-images-of-limit-sets`), and on invariance ({prf:ref}`thm-invariance-of-limit-sets` and
{prf:ref}`thm-time-maps-on-limit-sets`); and the attraction to the maximal invariant subset of a compact set
({prf:ref}`thm-attraction-to-the-maximal-invariant-subset`).

It also contains the definition of limit sets ({prf:ref}`def-limit-set`); their points ({prf:ref}`prop-points-of-a-limit-set` and
{prf:ref}`prop-limit-sets-by-sequences`); the rules for them ({prf:ref}`prop-rules-for-limit-sets` and {prf:ref}`lem-limit-sets-and-maps`);
a characterisation by attraction ({prf:ref}`prop-smallest-attracting-set`); the limit sets of convergent trajectories
({prf:ref}`prop-limit-set-of-a-convergent-trajectory`) and the statement that limits of trajectories are rest points
({prf:ref}`prop-limits-of-trajectories-are-rest-points`); translation invariant filters ({prf:ref}`def-translation-invariant-filter` and
{prf:ref}`lem-translation-invariant-filters`); the limit sets of limit points ({prf:ref}`prop-limit-sets-of-limit-points`); the limit sets
of the images of a set under time maps ({prf:ref}`prop-limit-sets-of-time-images`); forward invariant compact sets
({prf:ref}`prop-limit-set-of-a-forward-invariant-compact-set`); the closure of a forward orbit and recurrent points
({prf:ref}`prop-closure-of-a-forward-orbit`); limit sets under semiconjugacies ({prf:ref}`cor-limit-sets-under-semiconjugacies`); and
examples ({prf:ref}`ex-omega-limit-sets`), among them one of a limit set that is not connected.

**Conventions.** The conventions are those of [](#sec-flows-and-semiflows). In particular $\mathbb{N}=\{0,1,2,\dots\}$, monoids of times are
written additively, and compact spaces need not be Hausdorff spaces. A filter may contain the empty set; it is proper if it does not
({prf:ref}`def-ultrafilter`). The filter of sections of a set with a preorder and the image $m_*(\mathcal{F})$ of a filter under a map $m$
are as in {prf:ref}`def-filter-convergence`.

(sec-limit-sets-along-a-filter)=
## Limit sets along a filter

The definition of a limit set uses neither the equations of a flow nor the continuity of the maps. So it is given for an arbitrary family of
maps, and the way in which the index of the family varies is described by a filter.

:::{prf:definition} Limit set, omega-limit set, alpha-limit set
:label: def-limit-set

Let $T$ and $Z$ be sets, let $X$ be a topological space, and let $\varphi=(\varphi_t)_{t\in T}$ be a family of maps
$\varphi_t\colon Z\to X$. For $M\subseteq T$ and $A\subseteq Z$ let $\varphi_M(A)=\bigcup_{t\in M}\varphi_t(A)$. The *limit set* of $A$
along a filter $\mathcal{F}$ on $T$ is the set

$$
\omega_{\mathcal{F}}(A)=\bigcap_{M\in\mathcal{F}}\overline{\varphi_M(A)}\subseteq X .
$$

For a point $z\in Z$ we write $\omega_{\mathcal{F}}(z)=\omega_{\mathcal{F}}(\{z\})$. If the family has to be named, we write
$\omega_{\mathcal{F}}(\varphi,A)$.

Let $T$ be a nonempty set with a preorder. If every two elements of $T$ have a common upper bound, then the *omega-limit set* $\omega(A)$ is
the limit set of $A$ along the filter of sections of $T$, that is, $\omega(A)=\bigcap_{s\in T}\overline{\bigcup_{t\geq s}\varphi_t(A)}$. If
every two elements of $T$ have a common lower bound, then the *alpha-limit set* $\alpha(A)$ is the limit set of $A$ along the filter of
sections of $T$ for the opposite preorder, that is, $\alpha(A)=\bigcap_{s\in T}\overline{\bigcup_{t\leq s}\varphi_t(A)}$.
:::

For a flow of a topological monoid $T$ on $X$ we have $Z=X$, and the maps are the time maps. For a map $f\colon X\to X$ the family consists
of the iterates $f^n$ with $n\in\mathbb{N}$. For a flow of $\mathbb{R}$ or of $\mathbb{Z}$ the alpha-limit sets are the omega-limit sets of
the reversed flow ({prf:ref}`def-operations-on-flows`(2)).

:::{prf:proposition} Points of a limit set
:label: prop-points-of-a-limit-set

Let $\varphi$ be a family of maps $\varphi_t\colon Z\to X$, $t\in T$, from a set $Z$ to a topological space $X$, let $\mathcal{F}$ be a
filter on $T$, and let $y\in X$.

1. For $A\subseteq Z$ we have $y\in\omega_{\mathcal{F}}(A)$ if and only if for every neighbourhood $V$ of $y$ and every $M\in\mathcal{F}$
   there is $t\in M$ with $\varphi_t(A)\cap V\neq\emptyset$.
1. For $z\in Z$ we have $y\in\omega_{\mathcal{F}}(z)$ if and only if $y$ is a cluster point of the map $t\mapsto\varphi_t(z)$ along
   $\mathcal{F}$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-closure`(5) the point $y$ lies in the closure of $\varphi_M(A)$ if and only if every neighbourhood of $y$ meets this
set, that is, if it meets $\varphi_t(A)$ for some $t\in M$.

(2) This is (1) for $A=\{z\}$, together with {prf:ref}`prop-map-limits`(2).
:::

For the usual sets of times, sequences suffice if every point of the space has a countable fundamental system of neighbourhoods.

:::{prf:proposition} Description by sequences
:label: prop-limit-sets-by-sequences

Let $T$ be one of the sets $\mathbb{N}$, $\mathbb{Z}$, $[0,\infty)$, and $\mathbb{R}$ with the usual order, and let $\varphi$ be a family of
maps $\varphi_t\colon Z\to X$, $t\in T$, from a set $Z$ to a first countable space $X$. Let $A\subseteq Z$ and $y\in X$. Then
$y\in\omega(A)$ if and only if there are sequences $(t_n)$ in $T$ and $(z_n)$ in $A$ such that $t_n\to\infty$ and $\varphi_{t_n}(z_n)\to y$
as $n\to\infty$.
:::

:::{prf:proof}
Let $y\in\omega(A)$, and let $V_1\supseteq V_2\supseteq\cdots$ be a fundamental system of neighbourhoods of $y$. By
{prf:ref}`prop-points-of-a-limit-set`(1) there are $t_n\geq n$ and $z_n\in A$ with $\varphi_{t_n}(z_n)\in V_n$ for every $n\geq1$. These
sequences have the required properties. Conversely let such sequences be given, let $V$ be a neighbourhood of $y$, and let $s\in T$. For all
large $n$ we have $t_n\geq s$ and $\varphi_{t_n}(z_n)\in V$. So $y\in\omega(A)$ by {prf:ref}`prop-points-of-a-limit-set`(1).
:::

:::{prf:proposition} Rules for limit sets
:label: prop-rules-for-limit-sets

Let $\varphi$ be a family of maps $\varphi_t\colon Z\to X$, $t\in T$, from a set $Z$ to a topological space $X$, let $\mathcal{F}$ be a
filter on $T$, and let $A,B\subseteq Z$.

1. The set $\omega_{\mathcal{F}}(A)$ is closed, and it is contained in the closure of $\varphi_M(A)$ for every $M\in\mathcal{F}$. If
   $N\in\mathcal{F}$, then $\omega_{\mathcal{F}}(A)$ is the intersection of the closures of the sets $\varphi_M(A)$ with $M\in\mathcal{F}$
   and $M\subseteq N$.
1. If $A\subseteq B$, then $\omega_{\mathcal{F}}(A)\subseteq\omega_{\mathcal{F}}(B)$. If $\mathcal{F}$ is finer than a filter $\mathcal{G}$
   on $T$, then $\omega_{\mathcal{F}}(A)\subseteq\omega_{\mathcal{G}}(A)$.
1. $\omega_{\mathcal{F}}(A\cup B)=\omega_{\mathcal{F}}(A)\cup\omega_{\mathcal{F}}(B)$ and
   $\omega_{\mathcal{F}}(A\cap B)\subseteq\omega_{\mathcal{F}}(A)\cap\omega_{\mathcal{F}}(B)$. For every family $(A_i)_{i\in I}$ of subsets
   of $Z$ we have $\bigcup_{i\in I}\omega_{\mathcal{F}}(A_i)\subseteq\omega_{\mathcal{F}}\big(\bigcup_{i\in I}A_i\big)$.
1. If $C\subseteq X$ is closed and $\varphi_M(A)\subseteq C$ for some $M\in\mathcal{F}$, then $\omega_{\mathcal{F}}(A)\subseteq C$.
:::

:::{prf:proof}
(1) An intersection of closed sets is closed. For $M\in\mathcal{F}$ the set $M\cap N$ belongs to $\mathcal{F}$, and
$\varphi_{M\cap N}(A)\subseteq\varphi_M(A)$. So the sets $M\subseteq N$ give the same intersection.

(2) We have $\varphi_M(A)\subseteq\varphi_M(B)$, and every set of $\mathcal{G}$ belongs to $\mathcal{F}$.

(3) Let $y$ be a point that belongs neither to $\omega_{\mathcal{F}}(A)$ nor to $\omega_{\mathcal{F}}(B)$. There are $M,N\in\mathcal{F}$
such that $y$ belongs neither to $\overline{\varphi_M(A)}$ nor to $\overline{\varphi_N(B)}$. The set $\varphi_{M\cap N}(A\cup B)$ is
contained in $\varphi_M(A)\cup\varphi_N(B)$, and the closure of a union of two sets is the union of their closures. So
$y\notin\overline{\varphi_{M\cap N}(A\cup B)}$, and hence $y\notin\omega_{\mathcal{F}}(A\cup B)$. The other inclusions follow from (2).

(4) By (1) we have $\omega_{\mathcal{F}}(A)\subseteq\overline{\varphi_M(A)}\subseteq C$.
:::

The inclusion for families can be strict ({prf:ref}`ex-omega-limit-sets`(3)). If $Z$ is a topological space and all maps $\varphi_t$ are
continuous, then $A$ and its closure have the same limit sets, because $\varphi_M(\overline{A})\subseteq\overline{\varphi_M(A)}$ for every
$M\subseteq T$.

The next lemma compares the limit sets of two families that are connected by maps of the spaces or by a map of the index sets.

:::{prf:lemma} Limit sets and maps
:label: lem-limit-sets-and-maps

Let $\varphi$ be a family of maps $\varphi_t\colon Z\to X$, $t\in T$, from a set $Z$ to a topological space $X$, let $A\subseteq Z$, and let
$\mathcal{F}$ be a filter on $T$.

1. Let $\psi$ be a family of maps $\psi_t\colon Z'\to Y$, $t\in T$, from a set $Z'$ to a topological space $Y$. Let $g\colon Z\to Z'$ be a
   map, and let $k\colon X\to Y$ be a continuous map. If there is $N\in\mathcal{F}$ with $k(\varphi_t(z))=\psi_t(g(z))$ for all $t\in N$ and
   $z\in A$, then $k(\omega_{\mathcal{F}}(\varphi,A))\subseteq\omega_{\mathcal{F}}(\psi,g(A))$.
1. Let $m\colon S\to T$ be a map, and let $\mathcal{G}$ be a filter on $S$. The limit set of $A$ along $\mathcal{G}$ for the family
   $(\varphi_{m(s)})_{s\in S}$ is $\omega_{m_*(\mathcal{G})}(\varphi,A)$. If $m_*(\mathcal{G})$ is finer than $\mathcal{F}$, then it is
   contained in $\omega_{\mathcal{F}}(\varphi,A)$.
:::

:::{prf:proof}
(1) Let $y\in\omega_{\mathcal{F}}(\varphi,A)$ and $M\in\mathcal{F}$. Then $M\cap N\in\mathcal{F}$, and so
$y\in\overline{\varphi_{M\cap N}(A)}$. Since $k$ is continuous,

$$
k(y)\in\overline{k(\varphi_{M\cap N}(A))}=\overline{\psi_{M\cap N}(g(A))}\subseteq\overline{\psi_M(g(A))} .
$$

(2) The limit set for the family $(\varphi_{m(s)})_{s\in S}$ is the intersection of the closures of the sets $\varphi_{m(N)}(A)$ with
$N\in\mathcal{G}$. If $N\in\mathcal{G}$, then $m(N)\in m_*(\mathcal{G})$, because $m^{-1}(m(N))\supseteq N$. If $M\in m_*(\mathcal{G})$,
then $N=m^{-1}(M)$ belongs to $\mathcal{G}$, and $m(N)\subseteq M$. So this intersection is $\omega_{m_*(\mathcal{G})}(\varphi,A)$. The last
claim is {prf:ref}`prop-rules-for-limit-sets`(2).
:::

(sec-limit-sets-compactness)=
## Compactness, attraction, and connectedness

The following condition of compactness ensures that the limit set of a nonempty set along a proper filter is not empty, and that it attracts
the images of the set.

:::{prf:theorem} Limit sets and compactness
:label: thm-limit-sets-and-compactness

Let $\varphi$ be a family of maps $\varphi_t\colon Z\to X$, $t\in T$, from a set $Z$ to a topological space $X$, let $\mathcal{F}$ be a
filter on $T$, and let $A\subseteq Z$. Suppose that there are a compact set $K\subseteq X$ and a set $N\in\mathcal{F}$ with
$\overline{\varphi_N(A)}\subseteq K$; if $X$ is a Hausdorff space, then this follows from $\varphi_N(A)\subseteq K$.

1. The limit set $\omega_{\mathcal{F}}(A)$ is a compact subset of $K$.
1. If $\mathcal{F}$ is proper and $A$ is not empty, then $\omega_{\mathcal{F}}(A)$ is not empty.
1. For every neighbourhood $U$ of $\omega_{\mathcal{F}}(A)$ there is $M\in\mathcal{F}$ with $\overline{\varphi_M(A)}\subseteq U$. In
   particular $\varphi_t(A)\subseteq U$ for all $t\in M$.
:::

:::{prf:proof}
Compact subsets of a Hausdorff space are closed. So in this case $\varphi_N(A)\subseteq K$ implies $\overline{\varphi_N(A)}\subseteq K$.

By {prf:ref}`prop-rules-for-limit-sets`(1) the set $\omega_{\mathcal{F}}(A)$ is the intersection of the sets $\overline{\varphi_M(A)}$ with
$M\in\mathcal{F}$ and $M\subseteq N$. These are closed subsets of the compact set $K$, and so they are compact. This gives (1). The set for
$M\cap M'$ is contained in the sets for $M$ and for $M'$. So (3) is the first claim of {prf:ref}`prop-compact-intersections`(1). If
$\mathcal{F}$ is proper and $A\neq\emptyset$, then $\varphi_M(A)\neq\emptyset$ for every $M\in\mathcal{F}$, and (2) is the second claim of
this proposition.
:::

If $X$ is a compact space, the hypothesis is satisfied with $K=X$ and $N=T$. Without the hypothesis the limit set can be empty
({prf:ref}`ex-omega-limit-sets`(2)), and it need not attract the trajectory even if it is not empty ({prf:ref}`ex-omega-limit-sets`(5)).

Under a condition of this kind the attraction characterises the limit set among the closed subsets of a regular space.

:::{prf:proposition} Limit sets as smallest attracting sets
:label: prop-smallest-attracting-set

Let $\varphi$ be a family of maps $\varphi_t\colon Z\to X$, $t\in T$, from a set $Z$ to a regular space $X$, let $\mathcal{F}$ be a filter
on $T$, and let $A\subseteq Z$. Suppose that there is $N\in\mathcal{F}$ such that the closure of $\varphi_N(A)$ is compact. Then
$\omega_{\mathcal{F}}(A)$ is the smallest closed set $C\subseteq X$ with the following property: for every neighbourhood $U$ of $C$ there is
$M\in\mathcal{F}$ with $\varphi_M(A)\subseteq U$.
:::

:::{prf:proof}
The set $\omega_{\mathcal{F}}(A)$ is closed, and by {prf:ref}`thm-limit-sets-and-compactness`(3) it has the property. Let $C$ be a closed
set with the property, and let $y\in X\setminus C$. Since $X$ is regular, there are disjoint open sets $V\ni y$ and $U\supseteq C$. There is
$M\in\mathcal{F}$ with $\varphi_M(A)\subseteq U$, and so $\varphi_t(A)\cap V=\emptyset$ for all $t\in M$. By
{prf:ref}`prop-points-of-a-limit-set`(1) we have $y\notin\omega_{\mathcal{F}}(A)$. Hence $\omega_{\mathcal{F}}(A)\subseteq C$.
:::

:::{prf:proposition} Limit sets of convergent trajectories
:label: prop-limit-set-of-a-convergent-trajectory

Let $\varphi$ be a family of maps $\varphi_t\colon Z\to X$, $t\in T$, from a set $Z$ to a Hausdorff space $X$, let $\mathcal{F}$ be a proper
filter on $T$, and let $z\in Z$ and $p\in X$.

1. If $\varphi_t(z)$ tends to $p$ as $t$ tends along $\mathcal{F}$, then $\omega_{\mathcal{F}}(z)=\{p\}$.
1. If $\omega_{\mathcal{F}}(z)=\{p\}$, and if there are a compact set $K\subseteq X$ and a set $N\in\mathcal{F}$ with $\varphi_t(z)\in K$
   for all $t\in N$, then $\varphi_t(z)$ tends to $p$ as $t$ tends along $\mathcal{F}$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-map-limits`(4) the limit $p$ is a cluster point, and so $p\in\omega_{\mathcal{F}}(z)$. Let $q\neq p$. There are
disjoint neighbourhoods $U$ of $p$ and $V$ of $q$. The set of the $t\in T$ with $\varphi_t(z)\in U$ belongs to $\mathcal{F}$, and for these
$t$ we have $\varphi_t(z)\notin V$. So $q\notin\omega_{\mathcal{F}}(z)$ by {prf:ref}`prop-points-of-a-limit-set`(1).

(2) This is {prf:ref}`thm-limit-sets-and-compactness`(3).
:::

In a Hausdorff space the omega-limit set of a connected set under a semiflow is connected if the images of the set stay in a compact set.
The reason is that the sets $\{t:t\geq s\}$ of times are connected.

:::{prf:theorem} Connectedness of limit sets
:label: thm-connected-limit-sets

Let $T$ and $Z$ be topological spaces, let $X$ be a Hausdorff space, and let $\varphi$ be a family of maps $\varphi_t\colon Z\to X$,
$t\in T$, such that $(t,z)\mapsto\varphi_t(z)$ is continuous on $T\times Z$. Let $\mathcal{F}$ be a proper filter on $T$ such that every set
of $\mathcal{F}$ contains a connected set that belongs to $\mathcal{F}$. Let $A\subseteq Z$ be connected, and suppose that there are a
compact set $K\subseteq X$ and a set $N\in\mathcal{F}$ with $\varphi_N(A)\subseteq K$. Then $\omega_{\mathcal{F}}(A)$ is connected.
:::

:::{prf:proof}
By {prf:ref}`thm-limit-sets-and-compactness` the set $\omega=\omega_{\mathcal{F}}(A)$ is compact and not empty. Suppose that it is not
connected. Then it is the union of two disjoint nonempty sets $C_1$ and $C_2$ that are closed in $\omega$. They are compact, and so there
are disjoint open sets $U_1\supseteq C_1$ and $U_2\supseteq C_2$ ({prf:ref}`thm-compact-sets-hausdorff`(1)). By
{prf:ref}`thm-limit-sets-and-compactness`(3) there is $M\in\mathcal{F}$ with $\varphi_M(A)\subseteq U_1\cup U_2$, and we can choose $M$
connected. The set $\varphi_M(A)$ is the image of the connected set $M\times A$ under a continuous map, and so it is connected. Hence it is
contained in one of the sets $U_1$ and $U_2$ ({prf:ref}`prop-connected-subsets`(2)), say in $U_1$. Then
$C_2\subseteq\omega\subseteq\overline{\varphi_M(A)}\subseteq\overline{U_1}$. But $\overline{U_1}\cap U_2=\emptyset$, and so $C_2$ is empty,
a contradiction.
:::

The hypothesis on $\mathcal{F}$ is satisfied for the filters of sections of $[0,\infty)$ and of $\mathbb{R}$, because the intervals
$[s,\infty)$ are connected, but not for those of $\mathbb{N}$ and $\mathbb{Z}$. The omega-limit set of a point under a map can be a finite
set with more than one point ({prf:ref}`ex-omega-limit-sets`(4)). Without the hypothesis on the compact set $K$ the omega-limit set of a
point under a semiflow need not be connected ({prf:ref}`ex-omega-limit-sets`(5)).

By {prf:ref}`lem-limit-sets-and-maps`(1) a continuous map sends limit points to limit points. Compactness ensures that all limit points of
the composed family arise in this way.

:::{prf:theorem} Continuous images of limit sets
:label: thm-continuous-images-of-limit-sets

Let $\varphi$ be a family of maps $\varphi_t\colon Z\to X$, $t\in T$, from a set $Z$ to a topological space $X$, let $\mathcal{F}$ be a
filter on $T$, and let $A\subseteq Z$. Suppose that there is $N\in\mathcal{F}$ such that the closure of $\varphi_N(A)$ is compact. Let
$k\colon X\to Y$ be a continuous map to a Hausdorff space $Y$. Then $k(\omega_{\mathcal{F}}(\varphi,A))$ is the limit set of $A$ along
$\mathcal{F}$ for the family $(k\circ\varphi_t)_{t\in T}$.
:::

:::{prf:proof}
Let $\psi_t=k\circ\varphi_t$. The inclusion $k(\omega_{\mathcal{F}}(\varphi,A))\subseteq\omega_{\mathcal{F}}(\psi,A)$ is
{prf:ref}`lem-limit-sets-and-maps`(1) with $Z'=Z$ and $g=\mathrm{id}$. Conversely let $y\in Y$ be a point that does not belong to
$C=k(\omega_{\mathcal{F}}(\varphi,A))$. The sets $C$ and $\{y\}$ are compact. So there are disjoint open sets $V\ni y$ and $U\supseteq C$
({prf:ref}`thm-compact-sets-hausdorff`(1)). The open set $k^{-1}(U)$ contains $\omega_{\mathcal{F}}(\varphi,A)$. By
{prf:ref}`thm-limit-sets-and-compactness`(3) there is $M\in\mathcal{F}$ with $\varphi_M(A)\subseteq k^{-1}(U)$. Hence $\psi_t(A)\subseteq U$
for all $t\in M$, and these sets do not meet $V$. So $y\notin\omega_{\mathcal{F}}(\psi,A)$ by {prf:ref}`prop-points-of-a-limit-set`(1).
:::

(sec-limit-sets-of-flows)=
## Limit sets of flows

The limit sets of a flow are invariant if the filter on the times is compatible with translations in the following sense.

:::{prf:definition} Translation invariant filter
:label: def-translation-invariant-filter

Let $T$ be a monoid, written additively. For $t\in T$ let $\lambda_t\colon T\to T$ be the map $\lambda_t(s)=t+s$. A filter $\mathcal{F}$ on
$T$ is *translation invariant* if for all $t\in T$ and $M\in\mathcal{F}$ the set $\{s\in T:t+s\in M\}$ belongs to $\mathcal{F}$, that is, if
$(\lambda_t)_*(\mathcal{F})$ is finer than $\mathcal{F}$ for all $t\in T$.
:::

:::{prf:lemma} Examples of translation invariant filters
:label: lem-translation-invariant-filters

1. If $T$ is a group and $\mathcal{F}$ is a translation invariant filter on $T$, then $(\lambda_t)_*(\mathcal{F})=\mathcal{F}$ for all
   $t\in T$.
1. The filters of sections of $\mathbb{N}$, $\mathbb{Z}$, $[0,\infty)$, and $\mathbb{R}$ for the usual order satisfy
   $(\lambda_t)_*(\mathcal{F})=\mathcal{F}$ for all $t\in T$. The same holds for the filters of sections of $\mathbb{Z}$ and $\mathbb{R}$
   for the opposite order. In particular all these filters are translation invariant.
:::

:::{prf:proof}
(1) By assumption $(\lambda_t)_*(\mathcal{F})\supseteq\mathcal{F}$ for all $t\in T$. If a filter $\mathcal{G}$ is finer than a filter
$\mathcal{H}$, then $m_*(\mathcal{G})$ is finer than $m_*(\mathcal{H})$ for every map $m$. We apply this to
$(\lambda_{-t})_*(\mathcal{F})\supseteq\mathcal{F}$ and to $m=\lambda_t$. Since $\lambda_t\circ\lambda_{-t}$ is the identity, we get
$\mathcal{F}\supseteq(\lambda_t)_*(\mathcal{F})$.

(2) Let $T$ be one of the four monoids, and let $\mathcal{F}$ be the filter of sections for the usual order. A set belongs to $\mathcal{F}$
if and only if it contains $\{r\in T:r\geq a\}$ for some $a\in T$, and we can choose $a\geq0$. Let $t\in T$. If $M$ contains
$\{r\in T:r\geq a\}$, then $\{s\in T:t+s\in M\}$ contains the $s\in T$ with $s\geq a-t$, and so it belongs to $\mathcal{F}$. Conversely let
$\{s\in T:t+s\in M\}$ contain $\{s\in T:s\geq a\}$ with $a\geq0$. If $r\in T$ and $r\geq t+a$, then $s=r-t$ is an element of $T$ with
$s\geq a$, and so $r=t+s\in M$. Hence $M\in\mathcal{F}$. The map $s\mapsto-s$ carries the statements for $\mathbb{Z}$ and $\mathbb{R}$ to
the opposite order.
:::

:::{prf:theorem} Invariance of limit sets
:label: thm-invariance-of-limit-sets

Let $\varphi$ be a flow of a topological monoid $T$ on a topological space $X$, let $\mathcal{F}$ be a translation invariant filter on $T$,
and let $A\subseteq X$. Then the limit set $\omega_{\mathcal{F}}(A)$ is closed and invariant.
:::

:::{prf:proof}
The limit set is closed by {prf:ref}`prop-rules-for-limit-sets`(1). Let $t\in T$. The map $\varphi_t$ is continuous, and
$\varphi_t\circ\varphi_s=\varphi_{\lambda_t(s)}$ for $s\in T$, where $\lambda_t(s)=t+s$. By {prf:ref}`lem-limit-sets-and-maps`(1), with
$k=\varphi_t$ and $g=\mathrm{id}$, the set $\varphi_t(\omega_{\mathcal{F}}(A))$ is contained in the limit set of $A$ along $\mathcal{F}$ for
the family $(\varphi_{\lambda_t(s)})_{s\in T}$. Since $(\lambda_t)_*(\mathcal{F})$ is finer than $\mathcal{F}$, this limit set is contained
in $\omega_{\mathcal{F}}(A)$ by {prf:ref}`lem-limit-sets-and-maps`(2).
:::

:::{prf:proposition} Limit sets of limit points
:label: prop-limit-sets-of-limit-points

Let $\varphi$ be a flow of a topological monoid $T$ on a topological space $X$, let $\mathcal{F}$ be a translation invariant filter on $T$,
let $A\subseteq X$, and let $B\subseteq\omega_{\mathcal{F}}(A)$. Then $\omega_{\mathcal{G}}(B)\subseteq\omega_{\mathcal{F}}(A)$ for every
filter $\mathcal{G}$ on $T$. In particular $\omega_{\mathcal{F}}(\omega_{\mathcal{F}}(A))\subseteq\omega_{\mathcal{F}}(A)$. If $\varphi$ is
a flow of $\mathbb{Z}$ or of $\mathbb{R}$ and $y\in\omega(A)$, then $\omega(y)\subseteq\omega(A)$ and $\alpha(y)\subseteq\omega(A)$.
:::

:::{prf:proof}
By {prf:ref}`thm-invariance-of-limit-sets` the set $\omega_{\mathcal{F}}(A)$ is closed, and it contains $\varphi_t(B)$ for all $t\in T$. So
it contains $\omega_{\mathcal{G}}(B)$ by {prf:ref}`prop-rules-for-limit-sets`(4) with $M=T$. The last claim is the case $B=\{y\}$, since the
filter of sections of $\mathbb{Z}$ and of $\mathbb{R}$ is translation invariant ({prf:ref}`lem-translation-invariant-filters`(2)).
:::

:::{prf:proposition} Limit sets of the images under time maps
:label: prop-limit-sets-of-time-images

Let $\varphi$ be a flow of a topological monoid $T$ on a topological space $X$, let $A\subseteq X$ and $t\in T$, let
$\varrho_t\colon T\to T$ be the map $\varrho_t(s)=s+t$, and let $\mathcal{F}$ be a filter on $T$. Then
$\omega_{\mathcal{F}}(\varphi_t(A))=\omega_{(\varrho_t)_*(\mathcal{F})}(A)$. In particular let $T$ be one of the monoids $\mathbb{N}$,
$\mathbb{Z}$, $[0,\infty)$, and $\mathbb{R}$. Then $\omega(\varphi_t(A))=\omega(A)$, and also $\alpha(\varphi_t(A))=\alpha(A)$ if $T$ is
$\mathbb{Z}$ or $\mathbb{R}$.
:::

:::{prf:proof}
For $M\subseteq T$ we have $\varphi_M(\varphi_t(A))=\bigcup_{s\in M}\varphi_{s+t}(A)$. So $\omega_{\mathcal{F}}(\varphi_t(A))$ is the limit
set of $A$ along $\mathcal{F}$ for the family $(\varphi_{\varrho_t(s)})_{s\in T}$, and the first claim is
{prf:ref}`lem-limit-sets-and-maps`(2). In the four monoids $\varrho_t=\lambda_t$, and the second claim follows from
{prf:ref}`lem-translation-invariant-filters`(2).
:::

So for a flow of $\mathbb{Z}$ or of $\mathbb{R}$ all points of an orbit have the same omega-limit set and the same alpha-limit set.

By {prf:ref}`thm-invariance-of-limit-sets` the time maps send a limit set into itself. Under a condition of compactness, and if the
translations preserve the filter, they map it onto itself.

:::{prf:theorem} Time maps on limit sets
:label: thm-time-maps-on-limit-sets

Let $\varphi$ be a flow of a topological monoid $T$ on a Hausdorff space $X$, let $\mathcal{F}$ be a filter on $T$, and let $A\subseteq X$.
Suppose that there are a compact set $K\subseteq X$ and a set $N\in\mathcal{F}$ with $\varphi_N(A)\subseteq K$. Let $t\in T$, and let
$\lambda_t(s)=t+s$ for $s\in T$. If $(\lambda_t)_*(\mathcal{F})=\mathcal{F}$, then
$\varphi_t(\omega_{\mathcal{F}}(A))=\omega_{\mathcal{F}}(A)$.
:::

:::{prf:proof}
Since $K$ is closed, the closure of $\varphi_N(A)$ is a closed subset of $K$, and so it is compact. By
{prf:ref}`thm-continuous-images-of-limit-sets` with $k=\varphi_t$ the set $\varphi_t(\omega_{\mathcal{F}}(A))$ is the limit set of $A$ along
$\mathcal{F}$ for the family of the maps $\varphi_t\circ\varphi_s=\varphi_{\lambda_t(s)}$ with $s\in T$. By
{prf:ref}`lem-limit-sets-and-maps`(2) this is $\omega_{(\lambda_t)_*(\mathcal{F})}(A)=\omega_{\mathcal{F}}(A)$.
:::

If $T$ is a group and $\mathcal{F}$ is translation invariant, then the conclusion follows from the invariance of the limit set alone, by
{prf:ref}`prop-flow-invariant-sets`(2), and no compact set is needed. For semiflows the theorem says more than the invariance.

:::{prf:proposition} Limits of trajectories are rest points
:label: prop-limits-of-trajectories-are-rest-points

Let $\varphi$ be a flow of a topological monoid $T$ on a Hausdorff space $X$, let $\mathcal{F}$ be a proper translation invariant filter on
$T$, and let $x,p\in X$. If $\varphi_s(x)$ tends to $p$ as $s$ tends along $\mathcal{F}$, then $p$ is a rest point of $\varphi$.
:::

:::{prf:proof}
Let $t\in T$. Since $\varphi_t$ is continuous, $\varphi_{t+s}(x)=\varphi_t(\varphi_s(x))$ tends to $\varphi_t(p)$ as $s$ tends along
$\mathcal{F}$. If $U$ is a neighbourhood of $p$, then the set $M$ of the $r\in T$ with $\varphi_r(x)\in U$ belongs to $\mathcal{F}$, and so
the set of the $s\in T$ with $t+s\in M$ belongs to $\mathcal{F}$. So $\varphi_{t+s}(x)$ also tends to $p$. Limits in Hausdorff spaces along
proper filters are unique ({prf:ref}`prop-unique-limits`(1)), and hence $\varphi_t(p)=p$.
:::

The preceding results, applied to the usual filters, give the main properties of the omega-limit set of a trajectory.

:::{prf:theorem} Limit set of a trajectory in a compact set
:label: thm-limit-set-of-a-trajectory-in-a-compact-set

Let $\varphi$ be a semiflow or a flow of $\mathbb{R}$ on a Hausdorff space $X$, let $x\in X$, and suppose that there are a compact set
$K\subseteq X$ and a time $t_0\geq0$ with $\varphi_t(x)\in K$ for all $t\geq t_0$.

1. The omega-limit set $\omega(x)$ is a nonempty, compact, and connected subset of $K$.
1. We have $\varphi_t(\omega(x))=\omega(x)$ for all times $t$.
1. For every neighbourhood $U$ of $\omega(x)$ there is a time $s$ with $\varphi_t(x)\in U$ for all $t\geq s$.
:::

:::{prf:proof}
Let $\mathcal{F}$ be the filter of sections of the monoid of times. It is proper, and the sets $\{t:t\geq s\}$ are intervals, so that they
are connected and every set of $\mathcal{F}$ contains one of them. So (1) and (3) follow from {prf:ref}`thm-limit-sets-and-compactness` and
{prf:ref}`thm-connected-limit-sets` with $A=\{x\}$, and (2) follows from {prf:ref}`thm-time-maps-on-limit-sets` and
{prf:ref}`lem-translation-invariant-filters`(2).
:::

In a Hausdorff space the limit set of a point on a periodic orbit is this orbit, which is compact
({prf:ref}`thm-compact-orbits-are-periodic`).

If $X$ is a metric space with the metric $d$, then (3) implies that $d(\varphi_t(x),\omega(x))\to0$ as $t\to\infty$, because for every
$\varepsilon>0$ the set of the points $y\in X$ with $d(y,\omega(x))<\varepsilon$ is an open set that contains $\omega(x)$.

Since its limit set is connected, a trajectory as in the theorem cannot oscillate between finitely many limit points. More generally it
converges if its limit set is contained in a totally disconnected set.

:::{prf:corollary} Convergence to a point of a totally disconnected set
:label: cor-convergence-to-a-totally-disconnected-set

Let $\varphi$ be a semiflow or a flow of $\mathbb{R}$ on a Hausdorff space $X$, let $x\in X$, and suppose that there are a compact set
$K\subseteq X$ and a time $t_0\geq0$ with $\varphi_t(x)\in K$ for all $t\geq t_0$. If $\omega(x)$ is contained in a totally disconnected set
$C\subseteq X$, for instance in a finite set, then $\varphi_t(x)$ tends to a point $p$ of $C$ as $t\to\infty$, and $p$ is a rest point of
$\varphi$.
:::

:::{prf:proof}
By {prf:ref}`thm-limit-set-of-a-trajectory-in-a-compact-set`(1) the set $\omega(x)$ is connected and not empty. As a connected subset of the
totally disconnected set $C$ it consists of one point $p$. By {prf:ref}`prop-limit-set-of-a-convergent-trajectory`(2) the point
$\varphi_t(x)$ tends to $p$ as $t\to\infty$. The filter of sections of the monoid of times is proper and translation invariant
({prf:ref}`lem-translation-invariant-filters`(2)), and so $p$ is a rest point by {prf:ref}`prop-limits-of-trajectories-are-rest-points`. A
finite subset of $X$ is a discrete subspace ({prf:ref}`prop-hausdorff-finite-sets`(1)), and so it is totally disconnected
({prf:ref}`prop-totally-separated-spaces`(1) and (2)).
:::

If $\varphi$ is a flow of $\mathbb{R}$, and if $\varphi_t(x)\in K$ for all $t\leq-t_0$ and $\alpha(x)\subseteq C$, then the corollary for
the reversed flow, which has the same rest points ({prf:ref}`prop-invariance-and-change-of-time`(2)), says that $\varphi_t(x)$ tends to a
rest point in $C$ as $t\to-\infty$. The corollary does not hold for flows of $\mathbb{N}$ and $\mathbb{Z}$: for the map $x\mapsto-x$ of
$\mathbb{R}$ the limit set $\omega(1)=\{1,-1\}$ is finite, but the trajectory of $1$ does not converge ({prf:ref}`ex-omega-limit-sets`(4)).
The convergence, without the claim on rest points, holds for every continuous map $u\colon[a,\infty)\to K$ with $a\in\mathbb{R}$ in the
place of a trajectory if the cluster points of $u(t)$ as $t\to\infty$ lie in $C$. The proof is the same, with
{prf:ref}`thm-limit-sets-and-compactness` and {prf:ref}`thm-connected-limit-sets` for the family of the maps $z\mapsto u(t)$, $t\geq a$, on
a set $Z$ with one point.

In a Hausdorff space all sets whose images stay in the same compact set $P$ from some time on are attracted by one invariant set, the
maximal invariant subset of $P$.

:::{prf:theorem} Attraction to the maximal invariant subset
:label: thm-attraction-to-the-maximal-invariant-subset

Let $\varphi$ be a flow of a topological monoid $T$ on a topological space $X$, let $\mathcal{F}$ be a translation invariant filter on $T$,
let $A,P\subseteq X$, and suppose that there is $N\in\mathcal{F}$ with $\varphi_N(A)\subseteq P$.

1. If $P$ is closed, then $\omega_{\mathcal{F}}(A)\subseteq\operatorname{Inv}_\varphi(P)$.
1. If $P$ is compact and $X$ is a Hausdorff space, then for every neighbourhood $U$ of $\operatorname{Inv}_\varphi(P)$ there is
   $M\in\mathcal{F}$ with $\varphi_t(A)\subseteq U$ for all $t\in M$.
:::

:::{prf:proof}
(1) The limit set is contained in $P$ by {prf:ref}`prop-rules-for-limit-sets`(4), and it is invariant by
{prf:ref}`thm-invariance-of-limit-sets`. So it is contained in the maximal invariant subset ({prf:ref}`prop-flow-invariant-sets`(4)).

(2) The set $P$ is closed, and so $U$ is a neighbourhood of $\omega_{\mathcal{F}}(A)$ by (1). We apply
{prf:ref}`thm-limit-sets-and-compactness`(3) with $K=P$.
:::

The images of a forward invariant set decrease as the time grows. If the set is compact and lies in a Hausdorff space, then their
intersection is its omega-limit set.

:::{prf:proposition} Forward invariant compact sets
:label: prop-limit-set-of-a-forward-invariant-compact-set

Let $T$ be one of the monoids $\mathbb{N}$, $\mathbb{Z}$, $[0,\infty)$, and $\mathbb{R}$, let $\varphi$ be a flow of $T$ on a Hausdorff
space $X$, and let $P\subseteq X$ be compact and forward invariant. Then

$$
\omega(P)=\bigcap_{t\geq0}\varphi_t(P),
$$

and this is the largest set $S\subseteq P$ with $\varphi_t(S)=S$ for all $t\geq0$. If $T$ is $\mathbb{Z}$ or $\mathbb{R}$, then
$\omega(P)=\operatorname{Inv}_\varphi(P)$.
:::

:::{prf:proof}
For $0\leq s\leq t$ we have $\varphi_t(P)=\varphi_s(\varphi_{t-s}(P))\subseteq\varphi_s(P)$. So the union of the sets $\varphi_t(P)$ with
$t\geq s$ is $\varphi_s(P)$. This set is compact, and hence closed. Since it becomes smaller as $s$ grows, the set $\omega(P)$ is the
intersection of the sets $\varphi_s(P)$ with $s\geq0$. In particular $\omega(P)\subseteq P$. By {prf:ref}`thm-time-maps-on-limit-sets` and
{prf:ref}`lem-translation-invariant-filters`(2) we have $\varphi_t(\omega(P))=\omega(P)$ for all $t\geq0$. If $S\subseteq P$ is a set with
$\varphi_t(S)=S$ for all $t\geq0$, then $S=\varphi_t(S)\subseteq\varphi_t(P)$ for all $t\geq0$, and so $S\subseteq\omega(P)$.

Let $T$ be $\mathbb{Z}$ or $\mathbb{R}$. If $S\subseteq P$ satisfies $\varphi_t(S)=S$ for $t\geq0$, then it also satisfies
$\varphi_{-t}(S)=S$, and so it is invariant. Conversely an invariant set $S$ satisfies $\varphi_t(S)=S$ for all $t$ by
{prf:ref}`prop-flow-invariant-sets`(2). So the largest set of this kind in $P$ is $\operatorname{Inv}_\varphi(P)$
({prf:ref}`prop-flow-invariant-sets`(4)).
:::

In a Hausdorff space the points that the closure adds to a forward orbit are omega-limit points.

:::{prf:proposition} Closure of a forward orbit
:label: prop-closure-of-a-forward-orbit

Let $T$ be one of the monoids $\mathbb{N}$, $\mathbb{Z}$, $[0,\infty)$, and $\mathbb{R}$, let $\varphi$ be a flow of $T$ on a Hausdorff
space $X$, and let $x\in X$.

1. The closure of the forward orbit of $x$ is the union of the forward orbit and of $\omega(x)$.
1. We have $x\in\omega(x)$ if and only if $\omega(x)$ is the closure of the forward orbit of $x$.
1. Let $T=\mathbb{N}$. Then $x\in\omega(x)$ if and only if $x$ is recurrent for the map $\varphi_1$.
:::

:::{prf:proof}
Let $O^+$ be the forward orbit of $x$.

(1) We have $\omega(x)\subseteq\overline{O^+}$ by {prf:ref}`prop-rules-for-limit-sets`(1). Let $y\in\overline{O^+}\setminus\omega(x)$. There
is $s\in T$, and we can choose $s\geq0$, such that $y$ does not lie in the closure of $\{\varphi_t(x):t\geq s\}$. The set $O^+$ is the union
of this set and of $\{\varphi_t(x):0\leq t\leq s\}$. The latter is the image of a compact set under the trajectory of $x$. So it is compact,
and hence closed. Since the closure of a union of two sets is the union of their closures, $y$ belongs to the latter set, and so to $O^+$.

(2) If $\omega(x)=\overline{O^+}$, then $x\in\omega(x)$, since $x\in O^+$. Conversely let $x\in\omega(x)$. The set $\omega(x)$ is closed and
invariant by {prf:ref}`thm-invariance-of-limit-sets`, and so it contains $O^+$ and $\overline{O^+}$. The other inclusion was shown in (1).

(3) By {prf:ref}`prop-discrete-time-flows`(1) we have $\varphi_n=(\varphi_1)^n$ for all $n$. By {prf:ref}`prop-points-of-a-limit-set`(1) we
have $x\in\omega(x)$ if and only if for every neighbourhood $U$ of $x$ and every $m\in\mathbb{N}$ there is $n\geq m$ with
$\varphi_n(x)\in U$, that is, if $\varphi_n(x)\in U$ for infinitely many $n$.
:::

:::{prf:corollary} Limit sets under semiconjugacies
:label: cor-limit-sets-under-semiconjugacies

Let $\pi\colon X\to Y$ be a continuous map that is equivariant from a flow $\varphi$ of a topological monoid $T$ on $X$ to a flow $\psi$ of
$T$ on $Y$. Let $\mathcal{F}$ be a filter on $T$, and let $A\subseteq X$.

1. We have $\pi(\omega_{\mathcal{F}}(\varphi,A))\subseteq\omega_{\mathcal{F}}(\psi,\pi(A))$.
1. Equality holds if $\pi$ is a conjugacy, and also if $Y$ is a Hausdorff space and there is $N\in\mathcal{F}$ such that the closure of
   $\varphi_N(A)$ is compact.
:::

:::{prf:proof}
(1) This is {prf:ref}`lem-limit-sets-and-maps`(1) with $Z=X$, $Z'=Y$, and $g=k=\pi$.

(2) If $\pi$ is a conjugacy, then we apply (1) also to $\pi^{-1}$ and to the set $\pi(A)$. In the other case
$\pi(\omega_{\mathcal{F}}(\varphi,A))$ is the limit set of $A$ for the family of the maps $\pi\circ\varphi_t=\psi_t\circ\pi$ by
{prf:ref}`thm-continuous-images-of-limit-sets`. This is $\omega_{\mathcal{F}}(\psi,\pi(A))$, because $\psi_t(\pi(A))$ is the image of $A$
under $\psi_t\circ\pi$.
:::

(sec-limit-sets-examples)=
## Examples

:::{prf:example} Omega-limit sets
:label: ex-omega-limit-sets

1. The maps $\varphi_t(z)=\frac{e^{(1+i)t}z}{1+|z|(e^t-1)}$ form a flow of $\mathbb{R}$ on the closed unit disc
   $D=\{z\in\mathbb{C}:|z|\leq1\}$. We have $\omega(0)=\alpha(0)=\{0\}$. For $0<|z|\leq1$ the set $\omega(z)$ is the unit circle, and
   $\alpha(z)=\{0\}$ if $|z|<1$.
1. If a flow of $\mathbb{R}$ has a time coordinate, then $\omega(x)=\alpha(x)=\emptyset$ for every point $x$. This holds for the translation
   flow of $\mathbb{R}$ on itself.
1. Let $f(x)=x^2$ for $x\in[0,1]$. For the iterates of $f$ we have $\omega(x)=\{0\}$ for $0\leq x<1$, but $\omega([0,1))=[0,1]$.
1. Let $f\colon X\to X$ be a continuous map of a Hausdorff space, and let $x\in X$ be a point with a finite forward orbit. Then $\omega(x)$
   is the set of the periodic points of $f$ in the forward orbit of $x$. For example the map $x\mapsto-x$ of $\mathbb{R}$ has the limit set
   $\omega(1)=\{1,-1\}$.
1. There are a closed set $X\subseteq\mathbb{R}^3$, a semiflow on $X$, and a point $x\in X$ such that $\omega(x)$ is the union of the two
   lines $L_-=\{-1\}\times\mathbb{R}\times\{0\}$ and $L_+=\{1\}\times\mathbb{R}\times\{0\}$. This set is neither compact nor connected. The
   set of the points $(a,b,c)\in X$ with $a\neq0$ is a neighbourhood of $\omega(x)$, but there are arbitrarily large times $t$ for which
   $\varphi_t(x)$ does not belong to it.
:::

:::{prf:proof}
(1) For $|z|=r\leq1$ the denominator is $1-r+re^t>0$, and so the map $(t,z)\mapsto\varphi_t(z)$ is continuous. The number $\varphi_t(z)$ has
the absolute value $r_t=\frac{re^t}{1-r+re^t}\leq1$. We have

$$
1+r_t(e^s-1)=\frac{1-r+re^t+re^t(e^s-1)}{1-r+re^t}=\frac{1+r(e^{s+t}-1)}{1+r(e^t-1)},
$$

and so $\varphi_s(\varphi_t(z))=\varphi_{s+t}(z)$. Moreover $\varphi_0(z)=z$, and $0$ is a rest point. Let $r>0$. Then
$\varphi_t(z)=r_te^{it}\frac z{|z|}$ with $r_t\to1$ as $t\to\infty$. So every limit of a sequence $\varphi_{t_n}(z)$ with $t_n\to\infty$ has
the absolute value $1$. Conversely every $w$ with $|w|=1$ has the form $w=e^{it_0}\frac z{|z|}$, and $\varphi_{t_0+2\pi n}(z)\to w$ as
$n\to\infty$. So $\omega(z)$ is the unit circle by {prf:ref}`prop-limit-sets-by-sequences`. If $r<1$, then $r_t\to0$ as $t\to-\infty$, and
$\alpha(z)=\{0\}$ by {prf:ref}`prop-limit-set-of-a-convergent-trajectory`(1).

(2) Let $c$ be a time coordinate, and let $y$ be a point of the space. The set $V$ of the points $x'$ with $|c(x')-c(y)|<1$ is a
neighbourhood of $y$. If $\varphi_t(x)\in V$, then $|t+c(x)-c(y)|<1$. So $\varphi_t(x)\in V$ only for a bounded set of times $t$, and hence
$y\notin\omega(x)$ and $y\notin\alpha(x)$. The identity map is a time coordinate of the translation flow of $\mathbb{R}$.

(3) For $0\leq x<1$ the sequence $f^n(x)=x^{2^n}$ converges to $0$. Moreover $f^n([0,1))=[0,1)$ for all $n$, and the closure of this set is
$[0,1]$.

(4) By {prf:ref}`prop-finite-forward-orbits`(2) there is $m$ such that $x'=f^m(x)$ is a periodic point. Let $p\geq1$ be its minimal period.
By {prf:ref}`prop-limit-sets-of-time-images` we have $\omega(x)=\omega(x')$. For every $s\in\mathbb{N}$ the set $\{f^n(x'):n\geq s\}$ is
$C=\{x',f(x'),\dots,f^{p-1}(x')\}$. It is finite, and so it is closed. Hence $\omega(x)=C$. The points of $C$ are periodic. If $y=f^k(x)$ is
a periodic point with $f^q(y)=y$ and $q\geq1$, then $y=f^{k+jq}(x)$ for all $j\in\mathbb{N}$, and for large $j$ this point belongs to $C$.
The point $1$ has the period $2$ for the map $x\mapsto-x$.

(5) For $n\in\mathbb{N}$ and $n^2\leq s\leq(n+1)^2$ let

$$
a(s)=(-1)^n\min\big(1,\,s-n^2,\,(n+1)^2-s\big)\qquad\text{and}\qquad b(s)=(-1)^n(s-n^2-n) .
$$

At $s=(n+1)^2$ the formulas for $n$ and for $n+1$ both give $a(s)=0$ and $b(s)=(-1)^n(n+1)$. So $a$ and $b$ are continuous functions on
$[0,\infty)$. Let $\gamma(s)=\big(a(s),b(s),\frac1{1+s}\big)$ and $C=\gamma([0,\infty))$. The third coordinate of $\gamma(s)$ determines
$s$, and $s$ depends continuously on it. So $\gamma$ is a homeomorphism of $[0,\infty)$ onto $C$.

For $n^2\leq s\leq(n+1)^2$ we have $s-n^2=n+(-1)^nb(s)$ and $(n+1)^2-s=n+1-(-1)^nb(s)$. Let $s_k\to\infty$ as $k\to\infty$ with
$n_k^2\leq s_k\leq(n_k+1)^2$, and let the sequence $(b(s_k))$ be bounded. Then $s_k-n_k^2$ and $(n_k+1)^2-s_k$ tend to infinity. So for
every $c\geq0$ and all large $k$ we have

$$
a(s_k+t)=(-1)^{n_k}\quad\text{and}\quad b(s_k+t)=b(s_k)+(-1)^{n_k}t\qquad\text{for }0\leq t\leq c .
$$

By these equations with $t=0$ the limit of every convergent sequence $\gamma(s_k)$ with $s_k\to\infty$ lies in $L_-\cup L_+$. If $(s_k)$ has
a bounded subsequence, then the limit lies in $C$, because $\gamma$ is continuous. So the set $X=C\cup L_-\cup L_+$ is closed in
$\mathbb{R}^3$. For $t\geq0$ let

$$
\varphi_t(\gamma(s))=\gamma(s+t)\qquad\text{and}\qquad\varphi_t(\pm1,b,0)=(\pm1,b\pm t,0) .
$$

The two equations for a flow are clear. The set $C$ is open in $X$, since it consists of the points of $X$ with a positive third coordinate,
and $\varphi$ is continuous on $[0,\infty)\times C$, because $\gamma$ is a homeomorphism onto $C$. Let $t_k\to t$ in $[0,\infty)$ and
$x_k\to(\pm1,b,0)$ in $X$ as $k\to\infty$. We have to show that $\varphi_{t_k}(x_k)\to(\pm1,b\pm t,0)$. This is clear if all $x_k$ belong to
$L_-\cup L_+$. If $x_k=\gamma(s_k)$ for all $k$, then $s_k\to\infty$, $b(s_k)\to b$, and $a(s_k)\to\pm1$, and the claim follows from the
equations for $a(s_k+t)$ and $b(s_k+t)$ with $t=t_k$, where $c$ is an upper bound of the numbers $t_k$. The general case follows from these
two.

Let $x=\gamma(0)$. The third coordinate of $\varphi_t(x)=\gamma(t)$ tends to $0$ as $t\to\infty$, and so $\omega(x)\subseteq L_-\cup L_+$.
Let $b\in\mathbb{R}$. For $n\geq|b|+1$ the time $s=n^2+n+(-1)^nb$ satisfies $a(s)=(-1)^n$ and $b(s)=b$. So the points $\gamma(s)$ for these
times tend to $(1,b,0)$ along the even $n$ and to $(-1,b,0)$ along the odd $n$. Hence $\omega(x)=L_-\cup L_+$. Finally $a(n^2)=0$ for all
$n\in\mathbb{N}$.
:::

% history

Poincaré's memoir of 1881 and 1882 studies the curves that are defined by an equation $\frac{dx}{X}=\frac{dy}{Y}$ with polynomials $X$ and
$Y$ in $x$ and $y$, after a projection of the plane from the centre of a sphere onto the sphere (pp. 377–378 of
{cite}`Poincare1881Courbes`). In the general case it supposes that all singular points on the sphere are nodes, saddles, and foci (p. 397 of
{cite}`Poincare1881Courbes`). It shows that such a curve on the sphere has a limit cycle if it can be followed in one direction along an
infinite arc and neither arrives at a node or a focus nor returns to its starting point. This is a cycle to every point of which the curve
comes as close as one wishes (Chapitre VI, pp. 261–263 of {cite}`Poincare1882Courbes`). Hadamard's paper of 1897 considers the set of the
points to which a trajectory of a mechanical system comes arbitrarily close for arbitrarily large values of the time. The paper calls it the
domain of the trajectory, compares it with Cantor's derived set, and observes that it is closed (§ 50, p. 382 of {cite}`Hadamard1897`). It
shows that the domain is composed of whole trajectories (§ 51, pp. 382–383 of {cite}`Hadamard1897`), and that it contains the domain of each
of its points (§ 52, p. 383 of {cite}`Hadamard1897`). These are the statements of {prf:ref}`thm-invariance-of-limit-sets` and
{prf:ref}`prop-limit-sets-of-limit-points` in this case.

The names go back to Birkhoff's paper of 1912, which speaks of the limit points omega and alpha of a motion, for the times that tend to
$+\infty$ and to $-\infty$, and refers to Hadamard (p. 308 of {cite}`Birkhoff1912`). The motions are the solutions of a system of ordinary
differential equations of the first order with analytic right-hand sides. For a motion that stays, from some time on, in a bounded region
and at a positive distance from the singularities of the system the paper proves that the omega-limit points form a set of motions that have
the same property in both directions of the time, and that the distance of the moving point to this set tends to zero (p. 307, and Théorème
I, pp. 309–310 of {cite}`Birkhoff1912`). It uses the limit sets to define minimal sets and recurrent motions, which are the subject of
[](#sec-minimal). Every point of a recurrent motion is an omega-limit point of the motion. This is the property in
{prf:ref}`prop-closure-of-a-forward-orbit`(2), and the paper remarks that it does not characterise the recurrent motions (p. 311 of
{cite}`Birkhoff1912`). Nemytskii's survey of 1949 gives the definitions for one-parameter groups of homeomorphisms of a complete separable
metric space, credits them to Birkhoff, and classifies the trajectories by their limit sets (Chapter I, § 1, p. 93 of
{cite}`Nemytskii1949`).

In the book of Gottschalk and Hedlund of 1955 the times form a commutative topological group $T$ that is generated by a compact
neighbourhood of $0$. For a subsemigroup $P$ of $T$ that contains a translate of every compact subset of $T$ the limit set of a point $x$ is
the intersection of the closures of the sets $\{\varphi_{t+p}(x):p\in P\}$ with $t\in T$ (6.33, p. 63 of {cite}`GottschalkHedlund1955`).
This is the limit set of $x$ along the filter that the sets $t+P$ generate. The book states, and leaves to the reader, that it is closed and
invariant and the same for all points of an orbit, that it is not empty if the space is compact, and that it is connected if moreover $P$ is
connected (6.34, p. 63 of {cite}`GottschalkHedlund1955`). For a homeomorphism of a compact metric space it states the first two items of
{prf:ref}`prop-closure-of-a-forward-orbit` (10.17 and 10.20, pp. 83–84 of {cite}`GottschalkHedlund1955`).

{prf:ref}`thm-limit-set-of-a-trajectory-in-a-compact-set` is proved in Teschl's textbook for the flows of vector fields on open subsets of
$\mathbb{R}^n$ (Lemmas 6.5–6.7 of {cite}`Teschl2012`). The book shows by a vector field in the plane, for which the omega-limit set of a
point consists of two parallel lines as in {prf:ref}`ex-omega-limit-sets`(5), that the compactness is needed (Section 6.3, pp. 194–195 of
{cite}`Teschl2012`). The book of Haraux and Jendoubi of 2015 considers semigroups of continuous maps $\varphi_t$, $t\geq0$, of a complete
metric space whose trajectories are continuous. For a trajectory with a compact closure it proves the statements of
{prf:ref}`thm-limit-set-of-a-trajectory-in-a-compact-set`, with the distance to the omega-limit set in item (3), and the convergence of
{prf:ref}`cor-convergence-to-a-totally-disconnected-set` if the omega-limit set is discrete. It also shows that the limit of a convergent
trajectory is a rest point (Theorem 4.1.8 and Propositions 4.2.1 and 4.3.3 of {cite}`HarauxJendoubi2015`). Omega-limit sets of sets, in the
form of an intersection of closures as in {prf:ref}`def-limit-set`, are used by Kalies, Mischaikow, and Vandervorst for the flows of
$\mathbb{N}$ and of $[0,\infty)$ on compact metric spaces. They state without proofs that these sets are compact, that the time maps map
them onto themselves, and that a set and its closure have the same omega-limit set, together with the rules of
{prf:ref}`prop-rules-for-limit-sets` for two sets and a form of {prf:ref}`prop-limit-set-of-a-forward-invariant-compact-set` (Section 2.2,
Proposition 2.11 of {cite}`KaliesMischaikowVandervorst2014`).

In an article of 2021 Nishiguchi defines the limit set of a net of subsets of a topological space, with the omega-limit sets of semiflows as
a special case (Definition 2.13 and Remark 2.14 of {cite}`Nishiguchi2021`), and describes its points by convergent nets (Theorem 2.15 of
{cite}`Nishiguchi2021`) and, in first countable spaces, by sequences (Lemma 5.6 of {cite}`Nishiguchi2021`). If the sets of the net are not
empty and are, from some index on, contained in a set with a compact closure, then the limit set is not empty and compact, and every
neighbourhood of it contains the sets of the net from some index on (Lemma 3.13 of {cite}`Nishiguchi2021`). In a regular space it is
contained in the closure of every set with this property (Lemma 2.52 of {cite}`Nishiguchi2021`). For the net of the sets $\varphi_M(A)$ with
$M\in\mathcal{F}$ these are statements of {prf:ref}`thm-limit-sets-and-compactness` and {prf:ref}`prop-smallest-attracting-set`.

García-Ferreira and Rodríguez-López define in 2026 the omega-limit set of a set along a family of subsets of a semigroup that acts on a
compact metric space (Definition 2.2 of {cite}`GarciaFerreiraRodriguezLopez2026`). They quote from a paper of Braga Barros and Souza of 2010
a condition on the family under which this set is invariant (Lemma 2.3 of {cite}`GarciaFerreiraRodriguezLopez2026`). For filters it is the
condition of {prf:ref}`def-translation-invariant-filter`, which they find in Akin's book of 1997 on recurrence (p. 3 and Lemma 2.4 of
{cite}`GarciaFerreiraRodriguezLopez2026`). We have not seen the paper of 2010 and the book of 1997. The article of García-Ferreira and
Rodríguez-López is a preprint that has not been refereed. Teschl's book is cited in the preliminary version that its author has posted, and
the book of Haraux and Jendoubi and the articles of Kalies, Mischaikow, and Vandervorst and of Nishiguchi in the versions on arXiv.

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. The definition of limit sets along a filter, their rules, their
compactness and attraction, and their invariance are in `Mathlib/Dynamics/OmegaLimit.lean` (by Jean Lo). As here, the definition is for
arbitrary families of maps, and only the statements on invariance and on the images of a set under time maps assume a flow. The
connectedness of limit sets, the behaviour of time maps on them, the limits of trajectories, and the attraction to the maximal invariant
subset are in `TauCeti/Dynamics/Flow/OmegaLimit.lean`, and the compactness of limit sets and the limit sets of convergent trajectories are
in `TauCeti/Dynamics/OmegaLimit.lean`. The convergence in {prf:ref}`cor-convergence-to-a-totally-disconnected-set` is in
`TauCeti/Topology/OmegaLimit.lean`, for the maps of $\mathbb{R}$ that are continuous on a half-line, and the statement on continuous images
is in `TauCeti/Topology/MapClusterPt.lean`, as a statement on the cluster points of a map. These files are by the Tau Ceti contributors. The
statement on continuous images and those on connectedness and on the time maps that map a limit set onto itself concern the limit set of a
point, and so do the statements of Mathlib that give the description by sequences. Translation invariant filters have no name there: the
condition is a hypothesis of the statements that use it. {prf:ref}`def-translation-invariant-filter`,
{prf:ref}`prop-smallest-attracting-set`, {prf:ref}`prop-limit-set-of-a-forward-invariant-compact-set`, and
{prf:ref}`prop-closure-of-a-forward-orbit` have no links.
