---
description: "Ultrametric spaces satisfy the strong triangle inequality: every triangle is isosceles, and all balls of positive radius are both open and closed."
---

(sec-ultrametric-spaces)=
# Ultrametric spaces

A metric is an ultrametric if it satisfies the strong triangle inequality $d(x,z)\le\max(d(x,y),d(y,z))$ ({prf:ref}`def-ultrametric-space`). In an ultrametric space every triangle is isosceles ({prf:ref}`prop-strong-triangle-inequality`), every point of a ball is
a centre of it, and all balls of positive radius are open and closed ({prf:ref}`prop-ultrametric-balls`). So ultrametric spaces are zero-dimensional and totally separated ({prf:ref}`prop-ultrametric-topology`). Examples are the spaces of sequences with the metric
of first differences and the fields with a non-Archimedean absolute value ({prf:ref}`ex-ultrametric-spaces`).

A nonempty metrizable space has an ultrametric that defines its topology if and only if its
large inductive dimension is $0$; this result is not proved here. Ultrametric groups and vector
spaces are not treated here.

:::{prf:definition} Ultrametric
:label: def-ultrametric-space

A pseudometric $d$ on a set $X$ satisfies the *strong triangle inequality* if

$$
d(x,z)\le\max\bigl(d(x,y),d(y,z)\bigr)\qquad\text{for all }x,y,z\in X.
$$

An *ultrametric* is a metric that satisfies the strong triangle inequality, and an *ultrametric space* is a set with an ultrametric. Ultrametrics are also
called non-Archimedean metrics.
:::

:::{prf:proposition} Strong triangle inequality
:label: prop-strong-triangle-inequality

Let $X$ be a pseudometric space with the strong triangle inequality.

1. If $n\ge1$ and $x_0,\dots,x_n\in X$, then $d(x_0,x_n)\le\max_{0\le i<n}d(x_i,x_{i+1})$.
1. Let $x,y,z\in X$. If $d(x,y)\ne d(y,z)$, then $d(x,z)=\max(d(x,y),d(y,z))$. So at least two of the three distances between $x$, $y$, and $z$ are equal, and the third one is not larger than these two.
1. A sequence $(x_n)$ in $X$ is a Cauchy sequence if and only if $d(x_n,x_{n+1})\to0$.

:::

:::{prf:proof}
(1) follows by induction on $n$.

(2) By symmetry we may assume that $d(x,y)<d(y,z)$. Then $d(y,z)\le\max(d(x,y),d(x,z))$, and the maximum is not $d(x,y)$, so $d(y,z)\le d(x,z)$. Also $d(x,z)\le\max(d(x,y),d(y,z))=d(y,z)$. For the last claim we may exchange the names of the points and assume that $d(x,z)$ is the
smallest distance. If $d(x,y)$ and $d(y,z)$ were different, then $d(x,z)$ would be equal to the larger one, so it would be larger than the other one.

(3) The condition is necessary. Conversely let $\varepsilon>0$ and let $N$ satisfy $d(x_n,x_{n+1})<\varepsilon$ for all $n\ge N$. By (1) we have $d(x_m,x_n)<\varepsilon$ for all $m,n\ge N$.
:::

:::{prf:proposition} Subspaces and products
:label: prop-ultrametric-products

If a pseudometric space satisfies the strong triangle inequality, so do its subspaces. If $(X_i)_{i\in I}$ is a finite nonempty family of pseudometric spaces with the strong triangle inequality, the maximum pseudometric on $\prod_{i\in I}X_i$ satisfies it too.
:::

:::{prf:proof}
The first claim is clear. Let $x,y,z\in\prod_{i\in I}X_i$. For every $i\in I$ we have $d(x_i,z_i)\le\max(d(x_i,y_i),d(y_i,z_i))\le\max(d(x,y),d(y,z))$.
:::

:::{prf:proposition} Balls
:label: prop-ultrametric-balls

Let $X$ be a pseudometric space with the strong triangle inequality, $x,y\in X$, and $r,s\in\mathbb{R}$.

1. If $y\in B(x,r)$, then $B(y,r)=B(x,r)$. If $y\in B[x,r]$, then $B[y,r]=B[x,r]$.
1. If $B(x,r)$ and $B(y,s)$ have a common point, one of them is contained in the other, and the same holds for $B[x,r]$ and $B[y,s]$. In particular two open balls of the same radius are equal or disjoint, and so are two closed balls of the same radius.
1. The ball $B(x,r)$ is open and closed, and if $r\ne0$, then $B[x,r]$ and $S(x,r)$ are open and closed. So the boundaries of these sets are empty.

:::

:::{prf:proof}
(1) If $d(x,y)<r$ and $d(y,z)<r$, then $d(x,z)<r$. So $B(y,r)\subseteq B(x,r)$, and the other inclusion holds because $x\in B(y,r)$. For closed balls replace $<$ by $\le$.

(2) Let $z$ be a common point of the two balls, and let $r\le s$. By (1) we have $B(x,r)=B(z,r)\subseteq B(z,s)=B(y,s)$, and the same holds for closed balls. If $r=s$, there is equality.

(3) Open balls are open, and closed balls and spheres are closed ({prf:ref}`prop-metric-balls`). For $r<0$ all these sets are empty, and $B(x,0)$ is empty too. Let $r>0$. If $y\in B[x,r]$, then $B(y,r)\subseteq B[y,r]=B[x,r]$. So $B[x,r]$ is open. If $y\notin B(x,r)$, then $B(y,r)$ and $B(x,r)$ are
disjoint by (2) and (1). So $B(x,r)$ is closed, and $S(x,r)=B[x,r]\setminus B(x,r)$ is open. The boundary of an open and closed set is empty.
:::

:::{prf:proposition} Topology of ultrametric spaces
:label: prop-ultrametric-topology

A pseudometric space with the strong triangle inequality is zero-dimensional. An ultrametric space is totally separated, and so it is totally disconnected.
:::

:::{prf:proof}
The open balls form a base of the topology ({prf:ref}`prop-metric-balls`(2)), and they are open and closed by {prf:ref}`prop-ultrametric-balls`(3). So the space is zero-dimensional ({prf:ref}`prop-zero-dimensional-spaces`(1)). If $x$ and $y$ are different
points of an ultrametric space and $r=d(x,y)$, then $x\in B(x,r)$ and $y\notin B(x,r)$. Totally separated spaces are totally disconnected ({prf:ref}`prop-totally-separated-spaces`).
:::

:::{prf:example}
:label: ex-ultrametric-spaces

1. The discrete metric is an ultrametric.
1. The metric of first differences on a product of sets is an ultrametric ({prf:ref}`prop-first-difference-metric`).
1. Let $K$ be a field with a non-Archimedean absolute value ({prf:ref}`def-absolute-value`). The metric $|x-y|$ on $K$ is an ultrametric, because $|x-z|=|(x-y)+(y-z)|\le\max(|x-y|,|y-z|)$. In particular the $p$-adic absolute value defines an ultrametric on $\mathbb{Q}$.
1. The usual metric on $\mathbb{R}$ is not an ultrametric, because $|0-2|>\max(|0-1|,|1-2|)$.

:::

% history

Particular ultrametrics were known long before the general notion. The fields of $p$-adic
numbers go back to the work of Hensel in the 1890s {cite:p}`Hensel1899`, and Kürschák defined
absolute values on arbitrary fields in 1913 {cite:p}`Kuerschak1913`. In 1914 Hausdorff made the
sequences of elements of a set into a metric space, with the reciprocal of the first index at
which two sequences differ as their distance (p. 288 of {cite}`Hausdorff1914`).

The name ultrametric space was introduced by Krasner in 1944. The note states the properties of
balls: two balls are disjoint or one contains the other, and every point of a ball is a centre
of it. Krasner remarks that the only spaces of this kind considered until then seem to be fields
and algebras with a valuation (pp. 433–435 of {cite}`Krasner1944`).

The spaces whose topology is defined by an ultrametric were determined in terms of dimension.
That they are the metrizable spaces of large inductive dimension $0$, apart from the empty
space, is credited by Engelking to Hausdorff, in a paper of 1934 {cite:p}`Hausdorff1934`, and to
de Groot ({cite}`deGroot1956`; Exercise 7.3.F of {cite}`Engelking1989`).

The statements on triangles, Cauchy sequences, and balls are also in Robert's book on $p$-adic
analysis (Chapter 2, Section 1.1 of {cite}`Robert2000`).

% formalisation-note

The statements are formalised in Mathlib, in the files `Basic.lean`, `Pi.lean`, and `TotallySeparated.lean` of the folder `Topology/MetricSpace/Ultra`, by Yakov Pechersky and David Loeffler.
