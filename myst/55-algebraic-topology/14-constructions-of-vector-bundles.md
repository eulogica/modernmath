(sec-vector-bundle-constructions)=
# Constructions of vector bundles

Many constructions of linear algebra can be carried out on all fibres of a vector bundle at the same time. This page treats pullbacks ({prf:ref}`prop-pullback-vector-bundles`), direct sums ({prf:ref}`prop-direct-sums-vector-bundles`), and the bundles of linear maps and of alternating maps between the fibres of two vector bundles ({prf:ref}`thm-bundle-of-linear-maps` and {prf:ref}`prop-bundle-of-alternating-maps`). In each case the local trivialisations of the given bundles determine those of the new one, and the coordinate changes are obtained by the same construction from the given coordinate changes. The sections of the bundle of linear maps are the homomorphisms.

The second half of the page is about Riemannian metrics, that is, families of inner products on the fibres that depend continuously on the point of the base space. If the rank is finite, continuity can be tested on pairs of vectors ({prf:ref}`prop-riemannian-metric-continuity`(3)). If the fibres near a point of the base space are identified by a local trivialisation, their norms differ by factors that are arbitrarily close to $1$ ({prf:ref}`prop-riemannian-metric-comparison`). Every real vector bundle of finite rank over a paracompact Hausdorff space has a Riemannian metric ({prf:ref}`thm-existence-riemannian-metric`), and therefore it is isomorphic to its dual bundle ({prf:ref}`cor-real-vector-bundle-dual`).

The conventions are those of [](#sec-vector-bundles). In particular $\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$, the letters $F$, $F'$, $F_1$, and so on are normed spaces, and $\mathcal{L}(F,F')$ is the normed space of all continuous linear maps $F\to F'$. If $h$ is a linear local trivialisation of a vector bundle $E\to B$ over $U$ and $b\in U$, then $\hat h_b\colon E_b\to F$ is the restriction of $\hat h$ to $E_b$. It is a linear homeomorphism ({prf:ref}`prop-vector-bundle-fibres`(1)).

## Pullbacks and direct sums

:::{prf:proposition} Pullbacks of vector bundles
:label: prop-pullback-vector-bundles

Let $p\colon E\to B$ be a vector bundle with fibre $F$ and $f\colon B'\to B$ a continuous map. For every $b'\in B'$ the fibre of $f^*p$ over $b'$ has exactly one structure of a vector space for which the canonical map $\tilde f$ sends it linearly onto $E_{f(b')}$.

1. If $h$ is an element of the atlas of $p$ over $U$, then $f^*h(b',e)=(b',\hat h(e))$ defines a linear local trivialisation $f^*h$ of $f^*p$ over $f^{-1}(U)$. The maps $f^*h$ form a vector bundle atlas for $f^*p$ with fibre $F$. If $g$ is the coordinate change from $h$ to $h'$, then $g\circ f$ is the coordinate change from $f^*h$ to $f^*h'$.
1. Let $u\colon E\to E_1$ be a homomorphism from $p$ to a vector bundle $p_1\colon E_1\to B$. Then $(b',e)\mapsto(b',u(e))$ is a homomorphism from $f^*p$ to $f^*p_1$. If $u$ is an isomorphism, so is this homomorphism. In particular $f^*p$ is trivial if $p$ is trivial.
1. Let $q\colon D\to B'$ be a vector bundle of finite rank and $u\colon D\to E$ a continuous map with $p\circ u=f\circ q$ that is linear on every fibre of $q$. Then $d\mapsto(q(d),u(d))$ is a homomorphism from $q$ to $f^*p$. If $u$ maps every fibre $D_{b'}$ bijectively onto $E_{f(b')}$, it is an isomorphism.

:::

:::{prf:proof}
The canonical map sends the fibre of $f^*p$ over $b'$ bijectively onto $E_{f(b')}$. This gives the first assertion.

(1) The map $f^*h$ is a local trivialisation by {prf:ref}`prop-pullback-bundles`(3), and it is linear on the fibres. The sets $f^{-1}(U)$ are open and cover $B'$. If $e\in E_{f(b')}$ and $f(b')\in U\cap U'$, then $\hat h'(e)=g(f(b'))\hat h(e)$, and $g\circ f$ is continuous.

(2) Let $h$ and $h_1$ be elements of the atlases of $p$ and $p_1$ over $U$ and $U_1$, and let $T\colon U\cap U_1\to\mathcal{L}(F,F_1)$ be the continuous map with $\hat h_1(u(e))=T(p(e))\hat h(e)$. For the map in question and the local trivialisations $f^*h$ and $f^*h_1$ the map $T\circ f$ has the corresponding property. So the map is a homomorphism. If $u$ is an isomorphism, the inverse of $u$ gives the inverse homomorphism. The pullback of a product bundle is trivial, because its atlas consists of one map onto $B'\times F$.

(3) The map is continuous by {prf:ref}`prop-pullback-bundles`(1), and it is linear on the fibres. So it is a homomorphism by {prf:ref}`prop-vector-bundle-homomorphisms`(2). If $u$ is bijective on the fibres and $B'\ne\emptyset$, then a fibre of $p$ has finite dimension, because the fibres of $q$ do. So $F$ has finite dimension by {prf:ref}`prop-vector-bundle-fibres`(1), and the second assertion follows from {prf:ref}`thm-vector-bundle-isomorphism`(2).
:::

:::{prf:definition} Direct sum
:label: def-direct-sum-vector-bundles

Let $p_1\colon E_1\to B$ and $p_2\colon E_2\to B$ be vector bundles with fibres $F_1$ and $F_2$. Let $F_1\oplus F_2$ be the vector space $F_1\times F_2$ with the norm $\|(v_1,v_2)\|=\max(\|v_1\|,\|v_2\|)$. The *direct sum*, or *Whitney sum*, of $p_1$ and $p_2$ is the fibre product
$$
E_1\oplus E_2=E_1\times_BE_2\to B,\qquad(e_1,e_2)\mapsto p_1(e_1),
$$
where the fibre over $b\in B$ is the direct sum of the vector spaces $(E_1)_b$ and $(E_2)_b$. Its atlas consists of the maps
$$
h_1\oplus h_2\colon(e_1,e_2)\mapsto\bigl(p_1(e_1),(\hat h_1(e_1),\hat h_2(e_2))\bigr)\qquad(p_1(e_1)=p_2(e_2)\in U_1\cap U_2),
$$
where $h_i$ is an element of the atlas of $p_i$ over $U_i$ for $i=1,2$.
:::

:::{prf:proposition} Direct sums and products
:label: prop-direct-sums-vector-bundles

Let $p_1\colon E_1\to B$ and $p_2\colon E_2\to B$ be vector bundles with fibres $F_1$ and $F_2$.

1. The direct sum $E_1\oplus E_2\to B$ is a vector bundle with fibre $F_1\oplus F_2$. If $g_i$ is the coordinate change from $h_i$ to $h_i'$ for $i=1,2$, where $h_i$ and $h_i'$ are elements of the atlas of $p_i$, then the coordinate change from $h_1\oplus h_2$ to $h_1'\oplus h_2'$ is $b\mapsto g_1(b)\oplus g_2(b)$, where $(S_1\oplus S_2)(v_1,v_2)=(S_1v_1,S_2v_2)$.
1. The maps $e_1\mapsto(e_1,0)$ and $(e_1,e_2)\mapsto e_1$ are homomorphisms from $E_1$ to $E_1\oplus E_2$ and from $E_1\oplus E_2$ to $E_1$, and similarly for $E_2$. If $u_1$ and $u_2$ are homomorphisms from $E_1$ and $E_2$ to a vector bundle $E'\to B$, then $(e_1,e_2)\mapsto u_1(e_1)+u_2(e_2)$ is a homomorphism from $E_1\oplus E_2$ to $E'$. Every homomorphism from $E_1\oplus E_2$ to $E'$ is obtained in this way from exactly one pair $(u_1,u_2)$.
1. Let $q_1\colon D_1\to B_1$ and $q_2\colon D_2\to B_2$ be vector bundles with fibres $F_1$ and $F_2$. The product $q_1\times q_2\colon D_1\times D_2\to B_1\times B_2$, with the direct sum of $(D_1)_{b_1}$ and $(D_2)_{b_2}$ as the fibre over $(b_1,b_2)$, is a vector bundle with fibre $F_1\oplus F_2$. Its atlas consists of the maps $(d_1,d_2)\mapsto((q_1(d_1),q_2(d_2)),(\hat h_1(d_1),\hat h_2(d_2)))$, where $h_i$ is an element of the atlas of $q_i$ for $i=1,2$. If $B_1=B_2=B$, then $(d_1,d_2)\mapsto(q_1(d_1),(d_1,d_2))$ is an isomorphism from $D_1\oplus D_2$ to the pullback of $q_1\times q_2$ along the map $B\to B\times B$, $b\mapsto(b,b)$.

:::

:::{prf:proof}
(1) The maps $h_1\oplus h_2$ are local trivialisations by {prf:ref}`prop-products-of-fibre-bundles`(2), and they are linear on the fibres. The formula for the coordinate changes is clear. Since $\|S_1\oplus S_2\|=\max(\|S_1\|,\|S_2\|)$ for $S_1\in\mathcal{L}(F_1)$ and $S_2\in\mathcal{L}(F_2)$, the map $b\mapsto g_1(b)\oplus g_2(b)$ is continuous.

(2) In the local trivialisations $h_1$ and $h_1\oplus h_2$ the first two maps are given by the constant maps with the values $v_1\mapsto(v_1,0)$ and $(v_1,v_2)\mapsto v_1$. So they are homomorphisms by {prf:ref}`prop-vector-bundle-homomorphisms`(1). The map $(e_1,e_2)\mapsto u_1(e_1)+u_2(e_2)$ is the sum of the composites of $u_1$ and $u_2$ with the homomorphisms $(e_1,e_2)\mapsto e_1$ and $(e_1,e_2)\mapsto e_2$, so it is a homomorphism by {prf:ref}`prop-vector-bundle-homomorphisms`(3). Conversely a homomorphism $u$ from $E_1\oplus E_2$ to $E'$ satisfies $u(e_1,e_2)=u(e_1,0)+u(0,e_2)$. So it is obtained from the homomorphisms $e_1\mapsto u(e_1,0)$ and $e_2\mapsto u(0,e_2)$ and from no other pair.

(3) The maps are local trivialisations of $q_1\times q_2$, since they are products of homeomorphisms up to the order of the factors, and they are linear on the fibres. The coordinate changes $(b_1,b_2)\mapsto g_1(b_1)\oplus g_2(b_2)$ are continuous as in (1). For $B_1=B_2=B$ the map in the statement is bijective and linear on the fibres. In the local trivialisations of $D_1\oplus D_2$ and of the pullback ({prf:ref}`prop-pullback-vector-bundles`(1)) that come from the same $h_1$ and $h_2$, it is given by the constant map with the value $I_{F_1\oplus F_2}$, and so is its inverse. So it is an isomorphism by {prf:ref}`prop-vector-bundle-homomorphisms`(1).
:::

## Bundles of linear maps

:::{prf:theorem} Bundle of linear maps
:label: thm-bundle-of-linear-maps

Let $p\colon E\to B$ and $p'\colon E'\to B$ be vector bundles with fibres $F$ and $F'$. Let $\mathcal{L}(E,E')$ be the set of all pairs $(b,T)$, where $b\in B$ and $T\colon E_b\to E_b'$ is linear and continuous, and let $\pi(b,T)=b$. For elements $h$ and $h'$ of the atlases of $p$ and $p'$ over $U$ and $U'$ let
$$
h'_h\colon\pi^{-1}(U\cap U')\to(U\cap U')\times\mathcal{L}(F,F'),\qquad(b,T)\mapsto(b,\hat h_b'\circ T\circ\hat h_b^{-1}).
$$

1. There is exactly one topology on $\mathcal{L}(E,E')$ for which $\pi$ is a vector bundle with fibre $\mathcal{L}(F,F')$ whose atlas consists of the maps $h'_h$. If $g$ is the coordinate change from $h$ to $k$ and $g'$ that from $h'$ to $k'$, then the coordinate change from $h'_h$ to $k'_k$ sends $b$ to the map $S\mapsto g'(b)Sg(b)^{-1}$ on $\mathcal{L}(F,F')$.
1. For a homomorphism $u$ from $p$ to $p'$ the map $b\mapsto(b,u_b)$ is a section of $\pi$. This defines a bijection from the set of homomorphisms from $p$ to $p'$ onto the set of sections of $\pi$.
1. The evaluation map
   $$
   \mathcal{L}(E,E')\times_BE\to E',\qquad((b,T),e)\mapsto T(e),
   $$
   is continuous. If $E''\to B$ is another vector bundle, the composition
   $$
   \mathcal{L}(E',E'')\times_B\mathcal{L}(E,E')\to\mathcal{L}(E,E''),\qquad((b,T'),(b,T))\mapsto(b,T'\circ T),
   $$
   is continuous.

:::

:::{prf:proof}
(1) The maps $h'_h$ are bijective, and they are linear on the vector space of all continuous linear maps $E_b\to E_b'$. The sets $U\cap U'$ form an open cover of $B$. For $b$ in the intersection of the four open sets that belong to $h$, $k$, $h'$, and $k'$ we have $\hat k_b=g(b)\hat h_b$ and $\hat k_b'=g'(b)\hat h_b'$, so the coordinate change is the map $\Phi(b)S=g'(b)Sg(b)^{-1}$. The map $b\mapsto g(b)^{-1}$ is the coordinate change from $k$ to $h$, so it is continuous. We have
$$
\|\Phi(b)-\Phi(b_0)\|\le\|g'(b)-g'(b_0)\|\,\|g(b)^{-1}\|+\|g'(b_0)\|\,\|g(b)^{-1}-g(b_0)^{-1}\|.
$$
So $\Phi$ is a continuous map to $\mathcal{L}(\mathcal{L}(F,F'))$, and (1) follows from {prf:ref}`thm-vector-bundle-from-trivialisations`.

(2) Let $(u_b)_{b\in B}$ be a family of continuous linear maps $u_b\colon E_b\to E_b'$, and for $h$ and $h'$ as above let $T(b)=\hat h_b'\circ u_b\circ\hat h_b^{-1}$. The map $u\colon E\to E'$ that agrees with $u_b$ on $E_b$ is a homomorphism if and only if all maps $T\colon U\cap U'\to\mathcal{L}(F,F')$ are continuous. The second component of $h'_h(b,u_b)$ is $T(b)$. So by {prf:ref}`prop-fibre-bundle-continuity`(2) this is the case if and only if $b\mapsto(b,u_b)$ is a section. If $u$ is a homomorphism, every $u_b$ is continuous, because $T(b)$ is.

(3) For $b\in U\cap U'$ let $S$ be the second component of $h'_h(b,T)$. Then $\hat h'(T(e))=S\hat h(e)$, and this is a continuous function of $((b,T),e)$ by {prf:ref}`lem-operator-norm-continuity`(1). So the evaluation map is continuous by {prf:ref}`prop-fibre-bundle-continuity`(1). The proof for the composition is the same.
:::

:::{prf:definition} Dual bundle
:label: def-dual-vector-bundle

Let $p\colon E\to B$ and $p'\colon E'\to B$ be vector bundles. The vector bundle $\mathcal{L}(E,E')\to B$ of {prf:ref}`thm-bundle-of-linear-maps` is the *bundle of linear maps* from $E$ to $E'$. The *dual bundle* of $p$ is the vector bundle $E^*=\mathcal{L}(E,B\times\mathbb{F})\to B$. Its fibre over $b\in B$ is identified with the vector space $E_b^*$ of all continuous linear maps $E_b\to\mathbb{F}$. If $p$ has the fibre $F$, then the dual bundle has the fibre $F^*=\mathcal{L}(F,\mathbb{F})$.
:::

An element $h$ of the atlas of $p$ over $U$ gives the local trivialisation $\varphi\mapsto(b,\varphi\circ\hat h_b^{-1})$ $(b\in U,\ \varphi\in E_b^*)$ of the dual bundle.

:::{prf:proposition} Bundles of alternating maps
:label: prop-bundle-of-alternating-maps

Let $k\ge1$. For normed spaces $F$ and $F'$ let $\operatorname{Alt}^k(F,F')$ be the vector space of all continuous alternating $k$-linear maps $\omega\colon F^k\to F'$ with the norm
$$
\|\omega\|=\sup\{\|\omega(v_1,\dots,v_k)\|:v_1,\dots,v_k\in F,\ \|v_1\|,\dots,\|v_k\|\le1\}.
$$
Let $p\colon E\to B$ and $p'\colon E'\to B$ be vector bundles with fibres $F$ and $F'$, let $\operatorname{Alt}^k(E,E')$ be the set of all pairs $(b,\omega)$, where $b\in B$ and $\omega\colon E_b^k\to E_b'$ is continuous, alternating, and $k$-linear, and let $\pi(b,\omega)=b$.

1. There is exactly one topology on $\operatorname{Alt}^k(E,E')$ for which $\pi$ is a vector bundle with fibre $\operatorname{Alt}^k(F,F')$ whose atlas consists of the maps
   $$
   (b,\omega)\mapsto\bigl(b,\hat h_b'\circ\omega\circ(\hat h_b^{-1}\times\dots\times\hat h_b^{-1})\bigr)\qquad(b\in U\cap U'),
   $$
   where $h$ and $h'$ are elements of the atlases of $p$ and $p'$ over $U$ and $U'$.
1. If $b\mapsto(b,\omega_b)$ is a section of $\pi$ and $s_1,\dots,s_k$ are sections of $p$, then $b\mapsto\omega_b(s_1(b),\dots,s_k(b))$ is a section of $p'$.

:::

:::{prf:proof}
(1) The maps are bijective and linear on the fibres. Let $g$ and $g'$ be the coordinate changes between two elements of the atlas of $p$ and two elements of the atlas of $p'$ ({prf:ref}`prop-linear-coordinate-changes`). The coordinate change of $\pi$ is $\Phi(b)=\Psi(g(b)^{-1},g'(b))$, where
$$
\Psi(R,S)\omega=S\circ\omega\circ(R\times\dots\times R)\qquad(R\in\mathcal{L}(F),\ S\in\mathcal{L}(F'),\ \omega\in\operatorname{Alt}^k(F,F')).
$$
Let $m=\max(\|R\|,\|R_0\|)$. If one replaces $R$ by $R_0$ in one variable after the other, one gets
$$
\|\Psi(R,S)-\Psi(R_0,S_0)\|\le\|S-S_0\|\,m^k+\|S_0\|\,k\,m^{k-1}\,\|R-R_0\|.
$$
So $\Psi$ is a continuous map to $\mathcal{L}(\operatorname{Alt}^k(F,F'))$. Since $b\mapsto g(b)^{-1}$ and $b\mapsto g'(b)$ are continuous, $\Phi$ is continuous, and the assertion follows from {prf:ref}`thm-vector-bundle-from-trivialisations`.

(2) Let $h$ and $h'$ be as in (1), let $\eta_b$ be the second component of the image of $(b,\omega_b)$, and let $v_i(b)=\hat h(s_i(b))$. These are continuous functions of $b\in U\cap U'$, and $\hat h'(\omega_b(s_1(b),\dots,s_k(b)))=\eta_b(v_1(b),\dots,v_k(b))$. The evaluation $\operatorname{Alt}^k(F,F')\times F^k\to F'$ is continuous, by an estimate like that in (1). So the assertion follows from {prf:ref}`prop-fibre-bundle-continuity`(2).
:::

## Riemannian metrics

:::{prf:definition} Riemannian metric on a vector bundle
:label: def-riemannian-metric-vector-bundle

Let $p\colon E\to B$ be a real vector bundle. A *Riemannian metric* on $p$ is a family $(\langle\cdot,\cdot\rangle_b)_{b\in B}$, where $\langle\cdot,\cdot\rangle_b$ is an inner product on $E_b$, with the following properties.

- (i) For every $b\in B$ the norm $\|e\|=\langle e,e\rangle_b^{1/2}$ on $E_b$ defines the topology of $E_b$.
- (ii) For $e\in E_b$ let $\rho(e)\in E_b^*$ be the map $e'\mapsto\langle e,e'\rangle_b$. The map $\rho\colon E\to E^*$ is a homomorphism of vector bundles.

:::

The linear map $\rho(e)$ is continuous by (i) and the Cauchy–Schwarz inequality. In the following we often omit the index $b$ of the inner product.

:::{prf:proposition} Continuity of a Riemannian metric
:label: prop-riemannian-metric-continuity

Let $p\colon E\to B$ be a real vector bundle with fibre $F$, and let $\langle\cdot,\cdot\rangle_b$ be an inner product on $E_b$ for every $b\in B$. For a linear local trivialisation $h$ of $p$ over $U$, $b\in U$, and $v,w\in F$ let
$$
(G_h(b)v)(w)=\langle h^{-1}(b,v),h^{-1}(b,w)\rangle_b.
$$

1. Suppose that (i) of {prf:ref}`def-riemannian-metric-vector-bundle` holds. Then $G_h(b)\in\mathcal{L}(F,F^*)$ for all $h$ and $b\in U$. If the inner products are a Riemannian metric, then $G_h\colon U\to\mathcal{L}(F,F^*)$ is continuous for every element $h$ of the atlas. Conversely the inner products are a Riemannian metric if $B$ is covered by open sets $U$ over which there are linear local trivialisations $h$ that are compatible with the atlas and for which $G_h$ is continuous.
1. If the inner products are a Riemannian metric, then the map $E\times_BE\to\mathbb{R}$, $(e,e')\mapsto\langle e,e'\rangle$, is continuous. In particular $e\mapsto\|e\|$ is a continuous function on $E$, and $b\mapsto\langle s(b),s'(b)\rangle$ is a continuous function on $B$ for all sections $s$ and $s'$ of $p$.
1. If $F$ has finite dimension and the map $E\times_BE\to\mathbb{R}$, $(e,e')\mapsto\langle e,e'\rangle$, is continuous, then the inner products are a Riemannian metric.

:::

:::{prf:proof}
(1) By (i) and {prf:ref}`prop-vector-bundle-fibres`(1) the map $\hat h_b^{-1}$ is a continuous linear map from $F$ to $E_b$ with the norm $\|e\|=\langle e,e\rangle^{1/2}$. So there is a $C$ with $\|h^{-1}(b,v)\|\le C\|v\|$ for all $v\in F$ ({prf:ref}`prop-bounded-operators`), and we get $|(G_h(b)v)(w)|\le C^2\|v\|\|w\|$. The local trivialisation of $E^*$ that belongs to $h$ sends $\rho(h^{-1}(b,v))$ to $(b,G_h(b)v)$. So if $\rho$ is a homomorphism, the maps $G_h$ are continuous. For the converse let $h$ be compatible with the atlas of $p$. By the estimate in the proof of {prf:ref}`thm-bundle-of-linear-maps`(1) the local trivialisation of $E^*$ that belongs to $h$ is compatible with the atlas of $E^*$. So the converse follows from {prf:ref}`prop-vector-bundle-homomorphisms`(1).

(2) Let $h$ be an element of the atlas over $U$. On the inverse image of $U$ in $E\times_BE$ we have $\langle e,e'\rangle=(G_h(b)\hat h(e))(\hat h(e'))$ with $b=p(e)$. This is a continuous function of $(e,e')$ by two applications of {prf:ref}`lem-operator-norm-continuity`(1).

(3) Let $h$ be an element of the atlas over $U$ and $b\in U$. The norms $e\mapsto\langle e,e\rangle_b^{1/2}$ and $e\mapsto\|\hat h(e)\|$ on $E_b$ are equivalent ({prf:ref}`thm-finite-dimensional-norms`), and the second one defines the topology of $E_b$. So (i) holds. For all $v,w\in F$ the function $b\mapsto(G_h(b)v)(w)$ is continuous on $U$. By {prf:ref}`lem-operator-norm-continuity`(2), applied to maps from $U$ to $\mathcal{L}(F,\mathbb{R})$, the map $b\mapsto G_h(b)v$ is continuous for every $v\in F$. By the same lemma $G_h$ is continuous. So the assertion follows from (1).
:::

:::{prf:proposition} Comparison of norms
:label: prop-riemannian-metric-comparison

Let $p\colon E\to B$ be a real vector bundle with fibre $F$ and a Riemannian metric, $h$ an element of its atlas over $U$, and $b_0\in U$.

1. For every real number $r>1$ there is an open set $V\subseteq U$ with $b_0\in V$ such that
   $$
   r^{-1}\|h^{-1}(b_0,v)\|\le\|h^{-1}(b,v)\|\le r\|h^{-1}(b_0,v)\|\qquad\text{for all }b\in V\text{ and }v\in F.
   $$
1. There are an open set $V\subseteq U$ with $b_0\in V$ and a real number $C>0$ such that $C^{-1}\|e\|\le\|\hat h(e)\|\le C\|e\|$ for all $e\in p^{-1}(V)$.

:::

:::{prf:proof}
(1) For $b\in U$ and $v\in F$ let $q_b(v)=\|h^{-1}(b,v)\|^2=(G_h(b)v)(v)$ with the notation of {prf:ref}`prop-riemannian-metric-continuity`. The norm of $E_{b_0}$ that comes from the inner product defines the topology of $E_{b_0}$, so $\hat h_{b_0}$ is continuous for this norm ({prf:ref}`prop-vector-bundle-fibres`(1)). So there is a $c>0$ with $\|v\|^2\le c\,q_{b_0}(v)$ for all $v\in F$ ({prf:ref}`prop-bounded-operators`). Let $\delta=1-r^{-2}$. Since $G_h$ is continuous, there is an open set $V\subseteq U$ with $b_0\in V$ and $\|G_h(b)-G_h(b_0)\|\le\delta/c$ for all $b\in V$. For $b\in V$ we get
$$
|q_b(v)-q_{b_0}(v)|\le\frac\delta c\|v\|^2\le\delta q_{b_0}(v),
$$
so $r^{-2}q_{b_0}(v)\le q_b(v)\le(2-r^{-2})q_{b_0}(v)$. Moreover $2-r^{-2}\le r^2$, because $r^2+r^{-2}\ge2$.

(2) The norms $v\mapsto\|v\|$ and $v\mapsto\|h^{-1}(b_0,v)\|$ on $F$ are equivalent, since $\hat h_{b_0}$ is a homeomorphism. So the assertion follows from (1) with $r=2$ and $v=\hat h(e)$.
:::

:::{prf:proposition} Orthonormal frames
:label: prop-orthonormal-frames

Let $p\colon E\to B$ be a real vector bundle of rank $n$ with a Riemannian metric.

1. Let $s_1,\dots,s_n$ be sections of $p$ over an open set $U\subseteq B$ that are linearly independent at every point of $U$. There are sections $t_1,\dots,t_n$ of $p$ over $U$ such that for every $b\in U$ the vectors $t_1(b),\dots,t_n(b)$ are an orthonormal basis of $E_b$ and $t_1(b),\dots,t_k(b)$ span the same subspace as $s_1(b),\dots,s_k(b)$ for $k=1,\dots,n$.
1. Every point of $B$ belongs to an open set $U$ over which $p$ has a linear local trivialisation $h$ with fibre $\mathbb{R}^n$ such that $\langle e,e'\rangle$ is the Euclidean inner product of $\hat h(e)$ and $\hat h(e')$ for all $b\in U$ and $e,e'\in E_b$. The coordinate change between two such local trivialisations has values in the group of orthogonal $n\times n$ matrices.

:::

:::{prf:proof}
(1) We apply the Gram–Schmidt process ({prf:ref}`thm-gram-schmidt`) to $s_1(b),\dots,s_n(b)$ for every $b\in U$. It gives $r_k(b)=s_k(b)-\sum_{j<k}\langle s_k(b),t_j(b)\rangle t_j(b)$ and $t_k(b)=\|r_k(b)\|^{-1}r_k(b)$. By induction on $k$ the maps $r_k$ and $t_k$ are sections, since inner products and norms of sections are continuous ({prf:ref}`prop-riemannian-metric-continuity`(2)) and sums and multiples of sections by continuous functions are sections ({prf:ref}`prop-vector-bundle-fibres`(4)).

(2) By {prf:ref}`prop-vector-bundle-frames`(1), applied to a linear local trivialisation with fibre $\mathbb{R}^n$, there are sections $s_1,\dots,s_n$ as in (1) over an open set $U$ that contains the given point. The local trivialisation $h$ that belongs to $t_1,\dots,t_n$ has the inverse $(b,(x_1,\dots,x_n))\mapsto\sum_kx_kt_k(b)$, so it has the property in the statement. The coordinate change $g$ between two such local trivialisations satisfies $\langle g(b)x,g(b)y\rangle=\langle x,y\rangle$ for the Euclidean inner product.
:::

:::{prf:theorem} Existence of Riemannian metrics
:label: thm-existence-riemannian-metric

Let $B$ be a paracompact Hausdorff space and $p\colon E\to B$ a real vector bundle with fibre $F$. Suppose that the norm of $F$ is equivalent to a norm that comes from an inner product. Then $p$ has a Riemannian metric. In particular every real vector bundle of finite rank over $B$ has a Riemannian metric.
:::

:::{prf:proof}
If the norm of $F$ is replaced by an equivalent one, the topologies of $F$ and $\mathcal{L}(F)$ do not change. So we may assume that the norm of $F$ comes from an inner product $\langle\cdot,\cdot\rangle_F$. If $F$ has finite dimension, there is such a norm, and it is equivalent to the given one ({prf:ref}`thm-finite-dimensional-norms`).

Let $(h_i)_{i\in I}$ be the atlas of $p$, where $h_i$ is a local trivialisation over $U_i$. There is a partition of unity $(\varphi_i)_{i\in I}$ on $B$ ({prf:ref}`def-partition-of-unity`) that is subordinate to $(U_i)_{i\in I}$ ({prf:ref}`thm-partition-of-unity-normal`(2)). For $e,e'\in E_b$ let
$$
\langle e,e'\rangle_b=\sum_{i\in I_b}\varphi_i(b)\langle\hat h_i(e),\hat h_i(e')\rangle_F,\qquad I_b=\{i\in I:\varphi_i(b)>0\}.
$$
The set $I_b$ is finite and not empty, and $b\in U_i$ for $i\in I_b$. So this is an inner product on $E_b$. The norms $e\mapsto\|\hat h_i(e)\|$ $(i\in I_b)$ define the topology of $E_b$ ({prf:ref}`prop-vector-bundle-fibres`(1)), so they are equivalent. It follows that $e\mapsto\langle e,e\rangle_b^{1/2}$ is equivalent to each of them, and (i) of {prf:ref}`def-riemannian-metric-vector-bundle` holds.

Let $k$ be an element of the atlas over $V$ and $b_0\in V$. There is an open set $W\subseteq V$ with $b_0\in W$ such that only finitely many of the functions $\varphi_i$ have a nonzero value on $W$. For these $i$ let $g_i\colon U_i\cap V\to\mathcal{L}(F)$ be the coordinate change from $k$ to $h_i$, and for $b\in W$ and $v,w\in F$ let
$$
(A_i(b)v)(w)=\varphi_i(b)\langle g_i(b)v,g_i(b)w\rangle_F\ \text{ if }b\in U_i,\qquad A_i(b)=0\ \text{ if }b\notin U_i.
$$
Then $G_k(b)=\sum_iA_i(b)$ for $b\in W$ in the notation of {prf:ref}`prop-riemannian-metric-continuity`. For $S,S_0\in\mathcal{L}(F)$ and $\|v\|,\|w\|\le1$ we have
$$
|\langle Sv,Sw\rangle_F-\langle S_0v,S_0w\rangle_F|\le\|S-S_0\|(\|S\|+\|S_0\|).
$$
So $A_i\colon W\to\mathcal{L}(F,F^*)$ is continuous on $W\cap U_i$. It is zero on the open set $W\setminus\operatorname{supp}(\varphi_i)$. These two sets cover $W$, since $\operatorname{supp}(\varphi_i)\subseteq U_i$. So $A_i$ is continuous, and $G_k$ is continuous on $W$. By {prf:ref}`prop-riemannian-metric-continuity`(1) the inner products are a Riemannian metric.
:::

:::{prf:corollary} Real vector bundles and their duals
:label: cor-real-vector-bundle-dual

Let $p\colon E\to B$ be a real vector bundle whose fibre $F$ is a Banach space.

1. If $p$ has a Riemannian metric, then $\rho\colon E\to E^*$, $\rho(e)=\langle e,\cdot\rangle$, is an isomorphism of vector bundles.
1. If $F$ has finite dimension and $B$ is a paracompact Hausdorff space, then $E$ and $E^*$ are isomorphic.

:::

:::{prf:proof}
(1) The map $\rho$ is a homomorphism by definition. The space $E_b$ is complete for the norm that comes from the inner product ({prf:ref}`prop-vector-bundle-fibres`(1)), so it is a Hilbert space, and $\rho$ maps it bijectively onto $E_b^*$ by {prf:ref}`thm-riesz-frechet`. The spaces $F$ and $F^*$ are Banach spaces ({prf:ref}`prop-operator-space-complete`). So $\rho$ is an isomorphism by {prf:ref}`thm-vector-bundle-isomorphism`(2).

(2) This follows from (1) and {prf:ref}`thm-existence-riemannian-metric`.
:::

Two families of complementary subspaces of the fibres of a real vector bundle of finite rank depend continuously on the point if and only if both form closed sets ({prf:ref}`thm-complementary-families-of-subspaces` and {prf:ref}`prop-local-bases-of-complementary-families`).

## Examples

:::{prf:example} Constructions with tangent bundles and line bundles
:label: ex-vector-bundle-constructions

We use the notation of {prf:ref}`ex-vector-bundles`. A continuous map between vector bundles of finite rank over $B$ that is linear and bijective on the fibres and commutes with the projections is an isomorphism, by {prf:ref}`prop-vector-bundle-homomorphisms`(2) and {prf:ref}`thm-vector-bundle-isomorphism`(2).

(1) Let $n\ge1$. The direct sum of the tangent bundle of $S^n$ and the product bundle $S^n\times\mathbb{R}$ is trivial. An isomorphism onto $S^n\times\mathbb{R}^{n+1}$ is
$$
((x,v),(x,t))\mapsto(x,v+tx).
$$
On the fibre over $x$ it is bijective, because $\mathbb{R}^{n+1}$ is the direct sum of $\mathbb{R}x$ and the orthogonal complement of $x$.

(2) Let $L\to\mathbb{RP}^n$ be the canonical line bundle and
$$
L^\perp=\{(\pi(x),w)\in\mathbb{RP}^n\times\mathbb{R}^{n+1}:\langle x,w\rangle=0\}.
$$
The projection $L^\perp\to\mathbb{RP}^n$ is a real vector bundle of rank $n$. For $x_0\in S^n$ let $U$ be the set of all $\pi(x)$ with $\langle x,x_0\rangle\ne0$. The formulas of {prf:ref}`ex-vector-bundles`(2) define a linear local trivialisation of $L^\perp$ over $U$, since they do not change if $x$ is replaced by $-x$. The map $((\pi(x),v),(\pi(x),w))\mapsto(\pi(x),v+w)$ is an isomorphism from $L\oplus L^\perp$ onto $\mathbb{RP}^n\times\mathbb{R}^{n+1}$. So the direct sum is trivial, although $L$ is not. The line bundle $\mathcal{L}(L,L)$ is also trivial, because the identity maps of the fibres form a section without zeros.

(3) Let $p\colon E\to S^1$ be the Möbius bundle of {prf:ref}`ex-vector-bundles`(1), $m$ an integer, and $f\colon S^1\to S^1$ the map $f(z)=z^m$. The total space $f^*E$ consists of all $(z,(z^m,w))$ with $w\in\mathbb{C}$ and $w^2=|w|^2z^m$. If $m=2j$ is even, then $z\mapsto(z,(z^m,z^j))$ is a section without zeros, so $f^*p$ is trivial. If $m=2j+1$ is odd, then $(z,(z^m,w))\mapsto(z,z^{-j}w)$ is an isomorphism from $f^*E$ to $E$, so $f^*p$ is not trivial.

(4) The Euclidean inner product of $\mathbb{R}^{n+1}$ gives inner products on the fibres of $TS^n$, $L$, and $L^\perp$. They are Riemannian metrics by {prf:ref}`prop-riemannian-metric-continuity`(3). So these vector bundles are isomorphic to their dual bundles by {prf:ref}`cor-real-vector-bundle-dual`(1).
:::

% history

Pullbacks and direct sums appear in Whitney's paper of 1937 on sphere spaces. The sphere space
induced by a map is defined there in connection with the classification of sphere spaces, and the
direct sum is called the product of two sphere spaces (p. 610 of {cite}`Zisman1999`).
Restrictions, pullbacks, products, and direct sums are the first constructions in the chapter of
the book of Milnor and Stasheff on new vector bundles from old ones, and the same chapter treats
all constructions that come from continuous functors of vector spaces (Section 3 of
{cite}`MilnorStasheff1974`). Lang does the same for functors on Banach spaces. The bundles of
linear and of alternating maps are examples (Chapter III, Section 4 of {cite}`Lang1999`).
Husemoller obtains the bundle that belongs to a continuous functor from the coordinate changes
(Chapter 5, Theorem 6.2 of {cite}`Husemoller1994`). The calculations with the tangent bundles of
the spheres, the canonical line bundles, and the pullbacks of the Möbius bundle in
{prf:ref}`ex-vector-bundle-constructions` follow Hatcher's notes (Sections 1.1 and 1.2 of
{cite}`Hatcher2017`).

Whitney's sphere spaces have coordinate changes in the orthogonal group (p. 610 of
{cite}`Zisman1999`). In Steenrod's terminology a Riemannian metric on a vector bundle gives rise
to a reduction of its structural group from the general linear group to the orthogonal group
(Section 2 of {cite}`MilnorStasheff1974`). Ehresmann studied the reduction of the structural group
in 1942 (pp. 145–147 of {cite}`Ehresmann1942`), and in 1943 he used his results to prove that every differentiable manifold has a
Riemannian structure (p. 613 of {cite}`Zisman1999`). The proof of
{prf:ref}`thm-existence-riemannian-metric` with a partition of unity is that in the books of tom
Dieck (Proposition 14.5.1 of {cite}`tomDieck2008`) and Lang (Chapter VII, Proposition 1.1 of
{cite}`Lang1999`). Lang's version is about fibres that are Hilbert spaces up to an equivalent
norm. The isomorphism of a real vector bundle with its dual bundle is a problem in the book of
Milnor and Stasheff (Problem 3-D of {cite}`MilnorStasheff1974`).

% formalisation-note

The constructions are formalised in Mathlib. Pullbacks and direct sums are in `Topology/VectorBundle/Constructions.lean` by Nicolò Cavalleri, Sébastien Gouëzel, Heather Macbeth, and Floris van Doorn, bundles of linear maps in `Topology/VectorBundle/Hom.lean` by Heather Macbeth and Floris van Doorn, and bundles of alternating maps in `Topology/VectorBundle/ContinuousAlternatingMap.lean` by Yury Kudryashov, Heather Macbeth, and Floris van Doorn. Riemannian metrics are in `Topology/VectorBundle/Riemannian.lean` by Sébastien Gouëzel. Except in the last file the scalars form an arbitrary nontrivially normed field, and in the second file the linear maps may be semilinear. The files do not contain the uniqueness of the topologies in {prf:ref}`thm-bundle-of-linear-maps`(1) and {prf:ref}`prop-bundle-of-alternating-maps`(1), {prf:ref}`prop-pullback-vector-bundles`(2) and (3), {prf:ref}`prop-direct-sums-vector-bundles`(2) and (3), {prf:ref}`thm-bundle-of-linear-maps`(2) as a bijection, the continuity of the composition in {prf:ref}`thm-bundle-of-linear-maps`(3), {prf:ref}`prop-bundle-of-alternating-maps`(2), {prf:ref}`prop-riemannian-metric-continuity`(1) and (3), {prf:ref}`prop-orthonormal-frames`, {prf:ref}`thm-existence-riemannian-metric`, {prf:ref}`cor-real-vector-bundle-dual`, or the examples.
