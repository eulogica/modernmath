(sec-path-connected-spaces)=
# Path-connected spaces

A path is a continuous map from $[0,1]$ ({prf:ref}`def-path`), and a space is path-connected if any two of its points are joined by a path
({prf:ref}`def-path-connected-space`). Path-connected spaces are connected ({prf:ref}`prop-path-connected-spaces`), but the converse is not
true ({prf:ref}`ex-sine-curve`). It is true for spaces in which every point has arbitrarily small path-connected neighbourhoods
({prf:ref}`thm-locally-path-connected-components`). The spaces whose topology is determined by their paths are the delta-generated spaces
({prf:ref}`def-delta-generated-space`); they are locally path-connected and sequential ({prf:ref}`thm-delta-generated-spaces`). In a
Hausdorff space the image of a path between two different points contains an arc between them ({prf:ref}`def-arc` and
{prf:ref}`thm-arc-theorem`), so that path-connected Hausdorff spaces are arcwise connected ({prf:ref}`cor-arcwise-connected`). This is not
true for all path-connected spaces in which every point is closed ({prf:ref}`ex-arcs-line-two-origins`).

Path-connected spaces are not empty, like connected spaces ({prf:ref}`def-connected-space`).
Another name is *pathwise connected*, and with some definitions the empty space has this
property. Homotopies of paths are treated on [](#sec-fundamental-groupoid).

:::{prf:definition} Path
:label: def-path

Let $X$ be a topological space and $x,y\in X$. A *path from $x$ to $y$* is a continuous map $\gamma\colon[0,1]\to X$ with $\gamma(0)=x$ and $\gamma(1)=y$. If
there is such a path, $x$ is *joined* to $y$. If moreover $\gamma([0,1])\subseteq S$ for a set $S\subseteq X$, then $x$ is joined to $y$ *in $S$*. The *reverse* of a path $\gamma$ from $x$ to $y$ is the map $t\mapsto\gamma(1-t)$. The *concatenation* of $\gamma$ with a
path $\delta$ from $y$ to $z$ is the map $\gamma\cdot\delta$ with $(\gamma\cdot\delta)(t)=\gamma(2t)$ for $0\le t\le\frac12$ and
$(\gamma\cdot\delta)(t)=\delta(2t-1)$ for $\frac12\le t\le1$.
:::

:::{prf:proposition} Operations on paths
:label: prop-paths

Let $X$ be a topological space, $S\subseteq X$, and $x,y,z\in S$.

1. Constant maps, reverses of paths, and concatenations of paths are paths. So the relation “$x$ is joined to $y$ in $S$” is an equivalence
   relation on $S$.
1. If $f\colon X\to Y$ is a continuous map to a topological space and $\gamma$ is a path from $x$ to $y$, then $f\circ\gamma$ is a path from
   $f(x)$ to $f(y)$.
1. If $x$ specialises to $y$, then $x$ is joined to $y$ in $S$.
:::

:::{prf:proof}
(1) For constant maps and reverses this is clear. The concatenation $\gamma\cdot\delta$ is well defined, because $\gamma(1)=y=\delta(0)$, and it is continuous on the closed sets
$[0,\frac12]$ and $[\frac12,1]$, so it is continuous ({prf:ref}`prop-pasting`). If the paths lie in $S$, so do their reverses and concatenations.

(2) Composites of continuous maps are continuous ({prf:ref}`prop-continuous-composition`).

(3) Let $\gamma(t)=x$ for $0\le t<1$ and $\gamma(1)=y$. Every open set that contains $y$ contains $x$. So the inverse image of an open set under $\gamma$ is $\emptyset$, $[0,1)$, or
$[0,1]$, and $\gamma$ is continuous.
:::

:::{prf:definition} Path-connected space, path component
:label: def-path-connected-space

A topological space is *path-connected* if it is not empty and any two of its points are joined by a path. A subset $S$ of a topological space $X$ is
*path-connected* if it is so as a subspace, that is, if $S$ is not empty and any two points of $S$ are joined in $S$. The *path component* $P(x)$ of a point $x\in X$ is the
set of the points of $X$ to which $x$ is joined. The path components of a subset of $X$ are those of the subspace.
:::

:::{prf:proposition} Path components
:label: prop-path-components

Let $X$ be a topological space.

1. For $x\in X$ the set $P(x)$ is path-connected and contains every path-connected set that contains $x$. The path components of $X$ form a
   partition of $X$.
1. For every $x\in X$ we have $P(x)\subseteq C(x)$. Every connected component of $X$ is a union of path components.
1. If $f\colon X\to Y$ is a continuous map to a topological space $Y$, then $f(P(x))\subseteq P(f(x))$ for every $x\in X$.
1. The path component of a point $(x_i)_{i\in I}$ of a product $\prod_{i\in I}X_i$ of topological spaces is $\prod_{i\in I}P(x_i)$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-paths`(1), for $S=X$, the path components are the classes of an equivalence relation. If $\gamma$ is a path from $x$ to $y$, every point $\gamma(s)$ is joined to $x$, by the path
$t\mapsto\gamma(s-st)$. So $\gamma$ is a path in $P(x)$, and any two points of $P(x)$ are joined in $P(x)$. If $S$ is path-connected and $x\in S$, then $S\subseteq P(x)$ by definition.

(2) If $\gamma$ is a path from $x$ to $y$, the set $\gamma([0,1])$ is connected ({prf:ref}`thm-connected-subsets-line` and {prf:ref}`thm-connected-image`) and contains $x$ and $y$, so $y\in C(x)$
({prf:ref}`prop-connected-components`(1)). If $y\in C(x)$, then $P(y)\subseteq C(y)=C(x)$.

(3) This follows from {prf:ref}`prop-paths`(2).

(4) By {prf:ref}`prop-product-continuity` the paths from $(x_i)_{i\in I}$ to $(y_i)_{i\in I}$ are the maps $t\mapsto(\gamma_i(t))_{i\in I}$ where $\gamma_i$ is a path from $x_i$ to $y_i$ for every $i$.
:::

:::{prf:proposition} Path-connected spaces
:label: prop-path-connected-spaces

Let $X$ and $Y$ be topological spaces and $S\subseteq X$.

1. If $S$ is path-connected, $S$ is connected.
1. If $S$ is path-connected and $f\colon X\to Y$ is continuous, or only continuous on $S$, then $f(S)$ is path-connected. In particular
   quotient spaces of path-connected spaces are path-connected.
1. If $S$ and $T\subseteq X$ are path-connected and $S\cap T$ is not empty, $S\cup T$ is path-connected.
1. A product of nonempty topological spaces is path-connected if and only if every factor is path-connected.
1. If $S$ is path-connected and $x_0,\dots,x_n\in S$, there is a path $\gamma$ from $x_0$ to $x_n$ in $S$ with $x_i\in\gamma([0,1])$ for
   every $i$.
:::

:::{prf:proof}
We may assume that $X=S$ in (1), (2), and (5). (1) Here $X=P(x)\subseteq C(x)$ for every $x\in X$ ({prf:ref}`prop-path-components`), so $X$ is connected
({prf:ref}`prop-connected-components`(3)).

(2) This follows from {prf:ref}`prop-paths`(2).

(3) Let $x\in S\cap T$. Every point of $S\cup T$ is joined to $x$ in $S$ or in $T$, so the assertion follows from {prf:ref}`prop-paths`(1).

(4) If the factors are path-connected, the product is $P(x)$ for each of its points $x$ ({prf:ref}`prop-path-components`(4)). The converse follows from (2), because the projections are continuous and, since the
product is not empty, surjective.

(5) Let $\gamma_i$ be a path from $x_{i-1}$ to $x_i$ for $1\le i\le n$. The path $(\cdots(\gamma_1\cdot\gamma_2)\cdots)\cdot\gamma_n$ has the required property. For $n=0$ take the constant path.
:::

:::{prf:example} The topologist's sine curve
:label: ex-sine-curve

Let $T=\{(t,\sin(1/t)):0<t\le1\}\subseteq\mathbb{R}^2$ and $X=\overline{T}=T\cup(\{0\}\times[-1,1])$. The set $T$ is the image of $(0,1]$ under a continuous map, so it is path-connected, and its closure $X$ is a connected compact
space ({prf:ref}`prop-connected-closure`). It is not path-connected: suppose that $\gamma=(\gamma_1,\gamma_2)$ is a path in $X$ from $(0,0)$ to $(1,\sin1)$, and let $s$ be the
greatest number in $[0,1]$ with $\gamma_1(s)=0$. For every $r\in(s,1]$ the set $\gamma_1([s,r])$ is an interval that contains $0$ and a positive number, so it contains numbers $t>0$ with $\sin(1/t)=1$ and with
$\sin(1/t)=-1$. So $\gamma_2$ takes the values $1$ and $-1$ on $[s,r]$ for every $r$, and it is not continuous at $s$, a contradiction. In particular the closure of a path-connected set need not be path-connected.
:::

:::{prf:definition} Locally path-connected space
:label: def-locally-path-connected-space

A topological space $X$ is *locally path-connected* if for every $x\in X$ every neighbourhood of $x$ contains a path-connected neighbourhood of $x$.
:::

:::{prf:proposition} Criteria for local path-connectedness
:label: prop-locally-path-connected-criteria

For a topological space $X$ the following conditions are equivalent.

- (a) $X$ is locally path-connected.
- (b) The path components of every open subset of $X$ are open in $X$.
- (c) The path-connected open subsets of $X$ form a base of the topology of $X$.
:::

:::{prf:proof}
(a) implies (b). Let $P$ be a path component of an open set $U$ and $x\in P$. There is a path-connected neighbourhood $V$ of $x$ in $X$ with $V\subseteq U$, and $V\subseteq P$ ({prf:ref}`prop-path-components`(1)). So $P$ is a
neighbourhood of each of its points, and it is open ({prf:ref}`prop-neighbourhoods`).

(b) implies (c), because a point $x$ of an open set $U$ belongs to its path component in $U$, which is open and path-connected ({prf:ref}`prop-topological-basis`). Clearly (c) implies (a).
:::

:::{prf:theorem} Components of locally path-connected spaces
:label: thm-locally-path-connected-components

Let $X$ be a locally path-connected space.

1. The space $X$ is locally connected.
1. The path components of $X$ are clopen, and they are the connected components of $X$. If $X$ is compact, there are only finitely many of
   them.
1. The space $X$ is path-connected if and only if it is connected. More generally an open subset of $X$ is path-connected if and only if it
   is connected.
:::

:::{prf:proof}
(1) Path-connected sets are connected ({prf:ref}`prop-path-connected-spaces`(1)).

(2) The path components are open ({prf:ref}`prop-locally-path-connected-criteria`), and the complement of one of them is the union of the other ones, so they are clopen. The connected set $C(x)$ meets the clopen set $P(x)$, so
$C(x)\subseteq P(x)$ ({prf:ref}`prop-connected-subsets`(3)), and the other inclusion is {prf:ref}`prop-path-components`(2). The last assertion follows from (1) and {prf:ref}`prop-locally-connected-components`(2).

(3) The first assertion follows from (2). An open subspace of $X$ is locally path-connected, by definition, so the second one follows from the first.
:::

:::{prf:proposition} Permanence of local path-connectedness
:label: prop-locally-path-connected-permanence

1. If there is an open embedding of $X$ into a locally path-connected space, $X$ is locally path-connected. In particular open subspaces of locally path-connected spaces are locally path-connected.
1. If $f\colon X\to Y$ is a quotient map, or only a coinducing map, and $X$ is locally path-connected, then $Y$ is locally path-connected.
1. Sums of locally path-connected spaces are locally path-connected.
1. A product of nonempty topological spaces is locally path-connected if and only if all factors are locally path-connected and all but finitely many factors are path-connected.
:::

:::{prf:proof}
(1) An open embedding is a homeomorphism onto an open subspace, and for open subspaces the assertion follows from the definition.

(2) Let $U\subseteq Y$ be open, $P$ a path component of $U$, and $x\in f^{-1}(P)$. The path component $K$ of $x$ in the open set $f^{-1}(U)$ is open ({prf:ref}`prop-locally-path-connected-criteria`), and $f(K)$ is a path-connected
subset of $U$ ({prf:ref}`prop-path-connected-spaces`(2)) that contains $f(x)$. So $f(K)\subseteq P$ ({prf:ref}`prop-path-components`(1)) and $K\subseteq f^{-1}(P)$. So $f^{-1}(P)$ is open, and $P$ is open. So $Y$ satisfies condition (b) of
{prf:ref}`prop-locally-path-connected-criteria`.

(3) The summands are open in the sum ({prf:ref}`prop-sum-topology`), so a neighbourhood of a point of the sum contains a path-connected neighbourhood of the point in its summand.

(4) Let $X$ be the product of the spaces $X_i$ with $i\in I$. Suppose that every $X_i$ is locally path-connected and that $X_i$ is path-connected for $i$ outside a finite set $J$. Let $x\in X$ and let $U$ be a neighbourhood of $x$. It contains a set
$\prod_{i\in I}U_i$ with $U_i$ a neighbourhood of $x_i$, and $U_i=X_i$ for $i$ outside a finite set $K$ ({prf:ref}`prop-product-topology`). For $i\in J\cup K$ let $V_i\subseteq U_i$ be a path-connected neighbourhood of $x_i$, and for the
other $i$ let $V_i=X_i$. The set $\prod_{i\in I}V_i$ is a neighbourhood of $x$ ({prf:ref}`prop-product-topology`), it is contained in $U$, and it is path-connected ({prf:ref}`prop-path-connected-spaces`(4)).

Conversely let $X$ be locally path-connected. A path-connected neighbourhood of a point of $X$ has the image $X_i$ in $X_i$ for all but finitely many $i$, so these $X_i$ are path-connected ({prf:ref}`prop-path-connected-spaces`(2)). Let $i\in I$,
let $z\in X_i$, and let $W$ be a neighbourhood of $z$. Choose $x\in X$ with $x_i=z$. The inverse image of $W$ in $X$ contains a path-connected neighbourhood $V$ of $x$. The projection $X\to X_i$ is open
({prf:ref}`prop-product-sections`), so the image of $V$ is a neighbourhood of $z$. It is contained in $W$, and it is path-connected.
:::

For example, every normed space is path-connected and locally path-connected, because its balls are convex: the path $t\mapsto(1-t)x+ty$ joins $x$ to $y$.

:::{prf:definition} Delta-generated space
:label: def-delta-generated-space

A topological space $X$ is *delta-generated* if a set $U\subseteq X$ is open whenever $f^{-1}(U)$ is open in $\mathbb{R}^n$ for every $n\in\mathbb{N}$ and every continuous map $f\colon\mathbb{R}^n\to X$.
:::

:::{prf:theorem} Delta-generated spaces
:label: thm-delta-generated-spaces

1. For a topological space $X$ the following conditions are equivalent.

   - (a) $X$ is delta-generated.
   - (b) A set $U\subseteq X$ is open whenever $\gamma^{-1}(U)$ is open in $[0,1]$ for every path $\gamma$ in $X$.
   - (c) A set $U\subseteq X$ is open whenever $f^{-1}(U)$ is open in $\Delta^n$ for every $n\in\mathbb{N}$ and every continuous map
     $f\colon\Delta^n\to X$ from the standard simplex $\Delta^n\subseteq\mathbb{R}^{n+1}$.

   The name delta-generated refers to condition (c).
1. Every delta-generated space is locally path-connected and sequential.
1. Every locally path-connected first countable space is delta-generated.
:::

:::{prf:proof}
(1) (a) implies (b). Let $U\subseteq X$ be such that $\gamma^{-1}(U)$ is open for every path $\gamma$, and let $f\colon\mathbb{R}^n\to X$ be continuous. Suppose that $f^{-1}(U)$ is not open. Then there are $a\in f^{-1}(U)$ and points
$a_k\in\mathbb{R}^n\setminus f^{-1}(U)$ with $\|a_k-a\|\le2^{-k}$ for $k\in\mathbb{N}$. Let $g\colon[0,1]\to\mathbb{R}^n$ be the map with $g(0)=a$ and $g(2^{-k})=a_k$ for every $k$ that is affine on the intervals $[2^{-k-1},2^{-k}]$. It is
continuous, so $f\circ g$ is a path, and $(f\circ g)^{-1}(U)$ is open. This set contains $0$ and none of the numbers $2^{-k}$, a contradiction. So $f^{-1}(U)$ is open, and $U$ is open by (a).

(b) implies (c), because $[0,1]$ is homeomorphic to $\Delta^1$.

(c) implies (a). Let $U\subseteq X$ be such that $f^{-1}(U)$ is open for every continuous map $f\colon\mathbb{R}^n\to X$ and every $n$. The map $r\colon\mathbb{R}^{n+1}\to\Delta^n$ that sends a point to the nearest point of the compact convex set
$\Delta^n$ is continuous and the identity on $\Delta^n$. If $f\colon\Delta^n\to X$ is continuous, $(f\circ r)^{-1}(U)$ is open, and so is its intersection $f^{-1}(U)$ with $\Delta^n$ in $\Delta^n$. So $U$ is open by (c).

(2) Let $X$ be delta-generated, $U\subseteq X$ open, and $P$ a path component of $U$. Let $\gamma$ be a path in $X$ and $t\in\gamma^{-1}(P)$. Since $\gamma^{-1}(U)$ is open, $\gamma$ maps an interval $J$ that is a neighbourhood of $t$ in $[0,1]$ into $U$. All
points of $\gamma(J)$ are joined to $\gamma(t)$ in $U$, so $J\subseteq\gamma^{-1}(P)$. So $\gamma^{-1}(P)$ is open for every $\gamma$, and $P$ is open by (1). So $X$ is locally path-connected
({prf:ref}`prop-locally-path-connected-criteria`). Let $F\subseteq X$ be sequentially closed and $\gamma$ a path. If a sequence $(t_n)$ in $\gamma^{-1}(F)$ converges to $t\in[0,1]$, then $(\gamma(t_n))$ converges to $\gamma(t)$, so
$\gamma(t)\in F$. So $\gamma^{-1}(F)$ is closed, because the metric space $[0,1]$ is first countable ({prf:ref}`thm-first-countable-frechet`). So $\gamma^{-1}(X\setminus F)$ is open for every $\gamma$, and $F$ is closed by (1).

(3) Let $X$ be locally path-connected and first countable, and let $U\subseteq X$ be a set such that $\gamma^{-1}(U)$ is open for every path $\gamma$. Suppose that $U$ is not a neighbourhood of a point $x\in U$. The point $x$ has a fundamental system
$V_0\supseteq V_1\supseteq\cdots$ of neighbourhoods ({prf:ref}`prop-first-countable`), and after passing to a subsequence there are path-connected neighbourhoods $W_k$ of $x$ with $V_{k+1}\subseteq W_k\subseteq V_k$ for every $k$. Choose
$x_k\in W_k\setminus U$. The points $x_{k+1}$ and $x_k$ belong to $W_k$, so there is a path in $W_k$ from $x_{k+1}$ to $x_k$. Let $\gamma\colon[0,1]\to X$ be the map with $\gamma(0)=x$ that on the interval $[2^{-k-1},2^{-k}]$ is this
path, parametrised by an affine map. It maps $[0,2^{-k}]$ into $W_k\subseteq V_k$, so it is continuous at $0$, and it is a path. The set $\gamma^{-1}(U)$ is open and contains $0$ but none of the numbers $2^{-k}$, a contradiction. So $U$ is open, and $X$ is
delta-generated by (1).
:::

The last results of the page are on injective paths in Hausdorff spaces.

:::{prf:definition} Arc, arcwise connected space
:label: def-arc

Let $X$ be a topological space and let $x$ and $y$ be two different points of $X$. An *arc from $x$ to $y$ in $X$* is a subspace $A$ of $X$
for which there is a homeomorphism $h\colon[0,1]\to A$ with $h(0)=x$ and $h(1)=y$. The space $X$ is *arcwise connected* if it is not empty
and for any two different points $x,y\in X$ there is an arc from $x$ to $y$ in $X$.
:::

A space that is homeomorphic to $[0,1]$ is also called an arc when no end points are named (compare {prf:ref}`ex-continua`). The
homeomorphism $h$ is a path from $x$ to $y$ in $A$, so arcwise connected spaces are path-connected. The image of an injective path need not
be an arc in general, but it is one in a Hausdorff space ({prf:ref}`thm-compact-to-hausdorff`).

:::{prf:theorem} Arcs in the image of a path
:label: thm-arc-theorem

Let $X$ be a Hausdorff space, let $x$ and $y$ be two different points of $X$, and let $\gamma\colon[0,1]\to X$ be a path from $x$ to $y$.
Then the set $\gamma([0,1])$ contains an arc from $x$ to $y$ in $X$.
:::

:::{prf:proof}
The space $\mathbb{R}$ is locally connected, because the open intervals are a base. So the connected components of an open set
$U\subseteq(0,1)$ are open ({prf:ref}`prop-locally-connected-criteria`), and they are intervals ({prf:ref}`thm-connected-subsets-line`).
Hence they are open intervals $(a,b)$ with $0\le a<b\le1$. The end points $a$ and $b$ do not belong to $U$, since otherwise the component
could be enlarged. Let $\mathcal{U}$ be the set of all open sets $U\subseteq(0,1)$ such that $\gamma(a)=\gamma(b)$ for every connected
component $(a,b)$ of $U$. The empty set belongs to $\mathcal{U}$.

*Step 1: $\mathcal{U}$ has a maximal element.* Let $\mathcal{C}\subseteq\mathcal{U}$ be a nonempty chain, $V=\bigcup\mathcal{C}$, and let
$(a,b)$ be a component of $V$. Let $a<c<d<b$. The compact set $[c,d]$ is covered by finitely many members of the chain $\mathcal{C}$, so it
is contained in one member $W$. It is connected, so it lies in a component $(a',b')$ of $W$. This component is a connected subset of $V$
that meets $(a,b)$, so $a\le a'<c$ and $d<b'\le b$, and $\gamma(a')=\gamma(b')$. We take sequences $c_n\to a$ and $d_n\to b$ in the place of
$c$ and $d$, and obtain sequences $a'_n\to a$ and $b'_n\to b$ with $\gamma(a'_n)=\gamma(b'_n)$ for every $n$. This sequence of points of $X$
converges to $\gamma(a)$ and to $\gamma(b)$, and in the Hausdorff space $X$ it has only one limit. So $\gamma(a)=\gamma(b)$, and
$V\in\mathcal{U}$. By Zorn's lemma ({prf:ref}`thm-zorn-lemma`(2)) the set $\mathcal{U}$ has a maximal element. We fix a maximal element $U$
and put $K=[0,1]\setminus U$. This is a compact set that contains $0$ and $1$.

*Step 2: if $s<t$ are points of $K$ with $\gamma(s)=\gamma(t)$, then $(s,t)$ is a component of $U$.* The components of $U$ contain neither
$s$ nor $t$, so each of them is contained in $(s,t)$ or disjoint from $(s,t)$. So the open set $U\cup(s,t)$ is the union of $(s,t)$ and of
the components of $U$ that are disjoint from $(s,t)$. These are pairwise disjoint nonempty open intervals, so they are the components of
$U\cup(s,t)$. Hence $U\cup(s,t)\in\mathcal{U}$, and $(s,t)\subseteq U$ because $U$ is maximal. Since $s,t\notin U$, the interval $(s,t)$ is
a component of $U$.

*Step 3: the closures $[a,b]$ of the components $(a,b)$ of $U$ are pairwise disjoint, and $(0,1)$ is not a component.* The second claim is
clear, because $\gamma(0)=x\ne y=\gamma(1)$. If the closures of two different components meet, the components are of the form $(a,b)$ and
$(b,c)$. Then $\gamma(a)=\gamma(b)=\gamma(c)$ and $a,c\in K$, so $(a,c)\subseteq U$ by Step 2, whereas $b\notin U$. This is a contradiction.

*Step 4: an increasing continuous surjection $g\colon[0,1]\to[0,1]$ that is constant exactly on these closures.* By Step 3 the closures of
the components of $U$ and the sets $\{t\}$ for the points $t$ in none of them form a partition of $[0,1]$ into compact intervals, some of
which consist of one point. For $t\in[0,1]$ let $[t]$ be the member of the partition that contains $t$. For different members $C$ and $D$ we
write $C<D$ if $\max C<\min D$. This is a linear order on the partition, $[0]$ is its least element, $[1]$ is its greatest element, and
$[0]\ne[1]$ by Step 3. If $C<D$, there is a rational number $r$ with $\max C<r<\min D$, and $C<[r]<D$. Let $\mathcal{D}$ be the set of all
$[r]$ with $r\in[0,1]$ rational that are different from $[0]$ and $[1]$. So between any two members of the partition there is an element of
$\mathcal{D}$. In particular $\mathcal{D}$ is a nonempty countable dense linear order without endpoints, and by
{prf:ref}`thm-cantor-dense-orders` there is an isomorphism of ordered sets $\theta\colon\mathcal{D}\to\mathbb{Q}\cap(0,1)$. We put

$$
g(t)=\sup\bigl(\{0\}\cup\{\theta(E):E\in\mathcal{D},\ E\le[t]\}\bigr)\qquad(t\in[0,1]).
$$

The function $g$ is increasing and constant on every member of the partition, $g(0)=0$, and $g(1)=\sup(\mathbb{Q}\cap(0,1))=1$. If
$[r]\in\mathcal{D}$, then $g(r)=\theta([r])$; so every rational number in $(0,1)$ is a value of $g$. If $[s]<[t]$, there are
$E,E'\in\mathcal{D}$ with $[s]<E<E'<[t]$, and $g(s)\le\theta(E)<\theta(E')\le g(t)$. So $g(s)=g(t)$ if and only if $[s]=[t]$.

The function $g$ is continuous. Indeed, let $t\in[0,1]$ and $c<g(t)$. If $c<0$, then $g>c$ everywhere. If $c\ge0$, there is a rational
number $q$ with $c<q<g(t)$, and $q=g(s)$ for some $s$. Then $s<t$, and $g(u)\ge q>c$ for all $u\in(s,1]$. In the same way every $c>g(t)$ is
larger than the values of $g$ in a neighbourhood of $t$. The image $g([0,1])$ is compact and contains all rational numbers in $(0,1)$, so
$g$ is surjective.

*Step 5: the arc.* Every member of the partition contains a point of $K$, namely the end points of the component or its only point. So
$g(K)=[0,1]$. If $s<t$ are points of $K$ with $g(s)=g(t)$, then $s$ and $t$ lie in the closure of a component $(a,b)$ of $U$; hence $s=a$,
$t=b$, and $\gamma(s)=\gamma(t)$. So there is exactly one map $h\colon[0,1]\to X$ with

$$
h(g(t))=\gamma(t)\qquad(t\in K).
$$

We have $h(0)=\gamma(0)=x$, $h(1)=\gamma(1)=y$, and $h([0,1])=\gamma(K)\subseteq\gamma([0,1])$. The map $h$ is injective: if $s<t$ are
points of $K$ with $\gamma(s)=\gamma(t)$, then $(s,t)$ is a component of $U$ by Step 2, and $g(s)=g(t)$. The map $h$ is continuous: if
$F\subseteq X$ is closed, then $K\cap\gamma^{-1}(F)$ is compact, and so $h^{-1}(F)=g(K\cap\gamma^{-1}(F))$ is compact, hence closed. By
{prf:ref}`thm-compact-to-hausdorff`(2) the map $h$ is a homeomorphism onto its image, and $h([0,1])$ is an arc from $x$ to $y$ that is
contained in $\gamma([0,1])$.
:::

:::{prf:corollary} Path-connected Hausdorff spaces
:label: cor-arcwise-connected

A Hausdorff space is arcwise connected if and only if it is path-connected.
:::

:::{prf:proof}
If $h\colon[0,1]\to A$ is a homeomorphism onto a subspace $A$ of $X$ with $h(0)=x$ and $h(1)=y$, then $h$ is a path from $x$ to $y$ in $X$;
and a point is joined to itself by a constant path. The converse is {prf:ref}`thm-arc-theorem`.
:::

The corollary fails for some spaces in which all points are closed. One of them is the line with two origins (see also
{prf:ref}`ex-smooth-manifolds`(3)).

:::{prf:example} The line with two origins
:label: ex-arcs-line-two-origins

Let $X=(\mathbb{R}\setminus\{0\})\cup\{o_1,o_2\}$ with two different points $o_1,o_2\notin\mathbb{R}$. For $i=1,2$ let
$U_i=(\mathbb{R}\setminus\{0\})\cup\{o_i\}$, and let $\varphi_i\colon U_i\to\mathbb{R}$ be the bijection with $\varphi_i(t)=t$ for $t\ne0$
and $\varphi_i(o_i)=0$. A set $V\subseteq X$ is called open if $\varphi_1(V\cap U_1)$ and $\varphi_2(V\cap U_2)$ are open in $\mathbb{R}$.
With this topology $X$ is a path-connected space in which every point is closed, but there is no arc from $o_1$ to $o_2$ in $X$.
:::

:::{prf:proof}
The open sets form a topology on $X$. If $W\subseteq U_1$ and $\varphi_1(W)$ is open, then $\varphi_2(W\cap U_2)=\varphi_1(W)\setminus\{0\}$
is open too, and so $W$ is open in $X$. The same holds for $U_2$. So $U_1$ and $U_2$ are open subspaces, and $\varphi_1$ and $\varphi_2$ are
homeomorphisms. The space $X$ is the union of the path-connected sets $U_1$ and $U_2$, which have common points, so it is path-connected
({prf:ref}`prop-path-connected-spaces`(3)). The complements $U_2$ of $\{o_1\}$, $U_1$ of $\{o_2\}$, and
$(U_1\setminus\{t\})\cup(U_2\setminus\{t\})$ of $\{t\}$ are open.

Suppose that $A$ is an arc from $o_1$ to $o_2$, and let $h\colon[0,1]\to A$ be a homeomorphism with $h(0)=o_1$ and $h(1)=o_2$. The set
$h((0,1))$ is a connected subset of $\mathbb{R}\setminus\{0\}$, so it is contained in $(0,\infty)$ or in $(-\infty,0)$. We may assume that
it is contained in $(0,\infty)$, since the other case is the same with the signs changed. For every $\varepsilon>0$ the sets
$\varphi_1^{-1}((-\varepsilon,\varepsilon))$ and $\varphi_2^{-1}((-\varepsilon,\varepsilon))$ are neighbourhoods of $o_1$ and $o_2$. So the
positive continuous function $h$ on $(0,1)$ tends to $0$ at both end points. Let $m=h(\frac12)$, and let $0<s<\frac12<s'<1$ be such that
$h(s)<m$ and $h(s')<m$. By {prf:ref}`thm-connected-image` and {prf:ref}`thm-connected-subsets-line` the function $h$ takes every value
between $\max\{h(s),h(s')\}$ and $m$ in $(s,\frac12)$ and again in $(\frac12,s')$. This contradicts the injectivity of $h$.
:::

% history

Sets whose points can be joined by lines are older than connected sets in general. In the
function theory of Weierstrass a region is an open set in which any two points are joined by a
polygonal line; Hausdorff reports this in 1914 and proves that every connected open subset of
$\mathbb{R}^n$ has the property (Chapter VIII, §10, Theorem VII of {cite}`Hausdorff1914`). It is
the case of open sets of $\mathbb{R}^n$ in {prf:ref}`thm-locally-path-connected-components`.
Hausdorff's notes also show, with the graph of $\sin(1/x)$ for $x>0$ and the origin, that a
connected set need not have a stronger property of this kind, that any two of its points belong
to a closed connected part of it (p. 458 of {cite}`Hausdorff1914`). The closure of this graph is
the space of {prf:ref}`ex-sine-curve`.

The search for the sets that are continuous images of a segment led to the local notion.
Mazurkiewicz gave a criterion in 1913 for bounded closed connected sets in $\mathbb{R}^n$: any
two points are joined by an arc in the set, and the diameter of the arc tends to $0$ when the
points approach each other {cite:p}`Mazurkiewicz1913`. That any two points of such an image are
joined by an arc in it was proved by R. L. Moore in 1917 {cite:p}`MooreRL1917`, by Tietze
{cite:p}`Tietze1919`, and by Mazurkiewicz {cite:p}`Mazurkiewicz1920`, independently of one
another.

Textbooks deduce from this that path-connected Hausdorff spaces are arcwise connected: the image of a path in a Hausdorff space is a
compact, connected, and locally connected metrizable space, and any two points of such a space are joined by an arc (Theorem 31.2 and
Corollary 31.6 of {cite}`Willard1970`) (p. 965 of {cite}`Brazas2024`). The path itself can also be used, by leaving out the parts between
two points where it has the same value. Nadler does this for compact, connected, and locally connected metrizable spaces, with a minimal
closed set in the place of the set $K$ in the proof of {prf:ref}`thm-arc-theorem` (Theorem 8.23 of {cite}`Nadler1992`), and attributes to
Kelley the idea of obtaining the arc as an image of $[0,1]$ under a map with connected fibres (p. 129 of {cite}`Nadler1992`). Börger gave a
direct proof for Hausdorff spaces in 1992 {cite:p}`Boerger1992` (p. 966 of {cite}`Brazas2024`). The proof on this page is close to the one
of Brazas, who collapses a maximal family of intervals at whose end points the path has the same value, and obtains the theorem for a larger
class of spaces (Theorems 1 and 9 of {cite}`Brazas2024`). Brazas finds the maximal family with a theorem of Brouwer and remarks that Zorn's
lemma can be used too (pp. 970–971 of {cite}`Brazas2024`). Here the interval that remains after the collapse is recognised with Cantor's
theorem on countable dense orders.

The delta-generated spaces go back to J. Smith, who proposed them for homotopy theory. Fajstrup and Rosicky proved in 2008 that they form a
locally presentable category {cite:p}`FajstrupRosicky2008`. Christensen, Sinnamon, and Wu showed that they are the spaces that arise from
diffeological spaces, and proved that they are locally path-connected and that locally path-connected first countable spaces are among them
(Section 3.2 of {cite}`ChristensenSinnamonWu2014`); their definition is condition (c) of {prf:ref}`thm-delta-generated-spaces` (Definition
3.9 of {cite}`ChristensenSinnamonWu2014`).

The rest of the text follows Section 27 of Willard's book {cite:p}`Willard1970` and Problems
6.3.9 and 6.3.10 of Engelking's {cite:p}`Engelking1989`. Both books say “pathwise connected”,
and both admit the empty space.

% formalisation-note

The statements are formalised in Mathlib, in the files `Topology/Path.lean` and `Topology/Connected/PathConnected.lean`, by Patrick Massot,
`Topology/Connected/LocallyPathConnected.lean`, by Patrick Massot and Ben Eltschig, and `Topology/Compactness/DeltaGeneratedSpace.lean`, by Ben
Eltschig and Joël Riou. That the space of {prf:ref}`ex-sine-curve` is connected and not path-connected is formalised among Mathlib's counterexamples, in the file
`Counterexamples/TopologistsSineCurve.lean`, by Daniele Bolla and David Loeffler.


{prf:ref}`thm-arc-theorem` and {prf:ref}`cor-arcwise-connected` are not formalised in Mathlib or in Tau Ceti.
