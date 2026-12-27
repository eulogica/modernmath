(sec-scott-lawson-topologies)=
# Scott and Lawson topologies

A subset of a partially ordered set is open in the Scott topology if it is an upper set and if it meets every directed set whose supremum it contains. The continuous maps for
these topologies are the maps that preserve the suprema of directed sets ({prf:ref}`thm-scott-continuous`). The Scott topology of a partially ordered set with two distinct comparable
points is not a Hausdorff topology. Together with the lower topology it generates the finer Lawson topology, for which every complete lattice is a compact $T_1$ space
({prf:ref}`thm-lawson-compact`). On a complete linearly ordered set the Scott topology is the upper topology, and the Lawson topology is the order topology
({prf:ref}`prop-scott-topology-special` and {prf:ref}`prop-lawson-topology`).

We write $[x,\to)=\{y:x\le y\}$ and $(\leftarrow,x]=\{y:y\le x\}$. Upper sets and lower sets are defined on [](#sec-closed-orders), and the upper set topology, the upper
topology, and the lower topology on [](#sec-topologies-preordered-sets). The supremum of a set $D$ is denoted by $\sup D$, if it exists.

:::{prf:definition} Directed set, Scott open set, Scott-continuous map
:label: def-scott-topology

Let $P$ be a partially ordered set. A set $D\subseteq P$ is *directed* if it is nonempty and for all $x,y\in D$ there is $z\in D$ with $x\le z$ and $y\le z$. A set
$A\subseteq P$ is *closed under directed suprema* if $\sup D\in A$ for every directed set $D\subseteq A$ that has a supremum in $P$.

A set $U\subseteq P$ is *Scott open* if it is an upper set and if $D\cap U\neq\emptyset$ for every directed set $D\subseteq P$ that has a supremum in $P$ with $\sup D\in U$. The
Scott open sets are the open sets of a topology on $P$, the *Scott topology*. Indeed, unions of Scott open sets are Scott open. Let $U$ and $V$ be Scott open, and let $D$ be a directed set with $\sup D\in U\cap V$. There
are $x\in D\cap U$ and $y\in D\cap V$, and there is $z\in D$ with $x\le z$ and $y\le z$. Since $U$ and $V$ are upper sets, $z\in U\cap V$. So $U\cap V$ is Scott open.

A map $f\colon P\to Q$ between partially ordered sets is *Scott-continuous* if, for every directed set $D\subseteq P$ that has a supremum in $P$, the point $f(\sup D)$ is the
supremum of $f(D)$ in $Q$.
:::

:::{prf:proposition} Scott topology
:label: prop-scott-topology

Let $P$ be a partially ordered set.

1. The closed sets of the Scott topology are the lower sets that are closed under directed suprema.
1. In the Scott topology $\overline{\{x\}}=(\leftarrow,x]$ for every $x\in P$. The Scott topology is a $T_0$ topology that is finer than the upper topology and coarser than the upper
   set topology, and the upper sets are the intersections of Scott open sets.
1. Let $D\subseteq P$ be a directed set with supremum $s$. The net $(d)_{d\in D}$ converges to $y\in P$ in the Scott topology if and only if $y\le s$.

:::

:::{prf:proof}
(1) Let $U\subseteq P$. The set $U$ is an upper set if and only if $P\setminus U$ is a lower set. The second condition in the definition says that no directed set contained in $P\setminus U$ has a supremum in $U$, that is, $P\setminus U$ is closed under directed
suprema.

(2) The set $(\leftarrow,x]$ is a lower set, and it is closed under directed suprema, because $x$ is an upper bound of each of its subsets. So it is closed. A closed set that contains $x$ is a
lower set, so it contains $(\leftarrow,x]$. The other claims follow from {prf:ref}`prop-topologies-given-specialisation`.

(3) Let $y\le s$, and let $U$ be a Scott open set that contains $y$. Then $s\in U$, so there is $d\in D\cap U$, and all $e\in D$ with $e\ge d$ belong to $U$. Conversely, let $y\not\le s$. The
set $P\setminus(\leftarrow,s]$ is Scott open by (2) and contains $y$, but it contains no element of $D$. So the net does not converge to $y$.
:::

:::{prf:theorem} Continuous maps for the Scott topology
:label: thm-scott-continuous

Let $P$ and $Q$ be partially ordered sets. A map $f\colon P\to Q$ is continuous for the Scott topologies of $P$ and $Q$ if and only if it is Scott-continuous. Such a map is
order-preserving.
:::

:::{prf:proof}
Let $f$ be continuous. Continuous maps preserve specialisation ({prf:ref}`prop-specialisation-maps`(1)), so $f$ is order-preserving by {prf:ref}`prop-scott-topology`(2)
and {prf:ref}`prop-topologies-given-specialisation`. Let $D\subseteq P$ be a directed set with supremum $s$. Then $f(s)$ is an upper bound of $f(D)$. Let $t$ be an upper bound of $f(D)$. The set
$(\leftarrow,t]$ is closed in $Q$, so $f^{-1}((\leftarrow,t])$ is closed in $P$. It contains $D$, so it contains $s$ by {prf:ref}`prop-scott-topology`(1). Hence $f(s)\le t$, and $f(s)$ is the supremum of $f(D)$.

Let $f$ be Scott-continuous. If $x\le y$, then $\{x,y\}$ is a directed set with supremum $y$, so $f(y)$ is the supremum of $\{f(x),f(y)\}$, and $f(x)\le f(y)$. So $f$ is order-preserving.
Let $A\subseteq Q$ be closed. Then $f^{-1}(A)$ is a lower set. Let $D\subseteq f^{-1}(A)$ be a directed set with supremum $s$. The set $f(D)\subseteq A$ is directed, because $f$ is
order-preserving, and $f(s)$ is its supremum. So $f(s)\in A$, and $f^{-1}(A)$ is closed under directed suprema. By {prf:ref}`prop-scott-topology`(1) it is closed.
:::

:::{prf:corollary} Scott open sets and maps to a two-point set
:label: cor-scott-open-characteristic

A subset $U$ of a partially ordered set $P$ is Scott open if and only if the map $P\to\{0,1\}$ with the value $1$ on $U$ and the value $0$ on $P\setminus U$ is Scott-continuous, where $0<1$.
:::

:::{prf:proof}
The Scott open subsets of $\{0,1\}$ are $\emptyset$, $\{1\}$, and $\{0,1\}$. So the map is continuous for the Scott topologies if and only if $U$ is Scott open. Now apply
{prf:ref}`thm-scott-continuous`.
:::

:::{prf:proposition} Finite sets and complete linearly ordered sets
:label: prop-scott-topology-special

Let $P$ be a partially ordered set.

1. If every directed subset of $P$ has a greatest element, for example if $P$ is finite, then the Scott topology of $P$ is the upper set topology.
1. If $P$ is a complete linearly ordered set, then the Scott topology of $P$ is the upper topology. Its open sets are $P$ and the rays $(a,\to)=\{x\in P:x>a\}$ with $a\in P$.

:::

:::{prf:proof}
(1) The greatest element of a directed set $D$ is $\sup D$, and it belongs to $D$. So every upper set is Scott open.

(2) Let $U\neq P$ be Scott open. The set $P\setminus U$ is nonempty and linearly ordered, so it is directed. By {prf:ref}`prop-scott-topology`(1) it is a lower set that contains its
supremum $a$. So $P\setminus U=(\leftarrow,a]$ and $U=(a,\to)$. Conversely, $P$ and the rays are open in the upper topology, which is coarser than the Scott topology
({prf:ref}`prop-scott-topology`(2)).
:::

:::{prf:definition} Scott–Hausdorff topology, Lawson topology
:label: def-lawson-topology

Let $P$ be a partially ordered set.

1. The *Scott–Hausdorff topology* of $P$ is the topology whose open sets are the sets $A\subseteq P$ with the following property: for every directed set $D\subseteq P$ that has a supremum in $P$
   with $\sup D\in A$ there is $d\in D$ such that $e\in A$ for all $e\in D$ with $d\le e$. These sets are the open sets of a topology. Indeed, unions of sets with this property have it. Let $A$ and $B$ have the property, let $D$ be a directed set with $\sup D\in A\cap B$, and let $d$ and $d'$ be elements of $D$ as in the property for $A$ and for $B$.
   An element $d''\in D$ with $d\le d''$ and $d'\le d''$ is as in the property for $A\cap B$.
1. The *Lawson topology* of $P$ is the coarsest topology that is finer than the Scott topology and the lower topology of $P$.

:::

:::{prf:proposition} Scott–Hausdorff topology
:label: prop-scott-hausdorff-topology

Let $P$ be a partially ordered set.

1. The closed sets of the Scott–Hausdorff topology are the sets that are closed under directed suprema.
1. In the Scott–Hausdorff topology all lower sets are open and all upper sets are closed. An upper set is open if and only if it is Scott open.
1. The Scott–Hausdorff topology is finer than the Lawson topology.
1. If $P$ is linearly ordered, the closure of a set $A\subseteq P$ in the Scott–Hausdorff topology is the set of the suprema of the nonempty subsets of $A$ that have a supremum in $P$.

:::

:::{prf:proof}
(1) Let $A$ be a closed set, and let $D\subseteq A$ be a directed set with a supremum. No $d\in D$ belongs to $P\setminus A$, so $\sup D\in A$. Conversely, let $A$ be closed under directed
suprema, and let $D$ be a directed set with $\sup D\notin A$. Suppose that for every $d\in D$ there is $e\in D\cap A$ with $d\le e$. Then $D\cap A$ is directed and has the same upper bounds as
$D$. So $\sup D=\sup(D\cap A)\in A$, a contradiction.

(2) If $A$ is a lower set and $\sup D\in A$, then $D\subseteq A$. So lower sets are open, and upper sets are closed. If $A$ is an upper set, then $e\in A$ for all $e\in D$ with $d\le e$ if and
only if $d\in A$. So $A$ is open if and only if it is Scott open.

(3) By (2) the Scott open sets are open in the Scott–Hausdorff topology, and so are the lower sets $P\setminus[a,\to)$, which generate the lower topology.

(4) Every nonempty subset of $P$ is directed. So by (1) the closure of $A$ contains the set $B$ of these suprema. We have $A\subseteq B$, because $x=\sup\{x\}$. Let $D\subseteq B$ be a directed set with supremum
$s$. For $d\in D$ let $E_d\subseteq A$ be a nonempty set with $\sup E_d=d$. The upper bounds of $\bigcup_{d\in D}E_d$ are the upper bounds of $D$, so its supremum is $s$, and $s\in B$. By (1) the
set $B$ is closed.
:::

:::{prf:proposition} Lawson topology
:label: prop-lawson-topology

Let $P$ be a partially ordered set.

1. The sets $U\setminus\bigcup_{a\in F}[a,\to)$, where $U\subseteq P$ is Scott open and $F\subseteq P$ is finite, form a base of the Lawson topology.
1. An upper set is open in the Lawson topology if and only if it is Scott open. A lower set is closed in the Lawson topology if and only if it is closed under directed suprema.
1. The sets $[x,\to)$ and $(\leftarrow,x]$ with $x\in P$ are closed in the Lawson topology. In particular the Lawson topology is a $T_1$ topology.
1. If $P$ is a complete linearly ordered set, then the Lawson topology of $P$ is the order topology.

:::

:::{prf:proof}
(1) The Lawson topology is generated by the Scott open sets and the sets $P\setminus[a,\to)$. Finite intersections of Scott open sets are Scott open, so the sets in (1) are the finite intersections of these sets.

(2) Let $U$ be an upper set that is open in the Lawson topology. By {prf:ref}`prop-scott-hausdorff-topology`(3) and (2) it is open in the Scott–Hausdorff topology, and so it is Scott open. The converse is
clear. By taking complements, a lower set is closed in the Lawson topology if and only if it is closed in the Scott topology. By {prf:ref}`prop-scott-topology`(1) this means that it is closed under directed
suprema.

(3) The set $[x,\to)$ is closed in the lower topology, and $(\leftarrow,x]$ is closed in the Scott topology. Their intersection is $\{x\}$, because $P$ is partially ordered.

(4) The Scott topology is the upper topology ({prf:ref}`prop-scott-topology-special`(2)). So the claim is {prf:ref}`prop-upper-topology-linear-orders`(4).
:::

:::{prf:theorem} Compactness of the Lawson topology
:label: thm-lawson-compact

Every complete lattice is a compact $T_1$ space in its Lawson topology.
:::

:::{prf:proof}
Let $L$ be a complete lattice. Its Lawson topology is a $T_1$ topology by {prf:ref}`prop-lawson-topology`(3). The Scott open sets and the sets $L\setminus[a,\to)$ form a subbase of it. By Alexander's subbase
theorem ({prf:ref}`thm-alexander-subbase`) it is enough to consider a cover of $L$ that consists of Scott open sets $U_j$ with $j\in J$ and sets $L\setminus[a_k,\to)$ with $k\in K$. Let $s=\bigvee_{k\in K}a_k$. Then $s\ge a_k$
for all $k$, so there is $j\in J$ with $s\in U_j$. The set of the elements $\bigvee_{k\in E}a_k$ with $E\subseteq K$ finite is directed, and its supremum is $s$. So there is a finite set $E\subseteq K$ with
$\bigvee_{k\in E}a_k\in U_j$. Let $x\in L$. If $x\ge a_k$ for all $k\in E$, then $x\ge\bigvee_{k\in E}a_k$, so $x\in U_j$. Otherwise $x\in L\setminus[a_k,\to)$ for some $k\in E$. Hence $U_j$ and the sets $L\setminus[a_k,\to)$ with
$k\in E$ cover $L$.
:::

:::{prf:example}
:label: ex-scott-lawson

1. Let $(C_i)_{i\in I}$ be a family of complete linearly ordered sets, and let $L=\prod_{i\in I}C_i$ with the componentwise order. This is a complete lattice, and its suprema are computed componentwise. Its Lawson
   topology is the product of the order topologies of the sets $C_i$. Indeed, let $i\in I$ and $c\in C_i$. The set $\{x\in L:x_i>c\}$ is Scott open. The set $\{x\in L:x_i<c\}$ is $L\setminus[a,\to)$ for the
   point $a$ with $a_i=c$ and $a_j=\min C_j$ for $j\neq i$. So the Lawson topology is finer than the product topology, which is a Hausdorff topology. Since the Lawson topology is compact, they are equal ({prf:ref}`thm-compact-to-hausdorff`(3)).
1. In particular the Lawson topology of $[0,1]^n$ is the usual topology, and the Lawson topology of the set $\mathcal{P}(S)=\{0,1\}^S$ of the subsets of a set $S$, ordered by inclusion, is the product topology. A set $\mathcal{U}\subseteq\mathcal{P}(S)$
   is Scott open if and only if, for all $A\subseteq S$, $A\in\mathcal{U}$ if and only if some finite subset of $A$ belongs to $\mathcal{U}$. This holds because $A$ is the supremum of the directed set of its finite subsets.
1. Let $f\colon\mathbb{R}\to\mathbb{R}$ be the function with $f(x)=0$ for $x\le0$ and $f(x)=1$ for $x>0$. It is Scott-continuous, but it is not continuous for the usual topology. The function with the value $0$ for $x<0$ and the
   value $1$ for $x\ge0$ is order-preserving, but it is not Scott-continuous, because the supremum of its values at the negative numbers is $0$.
1. The Scott open subsets of $\mathbb{R}$ are $\emptyset$, $\mathbb{R}$, and the rays $(a,\to)$. So the Lawson topology of $\mathbb{R}$ is the usual topology. A set $A\subseteq\mathbb{R}$ is open in the Scott–Hausdorff topology
   if and only if for every $x\in A$ there is $a<x$ with $(a,x]\subseteq A$. This topology is strictly finer than the usual one, and $x\mapsto-x$ is a homeomorphism of the Sorgenfrey line onto $\mathbb{R}$ with this
   topology ({prf:ref}`ex-metrizable-spaces`).

:::

% history

Scott introduced the topology that bears his name in his paper on continuous lattices, for all
partially ordered sets. He called it the induced topology (Section 2 of {cite}`Scott1972`).
{prf:ref}`thm-scott-continuous` is there for complete lattices (Proposition 2.5 of
{cite}`Scott1972`). Day and Kelly had defined this topology in 1970 on the lattice of the open
sets of a topological space $Z$, in order to describe the spaces $Z$ for which the product of every
quotient map with the identity map of $Z$ is a quotient map (p. 554 of {cite}`DayKelly1970`). This
is pointed out in the notes in the book of Gierz, Hofmann, Keimel, Lawson, Mislove, and Scott,
according to which Isbell was the first to use the name Scott topology, in 1975 (Section II-1, p.
155 of {cite}`GierzEtAl2003`). The statements above on partially ordered sets are as in Goubault-Larrecq's book (Propositions 4.2.18 and 4.3.5 of
{cite}`GoubaultLarrecq2013`); the book of Gierz and his co-authors states them for sets in which every directed subset has a supremum.

The topology of a compact Hausdorff topological lattice is determined by the order, as Lawson
proved in 1973 (Theorem 10 of {cite}`Lawson1973`). The definition of the Lawson topology evolved
from 1976 on in a seminar on continuity in semilattices, and the name was chosen at a workshop in
1977. A topology that Fell considered in 1961 {cite:p}`Fell1962` is an example of a Lawson
topology, on the lattice of the open sets of a locally compact space.
{prf:ref}`thm-lawson-compact` was first published by Hofmann and Mislove in 1977, with a proof by
Scott. All this is reported in the same book (Section III-1, pp. 218–219 of
{cite}`GierzEtAl2003`), from which the proof above is taken. We did not find the theorem in the
paper of Hofmann and Mislove that the book cites, which is about kernel operators on continuous
lattices. The paper recalls that every continuous lattice has a unique compact topology that makes
it a Lawson semilattice (p. 175 of {cite}`HofmannMislove1977`). The book also shows that the Lawson
topology of a continuous lattice is a Hausdorff topology (Corollary III-1.11 of
{cite}`GierzEtAl2003`). The sets of {prf:ref}`def-lawson-topology`(1) are called there the sets
with property (S).

% formalisation-note

The statements are formalised in Mathlib, in the files `ScottTopology.lean` and `LawsonTopology.lean` of the folder `Topology/Order` (both by Christopher Hoskin), for preordered sets. Mathlib defines the Scott and the
Scott–Hausdorff topology relative to a set of directed sets; here this is the set of all of them. {prf:ref}`thm-lawson-compact` is not in Mathlib.
