(sec-dold-kan-correspondence)=
# The Dold–Kan correspondence

Simplicial objects of an abelian category and chain complexes in nonnegative degrees carry the same information. The normalised complex of a simplicial object determines the object, and every complex is isomorphic to the normalised complex of a simplicial object.

For example, let $B$ be an abelian group. The groups $A_n=B^n$ form a simplicial abelian group with the faces

$$
d_i(b_1,\dots,b_n)=\begin{cases}(b_2,\dots,b_n)&\text{if }i=0,\\(b_1,\dots,b_i+b_{i+1},\dots,b_n)&\text{if }0<i<n,\\(b_1,\dots,b_{n-1})&\text{if }i=n,\end{cases}
$$

and with the degeneracies that insert $0$. This is the nerve of the group $B$. An element of $A_n$ with $n\geq2$ on which $d_1,\dots,d_n$ vanish is zero, so the normalised complex is the group $B$ in degree $1$. Conversely the simplicial abelian group can be recovered from this complex.

This page contains the following statements.

* {prf:ref}`def-dold-kan-functor` constructs a simplicial object from a chain complex, and {prf:ref}`prop-dold-kan-functor` gives its basic properties.
* {prf:ref}`thm-dold-kan` is the Dold–Kan correspondence, for abelian categories and for additive categories with split idempotents.
* {prf:ref}`thm-simplicial-group-kan` shows that every simplicial group is a Kan complex.
* {prf:ref}`thm-simplicial-abelian-group-homotopy` identifies the homotopy groups of a simplicial abelian group with the homology of its normalised complex.
* {prf:ref}`cor-simplicial-eilenberg-maclane` constructs simplicial Eilenberg–Mac Lane objects and describes the maps into them by cocycles.

We keep the conventions of [](#sec-normalised-chain-complexes). In particular all chain complexes have the form $C=(C_n)_{n\geq0}$, with the differentials $\partial_n\colon C_n\to C_{n-1}$ for $n\geq1$. For an object $B$ and $n\geq0$ let $B[n]$ be the complex with $B$ in degree $n$ and with $0$ in all other degrees.

## The simplicial object of a chain complex

:::{prf:definition} The functor $\Gamma$
:label: def-dold-kan-functor

Let $C$ be a chain complex in an additive category $\mathcal A$. For $n\geq0$ let

$$
\Gamma(C)_n=\bigoplus_{\sigma\colon[n]\twoheadrightarrow[m]}C_m,
$$

where $\sigma$ runs through all monotone surjections from $[n]$ onto the sets $[m]$ with $0\leq m\leq n$. For a monotone injection $u\colon[l]\to[m]$ let

$$
u^\sharp=\begin{cases}\mathrm{id}&\text{if }l=m,\\\partial_m&\text{if }l=m-1\text{ and }u=\delta_0,\\0&\text{otherwise}\end{cases}\qquad(u^\sharp\colon C_m\to C_l).
$$

Let $\theta\colon[k]\to[n]$ be a morphism of $\Delta$. For $\sigma\colon[n]\twoheadrightarrow[m]$ we write $\sigma\theta=u\sigma'$ with a monotone surjection $\sigma'\colon[k]\to[l]$ and a monotone injection $u\colon[l]\to[m]$. The morphism $\theta^*\colon\Gamma(C)_n\to\Gamma(C)_k$ maps the summand $C_m$ of $\sigma$ to the summand $C_l$ of $\sigma'$ by $u^\sharp$.
:::

:::{prf:proposition} Basic properties of $\Gamma$
:label: prop-dold-kan-functor

Let $C$ be a chain complex in an additive category $\mathcal A$, and let $\iota_n\colon C_n\to\Gamma(C)_n$ be the inclusion of the summand of $\mathrm{id}_{[n]}$.

1. $\Gamma(C)$ is a simplicial object of $\mathcal A$. A chain map $f\colon C\to C'$ gives a morphism $\Gamma(f)\colon\Gamma(C)\to\Gamma(C')$ that is $f_m$ on every summand $C_m$. So $\Gamma$ is a functor.
1. For every monotone surjection $\sigma\colon[n]\to[m]$ the morphism $\sigma^*\iota_m$ is the inclusion of the summand of $\sigma$. So $(C_m,\iota_m)$ is a splitting of $\Gamma(C)$.
1. For $n\geq1$ we have $d_0\iota_n=\iota_{n-1}\partial_n$ and $d_i\iota_n=0$ for $1\leq i\leq n$.

:::

:::{prf:proof}
(1) If $\theta$ is the identity, then $\sigma\theta=\sigma$ and $\theta^*=\mathrm{id}$. Let $\eta\colon[j]\to[k]$ and $\theta\colon[k]\to[n]$ be morphisms of $\Delta$. Let $\sigma\theta=u\sigma'$ and $\sigma'\eta=v\sigma''$ be the factorisations of the definition. Then $\sigma\theta\eta=(uv)\sigma''$ is the factorisation of $\sigma\theta\eta$, since it is unique by {prf:ref}`prop-simplex-category-image-factorisation`. So $(\theta\eta)^*=\eta^*\theta^*$ follows from the equation $(uv)^\sharp=v^\sharp u^\sharp$ for monotone injections $u\colon[l]\to[m]$ and $v\colon[r]\to[l]$. It is clear if $u$ or $v$ is an identity. Otherwise $l<m$ and $r<l$, so $uv$ omits at least two elements of $[m]$, and $(uv)^\sharp=0$. The composite $v^\sharp u^\sharp$ is zero too, unless $u=\delta_0$ and $v=\delta_0$, and in this case it is $\partial_{m-1}\partial_m=0$.

A chain map commutes with the morphisms $u^\sharp$, so it gives a morphism of simplicial objects. Identities and composites are preserved.

(2) For the summand of $\mathrm{id}_{[m]}$ in $\Gamma(C)_m$ and for $\theta=\sigma$ we have $\mathrm{id}_{[m]}\sigma=\mathrm{id}\,\sigma$, so $u=\mathrm{id}$ and $\sigma'=\sigma$.

(3) For $\theta=\delta_i\colon[n-1]\to[n]$ we have $\mathrm{id}_{[n]}\delta_i=\delta_i\,\mathrm{id}_{[n-1]}$, so $u=\delta_i$ and $\sigma'=\mathrm{id}_{[n-1]}$.
:::

## The correspondence

:::{prf:theorem} Dold–Kan correspondence
:label: thm-dold-kan

Let $\mathcal A$ be an additive category in which every idempotent splits, that is, for every morphism $e\colon A\to A$ with $ee=e$ there are morphisms $\iota\colon E\to A$ and $\pi\colon A\to E$ with $\pi\iota=\mathrm{id}$ and $\iota\pi=e$. For a simplicial object $X$ of $\mathcal A$ we choose such morphisms $\iota_n\colon N_n(X)\to X_n$ and $\pi_n\colon X_n\to N_n(X)$ for the projectors $P_n$ of {prf:ref}`lem-normalisation-projector`.

1. The objects $N_n(X)$ with the differentials $\pi_{n-1}d_0\iota_n$ form a chain complex $N(X)$. A morphism $f\colon X\to Y$ gives the chain map $N(f)$ with the components $\pi_nf_n\iota_n$. So $N$ is a functor from the category of simplicial objects of $\mathcal A$ to the category of the chain complexes $(C_n)_{n\geq0}$ in $\mathcal A$.
1. Let $X$ be a simplicial object. The morphisms $\Gamma(N(X))_n\to X_n$ that are $\sigma^*\iota_m$ on the summand of $\sigma\colon[n]\twoheadrightarrow[m]$ form an isomorphism $\Gamma(N(X))\cong X$, and it is natural in $X$.
1. Let $C$ be a chain complex. The inclusions of the summands of the identities give isomorphisms $C_n\cong N_n(\Gamma(C))$. They form an isomorphism $C\cong N(\Gamma(C))$, and it is natural in $C$.

So $N$ and $\Gamma$ are quasi-inverse equivalences between the category of simplicial objects of $\mathcal A$ and the category of the chain complexes $(C_n)_{n\geq0}$ in $\mathcal A$. This applies to every abelian category $\mathcal A$, and then $N(X)$ is the normalised complex of {prf:ref}`def-normalised-chain-complex` if the morphisms $\iota_n$ are the inclusions of the images of the projectors.
:::

:::{prf:proof}
(1) Let $\partial^N_n=\pi_{n-1}d_0\iota_n$. By {prf:ref}`lem-normalisation-projector`(4) we have $d_0\iota_n=d_0P_n\iota_n=P_{n-1}\partial_nP_n\iota_n=\iota_{n-1}\pi_{n-1}\partial_n\iota_n$ and $\partial_n\iota_n=\partial_nP_n\iota_n=d_0\iota_n$. Hence

$$
\partial_n\iota_n=d_0\iota_n=\iota_{n-1}\partial^N_n .
$$

It follows that $\iota_{n-1}\partial^N_n\partial^N_{n+1}=\partial_n\partial_{n+1}\iota_{n+1}=0$, so $\partial^N_n\partial^N_{n+1}=0$. Since the projectors are natural, $f_n\iota_n=f_nP_n\iota_n=P_nf_n\iota_n=\iota_nN(f)_n$. So $N(f)$ is a chain map, and $N$ preserves composites and identities.

(2) By {prf:ref}`prop-split-simplicial-objects`(3) the morphisms $\Psi_n\colon\Gamma(N(X))_n\to X_n$ in question are isomorphisms. Let $\theta\colon[k]\to[n]$ be a morphism of $\Delta$ and $\sigma\theta=u\sigma'$ as in {prf:ref}`def-dold-kan-functor`, with $u\colon[l]\to[m]$. On the summand of $\sigma$ we have $\theta^*\Psi_n=\theta^*\sigma^*\iota_m=\sigma'^*u^*\iota_m$ and $\Psi_k\theta^*=\sigma'^*\iota_lu^\sharp$. So we need $u^*\iota_m=\iota_lu^\sharp$. If $u=\mathrm{id}$, this is clear. If $u=\delta_0$, it is the equation $d_0\iota_m=\iota_{m-1}\partial^N_m$. In all other cases $u$ omits some $i\geq1$, so $u=\delta_iu'$ and $u^*\iota_m=u'^*d_iP_m\iota_m=0$ by {prf:ref}`lem-normalisation-projector`(1). So $\Psi$ is an isomorphism of simplicial objects. It is natural, since $f_n\sigma^*\iota_m=\sigma^*f_m\iota_m=\sigma^*\iota_mN(f)_m$.

(3) By {prf:ref}`prop-dold-kan-functor`(3) and {prf:ref}`lem-normalisation-projector`(2) the inclusion $\iota^C_n\colon C_n\to\Gamma(C)_n$ satisfies $P_n\iota^C_n=\iota^C_n$. Let $\pi^C_n\colon\Gamma(C)_n\to C_n$ be the projection. By {prf:ref}`prop-dold-kan-functor`(2) and by the proof of {prf:ref}`prop-split-nondegenerate-complex` we have $P_n=P_n\iota^C_n\pi^C_n=\iota^C_n\pi^C_n$. So $C_n$ with $\iota^C_n$ and $\pi^C_n$ is a splitting of the idempotent $P_n$, and $\pi_n\iota^C_n\colon C_n\to N_n(\Gamma(C))$ is an isomorphism with the inverse $\pi^C_n\iota_n$. We have $\iota_n\pi_n\iota^C_n=\iota^C_n$. So the equation $d_0\iota^C_n=\iota^C_{n-1}\partial_n$ shows that these isomorphisms form a chain map. They are natural in $C$.

In an abelian category every idempotent $e$ splits through its image. The kernels in {prf:ref}`def-normalised-chain-complex` are the images of the projectors $P_n$ by the proof of {prf:ref}`thm-normalisation`(1), and the differential there is the restriction of $d_0$.
:::

## Simplicial groups

:::{prf:theorem} Simplicial groups are Kan complexes
:label: thm-simplicial-group-kan

A *simplicial group* is a simplicial object of the category of groups.

1. The underlying simplicial set of a simplicial group is a Kan complex.
1. Let $f\colon G\to H$ be a morphism of simplicial groups such that $f_n\colon G_n\to H_n$ is surjective for every $n\geq0$. Then $f$ is a Kan fibration.

:::

:::{prf:proof}
(1) Let $G$ be a simplicial group, $n\geq1$, and $0\leq k\leq n$. By {prf:ref}`thm-boundary-horn-maps` a simplicial map $\Lambda_k[n]\to G$ is given by elements $x_i\in G_{n-1}$ for $i\neq k$ with $d_ix_j=d_{j-1}x_i$ for $i<j$. We need $w\in G_n$ with $d_iw=x_i$ for all $i\neq k$. We correct one face at a time and use the simplicial identities of {prf:ref}`prop-simplicial-identities`.

First we construct $y_r\in G_n$ for $0\leq r\leq k$ with $d_iy_r=x_i$ for all $i<r$. Let $y_0=1$. If $r<k$ and $y_r$ is given, let $u=(d_ry_r)^{-1}x_r$ and $y_{r+1}=y_r\cdot s_ru$. Then $d_ry_{r+1}=d_ry_r\cdot u=x_r$. For $i<r$ we have $d_iu=(d_{r-1}d_iy_r)^{-1}d_{r-1}x_i=1$, so $d_is_ru=s_{r-1}d_iu=1$ and $d_iy_{r+1}=d_iy_r=x_i$.

Now we construct $w_r\in G_n$ for $r=n+1,n,\dots,k+1$ with $d_iw_r=x_i$ for all $i<k$ and all $i\geq r$. Let $w_{n+1}=y_k$. If $r>k$ and $w=w_{r+1}$ is given, let $u=(d_rw)^{-1}x_r$ and $w_r=w\cdot s_{r-1}u$. Then $d_rw_r=d_rw\cdot u=x_r$. For $i>r$ we have $d_{i-1}u=(d_rd_iw)^{-1}d_rx_i=1$ and $d_is_{r-1}u=s_{r-1}d_{i-1}u=1$. For $i<k$ we have $i<r-1$ and $d_iu=(d_{r-1}d_iw)^{-1}d_{r-1}x_i=1$, so $d_is_{r-1}u=s_{r-2}d_iu=1$. Hence $d_iw_r=x_i$ for all $i<k$ and all $i\geq r$. The element $w_{k+1}$ has the required faces.

(2) Let $n\geq1$ and $0\leq k\leq n$. Let $x_i\in G_{n-1}$ for $i\neq k$ be elements as in (1), and let $y\in H_n$ with $d_iy=f(x_i)$ for $i\neq k$. We choose $g\in G_n$ with $f(g)=y$. The elements $x_i(d_ig)^{-1}$ belong to the kernel of $f$ in degree $n-1$ and satisfy the same equations as the elements $x_i$. The kernels of the homomorphisms $f_m$ form a simplicial group. By (1) it has an element $w$ of degree $n$ with $d_iw=x_i(d_ig)^{-1}$ for $i\neq k$. Then $d_i(wg)=x_i$ for $i\neq k$ and $f(wg)=y$.
:::

:::{prf:theorem} Homotopy groups of simplicial abelian groups
:label: thm-simplicial-abelian-group-homotopy

Let $A$ be a simplicial abelian group and $n\geq0$. The pointed $n$-simplices of $A$ at the vertex $0$ are the cycles of degree $n$ of the normalised complex $N(A)$, and two of them are homotopic if and only if their difference is a boundary. So there is a bijection

$$
\pi_n(A,0)\cong H_n(N(A)),
$$

which is an isomorphism of groups for $n\geq1$. It is natural in $A$. For $n=0$ it is a bijection from the set of the connected components of $A$ onto $H_0(N(A))$.
:::

:::{prf:proof}
By {prf:ref}`thm-simplicial-group-kan` $A$ is a Kan complex. A simplex $a\in A_n$ is pointed at $0$ if and only if $d_ia=0$ for all $i$. This means that $a\in N_n(A)$ and $\partial_na=d_0a=0$.

Let $a,b\in A_n$ be pointed simplices. By {prf:ref}`prop-homotopic-pointed-simplices` with $k=0$ they are homotopic if and only if there is $w\in A_{n+1}$ with $d_0w=a$, $d_1w=b$, and $d_iw=0$ for $i\geq2$. By {prf:ref}`prop-simplicial-identities` the element $s_0b$ satisfies $d_0s_0b=d_1s_0b=b$ and $d_is_0b=s_0d_{i-1}b=0$ for $i\geq2$. So $w\mapsto w-s_0b$ is a bijection from the set of these elements $w$ onto the set of the elements $v\in N_{n+1}(A)$ with $d_0v=a-b$. Hence $a$ and $b$ are homotopic if and only if $a-b$ is a boundary of $N(A)$.

Let $n\geq1$, and let $w=s_na+s_{n-1}b$. Then $d_{n+1}w=a$, $d_nw=a+b$, $d_{n-1}w=b$, and $d_iw=0$ for $i<n-1$. So $a+b$ is an $(n-1)$-product of $a$ and $b$, and $[a][b]=[a+b]$ by {prf:ref}`thm-simplicial-homotopy-group-structure`(1). So the bijection is an isomorphism of groups. For $n=0$ two vertices of $A$ are homotopic if and only if they are joined by an edge, that is, by {prf:ref}`prop-homotopy-function-complex`(2), if and only if they lie in the same connected component.
:::

:::{prf:corollary} Simplicial Eilenberg–Mac Lane objects
:label: cor-simplicial-eilenberg-maclane

Let $B$ be an abelian group and $n\geq0$. Let $K(B,n)=\Gamma(B[n])$. This simplicial abelian group is called an *Eilenberg–Mac Lane object*.

1. $K(B,n)$ is a Kan complex. There is a bijection $\pi_n(K(B,n),0)\cong B$, and it is an isomorphism of groups if $n\geq1$. For $i\geq0$ with $i\neq n$ the set $\pi_i(K(B,n),0)$ has only one element.
1. Let $X$ be a simplicial set. For a simplicial map $f\colon X\to K(B,n)$ and $x\in X_n$ let $\varphi_f(x)\in B$ be the component of $f(x)$ in the summand of $\mathrm{id}_{[n]}$. The rule $f\mapsto\varphi_f$ is a bijection from the set of the simplicial maps $X\to K(B,n)$ onto the set of the functions $\varphi\colon X_n\to B$ that vanish on all degenerate simplices and satisfy

   $$
   \sum_{i=0}^{n+1}(-1)^i\varphi(d_iy)=0\qquad\text{for all }y\in X_{n+1}.
   $$

:::

:::{prf:proof}
(1) By {prf:ref}`thm-dold-kan` we have $N(K(B,n))\cong B[n]$. So the statements follow from {prf:ref}`thm-simplicial-group-kan` and {prf:ref}`thm-simplicial-abelian-group-homotopy`.

(2) Let $\mathbb Z[X]$ be the simplicial abelian group of the free abelian groups on the sets $X_m$. The simplicial maps $f\colon X\to K(B,n)$ correspond bijectively to the morphisms $F\colon\mathbb Z[X]\to K(B,n)$ of simplicial abelian groups, and by {prf:ref}`thm-dold-kan` these correspond bijectively to the chain maps $N(\mathbb Z[X])\to N(K(B,n))\cong B[n]$. By {prf:ref}`thm-normalisation` every such chain map is the restriction of exactly one chain map $g\colon K(\mathbb Z[X])\to B[n]$ that vanishes on the degenerate part $D(\mathbb Z[X])$. A chain map $g$ of this kind is a homomorphism $\mathbb Z[X_n]\to B$, that is, a function $\varphi\colon X_n\to B$, that vanishes on the degenerate simplices and on the image of $\partial_{n+1}$.

It remains to see that $\varphi=\varphi_f$. By {prf:ref}`prop-dold-kan-functor`(2) and {prf:ref}`prop-split-nondegenerate-complex` the projections $\pi_m\colon K(B,n)_m\to B[n]_m$ onto the summands of the identities form a chain map, and it vanishes on the degenerate part, since $\pi_ms_j=0$. The composite of this chain map and of the chain map $K(F)$ of {prf:ref}`prop-alternating-face-map-complex`(2) vanishes on $D(\mathbb Z[X])$. Its restriction to $N(\mathbb Z[X])$ is the chain map that belongs to $F$. So it is $g$, and $\varphi(x)=\pi_n(f(x))=\varphi_f(x)$ for all $x\in X_n$.
:::

% history

The correspondence is named after Albrecht Dold and Daniel Kan, who found it independently
(Section 2.5.6 of {cite}`Kerodon`). Dold and Puppe describe it for abelian categories, as a
statement that was known for categories of modules, and they give a new proof by induction on the
degree (Section 3, Satz 3.6 of {cite}`DoldPuppe1961`). They also prove that the two functors
preserve and reflect homotopies (Satz 3.31 of {cite}`DoldPuppe1961`). The correspondence for
abelian categories is a theorem in the books of Weibel (Section 8.4 of {cite}`Weibel1994`) and of
Goerss and Jardine (Section III.2 of {cite}`GoerssJardine2009`) and in the Stacks project (Tag
019D of {cite}`StacksProject`).

Goerss and Jardine attribute to Moore the theorem that simplicial groups are Kan complexes (Lemma
I.3.4 of {cite}`GoerssJardine2009`). The statement on surjective homomorphisms is an exercise in
Weibel's book (Exercise 8.2.5 of {cite}`Weibel1994`), and Goerss and Jardine prove it for
simplicial abelian groups (Lemma III.2.10 of {cite}`GoerssJardine2009`). They also show that the
homotopy classes of maps from $X$ to $K(B,n)$ form the cohomology group of $X$ in degree $n$
(Theorem III.2.19 of {cite}`GoerssJardine2009`).

% formalisation-note

In Mathlib, the correspondence is treated in the folder `AlgebraicTopology/DoldKan` by Joël Riou. The equivalence is proved there for abelian categories and for additive categories in which idempotents split. For other additive categories there is an equivalence between the categories that arise if one adds the images of all idempotents. The statements on simplicial groups, homotopy groups, and Eilenberg–Mac Lane objects are not formalised in Mathlib.
