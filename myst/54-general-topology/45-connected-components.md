(sec-connected-components)=
# Connected components

The largest connected set that contains a given point is the connected component of the point
({prf:ref}`def-connected-component`). The components of a space form a partition into closed sets
({prf:ref}`prop-connected-components`), and the components of a product are the products of components
({prf:ref}`prop-components-products`). The quasi-component of a point is the intersection of the clopen sets that contain
it ({prf:ref}`def-quasi-component`). It contains the component, and the two are equal in compact Hausdorff spaces
({prf:ref}`thm-quasi-components-compact`) but not in general ({prf:ref}`ex-quasi-component`). The components are the points
of a quotient space ({prf:ref}`def-space-of-components`), which quotient maps with connected fibres do not change
({prf:ref}`prop-components-quotient-maps`).

Connected sets are not empty, as in {prf:ref}`def-connected-space`, so the empty space has no components.

:::{prf:definition} Connected component
:label: def-connected-component

Let $X$ be a topological space and $x\in X$. The *connected component* $C(x)$ of $x$ is the union of the connected subsets of
$X$ that contain $x$. The *connected components* of $X$ are the sets $C(x)$ with $x\in X$.
The connected components of a subset $S$ of $X$ are those of the subspace $S$.
:::

:::{prf:proposition} Connected components
:label: prop-connected-components

Let $X$ be a topological space.

1. For $x\in X$ the set $C(x)$ is connected and contains every connected set that contains $x$. The connected components of $X$
   form a partition of $X$.
1. The connected components of $X$ are closed.
1. $X$ is connected if and only if $C(x)=X$ for some $x\in X$. It is preconnected if and only if $C(x)=X$ for every $x\in X$.
1. If $f\colon X\to Y$ is a continuous map to a topological space $Y$, then $f(C(x))\subseteq C(f(x))$ for every $x\in X$.
1. If $x\in S\subseteq T\subseteq X$, the component of $x$ in $S$ is contained in the component of $x$ in $T$.
1. Every clopen subset $D$ of $X$ is the union of the components of its points. For $x\in D$ the component of $x$ in $D$ is
   $C(x)$.

:::

:::{prf:proof}
(1) The set $\{x\}$ is connected, so $x\in C(x)$. The set $C(x)$ is a union of connected sets that contain $x$, so it is connected
({prf:ref}`prop-connected-unions`(1)), and by definition it contains every connected set that contains $x$. If $C(x)$ and $C(y)$
have a common point, their union is connected ({prf:ref}`prop-connected-unions`(1)) and contains $x$ and $y$, so it is contained in
both, and $C(x)=C(y)$.

(2) The closure of $C(x)$ is connected ({prf:ref}`prop-connected-closure`) and contains $x$, so it is contained in $C(x)$.

(3) This follows from (1).

(4) The set $f(C(x))$ is connected ({prf:ref}`thm-connected-image`) and contains $f(x)$.

(5) The component of $x$ in $S$ is a connected subset of $T$ that contains $x$, since a subset of $S$ has the same topology as a subspace
of $S$, of $T$, and of $X$ ({prf:ref}`prop-subspaces`).

(6) If $x\in D$, the connected set $C(x)$ meets the clopen set $D$, so $C(x)\subseteq D$ ({prf:ref}`prop-connected-subsets`(3)).
So $D$ is the union of the sets $C(x)$ with $x\in D$, and $C(x)$ is contained in the component of $x$ in $D$. The other inclusion is (5).
:::

:::{prf:proposition} Components of a product
:label: prop-components-products

Let $(X_i)_{i\in I}$ be a family of topological spaces. The connected component of a point $(x_i)_{i\in I}$ of $\prod_{i\in I}X_i$ is
$\prod_{i\in I}C(x_i)$.
:::

:::{prf:proof}
The set $\prod_{i\in I}C(x_i)$ is connected ({prf:ref}`thm-products-connected-spaces`) and contains the point, so it is contained in the
component. The projection to $X_i$ is continuous ({prf:ref}`prop-product-continuity`), so it maps the component into $C(x_i)$
({prf:ref}`prop-connected-components`(4)).
:::

:::{prf:definition} Quasi-component
:label: def-quasi-component

Let $X$ be a topological space and $x\in X$. The *quasi-component* $Q(x)$ of $x$ is the intersection of the clopen subsets of $X$ that
contain $x$. The *quasi-components* of $X$ are the sets $Q(x)$ with $x\in X$.
:::

:::{prf:proposition} Quasi-components
:label: prop-quasi-components

Let $X$ be a topological space.

1. The quasi-components of $X$ are closed, and they form a partition of $X$.
1. For every $x\in X$ we have $C(x)\subseteq Q(x)$.
1. If $Q(x)$ is open, $C(x)=Q(x)$. If $X$ has only finitely many quasi-components, or only finitely many components, its components are
   its quasi-components, and they are clopen.
:::

:::{prf:proof}
(1) Intersections of closed sets are closed ({prf:ref}`prop-open-closed-sets`). If $y\in Q(x)$, a clopen set $D$ contains $x$ if and
only if it contains $y$: if $x\in D$, then $y\in D$ because $y\in Q(x)$, and if $x\notin D$, then $y\in X\setminus D$ for the same reason. So
$Q(x)=Q(y)$, and two quasi-components with a common point are equal.

(2) Every clopen set that contains $x$ contains $C(x)$ ({prf:ref}`prop-connected-components`(6)).

(3) Let $Q(x)$ be open. It is clopen by (1). If $D$ is a clopen subset of the subspace $Q(x)$ that contains $x$, then $D$ is clopen in $X$
({prf:ref}`prop-subspaces`), so $Q(x)\subseteq D$. So $Q(x)$ is connected ({prf:ref}`prop-connected-criteria`), and
$Q(x)\subseteq C(x)$. If there are only finitely many quasi-components, each of them is the complement of the union of the other ones, which
is closed, so all of them are open. By (2) there are at most as many quasi-components as components.
:::

:::{prf:theorem} Components of compact Hausdorff spaces
:label: thm-quasi-components-compact

In a compact Hausdorff space the connected component of every point is its quasi-component.
:::

:::{prf:proof}
Let $X$ be a compact Hausdorff space and $x\in X$. Since $C(x)\subseteq Q(x)$ ({prf:ref}`prop-quasi-components`(2)), it suffices to show
that $Q(x)$ is connected ({prf:ref}`prop-connected-components`(1)). Let $Q(x)=A\cup B$ with disjoint sets $A$ and $B$ that are closed in
$Q(x)$, and let $x\in A$. Since $Q(x)$ is closed, $A$ and $B$ are closed in $X$ ({prf:ref}`prop-subspaces`), and there are disjoint open
sets $U$ and $V$ with $A\subseteq U$ and $B\subseteq V$ ({prf:ref}`thm-compact-normal`).

The clopen sets that contain $x$ are compact ({prf:ref}`prop-compact-sets`), they have the intersection $Q(x)\subseteq U\cup V$, and the intersection of any two of them is another one. So one of
them, say $D$, is contained in $U\cup V$ ({prf:ref}`prop-compact-intersections`). The set $D\cap U$ is open, and it is closed because it
is $D\setminus V$. It contains $x$, so $Q(x)\subseteq D\cap U$, and $B\subseteq U\cap V=\emptyset$. So $Q(x)$ is connected
({prf:ref}`prop-connected-criteria`).
:::

:::{prf:corollary} Clopen neighbourhoods of components
:label: cor-clopen-neighbourhoods-components

Let $C$ be a connected component of a compact Hausdorff space $X$ and $U$ an open set that contains $C$. There is a clopen set $D$ with
$C\subseteq D\subseteq U$. The same is true for every compact component of a locally
compact Hausdorff space, which is not proved here.
:::

:::{prf:proof}
The set $C$ is the intersection of the clopen sets that contain a given point of $C$ ({prf:ref}`thm-quasi-components-compact`), and the
intersection of any two of these sets, which are compact ({prf:ref}`prop-compact-sets`), is another one. So one of them is
contained in $U$ ({prf:ref}`prop-compact-intersections`).
:::

:::{prf:example} Components and quasi-components
:label: ex-quasi-component

Let $X$ be the subspace of $\mathbb{R}^2$ that consists of the segments $\{1/n\}\times[0,1]$ with $n\ge1$ and the points $p=(0,0)$ and
$q=(0,1)$. The connected components of $X$ are the segments, $\{p\}$, and $\{q\}$, because each segment is connected and clopen in $X$, and the
remaining set $\{p,q\}$ is discrete. A clopen set $D$ that contains $p$ contains the points $(1/n,0)$ for all large $n$, so it contains the
segments through these points, and $q\in D$ because $D$ is closed. So $Q(p)=\{p,q\}$, while $C(p)=\{p\}$.
:::

:::{prf:definition} Space of components
:label: def-space-of-components

Let $X$ be a topological space. The *space of components* $\operatorname{Comp}(X)$ of $X$ is the quotient space of $X$ by the equivalence
relation whose classes are the connected components of $X$.
:::

:::{prf:proposition} Space of components
:label: prop-space-of-components

Let $X$ be a topological space and $\pi_X\colon X\to\operatorname{Comp}(X)$ the canonical map.

1. The map $\pi_X$ is a quotient map, and its fibres are the connected components of $X$. The space $X$ is preconnected if and only if
   $\operatorname{Comp}(X)$ has at most one point.
1. $\operatorname{Comp}(X)$ is discrete if and only if every connected component of $X$ is open. This is the case if $X$ has only finitely
   many components.
1. If $X$ is compact, $\operatorname{Comp}(X)$ is compact.
1. For every continuous map $f\colon X\to Y$ to a topological space $Y$ there is exactly one map
   $\operatorname{Comp}(f)\colon\operatorname{Comp}(X)\to\operatorname{Comp}(Y)$ with $\operatorname{Comp}(f)\circ\pi_X=\pi_Y\circ f$. It is
   continuous.

:::

:::{prf:proof}
(1) This follows from the definition and from {prf:ref}`prop-quotient-maps` and {prf:ref}`prop-connected-components`(3).

(2) The space $\operatorname{Comp}(X)$ is discrete if and only if its subsets with one point are open, that is, if and only if their inverse
images, the components, are open. If there are only finitely many components, they are open ({prf:ref}`prop-quasi-components`(3)).

(3) Continuous images of compact spaces are compact ({prf:ref}`prop-compact-sets`).

(4) By {prf:ref}`prop-connected-components`(4) the continuous map $\pi_Y\circ f$ is constant on the components of $X$. So it factors in
exactly one way through $\pi_X$, and the factor is continuous ({prf:ref}`prop-quotient-universal`).
:::

:::{prf:proposition} Components and quotient maps
:label: prop-components-quotient-maps

Let $f\colon X\to Y$ be a quotient map such that $f^{-1}(\{y\})$ is connected for every $y\in Y$. For every $x\in X$ we have
$f^{-1}(C(f(x)))=C(x)$ and $f(C(x))=C(f(x))$. The map $\operatorname{Comp}(f)$ is a homeomorphism.
:::

:::{prf:proof}
The set $T=C(f(x))$ is closed and connected ({prf:ref}`prop-connected-components`), so $f^{-1}(T)$ is connected
({prf:ref}`prop-connected-fibres`). It contains $x$, so $f^{-1}(T)\subseteq C(x)$. Since $f(C(x))\subseteq T$
({prf:ref}`prop-connected-components`(4)), $f^{-1}(T)=C(x)$. The map $f$ is surjective, so $f(C(x))=T$.

It follows that $\operatorname{Comp}(f)$ is bijective: it is surjective because $f$ and $\pi_Y$ are, and if $f(x)$ and $f(x')$ are in the same
component of $Y$, then $x'\in f^{-1}(C(f(x)))=C(x)$. Let $W\subseteq\operatorname{Comp}(Y)$ be a set such that $\operatorname{Comp}(f)^{-1}(W)$ is
open. Then $f^{-1}(\pi_Y^{-1}(W))=\pi_X^{-1}(\operatorname{Comp}(f)^{-1}(W))$ is open, so $\pi_Y^{-1}(W)$ and $W$ are open, because $f$ and
$\pi_Y$ are quotient maps. So the continuous bijection $\operatorname{Comp}(f)$ is a homeomorphism.
:::

:::{prf:proposition} Partitions into clopen sets
:label: prop-components-clopen-partitions

Let $X$ be a topological space.

1. Let $(U_i)_{i\in I}$ be a partition of $X$ into clopen sets. The components of $X$ are the components of the subspaces $U_i$. If every $U_i$
   is connected, the components of $X$ are the sets $U_i$.
1. If $X$ has infinitely many components, then for every natural number $n\ge1$ there is a partition of $X$ into $n$ nonempty clopen sets.

:::

:::{prf:proof}
(1) This follows from {prf:ref}`prop-connected-components`(6).

(2) We argue by induction on $n$. For $n=1$ the space $X$ itself is the partition. Let $U_1,\dots,U_n$ be a partition of $X$ into
nonempty clopen sets. By (1) one of the sets, say $U_1$, has more than one component, so it is not connected. So $U_1$ is the union of two
disjoint nonempty sets that are clopen in $U_1$ ({prf:ref}`prop-connected-criteria`), and so in $X$ ({prf:ref}`prop-subspaces`).
These two sets and $U_2,\dots,U_n$ form a partition into $n+1$ sets.
:::

:::{prf:proposition} Components and maps that are open and closed
:label: prop-components-open-closed-maps

Let $f\colon X\to Y$ be an open and closed map between topological spaces.

1. If $Y$ is connected and $f^{-1}(\{y\})$ is finite with $n$ elements for some $y\in Y$, then $X$
   has at most $n$ components.
1. If $f$ is continuous, all its fibres are finite and $Y$ has only finitely many components, then
   $X$ has only finitely many components.

:::

:::{prf:proof}
(1) Suppose that $X$ has at least $n+1$ components. Then $X$ has a partition into nonempty clopen sets $U_0,\dots,U_n$: if $X$ has infinitely many
components, this is {prf:ref}`prop-components-clopen-partitions`(2), and otherwise its components $C_0,\dots,C_m$, where $m\ge n$, are clopen
({prf:ref}`prop-quasi-components`(3)), and we take $U_i=C_i$ for $i<n$ and $U_n=C_n\cup\dots\cup C_m$. Each $f(U_i)$ is a nonempty clopen subset of $Y$, so it is $Y$
({prf:ref}`prop-connected-criteria`). So every $U_i$ meets $f^{-1}(\{y\})$, which then has at least $n+1$ elements, a contradiction.

(2) Let $D_1,\dots,D_m$ be the components of $Y$. They are clopen ({prf:ref}`prop-quasi-components`(3)), and the sets
$X_i=f^{-1}(D_i)$ form a partition of $X$ into clopen sets. The map $X_i\to D_i$ given by $f$ is open and closed
({prf:ref}`prop-open-closed-maps`) and has finite fibres, so $X_i$ has only finitely many components by (1). The assertion follows from
{prf:ref}`prop-components-clopen-partitions`(1).
:::

% history

Before connectedness had its present form, Schoenflies split isolated connected parts off closed
sets of the plane, in a paper of 1904 that extends to the plane Cantor's decomposition of a
closed set into a countable and a perfect part {cite:p}`Schoenflies1904`. The components of an
arbitrary set in a topological space were defined by Hausdorff in 1914, as the largest connected
subsets, in the section of the book that also gives the general definition of connectedness
(Chapter VII, §7 of {cite}`Hausdorff1914`). Hausdorff proved there that every point lies in
exactly one component and that the components are closed in the set
({prf:ref}`prop-connected-components`). As in that section, connected sets are not empty here.

The quasi-components come from the same section. Hausdorff showed that they contain the
components, that the two agree when there are finitely many of them
({prf:ref}`prop-quasi-components`), and that they differ for the set formed by the boundaries of
a sequence of rectangles and two lines, an example of the kind of {prf:ref}`ex-quasi-component`.
The two agree in compact metric spaces, again by a theorem of Hausdorff, and Shura-Bura extended
this to all compact Hausdorff spaces in 1941 (Theorem I of {cite}`ShuraBura1941`), which is
{prf:ref}`thm-quasi-components-compact`.

Hausdorff also made the components of a compact set in a metric space into the points of a
compact metric space (Chapter VIII, §6 of {cite}`Hausdorff1914`). The space of components of
{prf:ref}`def-space-of-components`, a quotient space, is that of Bourbaki (Chapter I, §11, no. 5
of {cite}`Bourbaki1989`). Quotient maps with connected fibres, as in
{prf:ref}`prop-components-quotient-maps`, were studied on continua by R. L. Moore in 1925, in
terms of decompositions {cite:p}`MooreRL1925`, and Whyburn called them monotone in 1934
{cite:p}`Whyburn1934`.

The text follows Hausdorff {cite:p}`Hausdorff1914`, Bourbaki (Chapter I, §11, no. 5, and Chapter
II, §4, no. 4 of {cite}`Bourbaki1989`), where the statement on compact components of locally
compact spaces is proved, and Section 6.1 of Engelking's book {cite:p}`Engelking1989`, which
contains the theorem on the components of a product ({prf:ref}`prop-components-products`). The
statements on quotient maps and on maps that are open and closed come from the Stacks Project
(Tag 0377 and Tag 07VB of {cite}`StacksProject`), where the first gives the bijection between
the sets of components, and the second is stated for continuous maps.

% formalisation-note

The statements are formalised in Mathlib, in the files `Topology/Connected/Basic.lean` and
`Topology/Connected/Clopen.lean`, by Johannes Hölzl, Mario Carneiro, and Yury Kudryashov,
`Topology/Connected/TotallyDisconnected.lean`, by Kenny Lau, Patrick Massot, and Yury Kudryashov,
`Topology/Connected/CardComponents.lean`, by Christian Merten, `Topology/Homeomorph/Lemmas.lean`, by Johannes Hölzl,
Patrick Massot, Sébastien Gouëzel, Zhouhang Zhou, and Reid Barton, and `Topology/Separation/Regular.lean`, by Johannes Hölzl
and Mario Carneiro.
