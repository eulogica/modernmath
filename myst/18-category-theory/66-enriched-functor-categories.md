(sec-enriched-functor-categories)=
# Enriched functor categories and conical limits

Two functors with values in an enriched category have an object of natural transformations between them. For example, the linear maps between two representations of a group that commute with the action of the group form a vector space, and not only a set.

This object is an end, the enriched form of the end that computes the set of natural transformations. If it exists for all functors, then the category of functors is enriched as well. The second subject of the page is a limit that is compatible with an enrichment. Such a limit is required to have the universal property for the objects of morphisms, and not only for sets of morphisms. The example at the end of the page shows that this is a stronger condition.

This page contains the following statements.

* {prf:ref}`def-enriched-hom-of-functors` introduces the object of natural transformations.
* {prf:ref}`thm-enriched-functor-category` constructs the enriched category of functors, and {prf:ref}`prop-enriched-functor-category-precomposition` describes precomposition.
* {prf:ref}`thm-functor-valued-hom` constructs a second enrichment, in a category of functors.
* {prf:ref}`def-conical-limit` introduces conical limits. {prf:ref}`prop-conical-limits-basic` contains their basic properties.
* {prf:ref}`thm-conical-limits-criteria` gives conditions under which all limits are conical.
* {prf:ref}`prop-conical-limits-functor-categories` computes conical limits in enriched functor categories.
* {prf:ref}`ex-enriched-functor-categories` contains representations of groups and a limit that is not conical.

In what follows, $\mathcal V$ is a locally small monoidal category and $\mathcal A$ is a $\mathcal V$-category, with the notation of {prf:ref}`def-enriched-category`. The functor $\mathcal A(-,-)\colon\mathcal A_0^{\mathrm{op}}\times\mathcal A_0\to\mathcal V$ is the one of {prf:ref}`prop-enriched-underlying-category`. The categories $\mathcal J$, $\mathcal J'$, and $\mathcal K$, on which functors with values in $\mathcal A_0$ are considered, are small.

## The enriched category of functors

:::{prf:definition} Object of natural transformations
:label: def-enriched-hom-of-functors

Let $F,G\colon\mathcal J\to\mathcal A_0$ be functors. The *object of natural transformations* from $F$ to $G$ is the end

$$
\mathcal A^{\mathcal J}(F,G)=\int_j\mathcal A(Fj,Gj)
$$

in $\mathcal V$ of the functor $(i,j)\mapsto\mathcal A(Fi,Gj)$, if it exists. Its universal wedge is written $\pi_j\colon\mathcal A^{\mathcal J}(F,G)\to\mathcal A(Fj,Gj)$.
:::

By {prf:ref}`prop-ends-as-limits` the object $\mathcal A^{\mathcal J}(F,G)$ exists for all $F$ and $G$ if $\mathcal V$ is complete.

:::{prf:theorem} Enriched functor category
:label: thm-enriched-functor-category

1. Let $F,G\colon\mathcal J\to\mathcal A_0$ be functors for which $\mathcal A^{\mathcal J}(F,G)$ exists. The rule $v\mapsto(\pi_jv)_j$ is a bijection from the morphisms $I\to\mathcal A^{\mathcal J}(F,G)$ of $\mathcal V$ to the natural transformations $F\Rightarrow G$.
1. Suppose that $\mathcal A^{\mathcal J}(F,G)$ exists for all functors $F$ and $G$. There is a unique $\mathcal V$-category $\mathcal A^{\mathcal J}$ with the functors $\mathcal J\to\mathcal A_0$ as objects and with these hom-objects such that for every object $j$ of $\mathcal J$ the rule $F\mapsto Fj$ and the morphisms $\pi_j$ form a $\mathcal V$-functor $\mathcal A^{\mathcal J}\to\mathcal A$.
1. With the bijections in (1), the $\mathcal V$-category $\mathcal A^{\mathcal J}$ is an enrichment of the category of functors from $\mathcal J$ to $\mathcal A_0$.

:::

:::{prf:proof}
(1) The morphisms from $I$ to the end correspond to the families of morphisms $\sigma_j\colon Fj\to Gj$ of $\mathcal A_0$ with $\mathcal A(Fi,Gf)\sigma_i=\mathcal A(Ff,Gj)\sigma_j$ for every $f\colon i\to j$. By {prf:ref}`prop-enriched-underlying-category` this equation is $Gf\,\sigma_i=\sigma_j\,Ff$.

(2) The condition on the morphisms $\pi_j$ says that the composition and the identities of $\mathcal A^{\mathcal J}$ satisfy

$$
\pi_jM=M(\pi_j\otimes\pi_j),\qquad\pi_jj_F=j_{Fj}.
$$

This determines them. They exist if the right-hand sides are wedges. For $f\colon i\to j$ and functors $F$, $G$, and $H$, the equations in {prf:ref}`prop-enriched-hom-functor`(2) and the wedge condition for $\pi$ give

$$
\begin{aligned}
\mathcal A(Fi,Hf)\,M(\pi_i\otimes\pi_i)&=M\bigl(\mathcal A(Gi,Hf)\pi_i\otimes\pi_i\bigr)=M\bigl(\mathcal A(Gf,Hj)\pi_j\otimes\pi_i\bigr)\\
&=M\bigl(\pi_j\otimes\mathcal A(Fi,Gf)\pi_i\bigr)=M\bigl(\pi_j\otimes\mathcal A(Ff,Gj)\pi_j\bigr)\\
&=\mathcal A(Ff,Hj)\,M(\pi_j\otimes\pi_j).
\end{aligned}
$$

The morphisms $j_{Fj}$ form a wedge, since they correspond to the identity of $F$. The associativity and the unit equations of $\mathcal A^{\mathcal J}$ hold after composition with every $\pi_j$, by those of $\mathcal A$, and hence they hold.

(3) By the two formulas in (2) the bijections in (1) send the identities to the identities and composites to the families of the composites in $\mathcal A_0$.
:::

:::{prf:proposition} Precomposition
:label: prop-enriched-functor-category-precomposition

Let $K\colon\mathcal J'\to\mathcal J$ be a functor. Let $F,G\colon\mathcal J\to\mathcal A_0$ be functors for which the objects $\mathcal A^{\mathcal J}(F,G)$ and $\mathcal A^{\mathcal J'}(FK,GK)$ exist.

1. There is a unique morphism $K^*\colon\mathcal A^{\mathcal J}(F,G)\to\mathcal A^{\mathcal J'}(FK,GK)$ with $\pi_{j'}K^*=\pi_{Kj'}$ for all objects $j'$ of $\mathcal J'$. We have $(KL)^*=L^*K^*$ for a functor $L$ to $\mathcal J'$ if all three objects exist.
1. If $\mathcal A^{\mathcal J}$ and $\mathcal A^{\mathcal J'}$ exist, then these morphisms form a $\mathcal V$-functor $\mathcal A^{\mathcal J}\to\mathcal A^{\mathcal J'}$, whose underlying functor is the precomposition with $K$.
1. If $K$ is an equivalence of categories, then $K^*$ is an isomorphism.

:::

:::{prf:proof}
(1) The morphisms $\pi_{Kj'}$ satisfy the wedge condition for every morphism of $\mathcal J'$, because it is the condition for its image under $K$. The second statement holds after composition with every $\pi$.

(2) This follows from the formulas for the composition and the identities in the proof of {prf:ref}`thm-enriched-functor-category`, by composition with every $\pi_{j'}$.

(3) By {prf:ref}`thm-equivalence-criterion` the functor $K$ is fully faithful, and every object of $\mathcal J$ is isomorphic to an object $Kj'$. It is enough to show that every wedge $(u_{j'})_{j'}$ from an object $X$ to $(i',j')\mapsto\mathcal A(FKi',GKj')$ is of the form $u_{j'}=w_{Kj'}$ for a unique wedge $w$ from $X$ to $(i,j)\mapsto\mathcal A(Fi,Gj)$. Choose for every $j$ an object $j'$ and an isomorphism $s\colon j\to Kj'$, where $s$ is the
identity if $j=Kj'$ for some $j'$. The wedge condition for $s$ requires that

$$
w_j=\mathcal A(Fj,Gs)^{-1}\,\mathcal A(Fs,GKj')\,u_{j'}.
$$

So $w$ is unique. If $w$ is defined by this formula, then the wedge condition holds for the chosen isomorphisms. It holds for the morphisms $Kf'$ by the assumption on $u$, and it is preserved by composition and by passing to inverses. Since $K$ is full, every morphism of $\mathcal J$ is a composite of a chosen isomorphism, a morphism $Kf'$, and the inverse of a chosen isomorphism. If $j=Kj'_1$ and the chosen object is another object $j'$, then $j'$ and $j'_1$ are
isomorphic by an isomorphism $f'$ with $Kf'=s=1$, and the wedge condition for $f'$ gives $u_{j'}=u_{j'_1}$.
:::

The next construction uses the coslice categories $j/\mathcal J$ of {prf:ref}`def-slice-category`, whose objects are the morphisms $u\colon j\to k$ of $\mathcal J$. Let $P_j\colon j/\mathcal J\to\mathcal J$ be the functor $u\mapsto k$. A morphism $f\colon i\to j$ gives a functor $f^*\colon j/\mathcal J\to i/\mathcal J$, $u\mapsto uf$, with $P_if^*=P_j$. The category of functors $\mathcal J\to\mathcal V$ is monoidal with the tensor product
$(X\otimes Y)(j)=Xj\otimes Yj$ and the constant functor $I$ as unit.

:::{prf:theorem} Functor-valued objects of natural transformations
:label: thm-functor-valued-hom

Suppose that for all functors $F,G\colon\mathcal J\to\mathcal A_0$ and every object $j$ the object

$$
\mathcal H(F,G)(j)=\mathcal A^{j/\mathcal J}(FP_j,GP_j)=\int_{u\colon j\to k}\mathcal A(Fk,Gk)
$$

exists.

1. The morphisms $(f^*)^*\colon\mathcal H(F,G)(i)\to\mathcal H(F,G)(j)$ for $f\colon i\to j$ make $\mathcal H(F,G)$ a functor $\mathcal J\to\mathcal V$. For $u\colon j\to k$ let $\pi_u\colon\mathcal H(F,G)(j)\to\mathcal A(Fk,Gk)$ be the universal wedge. There are unique natural transformations $M\colon\mathcal H(G,H)\otimes\mathcal H(F,G)\Rightarrow\mathcal H(F,H)$ and $j_F\colon I\Rightarrow\mathcal H(F,F)$ with $\pi_uM=M(\pi_u\otimes\pi_u)$ and $\pi_uj_F=j_{Fk}$ for all $u$. With them the functors $\mathcal J\to\mathcal A_0$ are the objects of a category enriched in the category of functors $\mathcal J\to\mathcal V$, with the hom-objects $\mathcal H(F,G)$.
1. If $\mathcal A^{\mathcal J}(F,G)$ exists, then it is a limit of the functor $\mathcal H(F,G)$, with the morphisms $P_j^*$ as limit cone.
1. If $\mathcal A^{\mathcal J}(F,G)$ exists for all $F$ and $G$, then the enriched category in (1) is an enrichment of the category of functors from $\mathcal J$ to $\mathcal A_0$. The transformation that corresponds to $\sigma\colon F\Rightarrow G$ is $I\to\mathcal H(F,G)$, with the component at $j$ that belongs to $\sigma P_j\colon FP_j\Rightarrow GP_j$.

:::

:::{prf:proof}
(1) The equation $(gf)^*=f^*g^*$ of functors between coslice categories and {prf:ref}`prop-enriched-functor-category-precomposition`(1) show that $\mathcal H(F,G)$ is a functor. The proof of {prf:ref}`thm-enriched-functor-category`(2) uses only the ends for the functors that occur in it. For the functors $FP_j$, $GP_j$, and $HP_j$ on $j/\mathcal J$ it shows that the components of $M$ and $j_F$ at $j$ exist, that they are unique, and that they satisfy the equations in {prf:ref}`def-enriched-category`. Let $f\colon i\to j$ be a morphism and write $f_\ast=(f^*)^*$ for the values of $\mathcal H$ on $f$. Then $\pi_uf_\ast=\pi_{uf}$ for $u\colon j\to k$, and hence

$$
\pi_uf_\ast M=M(\pi_{uf}\otimes\pi_{uf})=\pi_uM(f_\ast\otimes f_\ast),\qquad\pi_uf_\ast j_F=j_{Fk}=\pi_uj_F.
$$

So $M$ and $j_F$ are natural.

(2) We have $\pi_uP_j^*=\pi_k$ for $u\colon j\to k$, and the morphisms $P_j^*$ form a cone. Let $s_j\colon X\to\mathcal H(F,G)(j)$ be a cone and put $t_j=\pi_{1_j}s_j$. For $f\colon i\to j$ we have $s_j=\mathcal H(F,G)(f)s_i$, so that $t_j=\pi_fs_i$. Since $f$ is a morphism from $1_i$ to $f$ in $i/\mathcal J$, the wedge condition gives

$$
\mathcal A(Fi,Gf)\,t_i=\mathcal A(Fi,Gf)\,\pi_{1_i}s_i=\mathcal A(Ff,Gj)\,\pi_fs_i=\mathcal A(Ff,Gj)\,t_j.
$$

So $t$ is a wedge, and there is a unique $h\colon X\to\mathcal A^{\mathcal J}(F,G)$ with $\pi_jh=t_j$. For $u\colon j\to k$ we have $\pi_uP_j^*h=\pi_kh=t_k=\pi_us_j$, and hence $P_j^*h=s_j$. Conversely, a morphism $h$ with $P_j^*h=s_j$ satisfies $\pi_jh=\pi_{1_j}P_j^*h=t_j$, so that $h$ is unique.

(3) The natural transformations $I\Rightarrow\mathcal H(F,G)$ are the cones from $I$ to $\mathcal H(F,G)$. By (2) and {prf:ref}`thm-enriched-functor-category`(1) they correspond to the natural transformations $F\Rightarrow G$. The description of the correspondence shows that it is compatible with the composition and the identities.
:::

For example, let $\mathcal V$ and $\mathcal A$ be the category of sets and let $\mathcal J=\mathcal C^{\mathrm{op}}$. The functors $F$ and $G$ are presheaves on $\mathcal C$, and $\mathcal H(F,G)$ is the presheaf whose value at $c$ is the set of natural transformations between the restrictions of $F$ and $G$ to the slice category $\mathcal C/c$.

## Conical limits

:::{prf:definition} Conical limit
:label: def-conical-limit

Let $D\colon\mathcal J\to\mathcal A_0$ be a functor. A cone $(\pi_j\colon L\to Dj)_j$ over $D$ in $\mathcal A_0$ is a *conical limit* of $D$ in $\mathcal A$ if for every object $x$ of $\mathcal A$ the cone of the morphisms $\mathcal A(x,\pi_j)\colon\mathcal A(x,L)\to\mathcal A(x,Dj)$ is a limit cone in $\mathcal V$. *Conical products*, *conical pullbacks*, and *conical terminal objects* are the conical limits of the corresponding diagrams.
:::

:::{prf:proposition} Basic properties of conical limits
:label: prop-conical-limits-basic

Let $D\colon\mathcal J\to\mathcal A_0$ be a functor.

1. A cone over $D$ is a conical limit if and only if it is a limit cone in $\mathcal A_0$ that is preserved by the functors $\mathcal A(x,-)\colon\mathcal A_0\to\mathcal V$ for all objects $x$. If $D$ has a conical limit, then every limit cone over $D$ in $\mathcal A_0$ is a conical limit.
1. If $D$ has a conical limit, then so has every functor that is naturally isomorphic to $D$.
1. Let $K\colon\mathcal J'\to\mathcal J$ be an equivalence of categories. Then $D$ has a conical limit if and only if $DK$ has a conical limit.

:::

:::{prf:proof}
(1) Let $(\pi_j)_j$ be a conical limit. The functor $\mathcal V(I,-)$ preserves limits by {prf:ref}`prop-representables-preserve-limits`, and $\mathcal V(I,\mathcal A(x,-))=\mathcal A_0(x,-)$ by {prf:ref}`prop-enriched-underlying-category`. So the maps $\mathcal A_0(x,\pi_j)$ form a limit cone of sets for every $x$, and $(\pi_j)_j$ is a limit cone in $\mathcal A_0$. The other direction holds by the definition. Two limit cones over $D$ in $\mathcal A_0$ differ by an isomorphism of $\mathcal A_0$,
which $\mathcal A(x,-)$ sends to an isomorphism. This proves the last statement.

(2) If $\theta\colon D\Rightarrow D'$ is an isomorphism and $(\pi_j)_j$ is a conical limit of $D$, then $(\theta_j\pi_j)_j$ is one of $D'$.

(3) An equivalence of categories is an initial functor, because the comma categories in the definition have terminal objects. So a cone over a functor on $\mathcal J$ is a limit cone if and only if its restriction along $K$ is a limit cone, by the dual of {prf:ref}`thm-final-functor-colimits`. The restriction is a bijection from the cones over $D$ to those over $DK$ with the same vertex. We apply this to $D$ in $\mathcal A_0$ and to the functors $\mathcal A(x,D-)$ in $\mathcal V$.
:::

:::{prf:theorem} Limits that are automatically conical
:label: thm-conical-limits-criteria

Let $D\colon\mathcal J\to\mathcal A_0$ be a functor. Every limit cone over $D$ in $\mathcal A_0$ is a conical limit in $\mathcal A$ in each of the following cases.

1. The functor $\mathcal V(I,-)\colon\mathcal V\to\mathbf{Set}$ is conservative, and $\mathcal V$ has all limits of shape $\mathcal J$.
1. The functor $\mathcal A(x,-)\colon\mathcal A_0\to\mathcal V$ has a left adjoint for every object $x$.

:::

:::{prf:proof}
Let $(\pi_j\colon L\to Dj)_j$ be a limit cone in $\mathcal A_0$ and let $x$ be an object.

(1) Let $q\colon\mathcal A(x,L)\to\lim_j\mathcal A(x,Dj)$ be the morphism with the components $\mathcal A(x,\pi_j)$. The functor $\mathcal V(I,-)$ preserves the limit, and it sends $q$ to the map $\mathcal A_0(x,L)\to\lim_j\mathcal A_0(x,Dj)$, which is bijective. So $q$ is an isomorphism.

(2) A functor with a left adjoint preserves limits by {prf:ref}`thm-adjoints-preserve-limits`. The claim follows from {prf:ref}`prop-conical-limits-basic`(1).
:::

:::{prf:proposition} Conical limits in enriched functor categories
:label: prop-conical-limits-functor-categories

Suppose that the $\mathcal V$-category $\mathcal A^{\mathcal K}$ exists. Let $D\colon\mathcal J\to(\mathcal A^{\mathcal K})_0$ be a functor such that for every object $k$ of $\mathcal K$ the functor $j\mapsto D_j(k)$ has a conical limit $(\pi_{j,k}\colon L(k)\to D_j(k))_j$ in $\mathcal A$. There is a unique functor $L\colon\mathcal K\to\mathcal A_0$ with these values for which the morphisms $\pi_{j,k}$ are natural in $k$. It is
a conical limit of $D$ in $\mathcal A^{\mathcal K}$.
:::

:::{prf:proof}
The functor $L$ exists and is a limit of $D$ in the category of functors $\mathcal K\to\mathcal A_0$, by {prf:ref}`prop-conical-limits-basic`(1) and {prf:ref}`prop-limits-functor-categories`. Let $F\colon\mathcal K\to\mathcal A_0$ be a functor. A cone $X\to\mathcal A^{\mathcal K}(F,D_j)$ in $\mathcal V$ consists of morphisms $s_{j,k}\colon X\to\mathcal A(Fk,D_j(k))$ that are compatible in $j$ and form a wedge in $k$. For every $k$ there is a unique
$t_k\colon X\to\mathcal A(Fk,L(k))$ with $\mathcal A(Fk,\pi_{j,k})t_k=s_{j,k}$ for all $j$. For $f\colon k\to k'$ the morphisms $\mathcal A(Fk,Lf)t_k$ and $\mathcal A(Ff,L(k'))t_{k'}$ have the composites $\mathcal A(Fk,D_j(f))s_{j,k}$ and $\mathcal A(Ff,D_j(k'))s_{j,k'}$ with $\mathcal A(Fk,\pi_{j,k'})$, which are equal. Since $\mathcal A(Fk,L(k'))$ is a limit, $t$ is a wedge. So the cone is induced by a unique
morphism $X\to\mathcal A^{\mathcal K}(F,L)$.
:::

:::{prf:example} Representations, and a limit that is not conical
:label: ex-enriched-functor-categories

1. Let $\mathcal V$ be the category of vector spaces over a field with the usual tensor product, and let $\mathcal A$ be this category with the spaces of linear maps as hom-objects. Let $\mathcal J$ be a group $G$, regarded as a category with one object. A functor $\mathcal J\to\mathcal A_0$ is a representation of $G$, and $\mathcal A^{\mathcal J}(V,W)$ is the vector space of the linear maps $V\to W$ that commute with the action of $G$.
1. If $\mathcal V$ is the category of sets or the category of vector spaces over a field, then all limits in $\mathcal A_0$ are conical, by {prf:ref}`thm-conical-limits-criteria`(1). In the second case $\mathcal V(I,V)$ is the underlying set of $V$.
1. Let $\mathcal V=\mathbf{Cat}$ and let $\mathcal A$ be the $2$-category with two objects $0$ and $1$, with one $1$-morphism $f\colon0\to1$ besides the identities, with the $2$-morphisms $\alpha^n\colon f\Rightarrow f$ for $n\ge0$, whose composition is $\alpha^m\alpha^n=\alpha^{m+n}$, and with no other $2$-morphisms besides the identities. In the underlying category there is at most one morphism between any two objects. So $1$ with two identities is a product of $1$ and $1$ in $\mathcal A_0$. It is not a conical product, because the
   diagonal functor $\mathcal A(0,1)\to\mathcal A(0,1)\times\mathcal A(0,1)$ is not an isomorphism. The pair $(\alpha,1_f)$ is not in its image.

:::

% history

Kelly's book defines the hom-objects of a functor category as ends, for enriched functors on a small enriched category with values in an enriched category, where the monoidal category is symmetric and closed (Section 2.2 of {cite}`Kelly2005`). A functor on an ordinary category, as on this page, amounts to an enriched functor on the free enriched category on it, if the monoidal category is symmetric, closed, and cocomplete (Section 2.5 of {cite}`Kelly2005`). The page needs neither closedness nor symmetry, because it only considers functors on ordinary categories.

Conical limits appear in the book as a special case of indexed limits, which are described there as the more general notion that enriched categories require. The book contains the two criteria in {prf:ref}`thm-conical-limits-criteria`, where the second is formulated for tensored categories, and the example of the $2$-category in {prf:ref}`ex-enriched-functor-categories`(3) (Sections 3.8 and 3.9 of {cite}`Kelly2005`).

% formalisation-note

In Mathlib, the enriched categories of functors are constructed by Joël Riou in `Mathlib/CategoryTheory/Enriched/FunctorCategory.lean`, for enriched ordinary categories. Conical limits are defined by Jon Eugster, Dagur Asgeirsson, and Emily Riehl in the directory `Mathlib/CategoryTheory/Enriched/Limits`, as limits that are preserved by the functors $\mathcal A(x,-)$. The links do not cover {prf:ref}`thm-conical-limits-criteria`, {prf:ref}`prop-conical-limits-functor-categories`, and
{prf:ref}`ex-enriched-functor-categories`.
