(sec-smooth-vector-bundles)=
# Smooth vector bundles

A smooth vector bundle over a smooth manifold $M$ is a family of vector spaces that depends smoothly on the point of $M$. The tangent spaces of $M$
form such a bundle, and so do their dual spaces, and the normal spaces of a submanifold. This page builds the smooth theory on the
topological one of [](#sec-vector-bundles) and [](#sec-vector-bundle-constructions). It shows that the total space is a smooth manifold, that linear algebra can be done with smooth bundles,
that maps between sections which are linear over the smooth functions come from linear maps of the fibres, that kernels and images of constant rank are
smooth bundles, and that every subbundle has a complement. The last part treats normal bundles.

This page contains the following statements.

* {prf:ref}`def-smooth-vector-bundle`: smooth atlases, sections, and homomorphisms.
* {prf:ref}`prop-total-space-smooth-vector-bundle`: the total space as a smooth manifold.
* {prf:ref}`thm-smooth-vector-bundle-from-trivialisations`: smooth vector bundles from trivialisations and from coordinate changes.
* {prf:ref}`prop-smooth-sections-frames`: smooth sections and frames.
* {prf:ref}`prop-existence-smooth-sections`: extension of smooth sections.
* {prf:ref}`prop-smooth-bundle-homomorphisms`: smooth homomorphisms and isomorphisms.
* {prf:ref}`thm-operations-smooth-vector-bundles`: sums, duals, bundles of maps, tensor products, and pullbacks.
* {prf:ref}`prop-tangent-cotangent-bundle`: the tangent bundle and the cotangent bundle.
* {prf:ref}`thm-tensoriality`: maps of sections that are linear over the smooth functions.
* {prf:ref}`def-smooth-subbundle`: smooth subbundles.
* {prf:ref}`thm-smooth-subbundles`: criteria, quotients, kernels, and images.
* {prf:ref}`thm-smooth-bundle-metrics`: smooth metrics and orthonormal frames.
* {prf:ref}`cor-smooth-complements`: complements, and subbundles of trivial bundles.
* {prf:ref}`prop-normal-bundle`: normal bundles.
* {prf:ref}`ex-smooth-vector-bundles`: spheres, the Möbius bundle, and the tautological line bundle.

Let $\mathbb{K}$ be $\mathbb{R}$ or $\mathbb{C}$. Complex vector spaces of finite dimension are also regarded as real vector spaces, so that smooth maps with values in them are defined.
$M$ is a smooth manifold of dimension $m$ ({prf:ref}`def-smooth-manifold`), and $C^\infty(M,\mathbb{K})$ is the ring of the smooth functions $M\to\mathbb{K}$. All vector bundles have a finite rank. As in {prf:ref}`def-vector-bundle`, $\hat h$ is the second component of
a local trivialisation $h$, and the coordinate change from $h$ to $h'$ is the map $g$ with $\hat h'(e)=g(b)\hat h(e)$ for $e\in E_b$. Partitions of unity, and with them the countable base of $M$, are used in {prf:ref}`prop-existence-smooth-sections`(1), {prf:ref}`thm-smooth-bundle-metrics`(1), and {prf:ref}`cor-smooth-complements`(2). The other constructions are local.

(sec-smooth-atlases-of-vector-bundles)=
## Smooth atlases and the total space

:::{prf:definition} Smooth vector bundles
:label: def-smooth-vector-bundle

Let $p\colon E\to M$ be a vector bundle of finite rank over a smooth manifold $M$, with fibre $F$ over $\mathbb{K}$.

1. A vector bundle atlas $\mathcal{A}$ for $p$ is *smooth* if for all $h,h'\in\mathcal{A}$, over $U$ and $U'$, the coordinate change $g\colon U\cap U'\to\mathcal{L}(F)$ from $h$ to $h'$ is smooth. The vector bundle $p$ with a smooth atlas is a *smooth vector bundle*. Two smooth atlases define the same smooth vector bundle if their union is a smooth atlas.
1. A linear local trivialisation $h$ of $p$ with fibre $F$ is a *smooth local trivialisation* if $\mathcal{A}\cup\{h\}$ is a smooth atlas.
1. Let $W\subseteq M$ be open. A section $s$ of $p$ over $W$ is *smooth* if for every smooth local trivialisation $h$, over $U$, the map $W\cap U\to F$, $b\mapsto\hat h(s(b))$, is smooth. The set of the smooth sections over $W$ is denoted by $\Gamma(W,E)$, and $\Gamma(E)=\Gamma(M,E)$.
1. Let $p'\colon E'\to M$ be another smooth vector bundle over $\mathbb{K}$, with fibre $F'$. A *smooth homomorphism* from $E$ to $E'$ is a homomorphism $u\colon E\to E'$ of vector bundles such that for all smooth local trivialisations $h$ of $p$ and $h'$ of $p'$, over $U$ and $U'$, the map $T\colon U\cap U'\to\mathcal{L}(F,F')$ with $\hat h'(u(e))=T(p(e))\hat h(e)$ is
   smooth. A *smooth isomorphism* is a bijective smooth homomorphism whose inverse is a smooth homomorphism. The smooth vector bundle $E$ is *smoothly trivial* if it is smoothly isomorphic to the product bundle $M\times F$ with the atlas whose only element is the identity map.

:::

:::{prf:proposition} The total space
:label: prop-total-space-smooth-vector-bundle

Let $p\colon E\to M$ be a smooth vector bundle with fibre $F$ over $\mathbb{K}$, and let $\mathcal{A}$ be its atlas.

1. The set of all smooth local trivialisations of $p$ is a smooth atlas, and it is the largest one that contains $\mathcal{A}$. In the definition of a smooth section and of a smooth homomorphism it is enough to consider the elements of the given atlases.
1. The space $E$ has exactly one structure of a smooth manifold for which all smooth local trivialisations $h\colon p^{-1}(U)\to U\times F$ are diffeomorphisms. A linear local trivialisation of $p$ with fibre $F$ is smooth if and only if it is a diffeomorphism.
1. The dimension of $E$ is $m+\dim_{\mathbb{R}}F$. The map $p$ is a submersion, and every fibre $E_b$ is a closed embedded submanifold of $E$, whose smooth structure is that of a vector space.
1. A section of $p$ over an open set $W$ is smooth if and only if it is a smooth map $W\to E$. A map $u\colon E\to E'$ into another smooth vector bundle over $M$ that is linear on the fibres and satisfies $p'\circ u=p$ is a smooth homomorphism if and only if it is a smooth map.

:::

:::{prf:proof}
(1) Coordinate changes satisfy $g_{hh''}=g_{h'h''}g_{hh'}$ on the common domain, where $g_{hh'}$ is the coordinate change from $h$ to $h'$. Let $h_1$ and $h_2$ be smooth local trivialisations. Every point of their common domain lies in the domain of some $h\in\mathcal{A}$, and near it $g_{h_1h_2}=g_{hh_2}g_{h_1h}$ is a product of smooth maps. So all smooth local trivialisations form a smooth atlas, and it contains
every smooth atlas that contains $\mathcal{A}$. In the same way, if $\hat h\circ s$ is smooth for the elements $h$ of an atlas, then $\hat h_1\circ s=g_{hh_1}(\hat h\circ s)$ is smooth for every smooth local trivialisation $h_1$. For homomorphisms $T$ is multiplied on both sides by coordinate changes.

(2) We take the maps $(\varphi\times\mathrm{id}_F)\circ h$ as charts of $E$, where $h$ is a smooth local trivialisation over $U$ and $\varphi$ is a chart of $M$ whose domain is contained in $U$. Here $F$ is identified with a space $\mathbb{R}^d$ by a linear map. The chart is a homeomorphism of an open subset of $E$ onto an open subset of $\mathbb{R}^{m+d}$. The changes of charts have the form

$$
(x,v)\mapsto\bigl(\varphi'(\varphi^{-1}(x)),\,g(\varphi^{-1}(x))v\bigr)
$$

with a coordinate change $g$, so they are smooth. The space $E$ is a Hausdorff space: points in different fibres are separated by the inverse images of open subsets of $M$, and two points in the same fibre lie in a set $p^{-1}(U)$, which is homeomorphic to $U\times F$. It has a countable base, because by {prf:ref}`thm-second-countable-lindelof` countably many of the sets $U$ cover $M$, and the open sets $p^{-1}(U)$ have countable bases. So $E$ is a
smooth manifold, and the smooth local trivialisations are diffeomorphisms. Since their domains cover $E$, this property determines the smooth structure.

Let $h'$ be a linear local trivialisation over $U'$ that is a diffeomorphism, and let $h$ be a smooth one over $U$. The map $h'\circ h^{-1}$ on $(U\cap U')\times F$ is smooth, and it has the form $(b,v)\mapsto(b,g(b)v)$. So $b\mapsto g(b)v$ is smooth for every $v$. For the elements $v$ of a basis of $F$ this says that the entries of the matrix of $g$ are smooth. The coordinate change from $h'$ to $h$ is $g^{-1}$, and it is smooth because the
inversion is a smooth map on the invertible elements of $\mathcal{L}(F)$ ({prf:ref}`prop-inversion-differentiable`). So $h'$ is smooth.

(3) By {prf:ref}`prop-submersion-operations`(3) the map $p$ is a submersion. So $E_b=p^{-1}(b)$ is a closed embedded submanifold by {prf:ref}`thm-regular-level-sets`(2). For a smooth local trivialisation $h$ over a neighbourhood of $b$ the bijection $\hat h\colon E_b\to F$ is smooth, and its inverse $v\mapsto h^{-1}(b,v)$ is a smooth map to $E$ with values in $E_b$, so it is smooth as a map to $E_b$ ({prf:ref}`thm-maps-into-submanifolds`(2)). So $\hat h$ is a linear diffeomorphism.

(4) Smooth local trivialisations are diffeomorphisms. For a section $s$ we have $h(s(b))=(b,\hat h(s(b)))$. So $s$ is smooth as a map if and only if it is a smooth section. Similarly $h'\circ u\circ h^{-1}$ is the map $(b,v)\mapsto(b,T(b)v)$, and it is smooth if and only if $T$ is smooth, as in the proof of (2). A smooth map is continuous, so $u$ is a homomorphism of vector bundles by {prf:ref}`prop-vector-bundle-homomorphisms`(2).
:::

:::{prf:theorem} Smooth vector bundles from trivialisations
:label: thm-smooth-vector-bundle-from-trivialisations

Let $(U_i)_{i\in I}$ be an open cover of $M$, and let $F$ be a vector space over $\mathbb{K}$ of finite dimension.

1. Let $(E_b)_{b\in M}$ be a family of vector spaces over $\mathbb{K}$, let $E$ be the set of all pairs $(b,e)$ with $b\in M$ and $e\in E_b$, and let $p(b,e)=b$. For $i\in I$ let $h_i\colon p^{-1}(U_i)\to U_i\times F$ be a bijection whose first component is $p$ and whose second component $\hat h_i$ is linear on $E_b$ for all $b\in U_i$. Suppose that for all $i,j\in I$ there is a smooth map $g_{ij}\colon U_i\cap U_j\to\mathcal{L}(F)$ with $\hat h_j(e)=g_{ij}(b)\hat h_i(e)$ for $b\in U_i\cap U_j$ and
   $e\in E_b$. Then $E$ has exactly one topology and $p$ exactly one structure of a smooth vector bundle for which all $h_i$ are smooth local trivialisations.
1. Let $g_{ij}\colon U_i\cap U_j\to\mathcal{L}(F)$, for $i,j\in I$, be smooth maps such that $g_{ii}(b)$ is the identity for $b\in U_i$ and $g_{jk}(b)g_{ij}(b)=g_{ik}(b)$ for $b\in U_i\cap U_j\cap U_k$. There is a smooth vector bundle $p\colon E\to M$ with smooth local trivialisations $h_i$ over $U_i$ such that $g_{ij}$ is the coordinate change from $h_i$ to $h_j$ for all $i,j\in I$. If $E'$ and $h_i'$ have the same properties, there is exactly one smooth isomorphism $u\colon E\to E'$ with
   $h_i'\circ u=h_i$ for all $i\in I$.

:::

:::{prf:proof}
(1) By {prf:ref}`thm-vector-bundle-from-trivialisations` there is exactly one topology on $E$ for which $p$ is a vector bundle with the atlas $\{h_i:i\in I\}$. This atlas is smooth by assumption. A smooth atlas that is compatible with all $h_i$ defines the same smooth vector bundle by {prf:ref}`prop-total-space-smooth-vector-bundle`(1).

(2) {prf:ref}`thm-vector-bundle-from-coordinate-changes` gives the vector bundle $p$ with the atlas $\{h_i:i\in I\}$, which is smooth. It also gives exactly one isomorphism $u$ of vector bundles with $h_i'\circ u=h_i$ for all $i$. For the local trivialisations $h_i$ and $h_i'$ the maps $T$ of $u$ and of $u^{-1}$ are the constant maps with the identity of $F$ as their value. So $u$ is a smooth isomorphism.
:::

(sec-smooth-sections)=
## Sections and homomorphisms

:::{prf:proposition} Smooth sections and frames
:label: prop-smooth-sections-frames

Let $E\to M$ be a smooth vector bundle of rank $r$ over $\mathbb{K}$, and let $U\subseteq M$ be open.

1. If $s,s'\in\Gamma(U,E)$ and $f\in C^\infty(U,\mathbb{K})$, then $s+s'$ and $fs$ are smooth sections. So $\Gamma(U,E)$ is a module over the ring $C^\infty(U,\mathbb{K})$. A section over $U$ is smooth if and only if every point of $U$ has an open neighbourhood on which it is smooth.
1. A *smooth frame* of $E$ over $U$ is a family of smooth sections $s_1,\dots,s_r$ over $U$ such that $s_1(b),\dots,s_r(b)$ is a basis of $E_b$ for every $b\in U$. In this case the inverse of the map

   $$
     U\times\mathbb{K}^r\to p^{-1}(U),\qquad(b,(t_1,\dots,t_r))\mapsto t_1s_1(b)+\dots+t_rs_r(b),
   $$

   is a smooth local trivialisation, and all smooth local trivialisations over $U$ with fibre $\mathbb{K}^r$ arise in this way from exactly one smooth frame. If $f_1,\dots,f_r$ are functions $U\to\mathbb{K}$, then the section $f_1s_1+\dots+f_rs_r$ is smooth if and only if all $f_i$ are smooth.
1. The smooth vector bundle $E$ is smoothly trivial if and only if it has a smooth frame over $M$.
1. Let $s_1,\dots,s_k$ be smooth sections over $U$ and $b_0\in U$ a point for which $s_1(b_0),\dots,s_k(b_0)$ are linearly independent. There are an open neighbourhood $V\subseteq U$ of $b_0$ and smooth sections $s_{k+1},\dots,s_r$ over $V$ such that $s_1|_V,\dots,s_k|_V,s_{k+1},\dots,s_r$ is a smooth frame over $V$.

:::

:::{prf:proof}
(1) For a smooth local trivialisation $h$ we have $\hat h\circ(s+s')=\hat h\circ s+\hat h\circ s'$ and $\hat h\circ(fs)=f\,(\hat h\circ s)$. The last claim holds because smoothness is a local property.

(2) By {prf:ref}`prop-vector-bundle-frames`(1) the inverse is a linear local trivialisation $k$ over $U$, and every linear local trivialisation $k$ over $U$ with fibre $\mathbb{K}^r$ comes from exactly one family, namely $s_j(b)=k^{-1}(b,e_j)$ for the unit vectors $e_j$. Let $h$ be a smooth local trivialisation with fibre $\mathbb{K}^r$ over $U'$. The coordinate change from $k$ to $h$ at $b\in U\cap U'$ is the matrix with the columns $\hat h(s_1(b)),\dots,\hat h(s_r(b))$. It is smooth if and
only if the sections $s_j$ are smooth on $U\cap U'$. The coordinate change from $h$ to $k$ is its inverse, which is then also smooth. So $k$ is smooth if and only if $s_1,\dots,s_r$ is a smooth frame. The last claim holds because $\hat k\circ(f_1s_1+\dots+f_rs_r)=(f_1,\dots,f_r)$.

(3) By {prf:ref}`prop-total-space-smooth-vector-bundle`(4) a smooth isomorphism $E\to M\times\mathbb{K}^r$ is the same as a smooth local trivialisation over $M$. So the claim follows from (2).

(4) Let $h$ be a smooth local trivialisation with fibre $\mathbb{K}^r$ over a neighbourhood $U'\subseteq U$ of $b_0$. There are $v_{k+1},\dots,v_r\in\mathbb{K}^r$ that form a basis of $\mathbb{K}^r$ together with $\hat h(s_1(b_0)),\dots,\hat h(s_k(b_0))$. Let $s_j(b)=h^{-1}(b,v_j)$ for $j>k$. The determinant of the matrix with the columns $\hat h(s_j(b))$ is a continuous function of $b$ that is not $0$ at $b_0$. So it is different from $0$ on a neighbourhood of $b_0$.
:::

:::{prf:proposition} Extension of smooth sections
:label: prop-existence-smooth-sections

Let $E\to M$ be a smooth vector bundle.

1. Let $A\subseteq M$ be closed, $W\subseteq M$ an open set that contains $A$, and $s\in\Gamma(W,E)$. There is a smooth section of $E$ over $M$ that is equal to $s$ on a neighbourhood of $A$ and equal to $0$ on $M\setminus W$.
1. For every $b\in M$, every $e\in E_b$, and every neighbourhood $U$ of $b$ there is a smooth section $s\in\Gamma(E)$ with $s(b)=e$ that is $0$ outside a compact subset of $U$.

:::

:::{prf:proof}
(1) By {prf:ref}`cor-smooth-separation-extension`(1) there is a smooth function $\rho\colon M\to[0,1]$ with support in $W$ that is $1$ on a neighbourhood of $A$. The section that is $\rho s$ on $W$ and $0$ on $M\setminus W$ is smooth, because it is smooth on the open sets $W$ and $M\setminus\operatorname{supp}(\rho)$, which cover $M$.

(2) Let $h$ be a smooth local trivialisation over an open neighbourhood $W\subseteq U$ of $b$, and let $s_0(b')=h^{-1}(b',\hat h(e))$ for $b'\in W$. By {prf:ref}`prop-smooth-bump-functions`(2) there is a smooth function $\rho$ with $\rho(b)=1$ and compact support in $W$. The section that is $\rho s_0$ on $W$ and $0$ elsewhere has the required properties.
:::

:::{prf:proposition} Smooth homomorphisms
:label: prop-smooth-bundle-homomorphisms

Let $E$, $E'$, and $E''$ be smooth vector bundles over $M$, over the same field $\mathbb{K}$.

1. If $u\colon E\to E'$ and $u'\colon E'\to E''$ are smooth homomorphisms, then so is $u'\circ u$. If $u,w\colon E\to E'$ are smooth homomorphisms and $f\in C^\infty(M,\mathbb{K})$, then $e\mapsto u(e)+w(e)$ and $e\mapsto f(p(e))u(e)$ are smooth homomorphisms.
1. If a smooth homomorphism $u\colon E\to E'$ is bijective on every fibre, then it is a smooth isomorphism.
1. If $u\colon E\to E'$ is a smooth homomorphism and $s\in\Gamma(E)$, then $u\circ s\in\Gamma(E')$. The map $\Gamma(E)\to\Gamma(E')$, $s\mapsto u\circ s$, is linear over $C^\infty(M,\mathbb{K})$.

:::

:::{prf:proof}
In local trivialisations the homomorphisms in (1) are given by the maps $T'T$, $T+T_1$, and $fT$, where $T$, $T'$, and $T_1$ belong to $u$, $u'$, and $w$. If all $u_b$ are bijective, then $u^{-1}$ is given by $b\mapsto T(b)^{-1}$, and this is smooth by {prf:ref}`prop-inversion-differentiable`. This proves (1) and (2). In (3) we have $\hat h'(u(s(b)))=T(b)\hat h(s(b))$, which is smooth. The map is linear over $C^\infty(M,\mathbb{K})$, because $u$ is linear on the fibres.
:::

(sec-operations-on-smooth-bundles)=
## Operations on smooth vector bundles

:::{prf:theorem} Sums, bundles of maps, tensor products, and pullbacks
:label: thm-operations-smooth-vector-bundles

Let $E\to M$ and $E'\to M$ be smooth vector bundles over $\mathbb{K}$ with fibres $F$ and $F'$, and let $k\ge1$.

1. For smooth local trivialisations $h$ of $E$ and $h'$ of $E'$ over the same open set $U$ consider the linear bijections

   $$
     \begin{aligned}
     E_b\oplus E'_b&\to F\oplus F',&(e,e')&\mapsto(\hat h(e),\hat h'(e')),\\
     \mathcal{L}(E_b,E'_b)&\to\mathcal{L}(F,F'),&S&\mapsto\hat h'_b\circ S\circ\hat h_b^{-1},\\
     \operatorname{Alt}^k(E_b,E'_b)&\to\operatorname{Alt}^k(F,F'),&\omega&\mapsto\hat h'_b\circ\omega\circ(\hat h_b^{-1}\times\dots\times\hat h_b^{-1}),\\
     E_b\otimes E'_b&\to F\otimes F',&&\hat h_b\otimes\hat h'_b
     \end{aligned}
   $$

   for $b\in U$. The unions of these spaces over all $b\in M$ have exactly one structure of a smooth vector bundle over $M$ for which these maps are the second components of smooth local trivialisations, for all $h$ and $h'$. For the first three this is a smooth atlas of the vector bundles $E\oplus E'$, $\mathcal{L}(E,E')$, and $\operatorname{Alt}^k(E,E')$ of [](#sec-vector-bundle-constructions). In particular the dual bundle $E^*$ is a smooth vector bundle.
1. Let $f\colon N\to M$ be a smooth map between smooth manifolds. The pullback $f^*E\to N$, whose fibre over $b'$ is $E_{f(b')}$, is a smooth vector bundle with the smooth local trivialisations $f^*h$, $(b',e)\mapsto(b',\hat h(e))$, over $f^{-1}(U)$. Its total space $f^*E=\{(b',e)\in N\times E:f(b')=p(e)\}$ is a closed embedded submanifold of $N\times E$. If $s\in\Gamma(E)$, then $b'\mapsto(b',s(f(b')))$ is a smooth section of $f^*E$. For the inclusion $f$ of a submanifold $S$ of $M$ the pullback is
   also denoted by $E|_S$.
1. The smooth sections of $\mathcal{L}(E,E')$ are the families $(u_b)_{b\in M}$ that belong to smooth homomorphisms $u\colon E\to E'$. A family $\omega=(\omega_b)_{b\in M}$ with $\omega_b\in\operatorname{Alt}^k(E_b,E'_b)$ is a smooth section of $\operatorname{Alt}^k(E,E')$ if and only if for every open set $U\subseteq M$ and all $s_1,\dots,s_k\in\Gamma(U,E)$ the section $b\mapsto\omega_b(s_1(b),\dots,s_k(b))$ of $E'$ over $U$ is smooth.

:::

:::{prf:proof}
(1) Let $g$ and $g'$ be coordinate changes of $E$ and $E'$. The corresponding coordinate changes of the four families are at $b$ the linear maps

$$
\begin{gathered}
g(b)\oplus g'(b),\qquad S\mapsto g'(b)\,S\,g(b)^{-1},\\
\omega\mapsto g'(b)\circ\omega\circ(g(b)^{-1}\times\dots\times g(b)^{-1}),\qquad g(b)\otimes g'(b).
\end{gathered}
$$

Their matrix entries with respect to fixed bases are polynomials in the matrix entries of $g(b)$, $g(b)^{-1}$, and $g'(b)$. So they depend smoothly on $b$, and the claim follows from {prf:ref}`thm-smooth-vector-bundle-from-trivialisations`(1). For the first three families the maps belong to the atlases that are used in the definitions of the topological bundles, so the topologies agree. The dual bundle is $\mathcal{L}(E,M\times\mathbb{K})$.

(2) By {prf:ref}`prop-pullback-vector-bundles`(1) the maps $f^*h$ form a vector bundle atlas of $f^*E$ with the coordinate changes $g\circ f$, which are smooth. Since $p$ is a submersion, $f^*E$ is a closed embedded submanifold of $N\times E$ by {prf:ref}`thm-transversal-preimages`(3). For this smooth structure the map $f^*h$ is smooth, and so is its inverse $(b',v)\mapsto(b',h^{-1}(f(b'),v))$, by {prf:ref}`thm-maps-into-submanifolds`(2). So the smooth structure is that of
{prf:ref}`prop-total-space-smooth-vector-bundle`(2). The section $b'\mapsto(b',s(f(b')))$ is smooth because the second component of its composite with $f^*h$ is $\hat h\circ s\circ f$.

(3) A family $(u_b)$ and a family of maps $T(b)=\hat h'_b\circ u_b\circ\hat h_b^{-1}$ determine each other, and both conditions say that the maps $T$ are smooth. Now let $\omega$ be a family of alternating maps. For a smooth frame $s_1,\dots,s_r$ of $E$ over $U$ with the smooth local trivialisation $h$ let $\omega^h(b)=\hat h'_b\circ\omega_b\circ(\hat h_b^{-1}\times\dots\times\hat h_b^{-1})\in\operatorname{Alt}^k(\mathbb{K}^r,F')$. It depends smoothly on $b$ if and only if all its values
$\omega^h(b)(e_{i_1},\dots,e_{i_k})=\hat h'(\omega_b(s_{i_1}(b),\dots,s_{i_k}(b)))$ on unit vectors do. So the condition on sections implies that $\omega$ is smooth. Conversely the values of a smooth $\omega$ on the sections $\sum_if_{ij}s_i$ are sums of products of the functions $f_{ij}$ with the values on the frame.
:::

For complex vector bundles and $E'=M\times\mathbb{C}$ the third family consists of the alternating maps that are multilinear over $\mathbb{C}$.

:::{prf:proposition} Tangent bundle and cotangent bundle
:label: prop-tangent-cotangent-bundle

Let $M$ be a smooth manifold of dimension $m$.

1. The tangent bundle $TM\to M$, with the atlas of {prf:ref}`thm-tangent-bundle-manifold`(2), is a smooth real vector bundle of rank $m$. The smooth structure of its total space is that of {prf:ref}`thm-tangent-bundle-manifold`(1), and $\Gamma(TM)=\mathfrak{X}(M)$. For a chart $\varphi=(x_1,\dots,x_m)$ on $U$ the vector fields $\frac\partial{\partial x_1},\dots,\frac\partial{\partial x_m}$ are a smooth frame of $TM$ over $U$.
1. If $f\colon M\to N$ is a smooth map, then $TM\to f^*TN$, $(p,v)\mapsto(p,df_pv)$, is a smooth homomorphism.
1. The dual bundle $T^*M=(TM)^*$ is the *cotangent bundle* of $M$, with the fibres $T_p^*M$. For $f\in C^\infty(M)$ the map $df\colon p\mapsto df_p$ is a smooth section of $T^*M$. For a chart $\varphi=(x_1,\dots,x_m)$ on $U$ the sections $dx_1,\dots,dx_m$ are a smooth frame of $T^*M$ over $U$, and at every point they are the basis that is dual to $\frac\partial{\partial x_1},\dots,\frac\partial{\partial x_m}$. We have $df=\sum_{i=1}^m\frac{\partial f}{\partial x_i}\,dx_i$ on $U$.

:::

:::{prf:proof}
(1) The coordinate change from $h_\varphi$ to $h_\psi$ is $p\mapsto D(\psi\circ\varphi^{-1})(\varphi(p))$, which is smooth. The maps $h_\varphi=(\varphi^{-1}\times\mathrm{id})\circ T\varphi$ are diffeomorphisms for the structure of {prf:ref}`thm-tangent-bundle-manifold`(1). So the smooth structures agree by {prf:ref}`prop-total-space-smooth-vector-bundle`(2), and $\Gamma(TM)=\mathfrak{X}(M)$ by part (4) of the same proposition. The frame of $h_\varphi$ is $\frac\partial{\partial x_1},\dots,\frac\partial{\partial x_m}$.

(2) The map $(p,v)\mapsto(p,(f(p),df_pv))$ from $TM$ to $M\times TN$ is smooth, because its components are the projection and $Tf$ ({prf:ref}`prop-tangent-map-smooth`). Its values lie in the embedded submanifold $f^*TN$. So it is smooth as a map to $f^*TN$, and it is linear on the fibres.

(3) By {prf:ref}`thm-operations-smooth-vector-bundles`(3), with $k=1$ and $E'=M\times\mathbb{R}$, the family $df$ is smooth, since $df(X)=Xf$ is smooth for every vector field $X$ on an open set ({prf:ref}`prop-vector-field-components`(2)). We have $dx_i\bigl(\frac\partial{\partial x_j}\bigr)=1$ for $i=j$ and $0$ otherwise. So $dx_1,\dots,dx_m$ is the dual basis at every point, and a smooth frame. The coefficient of $dx_i$ in $df$ is $df\bigl(\frac\partial{\partial x_i}\bigr)=\frac{\partial f}{\partial x_i}$.
:::

:::{prf:theorem} Maps of sections that are linear over the smooth functions
:label: thm-tensoriality

Let $E_1,\dots,E_k$, with $k\ge1$, and $E'$ be smooth vector bundles over $M$, over the same field $\mathbb{K}$, and let

$$
\Phi\colon\Gamma(E_1)\times\dots\times\Gamma(E_k)\to\Gamma(E')
$$

be a map that is linear over the ring $C^\infty(M,\mathbb{K})$ in each of its $k$ arguments.

1. For every $b\in M$ there is exactly one $k$-linear map $\Phi_b\colon(E_1)_b\times\dots\times(E_k)_b\to E'_b$ with

   $$
     \Phi(s_1,\dots,s_k)(b)=\Phi_b(s_1(b),\dots,s_k(b))\qquad\text{for all }s_i\in\Gamma(E_i).
   $$

1. If $k=1$, the maps $\Phi_b$ form a smooth homomorphism $E_1\to E'$. So $u\mapsto(s\mapsto u\circ s)$ is a bijection from the set of the smooth homomorphisms $E_1\to E'$ to the set of the maps $\Gamma(E_1)\to\Gamma(E')$ that are linear over $C^\infty(M,\mathbb{K})$.
1. If $E_1=\dots=E_k=E$ and $\Phi$ is alternating, then $(\Phi_b)_{b\in M}$ is a smooth section of $\operatorname{Alt}^k(E,E')$. So the smooth sections of $\operatorname{Alt}^k(E,E')$ correspond to the alternating maps $\Gamma(E)^k\to\Gamma(E')$ that are linear over $C^\infty(M,\mathbb{K})$ in each argument.

:::

:::{prf:proof}
(1) We first show that $\Phi(s_1,\dots,s_k)(b)=0$ if $s_i(b)=0$ for some $i$. Let $t_1,\dots,t_r$ be a smooth frame of $E_i$ over a neighbourhood $U$ of $b$, and let $s_i=\sum_jf_jt_j$ on $U$, so that $f_j(b)=0$. Let $\rho$ be a smooth function on $M$ with support in $U$ and $\rho(b)=1$. The functions $\rho f_j$ and the sections $\rho t_j$, extended by $0$, are smooth on $M$, and $\rho^2s_i=\sum_j(\rho f_j)(\rho t_j)$. Hence

$$
\Phi(\dots,s_i,\dots)(b)=\rho(b)^2\,\Phi(\dots,s_i,\dots)(b)=\sum_j(\rho f_j)(b)\,\Phi(\dots,\rho t_j,\dots)(b)=0.
$$

So the value of $\Phi(s_1,\dots,s_k)$ at $b$ does not change if one of the sections is replaced by another one with the same value at $b$. By {prf:ref}`prop-existence-smooth-sections`(2) every vector in $(E_i)_b$ is the value of a smooth section. So $\Phi_b$ exists and is unique, and it is $k$-linear because $\Phi$ is.

(2) and (3) Let $b_0\in M$, and let $t_1,\dots,t_r$ be a smooth frame of $E_1$ near $b_0$. By {prf:ref}`prop-existence-smooth-sections`(1) there are $\tilde t_j\in\Gamma(E_1)$ that are equal to $t_j$ on a neighbourhood $V$ of $b_0$. For $b\in V$ we have

$$
\Phi_b(t_{j_1}(b),\dots,t_{j_k}(b))=\Phi(\tilde t_{j_1},\dots,\tilde t_{j_k})(b),
$$

and this is a smooth section of $E'$ over $V$. As in the proof of {prf:ref}`thm-operations-smooth-vector-bundles`(3) it follows that the family $(\Phi_b)$ is a smooth homomorphism for $k=1$ and a smooth section of $\operatorname{Alt}^k(E,E')$ in the case (3). Here $\Phi_b$ is alternating, because every vector is the value of a section. Conversely smooth homomorphisms and smooth sections of $\operatorname{Alt}^k(E,E')$ define maps of sections that are linear over
$C^\infty(M,\mathbb{K})$. The two constructions are inverse to each other.
:::

For example, for a vector field $X\ne0$ the map $C^\infty(M)\to C^\infty(M)$, $f\mapsto Xf$, is linear over $\mathbb{R}$ but not over $C^\infty(M)$, and at a point $p$ with $X_p\ne0$ the value $(Xf)(p)$ is not determined by $f(p)$. The same holds for the Lie bracket $[X,Y]$ in both arguments.

(sec-smooth-subbundles)=
## Subbundles, metrics, and complements

:::{prf:definition} Smooth subbundles
:label: def-smooth-subbundle

Let $p\colon E\to M$ be a smooth vector bundle of rank $r$, let $0\le k\le r$, and let $D\subseteq E$ be a subset such that $D_b=D\cap E_b$ is a linear subspace of $E_b$ for every $b\in M$. The set $D$ is a *smooth subbundle* of $E$ of rank $k$ if every point of $M$ has an open neighbourhood $U$ with a smooth frame $s_1,\dots,s_r$ of $E$ over $U$ such that $s_1(b),\dots,s_k(b)$ is a basis of $D_b$ for all $b\in U$.
:::

:::{prf:theorem} Subbundles, quotients, kernels, and images
:label: thm-smooth-subbundles

Let $E$ and $E'$ be smooth vector bundles over $M$, over the same field $\mathbb{K}$, let $r$ be the rank of $E$, and let $D\subseteq E$ be a subset for which all $D_b=D\cap E_b$ are linear subspaces.

1. The set $D$ is a smooth subbundle of rank $k$ if and only if every point of $M$ has an open neighbourhood $U$ with smooth sections $s_1,\dots,s_k$ of $E$ over $U$ such that $s_1(b),\dots,s_k(b)$ is a basis of $D_b$ for all $b\in U$.
1. Let $D$ be a smooth subbundle of rank $k$. Then $D$ is a closed embedded submanifold of $E$, and $D\to M$ has exactly one structure of a smooth vector bundle for which the inclusion $D\to E$ is a smooth homomorphism. The union $E/D$ of the spaces $E_b/D_b$ has exactly one structure of a smooth vector bundle over $M$, of rank $r-k$, for which the projection $E\to E/D$ is a smooth homomorphism.
1. Let $u\colon E\to E'$ be a smooth homomorphism such that all maps $u_b\colon E_b\to E'_b$ have the same rank $k$. Then $\ker u=\bigcup_b\ker u_b$ is a smooth subbundle of $E$ of rank $r-k$, and $\operatorname{im}u=u(E)$ is a smooth subbundle of $E'$ of rank $k$. The map $E/\ker u\to\operatorname{im}u$ induced by $u$ is a smooth isomorphism.

:::

:::{prf:proof}
(1) If $s_1,\dots,s_k$ are given, they can be completed to a smooth frame of $E$ near every point of $U$, by {prf:ref}`prop-smooth-sections-frames`(4). The converse is clear.

(2) We call a smooth frame as in {prf:ref}`def-smooth-subbundle` adapted to $D$. Let $h$ be the smooth local trivialisation over $U$ that belongs to an adapted frame. Then $h$ maps $D\cap p^{-1}(U)$ onto $U\times(\mathbb{K}^k\times\{0\})$. Let $h'$ belong to another adapted frame, and let $g$ be the coordinate change from $h$ to $h'$. The matrices $g(b)$ map $\mathbb{K}^k\times\{0\}$ to itself, so

$$
g(b)=\begin{pmatrix}g_1(b)&*\\0&g_2(b)\end{pmatrix}
$$

with smooth maps $g_1$ and $g_2$ whose values are $k\times k$ and $(r-k)\times(r-k)$ matrices. They are the coordinate changes for the bijections $D\cap p^{-1}(U)\to U\times\mathbb{K}^k$ and $\bigcup_{b\in U}E_b/D_b\to U\times\mathbb{K}^{r-k}$ that are induced by $h$ and $h'$. So {prf:ref}`thm-smooth-vector-bundle-from-trivialisations`(1) gives structures of smooth vector bundles on $D$ and on $E/D$. In these trivialisations the inclusion $D\to E$ and the projection $E\to E/D$ are given by
constant matrices, so they are smooth homomorphisms. In the smooth local trivialisations the inclusion $D\to E$ is the inclusion of $U\times\mathbb{K}^k$ in $U\times\mathbb{K}^r$. So $D\cap p^{-1}(U)$ is a closed embedded submanifold of $p^{-1}(U)$, and since the sets $p^{-1}(U)$ are open and cover $E$, $D$ is a closed embedded submanifold of $E$ by {prf:ref}`prop-embedded-submanifolds-basic`(4).

Let $D^\bullet$ be the set $D$ with another structure of a smooth vector bundle for which the inclusion in $E$ is a smooth homomorphism. By {prf:ref}`prop-total-space-smooth-vector-bundle`(4) it is a smooth map $D^\bullet\to E$ with values in the embedded submanifold $D$. So the identity $D^\bullet\to D$ is smooth, and it is a smooth isomorphism by {prf:ref}`prop-smooth-bundle-homomorphisms`(2). Hence the smooth local trivialisations of $D^\bullet$ and $D$ are the same. Let $(E/D)^\bullet$ be
$E/D$ with another structure for which the projection is a smooth homomorphism. For an adapted frame $s_1,\dots,s_r$ the images of $s_{k+1},\dots,s_r$ are smooth frames for both structures. So both have the same smooth local trivialisations by {prf:ref}`prop-smooth-sections-frames`(2).

(3) Let $b_0\in M$. There is a smooth frame $s_1,\dots,s_r$ of $E$ near $b_0$ such that $u(s_1(b_0)),\dots,u(s_k(b_0))$ are a basis of the image of $u_{b_0}$: we take any smooth frame and permute its elements. By {prf:ref}`prop-smooth-sections-frames`(4) there is a smooth frame $t_1,\dots,t_{r'}$ of $E'$ over a neighbourhood $U$ of $b_0$ with $t_i=u\circ s_i$ for $i\le k$. For $b\in U$ the vectors $t_1(b),\dots,t_k(b)$ are linearly independent elements of the image of $u_b$, which has the
dimension $k$. So they are a basis of it, and $\operatorname{im}u$ is a smooth subbundle by (1). For $j>k$ we have $u\circ s_j=\sum_{i=1}^kc_{ij}t_i$ on $U$ with smooth functions $c_{ij}$ ({prf:ref}`prop-smooth-sections-frames`(2)). The smooth sections

$$
s_j-\sum_{i=1}^kc_{ij}s_i\qquad(k<j\le r)
$$

have values in $\ker u$, and they are linearly independent at every point of $U$. Since $\ker u_b$ has the dimension $r-k$, they are a basis of it at every point. So $\ker u$ is a smooth subbundle by (1). The sections $s_1,\dots,s_k$ define a smooth frame of $E/\ker u$ over $U$, and the induced map sends it to the smooth frame $t_1,\dots,t_k$ of $\operatorname{im}u$. So it is a smooth isomorphism.
:::

:::{prf:theorem} Smooth metrics
:label: thm-smooth-bundle-metrics

Let $E\to M$ be a smooth vector bundle over $\mathbb{K}$ of rank $r$. A *smooth metric* on $E$ is a family $(\langle\cdot,\cdot\rangle_b)_{b\in M}$ of inner products on the spaces $E_b$ such that the function $b\mapsto\langle s(b),s'(b)\rangle_b$ on $U$ is smooth for every open set $U\subseteq M$ and all $s,s'\in\Gamma(U,E)$.

1. Every smooth vector bundle has a smooth metric. Let $A\subseteq M$ be closed, $W\subseteq M$ an open set that contains $A$, and $\langle\cdot,\cdot\rangle'$ a smooth metric on the restriction of $E$ to $W$. There is a smooth metric on $E$ that is equal to $\langle\cdot,\cdot\rangle'$ at all points of a neighbourhood of $A$.
1. Let $\langle\cdot,\cdot\rangle$ be a smooth metric on $E$ and $s_1,\dots,s_r$ a smooth frame over $U$. There is a smooth frame $t_1,\dots,t_r$ over $U$ such that for all $b\in U$ the vectors $t_1(b),\dots,t_r(b)$ are orthonormal, and $t_1(b),\dots,t_j(b)$ span the same subspace as $s_1(b),\dots,s_j(b)$ for $j=1,\dots,r$.
1. If $\mathbb{K}=\mathbb{R}$ and $\langle\cdot,\cdot\rangle$ is a smooth metric on $E$, then $E\to E^*$, $e\mapsto\langle e,\cdot\rangle$, is a smooth isomorphism.
1. The smooth metrics on the tangent bundle $TM$ are the Riemannian metrics on $M$ in the sense of {prf:ref}`def-riemannian-manifold`. So every smooth manifold has a Riemannian metric.

:::

:::{prf:proof}
A family of inner products is a smooth metric if every point of $M$ has an open neighbourhood $U$ with a smooth frame $s_1,\dots,s_r$ for which the functions $\langle s_i,s_j\rangle$ are smooth on $U$. This follows from {prf:ref}`prop-smooth-sections-frames`(2) and the sesquilinearity of inner products.

(1) Let $(U_i)_{i\in I}$ be an open cover of $M$ with smooth local trivialisations $h_i\colon p^{-1}(U_i)\to U_i\times\mathbb{K}^r$, and let $(\rho_i)_{i\in I}$ be a partition of unity of smooth functions that is subordinate to it. For the standard inner product on $\mathbb{K}^r$ let

$$
\langle e,e'\rangle_b=\sum_{i\in I,\,b\in U_i}\rho_i(b)\,\langle\hat h_i(e),\hat h_i(e')\rangle\qquad(e,e'\in E_b).
$$

Near every point only finitely many summands are different from $0$. Every summand is Hermitian and positive semidefinite, and for $e\ne0$ at least one of the numbers $\rho_i(b)\,|\hat h_i(e)|^2$ is positive. So these are inner products, and they depend smoothly on $b$.

For the second claim let $\langle\cdot,\cdot\rangle$ be a smooth metric on $E$, and let $\rho\colon M\to[0,1]$ be a smooth function with support in $W$ that is $1$ on a neighbourhood of $A$ ({prf:ref}`cor-smooth-separation-extension`(1)). The metric that is
$\rho(b)\langle\cdot,\cdot\rangle'_b+(1-\rho(b))\langle\cdot,\cdot\rangle_b$ for $b\in W$ and $\langle\cdot,\cdot\rangle_b$ for $b\in M\setminus W$ has the required properties. It is smooth on the open sets $W$ and $M\setminus\operatorname{supp}(\rho)$, which cover $M$.

(2) The Gram–Schmidt process gives

$$
v_j=s_j-\sum_{i<j}\langle s_j,t_i\rangle\,t_i,\qquad t_j=\frac{v_j}{\langle v_j,v_j\rangle^{1/2}},
$$

where the inner product is linear in the first argument. By induction all $v_j$ and $t_j$ are smooth, because $\langle v_j,v_j\rangle$ is a smooth function with positive values.

(3) The map is linear and injective on the fibres, and $E_b$ and $E_b^*$ have the same dimension. For smooth sections $s$ and $s'$ over $U$ the function $b\mapsto\langle s(b),s'(b)\rangle$ is smooth. So $b\mapsto\langle s(b),\cdot\rangle$ is a smooth section of $E^*$ by {prf:ref}`thm-operations-smooth-vector-bundles`(3). For the sections $s$ of a smooth frame this says that the map is a smooth homomorphism. It is a smooth isomorphism by {prf:ref}`prop-smooth-bundle-homomorphisms`(2).

(4) For a chart $\varphi\colon W\to\varphi(W)$ let $g^\varphi$ be the family of inner products on $\varphi(W)$ in {prf:ref}`def-riemannian-manifold`. It is a Riemannian metric if and only if the functions $x\mapsto g^\varphi_x(e_i,e_j)$ are smooth. They are the functions $\bigl\langle\frac\partial{\partial x_i},\frac\partial{\partial x_j}\bigr\rangle\circ\varphi^{-1}$. So the claim follows from the first remark in this proof.
:::

A smooth metric on a real vector bundle $E$ is also a Riemannian metric on $E$ in the sense of {prf:ref}`def-riemannian-metric-vector-bundle`. This follows from (3), because all norms on a real vector space of finite dimension define the same topology.

:::{prf:corollary} Complements
:label: cor-smooth-complements

Let $E$ and $E'$ be smooth vector bundles over $M$, over the same field $\mathbb{K}$.

1. Let $D$ be a smooth subbundle of $E$ of rank $k$, and let $E$ have a smooth metric. The union $D^\perp$ of the orthogonal complements $D_b^\perp$ of $D_b$ in $E_b$ is a smooth subbundle of rank $r-k$, where $r$ is the rank of $E$. The maps $D\oplus D^\perp\to E$, $(d,d')\mapsto d+d'$, and $D^\perp\to E/D$ are smooth isomorphisms.
1. Let $u\colon E\to E'$ be a smooth homomorphism that is surjective on every fibre. There is a smooth homomorphism $w\colon E'\to E$ with $u\circ w=\mathrm{id}_{E'}$, and $\ker u\oplus E'\to E$, $(e,e')\mapsto e+w(e')$, is a smooth isomorphism.
1. If $M$ is compact, there are an integer $n\ge0$ and a smooth vector bundle $E''$ over $M$ such that $E\oplus E''$ is smoothly trivial, of rank $n$.

:::

:::{prf:proof}
(1) Let $s_1,\dots,s_r$ be a smooth frame over $U$ such that $s_1(b),\dots,s_k(b)$ is a basis of $D_b$ for all $b\in U$. By {prf:ref}`thm-smooth-bundle-metrics`(2) there is an orthonormal smooth frame $t_1,\dots,t_r$ over $U$ with the same property. Then $t_{k+1}(b),\dots,t_r(b)$ is a basis of $D_b^\perp$. So $D^\perp$ is a smooth subbundle. The two maps are smooth homomorphisms that are bijective on the fibres, so they are smooth isomorphisms.

(2) By {prf:ref}`thm-smooth-subbundles`(3) $D=\ker u$ is a smooth subbundle of $E$. For a smooth metric on $E$ the restriction of $u$ to $D^\perp$ is a smooth homomorphism $D^\perp\to E'$ that is bijective on the fibres. Let $w$ be its inverse, regarded as a map to $E$. The last map is a composite of the smooth isomorphisms $D\oplus E'\to D\oplus D^\perp$ and $D\oplus D^\perp\to E$.

(3) Since $M$ is compact, finitely many open sets $U_1,\dots,U_l$ with smooth local trivialisations $h_i\colon p^{-1}(U_i)\to U_i\times\mathbb{K}^r$ cover $M$. Let $\rho_1,\dots,\rho_l$ be a partition of unity of smooth functions subordinate to this cover. The map

$$
u\colon E\to M\times(\mathbb{K}^r)^l,\qquad u(e)=\bigl(p(e),\rho_1(p(e))\hat h_1(e),\dots,\rho_l(p(e))\hat h_l(e)\bigr),
$$

where the $i$th component is $0$ if $p(e)\notin U_i$, is a smooth homomorphism, and it is injective on every fibre, since at least one $\rho_i(p(e))$ is not $0$. By {prf:ref}`thm-smooth-subbundles`(3) its image $D$ is a smooth subbundle that is isomorphic to $E$. So by (1) we can take $E''=D^\perp$ and $n=rl$.
:::

(sec-normal-bundles)=
## Normal bundles and examples

:::{prf:proposition} Normal bundles
:label: prop-normal-bundle

Let $S$ be an embedded submanifold of dimension $k$ of a smooth manifold $M$ of dimension $m$.

1. The tangent bundle $TS$ is a smooth subbundle of $TM|_S$. The quotient $NS=TM|_S/TS$ is a smooth vector bundle of rank $m-k$ over $S$, the *normal bundle* of $S$ in $M$. If $M$ has a Riemannian metric, then $NS$ is smoothly isomorphic to the bundle of the orthogonal complements of $T_pS$ in $T_pM$, and $TM|_S$ is smoothly isomorphic to $TS\oplus NS$.
1. Let $f\colon M'\to M$ be a smooth map that is transverse to $S$, and let $S'=f^{-1}(S)$. The derivatives of $f$ induce a smooth isomorphism $NS'\to(f|_{S'})^*NS$. In particular, if $S'$ is the preimage of a regular value of $f$, then $NS'$ is smoothly trivial.
1. If $f\colon M\to N$ is a submersion, then $\ker df=\{(p,v)\in TM:df_p(v)=0\}$ is a smooth subbundle of $TM$, and $TM$ is smoothly isomorphic to $\ker df\oplus f^*TN$.
1. Let $E\to M$ be a smooth real vector bundle, and let $Z\subseteq E$ be the image of the zero section $z\colon M\to E$. Then $Z$ is a closed embedded submanifold of $E$, $z\colon M\to Z$ is a diffeomorphism, and $z^*NZ$ is smoothly isomorphic to $E$.

:::

:::{prf:proof}
(1) Let $\varphi=(x_1,\dots,x_m)\colon U\to\varphi(U)$ be a chart of $M$ that is adapted to $S$. The vector fields $\frac\partial{\partial x_1},\dots,\frac\partial{\partial x_m}$ on $U$ define a smooth frame of $TM|_S$ over $S\cap U$. The inclusion of $S$ is the map $x\mapsto(x,0)$ in the charts $\varphi_S$ and $\varphi$. So for $q\in S\cap U$ the first $k$ of these vectors are a basis of $T_qS$. Hence $TS$ is a smooth subbundle of $TM|_S$. Its structure of a smooth vector bundle is the usual one, because the inclusion $TS\to TM|_S$ is a smooth
homomorphism by {prf:ref}`prop-tangent-cotangent-bundle`(2). The other claims follow from {prf:ref}`thm-smooth-subbundles`(2) and {prf:ref}`cor-smooth-complements`(1).

(2) Let $f'=f|_{S'}\colon S'\to S$, which is smooth. The derivatives of $f$ define a smooth homomorphism from $TM'|_{S'}$ to $f'^*(TM|_S)$, and its composite with the projection to $f'^*NS$ is at $p\in S'$ the map

$$
T_pM'\to T_{f(p)}M/T_{f(p)}S,\qquad v\mapsto df_p(v)+T_{f(p)}S.
$$

This map is surjective, because $f$ is transverse to $S$. By {prf:ref}`thm-transversal-preimages`(1) its kernel is $(df_p)^{-1}(T_{f(p)}S)=T_pS'$. So the claim follows from {prf:ref}`thm-smooth-subbundles`(3). If $S=\{q\}$, then $NS$ is the vector space $T_qM$, and its pullback is a product bundle.

(3) The smooth homomorphism $TM\to f^*TN$ of {prf:ref}`prop-tangent-cotangent-bundle`(2) is surjective on the fibres. So {prf:ref}`cor-smooth-complements`(2) applies.

(4) The map $z$ is smooth, $p\circ z=\mathrm{id}_M$, and $Z$ is closed, since $e\in Z$ if and only if $z(p(e))=e$. So $z$ is an immersion, and a homeomorphism onto $Z$ with the inverse $p|_Z$. By {prf:ref}`prop-embedded-submanifolds-basic`(3) $Z$ is an embedded submanifold and $z\colon M\to Z$ is a diffeomorphism. For $b\in M$ and $e\in E_b$ let $j(e)\in T_{z(b)}E$ be the velocity at $0$ of the curve $t\mapsto te$. For a smooth local trivialisation $h$ over $U$ and $\hat h(e)=v$ the derivative of $h$ sends $j(e)$ to the vector $(0,v)\in T_bM\times F$, and it sends the tangent space of $Z$ at $z(b)$ to
$T_bM\times\{0\}$. So $j$ defines a smooth homomorphism $E\to z^*TE$, and its composite with the projection to $z^*NZ$ is bijective on the fibres.
:::

:::{prf:example} Examples of smooth vector bundles
:label: ex-smooth-vector-bundles

1. The tangent bundles of $S^1$ and $S^3$ are smoothly trivial. For $S^1$ this is {prf:ref}`prop-tangent-bundle-sphere`(3). Let $\mathbb{H}$ be the space of the quaternions with the Euclidean norm, for which $|xy|=|x||y|$, and let $S^3$ be the set of all $q\in\mathbb{H}$ with $|q|=1$. For $q\in S^3$ the map $x\mapsto qx$ is a linear isometry of $\mathbb{H}$. It maps the orthonormal basis $1,i,j,k$ to the orthonormal basis $q,qi,qj,qk$. So $qi,qj,qk$ is a basis of the tangent space
   $q^\perp$ of $S^3$ at $q$, and $q\mapsto qi$, $q\mapsto qj$, and $q\mapsto qk$ are a smooth frame of $TS^3$.
1. The sphere $S^n$ is the preimage of the regular value $1$ of the function $x\mapsto|x|^2$ on $\mathbb{R}^{n+1}$, so its normal bundle is trivial by {prf:ref}`prop-normal-bundle`(2). Hence $TS^n\oplus(S^n\times\mathbb{R})$ is smoothly isomorphic to $T\mathbb{R}^{n+1}|_{S^n}$, and it is smoothly trivial. But $TS^2$ is not trivial, not even as a topological vector bundle, because every continuous vector field on $S^2$ has a zero. This theorem is not proved here.
1. The Möbius bundle $E\to S^1$ of {prf:ref}`ex-vector-bundles`(1) is smooth. Its local trivialisations are given by $(z,w)\mapsto w\overline{\sigma(z)}$ with continuous functions $\sigma$ on open subsets of $S^1$ that satisfy $\sigma(z)^2=z$. Two such functions differ by a factor that is locally constant with values in $\{-1,1\}$. So the coordinate changes are locally constant. The bundle is not trivial. Let $Z\subseteq E$ be the image of the zero section, which is a closed hypersurface diffeomorphic to
   $S^1$. By {prf:ref}`prop-normal-bundle`(4) its normal bundle is not trivial. So by {prf:ref}`prop-normal-bundle`(2) there is no smooth function on an open neighbourhood of $Z$ in $E$ for which $Z$ is the preimage of a regular value, although near each of its points $Z$ is such a preimage.
1. Let $V$ be a real vector space of dimension $n+1$ and $\mathbb{P}(V)$ its projective space. The *tautological line bundle* $L=\{(\ell,v)\in\mathbb{P}(V)\times V:v\in\ell\}$ is a smooth subbundle of rank $1$ of the product bundle $\mathbb{P}(V)\times V$. With the notation of {prf:ref}`prop-projective-space-smooth-structure`, the map $\ell\mapsto(\ell,\kappa_\lambda(\ell))$ is a smooth section over $U_\lambda$ whose values are bases of the fibres of $L$. So the claim follows from
   {prf:ref}`thm-smooth-subbundles`(1).
1. Over $M=\mathbb{R}$ let $u\colon\mathbb{R}\times\mathbb{R}\to\mathbb{R}\times\mathbb{R}$, $u(t,v)=(t,tv)$. This is a smooth homomorphism from the product bundle $\mathbb{R}\times\mathbb{R}$ to itself. The rank of $u_t$ is $1$ for $t\ne0$ and $0$ for $t=0$. The kernel $\{(t,v):tv=0\}$ is the union of the two axes of $\mathbb{R}^2$. It is not a smooth subbundle, and not even an embedded submanifold of $\mathbb{R}^2$ ({prf:ref}`ex-not-submanifolds`(4)). So in {prf:ref}`thm-smooth-subbundles`(3) the rank must be constant.

:::

% history

The page follows the tenth chapter of the book of Lee {cite:p}`Lee2013`, where a smooth vector
bundle is a vector bundle whose total space is a smooth manifold and which has local
trivialisations that are diffeomorphisms. By {prf:ref}`prop-total-space-smooth-vector-bundle` this
is the same as an atlas with smooth coordinate changes, which is the definition in the book of
Lang, for Banach spaces as fibres (Chapter III, §1 of {cite}`Lang1999`). Lang also proves there
that exact sequences of vector bundles split over manifolds with partitions of unity, and that a
bundle with a finite trivialisation is a summand of a trivial bundle (Chapter III, Propositions
5.2 and 5.3 of {cite}`Lang1999`). The operations of linear algebra on vector bundles are treated
in a uniform way in the book of Milnor and Stasheff (Theorem 3.6 of {cite}`MilnorStasheff1974`),
which also contains the normal bundle (Corollary 3.4 of {cite}`MilnorStasheff1974`), and
quotients, kernels, and cokernels in problems. Tom Dieck proves the result on homomorphisms of
constant rank for topological vector bundles (Proposition 14.2.3 of {cite}`tomDieck2008`).

The tangent spaces of a differentiable manifold and the normal spaces of a manifold in
$\mathbb{R}^n$ are already in Whitney's paper of 1935 on sphere spaces (p. 609 of
{cite}`Zisman1999`). Milnor and Stasheff call a manifold parallelizable if its tangent bundle is
trivial, and they give $S^2$ as an example of a manifold that is not parallelizable (§2 of
{cite}`MilnorStasheff1974`). Hatcher proves with the degree of maps that $S^n$ has a continuous
vector field without zeros if and only if $n$ is odd (Theorem 2.28 of {cite}`Hatcher2002`). Lee
has $S^3$ and $S^7$ as parallelizable spheres in his exercises (Problems 8-6 and 8-7 of
{cite}`Lee2013`). The history of the topological notion is on [](#sec-vector-bundles).

% formalisation-note

The definition is formalised in the folder `Geometry/Manifold/VectorBundle` of Mathlib. The file `Basic.lean` by Floris van Doorn and Heather Macbeth contains smooth vector bundles, the smooth structure of the total space, and the constructions from trivialisations. `ContMDiffSection.lean` by Heather Macbeth, Floris van Doorn, and Michael Rothgang contains the module of smooth sections, `LocalFrame.lean` by Patrick Massot and Michael Rothgang contains smooth frames, and `Tensoriality.lean` by Patrick Massot, Michael Rothgang, and Heather Macbeth contains the criterion of {prf:ref}`thm-tensoriality`. The bundles of linear maps, of alternating maps, and the pullbacks are in further files of the folder. There a vector bundle is a family of topological vector spaces, its atlas is part of the data, and the base need not be a Hausdorff space.

The Tau Ceti library contains the maximal atlas of smooth local trivialisations, the correspondence between smooth frames and smooth local trivialisations, tensor products, subbundles, quotients, and kernels of maps of constant rank, the existence of smooth metrics, the normal bundle of a smooth embedding, and smooth frames of the tangent bundles of $S^1$, $S^3$, and $S^7$. That the zero section in {prf:ref}`prop-normal-bundle`(4) is a smooth embedding is in Tau Ceti. The isomorphism of $z^*NZ$ with $E$ was not found in Mathlib or in Tau Ceti.
