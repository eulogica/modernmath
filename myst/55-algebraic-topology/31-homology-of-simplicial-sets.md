(sec-homology-of-simplicial-sets)=
# Homology of simplicial sets

The homology of a simplicial set is computed from its simplices and their faces, without any topology. It agrees with the singular homology of the geometric realisation, and the degenerate simplices can be left out of the computation.

For example, let $X$ be the simplicial set that arises from $\Delta[1]$ if the two vertices are identified. Its realisation is a circle. The nondegenerate simplices of $X$ are a vertex $v$ and an edge $e$ with $d_0e=v=d_1e$. So the homology of $X$ with integral coefficients is the homology of the complex $\mathbb Ze\xrightarrow{0}\mathbb Zv$. It is $\mathbb Z$ in the degrees $0$ and $1$, and it is zero in all other degrees.

This page contains the following statements.

* {prf:ref}`def-simplicial-set-homology` introduces homology and cohomology of simplicial sets and of pairs of simplicial sets.
* {prf:ref}`prop-simplicial-set-homology-properties` describes the degree $0$, disjoint unions, the exact sequences of pairs, and unions of two simplicial subsets.
* {prf:ref}`thm-simplicial-set-homology-homotopy` states homotopy invariance.
* {prf:ref}`thm-nondegenerate-chains` computes the homology by the nondegenerate simplices, and {prf:ref}`cor-homology-simplex-boundary` applies this to the boundary of a standard simplex.
* {prf:ref}`thm-homology-of-realisation` compares the homology of a simplicial set with the singular homology of its realisation, and {prf:ref}`cor-homology-singular-realisation` compares a space with the realisation of its singular simplicial set.
* {prf:ref}`thm-homology-theory-uniqueness` states that an ordinary homology theory is determined on CW complexes by its coefficient module.

Let $k$ be a commutative ring and $M$ a $k$-module. For a set $S$ let $M[S]$ be the module of the finite formal sums of elements of $S$ with coefficients in $M$, and let $M^S$ be the module of all functions $S\to M$. The faces of simplices are denoted by $d_i$, and differentials by $\partial$. A *pair of simplicial sets* $(X,A)$ is a simplicial set $X$ with a simplicial subset $A$, and a *map of pairs* $(X,A)\to(Y,B)$ is a simplicial map $X\to Y$ that maps $A$ to $B$. We regard $|A|$ as a subcomplex of $|X|$ by {prf:ref}`cor-realisation-subcomplexes`.

## Chains and cochains

:::{prf:definition} Homology and cohomology of simplicial sets
:label: def-simplicial-set-homology

Let $X$ be a simplicial set.

1. The *chain complex* $C(X;M)$ of $X$ with coefficients in $M$ is the alternating face map complex of the simplicial module $[n]\mapsto M[X_n]$. So $C_n(X;M)=M[X_n]$ and $\partial(mx)=\sum_{i=0}^n(-1)^im\,d_ix$ for $m\in M$ and $x\in X_n$ with $n\geq1$. The *homology* of $X$ is $H_n(X;M)=H_n(C(X;M))$.
1. The *cochain complex* $C^\bullet(X;M)$ consists of the modules $C^n(X;M)=M^{X_n}$ with the differentials $(\delta\varphi)(y)=\sum_{i=0}^{n+1}(-1)^i\varphi(d_iy)$ for $\varphi\in M^{X_n}$ and $y\in X_{n+1}$. The *cohomology* of $X$ is $H^n(X;M)=H^n(C^\bullet(X;M))$.
1. Let $(X,A)$ be a pair of simplicial sets. Then $H_n(X,A;M)$ is the homology of the quotient complex $C(X,A;M)=C(X;M)/C(A;M)$, and $H^n(X,A;M)$ is the cohomology of the subcomplex $C^\bullet(X,A;M)$ of the cochains that vanish on $A$.

Maps of pairs induce homomorphisms of all these modules, covariant for homology and contravariant for cohomology. If $T$ is a topological space, then $C(\operatorname{Sing}T;M)$ is the complex $C(T;M)$ of the singular chains of $T$. So the homology and cohomology of $\operatorname{Sing}T$ are the singular homology and cohomology of $T$, and the same is true for pairs of spaces.
:::

:::{prf:proposition} Properties of the homology of simplicial sets
:label: prop-simplicial-set-homology-properties

Let $X$ be a simplicial set.

1. Let $\pi_0(X)$ be the set of the connected components of $X$. The map $X_0\to\pi_0(X)$ induces isomorphisms $H_0(X;M)\cong M[\pi_0(X)]$ and $M^{\pi_0(X)}\cong H^0(X;M)$.
1. If $X$ is the disjoint union of simplicial subsets $X_i$ with $i\in I$, then the inclusions induce isomorphisms $\bigoplus_iH_n(X_i;M)\to H_n(X;M)$ and $H^n(X;M)\to\prod_iH^n(X_i;M)$ for all $n$.
1. For a pair of simplicial sets $(X,A)$ there are exact sequences

   $$
   \begin{aligned}
   \cdots&\to H_n(A;M)\to H_n(X;M)\to H_n(X,A;M)\xrightarrow{\partial}H_{n-1}(A;M)\to\cdots,\\
   \cdots&\to H^n(X,A;M)\to H^n(X;M)\to H^n(A;M)\to H^{n+1}(X,A;M)\to\cdots,
   \end{aligned}
   $$

   which are natural for maps of pairs.
1. Let $A$ and $B$ be simplicial subsets of $X$ with $X=A\cup B$. The inclusion induces isomorphisms $H_n(B,A\cap B;M)\to H_n(X,A;M)$ and $H^n(X,A;M)\to H^n(B,A\cap B;M)$ for all $n$, and there is an exact sequence

   $$
   \begin{aligned}
   \cdots&\to H_n(A\cap B;M)\to H_n(A;M)\oplus H_n(B;M)\to H_n(X;M)\\
   &\to H_{n-1}(A\cap B;M)\to\cdots.
   \end{aligned}
   $$

:::

:::{prf:proof}
(1) Two vertices belong to the same component if and only if they are joined by a finite sequence of edges, each of which may be passed in either direction. The kernel of $M[X_0]\to M[\pi_0(X)]$ is generated by the elements $mx-my$ with $m\in M$ and with vertices $x,y$ in the same component. So it is generated by the elements $m\,d_0e-m\,d_1e=\partial(me)$ with $e\in X_1$. A cochain $\varphi\in M^{X_0}$ is a cocycle if and only if $\varphi(d_0e)=\varphi(d_1e)$ for all $e\in X_1$, that is, if and only if it is constant on every component.

(2) The complex $C(X;M)$ is the direct sum of the complexes $C(X_i;M)$, and $C^\bullet(X;M)$ is the product of the complexes $C^\bullet(X_i;M)$.

(3) The sequences $0\to C(A;M)\to C(X;M)\to C(X,A;M)\to0$ and $0\to C^\bullet(X,A;M)\to C^\bullet(X;M)\to C^\bullet(A;M)\to0$ are exact, since every function on $A_n$ is the restriction of a function on $X_n$. The claim follows from {prf:ref}`thm-long-exact-homology-sequence`.

(4) The simplices of $X$ outside $A$ are the simplices of $B$ outside $A\cap B$. So the inclusion induces isomorphisms $C(B,A\cap B;M)\to C(X,A;M)$ and $C^\bullet(X,A;M)\to C^\bullet(B,A\cap B;M)$. The exact sequence comes from the exact sequence of complexes

$$
0\to C(A\cap B;M)\to C(A;M)\oplus C(B;M)\to C(X;M)\to0
$$

with the maps $c\mapsto(c,-c)$ and $(a,b)\mapsto a+b$.
:::

:::{prf:theorem} Homotopy invariance for simplicial sets
:label: thm-simplicial-set-homology-homotopy

1. Let $f,g\colon X\to Y$ be simplicial maps such that there is a homotopy from $f$ to $g$. The chain maps $f_*,g_*\colon C(X;k)\to C(Y;k)$ are chain homotopic, and $f$ and $g$ induce the same homomorphisms on $H_n(-;M)$ and $H^n(-;M)$ for all $n$.
1. A homotopy equivalence $X\to Y$ of simplicial sets induces isomorphisms $H_n(X;M)\to H_n(Y;M)$ and $H^n(Y;M)\to H^n(X;M)$ for all $n$.
1. Let $\varepsilon\colon X\to S$ be an augmented simplicial set with an extra degeneracy. Then $\varepsilon$ induces isomorphisms $H_0(X;M)\cong M[S]$ and $M^S\cong H^0(X;M)$, and $H_n(X;M)=0=H^n(X;M)$ for $n\geq1$. In particular $H_0(\Delta[m];M)\cong M\cong H^0(\Delta[m];M)$, and all other homology and cohomology modules of $\Delta[m]$ are zero, for every $m\geq0$.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-combinatorial-homotopy-prism` there is a combinatorial homotopy from $f$ to $g$. Its maps $X_n\to Y_{n+1}$ extend to homomorphisms $k[X_n]\to k[Y_{n+1}]$, which form a combinatorial homotopy of simplicial modules. So $f_*$ and $g_*$ are chain homotopic by {prf:ref}`thm-simplicial-homotopy-chain-homotopy`. We have $C(X;M)=C(X;k)\otimes_kM$ and $C^\bullet(X;M)=\operatorname{Hom}_k(C(X;k),M)$. By {prf:ref}`prop-chain-homotopy` additive functors preserve chain homotopies, and chain homotopic maps induce the same homomorphisms.

(2) Let $f\colon X\to Y$ and $f'\colon Y\to X$ be simplicial maps such that each of the two composites is connected with the identity by homotopies. By (1) $f$ and $f'$ induce inverse homomorphisms.

(3) By {prf:ref}`thm-extra-degeneracy-homotopy`(1) the functors $T\mapsto M[T]$ and $T\mapsto M^T$, the second one with values in the opposite category of the category of $k$-modules, preserve extra degeneracies. So the first claim follows from {prf:ref}`prop-extra-degeneracy-contraction`. By {prf:ref}`prop-extra-degeneracy-nerve` it applies to $\Delta[m]$ and a one-point set $S$.
:::

:::{prf:theorem} Homology by nondegenerate simplices
:label: thm-nondegenerate-chains

Let $(X,A)$ be a pair of simplicial sets. For $n\geq0$ let $N_n(X,A;M)=M[S_n]$, where $S_n$ is the set of the nondegenerate $n$-simplices of $X$ outside $A$. For $n\geq1$ let

$$
\partial\colon N_n(X,A;M)\to N_{n-1}(X,A;M),\qquad mx\mapsto\sum_{i}(-1)^im\,d_ix,
$$

where the sum contains only the indices $i$ such that $d_ix$ is nondegenerate and does not belong to $A$.

1. $N(X,A;M)$ is a chain complex. The homomorphisms $C_n(X,A;M)\to N_n(X,A;M)$ that map $mx$ to $mx$ for every nondegenerate simplex $x$ outside $A$, and to zero for every other simplex $x$, form a chain map, and it induces isomorphisms on the homology. For $A=\varnothing$ it is a chain homotopy equivalence.
1. The cochains in $C^n(X,A;M)$ that vanish on all degenerate simplices form a subcomplex of $C^\bullet(X,A;M)$, and its inclusion induces isomorphisms on the cohomology.
1. If all nondegenerate $n$-simplices of $X$ belong to $A$, then $H_n(X,A;M)=0=H^n(X,A;M)$. In particular $H_n(X;M)=0=H^n(X;M)$ if $n\geq0$ and $X$ has dimension at most $n-1$.

:::

:::{prf:proof}
(1) First let $A=\varnothing$. By {prf:ref}`prop-split-simplicial-objects`(1) the nondegenerate simplices form a splitting of $X$. The functor $T\mapsto M[T]$ preserves finite coproducts, so by part (2) of that proposition the modules $M[S_m]$ form a splitting of the simplicial module $[n]\mapsto M[X_n]$. The projection onto the summand of the identity maps the nondegenerate $n$-simplices to themselves and the degenerate ones to zero. So the claim is {prf:ref}`prop-split-nondegenerate-complex`(1).

In general a simplex of $A$ is degenerate in $A$ if and only if it is degenerate in $X$. So $N(A;M)$ is a subcomplex of $N(X;M)$, and its quotient is $N(X,A;M)$. Now the claim follows from {prf:ref}`cor-quasi-isomorphism-two-of-three`.

(2) For $A=\varnothing$ we apply the functor $\operatorname{Hom}_k(-,M)$ to the chain homotopy equivalence $C(X;k)\to N(X;k)$. By {prf:ref}`prop-chain-homotopy` the result is a chain homotopy equivalence. Its image consists of the cochains that vanish on the degenerate simplices. In general the restriction of cochains from $X$ to $A$ gives an exact sequence for the cochains of both kinds, and the claim follows as in (1).

(3) By (1) and (2) the modules in question are the homology and cohomology in degree $n$ of complexes that are zero in degree $n$.
:::

:::{prf:corollary} Homology of the boundary of a simplex
:label: cor-homology-simplex-boundary

Let $n\geq0$.

1. We have $H_n(\Delta[n],\partial\Delta[n];M)\cong M$, where $m\in M$ corresponds to the class of the chain $m\,\mathrm{id}_{[n]}$, and $H_i(\Delta[n],\partial\Delta[n];M)=0$ for $i\neq n$.
1. If $n\geq2$, then $H_0(\partial\Delta[n];M)\cong M\cong H_{n-1}(\partial\Delta[n];M)$, and all other homology modules of $\partial\Delta[n]$ are zero. The element of $H_{n-1}(\partial\Delta[n];M)$ that corresponds to $m\in M$ is the class of $\sum_{i=0}^n(-1)^im\,\delta_i$. For $n=1$ we have $H_0(\partial\Delta[1];M)\cong M\oplus M$, and all other homology modules are zero.

:::

:::{prf:proof}
(1) The map $\mathrm{id}_{[n]}$ is the only nondegenerate simplex of $\Delta[n]$ outside $\partial\Delta[n]$. So the claim follows from {prf:ref}`thm-nondegenerate-chains`(1).

(2) By {prf:ref}`thm-simplicial-set-homology-homotopy`(3) and the exact sequence of the pair $(\Delta[n],\partial\Delta[n])$ in {prf:ref}`prop-simplicial-set-homology-properties`(3) the homomorphism $\partial\colon H_{i+1}(\Delta[n],\partial\Delta[n];M)\to H_i(\partial\Delta[n];M)$ is an isomorphism for $i\geq1$. For $n\geq2$ the map $H_0(\partial\Delta[n];M)\to H_0(\Delta[n];M)$ is an isomorphism, since $H_1(\Delta[n],\partial\Delta[n];M)=0=H_0(\Delta[n],\partial\Delta[n];M)$. The connecting homomorphism maps the class of $m\,\mathrm{id}_{[n]}$ to the class of $\partial(m\,\mathrm{id}_{[n]})=\sum_i(-1)^im\,\delta_i$. The simplicial set $\partial\Delta[1]$ is the disjoint union of two copies of $\Delta[0]$.
:::

## Comparison with the realisation

:::{prf:theorem} Homology of the realisation
:label: thm-homology-of-realisation

Let $(X,A)$ be a pair of simplicial sets. The map $\eta_X\colon X\to\operatorname{Sing}|X|$ that sends $x\in X_n$ to the singular simplex $t\mapsto[x,t]$ induces a chain homotopy equivalence $C(X;k)\to C(|X|;k)$ and isomorphisms

$$
H_n(X,A;M)\to H_n(|X|,|A|;M)\qquad\text{and}\qquad H^n(|X|,|A|;M)\to H^n(X,A;M)
$$

for all $n$. They are natural for maps of pairs, and they commute with the maps of the exact sequences of pairs.
:::

:::{prf:proof}
The map $\eta_X$ is natural in $X$ by {prf:ref}`thm-realisation-singular-adjunction`, so it maps $C(A;M)$ to $C(|A|;M)$ and induces a chain map $C(X,A;M)\to C(|X|,|A|;M)$. It commutes with the exact sequences of complexes that define the exact sequences of pairs, for simplicial sets in {prf:ref}`prop-simplicial-set-homology-properties`(3) and for spaces. We say that $(X,A)$ is *good* if this chain map is a quasi-isomorphism for $M=k$, and that $X$ is good if $(X,\varnothing)$ is good. By {prf:ref}`cor-quasi-isomorphism-two-of-three`, if two of $X$, $A$, and $(X,A)$ are good, then so is the third.

*Step 1. Standard simplices are good.* By {prf:ref}`prop-realisation-standard-simplex` the space $|\Delta[n]|$ is homeomorphic to $\Delta^n$, so it is contractible. By {prf:ref}`thm-simplicial-set-homology-homotopy`(3) and {prf:ref}`thm-homology-homotopy-invariance`(4) the homology of $\Delta[n]$ and of $|\Delta[n]|$ is $k$ in degree $0$, generated by the class of any vertex and of any point, and it is zero in all other degrees. The map $\eta$ sends a vertex to a point.

*Step 2. Every finite-dimensional simplicial set is good.* We use induction on $n$, where $X$ has dimension at most $n$. So $X=\operatorname{sk}_nX$ by {prf:ref}`prop-simplicial-skeletal-filtration`. For $n=-1$ the simplicial set is empty. Let $n\geq0$. By the induction hypothesis $\partial\Delta[n]$ is good, so $(\Delta[n],\partial\Delta[n])$ is good by Step 1. Let $A=\operatorname{sk}_{n-1}X$, which is good, and let $J$ be the set of the nondegenerate $n$-simplices of $X$. By {prf:ref}`thm-simplicial-skeletal-attachment` the maps $\Delta[n]\to X$ that belong to the simplices $y\in J$ give a bijection from the disjoint union over $J$ of the sets $\Delta[n]_m\setminus\partial\Delta[n]_m$ onto $X_m\setminus A_m$, for every $m$. So they give an isomorphism $\bigoplus_JC(\Delta[n],\partial\Delta[n];k)\to C(X,A;k)$. We obtain the commutative diagram

$$
\begin{array}{ccc}
\bigoplus_JH_m(\Delta[n],\partial\Delta[n];k)&\to&H_m(X,A;k)\\
\downarrow&&\downarrow\\
\bigoplus_JH_m(|\Delta[n]|,|\partial\Delta[n]|;k)&\to&H_m(|X|,|A|;k)
\end{array}
$$

in which the upper map and the left map are isomorphisms. By {prf:ref}`thm-realisation-cw-complex` the lower map is induced by the characteristic maps of the $n$-cells of $|X|$, and these are all the cells outside $|A|$. Singular homology is a homology theory by {prf:ref}`thm-singular-homology-axioms`. So the lower map is an isomorphism by {prf:ref}`prop-homology-theory-cells`. Hence $(X,A)$ is good, and so is $X$.

*Step 3. Every simplicial set is good.* Every chain of $X$ is a finite sum, so it is a chain of some skeleton $\operatorname{sk}_nX$. Hence $H_m(X;k)$ is the direct limit of the modules $H_m(\operatorname{sk}_nX;k)$. By {prf:ref}`thm-homology-theory-union` $H_m(|X|;k)$ is the direct limit of the modules $H_m(|\operatorname{sk}_nX|;k)$. So the claim follows from Step 2.

*Step 4. Conclusion.* The complexes $C(X;k)$ and $C(|X|;k)$ consist of free modules, and they are zero in negative degrees. By {prf:ref}`thm-quasi-isomorphism-projective` the quasi-isomorphism between them is a chain homotopy equivalence. By {prf:ref}`prop-chain-homotopy` the additive functors $-\otimes_kM$ and $\operatorname{Hom}_k(-,M)$ preserve chain homotopy equivalences. So $\eta_X$ induces isomorphisms on $H_n(-;M)$ and $H^n(-;M)$. The statement for pairs follows from the exact sequences of pairs and the five lemma, {prf:ref}`thm-diagram-lemmas`.
:::

:::{prf:corollary} A space and its singular simplicial set
:label: cor-homology-singular-realisation

Let $(T,S)$ be a pair of spaces. The map $\varepsilon_T\colon|\operatorname{Sing}T|\to T$, $[\sigma,t]\mapsto\sigma(t)$, induces isomorphisms

$$
H_n(|\operatorname{Sing}T|,|\operatorname{Sing}S|;M)\to H_n(T,S;M)
$$

and $H^n(T,S;M)\to H^n(|\operatorname{Sing}T|,|\operatorname{Sing}S|;M)$ for all $n$. So for every space there is a CW complex with isomorphic homology and cohomology modules.
:::

:::{prf:proof}
The map $\varepsilon_T$ is the counit of the adjunction of {prf:ref}`thm-realisation-singular-adjunction`. For $\sigma\in\operatorname{Sing}_nT$ and $t\in\Delta^n$ we have $\varepsilon_T(\eta_{\operatorname{Sing}T}(\sigma)(t))=\varepsilon_T([\sigma,t])=\sigma(t)$. So the composite of the chain maps

$$
C(T;M)=C(\operatorname{Sing}T;M)\xrightarrow{\eta}C(|\operatorname{Sing}T|;M)\xrightarrow{\varepsilon}C(T;M)
$$

is the identity, and the same is true for pairs and for cochains. By {prf:ref}`thm-homology-of-realisation` the first map induces isomorphisms, so the second does too. The space $|\operatorname{Sing}T|$ is a CW complex by {prf:ref}`thm-realisation-cw-complex`.
:::

:::{prf:theorem} Uniqueness of ordinary homology theories
:label: thm-homology-theory-uniqueness

Let $h$ be an ordinary homology theory with values in $k$-modules, and let $M=h_0(\mathrm{pt})$ be its coefficient module.

1. For every pair of simplicial sets $(X,A)$ there are isomorphisms $H_n(X,A;M)\cong h_n(|X|,|A|)$ for all $n\geq0$. They are natural for maps of pairs, and they commute with the connecting homomorphisms $\partial$ of the two theories.
1. There is a morphism from singular homology with coefficients in $M$ to $h$ that is the identity of $M$ on $H_0(\mathrm{pt};M)=M$. It gives isomorphisms $H_n(K,L;M)\cong h_n(K,L)$ for every CW complex $K$, every subcomplex $L$ of $K$, and all $n$.

:::

:::{prf:proof}
(1) We identify $|\Delta[n]|$ with $\Delta^n$ by {prf:ref}`prop-realisation-standard-simplex`. Let $G_n=h_n(\Delta^n,\partial\Delta^n)$. So $G_0=h_0(\mathrm{pt})=M$. For a simplicial set $X$ let $K=|X|$, with the skeleta $K_n=|\operatorname{sk}_nX|$ by {prf:ref}`thm-realisation-cw-complex` and {prf:ref}`cor-realisation-subcomplexes`, and let $D(X)=D(|X|,\varnothing)$ be the complex of {prf:ref}`thm-homology-theory-cellular`, so $D_n(X)=h_n(K_n,K_{n-1})$. Every simplex $x\in X_n$ gives a continuous map $\Phi_x\colon\Delta^n\to K_n$, $t\mapsto[x,t]$, that maps $\partial\Delta^n$ to $K_{n-1}$. Let

$$
x_*\colon G_n\to D_n(X)
$$

be the homomorphism that is induced by $\Phi_x$. If $x$ is degenerate, then $\Phi_x$ factors through some $\Delta^m$ with $m<n$ by {prf:ref}`prop-degeneracy-via-elementary-degeneracies`, so its image is contained in $K_{n-1}$, and $x_*$ factors through $h_n(K_{n-1},K_{n-1})$, which is zero by {prf:ref}`prop-homology-theory-triple`(2). By {prf:ref}`thm-homology-theory-cellular`(1) and {prf:ref}`thm-realisation-cw-complex` the module $D_n(X)$ is the direct sum of the images of the homomorphisms $x_*$ for the nondegenerate $n$-simplices $x$, and these $x_*$ are injective. If $f\colon X\to Y$ is a simplicial map, then $D(f)x_*=f(x)_*$.

*The differential.* Let $n\geq1$, and let $\iota=\mathrm{id}_{[n]}\in\Delta[n]_n$. The nondegenerate $(n-1)$-simplices of $\Delta[n]$ are the faces $d_i\iota=\delta_i$. So there are unique homomorphisms $\lambda_0,\dots,\lambda_n\colon G_n\to G_{n-1}$ with

$$
\partial_n(\iota_*g)=\sum_{i=0}^n(\delta_i)_*\lambda_i(g)\qquad(g\in G_n).
$$

For an $n$-simplex $x$ of a simplicial set $X$ we apply the simplicial map $\Delta[n]\to X$ that maps $\iota$ to $x$, and obtain

$$
\partial_n(x_*g)=\sum_{i=0}^n(d_ix)_*\lambda_i(g).
$$

*Every $\lambda_i$ is an isomorphism.* Let $\Lambda=|\Lambda_i[n]|\subseteq\partial\Delta^n$. By {prf:ref}`prop-realisation-unions-of-faces`(3) this space is contractible, and so is $\Delta^n$. So $\Lambda\to\Delta^n$ is a homotopy equivalence, and $h_m(\Delta^n,\Lambda)=0$ for all $m$. By the exact sequence of the triple $\Lambda\subseteq\partial\Delta^n\subseteq\Delta^n$ in {prf:ref}`prop-homology-theory-triple`(4) the homomorphism $\Delta\colon G_n\to h_{n-1}(\partial\Delta^n,\Lambda)$ is an isomorphism. The only cell of $\partial\Delta^n$ outside $\Lambda$ is the interior of the $i$-th facet. So $\delta_i$ induces an isomorphism $\delta_i'\colon G_{n-1}\to h_{n-1}(\partial\Delta^n,\Lambda)$ by {prf:ref}`prop-homology-theory-cells`. The $(n-2)$-skeleton of $\Delta^n$ is contained in $\Lambda$, and $D_{n-1}(\Delta[n])\to h_{n-1}(\partial\Delta^n,\Lambda)$ maps $\partial_n(\iota_*g)$ to $\Delta g$ and $(\delta_j)_*G_{n-1}$ to zero for $j\neq i$. Hence $\Delta g=\delta_i'\lambda_i(g)$, and $\lambda_i$ is an isomorphism.

*We have $\lambda_i=(-1)^i\lambda_0$.* We use induction on $n$. Let $n=1$. The image of $\partial_1(\iota_*g)\in h_0(\partial\Delta^1)$ in $h_0(\Delta^1)$ is zero. So its image in $h_0(\mathrm{pt})=M$ is zero, and this image is $\lambda_0(g)+\lambda_1(g)$. Let $n\geq2$. We have

$$
0=\partial_{n-1}\partial_n(\iota_*g)=\sum_{i=0}^n\sum_{j=0}^{n-1}(\delta_i\delta_j)_*\lambda_j\lambda_i(g).
$$

Let $1\leq b\leq n$. The simplex of $\Delta[n]$ whose image is $[n]\setminus\{0,b\}$ is $\delta_b\delta_0=\delta_0\delta_{b-1}$, and it occurs only for $(i,j)=(b,0)$ and $(i,j)=(0,b-1)$. So $\lambda_0\lambda_b(g)+\lambda_{b-1}\lambda_0(g)=0$. By the induction hypothesis $\lambda_{b-1}=(-1)^{b-1}\lambda_0$ on $G_{n-1}$. Hence $\lambda_0\lambda_b=(-1)^b\lambda_0\lambda_0$, and $\lambda_b=(-1)^b\lambda_0$, since $\lambda_0\colon G_{n-1}\to G_{n-2}$ is injective.

*Conclusion.* Let $\theta_n\colon G_n\to M$ be the composite of the $n$ isomorphisms $\lambda_0$, with $\theta_0=\mathrm{id}$. So $\theta_{n-1}\lambda_i=(-1)^i\theta_n$. The homomorphisms

$$
N_n(X;M)\to D_n(X),\qquad mx\mapsto x_*\theta_n^{-1}(m)
$$

are isomorphisms, and the formula for $\partial_n(x_*g)$ shows that they commute with the differentials. They are natural in $X$, where a simplicial map sends a nondegenerate simplex with a degenerate image to zero. By {prf:ref}`thm-homology-theory-cellular`(3) they induce an isomorphism $N(X,A;M)\cong D(|X|,|A|)$ for every pair $(X,A)$. A simplicial map $f\colon X\to Y$ maps $\operatorname{sk}_nX$ to $\operatorname{sk}_nY$, so the isomorphisms of {prf:ref}`thm-homology-theory-cellular`(2) are natural for $|f|$. By {prf:ref}`thm-nondegenerate-chains`(1)

$$
H_n(X,A;M)\cong H_n(N(X,A;M))\cong H_n(D(|X|,|A|))\cong h_n(|X|,|A|).
$$

The first two isomorphisms commute with the connecting homomorphisms of the exact sequences of complexes, and the third one does by {prf:ref}`thm-homology-theory-cellular`(3).

(2) For a pair of spaces $(Y,B)$ let $T$ be the composite

$$
H_n(Y,B;M)=H_n(\operatorname{Sing}Y,\operatorname{Sing}B;M)\cong h_n(|\operatorname{Sing}Y|,|\operatorname{Sing}B|)\to h_n(Y,B)
$$

of the isomorphism in (1) and of the homomorphism that is induced by the map $\varepsilon_Y\colon|\operatorname{Sing}Y|\to Y$ of {prf:ref}`thm-realisation-singular-adjunction`, and let $T=0$ for $n<0$. It is natural for maps of pairs. It commutes with $\partial$, where we use for $n=0$ that $h_{-1}(|\operatorname{Sing}B|)=0$ by {prf:ref}`thm-homology-theory-cellular`(2). For $Y=\mathrm{pt}$ we have $\operatorname{Sing}Y=\Delta[0]$, the map $\varepsilon_Y$ is a homeomorphism, and in degree $0$ the isomorphism in (1) is the identity of $M$. So $T$ is a morphism from the homology theory of {prf:ref}`thm-singular-homology-axioms` to $h$, and it is an isomorphism for a point. The claim follows from {prf:ref}`thm-homology-theory-comparison`.
:::

% history

Gabriel and Zisman define the chain complex of a simplicial set with integral coefficients and
prove that its homology is the singular homology of the realisation, which they call a theorem of
Eilenberg (Appendix II, Section 1 of {cite}`GabrielZisman1967`). Goerss and Jardine define the
homology of a simplicial set by the simplicial abelian group that it generates (Section I.1 of
{cite}`GoerssJardine2009`) and compare it with the complex of the nondegenerate simplices (Section
III.2 of {cite}`GoerssJardine2009`). They also give the exact cohomology sequence of a pair, for
coefficients on which the fundamental group can act (Section VI.4 of {cite}`GoerssJardine2009`).
Fritsch and Piccinini collect the facts on homotopy invariance in an appendix (Section A.7 of
{cite}`FritschPiccinini1990`). Weibel (Section 8.2 of {cite}`Weibel1994`) and Lurie (Section 2.5.5
of {cite}`Kerodon`) treat the same complexes. Hatcher proves the comparison with singular homology
for complexes that are glued from simplices along faces (Theorem 2.27 of {cite}`Hatcher2002`).

Eilenberg and Steenrod prove that the homology of a triangulated pair is determined by the axioms
and the coefficient group (Section III.10 of {cite}`EilenbergSteenrod1952`). Milnor extends this
to infinite complexes with the additivity axiom. The uniqueness theorem for all pairs of CW
complexes is reduced there to simplicial complexes by the realisation of the singular simplicial
set (pp. 339–341 of {cite}`Milnor1962`).

% formalisation-note

In Mathlib, the chain complex and the homology of a simplicial set are treated in the folder `AlgebraicTopology/SimplicialSet/Homology` by Joël Riou, Andrew Yang, and Fabian Odermatt, with coefficients in an object of a preadditive category with coproducts. It contains the description in degree $0$, homotopy invariance, the comparison with the complex of the nondegenerate simplices, and the exact sequence of a pair. The comparison with the realisation and the uniqueness of homology theories are not formalised in Mathlib.
