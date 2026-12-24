(sec-homotopy-equivalences)=
# Homotopy equivalences and contractible spaces

Two spaces have the same homotopy type if there are continuous maps between them, in both directions, whose composites can be deformed into the identity maps. This page contains the general properties of homotopies and of homotopy equivalences, and it studies the spaces with the simplest homotopy type, that of a point. They are the contractible spaces.

Homotopy is an equivalence relation, even if the homotopies are required to pass through maps of a given class only. It is compatible with composition and with products, also when the homotopies keep the points of a given set fixed ({prf:ref}`prop-homotopy-operations`). A homotopy between maps on a locally compact space is a path in a space of maps ({prf:ref}`prop-homotopies-paths-of-maps`). {prf:ref}`prop-homotopy-equivalences` contains the formal properties of homotopy equivalences. A nonempty space is contractible if and only if all continuous maps into it are homotopic to each other, and if and only if all continuous maps on it are null-homotopic ({prf:ref}`thm-contractible-characterisations`). Nonempty convex sets and, more generally, star-convex sets are contractible ({prf:ref}`thm-star-convex-contractible`). Finally, a space may be contractible in the neighbourhood of each of its points, in two different senses ({prf:ref}`def-locally-contractible-space` and {prf:ref}`prop-locally-contractible-spaces`). The comb space is contractible but not locally contractible ({prf:ref}`ex-comb-space`).

Homotopies, null-homotopic maps, homotopy equivalences, and contractible spaces are defined on [](#sec-homotopy-groups), in {prf:ref}`def-homotopy` and {prf:ref}`def-contractible-space`. In particular a contractible space is not empty. For a homotopy $h\colon X\times[0,1]\to Y$ we write $h_t(x)=h(x,t)$.

## Operations on homotopies

:::{prf:definition} Homotopies in a class of maps
:label: def-homotopy-in-class

Let $X$ and $Y$ be topological spaces and $P$ a set of continuous maps $X\to Y$. A *homotopy in $P$* is a homotopy $h\colon X\times[0,1]\to Y$ with $h_t\in P$ for every $t\in[0,1]$. Two maps $f,g\in P$ are *homotopic in $P$* if there is a homotopy in $P$ from $f$ to $g$.

Let $A\subseteq X$. Two continuous maps $f,g\colon X\to Y$ are *homotopic relative to $A$* if there is a homotopy relative to $A$ from $f$ to $g$. Then $f$ and $g$ agree on $A$, and the homotopies relative to $A$ from $f$ to $g$ are the homotopies from $f$ to $g$ in the set of the continuous maps $X\to Y$ that agree with $f$ on $A$. A homotopy relative to the empty set is just a homotopy.
:::

:::{prf:proposition} Operations on homotopies
:label: prop-homotopy-operations

Let $X$, $Y$, and $Z$ be topological spaces and $A\subseteq X$.

1. If $P$ is a set of continuous maps $X\to Y$, the relation “$f$ is homotopic to $g$ in $P$” is an equivalence relation on $P$. In particular the relation “$f$ is homotopic to $g$ relative to $A$” is an equivalence relation on the set of all continuous maps $X\to Y$.
1. Let $f,f'\colon X\to Y$ be homotopic relative to $A$, and let $g,g'\colon Y\to Z$ be homotopic relative to a set that contains $f(A)$. Then $g\circ f$ and $g'\circ f'$ are homotopic relative to $A$. In particular composites of homotopic maps are homotopic.
1. Let $(Y_i)_{i\in I}$ be topological spaces and $f_i,f_i'\colon X\to Y_i$ continuous maps that are homotopic relative to $A$, for every $i\in I$. Then the maps $x\mapsto(f_i(x))_{i\in I}$ and $x\mapsto(f_i'(x))_{i\in I}$ from $X$ to $\prod_{i\in I}Y_i$ are homotopic relative to $A$.
1. Let $(X_i)_{i\in I}$ and $(Y_i)_{i\in I}$ be topological spaces and $f_i,f_i'\colon X_i\to Y_i$ homotopic maps, for every $i\in I$. Then the product maps $(x_i)_{i\in I}\mapsto(f_i(x_i))_{i\in I}$ and $(x_i)_{i\in I}\mapsto(f_i'(x_i))_{i\in I}$ from $\prod_{i\in I}X_i$ to $\prod_{i\in I}Y_i$ are homotopic.

:::

:::{prf:proof}
(1) The map $(x,t)\mapsto f(x)$ is a homotopy from $f$ to $f$. If $h$ is a homotopy from $f$ to $g$, then $(x,t)\mapsto h(x,1-t)$ is a homotopy from $g$ to $f$. If moreover $k$ is a homotopy from $g$ to $l$, let $m(x,t)=h(x,2t)$ for $0\le t\le\frac12$ and $m(x,t)=k(x,2t-1)$ for $\frac12\le t\le1$. The two formulas agree for $t=\frac12$, since $h(x,1)=g(x)=k(x,0)$, and $m$ is continuous on the closed sets $X\times[0,\frac12]$ and $X\times[\frac12,1]$. So $m$ is continuous ({prf:ref}`prop-pasting`), and it is a homotopy from $f$ to $l$. Every map $m_t$ is one of the maps $h_s$ or $k_s$. So if $h$ and $k$ are homotopies in $P$, the three homotopies are homotopies in $P$.

For the second assertion, let $f$ be a continuous map. The maps that are homotopic to $f$ relative to $A$ are those that are homotopic to $f$ in the set of the maps that agree with $f$ on $A$.

(2) Let $h$ be a homotopy relative to $A$ from $f$ to $f'$, and let $k$ be a homotopy from $g$ to $g'$ relative to a set $B\supseteq f(A)$. The map $(x,t)\mapsto k(h(x,t),t)$ is continuous ({prf:ref}`prop-continuous-composition` and {prf:ref}`prop-product-continuity`). It is $g(f(x))$ for $t=0$ and $g'(f'(x))$ for $t=1$, and for $a\in A$ it has the value $k(f(a),t)=g(f(a))$ for every $t$.

(3) For every $i$ let $h_i$ be a homotopy relative to $A$ from $f_i$ to $f_i'$. The map $(x,t)\mapsto(h_i(x,t))_{i\in I}$ is continuous by {prf:ref}`prop-product-continuity`, and it is the required homotopy.

(4) Let $\mathrm{pr}_i\colon\prod_{j\in I}X_j\to X_i$ be the projections. By (2) the maps $f_i\circ\mathrm{pr}_i$ and $f_i'\circ\mathrm{pr}_i$ are homotopic for every $i$, and the assertion follows from (3), with $A=\emptyset$.
:::

:::{prf:proposition} Homotopies as paths of maps
:label: prop-homotopies-paths-of-maps

Let $f,g\colon X\to Y$ be continuous maps of topological spaces.

1. If $h$ is a homotopy from $f$ to $g$, then $t\mapsto h_t$ is a path from $f$ to $g$ in the space $C_c(X,Y)$ of the continuous maps $X\to Y$ with the compact-open topology.
1. If $X$ is locally compact, every path from $f$ to $g$ in $C_c(X,Y)$ has the form $t\mapsto h_t$ for a unique homotopy $h$ from $f$ to $g$. In this case two maps are homotopic if and only if they belong to the same path component of $C_c(X,Y)$.

:::

:::{prf:proof}
A map $h\colon X\times[0,1]\to Y$ is continuous if and only if the map $(t,x)\mapsto h(x,t)$ from $[0,1]\times X$ to $Y$ is continuous, because the exchange of the coordinates is a homeomorphism ({prf:ref}`prop-product-continuity`). So the assertions follow from {prf:ref}`thm-compact-open-curry`. The first one is part (1) of this theorem, and the second one is part (2), by which the maps $t\mapsto h_t$ with $h\colon X\times[0,1]\to Y$ continuous are all the continuous maps $[0,1]\to C_c(X,Y)$.
:::

## Homotopy equivalences

:::{prf:definition} Homotopy type
:label: def-homotopy-type

Let $f\colon X\to Y$ be a homotopy equivalence of topological spaces. A continuous map $f'\colon Y\to X$ such that $f'\circ f$ and $f\circ f'$ are homotopic to the identity maps is called a *homotopy inverse* of $f$. Two topological spaces $X$ and $Y$ are *homotopy equivalent*, or have the same *homotopy type*, if there is a homotopy equivalence $X\to Y$.
:::

:::{prf:proposition} Homotopy equivalences
:label: prop-homotopy-equivalences

Let $f\colon X\to Y$ and $g\colon Y\to Z$ be continuous maps of topological spaces.

1. Homeomorphisms are homotopy equivalences. If $f$ is a homotopy equivalence, so are the homotopy inverses of $f$ and the continuous maps that are homotopic to $f$. If $f$ and $g$ are homotopy equivalences, so is $g\circ f$. So the relation “$X$ and $Y$ have the same homotopy type” is reflexive, symmetric, and transitive.
1. If there are continuous maps $l,r\colon Y\to X$ such that $l\circ f$ is homotopic to $\mathrm{id}_X$ and $f\circ r$ is homotopic to $\mathrm{id}_Y$, then $f$ is a homotopy equivalence, the maps $l$ and $r$ are homotopic, and both are homotopy inverses of $f$. In particular any two homotopy inverses of $f$ are homotopic.
1. If two of the maps $f$, $g$, and $g\circ f$ are homotopy equivalences, so is the third.
1. If $f_i\colon X_i\to Y_i$ is a homotopy equivalence for every $i\in I$, the product map $\prod_{i\in I}X_i\to\prod_{i\in I}Y_i$ is a homotopy equivalence.
1. If $f$ is a homotopy equivalence, it induces a bijection from the set of the path components of $X$ onto the set of the path components of $Y$. In particular $X$ is path-connected if and only if $Y$ is path-connected.

:::

:::{prf:proof}
We write $\simeq$ for the relation “is homotopic to”. It is an equivalence relation and compatible with composites ({prf:ref}`prop-homotopy-operations`(1) and (2)).

(1) If $f$ is a homeomorphism, $f^{-1}$ is a homotopy inverse of $f$. If $f'$ is a homotopy inverse of $f$, then $f$ is one of $f'$, and if $f_1\simeq f$, then $f'\circ f_1\simeq f'\circ f\simeq\mathrm{id}_X$ and $f_1\circ f'\simeq f\circ f'\simeq\mathrm{id}_Y$. If moreover $g'$ is a homotopy inverse of $g$, then $f'\circ g'\circ g\circ f\simeq f'\circ f\simeq\mathrm{id}_X$ and $g\circ f\circ f'\circ g'\simeq g\circ g'\simeq\mathrm{id}_Z$.

(2) We have $l\simeq l\circ f\circ r\simeq r$. So $f\circ l\simeq f\circ r\simeq\mathrm{id}_Y$ and $r\circ f\simeq l\circ f\simeq\mathrm{id}_X$.

(3) For $f$ and $g$ this is part of (1). If $f$ and $g\circ f$ are homotopy equivalences and $f'$ is a homotopy inverse of $f$, then $g\simeq(g\circ f)\circ f'$. If $g$ and $g\circ f$ are homotopy equivalences and $g'$ is a homotopy inverse of $g$, then $f\simeq g'\circ(g\circ f)$. In both cases the assertion follows from (1).

(4) Choose homotopy inverses $f_i'$ of the maps $f_i$. The product of the maps $f_i'$ is a homotopy inverse of the product of the $f_i$, by {prf:ref}`prop-homotopy-operations`(4).

(5) A continuous map $f$ maps path components into path components ({prf:ref}`prop-path-components`(3)), so it induces a map $f_*$ between the sets of the path components, and $(g\circ f)_*=g_*\circ f_*$. If $h$ is a homotopy from $f$ to $f_1$, then $t\mapsto h(x,t)$ is a path from $f(x)$ to $f_1(x)$ for every $x\in X$ ({prf:ref}`prop-product-sections`(3)). So $f_*=(f_1)_*$ if $f\simeq f_1$. Hence, if $f'$ is a homotopy inverse of $f$, then $f'_*$ is the inverse of $f_*$. A space is path-connected if and only if it has exactly one path component.
:::

## Contractible spaces

:::{prf:proposition} Null-homotopic maps
:label: prop-null-homotopic-maps

Let $X$, $Y$, and $Z$ be topological spaces.

1. If $f\colon X\to Y$ is null-homotopic, then $g\circ f$ and $f\circ k$ are null-homotopic for all continuous maps $g\colon Y\to Z$ and $k\colon Z\to X$.
1. Let $X$ be nonempty and $y,y'\in Y$. The constant maps $X\to Y$ with the values $y$ and $y'$ are homotopic if and only if $y$ is joined to $y'$ by a path in $Y$.
1. If $\emptyset$ and $Y$ are the only open sets of $Y$, any two maps $X\to Y$ are homotopic.

:::

:::{prf:proof}
(1) If $f$ is homotopic to the constant map $c$, then $g\circ f$ is homotopic to $g\circ c$ and $f\circ k$ is homotopic to $c\circ k$ ({prf:ref}`prop-homotopy-operations`(2)), and the maps $g\circ c$ and $c\circ k$ are constant.

(2) If $h$ is a homotopy between the two maps and $x\in X$, then $t\mapsto h(x,t)$ is a path from $y$ to $y'$ ({prf:ref}`prop-product-sections`(3)). If $\gamma$ is a path from $y$ to $y'$, then $(x,t)\mapsto\gamma(t)$ is a homotopy.

(3) Every map with values in $Y$ is continuous ({prf:ref}`prop-continuity-comparison`(3)). So for maps $f,g\colon X\to Y$ the map that is $f(x)$ at $(x,0)$ and $g(x)$ at $(x,t)$ for $t>0$ is a homotopy from $f$ to $g$.
:::

:::{prf:theorem} Characterisations of contractible spaces
:label: thm-contractible-characterisations

For a nonempty topological space $X$ the following conditions are equivalent.

- (a) $X$ is contractible.
- (b) $X$ has the homotopy type of a one-point space.
- (c) For every topological space $Z$, any two continuous maps $Z\to X$ are homotopic.
- (d) For every topological space $Z$, every continuous map $X\to Z$ is null-homotopic.
- (e) For every $x\in X$ the identity map of $X$ is homotopic to the constant map with value $x$.

:::

:::{prf:proof}
(a) implies (c). Let the identity map of $X$ be homotopic to the constant map $c$, and let $f,g\colon Z\to X$ be continuous. By {prf:ref}`prop-homotopy-operations`(2) the map $f=\mathrm{id}_X\circ f$ is homotopic to $c\circ f$, and $g$ is homotopic to $c\circ g$. But $c\circ f=c\circ g$.

(c) implies (e): take $Z=X$.

(e) implies (b). Let $x\in X$, let $i\colon\{x\}\to X$ be the inclusion, and let $r\colon X\to\{x\}$ be the only map. Then $r\circ i$ is the identity map, and $i\circ r$ is the constant map with value $x$, which is homotopic to $\mathrm{id}_X$.

(b) implies (a). Let $f\colon X\to P$ be a homotopy equivalence to a one-point space with homotopy inverse $f'$. The map $f'\circ f$ is constant and homotopic to $\mathrm{id}_X$.

(a) implies (d) by {prf:ref}`prop-null-homotopic-maps`(1), since $f=f\circ\mathrm{id}_X$, and (d) implies (a): take the identity map of $X$.
:::

:::{prf:proposition} Permanence of contractibility
:label: prop-contractible-permanence

Let $X$ and $Y$ be topological spaces.

1. If $X$ is contractible, $X$ is path-connected.
1. If $X$ and $Y$ have the same homotopy type, in particular if they are homeomorphic, then $X$ is contractible if and only if $Y$ is contractible. Every continuous map between contractible spaces is a homotopy equivalence.
1. Let $X$ be contractible, and let $s\colon Y\to X$ and $r\colon X\to Y$ be continuous maps with $r\circ s=\mathrm{id}_Y$. Then $Y$ is contractible. In particular retracts of contractible spaces are contractible.
1. A product of nonempty topological spaces is contractible if and only if every factor is contractible.
1. If $X$ is not empty and $\emptyset$ and $X$ are its only open sets, $X$ is contractible. In particular one-point spaces are contractible.

:::

:::{prf:proof}
(1) Let $x,y\in X$. By {prf:ref}`thm-contractible-characterisations`(e) and {prf:ref}`prop-null-homotopic-maps`(2) it suffices that the constant maps with the values $x$ and $y$ are homotopic, and both are homotopic to $\mathrm{id}_X$.

(2) The first assertion follows from {prf:ref}`thm-contractible-characterisations`(b) and {prf:ref}`prop-homotopy-equivalences`(1). Let $f\colon X\to Y$ be a continuous map between contractible spaces and $f'\colon Y\to X$ any continuous map, for instance a constant one. Then $f'\circ f$ is homotopic to $\mathrm{id}_X$ and $f\circ f'$ to $\mathrm{id}_Y$, by {prf:ref}`thm-contractible-characterisations`(c).

(3) The space $Y$ contains $r(X)$, so it is not empty. The map $\mathrm{id}_Y=r\circ\mathrm{id}_X\circ s$ is null-homotopic by {prf:ref}`prop-null-homotopic-maps`(1).

(4) Let $X=\prod_{i\in I}X_i$ with nonempty factors $X_i$. Suppose that the factors are contractible, and choose points $x_i\in X_i$. The identity map of $X_i$ is homotopic to the constant map with value $x_i$ for every $i$. So the identity map of $X$ is homotopic to the constant map with value $(x_i)_{i\in I}$ ({prf:ref}`prop-homotopy-operations`(4)). Conversely let $X$ be contractible, $(x_i)_{i\in I}\in X$, and $j\in I$. The map $s_j\colon X_j\to X$ that sends $y$ to the point with the $j$-th coordinate $y$ and the $i$-th coordinate $x_i$ for $i\ne j$ is continuous ({prf:ref}`prop-product-continuity`), and its composite with the projection to $X_j$ is the identity. So $X_j$ is contractible by (3).

(5) By {prf:ref}`prop-null-homotopic-maps`(3) the identity map of $X$ is homotopic to every constant map.
:::

For points $p$ and $q$ of a real vector space let $[p,q]=\{(1-t)p+tq:0\le t\le1\}$. A subset $S$ of the vector space is *star-convex* with *centre* $c$ if $c\in S$ and $[c,s]\subseteq S$ for every $s\in S$. Another name is *star-shaped*. A nonempty set is convex if and only if it is star-convex with respect to each of its points.

:::{prf:theorem} Star-convex sets
:label: thm-star-convex-contractible

Let $E$ be a real topological vector space and $S\subseteq E$.

1. Let $X$ be a topological space, let $A\subseteq X$, and let $f,g\colon X\to S$ be continuous maps with $f(a)=g(a)$ for $a\in A$ and $[f(x),g(x)]\subseteq S$ for $x\in X$. Then the map $(x,t)\mapsto(1-t)f(x)+tg(x)$ is a homotopy relative to $A$ from $f$ to $g$.
1. If $S$ is convex, any two continuous maps from a topological space $X$ to $S$ that agree on a set $A\subseteq X$ are homotopic relative to $A$.
1. If $S$ is star-convex with centre $c$, the identity map of $S$ is homotopic relative to $\{c\}$ to the constant map with value $c$. So $S$ is contractible.
1. The space $E$ and its nonempty convex subsets are contractible. In particular in a real normed space the balls $B(x,r)$ with $r>0$ and $B[x,r]$ with $r\ge0$ are contractible.

:::

:::{prf:proof}
(1) The map is continuous as a map into $E$, because addition and scalar multiplication are continuous ({prf:ref}`prop-product-continuity` and {prf:ref}`prop-continuous-composition`), and its values lie in $S$. So it is continuous as a map into $S$ ({prf:ref}`prop-subspace-maps`(1)). For $a\in A$ its value is $f(a)$ for every $t$.

(2) and (3) follow from (1). For (3) take $X=S$, let $f$ be the identity map, let $g$ be the constant map with value $c$, and let $A=\{c\}$.

(4) A nonempty convex set is star-convex. A normed space is a topological vector space ({prf:ref}`ex-locally-convex-spaces`(1)), and its balls are convex.
:::

## Locally contractible spaces

:::{prf:definition} Locally contractible spaces
:label: def-locally-contractible-space

Let $X$ be a topological space.

1. The space $X$ is *locally contractible* if for every $x\in X$ every neighbourhood $U$ of $x$ contains a neighbourhood $V$ of $x$ for which the inclusion $V\to U$ is null-homotopic.
1. The space $X$ is *strongly locally contractible* if for every $x\in X$ every neighbourhood of $x$ contains a neighbourhood of $x$ that is contractible as a subspace.

:::

In (1) one can require that the inclusion $V\to U$ be homotopic to the constant map with value $x$. Indeed, if $h$ is a homotopy from the inclusion to the constant map with value $u\in U$, then $t\mapsto h(x,t)$ is a path from $x$ to $u$ in $U$, and the constant maps $V\to U$ with the values $u$ and $x$ are homotopic ({prf:ref}`prop-null-homotopic-maps`(2)). The terminology varies: the spaces of (2) are also called locally contractible.

:::{prf:proposition} Properties of locally contractible spaces
:label: prop-locally-contractible-spaces

1. Strongly locally contractible spaces are locally contractible, and locally contractible spaces are locally path-connected.
1. Let $Y\to X$ be an open embedding. If $X$ is locally contractible or strongly locally contractible, $Y$ has the same property. In particular the two properties pass to open subspaces.
1. A product of nonempty topological spaces is locally contractible if and only if all factors are locally contractible and all but finitely many factors are contractible. If all factors are strongly locally contractible and all but finitely many are contractible, the product is strongly locally contractible.
1. Real and complex topological vector spaces are strongly locally contractible, and so are the convex subsets of locally convex spaces.

:::

:::{prf:proof}
(1) If $V\subseteq U$ is contractible, the inclusion $V\to U$ is null-homotopic by {prf:ref}`prop-null-homotopic-maps`(1), because it is its own composite with $\mathrm{id}_V$. Now let $X$ be locally contractible, $U\subseteq X$ open, and $x\in U$. Let $V\subseteq U$ be a neighbourhood of $x$ and $h$ a homotopy from the inclusion $V\to U$ to the constant map with value $u$. For every $y\in V$ the map $t\mapsto h(y,t)$ is a path from $y$ to $u$ in $U$ ({prf:ref}`prop-product-sections`(3)). So $V$ is contained in the path component of $x$ in $U$. Hence the path components of $U$ are open, and $X$ is locally path-connected ({prf:ref}`prop-locally-path-connected-criteria`).

(2) We may assume that $Y$ is an open subspace of $X$ ({prf:ref}`prop-embeddings`(3)). If $y\in Y$, the neighbourhoods of $y$ in $Y$ are the neighbourhoods of $y$ in $X$ that are contained in $Y$ ({prf:ref}`prop-subspaces`(1)), so the assertion follows from the definitions.

(3) Let $X=\prod_{i\in I}X_i$ with nonempty factors, let $x=(x_i)_{i\in I}\in X$, and let $U$ be a neighbourhood of $x$. Suppose that all factors are locally contractible and that $X_i$ is contractible for all $i$ outside a finite set. There are a finite set $F\subseteq I$ and neighbourhoods $U_i$ of $x_i$ with $\prod_{i\in I}U_i\subseteq U$, such that $U_i=X_i$ and $X_i$ is contractible for $i\notin F$ ({prf:ref}`prop-product-topology`). For $i\in F$ let $V_i\subseteq U_i$ be a neighbourhood of $x_i$ whose inclusion in $U_i$ is null-homotopic, and for $i\notin F$ let $V_i=X_i$. The set $V=\prod_{i\in I}V_i$ is a neighbourhood of $x$. The subspace topologies of $V$ and $\prod_{i\in I}U_i$ are the product topologies ({prf:ref}`prop-product-subspaces`(2)). So the inclusion $V\to\prod_{i\in I}U_i$ is null-homotopic by {prf:ref}`prop-homotopy-operations`(4), and hence so is the inclusion $V\to U$. If the factors are strongly locally contractible, we can choose contractible sets $V_i$ for $i\in F$, and $V$ is contractible by {prf:ref}`prop-contractible-permanence`(4).

Conversely let $X$ be locally contractible. For $j\in I$ let $s_j\colon X_j\to X$ be the map that sends $y$ to the point with the $j$-th coordinate $y$ and the other coordinates $x_i$. It is continuous ({prf:ref}`prop-product-continuity`), and $\mathrm{pr}_j\circ s_j=\mathrm{id}_{X_j}$. Let $U_j$ be a neighbourhood of $x_j$, let $V\subseteq\mathrm{pr}_j^{-1}(U_j)$ be a neighbourhood of $x$ whose inclusion $\iota$ in $\mathrm{pr}_j^{-1}(U_j)$ is null-homotopic, and let $V_j=s_j^{-1}(V)$, a neighbourhood of $x_j$. Then $V_j\subseteq U_j$, and the inclusion $V_j\to U_j$ is the composite of the map $V_j\to V$ given by $s_j$, the inclusion $\iota$, and the map $\mathrm{pr}_j^{-1}(U_j)\to U_j$ given by $\mathrm{pr}_j$. So it is null-homotopic ({prf:ref}`prop-null-homotopic-maps`(1)). Since $x_j$ can be any point of $X_j$, the space $X_j$ is locally contractible. For $U_j=X_j$ one can use the same $V$ for all $j$. It contains $s_j(X_j)$ for all but finitely many $j$, and for these $j$ we have $V_j=X_j$. So the identity map of $X_j$ is null-homotopic.

(4) Let $E$ be a topological vector space and $x\in E$. The sets $x+W$, where $W$ is a balanced neighbourhood of $0$, form a base of neighbourhoods of $x$ ({prf:ref}`prop-balanced-neighbourhoods`). We have $tW\subseteq W$ for $0\le t\le1$, so $W$ is star-convex with centre $0$, and $x+W$ is star-convex with centre $x$. So these sets are contractible ({prf:ref}`thm-star-convex-contractible`(3)). If $E$ is locally convex, $C\subseteq E$ is convex, and $x\in C$, the sets $C\cap K$, where $K$ is a convex neighbourhood of $x$ in $E$, form a base of neighbourhoods of $x$ in $C$ ({prf:ref}`prop-subspaces`(1)), and they are convex and not empty.
:::

:::{prf:example} The comb space
:label: ex-comb-space

Let $N=\{0\}\cup\{1/n:n\ge1\}$ and
$$
X=([0,1]\times\{0\})\cup(N\times[0,1])\subseteq\mathbb{R}^2.
$$
The map $((x,y),t)\mapsto(x,(1-t)y)$ is a homotopy from the identity map of $X$ to the map $(x,y)\mapsto(x,0)$. The latter has its values in the convex set $[0,1]\times\{0\}$, so it is null-homotopic. Hence $X$ is contractible.

Let $p=(0,1)$, and let $U$ be the set of the points $(x,y)\in X$ with $y>0$, an open neighbourhood of $p$. The first coordinate of a path in $U$ is a continuous map from $[0,1]$ to $N$, and it is constant, because the image is an interval contained in a countable set. So no point $(1/n,1)$ is joined to $p$ in $U$. Every neighbourhood of $p$ contains such points, so $X$ is not locally path-connected and not locally contractible.

By {prf:ref}`thm-contractible-characterisations`(e) the identity map of $X$ is homotopic to the constant map with value $p$, but it is not homotopic to it relative to $\{p\}$. For let $h$ be such a homotopy. The open set $h^{-1}(U)$ contains $\{p\}\times[0,1]$. By the tube lemma ({prf:ref}`thm-tube-lemma`) there is a neighbourhood $V$ of $p$ with $V\times[0,1]\subseteq h^{-1}(U)$. If $(1/n,1)\in V$, then $t\mapsto h((1/n,1),t)$ is a path in $U$ from $(1/n,1)$ to $p$ ({prf:ref}`prop-product-sections`(3)), a contradiction.
:::

% history

The study of the continuous maps between two spaces up to deformation came before the study of
spaces up to homotopy equivalence. In 1935 Hurewicz started his work on homotopy groups from the
remark that the set of the continuous maps $X\to Y$ should itself be seen as a topological space.
Its components are, in the most important cases, the classes of maps that can be deformed into one
another, which he calls Brouwer's classes (p. 112 of {cite}`Hurewicz1935`). This is the point of
view of {prf:ref}`prop-homotopies-paths-of-maps`. For metrizable separable spaces $X$ and $Y$ such
that $X$ is compact and of finite dimension and $Y$ is connected and locally contractible,
Hurewicz states that the space of maps is locally contractible, so that its components are
path-connected (Section 1 of {cite}`Hurewicz1935`).

The homotopy type was defined by Hurewicz in 1936, for compact spaces and with the definition that
is used here (Section 7 of {cite}`Hurewicz1936`). He noted that all contractible spaces have the
same homotopy type, so that spaces of different dimensions can have the same homotopy type, and
that spaces of the same homotopy type have isomorphic homology groups and homotopy groups. He also
asked under which hypotheses the homotopy type determines the topological type, and observed that
a positive answer for closed manifolds would prove the Poincaré conjecture.

Locally contractible spaces appear in the note of 1935 as an assumption on the target of the maps.
Hurewicz says there that he uses the notion in the sense of Borsuk, and requires that every
neighbourhood of a point contain a neighbourhood that is contractible in it (Section 1 of
{cite}`Hurewicz1935`). Hu's book of 1959 has the same definition (Chapter I, Exercise Q of
{cite}`Hu1959`), while Hatcher uses the word for spaces with arbitrarily small contractible open
neighbourhoods and shows that CW complexes have this property (Proposition A.4 of
{cite}`Hatcher2002`).

The text follows Section 2.1 of tom Dieck's book {cite:p}`tomDieck2008` and Section 3 of the first
chapter of Spanier's {cite:p}`Spanier1966`, from which the comb space is taken. The two
characterisations of contractible spaces by maps into them and on them are an exercise in
Hatcher's book (Chapter 0, Exercise 10 of {cite}`Hatcher2002`).

% formalisation-note

The statements are formalised in Mathlib, in the files `Topology/Homotopy/Basic.lean`, by Shing Tak Lam, `Topology/Homotopy/Equiv.lean`, by Shing Tak Lam, `Topology/Homotopy/Contractible.lean` and `Topology/Homotopy/Product.lean`, by Praneeth Kolichala, `Topology/Homotopy/Affine.lean`, by Yury G. Kudryashov, `Topology/Homotopy/LocallyContractible.lean`, by Kim Morrison, and `Analysis/Convex/Contractible.lean`, by Yury G. Kudryashov. The contractibility of balls in normed spaces is in `Analysis/Normed/Module/Connected.lean`, by Sébastien Gouëzel. The files do not contain {prf:ref}`prop-homotopies-paths-of-maps`(2), {prf:ref}`prop-homotopy-equivalences`(2), (3), and (5), {prf:ref}`thm-contractible-characterisations`(c), (d), and (e), {prf:ref}`prop-contractible-permanence`(3), {prf:ref}`thm-star-convex-contractible`(2), {prf:ref}`prop-locally-contractible-spaces`(4), or {prf:ref}`ex-comb-space`, and they contain {prf:ref}`prop-contractible-permanence`(4) and {prf:ref}`prop-locally-contractible-spaces`(3) for two factors and in one direction only.
