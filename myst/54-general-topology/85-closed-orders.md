(sec-closed-orders)=
# Closed orders

A preorder on a topological space $X$ is closed if its graph is a closed subset of $X\times X$. This means that inequalities are
preserved by limits ({prf:ref}`prop-closed-order-criteria`). The order of a linearly ordered space is closed, and so are the inclusion of
subsets of a set $S$, as an order on $\{0,1\}^S$, and the componentwise order of a product
({prf:ref}`prop-closed-order-constructions`). A space with a closed partial order is a Hausdorff space. This page contains the
basic properties of closed orders, the sets on which one continuous map is less than another one
({prf:ref}`prop-comparison-continuous-maps`), and the relation between suprema and closures
({prf:ref}`prop-suprema-closure`).

A *preorder* is a reflexive and transitive relation $\le$, and a *partial order* is a preorder for which $x\le y$ and $y\le x$
imply $x=y$. For a preorder we use the notation $[a,\to)=\{x:a\le x\}$, $(\leftarrow,b]=\{x:x\le b\}$, and
$[a,b]=[a,\to)\cap(\leftarrow,b]$ of {prf:ref}`def-order-topology`.

:::{prf:definition} Closed preorder, pospace
:label: def-closed-order

Let $X$ be a topological space. A preorder $\le$ on $X$ is *closed* if the set $\{(x,y)\in X\times X:x\le y\}$ is closed in $X\times X$. A
*pospace*, or *partially ordered space*, is a topological space with a closed partial order.

Let $\le$ be a preorder on a set $X$. A set $A\subseteq X$ is an *upper set* if $x\in A$ and $x\le y$ imply $y\in A$, and a
*lower set* if $x\in A$ and $y\le x$ imply $y\in A$. The *opposite* preorder is the relation $\ge$.
:::

:::{prf:proposition} Criteria for closed preorders
:label: prop-closed-order-criteria

Let $X$ be a topological space with a preorder $\le$.

1. The following are equivalent:
   - (a) the preorder is closed;
   - (b) for all $x,y\in X$ with $x\not\le y$ there are neighbourhoods $V$ of $x$ and $W$ of $y$ such that $v\not\le w$ for all $v\in V$ and $w\in W$;
   - (c) for all $x,y\in X$ with $x\not\le y$ there are disjoint neighbourhoods $V$ of $x$ and $W$ of $y$ such that $V$ is an upper set and $W$ is a
      lower set;
   - (d) if $\mathcal{F}$ is a proper filter on a set $I$ and $f,g\colon I\to X$ are maps that have limits $x$ and $y$ along $\mathcal{F}$, and if
      $\{i\in I:f(i)\le g(i)\}\in\mathcal{F}$, then $x\le y$.
1. If the preorder is closed, the sets $[a,\to)$, $(\leftarrow,b]$, and $[a,b]$ are closed for all $a,b\in X$.
1. Every pospace is a Hausdorff space.

:::

:::{prf:proof}
Let $G=\{(x,y):x\le y\}$.

(1) Condition (b) says that every point of $(X\times X)\setminus G$ is an interior point of this set
({prf:ref}`prop-product-topology`), so (a) and (b) are equivalent. Suppose that (b) holds, let $x\not\le y$, and let $V$ and $W$ be as in (b).
Let $V'$ be the set of the points $z$ with $v\le z$ for some $v\in V$, and let $W'$ be the set of the points $z$ with $z\le w$ for some $w\in W$.
Then $V'\supseteq V$ is an upper set and $W'\supseteq W$ is a lower set. A point $z\in V'\cap W'$ would give $v\le z\le w$ with $v\in V$ and $w\in W$. So
$V'\cap W'=\emptyset$, and (c) holds. Conversely, let $V$ and $W$ be as in (c), $v\in V$, and $w\in W$. If $v\le w$, then $w\in V\cap W$, which is not
possible. So (b) holds.

Suppose that (a) holds, and let $\mathcal{F}$, $f$, $g$, $x$, and $y$ be as in (d). The map $(f,g)\colon I\to X\times X$ has limit $(x,y)$ along
$\mathcal{F}$, so $(x,y)$ is a limit of the proper filter $(f,g)_*(\mathcal{F})$. This filter contains $G$. So $(x,y)\in\overline{G}=G$
({prf:ref}`prop-closure-filters`). Suppose that (d) holds, and let $(x,y)\in\overline{G}$. There is a proper filter on $X\times X$ that
contains $G$ and converges to $(x,y)$ ({prf:ref}`prop-closure-filters`). The two projections $X\times X\to X$ have limits $x$ and
$y$ along this filter, so $x\le y$. So $G$ is closed.

(2) The set $[a,\to)$ is the inverse image of $G$ under the continuous map $x\mapsto(a,x)$, and $(\leftarrow,b]$ is the inverse image of $G$ under
$x\mapsto(x,b)$.

(3) For a partial order the diagonal of $X\times X$ is the intersection of the closed sets $G$ and $\{(x,y):(y,x)\in G\}$. So $X$ is a Hausdorff space
by {prf:ref}`thm-hausdorff-criteria`.
:::

:::{prf:proposition} Examples of closed preorders
:label: prop-closed-order-constructions

1. If $\le$ is a closed preorder on $X$, then the opposite preorder is closed. If $f\colon Y\to X$ is a continuous map, the relation
   $f(y)\le f(y')$ is a closed preorder on $Y$. In particular the restriction of $\le$ to a subspace of $X$ is closed.
1. Let $(X_i)_{i\in I}$ be a family of topological spaces with closed preorders. Then the preorder on $\prod_{i\in I}X_i$ for which $x\le y$ if and
   only if $x_i\le y_i$ for all $i\in I$ is closed.
1. Let $X$ be a topological space with a linear order. The order is closed if and only if the topology of $X$ is finer than the order topology. In
   particular the order of a linearly ordered space is closed.

:::

:::{prf:proof}
(1) The graph of the opposite preorder is the inverse image of the graph of $\le$ under the homeomorphism $(x,y)\mapsto(y,x)$. The graph of the
relation $f(y)\le f(y')$ is the inverse image of the graph of $\le$ under the continuous map $(y,y')\mapsto(f(y),f(y'))$.

(2) The graph is the intersection over $i\in I$ of the inverse images of the graphs of the preorders of the spaces $X_i$ under the continuous maps
$(x,y)\mapsto(x_i,y_i)$.

(3) If the order is closed, the rays $(a,\to)=X\setminus(\leftarrow,a]$ and $(\leftarrow,a)=X\setminus[a,\to)$ are open by
{prf:ref}`prop-closed-order-criteria`(2). So the topology is finer than the order topology. Conversely, let the topology be finer than the order
topology, and let $x\not\le y$. Then $y<x$, and by {prf:ref}`prop-order-topology-separation`(1) there are open sets $V\ni x$ and $W\ni y$ with
$w<v$ for all $v\in V$ and $w\in W$. So the order is closed by {prf:ref}`prop-closed-order-criteria`(1).
:::

:::{prf:proposition} Inequalities between continuous maps
:label: prop-comparison-continuous-maps

Let $X$ be a topological space, $Y$ a topological space with a closed preorder, and let $f,g\colon X\to Y$ be continuous maps.

1. The set $\{x\in X:f(x)\le g(x)\}$ is closed. If $f(x)\le g(x)$ for all points $x$ of a dense subset of $X$, then $f(x)\le g(x)$ for all $x\in X$.
1. If the preorder of $Y$ is a linear order, then the set $\{x\in X:f(x)<g(x)\}$ is open, and the maps $x\mapsto\max(f(x),g(x))$ and
   $x\mapsto\min(f(x),g(x))$ are continuous.
1. Let $Z$ be a set with a preorder. The set of the maps $h\colon Z\to Y$ for which $z\le z'$ implies $h(z)\le h(z')$ is closed in the product space $Y^Z$.

:::

:::{prf:proof}
(1) The set is the inverse image of the closed set $\{(y,z):y\le z\}$ under the continuous map $x\mapsto(f(x),g(x))$. A closed set that contains a
dense set is the whole space.

(2) The set is the complement of $\{x:g(x)\le f(x)\}$. The map $\max(f,g)$ is equal to $g$ on the closed set $\{x:f(x)\le g(x)\}$ and equal to $f$ on
the closed set $\{x:g(x)\le f(x)\}$. These two sets cover $X$. So $\max(f,g)$ is continuous ({prf:ref}`prop-pasting`(2)). The proof for
$\min(f,g)$ is the same.

(3) For $z\le z'$ in $Z$ the set $\{h\in Y^Z:h(z)\le h(z')\}$ is closed by (1), because the projections $h\mapsto h(z)$ and $h\mapsto h(z')$ are
continuous. The set in (3) is the intersection of these sets.
:::

In a partially ordered set, a *supremum* of a set $A$ is a least upper bound of $A$, that is, an upper bound $s$ of $A$ with $s\le u$ for every upper
bound $u$ of $A$. It is unique if it exists, and it is denoted by $\sup A$. An *infimum* $\inf A$ is a greatest lower bound of $A$.

:::{prf:proposition} Suprema and closures
:label: prop-suprema-closure

1. Let $X$ be a pospace and $A\subseteq X$. The sets $A$ and $\overline{A}$ have the same upper bounds, and so one of them has a supremum if and only
   if the other one does, and the suprema are equal. An upper bound of $A$ that belongs to $\overline{A}$ is the supremum of $A$.
1. Let $X$ be a linearly ordered space and let $A\subseteq X$ be a nonempty set that has a supremum $s$. Then $s\in\overline{A}$. In particular
   $s\in A$ if $A$ is closed.
1. If moreover $X$ is first countable, there is a sequence $x_1\le x_2\le\cdots$ in $A$ that converges to $s$. If $s\notin A$, it can be chosen strictly
   increasing.

The same holds for lower bounds, infima, and decreasing sequences.
:::

:::{prf:proof}
(1) If $u$ is an upper bound of $A$, then $A$ is contained in the closed set $(\leftarrow,u]$ ({prf:ref}`prop-closed-order-criteria`(2)), and so is
$\overline{A}$. Let $s\in\overline{A}$ be an upper bound of $A$. Every upper bound $u$ of $A$ is an upper bound of $\overline{A}$, so $s\le u$.

(2) We may assume that $s\notin A$. Let $V$ be a neighbourhood of $s$. Since $A$ is not empty, $s$ is not the least element of $X$. So there is $a<s$
with $(a,s]\subseteq V$ ({prf:ref}`prop-order-topology-base`(2)). The point $a$ is not an upper bound of $A$, so there is $x\in A$ with $a<x\le s$, and
$V$ meets $A$.

(3) If $s\in A$, take $x_n=s$ for all $n$. Let $s\notin A$, and let $(V_n)_{n\ge1}$ be a fundamental system of neighbourhoods of $s$. By the proof
of (2) there are points $a_n<s$ with $(a_n,s]\subseteq V_n$. We choose $x_n\in A$ recursively with $x_n>a_1,\dots,a_n$ and $x_n>x_{n-1}$. This is
possible, because the greatest of these finitely many points is less than $s$ and so it is not an upper bound of $A$. Then $x_m\in V_n$ for all
$m\ge n$.

The last claim follows by passing to the opposite order.
:::

:::{prf:example}
:label: ex-closed-orders

1. The equality relation on a topological space $X$ is a partial order. It is closed if and only if $X$ is a Hausdorff space
   ({prf:ref}`thm-hausdorff-criteria`). So the topological spaces with a closed partial order include all Hausdorff spaces.
1. Let $S$ be a set. The set of all subsets of $S$, identified with $\{0,1\}^S$ and ordered by inclusion, is a compact pospace by
   {prf:ref}`prop-closed-order-constructions`(2). The set of the filters on a set $T$ is closed in the space of the subsets of $\mathcal{P}(T)$, and so
   it is a compact pospace.
1. The specialisation preorder of a $T_0$ space $X$ is a partial order. It is closed only if it is the equality relation. Indeed, if it is closed, $X$ is
   a Hausdorff space, and in a Hausdorff space $x\in\overline{\{y\}}$ implies $x=y$.

:::

% history

Nachbin studied topological spaces with a closed preorder in three notes of 1948, and in a thesis
of 1950 that was published in English in 1965 {cite:p}`Nachbin1965`. He generalised the theorems
on normal spaces and on compact Hausdorff spaces to them. The theorems for spaces without an order
are the case in which the order is the equality relation. The name pospace is used in the book of
Gierz, Hofmann, Keimel, Lawson, Mislove, and Scott (Section VI-1 of {cite}`GierzEtAl2003`).

The page follows Nachbin (Chapter I, §1 of {cite}`Nachbin1965`). Munkres has
{prf:ref}`prop-comparison-continuous-maps` for maps into linearly ordered spaces (Section 18,
Exercise 8 of {cite}`Munkres2000`). That the supremum of a set of real numbers belongs to its
closure is a theorem in Rudin's book (Theorem 2.28 of {cite}`Rudin1976`).

% formalisation-note

The statements are formalised in Mathlib, in the files `OrderClosed.lean`, `Basic.lean`, and `IsLUB.lean` of the folder
`Topology/Order` (all by Johannes Hölzl, Mario Carneiro, and Yury Kudryashov). A topology for which a preorder is closed is called an
order-closed topology there.
