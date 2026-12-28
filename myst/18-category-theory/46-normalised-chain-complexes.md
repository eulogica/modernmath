(sec-normalised-chain-complexes)=
# Normalised chain complexes of simplicial objects

The alternating sum of the face operators turns every simplicial object of a preadditive category into a chain complex. The degenerate simplices contribute nothing to its homology. They can be removed in a natural way, and the smaller complex that remains is chain homotopy equivalent to the first one.

For example, let $X$ be a simplicial set with a single vertex and with no other nondegenerate simplices. It has one simplex in every dimension, and the free abelian groups on these simplices form the complex

$$
\cdots\to\mathbb Z\xrightarrow{\;0\;}\mathbb Z\xrightarrow{\;1\;}\mathbb Z\xrightarrow{\;0\;}\mathbb Z.
$$

If we divide by the degenerate simplices, then only the group $\mathbb Z$ in degree $0$ is left. Both complexes have the homology $\mathbb Z$ in degree $0$ and no other homology.

This page contains the following statements.

* {prf:ref}`def-alternating-face-map-complex` introduces the alternating face map complex, and {prf:ref}`prop-alternating-face-map-complex` gives its basic properties.
* {prf:ref}`thm-simplicial-homotopy-chain-homotopy` turns combinatorial homotopies into chain homotopies.
* {prf:ref}`lem-normalisation-projector` constructs a natural idempotent that kills the degenerate simplices, and {prf:ref}`lem-normalisation-homotopy` shows that it is homotopic to the identity.
* {prf:ref}`def-normalised-chain-complex` introduces the normalised complex.
* {prf:ref}`thm-normalisation` is the normalisation theorem.
* {prf:ref}`def-split-simplicial-object` introduces split simplicial objects, and {prf:ref}`prop-split-simplicial-objects` gives the main examples.
* {prf:ref}`prop-split-nondegenerate-complex` computes the normalised complex of a split simplicial object.

We use the notation of [](#sec-simplex-category-and-simplicial-operators) for simplicial objects, with the faces $d_i$ and the degeneracies $s_i$. Differentials are denoted by $\partial$. Chain complexes, chain maps, and chain homotopies in a preadditive category are defined as for modules, with objects and morphisms of the category in place of modules and homomorphisms. All chain complexes on this page are of the form $C=(C_n)_{n\geq0}$. We put $C_{-1}=0$, so terms with a negative index are left out.

## The alternating face map complex

:::{prf:definition} Alternating face map complex
:label: def-alternating-face-map-complex

Let $X$ be a simplicial object of a preadditive category $\mathcal A$. The *alternating face map complex* $K(X)$ consists of the objects $X_n$ for $n\geq0$ and of the differentials

$$
\partial_n=\sum_{i=0}^n(-1)^id_i\colon X_n\to X_{n-1}\qquad(n\geq1).
$$

A *cosimplicial object* of $\mathcal A$ is a functor $Y\colon\Delta\to\mathcal A$, that is, a simplicial object of $\mathcal A^{\mathrm{op}}$. Its *alternating coface map complex* is the cochain complex of the objects $Y^n=Y([n])$ with the differentials $\sum_{i=0}^{n+1}(-1)^iY(\delta_i)\colon Y^n\to Y^{n+1}$.
:::

:::{prf:proposition} Functoriality of the alternating face map complex
:label: prop-alternating-face-map-complex

Let $X$ and $Y$ be simplicial objects of a preadditive category $\mathcal A$.

1. We have $\partial_n\partial_{n+1}=0$ for all $n\geq1$, so $K(X)$ is a chain complex.
1. The components $f_n$ of a morphism $f\colon X\to Y$ form a chain map $K(f)\colon K(X)\to K(Y)$. In this way $K$ is a functor from the category of simplicial objects of $\mathcal A$ to the category of chain complexes in $\mathcal A$, and $K(f+f')=K(f)+K(f')$ for all $f,f'\colon X\to Y$.
1. Let $F\colon\mathcal A\to\mathcal B$ be an additive functor to a preadditive category $\mathcal B$. Then $K(F\circ X)$ is the complex $F(K(X))$ of the objects $F(X_n)$ and the morphisms $F(\partial_n)$.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-simplicial-identities` we have $d_id_j=d_{j-1}d_i$ for $i<j$. Hence

$$
\begin{aligned}
\partial_n\partial_{n+1}&=\sum_{i<j}(-1)^{i+j}d_{j-1}d_i+\sum_{i\geq j}(-1)^{i+j}d_id_j\\
&=\sum_{a\geq b}(-1)^{a+b+1}d_ad_b+\sum_{i\geq j}(-1)^{i+j}d_id_j=0,
\end{aligned}
$$

where $a=j-1$ and $b=i$ in the second line.

(2) A morphism of simplicial objects commutes with the faces, so it commutes with their alternating sums. The other statements hold in each degree.

(3) The faces of $F\circ X$ are the morphisms $F(d_i)$, and $F$ preserves sums.
:::

:::{prf:theorem} Homotopies of simplicial objects give chain homotopies
:label: thm-simplicial-homotopy-chain-homotopy

Let $f,g\colon X\to Y$ be morphisms of simplicial objects of a preadditive category, and let $(h_i)$ be a combinatorial homotopy from $f$ to $g$. The morphisms

$$
-\sum_{i=0}^n(-1)^ih_i\colon X_n\to Y_{n+1}\qquad(n\geq0)
$$

form a chain homotopy from $K(f)$ to $K(g)$. If the category is abelian, then $f$ and $g$ induce the same morphism $H_n(K(X))\to H_n(K(Y))$ for every $n\geq0$.
:::

:::{prf:proof}
Let $\sigma_n=\sum_{j=0}^n(-1)^jh_j\colon X_n\to Y_{n+1}$. We show that $\partial_{n+1}\sigma_n+\sigma_{n-1}\partial_n=g_n-f_n$, where the second term is left out for $n=0$. We split the sum

$$
\partial_{n+1}\sigma_n=\sum_{i=0}^{n+1}\sum_{j=0}^n(-1)^{i+j}d_ih_j
$$

into the terms with $i<j$, those with $i>j+1$, and the others. For $i<j$ we have $d_ih_j=h_{j-1}d_i$, so with $a=j-1$ these terms give $-\sum_{i\leq a}(-1)^{i+a}h_ad_i$. For $i>j+1$ we have $d_ih_j=h_jd_{i-1}$, so with $a=i-1$ these terms give $-\sum_{a>j}(-1)^{a+j}h_jd_a$. The sum of the two is $-\sigma_{n-1}\partial_n$. The other terms are

$$
\sum_{j=0}^nd_jh_j-\sum_{j=0}^nd_{j+1}h_j=d_0h_0-d_{n+1}h_n=g_n-f_n,
$$

since $d_jh_j=d_jh_{j-1}$ for $1\leq j\leq n$. So $f_n-g_n=\partial_{n+1}(-\sigma_n)+(-\sigma_{n-1})\partial_n$.

In an abelian category the restriction of $f_n-g_n$ to the kernel of $\partial_n$ is $-\partial_{n+1}\sigma_n$, and it factors through the image of $\partial_{n+1}$. So $f_n$ and $g_n$ induce the same morphism on the homology.
:::

## A natural idempotent

:::{prf:lemma} The normalisation projector
:label: lem-normalisation-projector

Let $X$ be a simplicial object of a preadditive category. Let $P_0=\mathrm{id}$, and for $n\geq1$ let

$$
P_n=(1-s_0d_1)(1-s_1d_2)\cdots(1-s_{n-1}d_n)\colon X_n\to X_n.
$$

1. We have $d_iP_n=0$ for $1\leq i\leq n$ and $P_ns_j=0$ for $0\leq j\leq n-1$.
1. There are morphisms $q_0,\dots,q_{n-1}\colon X_n\to X_{n-1}$ and $r_1,\dots,r_n\colon X_{n-1}\to X_n$, all of them sums of composites of faces and degeneracies with integral coefficients, such that

   $$
   1-P_n=\sum_{j=0}^{n-1}s_jq_j=\sum_{i=1}^nr_id_i.
   $$
1. We have $P_nP_n=P_n$. If $P'\colon X_n\to X_n$ is a morphism with $d_iP'=0$ for $1\leq i\leq n$ such that $1-P'=\sum_js_jq'_j$ for some morphisms $q'_j\colon X_n\to X_{n-1}$, then $P'=P_n$.
1. The morphisms $P_n$ form a chain map $P\colon K(X)\to K(X)$, and $\partial_nP_n=d_0P_n$ for $n\geq1$. They are natural in $X$.

:::

:::{prf:proof}
Let $e_k=s_{k-1}d_k\colon X_n\to X_n$ for $1\leq k\leq n$. So $P_n=(1-e_1)\cdots(1-e_n)$. We use the simplicial identities of {prf:ref}`prop-simplicial-identities`.

(1) We have $d_ie_i=d_is_{i-1}d_i=d_i$, so $d_i(1-e_i)=0$. For $k<i$ we have

$$
d_ie_k=d_is_{k-1}d_k=s_{k-1}d_{i-1}d_k=s_{k-1}d_kd_i=e_kd_i.
$$

So $d_iP_n=(1-e_1)\cdots(1-e_{i-1})d_i(1-e_i)\cdots(1-e_n)=0$. In the same way $e_{j+1}s_j=s_jd_{j+1}s_j=s_j$, so $(1-e_{j+1})s_j=0$. For $k>j+1$ we have

$$
e_ks_j=s_{k-1}d_ks_j=s_{k-1}s_jd_{k-1}=s_js_{k-2}d_{k-1}=s_je_{k-1}.
$$

So $P_ns_j=(1-e_1)\cdots(1-e_{j+1})s_j(1-e_{j+1})\cdots(1-e_{n-1})=0$.

(2) If we expand the product $P_n$, we obtain $1$ and terms of the form $\pm e_{k_1}\cdots e_{k_r}$ with $r\geq1$. Such a term begins with $s_{k_1-1}$ on the left and ends with $d_{k_r}$ on the right, where $k_r\geq1$.

(3) By (1) and (2) we have $P_n(1-P_n)=\sum_jP_ns_jq_j=0$. For $P'$ as in the statement we have $(1-P_n)P'=\sum_ir_id_iP'=0$ and $P_n(1-P')=\sum_jP_ns_jq'_j=0$. Hence $P'=P_nP'=P_n$.

(4) By (1) we have $\partial_nP_n=\sum_i(-1)^id_iP_n=d_0P_n$. In $\partial_ns_j=\sum_i(-1)^id_is_j$ the terms with $i=j$ and $i=j+1$ cancel, and each other term has the form $\pm s_ld_m$. So $P_{n-1}\partial_ns_j=0$, and by (2)

$$
P_{n-1}\partial_n=P_{n-1}\partial_nP_n+\sum_jP_{n-1}\partial_ns_jq_j=P_{n-1}d_0P_n.
$$

For $i\geq1$ we have $d_id_0P_n=d_0d_{i+1}P_n=0$. So $(1-P_{n-1})d_0P_n=\sum_ir_id_id_0P_n=0$ by (2) in degree $n-1$, and $P_{n-1}\partial_n=d_0P_n=\partial_nP_n$. The morphisms $P_n$ are natural in $X$, since the faces and degeneracies are.
:::

:::{prf:lemma} The projector is homotopic to the identity
:label: lem-normalisation-homotopy

There are integers $c_{\theta}$, one for each $n\geq0$ and each morphism $\theta\colon[n+1]\to[n]$ of the simplex category, with the following property. Let $X$ be a simplicial object of a preadditive category, and let

$$
t_n=\sum_{\theta\colon[n+1]\to[n]}c_\theta\,\theta^*\colon X_n\to X_{n+1}\qquad(n\geq0).
$$

Then $1-P_n=\partial_{n+1}t_n+t_{n-1}\partial_n$ for all $n\geq0$. So the morphisms $t_n$ form a chain homotopy from the identity of $K(X)$ to $P$, and they are natural in $X$.
:::

:::{prf:proof}
For $m,n\geq0$ let $L^n_m$ be the free abelian group on the set of the morphisms $\theta\colon[m]\to[n]$ of $\Delta$. The maps $\theta\mapsto\theta\eta$ make $L^n$ a simplicial abelian group. An element $a=\sum_\theta a_\theta\theta$ of $L^n_m$ gives the morphism $a^*=\sum_\theta a_\theta\theta^*\colon X_n\to X_m$. Since $(\theta\delta_i)^*=d_i\theta^*$, we have $\partial_ma^*=(\partial_ma)^*$ for $m\geq1$, where $\partial_ma$ is formed in $K(L^n)$. If $X=L^n$, then $a^*(\mathrm{id}_{[n]})=a$.

First we show that for $m\geq1$ every $z\in L^n_m$ with $\partial_mz=0$ has the form $\partial_{m+1}w$ with $w\in L^n_{m+1}$. For $\theta\colon[m]\to[n]$ let $c\theta\colon[m+1]\to[n]$ be the morphism with $0\mapsto0$ and $i+1\mapsto\theta(i)$. Then $(c\theta)\delta_0=\theta$ and $(c\theta)\delta_{i+1}=c(\theta\delta_i)$ for $0\leq i\leq m$. We extend $c$ linearly and obtain $\partial_{m+1}(cz)=z-c(\partial_mz)=z$.

Now we construct elements $\tau_n\in L^n_{n+1}$ by recursion such that the morphisms $t_n=\tau_n^*$ satisfy the equation in the lemma for every $X$. Let $\tau_0=0$. This is a correct choice, since $P_0=1$. Let $n\geq1$, and suppose that $\tau_0,\dots,\tau_{n-1}$ have been constructed. The morphism $1-P_n-t_{n-1}\partial_n$ is given by the same integral combination of operators for every $X$. So it has the form $z^*$ for an element $z\in L^n_n$ that does not depend on $X$. By the choice of $\tau_{n-1}$ and since $P$ is a chain map by {prf:ref}`lem-normalisation-projector`(4),

$$
\begin{aligned}
\partial_nz^*&=\partial_n-\partial_nP_n-\partial_nt_{n-1}\partial_n\\
&=\partial_n-P_{n-1}\partial_n-(1-P_{n-1}-t_{n-2}\partial_{n-1})\partial_n=0.
\end{aligned}
$$

For $X=L^n$ we apply this to $\mathrm{id}_{[n]}$ and obtain $\partial_nz=0$. By the first step there is $\tau_n\in L^n_{n+1}$ with $\partial_{n+1}\tau_n=z$. Then $\partial_{n+1}t_n=z^*=1-P_n-t_{n-1}\partial_n$ for every $X$.
:::

## The normalisation theorem

:::{prf:definition} Normalised complex and degenerate part
:label: def-normalised-chain-complex

Let $X$ be a simplicial object of an abelian category. Let $N_0(X)=X_0$ and $D_0(X)=0$. For $n\geq1$ let

$$
N_n(X)=\bigcap_{i=1}^n\ker\bigl(d_i\colon X_n\to X_{n-1}\bigr),
$$

and let $D_n(X)$ be the sum of the images of the degeneracies $s_0,\dots,s_{n-1}\colon X_{n-1}\to X_n$.

On $N_n(X)$ the differential of $K(X)$ is $d_0$. It maps $N_n(X)$ to $N_{n-1}(X)$, since $d_id_0=d_0d_{i+1}$ for all $i\geq1$. So the subobjects $N_n(X)$ form a subcomplex $N(X)$ of $K(X)$, the *normalised complex* or *Moore complex* of $X$. The name Moore complex is also used for $K(X)$. The differential maps $D_n(X)$ to $D_{n-1}(X)$. Indeed the equal morphisms $d_js_j$ and $d_{j+1}s_j$ occur in $\partial_ns_j$ with opposite signs, and each other term has the form $\pm s_ld_m$. So the subobjects $D_n(X)$ form a subcomplex $D(X)$ of $K(X)$, the *degenerate part* of $K(X)$. Both are functors of $X$.
:::

:::{prf:theorem} Normalisation theorem
:label: thm-normalisation

Let $X$ be a simplicial object of an abelian category.

1. We have $K(X)=N(X)\oplus D(X)$.
1. The inclusion $N(X)\to K(X)$ and the projection $K(X)\to K(X)/D(X)$ are chain homotopy equivalences, $D(X)$ is contractible, and the composite $N(X)\to K(X)/D(X)$ is an isomorphism of complexes. The homotopy inverses and the chain homotopies can be chosen naturally in $X$. In particular the inclusion induces isomorphisms $H_n(N(X))\cong H_n(K(X))$ for all $n\geq0$.
1. For $n\geq0$ let $N'_n(X)=\bigcap_{i=0}^{n-1}\ker(d_i\colon X_n\to X_{n-1})$, so $N'_0(X)=X_0$. These subobjects form a subcomplex $N'(X)$ of $K(X)$ with the differentials $(-1)^nd_n$, and the composite $N'(X)\to K(X)\to K(X)/D(X)$ is an isomorphism of complexes. So $N'(X)$ and $N(X)$ are naturally isomorphic.

:::

:::{prf:proof}
(1) Let $P$ be as in {prf:ref}`lem-normalisation-projector`. Since $P_n$ is idempotent, $X_n$ is the direct sum of the image and of the kernel of $P_n$, and the kernel of $P_n$ is the image of $1-P_n$. The image of $P_n$ is contained in $N_n(X)$, since $d_iP_n=0$ for $i\geq1$. Conversely $1-P_n=\sum_ir_id_i$ vanishes on $N_n(X)$, so $N_n(X)$ is contained in the image of $P_n$. The image of $1-P_n=\sum_js_jq_j$ is contained in $D_n(X)$, and $D_n(X)$ is contained in the kernel of $P_n$, since $P_ns_j=0$. So $X_n=N_n(X)\oplus D_n(X)$ for all $n$.

(2) By (1) the morphisms $P_n$ give a chain map $p\colon K(X)\to N(X)$. Let $i\colon N(X)\to K(X)$ be the inclusion. Then $pi=\mathrm{id}$ and $ip=P$, and $P$ is homotopic to the identity by {prf:ref}`lem-normalisation-homotopy`. So $i$ is a chain homotopy equivalence. By (1) the composite of $i$ and the projection onto $K(X)/D(X)$ is an isomorphism, so this projection is a chain homotopy equivalence too.

Let $(t_n)$ be the chain homotopy of {prf:ref}`lem-normalisation-homotopy`. The morphisms $(1-P_{n+1})t_n$ map $D_n(X)$ to $D_{n+1}(X)$. Since $1-P$ is a chain map and idempotent, we have

$$
\partial_{n+1}(1-P_{n+1})t_n+(1-P_n)t_{n-1}\partial_n=(1-P_n)(1-P_n)=1-P_n,
$$

and $1-P_n$ is the identity on $D_n(X)$. So $D(X)$ is contractible. All the morphisms that we have used are natural in $X$.

(3) Let $\rho$ be the functor from $\Delta$ to $\Delta$ with $\rho([n])=[n]$ and $\rho(\theta)(i)=n-\theta(m-i)$ for $\theta\colon[m]\to[n]$. The simplicial object $X\circ\rho$ has the faces $d_{n-i}$ and the degeneracies $s_{n-i}$ of $X$ in the places $i$. So $N_n(X\circ\rho)=N'_n(X)$ and $D_n(X\circ\rho)=D_n(X)$, and (1) gives $X_n=N'_n(X)\oplus D_n(X)$. On $N'_n(X)$ the differential of $K(X)$ is $(-1)^nd_n$, and it maps $N'_n(X)$ to $N'_{n-1}(X)$, since $d_id_n=d_{n-1}d_i$ for $i<n$. Hence $K(X)=N'(X)\oplus D(X)$ as complexes, and $N'(X)\to K(X)/D(X)$ is an isomorphism.
:::

## Split simplicial objects

:::{prf:definition} Split simplicial object
:label: def-split-simplicial-object

Let $X$ be a simplicial object of a category $\mathcal C$ with finite coproducts. A *splitting* of $X$ consists of objects $N_m$ and morphisms $\iota_m\colon N_m\to X_m$ of $\mathcal C$, for all $m\geq0$, such that for every $n\geq0$ the morphism

$$
\coprod_{\sigma\colon[n]\twoheadrightarrow[m]}N_m\to X_n
$$

with the components $\sigma^*\iota_m$ is an isomorphism. Here $\sigma$ runs through all monotone surjections from $[n]$ onto the sets $[m]$ with $0\leq m\leq n$. If $X$ has a splitting, it is called *split*. In a more restrictive definition the morphisms $\iota_m$ are monomorphisms.
:::

:::{prf:proposition} Examples of split simplicial objects
:label: prop-split-simplicial-objects

1. Let $X$ be a simplicial set. The sets $N_m$ of the nondegenerate $m$-simplices of $X$ and their inclusions $N_m\to X_m$ form a splitting of $X$. Conversely, if $(N_m,\iota_m)$ is a splitting of $X$, then $\iota_m$ is injective, and its image is the set of the nondegenerate $m$-simplices.
1. Let $(N_m,\iota_m)$ be a splitting of a simplicial object $X$ of $\mathcal C$, and let $F$ be a functor from $\mathcal C$ to a category $\mathcal D$ with finite coproducts. If $F$ preserves finite coproducts, then $(F(N_m),F(\iota_m))$ is a splitting of $F\circ X$.
1. Let $X$ be a simplicial object of an additive category. Suppose that for every $m\geq0$ there are an object $N_m$ and morphisms $\iota_m\colon N_m\to X_m$ and $\pi_m\colon X_m\to N_m$ with $\pi_m\iota_m=\mathrm{id}$ and $\iota_m\pi_m=P_m$, where $P_m$ is the projector of {prf:ref}`lem-normalisation-projector`. Then $(N_m,\iota_m)$ is a splitting of $X$.
1. Let $X$ be a simplicial object of an abelian category. The objects $N_m(X)$ of the normalised complex and their inclusions into $X_m$ form a splitting of $X$.

:::

:::{prf:proof}
(1) By {prf:ref}`thm-eilenberg-zilber-lemma` every $n$-simplex has the form $\sigma^*y$ for exactly one pair of a monotone surjection $\sigma\colon[n]\to[m]$ and a nondegenerate simplex $y\in X_m$. This is the first statement. Now let $(N_m,\iota_m)$ be any splitting of $X$. The map $\iota_n$ is injective, since it is a component of a bijection from a disjoint union. Let $x\in X_n$, and write $x=\sigma^*\iota_m(y)$ with $\sigma\colon[n]\to[m]$ and $y\in N_m$. If $x$ is nondegenerate, then $\sigma=\mathrm{id}$ and $x=\iota_n(y)$. If $x$ is degenerate, then $x=\tau^*x'$ for a monotone surjection $\tau\colon[n]\to[l]$ with $l<n$ by {prf:ref}`prop-degeneracy-via-elementary-degeneracies`. We have $x'=\varrho^*\iota_k(y')$ for a surjection $\varrho$ and some $y'\in N_k$, so $x=(\varrho\tau)^*\iota_k(y')$ with $\varrho\tau\neq\mathrm{id}$. Since $x$ belongs to only one summand, it is not in the image of $\iota_n$.

(2) The functor $F$ maps the isomorphisms of the splitting of $X$ to those for $F\circ X$.

(3) First let $X$ be a simplicial abelian group, let $N_m=N_m(X)$, and let $\iota_m$ be the inclusion. We show by induction on $n$ that every $x\in X_n$ is a sum of elements $\sigma^*y$ with $\sigma\colon[n]\twoheadrightarrow[m]$ and $y\in N_m$. By {prf:ref}`lem-normalisation-projector` we have $x=P_nx+\sum_js_jq_j(x)$ with $P_nx\in N_n$. For the elements $q_j(x)\in X_{n-1}$ the claim holds by induction, and $s_j\sigma^*=(\sigma\sigma_j)^*$, where $\sigma_j$ is a codegeneracy.

Now let $\sum_\sigma\sigma^*y_\sigma=0$, where $\sigma$ runs through the monotone surjections from $[n]$ and $y_\sigma\in N_m$ for $\sigma\colon[n]\to[m]$. For a monotone surjection $\sigma\colon[n]\to[m]$ let $\mu_\sigma\colon[m]\to[n]$ be the map $i\mapsto\min\sigma^{-1}(i)$. It is monotone and injective, $\mu_\sigma(0)=0$, and $\sigma\mu_\sigma=\mathrm{id}$, and $\mu_\sigma$ determines $\sigma$. Suppose that some $y_\sigma$ is not zero. Among the surjections $\sigma\colon[n]\to[m]$ with $y_\sigma\neq0$ we consider those with the smallest $m$, and among them we choose a surjection $\tau\colon[n]\to[m]$ such that $\mu_\tau$ is minimal for the pointwise order. We apply $\mu_\tau^*$ to the sum. Let $\sigma\colon[n]\to[l]$ be a surjection with $y_\sigma\neq0$, so $l\geq m$. The map $\sigma\mu_\tau\colon[m]\to[l]$ is $up$ with $p$ surjective and $u$ injective. If it is not surjective, then the image of $u$ contains $0=\sigma\mu_\tau(0)$ and omits some $i\geq1$. So $u=\delta_iu'$ and $u^*y_\sigma=u'^*d_iy_\sigma=0$. If $\sigma\mu_\tau$ is surjective, then $l=m$ and $\sigma\mu_\tau=\mathrm{id}$. Hence $\mu_\sigma(i)=\min\sigma^{-1}(i)\leq\mu_\tau(i)$ for all $i$, and $\sigma=\tau$ by the choice of $\tau$. So $0=\mu_\tau^*\bigl(\sum_\sigma\sigma^*y_\sigma\bigr)=y_\tau$, a contradiction. This proves (3) for simplicial abelian groups.

In general let $T$ be an object of the category. The abelian groups $Y_n=\operatorname{Hom}(T,X_n)$ form a simplicial abelian group $Y$, and its projector is given by composition with $P_n$. Since $\pi_m\iota_m=\mathrm{id}$ and $\iota_m\pi_m=P_m$, composition with $\iota_m$ gives a bijection from $\operatorname{Hom}(T,N_m)$ onto the image of the projector of $Y_m$, which is $N_m(Y)$ by the proof of {prf:ref}`thm-normalisation`(1). The functor $\operatorname{Hom}(T,-)$ preserves finite direct sums. By the first case the homomorphism

$$
\operatorname{Hom}\Bigl(T,\bigoplus_\sigma N_m\Bigr)\to\operatorname{Hom}(T,X_n)
$$

is bijective for every $T$. By {prf:ref}`cor-yoneda-embedding` the morphism $\bigoplus_\sigma N_m\to X_n$ is an isomorphism.

(4) By {prf:ref}`thm-normalisation` the inclusion $\iota_m\colon N_m(X)\to X_m$ and the morphism $\pi_m\colon X_m\to N_m(X)$ that is given by $P_m$ satisfy the conditions of (3).
:::

:::{prf:proposition} The complex of a splitting
:label: prop-split-nondegenerate-complex

Let $X$ be a simplicial object of an additive category with a splitting $(N_m,\iota_m)$. For $n\geq0$ let $\pi_n\colon X_n\to N_n$ be the projection onto the summand of $\mathrm{id}_{[n]}$. So $\pi_n\iota_n=\mathrm{id}$, and $\pi_n\sigma^*\iota_m=0$ for every monotone surjection $\sigma\colon[n]\to[m]$ with $m<n$.

1. The objects $N_n$ and the morphisms $\pi_{n-1}\partial_n\iota_n\colon N_n\to N_{n-1}$ form a chain complex $N$. The morphisms $\pi_n$ form a chain map $K(X)\to N$ that is a chain homotopy equivalence. The morphisms $P_n\iota_n$ form a homotopy inverse.
1. If the category is abelian, the morphisms $P_n\iota_n$ give an isomorphism from $N$ onto the normalised complex $N(X)$.

:::

:::{prf:proof}
Let $a_n=P_n\iota_n\colon N_n\to X_n$. We show first that $\pi_na_n=\mathrm{id}$ and $a_n\pi_n=P_n$. Every degeneracy $s_j\colon X_{n-1}\to X_n$ maps the summand of $\sigma\colon[n-1]\to[m]$ to the summand of $\sigma\sigma_j\neq\mathrm{id}$, so $\pi_ns_j=0$. By {prf:ref}`lem-normalisation-projector`(2) this gives $\pi_nP_n=\pi_n$, hence $\pi_na_n=\pi_n\iota_n=\mathrm{id}$. If $\sigma\colon[n]\to[m]$ is a monotone surjection with $m<n$, then $\sigma=\sigma'\sigma_j$ for some $j$ and some surjection $\sigma'$ by {prf:ref}`prop-simplex-category-generated-by-cofaces-and-codegeneracies`. So $P_n\sigma^*=P_ns_j\sigma'^*=0$. The identity of $X_n$ is the sum of $\iota_n\pi_n$ and of morphisms that factor through some $\sigma^*$ with $\sigma\neq\mathrm{id}$. Hence $P_n=P_n\iota_n\pi_n=a_n\pi_n$.

Let $\partial^N_n=\pi_{n-1}\partial_n\iota_n$. Since $P$ is a chain map, $\partial_na_n=\partial_nP_n\iota_n=P_{n-1}\partial_n\iota_n=a_{n-1}\pi_{n-1}\partial_n\iota_n=a_{n-1}\partial^N_n$. Therefore

$$
\begin{aligned}
\pi_{n-1}\partial_n&=\pi_{n-1}P_{n-1}\partial_n=\pi_{n-1}\partial_nP_n=\pi_{n-1}\partial_na_n\pi_n=\partial^N_n\pi_n,\\
\partial^N_n\partial^N_{n+1}&=\pi_{n-1}\partial_na_n\partial^N_{n+1}=\pi_{n-1}\partial_n\partial_{n+1}a_{n+1}=0.
\end{aligned}
$$

So $N$ is a complex, and $\pi$ and $a$ are chain maps with $\pi a=\mathrm{id}$ and $a\pi=P$. By {prf:ref}`lem-normalisation-homotopy` $P$ is homotopic to the identity. This proves (1). In an abelian category $a_n$ is an isomorphism from $N_n$ onto the image of $P_n$, and this image is $N_n(X)$ by the proof of {prf:ref}`thm-normalisation`(1). This proves (2).
:::

% history

Dold and Puppe regard every simplicial object of an abelian category as a complex with the
alternating sums of the faces as differentials (Section 2.1 of {cite}`DoldPuppe1961`). They define
the normalised complex by the kernels of the faces $d_i$ with $i\geq1$ and prove that it is a
direct summand, with the degenerate part as a complement (Section 3 of {cite}`DoldPuppe1961`).
They attribute to Eilenberg and Mac Lane the theorem that the inclusion of the normalised complex
is a homotopy equivalence, and they give a second proof with the projector
$(1-s_0d_1)\cdots(1-s_{n-1}d_n)$ (Satz 3.22 of {cite}`DoldPuppe1961`). The exchange of the first
and the last face is treated in 3.24 of {cite}`DoldPuppe1961`. Weibel uses the kernels of the
faces $d_i$ with $i<n$ and attributes the normalised complex to Moore (Section 8.3 of
{cite}`Weibel1994`). Goerss and Jardine compare all these complexes for simplicial abelian groups
and for abelian categories (Section III.2 of {cite}`GoerssJardine2009`), and so does Lurie
(Sections 2.5.5 and 2.5.6 of {cite}`Kerodon`).

Gabriel and Zisman prove that homotopic maps of simplicial sets induce homotopic maps of chain
complexes (Appendix II, Section 1.4 of {cite}`GabrielZisman1967`). Split simplicial objects are
treated in the Stacks project (Tag 017O of {cite}`StacksProject`). The splitting of a simplicial
set by its nondegenerate simplices is a form of the Eilenberg–Zilber lemma, which Gabriel and
Zisman prove in Section II.3.1 of {cite}`GabrielZisman1967`. The splitting in
{prf:ref}`prop-split-simplicial-objects`(4) is contained in the proof of the Dold–Kan
correspondence by Dold and Puppe (Satz 3.6 and (3.16) of {cite}`DoldPuppe1961`), and Goerss and
Jardine state it for simplicial abelian groups (Proposition III.2.2 of
{cite}`GoerssJardine2009`).

% formalisation-note

In Mathlib, the alternating face map complex is treated in the file `AlgebraicTopology/AlternatingFaceMapComplex` by Joël Riou, Adam Topaz, and Johan Commelin, and the normalised complex in `AlgebraicTopology/MooreComplex` by Kim Morrison. The projector, its homotopy to the identity, and the comparison of the two complexes are in the folder `AlgebraicTopology/DoldKan` by Joël Riou, who also formalised split simplicial objects. There the projector is an infinite composite of endomorphisms that is finite in every degree. The chain homotopies that come from homotopies of simplicial objects are by Fabian Odermatt.
