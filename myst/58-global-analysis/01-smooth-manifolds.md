(sec-smooth-manifolds)=
# Smooth manifolds

A smooth manifold of dimension $n$ is a Hausdorff space with a countable base that is covered by
charts, which are homeomorphisms of open subsets onto open subsets of $\mathbb{R}^n$, such that
the change from one chart to another is infinitely differentiable. This condition makes it
possible to extend the differential calculus of $\mathbb{R}^n$ to such spaces, because whether a
function is smooth does not depend on the chart in which it is tested. For example, the sphere
$\{x\in\mathbb{R}^{n+1}:|x|=1\}$ is covered by two charts, the stereographic projections from two
opposite points. The change from one to the other is the map $u\mapsto u/|u|^2$ for $u\ne0$, so
the sphere is a smooth manifold of dimension $n$. This page defines charts, atlases, and smooth
manifolds, and it constructs open submanifolds, products, spheres, and projective spaces.

This page contains the following statements.

* {prf:ref}`def-smooth-atlas`: charts, transition maps, and smooth atlases.
* {prf:ref}`prop-maximal-smooth-atlas`: every smooth atlas is contained in exactly one maximal smooth atlas.
* {prf:ref}`def-smooth-manifold`: smooth manifolds and smooth structures.
* {prf:ref}`prop-smooth-manifold-topology`: the topology of smooth manifolds, and the role of the Hausdorff property and of a countable base.
* {prf:ref}`thm-smooth-structure-from-charts`: the topology and the smooth structure of a set that is defined by charts.
* {prf:ref}`prop-smooth-manifold-constructions`: open submanifolds, products, sums, and finite-dimensional vector spaces.
* {prf:ref}`prop-sphere-smooth-structure`: spheres.
* {prf:ref}`prop-projective-space-smooth-structure`: projective spaces.
* {prf:ref}`ex-smooth-manifolds`: discrete spaces, two spaces that are not manifolds, another smooth structure on $\mathbb{R}$, and general linear groups.

(sec-charts-atlases)=
## Charts and atlases

The Euclidean norm on $\mathbb{R}^n$ is denoted by $|\cdot|$, and $\mathbb{R}^0$ is a space with one point. Derivatives and the class $C^\infty$ are those of [](#sec-frechet-derivative). On finite-dimensional spaces they do not depend on the norms, because any two norms are equivalent
({prf:ref}`thm-finite-dimensional-norms`). By {prf:ref}`thm-partial-derivatives` a map between open subsets of $\mathbb{R}^k$ and $\mathbb{R}^l$ is of class $C^\infty$ if and only if all partial derivatives of all orders of its components exist and are continuous.

:::{prf:definition} Charts and smooth atlases
:label: def-smooth-atlas

A map $f\colon W\to W'$ between open subsets of finite-dimensional real normed spaces is *smooth* if it is of class $C^\infty$.

Let $n\ge0$ be an integer and $M$ a topological space. An *$n$-dimensional chart* of $M$ is a homeomorphism $\varphi\colon U\to\varphi(U)$ of an open set $U\subseteq M$, the *domain* of $\varphi$, onto an open subset $\varphi(U)$ of $\mathbb{R}^n$. In other words, it is an open partial homeomorphism from
$M$ to $\mathbb{R}^n$. It is a chart *at* $p\in M$ if $p\in U$. The components $x_1,\dots,x_n$ of $\varphi$ are called *local coordinates* on $U$.

Let $\varphi\colon U\to\varphi(U)$ and $\psi\colon V\to\psi(V)$ be $n$-dimensional charts of $M$. The *transition map* from $\varphi$ to $\psi$ is the homeomorphism

$$
\psi\circ\varphi^{-1}\colon\varphi(U\cap V)\to\psi(U\cap V),\qquad x\mapsto\psi(\varphi^{-1}(x)),
$$

between open subsets of $\mathbb{R}^n$. The charts $\varphi$ and $\psi$ are *compatible* if this map and its inverse $\varphi\circ\psi^{-1}$ are smooth.

An *$n$-dimensional smooth atlas* of $M$ is a set of $n$-dimensional charts of $M$ whose domains cover $M$ and any two of which are compatible. It is *maximal* if it is not a proper subset of another $n$-dimensional smooth atlas of $M$.
:::

Two charts with disjoint domains are compatible, because the empty map is smooth. A single chart with the domain $M$ is a smooth atlas.

:::{prf:proposition} The maximal atlas of a smooth atlas
:label: prop-maximal-smooth-atlas

Let $\mathcal{A}$ be an $n$-dimensional smooth atlas of a topological space $M$, and let $\overline{\mathcal{A}}$ be the set of all $n$-dimensional charts of $M$ that are compatible with every chart in $\mathcal{A}$.

1. The set $\overline{\mathcal{A}}$ is a smooth atlas, and it contains every smooth atlas that contains $\mathcal{A}$. It is the only maximal smooth atlas that contains $\mathcal{A}$.
1. For every $n$-dimensional smooth atlas $\mathcal{B}$ of $M$ the following conditions are equivalent: $\overline{\mathcal{A}}=\overline{\mathcal{B}}$; the union $\mathcal{A}\cup\mathcal{B}$ is a smooth atlas; every chart in $\mathcal{A}$ is compatible with every chart in $\mathcal{B}$.
1. Let $\varphi\colon U\to\varphi(U)$ be a chart in $\overline{\mathcal{A}}$. For every open set $W\subseteq U$ the restriction $\varphi|_W$ belongs to $\overline{\mathcal{A}}$. If $\chi$ is a smooth bijection of $\varphi(U)$ onto an open subset of $\mathbb{R}^n$ and $\chi^{-1}$ is smooth, then $\chi\circ\varphi$ belongs to
   $\overline{\mathcal{A}}$.
1. Let $p\in M$, let $N$ be a neighbourhood of $p$, and let $r>0$. There is a chart $\varphi\colon U\to\varphi(U)$ in $\overline{\mathcal{A}}$ with $p\in U\subseteq N$, $\varphi(p)=0$, and $\varphi(U)=\{x\in\mathbb{R}^n:|x|<r\}$. In particular the domains of the charts in $\overline{\mathcal{A}}$ form a base of $M$.

:::

:::{prf:proof}
We use that a map is smooth if every point of its domain has an open neighbourhood on which it is smooth, and that composites of smooth maps are smooth ({prf:ref}`prop-ck-maps`(4)).

(1) We have $\mathcal{A}\subseteq\overline{\mathcal{A}}$, because $\mathcal{A}$ is a smooth atlas. So the domains of the charts in $\overline{\mathcal{A}}$ cover $M$. Let $\varphi\colon U\to\varphi(U)$ and $\psi\colon V\to\psi(V)$ be charts in $\overline{\mathcal{A}}$, and let $x=\varphi(p)$ with $p\in U\cap V$. There is a chart
$\chi\colon W\to\chi(W)$ in $\mathcal{A}$ with $p\in W$. On the open neighbourhood $\varphi(U\cap V\cap W)$ of $x$ we have

$$
\psi\circ\varphi^{-1}=(\psi\circ\chi^{-1})\circ(\chi\circ\varphi^{-1}),
$$

and both factors are smooth, because $\varphi$ and $\psi$ are compatible with $\chi$. So $\psi\circ\varphi^{-1}$ is smooth, and by symmetry $\varphi\circ\psi^{-1}$ is smooth. Hence $\overline{\mathcal{A}}$ is a smooth atlas.

If a smooth atlas $\mathcal{B}$ contains $\mathcal{A}$, then every chart in $\mathcal{B}$ is compatible with every chart in $\mathcal{A}$, so $\mathcal{B}\subseteq\overline{\mathcal{A}}$. Consequently $\overline{\mathcal{A}}$ is maximal, and if $\mathcal{B}$ is maximal, then $\mathcal{B}=\overline{\mathcal{A}}$.

(2) If $\overline{\mathcal{A}}=\overline{\mathcal{B}}$, then $\mathcal{A}\cup\mathcal{B}$ is contained in the smooth atlas $\overline{\mathcal{A}}$, so any two charts in $\mathcal{A}\cup\mathcal{B}$ are compatible, and $\mathcal{A}\cup\mathcal{B}$ is a smooth atlas. The second condition implies the third. If the third condition holds, then
$\mathcal{A}\subseteq\overline{\mathcal{B}}$. By (1) the set $\overline{\mathcal{B}}$ is a maximal smooth atlas, and since it contains $\mathcal{A}$, it is equal to $\overline{\mathcal{A}}$ by (1).

(3) Let $\psi$ be a chart in $\mathcal{A}$. The transition maps between $\varphi|_W$ and $\psi$ are restrictions to open sets of the transition maps between $\varphi$ and $\psi$, so they are smooth. The map $\chi\circ\varphi$ is a chart, because smooth maps are continuous. The transition maps between it and $\psi$ are restrictions of the maps
$(\psi\circ\varphi^{-1})\circ\chi^{-1}$ and $\chi\circ(\varphi\circ\psi^{-1})$, and these are smooth.

(4) There is a chart $\varphi\colon U\to\varphi(U)$ in $\mathcal{A}$ with $p\in U$. The set $\varphi(U)$ is open and $\varphi$ is a homeomorphism. So there is $\varepsilon>0$ such that the open ball $B$ with the centre $\varphi(p)$ and the radius $\varepsilon$ is contained in $\varphi(U)$ and $\varphi^{-1}(B)\subseteq N$. We restrict $\varphi$ to
$\varphi^{-1}(B)$ and compose it with the map $y\mapsto\frac r\varepsilon(y-\varphi(p))$. By (3) the result is a chart in $\overline{\mathcal{A}}$, and it has the required properties. The last claim follows from {prf:ref}`prop-topological-basis`(1).
:::

(sec-smooth-manifolds-definition)=
## Smooth manifolds

:::{prf:definition} Smooth manifold
:label: def-smooth-manifold

Let $n\ge0$ be an integer. A *smooth manifold* of dimension $n$ is a Hausdorff space $M$ with a countable base together with a maximal $n$-dimensional smooth atlas $\mathcal{A}_M$ of $M$. The atlas $\mathcal{A}_M$ is the *smooth structure* of $M$, and the charts in $\mathcal{A}_M$ are called the *charts of the smooth manifold* $M$. We write
$\dim M=n$. The empty space is a smooth manifold of every dimension.

Let $\mathcal{A}$ be an $n$-dimensional smooth atlas of a Hausdorff space $M$ with a countable base. The only maximal smooth atlas that contains $\mathcal{A}$ ({prf:ref}`prop-maximal-smooth-atlas`(1)) is the smooth structure *defined by* $\mathcal{A}$.
:::

So a smooth structure can be given by any smooth atlas, often by a few charts, and two atlases
define the same smooth structure if and only if each chart of one is compatible with each chart of
the other. From now on, a chart of a smooth manifold always means a chart in its smooth structure.

The Hausdorff property and the countable base are conditions on the topology and not on the
charts, and many statements on this and the following pages remain true without them. The next
proposition shows what holds without them and what they add. They exclude spaces such as those in
{prf:ref}`ex-smooth-manifolds`(2) and (3). These two conditions are also part of the definition of
a topological manifold ({prf:ref}`def-topological-manifold`). So a smooth manifold of dimension
$n$ is the same as a topological manifold of dimension $n$ together with a maximal $n$-dimensional
smooth atlas ({prf:ref}`prop-smooth-manifold-topology`(4)).

:::{prf:proposition} Topology of smooth manifolds
:label: prop-smooth-manifold-topology

Let $M$ be a topological space with an $n$-dimensional smooth atlas.

1. The space $M$ is locally path-connected and locally compact. The connected components of $M$ are open and path-connected.
1. The space $M$ has a countable base if and only if it is the union of the domains of countably many $n$-dimensional charts. In particular $M$ has a countable base if it is compact. If $M$ has a countable base, it has only countably many connected components.
1. If $M$ is a Hausdorff space, it is regular.
1. If $M$ is a smooth manifold, then it is $\sigma$-compact, paracompact, normal, and metrizable, and it is a topological manifold of dimension $n$.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-maximal-smooth-atlas`(4) the open subsets of $M$ that are homeomorphic to an open ball in $\mathbb{R}^n$ form a base of $M$. Balls are path-connected. So $M$ is locally path-connected by {prf:ref}`prop-locally-path-connected-criteria`, and the last claim is
{prf:ref}`thm-locally-path-connected-components`(2). Now let $N$ be a neighbourhood of a point $p\in M$. By {prf:ref}`prop-maximal-smooth-atlas`(4) there is a chart $\varphi$ at $p$ with $\varphi(p)=0$ whose domain is contained in $N$ and whose image is the ball $\{x:|x|<2\}$. The ball $\{x:|x|\le1\}$ is compact: for $n\ge1$ this is
{prf:ref}`thm-heine-borel`(3), and for $n=0$ the ball is a single point. Its inverse image under $\varphi$ is a neighbourhood of $p$ that is contained in $N$, and it is compact by {prf:ref}`prop-compact-sets`(3). So $M$ is locally compact.

(2) Let $M$ have a countable base. By {prf:ref}`thm-second-countable-lindelof` countably many domains of charts cover $M$. The components of $M$ are disjoint, nonempty, and open by (1). Each of them contains a nonempty set of a countable base, so there are only countably many components.

Conversely let $M$ be the union of the domains $U_k$ of charts $\varphi_k$ for $k$ in a countable set. The balls with rational centres and radii form a countable base of $\mathbb{R}^n$. So the subspace $\varphi_k(U_k)$ has a countable base ({prf:ref}`prop-second-countable`(3)), and so does $U_k$. Let $\mathcal{B}_k$ be a countable base of $U_k$. Since the
sets $U_k$ are open and cover $M$, the union of the sets $\mathcal{B}_k$ is a countable base of $M$. If $M$ is compact, finitely many domains of charts cover $M$.

(3) By (1) every point of $M$ has a compact neighbourhood, and a Hausdorff space with this property is regular by {prf:ref}`prop-locally-compact-r1`(2).

(4) The space $M$ is locally compact by (1), and it is a Lindelöf space by {prf:ref}`thm-second-countable-lindelof`. So it is $\sigma$-compact by {prf:ref}`prop-locally-compact-lindelof` and paracompact by {prf:ref}`thm-locally-compact-paracompact`(2). By {prf:ref}`thm-paracompact-normal` it is normal, and by
{prf:ref}`thm-urysohn-metrization` it is metrizable. By {prf:ref}`prop-maximal-smooth-atlas`(4) every point has an open neighbourhood that is homeomorphic to the ball $\{x\in\mathbb{R}^n:|x|<1\}$. The map $x\mapsto x/(1-|x|)$ is a homeomorphism of this ball onto $\mathbb{R}^n$ with the inverse $y\mapsto y/(1+|y|)$. So $M$ is a topological
manifold of dimension $n$.
:::

(sec-constructions-smooth-manifolds)=
## Constructions

Many manifolds are given as sets without a topology, for example the set of all lines through the origin of $\mathbb{R}^{n+1}$. Charts then define the topology as well.

:::{prf:theorem} Sets with charts
:label: thm-smooth-structure-from-charts

Let $M$ be a set, $n\ge0$ an integer, and $(U_i)_{i\in I}$ a family of subsets of $M$ with the union $M$. For every $i\in I$ let $\varphi_i\colon U_i\to\mathbb{R}^n$ be an injective map such that for all $i,j\in I$ the set $\varphi_i(U_i\cap U_j)$ is open in $\mathbb{R}^n$ and the map

$$
\varphi_j\circ\varphi_i^{-1}\colon\varphi_i(U_i\cap U_j)\to\varphi_j(U_i\cap U_j)
$$

is smooth.

1. There is exactly one topology on $M$ such that all sets $U_i$ are open and all maps $\varphi_i\colon U_i\to\varphi_i(U_i)$ are homeomorphisms. A set $O\subseteq M$ is open for this topology if and only if $\varphi_i(O\cap U_i)$ is open in $\mathbb{R}^n$ for every $i\in I$. The maps $\varphi_i$ form an $n$-dimensional smooth atlas of $M$.
1. Suppose that for any two different points $p,q\in M$ there is $i\in I$ with $p,q\in U_i$, or there are $i,j\in I$ with $p\in U_i$, $q\in U_j$, and $U_i\cap U_j=\varnothing$. Then $M$ is a Hausdorff space.
1. If countably many of the sets $U_i$ cover $M$, then $M$ has a countable base.

So if the hypotheses of (2) and (3) hold, the maps $\varphi_i$ define the structure of a smooth manifold of dimension $n$ on the set $M$.
:::

:::{prf:proof}
(1) For $j=i$ the hypothesis says that $\varphi_i(U_i)$ is open. Consider a topology on $M$ with the required properties. Since the sets $U_i$ are open and cover $M$, a set $O\subseteq M$ is open if and only if $O\cap U_i$ is open in $U_i$ for all $i$. Since $\varphi_i$ is a homeomorphism onto an open subset of $\mathbb{R}^n$, this means that $\varphi_i(O\cap U_i)$ is open
in $\mathbb{R}^n$ for all $i$. So there is at most one such topology, and its open sets are as claimed.

Now let $\mathcal{T}$ be the set of all $O\subseteq M$ such that $\varphi_i(O\cap U_i)$ is open in $\mathbb{R}^n$ for all $i$. It contains $\varnothing$ and $M$. As the maps $\varphi_i$ are injective, they are compatible with intersections and unions, so $\mathcal{T}$ is a topology. It contains the sets $U_j$ by hypothesis. Let $O\subseteq U_i$. If $O\in\mathcal{T}$, then
$\varphi_i(O)$ is open. Conversely let $\varphi_i(O)$ be open, and let $j\in I$. The set $\varphi_j(O\cap U_j)$ is the inverse image of $\varphi_i(O)$ under the continuous map $\varphi_i\circ\varphi_j^{-1}$, which is defined on the open set $\varphi_j(U_i\cap U_j)$. So it is open, and therefore $O\in\mathcal{T}$. This shows that the bijection
$\varphi_i\colon U_i\to\varphi_i(U_i)$ is a homeomorphism. By hypothesis any two of the charts $\varphi_i$ are compatible.

(2) Let $p$ and $q$ be different points. In the second case $U_i$ and $U_j$ are disjoint open neighbourhoods of $p$ and $q$. In the first case the different points $\varphi_i(p)$ and $\varphi_i(q)$ have disjoint open neighbourhoods in $\varphi_i(U_i)$, and their inverse images are disjoint open neighbourhoods of $p$ and $q$.

(3) This is {prf:ref}`prop-smooth-manifold-topology`(2). The last claim follows from {prf:ref}`prop-maximal-smooth-atlas`(1).
:::

:::{prf:proposition} Constructions of smooth manifolds
:label: prop-smooth-manifold-constructions

1. Let $M$ be a smooth manifold of dimension $n$ and $W\subseteq M$ an open subset. The charts of $M$ whose domains are contained in $W$ form a smooth structure on the subspace $W$ of $M$. The smooth manifold $W$ of dimension $n$ is called an *open submanifold* of $M$.
1. Let $M$ and $N$ be smooth manifolds of the dimensions $m$ and $n$. The maps

   $$
   \varphi\times\psi\colon U\times V\to\mathbb{R}^m\times\mathbb{R}^n=\mathbb{R}^{m+n},\qquad(p,q)\mapsto(\varphi(p),\psi(q)),
   $$

   where $\varphi\colon U\to\varphi(U)$ is a chart of $M$ and $\psi\colon V\to\psi(V)$ is a chart of $N$, form a smooth atlas of the topological space $M\times N$. With the smooth structure defined by this atlas, $M\times N$ is a smooth manifold of dimension $m+n$, the *product* of $M$ and $N$.
1. Let $(M_k)_{k\in K}$ be a countable family of smooth manifolds of the same dimension $n$. The charts of all the manifolds $M_k$ form a smooth atlas of the sum $\bigsqcup_{k\in K}M_k$, which is a smooth manifold of dimension $n$ with the smooth structure defined by this atlas.
1. Let $E$ be a real vector space of finite dimension $n$, with the topology that is defined by the norms on $E$. The linear bijections $E\to\mathbb{R}^n$ form a smooth atlas of $E$. With the smooth structure defined by it, $E$ is a smooth manifold of dimension $n$. For $E=\mathbb{R}^n$ this structure consists of the smooth bijections $\varphi\colon U\to V$ between open
   subsets $U,V\subseteq\mathbb{R}^n$ for which $\varphi^{-1}$ is smooth.

:::

:::{prf:proof}
(1) The subspace $W$ is a Hausdorff space with a countable base by {prf:ref}`prop-hausdorff-permanence`(1) and {prf:ref}`prop-second-countable`(3). Let $\mathcal{A}_W$ be the set of the charts of $M$ whose domains are contained in $W$. These domains cover $W$ by {prf:ref}`prop-maximal-smooth-atlas`(4), so $\mathcal{A}_W$ is a smooth atlas of $W$. To show
that it is maximal, let $\varphi\colon U\to\varphi(U)$ be a chart of $W$ that is compatible with every chart in $\mathcal{A}_W$, and let $\psi\colon V\to\psi(V)$ be a chart of $M$. Then $\psi|_{V\cap W}$ belongs to $\mathcal{A}_W$ by {prf:ref}`prop-maximal-smooth-atlas`(3). The transition maps between $\varphi$ and $\psi$ are those between $\varphi$ and
$\psi|_{V\cap W}$, because $U\subseteq W$. So $\varphi$ is compatible with $\psi$. Hence $\varphi$ is a chart of $M$, and it belongs to $\mathcal{A}_W$.

(2) The product is a Hausdorff space with a countable base by {prf:ref}`prop-hausdorff-permanence`(3) and {prf:ref}`prop-second-countable`(3). The maps $\varphi\times\psi$ are homeomorphisms of open sets onto open sets, and their domains cover $M\times N$. The transition map from $\varphi\times\psi$ to $\varphi'\times\psi'$ is
$(x,y)\mapsto(\varphi'\varphi^{-1}(x),\psi'\psi^{-1}(y))$. It is smooth by {prf:ref}`prop-ck-maps`(2), (3), and (4), because the projections $(x,y)\mapsto x$ and $(x,y)\mapsto y$ are linear.

(3) The sum is a Hausdorff space by {prf:ref}`prop-hausdorff-permanence`(4), and it has a countable base by {prf:ref}`prop-basis-constructions`(3), because $K$ is countable. The manifolds $M_k$ are disjoint open subspaces of the sum. So their charts are charts of the sum, and two charts of different manifolds $M_k$ have disjoint domains.

(4) If $T\colon E\to\mathbb{R}^n$ is a linear bijection, then $x\mapsto|Tx|$ is a norm on $E$, and it defines the topology of $E$ ({prf:ref}`thm-finite-dimensional-norms`). So $T$ is a homeomorphism, and $E$ is a Hausdorff space with a countable base. The transition maps are linear bijections of $\mathbb{R}^n$, and these are smooth by
{prf:ref}`prop-ck-maps`(2). Let $E=\mathbb{R}^n$. The smooth atlas that consists only of the identity is contained in the atlas of all linear bijections, so it defines the same structure. By {prf:ref}`prop-maximal-smooth-atlas`(1) this structure is the set of the charts $\varphi$ that are compatible with the identity, that is, for which $\varphi$ and
$\varphi^{-1}$ are smooth.
:::

If an open set $U\subseteq M$ and an $n$-dimensional real vector space $E$ are given, a homeomorphism $\varphi$ of $U$ onto an open subset of $E$ is also used as a chart. It stands for the charts $T\circ\varphi$ with linear bijections $T\colon E\to\mathbb{R}^n$; any two of them are compatible by {prf:ref}`prop-smooth-manifold-constructions`(4).

(sec-spheres-projective-spaces)=
## Spheres and projective spaces

:::{prf:proposition} Spheres
:label: prop-sphere-smooth-structure

Let $n\ge0$, let $E$ be a real inner product space of dimension $n+1$, and let $S=\{x\in E:|x|=1\}$. For $v\in S$ let $v^\perp=\{x\in E:\langle x,v\rangle=0\}$, and let

$$
\sigma_v\colon S\setminus\{v\}\to v^\perp,\qquad\sigma_v(x)=\frac{x-\langle x,v\rangle v}{1-\langle x,v\rangle},
$$

be the stereographic projection from $v$.

1. The map $\sigma_v$ is a homeomorphism of $S\setminus\{v\}$ onto $v^\perp$, and its inverse is the map

   $$
   u\mapsto\frac{2u+(|u|^2-1)v}{|u|^2+1}.
   $$

1. The maps $T\circ\sigma_v$, where $v\in S$ and $T\colon v^\perp\to\mathbb{R}^n$ is a linear bijection, form a smooth atlas of $S$. With the smooth structure defined by it, $S$ is a compact smooth manifold of dimension $n$. In particular the sphere $S^n=\{x\in\mathbb{R}^{n+1}:|x|=1\}$ is a smooth manifold of dimension $n$.
1. For $v\in S$ and $u\in v^\perp\setminus\{0\}$ we have

   $$
   \sigma_{-v}(\sigma_v^{-1}(u))=\frac u{|u|^2}.
   $$

   For any linear bijection $T\colon v^\perp\to\mathbb{R}^n$ the two charts $T\circ\sigma_v$ and $T\circ\sigma_{-v}$ form a smooth atlas that defines the same smooth structure of $S$.

:::

:::{prf:proof}
(1) This is {prf:ref}`thm-one-point-sphere`(1).

(2) By (1) the maps $T\circ\sigma_v$ are $n$-dimensional charts of $S$. Every $x\in S$ is in the domain of $\sigma_{-x}$. Let $v,w\in S$, and let $T\colon v^\perp\to\mathbb{R}^n$ and $T'\colon w^\perp\to\mathbb{R}^n$ be linear bijections. The function $t\mapsto t^{-1}$ on $\mathbb{R}\setminus\{0\}$ is smooth by {prf:ref}`prop-inversion-differentiable`. The
formula for $\sigma_w$ defines a map $x\mapsto(1-\langle x,w\rangle)^{-1}(x-\langle x,w\rangle w)$ on the open set of all $x\in E$ with $\langle x,w\rangle\ne1$. It has values in $w^\perp$, and it is smooth by {prf:ref}`prop-ck-maps`(2), (3), and (4), because it is a product of a smooth function and an affine map. In the same way the formula in (1) for $\sigma_v^{-1}$
defines a smooth map $v^\perp\to E$. So the transition map $T'\circ\sigma_w\circ\sigma_v^{-1}\circ T^{-1}$ is a composite of smooth maps, and it is smooth on its open domain. Hence the maps $T\circ\sigma_v$ form a smooth atlas. The space $S$ is a Hausdorff space with a countable base, because it is a subspace of $E$ ({prf:ref}`prop-hausdorff-permanence`(1)
and {prf:ref}`prop-second-countable`(3)). It is compact by {prf:ref}`thm-heine-borel`(3), because it is closed and bounded.

(3) Let $x=\sigma_v^{-1}(u)$ and $c=\langle x,v\rangle$. By (1) we have $c=\frac{|u|^2-1}{|u|^2+1}$, and hence $x-cv=\frac{2u}{|u|^2+1}$ and $1+c=\frac{2|u|^2}{|u|^2+1}$. Since $\sigma_{-v}(x)=\frac{x-cv}{1+c}$, this gives the formula. The domains $S\setminus\{v\}$ and $S\setminus\{-v\}$ cover $S$. So the two charts form a smooth atlas, which is contained in the
atlas in (2). The last claim follows from {prf:ref}`prop-maximal-smooth-atlas`(1).
:::

:::{prf:proposition} Projective spaces
:label: prop-projective-space-smooth-structure

Let $n\ge0$, let $E$ be a real vector space of dimension $n+1$, and let $\mathbb{P}(E)$ be the projective space of $E$, that is, the set of the one-dimensional subspaces of $E$
({prf:ref}`def-projective-space`). For a linear functional $\lambda\ne0$ on $E$ let $U_\lambda$ be the set of all $L\in\mathbb{P}(E)$ that are not contained in the kernel of $\lambda$, let $H_\lambda=\{x\in E:\lambda(x)=1\}$, and let $\kappa_\lambda\colon U_\lambda\to H_\lambda$ be the bijection that
takes $L$ to the only point of $L\cap H_\lambda$.

1. There is exactly one structure of a smooth manifold of dimension $n$ on the set $\mathbb{P}(E)$ such that all maps $T\circ\kappa_\lambda\colon U_\lambda\to\mathbb{R}^n$ with $\lambda\ne0$ and an affine bijection $T\colon H_\lambda\to\mathbb{R}^n$ are charts. We have $\kappa_\mu(\kappa_\lambda^{-1}(x))=x/\mu(x)$ for $x\in H_\lambda$ with $\mu(x)\ne0$.
1. The map $\pi\colon E\setminus\{0\}\to\mathbb{P}(E)$, $\pi(x)=\mathbb{R}x$, is continuous. The space $\mathbb{P}(E)$ is compact, and for every inner product on $E$ the restriction of $\pi$ to the sphere $S=\{x\in E:|x|=1\}$ is a quotient map $S\to\mathbb{P}(E)$ with the fibres $\{x,-x\}$. In particular, for $n\ge1$, the space $\mathbb{P}(\mathbb{R}^{n+1})$ is the
   real projective space $\mathbb{RP}^n$ of {prf:ref}`ex-quotient-covering-maps`(4).

:::

:::{prf:proof}
(1) Every line $L$ belongs to $U_\lambda$ for some $\lambda$, and if $n+1$ linearly independent functionals are given, one of them is suitable. A line $L\in U_\lambda$ contains exactly one point $x$ with $\lambda(x)=1$. We have $L\in U_\mu$ if and only if $\mu(x)\ne0$, and then $x/\mu(x)$ is the point of $L\cap H_\mu$. This gives the formula.

We apply {prf:ref}`thm-smooth-structure-from-charts` to the maps $T\circ\kappa_\lambda$. The set $(T\circ\kappa_\lambda)(U_\lambda\cap U_\mu)$ consists of the points $T(x)$ with $x\in H_\lambda$ and $\mu(x)\ne0$. It is open, because $T^{-1}\colon\mathbb{R}^n\to E$ is an affine map, and hence $\mu\circ T^{-1}$ is continuous. An affine bijection $T'\colon H_\mu\to\mathbb{R}^n$ extends to an affine map
$E\to\mathbb{R}^n$. So the transition map $y\mapsto T'(T^{-1}(y)/\mu(T^{-1}(y)))$ is smooth by {prf:ref}`prop-ck-maps` and {prf:ref}`prop-inversion-differentiable`. The domains $U_\lambda$ of $n+1$ linearly independent functionals $\lambda$ cover $\mathbb{P}(E)$. Let $L_1,L_2\in\mathbb{P}(E)$ be different, and choose $\lambda_1$ and $\lambda_2$ with
$L_1\in U_{\lambda_1}$ and $L_2\in U_{\lambda_2}$. If $L_2\notin U_{\lambda_1}$ and $L_1\notin U_{\lambda_2}$, then $\lambda_1$ vanishes on $L_2$ but not on $L_1$, and $\lambda_2$ vanishes on $L_1$ but not on $L_2$. So $\lambda_1+\lambda_2$ does not vanish on $L_1$ or $L_2$. In all cases both lines belong to one set $U_\lambda$. By
{prf:ref}`thm-smooth-structure-from-charts` the maps $T\circ\kappa_\lambda$ define a smooth manifold. Its topology is the only one for which they are charts, and its smooth structure is the only maximal atlas that contains them ({prf:ref}`prop-maximal-smooth-atlas`(1)).

(2) The set $\pi^{-1}(U_\lambda)=\{x\in E:\lambda(x)\ne0\}$ is open, and on it $\kappa_\lambda(\pi(x))=x/\lambda(x)$ depends continuously on $x$. So $\pi$ is continuous. The sphere $S$ is compact by {prf:ref}`thm-heine-borel`(3), and $\pi(S)=\mathbb{P}(E)$, so $\mathbb{P}(E)$ is compact ({prf:ref}`prop-compact-sets`(3)). By {prf:ref}`thm-compact-to-hausdorff`(2)
the restriction $\pi|_S$ is a quotient map, because $\mathbb{P}(E)$ is a Hausdorff space. A line meets $S$ in two opposite points. The space $\mathbb{RP}^n$ is the quotient space of $S^n$ by the equivalence relation with the classes $\{x,-x\}$, so it is $\mathbb{P}(\mathbb{R}^{n+1})$ with the topology defined here.
:::

For $E=\mathbb{R}^{n+1}$ and $\lambda(x)=x_i$ the map $\kappa_\lambda$ takes the line through $x$ to the point $(x_1/x_i,\dots,x_{n+1}/x_i)$. If the coordinate $1$ in the place $i$ is omitted, one obtains the usual chart of $\mathbb{RP}^n$.

:::{prf:example} Examples and counterexamples
:label: ex-smooth-manifolds

1. The smooth manifolds of dimension $0$ are the countable discrete spaces. Indeed the domain of a nonempty $0$-dimensional chart is an open set with one point. Conversely, on a discrete space the maps $\{p\}\to\mathbb{R}^0$ form a smooth atlas, and together with the empty chart they are all $0$-dimensional charts. So every countable discrete space has exactly one smooth
   structure of dimension $0$.
1. Let $D$ be an uncountable discrete space and $n\ge0$. The space $D\times\mathbb{R}^n$ is a Hausdorff space, and the maps $\{d\}\times\mathbb{R}^n\to\mathbb{R}^n$, $(d,x)\mapsto x$, form a smooth atlas. It has uncountably many components $\{d\}\times\mathbb{R}^n$, so it has no countable base ({prf:ref}`prop-smooth-manifold-topology`(2)), and it is not a smooth
   manifold.
1. Let $M=(\mathbb{R}\setminus\{0\})\cup\{o_1,o_2\}$ with two different points $o_1,o_2\notin\mathbb{R}$. For $i=1,2$ let $U_i=(\mathbb{R}\setminus\{0\})\cup\{o_i\}$, and let $\varphi_i\colon U_i\to\mathbb{R}$ be the bijection with $\varphi_i(t)=t$ for $t\in\mathbb{R}\setminus\{0\}$ and $\varphi_i(o_i)=0$. By {prf:ref}`thm-smooth-structure-from-charts` these maps form a
   $1$-dimensional smooth atlas for a topology on $M$ with a countable base. Every neighbourhood of $o_1$ and every neighbourhood of $o_2$ contain all real numbers $t\ne0$ near $0$. So $M$, the *line with two origins*, is not a Hausdorff space, and it is not a smooth manifold.
1. The homeomorphism $\psi\colon\mathbb{R}\to\mathbb{R}$, $\psi(t)=t^3$, forms alone a smooth atlas of $\mathbb{R}$. The transition map $\mathrm{id}\circ\psi^{-1}$ from $\psi$ to the identity is the cube root, which is not differentiable at $0$. So the smooth structure defined by $\psi$ is different from the structure in {prf:ref}`prop-smooth-manifold-constructions`(4),
   although the topological space is the same.
1. Let $E$ be a real vector space of finite dimension $n$. The group $\mathrm{GL}(E)$ of the invertible linear maps $E\to E$ is an open subset of the vector space of all linear maps $E\to E$, by {prf:ref}`prop-inversion-differentiable`. So it is a smooth manifold of dimension $n^2$, an open submanifold of a vector space.

:::

The smooth structure in {prf:ref}`ex-smooth-manifolds`(4) is different from the usual one, but the two smooth manifolds are diffeomorphic ({prf:ref}`ex-smooth-maps`).

% history

Riemann introduced the notion of an $n$-fold extended manifold in his lecture of 1854, published
in 1868: the position of a point in such a manifold is determined by $n$ quantities (Part I of
{cite}`Riemann1868`). Weyl defined two-dimensional manifolds in his book of 1913 on Riemann
surfaces, by neighbourhoods that are mapped one-to-one onto the interior of a disc (§4 of
{cite}`Weyl1913`). In the same book he defines a Riemann surface as a surface for which it is
given which functions are regular at a point, with conditions on these functions. He says that
this view of the notion was first developed, in an intuitive form, by Klein in 1882, and that the
most general notion is probably first found explicitly in a paper of Koebe of 1908 (§7, pp. 35–36
of {cite}`Weyl1913`). In an address of 1937 Whitney describes a differentiable manifold of any
dimension as a space covered by regions with coordinate systems that are related by differentiable
transformations with nonvanishing Jacobian; there, differentiable means continuously
differentiable (§1, p. 785 of {cite}`Whitney1937`).

The definition of the smooth structure as a maximal atlas on a Hausdorff space with a countable
base is taken here from the textbook of Lee, and so are most statements of this page (Chapter 1 of
{cite}`Lee2013`). Lang defines manifolds of class $C^p$ modelled on Banach spaces, in the first
place as sets with charts and without a separation axiom (Chapter II, §1 of {cite}`Lang1999`).

% formalisation-note

Mathlib defines manifolds in the folder `Mathlib/Geometry/Manifold`, by Sébastien Gouëzel and others, in much greater generality. A manifold is modelled there on a space $H$ with a map into a normed space over a field such as $\mathbb{R}$ or $\mathbb{C}$, a model with corners. So boundaries and corners are allowed, the normed space may have infinite dimension, and the maps may be of class $C^k$ or analytic. A
topological space with a chosen atlas is called `ChartedSpace`, and the condition that the transition maps are differentiable is `IsManifold`. The Hausdorff property and a countable base are not a part of these definitions; they are added as hypotheses to the theorems that need them. The stereographic projections and the smooth
structure of the sphere are in `Instances/Sphere.lean`, by Heather Macbeth. The smooth structures of projective spaces and of the sum of a family of manifolds were not found in Mathlib. They are formalised in Tau Ceti by the Tau Ceti contributors, in the files `Projectivization.lean` and `Sigma.lean` of the folder `TauCeti/Geometry/Manifold/Instances`.
