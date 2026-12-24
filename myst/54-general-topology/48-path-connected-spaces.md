(sec-path-connected-spaces)=
# Path-connected spaces

A path is a continuous map from $[0,1]$ ({prf:ref}`def-path`), and a space is path-connected if any two of its points are joined by a path
({prf:ref}`def-path-connected-space`). Path-connected spaces are connected ({prf:ref}`prop-path-connected-spaces`), but the converse is not true
({prf:ref}`ex-sine-curve`). It is true for spaces in which every point has arbitrarily small path-connected neighbourhoods
({prf:ref}`thm-locally-path-connected-components`). The spaces whose topology is determined by their paths are the delta-generated spaces
({prf:ref}`def-delta-generated-space`); they are locally path-connected and sequential ({prf:ref}`thm-delta-generated-spaces`).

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

1. Constant maps, reverses of paths, and concatenations of paths are paths. So the relation “$x$ is joined to $y$ in $S$” is an equivalence relation on $S$.
1. If $f\colon X\to Y$ is a continuous map to a topological space and $\gamma$ is a path from $x$ to $y$, then $f\circ\gamma$ is a path from $f(x)$ to $f(y)$.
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

1. For $x\in X$ the set $P(x)$ is path-connected and contains every path-connected set that contains $x$. The path components of $X$ form a partition of $X$.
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
1. If $S$ is path-connected and $f\colon X\to Y$ is continuous, or only continuous on $S$, then $f(S)$ is path-connected. In particular quotient spaces of
   path-connected spaces are path-connected.
1. If $S$ and $T\subseteq X$ are path-connected and $S\cap T$ is not empty, $S\cup T$ is path-connected.
1. A product of nonempty topological spaces is path-connected if and only if every factor is path-connected.
1. If $S$ is path-connected and $x_0,\dots,x_n\in S$, there is a path $\gamma$ from $x_0$ to $x_n$ in $S$ with $x_i\in\gamma([0,1])$ for every $i$.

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
1. The path components of $X$ are clopen, and they are the connected components of $X$. If $X$ is compact, there are only finitely many of them.
1. The space $X$ is path-connected if and only if it is connected. More generally an open subset of $X$ is path-connected if and only if it is connected.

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
   - (c) A set $U\subseteq X$ is open whenever $f^{-1}(U)$ is open in $\Delta^n$ for every $n\in\mathbb{N}$ and every continuous map $f\colon\Delta^n\to X$ from the standard simplex $\Delta^n\subseteq\mathbb{R}^{n+1}$.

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

The delta-generated spaces go back to J. Smith, who proposed them for homotopy theory. Fajstrup
and Rosický proved in 2008 that they form a locally presentable category
{cite:p}`FajstrupRosicky2008`. Christensen, Sinnamon, and Wu showed that they are the spaces that
arise from diffeological spaces, and proved that they are locally path-connected and that
locally path-connected first countable spaces are among them (Section 3.2 of
{cite}`ChristensenSinnamonWu2014`); their definition is condition (c) of
{prf:ref}`thm-delta-generated-spaces` (Definition 3.9 of {cite}`ChristensenSinnamonWu2014`).

The rest of the text follows Section 27 of Willard's book {cite:p}`Willard1970` and Problems
6.3.9 and 6.3.10 of Engelking's {cite:p}`Engelking1989`. Both books say “pathwise connected”,
and both admit the empty space.

% formalisation-note

The statements are formalised in Mathlib, in the files `Topology/Path.lean` and `Topology/Connected/PathConnected.lean`, by Patrick Massot,
`Topology/Connected/LocallyPathConnected.lean`, by Patrick Massot and Ben Eltschig, and `Topology/Compactness/DeltaGeneratedSpace.lean`, by Ben
Eltschig and Joël Riou. That the space of {prf:ref}`ex-sine-curve` is connected and not path-connected is formalised among Mathlib's counterexamples, in the file
`Counterexamples/TopologistsSineCurve.lean`, by Daniele Bolla and David Loeffler.
