(sec-topological-lattices)=
# Topological lattices

A topological lattice is a lattice with a topology for which the join and the meet are continuous. Linearly ordered spaces, their products, and lattices of continuous functions with values in them are examples
({prf:ref}`prop-topological-lattice-constructions`). In a topological lattice that is a Hausdorff space the order is closed ({prf:ref}`prop-topological-semilattice-order`). If the space is moreover compact, then the lattice is
complete, and every directed set converges to its supremum ({prf:ref}`thm-compact-semilattices`).

We write $[x,\to)=\{y:x\le y\}$ and $(\leftarrow,x]=\{y:y\le x\}$. Lattices are defined on [](#sec-heyting-algebras), closed orders on [](#sec-closed-orders), and directed sets on
[](#sec-scott-lawson-topologies). No separation axiom is part of the definitions.

:::{prf:definition} Topological meet-semilattice, topological lattice
:label: def-topological-lattice

A *meet-semilattice* is a partially ordered set $S$ in which any two elements $x$ and $y$ have a greatest lower bound $x\wedge y$. A *topological meet-semilattice* is a meet-semilattice $S$ with a topology for which the map
$S\times S\to S$, $(x,y)\mapsto x\wedge y$, is continuous. A *join-semilattice* and a *topological join-semilattice* are defined in the same way, with least upper bounds $x\vee y$. A *topological lattice* is a lattice with a
topology for which both maps $(x,y)\mapsto x\wedge y$ and $(x,y)\mapsto x\vee y$ are continuous.
:::

A meet-semilattice with the opposite order is a join-semilattice. So each statement on meet-semilattices has a dual for join-semilattices.

:::{prf:proposition} Constructions of topological lattices
:label: prop-topological-lattice-constructions

1. Let $L$ be a linearly ordered set with a topology for which the order is closed, for example a linearly ordered space. Then $L$ is a topological lattice.
1. A topological lattice with the opposite order is a topological lattice.
1. The product of a family of topological lattices, with the componentwise order, is a topological lattice. If $L$ is a topological lattice and $M$ is a subset of $L$ that contains $x\wedge y$ and $x\vee y$ for all $x,y\in M$, then the
   subspace $M$ is a topological lattice.
1. Let $S$ be a topological meet-semilattice, let $\mathcal{F}$ be a filter on a set $I$, and let $f,g\colon I\to S$ be maps that have limits $x$ and $y$ along $\mathcal{F}$. Then $i\mapsto f(i)\wedge g(i)$ has limit $x\wedge y$ along
   $\mathcal{F}$. If $f$ and $g$ are continuous maps from a topological space to $S$, then $f\wedge g$ is continuous.
1. Let $L$ be a topological lattice and $X$ a topological space. The set of the continuous maps $X\to L$, with the pointwise order and the topology of pointwise convergence, is a topological lattice.

:::

:::{prf:proof}
(1) The meet and the join are the minimum and the maximum of the two projections $L\times L\to L$. So they are continuous by {prf:ref}`prop-comparison-continuous-maps`(2). The order of a linearly ordered space is closed
({prf:ref}`prop-closed-order-constructions`(3)).

(2) The meet for the opposite order is the join for the given order, and conversely.

(3) Let $L=\prod_{i\in I}L_i$. The component with index $i$ of $x\wedge y$ is $x_i\wedge y_i$. So it depends continuously on $(x,y)\in L\times L$, and the meet is continuous ({prf:ref}`prop-product-continuity`(1)). The same proof works for the
join. The operations of $M$ are restrictions of those of $L$, and they have values in $M$.

(4) The map $i\mapsto(f(i),g(i))$ has limit $(x,y)$ along $\mathcal{F}$, and the meet is continuous at $(x,y)$. For the second claim we compose $z\mapsto(f(z),g(z))$ with the meet.

(5) By (4) and its dual, this set is a subset of $L^X$ that contains the pointwise meet and the pointwise join of any two of its elements. The topology of pointwise convergence is its topology as a subspace of $L^X$. So the claim follows from (3).
:::

:::{prf:proposition} Order and topology in a topological semilattice
:label: prop-topological-semilattice-order

Let $S$ be a topological meet-semilattice.

1. If $U\subseteq S$ is open, the upper set $\bigcup_{x\in U}[x,\to)$ is open.
1. The order of $S$ is closed if and only if $S$ is a Hausdorff space.

:::

:::{prf:proof}
(1) Let $z\in S$. If $x\in U$ and $x\le z$, then $z\wedge x=x\in U$. Conversely, if $x\in U$ and $z\wedge x\in U$, then $z$ belongs to $[z\wedge x,\to)$. So the set is the union of the sets $\{z\in S:z\wedge x\in U\}$ with $x\in U$, and these are open.

(2) If the order is closed, $S$ is a Hausdorff space by {prf:ref}`prop-closed-order-criteria`(3). Let $S$ be a Hausdorff space. Then the diagonal is closed in $S\times S$ ({prf:ref}`thm-hausdorff-criteria`). The set $\{(x,y):x\le y\}$ is its inverse image under the
continuous map $(x,y)\mapsto(x,x\wedge y)$, because $x\le y$ if and only if $x=x\wedge y$.
:::

:::{prf:proposition} The meet and the lower topology
:label: prop-lower-topology-meet

Every meet-semilattice is a topological meet-semilattice for its lower topology, and every join-semilattice is a topological join-semilattice for its upper topology.
:::

:::{prf:proof}
Let $S$ be a meet-semilattice with the lower topology and $a\in S$. Then $a\le x\wedge y$ if and only if $a\le x$ and $a\le y$. So the inverse image of $[a,\to)$ under the meet is $[a,\to)\times[a,\to)$, which is closed in $S\times S$. The complements of
the sets $[a,\to)$ generate the topology of $S$, so the meet is continuous. The second claim is the dual one.
:::

:::{prf:proposition} Directed sets in compact ordered spaces
:label: prop-compact-pospace-directed

Let $X$ be a compact space with a partial order for which the sets $[x,\to)$ and $(\leftarrow,x]$ are closed for all $x\in X$, for example a compact pospace. Every directed set $D\subseteq X$ has a supremum, and the net $(d)_{d\in D}$ converges to $\sup D$.
:::

:::{prf:proof}
In a pospace these sets are closed ({prf:ref}`prop-closed-order-criteria`(2)). The net has a cluster point ({prf:ref}`prop-compact-cluster-points`(1)). Let $x$ be a cluster point. If $d\in D$, then all $e\in D$ with $d\le e$ belong to the closed set
$[d,\to)$, so $x$ belongs to it. Hence $x$ is an upper bound of $D$. If $u$ is an upper bound of $D$, then $D$ is contained in the closed set $(\leftarrow,u]$, so $x\le u$. Hence $x=\sup D$. So the net has exactly one cluster point, and it converges to
this point ({prf:ref}`prop-compact-cluster-points`(2)).
:::

:::{prf:theorem} Compact topological semilattices
:label: thm-compact-semilattices

Let $S$ be a compact Hausdorff topological meet-semilattice.

1. Every directed set $D\subseteq S$ has a supremum, and the net $(d)_{d\in D}$ converges to it. Every nonempty subset of $S$ has an infimum.
1. If $x\in S$ and $D\subseteq S$ is directed, then $x\wedge\sup D=\sup\{x\wedge d:d\in D\}$.
1. If $S$ has a greatest element, then $S$ is a complete lattice. In particular every nonempty compact Hausdorff topological lattice is complete.

:::

:::{prf:proof}
By {prf:ref}`prop-topological-semilattice-order`(2) the space $S$ is a compact pospace.

(1) The first claim is {prf:ref}`prop-compact-pospace-directed`. Let $A\subseteq S$ be nonempty, and let $E$ be the set of the meets of the finite nonempty subsets of $A$. For $x,y\in E$ we have $x\wedge y\in E$. So $E$ is directed for the opposite
order, and it has an infimum by {prf:ref}`prop-compact-pospace-directed`. The sets $A$ and $E$ have the same lower bounds.

(2) The element $x\wedge\sup D$ is an upper bound of $\{x\wedge d:d\in D\}$. Let $u$ be an upper bound of this set. The net $(x\wedge d)_{d\in D}$ converges to $x\wedge\sup D$ by (1) and {prf:ref}`prop-topological-lattice-constructions`(4), and it lies in the
closed set $(\leftarrow,u]$. So $x\wedge\sup D\le u$.

(3) Let $1$ be the greatest element of $S$ and $A\subseteq S$. The set of the upper bounds of $A$ contains $1$. So it has an infimum by (1), and this is the supremum of $A$. A nonempty lattice $L$ is a directed set. So if $L$ is a compact Hausdorff topological
lattice, it has a supremum in $L$, which is the greatest element.
:::

:::{prf:example}
:label: ex-topological-lattices

1. The space $\mathbb{R}^n$ with the componentwise order is a topological lattice. The set of the continuous functions $X\to\mathbb{R}$ on a topological space $X$, with the pointwise order and the topology of pointwise convergence, is a topological lattice.
1. Let $S$ be a set. The lattice of the subsets of $S$, ordered by inclusion, is a compact Hausdorff topological lattice with the topology of the product $\{0,1\}^S$ of discrete spaces, by {prf:ref}`prop-topological-lattice-constructions`(1) and (3).
1. In {prf:ref}`prop-topological-semilattice-order`(2) the Hausdorff axiom is needed. By {prf:ref}`prop-lower-topology-meet` the real line is a topological meet-semilattice for its lower topology, whose open sets are $\emptyset$, $\mathbb{R}$, and the
   rays $(\leftarrow,a)$. The order is not closed, because this is not a Hausdorff topology.
1. Let $L$ be the partially ordered set with the elements $0$, $1$, $a$, and $b_n$ for $n\in\mathbb{N}$, where $0$ is the least element, $1$ is the greatest element, $b_m\le b_n$ if and only if $m\le n$, and $a$ is not comparable with any $b_n$. This is a complete
   lattice. The set $D=\{b_n:n\in\mathbb{N}\}$ is directed, and $a\wedge\sup D=a\wedge1=a$, but $a\wedge b_n=0$ for all $n$. So by {prf:ref}`thm-compact-semilattices`(2) there is no compact Hausdorff topology on $L$ for which the meet is continuous.

:::

% history

Compact topological semilattices and lattices have been studied since the 1950s by Wallace and by
the mathematicians who followed him, according to the notes in the book of Gierz, Hofmann, Keimel,
Lawson, Mislove, and Scott (Section III-1, p. 218 of {cite}`GierzEtAl2003`). This book is the
source of the statements above on topological semilattices. In a paper of 1973, Lawson included
the Hausdorff axiom in the definition. He showed there that the topology of a compact topological
lattice or semilattice is determined by its order: a semilattice has at most one topology for
which it is a compact Hausdorff topological semilattice (Corollary 16 of {cite}`Lawson1973`). The
complete lattices that satisfy the equation in {prf:ref}`thm-compact-semilattices`(2) are called
meet continuous in the book (Definition O-4.1 of {cite}`GierzEtAl2003`).

% formalisation-note

The definition, {prf:ref}`prop-topological-lattice-constructions`, and {prf:ref}`prop-lower-topology-meet` for complete lattices are formalised in Mathlib, in the files `Lattice.lean` and
`LowerUpperTopology.lean` of the folder `Topology/Order` (both by Christopher Hoskin). The statements on Hausdorff spaces and on compact spaces are not in Mathlib.
