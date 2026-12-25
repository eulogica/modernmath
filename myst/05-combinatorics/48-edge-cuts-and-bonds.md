(sec-edge-cuts-and-bonds)=
# Edge cuts and bonds

An edge cut of a multigraph consists of all edges that join a set of vertices to its complement. A bond is a minimal nonempty edge cut.
This page contains the calculation with edge cuts by symmetric differences, the relation between the edge cuts of a multigraph and of its
subgraphs, and the theorem that every finite edge cut is a disjoint union of bonds.

This page contains the following statements.

* {prf:ref}`def-edge-cut`: edge cuts, bridges, and bonds.
* {prf:ref}`prop-edge-cut-rules`: the edge cut of a set of vertices.
* {prf:ref}`prop-edge-cuts-symmetric-difference`: symmetric differences of edge cuts.
* {prf:ref}`prop-edge-cuts-subgraphs`: edge cuts and subgraphs.
* {prf:ref}`prop-bond-bridge`: bonds and bridges.
* {prf:ref}`thm-edge-cut-union-of-bonds`: finite edge cuts are disjoint unions of bonds.
* {prf:ref}`prop-bond-connected-sides`: the bonds of a connected multigraph.
* {prf:ref}`ex-bonds`: the bonds of a cycle, and the cocircuits of the cycle matroid.

The notation is that of {prf:ref}`def-multigraph`, {prf:ref}`def-submultigraph`, and {prf:ref}`def-multigraph-deletion`.
The results hold in particular for graphs without loops and multiple edges. We write
$X\mathbin{\triangle}Y=(X\setminus Y)\cup(Y\setminus X)$ for the symmetric difference of two sets.

:::{prf:definition} Edge cut, bridge, bond
:label: def-edge-cut

Let $G$ be a multigraph. For a set $S\subseteq V(G)$ let $\delta(S)=\delta_G(S)$ be the set of all edges of $G$ that join a vertex in $S$
to a vertex in $V(G)\setminus S$. A set $F$ of edges is an *edge cut* of $G$ if $F=\delta(S)$ for some $S\subseteq V(G)$. The sets
$S$ and $V(G)\setminus S$ are called *sides* of the edge cut. An edge $e$ is a *bridge* of $G$ if $\{e\}$ is an edge cut. A
*bond* of $G$ is a nonempty edge cut that does not properly contain a nonempty edge cut.
:::

The empty set is an edge cut, because $\delta(\emptyset)=\emptyset$. No edge cut contains a loop.

This definition of bridges agrees with {prf:ref}`def-bridge`: an edge $e$ of a graph $G$ that joins $x$ and $y$ is a bridge if and
only if $x$ and $y$ are not joined by a walk in $G-e$. If $\delta(S)=\{e\}$, then a walk from $x$ to $y$ contains an edge of $\delta(S)$
by {prf:ref}`prop-quiver-path-boundary`, so it contains $e$. Conversely, let $S$ be the set of the vertices that are joined to $x$
by a walk in $G-e$. If $y\notin S$, then $\delta(S)=\{e\}$.

:::{prf:proposition} The edge cut of a set of vertices
:label: prop-edge-cut-rules

Let $G$ be a multigraph, and let $S,T\subseteq V(G)$.

1. We have $\delta(V(G)\setminus S)=\delta(S)$.
1. We have $\delta(S\mathbin{\triangle}T)=\delta(S)\mathbin{\triangle}\delta(T)$.
1. We have $\delta(S)=\emptyset$ if and only if $G[S]$ is a closed subgraph of $G$.
:::

:::{prf:proof}
(1) is clear. (2) For $x\in V(G)$ let $s(x)=1$ if $x\in S$ and $s(x)=0$ otherwise, and define $t(x)$ in the same way for $T$. An edge that
joins $x$ and $y$ belongs to $\delta(S)$ if and only if $s(x)+s(y)$ is odd, and to $\delta(T)$ if and only if $t(x)+t(y)$ is odd. We have
$x\in S\mathbin{\triangle}T$ if and only if $s(x)+t(x)$ is odd. So the edge belongs to $\delta(S\mathbin{\triangle}T)$ if and only if
$s(x)+t(x)+s(y)+t(y)$ is odd, that is, if and only if it belongs to exactly one of the sets $\delta(S)$ and $\delta(T)$. (3) is
{prf:ref}`prop-closed-subgraph`(2) for the induced subgraph $G[S]$.
:::

:::{prf:proposition} Symmetric differences of edge cuts
:label: prop-edge-cuts-symmetric-difference

Let $F$ be an edge cut of a multigraph $G$, and let $F'$ be a set.

1. If $F'$ is an edge cut of $G$, then $F\mathbin{\triangle}F'$ is an edge cut of $G$.
1. If $F\mathbin{\triangle}F'$ is an edge cut of $G$, then $F'$ is an edge cut of $G$.

In particular, if $F'\subseteq F$ is an edge cut, then $F\setminus F'$ is an edge cut.
:::

:::{prf:proof}
(1) follows from {prf:ref}`prop-edge-cut-rules`. (2) follows from (1) and $F'=F\mathbin{\triangle}(F\mathbin{\triangle}F')$. If
$F'\subseteq F$, then $F\mathbin{\triangle}F'=F\setminus F'$.
:::

So the edge cuts of $G$ form a subspace of the vector space of all subsets of $E(G)$ over the field with two elements, in which the
addition is the symmetric difference. It is called the *cut space* of $G$.

:::{prf:proposition} Edge cuts and subgraphs
:label: prop-edge-cuts-subgraphs

Let $H$ be a subgraph of a multigraph $G$.

1. For every $S\subseteq V(G)$ we have $\delta_H(S\cap V(H))=E(H)\cap\delta_G(S)$. So if $F$ is an edge cut of $G$, then $E(H)\cap F$
   is an edge cut of $H$. If an edge of $H$ is a bridge of $G$, then it is a bridge of $H$.
1. Suppose that $H$ is a closed subgraph of $G$. Then every edge cut of $H$ is an edge cut of $G$, and every bond of $H$ is a bond of
   $G$. An edge of $H$ is a bridge of $H$ if and only if it is a bridge of $G$.
:::

:::{prf:proof}
(1) Every edge of $H$ has the same ends in $H$ and in $G$, and they belong to $V(H)$. This gives the first statement. If $\{e\}$ is an
edge cut of $G$ and $e\in E(H)$, then $E(H)\cap\{e\}=\{e\}$ is an edge cut of $H$.

(2) Let $S\subseteq V(H)$. An edge in $\delta_G(S)$ is incident with a vertex of $H$, so it belongs to $E(H)$. By (1) we get
$\delta_G(S)=\delta_H(S)$. So every edge cut of $H$ is an edge cut of $G$, and with (1) this gives the statement on bridges. Let $B$ be a
bond of $H$, and let $F\subseteq B$ be a nonempty edge cut of $G$. By (1) the set $F=E(H)\cap F$ is an edge cut of $H$, so $F=B$.
Therefore $B$ is a bond of $G$.
:::

:::{prf:proposition} Bonds and bridges
:label: prop-bond-bridge

Let $G$ be a multigraph.

1. For an edge $e$ of $G$, the set $\{e\}$ is a bond if and only if $e$ is a bridge.
1. If $B$ is a bond of $G$ and $e\in B$, then $e$ is a bridge of $G-(B\setminus\{e\})$.
:::

:::{prf:proof}
(1) The only nonempty subset of $\{e\}$ is $\{e\}$. (2) Let $H=G-(B\setminus\{e\})$. Then $E(H)\cap B=\{e\}$, and this is an edge cut of
$H$ by {prf:ref}`prop-edge-cuts-subgraphs`.
:::

:::{prf:theorem} Finite edge cuts are disjoint unions of bonds
:label: thm-edge-cut-union-of-bonds

Every finite edge cut of a multigraph $G$ is the union of finitely many pairwise disjoint bonds of $G$.
:::

:::{prf:proof}
We use induction on the number of elements of the edge cut $F$. The empty set is the union of no bonds. If $F\neq\emptyset$, then there is
a nonempty edge cut $B\subseteq F$ with the least possible number of elements, and $B$ is a bond. By
{prf:ref}`prop-edge-cuts-symmetric-difference` the set $F\setminus B$ is an edge cut. It has fewer elements than $F$, so it is a
union of finitely many pairwise disjoint bonds. Together with $B$ they form $F$.
:::

:::{prf:proposition} Bonds of a connected multigraph
:label: prop-bond-connected-sides

We call a multigraph *connected* if its underlying graph is connected. Let $G$ be a connected multigraph, and let $S$ be a set with
$\emptyset\neq S\subsetneq V(G)$. Then $\delta(S)$ is nonempty, and it is a bond if and only if the multigraphs $G[S]$ and
$G[V(G)\setminus S]$ are connected.
:::

:::{prf:proof}
Let $T=V(G)\setminus S$. By {prf:ref}`prop-connected-boundary` we have $\delta(S)\neq\emptyset$. First suppose that $G[S]$ and
$G[T]$ are connected, and let $\delta(R)\subseteq\delta(S)$ be a nonempty edge cut. No edge of $G[S]$ belongs to $\delta(S)$, so no edge
of $G[S]$ belongs to $\delta(R)$. By {prf:ref}`prop-connected-boundary`, applied to $G[S]$, the set $R\cap S$ is $\emptyset$ or
$S$. In the same way $R\cap T$ is $\emptyset$ or $T$. Since $\delta(R)\neq\emptyset$, the set $R$ is $S$ or $T$, and
$\delta(R)=\delta(S)$. So $\delta(S)$ is a bond.

Now suppose that one of the two multigraphs is not connected. By {prf:ref}`prop-edge-cut-rules` we can exchange $S$ and $T$, so let
this be $G[S]$. By {prf:ref}`prop-connected-boundary` there is a set $R$ with $\emptyset\neq R\subsetneq S$ such that no edge joins
$R$ to $S\setminus R$. So every edge in $\delta(R)$ joins $R$ to $T$, and $\delta(R)\subseteq\delta(S)$. Since $G$ is connected,
$\delta(R)$ and $\delta(S\setminus R)$ are not empty. The edges in $\delta(S\setminus R)$ belong to $\delta(S)$ and not to $\delta(R)$. So
$\delta(R)$ is a nonempty edge cut that is properly contained in $\delta(S)$, and $\delta(S)$ is not a bond.
:::

:::{prf:example} Bonds of a cycle, cocircuits of the cycle matroid
:label: ex-bonds

1. Let $G$ be a cycle with $n\geq3$ vertices. A nonempty connected set of vertices that does not contain all vertices consists of
   consecutive vertices, and its complement has the same property. So by {prf:ref}`prop-bond-connected-sides` the bonds of $G$ are
   the sets of two different edges. By {prf:ref}`thm-edge-cut-union-of-bonds` the number of edges in an edge cut is even, and every set
   of edges with an even number of elements is an edge cut, because it is a symmetric difference of sets with two elements.
1. Let $G$ be a finite graph. In {prf:ref}`ex-circuits-graph` the bonds of $G$ are the minimal sets $K$ of edges such that $G-K$ has
   more components than $G$, and they are the cocircuits of the cycle matroid of $G$. This agrees with {prf:ref}`def-edge-cut`. To
   see this, it is enough to show that $G-K$ has more components than $G$ if and only if $K$ contains a nonempty edge cut. If
   $\emptyset\neq\delta(S)\subseteq K$, then the ends of an edge in $\delta(S)$ belong to different components of $G-K$. Conversely, let
   $x$ and $y$ be vertices in the same component of $G$ that belong to different components of $G-K$, and let $S$ be the vertex set of the
   component of $x$ in $G-K$. Then $\delta(S)\subseteq K$, and $\delta(S)$ is not empty, because a walk from $x$ to $y$ in $G$ leaves $S$.
:::

% history

In the book of Diestel, the cuts of a finite graph are treated together with its cycles. The cut space and the cycle space are subspaces
of the vector space of all sets of edges over the field with two elements, and each of them is the orthogonal complement of the other
(Theorem 1.9.4 of {cite}`Diestel2025`). The minimal nonempty elements of the first space are the bonds, and those of the second space are the
cycles. In the language of matroids, this is the duality between the cycle matroid of a finite graph and its bond matroid
({prf:ref}`ex-bond-matroid`).

% formalisation-note

The results of this page are formalised in Mathlib by Jun Kwon in the file `Mathlib/Combinatorics/Graph/Connected/EdgeCut.lean`,
with the exception of {prf:ref}`thm-edge-cut-union-of-bonds` and {prf:ref}`prop-bond-connected-sides`.
