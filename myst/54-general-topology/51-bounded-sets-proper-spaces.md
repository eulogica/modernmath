(sec-bounded-sets-proper-spaces)=
# Bounded sets and proper spaces

A set in a pseudometric space is bounded if the distances between its points are bounded ({prf:ref}`def-bounded-set`). Compact sets are bounded, but in general closed bounded sets are not
compact. The spaces in which they are compact are the proper spaces ({prf:ref}`def-proper-metric-space`); among them are the spaces $\mathbb{R}^n$ ({prf:ref}`thm-heine-borel`). In proper spaces
bounded sequences have convergent subsequences ({prf:ref}`prop-bounded-sequences`), and continuous functions with bounded sublevel sets attain their minimum
({prf:ref}`prop-minimum-proper-space`).

Boundedness and properness depend on the pseudometric, and not only on its topology ({prf:ref}`ex-proper-spaces`). The notation for balls is that of {prf:ref}`def-metric-topology`, and closed
subsets and finite products carry the pseudometrics of {prf:ref}`prop-induced-pseudometric` and {prf:ref}`prop-finite-product-metric`.

:::{prf:definition} Bounded set, diameter
:label: def-bounded-set

Let $X$ be a pseudometric space. The *diameter* of a nonempty set $A\subseteq X$ is
$$
\operatorname{diam}(A)=\sup\{d(x,y):x,y\in A\}\in[0,\infty],
$$
and $\operatorname{diam}(\emptyset)=0$. The set $A$ is *bounded* if $\operatorname{diam}(A)<\infty$, that is, if there is $C\in\mathbb{R}$ with $d(x,y)\le C$ for all $x,y\in A$. A map from a set to $X$ is *bounded* if its image is bounded.
:::

:::{prf:proposition} Bounded sets
:label: prop-bounded-sets

Let $X$ be a pseudometric space, $A,B\subseteq X$, and $x\in X$.

1. If $A\subseteq B$, then $\operatorname{diam}(A)\le\operatorname{diam}(B)$. Moreover $\operatorname{diam}(\overline{A})=\operatorname{diam}(A)$, and
   $\operatorname{diam}(B[x,r])\le2r$ for $r\ge0$. If $a\in A$ and $b\in B$, then $\operatorname{diam}(A\cup B)\le\operatorname{diam}(A)+d(a,b)+\operatorname{diam}(B)$.
1. The set $A$ is bounded if and only if $A\subseteq B[x,r]$ for some $r\in\mathbb{R}$, and if and only if $A\subseteq B(x,r)$ for some $r\in\mathbb{R}$.
1. Subsets, closures, and finite unions of bounded sets are bounded.
1. Every compact subset of $X$ is bounded. The set of the terms of a convergent sequence is bounded.
1. Let $(X_i)_{i\in I}$ be a finite nonempty family of pseudometric spaces, and let $A_i\subseteq X_i$ be nonempty for every $i\in I$. The set $\prod_{i\in I}A_i$ is bounded in $\prod_{i\in I}X_i$ if and only if every $A_i$ is bounded.

:::

:::{prf:proof}
(1) The first claim is clear. Let $y,z\in\overline{A}$ and $\varepsilon>0$. There are $a,b\in A$ with $d(y,a)<\varepsilon$ and $d(z,b)<\varepsilon$ ({prf:ref}`prop-metric-convergence`(2)), so
$d(y,z)\le d(a,b)+2\varepsilon\le\operatorname{diam}(A)+2\varepsilon$. For $y,z\in B[x,r]$ we have $d(y,z)\le d(y,x)+d(x,z)\le2r$. For $y\in A$ and $z\in B$ we have $d(y,z)\le d(y,a)+d(a,b)+d(b,z)$, and this gives
the last claim.

(2) If $A$ is bounded and $a\in A$, then $A\subseteq B[x,r]$ for $r=d(x,a)+\operatorname{diam}(A)$, and $B[x,r]\subseteq B(x,r+1)$. If $A$ is contained in a ball with centre $x$, it is bounded by (1). For $A=\emptyset$ all
conditions hold.

(3) This follows from (1), and for unions from (2).

(4) If $A$ is compact, it is covered by finitely many of the open sets $B(x,n)$ with $n\in\mathbb{N}$ ({prf:ref}`prop-metric-balls`(4)), so it is contained in one of them. The terms of a convergent sequence and its
limit form a compact set ({prf:ref}`prop-compact-sets`(7)).

(5) By {prf:ref}`def-bounded-set` and the formula for the pseudometric of the product, $\operatorname{diam}(\prod_{i\in I}A_i)=\max_{i\in I}\operatorname{diam}(A_i)$.
:::

:::{prf:theorem} Extreme values
:label: thm-extreme-values

Let $X$ be a topological space, $K\subseteq X$ a nonempty compact set, and $f\colon X\to\mathbb{R}$ a function that is continuous on $K$. Then there are $x,y\in K$ with $f(x)\le f(z)\le f(y)$ for all $z\in K$.
:::

:::{prf:proof}
The set $f(K)$ is compact ({prf:ref}`prop-compact-sets`(3)). Suppose that it has no least element. Then the open sets $(t,\infty)$ with $t\in f(K)$ cover it, and so do finitely many of them. The least of these finitely
many numbers $t$ lies in $f(K)$ and in none of the sets, a contradiction. So there is $x\in K$ such that $f(x)$ is the least element of $f(K)$. The existence of $y$ follows from this for $-f$.
:::

:::{prf:proposition} Distance to a compact set
:label: prop-distance-to-compact

Let $X$ be a pseudometric space and $K\subseteq X$ a compact set.

1. If $K$ is not empty, then for every $x\in X$ there is $a\in K$ with $d(x,a)=d(x,K)$.
1. If $U\subseteq X$ is open and $K\subseteq U$, there is $r>0$ such that $B(a,r)\subseteq U$ for every $a\in K$.
1. If $F\subseteq X$ is closed and disjoint from $K$, there is $r>0$ such that $d(a,b)\ge r$ for all $a\in K$ and $b\in F$.

:::

:::{prf:proof}
(1) Apply {prf:ref}`thm-extreme-values` to the function $a\mapsto d(x,a)$, which is continuous ({prf:ref}`prop-distance-function`).

(2) If $K=\emptyset$ or $U=X$, take $r=1$. Otherwise the continuous function $a\mapsto d(a,X\setminus U)$ is positive on $K$, because $X\setminus U$ is closed ({prf:ref}`prop-distance-to-set`). By
{prf:ref}`thm-extreme-values` it has a least value $r>0$ on $K$, and $B(a,r)\cap(X\setminus U)=\emptyset$ for every $a\in K$ ({prf:ref}`prop-distance-to-set`(3)).

(3) This is (2) for $U=X\setminus F$.
:::

:::{prf:definition} Proper pseudometric space
:label: def-proper-metric-space

A pseudometric space $X$ is *proper* if the closed ball $B[x,r]$ is compact for every $x\in X$ and every $r\in\mathbb{R}$.
:::

:::{prf:theorem} Closed bounded sets in proper spaces
:label: thm-heine-borel

1. A pseudometric space $X$ is proper if and only if every closed bounded subset of $X$ is compact, and if and only if every bounded subset of $X$ has compact closure.
1. A subset of a proper metric space is compact if and only if it is closed and bounded.
1. For every $n\ge1$ the space $\mathbb{R}^n$ with the Euclidean metric is proper, and so is $\mathbb{R}^n$ with the metric $\max_i|x_i-y_i|$. So a subset of $\mathbb{R}^n$ is compact if and only if it is closed and bounded.

:::

:::{prf:proof}
(1) If $X$ is proper and $A\subseteq X$ is bounded, then $\overline{A}$ is contained in a closed ball ({prf:ref}`prop-bounded-sets`). So it is a closed subset of a compact set, and it is compact
({prf:ref}`prop-compact-sets`(2)). In particular $A$ is compact if it is closed. Closed balls are closed and bounded ({prf:ref}`prop-metric-balls`(3) and {prf:ref}`prop-bounded-sets`(1)), so both conditions imply that $X$ is
proper.

(2) Metric spaces are Hausdorff spaces ({prf:ref}`thm-metric-perfectly-normal`), so their compact subsets are closed ({prf:ref}`thm-compact-sets-hausdorff`(2)), and they are bounded by
{prf:ref}`prop-bounded-sets`(4). The converse is (1).

(3) Let $a\le b$ be real numbers. We show that $[a,b]$ is compact. Let $(U_i)_{i\in I}$ be an open cover of $[a,b]$, let $S$ be the set of all $t\in[a,b]$ such that $[a,t]$ is covered by finitely many of the sets $U_i$, and let
$s=\sup S$. There are $i\in I$ and $\varepsilon>0$ with $(s-\varepsilon,s+\varepsilon)\subseteq U_i$, and there is $t\in S$ with $t>s-\varepsilon$. If $t'\in[a,b]$ and $t'<s+\varepsilon$, then $[a,t']\subseteq[a,t]\cup U_i$, so $t'\in S$.
Hence $s\in S$ and $s=b$, and $[a,b]$ is covered by finitely many sets $U_i$.

The closed balls of radius $r\ge0$ for the metric $\max_i|x_i-y_i|$ are the products of $n$ intervals $[x_i-r,x_i+r]$ ({prf:ref}`prop-finite-product-metric`), and they are compact by {prf:ref}`thm-tychonoff`. The
Euclidean metric has the same topology, and its closed ball with centre $x$ and radius $r$ is a closed subset of the ball for the other metric. So it is compact. A subset of $\mathbb{R}^n$ is bounded for one metric if and only if it
is bounded for the other, and the last claim is (2).
:::

:::{prf:proposition} Proper spaces
:label: prop-proper-metric-spaces

Let $X$ be a pseudometric space.

1. If $X$ is nonempty, the following are equivalent: $X$ is proper; there are $x\in X$ and a sequence $(r_n)$ of real numbers with $r_n\to\infty$ such that $B[x,r_n]$ is compact for every $n$; there is $x\in X$ such that the map $X\to\mathbb{R}$, $y\mapsto d(x,y)$, is
   proper. If they hold, this map is proper for every $x\in X$.
1. If $X$ is a compact space, it is proper.
1. If $X$ is proper, it is locally compact, $\sigma$-compact, and second countable.
1. Closed subspaces of proper spaces and products of finite nonempty families of proper spaces are proper.

:::

:::{prf:proof}
(1) Let $x\in X$ and let $(r_n)$ be such a sequence. For $y\in X$ and $r\in\mathbb{R}$ there is $n$ with $d(x,y)+r\le r_n$. So $B[y,r]$ is a closed subset of the compact set $B[x,r_n]$ ({prf:ref}`prop-metric-balls`), and it
is compact. The map $f\colon y\mapsto d(x,y)$ is continuous ({prf:ref}`prop-distance-function`). So it is proper if and only if $f^{-1}(K)$ is compact for every compact set $K\subseteq\mathbb{R}$
({prf:ref}`thm-proper-maps-compact-sets`). If this holds, the sets $B[x,n]=f^{-1}([0,n])$ are compact, and $X$ is proper. Conversely let $X$ be proper. A compact set $K\subseteq\mathbb{R}$ is contained in an interval $(-\infty,r]$, and
$f^{-1}(K)$ is a closed subset of $B[x,r]$, hence compact. So $f$ is proper, for every $x\in X$.

(2) Closed balls are closed subsets of the compact space $X$.

(3) The sets $B[x,r]$ with $r>0$ are compact and form a fundamental system of neighbourhoods of $x$, so $X$ is locally compact. As $X=\bigcup_{n\in\mathbb{N}}B[x,n]$, it is $\sigma$-compact; for $X=\emptyset$ this is clear. So $X$ is a Lindelöf space
({prf:ref}`prop-sigma-compact-sets`(5)), and it is second countable ({prf:ref}`thm-separable-metric-spaces`).

(4) Closed balls of a closed subspace $A\subseteq X$ are the intersections of $A$ with closed balls of $X$ with centres in $A$. Closed balls of a finite product are products of closed balls, and these are compact by
{prf:ref}`thm-tychonoff`.
:::

:::{prf:proposition} Bounded sequences in proper spaces
:label: prop-bounded-sequences

Let $X$ be a proper pseudometric space, $A\subseteq X$ a bounded set, and $(x_n)$ a sequence in $X$ with $x_n\in A$ for infinitely many $n$. Then $(x_n)$ has a subsequence that converges to a point of $\overline{A}$. In particular every
bounded sequence in $\mathbb{R}^n$ has a convergent subsequence.
:::

:::{prf:proof}
The set $\overline{A}$ is compact by {prf:ref}`thm-heine-borel`(1). As $X$ is first countable ({prf:ref}`prop-metric-balls`(2)), $\overline{A}$ is sequentially compact
({prf:ref}`thm-sequentially-countably-compact`(2)), and the claim is {prf:ref}`prop-sequentially-compact-sets`(1). The spaces $\mathbb{R}^n$ are proper by {prf:ref}`thm-heine-borel`(3).
:::

:::{prf:proposition} Minima on proper spaces
:label: prop-minimum-proper-space

Let $X$ be a proper pseudometric space.

1. Let $f\colon X\to\mathbb{R}$ be a continuous function and $x_0\in X$ a point such that the set $\{x\in X:f(x)\le f(x_0)\}$ is bounded. Then there is $x\in X$ with $f(x)\le f(y)$ for all $y\in X$.
1. Let $A\subseteq X$ be a nonempty closed set. For every $x\in X$ there is $a\in A$ with $d(x,a)=d(x,A)$.

:::

:::{prf:proof}
(1) The set $K=\{x\in X:f(x)\le f(x_0)\}$ is closed and bounded, so it is compact ({prf:ref}`thm-heine-borel`(1)), and it contains $x_0$. By {prf:ref}`thm-extreme-values` there is $x\in K$ with $f(x)\le f(y)$ for all
$y\in K$. If $y\notin K$, then $f(x)\le f(x_0)<f(y)$.

(2) The subspace $A$ is proper ({prf:ref}`prop-proper-metric-spaces`(4)), and the function $a\mapsto d(x,a)$ on $A$ is continuous. For $a_0\in A$ the set of all $a\in A$ with $d(x,a)\le d(x,a_0)$ is contained in a ball, so it is bounded.
Apply (1).
:::

:::{prf:example}
:label: ex-proper-spaces

1. An infinite set $X$ with the discrete metric of {prf:ref}`ex-metric-spaces` is locally compact, closed, and bounded in itself, but it is not compact. So it is not proper.
1. The interval $(0,1)$ with the metric $|x-y|$ is closed and bounded in itself, and it is not compact. So it is not proper, although it is homeomorphic to the proper space $\mathbb{R}$.
1. The metric $\min(1,|x-y|)$ on $\mathbb{R}$ defines the usual topology ({prf:ref}`prop-extended-pseudometrics`(1)). All subsets of $\mathbb{R}$ are bounded for this metric, and $\mathbb{R}$ is not proper for it.

:::

% history

Bounded sets and extreme values belong to the oldest results on metric spaces. Fréchet showed in
1906 that a continuous real function on a compact closed set of an abstract space attains its
greatest value, a theorem that Weierstrass had stated for sets of points and Arzelà for sets of
curves (no. 11 of {cite}`Frechet1906`). Fréchet also proved a converse: if every continuous
function on a set of a metric space is bounded and attains its greatest value, the set is
compact and closed (no. 50 of {cite}`Frechet1906`).

For the line, Borel showed in 1895 that finitely many intervals of a countable family suffice to
cover a closed interval {cite:p}`Borel1895`, and Lebesgue extended the statement to arbitrary
families (p. 132 of {cite}`Engelking1989`). {prf:ref}`thm-heine-borel` for Euclidean spaces is
in Hausdorff's book of 1914, in the form that a set is bounded if and only if every infinite
subset has a limit point (p. 317 of {cite}`Hausdorff1914`). The same book notes that in the
space of rational numbers a bounded set can be without limit points (p. 311 of
{cite}`Hausdorff1914`).

Spaces in which all bounded closed sets are compact are important in geometry. Hopf and Rinow
proved in 1931 that on a surface with a Riemannian metric this property is equivalent to the
convergence of all Cauchy sequences {cite:p}`HopfRinow1931`. The extension to locally compact
spaces in which the distance is measured along curves is called the Hopf–Rinow theorem (Chapter
I.3, Proposition 3.7 of {cite}`BridsonHaefliger1999`). The word proper refers to the condition
that the distance to a point be a proper map, as in {prf:ref}`prop-proper-metric-spaces`
(Chapter I.3, Remark 3.9 of {cite}`BridsonHaefliger1999`).

The text follows Engelking (Sections 3.2 and 4.1 of {cite}`Engelking1989`) for bounded and
compact sets, and Bridson and Haefliger {cite:p}`BridsonHaefliger1999` and Cornulier and de la
Harpe (Remark 2.A.8(6) of {cite}`CornulierHarpe2016`) for proper spaces.

% formalisation-note

The statements are formalised in Mathlib, in the folder `Topology/MetricSpace`: in the files `Bounded.lean`, by Jeremy Avigad, Robert Y. Lewis, Johannes Hölzl, Mario Carneiro, and Sébastien Gouëzel, and
`ProperSpace.lean`, by Sébastien Gouëzel.
