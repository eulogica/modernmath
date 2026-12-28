(sec-deck-transformations)=
# Group actions and deck transformations

The integers act on the real line by translations, and the orbit space is a circle. The projection of the line onto the circle is a covering map, and its fibres are the orbits. More generally let a group $G$ act on a space $E$ in such a way that every point has a neighbourhood that is disjoint from all its other translates. The projection of $E$ onto the orbit space is then a covering map, and it is called a quotient covering map here ({prf:ref}`def-quotient-covering-map`). {prf:ref}`prop-quotient-covering-maps` characterises these maps among all covering maps, and {prf:ref}`prop-discrete-kernel-covering` shows that the surjective homomorphisms of topological groups that are covering maps are of this kind.

Conversely every covering map $p\colon E\to X$ has a group of symmetries, the homeomorphisms $h$ of $E$ with $p\circ h=p$, which are called deck transformations ({prf:ref}`def-deck-transformation`). If $E$ is connected, a surjective covering map is a quotient covering map if and only if its deck transformations act transitively on the fibres ({prf:ref}`prop-deck-transformations`).

The last part of the page is about fundamental groups. If $p\colon E\to X$ is a quotient covering map with the group $G$ and $E$ is simply connected, then $\pi_1(X,x)$ is isomorphic to $G$ ({prf:ref}`thm-fundamental-group-orbit-space`). For an arbitrary covering map of a path-connected space $E$ onto a locally path-connected space $X$, the group of deck transformations can be computed from the subgroup $p_*\pi_1(E,e)$ of $\pi_1(X,x)$ ({prf:ref}`thm-deck-transformation-group`). As an application the fundamental groups of the real projective spaces are determined in {prf:ref}`cor-projective-space-fundamental-group`.

Covering maps, sheets, and fibres are treated on [](#sec-covering-maps). The action $(e,\alpha)\mapsto e\cdot\alpha$ of the fundamental group on a fibre is that of {prf:ref}`thm-monodromy-functor`. It is an action from the right, while the groups of homeomorphisms act from the left. A group $G$ acts on a topological space $E$ by homeomorphisms if the map $e\mapsto ge$ is continuous for every $g\in G$. The orbit space $G\backslash E$ has the quotient topology.

## Quotient covering maps

:::{prf:definition} Quotient covering map
:label: def-quotient-covering-map

Let a group $G$ act by homeomorphisms on a topological space $E$. A map $p\colon E\to X$ to a topological space $X$ is a *quotient covering map* with the group $G$ if it has the following properties.

- (a) The map $p$ is a quotient map.
- (b) Two points of $E$ have the same image under $p$ if and only if they belong to the same orbit of $G$.
- (c) Every point of $E$ has a neighbourhood $U$ with $gU\cap U=\varnothing$ for every $g\in G$ different from the identity.

:::

A quotient covering map with the group $G$ is also called a principal covering. The name *properly discontinuous* is also used for actions with the property (c), but it has another meaning in {prf:ref}`def-properly-discontinuous-action`.

:::{prf:proposition} Properties of quotient covering maps
:label: prop-quotient-covering-maps

Let a group $G$ act by homeomorphisms on a topological space $E$, and let $p\colon E\to X$ be a map to a topological space.

1. Let $p$ be a quotient covering map with the group $G$, and let $U\subseteq E$ be an open set with $gU\cap U=\varnothing$ for every $g\in G$ different from the identity. The set $p(U)$ is open and evenly covered by $p$, and the sets $gU$ with $g\in G$ are sheets over $p(U)$. In particular $p$ is a surjective covering map.
1. The map $p$ is a quotient covering map with the group $G$ if and only if it is a surjective covering map, $G$ acts freely on $E$, and the fibres of $p$ are the orbits of $G$.
1. Let $p$ be a quotient covering map with the group $G$ and $e\in E$. The map $g\mapsto ge$ is a bijection from $G$ onto the fibre of $p$ that contains $e$. So the number of sheets of $p$ over every point of $X$ is the cardinality of $G$.
1. If every point of $E$ has a neighbourhood as in {prf:ref}`def-quotient-covering-map`(c), the projection $E\to G\backslash E$ onto the orbit space is a quotient covering map with the group $G$. If $p$ is another quotient covering map with the group $G$, then $p(e)\mapsto Ge$ is a homeomorphism from $X$ onto $G\backslash E$.

:::

:::{prf:proof}
(1) If $V\subseteq E$ is open, then $p^{-1}(p(V))=\bigcup_{g\in G}gV$ by the property (b), and this set is open. So $p(V)$ is open, because $p$ is a quotient map. Hence $p$ is an open map. In particular $p(U)$ is open, and its inverse image is the union of the open sets $gU$. If $g\ne h$, then $gU\cap hU=h(h^{-1}gU\cap U)=\varnothing$. Let $u,v\in gU$ be points with $p(u)=p(v)$. There is an $h\in G$ with $v=hu$. Then $v\in hgU\cap gU$, so $hg=g$ and $v=u$. So the restriction of $p$ to $gU$ is injective. It is also continuous and open, and its image is $p(gU)=p(U)$. Therefore it is a homeomorphism from $gU$ onto $p(U)$. By the property (c) every point of $E$ has an open neighbourhood $U$ as above, and $p$ is surjective. So $p$ is a covering map.

(2) Let $p$ be a quotient covering map with the group $G$. It is a surjective covering map by (1), and its fibres are the orbits by the property (b). If $ge=e$ and $U$ is a neighbourhood of $e$ as in the property (c), then $e\in gU\cap U$, so $g$ is the identity. Conversely let $p$ be a surjective covering map whose fibres are the orbits of $G$, and let $G$ act freely. The map $p$ is a quotient map by {prf:ref}`prop-covering-map-properties`(3), and the property (b) holds. Let $e\in E$, let $W$ be an evenly covered neighbourhood of $p(e)$, and let $U$ be the sheet over $W$ that contains $e$. If $g\in G$ and $v\in gU\cap U$, then $v=gu$ for some $u\in U$. We have $p(u)=p(v)$, and $p$ is injective on $U$, so $u=v$ and $gv=v$. Hence $g$ is the identity.

(3) By the property (b) the fibre is the orbit of $e$, and by (2) the action is free.

(4) The projection is a quotient map by the definition of the topology of $G\backslash E$, and the property (b) is clear. If $p$ is a quotient covering map with the group $G$, it identifies the same points as the projection. So the second assertion holds by {prf:ref}`prop-quotient-maps`.
:::

The condition in (4) holds if a group acts freely and properly discontinuously on a locally compact Hausdorff space ({prf:ref}`thm-properly-discontinuous-covering`), and also if a finite group acts freely on a Hausdorff space ({prf:ref}`thm-covering-homotopy`).

:::{prf:proposition} Homomorphisms with a discrete kernel
:label: prop-discrete-kernel-covering

Let $E$ be a topological group. The spaces of cosets have the quotient topology ({prf:ref}`def-quotient-space`).

1. Let $\Gamma$ be a discrete subgroup of $E$. The projection of $E$ onto the space $E/\Gamma$ of left cosets is a quotient covering map with the group $\Gamma$, which acts on $E$ by $(\gamma,x)\mapsto x\gamma^{-1}$. The projection of $E$ onto the space $\Gamma\backslash E$ of right cosets is a quotient covering map with the group $\Gamma$, which acts by $(\gamma,x)\mapsto\gamma x$.
1. Let $f\colon E\to H$ be a homomorphism to a topological group $H$, and let $N$ be its kernel. The map $f$ is a surjective covering map if and only if it is a quotient map and $N$ is discrete. In this case $f$ is a quotient covering map with the group $N$, which acts on $E$ by $(n,x)\mapsto nx$.

:::

:::{prf:proof}
(1) The projection $E\to E/\Gamma$ is a covering map by {prf:ref}`prop-discrete-subgroup-covering`, and it is surjective. The action $(\gamma,x)\mapsto x\gamma^{-1}$ is free and by homeomorphisms, and its orbits are the left cosets of $\Gamma$. So the first assertion holds by {prf:ref}`prop-quotient-covering-maps`(2). The homeomorphism $x\mapsto x^{-1}$ of $E$ maps the left coset $x\Gamma$ onto the right coset $\Gamma x^{-1}$, and it maps $x\gamma^{-1}$ to $\gamma x^{-1}$. This gives the second assertion.

(2) Let $f$ be a quotient map and let $N$ be discrete. We have $f(x)=f(y)$ if and only if $yx^{-1}\in N$, that is, if and only if $x$ and $y$ belong to the same right coset of $N$. So $f$ is the composite of the projection $E\to N\backslash E$ and a homeomorphism $N\backslash E\to H$ ({prf:ref}`prop-quotient-maps`). By (1) and {prf:ref}`prop-covering-map-constructions`(2) it is a surjective covering map, and it is a quotient covering map by {prf:ref}`prop-quotient-covering-maps`(2). Conversely a surjective covering map is a quotient map by {prf:ref}`prop-covering-map-properties`(3), and its fibres are discrete by {prf:ref}`prop-local-triviality`(1). The kernel $N$ is a fibre of $f$.
:::

:::{prf:example} Quotient covering maps
:label: ex-quotient-covering-maps

1. Let $p>0$ be a real number. The projection $\pi_p\colon\mathbb{R}\to\mathbb{T}_p$ ({prf:ref}`def-circle-group`) is a quotient covering map with the group $p\mathbb{Z}$, which acts by translations. This is a case of {prf:ref}`prop-discrete-kernel-covering`(1).
1. Let $n\ne0$ be an integer. The homomorphism $\mathbb{T}_p\to\mathbb{T}_p$, $u\mapsto nu$, is a quotient covering map with the group of the $u\in\mathbb{T}_p$ with $nu=0$, which acts by translations. This group has $|n|$ elements by {prf:ref}`prop-circle-torsion`(2), because $nu=0$ if and only if $|n|u=0$. The space $\mathbb{T}_p$ is compact and Hausdorff ({prf:ref}`thm-circle-topology`(2)). So the group is discrete, and the homomorphism, which is continuous and surjective, is a quotient map ({prf:ref}`thm-compact-to-hausdorff`(2)). The assertion follows from {prf:ref}`prop-discrete-kernel-covering`(2).
1. The exponential function $\mathbb{C}\to\mathbb{C}^\times$ is a surjective covering map ({prf:ref}`ex-covering-maps`) and a homomorphism. By {prf:ref}`prop-discrete-kernel-covering`(2) it is a quotient covering map with the group $2\pi i\mathbb{Z}$, which acts on $\mathbb{C}$ by translations. In the same way the map $z\mapsto z^n$ on $\mathbb{C}^\times$ is a quotient covering map for every integer $n\ne0$, with the group of the $|n|$-th roots of unity, which acts by multiplication.
1. For $n\ge1$ the group $\{1,-1\}$ acts freely on the sphere $S^n=\{x\in\mathbb{R}^{n+1}:\|x\|=1\}$ by multiplication. The orbit space is the *real projective space* $\mathbb{RP}^n$. The projection $S^n\to\mathbb{RP}^n$ is a quotient covering map with two sheets, by {prf:ref}`thm-covering-homotopy` and {prf:ref}`prop-quotient-covering-maps`(2).
1. Let $\theta$ be an irrational number. The group $\mathbb{Z}$ acts on $\mathbb{R}/\mathbb{Z}$ by $(n,u)\mapsto u+(n\theta+\mathbb{Z})$. This action is free, but the projection of $\mathbb{R}/\mathbb{Z}$ onto the orbit space is not a covering map, because the fibres of a covering map are discrete ({prf:ref}`prop-local-triviality`(1)). Indeed every orbit is dense by {prf:ref}`thm-circle-dense-subgroups`(2). If $u$ belongs to an orbit and $W$ is an open set that contains $u$, then $W\setminus\{u\}$ is a nonempty open set, so it contains another point of the orbit.

:::

Every line through the origin of $\mathbb{R}^{n+1}$ meets the sphere $S^n$ in two opposite points. So the points of the space
$\mathbb{RP}^n$ in (4) correspond to the points of the projective space $\mathbb{P}^n(\mathbb{R})$ of {prf:ref}`def-projective-space`.

## Deck transformations

:::{prf:definition} Deck transformation
:label: def-deck-transformation

Let $p\colon E\to X$ be a map of topological spaces. A *deck transformation* of $p$ is a homeomorphism $h\colon E\to E$ with $p\circ h=p$. The deck transformations of $p$ form a group $\operatorname{Aut}(p)$ under composition, and this group acts on $E$ and on every fibre of $p$. A covering map $p$ is *normal* if $\operatorname{Aut}(p)$ acts transitively on every fibre of $p$.
:::

Normal covering maps are also called regular covering maps.

:::{prf:proposition} Properties of deck transformations
:label: prop-deck-transformations

Let $p\colon E\to X$ be a covering map with a connected space $E$.

1. If two deck transformations of $p$ agree at one point of $E$, they are equal. Every point of $E$ has a neighbourhood $U$ with $hU\cap U=\varnothing$ for every deck transformation $h$ different from the identity.
1. If $p$ is a quotient covering map with a group $G$, then $p$ is normal, and the map that sends $g\in G$ to the homeomorphism $e\mapsto ge$ is an isomorphism from $G$ onto $\operatorname{Aut}(p)$.
1. If $p$ is surjective, it is normal if and only if it is a quotient covering map with the group $\operatorname{Aut}(p)$. In this case $X$ is homeomorphic to the orbit space $\operatorname{Aut}(p)\backslash E$.

:::

:::{prf:proof}
(1) Deck transformations are lifts of the map $p$ through $p$. So the first assertion is a case of {prf:ref}`thm-uniqueness-of-lifts`(1). Let $e\in E$, let $W$ be an evenly covered neighbourhood of $p(e)$, and let $U$ be the sheet over $W$ that contains $e$. If $h$ is a deck transformation and $h(u)\in U$ for some $u\in U$, then $h(u)=u$, because $p(h(u))=p(u)$ and $p$ is injective on $U$. So $h$ is the identity by the first assertion.

(2) The map $e\mapsto ge$ is a deck transformation, because $p(ge)=p(e)$. The assignment is a homomorphism, and it is injective, because $G$ acts freely on the space $E$, which is not empty ({prf:ref}`prop-quotient-covering-maps`(2)). Let $h$ be a deck transformation and $e\in E$. Since $p(h(e))=p(e)$, there is a $g\in G$ with $h(e)=ge$. By (1) $h$ is the map $e'\mapsto ge'$. The fibres of $p$ are the orbits of $G$, so $p$ is normal.

(3) By (1) the group $\operatorname{Aut}(p)$ acts freely on $E$. If $p$ is normal and surjective, the fibres of $p$ are the orbits of $\operatorname{Aut}(p)$. So $p$ is a quotient covering map by {prf:ref}`prop-quotient-covering-maps`(2), and the last assertion is {prf:ref}`prop-quotient-covering-maps`(4). The converse is contained in (2).
:::

## Fundamental groups

:::{prf:theorem} Fundamental group of an orbit space
:label: thm-fundamental-group-orbit-space

Let $p\colon E\to X$ be a quotient covering map with the group $G$, let $e\in E$, and let $x=p(e)$.

1. We have $(ge')\cdot[\gamma]=g(e'\cdot[\gamma])$ for every $g\in G$, every path $\gamma$ in $X$, and every point $e'$ of the fibre of $p$ over $\gamma(0)$.
1. For every $\alpha\in\pi_1(X,x)$ there is exactly one element $\varphi_e(\alpha)$ of $G$ with $e\cdot\alpha=\varphi_e(\alpha)e$. The map $\varphi_e\colon\pi_1(X,x)\to G$ is a homomorphism, and its kernel is $p_*\pi_1(E,e)$.
1. If $E$ is path-connected, $\varphi_e$ is surjective. So $p_*\pi_1(E,e)$ is a normal subgroup of $\pi_1(X,x)$, and the quotient group is isomorphic to $G$.
1. If $E$ is path-connected, $\varphi_e$ is an isomorphism if and only if $E$ is simply connected.
1. We have $\varphi_{ge}(\alpha)=g\varphi_e(\alpha)g^{-1}$ for all $g\in G$ and $\alpha\in\pi_1(X,x)$. So if $G$ is commutative, $\varphi_e$ is the same homomorphism for all points $e$ of the fibre over $x$.

:::

:::{prf:proof}
(1) If $\Gamma$ is the lift of $\gamma$ with the initial point $e'$, then $s\mapsto g\Gamma(s)$ is a lift of $\gamma$, because $p(g\Gamma(s))=p(\Gamma(s))$. Its initial point is $ge'$ and its end point is $g(e'\cdot[\gamma])$.

(2) The point $e\cdot\alpha$ belongs to the fibre over $x$. So there is exactly one such element $\varphi_e(\alpha)$ by {prf:ref}`prop-quotient-covering-maps`(3). For $\alpha,\beta\in\pi_1(X,x)$ we have
$$
e\cdot(\alpha\beta)=(e\cdot\alpha)\cdot\beta=(\varphi_e(\alpha)e)\cdot\beta=\varphi_e(\alpha)(e\cdot\beta)=\varphi_e(\alpha)\varphi_e(\beta)e
$$
by {prf:ref}`thm-monodromy-functor`(1) and by (1). Hence $\varphi_e(\alpha\beta)=\varphi_e(\alpha)\varphi_e(\beta)$. The kernel of $\varphi_e$ consists of the $\alpha$ with $e\cdot\alpha=e$, and this is the subgroup $p_*\pi_1(E,e)$ by {prf:ref}`thm-covering-fundamental-group`(3).

(3) Let $g\in G$. The points $e$ and $ge$ belong to the same path component of $E$. So there is an $\alpha\in\pi_1(X,x)$ with $e\cdot\alpha=ge$ by {prf:ref}`thm-monodromy-functor`(3), that is, $\varphi_e(\alpha)=g$.

(4) By (2) and (3) $\varphi_e$ is an isomorphism if and only if $p_*\pi_1(E,e)$ is trivial. The homomorphism $p_*$ is injective by {prf:ref}`thm-covering-fundamental-group`(1), so this means that $\pi_1(E,e)$ is trivial. This holds for one point $e$ of the path-connected space $E$ if and only if it holds for all.

(5) By (1) we have $(ge)\cdot\alpha=g(e\cdot\alpha)=g\varphi_e(\alpha)e=g\varphi_e(\alpha)g^{-1}(ge)$. If $G$ is commutative, then $\varphi_{ge}=\varphi_e$ for every $g\in G$, and the points $ge$ are all the points of the fibre over $x$.
:::

:::{prf:theorem} Group of deck transformations
:label: thm-deck-transformation-group

Let $p\colon E\to X$ be a covering map with a path-connected space $E$ and a locally path-connected space $X$. Let $e\in E$, let $x=p(e)$, let $H=p_*\pi_1(E,e)$, and let $N=\{\alpha\in\pi_1(X,x):\alpha^{-1}H\alpha=H\}$ be the normaliser of $H$ in $\pi_1(X,x)$.

1. Let $e'$ be a point of the fibre over $x$. There is a deck transformation $h$ of $p$ with $h(e)=e'$ if and only if $p_*\pi_1(E,e')=H$.
1. For every $\alpha\in N$ there is exactly one deck transformation $h_\alpha$ of $p$ with $h_\alpha(e)=e\cdot\alpha$. The map $\alpha\mapsto h_\alpha$ is a surjective homomorphism $N\to\operatorname{Aut}(p)$ with the kernel $H$. So $\operatorname{Aut}(p)$ is isomorphic to $N/H$.
1. The covering map $p$ is normal if and only if $H$ is a normal subgroup of $\pi_1(X,x)$. In this case $\operatorname{Aut}(p)$ is isomorphic to $\pi_1(X,x)/H$.
1. If $E$ is simply connected, $p$ is normal and $\operatorname{Aut}(p)$ is isomorphic to $\pi_1(X,x)$.

:::

:::{prf:proof}
The space $E$ is locally path-connected by {prf:ref}`prop-covering-map-properties`(4). So the lifting criterion ({prf:ref}`thm-lifting-criterion`(1)) applies to the lifts of $p$ through $p$. Such lifts are determined by their value at one point ({prf:ref}`thm-uniqueness-of-lifts`(1)).

(1) If $h$ is a deck transformation with $h(e)=e'$, then $h_*\pi_1(E,e)=\pi_1(E,e')$, and $p_*\pi_1(E,e')=(p\circ h)_*\pi_1(E,e)=H$ ({prf:ref}`prop-homotopy-groups-functorial`(1)). Conversely let $p_*\pi_1(E,e')=H$. By the lifting criterion there are continuous maps $h,k\colon E\to E$ with $p\circ h=p=p\circ k$, $h(e)=e'$, and $k(e')=e$. The maps $k\circ h$ and $h\circ k$ are lifts of $p$ that fix the points $e$ and $e'$, so both are the identity. Hence $h$ is a deck transformation.

(2) For $\alpha\in N$ we have $p_*\pi_1(E,e\cdot\alpha)=\alpha^{-1}H\alpha=H$ by {prf:ref}`thm-covering-fundamental-group`(3). So $h_\alpha$ exists by (1), and it is unique by {prf:ref}`prop-deck-transformations`(1). If $h$ is a deck transformation and $\Gamma$ a lift of a loop $\gamma$ at $x$ with the initial point $e$, then $h\circ\Gamma$ is the lift of $\gamma$ with the initial point $h(e)$. Hence $h(e\cdot\beta)=h(e)\cdot\beta$ for every $\beta\in\pi_1(X,x)$. For $\alpha,\beta\in N$ this gives
$$
h_\alpha(h_\beta(e))=h_\alpha(e\cdot\beta)=h_\alpha(e)\cdot\beta=(e\cdot\alpha)\cdot\beta=e\cdot(\alpha\beta)=h_{\alpha\beta}(e),
$$
so $h_\alpha\circ h_\beta=h_{\alpha\beta}$. The kernel consists of the $\alpha\in N$ with $e\cdot\alpha=e$, which are the elements of $H$ ({prf:ref}`thm-covering-fundamental-group`(3)). Let $h$ be a deck transformation. Since $E$ is path-connected, there is an $\alpha\in\pi_1(X,x)$ with $h(e)=e\cdot\alpha$ ({prf:ref}`thm-monodromy-functor`(3)). By (1) we have $H=p_*\pi_1(E,e\cdot\alpha)=\alpha^{-1}H\alpha$, so $\alpha\in N$ and $h=h_\alpha$.

(3) The fibre over $x$ consists of the points $e\cdot\alpha$ with $\alpha\in\pi_1(X,x)$. By (1) and {prf:ref}`thm-covering-fundamental-group`(3) $\operatorname{Aut}(p)$ acts transitively on it if and only if $\alpha^{-1}H\alpha=H$ for all $\alpha\in\pi_1(X,x)$, that is, if $H$ is a normal subgroup. In this case let $e_1$ and $e_2$ be points of a fibre over another point $y$. Let $\Gamma$ be a path in $E$ from $e$ to $e_1$, and let $\gamma=p\circ\Gamma$. By {prf:ref}`thm-monodromy-functor`(1) there is a point $e'$ of the fibre over $x$ with $e'\cdot[\gamma]=e_2$. Let $h$ be a deck transformation with $h(e)=e'$. The path $h\circ\Gamma$ is the lift of $\gamma$ with the initial point $e'$, so $h(e_1)=e'\cdot[\gamma]=e_2$. Therefore $p$ is normal. The last assertion follows from (2), since $N=\pi_1(X,x)$.

(4) In this case $H$ is trivial.
:::

:::{prf:corollary} Real projective spaces
:label: cor-projective-space-fundamental-group

Let $n\ge2$ and $x\in\mathbb{RP}^n$. The group $\pi_1(\mathbb{RP}^n,x)$ has two elements. A loop in $\mathbb{RP}^n$ at $x$ is homotopic to the constant loop if and only if its lifts to $S^n$ are loops. The projection $S^n\to\mathbb{RP}^n$ induces isomorphisms of the homotopy groups $\pi_k$ for $k\ge2$.
:::

:::{prf:proof}
The sphere $S^n$ is simply connected by {prf:ref}`thm-spheres-connected`. The projection is a quotient covering map with the group $\{1,-1\}$ ({prf:ref}`ex-quotient-covering-maps`(4)), so the first assertion holds by {prf:ref}`thm-fundamental-group-orbit-space`(4). The isomorphism maps the class of a loop to $1$ if and only if the lifts of the loop are loops. The last assertion is a case of {prf:ref}`thm-covering-fundamental-group`(2).
:::

% history

Weyl treated the regular covering surfaces in his book of 1913 on Riemann surfaces. An unbranched
and unbounded covering surface is usually called regular, he writes, if two curves on it with the
same projection are always both closed or both not closed. For such a surface he constructs, for
any two points with the same projection, a homeomorphism that preserves the projections and maps
the one point to the other, by lifting curves. He gives these maps the name *Decktransformationen*
and studies the group that they form. The universal covering surface is regular, and Weyl remarks
that the group of its deck transformations is an invariant of the surface (§9, pp. 49–50 of
{cite}`Weyl1913`). This is the group of {prf:ref}`thm-deck-transformation-group`(4).

Hopf used Weyl's notions for manifolds of higher dimension in 1926. He considers the manifolds of
constant curvature in which every geodesic can be prolonged indefinitely, and he shows that they
are the orbit spaces of spheres, Euclidean spaces, and hyperbolic spaces by discontinuous groups
of motions without fixed points. These groups consist of the deck transformations of the universal
covering space. Hopf credits the result essentially to Killing (pp. 313–318 of {cite}`Hopf1925`).

The computation of the group of deck transformations from the fundamental group is contained in
the textbooks of Munkres (Section 81 of {cite}`Munkres2000`) and Hatcher (Section 1.3 of
{cite}`Hatcher2002`). For quotient covering maps the text follows tom Dieck, who calls them
principal coverings and derives the fundamental group of the base from the exact sequence of a
covering map (Sections 3.1 and 3.2 of {cite}`tomDieck2008`). The projection of a topological group
onto the space of the cosets of a discrete subgroup is among the first examples of covering maps
in the book of Spanier (Chapter 2, Section 1 of {cite}`Spanier1966`).

% formalisation-note

Quotient covering maps are formalised in Mathlib by Junyan Xu, in the file `Topology/Covering/Quotient.lean`, and the examples of the circle and of the punctured plane are in `Topology/Covering/AddCircle.lean` and `Analysis/Complex/CoveringMap.lean`. The relation with the fundamental group is at the end of the file `Topology/Homotopy/Lifting.lean`. The groups of deck transformations are defined by Kim Morrison in `Topology/Covering/Deck.lean`. This file contains the definition of the group and its action, but no result on covering maps. {prf:ref}`thm-deck-transformation-group`, the notion of a normal covering map, and the real projective spaces are not in these files.
