(sec-kan-fibrations)=
# Kan fibrations and anodyne extensions

Kan fibrations are the simplicial maps along which horns can be filled. The inclusions with the lifting property against all of them are the anodyne extensions, and every simplicial map is the composite of an anodyne extension and a Kan fibration.

For example, the inclusion of an end point into the interval $\Delta[1]$ is the inclusion of a horn. So paths can be lifted along a Kan fibration $p\colon E\to B$: if $b$ is an edge of $B$ and $x$ is a vertex of $E$ over the first vertex of $b$, then $E$ has an edge over $b$ that starts at $x$.
The projection from a product $B\times K$ to $B$ is a Kan fibration if and only if $K$ is a Kan complex or $B$ is empty.

This page contains the following statements.

* {prf:ref}`def-kan-fibration` introduces Kan fibrations and trivial fibrations, and {prf:ref}`prop-kan-fibration-closure` gives their elementary properties.
* {prf:ref}`prop-simplicial-monomorphisms-saturated` describes the monomorphisms of simplicial sets by a lifting property.
* {prf:ref}`def-anodyne-extension` introduces anodyne extensions, and {prf:ref}`thm-anodyne-factorisation` is the factorisation of simplicial maps.
* {prf:ref}`prop-prism-horn-filtration` builds a prism from its boundary and one end by filling horns.
* {prf:ref}`thm-anodyne-generators` gives three classes of inclusions that generate the anodyne extensions.
* {prf:ref}`thm-anodyne-pushout-product` treats products of anodyne extensions and inclusions.
* {prf:ref}`thm-function-complex-fibrations` deduces that function complexes preserve Kan fibrations and Kan complexes.
* {prf:ref}`prop-singular-kan` and {prf:ref}`prop-nerve-groupoid-kan` show that singular simplicial sets and nerves of groupoids are Kan complexes.

We use the notation of {prf:ref}`def-simplicial-set`. For $e\in\{0,1\}$ we write $\{e\}$ for the simplicial subset of $\Delta[1]$ that is spanned by the vertex $e$. The *horn inclusions* are the inclusions $\Lambda_k[n]\to\Delta[n]$ with $n\geq1$ and $0\leq k\leq n$, and the *boundary inclusions* are the inclusions $\partial\Delta[n]\to\Delta[n]$ with $n\geq0$. Lifting properties are treated on [](#sec-lifting-properties).

## Kan fibrations

:::{prf:definition} Kan fibrations and trivial fibrations
:label: def-kan-fibration

A simplicial map $p\colon E\to B$ is a *Kan fibration* if it has the right lifting property with respect to all horn inclusions. It is a *trivial fibration* if it has the right lifting property with respect to all boundary inclusions.
:::

So a simplicial set $K$ is a Kan complex if and only if the map $K\to\Delta[0]$ is a Kan fibration, since there is exactly one simplicial map from any simplicial set to $\Delta[0]$.

:::{prf:proposition} Properties of Kan fibrations
:label: prop-kan-fibration-closure

1. A simplicial map $p\colon E\to B$ is a Kan fibration if and only if the following holds for all $n\geq1$ and $0\leq k\leq n$. Let $b\in B_n$, and let $(x_j)_{j\neq k}$ be a family of $(n-1)$-simplices of $E$, indexed by the elements $j\neq k$ of $[n]$, such that $p(x_j)=d_jb$ for all $j\neq k$ and $d_ix_j=d_{j-1}x_i$ for all $i<j$ in $[n]\setminus\{k\}$. Then there is $x\in E_n$ with $p(x)=b$ and $d_jx=x_j$ for all $j\neq k$.
1. The class of Kan fibrations contains the isomorphisms and is closed under composition, pullbacks, products, and retracts. It is also closed under small filtered colimits in the category of the morphisms of $\mathbf{sSet}$. The same is true for the class of trivial fibrations.
1. Let $p\colon E\to B$ be a Kan fibration. If $b$ is a vertex of $B$, then the fibre $\{b\}\times_BE$ is a Kan complex. If $B$ is a Kan complex, then so is $E$.
1. A simplicial map $p$ is a Kan fibration if and only if $p^{\mathrm{op}}$ is a Kan fibration. In particular the opposite of a Kan complex is a Kan complex.

:::

:::{prf:proof}
(1) By {prf:ref}`thm-boundary-horn-maps` and {prf:ref}`prop-simplicial-yoneda` the data $b$ and $(x_j)$ are the same as a commutative square from the horn inclusion $\Lambda_k[n]\to\Delta[n]$ to $p$, and an $n$-simplex $x$ as in (1) is a lift in this square.

(2) The statements about isomorphisms, composition, pullbacks, products, and retracts follow from {prf:ref}`prop-lifting-closure`. Let $p\colon E\to B$ be the colimit of a filtered diagram of Kan fibrations $p_s\colon E_s\to B_s$, and consider a square from a horn inclusion $\Lambda_k[n]\to\Delta[n]$ to $p$. The simplicial sets $\Lambda_k[n]$ and $\Delta[n]$ are finite by {prf:ref}`prop-finite-simplicial-sets`. By {prf:ref}`thm-finite-simplicial-sets-compact` there is an index $s$ such that the maps $\Lambda_k[n]\to E$ and $\Delta[n]\to B$ factor through $E_s$ and $B_s$, and after we pass to a larger index the resulting square commutes. A lift in this square gives a lift in the original one. The same argument applies to boundary inclusions.

(3) The map $\{b\}\times_BE\to\{b\}\cong\Delta[0]$ is a pullback of $p$, so it is a Kan fibration by (2). If $B$ is a Kan complex, then $E\to B\to\Delta[0]$ is a composite of Kan fibrations.

(4) The rule $X\mapsto X^{\mathrm{op}}$ is an isomorphism from $\mathbf{sSet}$ to itself. By {prf:ref}`prop-opposite-standard-simplices` it exchanges, up to isomorphism, the horn inclusions $\Lambda_k[n]\to\Delta[n]$ and $\Lambda_{n-k}[n]\to\Delta[n]$.
:::

:::{prf:proposition} Monomorphisms and trivial fibrations
:label: prop-simplicial-monomorphisms-saturated

Let $\mathcal I$ be the set of the boundary inclusions.

1. The class of monomorphisms of simplicial sets is closed under pushouts, coproducts, transfinite composition, and retracts. Every monomorphism of simplicial sets is a relative $\mathcal I$-cell complex.
1. A simplicial map is a trivial fibration if and only if it has the right lifting property with respect to all monomorphisms. A simplicial map is a monomorphism if and only if it has the left lifting property with respect to all trivial fibrations.
1. There is a functorial factorisation of the simplicial maps $f$ as $f=pi$ with a monomorphism $i$ and a trivial fibration $p$. So the monomorphisms and the trivial fibrations form a weak factorisation system.
1. Every trivial fibration is a Kan fibration and has a section.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-simplicial-limits-colimits` it suffices to prove the first statement for injective maps of sets. For coproducts and retracts it is clear. If $A$ is a subset of $B$ with complement $C$, then a pushout of the inclusion $A\to B$ along a map $A\to A'$ is the inclusion of $A'$ into the disjoint union of $A'$ and $C$. Let $X$ be a $\lambda$-sequence of sets with injective maps $X_\alpha\to X_{\alpha+1}$. By transfinite induction on $\beta$ ({prf:ref}`thm-transfinite-induction`) all maps $X_\alpha\to X_\beta$ with $\alpha\leq\beta<\lambda$ are injective, and so are the maps from the $X_\alpha$ to the colimit, since two elements that become equal in the colimit are equal in some $X_\beta$.

Now let $A$ be a simplicial subset of a simplicial set $X$. By {prf:ref}`prop-simplicial-skeletal-filtration` the relative skeleta $\operatorname{sk}_{d-1}(X,A)$, for $d\geq0$, form an $\omega$-sequence that begins with $A$ and has the colimit $X$. By {prf:ref}`thm-simplicial-skeletal-attachment` each of its maps is obtained by attaching $\mathcal I$-cells. So $A\to X$ is a relative $\mathcal I$-cell complex. Every monomorphism has this form, up to an isomorphism of its domain.

(2) and (3) The class of trivial fibrations is $\operatorname{rlp}(\mathcal I)$. By (1) and {prf:ref}`prop-relative-cell-complexes` every monomorphism belongs to $\operatorname{llp}(\operatorname{rlp}(\mathcal I))$. This and {prf:ref}`prop-lifting-galois`(3) prove the first statement in (2). The simplicial sets $\partial\Delta[n]$ are finite by {prf:ref}`prop-finite-simplicial-sets`, so $\mathcal I$ permits the small object argument with respect to $\omega$ by {prf:ref}`thm-finite-simplicial-sets-compact`. By {prf:ref}`cor-small-object-argument-retracts` every element of $\operatorname{llp}(\operatorname{rlp}(\mathcal I))$ is a retract of a relative $\mathcal I$-cell complex, and so it is a monomorphism by (1). This proves (2), and (3) follows from {prf:ref}`thm-small-object-argument`.

(4) Let $p\colon E\to B$ be a trivial fibration. By (2) it has the right lifting property with respect to all horn inclusions and with respect to $\varnothing\to B$. A lift in the square from $\varnothing\to B$ to $p$ with the lower map $1_B$ is a section of $p$.
:::

## Anodyne extensions

:::{prf:definition} Anodyne extension
:label: def-anodyne-extension

A simplicial map is an *anodyne extension* if it has the left lifting property with respect to all Kan fibrations.
:::

In particular, if $i\colon A\to X$ is an anodyne extension and $K$ is a Kan complex, then every simplicial map $A\to K$ is the composite of $i$ and a simplicial map $X\to K$.

:::{prf:theorem} Factorisation into an anodyne extension and a Kan fibration
:label: thm-anodyne-factorisation

Let $\mathcal J$ be the set of the horn inclusions.

1. There is a functorial factorisation of the simplicial maps $f$ as $f=pi$, where $i$ is a relative $\mathcal J$-cell complex and $p$ is a Kan fibration. The anodyne extensions and the Kan fibrations form a weak factorisation system.
1. A simplicial map $f$ is an anodyne extension if and only if it is a retract of a relative $\mathcal J$-cell complex with the same domain, by a diagram whose morphisms between the domains are identities. The class of anodyne extensions is the smallest class of simplicial maps that contains the horn inclusions and is closed under coproducts, pushouts, transfinite composition, and retracts.
1. Every anodyne extension is a monomorphism. If $i$ is an anodyne extension, then so is $i^{\mathrm{op}}$.
1. There are a functor $X\mapsto X'$ from $\mathbf{sSet}$ to itself with values in the Kan complexes and a natural transformation whose components $X\to X'$ are anodyne extensions.

:::

:::{prf:proof}
The class of Kan fibrations is $\operatorname{rlp}(\mathcal J)$, and the class of anodyne extensions is $\operatorname{llp}(\operatorname{rlp}(\mathcal J))$. The horns are finite by {prf:ref}`prop-finite-simplicial-sets`, so $\mathcal J$ permits the small object argument with respect to $\omega$ by {prf:ref}`thm-finite-simplicial-sets-compact`. Now (1) is {prf:ref}`thm-small-object-argument`, and (2) is {prf:ref}`cor-small-object-argument-retracts`.

The class of monomorphisms contains $\mathcal J$ and has the closure properties in (2), by {prf:ref}`prop-simplicial-monomorphisms-saturated`(1). So it contains the anodyne extensions. The second statement in (3) holds because $p$ is a Kan fibration if and only if $p^{\mathrm{op}}$ is, by {prf:ref}`prop-kan-fibration-closure`(4). For (4) we apply the factorisation in (1) to the map $X\to\Delta[0]$.
:::

## Prisms

:::{prf:proposition} Filling a prism
:label: prop-prism-horn-filtration

Let $n\geq0$ and $Q=(\partial\Delta[n]\times\Delta[1])\cup(\Delta[n]\times\{0\})$, a simplicial subset of $\Delta[n]\times\Delta[1]$. Let $h_0,\dots,h_n$ be the nondegenerate $(n+1)$-simplices of $\Delta[n]\times\Delta[1]$, in the order of {prf:ref}`thm-prism-filtration`, and let $R_i=Q\cup\langle h_i\rangle\cup\langle h_{i+1}\rangle\cup\dots\cup\langle h_n\rangle$ for $0\leq i\leq n+1$. Then

$$
Q=R_{n+1}\subseteq R_n\subseteq\dots\subseteq R_0=\Delta[n]\times\Delta[1],
$$

and for $0\leq i\leq n$ the square

$$
\begin{array}{ccc}
\Lambda_i[n+1]&\longrightarrow&R_{i+1}\\
\downarrow&&\downarrow\\
\Delta[n+1]&\xrightarrow{\;h_i\;}&R_i
\end{array}
$$

is a pushout. In particular the inclusions of $(\partial\Delta[n]\times\Delta[1])\cup(\Delta[n]\times\{e\})$ into $\Delta[n]\times\Delta[1]$ are anodyne extensions for $e=0$ and $e=1$.
:::

:::{prf:proof}
We have $R_0=\Delta[n]\times\Delta[1]$ by {prf:ref}`thm-prism-filtration`(2). We recall that $h_i(t)=(t,0)$ for $t\leq i$ and $h_i(t)=(t-1,1)$ for $t>i$. The map $h_i\colon[n+1]\to[n]\times[1]$ is injective, so the simplicial map $h_i\colon\Delta[n+1]\to\Delta[n]\times\Delta[1]$ is a monomorphism with image $\langle h_i\rangle$. By {prf:ref}`prop-simplicial-union-colimit`(1) it is enough to show that the inverse image $A$ of $R_{i+1}$ under this map is $\Lambda_i[n+1]$. We show that $A$ contains the $j$-th facet of $\Delta[n+1]$, that is, that $d_jh_i$ belongs to $R_{i+1}$, for all $j\neq i$, but not for $j=i$. Then the claim follows from {prf:ref}`prop-boundary-union-of-facets`.

If $j<i$, then no vertex of $d_jh_i$ has the first coordinate $j$. If $j>i+1$, then no vertex of $d_jh_i$ has the first coordinate $j-1$. In both cases $d_jh_i$ belongs to $\partial\Delta[n]\times\Delta[1]$. If $j=i+1\leq n$, then $d_{i+1}h_i=d_{i+1}h_{i+1}$ belongs to $\langle h_{i+1}\rangle$. If $j=i+1=n+1$, then $d_{n+1}h_n$ belongs to $\Delta[n]\times\{0\}$.

The first coordinates of the vertices of $d_ih_i$ are all the elements of $[n]$, and $(i,1)$ is a vertex of $d_ih_i$. So $d_ih_i$ belongs neither to $\partial\Delta[n]\times\Delta[1]$ nor to $\Delta[n]\times\{0\}$. It does not belong to $\langle h_l\rangle$ for $l>i$ either, since $(i,1)$ is not a vertex of $h_l$.

So the inclusion $Q\to\Delta[n]\times\Delta[1]$ is a composite of pushouts of horn inclusions, and it is an anodyne extension by {prf:ref}`prop-lifting-closure`. The isomorphisms $\Delta[n]\cong\Delta[n]^{\mathrm{op}}$ and $\Delta[1]\cong\Delta[1]^{\mathrm{op}}$ of {prf:ref}`prop-opposite-standard-simplices` exchange the two values of $e$, so the case $e=1$ follows from {prf:ref}`thm-anodyne-factorisation`(3).
:::

:::{prf:theorem} Three generating classes of anodyne extensions
:label: thm-anodyne-generators

Consider the following classes of inclusions of simplicial sets.

1. The horn inclusions $\Lambda_k[n]\to\Delta[n]$ with $n\geq1$ and $0\leq k\leq n$.
1. The inclusions $(\partial\Delta[n]\times\Delta[1])\cup(\Delta[n]\times\{e\})\to\Delta[n]\times\Delta[1]$ with $n\geq0$ and $e\in\{0,1\}$.
1. The inclusions $(A\times\Delta[1])\cup(X\times\{e\})\to X\times\Delta[1]$ with a simplicial subset $A$ of a simplicial set $X$ and $e\in\{0,1\}$.

For each of the three classes, a simplicial map is a Kan fibration if and only if it has the right lifting property with respect to all elements of this class. So all three classes consist of anodyne extensions, and each of them generates the anodyne extensions in the sense that $\operatorname{llp}(\operatorname{rlp}(\mathcal B))$ is the class of anodyne extensions if $\mathcal B$ is one of the three classes.
:::

:::{prf:proof}
Let $\mathcal B_1$, $\mathcal B_2$, and $\mathcal B_3$ be the three classes. We show $\operatorname{rlp}(\mathcal B_1)\subseteq\operatorname{rlp}(\mathcal B_2)\subseteq\operatorname{rlp}(\mathcal B_3)\subseteq\operatorname{rlp}(\mathcal B_1)$. The first inclusion is the last statement of {prf:ref}`prop-prism-horn-filtration`.

For the second inclusion let $p\colon E\to B$ belong to $\operatorname{rlp}(\mathcal B_2)$. We use {prf:ref}`def-pushout-product` for the functors $(X,Y)\mapsto X\times Y$ and $\mathbf{Hom}$, and the natural bijections of {prf:ref}`thm-simplicial-exponential-law`. Let $\varepsilon\colon\{e\}\to\Delta[1]$ be the inclusion, and let $j\colon A\to X$ be the inclusion of a simplicial subset. Since the intersection of $A\times\Delta[1]$ and $X\times\{e\}$ is $A\times\{e\}$, the pushout-product of $\varepsilon$ and $j$ is, up to the order of the factors, the inclusion of $(A\times\Delta[1])\cup(X\times\{e\})$ into $X\times\Delta[1]$, by {prf:ref}`prop-simplicial-union-colimit`. By {prf:ref}`prop-pushout-product-lifting` it has the left lifting property with respect to $p$ if and only if $j$ has the left lifting property with respect to the simplicial map

$$
\langle\varepsilon,p\rangle\colon\mathbf{Hom}(\Delta[1],E)\longrightarrow\mathbf{Hom}(\{e\},E)\times_{\mathbf{Hom}(\{e\},B)}\mathbf{Hom}(\Delta[1],B).
$$

By assumption this is the case for all boundary inclusions $j$, so $\langle\varepsilon,p\rangle$ is a trivial fibration. By {prf:ref}`prop-simplicial-monomorphisms-saturated`(2) it is the case for all monomorphisms $j$. Hence $p\in\operatorname{rlp}(\mathcal B_3)$.

For the third inclusion we show that every horn inclusion $\Lambda_k[n]\to\Delta[n]$ is a retract of an element of $\mathcal B_3$. This suffices by {prf:ref}`prop-lifting-closure` for $\operatorname{llp}(\operatorname{rlp}(\mathcal B_3))$. First let $k<n$, and let $r\colon\Delta[n]\times\Delta[1]\to\Delta[n]$ be the simplicial map that is induced by the monotone map with $r(t,0)=\min(t,k)$ and $r(t,1)=t$. Let $s\colon\Delta[n]\to\Delta[n]\times\Delta[1]$ be induced by $t\mapsto(t,1)$. Then $rs$ is the identity map, and $s$ maps $\Lambda_k[n]$ into $\Lambda_k[n]\times\Delta[1]$. By {prf:ref}`prop-boundary-union-of-facets` the simplices of $\Lambda_k[n]$ are those that omit a vertex $j\neq k$. If a simplex $\varphi$ of $\Delta[n]$ omits such a vertex, then so does every simplex $r(\varphi,\psi)$, because its vertices are vertices of $\varphi$ or equal to $k$. Moreover the simplices $r(\varphi,0)$ omit the vertex $n\neq k$. So $r$ maps $(\Lambda_k[n]\times\Delta[1])\cup(\Delta[n]\times\{0\})$ into $\Lambda_k[n]$, and $s$ and $r$ show that $\Lambda_k[n]\to\Delta[n]$ is a retract of the inclusion of this simplicial subset into $\Delta[n]\times\Delta[1]$. Now let $k=n$. Then $k>0$, and we argue in the same way with $r(t,0)=t$, $r(t,1)=\max(t,k)$, $s(t)=(t,0)$, and $e=1$. Here the simplices $r(\varphi,1)$ omit the vertex $0\neq k$.

So the three classes have the same class of maps with the right lifting property, which is the class of Kan fibrations. The last statement follows from this and {prf:ref}`prop-lifting-galois`(3).
:::

## Products and function complexes

:::{prf:theorem} Products with anodyne extensions
:label: thm-anodyne-pushout-product

Let $A\subseteq X$ and $B\subseteq Y$ be simplicial subsets of simplicial sets such that one of the inclusions $A\to X$ and $B\to Y$ is an anodyne extension. Then the inclusion

$$
(A\times Y)\cup(X\times B)\longrightarrow X\times Y
$$

is an anodyne extension. In particular, if $A\to X$ is an anodyne extension, then so is $A\times Y\to X\times Y$ for every simplicial set $Y$.
:::

:::{prf:proof}
By symmetry we may assume that $A\to X$ is an anodyne extension. Let $j\colon B\to Y$ be the inclusion, let $p$ be a Kan fibration, and let $\langle j,p\rangle$ be the pullback-hom of {prf:ref}`def-pushout-product` for the product and $\mathbf{Hom}$. As in the proof of {prf:ref}`thm-anodyne-generators`, for every simplicial subset $C$ of a simplicial set $D$ the pushout-product of $j$ and $C\to D$ is, up to the order of the factors, the inclusion of $(C\times Y)\cup(D\times B)$ into $D\times Y$, by {prf:ref}`prop-simplicial-union-colimit`. By {prf:ref}`thm-simplicial-exponential-law` and {prf:ref}`prop-pushout-product-lifting` it has the left lifting property with respect to $p$ if and only if $C\to D$ has the left lifting property with respect to $\langle j,p\rangle$.

First let $D=Z\times\Delta[1]$ and $C=(W\times\Delta[1])\cup(Z\times\{e\})$ with a simplicial subset $W$ of a simplicial set $Z$ and $e\in\{0,1\}$. Up to the order of the factors, the inclusion $(C\times Y)\cup(D\times B)\to D\times Y$ is the inclusion

$$
(V\times\Delta[1])\cup(Z\times Y\times\{e\})\longrightarrow Z\times Y\times\Delta[1],\qquad V=(W\times Y)\cup(Z\times B).
$$

It is an anodyne extension by {prf:ref}`thm-anodyne-generators`. So $\langle j,p\rangle$ has the right lifting property with respect to the class (3) of {prf:ref}`thm-anodyne-generators`, and it is a Kan fibration. Therefore $A\to X$ has the left lifting property with respect to $\langle j,p\rangle$. Since $p$ was an arbitrary Kan fibration, $(A\times Y)\cup(X\times B)\to X\times Y$ is an anodyne extension. The last statement is the case $B=\varnothing$.
:::

:::{prf:theorem} Kan fibrations and function complexes
:label: thm-function-complex-fibrations

Let $A$ be a simplicial subset of a simplicial set $X$, and let $p\colon E\to B$ be a simplicial map. Consider the simplicial map

$$
\rho\colon\mathbf{Hom}(X,E)\longrightarrow\mathbf{Hom}(A,E)\times_{\mathbf{Hom}(A,B)}\mathbf{Hom}(X,B)
$$

that is given by the restriction to $A$ and the composition with $p$.

1. If $p$ is a Kan fibration, then $\rho$ is a Kan fibration.
1. If $p$ is a Kan fibration and $A\to X$ is an anodyne extension, or if $p$ is a trivial fibration, then $\rho$ is a trivial fibration.
1. If $p$ is a Kan fibration, then so is the map $\mathbf{Hom}(X,E)\to\mathbf{Hom}(X,B)$ that is given by the composition with $p$.
1. If $K$ is a Kan complex, then $\mathbf{Hom}(X,K)$ is a Kan complex. The restriction $\mathbf{Hom}(X,K)\to\mathbf{Hom}(A,K)$ is a Kan fibration, and it is a trivial fibration if $A\to X$ is an anodyne extension.

:::

:::{prf:proof}
The map $\rho$ is the pullback-hom of the inclusion $A\to X$ and $p$, for the product and $\mathbf{Hom}$. By {prf:ref}`thm-simplicial-exponential-law` and {prf:ref}`prop-pushout-product-lifting` an inclusion $C\to D$ of a simplicial subset has the left lifting property with respect to $\rho$ if and only if the inclusion

$$
(A\times D)\cup(X\times C)\longrightarrow X\times D
$$

has the left lifting property with respect to $p$. Here we used {prf:ref}`prop-simplicial-union-colimit`(1) to describe the pushout-product.

If $p$ is a Kan fibration, then by {prf:ref}`thm-anodyne-pushout-product` this is the case for all horn inclusions $C\to D$, and if $A\to X$ is an anodyne extension, then it is the case for all boundary inclusions $C\to D$. If $p$ is a trivial fibration, then it is the case for all $C\to D$ by {prf:ref}`prop-simplicial-monomorphisms-saturated`(2). This proves (1) and (2). Part (3) is the case $A=\varnothing$ of (1), because $\mathbf{Hom}(\varnothing,E)$ and $\mathbf{Hom}(\varnothing,B)$ have exactly one simplex in every degree. Part (4) follows from (1)–(3) for the map $K\to\Delta[0]$, since $\mathbf{Hom}(X,\Delta[0])\cong\Delta[0]$.
:::

## Examples of Kan complexes

:::{prf:proposition} Singular simplicial sets are Kan complexes
:label: prop-singular-kan

For every topological space $X$ the simplicial set $\operatorname{Sing}X$ is a Kan complex.
:::

:::{prf:proof}
Let $n\geq1$ and $0\leq k\leq n$, and let $\Delta^n_k$ be the set of the $t\in\Delta^n$ with $t_j=0$ for some $j\neq k$. By {prf:ref}`thm-realisation-singular-adjunction` and {prf:ref}`prop-realisation-unions-of-faces` the simplicial maps from $\Lambda_k[n]$ and from $\Delta[n]$ to $\operatorname{Sing}X$ correspond to the continuous maps from $\Delta^n_k$ and from $\Delta^n$ to $X$, and restrictions correspond to restrictions. So it suffices to find a continuous map $r\colon\Delta^n\to\Delta^n_k$ that is the identity on $\Delta^n_k$. For $t\in\Delta^n$ let $m(t)=\min_{j\neq k}t_j$, and let

$$
r(t)_j=t_j-m(t)\quad(j\neq k),\qquad r(t)_k=t_k+n\,m(t).
$$

These coordinates are nonnegative with sum $1$, and one of those with $j\neq k$ is zero. If $t\in\Delta^n_k$, then $m(t)=0$ and $r(t)=t$.
:::

:::{prf:proposition} Nerves that are Kan complexes
:label: prop-nerve-groupoid-kan

The nerve $N\mathcal C$ of a small category $\mathcal C$ is a Kan complex if and only if $\mathcal C$ is a groupoid.
:::

:::{prf:proof}
Let $N\mathcal C$ be a Kan complex, and let $f\colon x\to y$ be a morphism of $\mathcal C$. By {prf:ref}`thm-boundary-horn-maps` there is a simplicial map $\Lambda_0[2]\to N\mathcal C$ that sends the edge from $0$ to $1$ to $f$ and the edge from $0$ to $2$ to $1_x$. An extension to $\Delta[2]$ is a functor $[2]\to\mathcal C$, and it gives a morphism $g\colon y\to x$ with $gf=1_x$. So every morphism of $\mathcal C$ has a left inverse. In particular $g$ has a left inverse $h$, and $h=hgf=f$. Thus $fg=1_y$, and $f$ is an isomorphism.

Conversely let $\mathcal C$ be a groupoid, and let $g\colon\Lambda_k[n]\to N\mathcal C$ be a simplicial map with $n\geq1$. If $n=1$, then $g$ is given by an object ({prf:ref}`prop-simplicial-yoneda`), and an identity morphism gives an extension. Let $n\geq2$. We write $x_i$ for the image of the vertex $i$. It suffices to find a functor $F\colon[n]\to\mathcal C$ with $F(i)=x_i$ that agrees with $g$ on the edges of $\Lambda_k[n]$. Indeed, such a functor, regarded as a simplicial map $\Delta[n]\to N\mathcal C$, agrees with $g$ on $\Lambda_k[n]$ by {prf:ref}`prop-maps-to-nerve`.

If $n=2$, then $g$ gives isomorphisms for two of the three pairs $i<j$ in $[2]$, and there is exactly one choice for the third pair such that the triangle commutes. Let $n\geq3$. By {prf:ref}`prop-boundary-union-of-facets` the horn $\Lambda_k[n]$ contains the face spanned by a set $S\subseteq[n]$ if and only if $S\cup\{k\}\neq[n]$. So it contains all edges, and we obtain isomorphisms $f_{ij}\colon x_i\to x_j$ for $i<j$. The equality $f_{il}=f_{jl}f_{ij}$ holds for all $i<j<l$ such that $\Lambda_k[n]$ contains the face spanned by $\{i,j,l\}$. If $n\geq4$, then this is always the case. If $n=3$, then the only exception is $\{i,j,l\}=[3]\setminus\{k\}$, and we have to deduce this equality from the three others. For $k=0$ we have

$$
f_{13}f_{01}=f_{03}=f_{23}f_{02}=f_{23}f_{12}f_{01},
$$

and we cancel $f_{01}$. For $k=3$ we have $f_{23}f_{02}=f_{03}=f_{13}f_{01}=f_{23}f_{12}f_{01}$, and we cancel $f_{23}$. For $k=1$ we have $f_{03}=f_{13}f_{01}=f_{23}f_{12}f_{01}=f_{23}f_{02}$, and for $k=2$ we have $f_{03}=f_{23}f_{02}=f_{23}f_{12}f_{01}=f_{13}f_{01}$. So the $f_{ij}$ and the identities define the functor $F$.
:::

% history

Gabriel and Zisman introduced anodyne extensions in 1967, as the elements of the smallest class of
monomorphisms that contains the horn inclusions and is closed under retracts, pushouts,
coproducts, and countable composition. They proved that the three classes of
{prf:ref}`thm-anodyne-generators` generate the same class and that products behave as in
{prf:ref}`thm-anodyne-pushout-product` (Sections IV.2.1 and IV.2.2 of {cite}`GabrielZisman1967`).
In their book Kan fibrations are defined by the lifting property with respect to all anodyne
extensions (Section IV.3.1 of {cite}`GabrielZisman1967`). In the same year Quillen built the model
category of simplicial sets on the same lifting properties. The cofibrations in this category are
the injective maps, and the trivial cofibrations are the anodyne extensions (Section II.3, p. 3.15
of {cite}`Quillen1967`).

Goerss and Jardine define fibrations by horns, deduce the properties of function complexes from
the theorem on products, and give singular simplicial sets and nerves of groupoids as examples of
Kan complexes (Sections I.3–I.5 of {cite}`GoerssJardine2009`). Hovey obtains the factorisation
from the small object argument (Sections 2.1 and 3.2 of {cite}`Hovey1999`) and proves the theorems
on products and on function complexes in Section 3.3 of {cite}`Hovey1999`. Fritsch and Piccinini
attach the simplices of a prism along horns in order to show that products with anodyne extensions
are anodyne (Proposition 4.5.8 of {cite}`FritschPiccinini1990`). Cisinski proves that both classes
of fibrations are closed under filtered colimits (Lemma 3.1.24 of {cite}`Cisinski2019`). Riehl and
Verity show more generally that a quasicategory is a Kan complex if and only if its homotopy
category is a groupoid (Corollary 1.1.15 of {cite}`RiehlVerity2022`). Lurie treats trivial
fibrations (Section 1.5.5 of {cite}`Kerodon`) and Kan fibrations (Sections 3.1.1–3.1.3 and 3.1.8
of {cite}`Kerodon`), and shows that the nerve of a category is a Kan complex if and only if the
category is a groupoid (Proposition 1.3.5.2 of {cite}`Kerodon`).

% formalisation-note

In Mathlib, Kan complexes and Kan fibrations are defined in `KanComplex.lean`, by Johan Commelin and Joël Riou, and in `CategoryWithFibrations.lean`, by Joël Riou. Joël Riou also formalised anodyne extensions, in the folder `AnodyneExtensions`, and, together with Jack McKoen, the results on products and function complexes. There the theorem on products is proved for horns and boundaries by a combinatorial argument, which is the subject of [](#sec-simplicial-pairings). The files belong to the folder `AlgebraicTopology/SimplicialSet`. {prf:ref}`prop-singular-kan` and {prf:ref}`prop-nerve-groupoid-kan` are not formalised there.
