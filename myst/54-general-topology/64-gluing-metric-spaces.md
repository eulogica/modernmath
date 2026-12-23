(sec-gluing-metric-spaces)=
# Gluing metric spaces

Two metric spaces $X$ and $Y$ with maps from a common nonempty set $Z$ can be joined to one metric space if the two maps give almost the same distances on $Z$ ({prf:ref}`def-glued-distance`). If the two maps are isometric maps of a metric space $Z$, the result is the gluing of $X$ and $Y$ along $Z$
({prf:ref}`def-glued-metric-space`). There are also metrics on the disjoint union of any family of metric spaces ({prf:ref}`thm-metric-sums`), and direct limits of sequences of isometric maps ({prf:ref}`thm-metric-direct-limit`). These constructions are used for the Gromov–Hausdorff distance in
[](#sec-gromov-hausdorff).

Points of $X$ and of $Y$ are considered as points of the disjoint union $X\sqcup Y$. The gluing of topological spaces along open sets is treated in [](#sec-gluing).

:::{prf:definition} Glued distance
:label: def-glued-distance

Let $X$ and $Y$ be metric spaces, $Z$ a nonempty set, $\Phi\colon Z\to X$ and $\Psi\colon Z\to Y$ maps, and $\varepsilon\ge0$ a real number with
$$
|d(\Phi(p),\Phi(q))-d(\Psi(p),\Psi(q))|\le2\varepsilon\qquad\text{for all }p,q\in Z.
$$
The *glued distance* $d_\varepsilon$ on $X\sqcup Y$ is the distance of $X$ for two points of $X$, the distance of $Y$ for two points of $Y$, and
$$
d_\varepsilon(x,y)=d_\varepsilon(y,x)=\varepsilon+\inf_{p\in Z}\bigl(d(x,\Phi(p))+d(\Psi(p),y)\bigr)\qquad\text{for }x\in X\text{ and }y\in Y.
$$
:::

:::{prf:proposition} Glued distance
:label: prop-glued-distance

In the situation of {prf:ref}`def-glued-distance` the map $d_\varepsilon$ is a pseudometric on $X\sqcup Y$ with $d_\varepsilon(\Phi(p),\Psi(p))=\varepsilon$ for all $p\in Z$. If $\varepsilon>0$, it is a metric, and its topology is the sum topology.
:::

:::{prf:proof}
The map $d_\varepsilon$ is symmetric. For the triangle inequality let first $x,x'\in X$ and $y\in Y$. For every $p\in Z$ we have $d(x,\Phi(p))+d(\Psi(p),y)\le d(x,x')+d(x',\Phi(p))+d(\Psi(p),y)$, and hence $d_\varepsilon(x,y)\le d(x,x')+d_\varepsilon(x',y)$. For $p,q\in Z$ we have
$$
\begin{aligned}
&\varepsilon+d(x,\Phi(p))+d(\Psi(p),y)+\varepsilon+d(x',\Phi(q))+d(\Psi(q),y)\\
&\qquad\ge d(x,\Phi(p))+\bigl(2\varepsilon+d(\Psi(p),\Psi(q))\bigr)+d(\Phi(q),x')\\
&\qquad\ge d(x,\Phi(p))+d(\Phi(p),\Phi(q))+d(\Phi(q),x')\ge d(x,x'),
\end{aligned}
$$
and hence $d(x,x')\le d_\varepsilon(x,y)+d_\varepsilon(y,x')$. The other cases follow by exchanging $X$ and $Y$, or concern points of only one of the two spaces. Clearly $d_\varepsilon(x,y)\ge\varepsilon$ for $x\in X$ and $y\in Y$, and there is equality for $x=\Phi(p)$ and $y=\Psi(p)$.

If $\varepsilon>0$, two different points have a positive distance. For $0<r\le\varepsilon$ the ball of radius $r$ about a point of $X$ is the ball in $X$, and the same holds for $Y$. So a subset $U$ of $X\sqcup Y$ is open if and only if $U\cap X$ is open in $X$ and $U\cap Y$ is open in $Y$.
:::

:::{prf:definition} Gluing of metric spaces
:label: def-glued-metric-space

Let $X$, $Y$, and $Z$ be metric spaces, where $Z$ is not empty, and let $\Phi\colon Z\to X$ and $\Psi\colon Z\to Y$ be isometric maps. The *gluing* $X\sqcup_ZY$ of $X$ and $Y$ along $Z$ is the metric space that belongs to the pseudometric space $(X\sqcup Y,d_0)$ by {prf:ref}`prop-metric-identification`, that is, the quotient
of $X\sqcup Y$ in which points at distance $0$ are identified. Let $j_X\colon X\to X\sqcup_ZY$ and $j_Y\colon Y\to X\sqcup_ZY$ be the canonical maps.
:::

:::{prf:proposition} Gluing of metric spaces
:label: prop-glued-metric-space

In the situation of {prf:ref}`def-glued-metric-space` the maps $j_X$ and $j_Y$ are isometric, and $j_X\circ\Phi=j_Y\circ\Psi$.
:::

:::{prf:proof}
The distance $d_0$ extends the distances of $X$ and $Y$, and $d_0(\Phi(p),\Psi(p))=0$ for $p\in Z$ by {prf:ref}`prop-glued-distance`.
:::

By construction $X\sqcup_ZY$ is the union of $j_X(X)$ and $j_Y(Y)$. If $f\colon X\to W$ and $g\colon Y\to W$ are $1$-Lipschitz maps to a metric space with $f\circ\Phi=g\circ\Psi$, there is exactly one $1$-Lipschitz map $h\colon X\sqcup_ZY\to W$ with $h\circ j_X=f$ and $h\circ j_Y=g$, because
$d(f(x),g(y))\le d(f(x),f(\Phi(p)))+d(g(\Psi(p)),g(y))\le d(x,\Phi(p))+d(\Psi(p),y)$ for all $p\in Z$.

:::{prf:proposition} Gluing along closed sets
:label: prop-gluing-closed-sets

In the situation of {prf:ref}`def-glued-metric-space` the following hold.

1. If $\Phi(Z)$ is closed in $X$ or $\Psi(Z)$ is closed in $Y$, then $x\in X$ and $y\in Y$ satisfy $j_X(x)=j_Y(y)$ if and only if there is $p\in Z$ with $x=\Phi(p)$ and $y=\Psi(p)$.
1. If $X$ and $Y$ are complete, then $X\sqcup_ZY$ is complete.
1. If $X$ and $Y$ are proper, then $X\sqcup_ZY$ is proper.

:::

:::{prf:proof}
(1) Let $\Phi(Z)$ be closed and $d_0(x,y)=0$. There are $p_n\in Z$ with $d(x,\Phi(p_n))\to0$ and $d(\Psi(p_n),y)\to0$. As $\Phi(Z)$ is closed, $x=\Phi(p)$ for some $p\in Z$. Then $d(\Psi(p),\Psi(p_n))=d(\Phi(p),\Phi(p_n))\to0$, and hence $y=\Psi(p)$. The other case is similar, and the converse is
{prf:ref}`prop-glued-metric-space`.

(2) The sets $j_X(X)$ and $j_Y(Y)$ are isometric to $X$ and $Y$, so they are complete, and by {prf:ref}`prop-complete-subspaces`(3) their union is complete.

(3) Proper spaces are complete by {prf:ref}`prop-compact-balls-complete`. So $j_X(X)$ and $j_Y(Y)$ are closed in $X\sqcup_ZY$ by {prf:ref}`prop-complete-subspaces`(2). If $B$ is a closed ball of $X\sqcup_ZY$, then $B\cap j_X(X)$ and $B\cap j_Y(Y)$ are closed bounded subsets of proper spaces. So they are compact, and
so is their union $B$.
:::

:::{prf:theorem} Sums of metric spaces
:label: thm-metric-sums

Let $(X_i)_{i\in I}$ be a family of nonempty metric spaces and choose $a_i\in X_i$ for every $i\in I$. For $x\in X_i$ and $y\in X_j$ let $d(x,y)$ be the distance in $X_i$ if $i=j$, and
$$
d(x,y)=d(x,a_i)+1+d(a_j,y)\qquad\text{if }i\ne j.
$$

1. This is a metric on the disjoint union $\bigsqcup_{i\in I}X_i$, and its topology is the sum topology. The canonical maps $X_i\to\bigsqcup_{i\in I}X_i$ are isometric, and points of different spaces have distance at least $1$.
1. If every $X_i$ is complete, then $\bigsqcup_{i\in I}X_i$ is complete.

In particular the sum of a family of metrizable spaces is metrizable.
:::

:::{prf:proof}
(1) Let $x\in X_i$, $y\in X_j$, and $z\in X_k$. If $i=j=k$, the triangle inequality is that of $X_i$. If $i=k\ne j$, then $d(x,z)\le d(x,a_i)+d(a_i,z)\le d(x,y)+d(y,z)$. If $i=j\ne k$, then $d(x,z)=d(x,a_i)+1+d(a_k,z)\le d(x,y)+d(y,a_i)+1+d(a_k,z)=d(x,y)+d(y,z)$, and the case $j=k\ne i$ is similar. If $i$, $j$, and $k$
are different, then $d(x,z)\le d(x,a_i)+2+d(a_k,z)\le d(x,y)+d(y,z)$. The other properties of a metric are clear. For $0<r\le1$ the ball of radius $r$ about a point of $X_i$ is the ball in $X_i$. So a set $U$ is open if and only if $U\cap X_i$ is open in $X_i$ for every $i\in I$.

(2) Almost all terms of a Cauchy sequence belong to the same $X_i$, because points of different spaces have distance at least $1$. So the sequence converges.
:::

:::{prf:theorem} Direct limits of isometric maps
:label: thm-metric-direct-limit

Let $(X_n)_{n\in\mathbb{N}}$ be a sequence of metric spaces and $f_n\colon X_n\to X_{n+1}$ isometric maps.

1. There are a metric space $X_\infty$ and isometric maps $g_n\colon X_n\to X_\infty$ with $g_{n+1}\circ f_n=g_n$ for all $n$, such that $X_\infty$ is the union of the sets $g_n(X_n)$.
1. If every $X_n$ is separable, then $X_\infty$ is separable.

:::

:::{prf:proof}
(1) For $n\le m$ let $f_{n,m}\colon X_n\to X_m$ be the composition of $f_n,\dots,f_{m-1}$, which is isometric. For $x\in X_n$ and $y\in X_k$ let $d(x,y)$ be the distance of $f_{n,m}(x)$ and $f_{k,m}(y)$ in $X_m$, where $m\ge n$ and $m\ge k$. This does not depend on $m$, because $f_{m,m'}$ is isometric for $m\le m'$. It is a pseudometric on
$\bigsqcup_{n\in\mathbb{N}}X_n$, because the conditions concern at most three points at a time, and these can be mapped to the same $X_m$. Let $X_\infty$ be the metric space of {prf:ref}`prop-metric-identification`, and let $g_n$ be the canonical map on $X_n$. It is isometric, and $d(x,f_n(x))=0$ for $x\in X_n$, so
$g_{n+1}\circ f_n=g_n$.

(2) If $D_n$ is a countable dense subset of $X_n$ for every $n$, then $\bigcup_{n\in\mathbb{N}}g_n(D_n)$ is countable and dense in $X_\infty$.
:::

The space $X_\infty$ is unique up to isometry: if $X'$ and $g'_n$ have the same properties, then
$g_n(x)\mapsto g'_n(x)$ defines an isometry $X_\infty\to X'$, because the distance of $g_n(x)$
and $g_k(y)$ is that of $f_{n,m}(x)$ and $f_{k,m}(y)$ in $X_m$ for large $m$. It is called the
*direct limit* of the sequence. A sequence of gluings gives such isometric maps.

:::{prf:example}
:label: ex-gluing-metric-spaces

1. The gluing of two copies of $[0,\infty)$ along their subspaces $\{0\}$ is isometric to $\mathbb{R}$.
1. The gluing of two copies of $\mathbb{R}$ along $\mathbb{Q}$ is isometric to $\mathbb{R}$. So the two points $\sqrt2$ of the two copies are identified, although $\sqrt2\notin\mathbb{Q}$, and the condition in {prf:ref}`prop-gluing-closed-sets`(1) cannot be omitted.
1. Let $J_1=[0,1]$, and let $J_{n+1}$ be the gluing of $J_n$ and $[0,1]$ along the point $0$. The direct limit of the spaces $J_n$ consists of countably many copies of $[0,1]$ with the common point $0$. Points $s$ and $t$ of two different copies have distance $s+t$. It is called the *hedgehog of spininess $\aleph_0$*.
1. The direct limit of the intervals $[0,1-2^{-n}]$ with the inclusion maps is $[0,1)$. So a direct limit of compact metric spaces need not be complete.

:::

:::{prf:proof}
(1) The points $x$ and $y$ of the two copies have distance $x+y$, which is the distance of $x$ and $-y$ in $\mathbb{R}$.

(2) For real numbers $x$ and $y$ the infimum of $|x-p|+|p-y|$ over $p\in\mathbb{Q}$ is $|x-y|$. So the two copies of every real number are identified.

(3) By {prf:ref}`prop-gluing-closed-sets`(1) only the points $0$ are identified, and the distance of two points $s$ and $t$ in different copies is $|s-0|+|0-t|$.

(4) The inclusions of the intervals in $[0,1)$ have the properties of the maps $g_n$ in {prf:ref}`thm-metric-direct-limit`.
:::

% history

Two older constructions are special cases. Engelking credits Urysohn, in 1927, with the
discovery of the hedgehogs, in which intervals are glued at one point ({cite}`Urysohn1927`;
Example 4.1.5 and the notes to Section 4.1 of {cite}`Engelking1989`), and gives a metric on the
disjoint union of metric spaces of diameter at most $1$ (Theorem 4.2.1 of
{cite}`Engelking1989`). In 1981 Gromov compared two metric spaces by all metrics on their
disjoint union that extend the given ones (§6, p. 63 of {cite}`Gromov1981`). Those of
{prf:ref}`def-glued-distance` are examples.

The gluing of metric spaces along isometric closed subspaces is presented by Bridson and
Haefliger as a basic construction of metric geometry (Chapter I.5, Definition 5.23, Lemma 5.24,
and Exercise 5.25(1) of {cite}`BridsonHaefliger1999`), together with sequences of gluings
(Chapter I.5, 5.26 of {cite}`BridsonHaefliger1999`). Here the subspaces need not be closed, and
the distances on $Z$ need only agree up to $2\varepsilon$, as in Mathlib.

% formalisation-note

The statements are formalised in Mathlib, in the file `Topology/MetricSpace/Gluing.lean` by Sébastien Gouëzel, except for {prf:ref}`prop-gluing-closed-sets`.
