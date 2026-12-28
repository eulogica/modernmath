---
description: "The ℓ¹-homology of a group allows infinite sums of chains with summable coefficients. Its dual complex computes the bounded cohomology of the group."
---

(sec-l1-homology-of-groups)=
# $\ell^1$-homology of groups

The $\ell^1$-homology of a group $G$ is defined like its homology, with infinite sums $\sum_x v_x[x]$ in place of finite ones, where the norms of the coefficients have a finite sum. It is a version of homology whose dual complex computes bounded cohomology. So the general results on normed chain complexes give relations between the two theories. In this way theorems on $\ell^1$-homology can be derived from theorems on bounded cohomology.

This page contains

- the definition of $\ell^1$-homology and the duality with bounded cohomology ({prf:ref}`prop-l1-chains-dual` and {prf:ref}`thm-l1-homology-duality`);
- a description of the bounded classes in the cohomology of a group ({prf:ref}`thm-image-comparison-map`);
- the vanishing of $\ell^1$-homology in degree $1$ for trivial coefficients, and its consequence that the seminorm on the second bounded cohomology is a norm ({prf:ref}`thm-l1-homology-degree-one`);
- the $\ell^1$-homology of quotients by amenable normal subgroups ({prf:ref}`thm-l1-homology-amenable-kernel`), and a characterisation of amenable groups ({prf:ref}`thm-l1-homology-amenable`).

Throughout, $G$ is a group and all vector spaces are real. We use the notions of [](#sec-homology-of-groups), [](#sec-normed-chain-complexes), and [](#sec-bounded-cohomology-of-groups). In particular, normed $G$-modules and the seminorms on homology and on bounded cohomology are defined there.

## Definition and duality

:::{prf:definition} $\ell^1$-homology of a group
:label: def-l1-homology-group

Let $V$ be a normed $G$-module. We give the space $C_n(G;V)$ of {prf:ref}`def-group-homology` the norm

$$
\Bigl\|\sum_{x\in G^n}v_x[x]\Bigr\|=\sum_{x\in G^n}\|v_x\|.
$$

Then $\|d_n\|\le n+1$, so $C(G;V)$ is a normed chain complex. The seminorm on $H_n(G;V)$ that comes from this norm is the *$\ell^1$-seminorm*.

Let $V$ be a Banach $G$-module. For $n\ge0$ let $C_n^{\ell^1}(G;V)$ be the space of all families $(v_x)_{x\in G^n}$ in $V$ with $\sum_x\|v_x\|<\infty$, with this sum as the norm. Its elements are written as infinite sums $\sum_xv_x[x]$. The differentials of $C(G;V)$ extend to bounded operators $C_n^{\ell^1}(G;V)\to C_{n-1}^{\ell^1}(G;V)$. The homology of this complex is the *$\ell^1$-homology* $H_n^{\ell^1}(G;V)$ of $G$ with coefficients in $V$. It carries the seminorm of {prf:ref}`def-homology-seminorm`.
:::

:::{prf:proposition} Completion of the chains
:label: prop-l1-chains-completion

Let $V$ be a Banach $G$-module. Then $C^{\ell^1}(G;V)$ is a Banach chain complex, and it is the completion of the normed chain complex $C(G;V)$. The map $H_n(G;V)\to H_n^{\ell^1}(G;V)$ that is induced by the inclusion is isometric for every $n$.
:::

:::{prf:proof}
Let $X=G^n$, and let $(v^{(k)})_k$ be a Cauchy sequence in $C_n^{\ell^1}(G;V)$. For every $x\in X$ the sequence $(v^{(k)}_x)_k$ is a Cauchy sequence in $V$. Let $v_x$ be its limit. Let $\varepsilon>0$, and let $k_0$ be such that $\|v^{(k)}-v^{(l)}\|\le\varepsilon$ for $k,l\ge k_0$. For every finite subset $E$ of $X$ we have $\sum_{x\in E}\|v_x^{(k)}-v_x^{(l)}\|\le\varepsilon$. In the limit over $l$ we obtain $\sum_{x\in E}\|v_x^{(k)}-v_x\|\le\varepsilon$ for $k\ge k_0$. So $v=(v_x)_x$ is in $C_n^{\ell^1}(G;V)$, and $\|v^{(k)}-v\|\le\varepsilon$ for $k\ge k_0$. Hence $C_n^{\ell^1}(G;V)$ is a Banach space. The finite sums are dense in it, so it is the completion of $C_n(G;V)$, and its differentials are the continuous extensions. The last claim is {prf:ref}`prop-completion-normed-complex`(2).
:::

:::{prf:proposition} The dual of the chains
:label: prop-l1-chains-dual

Let $V$ be a normed $G$-module. For $f\in C_b^n(G;V^*)$ let $\hat f$ be the linear functional on $C_n(G;V)$ with

$$
\hat f(v[g_1|\cdots|g_n])=f(g_1,\dots,g_n)(v).
$$

The maps $f\mapsto\hat f$ form an isometric isomorphism from the complex $C_b^\bullet(G;V^*)$ onto the dual complex of $C(G;V)$. If $V$ is a Banach $G$-module, then $C_b^\bullet(G;V^*)$ is also isometrically isomorphic to the dual complex of $C^{\ell^1}(G;V)$.
:::

:::{prf:proof}
By {prf:ref}`prop-group-homology-duality`(1) the same formula defines an isomorphism from the complex of all functions $G^n\to\mathrm{Hom}_{\mathbb{R}}(V,\mathbb{R})$ onto the complex of all linear functionals on $C(G;V)$. Let $K\ge0$. If $\|f(x)\|\le K$ for all $x\in G^n$, then $|\hat f(\sum_xv_x[x])|\le\sum_xK\|v_x\|$, so $\|\hat f\|\le K$. Conversely, if $\|\hat f\|\le K$, then $|f(x)(v)|=|\hat f(v[x])|\le K\|v\|$ for all $x$ and $v$, so $\|f(x)\|\le K$. This proves the first claim. The second one follows from {prf:ref}`prop-l1-chains-completion` and {prf:ref}`prop-completion-normed-complex`(2).
:::

So the bounded cohomology of the normed chain complexes $C(G;V)$ and $C^{\ell^1}(G;V)$ is $H_b^n(G;V^*)$. We obtain a pairing $\langle\beta,\alpha\rangle\in\mathbb{R}$ of $\beta\in H_b^n(G;V^*)$ with $\alpha\in H_n(G;V)$ and, if $V$ is complete, with $\alpha\in H_n^{\ell^1}(G;V)$.

:::{prf:theorem} Duality
:label: thm-l1-homology-duality

Let $V$ be a normed $G$-module and $n\ge0$.

1. For every $\alpha\in H_n(G;V)$ we have

   $$
   \|\alpha\|=\max\{\langle\beta,\alpha\rangle:\beta\in H_b^n(G;V^*),\ \|\beta\|\le1\}.
   $$

   If $V$ is a Banach $G$-module, the same holds for $\alpha\in H_n^{\ell^1}(G;V)$.
1. Let $V$ be a Banach $G$-module. The seminorm on $H_n^{\ell^1}(G;V)$ is a norm if and only if the seminorm on $H_b^{n+1}(G;V^*)$ is a norm. If this is so, then $\beta\mapsto\langle\beta,\cdot\rangle$ is an isometric isomorphism from $H_b^{n+1}(G;V^*)$ onto $H_{n+1}^{\ell^1}(G;V)^*$.
1. Let $V$ be a Banach $G$-module and $m\ge0$. Then $H_n^{\ell^1}(G;V)=0$ for all $n\ge m$ if and only if $H_b^n(G;V^*)=0$ for all $n\ge m+1$ and $H_m^{\ell^1}(G;V)=0$.

:::

:::{prf:proof}
By {prf:ref}`prop-l1-chains-dual`, part (1) is {prf:ref}`thm-duality-homology-seminorm`(3), and part (2) is {prf:ref}`thm-uniform-boundary-condition`. Part (3) follows from {prf:ref}`cor-duality-vanishing`. By its first part, if $H_n^{\ell^1}(G;V)=0$ for all $n\ge m$, then $H_b^{n+1}(G;V^*)=0$ for all $n\ge m$. By its second part, if $H_b^n(G;V^*)=0$ for all $n\ge m+1$, then $H_n^{\ell^1}(G;V)=0$ for all $n\ge m+1$.
:::

For the coefficients $V=\mathbb{R}$, the duality describes the classes in $H^n(G;\mathbb{R})$ that have bounded representatives.

:::{prf:theorem} Image and kernel of the comparison map
:label: thm-image-comparison-map

Let $n\ge0$, and let $\kappa\colon H^n(G;\mathbb{R})\to\mathrm{Hom}_{\mathbb{R}}(H_n(G;\mathbb{R}),\mathbb{R})$ be the isomorphism of {prf:ref}`prop-group-homology-duality`(2).

1. Let $c^n\colon H_b^n(G;\mathbb{R})\to H^n(G;\mathbb{R})$ be the comparison map. A class $\gamma\in H^n(G;\mathbb{R})$ is in the image of $c^n$ if and only if the functional $\kappa(\gamma)$ is bounded for the $\ell^1$-seminorm on $H_n(G;\mathbb{R})$. If this is so, the norm of $\kappa(\gamma)$ is the minimum of the seminorms $\|\beta\|$ of the classes $\beta\in H_b^n(G;\mathbb{R})$ with $c^n(\beta)=\gamma$.
1. We have $c^n=0$ if and only if the $\ell^1$-seminorm on $H_n(G;\mathbb{R})$ is zero.
1. The comparison map $c^{n+1}$ is injective if and only if the normed chain complex $C(G;\mathbb{R})$ satisfies the uniform boundary condition in degree $n$.

:::

:::{prf:proof}
By {prf:ref}`prop-l1-chains-dual` the comparison map $c^n$ is the comparison map of the normed chain complex $C(G;\mathbb{R})$. So (3) is {prf:ref}`thm-comparison-map-injective`. For $\beta\in H_b^n(G;\mathbb{R})$ and $\alpha\in H_n(G;\mathbb{R})$ we have $\langle\beta,\alpha\rangle=\kappa(c^n(\beta))(\alpha)$. So $\kappa\circ c^n$ is the map $\kappa_b$ of {prf:ref}`thm-duality-homology-seminorm`. By this theorem the image of $\kappa_b$ is the space of the bounded functionals on $H_n(G;\mathbb{R})$, and the norm of a bounded functional is the minimum of the seminorms of its preimages. Since $\kappa$ is an isomorphism, this proves (1). Part (2) follows from the formula $\kappa_b=\kappa\circ c^n$ and {prf:ref}`thm-l1-homology-duality`(1).
:::

## Functoriality and low degrees

:::{prf:proposition} Functoriality
:label: prop-l1-homology-functoriality

Let $\alpha\colon G\to H$ be a homomorphism of groups, $V$ a Banach $G$-module, and $W$ a Banach $H$-module. Let $f\colon V\to W$ be a bounded linear map with $f(gv)=\alpha(g)f(v)$ for all $g\in G$ and $v\in V$. There is a bounded chain map $C^{\ell^1}(G;V)\to C^{\ell^1}(H;W)$ with

$$
v[g_1|\cdots|g_n]\mapsto f(v)[\alpha(g_1)|\cdots|\alpha(g_n)].
$$

The induced maps $(\alpha,f)_*\colon H_n^{\ell^1}(G;V)\to H_n^{\ell^1}(H;W)$ satisfy $\|(\alpha,f)_*\xi\|\le\|f\|\,\|\xi\|$. Let $f^*\colon W^*\to V^*$ be the adjoint map. Then

$$
\langle(\alpha,f^*)^*\beta,\xi\rangle=\langle\beta,(\alpha,f)_*\xi\rangle\qquad(\beta\in H_b^n(H;W^*),\ \xi\in H_n^{\ell^1}(G;V)).
$$
:::

:::{prf:proof}
By {prf:ref}`prop-group-homology-functoriality`(1) the formula defines a chain map $C(G;V)\to C(H;W)$. Its norm in every degree is at most $\|f\|$, so it extends to the completions. The estimate for the seminorms is {prf:ref}`prop-homology-seminorm`(3). For $\varphi\in W^*$, $g\in G$, and $v\in V$ we have $f^*(\alpha(g)\varphi)(v)=\varphi(\alpha(g)^{-1}f(v))=\varphi(f(g^{-1}v))=(gf^*(\varphi))(v)$. So $(\alpha,f^*)^*$ is defined by {prf:ref}`prop-bounded-cohomology-functoriality`. Let $u\in C_b^n(H;W^*)$ and $u'=f^*\circ u\circ(\alpha\times\cdots\times\alpha)$. With the notation of {prf:ref}`prop-l1-chains-dual` we have

$$
\begin{aligned}
\hat u'(v[g_1|\cdots|g_n])&=u(\alpha(g_1),\dots,\alpha(g_n))(f(v))\\
&=\hat u\bigl(f(v)[\alpha(g_1)|\cdots|\alpha(g_n)]\bigr).
\end{aligned}
$$

This proves the last formula.
:::

:::{prf:theorem} Isomorphisms
:label: thm-l1-homology-isomorphisms

Let $\alpha\colon G\to H$ and $f\colon V\to W$ be as in {prf:ref}`prop-l1-homology-functoriality`.

1. The map $(\alpha,f)_*\colon H_n^{\ell^1}(G;V)\to H_n^{\ell^1}(H;W)$ is an isomorphism for every $n$ if and only if the map $(\alpha,f^*)^*\colon H_b^n(H;W^*)\to H_b^n(G;V^*)$ is an isomorphism for every $n$.
1. If $(\alpha,f^*)^*$ is an isometric isomorphism for every $n$, then so is $(\alpha,f)_*$.

:::

:::{prf:proof}
By {prf:ref}`prop-l1-chains-dual` and {prf:ref}`prop-l1-homology-functoriality` the chain map $C_b^\bullet(H;W^*)\to C_b^\bullet(G;V^*)$ is the dual of the chain map $C^{\ell^1}(G;V)\to C^{\ell^1}(H;W)$. So the claims are the two parts of {prf:ref}`thm-translation-principle`.
:::

:::{prf:proposition} Degree zero
:label: prop-l1-homology-degree-zero

Let $V$ be a Banach $G$-module, and let $U$ be the subspace of all sums $\sum_{g\in G}(gv_g-v_g)$ with $v_g\in V$ and $\sum_g\|v_g\|<\infty$. Then $H_0^{\ell^1}(G;V)=V/U$. The closure of $U$ is the closed linear span of the elements $gv-v$ with $g\in G$ and $v\in V$. In particular, the seminorm on $H_0^{\ell^1}(G;V)$ is a norm if and only if $U$ is closed. If the action on $V$ is trivial, then $H_0^{\ell^1}(G;V)=V$.
:::

:::{prf:proof}
We have $C_0^{\ell^1}(G;V)=V$ and $d_1(\sum_gv_g[g])=\sum_g(g^{-1}v_g-v_g)$, so the image of $d_1$ is $U$. The space $U$ contains the linear span $U_0$ of the elements $gv-v$, and the partial sums of $\sum_g(gv_g-v_g)$ are in $U_0$. So $U_0$ and $U$ have the same closure. The remaining claims follow from {prf:ref}`prop-homology-seminorm`(2).
:::

:::{prf:theorem} Degree one
:label: thm-l1-homology-degree-one

Let $V$ be a Banach space on which $G$ acts trivially.

1. We have $H_1^{\ell^1}(G;V)=0$. More precisely, for every $b\in C_1^{\ell^1}(G;V)$ there is a $c\in C_2^{\ell^1}(G;V)$ with $d_2(c)=b$ and $\|c\|\le\|b\|$.
1. The $\ell^1$-seminorm on $H_1(G;V)$ is zero.
1. The seminorm on $H_b^2(G;V^*)$ is a norm. So $H_b^2(G;V^*)$ is a Banach space, and it is isometrically isomorphic to $H_2^{\ell^1}(G;V)^*$.

In particular, $H_b^2(G;\mathbb{R})$ is a Banach space for every group $G$.
:::

:::{prf:proof}
Since the action is trivial, $d_2(v[h|h])=2v[h]-v[h^2]$ for $h\in G$ and $v\in V$. For $g\in G$ and $v\in V$ let

$$
S(v[g])=\sum_{k=0}^\infty2^{-k-1}v\,[g^{2^k}|g^{2^k}].
$$

This is an element of $C_2^{\ell^1}(G;V)$ with $\|S(v[g])\|\le\|v\|$, and

$$
d_2(S(v[g]))=\sum_{k=0}^\infty\bigl(2^{-k}v[g^{2^k}]-2^{-k-1}v[g^{2^{k+1}}]\bigr)=v[g].
$$

So $S$ extends to a bounded operator $C_1^{\ell^1}(G;V)\to C_2^{\ell^1}(G;V)$ of norm at most $1$ with $d_2\circ S=\mathrm{id}$. This proves (1), and (2) follows from {prf:ref}`prop-l1-chains-completion`. The seminorm on $H_1^{\ell^1}(G;V)=0$ is a norm, so (3) follows from {prf:ref}`thm-l1-homology-duality`(2) and {prf:ref}`prop-homology-seminorm`(2).
:::

## Amenable groups

:::{prf:theorem} Amenable normal subgroups
:label: thm-l1-homology-amenable-kernel

Let $N$ be an amenable normal subgroup of $G$, and let $V$ be a Banach $G$-module. Let $V_0$ be the closed linear span of the elements $gv-v$ with $g\in N$ and $v\in V$. Then $V/V_0$ is a Banach module over $G/N$, and the projections $\alpha\colon G\to G/N$ and $f\colon V\to V/V_0$ induce isometric isomorphisms

$$
H_n^{\ell^1}(G;V)\cong H_n^{\ell^1}(G/N;V/V_0)
$$

for all $n$. In particular $H_n^{\ell^1}(G;\mathbb{R})\cong H_n^{\ell^1}(G/N;\mathbb{R})$ isometrically.
:::

:::{prf:proof}
For $h\in G$, $g\in N$, and $v\in V$ we have $h(gv-v)=(hgh^{-1})hv-hv\in V_0$. So $V_0$ is invariant under $G$, and $V/V_0$ is a Banach $G$-module, on which $N$ acts trivially. By {prf:ref}`prop-subspace-quotient-duals` the adjoint $f^*$ is an isometric isomorphism from $(V/V_0)^*$ onto the space of all $\varphi\in V^*$ that vanish on $V_0$. These are the functionals with $\varphi(gv)=\varphi(v)$ for all $g\in N$ and $v\in V$, that is, the elements of $(V^*)^N$. So $(\alpha,f^*)^*$ is an isometric isomorphism in every degree by {prf:ref}`cor-amenable-kernel-bounded-cohomology`, and the claim follows from {prf:ref}`thm-l1-homology-isomorphisms`(2).
:::

:::{prf:theorem} Amenable groups and $\ell^1$-homology
:label: thm-l1-homology-amenable

For a group $G$ the following conditions are equivalent.

- (a) The group $G$ is amenable.
- (b) For every Banach $G$-module $V$ we have $H_n^{\ell^1}(G;V)=0$ for all $n\ge1$, and the seminorm on $H_0^{\ell^1}(G;V)$ is a norm.
- (c) For every Banach $G$-module $V$ we have $H_1^{\ell^1}(G;V)=0$, and the seminorm on $H_0^{\ell^1}(G;V)$ is a norm.

:::

:::{prf:proof}
Assume (a), and let $V$ be a Banach $G$-module. By {prf:ref}`thm-bounded-cohomology-amenable` we have $H_b^n(G;V^*)=0$ for all $n\ge1$. By {prf:ref}`prop-l1-chains-dual` and {prf:ref}`cor-duality-vanishing`(2) we have $H_n^{\ell^1}(G;V)=0$ for all $n\ge1$. The seminorm on $H_b^1(G;V^*)=0$ is a norm, so the seminorm on $H_0^{\ell^1}(G;V)$ is a norm by {prf:ref}`thm-l1-homology-duality`(2). This proves (b), and (b) implies (c).

Assume (c), and let $V$ be a normed $G$-module. The action of $G$ extends to the completion $\widehat V$ of $V$, and $V^*=\widehat V^*$ by {prf:ref}`prop-completion-normed-complex`(2), applied to a complex with one space. By {prf:ref}`thm-l1-homology-duality`(2) the space $H_b^1(G;V^*)$ is isomorphic to $H_1^{\ell^1}(G;\widehat V)^*=0$. So $G$ is amenable by {prf:ref}`thm-bounded-cohomology-amenable`.
:::

:::{prf:corollary} The seminorm for amenable groups
:label: cor-l1-seminorm-amenable

Let $G$ be an amenable group and $V$ a Banach $G$-module. Then the $\ell^1$-seminorm on $H_n(G;V)$ is zero for every $n\ge1$.
:::

:::{prf:proof}
The map $H_n(G;V)\to H_n^{\ell^1}(G;V)$ is isometric by {prf:ref}`prop-l1-chains-completion`, and its target is zero by {prf:ref}`thm-l1-homology-amenable`.
:::

:::{prf:example} Infinite cyclic groups
:label: ex-l1-homology-integers

Let $G$ be an infinite cyclic group with the generator $t$. Then $H_1(G;\mathbb{R})\cong\mathbb{R}$ by {prf:ref}`ex-homology-cyclic-groups`, and it is generated by the class $\alpha$ of $[t]$. The formula $d_2[g|h]=[h]-[gh]+[g]$ shows that $[t^m]$ is in the class $m\alpha$ for every $m\ge1$. So $\|\alpha\|\le1/m$ for all $m$, and $\|\alpha\|=0$. The group $G$ is amenable, and $H_1^{\ell^1}(G;\mathbb{R})=0$. So the map $H_1(G;\mathbb{R})\to H_1^{\ell^1}(G;\mathbb{R})$ is not injective, although it is isometric.
:::

% history

Gromov considered the completion of the singular chain complex of a space for the $\ell^1$-norm in 1982 (p. 16 of {cite}`Gromov1982`). Mitsumatsu used the $\ell^1$-homology of groups in 1984 to study the bounded cohomology of surface groups {cite:p}`Mitsumatsu1984`. The operator $S$ in the proof of {prf:ref}`thm-l1-homology-degree-one` is from this paper. Matsumoto and Morita developed the duality between the two theories in 1985, and they proved that $H_1^{\ell^1}(G;\mathbb{R})=0$ and that $H_b^2(G;\mathbb{R})$ is a Banach space for every group $G$ (Section 2 of {cite}`MatsumotoMorita1985`). Ivanov gave a different proof of the second statement, with a Banach limit in place of the chain $S([g])$ {cite:p}`Ivanov1990`.

Matsumoto and Morita also considered it plausible that the $\ell^1$-homology of a space depends only on its fundamental group (Remark 2.6 of {cite}`MatsumotoMorita1985`). The first proof of this is due to Bouarich (Section 6.4 of {cite}`Frigerio2017`). Löh gave another proof in 2008, in which {prf:ref}`thm-translation-principle` transfers isomorphisms from bounded cohomology to $\ell^1$-homology. {prf:ref}`thm-l1-homology-isomorphisms`, {prf:ref}`thm-l1-homology-amenable-kernel`, and {prf:ref}`thm-l1-homology-amenable` were obtained in the same paper in this way (Section 5 of {cite}`Loeh2008`). The page follows this paper and Chapter 6 of the book of Frigerio {cite:p}`Frigerio2017`.
% formalisation-note

The $\ell^1$-homology of groups is not formalised in Mathlib or in Tau Ceti. The isometric isomorphism between the bounded functions on a set and the dual of its $\ell^1$-space, which gives {prf:ref}`prop-l1-chains-dual` for the coefficients $\mathbb{R}$ in every degree, is in Tau Ceti, in the file `Analysis/Normed/Lp/BoundedContinuous.lean`.
