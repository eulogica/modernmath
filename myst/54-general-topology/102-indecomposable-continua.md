(sec-indecomposable-continua)=
# Indecomposable continua

A continuum is a compact connected metrizable space, and it is indecomposable if it is not the union of two proper subcontinua. A nondegenerate closed bounded interval is the union of two shorter ones, so it is decomposable. It is not obvious that an indecomposable continuum can have more than one point; {prf:ref}`ex-knaster-continuum` describes one that does. In such a continuum every proper subcontinuum is nowhere dense, and the points that can be joined to a given point by a proper subcontinuum form a dense meagre set, the composant of the point. Different composants are disjoint, and there are uncountably many of them.

This page contains

1. the definition of a continuum, and the theorems that the intersection of a decreasing sequence of subcontinua is a subcontinuum and that limits of subcontinua in the Hausdorff metric are subcontinua ({prf:ref}`prop-nested-continua` and {prf:ref}`thm-space-of-subcontinua`);
1. the boundary bumping theorem, by which every component of a proper closed subset of a continuum reaches the frontier of this subset ({prf:ref}`thm-boundary-bumping`), and the subcontinua that it provides ({prf:ref}`cor-growing-subcontinua`);
1. the characterisation of indecomposable continua by the interiors of their subcontinua ({prf:ref}`prop-indecomposable-interior`);
1. composants, which divide a nondegenerate indecomposable continuum into uncountably many disjoint meagre sets ({prf:ref}`thm-composants`), and a criterion for indecomposability that uses three points ({prf:ref}`cor-indecomposable-three-points`).

:::{prf:definition} Continuum
:label: def-continuum

A *continuum* is a compact connected metrizable space. Connected spaces are not empty ({prf:ref}`def-connected-space`). A continuum is *nondegenerate* if it has more than one point. A *subcontinuum* of a topological space $X$ is a subset of $X$ that is a continuum with the subspace topology. A subcontinuum of $X$ is *proper* if it is not equal to $X$.
:::

So the subcontinua of a continuum $X$ are its nonempty connected closed subsets, and every set with exactly one point is a subcontinuum. If two subcontinua have a common point, their union is a subcontinuum ({prf:ref}`prop-connected-unions`). A continuous image of a continuum in a Hausdorff space is a continuum, by {prf:ref}`thm-connected-image` and {prf:ref}`thm-compact-metrizable`.

:::{prf:example} Continua
:label: ex-continua

1. An *arc* is a space homeomorphic to the closed interval $[0,1]$. Arcs, the circle, the cubes $[0,1]^n$, and the Hilbert cube $[0,1]^{\mathbb{N}}$ are continua. The nondegenerate subcontinua of $[0,1]$ are the intervals $[a,b]$ with $a<b$, so they are arcs.
1. The closure in $\mathbb{R}^2$ of the set $\{(x,\sin(1/x)):0<x\le1\}$ is a continuum. It is the union of this set and of the segment $\{0\}\times[-1,1]$.

:::

:::{prf:proof}
(1) The spaces are compact and metrizable. They are connected, because $[0,1]$ is connected, products of connected spaces are connected, and the circle is a continuous image of $[0,1]$. By {prf:ref}`thm-connected-subsets-line` the connected subsets of $\mathbb{R}$ are intervals, and a compact one is closed and bounded.

(2) The set $\{(x,\sin(1/x)):0<x\le1\}$ is a continuous image of the connected space $(0,1]$, so its closure is connected by {prf:ref}`prop-connected-closure`. It is closed and bounded, so it is compact. A point of the closure with positive first coordinate belongs to the set, because the function $x\mapsto\sin(1/x)$ is continuous on $(0,1]$. A point of the closure with first coordinate $0$ belongs to $\{0\}\times[-1,1]$, and every point $(0,t)$ with $|t|\le1$ is the limit of the points $(x_n,t)$ of the set with $1/x_n=s+2\pi n$ for $n\ge1$, where $s\ge0$ and $\sin s=t$.
:::

:::{prf:proposition} Decreasing families
:label: prop-nested-continua

Let $X$ be a metrizable space, and let $(K_i)_{i\in I}$ be a nonempty family of subcontinua of $X$ such that for all $i,j\in I$ there is $k\in I$ with $K_k\subseteq K_i\cap K_j$. Then $\bigcap_{i\in I}K_i$ is a subcontinuum of $X$. In particular the intersection of a decreasing sequence of subcontinua is a subcontinuum.
:::

:::{prf:proof}
Let $K=\bigcap_{i\in I}K_i$. It is compact, and it is not empty by {prf:ref}`prop-compact-intersections`. Suppose that $K$ is the union of two disjoint nonempty closed subsets $A$ and $B$. They are compact, so by {prf:ref}`thm-compact-sets-hausdorff`(1) there are disjoint open sets $U\supseteq A$ and $V\supseteq B$ in $X$. By {prf:ref}`thm-compact-sets-hausdorff`(4) we have $K_i\subseteq U\cup V$ for some $i$. But $K_i$ is connected and meets both $U$ and $V$, a contradiction.
:::

:::{prf:theorem} The space of subcontinua
:label: thm-space-of-subcontinua

Let $X$ be a metric space, and let $\mathcal{C}(X)$ be the set of subcontinua of $X$. Then $\mathcal{C}(X)$ is a closed subset of the space $\mathcal{K}(X)$ of nonempty compact subsets of $X$ with the Hausdorff metric. So $\mathcal{C}(X)$ is complete if $X$ is complete, and compact if $X$ is compact.
:::

:::{prf:proof}
Let $K\in\mathcal{K}(X)$ be not connected. Then $K=A\cup B$ with disjoint nonempty compact sets $A$ and $B$, and there are disjoint open sets $U\supseteq A$ and $V\supseteq B$ in $X$. The set of all $L\in\mathcal{K}(X)$ with $L\subseteq U\cup V$, $L\cap U\ne\emptyset$, and $L\cap V\ne\emptyset$ contains $K$, and it contains no connected set. By {prf:ref}`thm-hausdorff-vietoris` it is open. The last claim follows from {prf:ref}`thm-hausdorff-metric-complete` and {prf:ref}`thm-hausdorff-metric-compact`.
:::

(sec-boundary-bumping)=
## Boundary bumping

The next theorem says that a component of a proper closed subset of a continuum is never contained in the interior of this subset. It is used below to find subcontinua.

:::{prf:theorem} Boundary bumping theorem
:label: thm-boundary-bumping

Let $X$ be a continuum and $F\subseteq X$ a closed set with $F\ne X$. Every connected component of $F$ meets the frontier of $F$ in $X$.
:::

:::{prf:proof}
Suppose that a component $C$ of $F$ is contained in the interior $U$ of $F$ in $X$. The space $F$ is compact and Hausdorff, so by {prf:ref}`cor-clopen-neighbourhoods-components` there is a set $D$ with $C\subseteq D\subseteq U$ that is open and closed in $F$. As $F$ is closed in $X$, the set $D$ is closed in $X$. It is open in $F$ and contained in $U$, so it is open in $U$ and hence in $X$. It is not empty and not equal to $X$, which contradicts the connectedness of $X$.
:::

:::{prf:corollary} Growing subcontinua
:label: cor-growing-subcontinua

Let $X$ be a continuum, $K$ a proper subcontinuum of $X$, and $U\subseteq X$ an open set that contains $K$. There is a subcontinuum $L$ of $X$ with $K\subseteq L\subseteq U$ and $L\ne K$. In particular every nonempty open subset of a nondegenerate continuum contains a nondegenerate subcontinuum.
:::

:::{prf:proof}
We may replace $U$ by $U\setminus\{x\}$ for a point $x\in X\setminus K$, so we may assume that $U\ne X$. By {prf:ref}`thm-compact-normal` there is an open set $V$ with $K\subseteq V$ and $\overline{V}\subseteq U$. Let $L$ be the component of $\overline{V}$ that contains the connected set $K$. It is closed and connected, and by {prf:ref}`thm-boundary-bumping` it meets the frontier of $\overline{V}$. The open set $V$ is contained in the interior of $\overline{V}$, so $L\not\subseteq V$ and $L\ne K$. The last claim is the case that $K$ has only one point.
:::

(sec-indecomposability)=
## Indecomposability

:::{prf:definition} Indecomposable continuum
:label: def-indecomposable-continuum

A continuum is *decomposable* if it is the union of two proper subcontinua. Otherwise it is *indecomposable*.
:::

:::{prf:proposition} Interiors of subcontinua
:label: prop-indecomposable-interior

A continuum $X$ is indecomposable if and only if every proper subcontinuum of $X$ is nowhere dense in $X$.
:::

:::{prf:proof}
Subcontinua of $X$ are closed, so they are nowhere dense if and only if they have empty interior. If $X=A\cup B$ with proper subcontinua $A$ and $B$, then $X\setminus A$ is a nonempty open set contained in $B$, so $B$ is not nowhere dense.

Conversely let $K$ be a proper subcontinuum with nonempty interior. If $X\setminus K$ is connected, its closure $L$ is a subcontinuum, which is proper because it does not meet the interior of $K$, and $X=K\cup L$. If $X\setminus K$ is not connected, it is the union of two disjoint nonempty sets $U$ and $V$ that are open in $X\setminus K$, and hence in $X$. The sets $K\cup U=X\setminus V$ and $K\cup V=X\setminus U$ are proper closed subsets with union $X$. We show that $K\cup U$ is connected; by symmetry $K\cup V$ is connected too, and $X$ is decomposable. Let $K\cup U=P\cup Q$ with disjoint closed sets $P$ and $Q$. The connected set $K$ is contained in one of them, say in $P$. Then $Q=U\setminus P$ is open in $X$. It is also closed, and it is not equal to $X$, so it is empty.
:::

:::{prf:definition} Composant
:label: def-composant

Let $X$ be a nondegenerate continuum and $p\in X$. The *composant* of $p$ in $X$ is the union of all proper subcontinua of $X$ that contain $p$. So a point $q$ belongs to the composant of $p$ if and only if some proper subcontinuum of $X$ contains both $p$ and $q$. The *composants* of $X$ are the composants of its points.
:::

In the interval $[0,1]$ the composant of $0$ is $[0,1)$, the composant of $1$ is $(0,1]$, and the composant of every other point is $[0,1]$. So the composants of a continuum need not be disjoint.

:::{prf:theorem} Composants
:label: thm-composants

Let $X$ be a nondegenerate continuum.

1. Every composant of $X$ is connected, dense in $X$, and the union of a sequence of proper subcontinua of $X$.
1. If $X$ is indecomposable, its composants are meagre in $X$, any two different composants are disjoint, and there are uncountably many composants.

:::

:::{prf:proof}
(1) Let $p\in X$ and let $K$ be the composant of $p$. It is a union of connected sets that contain $p$, so it is connected. The space $X\setminus\{p\}$ is not empty and second countable. Let $(U_n)_{n\in\mathbb{N}}$ be a sequence of nonempty open sets that contains all elements of a countable base of this space except $\emptyset$, and let $C_n$ be the component of $p$ in the closed set $X\setminus U_n$. It is a proper subcontinuum, so $C_n\subseteq K$. If $L$ is a proper subcontinuum that contains $p$, then $X\setminus L$ is a nonempty open subset of $X\setminus\{p\}$, so it contains some $U_n$, and $L\subseteq C_n$. Hence $K=\bigcup_{n\in\mathbb{N}}C_n$.

Let $U$ be a nonempty open set. We show that $K$ meets $U$. This is clear if $p\in U$. If $p\notin U$, let $V$ be a nonempty open set with $\overline{V}\subseteq U$, and let $C$ be the component of $p$ in $X\setminus V$. It is a proper subcontinuum, so $C\subseteq K$. By {prf:ref}`thm-boundary-bumping` it meets the frontier of $X\setminus V$, which is contained in $\overline{V}\subseteq U$.

(2) By {prf:ref}`prop-indecomposable-interior` proper subcontinua are nowhere dense, so composants are meagre by (1). Let the composants of two points $p$ and $q$ have a common point $z$. If $x$ is any point of the composant of $p$, there are proper subcontinua $A$, $B$, and $C$ with $x,p\in A$, $p,z\in B$, and $z,q\in C$. Their union is a subcontinuum. It is nowhere dense, so it is not equal to $X$, and it contains $x$ and $q$. So $x$ belongs to the composant of $q$. By symmetry the two composants are equal.

The compact metrizable space $X$ is a nonempty Baire space by {prf:ref}`thm-baire-category`, so it is not meagre in itself. As $\{p\}$ is a proper subcontinuum, $p$ belongs to its composant, and $X$ is the union of its composants. So there are uncountably many of them.
:::

:::{prf:corollary} A criterion with three points
:label: cor-indecomposable-three-points

A nondegenerate continuum $X$ is indecomposable if and only if there are three points of $X$ such that no proper subcontinuum of $X$ contains two of them.
:::

:::{prf:proof}
If $X$ is indecomposable, any three points from different composants have the property. If $X=A\cup B$ with proper subcontinua $A$ and $B$, then among any three points of $X$ there are two that belong to $A$ or two that belong to $B$.
:::

A continuum $X$ is called *irreducible* between two of its points if no proper subcontinuum contains both of them. So a nondegenerate indecomposable continuum is irreducible between any two points of different composants, and for every point $p$ there are uncountably many points $q$ such that it is irreducible between $p$ and $q$.

% history

The notion is older than the work of Knaster of 1922, which calls a continuum indecomposable if it is not the sum of two continua different from it. For the notion Knaster refers to a work of Janiszewski and Kuratowski, and for comparison to one of Brouwer of 1910 (p. 247 of {cite}`Knaster1922`). The same work describes a general method for the construction of indecomposable continua in the plane, the method of bands. It uses decreasing sequences of polygons that become thinner and thinner and oscillate inside each other, and it is based on an idea that Sierpiński had communicated to Knaster in 1918 (pp. 247–248 of {cite}`Knaster1922`).

The text follows Nadler (Chapters I, IV, V, and XI of {cite}`Nadler1992`), where continua are compact connected metrizable spaces, as they are here. {prf:ref}`prop-nested-continua` and {prf:ref}`thm-space-of-subcontinua` are stated there for decreasing sequences of continua and for the subcontinua of a compact metric space (Theorems 1.8 and 4.17 of {cite}`Nadler1992`). Nadler calls three related results boundary bumping theorems, because they say that components of certain sets meet the boundaries of these sets. {prf:ref}`thm-boundary-bumping` corresponds to the first two of them, which are stated for the closure of a proper open set and for an arbitrary proper subset (Theorems 5.4 and 5.6 of {cite}`Nadler1992`). {prf:ref}`cor-growing-subcontinua` is deduced there from the first (Corollary 5.5 of {cite}`Nadler1992`).

Nadler defines indecomposable continua as they are defined here (Definition 1.9 of {cite}`Nadler1992`), and leaves {prf:ref}`prop-indecomposable-interior` and the claim that composants are connected and dense to the reader as exercises (Exercises 5.20 and 6.19 of {cite}`Nadler1992`). The other claims of {prf:ref}`thm-composants` are proved there in the chapter on irreducible continua, a subject on which Nadler counts two papers of Kuratowski among the most important (Proposition 11.14, Theorems 11.15 and 11.17, and p. 205 of {cite}`Nadler1992`). Nadler connects the criterion of {prf:ref}`cor-indecomposable-three-points` with a construction of an indecomposable continuum by chains that run through three given points (1.10 and Corollary 11.20 of {cite}`Nadler1992`). The number of composants depends on the metrizability of the continuum: there are indecomposable compact connected Hausdorff spaces with more than one point, not metrizable, that have only one composant (p. 204 of {cite}`Nadler1992`).
