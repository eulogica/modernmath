(sec-monotone-maps)=
# Monotone maps and limits

A monotone map between linearly ordered sets has limits from the left and from the right at every point, if suprema and infima exist
in the target ({prf:ref}`thm-monotone-one-sided-limits`). It is continuous outside a countable set if the target is second
countable ({prf:ref}`thm-monotone-discontinuities`), and it is continuous if its image is dense in a densely ordered space
({prf:ref}`prop-monotone-dense-image`). An increasing net converges to its supremum
({prf:ref}`thm-monotone-convergence`). This is the reason why the limit superior and the limit inferior of a map exist. They are its greatest and its
least cluster point ({prf:ref}`thm-limsup-cluster-points`). The page ends with càdlàg maps, the right-continuous maps that
have limits from the left.

Let $X$ and $Y$ be preordered sets. A map $f\colon X\to Y$ is *increasing* if $x\le y$ implies $f(x)\le f(y)$, *decreasing* if $x\le y$ implies
$f(y)\le f(x)$, and *monotone* if it is increasing or decreasing. Results on increasing maps give results on decreasing maps, by passing to
the opposite order of $X$ or $Y$. Suprema and infima are defined on [](#sec-closed-orders), and complete and Dedekind complete linear orders are in
{prf:ref}`def-complete-linear-order`.

:::{prf:theorem} Monotone convergence
:label: thm-monotone-convergence

Let $D$ be a nonempty preordered set in which every two elements have an upper bound, $X$ a topological space with a partial order, and
$f\colon D\to X$ an increasing net.

1. If $X$ is a pospace and $f$ converges to $x\in X$, then $x$ is the supremum of $f(D)$.
1. Let $X$ be a linearly ordered space or, more generally, a product of linearly ordered spaces with the componentwise order. If $f(D)$ has a supremum $s$ in $X$, then $f$ converges to $s$.
1. Let $X$ be a Dedekind complete linearly ordered space. If $f(D)$ has an upper bound, then $f$ converges. Otherwise there is for every $y\in X$ an element $d\in D$ with
   $f(e)>y$ for all $e\ge d$.

:::

:::{prf:proof}
(1) Let $d\in D$. We have $f(d)\le f(e)$ for all $e\ge d$, so $f(d)\le x$ by {prf:ref}`prop-closed-order-criteria`(1). So $x$ is an upper bound of $f(D)$. If $u$ is
an upper bound of $f(D)$, then $x\le u$ by the same proposition.

(2) Let $X$ be a linearly ordered space. If $a<s$, there is $d\in D$ with $f(d)>a$, and then $f(e)>a$ for all $e\ge d$. If $b>s$, then $f(e)<b$ for all
$e\in D$. So $f$ converges to $s$ ({prf:ref}`prop-order-topology-base`(3)). Let $X$ be a product of linearly ordered spaces $X_i$. The point $s_i$ is the supremum of the
set of the points $f(d)_i$ with $d\in D$, because an upper bound $u<s_i$ of this set would give an upper bound of $f(D)$ that is smaller than $s$, with $s_i$
replaced by $u$. So all components of $f$ converge, and $f$ converges to $s$ ({prf:ref}`prop-product-continuity`).

(3) The first claim follows from (2). If $y\in X$ is not an upper bound of $f(D)$, there is $d\in D$ with $f(d)>y$, and $f(e)\ge f(d)$ for $e\ge d$.
:::

:::{prf:definition} One-sided limits, one-sided continuity
:label: def-one-sided-limits

Let $X$ be a linearly ordered space, $Y$ a topological space, $f\colon X\to Y$ a map, and $x\in X$. The map $f$ is *left-continuous* at $x$ if it is
continuous at $x$ relative to $(\leftarrow,x]$, and *right-continuous* at $x$ if it is continuous at $x$ relative to $[x,\to)$.

Let $Y$ be a Hausdorff space. Suppose that $x$ belongs to the closure of $(\leftarrow,x)$, that is, that $x$ is not the least element of $X$ and has no immediate
predecessor. If $f$ has a limit at $x$ relative to $(\leftarrow,x)$, this limit is unique. It is called the *limit from the left* of $f$ at $x$ and is denoted by $f(x-)$. If $x$ does
not belong to the closure of $(\leftarrow,x)$, let $f(x-)=f(x)$. The *limit from the right* $f(x+)$ is defined in the same way, with $(x,\to)$ in place of $(\leftarrow,x)$.
:::

A map $f\colon X\to Y$ is continuous at $x$ if and only if it is left-continuous and right-continuous at $x$, by
{prf:ref}`prop-order-topology-base`(2). If $Y$ is a Hausdorff space, $f$ is left-continuous at $x$ if and only if $f(x-)$ exists and is equal to
$f(x)$.

:::{prf:theorem} One-sided limits of monotone maps
:label: thm-monotone-one-sided-limits

Let $X$ and $Y$ be linearly ordered spaces, where $Y$ is Dedekind complete, and let $f\colon X\to Y$ be an increasing map.

1. The limits $f(x-)$ and $f(x+)$ exist for every $x\in X$. If $x$ belongs to the closure of $(\leftarrow,x)$, then $f(x-)=\sup\{f(t):t<x\}$. If $x$ belongs to the closure of
   $(x,\to)$, then $f(x+)=\inf\{f(t):t>x\}$.
1. We have $f(x-)\le f(x)\le f(x+)$ for $x\in X$, and $f(x+)\le f(y-)$ for $x<y$ in $X$.
1. The map $f$ is continuous at $x$ if and only if $f(x-)=f(x+)$.

:::

:::{prf:proof}
(1) Let $x$ belong to the closure of $(\leftarrow,x)$. This set is not empty, and $f(x)$ is an upper bound of the set $\{f(t):t<x\}$. So this set has a supremum
$s$. The set $(\leftarrow,x)$ is a nonempty linearly ordered set, and the restriction of $f$ to it is an increasing net, which converges to $s$
({prf:ref}`thm-monotone-convergence`(2)). For $a<x$ the set $(a,x)$ is the intersection of $(\leftarrow,x)$ with a neighbourhood of $x$. So $s$ is the limit of $f$ at $x$
relative to $(\leftarrow,x)$. The claim on $f(x+)$ follows by passing to the opposite orders.

(2) The first inequalities follow from (1). Let $x<y$. If $f(x+)$ is not $f(x)$, then $x$ belongs to the closure of $(x,\to)$, and there is $t\in(x,y)$ with
$f(x+)\le f(t)$. Otherwise let $t=x$. So there is $t\in[x,y)$ with $f(x+)\le f(t)$, and $f(t)\le f(y-)$ by (1), because $f(t)\le f(y)$.

(3) By (2) the condition $f(x-)=f(x+)$ is equivalent to $f(x-)=f(x)=f(x+)$.
:::

:::{prf:theorem} Discontinuities of monotone maps
:label: thm-monotone-discontinuities

Let $X$ and $Y$ be linearly ordered spaces and let $f\colon X\to Y$ be a monotone map.

1. If $Y$ is second countable, the set of the points of $X$ at which $f$ is not continuous is countable.
1. If $X$ is second countable, the set of the points $y\in Y$ for which $f^{-1}(\{y\})$ has more than one point is countable.

:::

:::{prf:proof}
We may assume that $f$ is increasing.

(1) Let $E$ be a countable dense subset of $Y$, and let $S$ be the set of the points $x\in X$ at which $f$ is not left-continuous. Let $x\in S$. We claim that there is $b_x<f(x)$ with $f(t)\le b_x$ for all $t<x$. Otherwise
there is for every $b<f(x)$ a point $t<x$ with $f(t)>b$, and $f(u)\in(b,f(x)]$ for all $u\in(t,x]$. Then $f$ is left-continuous at $x$. If $x<x'$ are points of $S$, then $f(x)\le b_{x'}$. So
the sets $(b_x,f(x)]$ with $x\in S$ are disjoint. If $(b_x,f(x))$ is not empty, it contains a point of $E$. Otherwise $f(x)$ is the immediate successor of $b_x$. There are only countably many
points in $Y$ that have an immediate successor ({prf:ref}`thm-order-topology-countability`(2)), and $b_x<f(x)\le b_{x'}$ for $x<x'$ in $S$. So $S$ is countable. The set of the points at which $f$
is not right-continuous is countable by the same argument for the opposite orders.

(2) Let $T$ be the set of the points $y$ in (2). For $y\in T$ choose $a_y<b_y$ in $f^{-1}(\{y\})$. If $y<y'$ are points of $T$, then $b_y<a_{y'}$, because $f$ is increasing. So the
intervals $(a_y,b_y)$ are disjoint and the points $a_y$ are distinct. Only countably many of the intervals are not empty, because $X$ is separable. If $(a_y,b_y)$ is empty, $a_y$ has an immediate
successor. So $T$ is countable by {prf:ref}`thm-order-topology-countability`(2).
:::

:::{prf:proposition} Monotone maps with dense image
:label: prop-monotone-dense-image

Let $X$ and $Y$ be linearly ordered spaces and let $f\colon X\to Y$ be a monotone map.

1. If $f(X)$ is dense in $Y$ and $Y$ is densely ordered, then $f$ is continuous.
1. If $f$ is strictly increasing and surjective, then $f$ is a homeomorphism.

:::

:::{prf:proof}
(1) We may assume that $f$ is increasing. Let $b\in Y$ and let $x\in X$ with $f(x)>b$. The interval $(b,f(x))$ is open and not empty, so it contains a point $f(t)$. Then $t<x$, and
$f(u)\ge f(t)>b$ for all $u\in(t,\to)$. So $f^{-1}((b,\to))$ is a neighbourhood of each of its points. The proof for $f^{-1}((\leftarrow,b))$ is the same, and $f$ is
continuous by {prf:ref}`prop-order-topology-base`(4).

(2) The images and the inverse images of open rays under $f$ are open rays.
:::

:::{prf:proposition} Increasing maps and suprema
:label: prop-monotone-maps-suprema

Let $X$ and $Y$ be linearly ordered spaces and let $f\colon X\to Y$ be an increasing map.

1. Let $A\subseteq X$ be a nonempty set that has a supremum $s$. If $f$ is left-continuous at $s$, then $f(s)$ is the supremum of $f(A)$.
1. The map $f$ is left-continuous at every point of $X$ if and only if $f(\sup A)$ is the supremum of $f(A)$ for every nonempty set $A\subseteq X$ that has a supremum.

The same holds for infima and right-continuous maps. So an increasing map is continuous if and only if it preserves the suprema and infima of nonempty sets that exist in $X$.
:::

:::{prf:proof}
(1) The point $f(s)$ is an upper bound of $f(A)$. Let $u<f(s)$. The set $\{x\le s:f(x)>u\}$ is the intersection of $(\leftarrow,s]$ with a neighbourhood of $s$, and $s\in\overline{A}$
({prf:ref}`prop-suprema-closure`(2)). So there is $x\in A$ with $f(x)>u$, and $u$ is not an upper bound of $f(A)$.

(2) By (1) one direction is clear. Suppose that $f$ preserves suprema, and let $s\in X$. If $s$ does not belong to the closure of $(\leftarrow,s)$, every map is left-continuous at $s$.
Otherwise $s$ is the supremum of the nonempty set $(\leftarrow,s)$. For $b<f(s)$ there is $t<s$ with $f(t)>b$, and $f(u)\in(b,f(s)]$ for all $u\in(t,s]$. So $f$ is left-continuous at
$s$. The other claims follow by passing to the opposite orders.
:::

:::{prf:definition} Limit superior and limit inferior
:label: def-limit-superior

Let $X$ be a complete linearly ordered set, $\mathcal{F}$ a filter on a set $I$, and $f\colon I\to X$ a map. The *limit superior* and the *limit inferior* of $f$
along $\mathcal{F}$ are
$$
\limsup_{\mathcal{F}}f=\inf_{M\in\mathcal{F}}\,\sup f(M),\qquad\liminf_{\mathcal{F}}f=\sup_{M\in\mathcal{F}}\,\inf f(M).
$$
For a net or a sequence $f$ they are taken along the filter of sections. So $\limsup_n x_n=\inf_n\sup_{m\ge n}x_m$ for a sequence $(x_n)$ in $X$.
:::

:::{prf:theorem} Limit superior and cluster points
:label: thm-limsup-cluster-points

Let $X$ be a complete linearly ordered space, $\mathcal{F}$ a proper filter on a set $I$, and $f\colon I\to X$ a map.

1. The limit superior of $f$ along $\mathcal{F}$ is the greatest cluster point of $f$ along $\mathcal{F}$, and the limit inferior is the least one. In particular
   $\liminf_{\mathcal{F}}f\le\limsup_{\mathcal{F}}f$.
1. The map $f$ has limit $x$ along $\mathcal{F}$ if and only if $\liminf_{\mathcal{F}}f=x=\limsup_{\mathcal{F}}f$.
1. Let $Y$ be a complete linearly ordered space and $g\colon X\to Y$ an increasing map that is continuous at the point $\limsup_{\mathcal{F}}f$. Then
   $\limsup_{\mathcal{F}}g\circ f=g(\limsup_{\mathcal{F}}f)$.
1. Let $X$ be densely ordered and let $E\subseteq X$ be a dense set. The map $f$ has a limit along $\mathcal{F}$ if and only if there are no $a<b$ in $E$ such that every set of
   $\mathcal{F}$ contains elements $i$ and $j$ with $f(i)<a$ and $f(j)>b$.

:::

:::{prf:proof}
Let $l=\liminf_{\mathcal{F}}f$ and $u=\limsup_{\mathcal{F}}f$.

(1) Let $x$ be a cluster point of $f$. For $M\in\mathcal{F}$ we have $x\in\overline{f(M)}\subseteq(\leftarrow,\sup f(M)]$. So $x\le u$. We show that $u$ is a cluster point. Let $V$ be a
neighbourhood of $u$ and $M\in\mathcal{F}$. If $u$ is not the greatest element of $X$, there is $b>u$ with $[u,b)\subseteq V$, and there is $M'\in\mathcal{F}$ with
$\sup f(M')<b$. We replace $M$ by $M\cap M'$. If $u$ is not the least element of $X$, there is $a<u$ with $(a,u]\subseteq V$, and there is $i\in M$ with $f(i)>a$, because $\sup f(M)\ge u$.
Otherwise let $i$ be an element of $M$, which is not empty because $\mathcal{F}$ is proper. In all cases $f(i)\in V$. The claim on $l$ follows by passing to the opposite order.

(2) If $f$ has limit $x$, then $x$ is a cluster point. Every cluster point $y$ is a limit of $f$ along a proper filter finer than $\mathcal{F}$ ({prf:ref}`prop-map-limits`(3)), so $y=x$, because $X$ is a Hausdorff space. So $l=x=u$ by (1).
Conversely, let $l=x=u$. For $b>x$ there is $M\in\mathcal{F}$ with $\sup f(M)<b$, and for $a<x$ there is $M\in\mathcal{F}$ with $\inf f(M)>a$. So $f$ has limit $x$ by
{prf:ref}`prop-order-topology-base`(3).

(3) By (1) and {prf:ref}`prop-map-limits`(3) the map $f$ has limit $u$ along an ultrafilter finer than $\mathcal{F}$. So $g\circ f$ has limit $g(u)$ along it, and $g(u)$ is a cluster point of
$g\circ f$ along $\mathcal{F}$. So $g(u)\le\limsup_{\mathcal{F}}g\circ f$. For $M\in\mathcal{F}$ we have $\limsup_{\mathcal{F}}g\circ f\le\sup g(f(M))\le g(\sup f(M))$. By
{prf:ref}`prop-monotone-maps-suprema`, for infima, $g(u)$ is the infimum of the points $g(\sup f(M))$ with $M\in\mathcal{F}$. So $\limsup_{\mathcal{F}}g\circ f\le g(u)$.

(4) Suppose that $f$ has limit $x$, and let $a<b$ be in $E$. If $x>a$, then $\{i:f(i)>a\}\in\mathcal{F}$. If $x\le a$, then $\{i:f(i)<b\}\in\mathcal{F}$. In both cases a set of $\mathcal{F}$
does not contain two such elements. If $f$ has no limit, then $l<u$ by (1) and (2). There are $a<b$ in $E$ with $l<a<b<u$ ({prf:ref}`prop-densely-ordered-spaces`(3)). Since $l$ and $u$
are cluster points of $f$, every set of $\mathcal{F}$ contains elements $i$ and $j$ with $f(i)<a$ and $f(j)>b$.
:::

:::{prf:definition} Càdlàg map
:label: def-cadlag

Let $X$ be a linearly ordered space and $Y$ a Hausdorff space. A map $f\colon X\to Y$ is *càdlàg* if $f$ is right-continuous at every point of $X$ and the limit from the left $f(x-)$ exists for
every $x\in X$. It is *càglàd* if it is left-continuous at every point and the limit from the right exists at every point.
:::

The names are abbreviations of the French words for “right-continuous with limits from the left” and “left-continuous with limits from the right”. A càglàd map is a càdlàg map for the opposite order
of $X$.

:::{prf:proposition} Properties of càdlàg maps
:label: prop-cadlag

Let $X$ be a linearly ordered space.

1. Every continuous map from $X$ to a Hausdorff space is càdlàg. If $f\colon X\to Y$ and $g\colon X\to Z$ are càdlàg maps and $\varphi\colon Y\times Z\to T$ is a continuous map to a Hausdorff space $T$, then
   $x\mapsto\varphi(f(x),g(x))$ is càdlàg. In particular the sums and products of càdlàg functions $X\to\mathbb{R}$ are càdlàg.
1. If $f$ is a càdlàg map from $X$ to a metric space and $K\subseteq X$ is compact, then $f(K)$ is bounded.
1. If $X$ is second countable, a càdlàg map $f$ from $X$ to a metric space is continuous outside a countable set.
1. If $X$ is second countable and $f\colon X\to Y$ is a map to a topological space $Y$ that is right-continuous at every point, then the subspace $f(X)$ of $Y$ is separable.

:::

:::{prf:proof}
(1) The first claim is clear. The map $x\mapsto(f(x),g(x))$ is right-continuous and has the limits from the left $(f(x-),g(x-))$ ({prf:ref}`prop-product-continuity`), and
$\varphi$ is continuous.

Let $d$ be the metric in (2) and (3). For $x\in X$ and $\varepsilon>0$ there is a neighbourhood $U$ of $x$ such that $d(f(t),f(x))<\varepsilon$ for all $t\in U$ with $t\ge x$ and
$d(f(t),f(x-))<\varepsilon$ for all $t\in U$ with $t<x$. If $x$ does not belong to the closure of $(\leftarrow,x)$, we can choose $U$ so that there are no such points $t<x$.

(2) Every $x\in K$ has a neighbourhood $U$ such that $f(U)$ is contained in the union of the balls of radius $1$ around $f(x)$ and $f(x-)$. Finitely many of these neighbourhoods cover $K$. So
$f(K)$ is bounded.

(3) A right-continuous map is continuous at $x$ if and only if $f(x-)=f(x)$. For $n\ge1$ let $S_n$ be the set of the points $x\in X$ with $d(f(x-),f(x))>\frac1n$. Let $x\in X$, and let
$U$ be an open neighbourhood of $x$ as above for $\varepsilon=\frac1{3n}$. If $t\in U$ and $t>x$, then $f(t)$ and $f(t-)$ have distance at most $\varepsilon$ from $f(x)$, because $f(t-)$ is equal to $f(t)$ or
is a limit of points $f(r)$ with $r\in U$ and $r>x$. So $d(f(t-),f(t))\le2\varepsilon<\frac1n$. If $t\in U$ and $t<x$, the same holds with $f(x-)$ in place of $f(x)$. So $U\cap S_n\subseteq\{x\}$. So
$S_n$ is a discrete subset of $X$ ({prf:ref}`prop-discrete-subsets`). It is countable, because the subspace $S_n$ is second countable ({prf:ref}`prop-second-countable`). The set of the points at which $f$ is not continuous is the
union of the sets $S_n$.

(4) Let $E$ be the union of a countable dense subset of $X$, the set of the points of $X$ that have an immediate successor, and the set of the greatest elements of $X$. It is countable
({prf:ref}`thm-order-topology-countability`). Let $x\in X\setminus E$, and let $W$ be a neighbourhood of $f(x)$. There is $b>x$ with $f([x,b))\subseteq W$. The interval $(x,b)$ is not empty, so it
contains a point of $E$. So $f(E)$ is dense in $f(X)$.
:::

:::{prf:example}
:label: ex-monotone-maps

1. Let $(x_n)$ be a sequence of distinct real numbers and $(c_n)$ a sequence of positive real numbers with $\sum_nc_n<\infty$. For $x\in\mathbb{R}$ let $f(x)$ be the sum of the numbers
   $c_n$ with $x_n\le x$. The function $f$ is increasing and càdlàg, and it is discontinuous exactly at the points $x_n$, where $f(x_n)-f(x_n-)=c_n$. The points $x_n$ can be all
   rational numbers. So the points of discontinuity of an increasing function can form a dense set.
1. Let $X$ be the two arrows space of {prf:ref}`ex-order-topology` and let $f\colon(0,1)\to X$, $f(t)=(t,1)$. This map is strictly increasing. The set $((t,0),\to)$ is a neighbourhood of
   $f(t)$, and its inverse image is $[t,1)$. So $f$ is not continuous at any point. The space $X$ is separable, so in {prf:ref}`thm-monotone-discontinuities`(1) separability is not enough.
1. For the sequence $x_n=(-1)^n(1+\frac1n)$ with $n\ge1$, in $[-\infty,\infty]$, we have $\limsup_nx_n=1$ and $\liminf_nx_n=-1$, but $\sup_nx_n=\frac32$ and $\inf_nx_n=-2$.

:::

% history

The page follows Bourbaki (Chapter IV, §5 of {cite}`Bourbaki1989`), who considers functions with
values in the extended real line and extends the results to compact linearly ordered spaces in an
exercise, and Rudin (Chapters 3 and 4 of {cite}`Rudin1976`). Bourbaki calls
{prf:ref}`thm-monotone-convergence`(2) the theorem of the monotone limit (Chapter IV, §5, no. 2,
Theorem 2 of {cite}`Bourbaki1989`). Munkres has {prf:ref}`prop-monotone-dense-image`(2) as an
exercise (Section 24, Exercise 7 of {cite}`Munkres2000`). {prf:ref}`prop-monotone-maps-suprema` is
similar to the theorem that the maps between directed complete partially ordered sets that
preserve the suprema of directed sets are the continuous maps for the Scott topologies
(Proposition II-2.1 of {cite}`GierzEtAl2003`).

The space of the càdlàg functions on $[0,1]$, with a topology of Skorohod, is used in the theory
of stochastic processes with jumps. Billingsley's book treats it (Chapter 3 of
{cite}`Billingsley1999`), and the results on càdlàg maps on this page are generalisations of
statements there.

% formalisation-note

The statements are formalised in Mathlib, in the following files of the folder `Topology/Order`: `MonotoneConvergence.lean` and `MonotoneContinuity.lean` (both by Heather
Macbeth and Yury Kudryashov), `Monotone.lean` (Johannes Hölzl, Mario Carneiro, and Yury Kudryashov), `LeftRightLim.lean` (Sébastien Gouëzel), `LiminfLimsup.lean` (Johannes
Hölzl, Mario Carneiro, Yury Kudryashov, and Yaël Dillies), and `Cadlag.lean` (Rémy Degenne, Nick Kuhn, Yongxi Lin, Rohit Manokaran, Etienne Marion, and Kexing Ying). In Mathlib the one-sided
limits are defined for all maps, and where there is no limit they are the value of the map.
