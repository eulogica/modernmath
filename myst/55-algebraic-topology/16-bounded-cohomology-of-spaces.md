(sec-bounded-cohomology-of-spaces)=
# Bounded cohomology of spaces

The bounded cohomology of a topological space is defined like its singular cohomology with real coefficients, but only with those cochains that are bounded functions on the set of the singular simplices. It is related to the $\ell^1$-seminorm of a homology class, the infimum of the sums of the absolute values of the coefficients of the cycles in this class. Bounded cohomology is a homotopy invariant, but it cannot be computed by cutting a space into pieces. The main result of this page is Gromov's theorem that it depends only on the fundamental group. For example, the bounded cohomology of every simply connected space vanishes in all positive degrees.

This page contains

- the definitions of the $\ell^1$-seminorm, the $\ell^1$-homology, and the bounded cohomology of a space, with their duality and homotopy invariance ({prf:ref}`prop-duality-bounded-cohomology-spaces` and {prf:ref}`prop-bounded-cohomology-spaces-functoriality`);
- the invariance under weak homotopy equivalences, for which we use simplicial sets ({prf:ref}`prop-bounded-cohomology-weak-equivalence`);
- a contracting homotopy of norm $1$ on the bounded cochains of a simply connected space ({prf:ref}`thm-bounded-cochains-simply-connected`);
- Gromov's theorem that the bounded cohomology of a space is that of its fundamental group ({prf:ref}`thm-gromov-bounded-cohomology`), and the mapping theorem ({prf:ref}`cor-gromov-mapping-theorem`);
- the corresponding results for $\ell^1$-homology and for the $\ell^1$-seminorm ({prf:ref}`thm-l1-homology-spaces`), and the case of amenable fundamental groups ({prf:ref}`cor-amenable-fundamental-group`).

Throughout, all coefficients are real unless something else is said, and we write $C_n(X)$, $H_n(X)$, and $H^n(X)$ for $C_n(X;\mathbb{R})$, $H_n(X;\mathbb{R})$, and $H^n(X;\mathbb{R})$. The set of the singular $n$-simplices in $X$ is written $S_n(X)$. We use the notions of [](#sec-singular-homology) and [](#sec-normed-chain-complexes), and for groups those of [](#sec-bounded-cohomology-of-groups) and [](#sec-l1-homology-of-groups).

## Definitions and basic properties

:::{prf:definition} Bounded cohomology and $\ell^1$-homology of a space
:label: def-bounded-cohomology-space

Let $(X,A)$ be a pair of spaces. The singular $n$-simplices in $X$ whose image is not contained in $A$ form a basis of the vector space $C_n(X,A)=C_n(X)/C_n(A)$.

1. The *$\ell^1$-norm* on $C_n(X,A)$ is

   $$
   \Bigl\|\sum_ja_j\sigma_j\Bigr\|=\sum_j|a_j|,
   $$

   where the $\sigma_j$ are different simplices of this basis. With it $C(X,A)$ is a normed chain complex, since $\|d_n\|\le n+1$. The seminorm on $H_n(X,A)$ that comes from this norm is the *$\ell^1$-seminorm*.
1. Let $C_n^{\ell^1}(X,A)$ be the space of all families $(a_\sigma)$ of real numbers, indexed by this basis, with $\sum_\sigma|a_\sigma|<\infty$, with this sum as the norm. The differentials extend to bounded operators between these spaces. The homology of the complex $C^{\ell^1}(X,A)$, with its seminorm, is the *$\ell^1$-homology* $H_n^{\ell^1}(X,A)$.
1. Let $C_b^n(X,A)$ be the space of all bounded functions $\varphi\colon S_n(X)\to\mathbb{R}$ that vanish on $S_n(A)$, with the norm $\|\varphi\|=\sup_\sigma|\varphi(\sigma)|$. These spaces form a subcomplex $C_b^\bullet(X,A)$ of $C^\bullet(X,A;\mathbb{R})$, and $\|\delta^n\|\le n+2$. Its cohomology, with its seminorm, is the *bounded cohomology* $H_b^n(X,A)$. The map $H_b^n(X,A)\to H^n(X,A)$ that is induced by the inclusion is the *comparison map*.

If $A$ is empty, we write $C_n^{\ell^1}(X)$, $H_n^{\ell^1}(X)$, $C_b^n(X)$, and $H_b^n(X)$.
:::

:::{prf:proposition} Duality
:label: prop-duality-bounded-cohomology-spaces

Let $(X,A)$ be a pair of spaces and $n\ge0$.

1. The complex $C^{\ell^1}(X,A)$ is the completion of $C(X,A)$, and the map $H_n(X,A)\to H_n^{\ell^1}(X,A)$ that is induced by the inclusion is isometric.
1. Restriction to the simplices is an isometric isomorphism from the dual complexes of $C(X,A)$ and of $C^{\ell^1}(X,A)$ onto $C_b^\bullet(X,A)$. So $H_b^n(X,A)$ is the bounded cohomology of these normed chain complexes.
1. For $\alpha\in H_n(X,A)$ we have

   $$
   \|\alpha\|=\max\{\langle\beta,\alpha\rangle:\beta\in H_b^n(X,A),\ \|\beta\|\le1\}.
   $$

   In particular $\|\alpha\|=0$ if and only if $\langle\beta,\alpha\rangle=0$ for all $\beta\in H_b^n(X,A)$.

:::

:::{prf:proof}
The space $C_n^{\ell^1}(X,A)$ is complete, and the finite sums are dense in it. So (1) is {prf:ref}`prop-completion-normed-complex`. A linear functional $\psi$ on $C_n(X,A)$ is determined by its values on the simplices of the basis. It satisfies $|\psi(\sum_ja_j\sigma_j)|\le\sup_j|\psi(\sigma_j)|\sum_j|a_j|$, and $\|\sigma\|=1$ for every simplex $\sigma$ of the basis. So $\psi$ is bounded if and only if its values on the simplices are bounded, and its norm is the supremum of their absolute values. The differential of the dual complex is the composition with the differential of $C(X,A)$, and this is $\delta^n$. With {prf:ref}`prop-completion-normed-complex`(2) this proves (2). Part (3) is {prf:ref}`thm-duality-homology-seminorm`(3).
:::

:::{prf:proposition} Functoriality and homotopy invariance
:label: prop-bounded-cohomology-spaces-functoriality

Let $f\colon(X,A)\to(Y,B)$ be a map of pairs of spaces, and let $n\ge0$.

1. The map $f$ induces linear maps $f_*$ on $H_n(-)$ and on $H_n^{\ell^1}(-)$ and a linear map $f^*\colon H_b^n(Y,B)\to H_b^n(X,A)$. They do not increase the seminorms, and they are compatible with composition and with the comparison maps.
1. Let $h\colon X\times[0,1]\to Y$ be a homotopy with $h(A\times[0,1])\subseteq B$. The maps of pairs $h_0,h_1\colon(X,A)\to(Y,B)$ induce the same maps on $H_n(-)$, $H_n^{\ell^1}(-)$, and $H_b^n(-)$.
1. If $f\colon X\to Y$ is a homotopy equivalence, then $f_*\colon H_n(X)\to H_n(Y)$, $f_*\colon H_n^{\ell^1}(X)\to H_n^{\ell^1}(Y)$, and $f^*\colon H_b^n(Y)\to H_b^n(X)$ are isometric isomorphisms.

:::

:::{prf:proof}
The chain map $f_*\colon C(X,A)\to C(Y,B)$ maps a simplex to a simplex or to zero, so its norm is at most $1$. It extends to the completions, and its dual map is $f^*$. So (1) follows from {prf:ref}`prop-homology-seminorm`(3). For (2), the chain homotopy $P$ in the proof of {prf:ref}`thm-homology-homotopy-invariance` maps $C_n(A)$ to $C_{n+1}(B)$, and $P(\sigma)$ is a sum of $n+1$ simplices with the signs $\pm1$. So it is bounded with $\|P\|\le n+1$. It extends to a chain homotopy of the completions, and its dual is a homotopy between the maps of the bounded cochains. If $f$ is a homotopy equivalence with a homotopy inverse $g$, then by (1) and (2) the maps that are induced by $f$ and $g$ are inverse to each other and do not increase the seminorms. This proves (3).
:::

:::{prf:proposition} Exact sequence of a pair
:label: prop-bounded-cohomology-pair

For a pair of spaces $(X,A)$ there are natural long exact sequences

$$
\begin{aligned}
&\cdots\to H_b^n(X,A)\to H_b^n(X)\to H_b^n(A)\to H_b^{n+1}(X,A)\to\cdots,\\
&\cdots\to H_n^{\ell^1}(A)\to H_n^{\ell^1}(X)\to H_n^{\ell^1}(X,A)\to H_{n-1}^{\ell^1}(A)\to\cdots.
\end{aligned}
$$
:::

:::{prf:proof}
A bounded function on $S_n(A)$ can be extended by zero to a bounded function on $S_n(X)$. So the sequence $0\to C_b^\bullet(X,A)\to C_b^\bullet(X)\to C_b^\bullet(A)\to0$ is exact. The sequence $0\to C^{\ell^1}(A)\to C^{\ell^1}(X)\to C^{\ell^1}(X,A)\to0$ is also exact, because a summable family on $S_n(X)$ is the sum of a family that is supported on $S_n(A)$ and one that is supported on its complement. {prf:ref}`thm-long-exact-homology-sequence` applies to both.
:::

:::{prf:proposition} Low degrees
:label: prop-bounded-cohomology-spaces-low-degree

Let $X$ be a topological space.

1. The space $H_b^0(X)$ consists of the bounded functions on $X$ that are constant on every path component. If $X$ has exactly one point, then $H_b^n(X)=0$ and $H_n^{\ell^1}(X)=0$ for all $n\ge1$.
1. We have $H_b^1(X)=0$, and the $\ell^1$-seminorm on $H_1(X)$ is zero.

:::

:::{prf:proof}
(1) A cochain of degree $0$ is a function on $X$, and it is a cocycle if and only if it is constant on the path components ({prf:ref}`prop-singular-homology-components`(2)). If $X$ is a point, there is one simplex in each degree, all chains are finite sums, and {prf:ref}`prop-singular-homology-components`(3) applies.

(2) Let $\varphi$ be a bounded cocycle of degree $1$. We regard the singular $1$-simplices as paths. By the relations between paths in the proof of {prf:ref}`thm-first-homology-fundamental-group`, $\varphi$ is zero on constant paths, $\varphi(\alpha\cdot\beta)=\varphi(\alpha)+\varphi(\beta)$ if $\alpha(1)=\beta(0)$, and $\varphi$ has the same value on paths that are homotopic relative to the end points. For a loop $\gamma$ and $m\ge1$ this gives $m|\varphi(\gamma)|=|\varphi(\gamma^m)|\le\|\varphi\|$, so $\varphi(\gamma)=0$. Hence $\varphi(\alpha)$ depends only on the end points of $\alpha$. In every path component we choose a point, and we let $u(y)$ be the value of $\varphi$ on a path from the chosen point of the component of $y$ to $y$. Then $|u(y)|\le\|\varphi\|$ and $\delta^0(u)=\varphi$. So $H_b^1(X)=0$, and the second assertion is {prf:ref}`prop-duality-bounded-cohomology-spaces`(3).
:::

## Simplicial sets and weak homotopy equivalences

The singular simplices of a space form a simplicial set. Simplicial sets allow constructions that would be awkward for spaces, and we need such a construction in {prf:ref}`lem-bounded-cochains-tower`.

:::{prf:definition} Simplicial sets and Kan complexes
:label: def-simplicial-set

For $n\ge0$ let $[n]=\{0,1,\dots,n\}$ with its order. Maps $[m]\to[n]$ are assumed to be monotone, that is, $i\le j$ implies $\theta(i)\le\theta(j)$.

1. A *simplicial set* $K$ consists of sets $K_n$ for $n\ge0$, whose elements are the *$n$-simplices* of $K$, and of maps $\theta^*\colon K_n\to K_m$ for all monotone maps $\theta\colon[m]\to[n]$, such that $\mathrm{id}^*=\mathrm{id}$ and $(\theta\circ\eta)^*=\eta^*\circ\theta^*$. For $0\le i\le n$ the $i$-th *face* of $y\in K_n$ is $d_iy=\delta_i^*(y)$, where $\delta_i\colon[n-1]\to[n]$ is the injective monotone map whose image does not contain $i$. A *simplicial map* $K\to L$ consists of maps $K_n\to L_n$ that commute with all maps $\theta^*$. The product $K\times L$ has the simplices $(K\times L)_n=K_n\times L_n$.
1. The simplicial set $\Delta[n]$ has the monotone maps $[m]\to[n]$ as its $m$-simplices, with $\theta^*(\varphi)=\varphi\circ\theta$. For every $y\in K_n$ there is exactly one simplicial map $\Delta[n]\to K$ that maps $\mathrm{id}_{[n]}$ to $y$, and we identify it with $y$. The *boundary* $\partial\Delta[n]$ consists of the monotone maps to $[n]$ that are not surjective. For $n\ge1$ and $0\le k\le n$ the *horn* $\Lambda_k[n]$ consists of the monotone maps to $[n]$ whose image does not contain $[n]\setminus\{k\}$.
1. A *Kan complex* is a simplicial set $K$ such that for all $n\ge1$ and $0\le k\le n$ every simplicial map $\Lambda_k[n]\to K$ has an extension $\Delta[n]\to K$.
1. Two simplicial maps $f,g\colon K\to L$ are *homotopic* if there is a simplicial map $h\colon K\times\Delta[1]\to L$ whose restrictions to $K\times\{0\}$ and $K\times\{1\}$ are $f$ and $g$. A simplicial map $f\colon K\to L$ of Kan complexes is a *homotopy equivalence* if there is a simplicial map $g\colon L\to K$ such that $g\circ f$ and $f\circ g$ are homotopic to the identity maps.
1. For a topological space $X$ the *singular simplicial set* $\operatorname{Sing}X$ has the $n$-simplices $S_n(X)$, and $\theta^*(\sigma)=\sigma\circ\theta_*$, where $\theta_*\colon\Delta^m\to\Delta^n$ is the affine map with $\theta_*(e_i)=e_{\theta(i)}$. The *geometric realisation* $|K|$ of a simplicial set $K$ is the quotient space of the sum of the spaces $\{y\}\times\Delta^n$ with $n\ge0$ and $y\in K_n$ in which $(\theta^*(y),t)$ is identified with $(y,\theta_*(t))$ for all $\theta\colon[m]\to[n]$, $y\in K_n$, and $t\in\Delta^m$.

:::

Homotopy of simplicial maps with values in a Kan complex is an equivalence relation. A simplicial map $f$ induces a continuous map $|f|$, and a continuous map $f\colon X\to Y$ induces a simplicial map $\operatorname{Sing}f\colon\operatorname{Sing}X\to\operatorname{Sing}Y$.

:::{prf:proposition} Singular simplicial sets and realisations
:label: prop-singular-simplicial-set

Part (3) of the following facts is given here without proof. Part (1) is {prf:ref}`prop-singular-kan`, part (2) is contained in {prf:ref}`thm-realisation-cw-complex` and {prf:ref}`thm-realisation-singular-adjunction`, part (4) is a case of {prf:ref}`prop-prism-horn-filtration`, and part (5) is contained in {prf:ref}`thm-homology-of-realisation`.

1. For every space $X$ the simplicial set $\operatorname{Sing}X$ is a Kan complex.
1. For every simplicial set $K$ the space $|K|$ is a CW complex. Let $K$ be a simplicial set and $X$ a space. The simplicial maps $q\colon K\to\operatorname{Sing}X$ correspond bijectively to the continuous maps $p\colon|K|\to X$ by the formula $p(y,t)=q(y)(t)$. In particular the identity map of $|K|$ corresponds to a simplicial map $\eta_K\colon K\to\operatorname{Sing}|K|$, and the identity map of $\operatorname{Sing}X$ to a continuous map $\varepsilon_X\colon|\operatorname{Sing}X|\to X$. If $q$ corresponds to $p$, then $q=\operatorname{Sing}(p)\circ\eta_K$.
1. If $f\colon X\to Y$ is a weak homotopy equivalence of spaces, then $\operatorname{Sing}f$ is a homotopy equivalence. If $K$ is a Kan complex, then $\eta_K$ is a homotopy equivalence. The map $\varepsilon_X$ is a weak homotopy equivalence for every space $X$.
1. Let $K$ be a Kan complex and $n\ge0$. Every simplicial map from the subset $(\partial\Delta[n]\times\Delta[1])\cup(\Delta[n]\times\{1\})$ of $\Delta[n]\times\Delta[1]$ to $K$ has an extension to $\Delta[n]\times\Delta[1]$, and the same is true with $\{0\}$ in place of $\{1\}$.
1. Let $K$ be a simplicial set and $\pi$ an abelian group. The functions $K_j\to\pi$, with the differential $(\delta c)(y)=\sum_i(-1)^ic(d_iy)$, form a cochain complex whose cohomology $H^j(K;\pi)$ is isomorphic to $H^j(|K|;\pi)$.

:::

The realisation of $\Delta[n]$ is $\Delta^n$. The space $|\partial\Delta[n]|$ is the boundary of this simplex, which is homeomorphic to $S^{n-1}$, and $|\Lambda_k[n]|$ is the union of the faces that contain the vertex $e_k$, which is contractible.

:::{prf:proposition} Weak homotopy equivalences
:label: prop-bounded-cohomology-weak-equivalence

Let $f\colon X\to Y$ be a weak homotopy equivalence of topological spaces. For every $n\ge0$ the maps

$$
\begin{aligned}
f_*&\colon H_n(X)\to H_n(Y),\\
f_*&\colon H_n^{\ell^1}(X)\to H_n^{\ell^1}(Y),\\
f^*&\colon H_b^n(Y)\to H_b^n(X)
\end{aligned}
$$

are isometric isomorphisms.
:::

:::{prf:proof}
Let $g_0,g_1\colon\operatorname{Sing}Y\to\operatorname{Sing}Z$ be homotopic simplicial maps, and let $h$ be a homotopy from $g_0$ to $g_1$. For $0\le i\le n$ let $s_i\colon[n+1]\to[n]$ be the monotone surjective map that takes the value $i$ twice, and let $\tau_i\colon[n+1]\to[1]$ be the map with $\tau_i(j)=0$ for $j\le i$ and $\tau_i(j)=1$ for $j>i$. We define $P\colon C_n(Y)\to C_{n+1}(Z)$ by

$$
P(\sigma)=\sum_{i=0}^n(-1)^ih(s_i^*(\sigma),\tau_i).
$$

In the proof of {prf:ref}`thm-homology-homotopy-invariance` the affine map $\lambda_i\colon\Delta^{n+1}\to\Delta^n\times[0,1]$ has the components that belong to $s_i$ and $\tau_i$. So the computation there gives $d\circ P+P\circ d=g_1-g_0$ for the chain maps that are induced by $g_0$ and $g_1$. Moreover $\|P\|\le n+1$.

By {prf:ref}`prop-singular-simplicial-set`(3) there is a homotopy inverse $g\colon\operatorname{Sing}Y\to\operatorname{Sing}X$ of $\operatorname{Sing}f$. It induces a chain map $C(Y)\to C(X)$ that maps simplices to simplices, so its norm is at most $1$. By the first part its compositions with $f_*$ are homotopic to the identity maps by bounded homotopies. These extend to the completions, and they can be dualised. So the maps that are induced by $f$ and $g$ are inverse to each other, and they do not increase the seminorms.
:::

## Simply connected spaces

The next lemma provides means on the groups of cocycles of all simplices that are compatible with each other. It rests on the fact that a group that is generated by an abelian normal subgroup and a locally finite group is amenable.

:::{prf:lemma} Compatible means on groups of cocycles
:label: lem-compatible-means

Let $\pi$ be an abelian group and $r\ge1$. For $m\ge0$ let $A_m$ be the group of all functions $c$ from the set of the monotone maps $[r]\to[m]$ to $\pi$ with $\delta c=0$, that is, $\sum_{i=0}^{r+1}(-1)^ic(\varphi\circ\delta_i)=0$ for every monotone map $\varphi\colon[r+1]\to[m]$. For $\theta\colon[l]\to[m]$ let $\theta^*\colon A_m\to A_l$ be the homomorphism $c\mapsto(\varphi\mapsto c(\theta\circ\varphi))$. There are means $\mu_m$ on $A_m$ for $m\ge0$ with the following properties.

1. The mean $\mu_m$ is invariant under the action of $A_m$ on itself by translations.
1. For every injective monotone map $\theta\colon[l]\to[m]$ and every $F\in\ell^\infty(A_l)$ we have $\mu_m(F\circ\theta^*)=\mu_l(F)$.

Moreover every $c\in A_m$ is equal to $\delta b$ for a function $b$ from the set of the monotone maps $[r-1]\to[m]$ to $\pi$.
:::

:::{prf:proof}
We begin with the last assertion. For $\varphi\colon[j]\to[m]$ let $0*\varphi\colon[j+1]\to[m]$ be the monotone map that maps $0$ to $0$ and $i$ to $\varphi(i-1)$ for $i\ge1$. Let $b(\varphi)=c(0*\varphi)$ for $\varphi\colon[r-1]\to[m]$. For $\varphi\colon[r]\to[m]$ the condition on $c$ for the map $0*\varphi$ is $c(\varphi)-\sum_{i=0}^r(-1)^ic(0*(\varphi\circ\delta_i))=0$, and so $c(\varphi)=(\delta b)(\varphi)$.

For a set $S$ let $\hat A(S)$ be the group of all functions $c\colon S^{r+1}\to\pi$ for which there is a function $b\colon S^r\to\pi$ with

$$
c(x_0,\dots,x_r)=\sum_{i=0}^r(-1)^ib(x_0,\dots,\widehat{x_i},\dots,x_r)
$$

for all $x_0,\dots,x_r\in S$, where $\widehat{x_i}$ means that $x_i$ is left out. A map $f\colon S\to T$ induces a homomorphism $f^*\colon\hat A(T)\to\hat A(S)$ by composition. If $f$ is injective, $f^*$ is surjective, because every function on $S^r$ is induced by a function on $T^r$.

Let $Q$ be the group of the permutations of $\mathbb{N}$ that move only finitely many elements. It is the union of an increasing sequence of finite groups, so it is amenable by {prf:ref}`thm-amenable-permanence`. It acts on the abelian group $\hat A(\mathbb{N})$ by $qc=(q^{-1})^*(c)$. The semidirect product $G=\hat A(\mathbb{N})\rtimes Q$ is amenable, by {prf:ref}`thm-amenable-permanence`(1) and (3), and it acts on the set $\hat A(\mathbb{N})$ by $(a,q)c=a+qc$. Let $\nu$ be an invariant mean on $G$. The formula $\mu(F)=\nu(g\mapsto F(g0))$ defines a mean on $\hat A(\mathbb{N})$ that is invariant under $G$.

Let $m\ge0$ and let $f\colon[m]\to\mathbb{N}$ be injective. The formula $\hat\mu_m(F)=\mu(F\circ f^*)$ for $F\in\ell^\infty(\hat A([m]))$ defines a mean on $\hat A([m])$. It is invariant under translations, because $f^*$ is a surjective homomorphism and $\mu$ is invariant under translations. If $f'\colon[m]\to\mathbb{N}$ is another injective map, there is a $q\in Q$ with $f'=q\circ f$. Then $f'^*(c)=f^*(q^*(c))=f^*(q^{-1}c)$, and the invariance of $\mu$ under $Q$ gives $\mu(F\circ f'^*)=\mu(F\circ f^*)$. So $\hat\mu_m$ does not depend on $f$. If $\theta\colon[l]\to[m]$ is injective, then so is $f\circ\theta$, and hence $\hat\mu_m(F\circ\theta^*)=\mu(F\circ(f\circ\theta)^*)=\hat\mu_l(F)$ for $F\in\ell^\infty(\hat A([l]))$.

A monotone map $\varphi\colon[r]\to[m]$ is a tuple $(\varphi(0),\dots,\varphi(r))$ in $[m]^{r+1}$. Restriction to these tuples is a homomorphism $\rho_m\colon\hat A([m])\to A_m$, since $\delta\circ\delta=0$. It is surjective: an element of $A_m$ has the form $\delta b$ by the first part, and $b$ can be extended to a function on $[m]^r$. The means $\mu_m(F)=\hat\mu_m(F\circ\rho_m)$ are therefore invariant under translations. Since $\rho_l\circ\theta^*=\theta^*\circ\rho_m$ for injective monotone maps $\theta$, they satisfy (2).
:::

:::{prf:lemma} Passage to a more highly connected space
:label: lem-bounded-cochains-tower

Let $n\ge2$, and let $X$ be an $(n-1)$-connected space. There are an $n$-connected space $X'$, a continuous map $p\colon X'\to X$, and linear maps $B^m\colon C_b^m(X')\to C_b^m(X)$ for $m\ge0$ with $\|B^m\|\le1$, $\delta^m\circ B^m=B^{m+1}\circ\delta^m$, and $B^m\circ p^*=\mathrm{id}$.
:::

:::{prf:proof}
*The simplicial set $E$.* Let $\pi=H_n(X;\mathbb{Z})$. The group of the boundaries in $C_{n-1}(X;\mathbb{Z})$ is a subgroup of a free abelian group, so it is free. Hence the group of the cycles is a direct summand of $C_n(X;\mathbb{Z})$, and the projection of the cycles onto $\pi$ has an extension to a homomorphism $z\colon C_n(X;\mathbb{Z})\to\pi$. It vanishes on all boundaries. For $y\in S_m(X)$ let $y^*z$ be the function $\varphi\mapsto z(\varphi^*(y))$ on the set of the monotone maps $\varphi\colon[n]\to[m]$. Then $\delta(y^*z)=0$. Let $E_m$ be the set of all pairs $(y,c)$, where $y\in S_m(X)$ and $c$ is a function from the set of the monotone maps $[n-1]\to[m]$ to $\pi$ with

$$
\delta c=y^*z.
$$

With $\theta^*(y,c)=(\theta^*(y),c\circ(\theta\circ-))$ these sets form a simplicial set $E$, and $q(y,c)=y$ is a simplicial map $q\colon E\to\operatorname{Sing}X$. For every $y$ there is a $c$ with $(y,c)\in E_m$, by the last assertion of {prf:ref}`lem-compatible-means` with $r=n$. Two such functions differ by an element of the group $A_m$ of {prf:ref}`lem-compatible-means` with $r=n-1$. So $A_m$ acts on $E_m$ by $a(y,c)=(y,c+a)$, and its orbits are the fibres of $q$, on which it acts freely.

*Extension of maps.* Let $m\ge1$, let $L$ be $\partial\Delta[m]$ or a horn in $\Delta[m]$, let $s\colon L\to E$ be a simplicial map, and let $y\colon\Delta[m]\to\operatorname{Sing}X$ be an extension of $q\circ s$. The map $s$ is given by $q\circ s$ and a function $c_L$ on the set $L_{n-1}$ with $\delta c_L=y^*z$ on $L_n$. Choose $c'$ with $(y,c')\in E_m$. Then $c_L-c'|_L$ is a cocycle on $L$. If it is a coboundary $\delta b$, we extend $b$ to a function on $\Delta[m]_{n-2}$. Then $(y,c'+\delta b)$ is an extension of $s$ to $\Delta[m]$. By {prf:ref}`prop-singular-simplicial-set`(5) the group $H^{n-1}(L;\pi)$ is isomorphic to $H^{n-1}(|L|;\pi)$. It is zero if $L$ is a horn, because $n-1\ge1$ and $|L|$ is contractible. It is also zero if $L=\partial\Delta[m]$ with $m\ne n$, because $|L|$ is homeomorphic to $S^{m-1}$ ({prf:ref}`prop-homology-spheres` and {prf:ref}`prop-singular-universal-coefficients`). So $s$ has an extension that is mapped to $y$ in these cases.

Since $\operatorname{Sing}X$ is a Kan complex, it follows that $E$ is a Kan complex. We claim that for $1\le m\le n+1$ every simplicial map $s\colon\partial\Delta[m]\to E$ has an extension to $\Delta[m]$. By the preceding paragraph it is enough to find an extension $y$ of $q\circ s$ and to treat the obstruction for $m=n$. If $m\le n$, there is an extension $y$ of $q\circ s$, since $X$ is $(n-1)$-connected. For $m<n$ this proves the claim. Let $m=n$. All monotone maps $[n-1]\to[n]$ belong to $\partial\Delta[n]$, and the identity map is the only $n$-simplex of $\Delta[n]$ that does not. So $(y,c_L)$ is an extension of $s$ if and only if the element $a=\sum_{i=0}^n(-1)^ic_L(\delta_i)-z(y)$ of $\pi$ is zero. We change $y$ to achieve this. Let $D$ be the union of two copies of $\Delta^n$ with the same boundary, and let $j$ and $j'$ be the inclusions of the two copies. Then $D$ is homeomorphic to $S^n$, and the class of the cycle $j'-j$ generates $H_n(D;\mathbb{Z})$. By the Hurewicz theorem ({prf:ref}`thm-hurewicz`) there is a continuous map $f\colon D\to X$ such that the cycle $f\circ j'-f\circ j$ has the class $a$. Since $\Delta^n$ is contractible and $X$ is path-connected, $f\circ j$ is homotopic to $y$. By {prf:ref}`thm-cw-homotopy-extension` we can change $f$ by a homotopy such that $f\circ j=y$. Then the simplex $y'=f\circ j'$ agrees with $y$ on the boundary of $\Delta^n$, and $z(y')=z(y)+a$. So $(y',c_L)$ is an extension of $s$. Let $m=n+1$. The faces of $s$ are pairs $(y_i,c_i)$ with $0\le i\le n+1$, and $z(y_i)=\sum_{j=0}^n(-1)^jc_i(\delta_j)$ by the definition of $E$. Hence

$$
z\Bigl(\sum_{i=0}^{n+1}(-1)^iy_i\Bigr)=\sum_{i=0}^{n+1}\sum_{j=0}^n(-1)^{i+j}c_L(\delta_i\circ\delta_j)=0,
$$

because every injective map $[n-1]\to[n+1]$ occurs twice with opposite signs. So the cycle $\sum_i(-1)^iy_i$ is a boundary. The simplices $y_i$ form a continuous map from the boundary of $\Delta^{n+1}$ to $X$, and this cycle is the image of the cycle $\sum_i(-1)^i\delta_i$, whose class generates the $n$-th homology group of the boundary. By the Hurewicz theorem this map has a continuous extension $y$ to $\Delta^{n+1}$. This proves the claim.

*The space $X'$.* Let $X'=|E|$, let $p\colon X'\to X$ be the continuous map that corresponds to $q$, and let $\eta=\eta_E\colon E\to\operatorname{Sing}X'$. Then $q=\operatorname{Sing}(p)\circ\eta$. We show that $X'$ is $n$-connected. Let $1\le m\le n+1$. A continuous map from the boundary of $\Delta^m$ to $X'$ is a simplicial map $t\colon\partial\Delta[m]\to\operatorname{Sing}X'$. By {prf:ref}`prop-singular-simplicial-set`(3) $\eta$ has a homotopy inverse $\rho\colon\operatorname{Sing}X'\to E$. By the claim $\rho\circ t$ has an extension $u\colon\Delta[m]\to E$. The map $\eta\circ u$ is an extension of $\eta\circ\rho\circ t$, and $\eta\circ\rho\circ t$ is homotopic to $t$. By {prf:ref}`prop-singular-simplicial-set`(4) the map $t$ has an extension to $\Delta[m]$, too. So $X'$ is $n$-connected by {prf:ref}`prop-extension-over-discs`(1).

*The maps $B^m$.* Let $\mu_m$ be the means of {prf:ref}`lem-compatible-means` for $r=n-1$. For $F\in\ell^\infty(E_m)$ and $y\in S_m(X)$ let

$$
(AF)(y)=\mu_m\bigl(a\mapsto F(y,c+a)\bigr),
$$

where $(y,c)\in E_m$. This does not depend on the choice of $c$, because $\mu_m$ is invariant under translations. Clearly $\|AF\|\le\|F\|$, and $A(\varphi\circ q)=\varphi$ for $\varphi\in\ell^\infty(S_m(X))$. For $F\in\ell^\infty(E_{m-1})$ and $0\le i\le m$ {prf:ref}`lem-compatible-means`(2) with $\theta=\delta_i$ gives

$$
\begin{aligned}
(AF)(d_iy)&=\mu_{m-1}\bigl(a\mapsto F(d_iy,\delta_i^*(c)+a)\bigr)\\
&=\mu_m\bigl(a\mapsto F(d_i(y,c+a))\bigr)=A(F\circ d_i)(y).
\end{aligned}
$$

So the maps $A$ commute with the differentials of the bounded functions on $E$ and on $\operatorname{Sing}X$. Let $B^m(\varphi)=A(\varphi\circ\eta)$ for $\varphi\in C_b^m(X')$. Since $\eta$ commutes with the faces, $B$ commutes with the differentials. Finally $B^m(p^*\varphi)=A(\varphi\circ\operatorname{Sing}(p)\circ\eta)=A(\varphi\circ q)=\varphi$.
:::

:::{prf:theorem} Bounded cochains of simply connected spaces
:label: thm-bounded-cochains-simply-connected

Let $X$ be a simply connected space, and let $\varepsilon\colon\mathbb{R}\to C_b^0(X)$ be the map that sends a number to the constant function with this value. There are linear maps $k^0\colon C_b^0(X)\to\mathbb{R}$ and $k^m\colon C_b^m(X)\to C_b^{m-1}(X)$ for $m\ge1$ with $\|k^m\|\le1$ for all $m\ge0$ and

$$
\begin{aligned}
&k^0\circ\varepsilon=\mathrm{id},\qquad k^1\circ\delta^0+\varepsilon\circ k^0=\mathrm{id},\\
&k^{m+1}\circ\delta^m+\delta^{m-1}\circ k^m=\mathrm{id}\quad(m\ge1).
\end{aligned}
$$

In particular $H_b^m(X)=0$ for every $m\ge1$.
:::

:::{prf:proof}
*Highly connected spaces.* Let $N\ge1$, let $Y$ be an $N$-connected space, and let $v\in Y$. We construct maps $T_m\colon S_m(Y)\to S_{m+1}(Y)$ for $0\le m\le N$ with $d_0(T_m\sigma)=\sigma$ for all $\sigma$, with $d_1(T_0\sigma)=v$, and with $d_{i+1}(T_m\sigma)=T_{m-1}(d_i\sigma)$ for $m\ge1$ and $0\le i\le m$. If $T_{m-1}$ is constructed, the simplices $\sigma,T_{m-1}(d_0\sigma),\dots,T_{m-1}(d_m\sigma)$ agree on their common faces. So they form a continuous map from the boundary of $\Delta^{m+1}$ to $Y$. This boundary is homeomorphic to $S^m$, and $m\le N$. Hence the map has an extension $T_m\sigma$ to $\Delta^{m+1}$. The start of the induction, for $m=0$, is a path from $v$ to $\sigma$. Let $\kappa^0(\varphi)=\varphi(v)$ and $\kappa^m(\varphi)=\varphi\circ T_{m-1}$ for $1\le m\le N+1$. These maps have norm at most $1$. For $1\le m\le N$ and $\varphi\in C_b^m(Y)$ we have

$$
\begin{aligned}
\kappa^{m+1}(\delta\varphi)(\sigma)&=(\delta\varphi)(T_m\sigma)=\varphi(\sigma)-\sum_{i=0}^m(-1)^i\varphi(T_{m-1}(d_i\sigma))\\
&=\varphi(\sigma)-\delta(\kappa^m\varphi)(\sigma),
\end{aligned}
$$

and $\kappa^1(\delta\varphi)(\sigma)=\varphi(\sigma)-\varphi(v)$ for $\varphi\in C_b^0(Y)$.

*The maps $k_N^m$.* Let $N\ge1$. By {prf:ref}`lem-bounded-cochains-tower` there are spaces $X=X_1,X_2,\dots,X_N$ such that $X_n$ is $n$-connected, with continuous maps $X_n\to X_{n-1}$ and maps of the bounded cochains. By composition we obtain a continuous map $p\colon X_N\to X$ and linear maps $B^m\colon C_b^m(X_N)\to C_b^m(X)$ of norm at most $1$ that commute with the differentials and satisfy $B^m\circ p^*=\mathrm{id}$. In particular $B^0$ maps constant functions to the same constants. For $Y=X_N$ let $k_N^0=\kappa^0\circ p^*$ and $k_N^m=B^{m-1}\circ\kappa^m\circ p^*$ for $1\le m\le N+1$. These maps have norm at most $1$, and the equations of the theorem hold for them up to the degree $m=N$, because

$$
k_N^{m+1}\circ\delta+\delta\circ k_N^m=B^m\circ(\kappa^{m+1}\circ\delta+\delta\circ\kappa^m)\circ p^*=B^m\circ p^*=\mathrm{id},
$$

and similarly for $m=0$.

*The limit.* Let $\lambda$ be a mean on the set of the positive integers that vanishes on all functions with finite support. Such a mean is a cluster point of the sequence of the evaluations at $N$, which exists by {prf:ref}`prop-means`(3). For $m\ge1$ let $k^m(\varphi)(\sigma)=\lambda(N\mapsto k_N^m(\varphi)(\sigma))$, where the terms with $N<m$ are replaced by zero, and let $k^0(\varphi)=\lambda(N\mapsto k_N^0(\varphi))$. These maps are linear with norm at most $1$. The coboundary of a cochain at a simplex is a finite sum of its values. So $\lambda$ commutes with $\delta$, and the equations for $k_N^m$, which hold for all large $N$, give the equations for $k^m$. If $\varphi$ is a cocycle of degree $m\ge1$, then $\varphi=\delta(k^m\varphi)$.
:::

## The fundamental group

Let $X$ be a path-connected space with a simply connected covering space. The next definition gives a chain map from the singular chains of $X$ to the chains of its fundamental group. It depends on choices, but only up to bounded chain homotopies.

:::{prf:definition} Classifying maps
:label: def-classifying-chain-map

Let $X$ be a path-connected space, and let $p\colon\tilde X\to X$ be a quotient covering map with a group $G$ and with a simply connected space $\tilde X$. So $G\cong\pi_1(X,x)$ for every $x\in X$. Let $D\subseteq\tilde X$ be a set that contains exactly one point of every orbit of $G$, and for $y\in\tilde X$ let $\gamma(y)$ be the element of $G$ with $y\in\gamma(y)D$. Then $\gamma(gy)=g\gamma(y)$ for $g\in G$. The *classifying chain map* is the chain map

$$
\begin{aligned}
c_X&\colon C_n(X)\to C_n(G;\mathbb{R}),\\
c_X(\sigma)&=\bigl[\gamma(y_0)^{-1}\gamma(y_1)\,|\,\cdots\,|\,\gamma(y_{n-1})^{-1}\gamma(y_n)\bigr],
\end{aligned}
$$

where $\tilde\sigma\colon\Delta^n\to\tilde X$ is a lift of $\sigma$ and $y_i=\tilde\sigma(e_i)$. It is induced by the $G$-chain map $\rho\colon C_n(\tilde X)\to S_n(G)$ with $\rho(\tilde\sigma)=(\gamma(y_0),\dots,\gamma(y_n))$.
:::

The definition does not depend on the choice of the lift $\tilde\sigma$, because the other lifts are $g\tilde\sigma$ with $g\in G$. The chain map $c_X$ maps simplices to elements of the basis of $C_n(G;\mathbb{R})$, so its norm is at most $1$. It extends to the completions and gives maps

$$
\begin{aligned}
&H_n(X)\to H_n(G;\mathbb{R}),\qquad H_n^{\ell^1}(X)\to H_n^{\ell^1}(G;\mathbb{R}),\\
&c_X^*\colon H_b^n(G;\mathbb{R})\to H_b^n(X)
\end{aligned}
$$

that do not increase the seminorms, with $c_X^*(f)=f\circ c_X$ for $f\in C_b^n(G;\mathbb{R})$. We call them the *classifying maps*.

:::{prf:proposition} Naturality of the classifying maps
:label: prop-classifying-map-natural

Let $p\colon\tilde X\to X$ and $p'\colon\tilde Y\to Y$ be as in {prf:ref}`def-classifying-chain-map`, with the groups $G$ and $H$. Let $f\colon X\to Y$ be a continuous map and $\tilde f\colon\tilde X\to\tilde Y$ a continuous map with $p'\circ\tilde f=f\circ p$. There is exactly one homomorphism $\alpha\colon G\to H$ with $\tilde f(gy)=\alpha(g)\tilde f(y)$ for all $g\in G$ and $y\in\tilde X$. For all choices in the definition the chain maps $c_Y\circ f_*$ and $\alpha_*\circ c_X$ from $C(X)$ to $C(H;\mathbb{R})$ are homotopic by a chain homotopy that is bounded in every degree. In particular, the classifying maps on $H_n(X)$, $H_n^{\ell^1}(X)$, and $H_b^n(G;\mathbb{R})$ do not depend on the choice of $D$.
:::

:::{prf:proof}
Let $g\in G$ and $y\in\tilde X$. The points $\tilde f(gy)$ and $\tilde f(y)$ have the same image in $Y$. So there is exactly one $h\in H$ with $\tilde f(gy)=h\tilde f(y)$. The maps $\tilde f\circ g$ and $h\circ\tilde f$ are lifts of $f\circ p$ through $p'$ that agree at $y$. Since $\tilde X$ is connected, they are equal. So $h$ does not depend on $y$, and $\alpha(g)=h$ defines a homomorphism.

Let $\gamma\colon\tilde X\to G$ and $\gamma'\colon\tilde Y\to H$ be the maps of the definition, and let $a=\alpha\circ\gamma$ and $b=\gamma'\circ\tilde f$. Both maps $\tilde X\to H$ satisfy $a(gy)=\alpha(g)a(y)$ and $b(gy)=\alpha(g)b(y)$. For a simplex $\tilde\sigma$ in $\tilde X$ with the vertices $y_0,\dots,y_n$ let

$$
P(\tilde\sigma)=\sum_{i=0}^n(-1)^i\bigl(a(y_0),\dots,a(y_i),b(y_i),\dots,b(y_n)\bigr)\in S_{n+1}(H).
$$

In $d(P(\tilde\sigma))+P(d(\tilde\sigma))$ all terms cancel except for $(b(y_0),\dots,b(y_n))-(a(y_0),\dots,a(y_n))$. Moreover $P(g\tilde\sigma)=\alpha(g)P(\tilde\sigma)$. So $P$ induces a chain homotopy $C_n(X)\to C_{n+1}(H;\mathbb{R})$ from $\alpha_*\circ c_X$ to $c_Y\circ f_*$ with the norm at most $n+1$. The last assertion is the case $\tilde f=\mathrm{id}$ with two sets $D$.
:::

Let $X$ be an arbitrary path-connected space. By {prf:ref}`prop-singular-simplicial-set` the space $X'=|\operatorname{Sing}X|$ is a path-connected CW complex, and $\varepsilon_X\colon X'\to X$ is a weak homotopy equivalence. A path-connected CW complex has a simply connected covering space, which is a quotient covering with the group $\pi_1(X',x')\cong\pi_1(X,x)$. By {prf:ref}`prop-bounded-cohomology-weak-equivalence` we can compose the classifying maps of $X'$ with the maps that are induced by $\varepsilon_X$ or with their inverses, and we obtain classifying maps between $X$ and its fundamental group in general. If $X$ itself has a covering space as in {prf:ref}`def-classifying-chain-map`, they agree with the classifying maps defined there: by {prf:ref}`thm-lifting-criterion` the map $\varepsilon_X$ has a lift to the simply connected covering spaces, and {prf:ref}`prop-classifying-map-natural` applies to it.

:::{prf:theorem} Gromov's theorem on bounded cohomology
:label: thm-gromov-bounded-cohomology

Let $X$ be a path-connected space and $G=\pi_1(X,x)$ with $x\in X$. The classifying map

$$
H_b^n(G;\mathbb{R})\to H_b^n(X)
$$

is an isometric isomorphism for every $n\ge0$.
:::

:::{prf:proof}
By {prf:ref}`prop-bounded-cohomology-weak-equivalence` and the definition of the classifying map we can replace $X$ by $|\operatorname{Sing}X|$. So let $X$ be a CW complex. It is path-connected, locally path-connected, and semilocally simply connected. Hence it has a simply connected covering space $\tilde X$, and the covering map is a quotient covering map with the group $G$ by {prf:ref}`thm-deck-transformation-group`(4) and {prf:ref}`prop-deck-transformations`(3).

The space $E^n=C_b^n(\tilde X)=\ell^\infty(S_n(\tilde X))$ is a normed $G$-module with the action $(g\varphi)(\sigma)=\varphi(g^{-1}\sigma)$. By the proof of {prf:ref}`prop-singular-chains-covering` the group $G$ acts freely on $S_n(\tilde X)$, and the orbits correspond to the elements of $S_n(X)$. This has two consequences. First, $\varphi\mapsto\varphi\circ p$ is an isometric isomorphism from the complex $C_b^\bullet(X)$ onto the complex $(E^\bullet)^G$. Secondly, the $G$-set $S_n(\tilde X)$ is isomorphic to $G\times S_n(X)$, where $G$ acts by left multiplication on the first factor. So $E^n$ is relatively injective by {prf:ref}`prop-relatively-injective-examples`(1). By {prf:ref}`thm-bounded-cochains-simply-connected` the complex $E^\bullet$ with the augmentation $\varepsilon$ is a strong resolution of the trivial $G$-module $\mathbb{R}$.

So $E^\bullet$ and $F^\bullet=\ell^\infty(G^{\bullet+1},\mathbb{R})$ are strong resolutions of $\mathbb{R}$ by relatively injective modules. By {prf:ref}`thm-bounded-comparison-resolutions`(1) all $G$-chain maps $F\to E$ that extend the identity map of $\mathbb{R}$ induce the same map $H^n((F^\bullet)^G)\to H^n((E^\bullet)^G)$. It is an isomorphism, and its inverse is induced by every such $G$-chain map $E\to F$. One map $F\to E$ is the composition with the map $\rho$ of {prf:ref}`def-classifying-chain-map`. With the identifications above and in {prf:ref}`prop-homogeneous-bounded-cochains` it induces the classifying map, which does not increase the seminorm. By {prf:ref}`thm-bounded-comparison-resolutions`(3) there is a $G$-chain map $E\to F$ of norm at most $1$ in every degree. So the inverse of the classifying map does not increase the seminorm either, and the classifying map is isometric.
:::

:::{prf:corollary} Gromov's mapping theorem
:label: cor-gromov-mapping-theorem

Let $f\colon X\to Y$ be a continuous map of path-connected spaces such that the homomorphism $f_*\colon\pi_1(X,x)\to\pi_1(Y,f(x))$ is surjective and its kernel is amenable. Then $f^*\colon H_b^n(Y)\to H_b^n(X)$ is an isometric isomorphism for every $n\ge0$. This applies in particular if $f_*$ is an isomorphism.
:::

:::{prf:proof}
The maps $\varepsilon_X$ and $\varepsilon_Y$ satisfy $f\circ\varepsilon_X=\varepsilon_Y\circ|\operatorname{Sing}f|$. So by {prf:ref}`prop-bounded-cohomology-weak-equivalence` we can assume that $X$ and $Y$ are CW complexes. Let $\tilde X$ and $\tilde Y$ be their simply connected covering spaces. By {prf:ref}`thm-lifting-criterion` there is a map $\tilde f\colon\tilde X\to\tilde Y$ over $f$. Let $\alpha\colon G\to H$ be the homomorphism of {prf:ref}`prop-classifying-map-natural`. Under the isomorphisms $\pi_1(X,x)\cong G$ and $\pi_1(Y,f(x))\cong H$ that belong to points $e$ and $\tilde f(e)$ it corresponds to $f_*$, because $\tilde f$ maps the lift of a loop with the initial point $e$ to the lift of its image with the initial point $\tilde f(e)$. By {prf:ref}`prop-classifying-map-natural` the diagram of the maps $f^*$, $\alpha^*$, and the classifying maps commutes. By {prf:ref}`cor-amenable-kernel-bounded-cohomology` $\alpha^*\colon H_b^n(H;\mathbb{R})\to H_b^n(G;\mathbb{R})$ is an isometric isomorphism, and so are the classifying maps by {prf:ref}`thm-gromov-bounded-cohomology`.
:::

:::{prf:theorem} $\ell^1$-homology and the $\ell^1$-seminorm
:label: thm-l1-homology-spaces

Let $X$ be a path-connected space and $G=\pi_1(X,x)$ with $x\in X$, and let $n\ge0$.

1. The classifying map $H_n^{\ell^1}(X)\to H_n^{\ell^1}(G;\mathbb{R})$ is an isometric isomorphism, and the classifying map $H_n(X)\to H_n(G;\mathbb{R})$ is isometric.
1. Let $f\colon X\to Y$ be a continuous map of path-connected spaces such that $f_*\colon\pi_1(X,x)\to\pi_1(Y,f(x))$ is surjective with an amenable kernel. Then $f_*\colon H_n^{\ell^1}(X)\to H_n^{\ell^1}(Y)$ is an isometric isomorphism, and $\|f_*(\alpha)\|=\|\alpha\|$ for every $\alpha\in H_n(X)$.
1. We have $H_1^{\ell^1}(X)=0$, and the seminorm on $H_b^2(X)$ is a norm.

:::

:::{prf:proof}
By {prf:ref}`prop-bounded-cohomology-weak-equivalence` we can assume that $X$ is a CW complex. The dual map of the classifying chain map $c_X\colon C(X)\to C(G;\mathbb{R})$ is the map $f\mapsto f\circ c_X$ on the bounded cochains ({prf:ref}`prop-duality-bounded-cohomology-spaces`(2) and {prf:ref}`prop-l1-chains-dual`). By {prf:ref}`thm-gromov-bounded-cohomology` it induces isometric isomorphisms on bounded cohomology in all degrees. The same is true for the extension of $c_X$ to the completions. So (1) follows from {prf:ref}`thm-translation-principle`. Part (2) follows in the same way from {prf:ref}`cor-gromov-mapping-theorem`, applied to the chain map $f_*\colon C(X)\to C(Y)$ and its extension to the completions. Part (3) follows from (1), {prf:ref}`thm-gromov-bounded-cohomology`, and {prf:ref}`thm-l1-homology-degree-one`.
:::

So the $\ell^1$-seminorm of a class $\alpha\in H_n(X)$ is zero if the classifying map sends $\alpha$ to zero, for instance if $n\ge1$ and $X$ is simply connected.

:::{prf:corollary} Amenable fundamental groups
:label: cor-amenable-fundamental-group

Let $X$ be a path-connected space whose fundamental group is amenable, and let $n\ge1$. Then $H_b^n(X)=0$, $H_n^{\ell^1}(X)=0$, and the $\ell^1$-seminorm on $H_n(X)$ is zero.
:::

:::{prf:proof}
By {prf:ref}`thm-gromov-bounded-cohomology` and {prf:ref}`thm-bounded-cohomology-amenable` we have $H_b^n(X)=0$ for all $n\ge1$. So $H_n^{\ell^1}(X)=0$ for all $n\ge1$ by {prf:ref}`cor-duality-vanishing`(2), and the seminorm on $H_n(X)$ is zero by {prf:ref}`prop-duality-bounded-cohomology-spaces`(3).
:::

:::{prf:example} Spheres and the figure eight
:label: ex-bounded-cohomology-figure-eight

1. Let $d\ge1$. The fundamental group of $S^d$ is abelian, so $H_b^d(S^d)=0$, although $H^d(S^d)\cong\mathbb{R}$. The comparison map $H_b^d(S^d)\to H^d(S^d)$ is not surjective.
1. Let $X=S^1\vee S^1$ be the union of two circles with one common point. Its fundamental group is a free group of rank $2$. By {prf:ref}`thm-gromov-bounded-cohomology` and {prf:ref}`cor-groups-onto-free-groups` the space $H_b^2(X)$ has infinite dimension. But $H^2(X)=0$ by the Mayer–Vietoris sequence for the sets $A$ and $B$ in (3). The comparison map $H_b^2(X)\to H^2(X)$ is not injective.
1. Excision fails for bounded cohomology. Let $A$ and $B$ be the complements in $X$ of a point on the second and on the first circle, where these points are not the common point. They are open and cover $X$. Both are homotopy equivalent to $S^1$, and $A\cap B$ is contractible. So the bounded cohomology of $A$, $B$, and $A\cap B$ is zero in all positive degrees. By {prf:ref}`prop-bounded-cohomology-pair` we have $H_b^2(X,A)\cong H_b^2(X)$ and $H_b^2(B,A\cap B)=0$. So the inclusion $(B,A\cap B)\to(X,A)$ does not induce an isomorphism in degree $2$.

:::

% history

Gromov introduced the $\ell^1$-seminorm on the homology of spaces and the bounded cohomology of spaces in his paper of 1982. He used them to give lower bounds for the volumes of Riemannian manifolds (Sections 0.2 and 1.1 of {cite}`Gromov1982`). The paper mentions a theorem of Trauber on the vanishing of the bounded cohomology of amenable groups, and it contains the mapping theorem, with {prf:ref}`thm-gromov-bounded-cohomology` and, for closed oriented manifolds with an amenable fundamental group, the vanishing of the seminorm of the fundamental class as corollaries (Section 3.1, p. 40 of {cite}`Gromov1982`). Gromov's proof uses a class of simplicial objects that he called multicomplexes. Frigerio and Moraschini gave a detailed account of this approach {cite:p}`FrigerioMoraschini2023`.

Ivanov proved these theorems with methods of homological algebra in a paper of 1985, whose English translation appeared in 1987, for spaces that are homotopy equivalent to countable CW complexes. The main step is the contracting homotopy of {prf:ref}`thm-bounded-cochains-simply-connected`. It is constructed with a tower of principal bundles whose fibres are abelian topological groups, and with averages over these groups (Sections 2 and 4 of {cite}`Ivanov1987`). He later removed the assumption on the space. One proof uses classifying spaces of topological groups and the invariance under weak homotopy equivalences {cite:p}`Ivanov2017`. Another one uses simplicial sets and Postnikov systems {cite:p}`Ivanov2020`. We know no published version of these two preprints.

Matsumoto and Morita studied the relation of bounded cohomology to the homology of the $\ell^1$-chains in 1985, and part (3) of {prf:ref}`thm-l1-homology-spaces` is due to them (Corollary 2.7 of {cite}`MatsumotoMorita1985`). The first proof that the $\ell^1$-homology of a space depends only on its fundamental group is due to Bouarich (Section 6.4 of {cite}`Frigerio2017`). Löh gave another one in 2008, for countable CW complexes, by the duality argument that is used here (Section 5 of {cite}`Loeh2008`).

Eilenberg and Zilber introduced simplicial sets in 1950 under the name of complete semi-simplicial complexes {cite:p}`EilenbergZilber1950`. The facts in {prf:ref}`prop-singular-simplicial-set` are taken from the book of Goerss and Jardine {cite:p}`GoerssJardine2009`.

The page follows Chapter 5 of the book of Frigerio {cite:p}`Frigerio2017` and the papers of Ivanov. The proof of {prf:ref}`thm-bounded-cochains-simply-connected` given here has the same outline as Ivanov's first one. The principal bundles are replaced by the simplicial sets of cochains in {prf:ref}`lem-bounded-cochains-tower`, which are explicit, and the compatible means are obtained from the group of the permutations of the natural numbers that move finitely many elements. So the proof applies to all spaces. {prf:ref}`prop-singular-chains-covering` and the existence of simply connected covering spaces are used as in the book of Hatcher {cite:p}`Hatcher2002`.

% formalisation-note

Simplicial sets, Kan complexes, singular simplicial sets, and geometric realisations are defined in Mathlib, in the folder `AlgebraicTopology/SimplicialSet` and in the file `AlgebraicTopology/SingularSet.lean`. Tau Ceti proves that singular simplicial sets are Kan complexes, compares simplicial sets with their realisations, and defines the $\ell^1$-seminorm on the homology of a simplicial set, in the file `AlgebraicTopology/SimplicialSet/Homology/L1Norm.lean`. Bounded cohomology and $\ell^1$-homology of spaces are not formalised in Mathlib or in Tau Ceti.
