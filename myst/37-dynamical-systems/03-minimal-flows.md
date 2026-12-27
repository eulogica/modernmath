(sec-minimal)=
# Minimal flows

Minimal flows are the irreducible objects of topological dynamics: they cannot
be shrunk to a smaller subflow.

:::{prf:definition} Minimal flow
:label: def-minimal

A $G$-flow $X$ ({prf:ref}`def-flow`) is *minimal* if its only subflow is $X$
itself; equivalently, the orbit $Gx$ is dense in $X$ for every $x\in X$.
:::

:::{prf:proposition}
:label: prop-minimal-subflow

Every $G$-flow contains a minimal subflow.
:::

:::{prf:proof}
Order the subflows of $X$ by reverse inclusion. The intersection of a chain of
subflows is closed and invariant, and it is nonempty by compactness, since the
chain has the finite intersection property. By Zorn's lemma there is a minimal
subflow.
:::

:::{prf:example}
:label: ex-minimal

A fixed point is a minimal subflow. The rotation of the circle by an irrational
multiple of $2\pi$ is a minimal $\mathbb{Z}$-flow, since every orbit is dense.
:::

:::{figure} ../../figures/irrational-rotation.svg
:name: fig-irrational-rotation
:figclass: enc-figure
:alt: The first 12 and the first 100 points of an orbit of the rotation of the circle by an irrational multiple of 2 pi
:width: 100%

{prf:ref}`ex-minimal`: the first $12$ and the first $100$ points $x$, $Rx$, $R^2x$, … of an orbit of the rotation $R$ of the circle by $2\pi\alpha$, where $\alpha=(\sqrt5-1)/2$ is irrational. Every orbit is dense, so the rotation is a minimal $\mathbb{Z}$-flow.
:::

Minimality and topological transitivity make sense for an action of any monoid on any
topological space, with no continuity or compactness assumed. Here a set $K$ is *compact* if
every cover of $K$ by open sets has a finite subcover, with no separation axiom assumed.

:::{prf:definition} Minimal and topologically transitive actions
:label: def-minimal-action

Let a monoid $M$ act on a topological space $X$, and for $m\in M$ and $U\subseteq X$
write $mU=\{mu:u\in U\}$ and $m^{-1}(U)=\{x\in X:mx\in U\}$. The action is
*minimal* if the orbit $Mx=\{mx:m\in M\}$ is dense in $X$ for every $x\in X$,
and *topologically transitive* if for all nonempty open sets $U,V\subseteq X$
there is $m\in M$ with $mU\cap V\neq\emptyset$. A set $S\subseteq X$ is
*invariant* if $mS\subseteq S$ for every $m\in M$.
:::

:::{prf:proposition}
:label: prop-minimal-action

Let a monoid $M$ act on a topological space $X$.

1. If for all $x,y\in X$ there is $m\in M$ with $mx=y$, then the action is
   minimal.
2. If the action is minimal, then every nonempty invariant set is dense, every
   closed invariant set is $\emptyset$ or $X$, and for every $x\in X$ and every
   nonempty open set $U$ there is $m\in M$ with $mx\in U$; so the sets
   $m^{-1}(U)$, $m\in M$, cover $X$.
3. If every map $x\mapsto mx$ is continuous, then the action is minimal if and
   only if every closed invariant set is $\emptyset$ or $X$.
4. If $M$ is a group and the action is minimal, then the translates $gU$,
   $g\in M$, of a nonempty open set $U$ cover $X$; if moreover every map $x\mapsto gx$
   is continuous, then every compact set $K\subseteq X$ is covered by finitely many
   of them.
:::

:::{prf:proof}
(1) Every orbit is $X$. (2) If $S$ is invariant and $x\in S$, then $Mx\subseteq S$,
so $S$ is dense; if $S$ is also closed, $S=\overline S=X$. The dense orbit $Mx$ meets
the nonempty open set $U$, so $mx\in U$ for some $m$, that is, $x\in m^{-1}(U)$.
(3) One direction is (2). Conversely, let $x\in X$. As $x\mapsto mx$ is continuous
and $m(Mx)\subseteq Mx$, we have $m\overline{Mx}\subseteq\overline{m(Mx)}\subseteq
\overline{Mx}$ for every $m$; so $\overline{Mx}$ is a closed invariant set containing
$x$, hence equal to $X$. (4) By (2), for every $x\in X$ there is $g$ with $gx\in U$,
and then $x=g^{-1}(gx)\in g^{-1}U$. If every map $x\mapsto gx$ is continuous, each of
them is a homeomorphism, with inverse $x\mapsto g^{-1}x$, so the sets $gU$ are open;
they cover $K$, and finitely many of them do.
:::

:::{prf:proposition}
:label: prop-topologically-transitive

Let a monoid $M$ act on a topological space $X$.

1. The action is topologically transitive if and only if the union of the sets
   $mU$, $m\in M$, is dense for every nonempty open set $U$, if and only if the union
   of the sets $m^{-1}(U)$, $m\in M$, is dense for every nonempty open set $U$.
2. If the action is topologically transitive, then every nonempty open set $U$
   with $m^{-1}(U)\subseteq U$ for every $m\in M$ is dense. If every map $x\mapsto mx$
   is continuous, the converse holds: if every such set is dense, the action is
   topologically transitive.
3. Every minimal action is topologically transitive.
:::

:::{prf:proof}
(1) A set is dense if and only if it meets every nonempty open set. The union of the
sets $mU$ meets $V$ exactly when $mU\cap V\neq\emptyset$ for some $m$, which gives
the first equivalence. As $mU\cap V\neq\emptyset$ if and only if
$U\cap m^{-1}(V)\neq\emptyset$, topological transitivity also says that for every
nonempty open set $V$ the union of the sets $m^{-1}(V)$ meets every nonempty open
set $U$, which gives the second.
(2) The union of the sets $m^{-1}(U)$ is contained in $U$ and is dense by (1), so
$U$ is dense. Conversely, let $U$ be a nonempty open set and $W$ the union of the
sets $m^{-1}(U)$. Each $m^{-1}(U)$ is open, as $x\mapsto mx$ is continuous, so $W$ is
open; $W$ contains $1^{-1}(U)=U$, so it is nonempty; and
$n^{-1}(m^{-1}(U))=(mn)^{-1}(U)$, as $m(nx)=(mn)x$, so $n^{-1}(W)\subseteq W$ for
every $n\in M$. By hypothesis $W$ is dense, and the action is topologically
transitive by (1).
(3) By {prf:ref}`prop-minimal-action` (2), for every nonempty open set $U$
the sets $m^{-1}(U)$ cover $X$, so their union is dense; apply (1).
:::

% history

Minimal sets were defined by Birkhoff in 1912, for the flows given by systems of differential
equations {cite:p}`Birkhoff1912`. The paper studies the motions that it calls recurrent, which
come back near each of their positions within a bounded time, and proves the existence of
minimal sets in a compact space, the case of {prf:ref}`prop-minimal-subflow` for one-parameter
groups. Gottschalk and Hedlund attribute the notion and this existence theorem to Birkhoff in
the notes to Section 2 of their book {cite:p}`GottschalkHedlund1955`, where minimal sets and
orbit closures are treated for actions of arbitrary topological groups. Gottschalk's survey of
1958 collects examples of minimal sets and the questions of the time {cite:p}`Gottschalk1958`.
In 1960 Ellis made the class of all minimal flows of a group an object of study, with the
universal minimal flow of [](#sec-umf) {cite:p}`Ellis1960`. The structure of minimal flows is
the subject of Auslander's book {cite:p}`Auslander1988`.

Topological transitivity, in the form of {prf:ref}`def-minimal-action`, is the notion for which
Birkhoff used the word “transitive” in 1920, in a study of transformations of surfaces
{cite:p}`Birkhoff1920`. Gottschalk and Hedlund call it regional transitivity, and compare it
with the existence of a dense orbit and with the property that every orbit is dense (Section 9
of {cite}`GottschalkHedlund1955`).

The proof of {prf:ref}`prop-minimal-subflow` is the usual one by Zorn's lemma; the statement is
recalled in the paper of Kechris, Pestov, and Todorcevic (Section 1(A) of {cite}`KPT2005`).

% formalisation-note

Mathlib states minimality and topological transitivity for actions of monoids on topological
spaces, in the generality of {prf:ref}`def-minimal-action`. The definition and
{prf:ref}`prop-minimal-action` and {prf:ref}`prop-topologically-transitive` are formalised in
the files `Mathlib/Dynamics/Minimal.lean`, by Yury Kudryashov, and
`Mathlib/Dynamics/Transitive.lean`, by Daniel Figueroa.
