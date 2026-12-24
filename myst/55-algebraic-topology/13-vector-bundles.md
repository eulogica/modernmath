(sec-vector-bundles)=
# Vector bundles

A vector bundle is a fibre bundle whose fibres are vector spaces and whose local trivialisations can be chosen to be linear on the fibres. The tangent spaces of a sphere form a vector bundle over the sphere, and the lines through the origin of $\mathbb{R}^{n+1}$ form one over the real projective space ({prf:ref}`ex-vector-bundles`).

The fibres may have infinite dimension here. In this case the coordinate changes are required to be continuous for the operator norm, and a set of local trivialisations with this property is part of the structure ({prf:ref}`def-vector-bundle`). If the fibres have finite dimension, the condition holds for all linear local trivialisations ({prf:ref}`prop-linear-coordinate-changes`(2)). The page contains the basic properties of the fibres and of sections ({prf:ref}`prop-vector-bundle-fibres`). A homomorphism of vector bundles over $B$ that is bijective on every fibre is an isomorphism if the fibres are Banach spaces ({prf:ref}`thm-vector-bundle-isomorphism`). It follows that a vector bundle of rank $n$ is trivial if and only if it has $n$ sections that are linearly independent at every point of $B$ ({prf:ref}`prop-vector-bundle-frames`). Vector bundles can be constructed from linear bijections ({prf:ref}`thm-vector-bundle-from-trivialisations`) and from coordinate changes ({prf:ref}`thm-vector-bundle-from-coordinate-changes`). Pullbacks, direct sums, bundles of linear maps, and Riemannian metrics are on [](#sec-vector-bundle-constructions).

On this page $\mathbb{F}$ is one of the fields $\mathbb{R}$ and $\mathbb{C}$, all vector spaces are vector spaces over $\mathbb{F}$, and $F$, $F'$, and $F''$ are normed spaces. The normed space of all continuous linear maps $F\to F'$ ({prf:ref}`def-operator-norm`) is denoted by $\mathcal{L}(F,F')$ here and not by $B(F,F')$, because $B$ is always the base space. We write $\mathcal{L}(F)=\mathcal{L}(F,F)$, and $I_F$ is the identity map of $F$. An *automorphism* of $F$ is a bijection $T\in\mathcal{L}(F)$ with $T^{-1}\in\mathcal{L}(F)$. The notation $E_b$ and $\hat h$ is that of [](#sec-fibre-bundles).

## Continuity in the operator norm

:::{prf:lemma} Continuity in the operator norm
:label: lem-operator-norm-continuity

Let $X$ be a topological space.

1. If $S\colon X\to \mathcal{L}(F,F')$ and $T\colon X\to \mathcal{L}(F',F'')$ are continuous, then so are the maps $X\to \mathcal{L}(F,F'')$, $x\mapsto T(x)S(x)$, and $X\times F\to F'$, $(x,v)\mapsto S(x)v$.
1. Let $F$ have finite dimension, and let $S\colon X\to \mathcal{L}(F,F')$ be a map such that $X\to F'$, $x\mapsto S(x)v$, is continuous for every $v\in F$. Then $S$ is continuous.
1. Let $F$ and $F'$ be Banach spaces and $S\colon X\to \mathcal{L}(F,F')$ a continuous map. The set $X_0$ of all $x\in X$ for which $S(x)$ is bijective is open in $X$. For $x\in X_0$ the inverse of $S(x)$ belongs to $\mathcal{L}(F',F)$, and $X_0\to \mathcal{L}(F',F)$, $x\mapsto S(x)^{-1}$, is continuous.

:::

:::{prf:proof}
(1) For $x,x_0\in X$ and $v,v_0\in F$ we have
$$
\|T(x)S(x)-T(x_0)S(x_0)\|\le\|T(x)-T(x_0)\|\,\|S(x)\|+\|T(x_0)\|\,\|S(x)-S(x_0)\|
$$
and $\|S(x)v-S(x_0)v_0\|\le\|S(x)-S(x_0)\|\,\|v\|+\|S(x_0)\|\,\|v-v_0\|$. The right-hand sides tend to $0$ for $x\to x_0$ and $v\to v_0$.

(2) Let $v_1,\dots,v_n$ be a basis of $F$. The norm $\sum_kt_kv_k\mapsto\sum_k|t_k|$ is equivalent to the norm of $F$ ({prf:ref}`thm-finite-dimensional-norms`). So there is a $C>0$ with $\sum_k|t_k|\le C\|\sum_kt_kv_k\|$ for all $t_1,\dots,t_n\in\mathbb{F}$, and it follows that $\|R\|\le C\max_k\|Rv_k\|$ for all $R\in \mathcal{L}(F,F')$. We apply this to $R=S(x)-S(x_0)$.

(3) If $S(x)$ is bijective, it maps open sets to open sets ({prf:ref}`thm-open-mapping`). So its inverse is continuous, and $S(x)$ is invertible ({prf:ref}`def-invertible-operator`). The set of invertible operators is open in $\mathcal{L}(F,F')$ ({prf:ref}`prop-invertible-operators-open`), so $X_0$ is open. Let $x_0\in X_0$ and $R=S(x_0)^{-1}$. For $x\in X_0$ we have $S(x)^{-1}=(RS(x))^{-1}R$. The map $x\mapsto RS(x)$ is continuous by (1), and the inversion is continuous on the group of all invertible elements of $\mathcal{L}(F)$ ({prf:ref}`prop-invertible-operators-open`). So $x\mapsto S(x)^{-1}$ is continuous.
:::

## Vector bundles

:::{prf:definition} Vector bundle
:label: def-vector-bundle

Let $p\colon E\to B$ be a map of topological spaces, and let a structure of a vector space be given on every fibre $E_b$.

1. A local trivialisation $h$ of $p$ with fibre $F$ over $U$ is *linear* if the map $\hat h\colon E_b\to F$ is linear for every $b\in U$.
1. A *vector bundle atlas* for $p$ with fibre $F$ is a set $\mathcal{A}$ of linear local trivialisations of $p$ with fibre $F$ over open sets that cover $B$, with the following property. For all $h,h'\in\mathcal{A}$, over $U$ and $U'$, there is a continuous map $g\colon U\cap U'\to \mathcal{L}(F)$ with $\hat h'(e)=g(p(e))\hat h(e)$ for all $e\in p^{-1}(U\cap U')$.
1. The map $p$ with the vector space structures on its fibres and a vector bundle atlas with fibre $F$ is a *vector bundle* over $B$ with fibre $F$. It is *real* or *complex* according to the field $\mathbb{F}$. If $F$ has finite dimension $n$, then $n$ is the *rank* of the vector bundle, and a vector bundle of rank $1$ is a *line bundle*.
1. A linear local trivialisation $h$ of $p$ with fibre $F$ is *compatible* with an atlas $\mathcal{A}$ if $\mathcal{A}\cup\{h\}$ is a vector bundle atlas. Two atlases $\mathcal{A}$ and $\mathcal{A}'$ for $p$ with fibre $F$ define the same vector bundle if $\mathcal{A}\cup\mathcal{A}'$ is a vector bundle atlas.

The projection $B\times F\to B$, with the vector space structure of $F$ on every fibre $\{b\}\times F$ and the atlas whose only element is the identity map of $B\times F$, is the *product bundle* over $B$ with fibre $F$.
:::

A vector bundle is a fibre bundle in the sense of {prf:ref}`def-fibre-bundle`, and all statements of [](#sec-fibre-bundles) apply to it. If $p\colon E\to B$ is a vector bundle and $A\subseteq B$, then the restriction $p^{-1}(A)\to A$ is a vector bundle, whose atlas consists of the restrictions of the elements of the atlas of $p$.

:::{prf:proposition} Coordinate changes
:label: prop-linear-coordinate-changes

Let $p\colon E\to B$ be a map of topological spaces with a structure of a vector space on every fibre, and let $h$ and $h'$ be linear local trivialisations of $p$ with fibre $F$ over $U$ and $U'$.

1. For every $b\in U\cap U'$ there is exactly one linear map $g(b)\colon F\to F$ with $\hat h'(e)=g(b)\hat h(e)$ for all $e\in E_b$. It is an automorphism of $F$, and $(b,v)\mapsto g(b)v$ is the coordinate change from $h$ to $h'$, so it is a continuous map $(U\cap U')\times F\to F$. The map $b\mapsto g(b)$ is also called the coordinate change from $h$ to $h'$.
1. If $F$ has finite dimension, then $g\colon U\cap U'\to \mathcal{L}(F)$ is continuous. So if every point of $B$ belongs to an open set over which $p$ has a linear local trivialisation with fibre $F$, then the set of all linear local trivialisations of $p$ with fibre $F$ is a vector bundle atlas.
1. If $h$ and $h'$ are compatible with a vector bundle atlas $\mathcal{A}$ for $p$ with fibre $F$, then $g\colon U\cap U'\to \mathcal{L}(F)$ is continuous. So the set of all linear local trivialisations of $p$ with fibre $F$ that are compatible with $\mathcal{A}$ is a vector bundle atlas, and it is the largest one that contains $\mathcal{A}$.

:::

:::{prf:proof}
(1) Let $\theta$ be the coordinate change from $h$ to $h'$ ({prf:ref}`prop-coordinate-changes`). For $b\in U\cap U'$ the map $\theta(b,\cdot)$ is a homeomorphism from $F$ onto $F$ with $\theta(b,\hat h(e))=\hat h'(e)$ for all $e\in E_b$. The maps $\hat h$ and $\hat h'$ are linear bijections from $E_b$ onto $F$. So $g(b)=\theta(b,\cdot)$ is the only map with the property in the statement, and it is linear. It is a homeomorphism, so $g(b)$ and its inverse are continuous.

(2) The map $b\mapsto g(b)v$ is continuous for every $v\in F$ by (1), so $g$ is continuous by {prf:ref}`lem-operator-norm-continuity`(2).

(3) Let $b_0\in U\cap U'$. There is a $k\in\mathcal{A}$ over an open set $V$ with $b_0\in V$. Let $g_1$ be the coordinate change from $h$ to $k$ and $g_2$ that from $k$ to $h'$. By assumption both are continuous, and $g(b)=g_2(b)g_1(b)$ for $b\in U\cap U'\cap V$. So $g$ is continuous at $b_0$ by {prf:ref}`lem-operator-norm-continuity`(1). The other assertions follow.
:::

It follows from part (3) that “define the same vector bundle” is an equivalence relation on the set of all vector bundle atlases for $p$ with fibre $F$.

:::{prf:proposition} Fibres, algebraic operations, and sections
:label: prop-vector-bundle-fibres

Let $p\colon E\to B$ be a vector bundle with fibre $F$.

1. With the subspace topology every fibre $E_b$ is a topological vector space. If $h$ is a linear local trivialisation of $p$ over $U$ and $b\in U$, then $\hat h\colon E_b\to F$ is a linear homeomorphism. In particular $e\mapsto\|\hat h(e)\|$ is a norm on $E_b$ that defines the topology of $E_b$. If $F$ is a Banach space, then $E_b$ is complete for every norm that defines its topology.
1. If $F$ has finite dimension, then $\dim E_b=\dim F$ for every $b\in B$.
1. The maps $E\times_BE\to E$, $(e,e')\mapsto e+e'$, and $\mathbb{F}\times E\to E$, $(\lambda,e)\mapsto\lambda e$, are continuous.
1. Let $s$ and $s'$ be sections of $p$ over a set $A\subseteq B$ and $\varphi\colon A\to\mathbb{F}$ a continuous function. Then $b\mapsto s(b)+s'(b)$ and $b\mapsto\varphi(b)s(b)$ are sections of $p$ over $A$. The map that sends every $b\in B$ to the zero vector of $E_b$ is a section of $p$. It is called the *zero section*.

:::

:::{prf:proof}
(1) The map $\hat h\colon E_b\to F$ is linear, and it is a homeomorphism by {prf:ref}`prop-fibre-bundle-projection`(2). The normed space $F$ is a topological vector space, so $E_b$ is one too. If a norm defines the topology of $E_b$, then $\hat h$ is an isomorphism of normed spaces ({prf:ref}`prop-bounded-operators`). It maps Cauchy sequences to Cauchy sequences, and its inverse maps convergent sequences to convergent sequences.

(2) This follows from (1).

(3) Let $h$ be a linear local trivialisation of $p$ over $U$. For $e,e'\in p^{-1}(U)$ with $p(e)=p(e')$ and $\lambda\in\mathbb{F}$ we have $\hat h(e+e')=\hat h(e)+\hat h(e')$ and $\hat h(\lambda e)=\lambda\hat h(e)$, and these are continuous functions of $(e,e')$ and of $(\lambda,e)$. So the two maps are continuous by {prf:ref}`prop-fibre-bundle-continuity`(1).

(4) The first two assertions follow from (3). For the zero section $s$ and a linear local trivialisation $h$ over $U$ we have $\hat h(s(b))=0$ for all $b\in U$, so $s$ is continuous by {prf:ref}`prop-fibre-bundle-continuity`(2).
:::

## Homomorphisms

:::{prf:definition} Homomorphism of vector bundles
:label: def-vector-bundle-homomorphism

Let $p\colon E\to B$ and $p'\colon E'\to B$ be vector bundles with fibres $F$ and $F'$. A *homomorphism* from $p$ to $p'$ is a map $u\colon E\to E'$ with $p'\circ u=p$ and the following two properties. For every $b\in B$ the map $u_b\colon E_b\to E_b'$ that agrees with $u$ is linear. For all elements $h$ and $h'$ of the atlases of $p$ and $p'$, over $U$ and $U'$, there is a continuous map $T\colon U\cap U'\to \mathcal{L}(F,F')$ with $\hat h'(u(e))=T(p(e))\hat h(e)$ for all $e\in p^{-1}(U\cap U')$.

An *isomorphism* from $p$ to $p'$ is a bijective homomorphism whose inverse is a homomorphism from $p'$ to $p$. A vector bundle over $B$ with fibre $F$ is *trivial* if it is isomorphic to the product bundle $B\times F\to B$.
:::

:::{prf:proposition} Properties of homomorphisms
:label: prop-vector-bundle-homomorphisms

Let $p\colon E\to B$ and $p'\colon E'\to B$ be vector bundles with fibres $F$ and $F'$, and let $u\colon E\to E'$ be a map with $p'\circ u=p$ that is linear on every fibre.

1. Suppose that every point of $B$ belongs to an open set $U$ over which $p$ and $p'$ have linear local trivialisations $h$ and $h'$ that are compatible with their atlases and for which there is a continuous map $T\colon U\to \mathcal{L}(F,F')$ with $\hat h'(u(e))=T(p(e))\hat h(e)$ for all $e\in p^{-1}(U)$. Then $u$ is a homomorphism.
1. If $u$ is a homomorphism, it is continuous. If $F$ has finite dimension and $u$ is continuous, then $u$ is a homomorphism.
1. The composite of two homomorphisms is a homomorphism. If $u'$ is another homomorphism from $p$ to $p'$ and $\varphi\colon B\to\mathbb{F}$ is a continuous function, then $e\mapsto u(e)+u'(e)$ and $e\mapsto\varphi(p(e))u(e)$ are homomorphisms if $u$ is one.

:::

:::{prf:proof}
(1) Let $k$ and $k'$ be elements of the atlases of $p$ and $p'$ over $V$ and $V'$, and let $b_0\in V\cap V'$. Let $h$, $h'$, and $T$ be as in the assumption, over an open set $U$ with $b_0\in U$. Let $g$ be the coordinate change from $k$ to $h$, and $g'$ that from $h'$ to $k'$. They are continuous maps to $\mathcal{L}(F)$ and $\mathcal{L}(F')$ ({prf:ref}`prop-linear-coordinate-changes`(3)), and $\hat k'(u(e))=g'(b)T(b)g(b)\hat k(e)$ for all $b\in U\cap V\cap V'$ and $e\in E_b$. The map $b\mapsto g'(b)T(b)g(b)$ is continuous by {prf:ref}`lem-operator-norm-continuity`(1). So there is a map $T'\colon V\cap V'\to \mathcal{L}(F,F')$ as in {prf:ref}`def-vector-bundle-homomorphism`, and it is continuous at every point.

(2) Let $u$ be a homomorphism and $h$, $h'$, and $T$ as in {prf:ref}`def-vector-bundle-homomorphism`. The function $\hat h'(u(e))=T(p(e))\hat h(e)$ of $e\in p^{-1}(U\cap U')$ is continuous by {prf:ref}`lem-operator-norm-continuity`(1), and so is $p'\circ u=p$. So $u$ is continuous by {prf:ref}`prop-fibre-bundle-continuity`(1). Conversely let $F$ have finite dimension and let $u$ be continuous. For $h$ and $h'$ as above and $b\in U\cap U'$ let $T(b)v=\hat h'(u(h^{-1}(b,v)))$. The map $T(b)\colon F\to F'$ is linear and continuous, and $b\mapsto T(b)v$ is continuous for every $v\in F$. So $T$ is continuous by {prf:ref}`lem-operator-norm-continuity`(2).

(3) Over a set where all bundles in question have linear local trivialisations that are compatible with their atlases, the composite is given by the product of the two maps $T$, the sum by their sum, and the multiple by $b\mapsto\varphi(b)T(b)$. So the assertions follow from (1) and {prf:ref}`lem-operator-norm-continuity`(1).
:::

By part (1) the homomorphisms do not change if the atlases of $p$ and $p'$ are replaced by other atlases that define the same vector bundles.

:::{prf:theorem} Isomorphisms of vector bundles
:label: thm-vector-bundle-isomorphism

Let $p\colon E\to B$ and $p'\colon E'\to B$ be vector bundles whose fibres $F$ and $F'$ are Banach spaces, and let $u\colon E\to E'$ be a homomorphism from $p$ to $p'$.

1. The set of all $b\in B$ for which $u_b\colon E_b\to E_b'$ is bijective is open.
1. If $u_b$ is bijective for every $b\in B$, then $u$ is an isomorphism of vector bundles.

In particular this holds if $F$ and $F'$ have finite dimension.
:::

:::{prf:proof}
Let $h$, $h'$, and $T$ be as in {prf:ref}`def-vector-bundle-homomorphism`. For $b\in U\cap U'$ the map $u_b$ is bijective if and only if $T(b)$ is. So (1) follows from {prf:ref}`lem-operator-norm-continuity`(3). If all maps $u_b$ are bijective, then $u$ is bijective, and $\hat h(u^{-1}(e'))=T(b)^{-1}\hat h'(e')$ for $b\in U\cap U'$ and $e'\in E_b'$. The map $b\mapsto T(b)^{-1}$ is continuous by the same lemma. So $u^{-1}$ is a homomorphism. Normed spaces of finite dimension are Banach spaces ({prf:ref}`thm-finite-dimensional-norms`).
:::

:::{prf:proposition} Frames
:label: prop-vector-bundle-frames

Let $p\colon E\to B$ be a vector bundle of rank $n$ and $U\subseteq B$ an open set.

1. Let $s_1,\dots,s_n$ be sections of $p$ over $U$ such that $s_1(b),\dots,s_n(b)$ are linearly independent for every $b\in U$. The inverse of the map
   $$
   U\times\mathbb{F}^n\to p^{-1}(U),\qquad(b,(t_1,\dots,t_n))\mapsto t_1s_1(b)+\dots+t_ns_n(b),
   $$
   is a linear local trivialisation of $p$ with fibre $\mathbb{F}^n$ over $U$. Every linear local trivialisation of $p$ with fibre $\mathbb{F}^n$ over $U$ arises in this way from exactly one family $(s_1,\dots,s_n)$.
1. The vector bundle $p$ is trivial if and only if it has $n$ sections that are linearly independent at every point of $B$. In particular a line bundle is trivial if and only if it has a section $s$ with $s(b)\ne0$ for all $b\in B$.
1. Let $s_1,\dots,s_k$ be sections of $p$ over $U$, and let $b_0\in U$ be a point for which $s_1(b_0),\dots,s_k(b_0)$ are linearly independent. There are an open set $V\subseteq U$ with $b_0\in V$ and sections $s_{k+1},\dots,s_n$ of $p$ over $V$ such that $s_1(b),\dots,s_n(b)$ is a basis of $E_b$ for every $b\in V$.

:::

:::{prf:proof}
(1) Let $u$ be the map in the statement. It is continuous by {prf:ref}`prop-vector-bundle-fibres`(3) and linear on every fibre. So it is a homomorphism from the product bundle over $U$ to the restriction of $p$ ({prf:ref}`prop-vector-bundle-homomorphisms`(2)). It is bijective on every fibre, since $\dim E_b=n$ ({prf:ref}`prop-vector-bundle-fibres`(2)). By {prf:ref}`thm-vector-bundle-isomorphism` it is an isomorphism, so its inverse is a linear local trivialisation. Conversely let $h$ be a linear local trivialisation with fibre $\mathbb{F}^n$ over $U$ and $\varepsilon_1,\dots,\varepsilon_n$ the standard basis of $\mathbb{F}^n$. Then $h^{-1}(b,t)=\sum_kt_ks_k(b)$ for the sections $s_k(b)=h^{-1}(b,\varepsilon_k)$, and these are the only sections with this property.

(2) Let $u\colon B\times F\to E$ be an isomorphism of vector bundles and $v_1,\dots,v_n$ a basis of $F$. The sections $b\mapsto u(b,v_k)$ are linearly independent at every point. Conversely, if there are $n$ such sections, then $E$ is isomorphic to $B\times\mathbb{F}^n$ by the proof of (1), and a linear bijection $F\to\mathbb{F}^n$ gives an isomorphism from $B\times F$ to $B\times\mathbb{F}^n$.

(3) Let $h$ be a linear local trivialisation of $p$ over an open set $W\subseteq U$ with $b_0\in W$. We choose $v_{k+1},\dots,v_n\in F$ such that $\hat h(s_1(b_0)),\dots,\hat h(s_k(b_0)),v_{k+1},\dots,v_n$ is a basis of $F$, and let $s_j(b)=h^{-1}(b,v_j)$ for $b\in W$ and $j>k$. As in (1), the map $(b,t)\mapsto\sum_{j=1}^nt_js_j(b)$ is a homomorphism from the product bundle $W\times\mathbb{F}^n\to W$ to the restriction of $p$. It is bijective on the fibre over $b_0$, so by {prf:ref}`thm-vector-bundle-isomorphism`(1) it is bijective on the fibres over all points of an open set $V\subseteq W$ with $b_0\in V$.
:::

## Construction of vector bundles

:::{prf:theorem} Vector bundles from linear bijections
:label: thm-vector-bundle-from-trivialisations

Let $B$ be a topological space, $(E_b)_{b\in B}$ a family of vector spaces, $E$ the set of all pairs $(b,e)$ with $b\in B$ and $e\in E_b$, and $p\colon E\to B$ the map $(b,e)\mapsto b$. We identify $E_b$ with $p^{-1}(\{b\})$. Let $(U_i)_{i\in I}$ be an open cover of $B$, and for $i\in I$ let $h_i\colon p^{-1}(U_i)\to U_i\times F$ be a bijection whose first component is the restriction of $p$ and whose second component $\hat h_i$ is linear on $E_b$ for every $b\in U_i$. Suppose that for all $i,j\in I$ there is a continuous map $g_{ij}\colon U_i\cap U_j\to \mathcal{L}(F)$ with
$$
\hat h_j(e)=g_{ij}(b)\hat h_i(e)\qquad(b\in U_i\cap U_j,\ e\in E_b).
$$
Then there is exactly one topology on $E$ for which $p$ is a vector bundle with the atlas $\{h_i:i\in I\}$.
:::

:::{prf:proof}
For $i,j\in I$ the second component of $h_j\circ h_i^{-1}$ is the map $(b,v)\mapsto g_{ij}(b)v$ on $(U_i\cap U_j)\times F$, which is continuous by {prf:ref}`lem-operator-norm-continuity`(1). By {prf:ref}`thm-topology-from-trivialisations`(1) there is exactly one topology on $E$ for which all $h_i$ are local trivialisations of $p$. They are linear, and the maps $g_{ij}$ are continuous. So they form a vector bundle atlas.
:::

:::{prf:theorem} Vector bundles from coordinate changes
:label: thm-vector-bundle-from-coordinate-changes

Let $(U_i)_{i\in I}$ be an open cover of a topological space $B$, and let $g_{ij}\colon U_i\cap U_j\to \mathcal{L}(F)$ $(i,j\in I)$ be continuous maps with the following properties for all $i,j,k\in I$:

- (i) $g_{ii}(b)=I_F$ for $b\in U_i$;
- (ii) $g_{jk}(b)g_{ij}(b)=g_{ik}(b)$ for $b\in U_i\cap U_j\cap U_k$.

There is a vector bundle $p\colon E\to B$ with fibre $F$ and an atlas $\{h_i:i\in I\}$ such that $h_i$ is a local trivialisation over $U_i$ and $g_{ij}$ is the coordinate change from $h_i$ to $h_j$ for all $i,j\in I$. If $p'\colon E'\to B$ and $h_i'$ $(i\in I)$ have the same properties, there is exactly one isomorphism $u\colon E\to E'$ of vector bundles with $h_i'(u(e))=h_i(e)$ for all $i\in I$ and $e\in p^{-1}(U_i)$.
:::

:::{prf:proof}
By {prf:ref}`lem-operator-norm-continuity`(1) the maps $\theta_{ij}(b,v)=g_{ij}(b)v$ are continuous. So they are a system of coordinate changes ({prf:ref}`def-system-of-coordinate-changes`). Let $p\colon E\to B$ be the fibre bundle of {prf:ref}`thm-bundle-from-coordinate-changes`(1) with its local trivialisations $h_i$. For $b\in U_i$ there is exactly one structure of a vector space on $E_b$ for which the bijection $\hat h_i\colon E_b\to F$ is linear. If $b\in U_i\cap U_j$, then $\hat h_j=g_{ij}(b)\circ\hat h_i$ on $E_b$, and $g_{ij}(b)$ is a linear bijection with the inverse $g_{ji}(b)$ by (i) and (ii). So the structure does not depend on $i$. The maps $h_i$ form a vector bundle atlas, since the maps $g_{ij}$ are continuous.

By {prf:ref}`thm-bundle-from-coordinate-changes`(2) there is exactly one homeomorphism $u\colon E\to E'$ with $p'\circ u=p$ and $h_i'(u(e))=h_i(e)$ for all $i\in I$ and $e\in p^{-1}(U_i)$. It is linear on every fibre, and $\hat h_i'(u(e))=I_F\hat h_i(e)$. So $u$ and its inverse are homomorphisms by {prf:ref}`prop-vector-bundle-homomorphisms`(1).
:::

## Examples

:::{prf:example} Vector bundles over spheres and projective spaces
:label: ex-vector-bundles

For $n\ge0$ let $S^n=\{x\in\mathbb{R}^{n+1}:|x|=1\}$, where $|x|$ is the Euclidean norm, and let $\langle x,y\rangle$ be the Euclidean inner product. We also write $S^1=\{z\in\mathbb{C}:|z|=1\}$.

(1) Let $E=\{(z,w)\in S^1\times\mathbb{C}:w^2=|w|^2z\}$ and $p(z,w)=z$. The fibre over $z$ is the real line that consists of all $(z,t\zeta)$ with $t\in\mathbb{R}$, where $\zeta$ is a square root of $z$. The local trivialisations of {prf:ref}`ex-fibre-bundles`(2) are given by the same formulas on $E$, with $\mathbb{R}$ in the place of $[-1,1]$, and they are linear. So $p$ is a real line bundle. It is called the *Möbius bundle*, and the set of all $(z,w)\in E$ with $|w|\le1$ is the Möbius band. The Möbius bundle is not trivial. Otherwise it would have a section $z\mapsto(z,w(z))$ without zeros ({prf:ref}`prop-vector-bundle-frames`(2)), and $c(z)=w(z)/|w(z)|$ would be a continuous function on $S^1$ with $c(z)^2=z$. The function $\zeta\mapsto c(\zeta^2)/\zeta$ on $S^1$ is continuous with values in $\{-1,1\}$, so it is constant. But its values at $\zeta$ and $-\zeta$ have opposite signs.

(2) Let $n\ge1$ and $TS^n=\{(x,v)\in S^n\times\mathbb{R}^{n+1}:\langle x,v\rangle=0\}$. The projection $TS^n\to S^n$, $(x,v)\mapsto x$, is a real vector bundle of rank $n$, the *tangent bundle* of $S^n$. Let $x_0\in S^n$, let $F$ be the orthogonal complement of $x_0$, and let $U=\{x\in S^n:\langle x,x_0\rangle\ne0\}$. The map
$$
(x,v)\mapsto(x,v-\langle v,x_0\rangle x_0)
$$
from the inverse image of $U$ to $U\times F$ is a linear local trivialisation over $U$. Its inverse is $(x,w)\mapsto(x,w-\frac{\langle w,x\rangle}{\langle x_0,x\rangle}x_0)$. The space $F$ has dimension $n$, and we may replace it by $\mathbb{R}^n$. The tangent bundle of $S^1\subseteq\mathbb{C}$ is trivial, because $z\mapsto(z,iz)$ is a section without zeros.

(3) Let $n\ge1$, and let $\pi\colon S^n\to\mathbb{RP}^n$ be the quotient map onto the real projective space of {prf:ref}`ex-quotient-covering-maps`, so that $\pi(x)=\pi(y)$ if and only if $y=\pm x$. Let
$$
L=\{(\pi(x),v)\in\mathbb{RP}^n\times\mathbb{R}^{n+1}:x\in S^n,\ v\in\mathbb{R}x\}.
$$
The projection $L\to\mathbb{RP}^n$, $(\pi(x),v)\mapsto\pi(x)$, is a real line bundle, the *canonical line bundle* over $\mathbb{RP}^n$. For $x_0\in S^n$ let $U$ be the set of all $\pi(x)$ with $\langle x,x_0\rangle\ne0$. It is open, and $(\pi(x),v)\mapsto(\pi(x),\langle v,x_0\rangle)$ is a linear local trivialisation over $U$ with the inverse
$$
(\pi(x),t)\mapsto\Bigl(\pi(x),\frac t{\langle x,x_0\rangle}x\Bigr).
$$
The right-hand side does not change if $x$ is replaced by $-x$, and it is a continuous function of $x$ and $t$. Since $\pi$ is a covering map, it is a continuous function of $\pi(x)$ and $t$. The canonical line bundle is not trivial. Let $s$ be a section, and write $s(\pi(x))=(\pi(x),f(x)x)$ with a function $f\colon S^n\to\mathbb{R}$. This function is continuous, since $f(x)$ is the inner product of $f(x)x$ and $x$, and we have $f(-x)=-f(x)$. The sphere $S^n$ is connected ({prf:ref}`thm-spheres-connected`), so $f$ has a zero, and so has $s$.

(4) In infinite dimension not all linear local trivialisations are compatible with each other. Let $B$ be the subspace $\{0\}\cup\{1/m:m\ge1\}$ of $\mathbb{R}$ and $F=\ell^2$ with the unit vectors $e_1,e_2,\dots$ ({prf:ref}`ex-sequence-spaces`). For $v=(a_k)_{k\ge1}\in\ell^2$ let $g(0)v=v$ and $g(1/m)v=v+a_{m+1}e_1$. The map $h(b,v)=(b,g(b)v)$ is a bijection of $B\times\ell^2$ onto itself, and its inverse is given by $(0,v)\mapsto(0,v)$ and $(1/m,v)\mapsto(1/m,v-a_{m+1}e_1)$. Both maps are continuous, because $a_{m+1}\to0$ for every $v\in\ell^2$ and
$$
\|g(1/m)v-v_0\|\le\|v-v_0\|+|a_{m+1}|\le2\|v-v_0\|+|a_{m+1}^0|\qquad\text{for }v_0=(a_k^0)_{k\ge1}\in\ell^2.
$$
So the identity map and $h$ are linear local trivialisations over $B$ of the projection $B\times\ell^2\to B$. The coordinate change from the first to the second is $g$, and $\|g(1/m)-g(0)\|=1$ for all $m$. So $g$ is not continuous as a map to $\mathcal{L}(\ell^2)$, and the two local trivialisations do not belong to a common vector bundle atlas.
:::

% history

Whitney's theory, which he developed in the years from 1935 to 1940, was about bundles of spheres.
In his papers of 1935 and 1937 he assigned to every point of a complex a sphere and to every
closed cell a coordinate system, that is, a family of homeomorphisms from a fixed sphere onto the
spheres over the points of the cell. The homeomorphisms that come from two cells must differ by
orthogonal transformations that depend continuously on the point (pp. 609–610 of
{cite}`Zisman1999`). So the coordinate changes of these sphere spaces are of the same kind as
those of the real vector bundles with a Riemannian metric in
{prf:ref}`prop-orthonormal-frames`(2). The tangent space of a differentiable manifold and the
normal space of a manifold in $\mathbb{R}^n$ are already in the paper of 1935 (p. 609 of
{cite}`Zisman1999`). Stiefel's thesis, written at the same time, studies homology classes that are
determined by the tangent bundle of a manifold (Preface of {cite}`MilnorStasheff1974`). In 1943
Ehresmann defined differentiable manifolds in terms of local charts and atlases, and he defined
their tangent bundles (p. 613 of {cite}`Zisman1999`). Chern defined characteristic classes of
complex vector bundles in 1946 (Preface of {cite}`MilnorStasheff1974`), and in 1949 Chern and Sun
classified the fibre bundles with certain classical groups as structure groups over compact metric
absolute neighbourhood retracts (p. 618 of {cite}`Zisman1999`).

In terms of structure groups a vector bundle of rank $n$ is a fibre bundle with fibre
$\mathbb{F}^n$ and the group $\mathrm{GL}_n(\mathbb{F})$ (Section 2 of {cite}`MilnorStasheff1974`;
Chapter 5, Remark 3.3 of {cite}`Husemoller1994`). Lang's book treats vector bundles whose fibres
are Banach spaces. The condition on the coordinate changes in {prf:ref}`def-vector-bundle` is his
condition VB 3, and the same condition is used here for the operator norm on $\mathcal{L}(F)$ if
$F$ is any normed space (Chapter III, Section 1 of {cite}`Lang1999`). The results on bundles of
finite rank follow the books of Husemoller (Chapter 3, Sections 1 and 2 of {cite}`Husemoller1994`)
and tom Dieck (Section 14.2 of {cite}`tomDieck2008`) and Hatcher's notes (Section 1.1 of
{cite}`Hatcher2017`). The proof that the canonical line bundle is not trivial is that of Milnor
and Stasheff (Theorem 2.1 of {cite}`MilnorStasheff1974`).

% formalisation-note

The definition and the two constructions are formalised in Mathlib, in the file `Topology/VectorBundle/Basic.lean` by Nicolò Cavalleri, Sébastien Gouëzel, Heather Macbeth, Patrick Massot, and Floris van Doorn. The dimension of the fibres is in `Topology/VectorBundle/FiniteDimensional.lean` by Patrick Massot. There the scalars form an arbitrary nontrivially normed field, the fibres are given as a family of topological vector spaces, and the atlas is part of the structure of a fibre bundle. The files do not contain {prf:ref}`prop-linear-coordinate-changes`(2) and (3), {prf:ref}`prop-vector-bundle-fibres`(3), sums of sections and multiples of sections by functions, homomorphisms of vector bundles as a notion of their own, {prf:ref}`thm-vector-bundle-isomorphism`, {prf:ref}`prop-vector-bundle-frames`, the uniqueness in {prf:ref}`thm-vector-bundle-from-trivialisations` and {prf:ref}`thm-vector-bundle-from-coordinate-changes`, or the examples.
