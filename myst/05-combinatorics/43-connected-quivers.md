(sec-connected-quivers)=
# Connected and strongly connected quivers

There are two ways in which a quiver can be connected. It is weakly connected if every vertex can be reached from every other one when the
arrows may be used in both directions. It is strongly connected if this is possible with the arrows in their own direction. This page
contains the two notions, the components that belong to them, and a characterisation of strongly connected quivers by the arrows that
leave sets of vertices.

This page contains the following statements.

* {prf:ref}`def-quiver-reachable`: reachable vertices.
* {prf:ref}`def-weakly-connected`: weakly connected quivers and weak components.
* {prf:ref}`def-strongly-connected`: strongly connected quivers and strong components.
* {prf:ref}`prop-strong-components`: basic properties of the strong components.
* {prf:ref}`prop-reachable-boundary`: reachability and the arrows that leave a set of vertices.
* {prf:ref}`prop-strong-positive-length`: paths of positive length.
* {prf:ref}`prop-condensation`: the order on the strong components.
* {prf:ref}`ex-connected-quivers`: directed lines and directed cycles.

:::{prf:definition} Reachable vertex
:label: def-quiver-reachable

Let $v$ and $w$ be vertices of a quiver. The vertex $w$ is *reachable* from $v$ if there is a path from $v$ to $w$. By the trivial
paths and the composition of paths this relation is reflexive and transitive.
:::

:::{prf:definition} Weakly connected quiver
:label: def-weakly-connected

Let $Q$ be a quiver. In the symmetrification $Q^{\pm}$ the relation that $w$ is reachable from $v$ is an equivalence relation on $V(Q)$,
because every path can be reversed: if $a_1,\dots,a_n$ are the arrows of a path from $v$ to $w$ in $Q^{\pm}$, then
$\bar a_n,\dots,\bar a_1$ are the arrows of a path from $w$ to $v$. The equivalence classes are the *weak components* of $Q$. The
quiver $Q$ is *weakly connected* if it has exactly one weak component.
:::

For a digraph $D$, two vertices belong to the same weak component if and only if they are joined in the underlying graph $G(D)$ of
{prf:ref}`def-underlying-graphs`. So $D$ is weakly connected if and only if $G(D)$ is connected in the sense of
{prf:ref}`def-connected-graph`.

:::{prf:definition} Strongly connected quiver
:label: def-strongly-connected

Let $Q$ be a quiver. Two vertices $v$ and $w$ are *strongly connected* if $w$ is reachable from $v$ and $v$ is reachable from $w$.
This is an equivalence relation on $V(Q)$. Its classes are the *strong components* of $Q$. The quiver $Q$ is *strongly
connected* if it has exactly one strong component, that is, if $V(Q)\neq\emptyset$ and every vertex is reachable from every vertex.
:::

:::{prf:proposition} Properties of strong components
:label: prop-strong-components

Let $Q$ be a quiver.

1. If $Q$ is strongly connected, then it is weakly connected.
1. Let $v$ be a vertex. The set $\{v\}$ is a strong component if and only if there is no vertex $w\neq v$ such that $w$ is reachable
   from $v$ and $v$ is reachable from $w$.
:::

:::{prf:proof}
(1) A path in $Q$ is also a path in $Q^{\pm}$. (2) The strong component of $v$ consists of all vertices $w$ such that $w$ is reachable
from $v$ and $v$ is reachable from $w$.
:::

In the same way, every strong component is contained in a weak component. If $v$ and $w$ belong to the same strong component $C$, then all
vertices of every path from $v$ to $w$ belong to $C$: such a vertex $u$ is reachable from $v$, and $v$ is reachable from $u$ by a path
that first goes to $w$.

:::{prf:proposition} Arrows that leave a set
:label: prop-reachable-boundary

Let $Q$ be a quiver. An arrow $a\colon x\to y$ *leaves* a set $S$ of vertices if $x\in S$ and $y\notin S$.

1. A vertex $w$ is reachable from a vertex $v$ if and only if for every set $S\subseteq V(Q)$ with $v\in S$ and $w\notin S$ there is an
   arrow that leaves $S$.
1. If $V(Q)\neq\emptyset$, then $Q$ is strongly connected if and only if for every set $S$ of vertices with $\emptyset\neq S\neq V(Q)$
   there is an arrow that leaves $S$.
:::

:::{prf:proof}
(1) If there is a path from $v$ to $w$, then it contains an arrow that leaves $S$ by {prf:ref}`prop-quiver-path-boundary`.
Conversely, let $S$ be the set of all vertices that are reachable from $v$. If $x\in S$ and $a\colon x\to y$ is an arrow, then $y\in S$.
So no arrow leaves $S$. Since $v\in S$, the condition gives $w\in S$.

(2) A set $S$ with $\emptyset\neq S\neq V(Q)$ contains a vertex $v$ and does not contain some vertex $w$. So the condition in (2) says
that the condition in (1) holds for all vertices $v$ and $w$ with $v\neq w$.
:::

This is the analogue of {prf:ref}`prop-connected-boundary` for graphs. If the condition in (2) holds for all sets $S$, then one can
apply it to $V(Q)\setminus S$, so there is also an arrow from the complement of $S$ to $S$.

:::{prf:proposition} Paths of positive length
:label: prop-strong-positive-length

Let $Q$ be a quiver with at least one vertex. The following conditions are equivalent.

1. The quiver $Q$ is strongly connected and has at least one arrow.
1. For all vertices $v$ and $w$ there is a path of positive length from $v$ to $w$.

If $Q$ has at least two vertices, then they hold if and only if $Q$ is strongly connected.
:::

:::{prf:proof}
(1)$\Rightarrow$(2): Let $a\colon x\to y$ be an arrow. There are a path $p$ from $v$ to $x$ and a path $q$ from $y$ to $w$. The path $paq$
has positive length. (2)$\Rightarrow$(1): A path of positive length contains an arrow. If $Q$ has two different vertices and is strongly
connected, then a path from one to the other has positive length, so $Q$ has an arrow.
:::

:::{prf:proposition} The order on the strong components
:label: prop-condensation

Let $Q$ be a quiver. For strong components $C$ and $C'$ let $C\leq C'$ if some vertex of $C'$ is reachable from some vertex of $C$. Then
every vertex of $C'$ is reachable from every vertex of $C$, and $\leq$ is a partial order on the set of the strong components. For every
arrow $a\colon v\to w$ the component of $v$ is less than or equal to the component of $w$.
:::

:::{prf:proof}
If $w\in C'$ is reachable from $v\in C$, then for all $v'\in C$ and $w'\in C'$ there are paths from $v'$ to $v$, from $v$ to $w$, and from
$w$ to $w'$. So $w'$ is reachable from $v'$. Therefore $\leq$ is transitive, and it is clearly reflexive. If $C\leq C'$ and $C'\leq C$,
then every vertex of $C$ and every vertex of $C'$ are reachable from each other, so $C=C'$. The last statement is clear.
:::

So the quiver whose vertices are the strong components and whose arrows are the arrows of $Q$ between different components contains no
path of positive length from a vertex to itself. It is called the *condensation* of $Q$.

:::{prf:example} Directed lines and directed cycles
:label: ex-connected-quivers

Let $Q$ be the digraph on $\mathbb Z$ with $v\to v+1$ for all $v$. It is weakly connected. Since $w$ is reachable from $v$ if and only if
$v\leq w$, every strong component has one element, and the ordered set of the strong components is $\mathbb Z$.

Let $n\geq1$, and let $C_n$ be the digraph on $\mathbb Z/n\mathbb Z$ with $v\to v+1$ for all $v$. It is called the *directed cycle*
of length $n$ and is strongly connected. For $n=1$ it has one vertex and one loop. The quiver with one vertex and no arrow is also
strongly connected, but it has no path of positive length.
:::

% history

The digraph of the strong components of a finite digraph has no directed cycles, so its vertices can be numbered in such a way that all
arrows between different vertices go from smaller to larger numbers (Section 1.5 of {cite}`BangJensenGutin2002`). Robbins proved in 1939 that a
finite connected graph has a strongly connected orientation if and only if it has no bridge, that is, no edge whose removal makes it
disconnected (Theorem, p. 281 of {cite}`Robbins1939`, Chapter 1, Section 1.7 of {cite}`HandbookCombinatorics1995`, Theorem 1.6.2
of {cite}`BangJensenGutin2002`). He says that the problem was proposed by Ulam (p. 281 of {cite}`Robbins1939`).

% formalisation-note

The results of this page are formalised in Mathlib in the folder `Mathlib/Combinatorics/Quiver`, in
`ConnectedComponent.lean` by David Wärn and Matteo Cipollina, and for the reachable vertices in `Path.lean`. A quiver
without vertices is strongly connected there. Part (1) of {prf:ref}`prop-reachable-boundary` is contained in one direction in
`Path/Decomposition.lean` by Matteo Cipollina. {prf:ref}`prop-condensation` is not contained in these files.
