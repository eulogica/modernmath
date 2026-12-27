(sec-fibre-bundle-constructions)=
# Constructions of fibre bundles

This page contains the standard ways to obtain a new fibre bundle from given ones or from local data. A fibre bundle over $B$ can be pulled back along a continuous map $B'\to B$ ({prf:ref}`prop-pullback-bundles`). The restriction of a bundle to a subspace of $B$ is a special case, and so is the fibre product of two bundles over $B$ ({prf:ref}`prop-products-of-fibre-bundles`). As a first application, paths in $B$ can be lifted to $E$ ({prf:ref}`cor-paths-in-fibre-bundles`).

A fibre bundle can also be constructed from its coordinate changes. Suppose that an open cover $(U_i)$ of $B$ is given and, for all $i$ and $j$, a family of homeomorphisms of the fibre $F$ that depends continuously on the points of $U_i\cap U_j$. If these families satisfy the cocycle condition, the products $U_i\times F$ can be glued together into a fibre bundle over $B$, and this bundle is unique up to a unique isomorphism that respects the local trivialisations ({prf:ref}`thm-bundle-from-coordinate-changes`). Sections and isomorphisms can then be described in terms of the coordinate changes ({prf:ref}`prop-sections-from-coordinate-changes`). In practice the total space is often given as a set, together with bijections that are to become the local trivialisations. {prf:ref}`thm-topology-from-trivialisations` says when there is a topology on it with this property.

The notation is that of [](#sec-fibre-bundles). In particular $\hat h$ is the second component of a local trivialisation $h$, and $E_b$ is the fibre over $b$.

## Pullbacks and products

:::{prf:definition} Pullback and fibre product
:label: def-pullback-bundle

Let $p\colon E\to B$ be a continuous map of topological spaces.

1. Let $f\colon B'\to B$ be a continuous map. The *pullback* of $E$ along $f$ is the subspace
   $$
   f^*E=\{(b',e)\in B'\times E:f(b')=p(e)\}
   $$
   of $B'\times E$. The *pullback* of $p$ along $f$ is the map $f^*p\colon f^*E\to B'$, $(b',e)\mapsto b'$, and the *canonical map* is $\tilde f\colon f^*E\to E$, $(b',e)\mapsto e$. So $p\circ\tilde f=f\circ f^*p$.
1. The *restriction* of $p$ to a set $A\subseteq B$ is the map $p^{-1}(A)\to A$ that agrees with $p$.
1. Let $p_1\colon E_1\to B$ and $p_2\colon E_2\to B$ be continuous maps. Their *fibre product* is the subspace
   $$
   E_1\times_BE_2=\{(e_1,e_2)\in E_1\times E_2:p_1(e_1)=p_2(e_2)\}
   $$
   of $E_1\times E_2$ with the map $E_1\times_BE_2\to B$, $(e_1,e_2)\mapsto p_1(e_1)$.

:::

:::{prf:proposition} Pullbacks
:label: prop-pullback-bundles

Let $p\colon E\to B$ and $f\colon B'\to B$ be continuous maps.

1. A map $u$ from a topological space $X$ to $f^*E$ is continuous if and only if $f^*p\circ u$ and $\tilde f\circ u$ are continuous. For all continuous maps $v\colon X\to B'$ and $w\colon X\to E$ with $f\circ v=p\circ w$ there is exactly one continuous map $u\colon X\to f^*E$ with $f^*p\circ u=v$ and $\tilde f\circ u=w$.
1. The canonical map $\tilde f$ sends the fibre of $f^*p$ over $b'\in B'$ homeomorphically onto the fibre of $p$ over $f(b')$.
1. If $h$ is a local trivialisation of $p$ with fibre $F$ over $U$, then $(b',e)\mapsto(b',\hat h(e))$ is a local trivialisation of $f^*p$ with fibre $F$ over $f^{-1}(U)$. So if $p$ is a fibre bundle with fibre $F$, then $f^*p$ is one, and if $p$ is trivial with fibre $F$, then so is $f^*p$.
1. The map $s\mapsto\tilde f\circ s$ is a bijection from the set of sections of $f^*p$ onto the set of continuous maps $t\colon B'\to E$ with $p\circ t=f$.
1. If $f$ is the inclusion of a subspace $A\subseteq B$, then $\tilde f$ is a homeomorphism of $f^*E$ onto $p^{-1}(A)$. So the restriction of a fibre bundle to $A$ is a fibre bundle with the same fibre.
1. If $g\colon B''\to B'$ is a continuous map, then $(b'',e)\mapsto(b'',(g(b''),e))$ is an isomorphism over $B''$ from $(f\circ g)^*p$ to $g^*(f^*p)$.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-subspace-maps`(1) and {prf:ref}`prop-product-continuity`(1) the map $u$ is continuous if and only if its two components $f^*p\circ u$ and $\tilde f\circ u$ are. The map in the second assertion is $u(x)=(v(x),w(x))$.

(2) The fibre of $f^*p$ over $b'$ is $\{b'\}\times E_{f(b')}$, and $\tilde f$ maps it homeomorphically onto $E_{f(b')}$ ({prf:ref}`prop-product-sections`(2)).

(3) The set of all $(b',e)\in f^*E$ with $f(b')\in U$ is open in $f^*E$, and for such a point we have $e\in p^{-1}(U)$. So the map $(b',e)\mapsto(b',\hat h(e))$ is defined and continuous on it. Its inverse is $(b',v)\mapsto(b',h^{-1}(f(b'),v))$, which has values in $f^*E$ because $p(h^{-1}(f(b'),v))=f(b')$, and is continuous by (1).

(4) By (1), applied to $X=B'$ and the identity $v$ of $B'$, for every continuous map $t\colon B'\to E$ with $p\circ t=f$ there is exactly one section $s$ of $f^*p$ with $\tilde f\circ s=t$. Conversely $p\circ\tilde f\circ s=f\circ f^*p\circ s=f$ for every section $s$ of $f^*p$.

(5) The inverse $p^{-1}(A)\to f^*E$ is $e\mapsto(p(e),e)$, and it is continuous. The second assertion follows from (3).

(6) By (1) the map is continuous, and so is its inverse $(b'',(b',e))\mapsto(b'',e)$. It is compatible with the projections onto $B''$.
:::

:::{prf:proposition} Products and changes by homeomorphisms
:label: prop-products-of-fibre-bundles

Let $p_1\colon E_1\to B_1$ and $p_2\colon E_2\to B_2$ be fibre bundles with fibres $F_1$ and $F_2$.

1. The map $p_1\times p_2\colon E_1\times E_2\to B_1\times B_2$ is a fibre bundle with fibre $F_1\times F_2$.
1. If $B_1=B_2=B$, the fibre product $E_1\times_BE_2\to B$ is a fibre bundle with fibre $F_1\times F_2$. If $h_i$ is a local trivialisation of $p_i$ over $U$ for $i=1,2$, then $(e_1,e_2)\mapsto(p_1(e_1),(\hat h_1(e_1),\hat h_2(e_2)))$ is one of the fibre product over $U$. The sections of the fibre product are the maps $b\mapsto(s_1(b),s_2(b))$, where $s_i$ is a section of $p_i$.
1. Let $\varphi\colon E'\to E_1$, $\psi\colon B_1\to B'$, and $\chi\colon F_1\to F'$ be homeomorphisms of topological spaces. Then $\psi\circ p_1\circ\varphi\colon E'\to B'$ is a fibre bundle with fibre $F'$.

:::

:::{prf:proof}
(1) Let $h_i$ be a local trivialisation of $p_i$ over $U_i\subseteq B_i$ for $i=1,2$. The map
$$
(e_1,e_2)\mapsto\bigl((p_1(e_1),p_2(e_2)),(\hat h_1(e_1),\hat h_2(e_2))\bigr)
$$
is a homeomorphism of $p_1^{-1}(U_1)\times p_2^{-1}(U_2)$ onto $(U_1\times U_2)\times(F_1\times F_2)$, because it is the composite of $h_1\times h_2$ and an interchange of the factors ({prf:ref}`prop-product-continuity`). The sets $U_1\times U_2$ are open and cover $B_1\times B_2$.

(2) Let $\delta\colon B\to B\times B$ be the map $b\mapsto(b,b)$. The map $(b,(e_1,e_2))\mapsto(e_1,e_2)$ is a homeomorphism from the pullback of $E_1\times E_2$ along $\delta$ onto $E_1\times_BE_2$ that is compatible with the maps to $B$; its inverse is $(e_1,e_2)\mapsto(p_1(e_1),(e_1,e_2))$. So the first two assertions follow from (1) and {prf:ref}`prop-pullback-bundles`(3). The last assertion holds because a map to $E_1\times_BE_2$ is continuous if and only if its two components are.

(3) If $h$ is a local trivialisation of $p_1$ over $U$, then $e'\mapsto(\psi(p_1(\varphi(e'))),\chi(\hat h(\varphi(e'))))$ is a local trivialisation of $\psi\circ p_1\circ\varphi$ over $\psi(U)$ with fibre $F'$.
:::

:::{prf:corollary} Lifting of paths
:label: cor-paths-in-fibre-bundles

Let $p\colon E\to B$ be a fibre bundle with fibre $F$, $\gamma\colon[0,1]\to B$ a path, and $e\in E$ a point with $p(e)=\gamma(0)$. There is a path $\tilde\gamma\colon[0,1]\to E$ with $p\circ\tilde\gamma=\gamma$ and $\tilde\gamma(0)=e$.
:::

:::{prf:proof}
By {prf:ref}`prop-pullback-bundles`(3) and {prf:ref}`thm-bundles-over-intervals`(3) the pullback $\gamma^*p$ is trivial. Let $h\colon\gamma^*E\to[0,1]\times F$ be a local trivialisation over $[0,1]$. The point $(0,e)$ belongs to $\gamma^*E$. Let $v=\hat h(0,e)$. Then $s(t)=h^{-1}(t,v)$ is a section of $\gamma^*p$ with $s(0)=(0,e)$. By {prf:ref}`prop-pullback-bundles`(4) the path $\tilde\gamma=\tilde f\circ s$, where $\tilde f\colon\gamma^*E\to E$ is the canonical map, has the desired properties.
:::

## Bundles from coordinate changes

:::{prf:definition} System of coordinate changes
:label: def-system-of-coordinate-changes

Let $B$ and $F$ be topological spaces and $(U_i)_{i\in I}$ an open cover of $B$. A *system of coordinate changes* for this cover with fibre $F$ is a family of continuous maps $\theta_{ij}\colon(U_i\cap U_j)\times F\to F$ ($i,j\in I$) such that the following identities hold for all $i,j,k\in I$ and $v\in F$:

- (i) $\theta_{ii}(b,v)=v$ for $b\in U_i$;
- (ii) $\theta_{jk}(b,\theta_{ij}(b,v))=\theta_{ik}(b,v)$ for $b\in U_i\cap U_j\cap U_k$.

Condition (ii) is called the *cocycle condition*.
:::

By {prf:ref}`prop-coordinate-changes` the coordinate changes of a family of local trivialisations over the sets of an open cover form such a system. The following theorem is the converse.

:::{prf:theorem} Construction from coordinate changes
:label: thm-bundle-from-coordinate-changes

Let $(\theta_{ij})_{i,j\in I}$ be a system of coordinate changes for an open cover $(U_i)_{i\in I}$ of a topological space $B$ with fibre $F$.

1. There is a fibre bundle $p\colon E\to B$ with fibre $F$ that has local trivialisations $h_i$ over $U_i$ $(i\in I)$ such that $\theta_{ij}$ is the coordinate change from $h_i$ to $h_j$ for all $i,j\in I$.
1. Let $p'\colon E'\to B$ and $h_i'$ $(i\in I)$ have the same properties. There is exactly one isomorphism $\varphi\colon E\to E'$ over $B$ with $h'_i(\varphi(e))=h_i(e)$ for all $i\in I$ and $e\in p^{-1}(U_i)$.

:::

:::{prf:proof}
(1) Let $X_i=U_i\times F$ and $X_{ij}=(U_i\cap U_j)\times F$. The set $X_{ij}$ is open in $X_i$, and $(b,v)\mapsto(b,\theta_{ij}(b,v))$ is a continuous map $X_{ij}\to X_{ji}$. By (i) and (ii) in {prf:ref}`def-system-of-coordinate-changes` these are gluing data ({prf:ref}`def-gluing-data`). Let $E$ be the space obtained by gluing ({prf:ref}`def-glued-space`), with the maps $\varphi_i\colon U_i\times F\to E$. By {prf:ref}`thm-gluing` the maps $\varphi_i$ are open embeddings, their images cover $E$, and we have
$$
\varphi_i(b,v)=\varphi_j(b',v')\quad\text{if and only if}\quad b=b'\in U_i\cap U_j\text{ and }v'=\theta_{ij}(b,v).
$$
So there is a map $p\colon E\to B$ with $p(\varphi_i(b,v))=b$ for all $i\in I$ and $(b,v)\in U_i\times F$. If $b\in U_i\cap U_j$, then $\varphi_j(b,v)=\varphi_i(b,\theta_{ji}(b,v))$. Therefore $p^{-1}(U_i)=\varphi_i(U_i\times F)$, and this set is open in $E$. The inverse $h_i\colon p^{-1}(U_i)\to U_i\times F$ of $\varphi_i$ is a local trivialisation of $p$ over $U_i$, and $h_j(h_i^{-1}(b,v))=(b,\theta_{ij}(b,v))$ for $b\in U_i\cap U_j$.

(2) The map $\varphi$ must agree with $h_i'^{-1}\circ h_i$ on $p^{-1}(U_i)$, so there is at most one. For $i,j\in I$ the maps $h_j\circ h_i^{-1}$ and $h_j'\circ h_i'^{-1}$ agree on $(U_i\cap U_j)\times F$. It follows that $h_i'^{-1}\circ h_i$ and $h_j'^{-1}\circ h_j$ agree on $p^{-1}(U_i\cap U_j)$, so $\varphi$ is well defined. It is continuous on the open sets $p^{-1}(U_i)$, which cover $E$, hence continuous ({prf:ref}`prop-pasting`(1)), and we have $p'\circ\varphi=p$. In the same way the maps $h_i^{-1}\circ h_i'$ define a continuous map $E'\to E$, which is inverse to $\varphi$.
:::

:::{prf:proposition} Sections and isomorphisms
:label: prop-sections-from-coordinate-changes

Let $(U_i)_{i\in I}$ be an open cover of a topological space $B$, let $p\colon E\to B$ be a map with local trivialisations $h_i$ over $U_i$ with fibre $F$ $(i\in I)$, and let $\theta_{ij}$ be the coordinate change from $h_i$ to $h_j$.

1. If $s$ is a section of $p$, let $s_i(b)=\hat h_i(s(b))$ for $i\in I$ and $b\in U_i$. This gives a bijection from the set of sections of $p$ onto the set of families of continuous maps $s_i\colon U_i\to F$ with $s_j(b)=\theta_{ij}(b,s_i(b))$ for all $i,j\in I$ and $b\in U_i\cap U_j$.
1. Let $v\in F$ be an element with $\theta_{ij}(b,v)=v$ for all $i,j\in I$ and $b\in U_i\cap U_j$. There is exactly one section $s$ of $p$ with $\hat h_i(s(b))=v$ for all $i\in I$ and $b\in U_i$.
1. Let $p'\colon E'\to B$ be a map with local trivialisations $h_i'$ over $U_i$ with fibre $F'$ $(i\in I)$, and let $\theta_{ij}'$ be the coordinate change from $h_i'$ to $h_j'$. The maps $p$ and $p'$ are isomorphic over $B$ if and only if there are homeomorphisms $\Lambda_i\colon U_i\times F\to U_i\times F'$ of the form $\Lambda_i(b,v)=(b,\lambda_i(b,v))$ with
   $$
   \lambda_j(b,\theta_{ij}(b,v))=\theta'_{ij}(b,\lambda_i(b,v))\qquad(i,j\in I,\ b\in U_i\cap U_j,\ v\in F).
   $$

:::

:::{prf:proof}
(1) By {prf:ref}`prop-fibre-bundle-continuity`(2) a map $s\colon B\to E$ with $p\circ s=\mathrm{id}$ is continuous if and only if all maps $s_i$ are. The identity $s_j(b)=\theta_{ij}(b,s_i(b))$ is the last assertion of {prf:ref}`prop-coordinate-changes` for $e=s(b)$. Conversely, if $(s_i)$ is a family as in the statement, then $h_i^{-1}(b,s_i(b))=h_j^{-1}(b,s_j(b))$ for $b\in U_i\cap U_j$. So there is exactly one map $s\colon B\to E$ with $h_i(s(b))=(b,s_i(b))$ for all $i\in I$ and $b\in U_i$.

(2) This is (1) for the constant maps $s_i$ with value $v$.

(3) If $\varphi$ is an isomorphism over $B$ from $p$ to $p'$, then the maps $\Lambda_i(b,v)=h_i'(\varphi(h_i^{-1}(b,v)))$ are homeomorphisms of the given form. For $b\in U_i\cap U_j$ we have
$$
\Lambda_j\circ(h_j\circ h_i^{-1})=h_j'\circ\varphi\circ h_i^{-1}=(h_j'\circ h_i'^{-1})\circ\Lambda_i
$$
on $\{b\}\times F$, and this is the identity in the statement. Conversely let homeomorphisms $\Lambda_i$ be given that satisfy the identity. Then the same equation shows that the maps $h_i'^{-1}\circ\Lambda_i\circ h_i\colon p^{-1}(U_i)\to p'^{-1}(U_i)$ and $h_j'^{-1}\circ\Lambda_j\circ h_j$ agree on $p^{-1}(U_i\cap U_j)$. So they define a bijection $\varphi\colon E\to E'$ with $p'\circ\varphi=p$. The bijection and its inverse are continuous by {prf:ref}`prop-pasting`(1).
:::

:::{prf:theorem} Topology from local trivialisations
:label: thm-topology-from-trivialisations

Let $E$ be a set, $B$ and $F$ topological spaces, $p\colon E\to B$ a map, and $(U_i)_{i\in I}$ an open cover of $B$. For $i\in I$ let $h_i\colon p^{-1}(U_i)\to U_i\times F$ be a bijection whose first component is the restriction of $p$. Suppose that the map $h_j\circ h_i^{-1}\colon(U_i\cap U_j)\times F\to(U_i\cap U_j)\times F$ is continuous for all $i,j\in I$.

1. There is exactly one topology on $E$ for which all $h_i$ are local trivialisations of $p$. With this topology $p$ is a fibre bundle with fibre $F$. A set $W\subseteq E$ is open if and only if $h_i(W\cap p^{-1}(U_i))$ is open in $U_i\times F$ for every $i\in I$.
1. Let $A\subseteq B$. A map $g$ from $E$ with this topology to a topological space is continuous on $p^{-1}(A)$ if and only if $g\circ h_i^{-1}$ is continuous on $(A\cap U_i)\times F$ for every $i\in I$.
1. Suppose that a topology is given on every fibre $E_b=p^{-1}(\{b\})$ and that for every $b\in B$ there is $i\in I$ with $b\in U_i$ such that $\hat h_i\colon E_b\to F$ is a homeomorphism. Then the given topology of $E_b$ is the subspace topology for every $b\in B$.

:::

:::{prf:proof}
(1) Let $\theta_{ij}(b,v)$ be the second component of $h_j(h_i^{-1}(b,v))$. These maps are a system of coordinate changes. Let $\tilde p\colon\tilde E\to B$ be the fibre bundle of {prf:ref}`thm-bundle-from-coordinate-changes`(1) with its local trivialisations $\tilde h_i$. The maps $\tilde h_i^{-1}\circ h_i\colon p^{-1}(U_i)\to\tilde p^{-1}(U_i)$ are bijections, and any two of them agree where both are defined, since $h_j\circ h_i^{-1}=\tilde h_j\circ\tilde h_i^{-1}$ on $(U_i\cap U_j)\times F$. So they define a bijection $\varphi\colon E\to\tilde E$ with $\tilde p\circ\varphi=p$. We give $E$ the topology for which $\varphi$ is a homeomorphism. Then the maps $h_i=\tilde h_i\circ\varphi$ are local trivialisations of $p$.

If $E$ has a topology for which the $h_i$ are local trivialisations, then the sets $p^{-1}(U_i)$ are open and cover $E$. So a set $W\subseteq E$ is open if and only if every $W\cap p^{-1}(U_i)$ is open in $p^{-1}(U_i)$. Since $h_i$ is a homeomorphism, this is the condition in the statement. It determines the topology.

(2) The sets $p^{-1}(A\cap U_i)$ are open in the subspace $p^{-1}(A)$ and cover it. So $g$ is continuous on $p^{-1}(A)$ if and only if it is continuous on $p^{-1}(A\cap U_i)$ for every $i\in I$ ({prf:ref}`prop-relative-continuity`(2), applied to the restriction of $g$ to $p^{-1}(A)$). The homeomorphism $h_i$ maps $p^{-1}(A\cap U_i)$ onto $(A\cap U_i)\times F$.

(3) By {prf:ref}`prop-fibre-bundle-projection`(2) the map $\hat h_i\colon E_b\to F$ is also a homeomorphism for the subspace topology of $E_b$. So the two topologies agree.
:::

## Examples

:::{prf:example} Bundles over spheres and pullbacks
:label: ex-fibre-bundle-constructions

(1) Let $n\ge1$ and $S^n=\{(x,t)\in\mathbb{R}^n\times\mathbb{R}:|x|^2+t^2=1\}$. The sets $U=S^n\setminus\{(0,-1)\}$ and $U'=S^n\setminus\{(0,1)\}$ form an open cover of $S^n$, and $x\neq0$ for all $(x,t)\in U\cap U'$. Let $F$ be a topological space and $g\colon S^{n-1}\times F\to F$ a continuous map such that $(y,v)\mapsto(y,g(y,v))$ is a homeomorphism of $S^{n-1}\times F$ onto itself. For $y\in S^{n-1}$ let $g_y(v)=g(y,v)$. The maps
$$
((x,t),v)\mapsto g_{x/|x|}(v)\qquad\text{and}\qquad((x,t),v)\mapsto g_{x/|x|}^{-1}(v)
$$
from $(U\cap U')\times F$ to $F$, the first from $U$ to $U'$ and the second from $U'$ to $U$, together with the maps $(b,v)\mapsto v$ on $U\times F$ and $U'\times F$, are a system of coordinate changes. By {prf:ref}`thm-bundle-from-coordinate-changes` it defines a fibre bundle over $S^n$ with fibre $F$.

For $n=2$, $F=S^1$, and $g(y,u)=\bar yu$, where $S^1$ is the unit circle in $\mathbb{C}=\mathbb{R}^2$, this is the Hopf fibration, by the coordinate change given in {prf:ref}`ex-fibre-bundles`(3).

(2) Let $n=1$ in (1), so that $S^{n-1}=\{-1,1\}$, and let $F=[-1,1]$, $g(1,v)=v$, and $g(-1,v)=-v$. We identify $\mathbb{R}\times\mathbb{R}$ with $\mathbb{C}$ by $(x,t)\mapsto t+ix$. Then $U=S^1\setminus\{-1\}$ and $U'=S^1\setminus\{1\}$. The resulting bundle is isomorphic to the Möbius band $M$ of {prf:ref}`ex-fibre-bundles`(2). Indeed let $\sigma\colon U\to S^1$ be the continuous square root of $z$ with positive real part, and let $\sigma'\colon U'\to S^1$ be the one with positive imaginary part. The maps $(z,w)\mapsto(z,w\overline{\sigma(z)})$ and $(z,w)\mapsto(z,w\overline{\sigma'(z)})$ are local trivialisations of $M$ over $U$ and $U'$. For $z\in U\cap U'$ we have $\sigma'(z)=\sigma(z)$ if the imaginary part of $z$ is positive, and $\sigma'(z)=-\sigma(z)$ if it is negative. So the coordinate change from the first to the second is multiplication by the sign of the imaginary part of $z$.

Since $g(\pm1,0)=0$, {prf:ref}`prop-sections-from-coordinate-changes`(2) gives a section of $M$, namely $z\mapsto(z,0)$.

(3) Let $M\to S^1$ be the Möbius band and $f\colon S^1\to S^1$ the map $f(\zeta)=\zeta^2$. The pullback of $M$ along $f$ is trivial. It consists of the triples $(\zeta,\zeta^2,w)$ with $w=r\zeta$ for some $r\in[-1,1]$, and $(\zeta,\zeta^2,w)\mapsto(\zeta,w\bar\zeta)$ is a homeomorphism onto $S^1\times[-1,1]$. So the pullback of a fibre bundle that is not trivial may be trivial.

(4) Let $p\colon E\to B$ be a continuous map. Its pullback $p^*E=\{(e,e')\in E\times E:p(e)=p(e')\}$ along itself has the section $e\mapsto(e,e)$, even if $p$ has no section.
:::

% history

In 1937 Whitney defined the sphere bundle induced by a map of the bases, and what is now called
the Whitney sum of two sphere bundles; he called it their product. In the same paper he gave the
name coordinate systems to families of homeomorphisms from a fixed sphere onto the fibres (pp.
609–610 of {cite}`Zisman1999`). The problem of constructing a fibre bundle with a given base and
fibre was solved in 1941 in a note that Ehresmann published alone. He says there that the results
are due to a collaboration with one of his students (p. 762 of {cite}`Ehresmann1941`), and this was
Feldbau. The construction starts
from an open cover of $B$ and a group $G$ of homeomorphisms of $F$, and an equivalence relation on
the disjoint union of the products $U\times F$ is defined by means of maps from the intersections
$U_1\cap U_2$ to $G$ (pp. 611–612 of {cite}`Zisman1999`). Steenrod called these maps coordinate
transformations in his book of 1951 (p. 612 of {cite}`Zisman1999`). Hirzebruch gave a presentation
of fibre bundles in 1956 in which the coordinate transformations are the cocycles of a cohomology
set (p. 619 of {cite}`Zisman1999`).

The first part of the page follows Husemoller (Chapter 2, Sections 4 and 5 of
{cite}`Husemoller1994`) and tom Dieck (Section 14.1 of {cite}`tomDieck2008`). In the case of fibre
bundles with a structure group $G$, {prf:ref}`thm-bundle-from-coordinate-changes` and
{prf:ref}`prop-sections-from-coordinate-changes`(3) are in Husemoller's book (Chapter 5, Theorems
2.7 and 3.2 of {cite}`Husemoller1994`). There the coordinate changes are given by continuous maps
$g_{i,j}\colon U_i\cap U_j\to G$, and $g_{i,j}$ corresponds to the coordinate change $\theta_{ji}$
of this page. The bundles over spheres in {prf:ref}`ex-fibre-bundle-constructions`(1) are in
Spanier's book (Chapter 2, Section 7, Example 5 of {cite}`Spanier1966`), and
{prf:ref}`cor-paths-in-fibre-bundles` is a special case of the homotopy lifting property of fibre
bundles (Proposition 4.48 of {cite}`Hatcher2002`).

% formalisation-note

The statements are formalised in Mathlib, in the files `Topology/FiberBundle/Constructions.lean` by Nicolò Cavalleri, Sébastien Gouëzel, Heather Macbeth, and Floris van Doorn, `Topology/FiberBundle/Basic.lean`, and `Topology/FiberBundle/Trivialization.lean`. A system of coordinate changes is called `FiberBundleCore` there, and the data of {prf:ref}`thm-topology-from-trivialisations` are called `FiberPrebundle`. The topology of a pullback is defined as the coarsest topology for which the projection to the new base and the canonical map are continuous. The files do not contain {prf:ref}`prop-pullback-bundles`(4) and (6), {prf:ref}`prop-products-of-fibre-bundles`(1), {prf:ref}`cor-paths-in-fibre-bundles`, {prf:ref}`thm-bundle-from-coordinate-changes`(2), {prf:ref}`prop-sections-from-coordinate-changes`(1) and (3), or the examples.
