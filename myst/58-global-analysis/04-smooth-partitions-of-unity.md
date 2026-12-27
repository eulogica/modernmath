(sec-smooth-partitions-of-unity)=
# Smooth partitions of unity and embeddings of compact manifolds

A smooth partition of unity on a manifold is a locally finite family of smooth functions with
values in $[0,1]$ whose sum is $1$, and it is used to combine objects that are given in charts
into objects on the whole manifold. For example, the coordinates of finitely many charts of a
compact manifold can be multiplied by such functions and extended by $0$, and together with the
functions themselves they define an embedding of the manifold in a space $\mathbb{R}^N$. This page
constructs smooth bump functions and partitions of unity, applies them to the extension and the
approximation of functions, and proves the embedding theorem for compact manifolds.

This page contains the following statements.

* {prf:ref}`lem-smooth-step-function`: smooth functions on $\mathbb{R}^n$ that are $1$ on a ball and $0$ outside a larger ball.
* {prf:ref}`prop-smooth-bump-functions`: bump functions on manifolds, and tangent vectors as derivations of the algebra of smooth functions.
* {prf:ref}`thm-smooth-partition-of-unity`: smooth partitions of unity.
* {prf:ref}`cor-smooth-separation-extension`: separation of closed sets by smooth functions, and extension of smooth functions.
* {prf:ref}`thm-smooth-approximation-functions`: approximation of continuous functions by smooth ones.
* {prf:ref}`prop-smooth-exhaustion`: smooth exhaustion functions.
* {prf:ref}`def-immersion-embedding-manifolds`: immersions and embeddings.
* {prf:ref}`prop-immersion-local-form`: the local form of immersions.
* {prf:ref}`prop-compact-injective-immersion`: injective immersions that are embeddings.
* {prf:ref}`thm-compact-manifold-embedding`: compact manifolds can be embedded in Euclidean spaces.
* {prf:ref}`ex-immersions-embeddings`: spheres, and maps that are not embeddings.
* {prf:ref}`ex-partitions-of-unity-hypotheses`: the role of the Hausdorff property and of a countable base.
* {prf:ref}`ex-projective-space-embedding`: an embedding of projective spaces.

Smooth manifolds are those of {prf:ref}`def-smooth-manifold`, so they are Hausdorff spaces with a countable base. Both properties are needed here. The Hausdorff property is used for the extension of functions by $0$ ({prf:ref}`prop-smooth-bump-functions`(2)), because compact subsets of a Hausdorff space are closed. The countable base is used in
{prf:ref}`thm-smooth-partition-of-unity`, because it makes the manifold $\sigma$-compact and hence paracompact. In {prf:ref}`prop-immersion-local-form` neither is used.

(sec-bump-functions-manifolds)=
## Bump functions and partitions of unity

:::{prf:lemma} Smooth step functions
:label: lem-smooth-step-function

1. Let $r<s$ be real numbers. There is a smooth function $h\colon\mathbb{R}\to[0,1]$ with $h(t)=1$ for $t\le r$, $0<h(t)<1$ for $r<t<s$, and $h(t)=0$ for $t\ge s$.
1. Let $0<r<s$. There is a smooth function $H\colon\mathbb{R}^n\to[0,1]$ with $H(x)=1$ for $|x|\le r$, $0<H(x)<1$ for $r<|x|<s$, and $H(x)=0$ for $|x|\ge s$.

:::

:::{prf:proof}
(1) By {prf:ref}`ex-taylor`(3) the function $e$ with $e(t)=\exp(-1/t)$ for $t>0$ and $e(t)=0$ for $t\le0$ is smooth. The number $e(s-t)+e(t-r)$ is positive for every $t$, because $s-t$ or $t-r$ is positive. So

$$
h(t)=\frac{e(s-t)}{e(s-t)+e(t-r)}
$$

is a smooth function ({prf:ref}`prop-ck-maps` and {prf:ref}`prop-inversion-differentiable`), and it has the required values.

(2) Let $h$ be the function of (1) for the numbers $r^2<s^2$, and let $H(x)=h(|x|^2)$.
:::

:::{prf:proposition} Bump functions on manifolds
:label: prop-smooth-bump-functions

Let $M$ be a smooth manifold.

1. Let $W\subseteq M$ be open, $E$ a finite-dimensional real vector space, $f\in C^\infty(W,E)$, and $\rho\in C^\infty(M)$ a function with $\operatorname{supp}(\rho)\subseteq W$. The map $M\to E$ that is equal to $\rho f$ on $W$ and to $0$ on $M\setminus W$ is smooth.
1. Let $p\in M$, and let $U$ be a neighbourhood of $p$. There is $\rho\in C^\infty(M)$ with values in $[0,1]$ and compact support contained in $U$ such that $\rho=1$ on a neighbourhood of $p$.
1. Let $p\in M$. Every germ in $C^\infty_p(M)$ is represented by a function in $C^\infty(M)$ with compact support. If $D\colon C^\infty(M)\to\mathbb{R}$ is a linear map with $D(fg)=f(p)D(g)+g(p)D(f)$ for all $f,g\in C^\infty(M)$, there is exactly one tangent vector $v\in T_pM$ with $D(f)=df_p(v)$ for all $f\in C^\infty(M)$.

:::

:::{prf:proof}
(1) The map is smooth on the open set $W$ ({prf:ref}`prop-smooth-functions-algebra`(2)), and it is $0$ on the open set $M\setminus\operatorname{supp}(\rho)$. These two sets cover $M$, so it is smooth by {prf:ref}`prop-smooth-maps-operations`(3).

(2) By {prf:ref}`prop-maximal-smooth-atlas`(4) there is a chart $\varphi\colon V\to\varphi(V)$ at $p$ with $V\subseteq U$ and $\varphi(p)=0$ whose image is the ball $\{x:|x|<3\}$. Let $H$ be the function of {prf:ref}`lem-smooth-step-function`(2) for $r=1$ and $s=2$, and let $\rho$ be equal to $H\circ\varphi$ on $V$ and to $0$ on $M\setminus V$. The set
$C=\varphi^{-1}(\{x:|x|\le2\})$ is compact by {prf:ref}`thm-heine-borel`(3) and {prf:ref}`prop-compact-sets`(3). Since $M$ is a Hausdorff space, $C$ is closed ({prf:ref}`thm-compact-sets-hausdorff`(2)). So $\rho$ is smooth on the open sets $V$ and $M\setminus C$, which cover $M$. Its support is a closed subset of $C$, and hence it is compact and contained in $U$.

(3) Let $f$ be a smooth function on an open neighbourhood $W$ of $p$, and let $\rho$ be a function as in (2) with $\operatorname{supp}(\rho)\subseteq W$. By (1) the function that is equal to $\rho f$ on $W$ and to $0$ outside $W$ is smooth, and it has the same germ at $p$ as $f$. Its support is contained in $\operatorname{supp}(\rho)$.

Let $f\in C^\infty(M)$ be $0$ on a neighbourhood $U$ of $p$, and let $\rho$ be as in (2) for this $U$. Then $\rho f=0$, and so $0=D(\rho f)=\rho(p)D(f)+f(p)D(\rho)=D(f)$. Hence $D(f)$ depends only on the germ of $f$ at $p$. Since every germ is represented by a function in $C^\infty(M)$, $D$ defines a derivation of $C^\infty_p(M)$. The claim follows from
{prf:ref}`thm-tangent-vectors-derivations`(2).
:::

:::{prf:theorem} Smooth partitions of unity
:label: thm-smooth-partition-of-unity

Let $M$ be a smooth manifold, $F\subseteq M$ a closed set, and $(U_i)_{i\in I}$ a family of open subsets of $M$ with $F\subseteq\bigcup_{i\in I}U_i$. There is a partition of unity $(f_i)_{i\in I}$ on $F$ in $M$ that is subordinate to $(U_i)_{i\in I}$ and consists of smooth functions. In particular every open cover of $M$ has a partition of unity on $M$ subordinate to
it that consists of smooth functions.
:::

:::{prf:proof}
We may add the set $M\setminus F$ to the family. If $(f_i)$ is a partition of unity on $M$ for the larger family and the function that belongs to $M\setminus F$ is omitted, the other functions form a partition of unity on $F$, because the omitted function vanishes on $F$. So we may suppose that $F=M$.

Let $B_r=\{x\in\mathbb{R}^n:|x|<r\}$, where $n=\dim M$. For $p\in M$ let $\mathcal{B}_p$ be the set of all $\varphi^{-1}(B_1)$, where $\varphi$ is a chart with $\varphi(p)=0$ and the image $B_2$ whose domain is contained in one of the sets $U_i$. By {prf:ref}`prop-maximal-smooth-atlas`(4) the set $\mathcal{B}_p$ is a fundamental system of neighbourhoods of $p$. The space $M$ is
locally compact and $\sigma$-compact ({prf:ref}`prop-smooth-manifold-topology`). By {prf:ref}`thm-locally-compact-paracompact`(1) there are charts $\varphi_j\colon V_j\to B_2$ of this kind for $j$ in a set $J$ such that the sets $\varphi_j^{-1}(B_1)$ cover $M$ and form a locally finite family. For every $j\in J$ choose $i(j)\in I$ with $V_j\subseteq U_{i(j)}$.

Let $H$ be the function of {prf:ref}`lem-smooth-step-function`(2) for $r=\frac12$ and $s=1$, so that $H(x)>0$ if and only if $|x|<1$. Let $g_j$ be equal to $H\circ\varphi_j$ on $V_j$ and to $0$ on $M\setminus V_j$. The set $C_j=\varphi_j^{-1}(\{x:|x|\le1\})$ is compact and therefore closed, because $M$ is a Hausdorff space. So $g_j$ is smooth on the open sets $V_j$ and
$M\setminus C_j$, which cover $M$. Every point of $M$ has a neighbourhood on which only finitely many of the functions $g_j$ are different from $0$. So $g=\sum_jg_j$ is smooth, and $g>0$ because the sets $\varphi_j^{-1}(B_1)$ cover $M$. For $i\in I$ let

$$
f_i=\frac1g\sum_{j\in J,\ i(j)=i}g_j.
$$

These functions are smooth, with values in $[0,1]$, and $\sum_if_i=1$. The set $\{f_i\ne0\}$ is the union of the sets $\varphi_j^{-1}(B_1)$ with $i(j)=i$. So the family of these sets is locally finite, and by {prf:ref}`prop-locally-finite-families`(3) the support of $f_i$ is contained in the union of the sets $C_j$ with $i(j)=i$, and hence in $U_i$.
:::

{prf:ref}`lem-smooth-partition-of-unity` is a similar statement for a compact subset of $\mathbb{R}^n$ and finitely many open sets. The functions there have compact supports, and their sum is at most $1$ on $\mathbb{R}^n$ and equal to $1$ near the compact set.

:::{prf:corollary} Separation and extension by smooth functions
:label: cor-smooth-separation-extension

Let $M$ be a smooth manifold, $A\subseteq M$ a closed set, and $U\subseteq M$ an open set that contains $A$.

1. There is a smooth function $f\colon M\to[0,1]$ with $\operatorname{supp}(f)\subseteq U$ that is equal to $1$ on a neighbourhood of $A$.
1. Let $E$ be a finite-dimensional real vector space and $g\colon A\to E$ a map with the following property: every $p\in A$ has an open neighbourhood $W_p$ in $M$ with a smooth map $g_p\colon W_p\to E$ that agrees with $g$ on $W_p\cap A$. There is a smooth map $\tilde g\colon M\to E$ that agrees with $g$ on $A$, and the closure of the set $\{x\in M:\tilde g(x)\ne0\}$ is contained in $U$.

:::

:::{prf:proof}
(1) By {prf:ref}`thm-smooth-partition-of-unity` there are smooth functions $f,f'\colon M\to[0,1]$ with $f+f'=1$, $\operatorname{supp}(f)\subseteq U$, and $\operatorname{supp}(f')\subseteq M\setminus A$. On the open set $M\setminus\operatorname{supp}(f')$, which contains $A$, we have $f=1$.

(2) We may suppose that $W_p\subseteq U$ for all $p\in A$. Let $(f_p)_{p\in A}$ be a partition of unity on $A$ in $M$ that is subordinate to $(W_p)_{p\in A}$ and consists of smooth functions. By {prf:ref}`prop-smooth-bump-functions`(1) the map $f_pg_p$, extended by $0$, is smooth on $M$. Let $\tilde g=\sum_{p\in A}f_pg_p$. Every point of $M$ has a neighbourhood on which only finitely
many terms are different from $0$, so $\tilde g$ is smooth. For $x\in A$ we have $f_p(x)g_p(x)=f_p(x)g(x)$ for all $p\in A$, and the sum of these vectors is $g(x)$. The map $\tilde g$ vanishes outside the union of the supports of the functions $f_p$. This union is closed by {prf:ref}`prop-locally-finite-families`(3), and it is contained in $U$. So the closure of $\{\tilde g\ne0\}$ is contained in $U$.
:::

:::{prf:theorem} Whitney approximation theorem for functions
:label: thm-smooth-approximation-functions

Let $M$ be a smooth manifold, $E$ a finite-dimensional real normed space, and $f\colon M\to E$ and $\delta\colon M\to(0,\infty)$ continuous maps. There is a smooth map $g\colon M\to E$ with

$$
\|g(x)-f(x)\|<\delta(x)\qquad\text{for all }x\in M.
$$

If $A\subseteq M$ is a closed set such that $f$ is smooth on an open set that contains $A$, then $g$ can be chosen such that moreover $g=f$ on $A$.
:::

:::{prf:proof}
For the first claim let $A=\varnothing$. By {prf:ref}`cor-smooth-separation-extension`(2) there is a smooth map $f_0\colon M\to E$ that agrees with $f$ on $A$. The set $U_0=\{x\in M:\|f_0(x)-f(x)\|<\delta(x)\}$ is open, and it contains $A$. For $z\in M\setminus A$ the set $U_z=\{x\in M\setminus A:\|f(z)-f(x)\|<\delta(x)\}$ is an open neighbourhood of $z$. Let the functions $\rho_0$ and
$\rho_z$ for $z\in M\setminus A$ form a partition of unity on $M$ that is subordinate to the open cover by $U_0$ and the sets $U_z$ and consists of smooth functions ({prf:ref}`thm-smooth-partition-of-unity`). Let

$$
g=\rho_0f_0+\sum_{z\in M\setminus A}\rho_z\,f(z).
$$

This is a smooth map, because locally only finitely many terms are different from $0$. If $x\in A$, then $\rho_z(x)=0$ for all $z\in M\setminus A$, so $\rho_0(x)=1$ and $g(x)=f_0(x)=f(x)$. For $x\in M$ we have

$$
\|g(x)-f(x)\|\le\rho_0(x)\|f_0(x)-f(x)\|+\sum_{z\in M\setminus A}\rho_z(x)\|f(z)-f(x)\|.
$$

If $\rho_0(x)>0$, then $x\in U_0$, and if $\rho_z(x)>0$, then $x\in U_z$. So every term with a positive coefficient is smaller than this coefficient times $\delta(x)$. The sum of the coefficients is $1$, and hence the right-hand side is smaller than $\delta(x)$.
:::

:::{prf:proposition} Smooth exhaustion functions
:label: prop-smooth-exhaustion

On every smooth manifold $M$ there is a smooth function $f\colon M\to[0,\infty)$ such that the set $\{x\in M:f(x)\le c\}$ is compact for every $c\in\mathbb{R}$.
:::

:::{prf:proof}
Every point of $M$ has an open neighbourhood $V$ whose closure is compact, for example $V=\varphi^{-1}(\{x:|x|<1\})$ for a chart $\varphi$ with the image $\{x:|x|<2\}$. By {prf:ref}`thm-second-countable-lindelof` countably many such sets $V_1,V_2,\dots$ cover $M$; some of them may be equal or empty. Let $(f_j)_{j\ge1}$ be a partition of unity on $M$ that is subordinate to $(V_j)_{j\ge1}$ and consists of smooth functions. The
function $f=\sum_jjf_j$ is smooth, because locally only finitely many terms are different from $0$. Let $c\in\mathbb{R}$, and let $k\ge c$ be an integer with $k\ge1$. If $x$ does not belong to $K=\overline{V_1}\cup\dots\cup\overline{V_k}$, then $f_j(x)=0$ for $j\le k$, and so $f(x)\ge(k+1)\sum_jf_j(x)=k+1>c$. Hence $\{f\le c\}$ is a closed subset of the compact set $K$, and it is
compact.
:::

(sec-immersions-embeddings)=
## Immersions and embeddings

:::{prf:definition} Immersion, smooth embedding
:label: def-immersion-embedding-manifolds

Let $f\colon M\to N$ be a smooth map between smooth manifolds. It is an *immersion* if $df_p\colon T_pM\to T_{f(p)}N$ is injective for every $p\in M$. It is a *smooth embedding* if it is an immersion and a homeomorphism of $M$ onto the subspace $f(M)$ of $N$.
:::

:::{prf:proposition} Local form of immersions
:label: prop-immersion-local-form

Let $M$ and $N$ be smooth manifolds of the dimensions $m$ and $n$, let $f\colon M\to N$ be a smooth map, and let $p\in M$ be a point for which $df_p$ is injective.

1. We have $m\le n$, and there are a chart $\varphi\colon U\to\varphi(U)$ of $M$ at $p$ with $\varphi(p)=0$ and a chart $\psi\colon V\to\psi(V)$ of $N$ at $f(p)$ with $f(U)\subseteq V$ such that $\psi(f(\varphi^{-1}(x)))=(x,0)\in\mathbb{R}^m\times\mathbb{R}^{n-m}$ for all $x\in\varphi(U)$.
1. The point $p$ has an open neighbourhood $U$ such that $f|_U$ is a smooth embedding.
1. Let $f$ be an immersion, $P$ a smooth manifold, and $g\colon P\to M$ a continuous map such that $f\circ g$ is smooth. Then $g$ is smooth.

:::

:::{prf:proof}
(1) Let $\varphi_0\colon U_0\to\varphi_0(U_0)$ and $\psi_0\colon V_0\to\psi_0(V_0)$ be charts at $p$ and $f(p)$ with $f(U_0)\subseteq V_0$ and $\varphi_0(p)=0$, and let $F=\psi_0\circ f\circ\varphi_0^{-1}\colon\varphi_0(U_0)\to\psi_0(V_0)$. The linear map $A=DF(0)\colon\mathbb{R}^m\to\mathbb{R}^n$ is injective, because $df_p$ is. So $m\le n$, and there is a linear map
$B\colon\mathbb{R}^{n-m}\to\mathbb{R}^n$ for which $(x,w)\mapsto Ax+Bw$ is a bijection of $\mathbb{R}^m\times\mathbb{R}^{n-m}$ onto $\mathbb{R}^n$. The map

$$
G\colon\varphi_0(U_0)\times\mathbb{R}^{n-m}\to\mathbb{R}^n,\qquad G(x,w)=F(x)+Bw,
$$

is smooth, and its derivative at $(0,0)$ is this bijection. By {prf:ref}`thm-inverse-function`(2) there is an open neighbourhood $Q$ of $(0,0)$ such that $G(Q)$ is an open subset of $\psi_0(V_0)$ and $G|_Q$ is a bijection onto $G(Q)$ with a smooth inverse. By {prf:ref}`prop-maximal-smooth-atlas`(3) the map $\psi=(G|_Q)^{-1}\circ\psi_0$ on $V=\psi_0^{-1}(G(Q))$ is a chart of $N$,
and $\varphi=\varphi_0|_U$ with $U=\{q\in U_0:(\varphi_0(q),0)\in Q\}$ is a chart of $M$ at $p$. For $x\in\varphi(U)$ we have $F(x)=G(x,0)$. So $f(U)\subseteq V$, and $\psi(f(\varphi^{-1}(x)))=(G|_Q)^{-1}(F(x))=(x,0)$.

(2) Let $\varphi$ and $\psi$ be as in (1). The map $x\mapsto(x,0)$ is a homeomorphism of $\varphi(U)$ onto its image, and its derivative is injective at every point. So the composite $f|_U$ of $\varphi$, this map, and $\psi^{-1}$ is a homeomorphism onto its image and an immersion.

(3) Let $q\in P$, and choose charts $\varphi$ and $\psi$ as in (1) for the point $p=g(q)$. The set $g^{-1}(U)$ is an open neighbourhood of $q$, and on it $\varphi\circ g$ consists of the first $m$ components of $\psi\circ f\circ g$. So $\varphi\circ g$ is smooth on $g^{-1}(U)$, and $g$ is smooth there.
:::

:::{prf:proposition} Injective immersions that are embeddings
:label: prop-compact-injective-immersion

Let $f\colon M\to N$ be an injective immersion between smooth manifolds. If $f$ is an open or a closed map, it is a smooth embedding. In particular, if $M$ is compact, then $f$ is a smooth embedding, and $f(M)$ is a compact and closed subset of $N$.
:::

:::{prf:proof}
The map $f$ is continuous and injective. If it is open or closed, it is a homeomorphism onto the subspace $f(M)$ by {prf:ref}`prop-open-closed-embeddings`(1). If $M$ is compact, then $f$ is a closed map by {prf:ref}`thm-compact-to-hausdorff`(1), because $N$ is a Hausdorff space.
:::

:::{prf:theorem} Embedding of compact manifolds
:label: thm-compact-manifold-embedding

Let $M$ be a compact smooth manifold. There are a number $N$ and a smooth embedding of $M$ in $\mathbb{R}^N$.
:::

:::{prf:proof}
Let $n=\dim M$. For every $p\in M$ there is a chart $\varphi$ with $\varphi(p)=0$ and the image $\{x\in\mathbb{R}^n:|x|<3\}$ ({prf:ref}`prop-maximal-smooth-atlas`(4)). Since $M$ is compact, there are finitely many such charts $\varphi_i\colon V_i\to\varphi_i(V_i)$, $i=1,\dots,k$, for which the open sets $W_i=\varphi_i^{-1}(\{x:|x|<1\})$ cover $M$. Let $H$ be the function of
{prf:ref}`lem-smooth-step-function`(2) for $r=1$ and $s=2$, and let $\rho_i$ be equal to $H\circ\varphi_i$ on $V_i$ and to $0$ on $M\setminus V_i$. As in the proof of {prf:ref}`prop-smooth-bump-functions`(2), $\rho_i$ is smooth, and its support is contained in $V_i$. We have $\rho_i=1$ on $W_i$. By {prf:ref}`prop-smooth-bump-functions`(1) the map
$\eta_i\colon M\to\mathbb{R}^n$ that is equal to $\rho_i\varphi_i$ on $V_i$ and to $0$ on $M\setminus V_i$ is smooth. Hence

$$
f=(\eta_1,\dots,\eta_k,\rho_1,\dots,\rho_k)\colon M\to\mathbb{R}^{kn+k}
$$

is smooth. We show that $f$ is an injective immersion. Then it is a smooth embedding by {prf:ref}`prop-compact-injective-immersion`.

Let $f(p)=f(q)$, and choose $i$ with $p\in W_i$. Then $\rho_i(q)=\rho_i(p)=1$, so $q\in V_i$. Therefore $\varphi_i(q)=\eta_i(q)=\eta_i(p)=\varphi_i(p)$, and $p=q$ because $\varphi_i$ is injective. Now let $p\in W_i$ and $v\in T_pM$ with $df_p(v)=0$. Then $d(\eta_i)_p(v)=0$. On the neighbourhood $W_i$ of $p$ we have $\eta_i=\varphi_i$, and $d(\varphi_i)_p$ is bijective by
{prf:ref}`thm-chain-rule-manifolds`(3), because charts are diffeomorphisms. So $v=0$.
:::

The empty manifold is included, with $k=0$. The number $N=k(n+1)$ in the proof depends on the number of charts. Conversely, a topological space that is homeomorphic to a subspace of $\mathbb{R}^N$ is a Hausdorff space with a countable base, so neither property could be omitted from the definition of a manifold if every manifold is to have an embedding in a space $\mathbb{R}^N$.

:::{prf:example} Embeddings and maps that are not embeddings
:label: ex-immersions-embeddings

1. The inclusion of the sphere $S^n$ in $\mathbb{R}^{n+1}$ is a smooth embedding. It is an immersion by {prf:ref}`prop-tangent-bundle-sphere`(1), and $S^n$ is a subspace of $\mathbb{R}^{n+1}$.
1. The map $\mathbb{R}\to\mathbb{R}^2$, $t\mapsto(t^3,0)$, is smooth and a homeomorphism onto its image, but it is not an immersion, because its derivative at $0$ is $0$.
1. Let $c\colon(-\pi,\pi)\to\mathbb{R}^2$, $c(t)=(\sin2t,\sin t)$. The derivative $(2\cos2t,\cos t)$ has no zero, so $c$ is an immersion. It is injective: from $\sin t=\sin s$ and $\sin2t=\sin2s$ it follows that $\sin t=0$, and then $t=s=0$, or that $\cos t=\cos s$, and then $t=s$. The points $c(t)$ tend to $(0,0)=c(0)$ as $t$ tends to $\pi$. So the inverse map from the image to
   $(-\pi,\pi)$ is not continuous, and $c$ is not an embedding. The image has the form of the figure eight.

:::

:::{prf:example} The Hausdorff property and a countable base
:label: ex-partitions-of-unity-hypotheses

1. Let $M=(\mathbb{R}\setminus\{0\})\cup\{o_1,o_2\}$ be the line with two origins and $U_i=M\setminus\{o_j\}$ for $\{i,j\}=\{1,2\}$ ({prf:ref}`ex-smooth-manifolds`(3)). It has a smooth atlas and a countable base, but it is not a Hausdorff space. If $f\colon M\to\mathbb{R}$ is continuous, then $f(o_1)$ and $f(o_2)$ are both the limit of $f(t)$ as $t\in\mathbb{R}\setminus\{0\}$
   tends to $0$, so they are equal. There is no partition of unity $(f_1,f_2)$ on $M$ subordinate to the open cover $(U_1,U_2)$. Otherwise $f_1(o_2)=0$ and $f_2(o_1)=0$, because $o_2\notin U_1$ and $o_1\notin U_2$. Then $f_1(o_1)=f_1(o_2)=0$, and $f_1(o_1)+f_2(o_1)=0$.
1. Let $D$ be an uncountable discrete space. The space $D\times\mathbb{R}$ is a Hausdorff space with a smooth atlas, but it has no countable base ({prf:ref}`ex-smooth-manifolds`(2)). It is not homeomorphic to a subspace of a space $\mathbb{R}^N$, because subspaces of $\mathbb{R}^N$ have a countable base ({prf:ref}`prop-second-countable`(3)). Nevertheless every open cover
   $(U_i)_{i\in I}$ of $D\times\mathbb{R}$ has a partition of unity subordinate to it that consists of functions whose restrictions to all sets $\{d\}\times\mathbb{R}$ are smooth: one can choose a partition of unity on every set $\{d\}\times\mathbb{R}$ separately ({prf:ref}`thm-smooth-partition-of-unity`). So a countable base is sufficient but not necessary for partitions of unity.

:::

:::{prf:example} An embedding of projective spaces
:label: ex-projective-space-embedding

Let $E$ be a real inner product space of dimension $n+1$ with $n\ge0$. For a one-dimensional subspace $L$ of $E$ let $P_L$ be the orthogonal projection of $E$ onto $L$, an element of the vector space $\mathcal{L}(E)$ of all linear maps $E\to E$. The map $F\colon\mathbb{P}(E)\to\mathcal{L}(E)$, $F(L)=P_L$, is a smooth embedding of the projective space.

Indeed let $S=\{x\in E:|x|=1\}$ and $\pi\colon S\to\mathbb{P}(E)$, $\pi(x)=\mathbb{R}x$. Then $F(\pi(x))$ is the linear map $y\mapsto\langle y,x\rangle x$, which depends smoothly on $x$ ({prf:ref}`prop-smooth-maps-sphere`(2)). Since $\pi$ is a surjective local diffeomorphism ({prf:ref}`ex-smooth-maps`(4)), $F$ is smooth by {prf:ref}`prop-local-diffeomorphisms`(4). It is injective,
because $L$ is the image of $P_L$. Let $x\in S$ and $v\in T_xS$, and let $u\in x^\perp$ be the image of $v$ in $E$ ({prf:ref}`prop-tangent-bundle-sphere`(1)). By the product rule $d(F\circ\pi)_x(v)$ is the linear map

$$
y\mapsto\langle y,u\rangle x+\langle y,x\rangle u.
$$

Its value at $x$ is $u$. So if $d(F\circ\pi)_x(v)=0$, then $u=0$ and $v=0$. As $d\pi_x$ is bijective ({prf:ref}`thm-inverse-function-manifolds`(2)), $dF_{\pi(x)}$ is injective by the chain rule. The space $\mathbb{P}(E)$ is compact, so $F$ is a smooth embedding by {prf:ref}`prop-compact-injective-immersion`.
:::

% history

According to Lee, Whitney proved in 1936 that every manifold of dimension $n$ has a smooth
embedding in $\mathbb{R}^{2n+1}$, and this answered the question whether abstract manifolds are
more general than submanifolds of Euclidean spaces; eight years later Whitney showed that
$\mathbb{R}^{2n}$ is sufficient for $n>0$ (pp. 134–135 of {cite}`Lee2013`). In an address of 1937
Whitney states that every differentiable manifold can be embedded in a Euclidean space and that
every manifold of dimension $n$ has an immersion in $\mathbb{R}^{2n}$ (§1, p. 786, and §10, p. 801
of {cite}`Whitney1937`). {prf:ref}`thm-compact-manifold-embedding` is a weaker statement, for
compact manifolds and without a bound for the dimension $N$. Its proof is the first step of the
proof that Lee gives for the embedding in $\mathbb{R}^{2n+1}$.

The construction of smooth partitions of unity on this page is that of Lang, who chooses a locally
finite family of charts first (Chapter II, §3 of {cite}`Lang1999`). The applications to extension,
approximation, and exhaustion are proved as in the textbook of Lee (Chapters 2 and 6 of
{cite}`Lee2013`), who names {prf:ref}`thm-smooth-approximation-functions` after Whitney (Theorem
6.21 of {cite}`Lee2013`).

% formalisation-note

The partitions of unity of this page are the structure `SmoothPartitionOfUnity` of Mathlib, in the file `Mathlib/Geometry/Manifold/PartitionOfUnity.lean` by Yury Kudryashov. It also contains smooth bump coverings, which are used in `WhitneyEmbedding.lean`, by the same author, for the embedding of compact manifolds. Bump functions on manifolds are in `BumpFunction.lean`. Immersions and embeddings are
defined in `Immersion.lean` and `SmoothEmbedding.lean` by Michael Rothgang, by the local form of {prf:ref}`prop-immersion-local-form`(1) and not by the derivative. The proof that a map with an injective derivative has this local form is in Tau Ceti, in `TauCeti/Geometry/Manifold/Immersion/Differential.lean` by the Tau Ceti contributors. The files `ContMDiffMap/Extension.lean`,
`Exhaustion.lean`, and `Projectivization/Projector.lean` of the folder `TauCeti/Geometry/Manifold`, also by the Tau Ceti contributors, contain the extension of smooth maps from a closed set, the smooth exhaustion functions, and the embedding of the real projective spaces.
