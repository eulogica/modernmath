(sec-convex-spaces-with-a-metric)=
# Convex spaces with a metric

In a convex subset of a normed space there are convex combinations and there is a distance, and the two are related: if two points move towards a third one in the same proportion, then their distance becomes smaller in this proportion. For example, the midpoints of $x$ and $z$ and of $y$ and $z$ have the distance $\frac12\|x-y\|$. Convex combinations also exist in convex spaces, which are defined by equations and without a surrounding vector space. This page treats metrics on a convex space that satisfy the inequality which the triangle inequality gives in a normed space.

It turns out that this inequality is enough to recover the norm. Every convex space with such a metric is a convex subset of a normed space, with its convex combinations and its distance. So the inequality excludes convex spaces like the set $\{0,1\}$ in which every proper convex combination of $0$ and $1$ is equal to $1$.

This page contains the following statements.

* {prf:ref}`def-compatible-metric-on-a-convex-space` and {prf:ref}`prop-compatible-metrics-for-two-points`: metrics that are compatible with convex combinations, and a condition for two points.
* {prf:ref}`prop-distances-of-convex-combinations`: distances between convex combinations, and the continuity of convex combinations.
* {prf:ref}`thm-embedding-of-convex-spaces-with-a-metric`: the embedding in a normed space.

Throughout, $X$ is a convex space over $\mathbb{R}$ ({prf:ref}`def-convex-space`) with a metric $d$. The convex combination of a family $(x_i)_{i\in I}$ in $X$ with the weights $w(i)$ is written $\bigoplus_{i\in I}w(i)x_i$, and the convex combination of two points is written $tx\oplus(1-t)y$. Weights are nonnegative real numbers with the sum $1$, and only finitely many of them are different from $0$.

:::{prf:definition} Compatible metrics on convex spaces
:label: def-compatible-metric-on-a-convex-space

The metric $d$ is *compatible* with the convex combinations of $X$ if

$$
d\Bigl(\bigoplus_{i\in I}w(i)x_i,\bigoplus_{i\in I}w(i)y_i\Bigr)\le\sum_{i\in I}w(i)\,d(x_i,y_i)
$$

for all families $(x_i)_{i\in I}$ and $(y_i)_{i\in I}$ in $X$ and all weights $w$.
:::

Let $C$ be a convex subset of a normed space $E$. Then $d(x,y)=\|x-y\|$ is compatible with the convex combinations of $C$, because $\|\sum_iw(i)(x_i-y_i)\|\le\sum_iw(i)\|x_i-y_i\|$. If $d$ is compatible with the convex combinations of $X$, then its restriction to a convex subset of $X$ is compatible with the convex combinations of the subset.

:::{prf:proposition} A condition for two points
:label: prop-compatible-metrics-for-two-points

The metric $d$ is compatible with the convex combinations of $X$ if and only if

$$
d\bigl(tx\oplus(1-t)z,\ ty\oplus(1-t)z\bigr)\le t\,d(x,y)
$$

for all $x,y,z\in X$ and all $t$ with $0<t<1$.
:::

:::{prf:proof}
The condition is necessary, because $d(z,z)=0$. Conversely, suppose that it holds. For $x,x',y,y'\in X$ and $0<t<1$ the triangle inequality for the point $ty\oplus(1-t)x'$ gives

$$
d\bigl(tx\oplus(1-t)x',\ ty\oplus(1-t)y'\bigr)\le t\,d(x,y)+(1-t)\,d(x',y').
$$

Here we use that $ty\oplus(1-t)x'=(1-t)x'\oplus ty$. We prove the inequality of the definition by induction on the number of indices $i$ with $w(i)\ne0$. If there is only one, the inequality is an equality. Otherwise let $j$ be one of them, $t=w(j)$, and $w'(i)=w(i)/(1-t)$ for $i\ne j$ and $w'(j)=0$. With $x'=\bigoplus_iw'(i)x_i$ and $y'=\bigoplus_iw'(i)y_i$, the two convex combinations are $tx_j\oplus(1-t)x'$ and $ty_j\oplus(1-t)y'$ by {prf:ref}`prop-rules-for-convex-combinations`(4). The inequality for two points and the induction hypothesis for $w'$ give the assertion.
:::

:::{prf:proposition} Distances of convex combinations
:label: prop-distances-of-convex-combinations

Let $d$ be compatible with the convex combinations of $X$, and let $x,y,z\in X$.

1. For $0\le s,t\le1$ we have

   $$
   d\bigl(sx\oplus(1-s)y,\ tx\oplus(1-t)y\bigr)=|s-t|\,d(x,y).
   $$

   In particular $d(x,tx\oplus(1-t)y)=(1-t)\,d(x,y)$.
1. For every family $(x_i)_{i\in I}$ in $X$ and all weights $w$ we have $d(\bigoplus_iw(i)x_i,z)\le\sum_iw(i)d(x_i,z)$. So the open and the closed balls of $X$ are convex subsets.
1. The map $(t,x,y)\mapsto tx\oplus(1-t)y$ from $[0,1]\times X\times X$ to $X$ is continuous.
1. Let $T$ be a topological space, let $f\colon T\to[0,1]$ be continuous, and let $a,b\colon T\to X$ be maps with bounded images such that $a$ is continuous at every $\tau\in T$ with $f(\tau)\ne0$ and $b$ is continuous at every $\tau\in T$ with $f(\tau)\ne1$. Then $\tau\mapsto f(\tau)a(\tau)\oplus(1-f(\tau))b(\tau)$ is continuous.
:::

:::{prf:proof}
(1) Let $s\ge t$. For $r\in[0,1]$ let $p_r=rx\oplus(1-r)y$. Both $p_s$ and $p_t$ are convex combinations of three points with the weights $t$, $s-t$, and $1-s$: the point $p_s$ for the points $x$, $x$, $y$, and the point $p_t$ for the points $x$, $y$, $y$. So $d(p_s,p_t)\le(s-t)d(x,y)$. This also holds for the pairs $p_1=x$ and $p_s$, and $p_t$ and $p_0=y$. Hence

$$
d(x,y)\le d(x,p_s)+d(p_s,p_t)+d(p_t,y)\le\bigl((1-s)+(s-t)+t\bigr)d(x,y)=d(x,y),
$$

and all the inequalities are equalities.

(2) We have $\bigoplus_iw(i)z=z$. So the inequality is the case $y_i=z$ of the definition. If $d(x_i,z)<r$ for all $i$ with $w(i)\ne0$, then $\sum_iw(i)d(x_i,z)<r$, and the same holds with $\le$.

(3) By (1) and the definition,

$$
d\bigl(tx\oplus(1-t)y,\ t'x'\oplus(1-t')y'\bigr)\le|t-t'|\,d(x,y)+t'd(x,x')+(1-t')d(y,y').
$$

The right-hand side tends to $0$ if $(t',x',y')$ tends to $(t,x,y)$.

(4) Let $\tau_0\in T$. If $0<f(\tau_0)<1$, then $a$ and $b$ are continuous at $\tau_0$, and the assertion follows from (3). If $f(\tau_0)=0$, then the map has the value $b(\tau_0)$ at $\tau_0$, and by (2)

$$
d\bigl(f(\tau)a(\tau)\oplus(1-f(\tau))b(\tau),\ b(\tau_0)\bigr)\le f(\tau)\,d(a(\tau),b(\tau_0))+d(b(\tau),b(\tau_0)).
$$

The distances $d(a(\tau),b(\tau_0))$ are bounded, $f$ is continuous, and $b$ is continuous at $\tau_0$. So the right-hand side tends to $0$ if $\tau$ tends to $\tau_0$. The case $f(\tau_0)=1$ is similar.
:::

Item (4) is used for joins and similar constructions. There the point $a(\tau)$ has no meaning if its weight $f(\tau)$ is $0$, and it may be chosen arbitrarily.

:::{prf:theorem} Embedding of convex spaces with a metric
:label: thm-embedding-of-convex-spaces-with-a-metric

Let $X$ be a convex space over $\mathbb{R}$ with a metric $d$. The following conditions are equivalent.

- (a) The metric $d$ is compatible with the convex combinations of $X$.
- (b) There are a real normed space $E$ and an affine map $f\colon X\to E$ with $\|f(x)-f(y)\|=d(x,y)$ for all $x,y\in X$.

So $X$ is then isomorphic to the convex subset $f(X)$ of $E$, with its convex combinations and its metric. If $d$ is complete, then $E$ can be chosen as a Banach space, and $f(X)$ is closed in $E$.
:::

:::{prf:proof}
We have seen above that (b) implies (a). Let (a) hold. For $X=\emptyset$ let $E=0$. From now on let $X\ne\emptyset$.

First we show that $X$ is cancellative. Let $x,y,z\in X$, and let $A$ be the set of all $t\in(0,1)$ with $tx\oplus(1-t)z=ty\oplus(1-t)z$. Let $t\in A$, let $p$ be this point, and let $s=\frac t{1+t}$. By {prf:ref}`prop-rules-for-convex-combinations`(4) the point $(1-s)p\oplus sx$ is a convex combination of $x$, $y$, and $z$ with the weights $s$, $s$, and $1-2s$ if we write $p$ with $y$, and it is equal to $2sx\oplus(1-2s)z$ if we write $p$ with $x$. In the same way $(1-s)p\oplus sy$ is the convex combination of $x$, $y$, and $z$ with the weights $s$, $s$, and $1-2s$, and it is equal to $2sy\oplus(1-2s)z$. So $2s=\frac{2t}{1+t}$ belongs to $A$. If $t_0\in A$ and $t_{n+1}=\frac{2t_n}{1+t_n}$, then all $t_n$ belong to $A$. Since $t_{n+1}^{-1}-1=\frac12(t_n^{-1}-1)$, the sequence $(t_n)$ tends to $1$. By {prf:ref}`prop-distances-of-convex-combinations`(1),

$$
d(x,y)\le d(x,t_nx\oplus(1-t_n)z)+d(t_ny\oplus(1-t_n)z,y)=(1-t_n)\bigl(d(x,z)+d(y,z)\bigr)
$$

for all $n$. So $x=y$ if $A$ is not empty.

By {prf:ref}`thm-embedding-of-cancellative-convex-spaces` we may suppose that $X$ is a convex subset of a real vector space $F$. We show that

$$
d(x,y)=c\,d(x',y')\qquad\text{if }x,y,x',y'\in X,\ c>0,\text{ and }y-x=c(y'-x').
$$

Let first $c=1$. For $0<\varepsilon<1$ let

$$
x_\varepsilon=\varepsilon x'+(1-\varepsilon)x,\qquad y_\varepsilon=\varepsilon y'+(1-\varepsilon)y,\qquad z_\varepsilon=\varepsilon y'+(1-\varepsilon)x.
$$

Since $y_\varepsilon-x_\varepsilon=y-x$ and $z_\varepsilon-x_\varepsilon=\varepsilon(y-x)$, we have $z_\varepsilon=(1-\varepsilon)x_\varepsilon+\varepsilon y_\varepsilon$. So $\varepsilon d(x_\varepsilon,y_\varepsilon)=d(x_\varepsilon,z_\varepsilon)\le\varepsilon d(x',y')$ by {prf:ref}`prop-distances-of-convex-combinations`(1) and {prf:ref}`prop-compatible-metrics-for-two-points`. For $\varepsilon\to0$ the points $x_\varepsilon$ and $y_\varepsilon$ tend to $x$ and $y$ by {prf:ref}`prop-distances-of-convex-combinations`(1). So $d(x,y)\le d(x',y')$, and the opposite inequality holds by symmetry. Let now $c$ be arbitrary. By exchanging the two pairs we may suppose that $c\le1$. The point $y''=(1-c)x'+cy'$ belongs to $X$, and $y-x=y''-x'$. So $d(x,y)=d(x',y'')=c\,d(x',y')$ by the first case and by {prf:ref}`prop-distances-of-convex-combinations`(1).

Let $E$ be the set of all vectors $r(y-x)$ with $x,y\in X$ and $r\ge0$. It contains $0$ and is closed under the multiplication with real numbers. For $r,r'>0$ and $x,y,x',y'\in X$ we have

$$
r(y-x)+r'(y'-x')=(r+r')(y_1-x_1),
$$

where

$$
x_1=\tfrac r{r+r'}x+\tfrac{r'}{r+r'}x'\qquad\text{and}\qquad y_1=\tfrac r{r+r'}y+\tfrac{r'}{r+r'}y'.
$$

So $E$ is a linear subspace of $F$. We put $\|r(y-x)\|=r\,d(x,y)$. This number depends only on the vector $r(y-x)$, by the equation for $d$ that we have proved, and because $r\,d(x,y)=0$ if and only if $r(y-x)=0$. We have $\|av\|=|a|\|v\|$ for $v\in E$ and $a\in\mathbb{R}$, since $d$ is symmetric. Since $d$ is compatible with the convex combinations,

$$
\|r(y-x)+r'(y'-x')\|=(r+r')\,d(x_1,y_1)\le r\,d(x,y)+r'd(x',y').
$$

So $\|\cdot\|$ is a norm on $E$. Let $o\in X$. The map $f(x)=x-o$ from $X$ to $E$ is affine, and $\|f(x)-f(y)\|=d(x,y)$.

If $d$ is complete, we regard $E$ as a subspace of its bidual ({prf:ref}`def-bidual`), which is a Banach space, and replace $E$ by the bidual. The set $f(X)$ is complete, and so it is closed.
:::

The theorem shows that all statements on distances of convex combinations in normed spaces that refer only to the points of a convex subset hold in $X$. It also shows that a real normed space is determined by the convex combinations and the distances in any of its convex subsets that contains an open ball.

% history

Takahashi introduced in 1970 metric spaces with an operation that assigns to two points and a weight a third point, such that its distance from every point of the space is at most the weighted mean of the two distances. Takahashi used them for fixed point theorems for nonexpansive mappings, and mentioned that there are examples that cannot be embedded in a Banach space (pp. 142–143 of {cite}`Takahashi1970`).

Capraro and Fritz write that Brown found a natural way to define convex combinations on an invariant of certain von Neumann algebras, and that Brown proposed a list of axioms for metric spaces with convex combinations, which are called convex-like structures, because no embedding in a vector space was visible. Capraro and Fritz proved in 2013 that all these spaces are closed convex subsets of Banach spaces, and that without completeness one obtains exactly the convex subsets of normed spaces (p. 1, Theorem 9, p. 7, and Remark 10, p. 8 of {cite}`CapraroFritz2013`). The proof given here follows theirs.

% formalisation-note

Compatible metrics on convex spaces are formalised in Mathlib, in `Mathlib/Analysis/Convex/MetricSpace.lean` (by Andrew Yang and Yaël Dillies), with the distances and the continuity of convex combinations and with the example of the convex subsets of normed spaces. The embedding theorem was not found there.
